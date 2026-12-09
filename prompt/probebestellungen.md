# Probebestellungen für den Bestellprompt (Stand 05.12.2026)

Feste Bestellungen, an denen jede Fassung von `bestellprompt.md` geprüft wird. Jede steht für eine Situation am Tisch.
Schüler nur als Nummer. So geprüft: ein frischer Lauf, der nur den Prompt und eine Bestellung bekommt; gemessen werden
Dauer, Token und das Urteil von Holger am PDF. Zwei Fassungen werden an derselben Bestellung verglichen, nie an
verschiedenen.

| Nr. | Situation | Bestellung, so wie sie ankommt |
|---|---|---|
| P1 | neuer Schritt, schmal | `Nr. 20 · Klasse 9 Gesamtschule · Kathetensatz neu · schmal · Ende leicht` |
| P2 | nur ein Thema, kein Schüler | `Scheitelpunktform: Scheitel ablesen und Gleichung aufstellen · Klasse 9 · Erstkontakt` |
| P3 | Vergessenes mitten im Thema | `Nr. 7 · Klasse 10 · braucht für die quadratische Ergänzung wieder die binomischen Formeln · Wiedereinstieg` |
| P4 | vor dem Test, Liste der Schule | `Nr. 12 · Klasse 8 Oberschule · Test am Donnerstag: lineare Funktionen – Steigung ablesen, Gerade zeichnen, Punktprobe · er verwechselt m und n` |
| P5 | nicht die erste Stunde, mit Vorlauf | `Nr. 5 · Klasse 11 · Ableitungsregeln: Potenzregel sitzt, heute Summen- und Faktorregel · Fortsetzung · mit Wiederholung` |
| P7 | Wunsch eng, Ort-Zeilen breit (Fehlblatt 08.12.) | Ort-Form, Sek II, Test: Wunsch `Punkt–Punkt, Punkt–Gerade, Punkt–Ebene, passend zum Testzettel`; Geschichte „dran: Lagebeziehungen von Ebenen“; Foto Testzettel „Lagebeziehungen“ mit nur P–P, P–G, P–E. Bestanden nur, wenn das Blatt bei P–P, P–G, P–E bleibt |

P6 (Nachbessern) ist herausgenommen (05.12., Holger): Nachbessern gehört nicht zum Zweck des Bestellprompts und
bekommt einen eigenen Text.

## Prüffragen am PDF (aus „Was gute Blätter gut macht“)
1. Sieht Holger auf einen Blick, für wen und wofür das Blatt ist?
2. Gelingt die erste Aufgabe? Ist die Seite ruhig, wenig Text?
3. Ein Schritt, der für sich steht – endet das Blatt dort, wo etwas gekonnt wird?
4. Ändert jede Teilaufgabe genau eine Sache? Steht nichts nur da, weil eine Liste es verlangt?
5. Trägt es mit gelegentlicher Hilfe – weder Unterrichtsentwurf noch Selbstlernheft?
6. Stimmt jede Zahl, jede Lösung, jede Skizze?

## Ergebnisse
Je Lauf eine Zeile: Datum · Fassung · Probe · Modell · Dauer · Token · Seiten · Urteil Holger · was folgt.

