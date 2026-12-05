#!/usr/bin/env python3
"""qrmarke.py – gemeinsamer Baustein für QR-Code, Initialen und Kennung auf jedem Blatt, das rausgeht. Ohne Modell.

Anlass: Paket Montag (Lehrer 21.11.2026 W82, aufgabenbank-privat bau/befunde-blatt-2026-11-21.md Punkt 1–3; mathe-nachhilfe
plan.md Register 21.11.12). Am Blatt „Baumdiagramm – ganz leicht“ (Nr. 5, 19.11.): Kopf nur das Thema; QR-Code mit einem
Buchstaben in der Mitte statt Beschriftung – L führt zu den Lösungen (Rückmeldeseite), A zu einer Web-App; Initialen statt
„Nr. n“; die Kennung klein unten.

Form (eine Stelle für alle Werkzeuge – qr-blatt.py, kopftest.py, basiszettel-satz.py, runde.py, Prüfungsblatt von Hand):
  – Code oben rechts auf Seite 1, 20 mm, Fehlerkorrektur Stufe H (die stärkste: der Buchstabe deckt ≈ 6 % der Fläche),
    mit weißer Ruhezone; daneben steht nichts. Lesbarkeit prüft lesbar() mit OpenCV am gesetzten Blatt.
  – Kennung klein und grau unten rechts auf Seite 1.
  – Initialen klein und grau oben links auf jeder Seite („M.“, mit Nachnamen „M. K.“; als Text über --initialen,
    Spalte Name – ein Nachname dort wird mitgenommen). Nur auf die gelieferte Fassung gestempelt, nie in eine Datei, die
    öffentlich wird (die Sammel-PDF unter blattbau r/t/ bleibt ohne Initialen; Namen nie in diesem Repo; W147: keine Schülerliste).
Grenze: Was unter dem Code oder der Kennung läge, verschwindet unter der weißen Fläche – frei() meldet es, die Werkzeuge
halten dann an (HALT), statt ein Blatt mit verdecktem Text zu liefern.

Für die Werkzeuge:
  url_l(kennung, snr)            Adresse der Rückmeldeseite (Buchstabe L)
  ecke_tex(url, buchstabe, kennung)   TikZ-Überlagerung für Seite 1: Code oben rechts, Kennung unten rechts
  code_tex(url, buchstabe, hoehe_mm)  nur der Code mit Buchstabe (für Zettel)
  thema(titel)                   Titel ohne Niveau und interne Kürzel („Baumdiagramm – ganz leicht“ → „Baumdiagramm“)
  initialen(text)                „M.“ / „L. B.“ aus dem Text (--initialen), sonst ""
  frei(pdf, kennung)             Wörter unter Code oder Kennung auf Seite 1 (leer = frei)
  lesbar(pdf, url)               True/False; None, wenn OpenCV fehlt
  stempeln(pdf, initialen, sans) Initialen auf jede Seite der Datei (qpdf --overlay)

Kommandozeile (aus blattbau):
  python3 werkzeuge/qrmarke.py stempel <pdf> --kennung <k> [--snr <Nr>] [--initialen "F. K."] [--buchstabe L] [--aus <ziel ohne .pdf>]
      fertige A4-Datei (Prüfungsblatt aus bestellen.py): Code und Kennung auf Seite 1, Initialen auf jede Seite;
      hält an, wenn dort Text stünde oder der Code nicht lesbar ist; die Kennung des Kapitelblatts oben rechts darf weg:
      --verdecken PG50 A
  python3 werkzeuge/qrmarke.py zettel --url <Adresse> --titel "<Titel>" [--unter "Web-App"] --kennung <k> [--snr <Nr>] [--initialen "F. K."]
      --aus <ziel ohne .pdf>
      QR-Zettel A6 für eine Web-App unter blattbau r/ (welche es gibt: blattbau werkzeuge/apps-liste.py):
      Buchstabe A; dieselbe Form wie der Zettel einer Runde aus runde.py
  python3 werkzeuge/qrmarke.py probe        setzt Probecodes (kurze und längste Kennung, L und A) und liest sie zurück
"""
import argparse, html, os, re, shutil, subprocess, sys, tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
SEITE = "https://hz-0801.github.io/blattbau/r/"
MM = 72 / 25.4

