#!/usr/bin/env python3
"""Upload Wicked730 artifacts to Hugging Face. DRY-RUN by default.

Usage:
  python3 hf_upload.py --dir wicked730-gguf --repo Tone730/Wicked730
  HF_TOKEN=... python3 hf_upload.py --dir wicked730-gguf --execute

Requires huggingface_hub only when --execute. Never prints the token.
"""
import argparse, hashlib, os, sys
from pathlib import Path

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="artifact directory")
    ap.add_argument("--repo", default="Tone730/Wicked730")
    ap.add_argument("--execute", action="store_true", help="actually upload")
    args = ap.parse_args()
    root = Path(args.dir)
    if not root.is_dir():
        sys.exit(f"not a directory: {root}")
    files = sorted(p for p in root.rglob("*") if p.is_file())
    if not files:
        sys.exit("no files to upload")
    print(f"repo: {args.repo}  files: {len(files)}")
    for p in files:
        print(f"  {p.relative_to(root)}  {p.stat().st_size/1e9:.2f} GB  sha256:{sha256(p)[:16]}...")
    if not args.execute:
        print("DRY RUN — nothing uploaded. Add --execute with HF_TOKEN set to publish.")
        return
    token = os.environ.get("HF_TOKEN")
    if not token:
        sys.exit("HF_TOKEN env var required for --execute")
    from huggingface_hub import HfApi  # imported lazily, execute-only
    api = HfApi(token=token)
    api.create_repo(args.repo, exist_ok=True)
    api.upload_folder(folder_path=str(root), repo_id=args.repo)
    print(f"uploaded {len(files)} files to https://huggingface.co/{args.repo}")

if __name__ == "__main__":
    main()
