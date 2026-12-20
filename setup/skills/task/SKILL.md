---
name: task
description: Add, complete, list or remind about personal and cross-project tasks in the central KB. Use for "/task", "add a task", "remind me to", "mark X done", "what's on my list".
---

# Tasks

Always reply in English. KB root: `~/Projects/_KB`. Formats: `~/Projects/_KB/CLAUDE.md`.

`$ARGUMENTS` starts with `add`, `done`, `list` or `remind` (infer it if missing).

- add: append to `tasks/open.md` under the right project heading with `(added <today>)`, a due date if given, and
  a link to the project plan file if one exists.
- done: find the matching line, tick it, move it to `tasks/done.md` with `(done <today>)`, and add a worklog entry
  for today if it was real work.
- list: show `tasks/open.md` grouped by project, overdue first.
- remind: append `- YYYY-MM-DD [HH:MM] <what>` to `reminders.md`.

Do not copy Monday tickets or plan content into the KB. Reply in one or two lines.
