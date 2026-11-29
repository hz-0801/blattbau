// Prüft die Rechnung von „Sinus: Gleichung am Graphen ablesen“: node r/sinus/graph/pruefe.mjs
// 3000 Reihen: Werte im Bild, Start und Periode ablesbar, Ablesen ergibt wieder die Funktion, je Etappe vier verschiedene
// Antworten mit genau einer richtigen (bei c: keine zweite, die eine Periode weiter dasselbe meint).
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
const html = readFileSync(fileURLToPath(new URL("index.html", import.meta.url)), "utf8");
const block = html.split("/* RECHNUNG – Anfang")[1].split("/* RECHNUNG – Ende */")[0].replace(/^[^\n]*\n/, "");
const R = new Function(block + "\nreturn {REIHE,ETAPPEN,aufgabe,wahl,ablesen,startStelle,stellen,periode,gleich,glText,XMIN,XMAX};")();
let saat = 99; const rnd = () => ((saat = (saat * 1103515245 + 12345) % 2147483648) / 2147483648);
let fehler = 0; const melde = (t, p) => { if (fehler++ < 12) console.log("FEHLER", t, R.glText(p)); };
const zahl = t => { t = t.replace("−", "-").replace(",", "."); return t.endsWith("½") ? (t.startsWith("-") ? -0.5 : 0.5) : Number(t); };
const piZ = t => { if (t === "0") return 0; const m = t.match(/^(−?)(\d*)π(?:\/(\d+))?$/); return (m[1] ? -1 : 1) * (m[2] ? +m[2] : 1) * Math.PI / (m[3] ? +m[3] : 1); };
const arten = {};
for (let n = 0; n < 3000; n++) for (const art of R.REIHE) {
  const p = R.aufgabe(art, rnd, ""), et = R.ETAPPEN[art], per = R.periode(p);
  (arten[art] = arten[art] || new Set()).add(R.glText(p));
  if (Math.abs(p.a) + Math.abs(p.d) > 4) melde("nicht im Bild", p);
  if (!R.stellen(p, "hoch").length || !R.stellen(p, "tief").length) melde("Hoch/Tief fehlt", p);
  if (et.includes("c") && Math.abs(R.startStelle(p) - p.c) > 1e-9) melde("Start ≠ c", p);
  for (const e of et) {
    const w = R.wahl(p, e, rnd);
    if (w.aus.length !== 4) melde("nicht 4 Antworten " + e, p);
    if (w.aus.filter(v => Math.abs(v - w.richtig) < 1e-9).length !== 1) melde("richtige nicht genau einmal " + e, p);
    if (e === "c") w.aus.forEach(v => { if (Math.abs(v - w.richtig) > 1e-9 && R.gleich(p, { ...p, c: v })) melde("zweite richtige c", p); });
    if (e === "a" && w.aus.some(v => Math.abs(v - w.richtig) > 1e-9 && R.gleich(p, { ...p, a: v }))) melde("zweite richtige a", p);
  }
  const fr = {}; et.forEach(e => fr[e] = 1); const z = R.ablesen(p, fr), q = { ...p, a: 1, b: 1, c: 0, d: 0 };
  for (const r of z) {
    if (r.e === "Mittellinie") q.d = zahl(r.t.split("= ").pop());
    if (r.e === "Amplitude") q.a = zahl(r.t.split("a = ").pop());
    if (r.e === "Periode") q.b = zahl(r.t.split("= ").pop());
    if (r.e === "Start") q.c = piZ(r.t.split("c = ").pop());
  }
  if (!R.gleich(p, q)) melde("Ablesen ergibt " + R.glText(q), p);
}
console.log(Object.entries(arten).map(([k, v]) => k + ":" + v.size).join("  "));
console.log(fehler ? fehler + " Fehler" : "0 Fehler"); process.exit(fehler ? 1 : 0);