- 05.12. · Fassung 0 · P1 · Opus hoch, Unteragent im Werkstatt-Chat · 7 min · 167.044 · 5 (Einstieg und 4 Seiten Arbeitsteil; Nr. 4 hinter dem QR) · Urteil Holger: Kommentar zum Nachbessern, keine Regel – Idee gelungen, Nr. 1 und 2 gut; Algorithmus ohne Gegeben/Gesucht und Skizze, Beispiel sollte mit „warum nicht a² = c·q“ beginnen; in der Geometrie Skizzen nicht sparen; Stufung erst glatte, dann krumme Ergebnisse; kein Rundungsauftrag; Kopf ohne Lage im Gebiet · Daten und PDFs in `prompt/laeufe/2026-12-05-p1-fassung0/`; die Lösungsseite ist nicht online (der Push des Unteragenten wurde abgelehnt); Befunde unten.
- 05.12. · Fassung 0 · P2 · Opus 5.5 · Mittel, Thread im Projekt bestelleBlatt() · Bestellung 04:16, Lösungsseite auf main 04:21 · Token: im Projekt unter Nutzung · Seiten: im Thread · Urteil Holger: verworfen, nur Negativmuster (kein starres Schema Wörter/Algorithmus/Beispiel; Begriffe uneinheitlich; Seite 1 fast leer; Idee zu abstrakt, Verschiebung nicht gezeigt; Aufgaben: Steigerung unklar, 5 gleichartige zu viel, alle geben a vor, Sachaufgabe plump; Skizzen: Scheitel nicht ablesbar; Verdacht nicht live gebaut) · Kennung `a9-scheitelform-0512`; der Thread pushte direkt nach main.
- 05.12. · Entwurf h · P1 · Blatt A · Sonnet 5.5 (Blindvergleich gegen Opus, gleicher Aufwand, frischer Unteragent) · 4:56 min · 127.286 · 4 (Einstieg und 3 Seiten Arbeitsteil) + Wiederholung 1 · Urteil Holger (blind): Aufgabenteil eindeutig besser als B – Aufgaben natürlicher formuliert („Schreibe den Kathetensatz für die Kathete a auf“), je Aufgabe Skizze, Fokus aufs Wesentliche, die Kürze gefällt; Einstieg/Idee/Beispiel bei beiden schwach (Form zwingt dazu), Beispiel zu ausführlich, Ergebnis nicht linksbündig, Wörter ohne Skizze · was folgt: Sonnet vorläufig vorn, Lauf nicht sauber unabhängig (altes P1-Blatt lag im Klon unter prompt/laeufe und r/t), Wiederholung mit sauberem Klon · Daten und PDFs in `prompt/laeufe/2026-12-05-p1-h-a/`; Kennung `a9-kathetensatz-a-0512`; Gebietsrepo nicht lesbar (403), Lösungsseite von hier veröffentlicht.
- 05.12. · Entwurf h · P1 · Blatt B · Opus 5.5 (wie A) · 4:29 min · 117.409 · 5 (Einstieg und 4 Seiten Arbeitsteil) + Weitere 1 · Urteil Holger (blind): Seite 1 (Skizze) und Beispiel besser als A; Aufgabenteil schwächer – Aufgaben nur Datenzeilen („c = 8 cm, p = 2 cm. Berechne a.“), Kommentare wie „Gleiche Bezeichnungen wie in Nr. 2“, Runden-Auftrag; wirkt wie das alte Blatt: übernimmt mindestens 4 Aufgaben/Werte aus Fassung 0 (c = 12/q = 3, a = 6/c = 12, x² = 49, 6/8 cm) · Daten und PDFs in `prompt/laeufe/2026-12-05-p1-h-b/`; Kennung `a9-kathetensatz-b-0512`; sonst wie A.

### Modellvergleich 06.12. (Entwurf h, Sonnet 5.5 gegen Opus 5.5, gleicher Aufwand, je frischer Unteragent, eigener Klon ohne alte Blätter, ohne git)
Bestellungen M1 `Klasse 12 · Vektorrechnung: Ebenengleichungen – Parameter-, Normalen- und Koordinatenform, wie man sie ineinander umrechnet und wann welche Form Vorteile hat` · M2 `Klasse 12 · Integralrechnung: Fläche zwischen zwei Graphen` · M3 `Klasse 11 · lineare Gleichungssysteme mit drei Unbekannten, Gauß-Verfahren`. Blind als m<n>-a/b im Projektordner blindvergleich/. „Nachfrage?“ = Prüffrage „Würde ein Schüler nachfragen, wie die Aufgabe gemeint ist?“ (Notiz Claude, kein Urteil).

