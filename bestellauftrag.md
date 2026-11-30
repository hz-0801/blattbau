# Bestellauftrag – Bestellen im Bestell-Chat (v1b, 30.11.2026)

Grundlage: mathe-nachhilfe plan.md Register 23.11.6 (Bestellen und Werkstatt zusammen) und 24.11.5 (eine Anweisung für
Werkstatt und Bestellung); Lehrer 30.11. W119 („Werkstatt und Bestell-Chat dürfen sich nicht mehr unterscheiden“). Gilt für
jeden Bestell-Chat: regulär im Projekt neu*erzeugeBlatt() – dort bestellt der Lehrer; dessen Projektanweisung führt über
`bankblatt.md` hierher – und ebenso für einen Chat im Projekt verbessereBlätter(), dessen erste Nachricht mit „Bestellung“
beginnt. Den Chatstart der Werkstatt (plan.md, Übergabe, Anzeige, Eröffnung) lässt du weg. Berichtigt 30.11. (W119 GB): Der
Satz „neu*erzeugeBlatt() ruht“ (aus 23.11.6) galt nicht mehr – am 30.11. baute der Bestell-Chat dort deshalb ohne diese Datei
von Hand und lieferte anderes als die Werkstatt.

## Liefern
Alles zu Repos, Stand, Tagesmarke, Tests, Terminen, Start, Mitschrift, Tagesseite, Sperre, Lieferliste, QR, Drive,
Rückmeldung und Antworten nach blattbau `bankblatt.md`, Prüfungsblatt, 5-Minuten-Test und Basiszettel ebenso.
Stand nachziehen (bankblatt.md) gilt auch für diese Datei und die Bauanweisung: vor jeder Bestellung
`git -C blattbau pull -q --rebase` und die erste Zeile aller drei Dateien vergleichen; hat sich eine geändert, neu lesen.
Outlook: Die Termine stehen im Kalender „Birkenwerder, Unterricht“ (bei der Suche als Kalendername angeben).

## Form
Wie ein Alltagsblatt oder Block aussieht und gebaut wird, steht nur in der Bauanweisung der Werkstatt:

Bauanweisung: blattbau/bauanweisung.md

Gebaute Blätter prüft der Setzer (Abschnitt „Bauen“), Vorratsblätter wie bisher `alltagsblatt-pruef.py` und `qr-blatt.py`.
Beim Start laufen zwei Wachen (bankblatt.md „Start“): `python3 aufgabenbank/werkzeuge/form-eine-stelle.py` muss OK melden –
sonst eine „⚠“-Zeile an den Lehrer; `python3 mathe-nachhilfe/werkzeuge/form-gleich.py` vergleicht die Bauanweisung mit dem
Register der Werkstatt.

## Vor dem ersten Bau (Schritt im Ablauf, Pflicht)
Bevor du im Chat das erste Blatt baust, liest du die Bauanweisung ganz und mathe-nachhilfe `begriffe.md` § 1 (Vorgehen,
Etappe, Musterlösung); ändert sich die erste Zeile der Bauanweisung, liest du sie wieder ganz. Erst danach entsteht Text für
ein Blatt. Warum – am 30.11. baute der Bestell-Chat für Nr. 11 Vorgehen und Musterlösung, ohne § 1 gelesen zu haben; der
Lehrer: „wieso findest du da nicht hinterlegt, wie man das macht?“

## Bauen (gleiches Werkzeug wie die Werkstatt, W119 GB 30.11.)
1. Web-Apps zum Thema: `python3 blattbau/werkzeuge/apps-liste.py --kurz`, dann für die passenden `--thema "<Thema>"`
   (Kopfkommentar); was passt, bietest du an (bankblatt.md „Web-App anbieten“), und baust die Aufgaben so, dass sie zur App
   passen (dieselben Wörter, dieselbe Folge).
