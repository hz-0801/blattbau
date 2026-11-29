// Prüft Aufgabenwahl und Vereinfachung von „Parabel: vom Graphen zur Gleichung“: node r/parabel-gleichung/pruefe.mjs
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
const html = readFileSync(fileURLToPath(new URL("index.html", import.meta.url)), "utf8");
const block = html.split("/* RECHNUNG – Anfang")[1].split("/* RECHNUNG – Ende */")[0].replace(/^[^\n]*\n/, "");
const R = new Function(block + "\nreturn {FOLGE,art,scheitel,geschafft,kurz,fw,fenster,X0,X1,Y0,Y1};")();
let saat = 5; const rnd = () => ((saat = (saat * 1103515245 + 12345) % 2147483648) / 2147483648);
let fehler = 0; const melde = t => { if (fehler++ < 10) console.log("FEHLER", t); };
const passt = { q1: S => S[0] > 0 && S[1] > 0, dneg: S => S[0] < 0 && S[1] > 0, eneg: S => S[0] > 0 && S[1] < 0,
  neg1: S => (S[0] < 0) !== (S[1] < 0) && S[0] && S[1], neg2: S => S[0] < 0 && S[1] < 0,
  achse: S => (S[0] === 0) !== (S[1] === 0), null: S => S[0] === 0 && S[1] === 0 };
for (const st of [1, 2]) for (let lauf = 0; lauf < 2000; lauf++) {
  let vor = null;
  for (let n = 0; n < 15; n++) {
    const a = R.art(st, n, rnd), S = R.scheitel(a, rnd, vor);
    if (!passt[a](S)) melde(`Art ${a} passt nicht zu ${S}`);
    if (S[0] < R.X0 + 1 || S[0] > R.X1 - 1 || S[1] < R.Y0 + 0.5 || S[1] > R.Y1 - 1.2) melde("Scheitel nicht gut im Bild " + S);
    if (vor && S[0] === vor[0] && S[1] === vor[1]) melde("zweimal derselbe Scheitel " + S);
    if (Object.is(S[0], -0) || Object.is(S[1], -0)) melde("−0");
    const V = R.fenster(S);
    if (!(V.X0 <= Math.min(0, S[0]) - 1 && V.X1 >= Math.max(0, S[0]) + 1 && V.Y0 <= Math.min(0, S[1]) - 1 && V.Y1 >= S[1] + 2))
      melde("Ausschnitt zeigt Scheitel, Ursprung oder Äste nicht " + S);
    if (Math.abs((V.X1 - V.X0) / (V.Y1 - V.Y0) - 760 / 608) > 1e-9) melde("Einheit in x und y verschieden " + S);
    vor = S;
  }
}
// Stufe nach frühestens 3 Aufgaben; die Folge erfüllt die Bedingung „negativ“ ohne Zufall
for (const st of [1, 2]) {
  const L = R.FOLGE[st].slice(0, 3).map(a => ({ ok: true, S: R.scheitel(a, rnd, null) }));
  if (!R.geschafft(st, L)) melde(`Stufe ${st}: drei richtige der festen Folge reichen nicht`);
  if (R.geschafft(st, L.slice(0, 2))) melde(`Stufe ${st}: schon nach zwei geschafft`);
  if (R.geschafft(st, [{ ok: true, S: [1, 1] }, { ok: true, S: [2, 2] }, { ok: true, S: [3, 1] }])) melde(`Stufe ${st}: ohne negativen Wert geschafft`);
  if (R.geschafft(st, [...L.slice(0, 2), { ok: false, S: [-1, 1] }])) melde(`Stufe ${st}: Fehler zählt mit`);
}
if (R.geschafft(2, [{ ok: true, S: [1, -1] }, { ok: true, S: [2, -2] }, { ok: true, S: [3, -1] }])) melde("Stufe 2 ohne negatives d geschafft");
const soll = { "2,-3": "(x − 2)² − 3", "-2,1": "(x + 2)² + 1", "0,-3": "x² − 3", "-4,0": "(x + 4)²", "0,0": "x²" };
for (const [k, v] of Object.entries(soll)) { const S = k.split(",").map(Number); if (R.kurz(S) !== v) melde(`kurz ${k}: ${R.kurz(S)} statt ${v}`); }
if (/\(x \+ d\)/.test(html) && !/nicht \(x \+ d\)/.test(html)) melde("Schreibweise (x + d) statt Register 18.11.9");
console.log(fehler ? fehler + " Fehler" : "0 Fehler"); process.exit(fehler ? 1 : 0);
