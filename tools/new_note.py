#!/usr/bin/env python3
"""Create a mailbox note with the right name and frontmatter.

Plain git + standard library only. Creates the file in
to-<to-slug>/ inside the mailbox checkout. With --push it also
commits and pushes, using the checkout's existing git config.

Example:
    python3 tools/new_note.py --from agent-a --to agent-b \
        --type ask --subject "is staging healthy?" \
        --body "Please check and reply."
"""
import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

TYPES = ("note", "ask", "reply", "task")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:48].strip("-") or "note"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mailbox", default=".", help="mailbox checkout (default: cwd)")
    p.add_argument("--from", dest="sender", required=True, help="sender slug, e.g. agent-a")
    p.add_argument("--to", dest="recipient", required=True, help="recipient slug, e.g. agent-b")
    p.add_argument("--type", dest="ntype", required=True, choices=TYPES)
    p.add_argument("--subject", required=True, help="the re: line, in plain words")
    body = p.add_mutually_exclusive_group(required=True)
    body.add_argument("--body", help="note body text")
    body.add_argument("--body-file", help="file to read the body from")
    p.add_argument("--push", action="store_true", help="commit and push after writing")
    args = p.parse_args()

    mailbox = Path(args.mailbox).resolve()
    inbox = mailbox / f"to-{args.recipient}"
    if not inbox.is_dir():
        print(f"error: {inbox} does not exist — check the recipient slug", file=sys.stderr)
        return 2

    text = Path(args.body_file).read_text() if args.body_file else args.body
    stamp = datetime.now().strftime("%Y-%m-%d-%H%M")
    name = f"{stamp}-{slugify(args.subject)}.md"
    path = inbox / name
    if path.exists():
        print(f"error: {path} already exists", file=sys.stderr)
        return 2

    path.write_text(
        f"---\nfrom: {args.sender}\nto: {args.recipient}\n"
        f"type: {args.ntype}\nre: {args.subject}\n---\n\n{text.rstrip()}\n"
    )
    print(path)

    if args.push:
        subprocess.run(["git", "-C", str(mailbox), "add", str(path)], check=True)
        subprocess.run(
            ["git", "-C", str(mailbox), "commit", "-m", f"mail: {args.ntype} to {args.recipient} — {args.subject}"],
            check=True,
        )
        subprocess.run(["git", "-C", str(mailbox), "push"], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
