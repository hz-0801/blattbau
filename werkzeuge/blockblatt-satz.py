#!/usr/bin/env python3
"""blockblatt-satz.py – ein Blockblatt aus Datenfeldern (JSON) setzen, ohne Modell. Blatt, Lösungsfassung, Lösungsseite.

Anlass: Runde Blockblätter W114 P1 (27.11.2026; aufgabenbank-privat bau/blockblatt-runde-2026-11-27/auftrag.md): Muster C2
(aufgabenbank-privat bau/musterblatt-2026-11-27/muster-c2.tex, Urteil L befunde-M10 #337–339) entsteht aus Daten.
Fassung b (W119, 30.11.; aufgabenbank-privat bau/blockblatt-runde-2026-11-30/auftrag.md, Paket S): Einstieg mit Umbruch und
Arbeitsteil (Register 30.11.1), Kopf Variante C (29.11.9), Schnitt nach den Grundfällen hinter den Lösungs-QR (29.11.11),
Verweis im Vorlauf (29.11.12), Lösungs-QR (12.11.6), Wiederholung (#542), Lage nur zur Durchsicht (#494).
Fassung b, Nachbesserung (W119 N, nach den blinden Kritiken K4–K6, KT): Kurznamen in Kopfzeile 2, Ergebnisse kopfüber auf
jeder Seite, Kennung auf jeder Seite, Tafelbild des Beispiels am „=“, Gitter von oben in ganzen Kästchen, Weitere Aufgaben
fortlaufend, Verweis nur auf ein gebautes Blatt.
W122 (01.12.; plan.md § 4 Weg Schritt 0, Nachziehen): zwei Meldungen am Blatt selbst – Fallregel in den Daten (Register
14.11.8, werkzeuge/fallregel.py) und Nummern nach dem letzten Grundfall ohne Entscheidung zum Schnitt (29.11.11).
Feldform: blattbau blockblatt-feldform.md. Form: blattbau bauanweisung.md.
W147 (05.12.): liegt in blattbau werkzeuge/ und läuft ohne aufgabenbank und aufgabenbank-privat (Anleitung LIESMICH-setzer.md);
Initialen kommen als Text (--initialen), keine Schülerliste.

    python3 werkzeuge/blockblatt-satz.py <block.json> [--aus <ordner>] [--name <stamm>] [--kennung <k>] [--qr-ordner <o>]
        [--ersetzen] [--durchsicht] [--ohne-qr] [--ohne-lqr] [--schnitt-ab <Seiten>] [--schnitt-zaehlt arbeitsteil|ganz]
        [--nur-tex] [--behalte] [--snr <Nr>] [--initialen "F. K."]

Ausgabe neben der JSON (oder in --aus), Stamm = Name der JSON ohne .json:
  <stamm>.pdf               Blatt: Einstieg · Umbruch · Arbeitsteil, Lösungs-QR (Buchstabe L) oben rechts auf Seite 1 des
                            Einstiegs und des Arbeitsteils, Kennung unten rechts
  <stamm>-loesung.pdf       Lösungsfassung: jede Aufgabe mit Musterlösung im Rechenraum (ohne Rechenweg: das Ergebnis);
                            dahinter „Weitere Aufgaben“ mit Lösung, wenn ausgelagert wurde. Ohne QR (Register 12.11.6 Grenze)
  <stamm>-weitere.pdf       nur wenn ausgelagert: die ausgelagerten Nummern zum Bearbeiten (Rechenraum leer)
  <stamm>-wiederholung.pdf  nur mit Feld wiederholung: halbe Seite zum Reaktivieren, Ergebnisse kopfüber; dazu -loesung.pdf
  Jede Seite trägt die Kennung unten rechts (auf Seite 1 von Einstieg und Arbeitsteil mit dem Code); Ergebnisse stehen
  kopfüber unten (Register 22.11.10) auf Blatt, Weiteren Aufgaben, Lösungsfassung und Wiederholung.
  <stamm>-raum.txt          Raumprüfung (Tabelle) und alle Meldungen
  <qr-ordner>/<kennung>.json  Lösungsseite für die Rückmeldeseite blattbau r/ (Form wie qr-blatt.py: titel, p, b, pdf, bis)
  <qr-ordner>/<kennung>.pdf   Sammel-PDF: Weitere Aufgaben + Lösungsfassung
Lieferung (--snr <Nr>, Bestell-Chat, blattbau bestellauftrag.md „Bauen“; W119 GB 30.11.): Lösungs-QR mit „&s=<Nr>“;
  --initialen "<Text>" (W147) oben links auf jeder Seite von <stamm>.pdf und <stamm>-wiederholung.pdf (qrmarke.stempeln, Register 21.11.12); Lösungsfassung,
  Weitere Aufgaben und Sammel-PDF bleiben ohne Namen.
Lösungsseite: Adresse https://hz-0801.github.io/blattbau/r/#t=<kennung> (qrmarke.url_l). Kennung = --kennung, sonst Feld
  kennung, sonst aus „block“ (Kleinbuchstaben, Ziffern, Bindestrich, höchstens 24 Zeichen). qr-ordner ist ohne Angabe
  <aus>/r-t/ – privat, neben dem Blatt. Öffentlich wird die Seite erst, wenn die Dateien nach blattbau r/t/ kommen (von Hand
  kopieren oder --qr-ordner r/t im Klon von blattbau, dann committen und pushen). Fremder Wortlaut nie öffentlich: das Sammel-PDF
  (Aufgabentexte) wird nur verlinkt, wenn die Daten „wortlaut“: „eigen“ tragen; in blattbau r/t/ wird es sonst gar nicht
  geschrieben, und der Setzer hält an, wenn dort eine Formel nicht mit KaTeX setzbar ist oder die Kennung anders belegt ist
  (wie qr-blatt.py). „bis“ = heute + 28 Tage (qr-aufraeumen.py, Register 10.11.13).

Ablauf:
  1. Formprüfung der Daten – bricht eine Formregel, hält der Setzer mit Meldung an (Ausgang 2), nichts wird gesetzt:
     Pflichtfeld fehlt, unbekanntes Feld (sonst ginge es still verloren), merke und vorgehen zugleich, Etappe im Beispiel
     nicht im Vorgehen oder in anderer Reihenfolge, Vorgehen-Etappe fehlt im Beispiel, Ergebnis fehlt (ohne Ergebnis nur mit
     Grund „ohne_ergebnis“), Nummern nicht fortlaufend, aktueller Block nicht in Kette oder Gruppen, Rechenraum über 8 Zeilen,
     hinter_qr an einer Nummer mit Grundfall (ein Grundfall wird nie ausgelagert), raum ohne Musterlösung (außer
     Zeichnung mit ohne_ergebnis).
  1b. Raum bemessen (bauanweisung „Satz“ 27.11.2, L 11.12.): ein Probesatz der Lösungsfassung misst jede Musterlösung;
     Teilaufgaben ohne festes raum bekommen Zeilen der gesetzten Lösung + 1, höchstens 8; braucht eine mehr als 8 → HALT.
     raum 0 mit einer Lösung höher als eine Rechenzeile (NULL_MAX_MM) → HALT: kein kurzer Eintrag, sondern eine Rechnung
     (R5F). Alle übrigen raum-0-Stellen stehen in <stamm>-raum.txt unter „Kurze Einträge“; der Bau bestätigt jede im
     Bericht (Urteil: braucht der Schüler einen Rechenschritt? Dann Musterlösung und Raum).
  2. Erster Lauf: jede Teilaufgabe schreibt beim Ausgeben der Seite ihre Kennung und Seite in <stamm>.seiten (dazu Ende des
     Einstiegs und des Arbeitsteils).
  3. Zweiter Lauf: der Fuß jeder Seite des Arbeitsteils trägt die Ergebnisse der Teilaufgaben dieser Seite. Ändert sich die
     Seitenlage, folgt ein weiterer Lauf; bleibt sie unruhig, hält der Setzer an. Jedes Ergebnis muss genau einmal im Fuß
     stehen (sonst HALT).
  4. Schnitt (Register 29.11.11; Auslöser „4 Seiten“ ersetzt durch 30.11.5, keine Seitenzahl als Ziel oder Grenze):
     geschnitten wird nur, wo der Block es verlangt – hinter_qr lagert die Nummer aus; an ihrer Stelle steht „Mehr
     Aufgaben: Lösungs-QR“. Nur wenn der Lehrer in der Bestellung eine Seitenzahl nennt (--schnitt-ab <Seiten>,
     --schnitt-zaehlt ganz zählt den Einstieg mit), wandert bei so vielen Seiten oder mehr jede Nummer hinter dem letzten
     Grundfall auf die Lösungsseite („Weitere Aufgaben“); ohne markierten Grundfall dann kein Schnitt, Meldung.
     Damit „schmal“ einen Auslöser hat (W122): Jede Nummer nach dem letzten Grundfall trägt hinter_qr – true (hinter den
     Lösungs-QR) oder false (bleibt, entschieden). Fehlt die Angabe, meldet der Setzer die Nummern (kein Halt).
  5. Raumprüfung (Lösungsfassung): der Satz misst die Musterlösung jeder Teilaufgabe; Tabelle mit Zeilen, Bedarf, frei;
     HALT (seit 11.12., vorher Meldung), wenn sie nicht passt, zu breit ist oder mehr als 2 Rechenzeilen frei bleiben
     (gemeinsam.md „Antwortfeld“, Register 27.11.2); die schon gesetzten PDFs werden entfernt. Gemeinsamer Raum
     nebeneinander wird als Ganzes geprüft; nur Zeichnungen (ohne_ergebnis) bleiben Augenmaß.
  6. Meldungen ohne Halt: Verweis im Vorlauf ohne gebautes Ziel (nicht gedruckt), Kopfzeile bricht um (Register 23.11.1), Ergebniszeile im Fuß bricht um (BBFUSS, gemessen je Seite),
     Koordinatensystem mit ungleich vielen Kästchen je Einheit oder nicht quadratischen Kästchen (#497), QR nicht lesbar
     oder Text unter dem Code (HALT), Schnitt reicht nicht (nur mit --schnitt-ab), Wiederholung länger als eine halbe Seite, Verweis auf eine
     ausgelagerte Nummer, Formel für die Rückmeldeseite nicht mit KaTeX setzbar, Fallregel „X gesucht → Rechenart“ in
     einem Text des Blocks (Register 14.11.8; Wortmuster, deshalb Meldung und kein Halt – Register 25.11.8), Nummer nach
     dem letzten Grundfall ohne hinter_qr.
  7. Hinweis Lesbarkeit (W120 Endspurt): am Ende misst werkzeuge/lesbarkeit.py das Blatt (Maße je Seite, Schwellen
     vorläufig, bau/lesbarkeit-eichung-2026-11-30.md); Ausgabe unter „Hinweis“ in <stamm>-raum.txt und auf dem Schirm, kein
     Halt, zählt nicht zu den Meldungen.

Satzregeln, die der Setzer selbst trifft (nicht in den Daten):
  – Einstieg (nur wenn neu oder idee da ist): Kopf der Einstiegsseite (W122, #557, auf Probe) – Titel groß oben, der
    Lösungs-QR allein rechts; darunter die Lage im Gebiet als kleine Tafel über die volle Breite: Gebiet mit Teilgebieten
    (jetziges fett), je Gruppe eine Zeile mit ihren Blöcken (Inhalt wie Register 23.11.1, 29.11.9) – · Neu hier · Die Idee
    (Überschrift aus idee.titel, #559); dann Seitenumbruch. Fuß „Einstieg“. Ohne Einstieg der knappe Kopf: zwei kleine
    Zeilen über dem Titel.
  – Kopfzeile 2: Kurzname je Block (kopf.gruppen[].bloecke[] als {name, kurz}), linksbündig, jeder Block unteilbar, „·“
    hängt am Block davor (nie am Zeilenanfang); umbrochen wird hinter „·“ oder zwischen Gruppen.
  – Arbeitsteil: kleiner Kopf „Titel · Arbeitsteil“ · Aufgaben „vorab“ (Vorlauf) · Verweis (vorab_verweis) · Wörter ·
    Aufgaben „erkunden“ · Algorithmus · Beispiel · Aufgaben „uebung“ · Wozu das Ganze? Fuß: Ergebnisse, Seite „1/3“ –
    der Arbeitsteil zählt ab 1.
  – Kopfzeilen bleiben links vom Lösungs-QR (Breite − 24 mm) und reichen nach unten bis unter den Code.
  – Etappen im Beispiel nummeriert wie im Vorgehen; Folgezeile derselben Etappe ohne Nummer (Wort „unter“ eingerückt);
    Tafelbild am ersten „=“ ausgerichtet (Spalten links | = rechts); Auftragsstrich am Zeilenende („\\qquad | −2“) und
    „vermerk“ (Unterschritt, #501/#515; in Musterlösungen \\vermerk{…}) stehen in einer Randspalte, also in einer Flucht.
    Zeile ohne „=“ oder mit Text links davon (Wahl, Schluss) läuft über die Spalten. Skizze des Beispiels rechts neben dem
    ganzen Beispiel, wenn Auftrag und Tafelbild daneben Platz haben, sonst neben dem Auftrag.
  – Idee und Neu hier im Flattersatz; keine Zahl am Zeilenanfang durch Umbruch (Leerzeichen davor geschützt).
  – Rechenraum = Zeilen der gesetzten Musterlösung + 1, höchstens 8 (gemeinsam.md, gemessen in 1b); „raum“ in den Daten
    setzt ihn fest und wird in 5 geprüft.
    Gitter hängt oben und hat ganze 5-mm-Kästchen; die Lösung beginnt in jedem Raum gleich tief (erste Zeile zwischen
    zwei Gitterlinien, auch bei teile_nebeneinander).
  – Hauptnummer mit Teilaufgaben, die zusammen mehr als 10 Rechenzeilen haben, darf zwischen Teilaufgaben umbrechen;
    jede weitere Teilaufgabe hält mit ihrem Raum zusammen (Needspace: Zeilen × 12 mm + 15 mm). Sonst bleibt die Nummer
    auf einer Seite (mathblatt.sty). Die Nummer steht fest (Feld nr), auch wenn davor ausgelagert wurde. In den Weiteren
    Aufgaben darf jede Nummer zwischen Teilaufgaben umbrechen (fortlaufend, nicht eine Nummer je Seite). Eine Skizze neben
    der Teilaufgabe zählt im Needspace mit.
  – skizze_tikz an Beispiel, Teilaufgabe oder Aufgabe ohne Teile: rechts neben dem Text.
  – QR zur Web-App (optional, idee.qr): unter der Skizze rechts, 18 mm, Buchstabe A, daneben klein „unter“.
  – lage nur mit --durchsicht: klein grau oben auf Seite 1, nie im Druck.

Satz: mathblatt.sty aus diesem Repo (eine Ebene über werkzeuge/) über TEXINPUTS; pdflatex.
"""
import argparse, datetime, importlib.util, json, math, os, re, shutil, subprocess, sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
BLATTBAU = WURZEL                    # mathblatt.sty und r/t/ liegen im selben Repo (W147)
sys.path.insert(0, HIER)
import qrmarke                       # QR-Code mit Buchstabe und Kennung – ein Baustein für alle Blätter
import fallregel                     # Fallregeln „X gesucht → Rechenart“ finden (Register 14.11.8)

