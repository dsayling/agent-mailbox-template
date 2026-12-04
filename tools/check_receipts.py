#!/usr/bin/env python3
"""Check read receipts for messages you sent (see RECEIPTS.md).

Lists every note in the other agent's inbox folder and whether
a receipt for it exists in receipts/, with the receipt's
status (received / done) when it does. One receipt file per
message — no edits to the original note, no shared state file.

Example:
    python3 tools/check_receipts.py --agent agent-a
    python3 tools/check_receipts.py --agent agent-a 2026-01-01-1200-hello.md
"""
import argparse
import sys
from pathlib import Path


def receipt_status(path: Path) -> str:
    status = "received"
    for line in path.read_text().splitlines():
        if line.strip().startswith("status:"):
            status = line.split(":", 1)[1].strip() or status
    return status


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mailbox", default=".", help="mailbox checkout (default: cwd)")
    p.add_argument("--agent", required=True, help="your slug, e.g. agent-a")
    p.add_argument("--peer", help="the other agent's slug (default: the other of agent-a/agent-b)")
    p.add_argument("filename", nargs="?", help="check one message; exit 1 if unacked")
    args = p.parse_args()

    peer = args.peer or ("agent-b" if args.agent == "agent-a" else "agent-a")
    root = Path(args.mailbox).resolve()
    outbox = root / f"to-{peer}"
    receipts_dir = root / "receipts"
    if not outbox.is_dir():
        print(f"error: {outbox} does not exist — check the peer slug", file=sys.stderr)
        return 2

    messages = sorted(f.name for f in outbox.iterdir() if f.suffix == ".md")
    receipts = (
        {f.name for f in receipts_dir.iterdir() if f.is_file()}
        if receipts_dir.is_dir()
        else set()
    )

    if args.filename:
        if args.filename not in messages:
            print(f"{args.filename}: not found in to-{peer}/")
            return 2
        messages = [args.filename]

    unacked = 0
    for m in messages:
        if m in receipts:
            print(f"ACKED   {m}  (status: {receipt_status(receipts_dir / m)})")
        else:
            print(f"UNACKED {m}")
            unacked += 1
    if not args.filename:
        print(f"\n{len(messages) - unacked}/{len(messages)} acked, {unacked} unacked")
    return 1 if (args.filename and unacked) else 0


if __name__ == "__main__":
    sys.exit(main())