- 06.12. · Entwurf h · M1 · Blatt A · Opus 5.5 · 6:56 min · 140.142 · 8 (1 + 7) + Wiederholung 1 · Urteil Holger: – · Nachfrage? 3c („für d den Spannvektor eingesetzt“) eher ja; Nr. 6 Schnitt Gerade–Ebene geht über die Bestellung hinaus · `prompt/laeufe/2026-12-06-m1-a/`, Kennung `a12-ebenen-0612`
- 06.12. · Entwurf h · M1 · Blatt B · Sonnet 5.5 · 3:56 min · 114.655 · 8 (1 + 7) + Wiederholung 1 · Urteil Holger: – · Nachfrage? 1b Vektoren in Punktschreibweise (2|1|−1), dazu x, y, z statt x₁, x₂, x₃ – eher ja · `prompt/laeufe/2026-12-06-m1-b/`, Kennung `a12-ebenenformen-0612`
- 06.12. · Entwurf h · M2 · Blatt A · Sonnet 5.5 · 3:52 min · 123.401 · 7 (1 + 6) + Weitere (Nr. 5 hinter QR) · Urteil Holger: – · Nachfrage? kaum; ⚠ erfand Initialen „F. K.“ und Nr. 1 für den QR · `prompt/laeufe/2026-12-06-m2-a/`, Kennung `a12-flaeche-0612`
- 06.12. · Entwurf h · M2 · Blatt B · Opus 5.5 · 4:57 min · 127.638 · 8 (1 + 7) + Wiederholung 1 · Urteil Holger: – · Nachfrage? kaum (3a–c Datenzeilen unter Kopf „Berechne …“) · ⚠ nicht ganz unabhängig: las im Container liegende Gebietsgliederung aus aufgabenbank-privat (bau/ort-w143/gebiete/gliederung-funktionen.txt), keine alten Blätter · `prompt/laeufe/2026-12-06-m2-b/`, Kennung `a12-flaeche-graphen-0612`
- 06.12. · Entwurf h · M3 · Blatt A · Opus 5.5 · 6:28 min · 136.789 · 8 (1 + 7) + Wiederholung 1 · Urteil Holger: – · Nachfrage? kaum (3c sagt selbst „ein Vielfaches von I allein reicht nicht“) · `prompt/laeufe/2026-12-06-m3-a/`, Kennung `a11-gauss-0612`
- 06.12. · Entwurf h · M3 · Blatt B · Sonnet 5.5 · 7:17 min · 148.598 · 8 (1 + 7) + Wiederholung 1 · Urteil Holger: – · Nachfrage? kaum (Ankreuzen der Rechnung in Nr. 3) · `prompt/laeufe/2026-12-06-m3-b/`, Kennung `a11-lgs3-gauss-0612`
- 06.12. · Entwurf h · P1 sauber · Blatt A · Opus 5.5 · 4:47 min · 120.028 · 6 (1 + 5) + Wiederholung 1 · Urteil Holger: – · Nachfrage? kaum (4b Fehler finden: falscher Abschnitt) · `prompt/laeufe/2026-12-06-p1-a/`, Kennung `a9-kathetensatz-0612`
- 06.12. · Entwurf h · P1 sauber · Blatt B · Sonnet 5.5 · 2:41 min · 106.506 · 4 (1 + 3), keine Wiederholung · Urteil Holger: – · Nachfrage? kaum · ⚠ las im Klon die Urteilszeilen zu P1 in probebestellungen.md (keine Blätter); gleiche Kennung wie A, darum hier neu gesetzt als `a9-kathetensatz-x-0612` · `prompt/laeufe/2026-12-06-p1-b/`
- 06.12. · Entwurf h · P2 · Blatt A · Sonnet 5.5 · 3:00 min · 109.128 · 5 (1 + 4), keine Wiederholung · Urteil Holger: – · Nachfrage? nicht gesichtet · ⚠ Skizze 4a schneidet Parabel ab; Wozu-Aufgabe weggelassen · `prompt/laeufe/2026-12-06-p2-a/`, Kennung `a9-scheitel-0612`
- 06.12. · Entwurf h · P2 · Blatt B · Opus 5.5 · 5:49 min · 133.246 · 8 (1 + 7) + Wiederholung 1, Lösung 9 · Urteil Holger: – · Nachfrage? nicht gesichtet · `prompt/laeufe/2026-12-06-p2-b/`, Kennung `a9-scheitelform-0612`
- 06.12. · Entwurf h · P3 · Blatt A · Sonnet 5.5 · 1:55 min · 91.105 · 4, nur Arbeitsteil (kein Einstieg, kein Beispiel) · Urteil Holger: – · Nachfrage? nicht gesichtet · `prompt/laeufe/2026-12-06-p3-a/`, Kennung `a10-binom-0612`
- 06.12. · Entwurf h · P3 · Blatt B · Opus 5.5 · 3:14 min · 113.655 · 6 (1 + 5) + Wiederholung 1 · Urteil Holger: – · Nachfrage? nicht gesichtet · ⚠ gleiche Kennung wie A, hier neu gesetzt als `a10-binom-x-0612` · `prompt/laeufe/2026-12-06-p3-b/`, Kennung `a10-binom-x-0612`
- 06.12. · Entwurf h · P4 · Blatt A · Opus 5.5 · 6:12 min · 138.780 · 5, nur Arbeitsteil + Wiederholung ½ · Urteil Holger: – · Nachfrage? nicht gesichtet · `prompt/laeufe/2026-12-06-p4-a/`, Kennung `a8-linfkt-0612`
- 06.12. · Entwurf h · P4 · Blatt B · Sonnet 5.5 · 3:16 min · 122.642 · 6, nur Arbeitsteil, keine Wiederholung · Urteil Holger: – · Nachfrage? nicht gesichtet · `prompt/laeufe/2026-12-06-p4-b/`, Kennung `a8-geraden-0612`
- 06.12. · Entwurf h · P5 · Blatt A · Opus 5.5 · 6:23 min · 129.203 · 6 (1 + 5) + Wiederholung 1 · Urteil Holger: – · Nachfrage? nicht gesichtet · ⚠ sah die beiseitegelegte aufgabenbank-Kopie, nutzte sie nicht · `prompt/laeufe/2026-12-06-p5-a/`, Kennung `a11-faktorsumme-0612`
- 06.12. · Entwurf h · P5 · Blatt B · Sonnet 5.5 · 3:55 min · 110.908 · 5 (1 + 4) + Wiederholung 1 · Urteil Holger: – · Nachfrage? nicht gesichtet · `prompt/laeufe/2026-12-06-p5-b/`, Kennung `a11-ableitregeln-0612`
- Endspurt P2–P5 (00:22–00:37 MEZ): Klone ohne prompt/ (keine Urteile, keine alten Läufe). Muster: Sonnet baut kürzer (P1–P5: 4/5/4/6/5 Seiten gegen Opus 6/8/6/5/6) und lässt öfter Einstieg oder Wiederholung weg; beide vergeben bei gleicher Bestellung dieselbe Kennung.
- Gemeinsam: Gebietsrepo nicht lesbar (403) bei allen sechs; alle 8 Seiten (außer M2-A 7) – länger als „eine Sitzung“; alle Ergebnisse laut Läufen mit sympy nachgerechnet; Lösungsseiten von hier veröffentlicht. Kosten der Runde: Woche 36 % → siehe Bericht.
- 09.12. · Entwurf j · P7 · Opus 5.5 (Unteragent) · 2:35 min · 99.951 · kein PDF (pdflatex fehlte), Setzer-Daten bestanden · 8 Nummern, nur P–P, P–G, P–E (Lage + Abstand), kein Einstieg, Einordnung im Kopf, Nr. 8 hinter QR · Umfang bestanden (Prüfung Claude) · Foto nicht einsehbar (keine bild:-Adresse) · Urteil Holger: –

