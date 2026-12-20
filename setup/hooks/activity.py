#!/usr/bin/env python3
"""Claude Code hook: record session activity into the central KB.

Registered for SessionStart, UserPromptSubmit, Stop and SessionEnd in ~/.claude/settings.json.
Reads the hook JSON from stdin and appends one line to ~/Projects/_KB/activity/YYYY-MM.jsonl:
{"ts": "2026-12-21T10:04:12+05:30", "event": "UserPromptSubmit", "project": "jolieden-salon",
 "cwd": "...", "session": "..."}

It never blocks Claude Code: every error is swallowed and the exit code is always 0.
On SessionStart it prints one short line of context (stdout is added to the session).
"""
import datetime
import json
import os
import sys

KB = os.path.expanduser("~/Projects/_KB")
PROJECTS_ROOT = os.path.expanduser("~/Projects")


def project_for(cwd):
    try:
        with open(os.path.join(KB, "projects.json")) as f:
            folders = json.load(f).get("folders", {})
    except Exception:
        folders = {}
    real = os.path.realpath(cwd or "")
    root = os.path.realpath(PROJECTS_ROOT)
    if real == root or not real.startswith(root + os.sep):
        return "unmapped"
    top = os.path.relpath(real, root).split(os.sep)[0]
    return folders.get(top, "unmapped:" + top)


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    event = data.get("hook_event_name", "unknown")
    cwd = data.get("cwd") or os.getcwd()
    now = datetime.datetime.now().astimezone()
    project = project_for(cwd)
    row = {
        "ts": now.isoformat(timespec="seconds"),
        "event": event,
        "project": project,
        "cwd": cwd,
        "session": data.get("session_id", ""),
    }
    try:
        os.makedirs(os.path.join(KB, "activity"), exist_ok=True)
        with open(os.path.join(KB, "activity", now.strftime("%Y-%m") + ".jsonl"), "a") as f:
            f.write(json.dumps(row) + "\n")
    except Exception:
        pass

    if event == "SessionStart":
        wl = os.path.join(KB, "worklog", now.strftime("%Y"), now.strftime("%m"), now.strftime("%Y-%m-%d") + ".md")
        state = "exists" if os.path.exists(wl) else "not created yet"
        print(
            f"Central KB: ~/Projects/_KB (read INDEX.md for tasks/EOD/timesheet questions). "
            f"Current project: {project}. Today's worklog: {state}. Reply in English."
        )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
