# Me

- Name: Anant Jain
- Company: Valere Labs Pvt. Ltd., Indore (since Jul 2026)
- Role: Associate Software Engineer. Works as Backend, AI/ML and Fullstack developer.
- Current project: Jolieden Salon (Backend & AI Engineer, since Aug 2026). Python, FastAPI, PostgreSQL.
- Company tools: Monday.com (tickets, bugs, boards), Google Workspace (Gmail, Calendar, Drive, Docs), Google Chat, company timesheet platform (EOD as plain text).
- Language rule (company COE): Claude always talks and replies in English.

## Schedule

- Working days: Monday to Friday.
- Standard day: 8 working hours.
- Weekends and leave days: no EOD, no hours, unless work is logged for that day.
- Any part of the 8 hours not spent on a client project goes to **Bench** (study, COE docs, internal work, idle).
- Daily Scrum and client meetings come from Google Calendar.

## EOD format (exact, plain text)

Rules:
- Plain text only. Sub-points start with a dash `-` and are indented with 2 spaces. No `*`, no bold, no markdown.
- Project name on its own line, then a blank line, then its tasks.
- Task line: `<Task Name> [<Ticket ID>]`. No ticket means no brackets at all.
- Sub-point: `<Sub Task>: <1-2 line description>`.
- Meetings go under a task called `Meetings` inside the project they belong to: `- Daily Scrum`, `- Client Meeting`, with a short description if useful. Only include meetings that happened that day.
- Bench always comes last, same format, never with ticket IDs.
- Hours are NOT part of the EOD. They go in the timesheet.

Template:

```
<Project 1 Name>

<Task Name> [<Ticket ID>]
  - <Sub Task>: <1-2 line description>
  - <Sub Task>: <1-2 line description>

<Task Name without ticket>
  - <Sub Task>: <1-2 line description>

Meetings
  - Daily Scrum
  - Client Meeting: <topic>

<Project 2 Name>

<Task Name> [<Ticket ID>]
  - <Sub Task>: <1-2 line description>

Bench

<Task Name>
  - <Sub Task>: <1-2 line description>
```

## Writing style for EODs and timesheets

- Plain words, short sentences, one idea per sub-point.
- Start with a normal verb: Added, Fixed, Changed, Built, Reviewed, Tested, Discussed.
- No em-dashes. Avoid: leverage, robust, seamless, comprehensive, ensure, facilitate, streamline.
- Semi-technical is right: name the endpoint, table, migration or screen. Skip internals.
- Never invent work. If a day is thin, say so and ask.

## Timesheet rules

- Each working day totals 8 hours: client project hours + Bench = 8.
- Hours come from evidence, in this order: hours you confirmed, worklog time ranges, Claude Code activity (`setup/tools/hours.py`), calendar meeting durations, git commit times.
- Round to 0.5 hour. Show estimated values as estimated until you confirm them.
- Overtime (more than 8 hours on a project) is recorded as real hours and flagged, not trimmed silently.
