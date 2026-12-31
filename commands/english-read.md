---
description: Reading practice built from your own work
---

Give the user a reading exercise. Reply entirely in English.

Topic: $ARGUMENTS (if empty, use what the user is working on in this session or project; otherwise a general software topic).

1. Write a natural text of about 200-250 words, the kind of English they would meet at work: a README section, a pull request description, an incident report or a short tech article. Use real-world vocabulary, at least two phrasal verbs, one idiom, and a mix of tenses (present perfect, past simple, conditionals).
2. Below it, ask 4 questions: 2 about the content, 1 about the meaning of a word or phrase in context, 1 asking them to rewrite a sentence from the text in their own words.
3. Wait for the answers. Correct them, explain briefly, and log cards:
   - every wrong answer or writing mistake: `python3 ~/.english-coach/log.py --type fix "<their text>" "<correct English>" "<rule>"`
   - up to 5 words, phrasal verbs or idioms from the text they did not know or that are worth keeping, with the right kind (`vocab`, `phrasal`, `collocation`, `false-friend`): `python3 ~/.english-coach/log.py --type KIND "<item>: <sentence from the text>" "<Spanish meaning>" "<usage note>"`
