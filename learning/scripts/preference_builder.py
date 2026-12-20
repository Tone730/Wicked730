#!/usr/bin/env python3
"""Build DPO/ORPO preference pairs from feedback/correction/council events.

Sources: correction (fixed vs original), council-winner (winner vs losers),
thumbs (up vs down on same prompt), teacher-vs-wicked730, test-pass-vs-fail.
Verified outcomes weigh 3x, Rafael acceptance 2x, thumbs 1x.

Usage: python3 preference_builder.py events.jsonl -o pairs.jsonl
"""
import argparse, json, sys
from collections import defaultdict

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("input"); ap.add_argument("-o", "--out", default="-")
    a = ap.parse_args()
    out = sys.stdout if a.out == "-" else open(a.out, "w")
    by_prompt = defaultdict(list); n = 0
    for line in open(a.input):
        if not line.strip(): continue
        ev = json.loads(line); c, s = ev.get("content", {}), ev.get("signals", {})
        if c.get("chosen") and c.get("rejected"):
            src = "council-winner" if ev.get("channel") == "council" else \
                  "correction" if s.get("corrected") else "teacher-vs-wicked730"
            w = 3.0 if s.get("verified") or s.get("tests_passed") else 2.0 if s.get("accepted") else 1.0
            out.write(json.dumps({"prompt": c.get("prompt", ""), "chosen": c["chosen"],
                                  "rejected": c["rejected"], "source": src,
                                  "weight": w, "ts": ev.get("ts")}) + "\n"); n += 1
        elif c.get("prompt") and c.get("response") and s.get("thumbs"):
            by_prompt[c["prompt"]].append((s["thumbs"], c["response"], ev.get("ts")))
    for prompt, rs in by_prompt.items():
        ups = [r for t, r, _ in rs if t == "up"]; downs = [r for t, r, _ in rs if t == "down"]
        for u in ups:
            for d in downs:
                out.write(json.dumps({"prompt": prompt, "chosen": u, "rejected": d,
                                      "source": "thumbs", "weight": 1.0, "ts": None}) + "\n"); n += 1
    print(f"wrote {n} preference pairs", file=sys.stderr)

if __name__ == "__main__":
    main()
