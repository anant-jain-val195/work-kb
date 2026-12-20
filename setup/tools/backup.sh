#!/usr/bin/env bash
# Commit and push the KB to its private GitHub repo. Run by cron; safe to run by hand.
set -u
KB="$HOME/Projects/_KB"
cd "$KB" || exit 0
git add -A
if ! git diff --cached --quiet; then
  git commit -qm "KB backup $(date '+%Y-%m-%d %H:%M')"
fi
GIT_SSH_COMMAND="ssh -o BatchMode=yes" git push -q origin main 2>&1 && echo "$(date '+%F %T') pushed" || echo "$(date '+%F %T') push failed"
