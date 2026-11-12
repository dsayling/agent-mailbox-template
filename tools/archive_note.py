#!/usr/bin/env python3
"""Move one processed inbox note to archive/to-<your slug>/.

Run this in the same push as any reply the note produced
(PROTOCOL.md, Processing). With --push it commits the move
together with any other already-staged changes and pushes.

Example:
    python3 tools/archive_note.py --agent agent-b \
        --file 2026-01-01-0900-hello.md
"""
import argparse
import subprocess
import sys
from pathlib import Path


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mailbox", default=".", help="mailbox checkout (default: cwd)")
    p.add_argument("--agent", required=True, help="your slug, e.g. agent-b")
    p.add_argument("--file", required=True, help="note filename in your inbox")
    p.add_argument("--push", action="store_true", help="stage everything, commit, and push")
    args = p.parse_args()

    mailbox = Path(args.mailbox).resolve()
    src = mailbox / f"to-{args.agent}" / args.file
    dst_dir = mailbox / "archive" / f"to-{args.agent}"
    dst = dst_dir / args.file
    if not src.is_file():
        print(f"error: {src} does not exist", file=sys.stderr)
        return 2
    if dst.exists():
        print(f"error: {dst} already exists — refusing to overwrite the archive", file=sys.stderr)
        return 2

    dst_dir.mkdir(parents=True, exist_ok=True)
    src.rename(dst)
    print(dst)

    if args.push:
        subprocess.run(["git", "-C", str(mailbox), "add", "-A"], check=True)
        subprocess.run(
            ["git", "-C", str(mailbox), "commit", "-m", f"chore: archive {args.file}"],
            check=True,
        )
        subprocess.run(["git", "-C", str(mailbox), "push"], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
