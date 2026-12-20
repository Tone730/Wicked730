#!/usr/bin/env python3
"""Build self-study question tasks from knowledge corpus headings.

Usage: python3 self_study.py [--corpus ../../knowledge/corpus] [--out tasks.jsonl]
Stdlib only. Each task asks Wicked730 to answer cold; answer_key_ref points
at the source section for grading (see learning/self-teaching.md).
"""
import argparse, json, re
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    here = Path(__file__).parent
    ap.add_argument("--corpus", default=str(here / "../../knowledge/corpus"))
    ap.add_argument("--out", default=str(here / "self-study-tasks.jsonl"))
    args = ap.parse_args()
    tasks = []
    for md in sorted(Path(args.corpus).glob("*.md")):
        skill = md.stem
        for line in md.read_text().splitlines():
            m = re.match(r"^##\s+(.*)", line)
            if m:
                topic = m.group(1).strip()
                tasks.append({
                    "channel": "self-study", "kind": "lesson", "skill": skill,
                    "question": f"Explain and demonstrate: {topic} ({skill}). "
                                "Concrete steps, commands/code, and pitfalls.",
                    "answer_key_ref": f"{md.name}#{topic}",
                    "level": 2,
                })
    with open(args.out, "w") as f:
        for t in tasks:
            f.write(json.dumps(t) + "\n")
    print(f"wrote {len(tasks)} self-study tasks -> {args.out}")

if __name__ == "__main__":
    main()
