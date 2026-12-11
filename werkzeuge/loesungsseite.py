#!/usr/bin/env python3
"""loesungsseite.py – Lösungsseite eines Blatts in der Form 03.12.1 (Reiter Tipp · Ergebnis · Lösungsweg).
Erzeugt aus der Maschine der P10-Hefte (aufgabenbank-privat werkzeuge/loesungsseite-bundle/buendeln.py) – nicht von Hand ändern.
Anleitung: werkzeuge/LIESMICH-loesungsseite.md
"""
import argparse, base64, copy, csv, html, io, json, math, os, re, subprocess, sys, tempfile
KATEX = os.environ.get('KATEX') or next((p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'katex'), '/opt/npm-tools/node_modules/katex', os.path.expanduser('~/node_modules/katex')) if os.path.isdir(p)), '/opt/npm-tools/node_modules/katex')
SKIZZEN = ''
H_KID = [0]
KENN = re.compile('([A-Z][0-9][A-Z])-(\\d{1,2})([a-z]?)', 32)
B_CSS = '\n:root{--grau:#6b6b6b;--linie:#d0d0d0}\n*{box-sizing:border-box}\nbody{margin:0;font:17px/1.5 Georgia,"Times New Roman",serif;color:#111;background:#fff}\nmain{max-width:34rem;margin:0 auto;padding:1rem .9rem 3rem}\nh1{font-size:1.25rem;margin:.2rem 0 .2rem}\np.unter{color:var(--grau);font-size:.85rem;margin:0 0 1rem}\nh2{font-size:1.08rem;border-top:1px solid var(--linie);padding-top:.7rem;margin:1.6rem 0 .5rem}\nh2 small{color:var(--grau);font-weight:normal;float:right}\ndetails{margin:.4rem 0}\nsummary{cursor:pointer;list-style:none;color:#000;font-weight:bold;padding:.35rem 0;-webkit-tap-highlight-color:transparent}\nsummary::-webkit-details-marker{display:none}\nsummary::before{content:"▸ ";display:inline-block;width:1.1em}\ndetails[open]>summary::before{content:"▾ "}\n.aufgabe{border-top:1px dotted var(--linie);padding:.6rem 0 .2rem}\n.aufgabe .stellung{margin:0 0 .3rem}\n.angabe{margin:.25rem 0 .3rem 1.4rem}\n.ergebnis{margin:.35rem 0;padding:.3rem .5rem;background:#f1f1f1}\n.weg{overflow-x:auto;-webkit-overflow-scrolling:touch}\ntable{border-collapse:collapse;margin:.2rem 0}\ntd{padding:.22rem .25rem;vertical-align:baseline;white-space:nowrap}\ntd.nr{color:#999;font-size:.62rem;text-align:right;padding-right:.5rem;font-family:sans-serif}\ntd.e{padding-right:.6rem}\ntd.l{text-align:right;padding-right:0}\ntd.r{text-align:left;padding-left:0}\ntd.t{white-space:normal}\ntd.b{padding-left:1.2rem;color:#222}\ntr.neu td{padding-top:.55rem}\ntd.erg{font-weight:bold}\n.muster,.regel{border:1px solid #000;padding:.55rem .65rem;margin:.5rem 0}\n.regel{border-width:2px}\n.regel ul{margin:.3rem 0;padding-left:1.1rem}\n.band{background:#efefef;padding:.5rem .6rem;margin:.5rem 0;overflow-x:auto}\n.kopf{margin:0 0 .3rem}\n.fz{white-space:nowrap;overflow-x:auto;padding:.3rem 0 .1rem}\n.figur{margin:.3rem 0}\nsvg.fig{max-width:100%;height:auto;font-family:Georgia,serif}\n.katex{font-size:1.05em}\n'
F_CSS = '\nbody{font-size:16px}\nmain{padding:.8rem .75rem 4rem}\nh2{font-size:1.02rem}\n.knoepfe{display:flex;gap:.4rem;margin:.5rem 0 .2rem;flex-wrap:wrap}\n.tab{font:inherit;font-size:.88rem;background:#fff;border:1px solid #999;border-radius:1rem;padding:.2rem .7rem;color:#111}\n.tab.an{background:#111;color:#fff;border-color:#111}\n.panel{display:none;margin:.35rem 0 .5rem}\n.panel.an{display:block}\n.panel[data-p=e]{border-left:3px solid #000;padding:.15rem .6rem}\nul.plan{list-style:none;margin:.3rem 0 0;padding:.1rem 0 .1rem .6rem;border-left:3px solid #000}\nul.plan li{padding:.18rem 0}\n.rahmenweg{border:1px solid #888;border-radius:.4rem;padding:.4rem .5rem .3rem}\nbutton.zu{display:block;margin:.4rem 0 0 auto;font:.8rem -apple-system,Helvetica,Arial,sans-serif;color:#555;\n  background:#fff;border:1px solid #bbb;border-radius:.8rem;padding:.12rem .6rem}\n.geg{display:flex;align-items:center;gap:.7rem;margin:0 0 .3rem;padding:.1rem 0 .3rem;border-bottom:1px dotted #ccc}\n.geg.klein svg{max-width:150px;height:auto}\n.glab{color:#777;font:.78rem -apple-system,Helvetica,Arial,sans-serif}\ntr.ekopf td{padding:.65rem 0 .05rem}\ntbody:first-child tr.ekopf td{padding-top:.15rem}\n.fest{position:sticky;left:0;max-width:calc(100vw - 2.8rem);white-space:normal}\nbutton.tipp{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-align:left;\n  text-decoration:underline dotted #999;text-underline-offset:.22em}\nbutton.ename{color:#777;font:.84rem/1.3 -apple-system,Helvetica,Arial,sans-serif}\nul.plan button.tipp{font-size:.95rem}\nbutton.zwk{color:#555}\n.fest.txt{padding:.15rem 0 .15rem .3rem}\n.fest.nr{color:#666;font-size:.9em;padding:.1rem 0 .1rem .3rem}\ntd.b{color:#555;font-size:.88em}\n#blase{position:absolute;z-index:9;max-width:min(21rem,calc(100vw - 1.2rem));background:#fff;border:1px solid #333;\n  border-radius:.5rem;box-shadow:0 4px 14px rgba(0,0,0,.18);padding:.55rem .7rem;font-size:.92rem;line-height:1.4;overflow-x:auto}\n#blase .x{position:absolute;right:.3rem;top:.15rem;font:1.1rem/1 sans-serif;color:#555;background:none;border:0;padding:.2rem .35rem}\n#blase{padding-right:1.8rem}\ntbody.start tr:last-child td{border-bottom:1px dotted #ccc;padding-bottom:.35rem}\ntr.trenn td{border-top:1px dashed #999;padding:0;height:.35rem}\ntd.end .katex{border-bottom:3px double #000;padding-bottom:.08rem}\nspan.ename,span.still{color:#777;font:.84rem/1.3 -apple-system,Helvetica,Arial,sans-serif}\n.tippbild{margin:.2rem 0 .3rem;overflow-x:auto}\np.tippz{margin:.15rem 0;font-size:.95rem}\n#blase .rahmen{border:1.5px solid #000;padding:.35rem .5rem;margin-top:.45rem;overflow-x:auto}\n#blase table.zw td{padding:.15rem .2rem;white-space:nowrap}\n#blase table.zw .katex{font-size:.86em}\n#blase table.zw td.b{font-size:.8em;padding-left:.4rem}\n@media (max-width:500px){.weg .katex{font-size:.93em} td.b{padding-left:.7rem}}\n\ntr.gg td{padding:.12rem .25rem}\ntr.gg td.e{color:#555;font-size:.9em}\n.figz svg{max-width:170px;height:auto}\n#blase{position:fixed;left:0;right:0;bottom:0;top:auto!important;max-width:none;max-height:48vh;overflow:auto;\n  border-radius:.8rem .8rem 0 0;border-bottom:0;box-shadow:0 -4px 16px rgba(0,0,0,.2);padding:.7rem 2.2rem .9rem .9rem}\n#blase .rahmen{display:inline-block}\n#blase b{display:block;margin-bottom:.3rem}\ntd.end .katex{display:inline-block;border-bottom:3px double #000;padding-bottom:.12rem}\ntd.b{white-space:normal;min-width:4.5rem}\ntd.b:empty{min-width:0;padding:0}\ntbody.start:last-child tr:last-child td{border-bottom:0}\n@media (max-width:500px){td.b{font-size:.8em;padding-left:.4rem}}\nbutton.zu{font-size:1rem;padding:.05rem .55rem}\n'
H_CSS = '\n@keyframes leuchten{0%{background:#dbe7fb}100%{background:transparent}}\n.aufgabe.naechste{animation:leuchten 1.8s ease-out}\n.aufgabe.gesehen .stellung>b::after{content:" ✓";color:#1f5fbf;font-weight:normal}\n.ergrahmen{display:inline-block;border:1px solid #bbb;border-radius:.6rem;padding:.5rem .9rem;margin:.25rem 0}\n.panel[data-p=e]{border-left:0;padding:0}\n.tipprahmen{display:inline-block;max-width:calc(100% - 1.6rem);overflow-x:auto;border:1.5px solid #000;border-radius:.3rem;\n  padding:.45rem .7rem;margin:.25rem 0}\n.nicht{color:#555;font:.82rem -apple-system,Helvetica,Arial,sans-serif;margin:.35rem 0 .1rem}\n.nicht .x{display:inline-block;margin:.15rem .9rem .1rem 0;color:#111;font-size:1rem}\n.panel[data-p=p]{border-left:0;padding:0}\nbutton.punkt{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-decoration:none}\ntd button.tipp:not(.punkt):not(.nrk){text-decoration:none}\ntr.pkt td{padding-top:0!important;padding-bottom:0!important;line-height:1}\ntr.neu{display:none;cursor:pointer}\ntr.neu.auf{display:table-row}\ntr.pkt.auf{display:none}\ntr[data-k] .fein{display:none}\ntr.auf .fein{display:inline}\ntr.auf .grob{display:none}\nbutton.punkt .katex{color:#555}\ntd.b button.nrk{display:block;margin:.1rem 0}\ntd.end .endu{display:inline-block;border-bottom:3px double #000;padding-bottom:.12rem}\ntd.end .endu .katex{border-bottom:0!important;padding-bottom:0}\ntr.gg td.e{vertical-align:top;padding-top:.35rem}\ntd.links{text-align:left!important}\ntr.neu td{background:#fff0bf}\n#blase table.zw{border-collapse:collapse}\n#blase table.zw td.e:empty{padding:0}\n.weg{position:relative}\nsvg.pfeilsvg{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}\nsvg.pfeilsvg path.bahn{transition:stroke-dashoffset .9s ease-in-out}\nbutton.pfeil{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-align:left;\n  text-decoration:underline dotted #999;text-underline-offset:.22em}\nbutton.nrk{color:#555;font:.84rem/1.3 -apple-system,Helvetica,Arial,sans-serif}\n.rbild{display:inline-flex;align-items:center;gap:.15rem}\n'
I_CSS = '\ntr.kurz.auf{display:none}\ntd.b{white-space:normal;hyphens:manual;min-width:3rem}\ntr.neu.alt td{background:#dde9fb}\ntr.altkopf td{font:.8rem -apple-system,Helvetica,Arial,sans-serif;color:#1f5fbf;padding:.25rem .3rem .05rem!important}\nbutton.altb{color:#1f5fbf;font:.84rem/1.3 -apple-system,Helvetica,Arial,sans-serif;text-decoration:underline dotted #999;\n  text-underline-offset:.22em;display:block;margin:.1rem 0}\n'
K2_CSS = "\n.knoepfe{gap:.3rem;margin:.5rem 0 0;align-items:flex-end;position:relative;z-index:2}\n.tab{border-radius:.55rem .55rem 0 0;border:1.5px solid #bbb;border-bottom:0;background:#f4f4f4;color:#333;padding:.25rem .8rem .2rem}\n.tab.an{background:#fff;color:#111;border-color:#555;font-weight:600;padding-bottom:.35rem;margin-bottom:-1.5px;\n  box-shadow:0 1.5px 0 #fff}\n.panel{margin:0 0 .6rem}\n.panel.an{border:1.5px solid #555!important;border-radius:0 .55rem .55rem .55rem;padding:.55rem .7rem .45rem!important}\n.panel[data-p=e].an{padding:.7rem .9rem!important}\n.tippinhalt{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1.2rem}\n.tippformel{overflow-x:auto;max-width:100%}\n.skizzeweg svg{max-width:100%;height:auto}\nsvg.skizze{max-width:100%;height:auto;font:15px KaTeX_Main,'Times New Roman',serif}\nsvg.skizze text[font-style=italic]{font-family:KaTeX_Math,'Times New Roman',serif}\nsvg.skizze tspan[font-style=normal]{font-family:KaTeX_Main,'Times New Roman',serif}\n.weg table{border-collapse:collapse}\ntr.gg+tr:not(.gg) td{border-top:1px dashed #999;padding-top:.5rem}\n.weg.mitpfeil{padding-left:1.5rem}\n.panel[data-p=w] .zu{display:block;margin:.3rem 0 0 auto}\n"
K3_CSS = '\n.knoepfe{display:inline-grid;grid-auto-flow:column;grid-auto-columns:1fr}\n.tab{text-align:center}\n.aufgabe.naechste{animation:leuchten 3s ease-out}\n.einstieg{max-width:20rem}\nbutton.tstufe{display:block;font:inherit;background:none;border:0;padding:.1rem .2rem;cursor:pointer;margin:.3rem 0 0}\nbutton.tstufe .katex{color:#555}\nbutton.tstufe.auf{display:none}\n.stufe2{display:none;background:#fff0bf;padding:.4rem .6rem;margin-top:.35rem;overflow-x:auto;cursor:pointer}\n.stufe2.auf{display:block}\ntr.zname td{font-style:italic;font-size:.86rem;color:#444;padding:.55rem 0 0!important}\ntr.antw td{padding:.6rem 0 .1rem!important;white-space:normal}\n.weg.hateinr table td.e{width:.2em;min-width:.2em}\n.weg.hateinr table td.l{width:3.6em;min-width:3.6em}\n.weg.hateinr table.einr{margin-left:1.8em}\n.weg.hateinr table.einr td.e{width:.2em;min-width:.2em}\ntd.sk{text-align:left!important}\n.sklab{color:#555;font-size:.92rem;margin-bottom:.1rem}\n.wandert{color:#1f5fbf}\n'
K4_CSS = '\nbutton.befk{font:inherit;color:inherit;text-decoration:none;border-bottom:1.5px dotted #999;text-align:left;padding:0 0 .1rem}\nul.tpunkte{margin:.2rem 0;padding-left:1.2rem}\nul.tpunkte li{margin:.15rem 0}\n'
K5_CSS = '\nbutton.befk,button.pfeil{border:0!important;background:#e9eef5;border-radius:.8rem;padding:.05rem .55rem!important;\n  text-decoration:none!important;color:#333}\n.aufgabe .knoepfe{position:sticky;top:0;z-index:6;background:#fff;padding-top:.3rem}\n'
S_CSS = '\n.erg{margin:.25rem 0}\n.weg td.b{white-space:nowrap}          /* Befehl am Strich einzeilig (Kritik W134) */\n.erg svg.skizze{max-width:100%;height:auto}          /* nur Skizzen; KaTeX-Wurzel (svg 400em) bleibt (N 03.12.) */\n.skizzeweg svg.skizze,.tippinhalt svg.skizze{max-width:100%;height:auto}\nfigure.heftseite{margin:1.2rem 0 .6rem calc(50% - min(48vw, 440px));width:min(96vw, 880px);box-sizing:border-box;\n  border:1px solid #bbb;background:#fff}\nfigure.heftseite img{display:block;width:100%;height:auto}\nfigure.heftseite figcaption{font-size:.85rem;color:#555;padding:.2rem .4rem;border-bottom:1px solid #ddd}\n.nurl{background:#ffe3e3;padding:.4rem .6rem;font-weight:bold}\n.stellung>b{font-family:Arial,Helvetica,sans-serif;font-size:1.12em}   /* Marke c) von e) klar unterscheidbar (N 03.12.) */\n'
CSS = '.stellung>b{margin-right:.2em}section>h2{font-size:1.05rem;margin:1.2rem 0 .3rem}'
K3_JSH = 'function weiter(auf){auf.classList.add(\'gesehen\');const al=[...document.querySelectorAll(\'.aufgabe\')];const n=al[al.indexOf(auf)+1];auf.classList.remove(\'naechste\');void auf.offsetWidth;auf.classList.add(\'naechste\');return n;}\n\nconst blase=document.getElementById(\'blase\');let offenBei=null;\nfunction zu(){blase.hidden=true;offenBei=null;}\nfunction allesZu(ausser){document.querySelectorAll(\'.aufgabe\').forEach(a=>{if(a!==ausser){\n  a.querySelectorAll(\'.tab.an\').forEach(x=>x.classList.remove(\'an\'));a.querySelectorAll(\'.panel.an\').forEach(x=>x.classList.remove(\'an\'));}});}\ndocument.addEventListener(\'click\',ev=>{\n  const t=ev.target.closest(\'button\');\n  if(t&&t.classList.contains(\'tab\')){const auf=t.closest(\'.aufgabe\');const p=t.dataset.p;const war=t.classList.contains(\'an\');\n    const kopfVor=auf.getBoundingClientRect().top;\n    allesZu(auf);\n    auf.querySelectorAll(\'.tab\').forEach(x=>x.classList.remove(\'an\'));auf.querySelectorAll(\'.panel\').forEach(x=>x.classList.remove(\'an\'));\n    if(!war){t.classList.add(\'an\');auf.querySelector(\'.panel[data-p="\'+p+\'"]\').classList.add(\'an\');}\n    const kopfNach=auf.getBoundingClientRect().top; window.scrollBy(0,kopfNach-kopfVor);if(war)weiter(auf);   // Aufgabe bleibt, wo sie war\n    zu();return;}\n  if(t&&t.classList.contains(\'zu\')){const auf=t.closest(\'.aufgabe\');const y=t.getBoundingClientRect().top;allesZu(null);zu();const n=weiter(auf);if(n){window.scrollBy(0,n.getBoundingClientRect().top-Math.min(y,window.innerHeight*.6));}else{auf.scrollIntoView({block:\'start\'});}return;}\n  if(t&&t.classList.contains(\'tipp\')){if(offenBei===t){zu();return;}\n    blase.innerHTML=\'<button type="button" class="x" aria-label="schließen">✕</button>\'+document.getElementById(\'b\'+t.dataset.b).innerHTML;blase.hidden=false;offenBei=t;\n    const r=t.getBoundingClientRect();const bh=blase.offsetHeight;if(r.bottom>window.innerHeight-bh-8) window.scrollBy(0,r.bottom-(window.innerHeight-bh-8)+8);return;const bw=0;\n    let left=Math.min(Math.max(6,r.left+window.scrollX-bw/2+r.width/2),window.scrollX+document.documentElement.clientWidth-bw-6);\n    let top=r.bottom+window.scrollY+6; if(r.bottom+bh+6>window.innerHeight&&r.top-bh-6>0) top=r.top+window.scrollY-bh-6;\n    blase.style.left=left+\'px\';blase.style.top=top+\'px\';return;}\n  if(t&&t.classList.contains(\'x\')){zu();return;}\n  if(!ev.target.closest(\'#blase\'))zu();\n});\n'
K3_JS_ALT = '\nlet PFN=0;\ndocument.addEventListener(\'click\',ev=>{const t=ev.target.closest(\'button.punkt,tr.neu\');if(!t)return;\n  const w=t.closest(\'.weg\');w.querySelectorAll(\'tr[data-k="\'+t.dataset.k+\'"]\').forEach(x=>x.classList.toggle(\'auf\'));\n  w.querySelectorAll(\'svg.pfeilsvg\').forEach(x=>x.remove());});\ndocument.addEventListener(\'click\',ev=>{const t=ev.target.closest(\'button.pfeil\');if(!t||t.dataset.pf[0]===\'w\')return;\n  const id=t.dataset.pf,w=t.closest(\'.weg\');const mk=\'pfs\'+(++PFN);const alt=w.querySelector(\'svg.pfeilsvg[data-pf="\'+id+\'"]\');if(alt){alt.remove();return;}\n  const rechts=false,sp=rechts?\'td.r .katex\':\'td.l .katex\';\n  const nach=w.querySelector(\'tr[data-nach~="\'+id+\'"] \'+sp);const vons=[...w.querySelectorAll(\'tr[data-von~="\'+id+\'"] \'+sp)];\n  if(!nach||!vons.length)return;const wr=w.getBoundingClientRect();\n  const blatt=el=>[...el.querySelectorAll(\'.katex-html span\')].filter(x=>!x.children.length&&x.textContent.trim()!==\'\');\n  let wert=null;   // Einsetzen (#110): der Wert wandert – vom Wert in II‴ senkrecht in die Zahl der Einsetzzeile\n  if(id===\'e\'){const q=blatt(vons[0].closest(\'tr\').querySelector(\'td.r\')).pop();\n    const z=blatt(w.querySelector(\'tr[data-nach~="e"] td.l\')).find(x=>x.textContent===q.textContent);if(q&&z&&q.textContent.length<4)wert=[q,z];}\n  const P=(e,d)=>{const r=e.getBoundingClientRect();return[(rechts?r.right+d:r.left-d)-wr.left+w.scrollLeft,(r.top+r.bottom)/2-wr.top];};\n  const ns=\'http://www.w3.org/2000/svg\';const s=document.createElementNS(ns,\'svg\');s.setAttribute(\'class\',\'pfeilsvg\');s.dataset.pf=id;\n  s.setAttribute(\'width\',w.scrollWidth);s.setAttribute(\'height\',w.scrollHeight);\n  s.innerHTML=\'<defs><marker id="\'+mk+\'" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f5fbf"/></marker></defs>\';\n  const pfade=[];const mache=d=>{const p=document.createElementNS(ns,\'path\');p.setAttribute(\'class\',\'bahn\');p.setAttribute(\'d\',d);\n    p.setAttribute(\'fill\',\'none\');p.setAttribute(\'stroke\',\'#1f5fbf\');p.setAttribute(\'stroke-width\',\'2\');s.appendChild(p);pfade.push(p);};\n  if(wert){const a=wert[0].getBoundingClientRect(),b=wert[1].getBoundingClientRect();\n    const x1=(a.left+a.right)/2-wr.left+w.scrollLeft,y1=a.bottom+3-wr.top,x2=(b.left+b.right)/2-wr.left+w.scrollLeft,y2=b.top-4-wr.top,m=(y2-y1)/2;\n    mache(`M${x1} ${y1} C ${x1} ${y1+m}, ${x2} ${y2-m}, ${x2} ${y2}`);}\n  else{const [x2,y2]=P(nach,7);\n  vons.forEach(v=>{const [x1,y1]=P(v,5);const xs=[x1,x2];const xc=rechts?Math.max(...xs)+30:Math.min(...xs)-26;\n    mache(`M${x1} ${y1} C ${xc} ${y1}, ${xc} ${y2}, ${x2} ${y2}`);});}\n  w.appendChild(s);pfade.forEach(p=>{const len=p.getTotalLength();p.style.strokeDasharray=len;p.style.strokeDashoffset=len;p.getBoundingClientRect();\n    requestAnimationFrame(()=>{p.style.strokeDashoffset=0;});setTimeout(()=>p.setAttribute(\'marker-end\',\'url(#\'+mk+\')\'),900);});\n});\n'
K3_JS = '\ndocument.addEventListener(\'click\',ev=>{const t=ev.target.closest(\'button.tstufe,.stufe2\');if(!t)return;\n  t.closest(\'.panel\').querySelector(\'.stufe2\').classList.toggle(\'auf\');t.closest(\'.panel\').querySelector(\'.tstufe\').classList.toggle(\'auf\');});\n// Pfeil von Zahl zu Zahl (#167): je Anfangszeile wandert ihr letzter Wert in die erste gleiche Zahl der Zielzeile\ndocument.addEventListener(\'click\',ev=>{const t=ev.target.closest(\'button.pfeil\');if(!t||t.dataset.pf[0]!==\'w\')return;\n  const id=t.dataset.pf,w=t.closest(\'.weg\');const alt=w.querySelector(\'svg.pfeilsvg[data-pf="\'+id+\'"]\');if(alt){alt.remove();w.querySelectorAll(\'.wandert\').forEach(x=>x.classList.remove(\'wandert\'));return;}\n  const blatt=el=>[...el.querySelectorAll(\'.katex-html span\')].filter(x=>!x.children.length&&x.textContent.trim()!==\'\');\n  const ziel=w.querySelector(\'tr[data-nach~="\'+id+\'"]\');const vons=[...w.querySelectorAll(\'tr[data-von~="\'+id+\'"]\')].filter(r=>r.offsetParent);\n  if(!ziel||!vons.length)return;const zb=blatt(ziel),frei=new Set(zb),paare=[];\n  vons.forEach(v=>{const q=blatt(v.querySelector(\'td.r\')).pop();const z=q&&zb.find(x=>frei.has(x)&&x.textContent===q.textContent);\n    if(z){frei.delete(z);paare.push([q,z]);}});\n  const wr=w.getBoundingClientRect(),ns=\'http://www.w3.org/2000/svg\',s=document.createElementNS(ns,\'svg\'),mk=\'pw\'+Date.now();\n  s.setAttribute(\'class\',\'pfeilsvg\');s.dataset.pf=id;s.setAttribute(\'width\',w.scrollWidth);s.setAttribute(\'height\',w.scrollHeight);\n  s.innerHTML=\'<defs><marker id="\'+mk+\'" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f5fbf"/></marker></defs>\';\n  const pfade=[];paare.forEach(([q,z],i)=>{const a=q.getBoundingClientRect(),b=z.getBoundingClientRect();\n    const x1=(a.left+a.right)/2-wr.left+w.scrollLeft,y1=a.bottom+3-wr.top,x2=(b.left+b.right)/2-wr.left+w.scrollLeft,y2=b.top-4-wr.top;\n    const ym=(y1+y2)/2;const p=document.createElementNS(ns,\'path\');q.classList.add(\'wandert\');z.classList.add(\'wandert\');\n    p.setAttribute(\'d\',`M${x1} ${y1} C ${x1} ${ym}, ${x2} ${ym}, ${x2} ${y2}`);p.setAttribute(\'fill\',\'none\');\n    p.setAttribute(\'stroke\',\'#1f5fbf\');p.setAttribute(\'stroke-width\',\'2\');p.setAttribute(\'class\',\'bahn\');s.appendChild(p);pfade.push(p);});\n  w.appendChild(s);pfade.forEach(p=>{const len=p.getTotalLength();p.style.strokeDasharray=len;p.style.strokeDashoffset=len;p.getBoundingClientRect();\n    requestAnimationFrame(()=>{p.style.strokeDashoffset=0;});setTimeout(()=>p.setAttribute(\'marker-end\',\'url(#\'+mk+\')\'),900);});\n});\n'
K5_JS = "\ndocument.addEventListener('click',ev=>{const t=ev.target.closest('.tab,.zu');if(!t)return;\n  document.querySelectorAll('.aufgabe tr.auf').forEach(x=>x.classList.remove('auf'));\n  document.querySelectorAll('.stufe2.auf,.tstufe.auf').forEach(x=>x.classList.remove('auf'));\n  document.querySelectorAll('.aufgabe svg.pfeilsvg').forEach(x=>x.remove());\n  document.querySelectorAll('.wandert').forEach(x=>x.classList.remove('wandert'));},true);\n"
S_FELDER = ['kennung', 'nr', 'art', 'text', 'befehl_grob', 'befehl_fein', 'sicht', 'pfeil', 'markierung', 'heftseite', 'vorgabe']
S_ARTEN = {'cas', 'kopf', 'antwort', 'alternative', 'gegeben', 'gesucht', 'skizze', 'zwischen', 'titel', 'tipp-tiefe', 'tipp-einstieg', 'zeile', 'ergebnis'}
S_SICHT = {'tipp', 'sichtbar', 'hinter'}
S_VORGABE = {'keine', 'diagramm', 'tabelle', 'bild'}
B_KATEX = KATEX
S_MAKRO = {'\\neu{': '\\textcolor{#1f5fbf}{', '\\xg{': '\\overline{', '\\zg{': '\\widetilde{'}
S_REL = re.compile('(?<![\\\\{])=|\\\\approx|\\\\neq|(?<!\\\\)>|(?<!\\\\)<|\\\\leq|\\\\geq|\\\\mathrel', 32)
H_PUNKTE = '{}\\mathrel{\\mathrlap{\\hspace{0.25em}\\vdots}\\phantom{=}}'
I_tex_uni = lambda lab: B_tex_uni(lab.replace('\\gamma', 'γ'))
DS_REL = re.compile('=|\\\\approx|\\\\neq|\\\\leq?(?![a-zA-Z])|\\\\geq?(?![a-zA-Z])|<|>', 32)

