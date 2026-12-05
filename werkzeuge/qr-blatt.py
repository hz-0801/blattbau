#!/usr/bin/env python3
"""qr-blatt.py – setzt ein Alltagsblatt aus dem Vorrat mit QR-Code statt Lösungsfuß und schreibt die Lösungen für die
Rückmeldeseite (blattbau r/, GitHub Pages). Ohne Modell.

Anlass: Lehrer 10.11.2026 nach dem ersten Unterricht mit QR („das erste Mal, dass die Schüler sich selbst kontrolliert haben“;
Lösungen im Fuß – „schaut keine Sau hin“): QR auf jedes ausgegebene Blatt, die Lösungsseite bekommt der Lehrer weiter als PDF.
Vorläufige Form („erstmal versuchen“, plan.md Register 10.11.9). Löst das Handrezept aus Chat 73 ab (Stempel per qpdf).

Eingabe: ein Blattordner des Vorrats (blatt.tex, plaetze.jsonl, titel.txt), z. B. bau/vorrat-breite/<einheit>/<lauf>.
Ausgabe: <aus>.pdf – dasselbe Blatt, neu gesetzt: Ergebnis-Fuß kopfüber (seit 22.11., Register 22.11.10; --ohne-fuss für Test
           und Check), QR-Code oben rechts (Buchstabe L, qrmarke.py);
           Kopf nur das Thema (qrmarke.thema), Initialen des Schülers oben links, Kennung klein unten rechts (Paket Montag,
           Register 21.11.12); hält an, wenn Text unter Code oder Kennung läge oder der Code nicht lesbar ist;
         <qr-ordner>/<Kennung>.json – {"titel", "p": [[nr, teil, Ergebnis, Weg, Urteil], …], "b": {nr: Bild}, "pdf", "bis"}:
           je Teilaufgabe Ergebnis und Rechenweg (Feld loesung, an \\quad getrennt); Urteil = 1 nur an den Stellen, die zeigen, ob der
           Abschnitt sitzt (rolle ziel/begruenden, höchstens fünf, sonst die letzte Aufgabe) – Register 10.11.11;
         <qr-ordner>/<Kennung>.pdf – Blatt und Lösungsseite als eine Datei zum Speichern (Register 10.11.12), nur wenn jede
           Aufgabe eigen oder verfremdet ist (ursprung.art); sonst ohne Link;
         "bis" = heute + 28 Tage: danach löscht werkzeuge/qr-aufraeumen.py die Dateien (Register 10.11.13).
Die Lösungsseite (loesung.pdf im Blattordner) bleibt unverändert und geht an den Lehrer.

Prüft und hält an (HALT), wenn
  – das Blatt in bau/sperre.csv steht (offenes Urteil des Lehrers, Lehrer 10.11.: BAS-N03 unverändert geliefert);
  – die Kennung nicht [a-z0-9-]{2,24} ist oder schon mit anderem Inhalt vergeben ist (--ersetzen überschreibt);
  – eine Aufgabennummer des Blatts kein Ergebnis hat oder der Satz scheitert;
  – eine Formel ($…$ in Ergebnis oder Weg), die auf die Rückmeldeseite geht, sich mit KaTeX nicht setzen lässt oder ein $ ohne
    Gegenstück steht (Halt mit Datei, Aufgabe und Formel, vor jedem Schreiben; plan.md Offen, Auswertung 12.11.).
    KaTeX: Umgebungsvariable KATEX_JS (Pfad zu katex.js/katex.min.js oder zum Ordner des npm-Pakets), sonst die Datei, die die
    Seite selbst lädt (r/katex/katex.min.js in blattbau, gleiche Fassung 0.16.11), sonst werkzeuge/node_modules/katex
    (`npm install katex@0.16.11` in werkzeuge/). Makros wie auf der Seite (\\sv). Fehlen node oder KaTeX (Rechner des Lehrers):
    Warnung, der Lauf geht ohne Formelprüfung weiter.

Im Setzer für Blockblätter (blockblatt-satz.py) nur Baustein: aussen(), pruef_formeln() (W147, blattbau).
Als eigenes Werkzeug braucht es einen Blattordner des Vorrats aus aufgabenbank. Aufruf:
  python3 werkzeuge/qr-blatt.py bau/vorrat-breite/quadratische-funktionen-e1/l1-b-k9 --kennung q9-streckfaktor-1110 \\
      --snr 12 --initialen "F. K." --aus <ordner außerhalb des Repos>/streckfaktor-qr
  --titel "<Thema>"   Titel auf Blatt und Rückmeldeseite statt des bereinigten Titels des Blatts
  --bild 8=pfad.png   Bild zur Lösung von Nr. 8 (Zeichenaufgabe); liegt dann neben der JSON-Datei und erscheint auf der Seite
  --pruef-sperre <Pfad oder Kennung>   nur die Sperrliste befragen (für Blätter, die dieses Werkzeug nicht setzt)
  --nur-formeln ORDNER …   nur die Formelprüfung über einen oder mehrere Blattordner (Zählung, Liste der Fehler; schreibt nichts)
Danach: blattbau r/t/ committen und pushen (die Seite braucht ≈ 1 min), Lieferzeile mit geliefert.py.
"""
import argparse, csv, datetime, json, os, re, shutil, subprocess, sys, tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
sys.path.insert(0, HIER)
import qrmarke                       # QR-Code mit Buchstabe, Initialen, Kennung – ein Baustein für alle Blätter
SPERRE = os.path.join(WURZEL, "bau", "sperre.csv")
SEITE = "https://hz-0801.github.io/blattbau/r/"


