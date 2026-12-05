#!/usr/bin/env python3
"""lesbarkeit.py – fünf zählbare Lesbarkeitsmaße je Seite eines gesetzten PDFs, ohne Modell. Hinweis, kein Urteil.

Anlass: W120 Endspurt (30.11.2026), befunde-L Stichprobe 2 „Wie erkennst du, ob etwas leserlich ist?“; Maße und Schwellen aus
aufgabenbank bau/recherche-uebersicht-2026-11-30.md Teil 4. Die Schwellen sind abgeleitet, nicht belegt (Recherche Teil 1.6):
VORLÄUFIG, geeicht an den Testblättern W120 (bau/lesbarkeit-eichung-2026-11-30.md); nachstellen nach dem Urteil L.
Form: blattbau bauanweisung.md „Seiten und Länge“ (30.11.5: auf einen Blick lesbar vor der Länge).

    python3 werkzeuge/lesbarkeit.py <blatt.pdf> [--tex <quelle.tex>] [--seiten 1-3] [--alle]

Gezählt wird je Seite (pdftotext -bbox-layout; Kopf- und Fußband ohne: Initialen, Kennung, Seitenzahl, Ergebnisse kopfüber):
  1. Wörter je Eintrag – Eintrag = Zeile im Satz (poppler-Zeile, Spalten getrennt); Textwörter je Eintrag, Median und Max
  2. längster Satz – Satz endet an . ! ? :, an einer kurzen Zeile (Absatz- oder Punktende) oder vor a) / 1. / •;
     Länge = Textwörter + Formelstücke (eine Folge von Formeltoken zählt als ein Wort)
  3. Textwörter je Seite – Token aus mindestens zwei Buchstaben, ohne Ziffern und Rechenzeichen, nicht sin/cos/ln …
  4. Textanteil – Textwörter : (Textwörter + Formelstücke + 10 je Skizze); Formelstück = Folge von Formeltoken in einer
     Zeile (pdftotext zerlegt Formeln in Einzelzeichen, darum nicht je Token); Skizze = zusammenhängende Grafik ohne Text
     (Bild der Seite, Wörter abgedeckt) ab 15 × 15 mm, nicht Rahmen, Linie oder QR-Code; Gitter und Tabellenlinien zählen
  5. Wiederholung – wörtlich wiederholte Zeilen (ab 4 Token) und Wendungen (ab 4 Wörtern, je Formelfolge ein Platzhalter,
     mindestens 3 Textwörter) auf derselben Seite; gezählt je verschiedene Wendung
Mit --tex: eine Zusatzzeile für das ganze Dokument aus der Quelle (Textwörter außerhalb Mathe, Skizzen, Kästen, Tabellen);
  ohne Schwelle, nur zum Gegenlesen (grob: Makros, die Mathe ohne $ setzen, zählen als Text).
Ausgabe: je Seite eine Zeile, am Ende „OK“ oder die Liste der Überschreitungen. Ausgang 1 bei Überschreitung, 2 bei Fehler.
--alle: auch Seiten ohne Text (leere Seiten werden sonst übersprungen).
"""
import argparse, os, re, statistics, subprocess, sys, tempfile

# Schwellen – VORLÄUFIG (Recherche Teil 4, abgeleitet; Eichung bau/lesbarkeit-eichung-2026-11-30.md)
EINTRAG_MEDIAN_MAX = 8      # Wörter je Eintrag, Median
EINTRAG_MAX = 12            # Wörter je Eintrag, längster
SATZ_MAX = 15               # Wörter im längsten Satz (Hamburger Modell 10–15)
TEXTWOERTER_MAX = 120       # Textwörter je Seite
TEXTANTEIL_MAX = 0.40       # Textwörter : (Text + Formelstücke + 10 je Skizze)
WIEDERHOLUNG_MAX = 2        # wiederholte Zeilen + Wendungen je Seite
WORT_JE_SKIZZE = 10         # Gewicht einer Skizze im Textanteil (Recherche Teil 4)
WENDUNG_N = 4               # Wendung = so viele Wörter in Folge