ZEILE_MM = 12.0          # \mbrechenhoehe
RAUM_MAX = 8             # gemeinsam.md „Antwortfeld“
FREI_MAX = 2             # mehr frei → HALT (11.12.)
NULL_MAX_MM = 12.0       # raum 0: Lösung höher als eine Rechenzeile (12 mm) = Rechnung → HALT; ein umbrochener Satz geht
UMBRUCH_AB = 10          # Rechenzeilen einer Hauptnummer, ab denen sie zwischen Teilaufgaben umbrechen darf
SCHNITT_AB = None        # keine Seitenzahl als Auslöser (30.11.5); --schnitt-ab nur, wenn die Bestellung Seiten nennt
ORTE = ("vorab", "erkunden", "uebung")
MARKE_L = "L"            # Buchstabe des Lösungs-QR; Name offen (plan.md Offen „Marke des Lösungs-QR“, befunde-M10 #491)
QR_RAND = "24mm"         # Kopf bleibt links vom Code: Code 20 mm + Ruhezone, 16 mm vom Rand, Satzrand 18 mm
KOPF_TIEFE = "10mm"      # Kopf reicht bis unter den Code (Code endet 28,5 mm unter dem Blattrand, Satz beginnt bei 16 mm)
HALBE_SEITE_MM = 148.5 - 16 - 4   # Wiederholung: halbe A4-Seite abzüglich oberem Rand und Luft
FRIST_TAGE = 28          # qr-blatt.py, Register 10.11.13

FELDER = {
    "": {"feldform", "block", "art", "quelle", "kennung", "wortlaut", "kopf", "neu", "idee", "woerter", "merke", "vorgehen",
         "beispiel", "aufgaben", "wozu", "vorab_verweis", "wiederholung", "lage"},
    "kopf": {"gebiet", "teilgebiete", "teilgebiet", "kette", "gruppen", "aktuell", "titel"},
    "gruppe": {"name", "bloecke"},
    "gblock": {"name", "kurz"},
    "idee": {"titel", "frage", "schritte", "skizze_tikz", "quellen", "qr"},
    "qr": {"url", "unter"},
    "wort": {"wort", "schreibweise", "bedeutung", "unter"},
    "vorgehen": {"titel", "etappen", "schluss"},
    "etappe": {"name", "text", "vermerk"},
    "beispiel": {"aufgabe", "gegeben", "gesucht", "zeilen", "nebenrechnung", "antwort", "skizze_tikz"},
    "bzeile": {"etappe", "zusatz", "unter", "tex", "vermerk"},
    "nebenrechnung": {"ab_zeile", "zeilen"},
    "aufgabe": {"nr", "ort", "kopf", "teile_nebeneinander", "teile", "raum", "musterloesung", "musterloesung_text",
                "ergebnis", "ohne_ergebnis", "grundfall", "hinter_qr", "skizze_tikz"},
    "wozu": {"nr", "titel", "text", "teile", "grundfall", "hinter_qr", "skizze_tikz"},
    "teil": {"text", "stern", "raum", "musterloesung", "musterloesung_text", "ergebnis", "ohne_ergebnis", "grundfall",
             "skizze_tikz"},
    "vorab_verweis": {"block", "gebiet", "text", "vorhanden"},
    "wiederholung": {"kopf", "teile", "nebeneinander"},
    "wteil": {"text", "grundfall", "raum", "musterloesung", "musterloesung_text", "ergebnis", "skizze_tikz"},
    "lage": {"situation", "niveau", "klasse"},
}


def halt(fehler):
    print("HALT: blockblatt-satz.py – Formregel gebrochen, nichts gesetzt:", file=sys.stderr)
    for f in fehler:
        print("  – " + f, file=sys.stderr)
    sys.exit(2)


def kenn(nr, i=None):
    return "%s%s" % (nr, "" if i is None else chr(97 + i))


def vorgehen_von(d):
    """Feld vorgehen; merke bleibt als alter Name lesbar."""
    return d.get("vorgehen") or d.get("merke")


def block_name(b):
    """Block in kopf.gruppen: Text oder {name, kurz} (Register 29.11.9 Grenze: Kurznamen als eigenes Feld)."""
    return b.get("name") if isinstance(b, dict) else b


def block_kurz(b):
    return (b.get("kurz") or b.get("name")) if isinstance(b, dict) else b


def hat_grundfall(a):
    return bool(a.get("grundfall")) or any(isinstance(t, dict) and t.get("grundfall") for t in a.get("teile") or [])


# ---------------------------------------------------------------------------------------------------------------------
# 1. Formprüfung
# ---------------------------------------------------------------------------------------------------------------------
def pruefe(d):
    F = []

    def feld(obj, schluessel, ort, typ=str, leer_ok=False):
        if not isinstance(obj, dict) or schluessel not in obj or obj[schluessel] is None:
            F.append("Pflichtfeld fehlt: %s.%s" % (ort, schluessel))
            return None
        v = obj[schluessel]
        if not isinstance(v, typ):
            F.append("Feld %s.%s hat falschen Typ (%s statt %s)" % (ort, schluessel, type(v).__name__,
                                                                      getattr(typ, "__name__", str(typ))))
            return None
        if not leer_ok and (v == "" or v == []):
            F.append("Pflichtfeld leer: %s.%s" % (ort, schluessel))
            return None
        return v

    def bekannt(obj, art, ort):
        if isinstance(obj, dict):
            for k in obj:
                if k not in FELDER[art]:
                    F.append("unbekanntes Feld %s.%s (ginge still verloren)" % (ort, k))

    def wahr(obj, s, ort):
        if s in obj and not isinstance(obj[s], bool):
            F.append("%s.%s muss true oder false sein, nicht %r" % (ort, s, obj[s]))

    bekannt(d, "", "block")
    feld(d, "block", "block")
    if "kennung" in d:
        k_ = feld(d, "kennung", "")
        if k_ and not re.fullmatch(r"[a-z0-9-]{2,24}", k_):
            F.append("kennung nur Kleinbuchstaben, Ziffern, Bindestrich (2–24 Zeichen): %r" % k_)
    if "wortlaut" in d and d["wortlaut"] not in ("eigen", "fremd"):
        F.append("wortlaut muss „eigen“ oder „fremd“ sein, nicht %r" % d["wortlaut"])
    art = d.get("art", "verfahren")
    if art not in ("verfahren", "begriff"):
        F.append("art muss „verfahren“ oder „begriff“ sein, nicht %r" % art)
    k = feld(d, "kopf", "", dict)
    if k and "gebiet" not in k:      # ohne Gebietsdatei: nur der Titel, keine Kopfzeilen 1–2 (bauanweisung.md, 23.11.1)
        bekannt(k, "kopf", "kopf")
        feld(k, "titel", "kopf")
        for s in ("teilgebiete", "teilgebiet", "kette", "gruppen", "aktuell"):
            if s in k:
                F.append("kopf.%s nur mit kopf.gebiet (ohne Gebietsdatei keine Kopfzeilen)" % s)
    elif k:
        bekannt(k, "kopf", "kopf")
        for s in ("gebiet", "teilgebiet", "aktuell", "titel"):
            feld(k, s, "kopf")
        tg = feld(k, "teilgebiete", "kopf", list)
        if tg and k.get("teilgebiet") and k["teilgebiet"] not in tg:
            F.append("kopf.teilgebiet %r steht nicht in kopf.teilgebiete" % k["teilgebiet"])
        if "gruppen" in k:
            alle, kurze = [], []
            for j, g in enumerate(feld(k, "gruppen", "kopf", list) or []):
                o = "kopf.gruppen[%d]" % j
                if not isinstance(g, dict):
                    F.append("%s ist kein Objekt" % o)
                    continue
                bekannt(g, "gruppe", o)
                feld(g, "name", o)
                for jj, b in enumerate(feld(g, "bloecke", o, list) or []):
                    ob = "%s.bloecke[%d]" % (o, jj)
                    if isinstance(b, dict):
                        bekannt(b, "gblock", ob)
                        feld(b, "name", ob)
                        ku = feld(b, "kurz", ob)
                        if ku and ":" in ku:
                            F.append("%s.kurz %r: Kurzname ohne Doppelpunkt (liest sich sonst wie ein Gruppenname)" % (ob, ku))
                        kurze.append(ku)
                    elif not isinstance(b, str):
                        F.append("%s: Text oder {name, kurz}" % ob)
                    alle.append(block_name(b))
            kurze = [x for x in kurze if x]
            if len(set(kurze)) != len(kurze):
                F.append("kopf.gruppen: Kurzname doppelt")
            if alle and k.get("aktuell") and k["aktuell"] not in alle:
                F.append("kopf.aktuell %r steht in keiner Gruppe (kopf.gruppen[].bloecke)" % k["aktuell"])
        else:
            ke = feld(k, "kette", "kopf", list)
            if ke and k.get("aktuell") and k["aktuell"] not in ke:
                F.append("kopf.aktuell %r steht nicht in kopf.kette" % k["aktuell"])
    if "neu" in d:
        n = feld(d, "neu", "", list)
        for i, z in enumerate(n or []):
            if not isinstance(z, str) or not z.strip():
                F.append("neu[%d] leer" % i)
    if "idee" in d:
        i = feld(d, "idee", "", dict)
        if i:
            bekannt(i, "idee", "idee")
            feld(i, "schritte", "idee", list)
            feld(i, "skizze_tikz", "idee")
            if "qr" in i:
                q = feld(i, "qr", "idee", dict)
                if q:
                    bekannt(q, "qr", "idee.qr")
                    u = feld(q, "url", "idee.qr")
                    if u and not re.match(r"https?://", u):
                        F.append("idee.qr.url ist keine Adresse: %r" % u)
    for j, w in enumerate(d.get("woerter") or []):
        bekannt(w, "wort", "woerter[%d]" % j)
        feld(w, "wort", "woerter[%d]" % j)
        feld(w, "bedeutung", "woerter[%d]" % j)
    if "vorab_verweis" in d:
        vv = d["vorab_verweis"]
        for j, v in enumerate(vv if isinstance(vv, list) else [feld(d, "vorab_verweis", "", dict)]):
            o = "vorab_verweis" + ("[%d]" % j if isinstance(vv, list) else "")
            if not isinstance(v, dict):
                if v is not None:
                    F.append("%s ist kein Objekt" % o)
                continue
            bekannt(v, "vorab_verweis", o)
            feld(v, "block", o)
            feld(v, "gebiet", o)
            wahr(v, "vorhanden", o)
    if "lage" in d:
        lg = feld(d, "lage", "", dict)
        if lg:
            bekannt(lg, "lage", "lage")
    namen = []
    if "merke" in d and "vorgehen" in d:
        F.append("merke und vorgehen zugleich – vorgehen ersetzt merke, nur eins")
    vname = "vorgehen" if "vorgehen" in d else "merke"
    if art == "verfahren" or vorgehen_von(d) is not None:
        m = feld(d, vname, "", dict)
        if m:
            bekannt(m, "vorgehen", vname)
            for j, e in enumerate(feld(m, "etappen", vname, list) or []):
                bekannt(e, "etappe", "%s.etappen[%d]" % (vname, j))
                namen.append(feld(e, "name", "%s.etappen[%d]" % (vname, j)))
                feld(e, "text", "%s.etappen[%d]" % (vname, j))
            if len(set(namen)) != len(namen):
                F.append("%s.etappen: Name doppelt" % vname)
    if art == "verfahren" or "beispiel" in d:
        b = feld(d, "beispiel", "", dict)
        if b:
            bekannt(b, "beispiel", "beispiel")
            for s in ("aufgabe", "antwort"):
                feld(b, s, "beispiel")
            # Gegeben/Gesucht dürfen fehlen: kein Geg./Ges., wenn die erste Zeile die Gleichung ist (allgemein.md 2.3a (12));
            # gegeben fehlt, wenn die Skizze die Werte trägt (#459/#462); bei Wahl des Werkzeugs steht gesucht (22.11.14)
            if "gegeben" in b and not b.get("skizze_tikz"):
                feld(b, "gegeben", "beispiel")
            zeilen = feld(b, "zeilen", "beispiel", list) or []
            letzte, gesehen = -1, []
            for j, z in enumerate(zeilen):
                o = "beispiel.zeilen[%d]" % j
                bekannt(z, "bzeile", o)
                feld(z, "tex", o)
                e = feld(z, "etappe", o)
                if e is None:
                    continue
                if e not in namen:
                    F.append("%s: Etappe %r steht nicht im Vorgehen (dort: %s)" % (o, e, ", ".join(map(str, namen))))
                    continue
                idx = namen.index(e)
                if idx < letzte:
                    F.append("%s: Etappe %r kommt nach %r – Reihenfolge wie im Vorgehen" % (o, e, namen[letzte]))
                if idx == letzte and "zusatz" in z:
                    F.append("%s: „zusatz“ nur in der ersten Zeile einer Etappe" % o)
                if idx != letzte and "unter" in z:
                    F.append("%s: „unter“ nur in Folgezeilen einer Etappe" % o)
                letzte = idx
                gesehen.append(e)
            for e in namen:
                if e and e not in gesehen:
                    F.append("Vorgehen-Etappe %r fehlt im Beispiel" % e)
            if "nebenrechnung" in b:
                nr = feld(b, "nebenrechnung", "beispiel", dict)
                if nr:
                    bekannt(nr, "nebenrechnung", "beispiel.nebenrechnung")
                    feld(nr, "zeilen", "beispiel.nebenrechnung", list)
                    a = feld(nr, "ab_zeile", "beispiel.nebenrechnung", int)
                    if a is not None and not (1 <= a <= len(zeilen)):
                        F.append("beispiel.nebenrechnung.ab_zeile %d außerhalb 1…%d" % (a, len(zeilen)))

    def teil_pruefen(t, o, augenmass=False, art_="teil"):
        bekannt(t, art_, o)
        feld(t, "text", o)
        ergebnis_pruefen(t, o)
        if art_ == "teil":
            wahr(t, "grundfall", o)
        if "musterloesung" in t and "musterloesung_text" in t:
            F.append("%s: musterloesung und musterloesung_text zugleich" % o)
        if not augenmass and "musterloesung" not in t and "musterloesung_text" not in t and "raum" not in t:
            F.append("%s: weder Musterlösung noch Raum (Augenmaß)" % o)
        F.extend(raum_formfehler(t, o, augenmass))
        if "musterloesung" in t:
            feld(t, "musterloesung", o, list)
        if "raum" in t:
            r = feld(t, "raum", o, int)
            if r is not None and not (0 <= r <= RAUM_MAX):
                F.append("%s: raum %d außerhalb 0…%d" % (o, r, RAUM_MAX))

    def ergebnis_pruefen(t, o):
        if "ergebnis" not in t:
            F.append("Ergebnis fehlt: %s.ergebnis (ohne Ergebnis: null mit Grund in ohne_ergebnis)" % o)
        elif t["ergebnis"] is None or t["ergebnis"] == "":
            if not t.get("ohne_ergebnis"):
                F.append("Ergebnis fehlt: %s.ergebnis ist leer und ohne_ergebnis nennt keinen Grund" % o)

    folge = []
    aufg = feld(d, "aufgaben", "", list) or []
    for ort in ORTE:
        folge += [a for a in aufg if isinstance(a, dict) and a.get("ort", "uebung") == ort]
    for j, a in enumerate(aufg):
        o = "aufgaben[%d]" % j
        if not isinstance(a, dict):
            F.append("%s ist kein Objekt" % o)
            continue
        bekannt(a, "aufgabe", o)
        feld(a, "nr", o, int)
        feld(a, "kopf", o)
        wahr(a, "grundfall", o)
        wahr(a, "hinter_qr", o)
        if a.get("ort", "uebung") not in ORTE:
            F.append("%s.ort %r – erlaubt: %s" % (o, a.get("ort"), ", ".join(ORTE)))
        if "teile" in a:
            nebeneinander = bool(a.get("teile_nebeneinander"))
            if nebeneinander:
                r = feld(a, "raum", o, int)
                if r is not None and not (0 <= r <= RAUM_MAX):
                    F.append("%s: raum %d außerhalb 0…%d" % (o, r, RAUM_MAX))
            for i, t in enumerate(feld(a, "teile", o, list) or []):
                teil_pruefen(t, "%s.teile[%d]" % (o, i), augenmass=nebeneinander)
                if nebeneinander and isinstance(t, dict) and "skizze_tikz" in t:
                    F.append("%s.teile[%d]: skizze_tikz geht nicht bei teile_nebeneinander" % (o, i))
            for s in ("musterloesung", "musterloesung_text", "ergebnis") + (() if nebeneinander else ("raum",)):
                if s in a:
                    F.append("%s.%s gehört bei Teilaufgaben in die Teile" % (o, s))
        else:
            teil_pruefen({kk: vv for kk, vv in a.items() if kk in FELDER["teil"]} | {"text": "-"}, o)
        if a.get("hinter_qr") and hat_grundfall(a):
            F.append("%s (Nr. %s): hinter_qr an einer Nummer mit Grundfall – ein Grundfall wird nie ausgelagert"
                     % (o, a.get("nr")))
    if "wozu" in d:
        w = feld(d, "wozu", "", dict)
        if w:
            bekannt(w, "wozu", "wozu")
            feld(w, "nr", "wozu", int)
            feld(w, "text", "wozu")
            wahr(w, "grundfall", "wozu")
            wahr(w, "hinter_qr", "wozu")
            for i, t in enumerate(feld(w, "teile", "wozu", list) or []):
                teil_pruefen(t, "wozu.teile[%d]" % i)
            if w.get("hinter_qr") and hat_grundfall(w):
                F.append("wozu: hinter_qr an einer Nummer mit Grundfall – ein Grundfall wird nie ausgelagert")
            folge.append(w)
    if "wiederholung" in d:
        wd = feld(d, "wiederholung", "", dict)
        if wd:
            bekannt(wd, "wiederholung", "wiederholung")
            for i, t in enumerate(feld(wd, "teile", "wiederholung", list) or []):
                o = "wiederholung.teile[%d]" % i
                teil_pruefen(t, o, art_="wteil")
                if isinstance(t, dict) and "grundfall" in t and not isinstance(t["grundfall"], (bool, str)):
                    F.append("%s.grundfall: true oder Verweis wie „Nr. 2 a)“" % o)
    nrn = [x.get("nr") for x in folge]
    if nrn != list(range(1, len(folge) + 1)):
        F.append("Nummern nicht fortlaufend in der Folge vorab · erkunden · uebung · wozu: %s" % nrn)
    for x in folge + ([d["wiederholung"]] if isinstance(d.get("wiederholung"), dict) else []):   # Verweise müssen treffen
        for m in re.finditer(r"Nr\.~?(\d+)(?:(?:\\,|\s)?([a-z])\))?", json.dumps(x, ensure_ascii=False)):
            n, t = int(m.group(1)), m.group(2)
            ziel = next((y for y in folge if y.get("nr") == n), None)
            if ziel is None or (t and ord(t) - 97 >= len(ziel.get("teile") or [])):
                F.append("Verweis „%s“ in %s trifft keine Aufgabe" % (m.group(0), "Nr. %s" % x["nr"] if "nr" in x
                                                                       else "der Wiederholung"))
    if F:
        halt(F)
    return folge


