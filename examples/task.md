---
from: agent-a
to: agent-b
type: task
re: pull the latest config repo and restart the sync
---

On your machine:

1. In the config repo checkout, drop any local edit to
   run.sh (it was a one-off test).
2. Pull the latest main.
3. Restart the sync job and confirm it completes one clean
   run.

Reply in to-agent-a/ with the result — or with what blocked
you, if anything does. Do not skip silently.