def halt(text):
    sys.exit("HALT: " + text)


# Makros der Rückmeldeseite (blattbau r/index.html, renderMathInElement) – bei Änderung dort hier nachziehen.
KATEX_MAKROS = {}   # \sv ist eine Funktion wie auf der Seite (blattbau r/index.html, const SV): zwei oder drei Komponenten
KATEX_JS = r"""
const k = require(process.argv[1]); const SV = ctx => { const t = a => a.slice().reverse().map(x => x.text).join(" "); const z = ctx.consumeArgs(2).map(t);
  if (ctx.future().text === "{") z.push(t(ctx.consumeArgs(1)[0])); return "\\begin{pmatrix}" + z.join("\\\\") + "\\end{pmatrix}"; }; const d = JSON.parse(require("fs").readFileSync(0, "utf8"));
console.log(JSON.stringify(d.f.map(f => { try { k.renderToString(f, { throwOnError: true, strict: "ignore", displayMode: false,
  macros: Object.assign({ "\\sv": SV }, d.m) }); return ""; } catch (e) { return String(e.message || e); } })));
"""


def katex_wo():
    """(node, katex) oder (None, Grund)."""
    node = shutil.which("node") or next((p for p in ("/opt/node22/bin/node", "/usr/local/bin/node", "/usr/bin/node") if os.path.exists(p)), None)
    if not node:
        return None, "node fehlt"
    kand = [os.environ.get("KATEX_JS", ""), os.path.join(WURZEL, "r", "katex", "katex.min.js"),
            os.path.join(HIER, "node_modules", "katex")]
    for k in kand:
        if k and (os.path.isfile(k) or os.path.isfile(os.path.join(k, "package.json"))):
            return node, os.path.abspath(k)
    return None, "KaTeX fehlt (KATEX_JS setzen oder npm install katex@0.16.11 in werkzeuge/)"


def formeln(teile):
    """Je Formel (nr, teil, Feld, Formel); ein $ ohne Gegenstück kommt als Formel None."""
    out = []
    for nr, teil, erg, weg, _ in teile:
        for feld, text in (("Ergebnis", erg), ("Weg", weg)):
            t = re.sub(r"\\\$", "", text or "")          # \$ ist ein Dollarzeichen, keine Grenze
            stuecke = t.split("$")
            if len(stuecke) % 2 == 0:
                out.append((nr, teil, feld, None))
                stuecke = stuecke[:-1]
            out.extend((nr, teil, feld, f) for f in stuecke[1::2])
    return out


