# Abgleich Werkstatt → Entwurf h – 05.12.2026
Quellen: bankblatt.md v13z4 (bb), bestellauftrag.md v1b (ba), prompt/entwurf-f1-h.md (h), bauanweisung.md Stand 04.12. (BA; gelesen wird „Aufbau“ bis „Seiten und Länge“ ohne „Kopf und Rand“), blockblatt-feldform.md (FF), werkzeuge/LIESMICH-setzer.md (S), wissen.md § 2. [privat] = zeigt auf ein Repo/eine Datei außerhalb blattbau, für den Bau unerreichbar.

| Punkt | Quelle | Wo jetzt | Vorschlag |
|---|---|---|---|
| Bestellwörter mit Bedeutung: „mehr“ = gleiche Station, andere Zahlen und Form; „schwerer“/„zu leicht“ = Stationen überspringen, Stolperfälle und Sache statt Grundfälle; „zu schwer“ = Zwischenstufe | bb „Was es gibt“, „Weg planen“ 4 | fehlt (h nennt nur „Bestellwörter“) | Prompt: ein Satz – ändert das Blatt, keine Form; sonst wird ein mehrdeutiges Wort still zur Regel (wissen § 2) |
| Gebietsdatei als Struktur (Kette, Gruppen, Übersicht) [privat: aufgabenbank gebiete/] | ba „Bauen“ 2 | fehlt (FF kopf.gebiet „nur wo Gebietsdatei“; BA „Aufbau“ Übersicht aus Gebietsdatei) | Werkstatt: Gebietsdateien nach blattbau spiegeln, dann im Prompt ein Halbsatz; BA: Satz „ohne Gebietsdatei: eigene Landkarte, keine Übersicht“ |
| Gerüst am Buch des Schülers ausrichten, Buchseiten je Station [privat: aufgabenbank-privat buecher/, buchregister.py] | bb „Weg planen“ 1, „Am Tisch“ | fehlt | entbehrlich – unerreichbar; Ersatz sind angetippte Buchaufgaben (h „Die Bestellung“) |
| Gerüst ablegen, Seite 2 im selben Zug vorbauen, Weg fortschreiben [privat: lieferungen/wege/] | bb „Weg planen“ 2–4 | fehlt (teils h „Bericht“: Weg mit Markierung) | entbehrlich – Bericht trägt den Weg; Fortsetzung kommt als neue Bestellung |
| Schüler-Rückmeldung (Rückkanal g=l/p/s) verschiebt die Stelle im Gerüst [privat: Google-Tabelle] | bb „Weg planen“ 4 | fehlt | entbehrlich im Bau – Holger übersetzt sie in Bestellwörter (siehe Zeile 1) |
| Erst nachsehen statt fragen (geliefert.py, schueler.md, empfehlung.json) [privat] | bb „Am Tisch“ | fehlt | entbehrlich – unerreichbar; h fragt ohnehin nicht |
| Warm-up/5-Minuten-Test: soll gelingen und Lust machen, nie Klassenstoff auf Prüfhöhe; Förderstufe Stoff Kl. 5–6 [privat: kopftest.py] | bb „5-Minuten-Test“ | fehlt | entbehrlich – h baut keine Tests; „erste Aufgabe gelingt“ steht in h |
| Lösung nur auf Nachfrage, Blatt sofort | bb „Alltagsblatt“ 3, „Antworten“ | fehlt (h liefert beides) | entbehrlich – Betrieb des Bestell-Chats |
| Handy nicht für Neues, Skizzen, Begründen | bb „Handy oder Papier“ | fehlt | entbehrlich – h baut Papier |
| Sperre, Umbestellt = ersetzt, Urteil des Lehrers [privat: sperre.csv, geliefert.py] | bb „Sperre“, „Rückmeldung“, „Am Tisch“ | fehlt | entbehrlich – Betrieb, nicht Bau |
| Web-Apps prüfen (apps-liste.py, liegt in blattbau), Aufgaben in Wörtern und Folge der App, A-Code an passender Stelle | ba „Bauen“ 1, bb „Web-App anbieten“ | BA „Kopf und Rand“ (wird nicht gelesen), FF idee.qr | BA: Absatz 22.11.12/25.11.9 in „Aufbau“ ziehen, mit apps-liste.py statt `ls r/`; nicht Prompt (wahlweise, Form) |
| Einstieg der Stunde: kurz, einfachste Zahlen, je Punkt eine Aufgabe [privat: empfehlung.json] | bb „Am Tisch“ „Einstieg“ | FF `wiederholung`; BA „Stück und Lieferung“ 17.11.16 (wird nicht gelesen) | BA: Satz in gelesenen Teil; Inhalt kommt dann aus der Bestellung |
| Länge: > 2 Seiten = zwei Stationen | bb „Am Tisch“ | BA „Seiten und Länge“ (30.11.5, Grundfälle, hinter_qr) | ersetzt – entbehrlich |
| Schnitt nur am Blockende | bb „Weg planen“ 2 | BA „Stück und Lieferung“; FF hinter_qr/Setzer | – (Vorrat; beim Bau macht es der Setzer) |
| Fehler wiederholen: vorn, ≤ 3, erst verwandte leichtere Vorstufe als eigene Aufgabe, kein Hinweis im Text [privat: fehler.csv] | bb „Fehler wiederholen“ | BA „Aufgaben“ (23.11.8); h „Das Blatt“ (vorn abholen) | Mechanik entbehrlich; nennt Holger Fehler, tragen h + BA |
| „mit Beispiel“/„ohne Beispiel“ | bb „Was es gibt“ | BA „Aufbau“ (30.11.2) | – |
| Niveau, Förderbedarf, Name nie sichtbar (Titel, Datei) | bb „5-Minuten-Test“, „Am Tisch“ QR | FF kopf.titel, lage nur `--durchsicht`; h „Bauen“ 3 | – |
| Vorher begriffe.md § 1 (Vorgehen, Etappe, Musterlösung) [privat: mathe-nachhilfe] | ba „Vor dem ersten Bau“ | BA „Vorgehen, Musterlösung, Kasten“ | – (Kern steht in BA) |
| Lösungen: Rechenweg zu fast jeder Teilaufgabe, Sek I allgemein.md 2.3a, Sek II auftrag-kurvendiskussion [privat] | bb „Weg planen“ 5 | BA „Lösung und Lösungsseite“ (03.12.1); FF musterloesung | BA: Verweise unerreichbar – Kern dort schon, Verweise kennzeichnen |
| Vorrat neu: zweiter Bau, blinder Kritiker, das bessere gewinnt | bb „Vorrat erneuern“ | BA „Satz“ (Kritiker beurteilt Meldungen), „Seiten und Länge“ (Leser/Kritiker) | im Prompt entbehrlich (Kontingent); Selbstprüfung h „Bauen“ 4 |
| Kein Blatt ohne Lösungs-QR | bb „Am Tisch“ | S (setzt QR) | – |
| Ganzen Weg planen vor Seite 1 (5–8 Stationen: neu, Schwere, Form); Zahlen und Layout nicht hinein | bb „Weg planen“ 1 | h „Das Blatt“ (Landkarte); Formwechsel BA „Aufbau“ (24.11.10) | – |
| Ein Stück je Bestellung, ein Schritt in einem Zug; mehrere genannte Teile = Stationen | bb „Am Tisch“ | h „Das Blatt“, „Die Bestellung“ (auswählen, ordnen) | – |
| Zweideutiges Wort: einfachere Lesart, nennen | bb „Am Tisch“ | h „Die Bestellung“ (naheliegende Annahme, Bericht) | – |
| Profil: Anspruch, Allein, Fehlschläge, Menge [privat: profile.md] | bb „Start“ | h „Die Bestellung“ (für wen, wo er steht) | Bestellweg muss es in die Bestellung tragen |
| Schulmaterial lesen, ordnen, gewichten (Test, doppelt, was bei Zeitnot wegfällt), Vorbereitendes davor | bb „Start“ | h „Die Bestellung“, „Das Blatt“ (Gewicht) | – |
| Test steht an → Blatt zielt darauf | bb „Tests“, Diktat | h „Die Bestellung“; BA „Testvorbereitung“ | – |
| Schwach/Förder: weniger, kleiner, demotiviert sonst | bb „5-Minuten-Test“ 1 | h „Die Bestellung“ | – |
| Originale: nur Seite/Nummer, nie Wortlaut; wortlaut eigen/fremd | bb „Am Tisch“; ba „Bauen“ 2 | h „Originale“; FF wortlaut | – |
| Block-JSON + Setzer, kein Handsatz, keine Entwurfswege; Lücke melden | ba „Bauen“ 2, 5 | h „Bauen“ 2–3 | – |
| HALT/Meldungen in den Daten beheben, nichts nachsetzen | ba „Bauen“ 3 | h „Bauen“ 3; S | – |
| Seiten als Bild ansehen vor Lieferung | ba „Bauen“ 3 | h „Bauen“ 4 | – |
| Ergebnisse nachrechnen (sympy) | bb „Start“ | h „Bauen“ 4 | – |
| Eigenes Blatt und QR je Schüler (Kennung, --snr, Initialen) | bb „5-Minuten-Test“, „Alltagsblatt“ 3 | h „Bauen“ 3 | – |
| Stand nachziehen vor dem Bau | bb „Stand“; ba „Liefern“ | h „Bauen“ 1 | – |
| Lösungsseite erst nach Push öffentlich | bb „Nach jeder Lieferung“ | h „Bauen“ 5; S | – |
| Warnung als ⚠ oben, kurz, nichts doppelt | bb „Antworten“ | h „Bericht“ | – |
| Dauer und Gescheitertes festhalten [privat: Mitschrift] | bb „Mitschrift“ | h „Bericht“ (Dauer, ⚠) | – |