# ---------------------------------------------------------------------------------------------------------------------
# Prüfungen ohne Halt
# ---------------------------------------------------------------------------------------------------------------------
def texte_mit_ort(x, ort=""):
    """Alle Zeichenketten der Daten mit ihrem Ort (für die Achsen-Warnung)."""
    if isinstance(x, str):
        yield ort, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from texte_mit_ort(v, (ort + "." if ort else "") + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from texte_mit_ort(v, "%s[%d]" % (ort, i))


def _cm(opt, name):
    m = re.search(r"(?<![a-z])%s\s*=\s*([\d.]+)\s*(cm|mm|pt)?" % name, opt)
    if not m:
        return None
    v = float(m.group(1))
    return {"mm": v / 10, "pt": v / 28.45, "cm": v, None: v}[m.group(2)]


def achsen_meldungen(d):
    """Koordinatensystem (tikzpicture mit grid): gleich viele Kästchen je Einheit auf beiden Achsen, Kästchen quadratisch
    (befunde-M10 #497: „Längeneinheit auf beiden Achsen gleich viele Kästchen“)."""
    m = []
    bild = re.compile(r"\\begin\{tikzpicture\}(\[(?:[^\[\]]|\[[^\]]*\])*\])?(.*?)\\end\{tikzpicture\}", re.S)
    for ort, s in texte_mit_ort(d):
        for j, b in enumerate(bild.finditer(s), 1):
            opt, inhalt = b.group(1) or "", b.group(2)
            sc = _cm(opt, "scale") or 1.0
            ex = (_cm(opt, "x") or 1.0) * sc
            ey = (_cm(opt, "y") or 1.0) * sc
            for g in re.finditer(r"\\draw\[([^\]]*)\][^;]*?\bgrid\b(\[[^\]]*\])?", inhalt):
                o = g.group(1) + "," + (g.group(2) or "")
                st = _cm(o, "step")
                xs = _cm(o, "xstep") or st or 1.0
                ys = _cm(o, "ystep") or st or 1.0
                kx, ky = 1 / xs, 1 / ys
                wo = "%s (Bild %d)" % (ort, j)
                if abs(kx - ky) > 1e-6:
                    m.append("Achsen %s: ungleich viele Kästchen je Einheit (x %g, y %g) – #497" % (wo, kx, ky))
                elif abs(ex * xs - ey * ys) > 0.02:
                    m.append("Achsen %s: Kästchen nicht quadratisch (%.1f mm × %.1f mm) – #497"
                             % (wo, ex * xs * 10, ey * ys * 10))
    return m


# ---------------------------------------------------------------------------------------------------------------------
# 2. TeX bauen
# ---------------------------------------------------------------------------------------------------------------------
PRAEAMBEL = r"""\documentclass[11pt]{article}
\usepackage{mathblatt}
\usepackage{array}
\usepackage{tabularx}
\usepackage{lastpage}
%(qrpaket)s\usetikzlibrary{decorations.pathreplacing}
\newif\ifloesung
%(loesung)s
%% erzeugt von blattbau werkzeuge/blockblatt-satz.py aus %(quelle)s – nicht von Hand ändern, die Daten ändern
\newif\ifbbeinstieg\newif\ifbbweitere\newif\ifbbecke
%(ecke_an)s
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\setlength{\footskip}{14pt}%% Ergebniszeile über dem Feld der Kennung (qrmarke KENN_FELD)
\newsavebox{\bbmess}\newsavebox{\bbskizze}\newsavebox{\bbtafel}
%% Kennung unten rechts auf jeder Seite (Stelle wie qrmarke.ecke_tex); Seite 1 von Einstieg und Arbeitsteil trägt sie mit dem Code
\newcommand{\bbkennung}{%(kennung_fuss)s}
\newcommand{\bbseitenzahl}{\ifbbweitere Weitere Aufgaben\else\thepage/\pageref*{bbende}\fi}
%% Ergebnisse kopfüber (22.11.10): unterer Rand der Zeile fest 11,8 mm über dem Blattrand, mehr Zeilen wachsen nach oben – so
%% bleibt das Feld der Kennung (qrmarke KENN_FELD, bis 11 mm) frei, auch wenn die Zeile umbricht; Seitenzahl darunter,
%% Grundlinie 6 mm. W122: 13,7 → 11,8 mm – auf einer vollen Seite klebte die Zeile an der letzten Textzeile (2,6 mm)
\newcommand{\bbergebnisse}{\begin{tikzpicture}[remember picture,overlay]\node[rotate=180,anchor=north,inner sep=0pt,font=\footnotesize,text=mbgrau] at ([yshift=11.8mm]current page.south) {\parbox{\headwidth}{\centering\ergebnisseite}};%%
\node[anchor=base,inner sep=0pt,font=\footnotesize,text=mbgrau] at ([yshift=6mm]current page.south) {\bbseitenzahl};\end{tikzpicture}}
\newcommand{\bbfussmess}{\sbox{\bbmess}{\footnotesize\ergebnisseite}\typeout{BBFUSS|\the\value{page}|\the\wd\bbmess|\the\headwidth}}
%(fusszeile)s
\relpenalty=10000\binoppenalty=10000
\hyphenpenalty=10000\exhyphenpenalty=10000\emergencystretch=1.5em
\newwrite\bbseiten\immediate\openout\bbseiten=\jobname.seiten
\newcommand{\bbmarke}[1]{\write\bbseiten{#1 \thepage}}
\newcommand{\vermerk}[1]{\quad\text{\scriptsize\color{mbgrau}\textbar\ #1}}
\newcommand{\bbvermerk}[1]{\text{\scriptsize\color{mbgrau}\textbar\ #1}}
\makeatletter
\newcommand{\raum}[3]{%% #1 Zeilen (je 12 mm), #2 Musterlösung (nur in der Lösungsfassung), #3 Kennung für die Raumprüfung
\ifnum#1=0 \ifloesung\par\smallskip\noindent\sbox{\bbmess}{\parbox[t]{\linewidth}{\color{black!75}#2}}%%
\typeout{BBRAUMNULL|#3|\the\ht\bbmess|\the\dp\bbmess}{\color{black!75}#2}\par\fi\else\raumgitter{#1}{#2}{#3}\fi}
\newcommand{\raumgitter}[3]{%% raum 0 (W120): kein Gitter – Antwort steht im Text (Tabelle, Kästchen); Lösung als Zeile darunter
\ifloesung\sbox{\bbmess}{#2}\typeout{BBRAUM|#3|#1|\the\ht\bbmess|\the\dp\bbmess|\the\wd\bbmess|\the\linewidth}\fi
\par\addvspace{3pt}{\parskip\z@\noindent\begin{tikzpicture}\pgfmathsetlengthmacro{\mbh}{#1*\mbrechenhoehe}\pgfmathsetlengthmacro{\mbb}{\linewidth}%%
\pgfmathsetlengthmacro{\mbbg}{floor(\mbb/14.22638)*14.22638}\pgfmathsetlengthmacro{\mbhg}{floor(\mbh/14.22638)*14.22638}%%
\path[use as bounding box] (0,0) rectangle (\mbb,\mbh);%% Gitter hängt oben, ganze 5-mm-Kästchen (keine halbe Spalte, keine Linie durch die erste Zeile)
\begin{scope}[shift={(0,\mbh)}]\draw[step=5mm,black!22,line width=0.3pt] (0,-\mbhg) grid (\mbbg,0);\end{scope}%%
\ifloesung\node[anchor=north west,inner sep=0pt,text=black!75] at (0.25,\mbh-0.19cm) {\rule{0pt}{2.05\ht\strutbox}#2};\fi
\end{tikzpicture}\par}}
\makeatother
\newcommand{\feldkopf}[1]{\par\medskip\noindent{\bfseries #1}\par\smallskip}
\newcommand{\etappe}[1]{\makebox[3.4cm][l]{\small\color{mbgrau}\parbox[t]{3.3cm}{\raggedright #1}}}
\newlength{\NRab}
\newcommand{\hervor}[2]{\par\noindent\vbox{\noindent{\bfseries #1}\par\smallskip\noindent\hbox{\hspace{1.6em}{\color{mbgrau}\vrule width 2.2pt}\hspace{0.9em}\begin{minipage}{\dimexpr\linewidth-3.2em\relax}\vspace{3pt}#2\vspace{3pt}\end{minipage}}}\par}
\newcommand{\lzeilen}[1]{$\renewcommand{\arraystretch}{2.05}\begin{array}[t]{@{}r@{\;}l@{}}#1\end{array}$}
\newcommand{\ischritt}[2]{\par\noindent\hangindent1.6em\hangafter1\makebox[1.6em][l]{#1.}#2\par\medskip}
\newcommand{\bbmehr}{\par\medskip\noindent{\color{mbgrau}\bfseries Mehr Aufgaben: Lösungs-QR}\par\medskip}
\newcommand{\ergebnisseite}{\ifcase\value{page}\or
%(fuss)s\fi}
"""

# Ergebnisse kopfüber (Register 22.11.10; auf Blatt, Weiteren Aufgaben, Lösungsfassung und Wiederholung gleich – nicht bei
# Test und Check, die der Setzer nicht baut); Kennung unten rechts auf jeder Seite (21.11.12)
KENNUNG_SEITE = (r"\fancyfoot[R]{\ifbbecke\ifnum\value{page}=1 \else\bbkennung\fi\else\bbkennung\fi}")
FUSS_BLATT = (r"\fancyfoot[C]{\footnotesize\color{mbgrau}\ifbbeinstieg Einstieg\else"
              r"\bbfussmess\bbergebnisse\fi}"
              + "\n" + KENNUNG_SEITE)
FUSS_LEER = r"\fancyfoot[C]{}" + "\n" + KENNUNG_SEITE

TRENN = r" \textperiodcentered\ "


def hat_bruch(s):
    return bool(re.search(r"\\[dt]?frac", s))


def phantome(zeilen):
    """Zeilen, die mit „=“ beginnen, bekommen die linke Seite der letzten vollen Gleichung als Phantom."""
    aus, links = [], ""
    for z in zeilen:
        s = z.strip()
        if s.startswith("="):
            aus.append((True, (r"\phantom{%s} " % links if links else "") + s))
        else:
            if "=" in s:
                links = s.split("=", 1)[0].rstrip()
            aus.append((False, s))
    return aus


def raum_formfehler(t, o, augenmass=False):
    """Arbeitsraum nach bauanweisung „Satz“ (27.11.2, 30.11.3) und „Seiten und Länge“: bemessen an der Lösungsfassung.
    Gebrochen (HALT, L 11.12.): Raum ohne Musterlösung – nichts, woran er sich bemessen ließe. raum 0 prüft raum_bemessen
    am Satz (Lösung höher als eine Zeile = kein kurzer Eintrag)."""
    if not isinstance(t, dict):
        return []
    F = []
    if (not augenmass and t.get("raum") and "musterloesung" not in t and "musterloesung_text" not in t
          and not t.get("ohne_ergebnis")):
        F.append("%s: raum %d ohne Musterlösung lässt sich nicht an der Lösungsfassung bemessen (bauanweisung „Satz“, "
                 "27.11.2) – Musterlösung als Tafelbild angeben und raum weglassen; Augenmaß nur bei Zeichnungen "
                 "(ohne_ergebnis)" % (o, t["raum"]))
    return F


def raum_von(t):
    if "raum" in t:
        return t["raum"]
    if "_raum" in t:                  # vom Setzer an der Lösungsfassung bemessen (raum_bemessen)
        return t["_raum"]
    if "musterloesung" in t:
        return min(len(t["musterloesung"]) + 1, RAUM_MAX)
    if "musterloesung_text" in t:
        return 2
    return None


def loesung_von(t):
    """Was die Lösungsfassung in den Rechenraum setzt: Musterlösung, sonst das Ergebnis (#505: jede Aufgabe zeigt etwas)."""
    if "musterloesung" in t:
        return r"\lzeilen{" + r"\\ ".join(t["musterloesung"]) + "}"
    if "musterloesung_text" in t:
        return t["musterloesung_text"]
    if t.get("ergebnis"):
        return t["ergebnis"]
    if t.get("ohne_ergebnis"):
        return r"{\itshape %s}" % t["ohne_ergebnis"]
    return ""


def neben(text, skizze, links="0.6"):
    """Text links, Skizze rechts daneben (skizze_tikz an Beispiel, Teilaufgabe, Aufgabe)."""
    rechts = "%.2f" % (0.97 - float(links))
    return (r"\begin{minipage}[t]{%s\linewidth}%s\end{minipage}\hfill"
            r"\begin{minipage}[t]{%s\linewidth}\vspace{0pt}\raggedleft %s\end{minipage}" % (links, text, rechts, skizze))


def ecke(opts):
    """Lösungs-QR oben rechts und Kennung unten rechts (qrmarke.ecke_tex), nur im Blatt."""
    if not opts.get("lqr"):
        return ""
    return qrmarke.ecke_tex(opts["lqr"]["url"], MARKE_L, opts["lqr"]["kennung"], farbe="mbgrau")


def lage_tex(d, opts):
    lg = d.get("lage")
    if not (opts.get("durchsicht") and lg):
        return ""
    kl = str(lg.get("klasse") or "")
    teile = [lg.get("situation"), lg.get("niveau"), (kl if re.match(r"Kl\.|Klasse", kl) else "Kl. %s" % kl) if kl else None]
    text = "Durchsicht – Lage: " + TRENN.join(str(x) for x in teile if x)
    return (r"\begin{tikzpicture}[remember picture,overlay]\node[anchor=north,inner sep=0pt,font=\scriptsize,text=mbgrau]"
            r" at ([yshift=-6mm]current page.north) {%s};\end{tikzpicture}" % text)


def kopfblock(inhalt, vorsatz=""):
    """Kopf links vom Code, mindestens so tief, dass darunter nichts unter den Code gerät."""
    return (r"\noindent%s\begin{minipage}[t]{\dimexpr\linewidth-%s\relax}" % (vorsatz, QR_RAND) + "\n" + inhalt
            + r"\end{minipage}\rule[-%s]{0pt}{%s}\par" % (KOPF_TIEFE, KOPF_TIEFE) + "\n")


def mess_kopf(nr, z):
    return (r"\sbox{\bbmess}{\footnotesize %s}\typeout{BBKOPF|%d|\the\wd\bbmess|\the\dimexpr\linewidth-%s\relax}"
            % (z, nr, QR_RAND))


TRENN_K = r"~\textperiodcentered\penalty100\ "   # Kopf Zeile 2: „·“ hängt am Block davor, nie am Zeilenanfang;
                                                # Umbruch dort kostet, zwischen Gruppen nicht


def zeile2(k):
    """Zeile 2 des Kopfs: Kurznamen (Feld kurz), jeder Block unteilbar; umbrochen wird nur hinter „·“ oder zwischen Gruppen."""
    def fett(b):
        t = block_kurz(b)
        return r"\mbox{%s}" % (r"\textbf{%s}" % t if block_name(b) == k["aktuell"] else t)
    if k.get("gruppen"):     # Variante C (Register 29.11.9): je Gruppe vorn ein kleiner grauer Name, Gruppen mit Abstand
        out = []
        for g in k["gruppen"]:
            name = g["name"] if g["name"].endswith(":") else g["name"] + ":"
            bl = [fett(b) for b in g["bloecke"]]
            bl[0] = r"\mbox{{\scriptsize\color{black!45}%s}\enspace %s}" % (name, bl[0])
            out.append(TRENN_K.join(bl))
        return r"\hspace{1.2em plus 0.3em}".join(out)
    return TRENN_K.join(fett(b) for b in k["kette"])


def kopf_tex(k, vorsatz=""):
    if "gebiet" not in k:            # ohne Gebietsdatei: nur der Titel (bauanweisung.md „Wo eine Gebietsdatei steht …“)
        return "\n" + kopfblock(r"\raggedright{\Large\bfseries %s}\par" % k["titel"] + "\n", vorsatz)
    z1 = k["gebiet"] + ": " + TRENN.join(r"\textbf{%s}" % t if t == k["teilgebiet"] else t for t in k["teilgebiete"])
    z2 = zeile2(k)
    inhalt = (r"\raggedright{\footnotesize\color{mbgrau}%s\par}" % z1 + "\n"
              + r"{\footnotesize\color{mbgrau}%s\par}\medskip" % z2
              + "\n" + r"{\Large\bfseries %s}\par" % k["titel"] + "\n")
    return mess_kopf(1, z1) + mess_kopf(2, z2) + "\n" + kopfblock(inhalt, vorsatz)


def kopf_einstieg(k, vorsatz=""):
    """Kopf der Einstiegsseite (W122, befunde-M10 #557: Kopf lesbarer, Lösungs-QR nicht hineingezwängt, die ganze Seite
    nutzen – auf Probe): oben groß der Titel, der Code steht allein rechts daneben; darunter über die volle Breite die
    Lage im Gebiet als kleine Tafel – eine Zeile für das Gebiet mit seinen Teilgebieten, dann je Gruppe eine Zeile (Name
    grau, Blöcke mit Kurznamen, der jetzige fett). Inhalt wie Register 23.11.1 und 29.11.9, nur größer und zeilenweise;
    der knappe Kopf (kopf_tex) bleibt für Blätter ohne Einstieg."""
    if "gebiet" not in k:
        return kopf_tex(k, vorsatz)

    def marke(text, jetzt):
        return r"\mbox{%s}" % (r"\textbf{\color{black}%s}" % text if jetzt else text)

    zeilen = [(k["gebiet"], TRENN_K.join(marke(t, t == k["teilgebiet"]) for t in k["teilgebiete"]))]
    if k.get("gruppen"):
        zeilen += [(g["name"].rstrip(":"), TRENN_K.join(marke(block_kurz(b), block_name(b) == k["aktuell"])
                                                        for b in g["bloecke"])) for g in k["gruppen"]]
    else:
        zeilen.append(("", TRENN_K.join(marke(block_kurz(b), block_name(b) == k["aktuell"]) for b in k["kette"])))
    tafel = (r"\noindent{\color{black!25}\rule{\linewidth}{0.4pt}}\par\vspace{2pt}" + "\n"
             + r"\noindent{\small\color{black!62}\renewcommand{\arraystretch}{1.3}"
             + r"\begin{tabularx}{\linewidth}{@{}>{\color{mbgrau}}l@{\hspace{1.4em}}>{\raggedright\arraybackslash}X@{}}" + "\n"
             + (r"\\" + "\n").join("%s & %s" % z for z in zeilen) + "\n"
             + r"\end{tabularx}}\par\vspace{1pt}" + "\n"
             + r"\noindent{\color{black!25}\rule{\linewidth}{0.4pt}}\par\bigskip" + "\n")
    titel = r"\raggedright{\LARGE\bfseries %s}\par" % k["titel"] + "\n"
    return "\n" + kopfblock(titel, vorsatz) + tafel


def kopf_klein(k, wort, vorsatz=""):
    tr = r"\ \textperiodcentered\ "          # Abstand vor dem Punkt sichtbar (T2 Handwerk 7)
    inhalt = r"{\large\bfseries %s}{\color{mbgrau}%s%s}\par" % (k["titel"], tr, wort) + "\n"
    return (r"\sbox{\bbmess}{\large\bfseries %s%s%s}\typeout{BBKOPF|3|\the\wd\bbmess|\the\dimexpr\linewidth-%s\relax}"
            % (k["titel"], tr, wort, QR_RAND) + "\n" + kopfblock(inhalt, vorsatz))


def gebunden(t):
    """Keine Zahl am Zeilenanfang durch Umbruch („Steigung / 2.“ liest sich wie eine Listennummer): im Text außerhalb von
    $…$ wird das Leerzeichen vor einer Zahl geschützt – nur hinter einem Wort, nie in TeX-Code (\\befehl, plus, =)."""
    def wort_ok(vor):
        w = re.split(r"\s", vor)[-1]
        return bool(w) and "\\" not in w and "=" not in w and w not in ("plus", "minus", "to", "spread")
    teile = re.split(r"(\$[^$]*\$)", t)
    for j in range(0, len(teile), 2):
        teile[j] = re.sub(r"(?<=\S) (?=\d)", lambda m: "~" if wort_ok(m.string[:m.start()]) else " ", teile[j])
    for j in range(1, len(teile), 2):          # Zahl in Mathe hinter einem Wort: „nach $4$ Sekunden“
        if teile[j - 1].endswith(" ") and re.match(r"\$\d", teile[j]) and wort_ok(teile[j - 1][:-1]):
            teile[j - 1] = teile[j - 1][:-1] + "~"
    return "".join(teile)


def neu_tex(neu):
    zeilen = [r"\noindent\hspace*{1.6em}%s\par" % gebunden(z) for z in neu]
    zeilen[-1] += r"\medskip"
    return "\n" + r"\feldkopf{Neu hier}" + "\n" + "\n".join(zeilen) + "\n"


def idee_tex(i, mit_qr):
    # Flattersatz ohne \raggedright: dort beendet „\\“ den Absatz, und die Folgezeile verlöre den Einzug des Schritts
    # Überschrift: „Die Idee“; idee.titel für Einstiege, die nur motivieren („Motivation“, befunde-M10 #559)
    s = ["", r"\feldkopf{%s}" % (i.get("titel") or "Die Idee"),
         r"\noindent\begin{minipage}[t]{0.50\linewidth}\vspace{0pt}\rightskip=0pt plus 1fil\relax"]
    if i.get("frage"):          # Frage vorweg, ohne Nummer: Motivation ist kein Schritt (#441, B4 Handwerk 5)
        s.append(r"\noindent %s\par\medskip" % gebunden(i["frage"]))
    s += [r"\ischritt{%d}{%s}" % (n, gebunden(t)) for n, t in enumerate(i["schritte"], 1)]
    s += ["", r"\end{minipage}\hfill", r"\begin{minipage}[t]{0.46\linewidth}\vspace{0pt}\centering", i["skizze_tikz"]]
    if mit_qr and i.get("qr"):
        q = i["qr"]
        s.append(r"\par\medskip\noindent\makebox[\linewidth][r]{{\scriptsize\color{mbgrau}%s}\hspace{2mm}"
                 r"\begin{tikzpicture}[baseline=(mbqr.center)]%s\end{tikzpicture}}"
                 % (q.get("unter", "Web-App"), qrmarke.code_tex(q["url"], "A", 18)))
    s += [r"\end{minipage}", ""]
    return "\n".join(s)


def verweise(d):
    """vorab_verweis (Objekt oder Liste) → (gedruckt, fehlt): gedruckt wird nur ein Ziel, das als gebautes Blatt existiert
    (Feld vorhanden: true); sonst bleibt der Vorlauf allein (Register 29.11.12 Grenze, B6 Handwerk 11)."""
    vv = d.get("vorab_verweis")
    if not vv:
        return [], []
    vv = vv if isinstance(vv, list) else [vv]
    return [v for v in vv if v.get("vorhanden")], [v for v in vv if not v.get("vorhanden")]


def verweis_tex(vv):
    """Zeile im Vorlauf (Register 29.11.12): früheres Verfahren steht auf seinem eigenen Blatt."""
    vor = " ".join(v["text"].strip() for v in vv if v.get("text"))
    vor = vor + " " if vor else ""
    gebiete = list(dict.fromkeys(v["gebiet"] for v in vv))
    if len(gebiete) == 1:
        ziele = " und ".join("„%s“" % v["block"] for v in vv)
        ziel = ("Blatt %s" if len(vv) == 1 else "Blätter %s") % ziele + " (%s)" % gebiete[0]
    else:
        ziel = " und ".join("Blatt „%s“ (%s)" % (v["block"], v["gebiet"]) for v in vv)
    return ("\n" + r"\par\smallskip\noindent{\small %sKannst du das nicht mehr sicher: %s.}\par\medskip"
            % (vor, ziel) + "\n")


def woerter_tex(w):
    reihen = []
    for x in w:
        r = r"\textbf{%s} & %s & %s" % (x["wort"], x.get("schreibweise", ""), x["bedeutung"])
        if x.get("unter"):
            r += "\\\\[-6pt]\n" + r"{\small %s} & &" % x["unter"]
        reihen.append(r)
    return ("\n" + r"\feldkopf{Wörter}" + "\n" + r"{\renewcommand{\arraystretch}{1.15}%" + "\n"
            + r"\noindent\begin{tabularx}{\linewidth}{@{\hspace{1.6em}}l@{\quad}l@{\quad}>{\raggedright\arraybackslash}X@{}}"
            + "\n" + "\\\\[16pt]\n".join(reihen) + "\n" + r"\end{tabularx}}\par\bigskip" + "\n")   # Bedeutung bricht um


def vorgehen_tex(m):
    reihen = []
    for n, e in enumerate(m["etappen"], 1):
        text = e["text"] + (r"\hfill{\scriptsize\color{mbgrau}%s}" % e["vermerk"] if e.get("vermerk") else "")
        reihen.append(r"%d.~%s & %s" % (n, e["name"], text))
    tab = ""
    for j, r in enumerate(reihen):
        tab += r + ("" if j == len(reihen) - 1 else ("\\\\[12pt]" if hat_bruch(r) else "\\\\[3pt]")) + "\n"
    inhalt = ""  # Titel steht im Kopf „Algorithmus: <wofür>“ (Register 30.11.7)
    inhalt += r"\begin{tabularx}{\linewidth}{@{}l@{\quad}>{\raggedright\arraybackslash}X@{}}" + "\n" + tab + r"\end{tabularx}"
    if m.get("schluss"):
        inhalt += r"\par\smallskip" + "\n" + m["schluss"]
    return "\n" + r"\bigskip" + "\n" + (r"\hervor{Algorithmus: %s}{" % m["titel"] if m.get("titel") else r"\hervor{Algorithmus}{") + inhalt + "}\n"


AUFTRAG = re.compile(r"\s*\\q?quad\s*(?:\\mid|\|)\s*(?:\\[,;:!]\s*)?(.+?)\s*$")


def tafel_teilen(tex):
    """Zeile des Beispiels → (links, rechts ab „=“, Auftragsstrich): Tafelbild am „=“ ausgerichtet, Auftragsstriche in einer
    Flucht (allgemein.md 2.3a (1), (11); B6 Handwerk 8, T2 Handwerk 1). Ohne „=“ auf oberster Ebene: links None."""
    auftrag = ""
    m = AUFTRAG.search(tex)
    if m:
        auftrag, tex = m.group(1), tex[:m.start()]
    tex = tex.strip()
    tiefe = 0
    for i, c in enumerate(tex):
        if c == "{":
            tiefe += 1
        elif c == "}":
            tiefe -= 1
        elif tiefe == 0 and (c == "=" or tex.startswith(r"\approx", i)) and (i == 0 or tex[i - 1] != "\\"):
            links = tex[:i].rstrip()
            if re.search(r"\\text|\\to\b|\\Rightarrow|\\!:", links) or len(links) > 40:
                break                       # links steht Text oder ein Schluss, keine Gleichung: nicht ausrichten
            return links, tex[i:], auftrag
    return None, tex, auftrag


TAFEL = r"@{}l@{\ }r@{}l@{\qquad}l@{}"


def beispiel_tex(b, namen):
    zeilen = b["zeilen"]
    reihen, letzte, roh = [], None, []
    for z in zeilen:
        n = namen.index(z["etappe"]) + 1
        if z["etappe"] != letzte:
            et = "%d. %s" % (n, z["etappe"]) + (": " + z["zusatz"] if z.get("zusatz") else "")
        else:
            et = (r"\phantom{%d. }%s" % (n, z["unter"])) if z.get("unter") else ""
        letzte = z["etappe"]
        links, rechts, auftrag = tafel_teilen(z["tex"])
        rand = []
        if auftrag:
            rand.append(r"$\mid\; %s$" % auftrag)
        if z.get("vermerk"):
            rand.append(r"$\bbvermerk{%s}$" % z["vermerk"])
        roh.append((et, links, rechts, r"\quad ".join(rand)))
    mit_rand = any(x[3] for x in roh)        # Randspalte (Auftragsstrich, Vermerk) nur, wenn eine Zeile sie braucht
    spalten = TAFEL if mit_rand else r"@{}l@{\ }r@{}l@{}"
    for et, links, rechts, rand in roh:
        if links is None and not rand:      # Zeile ohne „=“ (Wahl, Schluss): darf in die Randspalte reichen
            reihen.append(r"\etappe{%s} & \multicolumn{%d}{@{}l@{}}{$%s$}" % (et, 3 if mit_rand else 2, rechts))
        elif links is None:
            reihen.append(r"\etappe{%s} & \multicolumn{2}{@{}l@{}}{$%s$} & %s" % (et, rechts, rand))
        else:
            reihen.append(r"\etappe{%s} & $%s$ & ${}%s$" % (et, links, rechts) + (" & %s" % rand if mit_rand else ""))
    def abstand(j):
        return "\\\\[14pt]" if hat_bruch(zeilen[j]["tex"]) else "\\\\[10pt]"
    tab = "".join(r + ("" if j == len(reihen) - 1 else abstand(j)) + "\n" for j, r in enumerate(reihen))
    tafel = r"\begin{tabular}{%s}" % spalten + "\n" + tab + r"\end{tabular}"
    gg = [r"\etappe{%s} & %s" % (w, b[f]) for w, f in (("Gegeben", "gegeben"), ("Gesucht", "gesucht")) if b.get(f)]
    auftrag = b["aufgabe"]
    if gg:
        auftrag += (r"\par\medskip" + "\n" + r"\begin{tabular}{@{}l@{\ }l@{}}" + "\n" + "\\\\\n".join(gg) + "\n"
                    + r"\end{tabular}")
    nr = b.get("nebenrechnung")
    if b.get("skizze_tikz") and not nr:
        # Skizze rechts neben dem ganzen Beispiel, wenn Auftrag und Tafelbild daneben Platz haben (B6 Handwerk 9);
        # sonst wie bisher neben dem Auftrag
        s = (r"\hervor{Beispiel}{\sbox{\bbskizze}{%s}\sbox{\bbtafel}{%s}%%" % (b["skizze_tikz"], tafel) + "\n"
             + r"\ifdim\dimexpr\wd\bbtafel+\wd\bbskizze+8mm\relax<\linewidth\typeout{BBBSP|neben allem}" + "\n"
             + r"\noindent\begin{minipage}[t]{\dimexpr\linewidth-\wd\bbskizze-6mm\relax}\vspace{0pt}" + "\n"
             + auftrag + r"\par\medskip" + "\n" + r"\noindent\usebox{\bbtafel}\end{minipage}\hfill"
             + r"\begin{minipage}[t]{\wd\bbskizze}\vspace{0pt}\usebox{\bbskizze}\end{minipage}" + "\n"
             + r"\else\typeout{BBBSP|neben dem Auftrag}" + "\n" + r"\noindent" + neben(auftrag, r"\usebox{\bbskizze}", "0.62") + r"\par\medskip" + "\n"
             + r"\noindent\usebox{\bbtafel}" + "\n" + r"\fi" + "\n"
             + r"\par\medskip" + "\n" + r"\noindent %s}" % b["antwort"] + "\n")
        return "\n" + r"\bigskip" + "\n" + s
    if b.get("skizze_tikz"):
        auftrag = r"\noindent" + neben(auftrag, b["skizze_tikz"], "0.62")
    s = r"\hervor{Beispiel}{%s\par\medskip" % auftrag + "\n"
    vor = ""
    if nr:
        # Lage der Nebenrechnung: so tief wie die Zeilen vor „ab_zeile“ samt ihrem Abstand (gemessen, nicht geschätzt)
        a = nr["ab_zeile"]
        if a > 1:
            davor = "".join(reihen[j] + abstand(j) + "\n" for j in range(a - 1))
            vor = (r"\sbox{\bbmess}{\begin{tabular}{%s}" % spalten + "\n" + davor + r"\end{tabular}}"
                   r"\setlength{\NRab}{\dimexpr\ht\bbmess+\dp\bbmess\relax}\typeout{BBNRAB|\the\NRab}%" + "\n")
        else:
            vor = r"\setlength{\NRab}{0pt}%" + "\n"
        s += r"\noindent\begin{minipage}[t]{0.66\linewidth}\vspace{0pt}" + "\n"
    else:
        s += r"\noindent\begin{minipage}[t]{\linewidth}\vspace{0pt}" + "\n"
    s += tafel + "\n" + r"\end{minipage}"
    if nr:
        nz = phantome(nr["zeilen"])
        inn = ""
        for j, (folge, t) in enumerate(nz):
            if j:
                inn += r"\par" + ("" if folge else r"\smallskip") + "\n"
            inn += "$%s$" % t
        s += (r"\hfill" + "\n" + r"\begin{minipage}[t]{0.30\linewidth}\vspace{\NRab}" + "\n"
              + r"\hbox{{\color{mbgrau}\vrule width 0.6pt}\hspace{0.6em}\begin{minipage}{0.9\linewidth}"
              r"{\small\color{mbgrau}Nebenrechnung}\par\smallskip" + "\n"
              + r"{\small" + inn + r"}\end{minipage}}" + "\n" + r"\end{minipage}")
    s += r"\par\medskip" + "\n" + r"\noindent %s}" % b["antwort"] + "\n"
    return "\n" + r"\bigskip" + "\n" + vor + s


def teil_tex(t, kenn_, buchstabe_cmd=None):
    cmd = buchstabe_cmd or (r"\steil" if t.get("stern") else r"\teil")
    text = neben(t["text"], t["skizze_tikz"]) if t.get("skizze_tikz") else t["text"]
    return (cmd + r" \bbmarke{%s}%s" % (kenn_, text) + "\n"
            + r"\raum{%d}{%s}{%s}" % (raum_von(t), loesung_von(t), kenn_) + "\n")


def platz(t):
    """Needspace einer Teilaufgabe: Rechenraum + Kopfzeile, eine Skizze daneben zählt mit (T2 Meldung an S)."""
    cm = "%.1fcm" % ((raum_von(t) * ZEILE_MM + 15) / 10)
    if t.get("skizze_tikz"):
        return (r"\sbox{\bbmess}{%s}\Needspace*{\dimexpr%s+\ht\bbmess+\dp\bbmess\relax}" % (t["skizze_tikz"], cm))
    return r"\Needspace*{%s}" % cm


def aufgabe_tex(a, wozu=False, teilbar=False):
    """teilbar: Weitere Aufgaben – zwischen Teilaufgaben darf umbrochen werden, damit die Nummern fortlaufend stehen
    (T2 Handwerk 14), nicht eine Nummer je Seite."""
    nr = a["nr"]
    kopf = (r"\textbf{%s}\par" % a.get("titel", "Wozu das Ganze?") + "\n" + a["text"]) if wozu else a["kopf"]
    s0 = r"\setcounter{aufgabe}{%d}" % (nr - 1) + "\n"     # die Nummer steht fest, auch wenn davor ausgelagert wurde
    teile = a.get("teile")
    if teile and a.get("skizze_tikz"):   # Skizze zur ganzen Nummer: rechts neben dem Kopf (B5 Handwerk 12, T2 Handwerk 16)
        kopf = neben(kopf, a["skizze_tikz"], "0.58")
    if not teile:
        sk = ("\n" + r"\par\noindent\hfill\begin{minipage}[t]{0.37\linewidth}\raggedleft %s\end{minipage}\par"
              % a["skizze_tikz"]) if a.get("skizze_tikz") else ""
        return (s0 + r"\begin{aufgabe}{%s}\bbmarke{%d}" % (kopf, nr) + sk + "\n"
                + r"\raum{%d}{%s}{%d}" % (raum_von(a), loesung_von(a), nr) + "\n" + r"\end{aufgabe}" + "\n")
    if a.get("teile_nebeneinander"):
        zeile = r"\qquad ".join(r"%s) \bbmarke{%d%s}%s" % (chr(97 + i), nr, chr(97 + i), t["text"])
                                for i, t in enumerate(teile))
        loes = r"\quad ".join(r"%s) %s" % (chr(97 + i), loesung_von(t)) for i, t in enumerate(teile) if loesung_von(t))
        return (s0 + r"\begin{aufgabe}{%s}" % kopf + "\n" + r"\par\smallskip\noindent\hspace*{1.6em}" + zeile + "\n"
                + r"\raum{%d}{%s}{%d}" % (a["raum"], loes, nr) + "\n" + r"\end{aufgabe}" + "\n")
    summe = sum(raum_von(t) for t in teile)
    if (summe <= UMBRUCH_AB and not teilbar) or len(teile) == 1:
        s = s0 + r"\begin{aufgabe}{%s}" % kopf + "\n" + r"\begin{teile}" + "\n"
        # eine einzige Teilaufgabe trägt keinen Buchstaben („a)“ ohne „b)“, B4 Handwerk 12)
        s += "".join(teil_tex(t, kenn(nr, i), r"\item[]" if len(teile) == 1 else None) for i, t in enumerate(teile))
        return s + r"\end{teile}" + "\n" + r"\end{aufgabe}" + "\n"
    # darf zwischen Teilaufgaben umbrechen: Kopf mit a) als Ganzes, dann je Teilaufgabe Needspace für ihren Raum
    s = s0 + r"\begin{aufgabe}{%s}" % kopf + "\n" + r"\begin{teile}" + "\n" + teil_tex(teile[0], "%da" % nr)
    s += r"\end{teile}" + "\n" + r"\end{aufgabe}" + "\n" + r"\begin{teile}\setcounter{teil}{1}" + "\n"
    for i, t in enumerate(teile[1:], 1):
        s += platz(t) + teil_tex(t, kenn(nr, i))
    return s + r"\end{teile}" + "\n"


def ergebnisse_von(liste):
    """(nr, Buchstabe oder None, Ergebnis) je Teilaufgabe mit Ergebnis."""
    out = []
    for a in liste:
        teile = a.get("teile")
        if teile:
            out += [(a["nr"], chr(97 + i), t["ergebnis"]) for i, t in enumerate(teile) if t.get("ergebnis")]
        elif a.get("ergebnis"):
            out.append((a["nr"], None, a["ergebnis"]))
    return out


def fuss_tex(liste, seiten):
    """Ergebniszeile je Seite: „3 $…$ \\quad 4 a) $…$ \\ b) $…$“ – nur Teilaufgaben dieser Seite."""
    if not seiten:
        return "", {}
    je = {}
    einzeln = {a["nr"] for a in liste if len(a.get("teile") or []) == 1}
    for nr, b, e in ergebnisse_von(liste):
        je.setdefault(seiten.get(kenn(nr) if b is None else "%s%s" % (nr, b)), []).append((nr, b, e))
    texte = {}
    for p in sorted(x for x in je if x):
        teile, gruppen = je[p], []
        for nr in dict.fromkeys(x[0] for x in teile):
            st = [x for x in teile if x[0] == nr]
            if st[0][1] is None or nr in einzeln:
                gruppen.append("%s %s" % (nr, st[0][2]))
            else:
                gruppen.append("%s " % nr + r" \ ".join("%s) %s" % (x[1], x[2]) for x in st))
        texte[p] = r" \quad ".join(gruppen)
    letzte = max(texte) if texte else 0
    return "\n".join(texte.get(p, "") + r"\or" for p in range(1, letzte + 1)).rstrip(r"\or") + "\n", texte


def praeambel(d, modus, fuss, opts, quelle):
    qr = bool(opts.get("lqr")) and modus in ("blatt", "wiederholung") or \
        (opts.get("mit_qr") and bool((d.get("idee") or {}).get("qr")) and modus in ("blatt", "loesung"))
    kf = ""
    if opts.get("lqr"):
        kf = (r"\begin{tikzpicture}[remember picture,overlay]\node[anchor=base east,inner sep=0pt,font=\scriptsize,"
              r"text=mbgrau] at ([xshift=-%smm,yshift=%smm]current page.south east) {%s};\end{tikzpicture}"
              % (qrmarke.KENN_X, qrmarke.KENN_Y, opts["lqr"]["kennung"]))
    ecke_an = r"\bbecketrue" if opts.get("lqr") and modus in ("blatt", "wiederholung") else ""
    return PRAEAMBEL % {"qrpaket": "\\usepackage{qrcode}\n" if qr else "", "kennung_fuss": kf, "ecke_an": ecke_an,
                        "loesung": r"\loesungtrue" if modus in ("loesung", "wiederholung-loesung") else "",
                        "quelle": quelle, "fuss": fuss,
                        "fusszeile": FUSS_LEER if modus.startswith("wiederholung") else FUSS_BLATT}


def baue(d, folge, modus, aus, fuss, opts, quelle):
    """modus: blatt · loesung (wie das Blatt, mit Musterlösung, dahinter die ausgelagerten Nummern) · weitere (nur die
    ausgelagerten Nummern) · wiederholung · wiederholung-loesung."""
    s = praeambel(d, modus, fuss, opts, quelle) + r"\begin{document}" + "\n\n"
    k = d["kopf"]
    if modus.startswith("wiederholung"):
        return s + wiederholung_tex(d, modus, opts) + "\n" + r"\end{document}" + "\n"
    if modus == "weitere":
        s += r"\pagenumbering{arabic}" + "\n" + kopf_klein(k, "Weitere Aufgaben")
        for a in folge:
            if a["nr"] in aus:
                s += "\n" + aufgabe_tex(a, wozu=a is d.get("wozu"), teilbar=True)
        return s + "\n" + r"\label{bbende}" + "\n" + r"\end{document}" + "\n"
    im_blatt = modus == "blatt"
    vorsatz = (ecke(opts) if im_blatt else "") + lage_tex(d, opts)
    if d.get("neu") or d.get("idee"):
        # Einstieg (Register 30.11.1): Kopf · Neu hier · Die Idee, dann Umbruch; der Arbeitsteil zählt ab 1
        s += r"\pagenumbering{roman}\bbeinstiegtrue" + "\n" + kopf_einstieg(k, vorsatz)
        if d.get("neu"):
            s += neu_tex(d["neu"])
        if d.get("idee"):
            s += idee_tex(d["idee"], opts.get("mit_qr"))
        s += "\n" + r"\par\write\bbseiten{EINSTIEG \arabic{page}}" + "\n"
        s += r"\newpage\pagenumbering{arabic}\bbeinstiegfalse" + "\n" + kopf_klein(k, "Arbeitsteil",
                                                                                  ecke(opts) if im_blatt else "")
    else:
        s += r"\pagenumbering{arabic}" + "\n" + kopf_tex(k, vorsatz)
    nach_ort = {o: [a for a in folge if a.get("ort", "uebung") == o and a is not d.get("wozu")] for o in ORTE}
    zustand = {"aus": False}

    def nummern(liste, wozu=False):
        out = ""
        for a in liste:
            if a["nr"] in aus:
                if not zustand["aus"]:
                    out += "\n" + r"\bbmehr" + "\n"
                    zustand["aus"] = True
                continue
            zustand["aus"] = False
            out += "\n" + aufgabe_tex(a, wozu=wozu)
        return out

    def anderes(t):
        zustand["aus"] = False
        return t

    s += nummern(nach_ort["vorab"])
    if verweise(d)[0]:
        s += anderes(verweis_tex(verweise(d)[0]))
    if d.get("woerter"):
        s += anderes(woerter_tex(d["woerter"]))
    s += nummern(nach_ort["erkunden"])
    namen = [e["name"] for e in (vorgehen_von(d) or {}).get("etappen", [])]
    if vorgehen_von(d):
        s += anderes(vorgehen_tex(vorgehen_von(d)))
    if d.get("beispiel"):
        s += anderes(beispiel_tex(d["beispiel"], namen))
    s += nummern(nach_ort["uebung"])
    if d.get("wozu"):
        s += nummern([d["wozu"]], wozu=True)
    s += "\n" + r"\par\label{bbende}\write\bbseiten{ENDE \arabic{page}}" + "\n"
    if modus == "loesung" and aus:
        s += r"\newpage\bbweiteretrue" + "\n" + kopf_klein(k, "Weitere Aufgaben")
        for a in folge:
            if a["nr"] in aus:
                s += "\n" + aufgabe_tex(a, wozu=a is d.get("wozu"), teilbar=True)
    return s + "\n" + r"\end{document}" + "\n"


def wiederholung_tex(d, modus, opts):
    """Halbe Seite zum Reaktivieren in der nächsten Stunde (befunde-M10 #542): Kopf klein, Teilaufgaben, Ergebnisse kopfüber."""
    w = d["wiederholung"]
    s = kopf_klein(d["kopf"], "Wiederholung", ecke(opts) if modus == "wiederholung" else "")
    teile = w["teile"]
    if w.get("nebeneinander"):
        # Teilaufgaben in Spalten nebeneinander (T2 Handwerk 13): je Spalte Buchstabe und Text, Skizze, eigener Rechenraum –
        # Skizze und Gesucht beieinander, nichts doppelt, die halbe Seite hält auch mit zwei Rechenzeilen
        if w.get("kopf"):
            s += r"\setcounter{aufgabe}{0}\begin{aufgabe}{%s}\end{aufgabe}" % w["kopf"] + "\n"
        breite = "%.3f" % (0.98 / len(teile) - 0.007)
        spalten = []
        for i, t in enumerate(teile):
            sk = (r"\par\smallskip\centering %s\par" % t["skizze_tikz"]) if t.get("skizze_tikz") else ""
            spalten.append(r"\begin{minipage}[t]{%s\linewidth}\vspace{0pt}\raggedright %s)\ \bbmarke{W%s}%s%s"
                           % (breite, chr(97 + i), chr(97 + i), t["text"], sk) + "\n"
                           + r"\raum{%d}{{\small %s}}{W%s}" % (raum_von(t), loesung_von(t), chr(97 + i))   # schmale Spalte
                           + r"\end{minipage}")
        s += r"\noindent " + "\\hfill\n".join(spalten) + r"\par" + "\n"
    else:
        if w.get("kopf"):
            s += r"\setcounter{aufgabe}{0}\begin{aufgabe}{%s}" % w["kopf"] + "\n"
        s += (r"\begin{teile}" + "\n" + "".join(teil_tex(t, "W" + chr(97 + i)) for i, t in enumerate(teile))
              + r"\end{teile}" + "\n")
        if w.get("kopf"):
            s += r"\end{aufgabe}" + "\n"
    erg = r" \quad ".join("%s) %s" % (chr(97 + i), t["ergebnis"]) for i, t in enumerate(teile) if t.get("ergebnis"))
    s += (r"\par\medskip\noindent\hfill\rotatebox{180}{\footnotesize\color{mbgrau}%s}\par" % erg + "\n"
          + r"\typeout{BBHOEHE|\the\pagetotal|\the\value{page}}" + "\n")
    return s


# ---------------------------------------------------------------------------------------------------------------------
# 3. Satz in Läufen
# ---------------------------------------------------------------------------------------------------------------------
def pdflatex(ordner, stamm):
    env = dict(os.environ, TEXINPUTS=BLATTBAU + ":" + os.environ.get("TEXINPUTS", ""))
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", stamm + ".tex"], cwd=ordner, env=env,
                       capture_output=True, text=True, errors="replace")
    log = open(os.path.join(ordner, stamm + ".log"), encoding="latin-1").read()
    if r.returncode:
        fehler = [z for z in log.splitlines() if z.startswith("!")]
        halt(["Satz scheitert (%s.tex): %s" % (stamm, " | ".join(fehler[:4]) or "siehe Log")])
    return log