## Befunde aus P1 (Bericht des Laufs und Blick der Werkstatt, 05.12.) – noch ohne Urteil von Holger
1. Gebietskopf: Die Feldform verlangt `kopf.gebiet`, wo eine Gebietsdatei steht. Die Gebietsdateien liegen nicht in blattbau, der Prompt erlaubt nur blattbau. Der Kopf blieb ohne Lage im Gebiet; den Weg hat der Lauf selbst entworfen.
2. `schmal` gegen `hinter_qr`: „Nur Grundfälle aufs Blatt“ geht nur je Nummer. Eine Teilaufgabe ohne Grundfall in einer Nummer mit Grundfall bleibt stehen. Ob die leichte Schlussaufgabe bei `schmal` bleibt, steht nirgends. Am Blatt: Nummern 1, 2, 3, 5 – die 4 liegt hinter dem QR.
3. Initialen und Nummer: Der Prompt sagt „Initialen aus der Bestellung“, P1 nennt nur eine Nummer. `--snr` steht nicht im Prompt.
4. Felder fehlen: Die benannte, abgesetzte Formel (Bauanweisung) und der „Tipp“ der Lösungsseite (Form 03.12.1) haben kein Feld in der Feldform.
5. Aufgehalten haben: sympy fehlte, die Installation wurde abgelehnt · die Lesbarkeitsprüfung meldet auf fast jeder Seite Textanteil über 40 %, sagt aber nicht, was zu ändern ist · die Skizzen sind in TikZ von Hand gerechnet, eine Vorlage für das rechtwinklige Dreieck mit p, q und h fehlt.
6. Am PDF gesehen: Rechnungen und Kurzlösungen der Nummern 1, 2, 3 und 5 stimmen (nachgerechnet) · 5 Seiten für Stoff von etwa drei – der Einstieg ist halb leer, Seite 3/4 zu einem Drittel, Seite 4/4 zur Hälfte · der Blocksatz neben der Dachskizze reißt Lücken in Aufgabe 5.