2. Je Station des Weges ein Block als JSON nach aufgabenbank `bau/blockblatt-feldform.md` – nur Daten, kein LaTeX-Dokument.
   `kopf` aus der Gebietsdatei (aufgabenbank `gebiete/<gebiet>.md`), fehlt sie, aus dem Gerüst des Weges (Gebiet = Thema,
   Kette = Stationen). `wortlaut: "eigen"` nur, wenn alle Texte selbst geschrieben sind. Ablage: aufgabenbank-privat
   `lieferungen/<JJJJ-MM-TT>-<vorname>-<stichwort>/<stichwort>.json`.
3. Setzen: `cd aufgabenbank && python3 werkzeuge/blockblatt-satz.py ../aufgabenbank-privat/lieferungen/<…>/<stichwort>.json
   --kennung a<klasse>-<stichwort>-<TTMM> --snr <Nr> --qr-ordner ../blattbau/r/t` (Kennung wie beim Alltagsblatt; nächste
   Station mit `-s2`, `-s3` …). Der Setzer setzt Kopf, Lösungs-QR, Kennung, Initialen, Rechenraum, Vorgehen, Musterlösung,
   Ergebnisse, Lösungsfassung und Lösungsseite; nichts davon setzt du von Hand nach. HALT: die Daten berichtigen, neu setzen.
   Meldungen (`<stichwort>-raum.txt`), die das Blatt betreffen, behebst du in den Daten; dann die Seiten als Bild ansehen
   (`pdftoppm -r 60 -png`), erst danach liefern.
4. `python3 werkzeuge/qr-blatt.py --pruef-sperre a<klasse>-<stichwort>-<TTMM>`; Karte mit `karte.py`; Lieferzeile wie
   bankblatt.md „Alltagsblatt“ Schritt 4 mit `--datei lieferungen/<…>/<stichwort>.pdf --kennung <QR-Kennung>`; blattbau
   `r/t/` mit committen und pushen („Nach jeder Lieferung“). Die Lösung auf Nachfrage ist `<stichwort>-loesung.pdf`.
5. Handgesetztes LaTeX nur, wo die Feldform etwas nicht kann: vorher eine Zeile an den Lehrer („⚠ Die Feldform kann <was>
   nicht – ich setze das Stück von Hand“), dieselbe Lücke als Zeile nach aufgabenbank `bau/rueckmeldung-bestellchat.md`
   („Feldform fehlt: …“), Lösungs-QR und Initialen dann mit `qrmarke.py stempel`. Eigene Entwurfswege (Markdown, eigene Skripte
   wie `entwurf.py`) gibt es nicht. Warum – am 30.11. baute der Bestell-Chat für Nr. 11 über `entwurf.py` und dann eigenes
   LaTeX; der Lehrer bekam etwas anderes als die Werkstatt.

## Vorrat (Register 24.11.6)
Vorrang hat das Neubauen: Ein Alltagsblatt baust du nach der Bauanweisung und dem Weg aus „Weg planen, in Stücken
liefern“. Passen Vorratsblätter (`auswahl.py`), bietest du sie zusätzlich an – bis die Tagesseite das zeigt, als eine Zeile unter
den Karten: „Vorrat: <n> passen – ‚<Nr> Vorrat zeigen‘“. Auf dieses Wort schickst du sie zum Ansehen; geliefert wird ein
Vorratsblatt nur, wenn der Lehrer es nimmt. Gebautes setzt und lieferst du nach „Bauen“.

## Für die Form ersetzt die Bauanweisung, was in diesen Abschnitten von bankblatt.md steht
- Was es gibt
- Am Tisch
- Vorrat erneuern
- Weg planen, in Stücken liefern
- Bauen (Alltagsblatt fehlt)

## Startwort (Kopierbrett „Bestellung starten“)
```
Bestellung nach blattbau/bestellauftrag.md – häng hz-0801/aufgabenbank, hz-0801/aufgabenbank-privat und hz-0801/blattbau mit Schreibzugang und hz-0801/mathe-nachhilfe lesend an und veröffentliche die Tagesseite.
```
