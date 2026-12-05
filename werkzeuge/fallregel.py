#!/usr/bin/env python3
"""fallregel.py – Fallregeln „X gesucht → Rechenart“ in Blockdaten, Gebietsdateien und Blättern finden.

Regel: mathe-nachhilfe gemeinsam.md „Umstellen vor Auswendiglernen“ (plan.md Register 14.11.8): Aus einer Formel wird nach
der gesuchten Größe umgestellt; Fallregeln, die je gesuchter Größe oder je Platz im Bruch eine andere Rechnung vorschreiben
(„Kathete gesucht → minus“, „gesuchte Seite oben: mal, unten: geteilt“), stehen weder im Katalog noch auf einem Blatt.
Proben und Übungen, in denen der Schüler selbst entscheidet („mal oder geteilt?“), bleiben.
Anlass: W122 (01.12.2026, plan.md § 4 Weg Schritt 0). Der Block „Seite berechnen“ trug die Regel in Idee und Algorithmus,
die Gebietsdatei Trigonometrie in der Blocktabelle; kein Werkzeug merkte es (aufgabenbank-privat
bau/stand-plan-2026-11-30/plan.md § 4.1 Nr. 1). Im Katalog prüft mathe-nachhilfe katalog/_pruef_katalog.py den Merkkasten.

    python3 werkzeuge/fallregel.py <Datei oder Ordner> …     Treffer mit Ort; Ausgang 1 bei Treffern, 0 ohne
    python3 werkzeuge/fallregel.py --selbsttest              prüft das Muster an festen Sätzen (Ausgang 1 bei Abweichung)

Gelesen werden .json (alle Texte außer den Feldern quelle und quellen – dort steht, woher etwas stammt, nichts fürs Blatt)
und .md, .tex, .txt, .csv zeilenweise. Ordner werden durchlaufen; .git und node_modules nicht.
Der Setzer blockblatt-satz.py ruft treffer_in_daten() bei jedem Satz und meldet jeden Treffer – Meldung ohne Halt, weil ein
Wortmuster irren kann (Register 25.11.8: Halt nur bei Datenfehlern; der Kritiker beurteilt jede Meldung).
"""
import json, os, re, sys

RECHENART = (r"(?:(?:erst|zuerst|dann)\s+)?\b(?:plus|minus|mal|geteilt|addier\w*|subtrahier\w*|abzieh\w*|multiplizier\w*|"
             r"dividier\w*|teilen)\b(?!\s+oder\b)")
FALL = (r"(?:\bgesucht\w*[^.;¶]{0,40}?|\bsteht\s+(?:sie|er|es)\s+(?:oben|unten)|\b(?:oben|unten)\b|"
        r"\bim\s+(?:Zähler|Nenner)\b)")
TRENNER = r"\s*(?:→|⇒|:|–|—|\s-\s)\s*"
MUSTER = re.compile(FALL + TRENNER + RECHENART, re.I)
OHNE_FELD = {"quelle", "quellen"}
ENDUNGEN = (".json", ".md", ".tex", ".txt", ".csv")


def glatt(text):
    """TeX so weit glätten, dass das Wortmuster greift: Pfeile als Zeichen, Zeilenwechsel als Grenze ¶, $ und \\, weg."""
    t = re.sub(r"\\(?:to|rightarrow|Rightarrow|Longrightarrow|longrightarrow)\b", "→", text)
    t = re.sub(r"\\\\|\\newline\b|\\par\b|\n", " ¶ ", t)
    t = re.sub(r"\\[,;:! ]|\$|\\(?:text|textbf|emph|mathrm)\b|[{}]", " ", t)
    return re.sub(r"[ \t]+", " ", t)


def treffer_in_text(text):
    """Liste der Fundstellen (Wortlaut, höchstens 80 Zeichen) in einem Text."""
    t = glatt(text)
    return [t[max(0, m.start() - 10):m.end() + 20].strip(" ¶")[:80] for m in MUSTER.finditer(t)]