# Lage auf A4 in mm vom Seitenrand (gemessen an den Blättern vom 19.11.: Kopfzeile des Alltagsblatts 7,3–10,5 mm)
QR_H = 20            # Kantenlänge des Codes
QR_RECHTS = 16       # rechter Seitenrand → rechte Kante des Codes
QR_OBEN = 7          # oberer Seitenrand → obere Kante des Codes
RUHE = 1.5           # weiße Ruhezone um den Code
ANTEIL = 0.24        # Kantenlänge des Buchstabenfelds im Verhältnis zum Code
INI_X, INI_Y = 18, 9.8       # Initialen: linker Satzrand, Grundlinie unter dem oberen Rand
KENN_X, KENN_Y = 18, 7       # Kennung: Abstand vom rechten Rand, Grundlinie über dem unteren Rand

# Feld, in dem außer Code und Kennung nichts stehen darf (x0, y0, x1, y1 in mm von oben links)
QR_FELD = (210 - QR_RECHTS - QR_H - RUHE, QR_OBEN - RUHE, 210 - QR_RECHTS + RUHE, QR_OBEN + QR_H + RUHE)
KENN_FELD = (210 - KENN_X - 45, 297 - KENN_Y - 4, 210 - KENN_X + 1, 297 - KENN_Y + 1.5)


def tex_url(url):
    return url.replace("\\", "").replace("#", r"\#").replace("&", r"\&").replace("%", r"\%")


def url_l(kennung, snr=""):
    return SEITE + "#t=" + kennung + ("&s=" + str(snr) if snr else "")


def code_tex(url, buchstabe, hoehe=QR_H, name="mbqr"):
    """TikZ-Befehle (in einer tikzpicture): Code mit weißer Ruhezone, Buchstabe in der Mitte. Ohne Lage: der Knoten steht
    am Ursprung (für Zettel)."""
    b = ANTEIL * hoehe
    pt = round(hoehe * 0.5, 1)          # 20 mm → 10 pt, 55 mm → 27,5 pt
    return (r"\node[inner sep=%smm,fill=white] (%s) {\qrcode[height=%dmm,level=H]{%s}};" % (RUHE, name, hoehe, tex_url(url))
            + r"\node[fill=white,draw=black,line width=%.2fpt,rounded corners=%.2fmm,minimum width=%.2fmm,minimum height=%.2fmm,"
              r"inner sep=0pt,font=\sffamily\bfseries\fontsize{%s}{%s}\selectfont] at (%s.center) {%s};"
            % (0.45 * hoehe / QR_H, 0.5 * hoehe / QR_H, b, b, pt, pt, name, buchstabe))


def ecke_tex(url, buchstabe, kennung, farbe="black!58"):
    """Überlagerung für Seite 1 (remember picture: zwei Läufe): Code oben rechts, Kennung klein unten rechts."""
    b = ANTEIL * QR_H
    pt = round(QR_H * 0.5, 1)
    return (r"\begin{tikzpicture}[remember picture,overlay]"
            r"\node[anchor=north east,inner sep=%smm,fill=white] (mbqr) at ([xshift=-%smm,yshift=-%smm]current page.north east)"
            r" {\qrcode[height=%dmm,level=H]{%s}};" % (RUHE, QR_RECHTS - RUHE, QR_OBEN - RUHE, QR_H, tex_url(url))
            + r"\node[fill=white,draw=black,line width=0.45pt,rounded corners=0.5mm,minimum width=%.2fmm,minimum height=%.2fmm,"
              r"inner sep=0pt,font=\sffamily\bfseries\fontsize{%s}{%s}\selectfont] at (mbqr.center) {%s};" % (b, b, pt, pt, buchstabe)
            + r"\node[anchor=base east,inner sep=0pt,font=\scriptsize,text=%s] at ([xshift=-%smm,yshift=%smm]current page.south east) {%s};"
            % (farbe, KENN_X, KENN_Y, kennung)
            + r"\end{tikzpicture}")


