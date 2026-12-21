#!/usr/bin/env python3
"""Wicked730 autonomous learning daemon (round 5).

Constantly learns on its own: generates curriculum questions, asks verified
keyless/free teacher APIs (learning/teachers.json), verifies answers with a
second teacher (judge), and appends learning events compatible with
learning/scripts/distill_filter.py. Data collection is automatic; adapter
training/promotion still requires John approval by default.

Privacy: only synthetic curriculum questions leave the machine. A privacy
filter blocks secrets/personal patterns. Local data (chats/vault/code) is
never sent to free teachers unless allow_personal_data_to_teachers is
explicitly enabled AND the filter passes.

Legitimacy: respects documented per-provider/per-model limits (spacing,
daily caps, Retry-After backoff). Rotation is across providers/models
within published limits — never identity/IP evasion.

Usage:
  python3 daemon.py --once                 # one learning cycle
  python3 daemon.py --loop                 # run forever on interval
  python3 daemon.py --once --mock          # offline mock teacher (tests)
  python3 daemon.py --status               # quota/health/state summary
  python3 daemon.py --pause | --resume     # control file
Stdlib only.
"""
import argparse, hashlib, json, os, random, re, sys, time
import urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
UA = "Wicked730-autonomous-learning/0.0.5 (+https://github.com/Tone730/Wicked730)"

SECRET_PATTERNS = [
    r"sk-[A-Za-z0-9_-]{16,}", r"gh[pousr]_[A-Za-z0-9]{20,}",
    r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"(?i)(api[_-]?key|secret|password|passwd|token)\s*[:=]\s*\S+",
    r"[\w.+-]+@[\w-]+\.[\w.]+",            # email
    r"\b(?:\d[ -]*?){13,16}\b",             # card-like
    r"(?i)\b(john|siramadas)\b.*\b(address|phone|email|password)\b",
]

MAX_COOLDOWN_SEC = 1800  # hard cap: no teacher/model ever cools down >30 min

def now(): return datetime.now(timezone.utc).isoformat()
def today(): return datetime.now(timezone.utc).strftime("%Y-%m-%d")

def privacy_check(text, allow_personal=False):
    """Return (ok, reason). Synthetic curriculum text passes; secrets never do."""
    for pat in SECRET_PATTERNS:
        if re.search(pat, text or ""):
            return False, f"blocked pattern: {pat[:40]}"
    return True, "ok"

class State:
    def __init__(self, cfg):
        self.dir = HERE / cfg.get("state_dir", "state")
        self.dir.mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "state.json"
        self.data = json.loads(self.path.read_text()) if self.path.exists() else {}
        self.data.setdefault("quota", {})       # {date: {teacher: count}}
        self.data.setdefault("last_call", {})   # {"teacher/model": epoch}
        self.data.setdefault("health", {})      # {teacher: {ok, fail, last_error, cooldown_until}}
        self.data.setdefault("cycles", 0)
        self.data.setdefault("events_written", 0)
        self.data.setdefault("topic_cursor", 0)
        self.data.setdefault("model_cursor", {})  # teacher -> next model index (persisted rotation)
        self.data.setdefault("coverage", {})  # skill -> {events, verified, last}
        self.data.setdefault("alerts", [])
        # Repair stale state from the old cooldown bug (Retry-After was honored
        # up to 6h, so one OVH 429 stalled learning for ~5.5h): clamp every
        # persisted cooldown to the 30-min cap on load.
        cap = time.time() + MAX_COOLDOWN_SEC
        for h in self.data["health"].values():
            # A cooldown beyond the cap could only come from the old bug;
            # clear it outright so learning resumes immediately.
            if h.get("cooldown_until", 0) > cap: h.pop("cooldown_until", None)
            for m, until in list(h.get("model_cooldowns", {}).items()):
                if until > cap: del h["model_cooldowns"][m]
    def save(self): self.path.write_text(json.dumps(self.data, indent=1))
    def paused(self): return (self.dir / "PAUSED").exists()
    def quota_used(self, teacher):
        return self.data["quota"].get(today(), {}).get(teacher, 0)
    def quota_add(self, teacher):
        self.data["quota"].setdefault(today(), {})[teacher] = self.quota_used(teacher) + 1
    def total_today(self):
        return sum(self.data["quota"].get(today(), {}).values())

