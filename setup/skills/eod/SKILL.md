---
name: eod
description: Build Anant's EOD (end of day report) in his exact plain-text format for today or any past date, from the KB worklog, Claude Code activity, Google Calendar meetings, git commits and Monday tickets. Use for "/eod", "make my EOD", "EOD for 10 Dec", "I forgot my EOD for last Tuesday", "mark EOD submitted".
---

# EOD

Always reply in English. KB root: `~/Projects/_KB`. The format and rules in `~/Projects/_KB/me.md` are binding.

Target date: today, or the date in `$ARGUMENTS` ("yesterday", "10 Dec", "last Tuesday"). A range is allowed: do one EOD per working day.

## 1. If it already exists

If `eod/YYYY/MM/YYYY-MM-DD.txt` exists, show it exactly as saved and stop, unless the user asked to redo it.
For dates before the KB existed, check `eod/legacy/`.

## 2. Gather evidence for the date

1. Worklog: `worklog/YYYY/MM/YYYY-MM-DD.md` entries (the main source).
2. Active time: `python3 ~/Projects/_KB/setup/tools/hours.py --date YYYY-MM-DD` (per-project minutes from Claude Code activity).
3. Meetings: Google Calendar events for the date, if the tools are available. Daily Scrum and client meetings go under
   `Meetings` in the right project. Skip declined events.
4. Commits: for every repo listed in `INDEX.md`, `git -C <repo> log --all --author="$(git -C <repo> config user.email)" --since="<date> 00:00" --until="<date> 23:59" --pretty="%h %ad %s" --date=format:%H:%M`.
   Commits often land a day late; also look at the next day's commits and the project's `Tasks/` plans changed that day.
5. Monday: for ticket IDs found, fetch titles and status if the tools are available. Use the ticket title as the task
   name when it fits. Never invent an ID.

## 3. Build it

- Group by project in INDEX.md order, Bench last. Tasks under each, sub-points under each task.
- Follow `me.md` exactly: plain text, 2-space indent, dashes, `[ID]` only when a ticket exists, `Meetings` task for scrum and client calls, no hours.
- 2-5 sub-points per task. Merge commit-level noise into meaningful sub-tasks.
- If the client-project hours are below 8 and there is no Bench evidence, ask what the rest was (study, COE docs, waiting) instead of inventing it.

## 4. Show and confirm

Show the EOD in one plain code block so it can be copied as-is. Under it, outside the block, show the hours split
(`Jolieden Salon 6.0h, Bench 2.0h, estimated from: ...`) and list any line that is a guess.

After the user confirms (or edits) it:
- Save the exact text to `eod/YYYY/MM/YYYY-MM-DD.txt`.
- In the worklog: set `## EOD` status to `submitted` if they say it was submitted, else `drafted`; write the `## Hours`
  section and set status `confirmed`.
- Create the worklog file if it did not exist (backfilled day) and add the entries the EOD was built from.
