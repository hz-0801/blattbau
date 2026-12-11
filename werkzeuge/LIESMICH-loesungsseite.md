# Lösungsseite hinter dem QR – `werkzeuge/loesungsseite.py`

Setzt die Seite in der Form 03.12.1 (Reiter Tipp · Ergebnis · Lösungsweg; Inhalt nach `bauanweisung.md` „Lösung und
Lösungsseite“) aus einer Tabelle, ohne Modell. Eine Datei, KaTeX-Schrift eingebettet. Braucht `python3` und `node`;
KaTeX liegt in `werkzeuge/katex/` (MIT), nichts zu installieren.

    python3 blattbau/werkzeuge/loesungsseite.py loesungen.tsv --skizzen skizzen --titel "<Titel des Blatts>" --aus seite.html

Endet mit `HALT loesungsseite: …` → Tabelle berichtigen, neu setzen. Muster: `werkzeuge/loesungsseite-beispiel/`
(Blatt H7A, 16 Teilaufgaben, 13 Skizzen) – einmal ansehen, bevor du schreibst.

## Tabelle `loesungen.tsv`
Tabulator, erste Zeile genau:
`kennung nr art text befehl_grob befehl_fein sicht pfeil markierung heftseite vorgabe` (mit Tabs). Jede Zeile hat alle 11 Felder, leer erlaubt.
- **kennung** `<K>-<Nr>[teil]`, K = Ort-Kennung des Blatts: `H7A-3`, `H7A-12a`. Eine Teilaufgabe = eine Kennung.
- **nr** zählt je Kennung ab 1 ohne Lücke.
- **text** TeX ohne `$` in Rechenzeilen (`zeile`, `zwischen`, `alternative`, `tipp-tiefe`); in Wortzeilen (`kopf`, `tipp-einstieg`,
  `ergebnis`, `gegeben`, `gesucht`, `antwort`, `titel`) Text mit `$…$` für Formeln. Dezimalkomma `0{,}4`.
- **sicht** `sichtbar` · `hinter` (bei `zwischen`, `tipp-tiefe`, `alternative`) · `tipp` (Skizze steht im Tipp).
- **vorgabe** nur in der `kopf`-Zeile, Pflicht: `bild` / `tabelle` / `diagramm` / `keine` – was das Blatt zur Teilaufgabe
  vorgibt. ≠ `keine` → der Weg braucht eine sichtbare Skizze, sonst HALT.
- **markierung** `ende` (Ergebniszeile, doppelt unterstrichen) · `text` (Textzeile im Weg) · `name` (erste `alternative`-Zeile =
  Name der Alternative, Pflicht). In TeX: `\neu{…}` blau = was der Befehl hinzufügt.
- **pfeil** `von w1` / `befehl w1` / `nach w1` (Wert wandert von Zeile zu Zeile; selten).
- **heftseite** leer lassen.

## Arten (Feld art)
| art | wohin | Pflicht |
|---|---|---|
| `titel` | Überschrift über einer Aufgabe mit Teilen (Kennung ohne Teil, `H7A-12`) | nein |
| `kopf` | Satz über den Reitern: Thema der Teilaufgabe in eigenen Worten | genau 1 |
| `tipp-einstieg` | Reiter Tipp, sichtbar; mehrere Zeilen oder `- a<br>- b` = Stichpunkte, Begriff vorn | ≥ 1 |
| `tipp-tiefe` | Reiter Tipp hinter ⋯ (Formel oder Satz), TeX | nein |
| `skizze` | Dateiname `a3.svg` aus `--skizzen`; sicht `sichtbar` = Weg (erste Zeile des Wegs), `tipp` = Tipp; befehl_grob = Etikett („Tabelle“), sonst „Skizze“ | bei vorgabe ≠ keine |
| `ergebnis` | Reiter Ergebnis, eine Zeile je Frageteil (auch `.svg`) | ≥ 1 |
| `gegeben` / `gesucht` | Weg, nur wo Angaben zu sammeln sind | nein |
| `zeile` | Rechenzeile im Weg; befehl_grob = Befehl am Strich (`: 0{,}4`, `einsetzen`) | ≥ 1 Weg-Zeile |
| `zwischen` | Zwischenzeile hinter dem Befehl der `zeile` davor (antippbar); befehl_fein = genauer Befehl | nein |
| `alternative` | anderer Weg ab der Zeile davor bis zur nächsten `ende`-Zeile; erste Zeile `name` | nein |
| `antwort` | Antwortsatz im Weg | bei Sachaufgaben |

Pünktchen in einer Zeile: `x = \cdots \approx 4{,}8` mit folgenden `zwischen`-Zeilen (aufgeklappt beginnt die Kette mit `{}`).
HALT auch bei: mehr als zwei Relationen (=, ≈, <) in einer sichtbaren Zeile, Kennung falsch, `$` ungepaart, KaTeX-Fehler.

## Skizzen
SVG je Datei, ein Element `<svg viewBox="0 0 B H" width="B" height="H" class="skizze" font-family="KaTeX_Main,Times New Roman,serif">`,
selbst gezeichnet (Python schreibt sie), maßtreu aus den Werten der Aufgabe. Gegebenes blau `#1f5fbf`, Gesuchtes rot `#c03`, Rest
schwarz; rechter Winkel als Viertelkreis mit Punkt; Winkelname im Bogen oder direkt daneben, keine Beschriftung auf einer Linie.
Jede Skizze einmal gerendert ansehen.

## Abgabe an Ort
Inhalt von `seite.html` als Text im Feld `"loesungsseite"` der Abgabe (Prompt des Auslösers). Ort prüft `<!DOCTYPE html>` und
`class="aufgabe"`. Hat das Blatt schon eine Seite, weist Ort eine Abgabe ohne Seite ab.

Erzeugt aus der Maschine der P10-Hefte; Gleichheit Byte für Byte an 15 Heften geprüft (aufgabenbank-privat
`werkzeuge/loesungsseite-bundle/pruefe.py`). `loesungsseite.py` nicht von Hand ändern.
