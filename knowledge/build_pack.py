#!/usr/bin/env python3
"""Chunk knowledge-pack corpus into dist/chunks.jsonl for embedding/RAG.

Usage: python3 build_pack.py [--manifest manifest.json] [--out dist/chunks.jsonl]
Stdlib only. Embedding is the host's job (AbyssCode/vault); this emits the
shared chunk format so any embedder (nomic-embed-text, bge-m3, ...) can index it.
"""
import argparse, hashlib, json, re
from pathlib import Path

def chunk_markdown(text, max_chars=2048, overlap=256):
    """Split on headings, then pack paragraphs into ~max_chars chunks."""
    sections, heading_path, buf = [], [], []
    def flush():
        if buf:
            sections.append((list(heading_path), "\n".join(buf).strip())); buf.clear()
    for line in text.splitlines():
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            flush()
            level = len(m.group(1))
            heading_path[:] = heading_path[: level - 1] + [m.group(2).strip()]
        else:
            buf.append(line)
    flush()
    chunks = []
    for path, body in sections:
        if not body:
            continue
        start = 0
        while start < len(body):
            piece = body[start : start + max_chars]
            chunks.append((path, piece.strip()))
            if start + max_chars >= len(body):
                break
            start += max_chars - overlap
    return chunks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=str(Path(__file__).parent / "manifest.json"))
    ap.add_argument("--out", default=str(Path(__file__).parent / "dist" / "chunks.jsonl"))
    args = ap.parse_args()
    manifest = json.loads(Path(args.manifest).read_text())
    base = Path(args.manifest).parent
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with out.open("w") as f:
        for pack in manifest["packs"]:
            text = (base / pack["file"]).read_text()
            for path, piece in chunk_markdown(text):
                cid = hashlib.sha256(f"{pack['id']}|{'>'.join(path)}|{piece[:128]}".encode()).hexdigest()[:16]
                f.write(json.dumps({
                    "id": cid, "pack": pack["id"], "title": pack["title"],
                    "heading_path": path, "text": piece,
                    "tokens_est": max(1, len(piece) // 4),
                    "tags": pack.get("task_types", []),
                }) + "\n")
                n += 1
    print(f"wrote {n} chunks -> {out}")

if __name__ == "__main__":
    main()