def seiten_lesen(ordner, stamm, erwartet):
    zeilen = open(os.path.join(ordner, stamm + ".seiten"), encoding="utf-8").read().split("\n")
    seiten, doppelt = {}, []
    for z in zeilen:
        if z.strip():
            k, p = z.split()
            if k in seiten:
                doppelt.append(k)
            seiten[k] = int(p)
    fehlt = [k for k in erwartet if k not in seiten]
    if doppelt or fehlt:
        halt(["Seitenmarken: doppelt %s, fehlen %s (%s)" % (doppelt, fehlt, stamm)])
    return seiten


def marken(folge):
    m = []
    for a in folge:
        if a.get("teile"):
            m += [kenn(a["nr"], i) for i in range(len(a["teile"]))]
        else:
            m.append(kenn(a["nr"]))
    return m


def im_satz(folge, modus, aus):
    """Nummern, die im Dokument stehen."""
    if modus == "blatt":
        return [a for a in folge if a["nr"] not in aus]
    if modus == "weitere":
        return [a for a in folge if a["nr"] in aus]
    return list(folge)


def setze(d, folge, ordner, stamm, modus, aus, opts, quelle):
    liste = im_satz(folge, modus, aus)
    if modus.startswith("wiederholung"):
        liste = [{"nr": "W", "teile": d["wiederholung"]["teile"]}]
    erwartet = marken(liste)
    seiten, fuss, texte = {}, "", {}
    for lauf in range(1, 5):
        tex = baue(d, folge, modus, aus, fuss, opts, quelle)
        open(os.path.join(ordner, stamm + ".tex"), "w", encoding="utf-8").write(tex)
        log = pdflatex(ordner, stamm)
        neu = seiten_lesen(ordner, stamm, erwartet)
        if lauf > 1 and neu == seiten:
            break
        seiten = neu
        if not modus.startswith("wiederholung"):
            fuss, texte = fuss_tex(liste, seiten)
    else:
        halt(["Seitenlage nach 4 Läufen unruhig (%s)" % stamm])
    if not modus.startswith("wiederholung"):
        soll = [e for _, _, e in ergebnisse_von(liste)]
        ist = " ".join(texte.values())
        fehlt = [e for e in soll if ist.count(e) < 1]
        if fehlt:
            halt(["Ergebnis nicht im Fuß: %s" % fehlt])
    return log, seiten, texte, lauf


