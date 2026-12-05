# Setzer für Blockblätter – Kurzanleitung

`blockblatt-satz.py` setzt ein Block-JSON (Feldform: `../blockblatt-feldform.md`) ohne Modell zu Blatt, Lösungsfassung
und Lösungsseite. Läuft allein aus diesem Repo: `mathblatt.sty` und `r/t/` liegen eine Ebene über `werkzeuge/`.
Bausteine im selben Ordner: `qrmarke.py`, `fallregel.py`, `qr-blatt.py` (nur `aussen`, `pruef_formeln`), `lesbarkeit.py`.

## Aufruf (im Klon von blattbau)

    python3 werkzeuge/blockblatt-satz.py <block.json> --aus <ordner> --kennung <k> --qr-ordner <ordner> [--initialen "F. K."]

- `--aus` Ausgabeordner (sonst neben der JSON) – für Lieferungen außerhalb des Repos.
- `--kennung` Kennung der Lösungsseite, `[a-z0-9-]{2,24}` (sonst Feld `kennung`, sonst aus `block`).
- `--qr-ordner` wohin die Lösungsseite kommt; ohne Angabe `<aus>/r-t/` (privat).
- `--initialen "F. K."` klein oben links auf Blatt und Wiederholung; fehlen sie, bleibt das Feld leer (Hinweis, kein Halt).
  Nur Initialen, nie ein Name.
- `--snr <Nr>` nur die Nummer im Lösungs-QR (`&s=<Nr>`); liest keine Schülerliste.
- Weitere: `--ersetzen`, `--durchsicht`, `--ohne-lqr`, `--schnitt-ab <Seiten>`, `--nur-tex`, `--behalte` (siehe `--help`).

## Was herauskommt (in `--aus`)

`<stamm>.pdf` Blatt · `<stamm>-loesung.pdf` Lösungsfassung · `<stamm>-wiederholung(-loesung).pdf` bei Feld `wiederholung` ·
`<stamm>-weitere.pdf` nur bei Auslagerung · `<stamm>-raum.txt` Raumprüfung, Meldungen, Hinweise. Im `--qr-ordner`:
`<kennung>.json` (Lösungsseite) und `<kennung>.pdf` (Sammel-PDF, verlinkt nur bei `"wortlaut": "eigen"`).
HALT (Ausgang 2) bei gebrochener Formregel; Meldungen und Hinweise halten nicht an.

## Lösungsseite öffentlich machen

Die Seite `https://hz-0801.github.io/blattbau/r/#t=<kennung>` liest `r/t/<kennung>.json`. Öffentlich wird sie erst,
wenn die Dateien in `r/t/` liegen (`--qr-ordner r/t` oder von Hand kopieren), dann committen und pushen.
Fremder Wortlaut nie nach `r/t/`; Initialen kommen nie ins Sammel-PDF.

## Abnahme

    python3 werkzeuge/blockblatt-satz.py werkzeuge/beispiel/momentane-rate.json --kennung probe-setzer \
        --initialen "T. T." --aus /tmp/probe/aus --qr-ordner /tmp/probe/rt
    pdftoppm -r 50 -png /tmp/probe/aus/momentane-rate.pdf /tmp/probe/seite

Erwartet: kein HALT, Blatt 4 Seiten, Lösungsfassung 4 Seiten, QR auf Seite 1 und 2 lesbar.

## Nötig

pdflatex und xelatex (TeX Live mit tikz, qrcode), qpdf, poppler-utils (pdftotext, pdftoppm, pdfinfo), Python 3.
Python-Pakete wahlweise: opencv-python (QR lesen), numpy und Pillow (Lesbarkeit); fehlen sie, entfällt nur die Prüfung.
Wahlweise node: Formelprüfung mit `r/katex/katex.min.js`; ohne node nur Warnung.