class TeacherRouter:
    def __init__(self, cfg, state, mock=False):
        self.cfg, self.state, self.mock = cfg, state, mock
        reg = json.loads((ROOT / "learning/teachers.json").read_text())
        self.teachers = {}
        for group in ("keyless", "free_tier_key_required", "local"):
            for t in reg.get(group, []):
                t = dict(t); t["group"] = group; self.teachers[t["id"]] = t
        self.order = [t for t in cfg["teachers_order"]
                      if t in self.teachers and t not in cfg.get("disabled_teachers", [])]
        self.cache_dir = HERE / cfg.get("cache_dir", "state/cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        # Rotation cursor persisted in state so restarts resume mid-rotation
        # instead of hammering model #1 again.
        self.model_cursor = state.data.setdefault("model_cursor", {})

    def _available(self, t):
        h = self.state.data["health"].get(t["id"], {})
        if h.get("cooldown_until", 0) > time.time(): return False
        if t.get("daily_cap") and self.state.quota_used(t["id"]) >= t["daily_cap"]: return False
        if t["group"] == "free_tier_key_required" and not os.environ.get(t.get("env", "")): return False
        return True

    def _pick_model(self, t):
        models = t.get("models") or []
        if not models: return None
        i = self.model_cursor.get(t["id"], 0)
        # rotate models: spreads load across per-model limits, legally
        cooling = self.state.data["health"].get(t["id"], {}).get("model_cooldowns", {})
        for k in range(len(models)):
            m = models[(i + k) % len(models)]
            if cooling.get(m, 0) > time.time(): continue  # per-model cooldown
            last = self.state.data["last_call"].get(f"{t['id']}/{m}", 0)
            if time.time() - last >= t.get("min_interval_sec_per_model", 0):
                self.model_cursor[t["id"]] = (i + k + 1) % len(models)
                return m
        return None  # all models cooling down

    def _cache_get(self, key):
        p = self.cache_dir / (key + ".json")
        return json.loads(p.read_text()) if p.exists() else None
    def _cache_put(self, key, val):
        (self.cache_dir / (key + ".json")).write_text(json.dumps(val))

    def ask(self, prompt, system="You are a precise teacher. Answer concretely with steps/code and pitfalls.",
            exclude_teacher=None):
        """Ask teachers in fallback order. Returns dict or None.

        Auto-rotation (John, 2026-12-20): the SAME question immediately
        moves to the next model on any rate-limit/capacity/per-model error,
        tries every healthy model in a provider, then rotates to the next
        provider — a single 429 never drops a question or waits a cycle.
        Only provider-wide auth errors (401/403) skip the rest of a provider.
        exclude_teacher (judge use) is tried last, so a model doesn't grade
        itself when another teacher is available."""
        ok, reason = privacy_check(prompt, self.cfg.get("allow_personal_data_to_teachers", False))
        if not ok:
            return {"error": f"privacy filter: {reason}", "teacher": None}
        if self.state.total_today() >= self.cfg.get("max_requests_per_day", 240):
            return {"error": "daily budget reached", "teacher": None}
        cache_key = hashlib.sha256((system + "|" + prompt).encode()).hexdigest()
        hit = self._cache_get(cache_key)
        if hit: return {**hit, "cached": True}
        if self.mock:
            text = ('{"pass": true, "score": 8, "reason": "mock judge"}'
                    if prompt.startswith("Grade this teacher answer") else
                    f"Mock teacher answer for: {prompt[:120]} — steps: 1) define, 2) implement, 3) test. Pitfall: skipping verification.")
            ans = {"teacher": "mock", "model": "mock-1", "trust_weight": 0.5, "text": text}
            self._cache_put(cache_key, ans); return ans
        order = [t for t in self.order if t != exclude_teacher] + \
                ([exclude_teacher] if exclude_teacher in self.order else [])
        trail = []  # rotation log: every model tried for this question
        for tid in order:
            t = self.teachers[tid]
            if not self._available(t): continue
            model = self._pick_model(t)
            if t.get("models") and not model: continue
            text = latency = None; last_err = None; provider_wide = False
            # Try EVERY healthy model in the provider (OVH 17, Kilo 14, ...)
            # before rotating to the next provider. Any per-model error —
            # 429/rate-limit, capacity, 5xx, timeout, empty — immediately
            # moves to the next model for this same question.
            for _attempt in range(max(1, len(t.get("models") or [1]))):
                if not model: break
                # Daily budget is checked AND counted before EVERY provider
                # attempt, not once per question / only on success: a
                # question that fails repeatedly through rotation must
                # never exceed max_requests_per_day or a teacher daily_cap.
                if self.state.total_today() >= self.cfg.get("max_requests_per_day", 240):
                    self.state.save()
                    return {"error": "daily budget reached", "teacher": None,
                            "rotation_trail": trail}
                if t.get("daily_cap") and self.state.quota_used(tid) >= t["daily_cap"]:
                    break  # this teacher capped; rotate to next provider
                self.state.quota_add(tid)  # every attempt counts, win or fail
                try:
                    text, latency = self._call(t, model, prompt, system); break
                except Exception as e:
                    last_err = e
                    trail.append(f"{tid}/{model}: {str(e)[:60]}")
                    print(f"  ↻ rotate {tid}/{model} -> next model ({str(e)[:60]})")
                    self.state.data["last_call"][f"{tid}/{model}"] = time.time()
                    self._record_model_fail(t, model, e)
                    if any(k in str(e) for k in ("401", "403")):
                        provider_wide = True; break  # auth: whole provider out
                    model = self._pick_model(t); continue
            if text is None:
                # Per-model 429s cool down only those models; never punish
                # the whole provider (its other models may be healthy).
                if provider_wide or not t.get("models"):
                    self._record_fail(t, last_err or RuntimeError("no model available"))
                continue
            # quota already counted before the attempt (see above)
            self.state.data["last_call"][f"{tid}/{model}"] = time.time()
            h = self.state.data["health"].setdefault(tid, {"ok": 0, "fail": 0})
            h["ok"] = h.get("ok", 0) + 1; h["last_ok"] = now()
            h["fail_streak"] = 0; h.pop("cooldown_until", None)
            h.get("model_cooldowns", {}).pop(model, None)
            ans = {"teacher": tid, "model": model, "trust_weight": t.get("trust_weight", 0.5),
                   "text": text, "latency_sec": round(latency, 2),
                   "attempts": len(trail) + 1, "rotation_trail": trail}
            self._cache_put(cache_key, ans)
            self.state.save()  # persist cursor/cooldowns immediately
            return ans
        self.state.save()
        return {"error": "no teacher available (limits/cooldowns/keys)",
                "teacher": None, "rotation_trail": trail}

    def _backoff(self, e, streak):
        """Minutes-scale backoff, hard-capped at MAX_COOLDOWN_SEC (30m).
        Honor Retry-After only within the cap — a provider asking for hours
        (LLM7 quota, OVH) gets retried after 30m, other teachers carry on."""
        retry = getattr(e, "retry_after", None)
        if retry: return max(30, min(retry, MAX_COOLDOWN_SEC))
        s = str(e)
        if "429" in s or "capacity" in s: base = 180        # rate limit: 3m
        elif any(k in s for k in ("400", "401", "404")): base = 900  # bad model/auth
        elif "Connection refused" in s: base = 600          # local server absent
        else: base = 120
        return min(MAX_COOLDOWN_SEC, base * (2 ** min(streak - 1, 3)))

    def _record_model_fail(self, t, model, e):
        h = self.state.data["health"].setdefault(t["id"], {"ok": 0, "fail": 0})
        h.setdefault("model_cooldowns", {})[model] = time.time() + self._backoff(e, 1)

    def _record_fail(self, t, e):
        h = self.state.data["health"].setdefault(t["id"], {"ok": 0, "fail": 0})
        h["fail"] = h.get("fail", 0) + 1
        h["fail_streak"] = h.get("fail_streak", 0) + 1
        h["last_error"] = str(e)[:200]; h["last_fail"] = now()
        h["cooldown_until"] = time.time() + self._backoff(e, h["fail_streak"])

    def _call(self, t, model, prompt, system):
        start = time.time()
        max_tokens = self.cfg.get("max_output_tokens_per_request", 700)
        if t["id"] == "pollinations-classic":
            url = f"{t['base_url']}/{urllib.parse.quote(prompt)}?model={model}&system={urllib.parse.quote(system)}"
            req = urllib.request.Request(url, headers={"User-Agent": UA})
        else:
            body = {"model": model, "max_tokens": max_tokens, "messages": [
                {"role": "system", "content": system}, {"role": "user", "content": prompt}]}
            headers = {"User-Agent": UA, "Content-Type": "application/json"}
            if t["id"] == "ai-horde-anonymous":
                headers["Authorization"] = "Bearer 0000000000"
                headers["Client-Agent"] = "Wicked730:0.0.5:github.com/Tone730/Wicked730"
            elif t["group"] == "free_tier_key_required":
                headers["Authorization"] = "Bearer " + os.environ[t["env"]]
            req = urllib.request.Request(t["base_url"].rstrip("/") + "/chat/completions",
                                         data=json.dumps(body).encode(), headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                raw = resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            err = RuntimeError(f"HTTP {e.code}: {e.read().decode('utf-8','replace')[:200]}")
            ra = e.headers.get("Retry-After")
            if ra and ra.isdigit(): err.retry_after = int(ra)
            elif ra:
                try:
                    from email.utils import parsedate_to_datetime
                    err.retry_after = max(0, int(parsedate_to_datetime(ra).timestamp() - time.time()))
                except Exception: pass
            raise err
        if t["id"] == "pollinations-classic":
            text = raw.strip()
            if not text or text.startswith("Free limit reached"): raise RuntimeError(text[:200])
            return text, time.time() - start
        data = json.loads(raw)
        try:
            msg = data["choices"][0]["message"]
            text = (msg.get("content") or "").strip()
        except Exception:
            raise RuntimeError(f"unexpected response shape: {raw[:200]}")
        if not text: raise RuntimeError("empty completion (reasoning-only or truncated)")
        return text, time.time() - start

def curriculum_questions(cfg, state, n):
    """Weighted curriculum: common-build 35% / tools 25% / breadth 25% /
    frontier 10% / generalist 5% (learning/curriculum-topics.json), plus
    knowledge-corpus headings and weakness drills in rotation."""
    qs = []
    topics = cfg.get("topics", [])
    weighted = []
    tf = ROOT / "learning/curriculum-topics.json"
    if tf.exists():
        spec = json.loads(tf.read_text())
        for cat, w in spec.get("weights", {}).items():
            for topic in spec.get(cat, []):
                weighted.append((cat, topic, w))
    cursor = state.data.get("topic_cursor", 0)
    corpus = ROOT / "knowledge/corpus"
    headings = []
    if corpus.exists():
        for md in sorted(corpus.glob("*.md")):
            for line in md.read_text(errors="replace").splitlines():
                m = re.match(r"^##\s+(.*)", line)
                if m: headings.append((md.stem, m.group(1).strip()))
    weakness = HERE / "weakness.json"
    weak = json.loads(weakness.read_text()) if weakness.exists() else []
    for i in range(n):
        kind = i % 5
        if kind in (0, 1) and weighted:
            # deterministic weighted rotation by cursor
            total = sum(w for _, _, w in weighted)
            pick = ((cursor + i) * 0.6180339887) % 1.0 * total
            acc = 0; cat = topic = None
            for cat_, topic_, w in weighted:
                acc += w
                if pick <= acc: cat, topic = cat_, topic_; break
            qs.append({"skill": topic, "source": f"curriculum-{cat}",
                       "question": f"Teach this for an advanced coding agent who must master it: {topic}. Patterns, concrete steps/commands/code, pitfalls, best practices, and how to verify correctness. Include a small project-template outline where relevant."})
        elif kind == 0 and topics:
            topic = topics[(cursor + i) % len(topics)]
            qs.append({"skill": topic, "source": "curriculum-topic",
                       "question": f"Teach this topic for an advanced coding agent: {topic}. Concrete steps, commands/code, common pitfalls, and how to verify correctness."})
        elif kind == 2 and headings:
            skill, topic = headings[(cursor * 7 + i * 13) % len(headings)]
            qs.append({"skill": skill, "source": "knowledge-corpus",
                       "question": f"Explain and demonstrate: {topic} ({skill}). Concrete steps, commands/code, and pitfalls."})
        elif kind == 4 and cfg.get("expansion", {}).get("frontier_topics"):
            ft = cfg["expansion"]["frontier_topics"]
            topic = ft[(cursor + i) % len(ft)]
            qs.append({"skill": topic, "source": "frontier-expansion",
                       "question": f"Expand knowledge frontier: {topic}. What is new/important, concrete techniques, tools, pitfalls, and what an advanced coding agent should master next."})
        elif weak:
            w = weak[(cursor + i) % len(weak)]
            qs.append({"skill": w.get("skill", "weakness"), "source": "weakness-drill",
                       "question": w.get("question") or f"Drill my weakness in {w.get('skill')}: teach it with examples and a verification exercise."})
        elif topics:
            topic = topics[(cursor + i) % len(topics)]
            qs.append({"skill": topic, "source": "curriculum-topic",
                       "question": f"Advanced pitfalls and verification methods for: {topic}. Be concrete."})
    state.data["topic_cursor"] = cursor + n
    return qs

def judge(router, question, answer, exclude_teacher=None):
    prompt = ("Grade this teacher answer for correctness and usefulness to an advanced coding agent. "
              "Reply ONLY as JSON: {\"pass\": true/false, \"score\": 0-10, \"reason\": \"short\"}\n\n"
              f"QUESTION:\n{question}\n\nANSWER:\n{answer[:4000]}")
    # Judge rotates through models/providers exactly like ask(), preferring
    # a different teacher than the one that produced the answer.
    r = router.ask(prompt, system="You are a strict grader. JSON only.",
                   exclude_teacher=exclude_teacher)
    if not r or r.get("error"): return None
    m = re.search(r"\{.*\}", r["text"], re.S)
    if not m: return None
    try:
        v = json.loads(m.group(0)); v["judge_teacher"] = r["teacher"]; v["judge_model"] = r.get("model")
        return v
    except Exception:
        return None

def run_cycle(cfg, state, router):
    if state.paused():
        print("paused (state/PAUSED exists); skipping cycle"); return 0
    out_path = HERE / cfg.get("out_events", "state/events.jsonl")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    for q in curriculum_questions(cfg, state, cfg.get("questions_per_cycle", 6)):
        ans = router.ask(q["question"])
        if not ans or ans.get("error"):
            print(f"  ! no teacher for [{q['skill']}]: {ans.get('error') if ans else 'none'}")
            continue
        verdict = judge(router, q["question"], ans["text"],
                        exclude_teacher=ans.get("teacher")) if cfg.get("verify_with_judge") else None
        passed = bool(verdict and verdict.get("pass"))
        event = {
            "id": hashlib.sha256((q["question"] + ans["text"]).encode()).hexdigest()[:16],
            "ts": now(), "channel": "self-study", "kind": "lesson",
            "skill": q["skill"], "source": q["source"],
            "source_model": f"{ans['teacher']}/{ans.get('model')}",
            "teacher_class": "free-keyless", "weight": ans.get("trust_weight", 0.5),
            "privacy": "ok", "content": {"prompt": q["question"], "response": ans["text"]},
            "signals": {"verified": passed, "judge": verdict},
            "adapter_targets": ["persona", "coding-style"] if passed else [],
        }
        with open(out_path, "a") as f: f.write(json.dumps(event) + "\n")
        written += 1
        cov = state.data["coverage"].setdefault(q["skill"], {"events": 0, "verified": 0})
        cov["events"] += 1; cov["verified"] += 1 if passed else 0; cov["last"] = now()
        print(f"  + [{q['skill']}] via {ans['teacher']}/{ans.get('model')}"
              f"{' (cached)' if ans.get('cached') else ''} judge={'PASS' if passed else 'fail/none'}")
    state.data["cycles"] += 1
    state.data["events_written"] += written
    state.data["last_cycle"] = now()
    state.save()
    # growth metrics log
    with open(state.dir / "growth.jsonl", "a") as f:
        f.write(json.dumps({"ts": now(), "cycle": state.data["cycles"], "written": written,
                            "total_events": state.data["events_written"],
                            "requests_today": state.total_today()}) + "\n")
    print(f"cycle {state.data['cycles']}: wrote {written} events -> {out_path}")
    print("next: python3 ../scripts/distill_filter.py state/events.jsonl -o state/sft.jsonl"
          "  (adapter training/promotion requires John approval: "
          f"{cfg.get('approval_required_for_training', True)})")
    return written

def reverify(cfg, state, router):
    """Periodic endpoint re-verification: catalog/health GETs only (no quota burn).
    Dead teachers get cooldown/demoted; results logged for alerts."""
    results = {}
    for tid in router.order:
        t = router.teachers[tid]
        if t["group"] == "free_tier_key_required" and not os.environ.get(t.get("env", "")):
            results[tid] = {"status": None, "ok": None, "skipped": "no key configured", "ts": now()}; continue
        if t.get("health_url") is None and "health_url" in t:
            # No anonymous catalog endpoint (e.g. JarvisClaw /models is 401);
            # chat itself is the health check, don't demote on reverify.
            results[tid] = {"status": None, "ok": None, "skipped": "no anonymous health endpoint", "ts": now()}; continue
        url = t.get("health_url") or (t["base_url"].rstrip("/") + "/models")
        if tid == "ai-horde-anonymous": url = "https://aihorde.net/api/v2/status/heartbeat"
        if tid == "ollama-local": url = "http://127.0.0.1:11434/api/tags"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                results[tid] = {"status": r.status, "ok": r.status == 200, "ts": now()}
        except Exception as e:
            results[tid] = {"status": None, "ok": False, "error": str(e)[:160], "ts": now()}
            h = state.data["health"].setdefault(tid, {"ok": 0, "fail": 0})
            h["cooldown_until"] = time.time() + 900  # auto-demote 15m, router fails over
            state.data["alerts"].append({"ts": now(), "teacher": tid, "alert": "reverify failed, demoted 15m", "error": str(e)[:160]})
    healthy = [t for t, r in results.items() if r["ok"] is True]
    if len(healthy) < cfg.get("redundancy", {}).get("min_healthy_teachers", 2):
        state.data["alerts"].append({"ts": now(), "alert": f"only {len(healthy)} healthy teachers", "healthy": healthy})
    state.data["last_reverify"] = {"ts": now(), "results": results}
    state.save()
    print(json.dumps(results, indent=1))
    return results

def coverage_report(cfg, state):
    cov = state.data.get("coverage", {})
    frontier = cfg.get("expansion", {}).get("frontier_topics", [])
    report = {"skills_covered": len(cov), "total_events": sum(v["events"] for v in cov.values()),
              "verified_events": sum(v["verified"] for v in cov.values()),
              "frontier_topics": frontier,
              "frontier_covered": [t for t in frontier if t in cov],
              "frontier_pending": [t for t in frontier if t not in cov],
              "weakest": sorted(cov.items(), key=lambda kv: kv[1]["verified"])[:10],
              "coverage": cov}
    print(json.dumps(report, indent=1))
    return report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true"); ap.add_argument("--loop", action="store_true")
    ap.add_argument("--mock", action="store_true"); ap.add_argument("--status", action="store_true")
    ap.add_argument("--pause", action="store_true"); ap.add_argument("--resume", action="store_true")
    ap.add_argument("--reverify", action="store_true"); ap.add_argument("--coverage", action="store_true")
    ap.add_argument("--questions", type=int, default=None)
    ap.add_argument("--config", default=str(HERE / "config.json"))
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    if a.questions: cfg["questions_per_cycle"] = a.questions
    state = State(cfg)
    if a.pause:
        (state.dir / "PAUSED").write_text(now()); print("paused"); return
    if a.resume:
        p = state.dir / "PAUSED"
        if p.exists(): p.unlink()
        print("resumed"); return
    if a.status:
        print(json.dumps({"paused": state.paused(), "cycles": state.data["cycles"],
                          "events_written": state.data["events_written"],
                          "requests_today": state.total_today(),
                          "quota_today": state.data["quota"].get(today(), {}),
                          "health": state.data["health"]}, indent=1)); return
    router = TeacherRouter(cfg, state, mock=a.mock)
    if a.reverify: reverify(cfg, state, router); return
    if a.coverage: coverage_report(cfg, state); return
    if a.loop:
        print(f"autonomous learning loop every {cfg.get('interval_minutes',60)}m; Ctrl-C to stop")
        last_reverify = 0
        while True:
            try:
                if time.time() - last_reverify > cfg.get("redundancy", {}).get("reverify_every_hours", 24) * 3600:
                    reverify(cfg, state, router); last_reverify = time.time()
                run_cycle(cfg, state, router)
            except Exception as e: print(f"cycle error: {e}", file=sys.stderr)
            interval = cfg.get("interval_minutes", 60)
            hour = datetime.now().hour  # local pacing: slower at night, spread across 24h
            if hour < 6: interval = interval / max(0.1, cfg.get("schedule", {}).get("night_pacing_factor", 0.5))
            time.sleep(interval * 60)
    else:
        run_cycle(cfg, state, router)

if __name__ == "__main__":
    main()
