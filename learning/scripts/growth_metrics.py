#!/usr/bin/env python3
"""Growth metrics from learning events (+ optional eval history JSON).

Usage: python3 growth_metrics.py events.jsonl [--eval-history eval/history.json]
Emits JSON for the AbyssCode growth dashboard: events per channel/kind,
signals (accepted/corrected/verified/thumbs), adapter-target counts,
source-model (teacher) counts, privacy flags, eval trend if provided.
"""
import argparse, json
from collections import Counter

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("input")
    ap.add_argument("--eval-history")
    a = ap.parse_args()
    events = [json.loads(l) for l in open(a.input) if l.strip()]
    sig = Counter()
    for ev in events:
        for k, v in ev.get("signals", {}).items():
            if v: sig[f"{k}={v}"] += 1
    metrics = {"events_total": len(events),
               "by_channel": dict(Counter(e["channel"] for e in events)),
               "by_kind": dict(Counter(e["kind"] for e in events)),
               "by_teacher_model": dict(Counter(str(e.get("source_model")) for e in events)),
               "by_adapter_target": dict(Counter(t for e in events for t in e.get("adapter_targets", []))),
               "signals": dict(sig),
               "privacy_review": sum(e.get("privacy") == "review" for e in events)}
    if a.eval_history:
        metrics["eval_history"] = json.loads(open(a.eval_history).read())
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