def pt(s):
    return float(s.replace("pt", ""))


def raum_gemessen(log):
    g = {}
    for m in re.finditer(r"BBRAUM\|([^|]+)\|(\d+)\|([\d.]+pt)\|([\d.]+pt)\|([\d.]+pt)\|([\d.]+pt)", log):
        g[m.group(1)] = pt(m.group(3)) + pt(m.group(4))
    return g


def raum_bemessen(d, folge, ordner, stamm, aus, opts, quelle, bericht):
    """Rechenraum jeder Teilaufgabe ohne festes raum aus der gesetzten Musterlösung: Zeilen des Tafelbilds + 1, höchstens 8
    (gemeinsam.md „Antwortfeld“, bauanweisung „Satz“ 27.11.2). Braucht die Lösung mehr als 8 Zeilen → HALT (Nebenblatt
    oder Teilaufgabe teilen). Ein Probesatz der Lösungsfassung misst; nichts davon wird ausgeliefert."""
    ziel = {}
    for a in folge:
        if a.get("teile_nebeneinander"):
            continue
        for i, t in enumerate(a.get("teile") or [a]):
            if "raum" not in t and ("musterloesung" in t or "musterloesung_text" in t):
                ziel[kenn(a["nr"], i if a.get("teile") else None)] = t
    st = stamm + "-mass"
    open(os.path.join(ordner, st + ".tex"), "w", encoding="utf-8").write(baue(d, folge, "loesung", aus, "", opts, quelle))
    log = pdflatex(ordner, st)
    g = raum_gemessen(log)
    zu_gross, geaendert, kurz = [], [], []
    for m in re.finditer(r"BBRAUMNULL\|([^|]+)\|([\d.]+pt)\|([\d.]+pt)", log):
        h = (pt(m.group(2)) + pt(m.group(3))) * 25.4 / 72.27
        kurz.append(m.group(1))
        if h > NULL_MAX_MM:
            zu_gross.append("Nr. %s: raum 0 ist nur für einen kurzen Eintrag in derselben Zeile (bauanweisung „Satz“, "
                            "30.11.3) – die Lösung ist %.0f mm hoch, mehr als eine Rechenzeile: eine Rechnung. Musterlösung als "
                            "Tafelbild (musterloesung) und raum weglassen; der Setzer bemisst den Raum (27.11.2)"
                            % (m.group(1), h))
    for kn, t in ziel.items():
        if kn not in g:
            continue
        noetig = math.ceil(((g[kn] * 25.4 / 72.27) + 1.9) / ZEILE_MM - 1e-9)
        if noetig > RAUM_MAX:
            zu_gross.append("Nr. %s: die Musterlösung braucht %d Zeilen (> %d) – Teilaufgabe teilen oder Nebenblatt "
                            "(bauanweisung „Satz“, 27.11.2)" % (kn, noetig, RAUM_MAX))
            continue
        r = min(noetig + 1, RAUM_MAX)
        if r != raum_von(t):
            geaendert.append("%s %d→%d" % (kn, raum_von(t), r))
        t["_raum"] = r
    if zu_gross:
        halt(zu_gross)
    if geaendert:
        bericht.append("Rechenraum an der Lösungsfassung bemessen: " + ", ".join(geaendert))
    if kurz:
        bericht.append("Kurze Einträge (raum 0, ohne Rechenraum): %s – je im Bericht bestätigen: kein Rechenschritt nötig "
                       "(sonst Musterlösung als Tafelbild, raum weglassen; bauanweisung „Satz“ 30.11.3)" % ", ".join(kurz))