# Satzgrößen (pt, A4 = 595 × 842)
KOPF_PT = 34                # oberes Band: Initialen (y ≈ 21)
FUSS_PT = 62                # unteres Band: Ergebnisse kopfüber (y ≈ 791), Seitenzahl, Kennung
KURZE_ZEILE = 0.70          # Zeile endet vor 70 % der Blockbreite → Satz- oder Punktende
DPI = 50                    # Bild für die Skizzensuche
ZELLE_PX = 4                # Zelle ≈ 2 mm
SKIZZE_MM = 15              # kleinste Skizze (Breite und Höhe)
TINTE = 128                 # Grauwert darunter = Tinte (hellgraue Kästen zählen nicht)

MATHEWOERTER = {"sin", "cos", "tan", "cot", "ln", "log", "lg", "lim", "max", "min", "exp", "arcsin", "arccos", "arctan",
                "det", "mod", "ggt", "kgv", "rad", "deg", "dx", "dy", "dt"}
ABKUERZUNG = {"z.", "b.", "d.", "h.", "bzw.", "nr.", "ca.", "vgl.", "s.", "u.", "a.", "usw.", "evtl.", "ggf.", "inkl.",
              "max.", "min.", "bsp.", "std.", "min"}
WORT = re.compile(r"^[„“\"'(\[]*([A-Za-zÄÖÜäöüß]{2,}(?:[-–][A-Za-zÄÖÜäöüß]+)*-?)[.,;:!?)\]“\"'…]*$")
SATZENDE = re.compile(r"[.!?:]['“\")]*$")
MARKE = re.compile(r"^(?:[a-z]\)|\d+[.)]|[•–·]|\(?[ivx]+\))$")


def art(tok):
    """'text', 'formel' oder None (Satzzeichen, Marke)."""
    if MARKE.match(tok):
        return None
    m = WORT.match(tok)
    if m:
        w = m.group(1).lower().rstrip("-")
        return "formel" if w in MATHEWOERTER else "text"
    if re.fullmatch(r"[.,;:!?…„“\"'()\[\]–-]+", tok):
        return None
    return "formel"


def seiten_lesen(pdf, erste=None, letzte=None):
    """pdftotext -bbox-layout → [ {breite, hoehe, bloecke: [[zeile: {x0,y0,x1,y1,woerter:[(t,x0,y0,x1,y1)]}]]} ]"""
    cmd = ["pdftotext", "-bbox-layout"]
    if erste:
        cmd += ["-f", str(erste)]
    if letzte:
        cmd += ["-l", str(letzte)]
    r = subprocess.run(cmd + [pdf, "-"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("lesbarkeit.py: pdftotext scheitert: %s" % r.stderr.strip())
    zahl = lambda s: float(s)
    seiten = []
    for pm in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', r.stdout, re.S):
        s = {"breite": zahl(pm.group(1)), "hoehe": zahl(pm.group(2)), "bloecke": []}
        for bm in re.finditer(r"<block [^>]*>(.*?)</block>", pm.group(3), re.S):
            blk = []
            for lm in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>',
                                  bm.group(1), re.S):
                ws = [(unent(w.group(5)), zahl(w.group(1)), zahl(w.group(2)), zahl(w.group(3)), zahl(w.group(4)))
                      for w in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">'
                                           r"([^<]*)</word>", lm.group(5))]
                y0, y1 = zahl(lm.group(2)), zahl(lm.group(4))
                if y1 < KOPF_PT or y0 > s["hoehe"] - FUSS_PT or not ws:
                    continue
                blk.append({"x0": zahl(lm.group(1)), "y0": y0, "x1": zahl(lm.group(3)), "y1": y1, "woerter": ws})
            if blk:
                s["bloecke"].append(blk)
        seiten.append(s)
    return seiten


def unent(t):
    return t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")


def saetze(blk):
    """Sätze eines Blocks als Listen von Token."""
    links = min(z["x0"] for z in blk)
    breite = max(z["x1"] for z in blk) - links or 1
    aus, cur = [], []
    for i, z in enumerate(blk):
        toks = [w[0] for w in z["woerter"]]
        for j, t in enumerate(toks):
            if MARKE.match(t) and j == 0 and cur:
                aus.append(cur)
                cur = []
            cur.append(t)
            if SATZENDE.search(t) and t.lower() not in ABKUERZUNG and not re.fullmatch(r"\d+\.|\.+", t):
                aus.append(cur)
                cur = []
        kurz = (z["x1"] - links) < KURZE_ZEILE * breite
        if cur and (kurz or i == len(blk) - 1):
            aus.append(cur)
            cur = []
    return [x for x in aus if x]