# Niveau-Wörter im Titel sieht der Schüler nicht (Befund 1: „das ist zu viel Information, die ein Schüler nicht sehen muss“)
NIVEAU = (r"(?:ganz\s+|sehr\s+)?(?:leicht|leichter|einfach|einfacher|schwer|schwerer|schwierig|anspruchsvoll)\b"
          r"|(?:nur\s+)?(?:der\s+|den\s+)?Kern\b|das\s+Wesentliche|Förder|für\s+Schwache|Basisniveau|Niveau\b")


def thema(titel):
    t = (titel or "").strip()
    t = re.sub(r"\s+[–-]\s+(?:%s).*$" % NIVEAU, "", t, flags=re.I)            # „Baumdiagramm – ganz leicht“
    t = re.sub(r"\s*\((?:%s)[^)]*\)" % NIVEAU, "", t, flags=re.I)             # „Parabeln (leicht)“
    t = re.sub(r"\s*\([^)]*\b[A-Za-z]\d+\b[^)]*\)", "", t)                    # interne Kürzel „(a2)“, „(Daten E4, L4-C)“
    t = re.sub(r"\s+\b[EL]\d+\b", "", t)                                      # „Funktionsklassen E2 · …“
    return re.sub(r"\s{2,}", " ", t).strip(" ·–-") or (titel or "").strip()


def initialen(text):
    """Initialen als Text („F. K.“, auch „FK“ oder „F.K.“ → „F. K.“), höchstens zwei Buchstaben. Liest keine Schülerliste
    (W147: blattbau ist öffentlich). Leer oder nicht lesbar: ""."""
    t = (text or "").strip()
    if not re.fullmatch(r"[A-Za-zÄÖÜäöü][A-Za-zÄÖÜäöü.\s]{0,9}", t):
        return ""
    b = [x for x in re.findall(r"[A-Za-zÄÖÜäöü]", t)]
    return " ".join(x.upper() + "." for x in b[:2]) if len(b) <= 2 else ""


def woerter(pdf, seite=1):
    out = subprocess.run(["pdftotext", "-bbox", "-f", str(seite), "-l", str(seite), pdf, "-"], capture_output=True, text=True).stdout
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', out):
        x0, y0, x1, y1 = (float(v) / MM for v in m.groups()[:4])
        yield x0, y0, x1, y1, html.unescape(m.group(5))


def frei(pdf, kennung="", mit_qr=True, erlaubt=()):
    """Wörter auf Seite 1, die unter dem Code oder auf der Stelle der Kennung lägen. Leere Liste = frei. `erlaubt`: Wörter,
    die verdeckt werden dürfen (Kennung eines Kapitelblatts oben rechts, z. B. „PG50“, „A“)."""
    felder = ([QR_FELD] if mit_qr else []) + [KENN_FELD]
    mx, my = (QR_FELD[0] + QR_FELD[2]) / 2, (QR_FELD[1] + QR_FELD[3]) / 2
    stoert = []
    for x0, y0, x1, y1, w in woerter(pdf):
        if (kennung and w == kennung) or w in erlaubt:
            continue
        if w in ("L", "A") and abs((x0 + x1) / 2 - mx) < 3 and abs((y0 + y1) / 2 - my) < 3:     # der Buchstabe im Code
            continue
        if any(x1 > a and x0 < c and y1 > b and y0 < d for a, b, c, d in felder):
            stoert.append(w)
    return stoert