def treffer_in_daten(d, ort=""):
    """Blockdaten (JSON) durchlaufen; Rückgabe [(Feldpfad, Wortlaut)]. Felder quelle/quellen bleiben außen vor."""
    aus = []
    if isinstance(d, dict):
        for k, v in d.items():
            if k in OHNE_FELD or k.endswith("_tikz"):
                continue
            aus += treffer_in_daten(v, "%s.%s" % (ort, k) if ort else k)
    elif isinstance(d, list):
        for i, v in enumerate(d):
            aus += treffer_in_daten(v, "%s[%d]" % (ort, i))
    elif isinstance(d, str):
        aus += [(ort, w) for w in treffer_in_text(d)]
    return aus


def treffer_in_datei(pfad):
    if pfad.endswith(".json"):
        try:
            return treffer_in_daten(json.load(open(pfad, encoding="utf-8")))
        except (OSError, ValueError):
            return []
    aus = []
    try:
        for n, z in enumerate(open(pfad, encoding="utf-8", errors="replace"), 1):
            aus += [("Z. %d" % n, w) for w in treffer_in_text(z)]
    except OSError:
        pass
    return aus


SELBSTTEST = [
    (True, r"Steht sie oben: mal.\\ Steht sie unten: erst mal, dann geteilt."),
    (True, r"gesuchte Seite oben: mal den Nenner\newline gesuchte Seite unten: mal die gesuchte Seite, dann geteilt"),
    (True, "eine Seite aus Winkel und Seite; gesuchte Seite oben → mal, unten → geteilt"),
    (True, "Kathete gesucht → minus"),
    (True, r"Hypotenuse gesucht $\Rightarrow$ addieren"),
    (True, "Steht die gesuchte Größe im Nenner: dividieren."),
    (False, r"Gesucht: $a$"),
    (False, r"Gegeben: $\alpha = 52^\circ$, $c = 7{,}4\,\text{cm}$\par Gesucht: $b$"),
    (False, r"Nimm das Verhältnis mit der gegebenen und der gesuchten Seite:\\ Hypotenuse dabei – $\sin$ oder $\cos$"),
    (False, "Gleichung hinschreiben, einsetzen, nach der gesuchten Seite umstellen."),
    (False, r"&\text{Zeile 2: geteilt durch}\ \sin 37^\circ\text{, nicht mal.}"),
    (False, "Die gesuchte Seite steht unten: mal oder geteilt? Entscheide."),
    (False, "nach der gesuchten Seite umstellen – sie steht im Zähler oder im Nenner"),
    (False, "Probe: Die Hypotenuse ist die längste Seite."),
]


def selbsttest():
    falsch = [(soll, s) for soll, s in SELBSTTEST if bool(treffer_in_text(s)) != soll]
    for soll, s in falsch:
        print("ABWEICHUNG – erwartet %s: %s" % ("Treffer" if soll else "keinen Treffer", s))
    print("Selbsttest: %d Sätze, %d Abweichungen" % (len(SELBSTTEST), len(falsch)))
    return 1 if falsch else 0


def main():
    if "--selbsttest" in sys.argv:
        sys.exit(selbsttest())
    ziele = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not ziele:
        print(__doc__)
        sys.exit(2)
    dateien = []
    for z in ziele:
        if os.path.isdir(z):
            for w, ordner, namen in os.walk(z):
                ordner[:] = [o for o in ordner if o not in (".git", "node_modules")]
                dateien += [os.path.join(w, n) for n in sorted(namen) if n.endswith(ENDUNGEN)]
        else:
            dateien.append(z)
    n = 0
    for p in dateien:
        for ort, wortlaut in treffer_in_datei(p):
            n += 1
            print("%s · %s: „%s“" % (p, ort, wortlaut))
    print("Fallregeln: %d Treffer in %d Dateien gelesen (Register 14.11.8)" % (n, len(dateien)))
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
