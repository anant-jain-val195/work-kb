---
name: recall
description: Answer "what did I work on" questions from the central KB - a date, a range, a ticket, a project or a topic ("what did I do on 3 Nov", "when did I work on the waiver forms", "which days did I spend on MON-1234", "what did we decide about inventory").
---

# Recall

Always reply in English. KB root: `~/Projects/_KB`.

1. Dates: read `eod/YYYY/MM/<date>.txt` first, then `worklog/...`. Before the KB existed, use `eod/legacy/`.
2. Ticket or topic: `grep -rin "<term>" ~/Projects/_KB/worklog ~/Projects/_KB/eod ~/Projects/_KB/projects ~/Projects/_KB/tasks`,
   then the project's `Tasks/` plans and git history (`git log --all -i --grep "<term>"`) if the KB has nothing.
3. Answer directly with dates. Quote EOD lines as they were submitted. Say plainly when there is no record for a date.