def lesbar(pdf, url, seite=1):
    """Liest den Code oben rechts auf der Seite mit OpenCV (300 dpi, dazu 200 dpi). True/False; None ohne OpenCV."""
    try:
        import cv2
    except ImportError:
        return None
    x0, y0, x1, y1 = QR_FELD
    with tempfile.TemporaryDirectory() as tmp:
        for dpi in (300, 200):
            f = dpi / 25.4
            ziel = os.path.join(tmp, "q%d" % dpi)
            subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(seite), "-l", str(seite), "-singlefile", "-png",
                            "-x", str(int((x0 - 4) * f)), "-y", str(int(max(0, y0 - 4) * f)), "-W", str(int((x1 - x0 + 8) * f)),
                            "-H", str(int((y1 - y0 + 8) * f)), pdf, ziel], capture_output=True)
            img = cv2.imread(ziel + ".png")
            if img is not None:
                t, _, _ = cv2.QRCodeDetector().detectAndDecode(img)
                if t == url:
                    return True
    return False


def lesbar_ganz(pdf, url):
    """Liest einen Code irgendwo auf Seite 1 (Zettel)."""
    try:
        import cv2
    except ImportError:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        for dpi in (200, 300):
            ziel = os.path.join(tmp, "z%d" % dpi)
            subprocess.run(["pdftoppm", "-r", str(dpi), "-f", "1", "-l", "1", "-singlefile", "-png", pdf, ziel], capture_output=True)
            img = cv2.imread(ziel + ".png")
            if img is not None and cv2.QRCodeDetector().detectAndDecode(img)[0] == url:
                return True
    return False


def _setze(tex, tmp, name, laeufe=2):
    open(os.path.join(tmp, name + ".tex"), "w", encoding="utf-8").write(tex)
    for _ in range(laeufe):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"], cwd=tmp, capture_output=True, text=True)
        if r.returncode:
            sys.exit("HALT: qrmarke.py – Satz scheitert:\n" + "\n".join(z for z in r.stdout.splitlines() if z.startswith("!"))[:600])
    return os.path.join(tmp, name + ".pdf")


def _ueberlagern(pdf, stempel_pdf, ziel, wiederholen="1"):
    """Stempel auf die Datei: Seite 1 des Stempels auf Seite 1, ab Seite 2 die Seite `wiederholen` des Stempels."""
    tmp_ziel = ziel + ".tmp.pdf"
    r = subprocess.run(["qpdf", pdf, "--overlay", stempel_pdf, "--from=1", "--repeat=" + wiederholen, "--", tmp_ziel],
                       capture_output=True, text=True)
    if r.returncode not in (0, 3):
        sys.exit("HALT: qpdf --overlay: " + (r.stderr or r.stdout)[-300:])
    os.replace(tmp_ziel, ziel)


def ini_lage(pdf, seite=1):
    """Wo die Initialen auf der Seite hinkommen: oben links am Satzrand; steht dort schon eine Kopfzeile (Prüfungsblatt:
    „P10 · Prüfung“), dahinter mit „·“. Rückgabe (x in mm, Vorsatz)."""
    rechts = [x1 for x0, y0, x1, y1, w in woerter(pdf, seite) if y0 < INI_Y + 0.8 and y1 > INI_Y - 4 and x0 < 120]
    return (max(rechts) + 1.8, "· ") if rechts else (INI_X, "")


def stempel_tex(initialen_text, sans=False, ecke="", lagen=((INI_X, ""),)):
    """Stempelseiten A4: Seite 1 mit `ecke` (Code und Kennung), dazu je Seite die Initialen an ihrer Lage (ini_lage); die
    letzte Stempelseite gilt für alle weiteren Seiten der Datei."""
    farbe = "black!70" if sans else "black!65"      # etwas kräftiger als die Kopfzeile: der Lehrer erkennt daran am Tisch das Blatt
    schrift = r"\setmainfont{TeX Gyre Heros}" if sans else r"\setmainfont{Latin Modern Roman}"
    def ini(x, vor):
        if not initialen_text:
            return r"\mbox{}"
        return (r"\begin{tikzpicture}[remember picture,overlay]\node[anchor=base west,inner sep=0pt,font=\small,text=%s] at "
                r"([xshift=%.1fmm,yshift=-%smm]current page.north west) {%s%s};\end{tikzpicture}" % (farbe, x, INI_Y, vor, initialen_text))
    seiten = [(ecke if i == 0 else "") + ini(x, vor) for i, (x, vor) in enumerate(lagen)]
    return (r"\documentclass{article}\usepackage[a4paper,margin=10mm]{geometry}\usepackage{fontspec}" + schrift
            + r"\usepackage{xcolor}\usepackage{tikz}\usepackage{qrcode}\pagestyle{empty}\setlength{\parindent}{0pt}"
            + "\n\\begin{document}\n" + "\n\\newpage\n".join(seiten) + "\n\\end{document}\n")