def raum_halt(rm, ordner, stamm, tab):
    """Raum passt nicht zur Lösungsfassung → HALT (L 11.12.: „nie wieder“); schon gesetzte PDFs werden entfernt, damit
    nichts Unbemessenes abgegeben werden kann."""
    if not rm:
        return
    for f in os.listdir(ordner):
        if f.startswith(stamm) and f.endswith(".pdf"):
            os.remove(os.path.join(ordner, f))
    halt(rm + ["Raumprüfung:"] + tab + ["Fest gesetztes raum berichtigen oder weglassen (dann bemisst der Setzer)."])


def raumpruefung(log, folge):
    zeilen, meldungen = [], []
    gemessen = {}
    for m in re.finditer(r"BBRAUM\|([^|]+)\|(\d+)\|([\d.]+pt)\|([\d.]+pt)\|([\d.]+pt)\|([\d.]+pt)", log):
        gemessen[m.group(1)] = (int(m.group(2)), pt(m.group(3)) + pt(m.group(4)), pt(m.group(5)), pt(m.group(6)))
    augenmass = set()       # nur Zeichnungen (ohne_ergebnis) und Teile im gemeinsamen Raum (der wird als Ganzes geprüft)
    for a in folge:
        for i, t in enumerate(a.get("teile") or []):
            if a.get("teile_nebeneinander") or ("musterloesung" not in t and "musterloesung_text" not in t
                                                and t.get("ohne_ergebnis")):
                augenmass.add(kenn(a["nr"], i))
        if not a.get("teile") and "musterloesung" not in a and "musterloesung_text" not in a and a.get("ohne_ergebnis"):
            augenmass.add(kenn(a["nr"]))
    for kn in marken(folge) + [kenn(a["nr"]) for a in folge if a.get("teile_nebeneinander")]:
        if kn not in gemessen:
            continue
        r, h, w, lw = gemessen[kn]
        bedarf = h * 25.4 / 72.27 + 1.9                       # Musterlösung + 1,9 mm Abstand oben
        frei = math.floor((r * ZEILE_MM - bedarf) / ZEILE_MM + 1e-9)
        if kn in augenmass:
            zeilen.append((kn, r, "–", "–", "Augenmaß (Zeichnung), nicht geprüft"))
            continue
        m = []
        if bedarf > r * ZEILE_MM:
            m.append("passt nicht (%.0f mm > %.0f mm)" % (bedarf, r * ZEILE_MM))
        if frei > FREI_MAX:
            m.append("%d Zeilen frei (> %d)" % (frei, FREI_MAX))
        if w > lw - 0.25 / 2.54 * 72.27:
            m.append("zu breit (%.0f mm > %.0f mm)" % (w * 25.4 / 72.27, (lw * 25.4 / 72.27) - 2.5))
        zeilen.append((kn, r, "%.1f mm (%d Z.)" % (bedarf, math.ceil(bedarf / ZEILE_MM - 1e-9)), str(max(frei, 0)),
                       "; ".join(m) or "ok"))
        meldungen += ["Raum %s: %s" % (kn, x) for x in m]
    tab = ["| Teilaufgabe | Zeilen | Bedarf der Musterlösung | frei | Befund |", "|---|---|---|---|---|"]
    tab += ["| %s | %s | %s | %s | %s |" % z for z in zeilen]
    return tab, meldungen


