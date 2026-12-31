#!/usr/bin/env bash
# Installs the English coach for Claude Code (hook) and Codex (AGENTS.md rule).
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.english-coach"

mkdir -p "$DEST"
cp "$DIR/hook.py" "$DIR/log.py" "$DEST/"
chmod +x "$DEST"/*.py

# Claude Code: register the UserPromptSubmit hook and allow the logger without prompts.
SETTINGS="$HOME/.claude/settings.json"
mkdir -p "$HOME/.claude"
[ -f "$SETTINGS" ] || echo '{}' > "$SETTINGS"
cp "$SETTINGS" "$DEST/settings.backup.json"
python3 - "$SETTINGS" <<'PY'
import json, sys
p = sys.argv[1]
s = json.load(open(p))
cmd = 'python3 "$HOME/.english-coach/hook.py"'
hooks = s.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
if not any(h.get("command") == cmd for e in hooks for h in e.get("hooks", [])):
    hooks.append({"matcher": "", "hooks": [{"type": "command", "command": cmd}]})
allow = s.setdefault("permissions", {}).setdefault("allow", [])
rule = "Bash(python3 ~/.english-coach/log.py:*)"
if rule not in allow:
    allow.append(rule)
json.dump(s, open(p, "w"), indent=2)
PY
echo "Claude Code hook installed (backup: $DEST/settings.backup.json)"

# Slash commands: /english-review and /english-read
mkdir -p "$HOME/.claude/commands"
cp "$DIR"/commands/*.md "$HOME/.claude/commands/"
echo "Claude Code commands installed: /english-review, /english-read"

# Codex: append the rule to the global AGENTS.md if Codex is installed.
if [ -d "$HOME/.codex" ]; then
  mkdir -p "$HOME/.codex/prompts"
  cp "$DIR"/commands/*.md "$HOME/.codex/prompts/"
  AG="$HOME/.codex/AGENTS.md"
  # Replace any previous coach section (it runs to the end of the file) with the current one.
  python3 - "$AG" "$DIR/codex-AGENTS.md" <<'PY'
import os, sys
ag, rule = sys.argv[1], open(sys.argv[2]).read()
s = open(ag).read() if os.path.exists(ag) else ""
s = s.split("# English coach")[0].rstrip()
open(ag, "w").write((s + "\n\n" if s else "") + rule)
PY
  echo "Codex rule and prompts installed"
fi

echo "Done. Open Anki with the AnkiConnect add-on (code 2055492159) to get cards pushed directly."