def main():
    global SKIZZEN
    ap = argparse.ArgumentParser()
    ap.add_argument('tabelle')
    ap.add_argument('--skizzen', default='')
    ap.add_argument('--titel', required=True)
    ap.add_argument('--aus', required=True)
    a = ap.parse_args()
    SKIZZEN = a.skizzen
    s, n = seite(a.titel, lies(a.tabelle))
    open(a.aus, 'w', encoding='utf-8').write(s)
    print(a.aus, len(s) // 1024, 'KB;', n, 'Teilaufgaben')

def seite(titel, zeilen):
    titelz, folge, je = S_teilaufgaben(zeilen)
    M = B_Mathe()
    H_KID[0] = 0
    blasen = []
    teile, auf_alt = ([f'<h1>Lösungen · {html.escape(titel)}</h1>'], None)
    for k in folge:
        rows = je[k]
        m = KENN.fullmatch(k)
        K, auf, buch = (m.group(1), m.group(2), m.group(3))
        kp = [d for d in rows if d['art'] == 'kopf']
        if len(kp) != 1:
            halt(f'{k}: {len(kp)} Kopfzeilen')
        kp = kp[0]
        stamm = f'{K}-{auf}'
        if auf != auf_alt:
            if auf_alt is not None:
                teile.append('</section>')
            teile.append('<section>' + (f'<h2>{html.escape(titelz[stamm])}</h2>' if stamm in titelz else ''))
            auf_alt = auf
        ein = [d['text'] for d in rows if d['art'] == 'tipp-einstieg']
        tief = [S_mach(d['text']) for d in rows if d['art'] == 'tipp-tiefe']
        erg = [d for d in rows if d['art'] == 'ergebnis']
        tsk = [skizze(d['text']) for d in rows if d['art'] == 'skizze' and d['sicht'] == 'tipp']
        wz = [d for d in rows if d['art'] not in ('kopf', 'tipp-einstieg', 'tipp-tiefe', 'ergebnis') and (not (d['art'] == 'skizze' and d['sicht'] == 'tipp'))]
        if not ein:
            halt(f'{k}: kein Tipp')
        if not erg:
            halt(f'{k}: kein Ergebnis')
        if not wz:
            halt(f'{k}: kein Lösungsweg')
        if (kp['vorgabe'] != 'keine' or tsk) and (not any((d['art'] == 'skizze' and d['sicht'] == 'sichtbar' for d in rows))):
            halt(f"{k}: Blatt gibt {kp['vorgabe']} vor – Lösungsweg ohne Skizze (das Gegebene steht beim Weg)")
        einstieg = '<br>'.join(('- ' + e.lstrip('- ') for e in ein)) if len(ein) > 1 else ein[0]
        tiefe = '\\begin{array}{l}' + '\\\\[8pt]'.join(tief) + '\\end{array}' if len(tief) > 1 else tief[0] if tief else None
        tipp = K4_tipp_html(M, tsk[0] if tsk else '', einstieg, tiefe)
        ergebnis = ''.join((f"""<div class="erg">{skizze(d['text'])}</div>""" if d['text'].endswith('.svg') else f"""<div class="erg">{M.text(d['text'])}</div>""" for d in erg))
        w = S_weg(wz, k)
        pf = ' mitpfeil' if any((z.get('bz') for z in w)) else ''
        wegh = f'<div class="weg{pf}"><table><tbody>{K4_block(M, w, blasen)}</tbody></table></div><button type="button" class="zu" aria-label="zuklappen">✕</button>'
        name = f'{auf}{buch})' if buch else f'{auf}.'
        teile.append(f"""<div class="aufgabe" id="a{auf}{buch}"><p class="stellung"><b>{name}</b> {M.text(kp['text'])}</p><div class="knoepfe"><button type="button" class="tab" data-p="p">Tipp</button><button type="button" class="tab" data-p="e">Ergebnis</button><button type="button" class="tab" data-p="w">Lösungsweg</button></div><div class="panel" data-p="p">{tipp}</div><div class="panel" data-p="e">{ergebnis}</div><div class="panel" data-p="w">{wegh}</div></div>""")
    teile.append('</section>')
    vorlagen = ''.join((f'<template id="b{i}">{b}</template>' for i, b in enumerate(blasen)))
    rumpf = M.fertig('\n'.join(teile) + vorlagen)
    if 'katex-error' in rumpf:
        halt('KaTeX-Fehler: ' + re.search('katex-error[^>]*title="([^"]*)', rumpf).group(1)[:200])
    return (f'<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Lösungen {html.escape(titel)}</title><style>{B_katex_css()}</style><style>{B_CSS}{F_CSS}{H_CSS}{I_CSS}{K2_CSS}{K3_CSS}{K4_CSS}{K5_CSS}{S_CSS}{CSS}</style></head><body><main>\n{rumpf}\n</main><div id="blase" role="dialog" hidden></div><script>{K3_JSH}{K3_JS_ALT}{K3_JS}{K5_JS}</script></body></html>\n', len(folge))

def lies(pfad):
    r = list(csv.reader(open(pfad, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    if r[0] != S_FELDER:
        halt(f'Kopfzeile {r[0]} statt {S_FELDER}')
    zeilen, nr = ([], {})
    for k, z in enumerate(r[1:], 2):
        if not z:
            continue
        if len(z) != len(S_FELDER):
            halt(f'Zeile {k}: {len(z)} Felder')
        d = dict(zip(S_FELDER, z))
        if d['art'] not in S_ARTEN:
            halt(f"Zeile {k}: Art {d['art']!r}")
        if d['sicht'] not in S_SICHT:
            halt(f"Zeile {k}: sicht {d['sicht']!r}")
        if not KENN.fullmatch(d['kennung']):
            halt(f"Zeile {k}: Kennung {d['kennung']} (Form H7A-3, H7A-12a)")
        nr[d['kennung']] = nr.get(d['kennung'], 0) + 1
        if int(d['nr']) != nr[d['kennung']]:
            halt(f"Zeile {k}: Nr {d['nr']} statt {nr[d['kennung']]}")
        if d['text'].count('$') % 2:
            halt(f'Zeile {k}: $ ungepaart')
        if d['art'] == 'kopf' and d['vorgabe'] not in S_VORGABE:
            halt(f"Zeile {k}: vorgabe {d['vorgabe']!r}")
        if d['art'] != 'kopf' and d['vorgabe']:
            halt(f'Zeile {k}: vorgabe nur in der kopf-Zeile')
        d['marken'] = set(filter(None, d['markierung'].split(',')))
        d['zeile'] = k
        zeilen.append(d)
    return zeilen

def S_teilaufgaben(zeilen):
    titel, folge, je = ({}, [], {})
    for d in zeilen:
        k = d['kennung']
        if d['art'] == 'titel':
            titel[k] = d['text']
            continue
        if k not in je:
            je[k] = []
            folge.append(k)
        je[k].append(d)
    return (titel, folge, je)

class B_Mathe:

    def __init__(self):
        self.liste = []

    def m(self, tex, display=False):
        self.liste.append((tex, display))
        return f'\x00{len(self.liste) - 1}\x00'

    def text(self, s):
        teile = re.split('(\\$[^$]*\\$)', s or '')
        out = []
        for p in teile:
            if p.startswith('$') and p.endswith('$') and (len(p) > 1):
                out.append(self.m(p[1:-1]))
            else:
                p = p.replace('\\,', '\u202f').replace('\\%', '%').replace('\\enspace', ' ')
                p = re.sub('(\\d) (m|cm|€|%)(?![a-zäöü])', '\\1\u202f\\2', p)
                out.append(html.escape(p))
        return ''.join(out)

    def fertig(self, seite):
        js = "const k=require(%s);let d='';process.stdin.on('data',c=>d+=c);process.stdin.on('end',()=>{const l=JSON.parse(d);console.log(JSON.stringify(l.map(([t,disp])=>k.renderToString(t,{displayMode:disp,strict:false,throwOnError:true}))));});" % json.dumps(B_KATEX)
        r = subprocess.run(['node', '-e', js], input=json.dumps(self.liste), capture_output=True, text=True)
        if r.returncode:
            raise SystemExit('HALT KaTeX: ' + r.stderr[-800:])
        aus = json.loads(r.stdout)
        return re.sub('\x00(\\d+)\x00', lambda m: aus[int(m.group(1))], seite)

def halt(t):
    sys.exit('HALT loesungsseite: ' + t)

def S_mach(t):
    for a, b in S_MAKRO.items():
        t = t.replace(a, b)
    return t

def skizze(datei):
    p = os.path.join(SKIZZEN, os.path.basename(datei))
    if not os.path.isfile(p):
        halt(f'Skizze {datei} fehlt in {SKIZZEN}')
    return open(p, encoding='utf-8').read()

def K4_tipp_html(M, sk, ein, tiefe):
    if '<br>' in ein:
        punkte = ''.join((f"<li>{M.text(p.lstrip('- '))}</li>" for p in ein.split('<br>')))
        s = f"""<div class="tippinhalt">{(f'<div>{sk}</div>' if sk else '')}<ul class="tpunkte">{punkte}</ul></div>"""
        if tiefe:
            s += f"""<button type="button" class="tstufe" aria-label="mehr zeigen">{M.m('{}\\cdots{}')}</button><div class="stufe2">{M.m(tiefe)}</div>"""
        return s
    return K3_tipp_html(M, sk, ein, tiefe)

def S_weg(rows, kenn):
    w, gabeln, erstes_geg, i = ([], [], True, 0)
    while i < len(rows):
        d = rows[i]
        a = d['art']
        t = d['text']
        if a == 'skizze':
            w.append(K2_SK(skizze(t), d['befehl_grob'] or 'Skizze'))
        elif a == 'gegeben':
            w.append({'gk': 'Gegeben' if erstes_geg else '', 't': t})
            erstes_geg = False
        elif a == 'gesucht':
            w.append({'gk': 'Gesucht', 't': t})
        elif a == 'antwort':
            w.append({'antw': t})
        elif a == 'cas':
            w.append({'t': 'CAS: ' + t})
        elif a == 'zeile' and 'text' in d['marken']:
            w.append({'t': t})
        elif a == 'zeile':
            j = i + 1
            zw = []
            while j < len(rows) and rows[j]['art'] == 'zwischen':
                zw.append(rows[j])
                j += 1
            alt = []
            while j < len(rows) and rows[j]['art'] == 'alternative':
                alt.append(rows[j])
                j += 1
            ende, pf, g = ('ende' in d['marken'], S_pfeil(d), S_mach(t))
            if S_relationen(g) > 2:
                halt(f"{kenn} Zeile {d['zeile']}: mehr als zwei Relationen sichtbar")
            for z in zw:
                if S_relationen(S_mach(z['text'])) > 1 and '\\cdots' in g:
                    halt(f"{kenn} Zeile {z['zeile']}: aufgeklappt mehr als eine Relation")
            if zw and '\\cdots' in g:
                vor, rel = g.split('\\cdots', 1)
                links = vor.strip().rstrip('=').strip()
                voll = [S_mach(x['text']) for x in zw]
                if links and voll[0].startswith('{}'):
                    voll[0] = links + ' ' + voll[0][2:].lstrip()
                z = K2_KZ(links, rel.strip(), voll, end=ende, von=pf.get('von', ''))
            elif zw:
                grob = d['befehl_grob'] or '\\cdots'
                z = K4_BK(g, grob, d['befehl_fein'] or d['befehl_grob'], [H_L('', S_mach(x['text']), x['befehl_grob']) for x in zw], end=ende)
                z.update(pf)
            else:
                z = H_L('', g, d['befehl_grob'], end=ende, **pf)
            if alt:
                if z.get('kz2') or z.get('bk'):
                    halt(f'{kenn}: Alternative an Pünktchen- oder Befehlszeile')
                if 'name' not in alt[0]['marken']:
                    halt(f"{kenn} Zeile {alt[0]['zeile']}: Alternative ohne Namen (erste Zeile markierung name)")
                if any(('name' in x['marken'] for x in alt[1:])):
                    halt(f'{kenn}: zwei Namen in einer Alternative')
                z['altname'], alt = (alt[0]['text'], alt[1:])
                if not alt:
                    halt(f'{kenn}: Alternative ohne Schritte')
                z['alt'] = [H_L('', S_mach(x['text']), x['befehl_grob'], links='text' in x['marken']) for x in alt]
                gabeln.append(len(w))
            w.append(z)
            i = j
            continue
        else:
            halt(f"{kenn} Zeile {d['zeile']}: Art {a} im Weg")
        i += 1
    for g in gabeln:
        e = next((k for k in range(g, len(w)) if w[k].get('end')), None)
        if e is None:
            halt(f'{kenn}: Alternative ohne Ende-Zeile')
        if any((w[k].get('bk') for k in range(g, e + 1))):
            halt(f'{kenn}: Befehlszeile im Bereich der Alternative')
        w[g]['bis'] = e - g + 1
    ids = {}
    for z in w:
        for r in ('von', 'nach', 'bz'):
            if z.get(r):
                ids.setdefault(z[r], set()).add(r)
    for k, rs in ids.items():
        if not {'von', 'nach'} <= rs:
            halt(f'{kenn}: Pfeil {k} ohne Anfang oder Ziel')
    return w

def K4_block(M, zl, blasen):
    teile, rest = ([], [])
    for z in zl:
        if z.get('bk'):
            if rest:
                teile.append(K3_block(M, rest, blasen))
                rest = []
            teile.append(''.join(K4_bk_zeilen(M, z, blasen)))
        else:
            rest.append(z)
    if rest:
        teile.append(K3_block(M, rest, blasen))
    return ''.join(teile)

def B_katex_css():
    css = open(os.path.join(B_KATEX, 'dist', 'katex.min.css'), encoding='utf-8').read()

    def ersetze(m):
        name = m.group(1)
        daten_ = base64.b64encode(open(os.path.join(B_KATEX, 'dist', 'fonts', name + '.woff2'), 'rb').read()).decode()
        return f'src:url(data:font/woff2;base64,{daten_}) format("woff2")'
    return re.sub('src:url\\(fonts/([A-Za-z0-9_-]+)\\.woff2\\) format\\(\\"woff2\\"\\)(?:,url\\([^)]*\\) format\\(\\"[a-z]+\\"\\))*', ersetze, css)

def K3_tipp_html(M, sk, einstieg, tiefe):
    s = f"""<div class="tippinhalt">{(f'<div>{sk}</div>' if sk else '')}<div class="einstieg">{M.text(einstieg)}</div></div>"""
    if tiefe:
        s += f"""<button type="button" class="tstufe" aria-label="mehr zeigen">{M.m('{}\\cdots{}')}</button><div class="stufe2">{M.m(tiefe)}</div>"""
    return s

def K2_SK(svg_html, label='Gegeben'):
    return {'roh': K2_weg_kopie(svg_html), 'gk': label}

def S_pfeil(d):
    out = {}
    for teil in d['pfeil'].split(';'):
        if teil.strip():
            art, kenn = teil.split()
            out[{'von': 'von', 'nach': 'nach', 'befehl': 'bz'}[art]] = kenn
    return out

def S_relationen(g):
    return len(S_REL.findall(g.replace('\\left', '').replace('\\right', '')))

def K2_KZ(links, rel, voll, end=False, von=''):
    return {'kz2': True, 'links': links, 'rel': rel, 'voll': voll, 'end': end, 'von': von}

def K4_BK(g, grob, fein, ein, end=False):
    z = H_L('', g, grob, fein=fein, ein=ein, end=end)
    z['bk'] = True
    return z

def H_L(k, g, b='', end=False, ein=None, fein=None, tipp=None, nr=None, von='', nach='', kz=None, bz=None, links=False):
    return dict(k=k, g=g, b=b, end=end, ein=ein or [], fein=fein, tipp=tipp, nr=nr, von=von, nach=nach, kz=kz, bz=bz, links=links)

def K3_block(M, zl, blasen):
    out, warte, eingerueckt = ([], {}, False)
    for i, z in enumerate(zl):
        if bool(z.get('einr')) != eingerueckt:
            eingerueckt = not eingerueckt
            out.append('</tbody></table><table class="einr"><tbody>' if eingerueckt else '</tbody></table><table><tbody>')
        if z.get('zname'):
            out.append(f"""<tr class="zname"><td colspan="4">{M.text(z['zname'])}</td></tr>""")
        elif z.get('antw'):
            out.append(f"""<tr class="antw"><td colspan="4">{M.text(z['antw'])}</td></tr>""")
        elif z.get('roh') is not None:
            lab = f"{z['gk']}:" if z['gk'] else ''
            out.append(f"""<tr class="gg"><td class="r t sk" colspan="4"><div class="sklab">{lab}</div><div class="skizzeweg">{z['roh']}</div></td></tr>""")
        elif z.get('kz2'):
            rows = K2_kz2_zeilen(M, z, blasen)
            out += rows
        else:
            S__zeile_mit_name(M, z, i, zl, blasen, out, warte)
        if i in warte:
            out += warte.pop(i)
    assert not warte
    return ''.join(out)

def K4_bk_zeilen(M, z, blasen):
    H_KID[0] += 1
    kid = H_KID[0]
    row = H_zeile(M, z, blasen, kid=kid)
    row = re.sub('<td class="b">(.*)</td></tr>$', lambda m: f'<td class="b"><button type="button" class="punkt befk" data-k="{kid}" aria-label="Zwischenschritte">{m.group(1)}</button></td></tr>', row, flags=re.S)
    return [row] + [H_zeile(M, e, blasen, kette=True, neu=True, kid=kid) for e in z['ein']]

def K2_weg_kopie(svg_html):
    return svg_html.replace('id="k2m', 'id="k2w').replace('url(#k2m', 'url(#k2w')

def K2_kz2_zeilen(M, z, blasen):
    H_KID[0] += 1
    kid = H_KID[0]
    rechts = f'''{M.m('{}=')}<button type="button" class="punkt" data-k="{kid}" aria-label="Rechnung zeigen">{M.m('{}\\cdots{}')}</button>{M.m('{}' + z['rel'])}'''
    endk = ' end' if z['end'] else ''
    if z['end']:
        rechts = f'<span class="endu">{rechts}</span>'
    at = f' class="kurz" data-k="{kid}"' + (f''' data-von="{z['von']}"''' if z['von'] else '')
    out = [f"""<tr{at}><td class="e"></td><td class="l">{M.m(z['links'] or '{}')}</td><td class="r{endk}">{rechts}</td><td class="b"></td></tr>"""]
    for j, g in enumerate(z['voll']):
        letzte = j == len(z['voll']) - 1
        out.append(H_zeile(M, H_L('', g, end=z['end'] and letzte), blasen, kette=True, neu=True, kid=kid))
    return out

def S__zeile_mit_name(M, z, i, zl, blasen, out, warte):
    I__zeile(M, z, i, zl, blasen, out, warte)
    if z.get('alt') and z.get('altname'):
        k = i + z['bis'] - 1
        warte[k][0] = warte[k][0].replace('<td colspan="4">Alternative</td>', f"""<td colspan="4">Alternative: {M.text(z['altname'])}</td>""", 1)
        if 'Alternative: ' not in warte[k][0]:
            halt('Name der Alternative nicht gesetzt')

def H_zeile(M, z, blasen, punkte=None, kette=False, neu=False, kid=None):
    if z.get('trenn'):
        return '<tr class="trenn"><td colspan="4"></td></tr>'
    if 'gk' in z:
        lab = f"{html.escape(z['gk'])}:" if z['gk'] else ''
        inh = f"""<div class="fest figz">{B_svg(z['fig'])}</div>""" if 'fig' in z else M.text(z['t'])
        return f'<tr class="gg"><td class="e">{lab}</td><td class="r t" colspan="3">{inh}</td></tr>'
    if 't' in z:
        return f"""<tr><td colspan="4"><div class="fest txt">{M.text(z['t'])}</div></td></tr>"""
    k = M.text(z['k']) + ':' if z.get('k') else ''
    if z.get('kz') and (not kette):
        k = f'''<button type="button" class="pfeil" data-pf="{z['kz']}">{k}</button>'''
    tb = None
    if z.get('tipp') and (not kette):
        tb = H_neue_blase(blasen, f"""<div class="rahmen">{M.m(z['tipp'])}</div>""")

    def knopf(inh):
        return f'<button type="button" class="tipp" data-b="{tb}">{inh}</button>' if tb is not None else inh
    lr = DS_teile_an_relation(z['g'])
    endk = ' end' if z.get('end') else ''
    if z.get('links'):
        return f"""<tr><td class="r{endk} links" colspan="4">{M.m(z['g'])}</td></tr>"""
    if not lr:
        mitte = f"""<td class="r{endk} links" colspan="2">{M.m(z['g'])}</td>"""
    else:
        links, rechts = (lr[0], lr[1])
        if punkte is not None:
            rel = rechts[2:].lstrip()
            assert rel.startswith('='), rechts
            rechts_html = f'<button type="button" class="tipp punkt" data-b="{punkte}" aria-label="alle Schritte">{M.m(H_PUNKTE)}</button>{M.m(rel[1:])}'
            if z.get('end'):
                rechts_html = f'<span class="endu">{rechts_html}</span>'
        else:
            rechts_html = M.m(rechts)
        mitte = f"""<td class="l">{knopf(M.m(links or '{}'))}</td><td class="r{endk}">{knopf(rechts_html)}</td>"""
    b = H_bef(M, z['fein'] if kette and z.get('fein') is not None else z.get('b'))
    if z.get('bz') and b and (not kette):
        b = f'''<button type="button" class="pfeil" data-pf="{z['bz']}">{b}</button>'''
    if kid is not None and z.get('fein') is not None:
        b = f"""<span class="grob">{b}</span><span class="fein">{H_bef(M, z['fein'])}</span>"""
    if tb is not None:
        b += (' ' if b else '') + f'<button type="button" class="tipp nrk" data-b="{tb}">Definition</button>'
    if z.get('nr') and (not kette):
        nb = H_neue_blase(blasen, f"""<b>Nebenrechnung</b><div class="rahmen">{M.m(z['nr'])}</div>""")
        b += (' ' if b else '') + f'<button type="button" class="tipp nrk" data-b="{nb}">Neben&shy;rechnung</button>'
    at = (f' class="neu"' if neu else '') + (f' data-k="{kid}"' if kid is not None else '')
    if not kette:
        at += (f''' data-von="{z['von']}"''' if z.get('von') else '') + (f''' data-nach="{z['nach']}"''' if z.get('nach') else '')
    return f'<tr{at}><td class="e">{k}</td>{mitte}<td class="b">{b}</td></tr>'

def I__zeile(M, z, i, zl, blasen, out, warte):
    if True:
        if 'g' in z and z.get('kurz'):
            H_KID[0] += 1
            kid = H_KID[0]
            out.append(I_kurz_zeile(M, z, kid))
            voll = dict(z)
            voll.pop('kurz')
            voll['b'] = ''
            out.append(H_zeile(M, voll, blasen, kette=True, neu=True, kid=kid))
        elif 'g' in z and z.get('alt'):
            H_KID[0] += 1
            kid = H_KID[0]
            row = H_zeile(M, z, blasen)
            knopf = f'<button type="button" class="punkt altb" data-k="{kid}">Alter&shy;native</button>'
            row = row[:row.rindex('</td></tr>')] + knopf + '</td></tr>'
            out.append(row)
            warte[i + z['bis'] - 1] = [f'<tr class="neu alt altkopf" data-k="{kid}"><td colspan="4">Alternative</td></tr>'] + [I__altzeile(M, e, blasen, kid) for e in z['alt']]
        elif 'g' in z and z.get('ein') and (i + 1 < len(zl)):
            H_KID[0] += 1
            kid = H_KID[0]
            out.append(H_zeile(M, z, blasen, kid=kid))
            out.append(f'<tr class="pkt" data-k="{kid}"><td class="e"></td><td class="l"></td><td class="r"><button type="button" class="punkt" data-k="{kid}" aria-label="Zwischenschritte zeigen">{M.m(H_PUNKTE)}</button></td><td class="b"></td></tr>')
            out += [H_zeile(M, e, blasen, kette=True, neu=True, kid=kid) for e in z['ein']]
        else:
            out.append(H_zeile(M, z, blasen))

def B_svg(f, px=38):
    el = I__fe(f)
    xs = [p[0] for l in el['linien'] for p in l]
    ys = [p[1] for l in el['linien'] for p in l]
    xs += [t[0][0] for t in el['text']]
    ys += [t[0][1] for t in el['text']]
    rand = 1.3
    x0, x1, y0, y1 = (min(xs) - rand, max(xs) + rand + 1.2, min(ys) - 0.6, max(ys) + 0.6)

    def X(x):
        return (x - x0) * px

    def Y(y):
        return (y1 - y) * px
    w, h = ((x1 - x0) * px, (y1 - y0) * px)
    t = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" class="fig" role="img">']
    (a, b), (_, c), _ = el['linien']
    t.append(f'<polygon points="{X(a[0]):.1f},{Y(a[1]):.1f} {X(b[0]):.1f},{Y(b[1]):.1f} {X(c[0]):.1f},{Y(c[1]):.1f}" fill="none" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/>')
    for Q, r, u1, u2 in el['boegen']:
        p1 = (Q[0] + r * u1[0], Q[1] + r * u1[1])
        p2 = (Q[0] + r * u2[0], Q[1] + r * u2[1])
        kreuz = u1[0] * u2[1] - u1[1] * u2[0]
        sweep = 0 if kreuz > 0 else 1
        t.append(f'<path d="M{X(p1[0]):.1f},{Y(p1[1]):.1f} A{r * px:.1f},{r * px:.1f} 0 0 {sweep} {X(p2[0]):.1f},{Y(p2[1]):.1f}" fill="none" stroke="#000" stroke-width="1"/>')
    for p in el['punkte']:
        t.append(f'<circle cx="{X(p[0]):.1f}" cy="{Y(p[1]):.1f}" r="1.6"/>')
    anker = {'c': 'middle', 'w': 'start', 'e': 'end', 's': 'middle', 'n': 'middle'}
    for (x, y), lab, an in el['text']:
        dy = {'c': 5, 'w': 5, 'e': 5, 's': -2, 'n': 13}[an]
        ov = re.match('\\\\overline\\{([^{}]*)\\}(.*)', lab)
        inhalt = f'<tspan text-decoration="overline">{html.escape(ov.group(1))}</tspan>{html.escape(I_tex_uni(ov.group(2)))}' if ov else html.escape(I_tex_uni(lab))
        kursiv = ' font-style="italic"' if re.fullmatch('[a-zA-Z]|\\\\alpha|\\\\beta', lab) else ''
        t.append(f'<text x="{X(x):.1f}" y="{Y(y) + dy:.1f}" text-anchor="{anker[an]}" font-size="15"{kursiv}>{inhalt}</text>')
    t.append('</svg>')
    return ''.join(t)

def H_neue_blase(blasen, inhalt):
    blasen.append(inhalt)
    return len(blasen) - 1

def DS_teile_an_relation(g):
    tiefe = 0
    i = 0
    while i < len(g):
        c = g[i]
        if c == '{':
            tiefe += 1
        elif c == '}':
            tiefe -= 1
        elif tiefe == 0:
            m = DS_REL.match(g, i)
            if m:
                return (g[:i].strip(), '{}' + g[i:].strip())
        i += 1
    return None

def H_bef(M, b):
    if not b:
        return ''
    if '\\' in b and '$' not in b:
        b = '$' + b + '$'
    return '| ' + M.text(DS_befehl_tex(b))

def I_kurz_zeile(M, z, kid):
    links, rel = z['kurz']
    endk = ' end' if z.get('end') else ''
    rechts = f'''{M.m('{}=')}<button type="button" class="punkt" data-k="{kid}" aria-label="ganze Zeile zeigen">{M.m('{}\\cdots{}')}</button>{M.m('{}' + rel)}'''
    if z.get('end'):
        rechts = f'<span class="endu">{rechts}</span>'
    b = H_bef(M, z.get('b'))
    if z.get('bz') and b:
        b = f'''<button type="button" class="pfeil" data-pf="{z['bz']}">{b}</button>'''
    at = f' class="kurz" data-k="{kid}"' + (f''' data-von="{z['von']}"''' if z.get('von') else '')
    at += f''' data-nach="{z['nach']}"''' if z.get('nach') else ''
    return f'<tr{at}><td class="e"></td><td class="l">{M.m(links)}</td><td class="r{endk}">{rechts}</td><td class="b">{b}</td></tr>'

def I__altzeile(M, e, blasen, kid):
    if e.get('links'):
        return f'''<tr class="neu alt" data-k="{kid}"><td class="r links" colspan="4">{M.m(e['g'])}</td></tr>'''
    return H_zeile(M, e, blasen, kette=True, neu=True, kid=kid).replace('<tr class="neu"', '<tr class="neu alt"', 1)

def I__fe(f):
    if f.get('rechts'):
        return B_figur_elemente(f)
    g = dict(f)
    g['rechts'] = list(f['punkte'])[0]
    el = B_figur_elemente(g)
    el['boegen'] = el['boegen'][1:]
    el['punkte'] = el['punkte'][1:]
    return el

def DS_befehl_tex(b):
    if '$' not in b and (not DS_woerter(b)):
        b = '$' + b + '$'
    return b

def B_figur_elemente(f):
    P, S = B_geo(f)
    namen = list(P)
    el = {'linien': [(P[namen[0]], P[namen[1]]), (P[namen[1]], P[namen[2]]), (P[namen[2]], P[namen[0]])], 'boegen': [], 'punkte': [], 'text': []}

    def nachbarn(p):
        return [P[q] for q in namen if q != p]
    R = P[f['rechts']]
    for p, r in [(f['rechts'], 0.42)]:
        u = [B_einheit(q[0] - R[0], q[1] - R[1]) for q in nachbarn(p)]
        el['boegen'].append((R, r, u[0], u[1]))
        m = B_einheit(u[0][0] + u[1][0], u[0][1] + u[1][1])
        el['punkte'].append((R[0] + 0.2 * m[0], R[1] + 0.2 * m[1]))
    for p, lab in f['winkel']:
        Q = P[p]
        u = [B_einheit(q[0] - Q[0], q[1] - Q[1]) for q in nachbarn(p)]
        el['boegen'].append((Q, 0.75, u[0], u[1]))
        m = B_einheit(u[0][0] + u[1][0], u[0][1] + u[1][1])
        halb = math.acos(max(-1, min(1, u[0][0] * u[1][0] + u[0][1] * u[1][1]))) / 2
        kurz = min((math.dist(Q, q) for q in nachbarn(p)))
        r = min(max(1.18, 0.32 / math.sin(halb)), 0.62 * kurz)
        el['text'].append(((Q[0] + r * m[0], Q[1] + r * m[1]), lab, 'c'))
    for a, b, lab, _ in f['seiten']:
        A, B = (P[a], P[b])
        mx, my = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
        nx, ny = B_einheit(-(B[1] - A[1]), B[0] - A[0])
        if (mx - S[0]) * nx + (my - S[1]) * ny < 0:
            nx, ny = (-nx, -ny)
        anker = 'w' if nx > 0.5 else 'e' if nx < -0.5 else 's' if ny > 0 else 'n'
        el['text'].append(((mx + 0.12 * nx, my + 0.12 * ny), lab, anker))
    if f.get('namen'):
        for k, Q in P.items():
            nx, ny = B_einheit(Q[0] - S[0], Q[1] - S[1])
            el['text'].append(((Q[0] + 0.28 * nx, Q[1] + 0.28 * ny), k, 'c'))
    return el

def B_tex_uni(lab):
    s = lab
    for a, b in [('\\alpha', 'α'), ('\\beta', 'β'), ('^\\circ', '°'), ('{,}', ','), ('\\,', '\u202f'), ('\\ ', ' ')]:
        s = s.replace(a, b)
    s = re.sub('\\\\(?:mathrm|text)\\{([^{}]*)\\}', '\\1', s)
    return s

def DS_woerter(s):
    return re.findall('[A-Za-zÄÖÜäöüß]{2,}', re.sub('\\$[^$]*\\$|\\\\[A-Za-z]+', ' ', s or ''))

def B_geo(f):
    P = {k: tuple(v) for k, v in f['punkte'].items()}
    sx = sum((p[0] for p in P.values())) / 3
    sy = sum((p[1] for p in P.values())) / 3
    return (P, (sx, sy))

def B_einheit(dx, dy):
    l = math.hypot(dx, dy)
    return (dx / l, dy / l)

if __name__ == '__main__':
    main()
