---
name: log
description: Add a work entry to today's KB worklog (or a given date). Use when the user says "/log", "log this", "I worked on X for 2h", "note that I did X", "add to my EOD", or reports work done outside Claude (meetings, reviews, calls, study).
---

# Log work

Always reply in English. KB root: `~/Projects/_KB`. Formats: `~/Projects/_KB/CLAUDE.md`.

Input: `$ARGUMENTS`, free text, for example `2h jolieden MON-1234 booking api fixes`, `10-12 bench COE-07 reading`,
`scrum`, `yesterday 3h client call`.

1. Work out: date (default today), project slug (from words, the current folder via `projects.json`, or ask),
   task name, ticket ID if given, sub-task and a 1-2 line description, time range or duration.
   - "scrum" / "standup" -> task `Meetings`, sub-task `Daily Scrum`. "client call/meeting" -> `Meetings`, `Client Meeting`.
   - A duration without times becomes `~` plus `(2.0h)` at the end of the description.
2. Open or create `worklog/YYYY/MM/YYYY-MM-DD.md` (template in KB CLAUDE.md). Append one entry line per sub-task.
3. If a ticket ID is unknown but the work clearly maps to a Monday ticket and Monday tools are available, search the
   project's board and suggest the ID. Never guess one.
4. Reply with the line(s) added, nothing more.
