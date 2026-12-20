---
name: today
description: Show today's plan across all projects - open KB tasks, due reminders, today's meetings, Monday tickets assigned to Anant, and open project plans. Use when the user asks "what's pending today", "my tasks", "what should I work on", "morning brief", or "/today". Also accepts "tomorrow" or a date.
---

# Today

Always reply in English. KB root: `~/Projects/_KB`.

Target date: today, or the date/"tomorrow" in `$ARGUMENTS`.

1. Read `~/Projects/_KB/INDEX.md`, `tasks/open.md`, `tasks/inbox.md`, `reminders.md`.
2. Read the latest worklog in `worklog/` before the target date, to find unfinished work and whether its EOD was submitted.
3. For each active project in INDEX.md, read its plan index (Jolieden: `~/Projects/Jolieden_Salon/Tasks/README.md`, section "Open now").
4. If the Monday tools are available: fetch items on each project's board assigned to Anant that are not Done. Show ID, title, status, timeline. If not available, say so in one line.
5. If Google Calendar tools are available: list the target day's events (time, title). If not, say so in one line.
6. Sort `tasks/inbox.md` lines into `open.md` or `reminders.md` (tell the user what moved).

Output, short and scannable:

```
Today, <Weekday D Mon>

Meetings
  - 11:00 Daily Scrum

Carry-over
  - <unfinished from last worklog>   (EOD for <date>: not submitted!)  <- only if true

Jolieden Salon
  - [MON id] <ticket> - <status>
  - Plan: <open plan> - <status line>

Bench
  - <task>

Reminders
  - <due reminder>
```

End with one suggestion for what to start with. Do not write any file except the inbox sorting.
