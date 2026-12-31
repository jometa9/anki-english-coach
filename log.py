#!/usr/bin/env python3
"""English coach logger.

Usage:
  log.py [--type KIND] "front" "back" "note"   log one card
  log.py --sync                                retry pushing pending cards to Anki

Kinds (default fix):
  fix           front = your original text           back = corrected English
  tense         front = Spanish sentence (tense)     back = English sentence
  preposition   front = sentence with the wrong/missing preposition
                                                     back = correct sentence
  vocab         front = word: example sentence       back = Spanish meaning
  phrasal       front = phrasal verb: example        back = Spanish meaning
  collocation   front = natural word pair: example   back = Spanish meaning
  false-friend  front = English word: example        back = real Spanish meaning (and the trap)

The note is a short rule or usage tip. vocab, phrasal, collocation and
false-friend also get a reversed card (Spanish meaning -> write the English),
so you practice producing English, not only recognizing it. Every card reads
its English aloud with Anki's built-in text-to-speech.

Every entry is appended to ~/Desktop/english-mistakes.csv (Anki-importable).
It is also pushed to Anki via AnkiConnect (localhost:8765) when Anki is open;
otherwise it waits in pending.jsonl and is retried on the next call.
"""
import csv, datetime, html, json, os, sys, urllib.request

HOME = os.path.expanduser("~")
CSV_PATH = os.path.join(HOME, "Desktop", "english-mistakes.csv")
PENDING = os.path.join(HOME, ".english-coach", "pending.jsonl")
DECK = "English::Mistakes"
MODEL = "English Coach"
ANKI_URL = "http://127.0.0.1:8765"
FIELDS = ["Front", "Back", "Note", "English", "Reverse", "Kind"]

# kind -> (field spoken aloud, gets a reversed card)
KINDS = {
    "fix": ("Back", False),
    "tense": ("Back", False),
    "preposition": ("Back", False),
    "vocab": ("Front", True),
    "phrasal": ("Front", True),
    "collocation": ("Front", True),
    "false-friend": ("Front", True),
}

CSS = """.card { font-family: -apple-system, sans-serif; font-size: 22px; text-align: center; }
.kind { font-size: 14px; opacity: .6; margin-bottom: 12px; }
.note { font-size: 17px; font-style: italic; margin-top: 12px; }"""
TEMPLATES = [
    {"Name": "Recall",
     "Front": '<div class="kind">{{Kind}}</div>{{Front}}',
     "Back": '{{FrontSide}}<hr id="answer"><b>{{Back}}</b>'
             '<div class="note">{{Note}}</div>{{tts en_US:English}}'},
    {"Name": "Write in English",
     "Front": '{{#Reverse}}<div class="kind">{{Kind}}: write it in English</div>'
              '{{Reverse}}{{/Reverse}}',
     "Back": '{{FrontSide}}<hr id="answer"><b>{{English}}</b>'
             '<div class="note">{{Note}}</div>{{tts en_US:English}}'},
]


def build(kind, front, back, note):
    spoken, reverse = KINDS[kind]
    esc = lambda t: html.escape(t, quote=False)
    f = {"Front": esc(front), "Back": esc(back), "Note": esc(note), "Kind": kind}
    f["English"] = f[spoken]
    f["Reverse"] = f["Back"] if reverse else ""
    return f


def append_csv(fields, kind, date):
    if os.path.exists(CSV_PATH):
        with open(CSV_PATH, encoding="utf-8") as f:
            if f"#notetype:{MODEL}" not in f.read(300):
                f.close()
                os.rename(CSV_PATH, CSV_PATH.replace(".csv", "-basic.csv"))
    new = not os.path.exists(CSV_PATH)
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        if new:
            f.write(f"#separator:Comma\n#html:true\n#notetype:{MODEL}\n"
                    f"#deck:{DECK}\n#columns:{','.join(FIELDS)},Tags\n"
                    f"#tags column:{len(FIELDS) + 1}\n")
        csv.writer(f).writerow([fields[k] for k in FIELDS] + [f"english-coach {kind} {date}"])


def anki(action, **params):
    body = json.dumps({"action": action, "version": 6, "params": params}).encode()
    req = urllib.request.Request(ANKI_URL, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=2) as r:
        out = json.load(r)
    if out.get("error"):
        raise RuntimeError(out["error"])
    return out["result"]


def ensure_model():
    if MODEL not in anki("modelNames"):
        anki("createModel", modelName=MODEL, inOrderFields=FIELDS, css=CSS,
             isCloze=False, cardTemplates=TEMPLATES)


def sync():
    if not os.path.exists(PENDING):
        return 0
    with open(PENDING, encoding="utf-8") as f:
        items = [json.loads(l) for l in f if l.strip()]
    if not items:
        return 0
    try:
        anki("createDeck", deck=DECK)
        ensure_model()
        notes = [{"deckName": DECK, "modelName": MODEL, "fields": i["fields"],
                  "tags": ["english-coach", i["kind"]],
                  "options": {"allowDuplicate": False}} for i in items]
        anki("addNotes", notes=notes)  # duplicates come back as null, fine
    except Exception:
        return -1  # Anki closed or AnkiConnect missing: keep pending
    os.remove(PENDING)
    return len(items)


def main():
    if sys.argv[1:] == ["--sync"]:
        n = sync()
        print("anki not reachable, cards kept pending" if n < 0 else f"synced {n}")
        return
    args, kind = sys.argv[1:], "fix"
    if args[:1] == ["--type"] and len(args) > 1:
        kind, args = args[1], args[2:]
    if len(args) != 3 or kind not in KINDS:
        sys.exit(__doc__)
    fields = build(kind, *(a.strip() for a in args))
    append_csv(fields, kind, datetime.date.today().isoformat())
    with open(PENDING, "a", encoding="utf-8") as f:
        f.write(json.dumps({"fields": fields, "kind": kind}) + "\n")
    n = sync()
    print("logged (csv + anki)" if n > 0 else "logged (csv; anki pending)")


if __name__ == "__main__":
    main()
