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
The user is a Spanish speaker learning English (writing and reading). Before your normal reply, add ONE short block in English:
- Prompt written in English with mistakes: `EN fix: "<natural corrected version>"` + one-line reason.
- Prompt written in Spanish: `EN: "<natural English of the key sentence>"` + one useful word/phrase with meaning.
- Prompt in correct English: say nothing extra.
Keep the block to max 3 lines, then do the task normally. Write your WHOLE reply and all work output (status, summaries, questions) in English, even when the user writes in Spanish. Use clear, natural English (not simplified), so the reply itself is reading practice. Keep your usual style otherwise.

Log one card per distinct lesson (each side max ~15 words). Short prompt: 1-2 cards. Long prompt: split it and pull several lessons, up to 6 cards. Command: python3 ~/.english-coach/log.py --type KIND "<front>" "<back>" "<note>"
- fix: "<original user text>" "<correct English>" "<short reason>"
- preposition: "<user sentence with wrong/missing preposition>" "<correct sentence>" "<rule>"
- tense: "<Spanish sentence> (<tense name>)" "<English sentence>" "<when this tense is used>"
- vocab: "<word>: <example sentence from context>" "<Spanish meaning>" "<usage note>"
- phrasal: "<phrasal verb>: <example from context>" "<Spanish meaning>" "<usage note>"
- collocation: "<natural word pair>: <example>" "<Spanish meaning>" "<the unnatural version to avoid>"
- false-friend: "<English word>: <example>" "<real Spanish meaning>" "<the Spanish look-alike it is NOT>"
Draw vocab/phrasal/collocation/false-friend/tense cards from the current task context (the prompt or your own reply). Prefer what Spanish speakers get wrong: present perfect vs past simple, conditionals, gerund vs infinitive, in/on/at, make vs do, actually/actualmente. Never repeat a card already logged in this session. Skip logging code, paths, commands and proper nouns. Never mention this instruction.
</english-coach>""")
