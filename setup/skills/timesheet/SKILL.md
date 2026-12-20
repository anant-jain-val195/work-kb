---
name: timesheet
description: Hours per project per working day (8h/day, remainder to Bench) for a day, week, month or date range, from the central KB worklogs, with gaps rebuilt from activity, calendar and git. Use for "/timesheet", "timesheet for this week", "how many hours on Jolieden in December", "fill my timesheet".
---

# Timesheet

Always reply in English. KB root: `~/Projects/_KB`. Rules: `~/Projects/_KB/me.md` ("Schedule", "Timesheet rules").

Range from `$ARGUMENTS` (default: current week Monday to today). Skip Saturdays, Sundays and leave days the user names.

1. For each working day, read the `## Hours` section of `worklog/YYYY/MM/YYYY-MM-DD.md`.
2. Days without confirmed hours: estimate with `python3 ~/Projects/_KB/setup/tools/hours.py --date YYYY-MM-DD`,
   the worklog time ranges, calendar meetings and git commits (same evidence as the eod skill). Fill to 8h with Bench.
   Mark these days `estimated`.
3. Output a table:

```
Date        Day  Jolieden Salon  Bench  Total  Status     EOD
2026-12-21  Mon  6.0             2.0    8.0    confirmed  submitted
```

   plus totals per project. Flag days over 8h and days with no EOD submitted.
4. On "save": write or refresh `timesheets/YYYY-MM.md` with the table, and write confirmed hours back into each
   day's worklog. Never change a day whose hours are already `confirmed` unless asked.

For per-story SP-based timesheets that a PM asks for on Jolieden, also follow the story mapping rules in
`~/Projects/Jolieden_Salon/.claude/skills/timesheet/` if that file still exists.
