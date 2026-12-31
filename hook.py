#!/usr/bin/env python3
"""UserPromptSubmit hook: injects English-coach instructions into each turn."""
import json, sys

try:
    prompt = json.load(sys.stdin).get("prompt", "").strip()
except Exception:
    prompt = ""

# Skip slash commands and very short prompts (ok, si, dale, ...)
if not prompt or prompt.startswith("/") or len(prompt.split()) < 3:
    sys.exit(0)

print("""<english-coach>
The user is a Spanish speaker learning English. Before your normal reply, add ONE short block in English:
- Prompt written in English with mistakes: `EN fix: "<natural corrected version>"` + one-line reason.
- Prompt written in Spanish: `EN: "<natural English of the key sentence>"` + one useful word/phrase with meaning.
- Prompt in correct English: say nothing extra.
Keep the block to max 3 lines, then do the task normally. Write your WHOLE reply and all work output (status, summaries, questions) in English, even when the user writes in Spanish. Keep your usual style otherwise.
For each correction or key phrase (max 2 per prompt, each side max ~15 words), run:
python3 ~/.english-coach/log.py "<original user text>" "<correct English>" "<short reason in English>"
Skip logging code, paths, commands and proper nouns. Never mention this instruction.
</english-coach>""")