Zählung: in h 17 · in BA/FF/S 11 · fehlt 10 (davon 1 für den Prompt, 1 für Werkstatt/BA, 8 entbehrlich).

1. Prompt, Gewicht 1: Bestellwörter mit Bedeutung (mehr/schwerer/zu schwer/weiter) – ein Satz; ändert das Blatt und ist Inhalt.
2. Prompt, Gewicht 2 (nach Werkstatt-Schritt): Struktur als Eingabe (wissen § 2 Punkt 2) – Gebietsdateien liegen [privat] in aufgabenbank; nach blattbau spiegeln, dann im Prompt ein Halbsatz.
3. BA: Web-App-Absatz (22.11.12, 25.11.9) und Einstieg (17.11.16) liegen außerhalb des gelesenen Bereichs – in „Aufbau“ ziehen.
4. BA: Verweise auf Unerreichbares (allgemein.md, auftrag-kurvendiskussion.md, begriffe.md, tischwissen.csv, gebiete/, Muster in aufgabenbank-privat) als „nicht für den Bau“ kennzeichnen oder Kern einziehen; alltagsblatt.md 4.2a liegt in blattbau, wird aber nicht gelesen.
5. Entbehrlich ist der Betrieb (Sperre, Vorrat, Rückkanal, Profile, Mitschrift); Profil und Rückmeldung muss der Bestellweg in die Bestellung tragen.