def satzlaenge(toks):
    n, in_formel = 0, False
    for t in toks:
        a = art(t)
        if a == "text":
            n += 1
            in_formel = False
        elif a == "formel":
            if not in_formel:
                n += 1
            in_formel = True
    return n


def norm(t):
    return re.sub(r"[.,;:!?„“\"'()]+$|^[„“\"'(]+", "", t).lower()


def wiederholungen(seite):
    """(Zeilen, Wendungen): wörtlich doppelte Zeilen ab 4 Token, verschiedene doppelte Wendungen ab WENDUNG_N Wörtern."""
    zeilen = {}
    for blk in seite["bloecke"]:
        for z in blk:
            toks = tuple(norm(w[0]) for w in z["woerter"] if art(w[0]))
            if len(toks) >= 4:
                zeilen[toks] = zeilen.get(toks, 0) + 1
    z_doppelt = [" ".join(k) for k, v in zeilen.items() if v > 1]
    # Folge je Block, Formelfolge = ein Platzhalter
    folgen = []
    for blk in seite["bloecke"]:
        f = []
        for z in blk:
            for w in z["woerter"]:
                a = art(w[0])
                if a == "text":
                    f.append(norm(w[0]))
                elif a == "formel" and (not f or f[-1] != "‹F›"):
                    f.append("‹F›")
        folgen.append(f)
    zahl = {}
    for f in folgen:
        for i in range(len(f) - WENDUNG_N + 1):
            g = tuple(f[i:i + WENDUNG_N])
            if sum(1 for x in g if x != "‹F›") >= WENDUNG_N - 1:
                zahl[g] = zahl.get(g, 0) + 1
    doppelt = {g for g, v in zahl.items() if v > 1}
    wendungen, gesehen = [], set()
    for f in folgen:                          # maximale Läufe doppelter Wendungen, je Text einmal
        i = 0
        while i <= len(f) - WENDUNG_N:
            if tuple(f[i:i + WENDUNG_N]) in doppelt:
                j = i
                while j + 1 <= len(f) - WENDUNG_N and tuple(f[j + 1:j + 1 + WENDUNG_N]) in doppelt:
                    j += 1
                txt = " ".join(f[i:j + WENDUNG_N])
                if txt not in gesehen and not any(txt in x for x in gesehen):
                    gesehen.add(txt)
                    if not any(txt in x for x in z_doppelt):
                        wendungen.append(txt)
                i = j + 1
            else:
                i += 1
    return z_doppelt, wendungen


def skizzen(pdf, nr, seite):
    """Zahl der Skizzen auf Seite nr: Bild ohne Wörter, Zellen à 2 mm, Komponenten ab SKIZZE_MM, ohne Rahmen, Linie, QR."""
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        ziel = os.path.join(tmp, "s")
        subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-f", str(nr), "-l", str(nr), "-singlefile", "-png", pdf, ziel],
                       capture_output=True)
        try:
            img = np.array(Image.open(ziel + ".png").convert("L"))
        except OSError:
            return None
    f = DPI / 72.0
    tinte = img < TINTE
    h, b = tinte.shape
    tinte[:int(KOPF_PT * f), :] = False
    tinte[int((seite["hoehe"] - FUSS_PT) * f):, :] = False
    for blk in seite["bloecke"]:
        for z in blk:
            for w in z["woerter"]:
                x0, y0, x1, y1 = (int(w[1] * f) - 1, int(w[2] * f) - 1, int(w[3] * f) + 2, int(w[4] * f) + 2)
                tinte[max(0, y0):y1, max(0, x0):x1] = False
    zh, zb = h // ZELLE_PX, b // ZELLE_PX
    zellen = tinte[:zh * ZELLE_PX, :zb * ZELLE_PX].reshape(zh, ZELLE_PX, zb, ZELLE_PX)
    dicht = zellen.sum(axis=(1, 3))
    belegt = dicht > 0
    mm_zelle = ZELLE_PX / DPI * 25.4
    min_z = int(SKIZZE_MM / mm_zelle)
    gesehen = np.zeros_like(belegt)
    n = 0
    for y in range(zh):
        for x in range(zb):
            if not belegt[y, x] or gesehen[y, x]:
                continue
            stapel, teil = [(y, x)], []
            gesehen[y, x] = True
            while stapel:
                cy, cx = stapel.pop()
                teil.append((cy, cx))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < zh and 0 <= nx < zb and belegt[ny, nx] and not gesehen[ny, nx]:
                            gesehen[ny, nx] = True
                            stapel.append((ny, nx))
            ys = [p[0] for p in teil]
            xs = [p[1] for p in teil]
            y0, y1, x0, x1 = min(ys), max(ys), min(xs), max(xs)
            if y1 - y0 + 1 < min_z or x1 - x0 + 1 < min_z:
                continue                                  # Linie, Strich, kleines Zeichen
            rand = sum(1 for (py, px) in teil if py in (y0, y1) or px in (x0, x1))
            if rand >= 0.8 * len(teil):
                continue                                  # Rahmen um Text
            px = sum(int(dicht[py, px_]) for (py, px_) in teil)
            if px > 0.35 * (y1 - y0 + 1) * (x1 - x0 + 1) * ZELLE_PX * ZELLE_PX:
                continue                                  # QR-Code (dicht)
            n += 1
    return n


