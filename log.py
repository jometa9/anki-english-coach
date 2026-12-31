#!/usr/bin/env python3
"""English coach logger.

Usage:
  log.py "original" "corrected" "reason"   log one mistake
  log.py --sync                            retry pushing pending cards to Anki

Every entry is appended to ~/Desktop/english-mistakes.csv (Anki-importable).
It is also pushed to Anki via AnkiConnect (localhost:8765) when Anki is open;
otherwise it waits in pending.jsonl and is retried on the next call.
"""
import csv, datetime, html, json, os, sys, urllib.request

HOME = os.path.expanduser("~")
CSV_PATH = os.path.join(HOME, "Desktop", "english-mistakes.csv")
PENDING = os.path.join(HOME, ".english-coach", "pending.jsonl")
DECK = "English::Mistakes"
ANKI_URL = "http://127.0.0.1:8765"


def card(original, corrected, reason):
    front = html.escape(original)
    back = f"<b>{html.escape(corrected)}</b><br><i>{html.escape(reason)}</i>"
    return front, back


def append_csv(front, back, date):
    new = not os.path.exists(CSV_PATH)
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        if new:
            f.write("#separator:Comma\n#html:true\n#notetype:Basic\n"
                    f"#deck:{DECK}\n#tags column:3\n")
        csv.writer(f).writerow([front, back, f"english-coach {date}"])


def anki(action, **params):
    body = json.dumps({"action": action, "version": 6, "params": params}).encode()
    req = urllib.request.Request(ANKI_URL, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=2) as r:
        out = json.load(r)
    if out.get("error"):
        raise RuntimeError(out["error"])
    return out["result"]


def sync():
    if not os.path.exists(PENDING):
        return 0
    with open(PENDING, encoding="utf-8") as f:
        items = [json.loads(l) for l in f if l.strip()]
    if not items:
        return 0
    try:
        anki("createDeck", deck=DECK)
        notes = [{"deckName": DECK, "modelName": "Basic",
                  "fields": {"Front": i["front"], "Back": i["back"]},
                  "tags": ["english-coach"],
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
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    original, corrected, reason = (a.strip() for a in sys.argv[1:])
    date = datetime.date.today().isoformat()
    front, back = card(original, corrected, reason)
    append_csv(front, back, date)
    with open(PENDING, "a", encoding="utf-8") as f:
        f.write(json.dumps({"front": front, "back": back}) + "\n")
    n = sync()
    print("logged (csv + anki)" if n > 0 else "logged (csv; anki pending)")


if __name__ == "__main__":
    main()
