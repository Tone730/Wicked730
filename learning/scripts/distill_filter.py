#!/usr/bin/env python3
"""Dedup + quality-filter learning events into SFT candidates.

Keeps: verified (tests passed) > accepted > corrected > plain, drops exact
and near duplicates (normalized-text hash + token-set Jaccard), drops
privacy=exclude, holds privacy=review unless --include-review.
Rejection-sampling keeper: events with signals.verified=true always kept
(they are generation candidates that passed verification).

Usage: python3 distill_filter.py events.jsonl -o sft.jsonl [--include-review]
Output rows: {prompt, response, source_model, weight, adapter_targets, event_id}
"""
import argparse, hashlib, json, re, sys

def norm(s): return re.sub(r"\s+", " ", (s or "").lower()).strip()
def tokens(s): return set(norm(s).split())
def weight(ev):
    s = ev.get("signals", {})
    return 3.0 if s.get("verified") or s.get("tests_passed") else \
           2.0 if s.get("accepted") or s.get("corrected") else \
           1.5 if s.get("thumbs") == "up" else 1.0

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("input"); ap.add_argument("-o", "--out", default="-")
    ap.add_argument("--include-review", action="store_true"); ap.add_argument("--jaccard", type=float, default=0.9)
    a = ap.parse_args()
    seen_hash, seen_tokens, kept, dropped = set(), [], 0, 0
    out = sys.stdout if a.out == "-" else open(a.out, "w")
    events = [json.loads(l) for l in open(a.input) if l.strip()]
    events.sort(key=weight, reverse=True)  # best copy of a duplicate wins
    for ev in events:
        if ev.get("privacy") == "exclude" or (ev.get("privacy") == "review" and not a.include_review):
            dropped += 1; continue
        c = ev.get("content", {})
        prompt = c.get("prompt") or c.get("command") or ""
        response = c.get("response") or c.get("text") or c.get("caption") or \
            c.get("transcript") or c.get("output") or ""
        if not response.strip():
            dropped += 1; continue
        h = hashlib.sha256(norm(prompt + "|" + response).encode()).hexdigest()
        toks = tokens(prompt + " " + response)
        if h in seen_hash or any(toks and len(toks & t) / max(1, len(toks | t)) >= a.jaccard for t in seen_tokens):
            dropped += 1; continue
        seen_hash.add(h); seen_tokens.append(toks); kept += 1
        out.write(json.dumps({"prompt": prompt, "response": response,
                              "source_model": ev.get("source_model"), "weight": weight(ev),
                              "adapter_targets": ev.get("adapter_targets", []),
                              "event_id": ev.get("id")}) + "\n")
    print(f"kept {kept}, dropped {dropped}", file=sys.stderr)

if __name__ == "__main__":
    main()