def tex_zeile(pfad):
    s = open(pfad, encoding="utf-8").read()
    s = re.sub(r"(?<!\\)%.*", "", s)
    if "\\begin{document}" in s:
        s = s.split("\\begin{document}", 1)[1]
    skizzen_ = len(re.findall(r"\\begin\{tikzpicture\}|\\includegraphics", s))
    kaesten = len(re.findall(r"\\begin\{(?:tcolorbox|mbkasten|kasten|merke|beachte)\}|\\fbox|\\colorbox|\\fcolorbox", s))
    tabellen = len(re.findall(r"\\begin\{(?:tabular|tabularx|longtable)\}", s))
    t = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", " ", s, flags=re.S)
    formeln = len(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|\\\[.*?\\\]|\\\(.*?\\\)", t, flags=re.S))
    t = re.sub(r"\$\$.*?\$\$|\$[^$]+\$|\\\[.*?\\\]|\\\(.*?\\\)", " ", t, flags=re.S)
    t = re.sub(r"\\begin\{(align|equation|gather|multline|array|pmatrix)\*?\}.*?\\end\{\1\*?\}", " ", t, flags=re.S)
    t = re.sub(r"\\(?:begin|end|label|ref|includegraphics|vspace|hspace|setlength|newcommand|renewcommand|qrcode|"
               r"input|usepackage|color|fontsize)\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})*", " ", t)
    t = re.sub(r"\\[A-Za-z]+\*?", " ", t)
    woerter = [w for w in re.split(r"\s+", re.sub(r"[{}\[\]&~\\]", " ", t)) if w and art(w) == "text"]
    nenner = len(woerter) + formeln + WORT_JE_SKIZZE * skizzen_
    return ("TeX %s: Textwörter %d, Formelstücke %d, Skizzen %d, Kästen %d, Tabellen %d, Textanteil %d %% (ohne Schwelle)"
            % (os.path.basename(pfad), len(woerter), formeln, skizzen_, kaesten, tabellen,
               round(100 * len(woerter) / nenner) if nenner else 0))


def messe(pdf, erste=None, letzte=None, alle=False):
    """Liste je Seite: dict mit Maßen und Überschreitungen."""
    erg = []
    for k, s in enumerate(seiten_lesen(pdf, erste, letzte)):
        nr = (erste or 1) + k
        eintr, tw, ft, lsatz, lsatz_txt = [], 0, 0, 0, ""
        for blk in s["bloecke"]:
            for z in blk:
                arten = [x for x in (art(w[0]) for w in z["woerter"]) if x]
                n = arten.count("text")
                tw += n
                ft += sum(1 for i, x in enumerate(arten) if x == "formel" and (i == 0 or arten[i - 1] != "formel"))
                if n:
                    eintr.append(n)
            for st in saetze(blk):
                l_ = satzlaenge(st)
                if l_ > lsatz:
                    lsatz, lsatz_txt = l_, " ".join(st)
        if not alle and tw + ft == 0:
            continue
        sk = skizzen(pdf, nr, s)
        nenner = tw + ft + WORT_JE_SKIZZE * (sk or 0)
        anteil = tw / nenner if nenner else 0.0
        zd, wd = wiederholungen(s)
        med = statistics.median(eintr) if eintr else 0
        mx = max(eintr) if eintr else 0
        ueber = []
        if med > EINTRAG_MEDIAN_MAX:
            ueber.append("Eintrag Median %g > %d" % (med, EINTRAG_MEDIAN_MAX))
        if mx > EINTRAG_MAX:
            ueber.append("Eintrag max %d > %d" % (mx, EINTRAG_MAX))
        if lsatz > SATZ_MAX:
            ueber.append("Satz %d > %d („%s“)" % (lsatz, SATZ_MAX, kuerze(lsatz_txt)))
        if tw > TEXTWOERTER_MAX:
            ueber.append("Textwörter %d > %d" % (tw, TEXTWOERTER_MAX))
        if anteil > TEXTANTEIL_MAX:
            ueber.append("Textanteil %.1f %% > %d %%" % (100 * anteil, round(100 * TEXTANTEIL_MAX)))
        if len(zd) + len(wd) > WIEDERHOLUNG_MAX:
            ueber.append("Wiederholung %d > %d (%s)" % (len(zd) + len(wd), WIEDERHOLUNG_MAX,
                                                         "; ".join(kuerze(x, 40) for x in (zd + wd)[:3])))
        erg.append({"seite": nr, "eintraege": len(eintr), "median": med, "max": mx, "satz": lsatz, "text": tw,
                    "formel": ft, "skizzen": sk, "anteil": anteil, "wdh": len(zd) + len(wd), "ueber": ueber})
    return erg


def kuerze(t, n=60):
    return t if len(t) <= n else t[:n - 1] + "…"


def zeile(e):
    return ("S.%d  Einträge %d (Median %g, max %d) · Satz max %d · Textwörter %d · Formelstücke %d · Skizzen %s · "
            "Textanteil %d %% · Wiederholung %d · %s" % (
                e["seite"], e["eintraege"], e["median"], e["max"], e["satz"], e["text"], e["formel"],
                "?" if e["skizzen"] is None else e["skizzen"], round(100 * e["anteil"]), e["wdh"],
                "ok" if not e["ueber"] else "%d über" % len(e["ueber"])))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--tex", help="TeX-Quelle: Zusatzzeile für das ganze Dokument")
    ap.add_argument("--seiten", help="z. B. 1-3 oder 2")
    ap.add_argument("--alle", action="store_true", help="auch Seiten ohne Text zeigen")
    a = ap.parse_args()
    if not os.path.exists(a.pdf):
        print("lesbarkeit.py: PDF fehlt: %s" % a.pdf, file=sys.stderr)
        sys.exit(2)
    erste = letzte = None
    if a.seiten:
        m = re.fullmatch(r"(\d+)(?:-(\d+))?", a.seiten)
        if not m:
            print("lesbarkeit.py: --seiten wie 1-3", file=sys.stderr)
            sys.exit(2)
        erste, letzte = int(m.group(1)), int(m.group(2) or m.group(1))
    erg = messe(a.pdf, erste, letzte, a.alle)
    print("Lesbarkeit %s (Schwellen vorläufig: Eintrag Median ≤ %d, max ≤ %d · Satz ≤ %d · Textwörter ≤ %d · "
          "Textanteil ≤ %d %% · Wiederholung ≤ %d)" % (os.path.basename(a.pdf), EINTRAG_MEDIAN_MAX, EINTRAG_MAX, SATZ_MAX,
                                                       TEXTWOERTER_MAX, round(100 * TEXTANTEIL_MAX), WIEDERHOLUNG_MAX))
    for e in erg:
        print(zeile(e))
    if a.tex:
        print(tex_zeile(a.tex))
    ueber = [(e["seite"], u) for e in erg for u in e["ueber"]]
    if not ueber:
        print("OK")
        return
    print("Überschreitungen: %d" % len(ueber))
    for s, u in ueber:
        print("  – S.%d: %s" % (s, u))
    sys.exit(1)


if __name__ == "__main__":
    main()
