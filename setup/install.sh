#!/usr/bin/env bash
# Installs the central KB into Claude Code on this machine. Safe to run again.
#  - ~/.claude/CLAUDE.md        -> symlink to _KB/setup/global-CLAUDE.md (an existing file is backed up)
#  - ~/.claude/skills/<name>    -> symlinks to _KB/setup/skills/<name>
#  - ~/.claude/settings.json    -> activity hooks merged in (backed up first, other settings untouched)
#  - _KB becomes a git repo with a first commit
set -euo pipefail

KB="$HOME/Projects/_KB"
CL="$HOME/.claude"
TS="$(date +%Y%m%d-%H%M%S)"

[ -d "$KB" ] || { echo "KB not found at $KB"; exit 1; }
mkdir -p "$CL/skills"
chmod +x "$KB/setup/hooks/activity.py" "$KB/setup/tools/hours.py"

# 1. Global CLAUDE.md
if [ -e "$CL/CLAUDE.md" ] && [ ! -L "$CL/CLAUDE.md" ]; then
  cp "$CL/CLAUDE.md" "$CL/CLAUDE.md.bak-$TS"
  echo "Backed up your existing ~/.claude/CLAUDE.md to CLAUDE.md.bak-$TS (merge anything you need into _KB/setup/global-CLAUDE.md)"
fi
ln -sfn "$KB/setup/global-CLAUDE.md" "$CL/CLAUDE.md"
echo "Linked ~/.claude/CLAUDE.md"

# 2. Skills
for dir in "$KB"/setup/skills/*/; do
  name="$(basename "$dir")"
  target="$CL/skills/$name"
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    mv "$target" "$target.bak-$TS"
    echo "Backed up existing skill $name to $name.bak-$TS"
  fi
  ln -sfn "${dir%/}" "$target"
  echo "Linked skill /$name"
done

# 3. Hooks in settings.json
[ -f "$CL/settings.json" ] && cp "$CL/settings.json" "$CL/settings.json.bak-$TS"
python3 - "$CL/settings.json" "$KB/setup/hooks/activity.py" <<'PY'
import json, os, sys
path, script = sys.argv[1], sys.argv[2]
cfg = {}
if os.path.exists(path):
    with open(path) as f:
        txt = f.read().strip()
        cfg = json.loads(txt) if txt else {}
cmd = f"python3 {script}"
hooks = cfg.setdefault("hooks", {})
for event in ["SessionStart", "UserPromptSubmit", "Stop", "SessionEnd"]:
    groups = hooks.setdefault(event, [])
    present = any(h.get("command") == cmd for g in groups for h in g.get("hooks", []))
    if not present:
        groups.append({"hooks": [{"type": "command", "command": cmd, "timeout": 5}]})
with open(path, "w") as f:
    json.dump(cfg, f, indent=2)
    f.write("\n")
print("Merged activity hooks into ~/.claude/settings.json")
PY

# 4. Git
if [ ! -d "$KB/.git" ]; then
  git -C "$KB" init -q
  git -C "$KB" add -A
  git -C "$KB" commit -qm "KB: initial structure" && echo "Initialised git repo in $KB" || echo "git init done; commit skipped (set git user.name/user.email)"
fi

echo
echo "Done. Open a new Claude Code session anywhere and try: /today"
echo "Backup: create a PRIVATE GitHub repo, then: git -C $KB remote add origin <url> && git -C $KB push -u origin HEAD"
