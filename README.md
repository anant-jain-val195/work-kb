# Central Work Knowledge Base (KB)

The single place that knows what Anant is working on, across every project, every day.
Every Claude surface uses it: Claude Code (any folder, through the global `~/.claude/CLAUDE.md`)
and Claude chat (through the connected `~/Projects` folder).

Location: `~/Projects/_KB` (a private git repo).

## One source of truth per kind of thing

| Kind of thing | Lives in | Not in |
|---|---|---|
| Ticket status, bugs, assignments | Monday.com (live) | KB (KB stores only board IDs and the ticket IDs you touched each day) |
| Meetings (Daily Scrum, client calls) | Google Calendar | KB (pulled in when an EOD is built) |
| Detailed implementation plans for a project | `<Project>/Tasks/<app>/open|closed/*.md` | KB (KB links to them, never copies) |
| Code history | Each repo's git | KB |
| What you actually did each day, with time | `worklog/YYYY/MM/YYYY-MM-DD.md` | anywhere else |
| Final EOD text as submitted | `eod/YYYY/MM/YYYY-MM-DD.txt` | `Stories and EOD/EOD Tracker.xlsx` (archived, imported into `eod/legacy/`) |
| Hours per project per day | `## Hours` section of the day's worklog | anywhere else |
| Monthly timesheet roll-up | `timesheets/YYYY-MM.md` (generated from worklogs) | |
| Personal and cross-project to-dos | `tasks/open.md` | |
| Quick captures not yet sorted | `tasks/inbox.md` | |
| Reminders with a date | `reminders.md` | |
| Raw activity (automatic) | `activity/YYYY-MM.jsonl` (written by hooks) | |

## Layout

```
_KB/
  README.md            this file
  CLAUDE.md            rules for any Claude working inside the KB
  INDEX.md             every project: folders, repos, Monday IDs, docs
  projects.json        folder -> project slug map (used by the hooks)
  me.md                role, schedule, EOD format, Bench and timesheet rules
  projects/<slug>/     project.md (overview, links), decisions.md
  tasks/               open.md, inbox.md, done.md
  reminders.md
  worklog/             one file per working day
  eod/                 final EOD text per day; legacy/ holds imported history
  timesheets/          monthly roll-ups
  activity/            automatic session log from Claude Code hooks
  setup/               global CLAUDE.md, skills, hooks, tools, install.sh
```

## Setup on a new machine

```
bash ~/Projects/_KB/setup/install.sh
```

## Backup

`setup/tools/backup.sh` commits and pushes the KB to the private repo `git@github.com:anant-jain-val195/work-kb.git`.
Cron runs it every day at 19:00 (`crontab -l`); output goes to `activity/backup.log`.
On a new machine, after `install.sh`, add the cron line:
`0 19 * * * $HOME/Projects/_KB/setup/tools/backup.sh >> $HOME/Projects/_KB/activity/backup.log 2>&1`
