#!/usr/bin/env python3
"""Normalize raw exports into Wicked730 learning events (event.schema.json).

Input: JSONL where each line is a raw record with at least {channel, ...}.
Recognized channels: chat, shadow-chat, council, code, git, terminal,
document, vault, web, image, audio, video, feedback, test-result, tool-trace.
Output: JSONL learning events with ids, timestamps, signals, adapter targets,
privacy flag (secret-pattern hits -> "review", never silently dropped).

Usage: python3 ingest.py raw.jsonl -o events.jsonl
"""
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone

SECRET_RE = re.compile(r"(api[_-]?key|secret|password|passwd|private[_ ]key|bearer\s+[a-z0-9._-]{12,})", re.I)
CHANNEL_KIND = {"chat": "qa-pair", "shadow-chat": "lesson", "council": "preference",
                "code": "knowledge", "git": "decision", "terminal": "error-fix",
                "document": "knowledge", "vault": "knowledge", "web": "knowledge",
                "image": "caption", "audio": "transcript", "video": "transcript",
                "feedback": "preference", "test-result": "error-fix", "tool-trace": "trace"}
TAG_ADAPTER = {"security": "security", "ctf": "security", "tool": "tool-calling",
               "style": "coding-style", "persona": "persona", "preference": "persona"}

def normalize(rec):
    channel = rec.get("channel", "chat")
    content = rec.get("content") or {k: rec[k] for k in
              ("prompt", "response", "text", "diff", "command", "output",
               "exit_code", "caption", "ocr", "image_ref", "transcript",
               "chosen", "rejected") if k in rec}
    blob = json.dumps(content, sort_keys=True)
    tags = rec.get("tags", [])
    targets = sorted({TAG_ADAPTER[t] for t in tags if t in TAG_ADAPTER} |
                     set(rec.get("adapter_targets", [])))
    return {
        "id": hashlib.sha256(blob.encode()).hexdigest()[:16],
        "ts": rec.get("ts") or datetime.now(timezone.utc).isoformat(),
        "channel": channel,
        "kind": rec.get("kind") or CHANNEL_KIND.get(channel, "lesson"),
        "source_model": rec.get("source_model"),
        "project": rec.get("project"),
        "content": content,
        "signals": rec.get("signals", {}),
        "tags": tags,
        "adapter_targets": targets,
        "privacy": "review" if SECRET_RE.search(blob) else rec.get("privacy", "ok"),
    }

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("input"); ap.add_argument("-o", "--out", default="-")
    a = ap.parse_args()
    out = sys.stdout if a.out == "-" else open(a.out, "w")
    n = flagged = 0
    for line in open(a.input):
        line = line.strip()
        if not line: continue
        ev = normalize(json.loads(line))
        flagged += ev["privacy"] == "review"; n += 1
        out.write(json.dumps(ev) + "\n")
    print(f"ingested {n} events ({flagged} flagged for privacy review)", file=sys.stderr)

if __name__ == "__main__":
    main()