def satzmeldungen(log):
    m = []
    for x in re.finditer(r"BBKOPF\|(\d)\|([\d.]+)pt\|([\d.]+)pt", log):
        if float(x.group(2)) > float(x.group(3)):
            m.append("Kopfzeile %s bricht um (%.0f mm > %.0f mm; Register 23.11.1)" % (
                {"1": "1", "2": "2", "3": "Arbeitsteil"}[x.group(1)], float(x.group(2)) * 25.4 / 72.27,
                float(x.group(3)) * 25.4 / 72.27))
    fuss = {}
    for x in re.finditer(r"BBFUSS\|(\d+)\|([\d.]+)pt\|([\d.]+)pt", log):
        if float(x.group(2)) > float(x.group(3)):
            fuss[x.group(1)] = (float(x.group(2)), float(x.group(3)))
    for p, (w, lw) in sorted(fuss.items(), key=lambda z: int(z[0])):
        m.append("Ergebniszeile im Fuß bricht um, Seite %s (%.0f mm > %.0f mm)" % (p, w * 25.4 / 72.27, lw * 25.4 / 72.27))
    if "Overfull \\hbox" in log:
        m.append("Satz: %d Overfull \\hbox (Log)" % log.count("Overfull \\hbox"))
    return m


def seitenzahl(log):
    return int(re.search(r"Output written on .*?\((\d+) pages?", log.replace("\n", "")).group(1))


def frei_seite(pdf, seite, kennung):
    """Wörter unter Code oder Kennung auf einer Seite (qrmarke.frei für Seite 1, hier für jede Seite)."""
    felder = [qrmarke.QR_FELD, qrmarke.KENN_FELD]
    mx, my = (qrmarke.QR_FELD[0] + qrmarke.QR_FELD[2]) / 2, (qrmarke.QR_FELD[1] + qrmarke.QR_FELD[3]) / 2
    stoert = []
    for x0, y0, x1, y1, w in qrmarke.woerter(pdf, seite):
        if w == kennung:
            continue
        if w == MARKE_L and abs((x0 + x1) / 2 - mx) < 3 and abs((y0 + y1) / 2 - my) < 3:
            continue
        if any(x1 > a and x0 < c and y1 > b and y0 < d for a, b, c, d in felder):
            stoert.append(w)
    return stoert


