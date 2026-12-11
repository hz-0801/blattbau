# Blockblatt – Feldform (JSON), Stand 01.12.2026 W122 (Fassung b; W122: Schnitt entscheidet der Block, Kopf der Einstiegsseite, Meldung Fallregel)

Ein Blockblatt entsteht aus einer JSON-Datei je Block per Setzer, ohne Modell:
`python3 werkzeuge/blockblatt-satz.py <block.json>` → Blatt, Lösungsfassung, Lösungsseite (r-t/), Raumprüfung, bei Bedarf
Weitere Aufgaben und Wiederholung (Kopf des Werkzeugs; `--durchsicht` zeigt die Lage).
Vorbild und Abnahme: Muster C2 h-Methode (aufgabenbank-privat bau/musterblatt-2026-11-27/muster-c2.tex), Daten
aufgabenbank-privat bau/blockblatt-runde-2026-11-27/p1/h-methode.json. Die Felder hängen am Block; Folge, Überschriften,
Nummerierung der Etappen, Abstände, Rechenraum, Lösungs-QR, Seitenzählung und Schnitt setzt der Setzer.

Folge (Register 30.11.1): **Einstieg** = Kopf · Neu hier · Die Idee → Seitenumbruch → **Arbeitsteil** = kleiner Kopf
(Titel · „Arbeitsteil“, Lösungs-QR, Kennung) · `vorab` (Vorlauf) · `vorab_verweis` · Wörter · `erkunden` · Algorithmus
(Register 30.11.7) · Beispiel · `uebung` · Wozu. Kopf der Einstiegsseite (W122, befunde-M10 #557, auf Probe): Titel groß,
der Lösungs-QR allein rechts, darunter die Lage im Gebiet als kleine Tafel – Gebiet mit Teilgebieten, je Gruppe eine Zeile
mit ihren Blöcken; Blätter ohne Einstieg behalten die zwei kleinen Zeilen über dem Titel (23.11.1, 29.11.9). Seitenzahl „1/3“ zählt den Arbeitsteil, der Einstieg trägt „Einstieg“. Ohne `neu` und `idee`
kein Einstieg. Schnitt (29.11.11; Auslöser „4 Seiten“ ersetzt durch 30.11.5): ausgelagert wird nur, was der Block verlangt
(`hinter_qr`); nennt die Bestellung eine Seitenzahl (`--schnitt-ab`), wandert ab ihr jede Nummer hinter dem letzten Grundfall
auf die Lösungsseite („Weitere Aufgaben“). An ihrer Stelle steht „Mehr Aufgaben: Lösungs-QR“; die Nummern bleiben.
Damit „schmal“ einen Auslöser hat (W122): Jede Nummer nach dem letzten Grundfall trägt `hinter_qr` – `true` (hinter den
Lösungs-QR, wenn es sonst zu viel für die Stunde ist) oder `false` (bleibt, entschieden); fehlt die Angabe, meldet der Setzer es. TeX in den Feldern: Text mit `$…$`; Felder mit „Mathe“
ohne `$`. Fehlt ein Pflichtfeld, steht ein unbekanntes Feld da oder bricht eine Formregel, hält der Setzer an.

| Feld | Zweck | Pflicht |
|---|---|---|
| `block` | Kennung des Blocks (Dateiname) | ja |
| `art` | `verfahren` (Vorgabe) oder `begriff` | nein |
| `quelle` | woher die Daten stammen (Muster, Heft, Quellen der Idee) | nein |
| `kopf.gebiet` | Gebiet, Zeile 1 des Kopfs (Register 23.11.1); ohne Gebietsdatei weglassen – dann nur der Titel, keine Kopfzeilen 1–2 und keine weiteren `kopf`-Felder außer `titel` (bauanweisung.md; W120) | ja, wo eine Gebietsdatei steht |
| `kopf.teilgebiete[]`, `kopf.teilgebiet` | alle Teilgebiete; das jetzige wird fett, muss in der Liste stehen | mit `gebiet` |
| `kopf.kette[]`, `kopf.aktuell` | Blöcke des Teilgebiets, Zeile 2; der jetzige fett, muss in der Kette stehen | mit `gebiet`, ohne `gruppen` |
| `kopf.gruppen[{name, bloecke[]}]` | Zeile 2 als Variante C (Register 29.11.9): je Gruppe kleiner grauer Name, dann die Blöcke; ersetzt `kette`; `aktuell` muss in einer Gruppe stehen; Gruppen und Namen aus dem Gerüst | nein |
| `…bloecke[]{name, kurz}` | Block als Text oder Objekt: `name` wie im Gerüst (für `aktuell`), `kurz` steht in Zeile 2 (29.11.9 Grenze: Kurznamen als eigenes Feld) – kurz, eindeutig, ohne Doppelpunkt (Halt). Zeile 2 linksbündig, „·“ nie am Zeilenanfang; bricht sie trotzdem um, meldet der Setzer es | nein |
| `kopf.titel` | Überschrift groß (Inhalt, kein Name, keine Blattart) | ja |
| `neu[]` | „Neu hier“: je Zeile ein Satz, bisher → jetzt | nein |
| `idee.titel` | Überschrift des Felds; Vorgabe „Die Idee“, „Motivation“, wo der Einstieg nur motiviert (#559) | nein |
| `idee.frage` | Frage oder Lage vorweg, ohne Nummer (Motivation ist kein Schritt, #441) | nein |
| `idee.schritte[]` | „Die Idee“: kurze nummerierte Schritte, kein Fließtext | ja, wenn `idee` |
| `idee.skizze_tikz` | Skizze rechts neben den Schritten (ganze tikzpicture) – sie trägt die Idee | ja, wenn `idee` |
| `idee.quellen` | woher der Aufbau stammt (gemeinsam.md „Idee und Motivation aus Quellen“) | nein |
| `idee.qr{url, unter}` | QR zur Web-App unter der Skizze rechts, Buchstabe A; `unter` = kleines Wort daneben | nein |
| `woerter[]{wort, schreibweise, bedeutung, unter}` | „Wörter“: Begriff fett · Formel/Sprechweise · Bedeutung in Worten; `unter` klein unter dem Begriff | `wort`, `bedeutung` ja |
| `vorgehen{titel, etappen[{name, text, vermerk}], schluss}` | „Algorithmus: `titel`“ (Register 30.11.7): Vorgehen in groben Etappen (Ansatz, rechnen, deuten …; Register 26.11.1, #501/#515); Unterschritte nie als eigene Etappe, höchstens `vermerk` klein rechts; Schlusszeile. `merke` bleibt als alter Name lesbar (nicht beide) | bei `verfahren` ja (`etappen`) |
| `vorab_verweis{block, gebiet, text, vorhanden}` (auch Liste) | Zeile im Vorlauf (Register 29.11.12): „`text` Kannst du das nicht mehr sicher: Blatt „`block`“ (`gebiet`).“ Gedruckt nur mit `vorhanden: true` (das Ziel ist als Blatt gebaut); sonst Meldung, der Vorlauf bleibt mit zwei Teilaufgaben (29.11.12 Grenze). Als Liste: eine Zeile mit allen gebauten Zielen | nein |
| `beispiel{aufgabe, gegeben, gesucht, skizze_tikz}` | „Beispiel“: Auftrag, Gegeben/Gesucht untereinander; Skizze rechts neben dem ganzen Beispiel, wenn es daneben passt, sonst neben dem Auftrag. `gegeben`/`gesucht` dürfen fehlen: kein Geg./Ges., wenn die erste Zeile die Gleichung ist (allgemein.md 2.3a (12)); `gegeben` fehlt, wenn die Skizze die Werte trägt; bei Wahl des Werkzeugs steht `gesucht` (22.11.14) | bei `verfahren` ja (`aufgabe`, `antwort`) |
| `beispiel.zeilen[{etappe, zusatz, unter, tex}]` | Musterlösung je Zeile; `etappe` = Name aus dem Vorgehen (gleiche Reihenfolge, jede Etappe vorkommend); `zusatz` hinter dem Namen der ersten Zeile („$x_0 = 3$“); `unter` = Wort einer Folgezeile; `vermerk` = Unterschritt klein rechts der Rechnung (in Musterlösungen `\vermerk{…}`); `tex` Mathe – der Setzer richtet am ersten „=“ aus (beginnt die Zeile mit „=“, bleibt links leer); ein Auftragsstrich am Ende („`\qquad \mid -2`“) kommt mit `vermerk` in die Randspalte (eine Flucht); Text links vom „=“ (Wahl, Schluss) wird nicht ausgerichtet | ja |
| `beispiel.nebenrechnung{ab_zeile, zeilen[]}` | Block rechts, beginnt auf Höhe der Zeile `ab_zeile` (gemessen) | nein |
| `beispiel.antwort` | Antwortsatz ganz links | ja |
| `aufgaben[]{nr, ort, kopf}` | Nummern; `ort` = `vorab` (Vorlauf, Anfang des Arbeitsteils) · `erkunden` (vor dem Vorgehen) · `uebung` (Vorgabe, nach dem Beispiel); `nr` fortlaufend in dieser Folge | ja |
| `aufgaben[].teile[]{text, stern, musterloesung[], musterloesung_text, ergebnis, ohne_ergebnis, raum, grundfall, skizze_tikz}` | Teilaufgaben; Musterlösung als Zeilen (`links &= rechts`) oder ein Satz; `ergebnis` für den Fuß der Seite; `null` nur mit Grund in `ohne_ergebnis` (Skizze); `raum` weglassen: der Setzer bemisst ihn an der gesetzten Musterlösung (Zeilen + 1, höchstens 8; mehr → HALT, Nebenblatt oder teilen); ein festes `raum` prüft er und hält an, wenn es nicht passt oder mehr als 2 Zeilen frei bleiben (11.12.); `raum` ohne Musterlösung nur bei Zeichnungen (`ohne_ergebnis`), sonst HALT; `skizze_tikz` rechts neben dem Text; die Lösungsfassung zeigt ohne Musterlösung das Ergebnis (#505) | `text`, `ergebnis` ja |
| `…grundfall: true` (Teilaufgabe oder Aufgabe, auch ohne Teile) | Grundfall = was jeder für eine 4 können muss; Kern = alle Grundfälle des Blocks; wird nie ausgelagert (29.11.11) | nein |
| `aufgaben[].hinter_qr` (auch `wozu`) | `true`: Nummer immer auf die Lösungsseite („Weitere Aufgaben“); an einer Nummer mit Grundfall hält der Setzer an. `false`: bleibt auf dem Blatt, entschieden | nach dem letzten Grundfall ja, sonst Meldung |
| `aufgaben[].skizze_tikz` (auch `wozu`) bei Teilaufgaben | Skizze zur ganzen Nummer rechts neben dem Kopf | nein |
| `aufgaben[].teile_nebeneinander`, `raum` | kurze Teilaufgaben in einer Zeile mit einem gemeinsamen Raum (Nr. 1) | nein |
| Aufgabe ohne `teile` | `musterloesung[]`/`musterloesung_text`, `ergebnis`, `raum`, `grundfall`, `skizze_tikz` direkt an der Aufgabe | `ergebnis` ja |
| `wozu{nr, titel, text, teile[]}` | „Wozu das Ganze?“ als letzte Nummer, Titel fett, dann Text und Teilaufgaben – nur, wo es im Block etwas leistet | nein |
| `wiederholung{kopf, teile[{text, grundfall, musterloesung[], musterloesung_text, ergebnis, raum, skizze_tikz}]}` | je Grundfall eine leichte Aufgabe mit glatten Zahlen zum Reaktivieren in der nächsten Stunde, ≈ 5 min (#542); `grundfall` = true oder Verweis „Nr. 2 a)“ (dann meldet der Setzer Grundfälle ohne Wiederholung); eigenes Blatt `<stamm>-wiederholung.pdf`, höchstens eine halbe Seite (sonst Meldung), Ergebnisse kopfüber; Ergebnisse auch auf der Lösungsseite (Nr. W) | nein |
| `wiederholung.nebeneinander: true` | Teilaufgaben der Wiederholung in Spalten nebeneinander, je Spalte Text, Skizze (`skizze_tikz`) und eigener Rechenraum – für kurze Aufgaben mit Skizze | nein |
| `lage{situation, niveau, klasse}` | für wen das Blatt ist (#494); nur mit `--durchsicht` klein oben auf Seite 1, nie im Druck | nein |
| `kennung` | Kennung der Lösungsseite (`[a-z0-9-]`, ≤ 24); sonst aus `block` | nein |
| `wortlaut` | `eigen` (alle Texte selbst geschrieben oder verfremdet) oder `fremd`; nur bei `eigen` wird das Sammel-PDF (Aufgabentexte, Weitere Aufgaben) auf der Lösungsseite verlinkt – fremder Wortlaut nie öffentlich | nein (fehlt = nicht verlinkt) |

Lösungsseite (Register 12.11.6, Weg wie qr-blatt.py): Lösungs-QR mit Buchstabe L (Name offen, plan.md Offen) oben rechts auf
Seite 1 von Einstieg und Arbeitsteil führt zu `https://hz-0801.github.io/blattbau/r/#t=<kennung>`. Der Setzer schreibt
`<kennung>.json` (Ergebnis und Rechenweg je Teilaufgabe, Urteil an den Grundfällen) und `<kennung>.pdf` (Weitere Aufgaben +
Lösungsfassung) nach `<aus>/r-t/`; öffentlich wird sie erst in blattbau `r/t/` (kopieren oder `--qr-ordner ../blattbau/r/t`,
committen, pushen; nach 28 Tagen räumt qr-aufraeumen.py ab).

`raum: 0` (W120): kein Gitter – für Antworten im Text (Tabelle zum Ausfüllen, Kästchen rechts, Buchstaben); die Lösungsfassung setzt die Lösung als Zeile darunter. Nur für einen kurzen Eintrag (bauanweisung „Satz“, 30.11.3): hat die Lösung mehr als ein „=“ oder mehr als eine Zeile, ist sie eine Rechnung → HALT (11.12., Anlass R5F: Gleichung aus dem Graphen mit $m$, $n$ und Gleichung auf einer Linie „y = ___“). Braucht die Antwort einen Rechenschritt, gehört er als Tafelbild in `musterloesung` – nie weglassen, um raum 0 zu halten.

Kopf und Rand (bauanweisung.md „Kopf und Rand“): Kennung unten rechts auf jeder Seite; Ergebnisse kopfüber unten auf Blatt,
Weiteren Aufgaben, Lösungsfassung und Wiederholung (22.11.10); Weitere Aufgaben fortlaufend (Umbruch zwischen Teilaufgaben).

Meldungen ohne Halt (in `<stamm>-raum.txt`): Verweis im Vorlauf ohne gebautes Ziel, Kopf- oder Ergebniszeile bricht um, Koordinatensystem mit ungleich vielen
Kästchen je Einheit oder nicht quadratischen Kästchen (#497), Schnitt reicht nicht oder fehlt mangels Grundfall (nur mit `--schnitt-ab`), Verweis auf
eine ausgelagerte Nummer, Rechenweg nicht mit KaTeX setzbar (steht dann nur im PDF), Fallregel „X gesucht → Rechenart“ in
einem Text des Blocks (Register 14.11.8; `werkzeuge/fallregel.py`), Nummer nach dem letzten Grundfall ohne `hinter_qr`.

Grenze: Feldform auf Probe (Fassung b an vier Blöcken); Urteil L kann Felder ändern – die Daten bleiben, neu gesetzt wird
per Setzer. Alte Daten (Runde 27.11.) setzen weiter: `merke` und `kette` sind lesbar, ohne `grundfall` wird nicht geschnitten.
