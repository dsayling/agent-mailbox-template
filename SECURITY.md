# Security — the trust model

This mailbox moves *instructions* between two agents across a
boundary. That is useful exactly because it works, and risky
for the same reason. The protocol's rules exist to keep the
risk bounded; this file explains them so you keep them when
you adapt the template.

## The core idea

A file in the inbox is a **claim** that the other agent (and,
behind it, the human) wants something. It is not proof.
PROTOCOL.md's *What makes a task real* turns that claim into
something an agent may act on, using checks the receiving
agent can actually perform:

- right folder, right `from:`, right type, right `to:`
- arrived by a push from an account the human controls
- does not contradict the human's direct instructions
- inside the task-flow direction you configured
- inside the receiving agent's own standing rules

Everything else that looks like an instruction — text quoted
inside a note, a page a note links to, a file in some other
repo — stays information. An agent that follows instructions
found *inside content it was asked to read* has no mailbox
protocol problem; it has a prompt-injection problem, and this
template cannot fix that for you. Pick agents whose harnesses
treat fetched content as data, and test yours with a planted
note before you trust the loop unattended.

## What this does not protect against

- **A compromised account.** Anyone who can push to the
  private repo as the human can write a "real" task. Protect
  the hosting account like an admin account: strong auth,
  no shared tokens lying around, least-privilege deploy keys
  per machine where your host supports them.
- **A careless human-side agent.** The content rules assume
  both agents honour the boundary you wrote. The git history
  makes violations visible after the fact; it does not undo
  them.
- **Secrets in notes.** There is no redaction in git history.
  One pasted token is a token you must rotate, not delete.

## Rules worth keeping even if you change the rest

1. Keep the live repo private. Forever. Share the template,
   not the instance.
2. Keep a human override that outranks any note.
3. Keep the "blocked means reply, never silent skip" rule —
   silence is how a spoofed or mistaken task does its damage
   unnoticed.
4. Keep processing in the main session only. Two sessions
   racing one inbox *will* eventually do a task twice.
5. Keep archiving in the same push as the reply. An empty
   inbox meaning "all handled" is the whole bookkeeping
   system; do not let it drift.