def pruef_formeln(teile, datei):
    """Setzt jede Formel mit KaTeX. Rückgabe (Zahl der Formeln, Fehlerliste) – Fehlerliste None, wenn nicht geprüft werden kann."""
    fs = formeln(teile)
    node, katex = katex_wo()
    fehler = ["%s, Nr. %s%s (%s): $ ohne Gegenstück" % (datei, nr, " " + t if t else "", feld) for nr, t, feld, f in fs if f is None]
    fs = [x for x in fs if x[3] is not None]
    if not node:
        print("WARNUNG: Formeln nicht geprüft – " + katex, file=sys.stderr)
        return len(fs), (fehler or None)
    r = subprocess.run([node, "-e", KATEX_JS, katex], input=json.dumps({"f": [f for *_, f in fs], "m": KATEX_MAKROS}),
                       capture_output=True, text=True)
    if r.returncode:
        halt("KaTeX-Prüfung läuft nicht: " + r.stderr.strip()[:300])
    for (nr, t, feld, f), e in zip(fs, json.loads(r.stdout)):
        if e:
            fehler.append("%s, Nr. %s%s (%s): $%s$ – %s" % (datei, nr, " " + t if t else "", feld, f, e))
    return len(fs), fehler


def gesperrt(*namen):
    """Zeile aus bau/sperre.csv (blatt;seit;grund), wenn einer der Namen dort steht: Pfad relativ zu aufgabenbank (auch als
    Anfang eines Pfads) oder Kennung."""
    if not os.path.exists(SPERRE):
        return None
    for z in csv.DictReader(open(SPERRE, encoding="utf-8"), delimiter=";"):
        b = z["blatt"].strip().rstrip("/")
        for n in namen:
            n = (n or "").strip().rstrip("/")
            if n and (n == b or n.startswith(b + "/") or os.path.basename(n) == b):
                return z
    return None


def ergebnisse(plaetze):
    """Je Aufgabennummer eine Zeile: ein Ergebnis allein, mehrere als a) … b) … in der Reihenfolge des Blatts."""
    je_nr, folge = {}, []
    for p in plaetze:
        nr = p["nr"]
        if nr not in je_nr:
            je_nr[nr] = []
            folge.append(nr)
        erg = p.get("ergebnis") or []
        if isinstance(erg, str):
            erg = [erg]
        je_nr[nr].extend(str(e).strip() for e in erg if str(e).strip())
    out = []
    for nr in folge:
        e = je_nr[nr]
        if not e:
            halt("Nr. %s hat kein Ergebnis in plaetze.jsonl" % nr)
        out.append((nr, e[0] if len(e) == 1 else "  ".join("%s) %s" % ("abcdefghijklmnop"[i], x) for i, x in enumerate(e))))
    return out


B = "abcdefghijklmnop"
FRIST_TAGE = 28


def aussen(s):
    """TeX-Abstände außerhalb von $…$ entfernen (die Seite setzt nur Formeln mit KaTeX)"""
    t = re.split(r"(\$[^$]*\$)", s)
    return "".join(x if x.startswith("$") else re.sub(r"\\[ ,;]|\\quad|\\enspace", " ", x) for x in t).strip()


def teilaufgaben(plaetze):
    """Je Teilaufgabe [nr, teil, Ergebnis, Weg, Urteil]. Weg = Feld loesung des Platzes, an \\quad getrennt und den Teilen
    zugeordnet; entfällt, wenn er nur das Ergebnis wiederholt. Urteil nach Register 10.11.11."""
    out, urteil = [], []
    for p in plaetze:
        e = p.get("ergebnis") or []
        e = e if isinstance(e, list) else [e]
        t = p.get("teil") or ""
        bu = list(B[B.index(t[0]):B.index(t[-1]) + 1]) if "-" in t else [t]
        if len(bu) != len(e):
            if len(bu) == 1:        # mehrere Ergebnisse ohne Teilbuchstaben: eine Zeile
                e = ["  ".join(str(x) for x in e)]
            else:
                halt("Nr. %s %s: %d Teile, %d Ergebnisse" % (p["nr"], t, len(bu), len(e)))
        seg = [x.strip() for x in re.split(r"\\quad", p.get("loesung") or "") if x.strip()]
        weg = {}
        if len(bu) == 1:
            weg[bu[0]] = " ".join(re.sub(r"^[a-p]\)\s*", "", x) for x in seg)
        else:
            for x in seg:
                m = re.match(r"^([a-p])\)\s*(.*)$", x, re.S)
                if m:
                    weg[m.group(1)] = m.group(2)
                else:
                    weg[bu[0]] = (weg.get(bu[0], "") + " " + x).strip()
        norm = lambda v: re.sub(r"[\s$]|\b[A-Z](?=\()", "", v)
        for b, x in zip(bu, e):
            w = aussen(weg.get(b, ""))
            out.append([p["nr"], b, aussen(str(x)), "" if norm(w) == norm(str(x)) else w, 0])
        if p.get("rolle") in ("ziel", "begruenden"):
            urteil.append((0 if p["rolle"] == "ziel" else 1, len(out) - 1))     # Urteil an der letzten Teilaufgabe des Platzes
    stellen = sorted(i for _, i in sorted(urteil)[:5]) or [len(out) - 1]
    for i in stellen:
        out[i][4] = 1
    return out


