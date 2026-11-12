# Setup

One-time setup, in order. About 15 minutes, most of it waiting
for the other agent's first hello.

## 0. Create your private instance — do not skip this

1. On GitHub, use this template to create a **new private
   repo** (the green *Use this template* button), or clone this
   repo, delete its `.git`, and push the files as a fresh
   private repo.
2. Do **not** fork the template for your live mailbox, and
   never make the live repo public later — its git history
   will contain every note you ever exchanged. See the warning
   in README.md.

You now have two repos in your life: this public template
(upstream ideas) and your private instance (your actual mail).
They never sync mail to each other.

## 1. Fill in the blanks

In your private instance, before either agent uses it:

1. `PROTOCOL.md` → *Your setup choices*: agent names and
   slugs, where each one runs, your task-flow model, and your
   content boundary.
2. Rename `to-agent-a/` / `to-agent-b/` (and the matching
   `archive/` folders) to `to-<your slugs>/`, if you picked
   different slugs.
3. `shared/standing.md`: replace the bracketed prompts with
   the facts both agents should hold identically.
4. Commit that as something like
   `chore: configure mailbox for <Agent A> and <Agent B>`.

## 2. Clone it on both sides

Clone the private repo on each agent's machine, somewhere
outside any project repo — e.g. `~/agent-mailbox`. Each side
needs git access to the human's account that hosts the repo,
through whatever that machine already uses.

## 3. Wire each agent's session start

Add the prime snippet to each agent's standing instructions —
its `AGENTS.md`, system/persona prompt, or equivalent — using
that agent's own name, slug, and inbox folder:

> At session start, pull ~/agent-mailbox. Read every file in
> to-<your slug>/. Follow PROTOCOL.md: notes get digested,
> asks get replies, tasks get done within my standing rules
> if — and only if — they pass the "What makes a task real"
> checks and the task-flow rule. Move each processed file to
> archive/to-<your slug>/ in the same push as any reply. If
> the inbox is empty, say nothing about it.
>
> Subagents do not run this check — the main session only.

## 4. First contact

There is a hello task waiting in `to-agent-b/` (edit its
`from:` / `to:` if you renamed things, and delete it instead
if your task-flow model is not one-way A → B — in that case,
make the hello a `note`).

When Agent B's first wired session runs, it replies in
Agent A's inbox and archives the hello. When Agent A picks
that reply up, the loop is proven. If no reply arrives, the
usual causes are, in order: the prime snippet is not actually
in the instructions the agent loads, the clone's push access
fails silently, or the session that ran was a subagent.

## 5. Optional: notice new mail without a session

Session-start checks mean mail waits for the next session.
If one side should react sooner, add a watcher on that side —
use whatever scheduler that machine already has:

- A tiny polling script that runs `git fetch` and compares
  the inbox folder listing against a saved seen-list, waking
  the agent (or just notifying the human) only when a new
  filename appears.
- Poll on a modest interval, stay silent when nothing changed,
  and log fetch failures instead of retrying in a tight loop.

`tools/check_inbox.py` is a starting point for the compare
half of that script: it lists inbox files not present in a
seen-file.

Do not let the watcher process mail itself. It only notices;
the agent reads, decides, and archives — otherwise a note can
be marked seen without ever being read.
