# Vorrat startfertiger Aufträge (Stand 06.12.2026 15:10 MEZ)

Start nur auf Holgers Go. Mo 07.12. 12:00–18:00 MEZ startet nichts (Schülerbestellungen). Reset der Woche: Mo 17:00.
Stand 06.12. 14:55: Woche 21 %. Grenze laut Holger: höchstens 25 Punkte gesamt oder Woche 70 %.

Kostenbasis (Schätzung): Opus ≈ 0,75 Mio Token je Wochenpunkt (anweisungen modelle.md, Agenten-Zahl); Sonnet halber
Listenpreis → Annahme ≈ 1,5 Mio. Ein Blatt-Unteragent: 117–167 Tsd. Token (Läufe 05.12.) → Opus ≈ 0,2, Sonnet ≈ 0,1 Punkte.
Dazu Steuerung, Sichten, Ablage im Thread ≈ 0,1–0,2 Punkte je Blatt. Der Pilot misst nach; danach Zahlen hier ersetzen.
Gemessen 06.12. 20:05–20:40 MEZ: 6 Blätter (Nr. 1) = Woche 36 → 40 %, also ≈ 0,65 Punkte je Blatt samt Steuerung; 5-h-Fenster ≈ 5 % je Blatt.
Stand 20:55: Nr. 1 und 4 erledigt (Woche 42 %). Nr. 3 (P2–P5, 8 Blätter ≈ 5 Punkte) läuft nach dem Fenster-Reset Mo 00:20; Klone jetzt auch ohne probebestellungen.md.

| Nr. | Auftrag (Mittel) | Punkte | Abnahme |
|---|---|---|---|
| 1 | Pflicht · Modellvergleich Entwurf h, Sonnet 5.5 gegen Opus 5.5 an M1–M3, Pilot M1 zuerst (6 Unteragenten, je eigener Klon ohne alte Blätter/git) | 1,5–2,5 | 6 PDF-Paare blind, kein HALT, Ergebnisse mit sympy nachgerechnet; Holgers Urteil |
| 2 | Pflicht, sobald Ort Bestellungen liefert · Entwurf h an Ort-Bestellungen, je Sonnet + Opus (Holger 05.12.) | 0,5 je Bestellung | wie 1 |
| 3 | Endspurt · P2–P5 mit Entwurf h, je Sonnet + Opus (8 Blätter), gleiche Bauart | 2–3 | Skript: kein HALT, sympy, Seitenzahl; Holger sieht nur Stichprobe |
| 4 | Endspurt · P1 sauber wiederholen (der Lauf 05.12. sah alte Blätter), je Sonnet + Opus | 0,5–0,8 | Vergleich mit 05.12.-A/B: übernommene Werte? (Skript) |

Spätester Start für 3 und 4: Mo 07.12. 09:30 (Laufzeit ≈ 1,5 h, Puffer bis 12:00).

Bestellungen Modellvergleich (wörtlich gleich für beide Modelle):
- M1 `Klasse 12 · Vektorrechnung: Ebenengleichungen – Parameter-, Normalen- und Koordinatenform, wie man sie ineinander umrechnet und wann welche Form Vorteile hat`
- M2 `Klasse 12 · Integralrechnung: Fläche zwischen zwei Graphen`
- M3 `Klasse 11 · lineare Gleichungssysteme mit drei Unbekannten, Gauß-Verfahren`

Ablauf je Blatt: `bash prompt/vorbereiten-klon.sh <id>` → Unteragent bekommt nur Text von
`prompt/entwurf-f1-h.md` + Bestellung + Umgebungszeile (Klon liegt unter /tmp/bau/<id>/blattbau, nicht klonen, nicht
pushen, PDFs nach /tmp/bau/<id>/aus) → PDFs blind `m<n>-<a|b>.pdf`, Zuordnung getrennt → Lösungsseiten nach r/t, push →
je Lauf eine Zeile in `probebestellungen.md` (Urteil leer) + Notiz „Würde ein Schüler nachfragen, wie die Aufgabe gemeint ist?“.
Holger achtet auf: natürliche Formulierung, Variantenreichtum, LaTeX-Satz.