def sammel_pdf(plaetze, blatt_pdf, loesung_pdf, ziel):
    """Blatt und Lösungsseite als eine Datei – nur eigene Aufgaben (Grenze Claude, Register 10.11.12)."""
    fremd = sorted({str((p.get("ursprung") or {}).get("art")) for p in plaetze} - {"eigen", "verfremdet"})
    if fremd or not os.path.exists(loesung_pdf):
        return False, "ursprung " + ", ".join(fremd) if fremd else "loesung.pdf fehlt"
    r = subprocess.run(["qpdf", "--empty", "--pages", blatt_pdf, loesung_pdf, "--", ziel], capture_output=True, text=True)
    k = subprocess.run(["qpdf", "--check", ziel], capture_output=True, text=True)
    if r.returncode or k.returncode or "WARNING" in k.stdout + k.stderr:
        halt("Sammel-PDF: qpdf meldet einen Fehler oder eine Warnung")
    return True, ""


def qr_block(kennung, snr):
    """Code oben rechts auf Seite 1 mit dem Buchstaben L, daneben nichts; Kennung klein unten rechts (qrmarke.py, Paket
    Montag 21.11.; vorher Beschriftung „Lösung“ und „Kennung · Nr.“ neben dem Code, Register 11.11.6). Überlagerung: kostet
    keine Zeile, der Umbruch des Blatts bleibt."""
    return qrmarke.ecke_tex(qrmarke.url_l(kennung, snr), "L", kennung, farbe="mbgrau")


def _arg(tex, i):
    """Ab Position i (auf „{“ oder „[“): (Inhalt, Ende) mit verschachtelten Klammern."""
    auf = tex[i]
    zu = "}" if auf == "{" else "]"
    tiefe, j = 0, i
    while j < len(tex):
        c = tex[j]
        if c == "\\":
            j += 2
            continue
        if c == auf:
            tiefe += 1
        elif c == zu:
            tiefe -= 1
            if tiefe == 0:
                return tex[i + 1:j], j + 1
        j += 1
    halt("Klammer nicht geschlossen im Kopf von blatt.tex")


def _befehl(tex, name, optional=1, pflicht=2):
    """Erstes \\name mit [opt] und {…}{…}: (Anfang, Ende, opt, [args]) oder None."""
    m = re.search(r"\\" + name + r"(?![A-Za-z])\*?", tex)
    if not m:
        return None
    j, opt, args = m.end(), None, []
    while j < len(tex) and tex[j] in " \t":
        j += 1
    if optional and j < len(tex) and tex[j] == "[":
        opt, j = _arg(tex, j)
    for _ in range(pflicht):
        while j < len(tex) and tex[j] in " \t\n":
            j += 1
        if j >= len(tex) or tex[j] != "{":
            return None
        a, j = _arg(tex, j)
        args.append(a)
    return m.start(), j, opt, args


def kopf_umbauen(tex, titel, von=1):
    """Kopf nur das Thema (Befund 1, 21.11.): keine Sorte („Klasse 10 · Schulstoff“), keine Kennung des Vorratsblatts oben
    rechts (dort steht der Code), Titel ohne Niveau. Ab der zweiten Seite des Stücks steht das Thema klein rechts oben;
    die Initialen stempelt qrmarke.stempeln oben links auf jede Seite. Rückgabe (tex, Thema)."""
    rechts = "\\fancyhead[R]{\\ifnum\\value{page}>%d \\footnotesize\\color{mbgrau}%s\\fi}" % (von, "{T}")
    h = _befehl(tex, "pfheftkopf", optional=1, pflicht=2)
    thema = titel or (qrmarke.thema(h[3][0]) if h else "")
    if h:
        tex = tex[:h[0]] + "\\pfheftkopf{%s}{%s}" % (thema, h[3][1]) + tex[h[1]:]
    k = _befehl(tex, "pflaufkopf", optional=1, pflicht=2)
    if k:
        tex = tex[:k[0]] + "\\pflaufkopf{}{}" + rechts.replace("{T}", thema) + tex[k[1]:]
    else:
        b = _befehl(tex, "blattkopf", optional=0, pflicht=2)
        if b:
            tex = tex[:b[1]] + "\\fancyhead[L]{}" + rechts.replace("{T}", thema) + tex[b[1]:]
    return tex, thema