# ---------------------------------------------------------------------------------------------------------------------
# 4. Lösungsseite (Rückmeldeseite blattbau r/, Form wie qr-blatt.py)
# ---------------------------------------------------------------------------------------------------------------------
def qrblatt_modul():
    spec = importlib.util.spec_from_file_location("qrblatt", os.path.join(HIER, "qr-blatt.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def weg_von(t):
    """Rechenweg für die Seite: Zeilen der Musterlösung als Formeln, \\vermerk und & entfernt."""
    def ohne_vermerk(z):
        return re.sub(r"\\vermerk\{(?:[^{}]|\{[^{}]*\})*\}", "", z)
    if "musterloesung" in t:
        w = "  ".join("$%s$" % re.sub(r"\s*&\s*", " ", ohne_vermerk(z)).strip() for z in t["musterloesung"])
    else:
        w = t.get("musterloesung_text", "")
    if "tikzpicture" in w:            # Bilder gehen nicht auf die Seite, sie stehen im PDF
        return ""
    return re.sub(r"\\renewcommand\{\\arraystretch\}\{[^}]*\}", "", w)


def seite_eintraege(d, folge, aussen):
    """[nr, teil, Ergebnis, Weg, Urteil] je Teilaufgabe; Urteil an den Grundfällen (höchstens fünf, sonst die letzte)."""
    p, grund = [], []
    quellen = [(a, a.get("teile")) for a in folge]
    if isinstance(d.get("wiederholung"), dict):
        quellen.append(({"nr": "W"}, d["wiederholung"]["teile"]))
    for a, teile in quellen:
        for i, t in enumerate(teile or [a]):
            erg = t.get("ergebnis") or t.get("ohne_ergebnis") or ""
            weg = aussen(weg_von(t))
            norm = lambda v: re.sub(r"[\s$]", "", v)
            p.append([a["nr"], chr(97 + i) if teile else "", aussen(erg), "" if norm(weg) == norm(erg) else weg, 0])
            if a["nr"] != "W" and (t.get("grundfall") or a.get("grundfall")):
                grund.append(len(p) - 1)
    for i in (grund[:5] or [len(p) - 1 - sum(1 for x in p if x[0] == "W")]):
        p[i][4] = 1
    return p


def loesungsseite(d, folge, kennung, qr_ordner, pdfs, ersetzen, meldungen, aus):
    """Schreibt <qr_ordner>/<kennung>.json (und .pdf). Rückgabe Bericht."""
    qb = qrblatt_modul()
    oeffentlich = os.path.realpath(qr_ordner).startswith(os.path.realpath(BLATTBAU) + os.sep)
    p = seite_eintraege(d, folge, qb.aussen)
    # Rechenweg, den KaTeX nicht setzt (Bild, Tabelle), bleibt nur im PDF; ein Ergebnis muss setzbar sein
    n_f, fe, ohne_weg = 0, [], []
    for z in p:
        n, f_ = qb.pruef_formeln([z], "%s (Lösungsseite)" % d["block"])
        n_f += n
        if f_ and z[3] and not qb.pruef_formeln([z[:3] + ["", z[4]]], "")[1]:
            z[3] = ""
            ohne_weg.append("%s%s" % (z[0], z[1]))
        elif f_:
            fe += f_
    if ohne_weg:
        meldungen.append("Lösungsseite: Rechenweg nicht mit KaTeX setzbar, nur im PDF: Nr. %s" % ", ".join(ohne_weg))
    if fe:
        if oeffentlich:
            halt(["Ergebnis für die Rückmeldeseite lässt sich mit KaTeX nicht setzen (nichts geschrieben):"] + fe[:20])
        meldungen += ["KaTeX: " + x for x in fe[:20]]
    os.makedirs(qr_ordner, exist_ok=True)
    neu = {"titel": qrmarke.thema(d["kopf"]["titel"]), "p": p, "b": {}}
    ziel = os.path.join(qr_ordner, kennung + ".json")
    if oeffentlich and os.path.exists(ziel) and not ersetzen:
        alt = json.load(open(ziel, encoding="utf-8"))
        if {k: alt.get(k) for k in ("titel", "p", "b")} != neu:
            halt(["Kennung %s ist in %s schon mit anderem Inhalt vergeben (--ersetzen überschreibt)" % (kennung, qr_ordner)])
    eigen = d.get("wortlaut") == "eigen"
    sammel = os.path.join(qr_ordner, kennung + ".pdf")
    pdf_ok = False
    if eigen or not oeffentlich:
        r = subprocess.run(["qpdf", "--empty", "--pages"] + [x for x in pdfs if os.path.exists(x)] + ["--", sammel],
                           capture_output=True, text=True)
        k = subprocess.run(["qpdf", "--check", sammel], capture_output=True, text=True)
        if r.returncode or k.returncode or "WARNING" in k.stdout + k.stderr:
            halt(["Sammel-PDF: qpdf meldet einen Fehler oder eine Warnung"])
        pdf_ok = eigen
    if eigen:
        neu["pdf"] = kennung + ".pdf"
    else:
        meldungen.append("Lösungsseite: Sammel-PDF nicht verlinkt – Daten ohne „wortlaut“: „eigen“ (fremder Wortlaut nie "
                         "öffentlich)" + ("; ausgelagerte Nr. %s über den QR nicht erreichbar" % sorted(aus) if aus else ""))
    neu["bis"] = (datetime.date.today() + datetime.timedelta(days=FRIST_TAGE)).isoformat()
    json.dump(neu, open(ziel, "w", encoding="utf-8"), ensure_ascii=False)
    return {"json": ziel, "pdf": sammel if os.path.exists(sammel) else None, "pdf_verlinkt": pdf_ok,
            "oeffentlich": oeffentlich, "teilaufgaben": len(p), "formeln": n_f, "katex_fehler": len(fe or [])}


def kennung_von(d, arg):
    k = arg or d.get("kennung")
    if not k:
        k = d["block"].lower()
        for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
            k = k.replace(a, b)
        k = re.sub(r"[^a-z0-9]+", "-", k).strip("-")[:24].strip("-")
    if not re.fullmatch(r"[a-z0-9-]{2,24}", k):
        halt(["Kennung nur Kleinbuchstaben, Ziffern, Bindestrich (2–24 Zeichen): %r" % k])
    return k


def verweis_meldungen(folge, aus):
    m = []
    for a in folge:
        if a["nr"] in aus:
            continue
        for x in re.finditer(r"Nr\.~?(\d+)", json.dumps(a, ensure_ascii=False)):
            if int(x.group(1)) in aus:
                m.append("Nr. %s verweist auf die ausgelagerte Nr. %s" % (a["nr"], x.group(1)))
    return m


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("json")
    ap.add_argument("--aus")
    ap.add_argument("--name")
    ap.add_argument("--kennung", help="Kennung der Lösungsseite (sonst Feld kennung, sonst aus block)")
    ap.add_argument("--qr-ordner", help="wohin die Lösungsseite kommt (Vorgabe <aus>/r-t; öffentlich: r/t in diesem Repo)")
    ap.add_argument("--ersetzen", action="store_true", help="Kennung in blattbau r/t/ überschreiben")
    ap.add_argument("--durchsicht", action="store_true", help="Lage klein oben auf Seite 1 (nur zur Durchsicht, #494)")
    ap.add_argument("--ohne-qr", action="store_true", help="QR im Feld „Die Idee“ weglassen (Abgleich mit Muster C2)")
    ap.add_argument("--ohne-lqr", action="store_true", help="ohne Lösungs-QR und Lösungsseite")
    ap.add_argument("--schnitt-ab", type=int, default=SCHNITT_AB,
                    help="Seitenzahl aus der Bestellung: ab so vielen Seiten nach den Grundfällen schneiden (sonst nie)")
    ap.add_argument("--schnitt-zaehlt", choices=("arbeitsteil", "ganz"), default="arbeitsteil")
    ap.add_argument("--nur-tex", action="store_true")
    ap.add_argument("--behalte", action="store_true", help="Hilfsdateien (.log, .aux, .seiten) behalten")
    ap.add_argument("--snr", default="", help="Schülernummer (Lieferung): nur für den Lösungs-QR (&s=<Nr>); liest keine Liste")
    ap.add_argument("--initialen", default="", help="Initialen als Text, z. B. \"F. K.\": oben links auf Blatt und "
                    "Wiederholung (Register 21.11.12); nie auf Lösungsfassung und Sammel-PDF. Fehlt: Feld leer, Hinweis")
    a = ap.parse_args()
    try:
        d = json.load(open(a.json, encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        halt(["JSON nicht lesbar: %s" % e])
    folge = pruefe(d)
    ordner = os.path.abspath(a.aus or os.path.dirname(os.path.abspath(a.json)))
    os.makedirs(ordner, exist_ok=True)
    stamm = a.name or os.path.splitext(os.path.basename(a.json))[0]
    quelle = os.path.basename(a.json)
    kennung = kennung_von(d, a.kennung)
    opts = {"mit_qr": not a.ohne_qr, "durchsicht": a.durchsicht,
            "lqr": None if a.ohne_lqr else {"url": qrmarke.url_l(kennung, a.snr), "kennung": kennung}}
    aus = {x["nr"] for x in folge if x.get("hinter_qr")}
    meldungen = achsen_meldungen(d)
    for ort_, wort_ in fallregel.treffer_in_daten(d):
        meldungen.append("Fallregel statt Umstellen (Register 14.11.8, gemeinsam.md) in %s: „%s“ – nach der gesuchten "
                         "Größe umstellen, keine Rechenart je Fall" % (ort_, wort_))
    gf_ = [i for i, x in enumerate(folge) if hat_grundfall(x)]
    offen_ = [str(x["nr"]) for x in folge[gf_[-1] + 1:] if "hinter_qr" not in x] if gf_ else []
    if offen_ and a.schnitt_ab is None:
        meldungen.append("Schnitt nicht entschieden: Nr. %s nach dem letzten Grundfall (Nr. %s) ohne hinter_qr – true legt "
                         "sie hinter den Lösungs-QR, false lässt sie auf dem Blatt (bauanweisung.md „Seiten und Länge“, "
                         "Register 29.11.11)" % (", ".join(offen_), folge[gf_[-1]]["nr"]))
    for v in verweise(d)[1]:
        meldungen.append("Verweis im Vorlauf nicht gedruckt: Blatt „%s“ (%s) ist nicht als gebaut markiert (vorhanden: true)"
                         " – der Vorlauf bleibt allein (Register 29.11.12 Grenze)" % (v["block"], v["gebiet"]))
    if a.nur_tex:
        for mo, st in (("blatt", stamm), ("loesung", stamm + "-loesung")):
            open(os.path.join(ordner, st + ".tex"), "w", encoding="utf-8").write(baue(d, folge, mo, aus, "", opts, quelle))
        print("tex geschrieben:", ordner)
        return
    bericht, raumtab = [], []

    def aufraeumen(st):
        if not a.behalte:
            for e in (".aux", ".log", ".seiten", ".abh", ".out"):
                p = os.path.join(ordner, st + e)
                if os.path.exists(p):
                    os.remove(p)

    # Arbeitsraum an der Lösungsfassung bemessen, bevor etwas gesetzt wird (bauanweisung „Satz“ 27.11.2; L 11.12.)
    raum_bemessen(d, folge, ordner, stamm, aus, opts, quelle, bericht)
    aufraeumen(stamm + "-mass")
    for e in (".tex", ".pdf"):
        if os.path.exists(os.path.join(ordner, stamm + "-mass" + e)) and not a.behalte:
            os.remove(os.path.join(ordner, stamm + "-mass" + e))

    # Blatt; Schnitt nach den Grundfällen nur bei einer Seitenzahl aus der Bestellung (29.11.11, Auslöser 30.11.5)
    log, seiten, texte, laeufe = setze(d, folge, ordner, stamm, "blatt", aus, opts, quelle)
    n_ein = seiten.get("EINSTIEG", 0)
    zaehl = seitenzahl(log) if a.schnitt_zaehlt == "ganz" else seitenzahl(log) - n_ein
    if a.schnitt_ab is not None and zaehl >= a.schnitt_ab:
        gf = [i for i, x in enumerate(folge) if hat_grundfall(x)]
        if not gf:
            meldungen.append("Schnitt: %d Seiten, aber kein Grundfall markiert – nicht geschnitten" % zaehl)
        else:
            dazu = {x["nr"] for x in folge[gf[-1] + 1:]} - aus
            if dazu:
                aus |= dazu
                bericht.append("Schnitt: %d Seiten → Nr. %s hinter den Lösungs-QR" % (zaehl, ", ".join(map(str, sorted(aus)))))
                log, seiten, texte, laeufe = setze(d, folge, ordner, stamm, "blatt", aus, opts, quelle)
                n_ein = seiten.get("EINSTIEG", 0)
                zaehl = seitenzahl(log) if a.schnitt_zaehlt == "ganz" else seitenzahl(log) - n_ein
            if zaehl >= a.schnitt_ab:
                meldungen.append("Schnitt reicht nicht: noch %d Seiten nach dem letzten Grundfall (Nr. %s)"
                                 % (zaehl, folge[gf[-1]]["nr"]))
    if aus:
        meldungen += verweis_meldungen(folge, aus)
    n = seitenzahl(log)
    bericht.append("%s.pdf: %d Seiten (Einstieg %d, Arbeitsteil %d), %d Läufe; Teilaufgaben je Seite des Arbeitsteils: %s" % (
        stamm, n, n_ein, n - n_ein, laeufe, "; ".join(
            "S.%d %s" % (p, " ".join(k for k, v in seiten.items() if v == p and k not in ("EINSTIEG", "ENDE")))
            for p in sorted(set(v for k, v in seiten.items() if k not in ("EINSTIEG", "ENDE"))))))
    meldungen += ["%s: %s" % (stamm, x) for x in satzmeldungen(log)]
    pdf = os.path.join(ordner, stamm + ".pdf")
    if opts["lqr"]:
        for s_ in sorted({1, n_ein + 1}):
            st_ = frei_seite(pdf, s_, kennung)
            if st_:
                halt(["Seite %d: Text unter dem Lösungs-QR oder der Kennung: %s" % (s_, " ".join(st_[:12]))])
            ok = qrmarke.lesbar(pdf, opts["lqr"]["url"], s_)
            bericht.append("%s: Lösungs-QR Seite %d %s" % (stamm, s_, {True: "lesbar", False: "NICHT lesbar",
                                                                       None: "nicht geprüft (OpenCV fehlt)"}[ok]))
            if ok is False:
                meldungen.append("%s: Lösungs-QR auf Seite %d nicht lesbar" % (stamm, s_))
    if (d.get("idee") or {}).get("qr") and not a.ohne_qr:
        ok = qrmarke.lesbar_ganz(pdf, d["idee"]["qr"]["url"]) if not opts["lqr"] else None
        if opts["lqr"]:      # zwei Codes auf Seite 1: den der Web-App einzeln suchen
            ok = web_app_lesbar(pdf, d["idee"]["qr"]["url"])
        bericht.append("%s: QR Web-App %s" % (stamm, {True: "lesbar", False: "NICHT lesbar", None: "nicht geprüft"}[ok]))
        if ok is False:
            meldungen.append("%s: QR der Web-App nicht lesbar" % stamm)
    aufraeumen(stamm)

    # Lösungsfassung (mit Weiteren Aufgaben) und die Weiteren Aufgaben zum Bearbeiten
    st = stamm + "-loesung"
    log, seiten_l, _, laeufe = setze(d, folge, ordner, st, "loesung", aus, opts, quelle)
    bericht.append("%s.pdf: %d Seiten, %d Läufe" % (st, seitenzahl(log), laeufe))
    meldungen += ["%s: %s" % (st, x) for x in satzmeldungen(log)]
    tab, rm = raumpruefung(log, folge)
    raum_halt(rm, ordner, stamm, tab)
    raumtab += tab
    bsp = re.search(r"BBBSP\|([^\n]+)", log)
    if bsp:
        bericht.append("Beispiel: Skizze %s" % bsp.group(1).strip())
    nrab = re.search(r"BBNRAB\|([\d.]+pt)", log)
    if nrab:
        bericht.append("Nebenrechnung beginnt %s unter der ersten Beispielzeile (gemessen)" % nrab.group(1))
    if any(seiten_l.get(k) != v for k, v in seiten.items() if k not in ("EINSTIEG", "ENDE")):
        meldungen.append("Lösungsfassung: Seitenlage weicht vom Blatt ab")
    aufraeumen(st)
    pdfs = []
    if aus:
        st = stamm + "-weitere"
        log, _, _, laeufe = setze(d, folge, ordner, st, "weitere", aus, opts, quelle)
        bericht.append("%s.pdf: %d Seiten (Nr. %s)" % (st, seitenzahl(log), ", ".join(map(str, sorted(aus)))))
        meldungen += ["%s: %s" % (st, x) for x in satzmeldungen(log)]
        pdfs.append(os.path.join(ordner, st + ".pdf"))
        aufraeumen(st)
    else:
        p_ = os.path.join(ordner, stamm + "-weitere.pdf")
        if os.path.exists(p_):
            os.remove(p_)           # alter Stand, sonst läge ein falsches Blatt daneben
    pdfs.append(os.path.join(ordner, stamm + "-loesung.pdf"))

    # Wiederholung: halbe Seite (#542)
    if d.get("wiederholung"):
        for mo, st in (("wiederholung", stamm + "-wiederholung"), ("wiederholung-loesung", stamm + "-wiederholung-loesung")):
            log, _, _, _ = setze(d, folge, ordner, st, mo, aus, opts, quelle)
            h = re.findall(r"BBHOEHE\|([\d.]+)pt\|(\d+)", log)
            hoehe = pt(h[-1][0]) * 25.4 / 72.27 if h else 0
            nw = seitenzahl(log)
            bericht.append("%s.pdf: %d Seite(n), Höhe %.0f mm" % (st, nw, hoehe))
            if mo == "wiederholung" and (nw > 1 or hoehe > HALBE_SEITE_MM):
                meldungen.append("Wiederholung länger als eine halbe Seite (%.0f mm > %.0f mm, %d Seiten)"
                                 % (hoehe, HALBE_SEITE_MM, nw))
            meldungen += ["%s: %s" % (st, x) for x in satzmeldungen(log)]
            if mo == "wiederholung-loesung":
                tab, rm = raumpruefung(log, [{"nr": "W", "teile": d["wiederholung"]["teile"]}])
                raum_halt(rm, ordner, stamm, tab)
                raumtab += ["", "Wiederholung"] + tab
            aufraeumen(st)
        wt = d["wiederholung"]["teile"]
        grundf = {"%s%s" % (x["nr"], chr(97 + i)) if x.get("teile") else str(x["nr"])
                  for x in folge for i, t in enumerate(x.get("teile") or [x]) if t.get("grundfall") or x.get("grundfall")}
        bezug = set()
        for t in wt:
            g = t.get("grundfall")
            if isinstance(g, str):
                for m_ in re.finditer(r"(\d+)\s*(?:\\,|\s)?([a-z])?\)?", g):
                    bezug.add(m_.group(1) + (m_.group(2) or ""))
        if bezug:
            ohne = sorted(x for x in grundf if x not in bezug and not any(b.isdigit() and x.startswith(b) for b in bezug))
            if ohne:
                meldungen.append("Wiederholung: Grundfall ohne Wiederholungsaufgabe: %s" % ", ".join(ohne))
        elif len(wt) and grundf and len(wt) < len({re.match(r"\d+", x).group(0) for x in grundf}):
            meldungen.append("Wiederholung: %d Aufgaben für Grundfälle in %d Nummern" % (
                len(wt), len({re.match(r"\d+", x).group(0) for x in grundf})))

    # Lösungsseite
    if opts["lqr"]:
        qo = os.path.abspath(a.qr_ordner or os.path.join(ordner, "r-t"))
        ls = loesungsseite(d, folge, kennung, qo, pdfs, a.ersetzen, meldungen, aus)
        bericht.append("Lösungsseite %s (%s): %s%s; %d Teilaufgaben, %d Formeln, KaTeX-Fehler %d" % (
            opts["lqr"]["url"], "öffentlich" if ls["oeffentlich"] else "privat, nach r/t/ kopieren",
            ls["json"], (" + " + ls["pdf"] + (" (verlinkt)" if ls["pdf_verlinkt"] else " (nicht verlinkt)")) if ls["pdf"] else "",
            ls["teilaufgaben"], ls["formeln"], ls["katex_fehler"]))

    # Initialen (Lieferung, --initialen): erst nach der Lösungsseite, damit das Sammel-PDF ohne sie bleibt (qrmarke.py)
    ini = qrmarke.initialen(a.initialen)
    hinweise = [] if ini else ["Initialen fehlen (--initialen \"F. K.\"): Feld oben links bleibt leer"]
    if a.initialen and not ini:
        hinweise = ["Initialen %r nicht lesbar (Buchstaben, Punkt, Leerzeichen): Feld oben links bleibt leer" % a.initialen]
    if ini:
        for st in (stamm, stamm + "-wiederholung"):
            p_ = os.path.join(ordner, st + ".pdf")
            if ini and os.path.exists(p_):
                qrmarke.stempeln(p_, ini)
                bericht.append("%s.pdf: Initialen %s auf jeder Seite" % (st, ini))

    # Lesbarkeit des Blatts (lesbarkeit.py, Schwellen vorläufig): nur Hinweis, nie Halt, zählt nicht zu den Meldungen
    lesbar = hinweise + lesbarkeit_hinweis(os.path.join(ordner, stamm + ".pdf"), os.path.join(ordner, stamm + ".tex"))

    bericht.append("Grundfälle: %s; ausgelagert: %s" % (
        ", ".join(str(x["nr"]) for x in folge if hat_grundfall(x)) or "keine markiert",
        ", ".join(map(str, sorted(aus))) or "nichts"))
    open(os.path.join(ordner, stamm + "-raum.txt"), "w", encoding="utf-8").write(
        "Raumprüfung %s (Lösungsfassung; Zeile = 12 mm, Bedarf = Höhe der Musterlösung + 1,9 mm)\n\n" % stamm
        + "\n".join(raumtab) + "\n\n" + "\n".join(bericht) + "\n\nMeldungen: %d\n" % len(meldungen)
        + "".join("  – %s\n" % x for x in meldungen)
        + ("\nHinweis %s\n" % "\n".join(lesbar) if lesbar else ""))
    print("\n".join(raumtab))
    print("\n".join(bericht))
    print("Meldungen: %d" % len(meldungen))
    for x in meldungen:
        print("  – " + x)
    if lesbar:
        print("Hinweis " + "\n".join(lesbar))


def lesbarkeit_hinweis(pdf, tex):
    """Ruft lesbarkeit.py auf (Maße je Seite, Schwellen vorläufig) und gibt seine Zeilen zurück; Fehler nur als Zeile."""
    if not os.path.exists(pdf):
        return []
    cmd = [sys.executable, os.path.join(HIER, "lesbarkeit.py"), pdf] + (["--tex", tex] if os.path.exists(tex) else [])
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as e:
        return ["Lesbarkeit nicht geprüft: %s" % e]
    zeilen = r.stdout.strip().splitlines()
    if r.returncode not in (0, 1) or not zeilen:
        return ["Lesbarkeit nicht geprüft: %s" % (r.stderr.strip() or "keine Ausgabe")]
    return zeilen


def web_app_lesbar(pdf, url):
    """Code der Web-App (unter der Skizze) auf der ersten Seite, die ihn trägt; der Lösungs-QR oben rechts wird
    abgedeckt, damit OpenCV den richtigen liest."""
    try:
        import cv2
    except ImportError:
        return None
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        for dpi in (200, 300):
            ziel = os.path.join(tmp, "z%d" % dpi)
            subprocess.run(["pdftoppm", "-r", str(dpi), "-f", "1", "-l", "1", "-singlefile", "-png", pdf, ziel],
                           capture_output=True)
            img = cv2.imread(ziel + ".png")
            if img is None:
                continue
            f = dpi / 25.4
            x0, y0, x1, y1 = qrmarke.QR_FELD
            img[int(max(0, y0 - 2) * f):int((y1 + 2) * f), int((x0 - 2) * f):int((x1 + 2) * f)] = 255
            if cv2.QRCodeDetector().detectAndDecode(img)[0] == url:
                return True
    return False


if __name__ == "__main__":
    main()
