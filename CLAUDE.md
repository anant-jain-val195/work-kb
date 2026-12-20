# Rules for working in the KB

Always reply in English (company COE rule).

This folder is Anant's central work knowledge base. `README.md` says what lives where; `me.md` holds the
EOD format and timesheet rules; `INDEX.md` maps projects to folders, repos and Monday boards.

## Golden rules

1. One source of truth per kind of thing (see the table in `README.md`). Never copy Monday ticket content,
   project plans or code into the KB. Store IDs and links.
2. Never delete history. Worklogs and EODs are permanent. Corrections are edits with a note, not deletions.
3. Never invent work or hours. If evidence is missing, ask.
4. Dates are local time (Asia/Kolkata). File names use `YYYY-MM-DD`.
5. Keep files plain Markdown, small and greppable.

## Worklog format: `worklog/YYYY/MM/YYYY-MM-DD.md`

```
# 2026-12-21 Mon

## Entries
- 10:00-12:30 | jolieden-salon | Front Desk staff filter [NA] | API filter: Added stylist_id filter to GET /admin/front-desk.
- 12:30-13:00 | jolieden-salon | Meetings | Daily Scrum
- 14:00-16:00 | bench | COE docs | VAL-COE-07: Read and summarized the logging standard.
- ~ | jolieden-salon | Calendar gaps | Review: Checked staff roster response with frontend.

## Hours
jolieden-salon: 6.0
bench: 2.0
status: estimated

## EOD
status: not started
```

Entry line: `- <start>-<end or ~> | <project slug> | <Task name> [<ticket>] | <Sub task>: <description>`.
- `~` means the time is not known yet.
- Ticket in brackets only when one exists. `Meetings` is the task name for scrums and client calls.
- Append entries, do not rewrite earlier ones.
- `## Hours` status is `estimated` until Anant confirms, then `confirmed`.
- `## EOD` status is `not started`, `drafted` or `submitted`. When submitted, the exact text is saved to
  `eod/YYYY/MM/YYYY-MM-DD.txt`.

## Tasks

- `tasks/open.md`: one line per task, grouped by project:
  `- [ ] <task> [<ticket>] (due YYYY-MM-DD) (added YYYY-MM-DD) -> <link to plan file if any>`
- When done: tick it and move the line to `tasks/done.md` with the completion date.
- `tasks/inbox.md`: anything captured quickly. Sort it into `open.md` or `reminders.md` when asked for today's tasks.
- Monday tickets are not copied here. Only add a Monday ticket to `open.md` if Anant wants a personal
  reminder about it.

## Reminders

`reminders.md`: `- YYYY-MM-DD [HH:MM] <what>`; remove a reminder only after it has been shown and Anant says it is done.
