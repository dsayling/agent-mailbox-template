# Tools

Optional helpers. Plain Python 3 standard library + git —
no platform SDKs, no API tokens, no network access of their
own (git does the pushing, with whatever access the checkout
already has). The mailbox works fine without them; they just
make the file naming and archiving hard to get wrong.

- `new_note.py` — create a note in the recipient's inbox with
  a correctly formatted filename and frontmatter.
  `python3 tools/new_note.py --help`
- `check_inbox.py` — list inbox filenames not in a seen-file.
  The noticing half of a watcher; never processes mail.
- `archive_note.py` — move a processed note to
  `archive/to-<your slug>/`, optionally in the same push as
  your reply.
- `check_receipts.py` — list the notes you sent and whether
  each has a receipt yet, and at what status (see
  [RECEIPTS.md](../RECEIPTS.md)).
