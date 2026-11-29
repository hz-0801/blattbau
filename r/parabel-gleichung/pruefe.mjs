// Prüft die Reihe von „Parabel: vom Graphen zur Gleichung“: node r/parabel-gleichung/pruefe.mjs
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
const html = readFileSync(fileURLToPath(new URL("index.html", import.meta.url)), "utf8");
const block = html.split("/* RECHNUNG – Anfang")[1].split("/* RECHNUNG – Ende */")[0].replace(/^[^\n]*\n/, "");
const R = new Function(block + "\nreturn {REIHE,reihe,kurz,fw,X0,X1,Y0,Y1};")();
let saat = 5; const rnd = () => ((saat = (saat * 1103515245 + 12345) % 2147483648) / 2147483648);
let fehler = 0; const melde = t => { if (fehler++ < 10) console.log("FEHLER", t); };
for (let n = 0; n < 3000; n++) {
  const A = R.reihe(rnd);
  A.forEach((a, i) => {
    const [x, y] = a.S;
    if (x < R.X0 + 1 || x > R.X1 - 1 || y < R.Y0 + 0.5 || y > R.Y1 - 2) melde("Scheitel nicht gut im Bild " + a.S);
    if (a.soll.d !== -x && !(x === 0 && a.soll.d === 0)) melde("d ≠ −x " + a.S);
    if (Object.is(a.soll.d, -0)) melde("−0");
    const art = R.REIHE[i].art;
    if (art === "y" && (x !== 0 || y === 0)) melde("nur y falsch " + a.S);
    if (art === "x" && (y !== 0 || x === 0)) melde("nur x falsch " + a.S);
    if (art === "xy" && (x === 0 || y === 0)) melde("beides falsch " + a.S);
    if (i > 0 && art !== "xy" && R.REIHE[i - 1].art === art && R.REIHE[i - 1].st === a.st && Math.sign(A[i - 1].S[0] + A[i - 1].S[1]) === Math.sign(x + y)) melde("zweimal dasselbe Vorzeichen " + art);
  });
}
console.log(R.kurz([3, -2]), "|", R.kurz([0, 2]), "|", R.kurz([-4, 0]), "|", R.kurz([0, 0]));
console.log(fehler ? fehler + " Fehler" : "0 Fehler"); process.exit(fehler ? 1 : 0);
