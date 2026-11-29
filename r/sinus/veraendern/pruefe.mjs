// Prüft die Aufgabenreihe von „sin x verändern“: node r/sinus/veraendern/pruefe.mjs
// 3000 Reihen: je Aufgabe genau eine richtige Karte, zwei verschiedene falsche, alle Werte schulüblich, Graph passt ins Bild.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
const da = p => fileURLToPath(new URL(p, import.meta.url));
new Function(readFileSync(da("../welle.js"), "utf8"))();
const W = globalThis.Welle, html = readFileSync(da("index.html"), "utf8");
const block = html.split("/* AUFGABEN – Anfang")[1].split("/* AUFGABEN – Ende */")[0].replace(/^[^\n]*\n/, "");
const R = new Function("W", "PI", block + "\nreturn {REIHE,reihe};")(W, Math.PI);
let saat = 7; const rnd = () => ((saat = (saat * 1103515245 + 12345) % 2147483648) / 2147483648);
let fehler = 0; const melde = (t, p) => { if (fehler++ < 12) console.log("FEHLER", t, JSON.stringify(p)); };
const viele = {};
for (let n = 0; n < 3000; n++) {
  const A = R.reihe(rnd);
  if (A.length !== R.REIHE.length) melde("Länge", A.length);
  A.forEach((a, i) => {
    const l = [a.soll, ...a.falsch];
    if (a.falsch.length !== 2) melde("nicht zwei falsche " + a.art, a.soll);
    l.forEach((p, j) => l.forEach((q, k) => { if (j < k && W.gleich(p, q)) melde("zwei gleiche Karten " + a.art, [p, q]); }));
    l.forEach(p => {
      if (p.a === 0 || Math.abs(p.a) + Math.abs(p.d) > 4) melde("nicht im Bild " + a.art, p);
      if (![0.5, 1, 2, 3].includes(Math.abs(p.a)) || ![0.5, 1, 2, 3, 4].includes(p.b)) melde("Wert " + a.art, p);
    });
    viele[a.art] = (viele[a.art] || new Set()).add(JSON.stringify(a.soll));
  });
}
console.log(Object.entries(viele).map(([k, v]) => k + ":" + v.size).join("  "));
console.log(fehler ? fehler + " Fehler" : "0 Fehler"); process.exit(fehler ? 1 : 0);
