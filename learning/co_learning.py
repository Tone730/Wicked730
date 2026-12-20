#!/usr/bin/env python3
"""Wicked730 family co-learning: together -> specialize -> teach back.

Standalone stdlib. Mock mode (default) simulates a council cycle with
deterministic scoring so the pipeline is testable without a GPU.
Live mode calls local Ollama only (peer teaching never leaves the
machine); external teacher calls stay with learning/autonomous/daemon.py
and its privacy filter. Training/promotion require Rafael approval;
this script only produces events/datasets and gate reports.

Usage:
  python3 learning/co_learning.py --mock [--questions N] [--out DIR]
  python3 learning/co_learning.py --plan
  python3 learning/co_learning.py --teach-back TEACHER STUDENT --out DIR
  python3 learning/co_learning.py --gate before.json after.json
"""
import argparse, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAMILY = os.path.join(ROOT, "family", "family.json")
CONFIG = os.path.join(ROOT, "family", "co-learning.json")

QUESTIONS = [
    ("core", "Explain DNS resolution end to end and two failure modes."),
    ("coding", "Write retry-with-backoff in TypeScript with a test."),
    ("reasoning", "Prioritize CVE-A (CVSS 9.8, EPSS 0.02) vs CVE-B (CVSS 7.5, EPSS 0.85, KEV)."),
    ("vision", "Describe a screenshot layout and flag unreadable text."),
    ("research", "Verify a model license claim: name the source that settles it."),
    ("tools", "Emit one valid JSON tool call for a weather lookup."),
]
# specialty affinity used by mock scoring (deterministic, illustrative)
AFFINITY = {
    "wicked730": {"coding": 9, "tools": 9, "core": 7, "reasoning": 6, "research": 6, "vision": 3},
    "wicked730-deep": {"reasoning": 9, "research": 9, "core": 7, "coding": 6, "tools": 5, "vision": 3},
    "wicked730-vision": {"vision": 9, "core": 7, "research": 6, "coding": 5, "tools": 5, "reasoning": 6},
}

def load(path):
    with open(path) as f:
        return json.load(f)

def mock_answer(model, topic, q):
    seed = int(hashlib.sha256(f"{model}|{q}".encode()).hexdigest()[:4], 16)
    score = AFFINITY[model][topic] + (seed % 3) - 1  # 2..10
    return {"model": model, "topic": topic, "question": q,
            "answer": f"[mock {model} answer on {topic}]", "score": max(0, min(10, score))}

def council(models, n):
    events, sft, prefs = [], [], []
    for topic, q in QUESTIONS[:n]:
        answers = [mock_answer(m, topic, q) for m in models]
        # cross-judging: each model grades peers; mock judge = peer mean
        for a in answers:
            peers = [x["score"] for x in answers if x["model"] != a["model"]]
            a["cross_judge"] = round(sum(peers) / len(peers), 2)
        ranked = sorted(answers, key=lambda a: a["score"], reverse=True)
        winner, losers = ranked[0], ranked[1:]
        events.append({"kind": "council", "topic": topic, "question": q,
                       "answers": answers, "winner": winner["model"],
                       "evidence_order": "tests > docs > Rafael > judge"})
        sft.append({"source_model": winner["model"], "topic": topic,
                    "prompt": q, "completion": winner["answer"]})
        for lo in losers:
            prefs.append({"topic": topic, "prompt": q,
                          "chosen_model": winner["model"], "rejected_model": lo["model"]})
    return events, sft, prefs

def teach_back(teacher, student, fam):
    t = next(m for m in fam["models"] if m["id"] == teacher)
    pack = []
    for skill in t["peer_teaches"]:
        pack.append({"teacher": teacher, "student": student, "skill": skill,
                     "lesson": f"[mock lesson: {skill} distilled by {teacher}]",
                     "worked_example": f"[mock worked example: {skill}]",
                     "failure_case": f"[mock common failure in {skill} + fix]",
                     "quiz": {"q": f"Apply {skill} to a new case.",
                              "verified_answer": "[mock verified answer]"}})
    return pack

def gate(before, after, cfg):
    g = next(p for p in cfg["phases"] if p["id"] == "teach-back")["exit_gate"]
    checks = {
        "student_specialty_improved": after["teacher_specialty"] - before["teacher_specialty"]
            >= g["student_specialty_improvement_min_points"],
        "own_specialty_held": before["own_specialty"] - after["own_specialty"]
            <= g["own_specialty_regression_max_points"],
        "shared_core_held": before["shared_core"] - after["shared_core"]
            <= g["shared_core_regression_max_points"],
    }
    return {"pass": all(checks.values()), "checks": checks,
            "on_fail": g["on_fail"] if not all(checks.values()) else None}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--questions", type=int, default=6)
    ap.add_argument("--teach-back", nargs=2, metavar=("TEACHER", "STUDENT"))
    ap.add_argument("--gate", nargs=2, metavar=("BEFORE", "AFTER"))
    ap.add_argument("--out", default=os.path.join(ROOT, "learning", "co-learning-state"))
    a = ap.parse_args()
    fam, cfg = load(FAMILY), load(CONFIG)
    models = [m["id"] for m in fam["models"]]
    if a.plan:
        for p in cfg["phases"]:
            print(f"{p['name']}: {p['mode']} | gate: {p['exit_gate']}")
        print("loop:", cfg["loop"]); return
    os.makedirs(a.out, exist_ok=True)
    if a.teach_back:
        pack = teach_back(a.teach_back[0], a.teach_back[1], fam)
        path = os.path.join(a.out, f"teachback-{a.teach_back[0]}-to-{a.teach_back[1]}.jsonl")
        with open(path, "w") as f:
            for row in pack: f.write(json.dumps(row) + "\n")
        print(f"teach-back pack: {len(pack)} lessons -> {path}"); return
    if a.gate:
        print(json.dumps(gate(load(a.gate[0]), load(a.gate[1]), cfg), indent=1)); return
    # default + --mock: council cycle
    events, sft, prefs = council(models, a.questions)
    for name, rows in [("council-events.jsonl", events), ("shared-sft.jsonl", sft),
                       ("preference-pairs.jsonl", prefs)]:
        with open(os.path.join(a.out, name), "w") as f:
            for r in rows: f.write(json.dumps(r) + "\n")
    wins = {}
    for e in events: wins[e["winner"]] = wins.get(e["winner"], 0) + 1
    print(f"mock council: {len(events)} questions, wins={wins}, "
          f"sft={len(sft)}, prefs={len(prefs)} -> {a.out}")
    print("live mode: local Ollama peer teaching; training/promotion need Rafael approval")

if __name__ == "__main__":
    main()
