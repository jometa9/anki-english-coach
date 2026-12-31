---
description: Review your recurring English mistakes and practice writing
---

Read `~/Desktop/english-mistakes.csv` (and `~/Desktop/english-mistakes-basic.csv` if it exists). Focus on cards from the last 14 days unless the user asks for another range: $ARGUMENTS

Reply entirely in English.

1. **Top patterns**: group the `fix`, `preposition` and `tense` cards by underlying rule (for example "missing do/does in questions", "in vs on", "past simple instead of present perfect"). Show the 5 most frequent patterns, each with the rule in one line and one of the user's real examples (wrong, then right).
2. **Progress**: say which patterns appear less often in the most recent cards than in older ones, if any.
3. **Writing drills**: give 5 short Spanish sentences, about the user's own work context, that each test one of the top patterns. Ask the user to write them in English and wait for the answers.
4. When the user answers: correct each one, explain mistakes in one line, and log every new mistake with `python3 ~/.english-coach/log.py --type fix "<their answer>" "<correct English>" "<rule>"`.
5. End with one sentence-building challenge: a paragraph-length writing task (3-4 sentences) about what they worked on today, using the top 2 patterns correctly.