def stempel_lagen(pdf):
    """Lage der Initialen auf Seite 1 und (für alle weiteren) Seite 2."""
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    return [ini_lage(pdf, 1)] + ([ini_lage(pdf, 2)] if n > 1 else [])


def stempeln(pdf, initialen_text, sans=False, ziel=None):
    """Initialen klein oben links auf jede Seite der Datei. Nur die gelieferte Fassung (nie nach r/t/)."""
    if not initialen_text:
        return False
    lagen = stempel_lagen(pdf)
    with tempfile.TemporaryDirectory() as tmp:
        st = _setze(stempel_tex(initialen_text, sans, lagen=lagen), tmp, "stempel")
        _ueberlagern(pdf, st, ziel or pdf, wiederholen=str(len(lagen)))
    return True


def zettel_tex(titel, unter, url, buchstabe, fuss, esc=lambda t: re.sub(r"([&%#_$])", r"\\\1", t)):
    """QR-Zettel A6 hoch (Register 13.11.10): Titel, eine graue Zeile, Code 55 mm mit Buchstabe, unten klein Kennung und
    Initialen – nichts zum Lesen außer dem Titel. Druckt der Drucker A6 auf A4, steht er oben links."""
    return (r"\documentclass[12pt]{article}\usepackage[a6paper,margin=9mm]{geometry}\usepackage{fontspec}\usepackage{qrcode}"
            r"\usepackage{xcolor}\usepackage{tikz}\setmainfont{TeX Gyre Heros}\pagestyle{empty}\setlength{\parindent}{0pt}"
            r"\definecolor{grau}{gray}{0.42}"
            "\n\\begin{document}\\centering\n{\\Large\\textbf{%s}}\\par\\medskip{\\color{grau}%s}\\par\\vfill"
            "\\begin{tikzpicture}%s\\end{tikzpicture}\\par\\vfill{\\scriptsize\\color{grau}%s}\n\\end{document}\n"
            % (esc(titel), esc(unter), code_tex(url, buchstabe, 55), esc(fuss)))