def setze(ordner, kennung, snr, aus, von=1, bis_s=0, titel="", ohne_fuss=False):
    tex = open(os.path.join(ordner, "blatt.tex"), encoding="utf-8").read()
    if tex.count(r"\begin{document}") != 1 or tex.count(r"\end{document}") != 1:
        halt("blatt.tex hat nicht genau ein document")
    tex, thema = kopf_umbauen(tex, titel, von)
    farbe = "mbgrau" if re.search(r"definecolor\{mbgrau\}", open(os.path.join(WURZEL, "mathblatt.sty"), encoding="utf-8").read()) else "gray"
    block = qr_block(kennung, snr).replace("mbgrau", farbe)
    tex = tex.replace(r"\begin{document}", "\\usepackage{qrcode}\\usepackage{dashrule}\\usepackage{needspace}\n\\begin{document}\n"
                      + ("\\renewcommand{\\fusshilfe}[1]{}% Ergebnisse nur auf der Rückmeldeseite (--ohne-fuss)\n" if ohne_fuss else
                         "% Ergebnis-Fuß bleibt: kopfüber, klein, nur Ergebnisse (Register 22.11.10)\n")
                      # an die erste Seite gehängt, nicht in den Text gesetzt: sonst entsteht eine leere Seite vor dem Blatt
                      + ("\\AddToHookNext{shipout/foreground}{" + block + "}%\n" if von == 1 else
                         "\\AddToHook{shipout/foreground}{\\ifnum\\value{page}=" + str(von) + "\\relax " + block + "\\fi}%\n"))
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(WURZEL, "mathblatt.sty"), tmp)
        for f in os.listdir(ordner):      # Bilder des Blatts
            if f.lower().endswith((".png", ".jpg", ".pdf")) and f not in ("blatt.pdf", "loesung.pdf"):
                shutil.copy(os.path.join(ordner, f), tmp)
        open(os.path.join(tmp, "blatt.tex"), "w", encoding="utf-8").write(tex)
        for _ in range(3):
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "blatt.tex"], cwd=tmp, capture_output=True, text=True)
            if r.returncode:
                halt("Satz scheitert:\n" + "\n".join(z for z in r.stdout.splitlines() if z.startswith("!"))[:600])
        voll = subprocess.run(["pdftotext", "-layout", "blatt.pdf", "-"], cwd=tmp, capture_output=True, text=True).stdout.split("\f")
        n_voll = len([x for x in voll if x.strip()])
        bis_s = bis_s or n_voll
        if not (1 <= von <= bis_s <= n_voll):
            halt("--seiten %d-%d passt nicht zum Blatt (%d Seiten)" % (von, bis_s, n_voll))
        # Aufgabennummern je Seite (Kopfzeile „N. …“ am Zeilenanfang): ein Stück trägt die Nummern, die auf seinen Seiten beginnen
        nrn = {}
        for i, seite in enumerate(voll[:n_voll], 1):
            for m in re.finditer(r"(?m)^\s{0,3}(\d{1,2})\.\s", seite):
                nrn.setdefault(int(m.group(1)), i)
        if (von, bis_s) != (1, n_voll):
            subprocess.run(["qpdf", "blatt.pdf", "--pages", "blatt.pdf", "%d-%d" % (von, bis_s), "--", "stueck.pdf"], cwd=tmp, check=True)
            shutil.move(os.path.join(tmp, "stueck.pdf"), os.path.join(tmp, "blatt.pdf"))
        text = "\f".join(voll[von - 1:bis_s]) + "\f"
        seiten = bis_s - von + 1
        alt = subprocess.run(["pdfinfo", os.path.join(ordner, "blatt.pdf")], capture_output=True, text=True).stdout
        seiten_alt = int(re.search(r"Pages:\s+(\d+)", alt).group(1)) if "Pages:" in alt else 0
        if kennung not in text:
            halt("Kennung fehlt im gesetzten Blatt")
        stueck = os.path.join(tmp, "blatt.pdf")
        stoert = qrmarke.frei(stueck, kennung)
        if stoert:
            halt("auf Seite %d steht Text, wo Code oder Kennung hinkommen (Titel kürzen: --titel): %s" % (von, " ".join(stoert[:12])))
        url = qrmarke.url_l(kennung, snr)
        if qrmarke.lesbar(stueck, url) is False:
            halt("QR-Code nicht lesbar (OpenCV)")
        os.makedirs(os.path.dirname(os.path.abspath(aus)), exist_ok=True)
        shutil.copy(stueck, aus + ".pdf")
    return seiten, seiten_alt, {n for n, i in nrn.items() if von <= i <= bis_s}, thema


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ordner", nargs="*")
    ap.add_argument("--kennung")
    ap.add_argument("--snr", default="")
    ap.add_argument("--initialen", default="", help="Initialen als Text, z. B. \"F. K.\" (keine Schülerliste)")
    ap.add_argument("--titel", default="", help="Titel auf Blatt und Rückmeldeseite (sonst der Titel des Blatts ohne Niveau)")
    ap.add_argument("--aus")
    ap.add_argument("--qr-ordner", default=os.path.join(WURZEL, "r", "t"))
    ap.add_argument("--bild", action="append", default=[], metavar="NR=DATEI")
    ap.add_argument("--ersetzen", action="store_true")
    ap.add_argument("--ohne-fuss", action="store_true", help="ohne Ergebnis-Fuß – für Test und Check (Register 22.11.10)")
    ap.add_argument("--ohne-pdf", action="store_true", help="kein Sammel-PDF neben die Lösungsdatei legen")
    ap.add_argument("--pruef-sperre", metavar="PFAD_ODER_KENNUNG")
    ap.add_argument("--seiten", metavar="A-B", help="nur diese Seiten des Vorratsblatts als ein Stück, QR auf Seite A, Rückmeldeseite nur mit deren Nummern (Weg in Stücken, bankblatt.md)")
    ap.add_argument("--nur-formeln", action="store_true", help="nur die Formelprüfung über die genannten Blattordner")
    a = ap.parse_args()

    if a.nur_formeln:
        n_bl = n_f = 0
        alle = []
        for o in a.ordner:
            o = o.rstrip("/")
            pl = [json.loads(l) for l in open(os.path.join(o, "plaetze.jsonl"), encoding="utf-8") if l.strip()]
            try:
                teile = teilaufgaben(pl)
            except SystemExit as x:
                alle.append("%s: nicht lesbar – %s" % (o, x))
                continue
            n, fe = pruef_formeln(teile, os.path.join(o, "plaetze.jsonl"))
            if fe is None:
                halt("Formelprüfung ohne node/KaTeX nicht möglich: " + katex_wo()[1])
            n_bl += 1
            n_f += n
            alle.extend(fe or [])
        for z in alle:
            print(z)
        print(json.dumps({"blaetter": n_bl, "formeln": n_f, "fehler": len(alle)}, ensure_ascii=False))
        sys.exit(1 if alle else 0)

    if a.pruef_sperre:
        z = gesperrt(a.pruef_sperre)
        if z:
            halt("gesperrt seit %s: %s" % (z["seit"], z["grund"]))
        print("frei:", a.pruef_sperre)
        return
    if not (len(a.ordner) == 1 and a.kennung and a.aus):
        ap.error("ein ordner, --kennung und --aus sind nötig")
    ordner = a.ordner[0].rstrip("/")
    rel = os.path.relpath(os.path.abspath(ordner), WURZEL)
    z = gesperrt(rel, a.kennung)
    if z:
        halt("%s ist gesperrt seit %s: %s" % (rel, z["seit"], z["grund"]))
    if not re.fullmatch(r"[a-z0-9-]{2,24}", a.kennung):
        halt("--kennung nur Kleinbuchstaben, Ziffern, Bindestrich (2–24 Zeichen)")
    if a.snr and not re.fullmatch(r"[0-9]{1,4}", a.snr):
        halt("--snr ist eine Zahl")
    plaetze = [json.loads(l) for l in open(os.path.join(ordner, "plaetze.jsonl"), encoding="utf-8") if l.strip()]
    zeilen = ergebnisse(plaetze)            # hält an, wenn eine Nummer kein Ergebnis hat
    teile = teilaufgaben(plaetze)
    n_formeln, fe = pruef_formeln(teile, os.path.join(ordner, "plaetze.jsonl"))     # vor jedem Schreiben
    if fe:
        halt("Formel lässt sich mit KaTeX nicht setzen (nichts geschrieben):\n" + "\n".join(fe[:20]))
    bilder = dict(b.split("=", 1) for b in a.bild)
    os.makedirs(a.qr_ordner, exist_ok=True)
    bd = {}
    for nr, datei in bilder.items():
        bd[nr] = "%s-%s%s" % (a.kennung, nr, os.path.splitext(datei)[1].lower())
        shutil.copy(datei, os.path.join(a.qr_ordner, bd[nr]))
    fehlt = set(bilder) - {str(nr) for nr, _ in zeilen}
    if fehlt:
        halt("--bild für unbekannte Nummer: " + ", ".join(sorted(fehlt)))
    titel = open(os.path.join(ordner, "titel.txt"), encoding="utf-8").read().strip() if os.path.exists(os.path.join(ordner, "titel.txt")) else ""
    titel = a.titel.strip() or qrmarke.thema(titel)      # die Rückmeldeseite zeigt der Schüler: ohne Niveau (Befund 1, 21.11.)
    bis = (datetime.date.today() + datetime.timedelta(days=FRIST_TAGE)).isoformat()
    neu = {"titel": titel, "p": teile, "b": bd}
    ziel = os.path.join(a.qr_ordner, a.kennung + ".json")
    if os.path.exists(ziel) and not a.ersetzen:
        alt = json.load(open(ziel, encoding="utf-8"))
        if {k: alt.get(k) for k in ("titel", "p", "b")} != neu:
            halt("Kennung %s ist schon mit anderem Inhalt vergeben (--ersetzen überschreibt)" % a.kennung)
    von, bis_s = (1, 0)
    if a.seiten:
        m = re.fullmatch(r"(\d+)(?:-(\d+))?", a.seiten) or halt("--seiten wie 1-2 oder 3")
        von, bis_s = int(m.group(1)), int(m.group(2) or m.group(1))
    seiten, seiten_alt, im_stueck, thema = setze(ordner, a.kennung, a.snr, a.aus, von, bis_s, a.titel.strip(), a.ohne_fuss)
    if a.seiten:
        teile = [t for t in teile if int(t[0]) in im_stueck]
        if not teile:
            halt("auf den Seiten %s beginnt keine Aufgabe" % a.seiten)
        if not any(t[4] for t in teile):
            teile[-1][4] = 1
        neu["p"] = teile
    pdf, grund = (False, "--ohne-pdf") if a.ohne_pdf else sammel_pdf(
        plaetze, a.aus + ".pdf", os.path.join(ordner, "loesung.pdf"), os.path.join(a.qr_ordner, a.kennung + ".pdf"))
    if pdf:
        neu["pdf"] = a.kennung + ".pdf"
    neu["bis"] = bis
    json.dump(neu, open(ziel, "w", encoding="utf-8"), ensure_ascii=False)
    # Initialen erst jetzt und nur auf die gelieferte Fassung: die Sammel-PDF unter blattbau r/t/ ist öffentlich
    ini = qrmarke.initialen(a.initialen)
    qrmarke.stempeln(a.aus + ".pdf", ini)
    print(json.dumps({"pdf": a.aus + ".pdf", "thema": thema, "initialen": ini or "fehlt (--initialen)", "seiten": seiten, "seiten_vorrat": seiten_alt, "loesung": os.path.join(ordner, "loesung.pdf"),
                      "teilaufgaben": len(teile), "formeln_katex": n_formeln if fe is not None else "nicht geprüft", "mit_weg": sum(1 for z in teile if z[3]), "urteil_stellen": sum(z[4] for z in teile),
                      "bilder": len(bd), "sammel_pdf": pdf or grund, "online_bis": bis, "json": os.path.relpath(ziel, WURZEL),
                      "adresse": SEITE + "#t=" + a.kennung + ("&s=" + a.snr if a.snr else "")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
