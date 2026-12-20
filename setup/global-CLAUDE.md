# Global rules (all Claude Code sessions on this machine)

## Language

Always talk and reply in English. This is a Valere COE rule.

## Central knowledge base

Anant's central work knowledge base is `~/Projects/_KB`. It holds tasks, daily worklogs, EODs, timesheets,
reminders and the project index for every project, and it is shared with Claude chat.

- For any question about tasks, today's work, tickets, EODs, timesheets, reminders, or "what did I do on <date>",
  read `~/Projects/_KB/INDEX.md` first, then the files it points to. Do this even when the current folder is a
  different project.
- `~/Projects/_KB/me.md` holds the exact EOD format and the timesheet rules. Follow it exactly.
- `~/Projects/_KB/CLAUDE.md` holds the file formats for worklogs, tasks and reminders.
- Project-level `.claude/` files still apply for code work inside a project. The KB does not replace them.

## Auto-capture (do this without being asked)

Write to the KB when something durable happens in a session:

- **Work finished or meaningfully progressed** (a feature built, a bug fixed, a PR opened, a review done):
  append one entry line to today's worklog `~/Projects/_KB/worklog/YYYY/MM/YYYY-MM-DD.md` (create it from the
  format in `_KB/CLAUDE.md` if missing). Use the project slug from `_KB/projects.json`, the Monday ticket ID if
  known, and a time range if known (else `~`). One line per sub-task, not per commit.
- **A new to-do, deadline or follow-up for Anant** comes up ("I need to...", "remind me...", "after the PR merges..."):
  add it to `_KB/tasks/open.md` (or `_KB/reminders.md` if it has a date or time).
- **A cross-session decision** (a client answer, an agreed approach, a changed convention): add one line to
  `_KB/projects/<slug>/decisions.md` with the date.

Do not log trivia: single questions, lookups, small code explanations, or anything already in the project's
own `Tasks/` plan file. When you write to the KB, say so in one short line at the end of your reply.

## Commands available everywhere

`/today`, `/log`, `/eod`, `/timesheet`, `/recall`, `/task` (skills in `~/.claude/skills/`).
