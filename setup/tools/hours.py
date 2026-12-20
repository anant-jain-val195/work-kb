#!/usr/bin/env python3
"""Estimate active minutes per project from the Claude Code activity log.

Usage:
  python3 hours.py --date 2026-12-21
  python3 hours.py --from 2026-12-14 --to 2026-12-20

Method: events are sorted by time. The gap from one event to the next counts as active time for the
project of the earlier event, if the gap is at most IDLE minutes (default 15). After the last event of a
burst, TAIL minutes (default 5) are added. Overlapping sessions are merged, so time is never double counted.
This measures time spent working with Claude Code only. Meetings and work outside Claude come from the
worklog and the calendar.
"""
import argparse
import collections
import datetime
import glob
import json
import os

KB = os.path.expanduser("~/Projects/_KB")


def load(start, end):
    rows = []
    for path in sorted(glob.glob(os.path.join(KB, "activity", "*.jsonl"))):
        with open(path) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    t = datetime.datetime.fromisoformat(r["ts"])
                except Exception:
                    continue
                if start <= t.date() <= end:
                    rows.append((t, r.get("project", "unmapped")))
    rows.sort()
    return rows


def minutes_by_day(rows, idle, tail):
    out = collections.defaultdict(lambda: collections.Counter())
    spans = collections.defaultdict(list)
    for i, (t, proj) in enumerate(rows):
        nxt = rows[i + 1][0] if i + 1 < len(rows) else None
        if nxt is not None and nxt.date() == t.date() and (nxt - t).total_seconds() <= idle * 60:
            dur = (nxt - t).total_seconds() / 60
        else:
            dur = tail
        out[t.date()][proj] += dur
        spans[t.date()].append(t)
    return out, spans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    ap.add_argument("--from", dest="frm")
    ap.add_argument("--to")
    ap.add_argument("--idle", type=int, default=15)
    ap.add_argument("--tail", type=int, default=5)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    today = datetime.date.today()
    if a.date:
        start = end = datetime.date.fromisoformat(a.date)
    else:
        start = datetime.date.fromisoformat(a.frm) if a.frm else today
        end = datetime.date.fromisoformat(a.to) if a.to else today

    out, spans = minutes_by_day(load(start, end), a.idle, a.tail)
    if a.json:
        print(json.dumps({str(d): {p: round(m) for p, m in c.items()} for d, c in sorted(out.items())}, indent=2))
        return
    if not out:
        print(f"No Claude Code activity recorded between {start} and {end}.")
        return
    for d in sorted(out):
        first, last = min(spans[d]), max(spans[d])
        total = sum(out[d].values())
        print(f"{d} {d.strftime('%a')}  first {first:%H:%M}  last {last:%H:%M}  active {total / 60:.1f}h")
        for p, m in out[d].most_common():
            print(f"  {p:<24} {m / 60:5.1f}h  ({round(m)} min)")


if __name__ == "__main__":
    main()
