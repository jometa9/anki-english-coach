# anki-english-coach

Learn English while you code with **Claude Code** or **Codex**.

Every prompt you write gets a short coaching block before the agent does its normal work:

- Prompt in English with mistakes: `EN fix: "<natural version>"` plus a one-line reason.
- Prompt in Spanish (or another language): `EN: "<natural English>"` plus a useful phrase.
- Correct English: nothing extra.

The agent then replies and works **in English**, as usual.

Cards come from lessons pulled from what you write and from the task you're working on. Long prompts get split into several lessons (up to 6 cards). Card kinds:

| Kind | Front | Back |
| --- | --- | --- |
| `fix` | your original text | corrected English + why |
| `preposition` | your sentence with the wrong preposition | correct sentence + rule |
| `tense` | Spanish sentence + tense name | English sentence + when to use it |
| `vocab` | word in an example from your context | meaning + usage note |
| `phrasal` | phrasal verb ("roll back", "set up") | meaning + usage note |
| `collocation` | natural word pair ("make progress") | meaning + the version to avoid |
| `false-friend` | "actually", "sensible", ... | real meaning + the trap |

It focuses on what Spanish speakers often get wrong: present perfect vs past simple, conditionals, gerund vs infinitive, in/on/at, make vs do.

Cards use their own Anki note type, `English Coach` (created automatically):

- **Write in English**: `vocab`, `phrasal`, `collocation` and `false-friend` also get a reversed card (meaning, then you write the English), so you practice producing English, not only recognizing it.
- **Audio**: every card reads its English aloud with Anki's built-in text-to-speech (free, uses your system voices).
- **Tags**: each card is tagged with its kind, so you can filter in Anki.

Each card is:

- Pushed straight into Anki (deck `English::Mistakes`) through [AnkiConnect](https://ankiweb.net/shared/info/2055492159) when Anki is open.
- Always appended to `~/Desktop/english-mistakes.csv` as a backup. The file has Anki import headers, so **File > Import** works with no setup.
- If Anki is closed, cards wait in `~/.english-coach/pending.jsonl` and sync on the next correction, or run `python3 ~/.english-coach/log.py --sync`.

Everything is free: Anki desktop, AnkiConnect, AnkiWeb sync and AnkiDroid. (AnkiMobile on iOS is paid; use ankiweb.net in the browser instead.)

## Practice commands

- `/english-review [range]`: groups your mistakes into your top 5 recurring patterns, shows your progress, then gives you writing drills built from your work and corrects your answers (new mistakes become cards).
- `/english-read [topic]`: a 200-250 word work-style text (README, PR description, incident report) with questions. Your mistakes and the new words become cards.

In Codex, say "english review" or "english read".

Every reply from the agent is also in clear, natural English, so your normal work doubles as reading practice.

Tip for speaking: dictate your prompts in English (macOS: press Fn twice). If the dictation gets a word wrong, your pronunciation was off.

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
- Copies the practice commands to `~/.claude/commands/`.
- If `~/.codex` exists, copies the commands to `~/.codex/prompts/` and adds (or updates) the coach section at the end of `~/.codex/AGENTS.md`.

Re-run `./install.sh` after pulling updates. If your CSV is from an older version, it is renamed to `english-mistakes-basic.csv` and a new one is started.

To import the CSV by hand, the `English Coach` note type must exist; it is created the first time a card reaches Anki through AnkiConnect.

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
- Card kinds and Anki card templates: `KINDS` and `TEMPLATES` in `log.py`.

## Uninstall

Remove the `english-coach` entry from `UserPromptSubmit` and the `log.py` permission in `~/.claude/settings.json`, delete the `# English coach` section from `~/.codex/AGENTS.md` and the `english-*.md` files from `~/.claude/commands/` and `~/.codex/prompts/`, then `rm -rf ~/.english-coach`.

## License

MIT