def zettel_setzen(titel, unter, url, buchstabe, fuss, aus):
    d, b = os.path.split(os.path.abspath(aus))
    b = b[:-4] if b.endswith(".pdf") else b
    os.makedirs(d, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        pdf = _setze(zettel_tex(titel, unter, url, buchstabe, fuss), tmp, "zettel", laeufe=1)
        shutil.copy(pdf, os.path.join(d, b + ".pdf"))
    ziel = os.path.join(d, b + ".pdf")
    ok = lesbar_ganz(ziel, url)
    if ok is False:
        sys.exit("HALT: Code auf dem Zettel nicht lesbar (OpenCV) – " + ziel)
    return ziel, ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="was", required=True)
    s = sub.add_parser("stempel")
    s.add_argument("pdf")
    s.add_argument("--kennung", required=True)
    s.add_argument("--snr", default="")
    s.add_argument("--initialen", default="")
    s.add_argument("--buchstabe", default="L", choices=["L", "A"])
    s.add_argument("--url", help="statt der Rückmeldeseite (Buchstabe A: Adresse der Web-App)")
    s.add_argument("--aus", help="Ziel ohne .pdf (sonst wird die Datei selbst gestempelt)")
    s.add_argument("--sans", action="store_true", help="Initialen in Heros (5-Minuten-Test); sonst Latin Modern")
    s.add_argument("--verdecken", nargs="*", default=[], metavar="WORT",
                   help="Wörter, die unter dem Code verschwinden dürfen (Kennung des Kapitelblatts oben rechts, z. B. PG50 A)")
    z = sub.add_parser("zettel")
    z.add_argument("--url", required=True)
    z.add_argument("--titel", required=True)
    z.add_argument("--unter", default="Web-App")
    z.add_argument("--kennung", required=True)
    z.add_argument("--snr", default="")
    z.add_argument("--initialen", default="")
    z.add_argument("--aus", required=True)
    sub.add_parser("probe")
    a = ap.parse_args()

    if a.was == "stempel":
        if not re.fullmatch(r"[a-z0-9-]{2,24}", a.kennung):
            sys.exit("HALT: --kennung nur Kleinbuchstaben, Ziffern, Bindestrich (2–24 Zeichen)")
        url = a.url or url_l(a.kennung, a.snr)
        stoert = frei(a.pdf, a.kennung, erlaubt=tuple(a.verdecken))
        if stoert:
            sys.exit("HALT: auf Seite 1 steht Text, wo Code oder Kennung hinkämen: " + " ".join(stoert[:12]))
        ziel = (a.aus + ".pdf") if a.aus else a.pdf
        ini = initialen(a.initialen)
        lagen = stempel_lagen(a.pdf)
        if len(lagen) == 1:
            lagen.append(lagen[0])           # Stempel hat immer zwei Seiten: Seite 1 mit Code, Seite 2 für alle weiteren
        with tempfile.TemporaryDirectory() as tmp:
            st = _setze(stempel_tex(ini, a.sans, ecke=ecke_tex(url, a.buchstabe, a.kennung), lagen=lagen), tmp, "stempel")
            _ueberlagern(a.pdf, st, ziel, wiederholen="2")
        ok = lesbar(ziel, url)
        if ok is False:
            sys.exit("HALT: Code nicht lesbar (OpenCV) – " + ziel)
        print('{"pdf": "%s", "initialen": "%s", "code_gelesen": %s, "adresse": "%s"}'
              % (ziel, ini, "null" if ok is None else "true", url))
    elif a.was == "zettel":
        fuss = a.kennung + (" · " + initialen(a.initialen) if initialen(a.initialen) else "")
        ziel, ok = zettel_setzen(a.titel, a.unter, a.url, "A", fuss, a.aus)
        print('{"pdf": "%s", "code_gelesen": %s, "adresse": "%s"}' % (ziel, "null" if ok is None else "true", a.url))
    else:
        probe()


def probe():
    """Setzt Codes mit der kürzesten und der längsten Kennung (24 Zeichen) und liest sie zurück."""
    fehler = 0
    with tempfile.TemporaryDirectory() as tmp:
        for k, snr, b in (("k5-ab-0101", "5", "L"), ("a12-abcdefghijklmn-2111", "18", "L"), ("x" * 24, "123", "L")):
            url = url_l(k, snr)
            tex = (r"\documentclass{article}\usepackage[a4paper]{geometry}\usepackage{xcolor}\usepackage{tikz}\usepackage{qrcode}"
                   r"\pagestyle{empty}\begin{document}\mbox{}" + ecke_tex(url, b, k) + r"\end{document}")
            pdf = _setze(tex, tmp, "p")
            ok = lesbar(pdf, url)
            st = frei(pdf, k)
            print("%-26s %s  gelesen: %s  frei: %s" % (k, b, ok, not st))
            fehler += (ok is False) + bool(st)
        url = "https://hz-0801.github.io/blattbau/r/runde/?r=h18-2111-12#s=18"
        zp, ok = zettel_setzen("Probe", "Web-App", url, "A", "h18-2111-12", os.path.join(tmp, "z"))
        print("Zettel A6 gelesen:", ok)
    print("Fehler:", fehler)
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
