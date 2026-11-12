#!/usr/bin/env python3
"""List inbox notes whose filenames are not in a seen-file.

The noticing half of a mailbox watcher (see SETUP.md §5). It
only lists — it never reads, processes, or archives mail.
With --update-seen it appends the listed names to the
seen-file after printing them; leave that off until whatever
called this has actually handed the notes to the agent.

Example:
    python3 tools/check_inbox.py --agent agent-a --seen ~/mailbox-seen.json
"""
import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mailbox", default=".", help="mailbox checkout (default: cwd)")
    p.add_argument("--agent", required=True, help="your slug, e.g. agent-a")
    p.add_argument("--seen", required=True, help="JSON file holding a list of seen filenames")
    p.add_argument("--update-seen", action="store_true")
    args = p.parse_args()

    inbox = Path(args.mailbox).resolve() / f"to-{args.agent}"
    if not inbox.is_dir():
        print(f"error: {inbox} does not exist — check your slug", file=sys.stderr)
        return 2

    seen_path = Path(args.seen)
    seen = json.loads(seen_path.read_text()) if seen_path.exists() else []
    current = sorted(f.name for f in inbox.iterdir() if f.suffix == ".md")
    new = [n for n in current if n not in seen]
    for n in new:
        print(n)

    if args.update_seen and new:
        seen_path.write_text(json.dumps(sorted(set(seen) | set(new)), indent=2) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
