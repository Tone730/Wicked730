#!/usr/bin/env python3
"""Version a dataset build: manifest + replay buffer selection.

Usage: python3 dataset_version.py sft.jsonl --version v0.1 --out data/exports/
Writes data/exports/manifest-<version>.json pinning base, adapters, pack and
prompt versions, counts, and content hash; writes replay.jsonl (top-weighted
10% kept for every future refresh vs forgetting).
"""
import argparse, hashlib, json
from collections import Counter
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("input")
    ap.add_argument("--version", required=True); ap.add_argument("--out", default="data/exports")
    ap.add_argument("--replay-ratio", type=float, default=0.10)
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(a.input) if l.strip()]
    digest = hashlib.sha256(Path(a.input).read_bytes()).hexdigest()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    replay = sorted(rows, key=lambda r: r.get("weight", 1.0), reverse=True)[: max(1, int(len(rows) * a.replay_ratio))]
    (out / "replay.jsonl").write_text("".join(json.dumps(r) + "\n" for r in replay))
    manifest = {"version": a.version, "dataset_sha256": digest, "examples": len(rows),
                "replay_examples": len(replay),
                "by_adapter": dict(Counter(t for r in rows for t in r.get("adapter_targets", []))),
                "by_source_model": dict(Counter(str(r.get("source_model")) for r in rows)),
                "pins": {"base": "huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated",
                         "adapters": ["persona", "coding-style", "security", "tool-calling"],
                         "knowledge_packs": "knowledge/manifest.json",
                         "prompt": "persona/system-prompt-v2.txt"}}
    (out / f"manifest-{a.version}.json").write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
