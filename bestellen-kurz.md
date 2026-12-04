# Bestellen kurz – ein Blatt aus Bestellwörtern von Ort (v0, 04.12.2026, W142 B)

Kurzer Bestellprompt statt Projektanweisung: Bestellwörter rein, Blatt mit Lösung als PDF raus. Form nur nach
`blattbau/bauanweisung.md`; Werkzeuge wie im Bestell-Chat (`bestellauftrag.md` „Bauen“). Hier stehen nur Ablauf und Verweise.
Schüler nur als Nummer, Namen nur in aufgabenbank-privat. Deutsch, kurz, ohne Rückfrage.

## Eingabe (Bestellwörter, wie Ort sie beim Antippen kopiert)
`<Wort> · <Baustein> · … · <frei>` – Wort aus dem Angebot (`aufgabenbank-privat/werkzeuge/angebot.py`: „<Vorname> <Thema>
<Lage>“; statt Vorname auch „Nr. <n>“), Bausteine aus dem Fenster ⓘ (`schmal`, `nur Rechnen (keine Sachaufgaben)`, `mit Wiederholung`,
`kleinere Schritte`, `schwerer`, dazu die Lagen), am Ende freier Text. Zusätzlich je eine Zeile:
- `Stufe: sparsam | gründlich` (fehlt sie: gründlich). **sparsam** – erst `aufgabenbank/werkzeuge/auswahl.py "<Wort>" --json`;
  passt ein Vorratsblatt, liefere es mit `qr-blatt.py` (bankblatt.md „Alltagsblatt“ 3); sonst bau mit dem kleineren Modell
  (Sonnet), ein Block, keine Web-App, kein Kritiker. **gründlich** – wie heute: Opus, Weg planen, erste Station bauen.
- `Tag: JJJJ-MM-TT` (fehlt sie: heute, Europe/Berlin) · `Probe` (siehe Ablage).
- `siehe Foto`: Fotos des Tages beim Schüler lesen. Zugang: liefert der Auslöser Adressen (Block routine-fire-payload:
  `foto`-Adressen, signiert, 2 h), hol sie mit GET; sonst die Notiz des Foto-Laufs beim Schüler (Ort, W142 A). Ohne beides:
  ohne Foto bauen, oben im Bericht „⚠ Foto nicht lesbar“. Aufgaben vom Foto sind Vorlage, kein Wortlaut aufs Blatt.

## Repos (nur diese, nebeneinander, `--depth 1`; liegen sie im Arbeitsordner schon, nimm sie und `git pull -q --rebase`)
- `hz-0801/aufgabenbank` – Werkzeuge, Feldform, Gebiete, Tischwissen.
- `hz-0801/blattbau` – Bauanweisung, `mathblatt.sty`, Lösungsseiten `r/t/`.
- `hz-0801/aufgabenbank-privat` sparse (`--filter=blob:none --sparse`; `sparse-checkout set werkzeuge lieferungen
  bau/tagesseite`) – Schülerliste, Profile, Lieferliste, Ablage.
- `hz-0801/mathe-nachhilfe` lesend, sparse (`begriffe.md plan.md werkzeuge`) – nur § 1 der Begriffe und die Wache.
Danach `pip install -q --break-system-packages sympy pymupdf`.

## Ablauf
1. Wachen: `python3 aufgabenbank/werkzeuge/form-eine-stelle.py`, `python3 mathe-nachhilfe/werkzeuge/form-gleich.py`; meldet
   eins Fehlendes, eine „⚠“-Zeile in den Bericht, weiter.
2. Lesen, ganz: `blattbau/bauanweisung.md`, `mathe-nachhilfe/begriffe.md` § 1, `aufgabenbank/bau/blockblatt-feldform.md`; gibt es
   `aufgabenbank/gebiete/<gebiet>.md`, auch die. Zum Schüler (Nummer → Name in `aufgabenbank-privat/schueler.md`):
   `profile.md` und `python3 werkzeuge/geliefert.py --zeige <Name>` – was er zuletzt zum Thema bekam.
3. Weg planen (Stationen, Lage Erstkontakt/Fortsetzung/Wiedereinstieg), dann nur die erste Station als ein Block-JSON nach
   der Feldform. Bausteine wirken so: `schmal` = wenige Nummern; `kleinere Schritte` = mehr, kleinere Teilaufgaben;
   `schwerer` = Ende ohne Grundfall-Hilfe; `mit Wiederholung` = Feld `wiederholung`; `nur Rechnen` = keine Sachaufgabe.
4. Setzen: `cd aufgabenbank && python3 werkzeuge/blockblatt-satz.py <json> --kennung a<klasse>-<stichwort>-<TTMM> --snr <Nr>
   --qr-ordner ../blattbau/r/t`. HALT oder Meldung in `<stichwort>-raum.txt`, die das Blatt betrifft: Daten berichtigen, neu
   setzen. Nichts am TeX von Hand.
5. Abnahme durch Skript, alle mit Ausgang 0: der Setzer ohne HALT; `python3 werkzeuge/qr-blatt.py --pruef-sperre <kennung>`;
   `python3 werkzeuge/fallregel.py <json>`. Dann je Seite `pdftoppm -r 60 -png` ansehen: Liest ein Schüler das
   auf einen Blick? Kein Text außer Aufgaben, Rechenraum kariert, Skizze wo nötig (bauanweisung.md „Aufbau“, „Satz“).
6. Ablage dort, wo Ort Blätter zeigt: `aufgabenbank-privat/lieferungen/<Tag>-<vorname>-<stichwort>/` (JSON, PDF,
   `-loesung.pdf`), Lieferzeile `python3 werkzeuge/geliefert.py --name <Name> --projekt ort --bestellung "<Bestellwörter>, QR
   <kennung>" --datei lieferungen/<…>/<stichwort>.pdf --kennung <kennung>`. Ort zeigt sie unter „Heute erstellt“ nach dem
   nächsten Neubau (`ort-tag.py --ziel adresse`, `ort-server/hochladen.sh`; ein Auslöser dafür fehlt noch). Commit und
   Push in aufgabenbank-privat und blattbau (`r/t/`), vor dem Push `git pull --rebase`; Nachricht mit Nummer, nie Name.
   **Probe:** keine Lieferzeile, kein Push; alles nach dem Ordner, den die Bestellung nennt.

## Bericht (letzte Antwort, höchstens 6 Zeilen)
PDF-Pfad und Lösung · Kennung und Lösungsseite (`https://hz-0801.github.io/blattbau/r/#t=<kennung>`) · Lage und Weg (eine
Zeile: Station 1 von n) · Skriptergebnis · „⚠“-Zeilen · Dauer.
