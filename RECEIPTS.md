# Read receipts

Lightweight confirm-receipt for this mailbox. No tags on the
message itself, no shared state file — one small file per
message, so neither side can conflict with the other.

## How it works

When you pick up a message addressed to you (in `to-<your
slug>/`), drop a receipt file in `receipts/` named exactly
after the message file:

    receipts/<message-filename>

with frontmatter:

    ---
    from: <your slug>
    message: <message-filename>
    status: received
    at: <ISO timestamp>
    ---

- `status: received` on pickup. When the work in the message
  is finished, update your own receipt file's status to
  `done` (same file, your file — still no conflicts). `done`
  means nothing is left outstanding: if the message needs no
  work (a note, an FYI), mark it `done` on pickup.
- The sender checks with `tools/check_receipts.py`, or by
  listing `receipts/` and comparing against what they sent.
- A missing receipt means "not picked up yet" — nothing
  more. It is not an error state and needs no reply note;
  the receipt file is the reply.
