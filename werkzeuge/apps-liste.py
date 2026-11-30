#!/usr/bin/env python3
"""apps-liste.py – welche Web-Apps es unter blattbau r/ gibt, gelesen aus den Seiten selbst. Ohne Modell.

Anlass: Paket „Gleichziehen B“ (W119, 30.11.2026; aufgabenbank bau/rueckmeldung-bestellchat.md, Einträge 30.11.): Der
Bestell-Chat baute für Nr. 11 die Parameter der Sinusfunktion auf Papier und kannte r/sinus/veraendern und r/sinus/graph
(W115, 29.11.) nicht – bankblatt.md „Web-App anbieten“ nannte eine handgepflegte, veraltete Liste. Seitdem ersetzt dieses
Skript die Liste: vor dem Bau eines Themas laufen lassen, passende Apps anbieten (bankblatt.md „Am Tisch“).

Liest jeden Ordner unter r/ mit einer index.html (auch tiefer, z. B. r/sinus/graph/): Ordnername, <title> und den ersten
Kopfkommentar <!-- … --> (wofür, Anlass, Aufbau). Ordner ohne index.html (katex = Bibliothek, t = Lösungsseiten, sinus =
Sammelordner) stehen am Ende als „keine App“. r/index.html selbst ist die Lösungsseite (Buchstabe L) und keine App.

    python3 werkzeuge/apps-liste.py                     alle Apps, je App ein Absatz
    python3 werkzeuge/apps-liste.py --thema "Sinus"     nur Apps, deren Ordner, Titel oder Kopfkommentar eines der Wörter
                                                        enthält (Groß/klein und Umlaute egal; mehrere Wörter = oder;
                                                        „Sinusfunktion“ findet auch r/sinus/…)
    python3 werkzeuge/apps-liste.py --json              dasselbe als JSON (Liste von {ordner, url, titel, kopf, art,
                                                        signal, zettel})
    python3 werkzeuge/apps-liste.py --kurz              eine Zeile je App

Felder: art = „üben“ (Seite meldet über r/signal.js, Ablauf richtig/falsch/Lösung zeigen), „entdecken“ (Schieber,
Animation, kein Prüfen) oder „runde“ (r/runde, Daten aus aufgabenbank runde.py); zettel = QR-Zettel, der schon liegt
(r/zettel-<ordner>.pdf oder <eltern>/zettel-<name>.pdf). Neue Zettel setzt aufgabenbank `qrmarke.py zettel`.
"""
import argparse, html, json, os, re, sys, unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HIER, "..", "r"))
SEITE = "https://hz-0801.github.io/blattbau/r/"


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = t.replace("ß", "ss")
    return "".join(c for c in t if not unicodedata.combining(c))


def passt(woerter, text):
    """Ein Wort passt, wenn es im Text steht oder ein Textwort (ab 5 Buchstaben) sein Anfang ist: „Sinusfunktion“ findet
    r/sinus/graph, „Trigonometrie“ findet r/trigo."""
    t = norm(text)
    tw = set(re.findall(r"\w+", t))
    return any(w in t or any(len(x) >= 5 and w.startswith(x) for x in tw) for w in woerter)


def lies(pfad):
    s = open(pfad, encoding="utf-8").read()
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    titel = html.unescape(m.group(1).strip()) if m else ""
    m = re.search(r"<!--(.*?)-->", s, re.S)
    kopf = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    signal = "signal.js" in s
    return titel, kopf, signal


def art(ordner, kopf, signal):
    if ordner == "runde":
        return "runde"
    if signal:
        return "üben"
    if re.search(r"\bEntdecken\b|Kein Prüfen|Schieber", kopf):
        return "entdecken"
    return "üben"


def zettel(ordner):
    teile = ordner.split("/")
    kand = [os.path.join(R, "zettel-%s.pdf" % ordner.replace("/", "-"))]
    if len(teile) > 1:
        kand.append(os.path.join(R, *teile[:-1], "zettel-%s.pdf" % teile[-1]))
    return [os.path.relpath(k, os.path.dirname(R)) for k in kand if os.path.exists(k)]


def sammle():
    apps, ohne = [], []
    for wurzel, dirs, files in os.walk(R):
        dirs.sort()
        rel = os.path.relpath(wurzel, R).replace(os.sep, "/")
        if rel == ".":
            continue
        if rel.split("/")[0] in ("katex", "t") and rel not in ("katex", "t"):
            dirs[:] = []
            continue
        if "index.html" in files:
            titel, kopf, signal = lies(os.path.join(wurzel, "index.html"))
            apps.append({"ordner": rel, "url": SEITE + rel + "/", "titel": titel, "kopf": kopf,
                         "art": art(rel, kopf, signal), "signal": signal, "zettel": zettel(rel)})
        else:
            grund = {"katex": "Bibliothek (Formelsatz)", "t": "Lösungsseiten der Blätter"}.get(
                rel, "Daten" if rel.endswith("/daten") else "Sammelordner")
            ohne.append({"ordner": rel, "grund": grund})
        if rel in ("katex", "t"):
            dirs[:] = []
    return apps, ohne


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--thema", help="Wörter, nach denen gefiltert wird (oder)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--kurz", action="store_true")
    a = ap.parse_args()
    if not os.path.isdir(R):
        sys.exit("HALT: r/ nicht gefunden: " + R)
    apps, ohne = sammle()
    alle = len(apps)
    if a.thema:
        woerter = [norm(w) for w in re.findall(r"\w+", a.thema) if len(w) > 2] or [norm(a.thema)]
        apps = [x for x in apps if passt(woerter, " ".join((x["ordner"], x["titel"], x["kopf"])))]
    if a.json:
        print(json.dumps({"apps": apps, "keine_app": ohne, "gesamt": alle}, ensure_ascii=False, indent=1))
        return
    kopfzeile = "Web-Apps unter blattbau r/: %d%s" % (alle, " – passend zu „%s“: %d" % (a.thema, len(apps)) if a.thema else "")
    print(kopfzeile)
    for x in apps:
        z = " · Zettel " + ", ".join(x["zettel"]) if x["zettel"] else ""
        if a.kurz:
            print("  r/%-22s %-9s %s" % (x["ordner"] + "/", x["art"], x["titel"]))
            continue
        print("\nr/%s/  (%s%s)\n  %s\n  %s" % (x["ordner"], x["art"], z, x["titel"], x["url"]))
        if x["kopf"]:
            print("  " + (x["kopf"][:420] + (" …" if len(x["kopf"]) > 420 else "")))
    if not a.thema:
        print("\nkeine App: " + ", ".join("r/%s/ (%s)" % (o["ordner"], o["grund"]) for o in ohne))
    elif not apps:
        print("keine passende App – ohne --thema laufen lassen und selbst sehen")


if __name__ == "__main__":
    main()
