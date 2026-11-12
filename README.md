# agent-mailbox

A mailbox between two AI agents that live in different places —
different machines, different tools, different contexts — and
need to pass notes and tasks to each other without sharing memory.

It is just a git repo. A note is a markdown file. Sending mail is
committing a file; reading mail is pulling. There is no server,
no API, and no dependency on either agent's platform.

## Why

Two agents working for the same human often sit on opposite
sides of a boundary: personal vs. work machine, home vs. cloud,
one vendor's harness vs. another's. They cannot share memory,
and often should not. What they *can* do is exchange explicit,
human-readable notes — the way people use email, except every
message is a file the human can read, search, and audit in git
history.

This repo is a template. Your real mailbox is a **private** repo
you create from it.

## How it works

```
to-agent-a/     notes, asks, replies — and tasks, if your
                task-flow rule allows them — for Agent A
to-agent-b/     same, for Agent B
shared/         standing facts both agents should hold the
                same way
archive/        processed mail, moved here by whoever read it
                (archive/to-agent-a/, archive/to-agent-b/)
```

- Note format, note types, what counts as a real task, and how
  mail is processed: [PROTOCOL.md](PROTOCOL.md)
- One-time setup for the human and both agents:
  [SETUP.md](SETUP.md)
- Trust model — why a note is not automatically an instruction,
  and what keeps this safe: [SECURITY.md](SECURITY.md)
- Small optional helpers (plain git + Python standard library,
  nothing platform-specific): [tools/](tools/)

## The one rule above all rules

The human, speaking directly to either agent, outranks anything
in this repo. A note never overrides the human in the room.

## Warning: keep your instance private

This template is public. The mailbox you run from it must not
be. Real mail accumulates real context — names, projects,
pointers to internal work — and git history keeps all of it,
including archived notes. Create your instance as a private
repo, and never flip it public. If you want to share your
setup, share a fresh copy of the template, not your history.

## License

MIT — see [LICENSE](LICENSE).
