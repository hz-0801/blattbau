/* welle.js – gemeinsamer Baustein der Sinus-Apps unter blattbau r/sinus/ (Werkstatt 115, 29.11.2026).
   Lehrer 29.11.: „modular … so dass wir bestimmte Teile immer wieder verwenden können“. Die Apps:
     r/sinus/veraendern/  Teil 1: was a, b, c, d mit sin x machen (für Einsteiger, die nur sin x kennen)
     r/sinus/gleichung/   Teil 2: a, b, c, d aus der Gleichung ablesen (geplant)
     r/sinus/graph/       Teil 3: a, b, c, d am Graphen ablesen (Lehrer 29.11.: der eigentliche Kern; eigene Rechnung, noch ohne welle.js)
   Schreibweise (Lehrer 29.11., beide Tafelwerke): f(x) = a · sin(b(x − c)) + d. Periode als Bruch 2π/b (gemeinsam.md
   „Division als Bruch“). Farben: a rot, b blau, c grün, d orange (wie r/sinus-schieber).
   Hier nur Rechnung, Schreibweise und Zeichnen; Aufgaben und Ablauf bleiben je App eigen.
   Einbinden: <script src="../welle.js"></script>, dann window.Welle. */
(function (G) {
  "use strict";
  var PI = Math.PI, V = PI / 4;
  var FARBE = { a: "#d1342b", b: "#1f5fbf", c: "#1d8a4b", d: "#c26a05", f: "#18324a", grau: "#9aa9b6", richtig: "#16a34a", falsch: "#d23b3b" };

  function f(p, x) { return (p.a == null ? 1 : p.a) * ((p.typ === "cos") ? Math.cos : Math.sin)((p.b || 1) * (x - (p.c || 0))) + (p.d || 0); }
  function voll(p) { return { typ: p.typ || "sin", a: p.a == null ? 1 : p.a, b: p.b || 1, c: p.c || 0, d: p.d || 0 }; }
  function gleich(p, q) { for (var i = 0; i <= 400; i++) { var x = -3 * PI + i / 400 * 6 * PI; if (Math.abs(f(p, x) - f(q, x)) > 1e-9) return false; } return true; }

  // Zahlen in der Schreibweise der Schule
  function ggt(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function piTeile(v) { var k = Math.round(v / (PI / 12)), g = ggt(k, 12); return { s: k < 0 ? "−" : "", z: Math.abs(k) / g, n: 12 / g, k: k }; }
  function piText(v) { var t = piTeile(v); if (t.k === 0) return "0"; var z = (t.z === 1 ? "" : t.z) + "π"; return t.s + (t.n === 1 ? z : z + "/" + t.n); }
  function zahlText(v) { var b = Math.abs(v), s = v < 0 ? "−" : ""; if (b === 0.5) return s + "½"; if (b === 0.25) return s + "¼"; return s + String(b).replace(".", ","); }
  function bruch(z, n) { return '<span class="br"><span>' + z + '</span><span>' + n + '</span></span>'; }
  function zahlH(v) { var b = Math.abs(v); return (v < 0 ? "−" : "") + (b === 0.5 ? bruch(1, 2) : b === 0.25 ? bruch(1, 4) : String(b).replace(".", ",")); }
  function piH(v) { var t = piTeile(v); if (t.k === 0) return "0"; var z = (t.z === 1 ? "" : t.z) + "π"; return t.s + (t.n === 1 ? z : bruch(z, t.n)); }

  // Gleichung als HTML; farbig = Parameter in ihren Farben
  function glHTML(p, farbig, links) {
    p = voll(p);
    var sp = function (k, t) { return farbig ? '<span style="color:' + FARBE[k] + ';font-weight:700">' + t + '</span>' : t; };
    var s = links === false ? "" : '<i>f</i>(<i>x</i>) = ', ab = Math.abs(p.a);
    s += (p.a < 0 ? sp("a", "−") : "") + (ab === 1 ? "" : sp("a", zahlH(ab)) + " · ");
    var bt = p.b === 1 ? "" : sp("b", zahlH(p.b)), innen;
    if (p.c === 0) innen = bt + "<i>x</i>";
    else { var xc = "<i>x</i> " + (p.c > 0 ? "− " : "+ ") + sp("c", piH(Math.abs(p.c))); innen = p.b === 1 ? xc : bt + "(" + xc + ")"; }
    s += p.typ + (p.b === 1 && p.c === 0 ? " " + innen : "(" + innen + ")");
    if (p.d !== 0) s += " " + (p.d > 0 ? "+ " : "− ") + sp("d", Math.abs(p.d));
    return s;
  }
  function glText(p) { var d = document.createElement("div"); d.innerHTML = glHTML(p, false); return d.textContent; }

  // Zeichnen: Fenster o = {x0, x1, y0, y1, lx (x-Beschriftung), ly (y-Beschriftung), schrift}
  function bild(canvas, o) {
    var X = canvas.getContext("2d"), W = canvas.width, H = canvas.height, fs = o.schrift || 22;
    var px = function (x) { return (x - o.x0) / (o.x1 - o.x0) * W; }, py = function (y) { return H - (y - o.y0) / (o.y1 - o.y0) * H; };
    function halo(t, x, y, farbe, font, al, bl) { X.font = font; X.textAlign = al || "left"; X.textBaseline = bl || "middle"; X.lineWidth = 7; X.lineJoin = "round"; X.strokeStyle = "rgba(255,255,255,.95)"; X.strokeText(t, x, y); X.fillStyle = farbe; X.fillText(t, x, y); }
    function gitter() {
      X.setLineDash([]); X.fillStyle = "#fff"; X.fillRect(0, 0, W, H);
      X.strokeStyle = "#e3ebf2"; X.lineWidth = 1.5; X.beginPath();
      for (var j = Math.ceil(o.x0 / (PI / 2)); j * PI / 2 <= o.x1; j++) { X.moveTo(px(j * PI / 2), 0); X.lineTo(px(j * PI / 2), H); }
      for (var y = Math.ceil(o.y0); y <= o.y1; y++) { X.moveTo(0, py(y)); X.lineTo(W, py(y)); }
      X.stroke();
      X.strokeStyle = FARBE.f; X.lineWidth = 2.5; X.beginPath(); X.moveTo(0, py(0)); X.lineTo(W, py(0)); X.moveTo(px(0), 0); X.lineTo(px(0), H); X.stroke();
      if (o.lx) for (var k = Math.ceil(o.x0 / PI); k * PI <= o.x1 - 0.2; k++) if (k) halo(piText(k * PI), px(k * PI), py(0) + 6, "#4a6278", fs + "px system-ui,sans-serif", "center", "top");
      if (o.ly) for (var yy = Math.ceil(o.y0 + 0.2); yy <= o.y1 - 0.2; yy++) if (yy) halo(zahlText(yy), px(0) - 8, py(yy), "#4a6278", fs + "px system-ui,sans-serif", "right", "middle");
    }
    function kurve(p, farbe, strich, breite) {
      X.save(); X.beginPath(); X.rect(0, 0, W, H); X.clip(); X.beginPath();
      for (var i = 0; i <= 700; i++) { var x = o.x0 + i / 700 * (o.x1 - o.x0), y = f(p, x); if (i) X.lineTo(px(x), py(y)); else X.moveTo(px(x), py(y)); }
      X.strokeStyle = farbe; X.lineWidth = breite || 4; X.setLineDash(strich || []); X.lineJoin = "round"; X.stroke(); X.restore(); X.setLineDash([]);
    }
    function pfeil(xa, ya, xb, yb, farbe) {
      var a = px(xa), b = py(ya), c = px(xb), d = py(yb), w = Math.atan2(d - b, c - a);
      X.strokeStyle = farbe; X.fillStyle = farbe; X.lineWidth = 4; X.beginPath(); X.moveTo(a, b); X.lineTo(c - 12 * Math.cos(w), d - 12 * Math.sin(w)); X.stroke();
      X.beginPath(); X.moveTo(c, d); X.lineTo(c - 18 * Math.cos(w - .45), d - 18 * Math.sin(w - .45)); X.lineTo(c - 18 * Math.cos(w + .45), d - 18 * Math.sin(w + .45)); X.closePath(); X.fill();
    }
    function waag(y, farbe) { X.save(); X.strokeStyle = farbe; X.lineWidth = 3; X.setLineDash([12, 8]); X.beginPath(); X.moveTo(0, py(y)); X.lineTo(W, py(y)); X.stroke(); X.restore(); }
    return { gitter: gitter, kurve: kurve, pfeil: pfeil, waag: waag, halo: halo, px: px, py: py, W: W, H: H };
  }

  G.Welle = { PI: PI, V: V, FARBE: FARBE, f: f, voll: voll, gleich: gleich, piText: piText, zahlText: zahlText, bruch: bruch, zahlH: zahlH, piH: piH, glHTML: glHTML, glText: glText, bild: bild };
})(typeof window !== "undefined" ? window : globalThis);
