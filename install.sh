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

# Codex: append the rule to the global AGENTS.md if Codex is installed.
if [ -d "$HOME/.codex" ]; then
  AG="$HOME/.codex/AGENTS.md"
  if ! grep -q "# English coach" "$AG" 2>/dev/null; then
    { [ -s "$AG" ] && echo; cat "$DIR/codex-AGENTS.md"; } >> "$AG"
    echo "Codex rule added to $AG"
  fi
fi

echo "Done. Open Anki with the AnkiConnect add-on (code 2055492159) to get cards pushed directly."
