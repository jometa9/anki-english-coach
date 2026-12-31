# anki-english-coach

Learn English while you code with **Claude Code** or **Codex**.

Every prompt you write gets a short coaching block before the agent does its normal work:

- Prompt in English with mistakes: `EN fix: "<natural version>"` plus a one-line reason.
- Prompt in Spanish (or another language): `EN: "<natural English>"` plus a useful phrase.
- Correct English: nothing extra.

The agent then replies and works **in English**, as usual.

Cards come from three kinds of lessons, pulled from what you write and from the task you're working on. Long prompts get split into several lessons (up to 6 cards):

- **fix**: your original text, then the corrected English and why.
- **vocab**: a useful word in an example sentence from your context, then its meaning and a usage note.
- **tense**: a sentence from your context with the tense named, then the English version and when to use that tense. It focuses on tenses Spanish speakers mix up: present perfect vs past simple, conditionals, gerund vs infinitive.

Cards are tagged by kind (`fix`, `vocab`, `tense`) so you can filter them in Anki. Each one is:

- Pushed straight into Anki (deck `English::Mistakes`) through [AnkiConnect](https://ankiweb.net/shared/info/2055492159) when Anki is open.
- Always appended to `~/Desktop/english-mistakes.csv` as a backup. The file has Anki import headers, so **File > Import** works with no setup.
- If Anki is closed, cards wait in `~/.english-coach/pending.jsonl` and sync on the next correction, or run `python3 ~/.english-coach/log.py --sync`.

Everything is free: Anki desktop, AnkiConnect, AnkiWeb sync and AnkiDroid. (AnkiMobile on iOS is paid; use ankiweb.net in the browser instead.)

## Install

Requirements: macOS or Linux, `python3`, Claude Code and/or Codex.

```bash
git clone https://github.com/jometa9/anki-english-coach.git
cd anki-english-coach
./install.sh
```

Then, in Anki: **Tools > Add-ons > Get Add-ons**, paste `2055492159`, and restart Anki.

The hook takes effect in new Claude Code sessions.

What the installer does:

- Copies `hook.py` and `log.py` to `~/.english-coach/`.
- Adds a `UserPromptSubmit` hook and a permission for the logger to `~/.claude/settings.json` (backup saved first).
- If `~/.codex` exists, appends the coach rule to `~/.codex/AGENTS.md`.

## Optional: always reply in English

The hook already asks for English replies. To also cover prompts the hook skips (under 3 words or slash commands), add this to `~/.claude/CLAUDE.md`:

```
Always reply in English, even when I write in Spanish (I'm learning English).
```

## Codex notes

Codex's sandbox may block writing to `~/Desktop` or reaching Anki on `localhost:8765`. Approve the `log.py` command when asked, or allow it in your Codex config.

## Customize

- Deck name, CSV path: constants at the top of `log.py`.
- Coaching style, native language, cards per prompt: the text in `hook.py` and `codex-AGENTS.md`.

## Uninstall

Remove the `english-coach` entry from `UserPromptSubmit` and the `log.py` permission in `~/.claude/settings.json`, delete the `# English coach` section from `~/.codex/AGENTS.md`, then `rm -rf ~/.english-coach`.

## License

MIT
