// Lavie davetiye çizici: vitrin, canlı davetiye ve önizleme aynı kodu kullanır.
(function () {
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const LEAF = `<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><path d="M10 10 Q90 60 170 170" fill="none" stroke="currentColor" stroke-width="1.6"/><g fill="currentColor" opacity=".5">${[.14,.28,.42,.56,.7,.84].map((t,i)=>{const x=10+160*t,y=10+160*t*t*.9+60*t*(1-t);return `<ellipse cx="${x+13}" cy="${y-9}" rx="13" ry="5" transform="rotate(${-30-i*4} ${x+13} ${y-9})"/><ellipse cx="${x-8}" cy="${y+13}" rx="13" ry="5" transform="rotate(${60+i*4} ${x-8} ${y+13})"/>`}).join("")}</g></svg>`;
  const TILE = `url("data:image/svg+xml,${encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="#2a4c9a"/><circle cx="20" cy="20" r="11" fill="none" stroke="#fbfaf6" stroke-width="2"/><path d="M20 4 L24 16 L36 20 L24 24 L20 36 L16 24 L4 20 L16 16Z" fill="#fbfaf6"/><circle cx="20" cy="20" r="3" fill="#2a4c9a"/><circle cx="0" cy="0" r="5" fill="#fbfaf6"/><circle cx="40" cy="0" r="5" fill="#fbfaf6"/><circle cx="0" cy="40" r="5" fill="#fbfaf6"/><circle cx="40" cy="40" r="5" fill="#fbfaf6"/></svg>')}")`;
  // Yeni tatlı tasarımların süsleri
  const DAISY = `<svg viewBox="0 0 40 40"><g fill="#fffdf6" stroke="#eadfc4" stroke-width=".5">${Array.from({length:14},(_,i)=>`<ellipse cx="20" cy="9.5" rx="3.1" ry="8.5" transform="rotate(${i*360/14} 20 20)"/>`).join("")}</g><circle cx="20" cy="20" r="5" fill="#f2c14e"/><circle cx="20" cy="20" r="5" fill="none" stroke="#e0a935" stroke-width=".8"/></svg>`;
  const LEAFLET = `<svg viewBox="0 0 40 20"><path d="M2 10 Q20 -4 38 10 Q20 24 2 10Z" fill="#9fb67a"/><path d="M4 10 H36" stroke="#7f9a5c" stroke-width=".8"/></svg>`;
  const papatyalar = () => [[-6,-4,30,-10],[18,6,18,20],[4,22,14,0],[30,-2,10,40],[74,150,30,170],[62,164,18,150],[86,140,14,190],[60,150,10,200],[8,70,7,0],[86,60,8,0],[16,120,6,0],[82,100,6,0]]
    .map(([x,y,w,r])=>`<div class="deco dz" style="left:${x}cqw;top:${y}cqw;width:${w}cqw;transform:rotate(${r}deg)">${DAISY}</div>`).join("")
    + [[14,24,14,30],[-2,22,12,-20],[70,148,14,200],[86,156,12,150]].map(([x,y,w,r])=>`<div class="deco lf" style="left:${x}cqw;top:${y}cqw;width:${w}cqw;transform:rotate(${r}deg)">${LEAFLET}</div>`).join("");
  const SPRIG = `<svg viewBox="0 0 40 200"><path d="M20 200 Q22 110 20 14" stroke="#7d8f69" stroke-width="1.6" fill="none"/>${Array.from({length:16},(_,i)=>{const y=18+i*6.2,s=i%2?1:-1,c=["#9b84c6","#b6a1dc","#8670b8","#c8b8e8"][i%4];return `<ellipse cx="${20+s*4.2}" cy="${y}" rx="3.6" ry="5.6" fill="${c}" transform="rotate(${s*28} ${20+s*4.2} ${y})"/>`}).join("")}<ellipse cx="20" cy="14" rx="3" ry="5" fill="#b6a1dc"/></svg>`;
  const buket = (x,y,r,sc) => `<div class="deco lv" style="left:${x}cqw;top:${y}cqw;transform:rotate(${r}deg) scale(${sc})">${[-18,0,18].map(a=>`<div style="transform:rotate(${a}deg)">${SPRIG}</div>`).join("")}<i class="kurdele"></i></div>`;
  const BLOSSOM = c => `<svg viewBox="0 0 40 40">${Array.from({length:5},(_,i)=>`<ellipse cx="20" cy="10.5" rx="7.4" ry="9.5" fill="${c}" transform="rotate(${i*72} 20 20)"/>`).join("")}<circle cx="20" cy="20" r="4" fill="#fff4e6"/>${Array.from({length:7},(_,i)=>`<circle cx="${20+6.5*Math.cos(i*0.9)}" cy="${20+6.5*Math.sin(i*0.9)}" r="1" fill="#d9825f"/>`).join("")}</svg>`;
  const dal = (x,y,r,sc) => `<div class="deco dal" style="left:${x}cqw;top:${y}cqw;transform:rotate(${r}deg) scale(${sc})"><svg viewBox="0 0 120 60"><path d="M0 50 Q40 40 70 22 T120 6" stroke="#8a6650" stroke-width="2" fill="none"/><path d="M50 32 Q58 46 72 50" stroke="#8a6650" stroke-width="1.4" fill="none"/></svg>${[[30,28,16,"#f6b8a4"],[58,8,20,"#f9c7b6"],[86,-6,15,"#f3a891"],[66,36,13,"#fbd5c8"],[104,-12,10,"#f6b8a4"]].map(([a,b,w,c])=>`<i style="left:${a}%;top:${b}%;width:${w}%">${BLOSSOM(c)}</i>`).join("")}</div>`;
  const HEART = c => `<svg viewBox="0 0 32 30"><path d="M16 29 C6 21 0 15 0 8.5 A7.6 7.6 0 0 1 16 5 A7.6 7.6 0 0 1 32 8.5 C32 15 26 21 16 29Z" fill="${c}"/></svg>`;
  const kalpler = () => [[6,8,9,"#f4a7bd",-12],[80,12,7,"#f9c5d3",10],[14,44,5,"#f7b8ca",8],[86,46,10,"#ee93ad",14],[70,26,4,"#f4a7bd",-6],[4,140,8,"#f9c5d3",-10],[82,150,7,"#f4a7bd",12],[30,160,4,"#ee93ad",0],[60,166,6,"#f7b8ca",-14],[46,10,4,"#f9c5d3",6],[90,100,5,"#f7b8ca",-8],[6,96,6,"#f4a7bd",10]]
    .map(([x,y,w,c,r],i)=>`<div class="deco kalp" style="left:${x}cqw;top:${y}cqw;width:${w}cqw;--r:${r}deg;animation-delay:${-i*.7}s">${HEART(c)}</div>`).join("");
  // ---- Premium tasarımların süsleri ----
  const ilk = s => (String(s || "").trim()[0] || "").toLocaleUpperCase("tr-TR");
  // Defne çelengi içinde baş harfler (monogram arması)
  const ARMA = (d, renk) => {
    const yap = (bas, son, yon) => Array.from({ length: 11 }, (_, i) => {
      const a = (bas + (son - bas) * i / 10) * Math.PI / 180, x = 50 + 40 * Math.cos(a), y = 52 + 40 * Math.sin(a);
      const dis = i % 2 ? 4.2 : -4.2, rot = (bas + (son - bas) * i / 10) + 90 * yon;
      return `<ellipse cx="${(x + Math.cos(a) * dis * .5).toFixed(1)}" cy="${(y + Math.sin(a) * dis * .5).toFixed(1)}" rx="2.3" ry="5.6" transform="rotate(${(rot + (i % 2 ? 35 : -35)).toFixed(0)} ${(x + Math.cos(a) * dis * .5).toFixed(1)} ${(y + Math.sin(a) * dis * .5).toFixed(1)})"/>`;
    }).join("");
    return `<svg viewBox="0 0 100 104" class="arma-svg"><g fill="${renk}" opacity=".95">${yap(100, 235, 1)}${yap(80, -55, 1)}</g>
      <path d="M50 93 v8" stroke="${renk}" stroke-width=".8"/><circle cx="50" cy="52" r="27" fill="none" stroke="${renk}" stroke-width=".5" opacity=".7"/>
      <text x="50" y="59" text-anchor="middle" font-family="Cinzel, serif" font-size="19" letter-spacing="1" fill="${renk}">${esc(ilk(d && d.gelin) || "E")}<tspan font-size="11" dy="-3" dx="1"> &amp; </tspan><tspan dy="3">${esc(ilk(d && d.damat) || "B")}</tspan></text></svg>`;
  };
  // Art deco köşe süsü
  const KOSE = `<svg viewBox="0 0 60 60"><g fill="none" stroke="currentColor" stroke-width=".8"><path d="M2 58 V2 H58"/><path d="M7 58 V7 H58" opacity=".6"/><path d="M12 30 A18 18 0 0 1 30 12"/><path d="M12 22 A10 10 0 0 1 22 12"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/><path d="M2 40 h8 M40 2 v8"/></g></svg>`;
  const koseler = () => ["sol-ust", "sag-ust", "sol-alt", "sag-alt"].map(k => `<div class="deco kose ${k}">${KOSE}</div>`).join("");
  // Lale motifi
  const LALE = r => `<svg viewBox="0 0 40 70"><g fill="none" stroke="${r}" stroke-width="1.1" stroke-linecap="round"><path d="M20 30 C10 28 8 14 12 6 C15 12 17 14 20 16 C23 14 25 12 28 6 C32 14 30 28 20 30 Z" fill="${r}" fill-opacity=".18"/><path d="M20 30 C17 22 17 12 20 4 C23 12 23 22 20 30"/><path d="M20 30 V66"/><path d="M20 52 C12 50 7 42 6 34 C13 37 18 43 20 50"/><path d="M20 58 C28 56 33 48 34 40 C27 43 22 49 20 56"/></g></svg>`;
  const DESEN = `url("data:image/svg+xml,${encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 44 44"><g fill="none" stroke="#e8c983" stroke-width=".7"><path d="M22 14 C17 13 16 7 18 3 C19.5 6 20.5 7 22 8 C23.5 7 24.5 6 26 3 C28 7 27 13 22 14Z"/><path d="M22 14 V24"/><path d="M0 44 L22 30 L44 44 M0 0 L22 14" opacity=".5"/></g></svg>')}")`;
  const KEMER = `<svg viewBox="0 0 100 170" preserveAspectRatio="none"><g fill="none" stroke="#d9b56a"><path vector-effect="non-scaling-stroke" stroke-width="1.2" d="M8 168 V72 C8 48 26 36 38 26 C44 21 48 14 50 4 C52 14 56 21 62 26 C74 36 92 48 92 72 V168 Z"/><path vector-effect="non-scaling-stroke" stroke-width=".7" opacity=".7" d="M13 168 V74 C13 53 30 42 41 32 C46 28 49 22 50 14 C51 22 54 28 59 32 C70 42 87 53 87 74 V168"/></g></svg>`;
  // Fotoğraf yoksa gösterilen örnek sahne (gün batımında çift silueti)
  const ORNEK_SAHNE = `<svg viewBox="0 0 400 760" preserveAspectRatio="xMidYMid slice" class="sahne-svg"><defs>
      <linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d3550"/><stop offset=".45" stop-color="#b9707a"/><stop offset=".7" stop-color="#f0b67f"/><stop offset="1" stop-color="#f7d8a8"/></linearGradient>
      <radialGradient id="gg" cx=".5" cy=".31" r=".35"><stop offset="0" stop-color="#fff3d6" stop-opacity=".95"/><stop offset="1" stop-color="#fff3d6" stop-opacity="0"/></radialGradient></defs>
    <rect width="400" height="760" fill="url(#gk)"/><g transform="translate(0 -235)"><circle cx="200" cy="470" r="150" fill="url(#gg)"/><circle cx="200" cy="470" r="34" fill="#fff4dc" opacity=".9"/>
    <path d="M0 520 C80 490 140 505 210 492 C290 478 340 500 400 488 V760 H0Z" fill="#6b4a4f" opacity=".55"/>
    <path d="M0 560 C70 540 160 552 230 540 C300 528 360 546 400 538 V760 H0Z" fill="#3e2b33" opacity=".8"/>
    <path d="M0 600 C120 586 260 598 400 584 V760 H0Z" fill="#1f161c"/>
    <g fill="#1a1217"><circle cx="183" cy="448" r="9"/><path d="M175 458 C170 480 168 500 160 545 C158 560 150 590 140 600 H214 C206 580 200 545 194 505 C192 485 190 468 188 458 Z"/>
      <path d="M183 452 C176 470 166 500 150 600 L140 600 C158 540 168 488 179 455Z" opacity=".55"/>
      <circle cx="216" cy="442" r="9.5"/><path d="M206 455 H226 L230 520 L226 600 H218 L216 535 L213 600 H205 L203 520 Z"/><path d="M206 462 L192 492 L196 494 L208 472Z"/></g></g><rect y="520" width="400" height="240" fill="#1f161c"/></svg>`;
  // ===== 2027 koleksiyonu süsleri =====
  // Mum mühür: düzensiz kenarlı, iç halkalı, baş harfli
  const MUHUR = (d, k, c1, c2, yazi) => {
    const n = 28, p = Array.from({ length: n }, (_, i) => { const a = i / n * Math.PI * 2, r = 44 + Math.sin(i * 2.7) * 2.6 + Math.cos(i * 1.3) * 1.8; return `${(50 + r * Math.cos(a)).toFixed(1)},${(50 + r * Math.sin(a)).toFixed(1)}`; }).join(" ");
    return `<svg viewBox="0 0 100 100" class="muhur-svg"><defs><radialGradient id="mh-${k}" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="${c2}"/><stop offset=".55" stop-color="${c1}"/><stop offset="1" stop-color="${c1}"/></radialGradient></defs>
      <polygon points="${p}" fill="url(#mh-${k})"/><circle cx="50" cy="50" r="31" fill="none" stroke="rgba(0,0,0,.28)" stroke-width="2"/><circle cx="49.2" cy="49.2" r="31" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="1"/>
      <text x="50" y="57.5" text-anchor="middle" font-family="Cinzel, serif" font-size="20" fill="${yazi}" opacity=".9">${esc(ilk(d && d.gelin) || "E")}<tspan font-size="12" dy="-3"> &amp; </tspan><tspan dy="3">${esc(ilk(d && d.damat) || "B")}</tspan></text></svg>`;
  };
  // Okaliptüs dalı (ince çizgi botanik)
  const OKALIPTUS = (renk, dolgu) => `<svg viewBox="0 0 80 220"><path d="M40 218 C38 170 44 120 36 70 C32 44 38 20 46 4" fill="none" stroke="${renk}" stroke-width="1.2"/>${Array.from({ length: 11 }, (_, i) => {
      const t = i / 10, y = 210 - t * 196, x = 40 + Math.sin(t * 5) * 4 - (t > .7 ? (t - .7) * 20 : 0), s = i % 2 ? 1 : -1, r = 13 - t * 6, cx = x + s * (r + 1.5);
      return `<ellipse cx="${cx.toFixed(1)}" cy="${y.toFixed(1)}" rx="${r.toFixed(1)}" ry="${(r * .82).toFixed(1)}" fill="${dolgu}" stroke="${renk}" stroke-width=".9" transform="rotate(${s * 18} ${cx.toFixed(1)} ${y.toFixed(1)})"/><path d="M${x.toFixed(1)} ${y.toFixed(1)} L${(cx + s * r * .6).toFixed(1)} ${(y - 1).toFixed(1)}" stroke="${renk}" stroke-width=".5" opacity=".7"/>`; }).join("")}</svg>`;
  // Kır çiçeği (ince çizgi)
  const KIRCICEK = renk => `<svg viewBox="0 0 60 200"><path d="M30 198 C28 150 34 100 30 40" stroke="${renk}" stroke-width="1" fill="none"/><path d="M30 120 C20 110 14 96 16 86 M30 150 C42 140 46 126 44 116" stroke="${renk}" stroke-width=".8" fill="none"/>
    <g fill="none" stroke="${renk}" stroke-width=".9">${Array.from({ length: 6 }, (_, i) => `<ellipse cx="30" cy="27" rx="4.2" ry="9" transform="rotate(${i * 60} 30 36)"/>`).join("")}<circle cx="30" cy="36" r="2.6" fill="${renk}"/>
    ${Array.from({ length: 5 }, (_, i) => `<ellipse cx="16" cy="80" rx="2.6" ry="5.4" transform="rotate(${i * 72} 16 86)"/>`).join("")}${Array.from({ length: 5 }, (_, i) => `<ellipse cx="44" cy="110" rx="2.4" ry="5" transform="rotate(${i * 72} 44 116)"/>`).join("")}</g></svg>`;
  // Saten fiyonk
  const FIYONK = k => `<svg viewBox="0 0 200 170" class="fiyonk-svg"><defs><linearGradient id="fy-${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7d7dc"/><stop offset=".45" stop-color="#e9b0b9"/><stop offset=".75" stop-color="#f3cbd1"/><stop offset="1" stop-color="#d995a1"/></linearGradient></defs>
    <g fill="url(#fy-${k})" stroke="#c98490" stroke-width=".8">
      <path d="M96 70 C88 108 72 138 54 166 L72 158 L82 170 C96 140 104 108 104 74Z"/><path d="M104 70 C112 108 128 138 146 166 L128 158 L118 170 C104 140 96 108 96 74Z"/>
      <path d="M100 64 C74 22 20 14 18 50 C16 86 70 86 100 70Z"/><path d="M100 64 C126 22 180 14 182 50 C184 86 130 86 100 70Z"/></g>
    <g fill="none" stroke="#c98490" stroke-width=".7" opacity=".7"><path d="M96 66 C72 40 40 36 34 52"/><path d="M104 66 C128 40 160 36 166 52"/><path d="M92 70 C66 72 40 70 30 60"/><path d="M108 70 C134 72 160 70 170 60"/></g>
    <rect x="88" y="56" width="24" height="24" rx="9" fill="#e4a5af" stroke="#c98490" stroke-width=".8"/><path d="M92 62 C98 66 102 66 108 62" stroke="#fff" stroke-width=".8" fill="none" opacity=".6"/></svg>`;
  // Limon dalı
  const LIMON = k => `<svg viewBox="0 0 160 140" class="limon-svg"><defs><radialGradient id="lm-${k}" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#fff3a6"/><stop offset=".5" stop-color="#f6d548"/><stop offset="1" stop-color="#e1b52a"/></radialGradient></defs>
    <path d="M6 20 C40 28 70 40 96 62 C112 76 124 96 130 118" stroke="#5b6e3a" stroke-width="2" fill="none"/>
    ${[[30, 26, -30], [58, 38, 20], [84, 54, -40], [110, 84, 10], [122, 104, -20]].map(([x, y, r]) => `<path d="M${x} ${y} c8 -14 26 -16 34 -12 c-6 12 -22 18 -34 12z" fill="#6f8a45" transform="rotate(${r} ${x} ${y})"/><path d="M${x} ${y} l30 -11" stroke="#506630" stroke-width=".6" transform="rotate(${r} ${x} ${y})"/>`).join("")}
    <g transform="rotate(18 70 80)"><path d="M36 80 C40 74 44 64 56 60 C66 57 78 57 88 60 C100 64 104 74 108 80 C104 86 100 96 88 100 C78 103 66 103 56 100 C44 96 40 86 36 80Z" fill="url(#lm-${k})"/><path d="M36 80 l-4 -1.6 l4 -1.4z M108 80 l4 -1.6 l-4 -1.4z" fill="#d6a822"/><ellipse cx="62" cy="68" rx="8" ry="3.4" fill="#fffbd9" opacity=".6" transform="rotate(-20 62 68)"/></g>
    <g transform="rotate(-8 112 112)"><path d="M86 112 C89 107 92 100 100 97 C107 95 117 95 124 97 C132 100 135 107 138 112 C135 117 132 124 124 127 C117 129 107 129 100 127 C92 124 89 117 86 112Z" fill="url(#lm-${k})"/><ellipse cx="105" cy="102" rx="6" ry="2.6" fill="#fffbd9" opacity=".6" transform="rotate(-20 105 102)"/></g></svg>`;
  // Hilal ve takımyıldız
  const HILAL = `<svg viewBox="0 0 100 100"><path d="M62 10 A40 40 0 1 0 62 90 A32 32 0 1 1 62 10Z" fill="none" stroke="currentColor" stroke-width=".9"/></svg>`;
  const PARILTI = `<svg viewBox="0 0 20 20"><path d="M10 0 C10.8 7 13 9.2 20 10 C13 10.8 10.8 13 10 20 C9.2 13 7 10.8 0 10 C7 9.2 9.2 7 10 0Z" fill="currentColor"/></svg>`;
  const ayEvreleri = () => `<div class="deco evre">${[0, 1, 2, 3, 4].map(i => `<i class="e${i}"></i>`).join("")}</div>`;
  const takimyildiz = () => { const n = [[14, 30], [24, 22], [34, 28], [30, 40], [80, 120], [88, 132], [76, 140], [86, 150]];
    return `<svg class="deco yildizlar" viewBox="0 0 100 180" preserveAspectRatio="none"><g stroke="currentColor" stroke-width=".25" opacity=".5" fill="none"><path d="M14 30 L24 22 L34 28 L30 40 L14 30 M80 120 L88 132 L76 140 L86 150"/></g>${n.map(([x, y]) => `<circle cx="${x}" cy="${y}" r=".7" fill="currentColor"/>`).join("")}${Array.from({ length: 30 }, (_, i) => `<circle cx="${(i * 37) % 97 + 1.5}" cy="${(i * 53) % 176 + 2}" r="${(i % 3) * .18 + .2}" fill="currentColor" opacity="${.3 + (i % 4) * .15}"/>`).join("")}</svg>`; };
  // ===== Elle çizim (mürekkep) koleksiyonu =====
  const elle = (k, ic, vb) => `<svg viewBox="${vb}" class="elle-svg"><defs><filter id="el-${k}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="${k.length * 7}"/><feDisplacementMap in="SourceGraphic" scale="2.6"/></filter></defs><g filter="url(#el-${k})" stroke-linecap="round" stroke-linejoin="round">${ic}</g></svg>`;
  // Kadeh tutan el
  const KADEH = (k, m) => elle(k, `<g fill="none" stroke="${m}" stroke-width="2">
      <path d="M-14 0 C-14 18 -8 26 0 26 C8 26 14 18 14 0 Z" fill="#fffdf8"/><path d="M-12.6 9 C-11.5 19 -7 24.6 0 24.6 C7 24.6 11.5 19 12.6 9 Z" fill="${m}" stroke="none"/>
      <path d="M0 26 V56"/><path d="M-11 58 Q0 54 11 58"/>
      <path d="M-3 36 C-11 35 -12 41 -6 41.5 L5 41.5 C12 41.5 12 47 5 47 L-5 47 C-11 47 -11 52.5 -5 52.5 L4 52.5 C9.5 52.5 9.5 57.5 4 57.5" fill="#fffdf8"/>
      <path d="M5 41.5 C15 41 22 44 30 52 L52 76"/><path d="M4 57.5 C10 62 16 70 30 92"/><path d="M-3 36 C4 34 10 36 13 39"/></g>`, "-24 -6 84 104");
  // Dans eden çift
  const DANS = (k, m) => elle(k, `<g stroke="${m}" stroke-width="2.2" fill="none">
      <path d="M134 40 C160 46 178 74 184 112 C172 98 158 84 141 58" stroke-width="1.4"/>
      <path d="M120 84 C104 110 92 150 84 178 C110 186 152 188 178 174 C164 140 150 110 136 84 Z" fill="#fffdf8"/>
      <path d="M126 92 C120 120 114 150 110 182 M132 92 C138 120 146 146 156 180" stroke-width="1.2"/>
      <path d="M121 58 L135 58 L137 85 L119 85 Z" fill="#fffdf8"/>
      <circle cx="128" cy="45" r="10" fill="#fffdf8"/><path d="M118 43 C118 33 132 30 138 38 C132 37 124 38 118 43Z" fill="${m}"/><circle cx="138" cy="37" r="4.6" fill="${m}"/>
      <path d="M123 61 C120 47 118 36 114 26" stroke-width="2"/><path d="M134 62 C144 66 150 72 154 77" stroke-width="2"/>
      <g fill="${m}" stroke="none"><circle cx="157" cy="80" r="3.4"/><circle cx="162" cy="77" r="3"/><circle cx="160" cy="84" r="2.8"/><circle cx="165" cy="82" r="2.4"/></g>
      <path d="M62 54 C70 50 82 50 86 56 L88 106 L60 106 Z" fill="${m}"/><path d="M74 54 L74 70" stroke="#fffdf8" stroke-width="1.4"/>
      <circle cx="72" cy="40" r="11" fill="#fffdf8"/><path d="M61 39 C61 27 79 24 84 35 C77 31 68 32 61 39Z" fill="${m}"/>
      <path d="M84 60 C96 52 106 40 114 26" stroke-width="4"/><path d="M63 62 C56 78 66 90 84 92" stroke-width="4"/>
      <path d="M66 106 L58 148 L48 176" stroke-width="7"/><path d="M82 106 L94 144 L108 166" stroke-width="7"/>
      <path d="M42 178 L54 178 M104 170 L116 164" stroke-width="5"/>
      <path d="M100 12 C104 8 110 10 108 16 C106 20 100 22 100 22 C100 22 94 20 92 16 C90 10 96 8 100 12Z" fill="${m}" stroke="none"/></g>`, "30 0 160 192");
  // Mavi el çizimi çerçeve ve küçük süsler
  const KALPCIZ = (k, m) => elle(k, `<path d="M20 34 C8 26 2 18 4 11 C6 4 15 3 20 10 C25 3 34 4 36 11 C38 18 32 26 20 34Z" fill="none" stroke="${m}" stroke-width="1.8"/>`, "0 0 40 38");
  const SAMPANYA = (k, m) => elle(k, `<g fill="none" stroke="${m}" stroke-width="1.8"><path d="M14 10 L24 10 L22 34 C21 40 17 40 16 34 Z" transform="rotate(-16 19 30)"/><path d="M19 40 V60 M12 62 H26" transform="rotate(-16 19 30)"/>
      <path d="M40 10 L50 10 L48 34 C47 40 43 40 42 34 Z" transform="rotate(16 45 30)"/><path d="M45 40 V60 M38 62 H52" transform="rotate(16 45 30)"/>
      <path d="M32 2 L32 -6 M24 4 L20 -2 M40 4 L44 -2" /></g>`, "4 -10 56 76");
  // Akşam sofrası (masa, mum, çiçek, kurdele)
  const SOFRA = (k, m) => elle(k, `<g fill="none" stroke="${m}" stroke-width="1.6">
      <path d="M24 112 C22 150 30 180 36 194 Q110 204 184 194 C190 180 198 150 196 112" fill="#fffdf8"/><ellipse cx="110" cy="112" rx="86" ry="20" fill="#fffdf8"/>
      <path d="M60 131 C58 160 62 185 66 197 M150 131 C152 160 150 185 146 197 M42 124 C40 150 44 176 48 194 M178 124 C180 150 178 176 174 194" stroke-width="1"/>
      <path d="M110 150 C96 136 76 138 80 151 C84 162 100 158 110 150Z M110 150 C124 136 144 138 140 151 C136 162 120 158 110 150Z" stroke-width="1.8"/>
      <path d="M107 153 C100 170 92 184 82 197 M113 153 C120 170 130 184 140 195" stroke-width="1.8"/><circle cx="110" cy="151" r="4" fill="${m}"/>
      <ellipse cx="68" cy="115" rx="15" ry="4.5"/><ellipse cx="68" cy="115" rx="9" ry="2.6"/><ellipse cx="152" cy="115" rx="15" ry="4.5"/><ellipse cx="152" cy="115" rx="9" ry="2.6"/><ellipse cx="110" cy="124" rx="17" ry="5"/><ellipse cx="110" cy="124" rx="10" ry="3"/>
      ${[[88, 96], [132, 96], [96, 102], [124, 102]].map(([x, y]) => `<path d="M${x - 4} ${y} C${x - 4} ${y + 6} ${x - 2} ${y + 8} ${x} ${y + 8} C${x + 2} ${y + 8} ${x + 4} ${y + 6} ${x + 4} ${y}Z M${x} ${y + 8} V${y + 15} M${x - 3} ${y + 15.5} H${x + 3}"/>`).join("")}
      ${[56, 164].map(x => `<path d="M${x} 58 V100 M${x - 5} 104 Q${x} 99 ${x + 5} 104 M${x - 3} 64 H${x + 3} M${x - 2.5} 82 H${x + 2.5}"/><path d="M${x} 46 C${x - 3} 51 ${x - 2} 55 ${x} 55 C${x + 2} 55 ${x + 3} 51 ${x} 46Z" fill="${m}"/>`).join("")}
      <path d="M102 108 C100 98 104 92 106 88 L114 88 C116 92 120 98 118 108" fill="#fffdf8"/>
      ${[[98, 74, 8], [113, 66, 8], [125, 76, 7], [106, 82, 6], [92, 84, 5], [128, 86, 5]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#fffdf8"/><path d="M${x - r * .4} ${y} a${r * .4} ${r * .4} 0 1 1 ${r * .5} ${r * .3} a${r * .65} ${r * .65} 0 1 0 -${r * .9} -${r * .3}" stroke-width="1"/>`).join("")}
      <path d="M86 78 C80 74 78 68 80 64 C84 68 86 72 86 78Z M134 70 C140 66 142 60 140 56 C136 60 134 64 134 70Z" fill="${m}"/></g>`, "16 40 190 166");
  const ISIKLAR = (k, m) => { const nk = []; for (let i = 1; i < 22; i++) { const t = i / 22, x = t * 220, y = t < .5 ? 6 + 36 * Math.sin(t * 2 * Math.PI) : 6 + 36 * Math.sin((t - .5) * 2 * Math.PI); nk.push([x, y]); }
    return elle(k, `<g fill="none" stroke="${m}" stroke-width="1.4"><path d="M0 4 Q55 52 110 6 Q165 52 220 4"/>${nk.map(([x, y]) => `<path d="M${x.toFixed(1)} ${(y + 2).toFixed(1)} v3"/><ellipse cx="${x.toFixed(1)}" cy="${(y + 8).toFixed(1)}" rx="2.6" ry="3.6" fill="#fffdf8"/>`).join("")}</g>`, "0 0 220 52"); };
  // Gelin arabası
  const ARABA = (k, m) => elle(k, `<g fill="none" stroke="${m}" stroke-width="1.7">
      <path d="M96 42 C70 36 44 48 24 70 C36 72 48 68 58 64 C50 84 42 104 38 128 C60 112 76 86 92 52" fill="#fffdf8" stroke-width="1.3"/>
      <path d="M22 102 C22 88 32 82 48 80 L70 78 C76 66 90 60 104 60 L128 60 C138 60 146 68 152 78 L172 80 C184 82 190 90 190 102 L186 108 H28 Z" fill="#fffdf8"/>
      <path d="M128 60 L136 78 M70 78 H172 M150 90 h12 M36 92 h14" stroke-width="1.2"/>
      ${[56, 158].map(x => `<circle cx="${x}" cy="108" r="16" fill="#fffdf8"/><circle cx="${x}" cy="108" r="6"/>${[0, 45, 90, 135].map(a => `<path d="M${x} 108 l${(15 * Math.cos(a * Math.PI / 180)).toFixed(1)} ${(15 * Math.sin(a * Math.PI / 180)).toFixed(1)} M${x} 108 l${(-15 * Math.cos(a * Math.PI / 180)).toFixed(1)} ${(-15 * Math.sin(a * Math.PI / 180)).toFixed(1)}" stroke-width=".8"/>`).join("")}`).join("")}
      <circle cx="96" cy="48" r="8" fill="#fffdf8"/><circle cx="101" cy="41" r="3.6" fill="${m}"/><path d="M89 52 C92 58 100 58 104 54 L106 62 H88 Z" fill="#fffdf8"/>
      <circle cx="118" cy="47" r="8" fill="#fffdf8"/><path d="M110 45 C110 37 124 36 126 44 C120 41 115 41 110 45Z" fill="${m}"/><path d="M111 55 L125 55 L127 62 H109 Z" fill="${m}"/>
      <path d="M22 98 C12 100 8 108 4 116 M14 104 l-6 14 M8 112 l-8 6" stroke-width="1"/><rect x="-6" y="114" width="7" height="9" rx="1" transform="rotate(-20 -2 118)"/><rect x="2" y="120" width="7" height="9" rx="1" transform="rotate(10 6 124)"/>
      <path d="M150 34 C147 30 150 26 153 29 C156 26 159 30 156 34 L153 37Z M164 22 C162 19 164 16 166 18.5 C168 16 170 19 168 22 L166 24Z M140 22 C138 19 140 16 142 18.5 C144 16 146 19 144 22 L142 24Z"/></g>`, "-10 10 205 120");
  // Kurdele fiyonk (çizim)
  const KFIYONK = (k, m) => elle(k, `<g fill="none" stroke="${m}" stroke-width="2"><path d="M30 20 C18 6 4 8 6 18 C8 28 22 26 30 20Z M30 20 C42 6 56 8 54 18 C52 28 38 26 30 20Z"/><circle cx="30" cy="20" r="2.6" fill="${m}"/><path d="M28 22 C24 30 18 38 10 44 M32 22 C36 30 42 38 50 44"/></g>`, "0 2 60 46");
  // El Ele: yüzüklü eller (özgün çizim). taraf: "damat" (taranmış ceket kolu) | "gelin" (büzgülü bluz kolu)
  const ELYUZUK = (k, m, taraf) => {
    const bg = "var(--bg,#f7f6f2)";
    // Parmak: tabanı geniş, ucu yuvarlak ve biraz incelen kapsül; açı tabandan döner
    const parmak = (x, y, uz, w, a) => {
      const t = w * .42, h = w / 2;
      return `<path d="M${x - h} ${y} C${x - h} ${y - uz * .5} ${x - t} ${y - uz + t} ${x - t} ${y - uz + t} C${x - t} ${y - uz - t * .9} ${x + t} ${y - uz - t * .9} ${x + t} ${y - uz + t} C${x + t} ${y - uz + t} ${x + h} ${y - uz * .5} ${x + h} ${y}" transform="rotate(${a} ${x} ${y})" fill="${bg}"/>`;
    };
    const el = `${parmak(36, 106, 40, 10, -15)}${parmak(48, 100, 56, 11, -6)}${parmak(60, 98, 62, 11, 1)}${parmak(72, 101, 54, 11, 8)}
      <path d="M80 112 C88 104 96 96 102 90 C106 86 111 89 108 95 C103 104 95 114 88 124" fill="${bg}"/>
      <path d="M30 104 C32 94 80 92 83 104 C85 116 83 132 79 144 L43 146 C37 134 31 118 30 104Z" fill="${bg}" stroke="none"/>
      <path d="M31.5 103 C32.5 118 37.5 134 43.5 145 M82 106 C83.5 118 82 132 78.5 143"/>
      <path d="M42.6 72.5 L53.4 71.4 M42.8 76 L53.6 74.9" transform="rotate(-6 48 100)" stroke-width="1.6"/>`;
    const kol = taraf === "damat"
      ? `<path d="M42 142 L80 140 L81 150 L41 152 Z" fill="${bg}"/><path d="M36 151 L86 149 L90 210 L32 210 Z" fill="${bg}"/>
         <clipPath id="${k}kc"><path d="M36 151 L86 149 L90 210 L32 210 Z"/></clipPath>
         <g stroke-width="1.5" clip-path="url(#${k}kc)">${Array.from({ length: 16 }, (_, i) => `<path d="M${22 + i * 4.6} 212 L${36 + i * 4.6} 150"/>`).join("")}</g>
         <path d="M36 151 L86 149 L90 210 L32 210 Z" fill="none" stroke-width="2.2"/>`
      : `<path d="M43 142 L79 140 L80 150 L42 152 Z" fill="${bg}"/>
         <path d="M38 151 C34 170 32 192 33 212 L91 212 C92 192 89 170 84 150 C70 147 52 147 38 151Z" fill="${bg}"/>
         <path d="M48 156 C47 174 45 194 46 211 M60 155 C60 176 60 196 60 211 M72 155 C73 176 74 196 74 211"/>`;
    return elle(k, `<g fill="none" stroke="${m}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" ${taraf === "gelin" ? 'transform="translate(122 0) scale(-1 1)"' : ""}>${el}${kol}</g>`, "14 30 98 184");
  };
  // Dalgalı el çizimi çerçeve
  const DALGA_CERCEVE = (k, m) => {
    let d = "M10 10";
    for (let x = 10; x < 190; x += 15) d += ` Q${x + 7.5} ${x % 30 ? 4 : 16} ${x + 15} 10`;
    for (let y = 10; y < 340; y += 15) d += ` Q${y % 30 ? 196 : 184} ${y + 7.5} 190 ${y + 15}`;
    for (let x = 190; x > 10; x -= 15) d += ` Q${x - 7.5} ${x % 30 ? 346 : 334} ${x - 15} 340`;
    for (let y = 340; y > 10; y -= 15) d += ` Q${y % 30 ? 4 : 16} ${y - 7.5} 10 ${y - 15}`;
    return elle(k, `<path d="${d}Z" fill="none" stroke="${m}" stroke-width="1.6" vector-effect="non-scaling-stroke"/>`, "0 0 200 350").replace("<svg ", '<svg preserveAspectRatio="none" ');
  };
  // Akış ikonları
  const AKIS_IKON = {
    kadeh: `<path d="M10 4 H30 L22 18 V30 M15 31 H29 M12 8 H28" /><path d="M26 2 l6 -2"/>`,
    yuzuk: `<circle cx="20" cy="22" r="9"/><path d="M15 12 L20 6 L25 12 Z"/>`,
    tabak: `<ellipse cx="20" cy="22" rx="12" ry="5"/><ellipse cx="20" cy="22" rx="6" ry="2.4"/><path d="M4 10 V30 M2 10 V16 Q4 18 6 16 V10 M36 10 C33 14 33 20 36 22 V30"/>`,
    pasta: `<path d="M8 32 H32 V24 H8 Z M11 24 V17 H29 V24 M14 17 V11 H26 V17 M20 11 V6"/><path d="M20 3 C19 5 19 6 20 6 C21 6 21 5 20 3"/>`,
    nota: `<path d="M14 28 V8 L30 5 V25"/><ellipse cx="11" cy="28" rx="4" ry="3"/><ellipse cx="27" cy="25" rx="4" ry="3"/>`,
    kamera: `<rect x="5" y="11" width="30" height="20" rx="3"/><circle cx="20" cy="21" r="6"/><path d="M14 11 L17 7 H23 L26 11"/>`,
    kalp: `<path d="M20 31 C10 24 5 18 7 12 C9 6 17 6 20 12 C23 6 31 6 33 12 C35 18 30 24 20 31Z"/>`
  };
  const akisIkon = metin => { const t = String(metin).toLocaleLowerCase("tr");
    return /karşıla|kokteyl|içki|ikram/.test(t) ? "kadeh" : /nik[aâ]h|tören|imza|söz|yüzük/.test(t) ? "yuzuk" : /yemek|menü|akşam/.test(t) ? "tabak" : /pasta|kesim/.test(t) ? "pasta" : /dans|eğlence|müzik|parti|dj/.test(t) ? "nota" : /fotoğraf|foto|çekim/.test(t) ? "kamera" : "kalp"; };
  // Kalbin arkasındaki çift (kalp, eller, bacaklar)
  // Kalp balon: davet yazısı kalbin içinde, kıvrılan ip ve fiyonk
  const KALP_UST = (k, m) => elle(k, `<g stroke="${m}" stroke-width="2.6" fill="none">
      <path d="M100 178 C78 160 30 128 18 92 C8 62 22 26 56 22 C78 20 94 34 100 52 C106 34 122 20 144 22 C178 26 192 62 182 92 C170 128 122 160 100 178 Z" fill="#f6f0e8"/>
      <path d="M38 40 C46 33 56 31 64 33" stroke-width="2" opacity=".55"/><path d="M28 56 C29 52 31 48 33 46" stroke-width="2" opacity=".55"/>
      <path d="M96 178 L104 178 L100 186 Z" fill="${m}" stroke-width="1.4"/></g>`, "0 14 200 176");
  const KALP_ALT = (k, m) => elle(k, `<g stroke="${m}" stroke-width="1.8" fill="none">
      <path d="M100 0 C92 14 110 24 100 38 C90 52 110 62 100 76 C92 88 104 96 100 108"/>
      <path d="M100 40 C88 30 72 32 76 42 C80 50 94 46 100 40Z M100 40 C112 30 128 32 124 42 C120 50 106 46 100 40Z" fill="#f6f0e8"/><circle cx="100" cy="40" r="3" fill="${m}"/>
      <path d="M98 43 C94 52 88 58 82 62 M102 43 C106 52 112 58 118 62" stroke-width="1.6"/>
      ${[[40, 20, 9], [160, 34, 7], [52, 84, 6], [150, 92, 8]].map(([x, y, r]) => `<path d="M${x} ${y + r} C${x - r * 1.2} ${y + r * .2} ${x - r} ${y - r * .8} ${x} ${y - r * .2} C${x + r} ${y - r * .8} ${x + r * 1.2} ${y + r * .2} ${x} ${y + r}Z" fill="#f6f0e8" stroke-width="1.4"/>`).join("")}
      ${[[22, 60, 4], [178, 66, 4.5], [126, 108, 3.5], [70, 110, 3]].map(([x, y, r]) => `<path d="M${x} ${y - r} C${x + .4} ${y - .4} ${x + .4} ${y - .4} ${x + r} ${y} C${x + .4} ${y + .4} ${x + .4} ${y + .4} ${x} ${y + r} C${x - .4} ${y + .4} ${x - .4} ${y + .4} ${x - r} ${y} C${x - .4} ${y - .4} ${x - .4} ${y - .4} ${x} ${y - r}Z" fill="${m}" stroke="none"/>`).join("")}</g>`, "10 -4 180 120");
  // İnce çizgili dans eden çift (nişan)
  const DANSINCE = (k, m, sac) => elle(k, `<g stroke="${m}" stroke-width="1.25" fill="none">
      <path d="M64 70 C62 90 64 110 66 130 C66 160 62 200 56 236 C60 244 70 246 78 244 C88 246 98 244 102 238 C96 200 90 160 88 130 C90 110 92 90 90 70" fill="#fffdf8"/>
      <path d="M72 140 C72 180 70 210 68 240 M82 150 C84 190 86 216 90 240" stroke-width=".7"/>
      <path d="M66 246 l-4 5 h8 M86 246 l2 5 h7" stroke-width="1.4"/>
      <path d="M64 64 C58 56 52 48 52 40 C52 30 56 20 60 12 C62 10 64 11 63 14 C60 22 57 32 58 40 C59 48 64 54 68 60" fill="#fffdf8"/><path d="M60 12 C59 8 60 5 62 4 C64 6 64 10 63 14"/>
      <path d="M88 64 C94 56 100 48 100 40 C100 30 96 20 92 12 C90 10 88 11 89 14 C92 22 95 32 94 40 C93 48 88 54 84 60" fill="#fffdf8"/><path d="M92 12 C93 8 92 5 90 4 C88 6 88 10 89 14"/>
      <path d="M66 34 C64 22 70 16 76 16 C84 16 88 24 87 34 C88 52 90 70 92 88 L60 88 C62 70 64 52 66 34Z" fill="${sac}" stroke="#8a5a2b" stroke-width=".8"/>
      <path d="M70 30 C69 50 68 70 66 86 M76 20 C76 44 76 66 76 86 M82 30 C84 50 86 70 87 86" stroke="#8a5a2b" stroke-width=".6"/>
      <path d="M124 128 C120 150 116 164 112 176 C106 184 102 190 98 196 L104 202 C110 196 118 188 124 182 C130 170 134 152 138 130" fill="#fffdf8"/>
      <path d="M146 130 C148 166 150 200 150 236 L162 236 C160 200 158 166 158 128" fill="#fffdf8"/>
      <path d="M104 202 C98 207 88 207 85 201 C89 196 96 195 100 196Z M150 236 C149 243 166 245 171 240 L162 233Z" fill="${m}"/>
      <path d="M126 60 C134 56 146 56 152 60 C158 80 162 104 164 128 L146 131 L141 100 L136 131 L118 128 C118 104 120 80 126 60Z" fill="#fffdf8"/>
      <path d="M134 60 L140 84 L146 60" /><path d="M139 62 L141 62 L141.5 100 L140 105 L138.5 100 Z" fill="${m}"/><path d="M128 110 h8 M146 110 h8" stroke-width=".7"/>
      <path d="M126 62 C118 58 112 50 112 42 C112 36 116 30 120 26 L124 28 C120 34 118 40 120 44 C122 50 128 54 132 58" fill="#fffdf8"/><path d="M121 26 C121 20 122 16 123 11 M124 28 C126 26 127 25 126 23"/>
      <path d="M152 62 C160 70 170 82 182 92 L178 98 C168 90 158 80 150 72" fill="#fffdf8"/><path d="M182 92 C186 94 190 95 195 95 M180 97 C183 99 186 99 188 98"/>
      <ellipse cx="138" cy="40" rx="8" ry="10" transform="rotate(-28 138 40)" fill="#fffdf8"/>
      <path d="M131 38 C129 28 138 22 145 29 C147 32 147 35 145 38" fill="#fffdf8"/><path d="M134 30 l3 3 M137 27 l3 4 M140 26 l3 4 M143 28 l2 3" stroke-width=".7"/>
      <path d="M139 50 L141 58 M145 47 L147 56"/></g>`, "40 0 160 256");
  // Pırlanta yüzük (el çizimi, ışıltılı)
  const YUZUK = (k, m, tas) => elle(k, `<g stroke="${m}" stroke-width="1.6" fill="none">
      <path d="M60 52 C30 52 22 74 22 94 C22 118 40 134 60 134 C80 134 98 118 98 94 C98 74 90 52 60 52 Z M60 60 C38 60 30 78 30 94 C30 114 44 126 60 126 C76 126 90 114 90 94 C90 78 82 60 60 60 Z" fill="${tas}" fill-opacity=".35" fill-rule="evenodd"/>
      <path d="M26 104 C32 120 46 130 60 131" stroke-width=".8"/>
      <path d="M50 58 L53 47 M70 58 L67 47 M56 57 L57 49 M64 57 L63 49" stroke-width="1.3"/>
      <path d="M42 46 L51 33 L69 33 L78 46 L60 68 Z" fill="${tas}"/><path d="M42 46 H78"/>
      <path d="M51 33 L55 46 L60 33 L65 46 L69 33 M55 46 L60 68 L65 46 M47 46 L60 68 M73 46 L60 68" stroke-width=".8"/>
      <path d="M60 22 V10 M38 28 L31 21 M82 28 L89 21 M28 42 H17 M92 42 H103" stroke-width="1.3"/>
      ${[[22, 18, 5], [100, 14, 4], [104, 62, 3.5], [14, 66, 3]].map(([x, y, r]) => `<path d="M${x} ${y - r} C${x + .4} ${y - .4} ${x + .4} ${y - .4} ${x + r} ${y} C${x + .4} ${y + .4} ${x + .4} ${y + .4} ${x} ${y + r} C${x - .4} ${y + .4} ${x - .4} ${y + .4} ${x - r} ${y} C${x - .4} ${y - .4} ${x - .4} ${y - .4} ${x} ${y - r}Z" fill="${m}" stroke="none"/>`).join("")}</g>`, "6 4 108 136");
  const kisaTarih = d => { const t = hedef(d); return t ? `${String(t.getDate()).padStart(2, "0")}.${String(t.getMonth() + 1).padStart(2, "0")}.${t.getFullYear()}` : ""; };
  // ===== Akış (program) çizimleri: şampanya şişesi, avize, kokteyl elleri, pasta, tepside kadeh =====
  const AK_SISE = k => elle(k, `<g stroke="currentColor" stroke-width="1.5" fill="none" transform="rotate(148 40 44)">
      <path d="M33 36 C33 30 36 26 37 18 L37 8 L43 8 L43 18 C44 26 47 30 47 36 L47 78 C47 82 33 82 33 78 Z" fill="#fffdf8"/>
      <path d="M36 8 h8 v11 C42 22 38 22 36 19 Z" fill="currentColor"/><path d="M33 52 h14 M33 66 h14"/><path d="M36 56 h8 M36 60 h6" stroke-width=".8"/>
      <path d="M38 6 C37 2 43 2 42 6" /></g>`, "0 0 80 84");
  const AK_AVIZE = k => elle(k, `<g stroke="currentColor" stroke-width="1.2" fill="none">
      <path d="M60 0 V18"/><path d="M54 18 C52 26 56 32 60 32 C64 32 68 26 66 18 Z" fill="#fffdf8"/><path d="M60 32 V40"/>
      ${[-44, -22, 0, 22, 44].map(x => `<path d="M60 40 C${60 + x * .3} 54 ${60 + x * .8} 56 ${60 + x} 50" /><path d="M${57 + x} 50 h6 v-3 h-6 Z" fill="#fffdf8"/><path d="M${58.5 + x} 47 V33 h3 V47" fill="#fffdf8"/><path d="M${60 + x} 33 C${58.5 + x} 30 ${59 + x} 28 ${60 + x} 26 C${61 + x} 28 ${61.5 + x} 30 ${60 + x} 33Z" fill="currentColor"/><path d="M${60 + x} 51 V56"/><path d="M${60 + x} 56 C${58 + x} 59 ${58 + x} 61 ${60 + x} 63 C${62 + x} 61 ${62 + x} 59 ${60 + x} 56Z" fill="#fffdf8"/>`).join("")}
      ${[[-44, -22], [-22, 0], [0, 22], [22, 44]].map(([a, b]) => Array.from({ length: 7 }, (_, i) => { const t = (i + 1) / 8, x = 60 + a + (b - a) * t, y = 52 + Math.sin(t * Math.PI) * 9; return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="1.1" fill="currentColor"/>`; }).join("")).join("")}
      <path d="M60 40 C56 60 58 70 60 76 C62 70 64 60 60 40" /><path d="M60 76 C58 80 58 83 60 86 C62 83 62 80 60 76Z" fill="#fffdf8"/></g>`, "8 0 104 90");
  const AK_ELKADEH = (k, tur) => elle(k, `<g stroke="currentColor" stroke-width="1.4" fill="none">
      ${tur === "martini" ? `<path d="M-16 0 L16 0 L0 18 Z" fill="#fffdf8"/><path d="M-12 3 L12 3" stroke-width=".8"/><path d="M0 18 V40 M-9 41 Q0 38 9 41"/><path d="M4 -6 L-6 8"/><circle cx="-4" cy="6" r="2.6" fill="#fffdf8"/>`
        : `<path d="M-16 0 C-14 10 -8 14 0 14 C8 14 14 10 16 0 Z" fill="#fffdf8"/><path d="M-16 0 C-6 -3 6 -3 16 0" /><path d="M-13 4 C-6 6 6 6 13 4" stroke-width=".7"/><path d="M0 14 V38 M-9 40 Q0 37 9 40"/>`}
      <path d="M-4 26 C-12 25 -13 31 -7 31.5 L5 31.5 C12 31.5 12 37 5 37 L-6 37 C-12 37 -12 42 -6 42 L4 42 C9 42 9 46 4 46" fill="#fffdf8"/>
      <path d="M5 31.5 C16 31 24 34 32 42 L58 70"/><path d="M4 46 C12 52 20 60 34 84"/><path d="M-4 26 C3 24 9 26 12 29"/>
      <path d="M40 60 c4 -2 8 0 9 3 M44 66 c4 -2 8 0 9 3" stroke-width=".9"/></g>`, "-26 -10 92 100");
  const AK_PASTA = k => elle(k, `<g stroke="currentColor" stroke-width="1.3" fill="#fffdf8">
      <path d="M8 84 H92 V116 H8 Z"/><path d="M20 56 H80 V84 H20 Z"/><path d="M32 30 H68 V56 H32 Z"/>
      ${[[8, 92, 84], [20, 80, 56], [32, 68, 30]].map(([a, b, y]) => { const n = Math.round((b - a) / 6); return `<path d="M${a} ${y + 1} ${Array.from({ length: n }, (_, i) => `q${(b - a) / n / 2} 6 ${(b - a) / n} 0`).join(" ")}" fill="none"/>` + Array.from({ length: n }, (_, i) => `<circle cx="${(a + (b - a) / n * (i + .5)).toFixed(1)}" cy="${y + 9}" r=".9" fill="currentColor" stroke="none"/>`).join(""); }).join("")}
      <path d="M8 112 ${Array.from({ length: 14 }, () => "q3 -4 6 0").join(" ")}" fill="none"/>
      <path d="M2 118 H98" fill="none"/><path d="M50 30 V20" fill="none"/>${[[44, 18], [50, 14], [56, 18]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4"/><circle cx="${x}" cy="${y}" r="1.4" fill="currentColor"/>`).join("")}</g>`, "0 8 100 114");
  const AK_TEPSI = k => elle(k, `<g stroke="currentColor" stroke-width="1.4" fill="none">
      <path d="M18 10 C20 22 30 26 40 26 C50 26 60 22 62 10 Z" fill="#fffdf8"/><path d="M18 10 C30 6 50 6 62 10"/><path d="M21 14 C30 16 50 16 59 14" stroke-width=".7"/>
      <path d="M40 26 V44 M30 46 Q40 43 50 46"/><path d="M4 50 H76" stroke-width="2"/><path d="M6 52 C20 56 60 56 74 52"/>
      <path d="M58 48 C58 42 66 40 70 44 Z" fill="#fffdf8"/><path d="M64 44 L66 47 M61 45 l1 3" stroke-width=".7"/><path d="M10 48 C14 44 20 44 24 48" stroke-width=".9"/>
</g>`, "0 2 80 58");
  const stars = () => Array.from({ length: 18 }, (_, i) => `<i class="deco star" style="left:${(i*53)%96+2}%;top:${(i*37)%92+3}%;opacity:${.3+(i%4)*.15}"></i>`).join("");

  // ===== Özel gün koleksiyonu (sünnet, doğum günü, baby shower, mevlit) süsleri =====
  const TAC = (renk, tas) => `<svg viewBox="0 0 100 74"><g fill="${renk}"><path d="M11 58 L5 20 L29 40 L50 9 L71 40 L95 20 L89 58 Z"/><rect x="10" y="61" width="80" height="10" rx="2"/><circle cx="5" cy="17" r="4.4"/><circle cx="50" cy="6" r="5.4"/><circle cx="95" cy="17" r="4.4"/></g><g fill="${tas}"><circle cx="30" cy="66" r="2.6"/><circle cx="50" cy="66" r="3.2"/><circle cx="70" cy="66" r="2.6"/><path d="M50 36 l6 9 -6 9 -6 -9z"/><circle cx="28" cy="50" r="3"/><circle cx="72" cy="50" r="3"/></g></svg>`;
  const BAYRAK = renkler => { let u = ""; for (let i = 0; i < 10; i++) { const t = .05 + i * .1, x = 200 * t, y = (1 - t) * (1 - t) * 3 + 2 * (1 - t) * t * 24 + t * t * 3; u += `<path d="M${(x - 7).toFixed(1)} ${y.toFixed(1)} L${(x + 7).toFixed(1)} ${y.toFixed(1)} L${x.toFixed(1)} ${(y + 15).toFixed(1)}Z" fill="${renkler[i % renkler.length]}"/>`; }
    return `<svg viewBox="0 0 200 42" preserveAspectRatio="none"><path d="M0 3 Q100 45 200 3" stroke="#8b8172" stroke-width=".7" fill="none"/>${u}</svg>`; };
  const BALON = c => `<svg viewBox="0 0 40 92"><path d="M20 49 Q13 63 22 73 Q29 82 19 92" stroke="#a49a90" stroke-width=".8" fill="none"/><ellipse cx="20" cy="24" rx="16.5" ry="20.5" fill="${c}"/><path d="M16.6 44 L23.4 44 L20 49.5Z" fill="${c}"/><ellipse cx="13" cy="15" rx="3.6" ry="6.4" fill="#fff" opacity=".5" transform="rotate(22 13 15)"/></svg>`;
  const konfeti = (renkler, n) => Array.from({ length: n }, (_, i) => { const x = (i * 37 + 11) % 96 + 2, y = (i * 53 + 7) % 170 + 4, r = (i * 47) % 180, w = 1.2 + (i % 3) * .5;
    return `<i class="deco kf${i % 3 ? "" : " yuv"}" style="left:${x}cqw;top:${y}cqw;width:${w}cqw;height:${i % 3 ? w * 2.2 : w}cqw;background:${renkler[i % renkler.length]};transform:rotate(${r}deg);animation-delay:${-i * .37}s"></i>`; }).join("");
  const PASTA = `<svg viewBox="0 0 120 132"><ellipse cx="60" cy="124" rx="52" ry="6" fill="#e9d3cf"/><path d="M14 84 H106 V118 Q60 124 14 118Z" fill="#f4c6c3"/><path d="M14 84 H106 V92 Q100 100 94 92 Q88 102 80 92 Q72 101 64 92 Q56 102 48 92 Q40 100 32 92 Q24 101 14 92Z" fill="#fffaf7"/>
      <path d="M30 56 H90 V84 H30Z" fill="#f7d9d4"/><path d="M30 56 H90 V63 Q85 70 79 63 Q73 71 66 63 Q59 70 52 63 Q45 71 38 63 Q34 69 30 63Z" fill="#fffaf7"/>
      ${[[44, "#9fc3d9"], [60, "#e7b75f"], [76, "#c58fb8"]].map(([x, c]) => `<rect x="${x - 2.4}" y="34" width="4.8" height="22" rx="1.4" fill="${c}"/><path d="M${x - 2.4} 40 l4.8 -3 M${x - 2.4} 47 l4.8 -3" stroke="#fff" stroke-width="1" opacity=".7"/><path class="alev" d="M${x} 22 C${x + 4} 27 ${x + 3} 33 ${x} 33 C${x - 3} 33 ${x - 4} 27 ${x} 22Z" fill="#f4a63a"/><ellipse class="alev" cx="${x}" cy="30" rx="1.4" ry="2.2" fill="#fff4c9"/>`).join("")}
      ${[22, 36, 52, 68, 84, 98].map((x, i) => `<circle cx="${x}" cy="${104 + (i % 2) * 6}" r="2" fill="#fffaf7" opacity=".8"/>`).join("")}</svg>`;
  const BULUT = `<svg viewBox="0 0 100 50"><path d="M18 46 a14 14 0 0 1 4-27 a18 18 0 0 1 33-8 a14 14 0 0 1 24 8 a12.5 12.5 0 0 1 3 27Z" fill="#fff"/></svg>`;
  const ASILI_YILDIZ = (uz, c) => `<svg viewBox="0 0 20 ${uz + 22}"><path d="M10 0 V${uz}" stroke="#c9b9a6" stroke-width=".6"/><path d="M10 ${uz - 2} l2.9 5.9 6.5 .9 -4.7 4.6 1.1 6.5 -5.8 -3.1 -5.8 3.1 1.1 -6.5 -4.7 -4.6 6.5 -.9z" fill="${c}"/></svg>`;
  const CAMI = renk => `<svg viewBox="0 0 200 112"><g fill="${renk}" fill-opacity=".16" stroke="${renk}" stroke-width="1"><path d="M62 104 V72 Q62 33 100 28 Q138 33 138 72 V104Z"/><path d="M40 104 V82 Q40 66 52 64 Q64 66 64 82 V104Z"/><path d="M136 104 V82 Q136 66 148 64 Q160 66 160 82 V104Z"/><path d="M22 104 V44 H30 V104Z"/><path d="M20 44 L26 18 L32 44Z"/><path d="M170 104 V44 H178 V104Z"/><path d="M168 44 L174 18 L180 44Z"/><path d="M14 104 H186 V109 H14Z"/>
      <path d="M86 104 V86 Q86 76 100 74 Q114 76 114 86 V104" fill-opacity=".3"/></g><g stroke="${renk}" stroke-width="1" fill="none"><path d="M100 28 V12 M26 18 V9 M174 18 V9"/></g><path d="M103 3 A6 6 0 1 0 103 15 A4.6 4.6 0 1 1 103 3Z" fill="${renk}"/></svg>`;
  const KANDIL = renk => `<svg viewBox="0 0 30 96"><path d="M15 0 V30" stroke="${renk}" stroke-width=".7"/><path d="M8 34 H22 L19 30 H11Z" fill="${renk}"/><path d="M8 34 L4 50 L8 68 H22 L26 50 L22 34Z" fill="${renk}" fill-opacity=".18" stroke="${renk}" stroke-width=".9"/><ellipse class="isik" cx="15" cy="52" rx="5" ry="8" fill="#ffd98a"/><path d="M8 68 L15 78 L22 68" fill="${renk}"/><path d="M15 78 V90" stroke="${renk}" stroke-width=".7"/><circle cx="15" cy="92" r="2.2" fill="${renk}"/></svg>`;
  const GEOMETRI = `url("data:image/svg+xml,${encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="56" height="56" viewBox="0 0 56 56"><g fill="none" stroke="#d8b46a" stroke-width=".7" opacity=".55"><rect x="17" y="17" width="22" height="22"/><rect x="17" y="17" width="22" height="22" transform="rotate(45 28 28)"/><circle cx="28" cy="28" r="3"/><path d="M0 0 L8 8 M56 0 L48 8 M0 56 L8 48 M56 56 L48 48"/></g></svg>')}")`;

  const TASARIMLAR = [
    { id: "nisan", ad: "Mavi Pırlanta", eski: true, cizim: true, mini: ["#fbf8ee", "#2a2a2a", "Sacramento"], hero: d => `<div class="deco ncer">${elle("nc", `<path d="M10 8 C60 4 140 10 190 6 C194 120 188 230 192 344 C130 348 70 342 8 346 C4 230 12 120 10 8Z" fill="none" stroke="#a9c4e4" stroke-width="7" stroke-opacity=".75"/><path d="M18 18 C70 15 130 20 182 16 C185 120 179 230 183 334 C130 337 70 332 17 336 C14 230 21 120 18 18Z" fill="none" stroke="#a9c4e4" stroke-width="3" stroke-opacity=".6"/>`, "0 0 200 350").replace("<svg ", '<svg preserveAspectRatio="none" ')}</div>
        <svg class="deco nyay" viewBox="0 0 300 120"><path id="ny-${esc((d && d.slug) || "o")}" d="M20 100 Q150 0 280 100" fill="none"/><text text-anchor="middle"><textPath href="#ny-${esc((d && d.slug) || "o")}" startOffset="50%">${esc((d && d.gelin) || "Gelin")} &amp; ${esc((d && d.damat) || "Damat")} ${d && d.tur === "Nişan" ? "nişanlanıyor" : d && d.tur === "Söz" ? "söz kesiyor" : d && d.tur === "Kına" ? "kına gecesinde" : "evleniyor"}</textPath></text></svg>
        <div class="deco nyuzuk">${YUZUK("ny", "#2a2a2a", "#cfe0f3")}</div><div class="deco ntarih">${esc(kisaTarih(d))}</div>` },
    { id: "kalp", ad: "Kalp Balon", yeni: true, cizim: true, mini: ["#f1ebe3", "#6b3d1c", "Allura"], hero: () => `<div class="deco kalpa">${KALP_ALT("ka", "#6b3d1c")}</div><div class="deco kalpu">${KALP_UST("ku", "#6b3d1c")}</div>` },
    { id: "kadeh", ad: "Kadeh Kadehe", yeni: true, cizim: true, mini: ["#f4efe6", "#1d1b1a", "Anton"], hero: () => `<div class="deco kd1">${SAMPANYA("kd1", "#1d1b1a")}</div><div class="deco kd2">${KALPCIZ("kd2", "#1d1b1a")}</div><div class="deco kd3">${KALPCIZ("kd3", "#1d1b1a")}</div><div class="deco el alt1">${KADEH("ka", "#1d1b1a")}</div><div class="deco el alt2">${KADEH("kb", "#1d1b1a")}</div>` },
    { id: "elele", ad: "El Ele", yeni: true, cizim: true, mini: ["#f7f6f2", "#1d1b1a", "Caveat"], hero: () => `<div class="deco ecer">${DALGA_CERCEVE("ec", "#1d1b1a")}</div><div class="deco eller"><div class="el1">${ELYUZUK("ey1", "#1d1b1a", "damat")}</div><div class="el2">${ELYUZUK("ey2", "#1d1b1a", "gelin")}</div><div class="kz k1">${KALPCIZ("ez1", "#b3262d")}</div><div class="kz k2">${KALPCIZ("ez2", "#b3262d")}</div><div class="kz k3">${KALPCIZ("ez3", "#b3262d")}</div></div>` },
    { id: "mavi", ad: "Mavi Mürekkep", yeni: true, cizim: true, mini: ["#fbfaf6", "#2f5fa8", "Caveat"], hero: () => `<div class="deco mcerceve">${elle("mc", `<rect x="6" y="6" width="188" height="338" rx="10" fill="none" stroke="#2f5fa8" stroke-width="1.6"/><rect x="12" y="12" width="176" height="326" rx="8" fill="none" stroke="#2f5fa8" stroke-width="1"/>`, "0 0 200 350")}</div><div class="deco mk1">${KALPCIZ("mk1", "#2f5fa8")}</div><div class="deco mk2">${SAMPANYA("mk2", "#2f5fa8")}</div><div class="deco mk3">${KALPCIZ("mk3", "#2f5fa8")}</div>` },
    { id: "sade", ad: "Sessiz Lüks", yeni: true, mini: ["#ecebe6", "#2b2a27", "Cormorant Garamond"], hero: d => `<div class="deco kabartma">${esc(ilk(d && d.gelin) || "E")}<i>&amp;</i>${esc(ilk(d && d.damat) || "B")}</div><div class="deco ince ust"></div><div class="deco ince alt"></div>` },
    { id: "sofra", ad: "Akşam Sofrası", yeni: true, cizim: true, mini: ["#f2ece2", "#1d1b1a", "Imperial Script"], hero: () => `<div class="deco isik">${ISIKLAR("is", "#1d1b1a")}</div><div class="deco masa">${SOFRA("sf", "#1d1b1a")}</div>` },
    { id: "araba", ad: "Gelin Arabası", yeni: true, cizim: true, mini: ["#f1efec", "#1d1b1a", "Imperial Script"], hero: () => `<div class="deco araba">${ARABA("ar", "#1d1b1a")}</div>` },
    { id: "kurdele", ad: "Kırmızı Kurdele", yeni: true, cizim: true, mini: ["#f6efe6", "#b3262d", "Imperial Script"], hero: () => `<div class="deco kcerceve">${elle("kc", `<g fill="none" stroke="#b3262d" stroke-width="1.8" vector-effect="non-scaling-stroke"><path d="M22 12 C60 6 80 18 100 12 C120 6 140 18 178 12 C186 60 180 110 186 175 C180 240 188 290 180 338 C140 344 120 334 100 340 C80 346 60 334 20 338 C14 290 22 240 16 175 C22 110 14 60 22 12Z"/></g>`, "0 0 200 350").replace("<svg ", '<svg preserveAspectRatio="none" ')}</div>${["su", "sgu", "sa", "sga"].map(c => `<div class="deco kf ${c}">${KFIYONK("kf" + c, "#b3262d")}</div>`).join("")}` },
    { id: "gulmuhur", ad: "Gül Mühür", yeni: true, premium: true, pro: true, muzik: "gulmuhur", mini: ["#e4dbd1", "#7d1c24", "Pinyon Script"], hero: () => "" },
    { id: "kabuk", ad: "Deniz Kabuğu", yeni: true, premium: true, pro: true, muzik: "kabuk", fotolu: true, fotoSayi: 2, fotoGrup: [[0, 1, "Sol çerçeve", "Ataşlı çift çerçevenin solunda, hafif eğik görünür. Dikey fotoğraf en güzel durur. Eklemezseniz örnek çift fotoğrafı yer alır.", "Fotoğraf eklenebilir"], [1, 2, "Sağ çerçeve", "Ataşlı çift çerçevenin sağında görünür. Dikey fotoğraf en güzel durur. Eklemezseniz örnek çift fotoğrafı yer alır.", "Fotoğraf eklenebilir"]], fotoEtiket: ["Sol", "Sağ"], mini: ["#efe8e1", "#3b322c", "Pinyon Script"], hero: () => "" },
    { id: "kinaperde", ad: "Kadife Perde", yeni: true, premium: true, pro: true, tur: "Kına", muzik: "kanun", fotolu: true, fotoSayi: 2, fotoGrup: [[0, 1, "Kemer çerçeve", "Ortanca süslü kemerli çerçevede görünür. Dikey fotoğraf en güzel durur. Eklemezseniz temaya uygun bir kına görseli (fener, mumlar ya da kına tepsisi) yer alır.", "Fotoğraf eklenebilir"], [1, 2, "Oval çerçeve", "Monogram kartının yanındaki dantelli oval çerçevede görünür (ör. kına tepsisi). Eklemezseniz temaya uygun bir kına görseli yer alır.", "Fotoğraf eklenebilir"]], fotoEtiket: ["Kemer", "Oval"], mini: ["#4a0509", "#f3ece6", "Pinyon Script"], hero: () => "" },
    { id: "mavimuhur", ad: "Mavi Mühür", yeni: true, premium: true, pro: true, fotolu: true, fotoSayi: 1, fotoGrup: [[0, 1, "Polaroid fotoğrafı", "Açık zarfın altındaki polaroid çerçevede, hafif eğik olarak görünür. Kare fotoğraf en güzel durur. Eklemezseniz tasarımdaki suluboya yüzük illüstrasyonu kalır.", "Fotoğraf eklenebilir"]], fotoEtiket: ["Polaroid"], mini: ["#ffffff", "#3d5f85", "Great Vibes"], hero: () => "" },
    { id: "kabin", ad: "Altın Kabin", yeni: true, premium: true, pro: true, fotolu: true, fotoSayi: 6, fotoGrup: [[0, 4, "Fotoğraf şeridi", "Açılıştaki altın kabinden çıkan şeritte ve tepsideki şeritte görünür. İlk fotoğraf plağın ortasında da yer alır.", "Fotoğraf eklenebilir"], [4, 6, "Kalpli madalyon", "Sayfanın sonundaki madalyonun kalplerinde görünür. Sağ kalbin fotoğrafı anahtarın kalbinden de görünür.", "Ayrı seçilebilir görsel alanı"]], fotoEtiket: ["Şerit 1", "Şerit 2", "Şerit 3", "Şerit 4", "Sol kalp", "Sağ kalp"], mini: ["#6e1c24", "#fbf3e8", "Pinyon Script"], hero: () => "" },
    { id: "ortanca", ad: "Ortanca Arma", yeni: true, premium: true, pro: true, fotolu: true, fotoSayi: 1, mini: ["#fffcf3", "#7d9160", "Pinyon Script"], hero: () => "" },
    { id: "yildiz", ad: "Yıldızlı Ayna", yeni: true, premium: true, pro: true, mini: ["#0f3f5e", "#e8c27a", "Pinyon Script"], hero: () => "" },
    { id: "bahce", ad: "Sütunlu Bahçe", yeni: true, premium: true, pro: true, mini: ["#f6f2e4", "#2b2623", "Great Vibes"], hero: () => "" },
    { id: "dantel", ad: "Dantel Mektup", yeni: true, premium: true, pro: true, fotolu: true, fotoSayi: 3, mini: ["#2e0708", "#fbf7ee", "Imperial Script"], hero: () => "" },
    { id: "galeri", ad: "Yağlı Boya", yeni: true, premium: true, pro: true, fotolu: true, fotoSayi: 1, mini: ["#3d3a1e", "#f6efe4", "Pinyon Script"], hero: () => "" },
    { id: "bordo", ad: "Bordo Vintage", yeni: true, premium: true, pro: true, fotolu: true, mini: ["#2a080e", "#f3ead9", "Pinyon Script"], hero: () => "" },
    { id: "kugu", ad: "Kuğulu Zarf", yeni: true, premium: true, pro: true, fotolu: true, fotoSayi: 4, mini: ["#5e1620", "#f6efe3", "Pinyon Script"], hero: () => "" },
    { id: "avize", ad: "Zümrüt Avize", yeni: true, premium: true, pro: true, mini: ["#1c4741", "#d6a56e", "Pinyon Script"], hero: () => "" },
    // ---- 2027 koleksiyonu ----
    { id: "mektup", ad: "Mühürlü Mektup", yeni: true, mini: ["#f3ece0", "#6e1f2a", "Imperial Script"], hero: d => `<div class="deco dal sol">${OKALIPTUS("#8a9a7b", "rgba(160,178,140,.35)")}</div><div class="deco dal sag">${KIRCICEK("#b78a7a")}</div><div class="deco velin"></div><div class="deco mumh">${MUHUR(d, "mektup", "#6e1f2a", "#a8414f", "#f3d9c9")}</div>` },
    { id: "kemer", ad: "Bahar Kemeri", yeni: true, mini: ["#dfe4d4", "#4b5a3f", "Instrument Serif"], hero: () => `<div class="deco kemerkart"></div><div class="deco okl sol">${OKALIPTUS("#6f8463", "rgba(167,186,150,.45)")}</div><div class="deco okl sag">${OKALIPTUS("#6f8463", "rgba(167,186,150,.45)")}</div><div class="deco kir">${KIRCICEK("#b9946a")}</div>` },
    { id: "mocha", ad: "Mocha Editoryal", yeni: true, mini: ["#efe6dc", "#3b2a22", "Gloock"], hero: d => { const t = hedef(d); const p = t ? [String(t.getDate()).padStart(2, "0"), String(t.getMonth() + 1).padStart(2, "0"), String(t.getFullYear()).slice(2)] : ["12", "06", "27"];
        return `<div class="deco no">N° 01 — ${esc(UST[d.tur] || "Evleniyoruz")}</div><div class="deco rakam">${p.map(x => `<span>${x}</span>`).join("")}</div><div class="deco cizgi"></div>`; } },
    { id: "ay", ad: "Ay Işığı", yeni: true, mini: ["#0e1530", "#e6cf98", "Pinyon Script"], hero: () => `${takimyildiz()}${ayEvreleri()}<div class="deco hilal">${HILAL}</div><div class="deco pr a">${PARILTI}</div><div class="deco pr b">${PARILTI}</div><div class="deco pr c">${PARILTI}</div><div class="deco cerceve"></div>` },
    { id: "fiyonk", ad: "Saten Fiyonk", yeni: true, mini: ["#f8e9e7", "#9a4a57", "Allura"], hero: () => `<div class="deco skalop"></div><div class="deco fiyonk">${FIYONK("h")}</div>` },
    { id: "limon", eski: true, ad: "Limon Bahçesi", yeni: true, mini: ["#fbf8f0", "#2d4f8f", "Playfair Display"], hero: () => `<div class="deco seramik"></div><div class="deco lmn ust">${LIMON("a")}</div><div class="deco lmn alt">${LIMON("b")}</div>` },
    { id: "zeytin", eski: true, ad: "Zeytin Gölgesi", mini: ["#f1f1e8", "#34402a", "Pinyon Script"], hero: () => `<div class="deco leaf a">${LEAF}</div><div class="deco leaf b">${LEAF}</div>` },
    { id: "dans", eski: true, ad: "İlk Dans", yeni: true, cizim: true, mini: ["#f6f1e9", "#1d1b1a", "Anton"], hero: () => `<div class="deco cift">${DANS("dc", "#1d1b1a")}</div>` },
    { id: "altin", ad: "Altın Varak", premium: true, mini: ["#101814", "#d9b56a", "Pinyon Script"], hero: d => `${koseler()}<div class="deco arma">${ARMA(d, "#d9b56a")}</div>` },
    { id: "kina", eski: true, ad: "Lale Kına", premium: true, mini: ["#7a1222", "#e8c983", "Great Vibes"], hero: () => `<div class="deco desen" style="background-image:${DESEN}"></div><div class="deco kemer">${KEMER}</div><div class="deco lale ust">${LALE("#e8c983")}</div><div class="deco lale sol">${LALE("#e8c983")}</div><div class="deco lale sag">${LALE("#e8c983")}</div>` },
    { id: "foto", eski: true, ad: "Anı Karesi", premium: true, mini: ["#1c1b1a", "#ffffff", "Italiana"], hero: d => {
        const f = String((d && d.foto) || "");
        const gorsel = /^(https:\/\/|data:image\/(jpeg|png|webp);base64,)/.test(f) ? `<div class="deco foto" style="background-image:url('${esc(f).replace(/'/g, "%27")}')"></div>` : `<div class="deco foto">${ORNEK_SAHNE}</div>`;
        return `${gorsel}<div class="deco perde"></div><div class="deco cizgi"></div>`; } },
    { id: "pamuk", eski: true, ad: "Pamuk Şeker", mini: ["#fde9ee", "#b04a6c", "Parisienne"], hero: kalpler },
    { id: "papatya", eski: true, ad: "Papatya Sabahı", mini: ["#fbf7e9", "#5d6b3a", "Great Vibes"], hero: papatyalar },
    { id: "gece", eski: true, ad: "Yıldızlı Gece", mini: ["#141a2e", "#d1ad6b", "Italiana"], hero: () => `<div class="deco frame"></div>${stars()}` },
    { id: "seftali", eski: true, ad: "Şeftali Çiçeği", mini: ["#fdf1ea", "#b0573f", "Great Vibes"], hero: () => `<div class="deco lek a"></div><div class="deco lek b"></div>${dal(40, 4, 0, 1)}${dal(-12, 150, 180, .9)}` },
    { id: "lavanta", eski: true, ad: "Lavanta Rüzgârı", mini: ["#f3effa", "#5b4a86", "Pinyon Script"], hero: () => `${buket(-6, 122, 24, .95)}${buket(88, -30, 204, .6)}` },
    { id: "gul", eski: true, ad: "Pudra Gülü", mini: ["#f3e6e3", "#a8676b", "Great Vibes"], hero: () => `<div class="deco arch"></div>` },
    { id: "nane", eski: true, ad: "Nane Şekeri", mini: ["#e6f4ee", "#2f6656", "Parisienne"], hero: () => `<div class="deco serit ust"></div><div class="deco serit alt"></div><div class="deco fiyonk">${HEART("#fff")}</div>` },
    { id: "ege", eski: true, ad: "Ege Çinisi", mini: ["#fbfaf6", "#2a4c9a", "Marcellus"], hero: () => `<div class="deco tile top" style="background-image:${TILE}"></div><div class="deco tile bot" style="background-image:${TILE}"></div>` },
    { id: "mono", eski: true, ad: "Siyah İnci", mini: ["#141414", "#fbfbfa", "Bodoni Moda"], hero: () => `<div class="deco hbar" style="top:12cqw"></div><div class="deco hbar" style="bottom:12cqw"></div>` },
    // ---- Özel gün koleksiyonu (düğün/nişan/kına/söz listelerinde görünmez) ----
    { id: "sehzade", ad: "Şehzade", ozel: true, buyuk: true, yeni: true, mini: ["#12204a", "#e3c57f", "Cinzel"], hero: () => `${takimyildiz()}<div class="deco cerceve"></div><div class="deco tac">${TAC("#e3c57f", "#12204a")}</div><div class="deco pr a">${PARILTI}</div><div class="deco pr b">${PARILTI}</div><div class="deco pr c">${PARILTI}</div>` },
    { id: "minik", ad: "Minik Şehzade", ozel: true, yeni: true, mini: ["#f7f2e7", "#24407e", "Great Vibes"], hero: () => `<div class="deco bayrak">${BAYRAK(["#24407e", "#d2a64b", "#b8312f", "#7fa3c8"])}</div><div class="deco tac">${TAC("#d2a64b", "#24407e")}</div><div class="deco ince-cer"></div>` },
    { id: "balon", ad: "Balon Partisi", ozel: true, yeni: true, mini: ["#fff7ef", "#e0617a", "Caveat"], hero: () => `${konfeti(["#f6a5b6", "#8ccbe8", "#f7cf6b", "#a7d8b0", "#c7a8e8"], 22)}${[[4, 10, 20, "#f28da3", -8], [76, 6, 18, "#7fc4e6", 7], [62, 24, 13, "#f5c95c", 4], [14, 136, 15, "#a2d6ad", -5], [78, 128, 17, "#c4a2e6", 8]].map(([x, y, w, c, r], i) => `<div class="deco balon" style="left:${x}cqw;top:${y}cqw;width:${w}cqw;--r:${r}deg;animation-delay:${-i * 1.3}s">${BALON(c)}</div>`).join("")}` },
    { id: "pasta", ad: "Pasta ve Mum", ozel: true, yeni: true, mini: ["#f9ebe7", "#8c4a55", "Great Vibes"], hero: () => `${konfeti(["#e9a6ae", "#e7c98d", "#b9cfe0", "#d8b4d6"], 16)}<div class="deco pasta">${PASTA}</div><div class="deco ince-cer"></div>` },
    { id: "bulut", ad: "Bulutların Üstü", ozel: true, yeni: true, mini: ["#eef3f7", "#55657f", "Allura"], hero: () => `${[[-10, 30, 44, 0], [62, 18, 46, 1], [-6, 150, 40, 2], [64, 158, 42, 3]].map(([x, y, w, i]) => `<div class="deco bulut" style="left:${x}cqw;top:${y}cqw;width:${w}cqw;animation-delay:${-i * 3}s">${BULUT}</div>`).join("")}${[[18, 0, 46, "#e7bf7b", 0], [32, 0, 30, "#e5b3bd", 1], [68, 0, 38, "#a9c2dd", 2], [82, 0, 26, "#e7bf7b", 3]].map(([x, y, uz, c, i]) => `<div class="deco asili" style="left:${x}cqw;top:${y}cqw;width:5cqw;animation-delay:${-i * .9}s">${ASILI_YILDIZ(uz, c)}</div>`).join("")}<div class="deco hilal">${HILAL}</div>` },
    { id: "nur", ad: "Nur", ozel: true, buyuk: true, yeni: true, mini: ["#0f3a2e", "#d8b46a", "Cinzel"], hero: () => `<div class="deco geo" style="background-image:${GEOMETRI}"></div><div class="deco kemer">${KEMER}</div><div class="deco cami">${CAMI("#d8b46a")}</div><div class="deco kandil sol">${KANDIL("#d8b46a")}</div><div class="deco kandil sag">${KANDIL("#d8b46a")}</div>` }
  ];
  const DUGUN_TURLER = ["Düğün", "Nişan", "Söz", "Kına"];
  const OZEL_TURLER = ["Sünnet", "Doğum Günü", "Baby Shower", "Mevlit"];
  const OZEL = typeof window !== "undefined" && !!window.LAVIE_OZEL; // Özel gün sayfası: tür ve tasarım listeleri ayrı
  const TURLER = OZEL ? OZEL_TURLER : DUGUN_TURLER;
  const TUM_TURLER = DUGUN_TURLER.concat(OZEL_TURLER);
  const ozelMi = tur => OZEL_TURLER.includes(tur);
  // Davetiyedeki isimler: düğün türlerinde "Elif & Burak", özel günlerde tek isim
  const adlar = d => ozelMi(d && d.tur) ? String((d && d.gelin) || "") : `${(d && d.gelin) || ""} & ${(d && d.damat) || ""}`;
  // Özel günlerde örnek bilgiler (önizleme ve örnek davetiye)
  const ORNEK_OZEL = {
    "Sünnet": { gelin: "Emir", damat: "", aile: "Yılmaz ailesi", not: "Oğlumuz Emir'in sünnet düğününde sizleri de aramızda görmekten mutluluk duyarız.", mekan: "Dragos Kır Bahçesi", tasarim: "sehzade" },
    "Doğum Günü": { gelin: "Defne", damat: "3 yaşında!", aile: "", not: "Defne'nin doğum günü partisinde sizi de aramızda görmek isteriz. Bol oyun, bol pasta!", mekan: "Minik Adımlar Oyun Evi", tasarim: "balon" },
    "Baby Shower": { gelin: "Ada", damat: "yolda", aile: "", not: "Minik kızımız Ada'yı beklerken bu mutluluğu sizinle paylaşmak istiyoruz.", mekan: "Bahçe Kafe", tasarim: "bulut" },
    "Mevlit": { gelin: "Ahmet Yılmaz", damat: "ruhuna okunacaktır", aile: "Yılmaz ailesi", not: "Merhum babamız Ahmet Yılmaz'ın ruhuna okunacak Mevlid-i Şerif'e teşriflerinizi rica ederiz.", mekan: "Kartal Merkez Camii", tasarim: "nur" }
  };
  const YAZILAR = [["", "Tasarımın yazısı", null], ["el", "El yazısı", "Great Vibes"], ["zarif", "Zarif", "Pinyon Script"], ["klasik", "Klasik", "Cormorant Garamond"], ["modern", "Modern", "Italiana"], ["bodoni", "Moda", "Bodoni Moda"], ["sade", "Sade", "Marcellus"]];
  const KATILIM_NOTLARI = ["Çocuklarımıza iyi uykular dileriz.", "Lütfen katılım durumunuzu düğünden bir hafta önce bildiriniz.", "Davetiyemiz kişiye özeldir.", "Kıyafet önerisi: şık ve açık renkler."];
  // Türe göre örnek program akışı (örnek davetiyelerde ve önizlemede)
  const ORNEK_PROGRAM = {
    "Düğün": "19:30 Karşılama\n20:00 Nikâh töreni\n20:30 Akşam yemeği\n22:00 Eğlence",
    "Nişan": "19:30 Karşılama\n20:00 Nişan töreni\n20:30 Akşam yemeği\n22:00 Eğlence",
    "Kına": "19:30 Karşılama\n20:30 Kına töreni\n21:00 İkramlar\n22:00 Eğlence",
    "Söz": "18:30 Karşılama\n19:00 Söz töreni\n19:30 İkramlar\n20:30 Sohbet",
    "Sünnet": "14:00 Karşılama\n15:00 Sünnet töreni\n16:00 Yemek\n18:00 Eğlence",
    "Doğum Günü": "15:00 Karşılama\n15:30 Oyunlar\n16:30 Pasta kesimi\n17:00 Eğlence",
    "Baby Shower": "14:00 Karşılama\n14:30 Oyunlar\n15:30 Hediyeler\n16:00 Pasta ve ikram",
    "Mevlit": "13:30 Karşılama\n14:00 Kur'an-ı Kerim tilaveti\n14:30 Mevlid-i Şerif\n15:30 İkram"
  };
  const UST = { "Düğün": "Evleniyoruz", "Nişan": "Nişanlanıyoruz", "Kına": "Kına gecemize davetlisiniz", "Söz": "Söz törenimize davetlisiniz",
    "Sünnet": "Sünnet düğünümüze davetlisiniz", "Doğum Günü": "Doğum günü partimize davetlisiniz", "Baby Shower": "Baby shower'ımıza davetlisiniz", "Mevlit": "Mevlid-i Şerif'e davetlisiniz" };
  // IBAN: TR + 24 rakam ve mod-97 kontrolü
  const ibanTemiz = v => String(v || "").replace(/\s+/g, "").toUpperCase();
  function ibanGecerli(v) {
    const i = ibanTemiz(v);
    if (!/^TR\d{24}$/.test(i)) return false;
    const n = (i.slice(4) + i.slice(0, 4)).replace(/[A-Z]/g, c => String(c.charCodeAt(0) - 55));
    let k = 0; for (const ch of n) k = (k * 10 + Number(ch)) % 97;
    return k === 1;
  }
  const ibanYaz = v => ibanTemiz(v).replace(/(.{4})/g, "$1 ").trim();
  // Takvime ekle: Google Takvim linki ve .ics dosyası
  function takvimBilgi(d) {
    const t = hedef(d); if (!t) return null;
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const iki = n => String(n).padStart(2, "0");
    const yerel = x => `${x.getFullYear()}${iki(x.getMonth() + 1)}${iki(x.getDate())}`;
    const yerelSaat = x => `${yerel(x)}T${iki(x.getHours())}${iki(x.getMinutes())}00`;
    const bitis = new Date(t.getTime() + (saatVar ? 4 * 3600e3 : 864e5));
    return { baslik: `${adlar(d)} · ${d.tur || "Davet"}`, bas: saatVar ? yerelSaat(t) : yerel(t), son: saatVar ? yerelSaat(bitis) : yerel(bitis),
      yer: [d.mekan, d.adres].filter(Boolean).join(", "), aciklama: (typeof location !== "undefined" ? location.href : "") };
  }
  function googleTakvim(d) {
    const b = takvimBilgi(d); if (!b) return "";
    return "https://calendar.google.com/calendar/render?" + new URLSearchParams({ action: "TEMPLATE", text: b.baslik, dates: `${b.bas}/${b.son}`, details: b.aciklama, location: b.yer, ctz: "Europe/Istanbul" }).toString();
  }
  function icsIndir(d) {
    const b = takvimBilgi(d); if (!b) return;
    const k = s => String(s || "").replace(/[\\;,]/g, m => "\\" + m).replace(/\n/g, "\\n");
    const tarihli = b.bas.includes("T") ? `DTSTART;TZID=Europe/Istanbul:${b.bas}\r\nDTEND;TZID=Europe/Istanbul:${b.son}` : `DTSTART;VALUE=DATE:${b.bas}\r\nDTEND;VALUE=DATE:${b.son}`;
    const ics = `BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//LaVie Davetiye//TR\r\nBEGIN:VEVENT\r\nUID:${Date.now()}@laviedavetiye.com\r\nDTSTAMP:${new Date().toISOString().replace(/[-:]/g, "").slice(0, 15)}Z\r\n${tarihli}\r\nSUMMARY:${k(b.baslik)}\r\nLOCATION:${k(b.yer)}\r\nDESCRIPTION:${k(b.aciklama)}\r\nBEGIN:VALARM\r\nTRIGGER:-P1D\r\nACTION:DISPLAY\r\nDESCRIPTION:${k(b.baslik)}\r\nEND:VALARM\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n`;
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar;charset=utf-8" }));
    a.download = "davetiye.ics"; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }

  function hedef(d) {
    let tr = String(d.tarih || "").trim();
    if (!tr) return null;
    const m = tr.match(/^(\d{1,2})[./-](\d{1,2})[./-](\d{4})$/); // 12.06.2027 biçimi
    if (m) tr = `${m[3]}-${m[2].padStart(2, "0")}-${m[1].padStart(2, "0")}`;
    const saat = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim()) ? String(d.saat).trim().replace(".", ":").padStart(5, "0") : "00:00";
    const t = new Date(tr + "T" + saat);
    return isNaN(t) ? null : t;
  }
  function uzunTarih(d) { const t = hedef(d); return t ? t.toLocaleDateString(yerel(), { day: "numeric", month: "long", year: "numeric" }) : ""; }
  function gun(d) { const t = hedef(d); return t ? t.toLocaleDateString(yerel(), { weekday: "long" }) : ""; }
  function haritaLinki(d) {
    const l = String(d.konum || "").trim();
    if (/^https:\/\/(maps\.app\.goo\.gl|goo\.gl\/maps|(www\.)?google\.[a-z.]+\/maps|maps\.google\.)/i.test(l)) return l;
    return "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(((d.mekan || "") + " " + (d.adres || "")).trim());
  }


  // ---- Yabancı dil desteği (Premium): şablon metinleri çevrilir, misafirin/çiftin yazdıkları olduğu gibi kalır ----
  // Sıra: en, de, ru, fr, es
  const DILLER = ["en", "de", "ru", "fr", "es"];
  const SOZ = [["Bu güzel günümüzde sizleri de aramızda görmekten mutluluk duyarız.", "We would be delighted to have you with us on our special day.", "Wir würden uns sehr freuen, Sie an unserem besonderen Tag bei uns zu haben.", "Мы будем счастливы видеть вас рядом с нами в наш особенный день.", "Nous serions ravis de vous compter parmi nous en ce jour si spécial.", "Nos encantaría contar con vuestra presencia en nuestro día especial."], ["Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.", "We would be delighted to have you with us on our special day.", "Wir würden uns sehr freuen, Sie an unserem besonderen Tag bei uns zu haben.", "Мы будем счастливы видеть вас рядом с нами в наш особенный день.", "Nous serions ravis de vous compter parmi nous en ce jour si spécial.", "Nos encantaría contar con vuestra presencia en nuestro día especial."], ["Bu güzel günümüzde sizleri de aramızda görmek isteriz", "We would love to have you with us on our special day", "Wir möchten unseren besonderen Tag mit Ihnen feiern", "Мы хотим разделить с вами наш особенный день", "Nous aimerions partager ce jour spécial avec vous", "Queremos compartir nuestro día especial con vosotros"], ["Bu mutlu günümüzde sizleri de aramızda görmek isteriz", "We would love to have you with us on our happy day", "Wir möchten unseren glücklichsten Tag mit Ihnen feiern", "Мы хотим разделить с вами самый счастливый день", "Nous aimerions partager ce jour heureux avec vous", "Queremos compartir nuestro día más feliz con vosotros"], ["Bizim için en güzel hediye, o gün yanımızda olmanız. Yine de hediye göndermek isteyenler için:", "Your presence is the greatest gift of all. If you still wish to send a gift:", "Ihre Anwesenheit ist das schönste Geschenk. Wer uns dennoch etwas schenken möchte:", "Ваше присутствие — лучший подарок для нас. Если вы всё же хотите сделать подарок:", "Votre présence est le plus beau des cadeaux. Si vous souhaitez tout de même nous gâter :", "Vuestra presencia es el mejor regalo. Si aun así deseáis hacernos un regalo:"], ["Bize güzel bir not bırakın, ömür boyu saklayalım.", "Leave us a sweet note — we'll treasure it forever.", "Hinterlassen Sie uns ein paar liebe Worte – wir bewahren sie für immer auf.", "Оставьте нам тёплые слова — мы сохраним их навсегда.", "Laissez-nous un petit mot, nous le garderons précieusement.", "Dejadnos unas bonitas palabras; las guardaremos para siempre."], ["Çektiğiniz fotoğrafları bizimle paylaşmak için albumBümüze yükleyebilirsiniz.", "Share the photos you take with us by uploading them to our album.", "Teilen Sie Ihre Fotos mit uns und laden Sie sie in unser Album hoch.", "Поделитесь с нами своими фотографиями — загрузите их в наш альбом.", "Partagez vos photos avec nous en les ajoutant à notre album.", "Compartid vuestras fotos con nosotros subiéndolas a nuestro álbum."], ["Çektiğiniz fotoğrafları bizimle paylaşmak için lütfen tıklayınız.", "Tap here to share the photos you take with us.", "Tippen Sie hier, um Ihre Fotos mit uns zu teilen.", "Нажмите, чтобы поделиться с нами своими фотографиями.", "Touchez ici pour partager vos photos avec nous.", "Toca aquí para compartir tus fotos con nosotros."], ["Lütfen <u>katılım durumunuzu</u> bildirmeyi unutmayınız.", "Please don’t forget to <u>let us know</u> if you can attend.", "Bitte vergessen Sie nicht, uns <u>Ihre Teilnahme</u> mitzuteilen.", "Пожалуйста, не забудьте <u>подтвердить участие</u>.", "N’oubliez pas de nous <u>confirmer votre présence</u>.", "No olvide <u>confirmar su asistencia</u>."], ["Düğün mekanını harita üzerinde görmek için lütfen tıklayınız.", "Tap here to see the venue on the map.", "Tippen Sie hier, um den Ort auf der Karte zu sehen.", "Нажмите, чтобы увидеть место на карте.", "Touchez ici pour voir le lieu sur la carte.", "Toca aquí para ver el lugar en el mapa."], ["Konumu Haritada Açmak İçin Tıklayınız", "Tap to open the location on the map", "Tippen Sie hier, um den Ort auf der Karte zu öffnen", "Нажмите, чтобы открыть место на карте", "Touchez ici pour ouvrir le lieu sur la carte", "Toca aquí para abrir la ubicación en el mapa"], ["Mekânı harita üzerinde görmek için lütfen tıklayınız.", "Tap here to see the venue on the map.", "Tippen Sie hier, um den Ort auf der Karte zu sehen.", "Нажмите, чтобы увидеть место на карте.", "Touchez ici pour voir le lieu sur la carte.", "Toca aquí para ver el lugar en el mapa."], ["Teşekkürler! Mesajınız çiftimizin onayından sonra deftere eklenecek.", "Thank you! Your message will appear once the couple approves it.", "Danke! Ihre Nachricht erscheint, sobald das Paar sie freigegeben hat.", "Спасибо! Ваше сообщение появится после одобрения пары.", "Merci ! Votre message apparaîtra après validation par les mariés.", "¡Gracias! Tu mensaje aparecerá cuando la pareja lo apruebe."], ["Teşekkürler, mesajınız deftere eklendi.", "Thank you, your message has been added.", "Danke, Ihre Nachricht wurde hinzugefügt.", "Спасибо, ваше сообщение добавлено.", "Merci, votre message a bien été ajouté.", "Gracias, tu mensaje se ha añadido."], ["Teşekkürler, sizi aramızda görmek için sabırsızlanıyoruz.", "Thank you — we can't wait to celebrate with you!", "Danke – wir freuen uns schon sehr auf Sie!", "Спасибо! С нетерпением ждём встречи с вами!", "Merci, nous avons hâte de célébrer avec vous !", "¡Gracias! Estamos deseando celebrarlo con vosotros."], ["Yanıt gönderilemedi. İnternet bağlantınızı kontrol edip tekrar deneyin.", "Your reply could not be sent. Please check your connection and try again.", "Ihre Antwort konnte nicht gesendet werden. Bitte prüfen Sie Ihre Verbindung und versuchen Sie es erneut.", "Не удалось отправить ответ. Проверьте подключение к интернету и попробуйте снова.", "Votre réponse n'a pas pu être envoyée. Vérifiez votre connexion et réessayez.", "No se pudo enviar tu respuesta. Comprueba tu conexión e inténtalo de nuevo."], ["Lütfen adınızı ve mesajınızı yazın.", "Please enter your name and message.", "Bitte geben Sie Ihren Namen und Ihre Nachricht ein.", "Пожалуйста, укажите имя и сообщение.", "Veuillez indiquer votre nom et votre message.", "Escribe tu nombre y tu mensaje."], ["Mesaj gönderilemedi, tekrar deneyin.", "Message could not be sent, please try again.", "Nachricht konnte nicht gesendet werden, bitte erneut versuchen.", "Не удалось отправить сообщение, попробуйте ещё раз.", "Le message n'a pas pu être envoyé, veuillez réessayer.", "No se pudo enviar el mensaje, inténtalo de nuevo."], ["Bu mutlu güne ortak olan herkese teşekkür ederiz.", "Thank you to everyone who shared this happy day with us.", "Danke an alle, die diesen glücklichen Tag mit uns geteilt haben.", "Спасибо всем, кто разделил с нами этот счастливый день.", "Merci à tous ceux qui ont partagé ce jour heureux avec nous.", "Gracias a todos los que compartisteis este día tan feliz con nosotros."], ["Yanıtınız için teşekkürler.", "Thank you for your reply.", "Danke für Ihre Antwort.", "Спасибо за ваш ответ.", "Merci pour votre réponse.", "Gracias por tu respuesta."], ["Lütfen adınızı yazın.", "Please enter your name.", "Bitte geben Sie Ihren Namen ein.", "Пожалуйста, укажите ваше имя.", "Veuillez indiquer votre nom.", "Escribe tu nombre."], ["LaVie Davetiye ile hazırlandı", "Made with LaVie Davetiye", "Erstellt mit LaVie Davetiye", "Создано с LaVie Davetiye", "Réalisé avec LaVie Davetiye", "Hecho con LaVie Davetiye"], ["Bolca Eğlenmeye Kalan Süre", "Countdown to the Celebration", "Countdown bis zur Feier", "До праздника осталось", "Compte à rebours de la fête", "Cuenta atrás para la fiesta"], ["Büyük Güne Kalan Süre", "Countdown to the Big Day", "Countdown zum großen Tag", "До главного дня осталось", "Compte à rebours du grand jour", "Cuenta atrás para el gran día"], ["Güzel Güne Kalan Süre", "Countdown to Our Day", "Countdown zu unserem Tag", "До нашего дня осталось", "Compte à rebours de notre jour", "Cuenta atrás para nuestro día"], ["Google Maps'te Aç", "Open in Google Maps", "In Google Maps öffnen", "Открыть в Google Картах", "Ouvrir dans Google Maps", "Abrir en Google Maps"], ["Müziği aç veya kapat", "Play or pause music", "Musik ein- oder ausschalten", "Включить или выключить музыку", "Lire ou mettre en pause la musique", "Reproducir o pausar la música"], ["Dinlemek için tıklayın", "Tap to listen", "Zum Anhören tippen", "Нажмите, чтобы послушать", "Touchez pour écouter", "Toca para escuchar"], ["Size bir davetiyemiz var", "You're invited", "Sie sind eingeladen", "Вы приглашены", "Vous êtes invités", "Estás invitado"], ["Bir davetiyeniz var", "You're invited", "Sie sind eingeladen", "Вы приглашены", "Vous êtes invités", "Estás invitado"], ["Düğün törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "We would be delighted to have you with us at our wedding.", "Wir würden uns sehr freuen, Sie bei unserer Hochzeit dabeizuhaben.", "Мы будем счастливы видеть вас на нашей свадьбе.", "Nous serions ravis de vous compter parmi nous à notre mariage.", "Nos encantaría contar con vuestra presencia en nuestra boda."], ["Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "We would be delighted to have you with us at our engagement.", "Wir würden uns sehr freuen, Sie bei unserer Verlobung dabeizuhaben.", "Мы будем счастливы видеть вас на нашей помолвке.", "Nous serions ravis de vous compter parmi nous à nos fiançailles.", "Nos encantaría contar con vuestra presencia en nuestro compromiso."], ["Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "We would be delighted to have you with us at our henna night.", "Wir würden uns sehr freuen, Sie bei unserer Henna-Nacht dabeizuhaben.", "Мы будем счастливы видеть вас на нашем вечере хны.", "Nous serions ravis de vous compter parmi nous à notre nuit du henné.", "Nos encantaría contar con vuestra presencia en nuestra noche de henna."], ["Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "We would be delighted to have you with us at our promise ceremony.", "Wir würden uns sehr freuen, Sie bei unserer Versprechensfeier dabeizuhaben.", "Мы будем счастливы видеть вас на нашей церемонии обещания.", "Nous serions ravis de vous compter parmi nous à notre cérémonie de promesse.", "Nos encantaría contar con vuestra presencia en nuestra ceremonia de promesa."], ["Konumu haritada aç", "Open the map", "Karte öffnen", "Открыть карту", "Ouvrir la carte", "Abrir el mapa"], ["Yol tarifi almak için tıklayınız", "Tap for directions", "Für die Wegbeschreibung tippen", "Нажмите, чтобы проложить маршрут", "Touchez pour l’itinéraire", "Toca para ver cómo llegar"], ["Size bir mektup var", "You have a letter", "Sie haben Post", "Вам письмо", "Vous avez une lettre", "Tienes una carta"], ["Açmak için lütfen tıklayın", "Tap to open", "Zum Öffnen tippen", "Нажмите, чтобы открыть", "Touchez pour ouvrir", "Toca para abrir"], ["Açmak için tıklayınız", "Tap to open", "Zum Öffnen tippen", "Нажмите, чтобы открыть", "Touchez pour ouvrir", "Toca para abrir"], ["Açmak için dokunun", "Tap to open", "Zum Öffnen tippen", "Нажмите, чтобы открыть", "Touchez pour ouvrir", "Toca para abrir"], ["Davetiyeyi aç", "Open the invitation", "Einladung öffnen", "Открыть приглашение", "Ouvrir l'invitation", "Abrir la invitación"], ["Davetiye zarfı", "Invitation envelope", "Einladungsumschlag", "Конверт с приглашением", "Enveloppe d'invitation", "Sobre de invitación"], ["Konum haritası", "Location map", "Lageplan", "Карта места", "Plan d'accès", "Mapa de ubicación"], ["Maalesef katılamayacağım", "Sorry, I can't attend", "Leider kann ich nicht kommen", "К сожалению, не смогу прийти", "Malheureusement, je ne pourrai pas venir", "Lo siento, no podré asistir"], ["Katılacağım", "I'll attend", "Ich komme gerne", "Я приду", "Je serai présent(e)", "Asistiré"], ["Yanıtımı gönder", "Send my reply", "Antwort senden", "Отправить ответ", "Envoyer ma réponse", "Enviar mi respuesta"], ["Adınız soyadınız", "Your full name", "Vor- und Nachname", "Имя и фамилия", "Prénom et nom", "Nombre y apellidos"], ["Kişi sayısı", "Number of guests", "Anzahl der Gäste", "Количество гостей", "Nombre d'invités", "Número de invitados"], ["Mesajınız", "Your message", "Ihre Nachricht", "Ваше сообщение", "Votre message", "Tu mensaje"], ["Mesaj bırak", "Leave a message", "Nachricht hinterlassen", "Оставить сообщение", "Laisser un message", "Dejar un mensaje"], ["IBAN'ı kopyala", "Copy IBAN", "IBAN kopieren", "Скопировать IBAN", "Copier l'IBAN", "Copiar IBAN"], ["Kopyalandı ✓", "Copied ✓", "Kopiert ✓", "Скопировано ✓", "Copié ✓", "Copiado ✓"], ["Seçildi, kopyalayın", "Selected — copy it", "Markiert – bitte kopieren", "Выделено — скопируйте", "Sélectionné, copiez-le", "Seleccionado, cópialo"], ["Gönderiliyor...", "Sending...", "Wird gesendet...", "Отправка...", "Envoi...", "Enviando..."], ["Düğün Programı", "Wedding Schedule", "Ablauf der Hochzeit", "Программа свадьбы", "Programme du mariage", "Programa de la boda"], ["Nişan Programı", "Engagement Schedule", "Ablauf der Verlobung", "Программа помолвки", "Programme des fiançailles", "Programa del compromiso"], ["Söz Programı", "Promise Ceremony Schedule", "Ablauf der Versprechensfeier", "Программа церемонии обещания", "Programme de la cérémonie de promesse", "Programa de la ceremonia de promesa"], ["Kına Programı", "Henna Night Schedule", "Ablauf der Henna-Nacht", "Программа вечера хны", "Programme de la nuit du henné", "Programa de la noche de henna"], ["Evleniyoruz", "We're getting married", "Wir heiraten", "Мы женимся", "Nous nous marions", "Nos casamos"], ["Nişanlanıyoruz", "We're getting engaged", "Wir verloben uns", "Мы обручаемся", "Nous nous fiançons", "Nos comprometemos"], ["Kına gecesi", "Henna night", "Henna-Nacht", "Вечер хны", "Nuit du henné", "Noche de henna"], ["Söz töreni", "Promise ceremony", "Versprechensfeier", "Церемония обещания", "Cérémonie de promesse", "Ceremonia de promesa"], ["Takvime ekleyin", "Add to calendar", "Zum Kalender hinzufügen", "Добавить в календарь", "Ajouter au calendrier", "Añadir al calendario"], ["Apple / Diğer", "Apple / Other", "Apple / Andere", "Apple / Другие", "Apple / Autre", "Apple / Otro"], ["Aşağı kaydırın", "Scroll down", "Nach unten scrollen", "Листайте вниз", "Faites défiler", "Desliza hacia abajo"], ["Fotoğrafınız", "Your photo", "Ihr Foto", "Ваше фото", "Votre photo", "Tu foto"], ["Katılım Bildirimi", "RSVP", "Zu- oder Absage", "Подтверждение участия", "RSVP", "Confirmación de asistencia"], ["Hatıra Defteri", "Guestbook", "Gästebuch", "Гостевая книга", "Livre d'or", "Libro de firmas"], ["Teşekkür Ederiz", "Thank You", "Vielen Dank", "Спасибо", "Merci", "Gracias"], ["Fotoğraf yükle", "Upload photos", "Fotos hochladen", "Загрузить фото", "Ajouter des photos", "Subir fotos"], ["İçin tıklayınız", "Tap to open", "Zum Öffnen tippen", "Нажмите", "Touchez ici", "Toca aquí"], ["için tıklayınız", "tap to open", "zum Öffnen tippen", "нажмите, чтобы открыть", "touchez pour ouvrir", "toca para abrir"], ["Ve o gün geldi", "The day has come", "Der Tag ist gekommen", "Этот день настал", "Le grand jour est arrivé", "Ha llegado el día"]];
  // Kısa kelimeler yalnızca etiket içinde tam eşleşirse çevrilir (kullanıcı metnine dokunmamak için)
  const SOZ_ETIKET = [["Geri Sayım", "Countdown", "Countdown", "Обратный отсчёт", "Compte à rebours", "Cuenta atrás"], ["Dress Code", "Dress Code", "Dresscode", "Дресс-код", "Code vestimentaire", "Código de vestimenta"], ["Program Akışı", "Schedule", "Ablauf", "Программа", "Programme", "Programa"], ["Katılım Formu", "RSVP", "Zu- oder Absage", "Подтверждение участия", "RSVP", "Confirmación de asistencia"], ["Detaylar", "Details", "Details", "Подробности", "Détails", "Detalles"], ["Program", "Schedule", "Ablauf", "Программа", "Programme", "Programa"], ["Hediye", "Gift", "Geschenk", "Подарок", "Cadeau", "Regalo"], ["Fotoğraf", "Photos", "Fotos", "Фото", "Photos", "Fotos"], ["Saat", "Time", "Uhrzeit", "Время", "Heure", "Hora"], ["Katılım", "RSVP", "Zusage", "Участие", "RSVP", "Asistencia"], ["1 kişi", "1 guest", "1 Person", "1 гость", "1 personne", "1 persona"], ["2 kişi", "2 guests", "2 Personen", "2 гостя", "2 personnes", "2 personas"], ["3 kişi", "3 guests", "3 Personen", "3 гостя", "3 personnes", "3 personas"], ["4 kişi", "4 guests", "4 Personen", "4 гостя", "4 personnes", "4 personas"], ["5+ kişi", "5+ guests", "5+ Personen", "5+ гостей", "5+ personnes", "5+ personas"], ["Davetiyemiz", "Our invitation", "Unsere Einladung", "Наше приглашение", "Notre invitation", "Nuestra invitación"], ["Gelin", "Bride", "Braut", "Невеста", "Mariée", "Novia"], ["Damat", "Groom", "Bräutigam", "Жених", "Marié", "Novio"], ["MEKÂN", "VENUE", "ORT", "МЕСТО", "LIEU", "LUGAR"], ["SAAT", "TIME", "UHRZEIT", "ВРЕМЯ", "HEURE", "HORA"], ["Zümrüt", "Emerald", "Smaragd", "Изумруд", "Émeraude", "Esmeralda"], ["Bordo", "Burgundy", "Bordeaux", "Бордо", "Bordeaux", "Burdeos"], ["Kiremit", "Terracotta", "Terrakotta", "Терракота", "Terracotta", "Terracota"], ["Altın", "Gold", "Gold", "Золото", "Or", "Oro"], ["Pembe", "Pink", "Rosa", "Розовый", "Rose", "Rosa"]]
  const SOZ_EK = {"ve": ["and", "und", "и", "et", "y"], "aria": ["Attendance", "Teilnahme", "Участие", "Présence", "Asistencia"], "ad": ["Your name", "Ihr Name", "Ваше имя", "Votre nom", "Tu nombre"], "sayac": [["Days", "Hours", "Minutes", "Seconds"], ["Tage", "Stunden", "Minuten", "Sekunden"], ["Дни", "Часы", "Минуты", "Секунды"], ["Jours", "Heures", "Minutes", "Secondes"], ["Días", "Horas", "Minutos", "Segundos"]], "oner": ["Love this invitation? Create your own digital invitation with", "Gefällt Ihnen diese Einladung? Erstellen Sie Ihre eigene digitale Einladung mit", "Понравилось приглашение? Создайте своё цифровое приглашение с", "Vous aimez cette invitation ? Créez la vôtre avec", "¿Te gusta esta invitación? Crea la tuya con"], "yerel": ["en-GB", "de-DE", "ru-RU", "fr-FR", "es-ES"]};
  const SOZ_MAP = new Map(SOZ.concat(SOZ_ETIKET).map(r => [r[0], r.slice(1)]));
  const PRO_TASARIM_ID = ["bordo", "galeri", "dantel", "avize", "kugu", "bahce", "yildiz", "ortanca", "kabin", "mavimuhur", "kinaperde", "kabuk", "gulmuhur"];
  // Davetiyenin dili: "" (Türkçe) ya da DILLER'den biri; yalnızca Premium tasarımlarda
  const dilOf = d => !!d && DILLER.includes(d.dil) && PRO_TASARIM_ID.includes(d.tasarim) ? d.dil : "";
  const enMi = d => !!dilOf(d);
  const tx = (s, dil) => { const i = DILLER.indexOf(dil); return i < 0 ? s : ((SOZ_MAP.get(s) || [])[i] || s); };
  function cevir(h, dil) {
    const i = DILLER.indexOf(dil); if (i < 0) return h;
    for (const r of SOZ) h = h.split(r[0]).join(r[i + 1]);
    for (const r of SOZ_ETIKET) h = h.split(">" + r[0] + "<").join(">" + r[i + 1] + "<");
    return h.replace(/<span class="b-ve">ve<\/span>/g, `<span class="b-ve">${SOZ_EK.ve[i]}</span>`).replace(/aria-label="Katılım"/g, `aria-label="${SOZ_EK.aria[i]}"`)
      .replace(/placeholder="Adınız" aria-label="Adınız"/g, `placeholder="${SOZ_EK.ad[i]}" aria-label="${SOZ_EK.ad[i]}"`).replace(/class="cd" data-t=/g, `class="cd" data-l="${dil}" data-t=`);
  }
  let DIL = ""; // uzunTarih/gun bu render için hangi dilde yazsın
  const yerel = () => { const i = DILLER.indexOf(DIL); return i < 0 ? "tr-TR" : SOZ_EK.yerel[i]; };

  // Ortak bölümler (her tasarımda aynı form ve düğmeler; ciz() bunlara bağlanır)
  const katilimBlok = (d, baslik) => `<section><h3>${baslik || "Katılım"}</h3>
        ${d.katilimNotu ? `<p class="knot">${esc(d.katilimNotu)}</p>` : ""}
        <form class="rsvp">
          <input name="isim" placeholder="Adınız soyadınız" aria-label="Adınız soyadınız" maxlength="80" required>
          <select name="kisi" aria-label="Kişi sayısı"><option value="1">1 kişi</option><option value="2">2 kişi</option><option value="3">3 kişi</option><option value="4">4 kişi</option><option value="5">5+ kişi</option></select>
          <select name="durum" aria-label="Katılım"><option value="Katılacak">Katılacağım</option><option value="Katılamayacak">Maalesef katılamayacağım</option></select>
          <button class="ibtn solid" type="submit">Yanıtımı gönder</button>
          <div class="rsvp-ok" hidden></div>
        </form></section>`;
  const hediyeBlok = (d, tur) => `${ibanGecerli(d.iban) ? `<section class="hediye"><h3>${tur === "Mevlit" ? "Hayır ve bağış" : "Hediye"}</h3>
        <p class="hnot">${esc(d.hediyeNotu || (tur === "Mevlit" ? "Hayır yapmak isteyenler için hesap bilgilerimiz:" : "Bizim için en güzel hediye, o gün yanımızda olmanız. Yine de hediye göndermek isteyenler için:"))}</p>
        <div class="iban-kutu">${d.ibanAd ? `<div class="iban-ad">${esc(d.ibanAd)}</div>` : ""}<div class="iban-no">${esc(ibanYaz(d.iban))}</div>
        <button type="button" class="ibtn solid" data-iban="${esc(ibanTemiz(d.iban))}">IBAN'ı kopyala</button></div></section>` : ""}`;
  const defterBlok = (d, ek, tur, baslik) => `${d.defter === "kapali" ? "" : `<section class="defter"><h3>${baslik || "Hatıra Defteri"}</h3>
        <p style="color:var(--soft);margin-bottom:5cqw">${tur === "Mevlit" ? "Dualarınızı ve güzel sözlerinizi bırakın." : "Bize güzel bir not bırakın, ömür boyu saklayalım."}</p>
        <form class="mesaj-f">
          <input name="isim" placeholder="Adınız" aria-label="Adınız" maxlength="60" required>
          <textarea name="mesaj" placeholder="Mesajınız" aria-label="Mesajınız" maxlength="400" rows="3" required></textarea>
          <button class="ibtn solid" type="submit">Mesaj bırak</button>
          <div class="rsvp-ok" hidden></div>
        </form>
        <div class="mesajlar">${(ek.mesajlar || []).map(mesajKart).join("")}</div>
      </section>`}`;
  // Misafirlerin düğün fotoğraflarını yükleyeceği paylaşımlı albumB linki (çiftin Drive/Google Fotoğraflar albumBü)
  const fotoBlok = (d, baslik) => /^https:\/\//i.test(String(d.fotoLink || "")) ? `<section class="foto-pay"><h3>${baslik || "Fotoğraflarınız"}</h3><p>Çektiğiniz fotoğrafları bizimle paylaşmak için albumBümüze yükleyebilirsiniz.</p><a class="ibtn" href="${esc(d.fotoLink)}" target="_blank" rel="noopener">Fotoğraf yükle</a></section>` : "";
  const imzaLink = d => `<a class="lv-imza" href="https://laviedavetiye.com/${d.slug && d.slug !== "ornek" ? "?ref=d-" + esc(d.slug) : ""}" target="_blank" rel="noopener"><span>LaVie Davetiye ile hazırlandı</span></a>`;

  // ---- Bordo Vintage: Canva tasarımından uyarlanan premium şablon (görseller /tasarim/bordo/) ----
  const BG = "/tasarim/bordo/";
  const BORDO_IKON = { kadeh: "kokteyl", yuzuk: "yuzuk", tabak: "tabak", pasta: "pasta" };
  const CERCEVELER = [["cerceve-dikdortgen", 15.5, 12.9, 69, 74.1], ["cerceve-oval", 16.4, 19.8, 67.3, 61.4, "50%"], ["cerceve-kare", 17.7, 14.8, 64.1, 70], ["cerceve-yuvarlak", 13.4, 12, 73.6, 76.9, "50%"], ["Şampanya", "Champagne", "Champagner", "Шампань", "Champagne", "Champán"], ["Lacivert", "Navy", "Marineblau", "Тёмно-синий", "Bleu marine", "Azul marino"], ["Siyah", "Black", "Schwarz", "Чёрный", "Noir", "Negro"], ["Lila", "Lilac", "Flieder", "Сиреневый", "Lilas", "Lila"], ["Adaçayı", "Sage", "Salbeigrün", "Шалфей", "Vert sauge", "Verde salvia"], ["Buz Mavisi", "Ice Blue", "Eisblau", "Ледяной голубой", "Bleu glacier", "Azul hielo"], ["Kahve", "Brown", "Braun", "Коричневый", "Marron", "Marrón"], ["Gümüş", "Silver", "Silber", "Серебро", "Argent", "Plata"]]
  const gecerliFoto = f => /^(https:\/\/|data:image\/(jpeg|png|webp);base64,)/.test(String(f || ""));
  const bimg = (ad, sinif, alt) => `<img class="${sinif || ""}" src="${BG}${ad}.webp" alt="${alt || ""}" loading="lazy" decoding="async">`;
  function bordoAd(isim) {
    const p = String(isim || "").trim().split(/\s+/).filter(Boolean);
    return `<span class="b-bas">${esc(p[0] || "")}</span>${p.length > 1 ? `<span class="b-soy">${esc(p.slice(1).join(" "))}</span>` : ""}`;
  }
  function bordoHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const mono = oz ? `<span class="b-mono tek">${esc(ilk(gelinAd))}</span>` : `<span class="b-mono">${esc(ilk(gelinAd))}<i>${esc(ilk(damatAd))}</i></span>`;
    const tarihNokta = t0 ? [t0.getDate(), t0.getMonth() + 1, t0.getFullYear()].map((x, i) => i < 2 ? String(x).padStart(2, "0") : x).join(".") : "";
    const fotolar = (Array.isArray(d.fotolar) ? d.fotolar : []).filter(gecerliFoto).slice(0, 4);
    // Fotoğraf yoksa önizlemede ve örnek sayfada boş çerçeveler görünür; gerçek davetiyede galeri gizlenir
    const ornekGaleri = !fotolar.length && (d._ornek || d.slug === "ornek");
    const kareler = fotolar.length ? fotolar : ornekGaleri ? [1, 2, 3, 4].map(n => `${BG}ornek-${n}.webp`) : [];
    const galeri = kareler.length ? `<div class="b-galeri n${kareler.length}">${kareler.map((f, i) => { const c = CERCEVELER[i];
        return `<figure class="b-cer c${i + 1}"><div class="b-foto${f ? "" : " bos"}" style="left:${c[1]}%;top:${c[2]}%;width:${c[3]}%;height:${c[4]}%;${c[5] ? `border-radius:${c[5]};` : ""}${f ? `background-image:url('${esc(f).replace(/'/g, "%27")}')` : ""}">${f ? "" : "<span>Fotoğrafınız</span>"}</div>${bimg(c[0])}</figure>`; }).join("")}</div>` : "";
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), saat = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l, ik = BORDO_IKON[akisIkon(ad)];
      const bas = ad.split(/\s+/).map(w => w ? w[0].toLocaleUpperCase(yerel()) + w.slice(1) : w).join(" ");
      return `<div class="b-sat ${i % 2 ? "sol" : "sag"}"><div class="b-pm"><em>${esc(bas)}</em>${saat ? `<strong>${esc(saat.replace(":", " : "))}</strong>` : ""}</div><div class="b-pi">${ik ? bimg(ik) : ""}</div></div>`; }).join("");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const yer = ((d.mekan || "") + " " + (d.adres || "")).trim();
    const harita = yer ? `<div class="b-harita"><iframe title="Konum haritası" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=${encodeURIComponent(yer)}&amp;output=embed"></iframe></div>` : "";
    const ayrac = `<div class="b-ayrac"><i></i><b></b><i></i></div>`;
    return `<div class="inv t-bordo koleksiyon">
      <section class="hero">
        <div class="b-arma">${bimg("arma", "", "Arma")}${mono}</div>
        <div class="eyebrow">${oz ? "Bu güzel günümüzde sizleri de aramızda görmek isteriz" : "Bu mutlu günümüzde sizleri de aramızda görmek isteriz"}</div>
        <h1 class="names b-adlar">${bordoAd(gelinAd)}${damatAd ? `${oz ? "" : `<span class="b-ve">ve</span>`}${oz ? `<span class="altad">${esc(damatAd)}</span>` : bordoAd(damatAd)}` : ""}</h1>
        ${d.aile ? `<div class="fam">${esc(d.aile)}</div>` : ""}
        <div class="scroll">Aşağı kaydırın</div>
      </section>
      <section class="b-serit"><div class="b-kus">${bimg("kuslar", "", "")}<span>She Said Yes!</span></div>
        ${tarihNokta ? `<div class="b-tn">${esc(tarihNokta)}</div>` : ""}${galeri}</section>
      ${d.not ? `<section class="note"><p>${esc(d.not)}</p></section>` : ""}
      ${t0 ? `<section class="b-sayac">${bimg("kilit", "b-kilit", "")}<h3>${tur === "Mevlit" ? "Mevlide Kalan Süre" : oz ? "Güzel Güne Kalan Süre" : "Büyük Güne Kalan Süre"}</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      <section class="b-detay">${ayrac}<h3>Detaylar</h3>
        ${t0 ? `<div class="b-dt">${bimg("takvim")}<b>${esc(uzunTarih(d).toLocaleUpperCase(yerel()))}</b><small>${esc(gun(d))}</small></div>` : ""}
        ${saatVar ? `<div class="b-dt">${bimg("saat")}<b>${esc(String(d.saat).trim().replace(".", ":"))}</b></div>` : ""}
        ${d.mekan || d.adres ? `<div class="b-dt">${bimg("konum")}<b>${esc((d.mekan || "").toLocaleUpperCase(yerel()))}</b>${d.adres ? `<small>${esc(d.adres)}</small>` : ""}</div>${harita}
        <a class="b-link" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Google Maps'te Aç</a>` : ""}</section>
      ${program ? `<section class="b-program">${ayrac}<h3>Program</h3><div class="b-akis">${program}</div></section>` : ""}
      ${fotoBlok(d, "Fotoğraf")}
      <div class="b-kat">${ayrac}${katilimBlok(d, "Katılım Bildirimi")}</div>
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <section class="b-son"><h3>Teşekkür Ederiz</h3><div class="b-arma">${bimg("arma", "", "")}${mono}</div></section>
      <footer>${oz ? esc(gelinAd) : `${esc(gelinAd)} &amp; ${esc(damatAd)}`}${imzaLink(d)}</footer>
    </div>`;
  }


  // ---- Yağlı Boya: müze duvarı gibi antika çerçeveler, yağlı boya zeminler (görseller /tasarim/galeri/) ----
  const GG = "/tasarim/galeri/";
  const gimg = (ad, sinif, alt) => `<img class="${sinif || ""}" src="${GG}${ad}.webp" alt="${alt || ""}" loading="lazy" decoding="async">`;
  function galeriHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const adlarTxt = oz ? esc(ilkAd(gelinAd)) : `${esc(ilkAd(gelinAd))} <i>&amp;</i> ${esc(ilkAd(damatAd))}`;
    const ayAd = t0 ? t0.toLocaleDateString(yerel(), { month: "long" }) : "";
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), saat = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l, ik = BORDO_IKON[akisIkon(ad)];
      const bas = ad.split(/\s+/).map(w => w ? w[0].toLocaleUpperCase(yerel()) + w.slice(1) : w).join(" ");
      return `<div class="b-sat ${i % 2 ? "sol" : "sag"}"><div class="b-pm"><em>${esc(bas)}</em>${saat ? `<strong>${esc(saat.replace(":", " : "))}</strong>` : ""}</div><div class="b-pi">${ik ? bimg(ik) : ""}</div></div>`; }).join("");
    const muzikVar = d.muzik !== "yok";
    return `<div class="inv t-galeri koleksiyon">
      <section class="hero g-zemin g-gul">
        <p class="g-davet">${oz ? "Bu güzel günümüzde sizleri de aramızda görmekten mutluluk duyarız." : "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız."}</p>
        <h1 class="names g-adlar">${adlarTxt}</h1>
        ${oz && damatAd ? `<div class="altad">${esc(damatAd)}</div>` : ""}
        ${muzikVar ? `<button type="button" class="g-plak" data-plak aria-label="Müziği aç veya kapat">${gimg("plak", "", "")}</button><span class="g-dinle">Dinlemek için tıklayın</span>` : ""}
        <div class="g-duvar">
          <div class="g-cer g-save">${gimg("save", "", "Save the Date")}</div>
          ${t0 ? `<div class="g-cer g-ayak">${gimg("oval-ayak")}<div class="g-yazi" style="left:21.6%;top:22%;width:56%;height:62.9%"><b>${t0.getDate()}</b><span>${esc(ayAd)}</span><b>${t0.getFullYear()}</b></div></div>` : ""}
          <div class="g-cer g-oval">${gimg("oval-eller", "", "")}</div>
          ${saatVar ? `<div class="g-cer g-kare">${gimg("kare")}<div class="g-yazi" style="left:20.3%;top:17.6%;width:59.3%;height:62.7%"><span>Saat</span><b>${esc(String(d.saat).trim().replace(".", ":"))}</b></div></div>` : ""}
        </div>
        ${d.aile ? `<div class="fam">${esc(d.aile)}</div>` : ""}
      </section>
      ${d.not ? `<section class="note g-zemin g-yesil"><p>${esc(d.not)}</p></section>` : ""}
      <section class="g-zemin g-yesil g-detay">
        ${t0 ? `<h3>${tur === "Mevlit" ? "Mevlide Kalan Süre" : oz ? "Güzel Güne Kalan Süre" : "Büyük Güne Kalan Süre"}</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}` : ""}
        <h3 class="g-alt">Detaylar</h3>
        ${t0 ? `<div class="b-dt">${bimg("takvim")}<b>${esc(uzunTarih(d).toLocaleUpperCase(yerel()))}</b><small>${esc(gun(d))}</small></div>` : ""}
        ${saatVar ? `<div class="b-dt">${bimg("saat")}<b>${esc(String(d.saat).trim().replace(".", ":"))}</b></div>` : ""}
        ${d.mekan || d.adres ? `<div class="b-dt">${bimg("konum")}</div>
        ${d.mekan ? `<div class="g-cer g-mekan">${gimg("dikdortgen")}<div class="g-yazi" style="left:14.3%;top:17.9%;width:71.1%;height:64.4%"><b>${esc(d.mekan)}</b></div></div>` : ""}
        ${d.adres ? `<small class="g-adres">${esc(d.adres)}</small>` : ""}
        <a class="b-link" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Google Maps'te Aç</a>` : ""}
      </section>
      ${program ? `<section class="g-zemin g-orman b-program"><h3>Program</h3><div class="b-akis">${program}</div></section>` : ""}
      <div class="g-zemin g-yesil g-alt-blok">
        ${fotoBlok(d, "Fotoğraf")}
        ${katilimBlok(d, "Katılım Bildirimi")}
        ${hediyeBlok(d, tur)}
        ${defterBlok(d, ek, tur)}
      </div>
      <section class="g-zemin g-eller g-son"><h3>Teşekkür Ederiz</h3></section>
      <footer>${oz ? esc(gelinAd) : `${esc(gelinAd)} &amp; ${esc(damatAd)}`}${imzaLink(d)}</footer>
    </div>`;
  }


  // ---- Dantel Mektup: gümüş tepside mühürlü mektup, dantel çerçeveler, tıklayınca açılan LCV ve detaylar (görseller /tasarim/dantel/) ----
  const DG = "/tasarim/dantel/";
  const dimg = (ad, sinif, alt) => `<img class="${sinif || ""}" src="${DG}${ad}.webp" alt="${alt || ""}" loading="lazy" decoding="async">`;
  const dantelIkon = t => { t = String(t).toLocaleLowerCase("tr");
    return /davul|zurna|gelin evi/.test(t) ? "davul" : /konvoy|araba|yola/.test(t) ? "araba" : /gelin çık|evden|güvercin|nik[aâ]h|tören|söz|yüzük/.test(t) ? "guvercin" : /dans/.test(t) ? "dans" : /pasta|kesim/.test(t) ? "pasta" : /yemek|ikram|menü|akşam|servis/.test(t) ? "tabak" : /after|parti|eğlence|dj|müzik/.test(t) ? "disko" : /kokteyl|karşıla|kutlama|kadeh|içki|çiçe|buket/.test(t) ? "kadeh" : ""; };
  function dantelHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const adlar = oz ? esc(ilkAd(gelinAd)) : `${esc(ilkAd(gelinAd))} &amp; ${esc(ilkAd(damatAd))}`;
    const fotolar = (Array.isArray(d.fotolar) ? d.fotolar : []).filter(gecerliFoto);
    const ornek = d._ornek || d.slug === "ornek";
    const foto = i => fotolar[i] || (ornek ? `${DG}ornek-${i + 1}.webp` : "");
    const bg = f => f ? `background-image:url('${esc(f).replace(/'/g, "%27")}')` : "";
    const tarihUzun = t0 ? uzunTarih(d).toLocaleUpperCase(yerel()) : "";
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map(l => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l, ik = dantelIkon(ad);
      const bas = ad.split(/\s+/).map(w => w ? w[0].toLocaleUpperCase(yerel()) + w.slice(1) : w).join(" ");
      return `<div class="d-ak">${ik ? dimg("i-" + ik) : `<span class="d-bos"></span>`}${st ? `<b>${esc(st)}</b>` : ""}<span>${esc(bas)}</span></div>`; }).join("");
    const p2 = foto(1), p3 = foto(2);
    const harita = d.mekan || d.adres || d.konum;
    return `<div class="inv t-dantel koleksiyon">
      <section class="hero d-smokin">
        <div class="d-sod">${dimg("dantel-oval", "", "")}<div class="d-sod-ic">
          <div class="d-script">Save our<br>Date</div>
          <div class="d-ad">${adlar}</div>
          ${tarihUzun ? `<div class="d-tr">${esc(tarihUzun)}${saat ? `<br>${esc(saat)}` : ""}</div>` : ""}
        </div></div>
      </section>
      <section class="d-bordo d-cerceve">
        <div class="d-kare">${dimg("dantel-kare", "", "")}<div class="d-ic">${dimg("ic-oval", "", "")}<div class="d-foto" style="${bg(foto(0))}">${foto(0) ? "" : "<span>Fotoğrafınız</span>"}</div></div></div>
        <h2 class="d-kabartma">${oz ? esc(gelinAd) : `${esc(ilkAd(gelinAd))} &amp; ${esc(ilkAd(damatAd))}`}</h2>
        <p class="d-davet">${esc(d.not || (oz ? "Bu güzel günümüzde sizleri de aramızda görmekten mutluluk duyarız." : "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız."))}</p>
        ${d.aile ? `<div class="fam">${esc(d.aile)}</div>` : ""}
        ${t0 ? `<div class="d-sayac"><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</div>` : ""}
      </section>
      <section class="d-rsvp">
        <button type="button" class="d-mektup" data-ac="d-lcv" aria-expanded="false" aria-controls="d-lcv">${dimg("zarf", "d-zarf", "")}<span class="d-rs">Rsvp</span>${dimg("muhur", "d-muhur", "")}<span class="d-tik">İçin tıklayınız</span></button>
      </section>
      <div class="d-acilir d-bordo" id="d-lcv" hidden>${katilimBlok(d, "Katılım Bildirimi")}</div>
      <section class="d-bordo d-detay-bas">
        <button type="button" class="d-tepsi" data-ac="d-detay" aria-expanded="false" aria-controls="d-detay">
          ${dimg("tepsi", "d-tp", "")}${dimg("tul", "d-tul", "")}
          <span class="d-kart">${dimg("kart", "", "")}<span><b>Detaylar</b><small>için tıklayınız</small></span></span>
          ${p2 ? `<span class="d-pol p1" style="${bg(p2)}"></span>` : ""}${p3 ? `<span class="d-pol p2" style="${bg(p3)}"></span>` : ""}
        </button>
      </section>
      <div class="d-acilir d-bordo" id="d-detay" hidden>
        <section class="d-bilgi">
          <div class="d-td">${dimg("tarih-dantel", "", "")}<div class="d-td-ic">${tarihUzun ? `<span>${esc(tarihUzun)}</span>` : ""}${saat ? `<span class="s">${esc(saat)}</span>` : ""}${d.mekan ? `<small>${esc(d.mekan.toLocaleUpperCase(yerel()))}</small>` : ""}</div></div>
          ${d.adres ? `<p class="d-adres">${esc(d.adres)}</p>` : ""}
          ${harita ? `<a class="d-harita" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">${tur === "Düğün" ? "Düğün mekanını" : "Mekânı"} harita üzerinde görmek için lütfen tıklayınız.</a>` : ""}
        </section>
        ${program ? `<section class="d-prog"><h3>${esc(tur)} Programı</h3><div class="d-akis">${program}</div></section>` : ""}
        ${/^https:\/\//i.test(String(d.fotoLink || "")) ? `<section class="d-fp"><a href="${esc(d.fotoLink)}" target="_blank" rel="noopener">${dimg("i-foto", "", "")}<span>Çektiğiniz fotoğrafları bizimle paylaşmak için lütfen tıklayınız.</span></a></section>` : ""}
      </div>
      <div class="d-bordo">
        ${hediyeBlok(d, tur)}
        ${defterBlok(d, ek, tur)}
      </div>
      <section class="d-bordo d-son">
        <div class="d-fy">${dimg("fiyonk", "", "")}</div>
        <h3>Teşekkür Ederiz</h3>
        <div class="d-kabartma k2">${oz ? esc(gelinAd) : `${esc(ilkAd(gelinAd))} &amp; ${esc(ilkAd(damatAd))}`}</div>
        ${dimg("i-sulama", "d-sulama", "")}
      </section>
      <footer class="d-bordo">${oz ? esc(gelinAd) : `${esc(gelinAd)} &amp; ${esc(damatAd)}`}${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Zümrüt Avize: video açılış (mühürlü zümrüt zarf), avizeli perde sahnesi, oval kâğıtta detaylar, pencerede program, dress code (görseller /tasarim/avize/) ----
  const AV = "/tasarim/avize/";
  // Dress code renkleri: panelde çift seçer (en çok 6); boşsa varsayılan beşli, "yok" ise gösterilmez
  const AV_RENKLER = [["zumrut", "#1f4d45", "Zümrüt"], ["bordo", "#6b2233", "Bordo"], ["kiremit", "#b5562f", "Kiremit"], ["altin", "#c9a24a", "Altın"], ["pembe", "#e7a9b4", "Pembe"],
    ["sampanya", "#e8d6b8", "Şampanya"], ["lacivert", "#1f2c4d", "Lacivert"], ["siyah", "#1b1b1b", "Siyah"], ["lila", "#b7a1c9", "Lila"], ["adacayi", "#9aab8f", "Adaçayı"],
    ["mavi", "#8fb3d1", "Buz Mavisi"], ["kahve", "#6b4a35", "Kahve"], ["gumus", "#b9bbbe", "Gümüş"]];
  const AV_VARSAYILAN = ["zumrut", "bordo", "kiremit", "altin", "pembe"];
  const avRenkler = d => { const v = String(d.renkler || "").trim(); if (v === "yok") return [];
    const ids = v ? v.split(",").map(x => x.trim()).filter(x => AV_RENKLER.some(r => r[0] === x)).slice(0, 6) : [];
    return (ids.length ? ids : AV_VARSAYILAN).map(id => AV_RENKLER.find(r => r[0] === id)); };
  function avizeHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const iki = n => String(n).padStart(2, "0");
    const noktali = t0 ? `${iki(t0.getDate())} . ${iki(t0.getMonth() + 1)} . ${t0.getFullYear()}` : "";
    const gunAd = t0 ? gun(d) : "";
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const harita = d.mekan || d.adres || d.konum;
    const akis = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean).map(l => {
      const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l;
      return `<li>${st ? `<time>${esc(st)}</time>` : ""}<b>${esc(ad)}</b></li>`; }).join("");
    const kiyafet = String(d.kiyafet || "").trim() || (d._ornek || d.slug === "ornek" ? "Gece Şıklığı · Black Tie" : "");
    return `<div class="inv t-avize koleksiyon">
      <section class="hero a-sahne">
        <video class="a-bgv" src="${AV}sahne.mp4" poster="${AV}sahne.jpg" muted loop playsinline autoplay preload="metadata" aria-hidden="true"></video>
        <div class="a-ad">
          <div class="a-ust">${esc(UST[tur] || "Evleniyoruz")}</div>
          ${oz ? `<h1 class="a-isim">${esc(ilkAd(gelinAd))}</h1>${damatAd ? `<div class="a-gun">${esc(damatAd)}</div>` : ""}` : `<h1 class="a-isim">${esc(ilkAd(gelinAd))}<span>&amp;</span>${esc(ilkAd(damatAd))}</h1>`}
          ${noktali ? `<div class="a-tarih">${esc(noktali)}</div>` : ""}${gunAd ? `<div class="a-gun">${esc(gunAd)}</div>` : ""}
        </div>
        <span class="a-asagi" aria-hidden="true"></span>
      </section>
      <section class="a-yesil a-sayac">
        ${t0 ? `<h3>${tur === "Mevlit" ? "Mevlide kalan" : oz ? "Güzel Güne Kalan Süre" : "Büyük Güne Kalan Süre"}</h3>` : ""}
        <p class="a-not">${esc(d.not || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.")}</p>
        ${d.aile ? `<div class="fam">${esc(d.aile)}</div>` : ""}
        ${t0 ? `<div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}` : ""}
      </section>
      <div class="a-yesil a-isik"><img src="${AV}isiklar.webp" alt="" loading="lazy" decoding="async"></div>
      <section class="a-yesil a-detay">
        <h3>Detaylar</h3>
        <div class="a-oval"><img src="${AV}oval.webp" alt="" loading="lazy" decoding="async"><div class="a-oval-ic">
          ${d.mekan ? `<small>MEKÂN</small><b class="a-mekan">${esc(d.mekan)}</b>` : ""}
          ${d.adres ? `<span class="a-adres">${esc(d.adres)}</span>` : ""}
          <i class="a-orn"></i>
          ${saat ? `<small>SAAT</small><b class="a-saat">${esc(saat)}</b>` : ""}
          ${t0 ? `<span class="a-adres">${esc(uzunTarih(d))}${gunAd ? `, ${esc(gunAd)}` : ""}</span>` : ""}
        </div></div>
        ${harita ? `<a class="a-btn" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Google Maps'te Aç</a>` : ""}
      </section>
      ${akis ? `<section class="a-yesil a-prog"><div class="a-pencere"><img src="${AV}pencere.webp" alt="" loading="lazy" decoding="async"><h3>Program Akışı</h3></div><ol class="a-akis">${akis}</ol></section>` : ""}
      ${kiyafet ? `<section class="a-yesil a-dress"><img class="a-dans" src="${AV}dans.webp" alt="" loading="lazy" decoding="async">
        <div class="a-kart"><h3>Dress Code</h3><p class="a-kod">${esc(kiyafet)}</p>${avRenkler(d).length ? `<div class="a-renk">${avRenkler(d).map(([, c, n]) => `<span><i style="background:${c}"></i>${n}</span>`).join("")}</div>` : ""}</div></section>` : ""}
      ${/^https:\/\//i.test(String(d.fotoLink || "")) ? `<section class="a-yesil a-fp"><a class="a-btn" href="${esc(d.fotoLink)}" target="_blank" rel="noopener">Fotoğraf yükle</a><p>Çektiğiniz fotoğrafları bizimle paylaşmak için albumBümüze yükleyebilirsiniz.</p></section>` : ""}
      <div class="a-yesil a-kagitlar">
        ${katilimBlok(d, "Katılım Formu")}
        ${hediyeBlok(d, tur)}
        ${defterBlok(d, ek, tur)}
      </div>
      <section class="a-yesil a-son"><h3>Teşekkür Ederiz</h3><div class="a-imza">${oz ? esc(ilkAd(gelinAd)) : `${esc(ilkAd(gelinAd))} &amp; ${esc(ilkAd(damatAd))}`}</div></section>
      <footer class="a-yesil">${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Kuğulu Zarf: kuğu astarlı bordo zarf, oval aynada isimler, çiçekli tarih kartı, etiketlerle açılan LCV ve detaylar, polaroid fotoğraflar; zemin çayır fotoğrafı (görseller /tasarim/kugu/) ----
  const KG = "/tasarim/kugu/";
  const kimg = (ad, sinif, alt) => `<img class="${sinif || ""}" src="${KG}${ad}.webp" alt="${alt || ""}" loading="lazy" decoding="async">`;
  function kuguHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const fotolar = (Array.isArray(d.fotolar) ? d.fotolar : []).filter(gecerliFoto);
    const ornek = d._ornek || d.slug === "ornek";
    const foto = i => fotolar[i] || (ornek ? `${KG}ornek-${i + 1}.webp` : "");
    const pol = (i, s) => { const f = foto(i); return f ? `<span class="k-pol ${s}"><i style="background-image:url('${esc(f).replace(/'/g, "%27")}')"></i></span>` : ""; };
    const ay = t0 ? t0.toLocaleDateString(yerel(), { month: "long" }).toLocaleUpperCase(yerel()) : "";
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const harita = d.mekan || d.adres || d.konum;
    const muzikVar = d.muzik !== "yok";
    const davet = { "Düğün": "Düğünümüze davetlisiniz", "Nişan": "Nişanımıza davetlisiniz", "Kına": "Kına gecemize davetlisiniz", "Söz": "Söz törenimize davetlisiniz" }[tur] || "Davetlisiniz";
    const program = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean).map(l => {
      const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l, ik = dantelIkon(ad);
      return `<div class="k-ak">${ik ? `<img src="${DG}i-${ik}.webp" alt="" loading="lazy" decoding="async">` : `<span class="k-bos"></span>`}<span><b>${esc(ad)}</b>${st ? `<time>${esc(st)}</time>` : ""}</span></div>`; }).join("");
    const fotoLink = /^https:\/\//i.test(String(d.fotoLink || "")) ? d.fotoLink : "";
    const p1 = pol(0, "a") + pol(1, "b"), p2 = pol(2, "c") + pol(3, "d");
    return `<div class="inv t-kugu koleksiyon">
      <div class="k-zemin" aria-hidden="true"></div>
      <section class="hero k-giris">
        <div class="k-zarf">${kimg("zarf-acik", "k-za", "")}
          ${muzikVar ? `<button type="button" class="k-plak" data-plak aria-label="Müziği aç veya kapat"><img src="${KG}plak2.webp" alt=""></button>` : ""}
          ${kimg("muhur", "k-mh", "")}
        </div>
        <div class="k-ikili">
          <div class="k-ayna">${kimg("isim-oval", "", "")}<div class="k-ayna-ic">
            ${oz ? `<h1 class="k-ad">${esc(ilkAd(gelinAd))}</h1>${damatAd ? `<div class="k-alt">${esc(damatAd)}</div>` : ""}` : `<h1 class="k-ad">${esc(ilkAd(gelinAd))}<span>&amp;</span>${esc(ilkAd(damatAd))}</h1>`}
            <div class="k-davet">${esc(davet)}</div>
          </div></div>
          ${t0 || saat || d.mekan ? `<div class="k-tarih">${kimg("tarih-kart", "", "")}<div class="k-tarih-ic">
            ${ay ? `<span class="k-ay">${esc(ay)}</span>` : ""}${t0 ? `<b class="k-gun">${t0.getDate()}</b>` : ""}${saat ? `<span class="k-saat">${esc(saat)}</span>` : ""}
            ${d.mekan ? `<small>${esc(d.mekan.toLocaleUpperCase(yerel()))}</small>` : ""}
            ${harita ? `<a href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Konum için tıklayın</a>` : ""}
          </div></div>` : ""}
        </div>
      </section>
      <section class="k-not">
        <p class="k-soz">${esc(d.not || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.")}</p>
        ${d.aile ? `<div class="fam">${esc(d.aile)}</div>` : ""}
        ${t0 ? `<div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}` : ""}
      </section>
      <section class="k-dugmeler">
        ${kimg("cicek-2", "k-c2", "")}
        <button type="button" class="k-etiket k-rsvp" data-ac="k-lcv" aria-expanded="false" aria-controls="k-lcv">${kimg("etiket", "", "")}<span><b>Rsvp</b><small>İçin tıklayınız</small></span></button>
        <button type="button" class="k-cer" data-ac="k-detay" aria-expanded="false" aria-controls="k-detay">${kimg("cerceve", "", "")}<span><b>Detaylar</b><small>İçin tıklayınız</small></span></button>
      </section>
      <div class="k-acilir" id="k-lcv" hidden><div class="k-kagit">${katilimBlok(d, "Katılım Formu")}</div></div>
      <div class="k-acilir" id="k-detay" hidden><div class="k-kagit">
        <section class="k-bilgi"><h3>Detaylar</h3>
          ${t0 ? `<p class="k-uzun">${esc(uzunTarih(d))}${gun(d) ? `, ${esc(gun(d))}` : ""}${saat ? ` · ${esc(saat)}` : ""}</p>` : ""}
          ${d.mekan ? `<p class="k-mekan">${esc(d.mekan)}</p>` : ""}
          ${d.adres ? `<p class="k-adres">${esc(d.adres)}</p>` : ""}
          ${harita ? `<a class="ibtn solid" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Haritada aç</a>` : ""}
        </section>
        ${program ? `<section class="k-prog"><h3>Program</h3><div class="k-akis">${program}</div></section>` : ""}
      </div></div>
      ${p1 || p2 || fotoLink ? `<section class="k-foto">
        ${p1 ? `<div class="k-polar">${p1}</div>` : ""}
        ${fotoLink ? `<a class="k-etiket k-fe" href="${esc(fotoLink)}" target="_blank" rel="noopener">${kimg("etiket", "", "")}<span><small>Çektiğiniz</small><b>Fotoğrafları</b><small>bizimle paylaşmak için tıklayınız</small></span>${kimg("cicek-1", "k-c1", "")}</a>` : `<div class="k-etiket k-fe">${kimg("etiket", "", "")}<span><b>Anılarımız</b></span>${kimg("cicek-1", "k-c1", "")}</div>`}
        ${p2 ? `<div class="k-polar">${p2}</div>` : ""}
      </section>` : ""}
      <div class="k-kagitlar">
        ${hediyeBlok(d, tur)}
        ${defterBlok(d, ek, tur)}
      </div>
      <section class="k-son"><div class="k-etiket">${kimg("etiket", "", "")}<span><b>Teşekkür Ederiz</b></span></div></section>
      <footer>${oz ? esc(gelinAd) : `${esc(gelinAd)} &amp; ${esc(damatAd)}`}${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Sütunlu Bahçe: iki yanda sütunlar ve sarmaşık çiçeklerden çerçeve, üstte sarkan çiçekler, sonda bahçe ve çiçekli arma (görseller /tasarim/bahce/) ----
  const HB = "/tasarim/bahce/";
  function bahceHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const bas = s => (ilkAd(s)[0] || "").toLocaleUpperCase("tr-TR");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const harita = d.mekan || d.adres || d.konum;
    const davet = { "Düğün": "Düğün törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Nişan": "Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Kına": "Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "Söz": "Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız." }[tur] || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.";
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => {
      const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l, ik = dantelIkon(ad);
      const yazi = `<div class="h-py">${esc(ad)}${st ? `<time>${esc(st)}</time>` : ""}</div>`, simge = `<div class="h-pi">${ik ? `<img src="${DG}i-${ik}.webp" alt="" loading="lazy" decoding="async">` : ""}</div>`;
      return i % 2 ? `${yazi}<i></i>${simge}` : `${simge}<i></i>${yazi}`; }).join("");
    const ikon = { tarih: '<svg viewBox="0 0 50 46" aria-hidden="true"><rect x="5" y="8" width="40" height="34" rx="3"/><path d="M5 17h40M15 3v9M35 3v9"/></svg>', saat: '<svg viewBox="0 0 46 46" aria-hidden="true"><circle cx="23" cy="23" r="19"/><path d="M23 11v12l8 5"/></svg>', yer: '<svg viewBox="0 0 46 50" aria-hidden="true"><path d="M23 40s-13-13-13-23a13 13 0 0 1 26 0c0 10-13 23-13 23z"/><circle cx="23" cy="17" r="5"/><ellipse cx="23" cy="44" rx="15" ry="4"/></svg>' };
    return `<div class="inv t-bahce koleksiyon">
      <div class="h-yan sol" aria-hidden="true"></div><div class="h-yan sag" aria-hidden="true"></div>
      <img class="h-ust" src="${HB}ust.webp" alt="" decoding="async">
      <section class="hero h-giris">
        ${oz ? `<h1 class="h-ad">${esc(gelinAd)}</h1>${damatAd ? `<div class="h-alt">${esc(damatAd)}</div>` : ""}` : `<h1 class="h-ad">${esc(ilkAd(gelinAd))}</h1><div class="h-ve">&amp;</div><div class="h-ad">${esc(ilkAd(damatAd))}</div>`}
        <p class="h-davet">${esc(d.not || davet)}</p>
        ${d.aile ? `<div class="h-aile">${esc(d.aile)}</div>` : ""}
      </section>
      ${t0 ? `<section class="h-sayac"><h3>Geri Sayım</h3><p class="h-uzun">${esc(uzunTarih(d))}${gun(d) ? ` · ${esc(gun(d))}` : ""}</p><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      ${program ? `<section class="h-prog"><h3>Program</h3><div class="h-akis">${program}</div></section>` : ""}
      ${t0 || saat || d.mekan || d.adres ? `<section class="h-detay"><h3>Detaylar</h3>
        ${t0 ? `${ikon.tarih}<div class="h-dy">${esc(uzunTarih(d).toLocaleUpperCase(yerel()))}</div>` : ""}
        ${saat ? `${ikon.saat}<div class="h-dy">${esc(saat)}</div>` : ""}
        ${d.mekan || d.adres ? `${ikon.yer}${d.mekan ? `<div class="h-dy">${esc(d.mekan.toLocaleUpperCase(yerel()))}</div>` : ""}${d.adres ? `<div class="h-adres">${esc(d.adres)}</div>` : ""}` : ""}
        ${harita ? `<a class="ibtn" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Konumu haritada aç</a>` : ""}
        ${d.kiyafet ? `<p class="h-kiyafet">${esc(d.kiyafet)}</p>` : ""}
      </section>` : ""}
      ${katilimBlok(d, "Katılım Bildirimi")}
      ${fotoBlok(d, "Fotoğraf")}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <section class="h-son"><h3>Teşekkür Ederiz</h3>
        <div class="h-arma"><img src="${HB}arma.webp" alt="" loading="lazy" decoding="async"><span>${oz ? esc(bas(gelinAd)) : `${esc(bas(gelinAd))}&amp;${esc(bas(damatAd))}`}</span></div>
        <div class="h-bahce"><img class="h-bh" src="${HB}bahce.webp" alt="" loading="lazy" decoding="async"></div>
      </section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Yıldızlı Ayna: yıldızlı lacivert kapak, sallanan çiçekler, sarkan ay, ayna içinde Save the Date, fenerler, yüzüğün deliğinden dönen program kâğıdı (görseller /tasarim/yildiz/) ----
  const YG = "/tasarim/yildiz/";
  function yildizHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const bas = s => (ilkAd(s)[0] || "").toLocaleUpperCase("tr-TR");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const davet = { "Düğün": "Bu güzel günümüzde sizleri de aramızda görmekten mutluluk duyarız.", "Nişan": "Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Kına": "Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "Söz": "Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız." }[tur] || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.";
    const adlar = oz ? esc(gelinAd) : `${esc(gelinAd)} &amp; ${esc(damatAd)}`;
    // Program: yüzüğün arkasındaki kâğıda çember şeklinde yazılır, kâğıt döner; akış arka arkaya tekrarlanır ki yazılar sık gelsin
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean).map(l => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/); return m ? [m[2] || "", m[1].replace(".", ":")] : [l, ""]; });
    let kagit = "";
    if (satirlar.length) {
      const n = satirlar.length, slots = n * Math.max(1, Math.round(8 / n)), R1 = 205, R2 = 166;
      const cember = r => `M430,430 m0,-${r} a${r},${r} 0 1 1 0,${2 * r} a${r},${r} 0 1 1 0,-${2 * r}`;
      let yazi = "";
      for (let k = 0; k < slots; k++) { const [ad, st] = satirlar[k % n], off = ((k + .5) / slots * 100).toFixed(3) + "%";
        yazi += `<text class="y-pn" font-size="36" text-anchor="middle"><textPath href="#yp1-${esc(d.slug || "o")}" startOffset="${off}">${esc(ad)}</textPath></text>`;
        if (st) yazi += `<text class="y-pt" font-size="38" text-anchor="middle"><textPath href="#yp2-${esc(d.slug || "o")}" startOffset="${off}">${esc(st)}</textPath></text>`; }
      kagit = `<svg class="y-paper" viewBox="0 0 860 860" style="--a0:${(-180 / slots).toFixed(3)}deg;--dur:${(slots * 3.2).toFixed(1)}s" data-slots="${slots}" data-r1="${R1}" data-r2="${R2}" aria-hidden="true">
        <defs><path id="yp1-${esc(d.slug || "o")}" d="${cember(R1)}"/><path id="yp2-${esc(d.slug || "o")}" d="${cember(R2)}"/></defs>
        <image href="${YG}floral-disc.webp" x="-40" y="-40" width="940" height="940"/>
        <circle cx="430" cy="430" r="430" fill="rgba(8,26,44,.45)"/>
        <circle cx="430" cy="430" r="${R1 + 28}" fill="none" stroke="rgba(232,194,122,.45)" stroke-width="2"/>
        <circle cx="430" cy="430" r="${R2 - 32}" fill="none" stroke="rgba(232,194,122,.45)" stroke-width="2"/>${yazi}</svg>`;
    }
    // Kapaktaki parıltılar (sabit yerler: her açılışta aynı)
    const tw = Array.from({ length: 14 }, (_, i) => `<i class="y-tw" style="left:${(i * 37 + 11) % 97}%;top:${(i * 53 + 7) % 95}%;animation-delay:-${(i * .7) % 3}s;animation-duration:${2 + (i % 4) * .8}s"></i>`).join("");
    // Küçük altın yıldızlar (yan kenarlarda, hafif parıldayıp kayar)
    const YS = [[82.4, 10.0, 3.51], [18.6, 15.0, 3.51], [71.4, 16.5, 1.43], [90.8, 16.9, 1.87], [7.6, 21.4, 1.43], [26.9, 21.9, 1.87], [92.3, 23.7, 2.31], [66.3, 26.8, 2.42], [28.4, 28.5, 2.42], [68.6, 31.0, 1.43], [78.8, 31.5, 1.87], [80.5, 31.5, 2.96], [2.3, 31.8, 2.53], [4.8, 35.8, 1.43], [15.0, 36.5, 1.87], [16.7, 36.5, 2.96], [92.8, 41.8, 1.32], [70.1, 42.6, 2.42], [90.8, 44.9, 2.2], [29.0, 46.2, 1.32], [6.2, 47.5, 2.42], [27.0, 49.9, 2.2], [82.3, 50.5, 2.09], [18.4, 55.5, 2.2], [77.5, 61.6, 2.42], [92.1, 63.5, 3.51], [13.6, 66.5, 2.42], [28.3, 68.5, 3.51], [95.9, 71.4, 1.43], [67.8, 71.5, 1.98], [80.9, 74.3, 2.2], [32.1, 76.2, 1.43], [4.0, 76.4, 1.98], [83.0, 77.9, 1.43], [17.1, 79.2, 2.2], [19.2, 82.8, 1.43]];
    const yildizcik = (alt, ust) => YS.map(([x, y, w], i) => `<img class="y-spk" src="${YG}sparkle.webp" alt="" style="left:${x}%;top:${(alt + y * (ust - alt) / 100).toFixed(1)}%;width:${w}cqw;animation-delay:-${(i * .37 % 4).toFixed(2)}s,-${(i * .53 % 6).toFixed(2)}s;animation-duration:${(2.6 + i % 5 * .5).toFixed(1)}s,${(6 + i % 4).toFixed(1)}s" loading="lazy" decoding="async">`).join("");
    const ikon = { tarih: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>', saat: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>', yer: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6-5.6-6-10.5a6 6 0 0 1 12 0C18 15.4 12 21 12 21z"/><circle cx="12" cy="10.5" r="2.2"/></svg>' };
    const yerVar = d.mekan || d.adres || d.konum;
    const harita = haritaLinki(d);
    const katilim = katilimBlok(d, "Rsvp").replace(/^<section><h3>Rsvp<\/h3>/, `<section class="y-rsvp"><div class="y-plaque"><img src="${YG}rsvp-plaque.webp" alt="" loading="lazy" decoding="async"><h3>Rsvp</h3></div>`);
    const ekBol = s => s.replace(/<section class="(foto-pay|hediye|defter)">/g, '<section class="$1 y-ek">');
    return `<div class="inv t-yildiz">
      <section class="hero y-hero">
        <img class="y-flap" src="${YG}star-flap.webp" alt="" decoding="async"><div class="y-clean" aria-hidden="true"></div>
        <h1 class="y-names" data-yfit="box">${adlar}</h1>
        <img class="y-flo y-f2" src="${YG}floral-arch.webp" alt="" decoding="async"><img class="y-flo y-f1" src="${YG}floral-1.webp" alt="" decoding="async"><img class="y-flo y-f3" src="${YG}floral-3.webp" alt="" decoding="async">
        <img class="y-moon" src="${YG}moon.webp" alt="" decoding="async">
        <div class="y-mirror"><img src="${YG}mirror.webp" alt="Save the Date" decoding="async">
          <div class="y-mono" data-yfit>${oz ? `<b>${esc(bas(gelinAd))}</b>` : `<b>${esc(bas(gelinAd))}</b><b>${esc(bas(damatAd))}</b>`}</div>
          ${t0 ? `<div class="y-mdate"><div data-yfit>${esc(uzunTarih(d))}</div>${gun(d) ? `<div data-yfit>${esc(gun(d))}</div>` : ""}</div>` : ""}</div>
        <p class="y-invite" data-yfit="box" data-yclean>${esc(d.not || davet)}</p>
        ${tw}
      </section>
      ${t0 || d.aile ? `<section class="y-count">
        ${d.aile ? `<p class="y-aile">${esc(d.aile)}</p>` : ""}
        ${t0 ? `<h3>Büyük Güne Kalan Süre</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}` : ""}
        <img class="y-sun" src="${YG}bg-sun-seal.webp" alt="" loading="lazy" decoding="async">
      </section>` : ""}
      ${t0 || saat || yerVar ? `<section class="y-det">
        ${yildizcik(6, 94)}
        <img class="y-tree y-tl" src="${YG}tree-l.webp?v=2" alt="" loading="lazy" decoding="async"><img class="y-tree y-tr" src="${YG}tree-r.webp" alt="" loading="lazy" decoding="async"><img class="y-fl y-fl1" src="${YG}flower-b.webp" alt="" loading="lazy" decoding="async"><img class="y-fl y-fl2" src="${YG}flower-a.webp" alt="" loading="lazy" decoding="async">
        <div class="y-stage">
        <div class="y-oval"><img src="${YG}oval-frame.webp" alt="" loading="lazy" decoding="async"><div class="y-in"><h3>Detaylar</h3>
          ${t0 ? `<div class="y-row">${ikon.tarih}<b data-yfit>${esc(uzunTarih(d).toLocaleUpperCase(yerel()))}</b></div>` : ""}
          ${saat ? `<div class="y-row">${ikon.saat}<b data-yfit>${esc(saat)}</b></div>` : ""}
          ${d.mekan || d.adres ? `<div class="y-row v">${ikon.yer}${d.mekan ? `<b data-yfit="wrap">${esc(d.mekan.toLocaleUpperCase(yerel()))}</b>` : ""}${d.adres ? `<small data-yfit="box">${esc(d.adres)}</small>` : ""}</div>` : ""}
        </div></div></div>
        ${yerVar ? `<a class="y-yol" href="${esc(harita)}" target="_blank" rel="noopener">Yol tarifi almak için tıklayınız</a>` : ""}
        ${d.kiyafet ? `<p class="y-kiyafet">${esc(d.kiyafet)}</p>` : ""}
      </section>` : ""}
      ${kagit ? `<section class="y-prog"><img class="y-pnl y-pt" src="${YG}panel-top.webp" alt="" loading="lazy" decoding="async"><img class="y-pnl y-pb" src="${YG}panel-bot.webp" alt="" loading="lazy" decoding="async"><div class="y-wheel"><img class="y-hil y-ha" src="${YG}hilal-a.webp" alt="" loading="lazy" decoding="async"><img class="y-hil y-hb" src="${YG}hilal-b.webp" alt="" loading="lazy" decoding="async"><img class="y-rd" src="${YG}ring-disc.webp" alt="" loading="lazy" decoding="async"><div class="y-win">${kagit}</div><h3>Program</h3></div></section>` : ""}
      ${katilim}
      ${ekBol(fotoBlok(d, "Fotoğraf") + hediyeBlok(d, tur) + defterBlok(d, ek, tur))}
      <section class="y-end"><h3>Teşekkür Ederiz</h3><p data-yfit>${adlar}</p><div class="y-shine"></div></section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }
  // Yıldızlı Ayna: yazılar alanına sığar, yüzükteki yazılar aralığına sığar, yıldızlı zeminde yazının arkasına yıldızsız doku gelir
  function yildizSigdir(kok) {
    kok.querySelectorAll(".t-yildiz").forEach(inv => {
      if (!inv.clientWidth) return;
      inv.querySelectorAll("[data-yfit]").forEach(el => {
        el.style.fontSize = el.style.whiteSpace = el.style.width = "";
        const mod = el.dataset.yfit;
        if (mod === "wrap") {
          el.style.whiteSpace = "nowrap"; el.style.width = "100%";
          let sz = parseFloat(getComputedStyle(el).fontSize); const lim = sz * .85;
          while (el.scrollWidth > el.clientWidth + 1 && sz > lim) { sz *= .96; el.style.fontSize = sz + "px"; }
          if (el.scrollWidth <= el.clientWidth + 1) return;
          el.style.whiteSpace = el.style.width = el.style.fontSize = "";
        }
        const kutu = mod === "box" || mod === "wrap";
        let size = parseFloat(getComputedStyle(el).fontSize), n = 0; const min = size * .45;
        const tasar = () => kutu ? el.scrollHeight > el.clientHeight + 1 : el.scrollWidth > el.clientWidth + 1;
        while (tasar() && size > min && n++ < 40) { size *= .95; el.style.fontSize = size + "px"; }
      });
      const kg = inv.querySelector(".y-paper");
      if (kg && kg.getBoundingClientRect().width) {
        const slots = +kg.dataset.slots;
        [["y-pn", +kg.dataset.r1, 36], ["y-pt", +kg.dataset.r2, 38]].forEach(([c, r, fs]) => {
          const enCok = 2 * Math.PI * r / slots * .82;
          kg.querySelectorAll("." + c).forEach(t => { t.setAttribute("font-size", fs); let L = 0; try { L = t.getComputedTextLength(); } catch (_) {} if (L > enCok) t.setAttribute("font-size", (fs * enCok / L).toFixed(1)); });
        });
      }
      const hero = inv.querySelector(".y-hero"); if (!hero) return;
      hero.querySelectorAll(".y-tbg").forEach(e => e.remove());
      const H = hero.getBoundingClientRect(), cw = hero.clientWidth, sc = H.width / cw || 1, bgW = cw * 1.7, bgX = (cw - bgW) / 2, pad = cw * .05;
      hero.querySelectorAll("[data-yclean]").forEach(el => {
        if (!el.textContent.trim()) return;
        const r = document.createRange(); r.selectNodeContents(el);
        let L = 1e9, T = 1e9, R = -1e9, B = -1e9;
        for (const q of r.getClientRects()) { if (!q.width) continue; L = Math.min(L, q.left); T = Math.min(T, q.top); R = Math.max(R, q.right); B = Math.max(B, q.bottom); }
        if (R < L) return;
        const x = (L - H.left) / sc - pad * 1.6, y = (T - H.top) / sc - pad, w = (R - L) / sc + pad * 3.2, h = (B - T) / sc + pad * 2;
        const b = document.createElement("div"); b.className = "y-tbg"; b.setAttribute("aria-hidden", "true");
        Object.assign(b.style, { left: x + "px", top: y + "px", width: w + "px", height: h + "px", backgroundSize: bgW + "px auto", backgroundPosition: (bgX - x) + "px " + (-y) + "px" });
        el.before(b);
      });
    });
  }

  // ---- Ortanca Arma: sütunlu, fenerli, ortanca çiçekli arma; kalpli takvim, dans eden çiftler, kâğıt programı, çiçekli katılım çerçevesi (görseller /tasarim/ortanca/) ----
  const OG = "/tasarim/ortanca/";
  let ortancaSay = 0;
  const ortancaIkon = t => { t = String(t).toLocaleLowerCase("tr");
    return /pasta|kesim/.test(t) ? "cake" : /veda|uğurla|konvoy|araba|kapanış|son/.test(t) ? "car" : /yemek|ikram|kokteyl|akşam|sofra|menü|karşıla/.test(t) ? "table" : /dans|eğlence|parti|dj|müzik/.test(t) ? "couple" : /nik[aâ]h|tören|söz|yüzük|kına|nişan/.test(t) ? "hearts" : ""; };
  // Açılış ekranı ve vitrin kartı: isimler, arma, armanın içinde baş harfler, kurdelede kavisli tarih
  function ortancaKapak(d, kart) {
    const oz = ozelMi(d.tur || "Düğün"), ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const g = ilkAd(d.gelin) || (oz ? "İsim" : "Gelin"), dm = ilkAd(d.damat) || (oz ? "" : "Damat");
    const t0 = hedef(d), id = "or-" + (++ortancaSay);
    const tarih = t0 ? [t0.getDate(), t0.getMonth() + 1, t0.getFullYear()].map(n => String(n).padStart(2, "0")).join(".") : "";
    const mono = oz ? `<b>${esc(ilk(g))}</b>` : `<b>${esc(ilk(g))}</b><b>${esc(ilk(dm))}</b>`;
    const ip = { "Düğün": "Düğün Davetiyemizi Açmak İçin Tıklayınız", "Nişan": "Nişan Davetiyemizi Açmak İçin Tıklayınız", "Kına": "Kına Davetiyemizi Açmak İçin Tıklayınız", "Söz": "Söz Davetiyemizi Açmak İçin Tıklayınız" }[d.tur] || "Davetiyemizi Açmak İçin Tıklayınız";
    return `<div class="o-kapak${kart ? " o-kart" : ""}">
      <div class="g-ad o-kad">${oz ? esc(g) : `${esc(g)} <i>&amp;</i> ${esc(dm)}`}</div>
      <div class="sahne o-arma"><img src="${OG}crest.webp" alt="" decoding="async"><div class="o-mono">${mono}</div>
        ${tarih ? `<svg class="o-kurdele" viewBox="0 0 1024 563" aria-hidden="true"><path id="${id}" d="M412 466 Q487 497 562 470" fill="none"/><text text-anchor="middle"><textPath href="#${id}" startOffset="50%">${esc(tarih)}</textPath></text></svg>` : ""}</div>
      <div class="o-ip">${esc(ip)}</div></div>`;
  }
  function ortancaHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const adlar = oz ? esc(ilkAd(gelinAd)) : `${esc(ilkAd(gelinAd))} <i>&amp;</i> ${esc(ilkAd(damatAd))}`;
    // Armanın içi: çiftin yüklediği çizim/fotoğraf; örnek davetiyede örnek çift çizimi; ikisi de yoksa baş harfler
    const yuklenen = (Array.isArray(d.fotolar) ? d.fotolar : []).filter(gecerliFoto)[0] || "";
    // Önizlemede (vitrin, sipariş ekranı, çift paneli) görsel yoksa armanın yanında yıldız çıkar: illüstrasyon çizimi teklifi ve örnek çizim
    const onz = !yuklenen && (d._ornek || d.slug === "ornek" || d.slug === "onizle" || !!(ek && ek.onizleme));
    const cizimli = onz && !!d.cizim; // siparişte "İllüstrasyon çizimi ekle" seçildi
    const kalkanOrnek = false, kalkanFoto = yuklenen;
    const monogram = `<div class="o-def">${oz ? `<b>${esc(ilk(gelinAd))}</b>` : `<b>${esc(ilk(gelinAd))}</b><b>${esc(ilk(damatAd))}</b>`}</div>`;
    const davet = { "Düğün": "Bu güzel günümüzde sizleri de aramızda görmekten mutluluk duyarız.", "Nişan": "Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Kına": "Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "Söz": "Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız." }[tur] || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.";
    // Takvim: tarihin bulunduğu hafta (Pazartesi–Pazar), o gün kalpli
    let takvim = "";
    if (t0) {
      const pzt = new Date(t0.getFullYear(), t0.getMonth(), t0.getDate() - (t0.getDay() + 6) % 7);
      const gunler = Array.from({ length: 7 }, (_, i) => { const x = new Date(pzt.getFullYear(), pzt.getMonth(), pzt.getDate() + i), sec = x.getDate() === t0.getDate() && x.getMonth() === t0.getMonth();
        return `<div class="o-gun${sec ? " sec" : ""}"><b>${x.getDate()}</b><span>${esc(x.toLocaleDateString(yerel(), { weekday: "short" }).replace(/\.$/, ""))}</span></div>`; }).join("");
      takvim = `<div class="o-ay">${esc(t0.toLocaleDateString(yerel(), { month: "long" }).toLocaleUpperCase(yerel()))}</div><div class="o-hafta">${gunler}</div>`;
    }
    // Program: kâğıt çerçevenin içinde, simgeli satırlar (satır sayısına göre küçülür)
    const yedek = ["hearts", "table", "cake", "car"];
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l;
      return `<li><img src="${OG}${ortancaIkon(ad) || yedek[i % 4]}.webp" alt="" loading="lazy" decoding="async"><div>${esc(ad)}${st ? `<time>${esc(st)}</time>` : ""}</div></li>`; }).join("");
    const ikon = { tarih: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="1.5"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/></svg>', saat: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2"/></svg>', yer: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6-5.6-6-11a6 6 0 0 1 12 0c0 5.4-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/><path d="M7 21h10"/></svg>' };
    const yerVar = d.mekan || d.adres || d.konum;
    const katilim = katilimBlok(d, "Rsvp").replace(/^<section><h3>Rsvp<\/h3>/, `<section class="o-rsvp"><h3>Rsvp</h3><p class="o-rnot">Lütfen <u>katılım durumunuzu</u> bildirmeyi unutmayınız.</p><div class="o-cicek">`).replace(/<\/form><\/section>$/, "</form></div></section>");
    return `<div class="inv t-ortanca koleksiyon">
      <section class="hero o-giris${cizimli ? " o-goster" : ""}">
        <div class="o-kalkan">${kalkanFoto ? `<div class="o-foto ${kalkanOrnek ? "o-ornek" : "o-yuk"}"><img src="${esc(kalkanFoto)}" alt="${oz ? esc(gelinAd) : `${esc(gelinAd)} ve ${esc(damatAd)}`}" decoding="async"></div>` : `<div class="o-foto o-mono-alan">${monogram}</div>`}
          ${onz ? `<div class="o-foto o-ornek o-teklif-cizim" aria-hidden="true"><img src="${OG}ornek-cift.webp" alt="" loading="lazy" decoding="async"></div>` : ""}<img src="${OG}shield.webp" alt="" decoding="async">
          ${onz ? `<button type="button" class="o-yildiz" aria-expanded="${cizimli}" aria-label="Buraya illüstrasyon çiziminizi eklemek ister misiniz?"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.6 6.1 6.6.6-5 4.4 1.5 6.5L12 16.7l-5.7 3.4 1.5-6.5-5-4.4 6.6-.6z"/></svg><span>${cizimli ? "Örneği gizle" : "İllüstrasyon ister misiniz?"}</span></button>` : ""}</div>
        ${onz ? `<div class="o-teklif"${cizimli ? "" : " hidden"}>${cizimli ? `<em class="o-eklendi">✓ Siparişinize eklendi</em>` : ""}<b>Hikâyeniz, sizin çizginizle</b><p>Fotoğrafınızı, davetiyenizin ruhuna uygun el çizimi suluboya bir illüstrasyona dönüştürelim; aranızdaki o özel an, armanın tam ortasında yer alsın.</p><div class="o-fiyat"><span>İllüstrasyon çizimi</span><strong>400 ₺</strong></div><small>Yukarıda gördüğünüz çizim örnektir; sizinki kendi fotoğrafınızdan hazırlanır.${cizimli ? "" : " Sipariş ekranında “İllüstrasyon çizimi ekle” seçeneğini işaretleyerek ekleyebilirsiniz."}</small></div>` : ""}
        <h1 class="o-ad">${adlar}</h1>
      </section>
      ${takvim || d.not || d.aile ? `<section class="o-takvim">${takvim}
        <p class="o-davet">${esc(d.not || davet)}</p>
        ${d.aile ? `<p class="o-aile">${esc(d.aile)}</p>` : ""}</section>` : ""}
      ${t0 ? `<section class="o-sayac"><h3>Bolca Eğlenmeye Kalan Süre</h3><img class="o-disko" src="${OG}disco.webp" alt="" loading="lazy" decoding="async"><img class="o-dans" src="${OG}dancers.webp" alt="" loading="lazy" decoding="async">
        <div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      ${program ? `<section class="o-prog"><div class="o-kagit" style="--n:${Math.max(4, satirlar.length)}"><img src="${OG}progsheet.webp" alt="" loading="lazy" decoding="async"><h3 class="o-gizli">Program</h3><ol>${program}</ol></div></section>` : ""}
      ${t0 || saat || yerVar ? `<section class="o-detay"><h3>Detaylar</h3>
        <div class="o-bilgi">${t0 ? `<div>${ikon.tarih}<span>${esc(uzunTarih(d))}</span></div>` : ""}${saat ? `<div>${ikon.saat}<span>${esc(saat)}</span></div>` : ""}${d.mekan ? `<div>${ikon.yer}<span>${esc(d.mekan)}</span></div>` : ""}</div>
        ${d.mekan ? `<p class="o-mekan">${esc(d.mekan)}</p>` : ""}${d.adres ? `<p class="o-adres">${esc(d.adres)}</p>` : ""}
        ${yerVar ? `<a class="o-harita" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">${esc(tur === "Düğün" ? "Düğün mekanını harita üzerinde görmek için lütfen tıklayınız." : "Mekânı harita üzerinde görmek için lütfen tıklayınız.")}</a>` : ""}
        ${d.kiyafet ? `<p class="o-kiyafet">${esc(d.kiyafet)}</p>` : ""}</section>` : ""}
      ${katilim}
      ${/^https:\/\//i.test(String(d.fotoLink || "")) ? `<section class="o-foto-pay"><h3>Fotoğraf</h3><p class="o-fnot">Çektiğiniz fotoğrafları bizimle paylaşmak için lütfen tıklayınız.</p>
        <a class="o-flink" href="${esc(d.fotoLink)}" target="_blank" rel="noopener">Fotoğraf yükle</a>
        <a class="o-oval" href="${esc(d.fotoLink)}" target="_blank" rel="noopener" aria-label="Fotoğraf yükle"><img src="${OG}oval.webp" alt="" loading="lazy" decoding="async"><span><img src="${OG}heart.webp" alt="" loading="lazy" decoding="async"></span></a></section>` : ""}
      ${(hediyeBlok(d, tur) + defterBlok(d, ek, tur)).replace(/<section class="(hediye|defter)">/g, '<section class="$1 o-ek">')}
      <section class="o-muzik"><button type="button" class="o-mkart" data-plak aria-label="Müziği aç veya kapat"><img src="${OG}couple.webp" alt="" loading="lazy" decoding="async"></button></section>
      <section class="o-son"><h3>Teşekkür Ederiz</h3></section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Altın Kabin: altın fotoğraf kabininden çıkan şerit (açılış), tepside eğik şerit + dantel kalp + plak, gözetleme deliği, kalpli madalyon (görseller /tasarim/kabin/) ----
  // Fotoğraf alanları sabit sıralıdır: 0-3 şerit, 4 madalyon sol kalp, 5 madalyon sağ kalp (sağ kalbin görseli anahtarın kalbinde de görünür)
  const KB = "/tasarim/kabin/";
  const kabinFoto = (d, ek) => { const F = Array.isArray(d.fotolar) ? d.fotolar : [];
    const ornek = d._ornek || d._kart || d.slug === "ornek" || d.slug === "onizle" || !!(ek && ek.onizleme);
    return i => gecerliFoto(F[i]) ? F[i] : (ornek ? `${KB}ornek-${i + 1}.webp` : ""); };
  const kbBg = f => f ? ` style="background-image:url('${esc(f).replace(/'/g, "%27")}')"` : "";
  const kbTarih = d => { const t = hedef(d); return t ? [t.getDate(), t.getMonth() + 1, t.getFullYear()].map(n => String(n).padStart(2, "0")).join(".") : ""; };
  function kabinKapak(d, kart) {
    const oz = ozelMi(d.tur || "Düğün"), ilkAd = s => String(s || "").trim().split(/\s+/)[0] || "";
    const g = ilkAd(d.gelin) || (oz ? "İsim" : "Gelin"), dm = ilkAd(d.damat) || (oz ? "" : "Damat");
    const foto = kabinFoto(d), tarih = kbTarih(d);
    const ust = ({ "Düğün": "Biz evleniyoruz!", "Nişan": "Nişanlanıyoruz!", "Kına": "Kına gecemize davetlisiniz", "Söz": "Söz kesiyoruz!" }[d.tur] || "Davetlisiniz").toLocaleUpperCase("tr-TR");
    return `<div class="kb-kapak${kart ? " kb-kart" : ""}">
      <div class="kb-ust">${esc(ust)}</div>
      <div class="g-ad kb-kad">${oz ? esc(g) : `${esc(g)} &amp; ${esc(dm)}`}</div>
      <div class="sahne kb-kabin"><img src="${KB}kabin.webp" alt="" decoding="async"><div class="kb-pen"><div class="kb-serit">${[0, 1, 2, 3].map(i => `<i${kbBg(foto(i))}></i>`).join("")}${tarih ? `<b>${esc(tarih)}</b>` : ""}</div></div></div>
      <div class="kb-sd">Save the Date</div>${tarih ? `<div class="kb-dt">${esc(tarih)}</div>` : ""}
      <div class="kb-ip">AÇMAK İÇİN TIKLAYINIZ</div></div>`;
  }
  function kabinHtml(d, ek, oz, tur) {
    const t0 = hedef(d), foto = kabinFoto(d, ek);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const tarih = kbTarih(d), yerVar = d.mekan || d.adres || d.konum;
    const muzikVar = d.muzik !== "yok";
    const davet = d.not || "Mutluluk paylaştıkça çoğalır! Bu özel günümüzde sizlerle mutluluğumuza mutluluk katmak ve bolca eğlenmek için sizleri de bekliyoruz. Umarız bize eşlik edersiniz!";
    const b1 = (ilk(gelinAd) || "").toLocaleLowerCase("tr-TR"), b2 = oz ? "" : (ilk(damatAd) || "").toLocaleLowerCase("tr-TR");
    const program = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean).map(l => {
      const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/); return `<li>${m ? `<time>${esc(m[1].replace(".", ":"))}</time>` : ""}<span>${esc(m ? m[2] : l)}</span></li>`; }).join("");
    const ikon = { tarih: '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="6" y="12" width="46" height="42" rx="5"/><path d="M6 24h46M18 6v12M40 6v12M15 32h4m6 0h4m6 0h4M15 40h4m6 0h4M15 48h4"/><circle cx="48" cy="48" r="11" class="dl"/><path d="M48 42v6l4 3"/></svg>',
      saat: '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="26"/><path d="M32 18v14l-8 8"/></svg>',
      yer: '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 52S14 34 14 22a18 18 0 0 1 36 0c0 12-18 30-18 30z"/><circle cx="32" cy="22" r="7"/><ellipse cx="32" cy="54" rx="20" ry="6"/></svg>' };
    const sol = foto(4), sag = foto(5);
    const harita = yerVar ? `https://www.google.com/maps?q=${encodeURIComponent(((d.mekan || "") + " " + (d.adres || "")).trim())}&output=embed` : "";
    const katilim = katilimBlok(d, "Katılım Durumu").replace(/^<section><h3>Katılım Durumu<\/h3>/, `<section class="kb-rsvp"><h3>Katılım Durumu</h3>${d.katilimNotu ? "" : `<p class="knot">Lütfen “Katılım Durumunuzu” iletmeyi unutmayınız.</p>`}`);
    return `<div class="inv t-kabin koleksiyon">
      <section class="hero kb-giris"><div class="kb-komp">
        <img class="kb-tepsi" src="${KB}tepsi.webp" alt="" decoding="async">
        <div class="kb-ser">${[0, 1, 2, 3].map(i => `<i${kbBg(foto(i))}></i>`).join("")}</div>
        <div class="kb-kalp"><img src="${KB}dantel.webp" alt="" decoding="async"><div>${tarih ? `<b>${esc(tarih)}</b>` : ""}${saat ? `<span>${esc(saat)}</span>` : ""}</div></div>
        <${muzikVar ? 'button type="button" data-plak aria-label="Müziği aç veya kapat"' : "div"} class="kb-plak"><span class="kb-disk"><img src="${KB}plak.webp" alt=""><i${kbBg(foto(0))}></i></span><img class="kb-kol" src="${KB}kol.webp" alt="">${muzikVar ? `<span class="kb-oy" aria-hidden="true"></span>` : ""}</${muzikVar ? "button" : "div"}>
      </div><h1 class="kb-gizli">${oz ? esc(gelinAd) : `${esc(gelinAd)} &amp; ${esc(damatAd)}`}</h1></section>
      ${t0 ? `<section class="kb-sayac"><h3>Büyük güne kalan süre :</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      <section class="kb-kapi"><a class="kb-delik" href="#kb-detay" aria-label="Detaylar için tıklayınız"><img src="${KB}cerceve.webp" alt="" loading="lazy" decoding="async"><span class="u">Detaylar</span><span class="a">İçin tıklayınız</span></a></section>
      <section class="kb-detay" id="kb-detay"><h3>Detaylar</h3>
        <svg class="kb-ikiz" viewBox="0 0 220 190" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 104c10 6 22 2 30-8 14-16 16-40 44-46 22-5 40 6 62 2 18-3 30-14 34-30M150 24c-18 0-30 10-26 24 4 12 26 12 40 6 16-7 14-28-2-34"/><path d="M58 96c-14-16-44-8-42 16 2 22 32 40 54 58 12-22 30-48 22-66-6-14-24-18-34-8z"/><path d="M62 106c-10-10-30-4-28 12 2 16 22 28 36 40 8-16 20-34 14-46-4-10-16-12-22-6z"/>${oz ? "" : '<path d="M124 86c6-18 34-22 42-4 8 18-12 46-28 66-20-14-46-30-44-52 2-20 24-24 30-10z"/><path d="M126 96c4-12 24-14 28-2 5 12-8 30-18 42-14-10-30-20-28-34 2-12 16-14 18-6z"/><circle cx="104" cy="96" r="6"/><circle cx="116" cy="92" r="5"/>'}</g>
          <text x="${oz ? 62 : 56}" y="140" class="kb-hrf">${esc(b1)}</text>${oz ? "" : `<text x="124" y="122" class="kb-hrf">${esc(b2)}</text>`}</svg>
        <p class="kb-davet">${esc(davet)}</p>
        ${d.aile ? `<p class="kb-aile">${esc(d.aile)}</p>` : ""}
        ${t0 || saat || d.mekan ? `<div class="kb-bilgi">${t0 ? `<div>${ikon.tarih}<span>${esc(tarih)}</span></div>` : ""}${saat ? `<div>${ikon.saat}<span>${esc(saat)}</span></div>` : ""}${d.mekan ? `<div>${ikon.yer}<span>${esc(d.mekan.toLocaleUpperCase(yerel()))}</span></div>` : ""}</div>` : ""}
        ${d.adres ? `<p class="kb-adres">${esc(d.adres)}</p>` : ""}
        ${harita ? `<div class="kb-harita"><iframe title="Mekân haritası" src="${esc(harita)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>` : ""}
        ${yerVar ? `<a class="kb-hlink" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Konumu haritada açmak için tıklayınız.</a>` : ""}
        ${d.kiyafet ? `<p class="kb-aile">${esc(d.kiyafet)}</p>` : ""}
      </section>
      ${program ? `<section class="kb-prog"><h3>Program</h3><ol>${program}</ol></section>` : ""}
      ${katilim}
      ${fotoBlok(d, "Fotoğraflarınız")}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <section class="kb-son">
        <div class="kb-mad" role="img" aria-label="Kalpli madalyon"><i class="kb-ms"${kbBg(sol)}></i><i class="kb-mg"${kbBg(sag)}></i><img src="${KB}madalyon.webp" alt="" loading="lazy" decoding="async"></div>
        <h3>Teşekkür Ederiz</h3>
      </section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Mavi Mühür: keten zeminde mühürlü mavi zarf (açılış); açık zarf, polaroid, dantel oval, çerçeveler ve beyaz çiçeklerle kolaj (görseller /tasarim/mavimuhur/) ----
  // Tek fotoğraf alanı: polaroid. Fotoğraf yoksa tasarımın suluboya yüzük illüstrasyonu görünür
  const MM = "/tasarim/mavimuhur/";
  const mmFoto = d => { const f = (Array.isArray(d.fotolar) ? d.fotolar : [])[0]; return gecerliFoto(f) ? f : `${MM}ornek-1.webp`; };
  const mmIlk = s => String(s || "").trim().split(/\s+/)[0] || "";
  const mmMono = (d, oz) => { const g = mmIlk(d.gelin) || (oz ? "İsim" : "Gelin"), dm = mmIlk(d.damat) || (oz ? "" : "Damat"); return oz ? ilk(g) : `${ilk(g)}${ilk(dm)}`; };
  function mmKapak(d, kart) {
    const oz = ozelMi(d.tur || "Düğün");
    const g = mmIlk(d.gelin) || (oz ? "İsim" : "Gelin"), dm = mmIlk(d.damat) || (oz ? "" : "Damat");
    const ip = { "Düğün": "Düğün davetiyemizi açmak için mühre tıklayınız.", "Nişan": "Nişan davetiyemizi açmak için mühre tıklayınız.", "Kına": "Kına davetiyemizi açmak için mühre tıklayınız.", "Söz": "Söz davetiyemizi açmak için mühre tıklayınız." }[d.tur] || "Davetiyemizi açmak için mühre tıklayınız.";
    return `<div class="mm-kapak${kart ? " mm-kart" : ""}">
      <div class="g-ad mm-kad">${oz ? esc(g) : `${esc(g)} &amp; ${esc(dm)}`}</div>
      <div class="sahne mm-zarf"><img src="${MM}zarf.webp" alt="" decoding="async"><span class="mm-mh"><b>${esc(mmMono(d, oz))}</b></span></div>
      <div class="mm-ip">${esc(ip)}</div></div>`;
  }
  // Çerçeve içindeki yazılar kutusuna (genişlik ve yükseklik) sığana kadar küçülür
  function mmSigdir(kok) {
    kok.querySelectorAll(".mm-fit").forEach(b => {
      // Çerçeve görseli henüz yüklenmediyse ölçme; yüklenince yeniden sığdır
      const g = b.parentElement && b.parentElement.querySelector(":scope > img");
      if (g && !g.complete) { if (!g._mm) { g._mm = 1; g.addEventListener("load", () => mmSigdir(kok), { once: true }); } return; }
      if (b.clientHeight < 12) return;
      const k = [...b.querySelectorAll("*")]; if (!k.length) k.push(b);
      k.forEach(e => e.style.fontSize = "");
      const tas = () => b.scrollHeight > b.clientHeight + 1 || b.scrollWidth > b.clientWidth + 1;
      let s = 1, n = 0;
      while (b.clientWidth > 0 && tas() && n++ < 30) { s *= .94; k.forEach(e => { e.style.fontSize = ""; e.style.fontSize = parseFloat(getComputedStyle(e).fontSize) * s + "px"; }); }
    });
  }
  const mmIkon = (t, i) => { t = String(t).toLocaleLowerCase("tr");
    return /yemek|akşam|sofra|menü|ikram/.test(t) ? "yemek" : /kokteyl|içecek|dans|eğlence|parti|pasta|müzik|dj/.test(t) ? "kokteyl" : /yüzük|nik[aâ]h|tören|isteme|söz|kına|nişan|karşıla/.test(t) ? "yuzuk" : ["yuzuk", "kokteyl", "yemek"][i % 3]; };
  function mmHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const tarih = t0 ? uzunTarih(d).toLocaleUpperCase(yerel()) : "";
    const yerVar = d.mekan || d.adres || d.konum;
    const mono = esc(mmMono(d, oz));
    const ust = { "Düğün": "Düğünümüze davetlisiniz", "Nişan": "Nişanımıza davetlisiniz", "Kına": "Kına gecemize davetlisiniz", "Söz": "Söz törenimize davetlisiniz" }[tur] || "Davetlisiniz";
    const davet = d.not || { "Düğün": "Düğün törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Nişan": "Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Kına": "Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "Söz": "Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız." }[tur] || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.";
    // Aile isimleri: iki aile (satır satır, "–" ile ya da "X ve Y aileleri") kare çerçevede alt alta; yoksa tarih, saat ve mekân
    const aile = String(d.aile || "").trim();
    let aileler = aile.split(/\n| [-–] /).map(x => x.trim()).filter(Boolean);
    if (aileler.length === 1) { const m = aile.match(/^(.+?)\s+(?:ve|&)\s+(.+?)\s+aileleri$/i); if (m) aileler = [m[1], m[2]]; }
    aileler = aileler.map(x => x.replace(/\s+aile(leri|si)$/i, ""));
    const kare = aile ? (aileler.length >= 2 ? `<div class="fn">${esc(aileler[0])}</div><div class="ai">AİLELERİ</div><div class="fn">${esc(aileler.slice(1).join(" "))}</div>` : `<div class="fn">${esc(aile)}</div>`)
      : `${tarih ? `<div class="ai">${esc(tarih)}</div>` : ""}${saat ? `<div class="fn">${esc(saat)}</div>` : ""}${d.mekan ? `<div class="ai">${esc(d.mekan.toLocaleUpperCase(yerel()))}</div>` : ""}`;
    const kelime = { "Düğün": "wedding", "Nişan": "engaged", "Kına": "henna", "Söz": "promise" }[tur] || "our day";
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l;
      return `<li><b>${esc(st)}</b><img src="${MM}ikon-${mmIkon(ad, i)}.webp" alt="" loading="lazy" decoding="async"><span>${esc(ad.toLocaleUpperCase(yerel()))}</span></li>`; }).join("");
    const harita = yerVar ? `https://www.google.com/maps?q=${encodeURIComponent(((d.mekan || "") + " " + (d.adres || "")).trim())}&output=embed` : "";
    const katilim = katilimBlok(d, "Rsvp").replace(/^<section><h3>Rsvp<\/h3>/, `<section class="mm-rsvp"><div class="mm-rk"><img class="c1" src="${MM}cizgi.webp" alt="" loading="lazy"><img class="c2" src="${MM}cizgi.webp" alt="" loading="lazy"><img class="c3" src="${MM}cizgi.webp" alt="" loading="lazy"><img class="c4" src="${MM}cizgi.webp" alt="" loading="lazy"><div class="mm-rkart"><div class="k">Kindly</div><h3>Rsvp</h3>${d.katilimNotu ? "" : `<p class="knot">Lütfen <u>katılım durumunuzu</u> bildirmeyi unutmayınız.</p>`}`).replace(/<\/form><\/section>$/, "</form></div></div></section>");
    return `<div class="inv t-mavimuhur koleksiyon">
      <section class="hero mm-giris"><div class="mm-sahne">
        <div class="mm-el mm-flw"><img src="${MM}beyaz-cicek.webp" alt="" decoding="async"></div>
        <div class="mm-el mm-env"><img src="${MM}zarf-acik.webp" alt="" decoding="async"><span class="mm-m1"><b>${mono}</b></span><span class="mm-m2"><img src="${MM}muhur.webp" alt=""><span><b>${mono}</b></span></span></div>
        <div class="mm-el mm-line"><img src="${MM}cizgi.webp" alt="" decoding="async"></div>
        <div class="mm-el mm-pol"><i style="background-image:url('${esc(mmFoto(d)).replace(/'/g, "%27")}')"></i><img src="${MM}polaroid.webp" alt="" decoding="async"></div>
        <div class="mm-el mm-lace"><img src="${MM}dantel.webp" alt="" decoding="async"><p class="mm-tx mm-fit">${esc(davet)}</p></div>
        <div class="mm-el mm-fv"><img src="${MM}cerceve-dikey.webp" alt="" decoding="async"><div class="mm-tx mm-fit"><div class="t1">${esc(ust)}</div><h1 class="nm">${esc(gelinAd)}</h1>${oz ? "" : `<div class="nm amp">&amp;</div><div class="nm">${esc(damatAd)}</div>`}${tarih ? `<div class="dt">${esc(tarih)}</div>` : ""}</div></div>
        <div class="mm-el mm-fs"><img src="${MM}cerceve-kare.webp" alt="" decoding="async"><div class="mm-tx mm-fit">${kare}</div></div>
      </div></section>
      ${t0 ? `<section class="mm-sayac"><h3>Büyük Güne Kalan Süre</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      ${t0 || saat || yerVar ? `<section class="mm-konum"><div class="mm-pal" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div><h3>Konum</h3>
        <div class="mm-kemer"><img src="${MM}kemer.webp" alt="" loading="lazy" decoding="async"><div class="mm-kic">
          ${harita ? `<div class="mm-harita"><iframe title="Mekân haritası" src="${esc(harita)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>` : ""}
          <div class="mm-bilgi mm-fit">${tarih ? `<div>${esc(tarih)}</div>` : ""}${saat ? `<div>${esc(saat)}</div>` : ""}${d.mekan ? `<div class="v">${esc(d.mekan.toLocaleUpperCase(yerel()))}</div>` : ""}</div></div></div>
        ${d.adres ? `<p class="mm-adres">${esc(d.adres)}</p>` : ""}
        ${yerVar ? `<a class="mm-hlink" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Konumu haritada aç</a>` : ""}
        ${d.kiyafet ? `<p class="mm-adres">${esc(d.kiyafet)}</p>` : ""}
        <img class="mm-buket" src="${MM}buket.webp" alt="" loading="lazy" decoding="async"></section>` : ""}
      ${program ? `<section class="mm-prog"><div class="mm-tlh" aria-hidden="true"><span class="w1">${esc(kelime)}</span><span class="w2">timeline</span></div><h3 class="mm-gizli">Program Akışı</h3>
        <div class="mm-rows"><img class="mm-kala" src="${MM}kala.webp" alt="" loading="lazy" decoding="async"><ol>${program}</ol></div>
        <img class="mm-ivy" src="${MM}sarmasik.webp" alt="" loading="lazy" decoding="async"></section>` : ""}
      ${katilim}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <section class="mm-son"><div class="mm-oval"><img src="${MM}oval.webp" alt="" loading="lazy" decoding="async"><div class="mm-tx mm-fit"><h3>Teşekkür Ederiz</h3><p>${oz ? esc(mmIlk(gelinAd)) : `${esc(mmIlk(gelinAd))} + ${esc(mmIlk(damatAd))}`}</p></div></div></section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Kadife Perde (Kına, Premium): kadife perdeli açılış; açık bordo zarftan çıkan mühürlü kağıt, inciler, plaka kart, kemer ve oval çerçeveler, püsküllü monogram (görseller /tasarim/kinaperde/) ----
  // İki fotoğraf alanı: kemer çerçeve (0) ve oval çerçeve (1). Fotoğraf yoksa kadife zeminde mühür görünür
  const KP = "/tasarim/kinaperde/";
  const kpIlk = s => String(s || "").trim().split(/\s+/)[0] || "";
  // Türkçe ilgi eki: Aslı’nın, Ayşe’nin, Selim’in, Gül’ün, Duru’nun
  function kpIn(s) {
    s = String(s || "").trim(); if (!s) return "";
    const k = s.toLocaleLowerCase("tr-TR"), sesli = k.match(/[aıoueiöü]/g), son = sesli ? sesli[sesli.length - 1] : "e";
    const u = { a: "ı", ı: "ı", o: "u", u: "u", e: "i", i: "i", ö: "ü", ü: "ü" }[son];
    return `${s}’${/[aıoueiöü]$/.test(k) ? "n" : ""}${u}n`;
  }
  const KP_TUR = { "Kına": ["Kına Gecesi’ne", "Kına Gecesi", "Kına mekanını"], "Düğün": ["Düğününe", "Düğün Töreni", "Düğün mekanını"], "Nişan": ["Nişanına", "Nişan Töreni", "Nişan mekanını"], "Söz": ["Söz Törenine", "Söz Töreni", "Tören mekanını"] };
  const kpTur = tur => KP_TUR[tur] || ["Davetine", "Davet", "Mekânı"];
  // Kına gecesi gelinindir: yalnızca gelinin adı; diğer törenlerde iki isim
  const kpKimE = (d, oz, tur) => { const g = kpIlk(d.gelin) || (oz ? "İsim" : "Gelin"), dm = kpIlk(d.damat); return tur === "Kına" || oz || !dm ? esc(kpIn(g)) : `${esc(g)} &amp; ${esc(kpIn(dm))}`; };
  function kpKapak(d, kart) {
    const oz = ozelMi(d.tur || "Düğün"), tur = d.tur || "Düğün", t = kpTur(tur);
    return `<div class="kp-kapak${kart ? " kp-kart" : ""}">
      <div class="sahne kp-perde"><i class="kp-y sol"><b></b></i><i class="kp-y sag"><b></b></i><img class="kp-avize" src="${KP}avize.webp" alt=""></div>
      <div class="kp-yazi"><div class="kp-kad mm-fit"><span>${kpKimE(d, oz, tur)}</span><span>${esc(t[0])}</span></div>
      <div class="kp-dav">DAVETLİSİNİZ</div><div class="kp-ip">Davetiyeyi açmak için tıklayınız.</div></div></div>`;
  }
  function kpHtml(d, ek, oz, tur) {
    const t0 = hedef(d), t = kpTur(tur);
    const F = Array.isArray(d.fotolar) ? d.fotolar : [];
    // Fotoğraf yoksa temaya uygun görsellerden biri (aynı davetiyede her açılışta aynı görsel; iki çerçeve farklı görsel)
    const KP_ORNEK = ["fener", "mumlar", "tepsi"], h0 = [...String(d.slug || d.gelin || "")].reduce((a, ch) => (a * 31 + ch.charCodeAt(0)) >>> 0, 7);
    const ornekAd = i => KP_ORNEK[(h0 + i * (1 + (h0 % 2))) % 3];
    const foto = i => ` style="background-image:url('${gecerliFoto(F[i]) ? esc(F[i]).replace(/'/g, "%27") : `${KP}ornek-${ornekAd(i)}.webp`}')"`;
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || "";
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const tarih = t0 ? uzunTarih(d).toLocaleUpperCase(yerel()) : "";
    const yerVar = d.mekan || d.adres || d.konum;
    const mono = oz || !kpIlk(damatAd) ? ilk(gelinAd) : `${ilk(gelinAd)}${ilk(damatAd)}`;
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map(l => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/); return `<li><b>${esc(m ? m[1].replace(".", ":") : "")}</b><span>${esc(m ? m[2] : l)}</span></li>`; }).join("");
    const P = (x, y, w, ic, cls) => `<div class="kp-el${cls ? " " + cls : ""}" style="left:${(x / 7).toFixed(3)}%;top:${(y / 7).toFixed(3)}cqw;width:${(w / 7).toFixed(3)}%">${ic}</div>`;
    const im = (ad, cls) => `<img${cls ? ` class="${cls}"` : ""} src="${KP}${ad}.webp" alt="" decoding="async">`;
    return `<div class="inv t-kinaperde koleksiyon">
      <section class="hero kp-giris"><div class="kp-sahne">
        <i class="kp-gol" style="left:47%;top:20cqw;width:66%;height:74cqw"></i><i class="kp-gol" style="left:-24%;top:86cqw;width:74%;height:63cqw"></i>
        <i class="kp-gol" style="left:37%;top:133cqw;width:63%;height:74cqw"></i><i class="kp-gol" style="left:-9%;top:206cqw;width:80%;height:80cqw"></i>
        ${P(-170, -6, 420, im("inci-sol", "kp-inci"), "kp-dus")}${P(450, -6, 420, im("inci-sag", "kp-inci s2"), "kp-dus")}
        ${P(95, 255, 505, `${im("zarf-acik")}<div class="kp-klip"><div class="kp-kagit">${im("kagit-muhur")}<div class="kp-ky mm-fit"><p class="s">${kpKimE(d, oz, tur)}</p><p class="s">${esc(t[1])}</p><p class="std">Save The Date</p></div></div></div>${im("zarf-on", "kp-on")}${im("buket-kisa", "kp-buket")}`, "kp-zarf")}
        ${P(5, 465, 165, im("buket-uzun"), "kp-solb")}
        ${P(270, 757, 392, `${im("plaka-kart")}<div class="kp-py mm-fit">${d.mekan ? `<p class="mk">${esc(d.mekan)}</p>` : ""}${tarih || saat ? `<p class="tr">${tarih ? `<span>${esc(tarih)}</span>` : ""}${saat ? `<span>${esc(saat)}</span>` : ""}</p>` : ""}${d.adres ? `<p class="ad">${esc(d.adres)}</p>` : ""}</div>`, "kp-plaka")}
        ${P(598, 722, 138, im("inci-cicegi"))}
        ${P(-25, 975, 320, `<div class="kp-ft kemer"${foto(0)}></div>${im("kemer-cerceve-ortanca", "kp-ust")}`)}
        ${yerVar ? `<a class="kp-harita" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">${esc(t[2])} haritada görmek için tıklayınız</a>` : ""}
        ${P(375, 1262, 190, im("inci-sag", "kp-inci"))}
        ${P(202, 1448, 371, `${im("yuvarlak-kart-puskul")}<div class="kp-mono"><b>${esc(mono)}</b></div>`)}
        ${P(20, 1647, 295, `<div class="kp-ft oval"${foto(1)}></div>${im("oval-cerceve", "kp-ust")}`)}
      </div></section>
      ${d.not ? `<section class="kp-not"><p>${esc(d.not)}</p>${d.aile ? `<p class="kp-aile">${esc(d.aile)}</p>` : ""}</section>` : d.aile ? `<section class="kp-not"><p class="kp-aile">${esc(d.aile)}</p></section>` : ""}
      ${t0 ? `<section class="kp-sayac"><h3>Geri Sayım</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      ${program ? `<section class="kp-prog"><h3>Program Akışı</h3><ol>${program}</ol></section>` : ""}
      ${d.kiyafet ? `<section class="kp-not"><p>${esc(d.kiyafet)}</p></section>` : ""}
      ${katilimBlok(d, "Katılım Formu")}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      ${fotoBlok(d)}
      <section class="kp-son"><h3>Teşekkür Ederiz</h3><p class="kp-cift">${oz || !damatAd ? esc(gelinAd) : `${esc(kpIlk(gelinAd))} &amp; ${esc(kpIlk(damatAd))}`}</p><img src="${KP}muhur.webp" alt="" loading="lazy"></section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Deniz Kabuğu (Premium): kabartma deniz kabuğu mühürlü krem zarf (açılış); bej kağıtta kabuk çelenkli monogram, isimler ve tarih,
  // ataşlı iki çerçevede fotoğraflar, ikonlu program, incili oval "Detaylar", katılım bildirimi (görseller /tasarim/kabuk/) ----
  // İki fotoğraf alanı: sol ve sağ çerçeve (panelden eklenir). Fotoğraf yoksa örnek çift fotoğrafları yer alır
  const KZ = "/tasarim/kabuk/";
  const kzIlk = s => String(s || "").trim().split(/\s+/)[0] || "";
  const kzAd = (d, oz) => { const g = kzIlk(d.gelin) || (oz ? "İsim" : "Gelin"), dm = kzIlk(d.damat) || (oz ? "" : "Damat"); return oz || !dm ? esc(g) : `${esc(g)} &amp; ${esc(dm)}`; };
  const kzMono = (d, oz) => { const g = ilk(d.gelin) || (oz ? "İ" : "G"), dm = ilk(d.damat) || (oz ? "" : "D"); return oz || !dm ? `<b class="m1 tek">${esc(g)}</b>` : `<b class="m1">${esc(g)}</b><b class="m2">${esc(dm)}</b>`; };
  function kzKapak(d, kart) {
    const oz = ozelMi(d.tur || "Düğün");
    return `<div class="kz-kapak${kart ? " kz-kart" : ""}"><div class="kz-zsahne">
      <img class="kz-zimg" src="${KZ}zarf.webp" alt="" decoding="async">
      <div class="kz-zad mm-fit"><span>${kzAd(d, oz)}</span></div>
      <span class="kz-muhur" aria-hidden="true"></span>
      ${kart ? "" : `<div class="kz-zip">Davetiyeyi açmak için mühre dokunun</div>`}
    </div></div>`;
  }
  const KZ_SVG = {
    saat: '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="20" cy="20" r="14"/><path d="M20 11v9l6 4"/></svg>',
    tarih: '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><rect x="7" y="10" width="26" height="23" rx="2.5"/><path d="M7 16h26M14 7v6M26 7v6"/><path d="M12 21h2M19 21h2M26 21h2M12 27h2M19 27h2M26 27h2" stroke-width="2.2"/></svg>',
    yer: '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M27 6c-3 0-5 2.2-5 5 0 3.6 5 8 5 8s5-4.4 5-8c0-2.8-2-5-5-5z"/><circle cx="27" cy="11" r="1.6"/><path d="M8 30c4-1 6 3 10 1s3-6 7-6 6 3 7 5" stroke-dasharray="1.5 2.6"/><circle cx="7" cy="31" r="2.2"/></svg>'
  };
  const kzIkon = (t, i) => { t = String(t).toLocaleLowerCase("tr");
    return /çiçek|buket|pasta|kapanış|veda|uğurla/.test(t) ? "buket" : /yemek|akşam|sofra|menü|ikram|eğlence|kokteyl|dans|parti/.test(t) ? "tabak" : /nik[aâ]h|yüzük|söz|nişan|seremoni|tören|kına|isteme/.test(t) ? "yuzuk" : /davet|karşıla|giriş|hoş ?geldin/.test(t) ? "kemer" : ["kemer", "yuzuk", "tabak", "buket"][i % 4]; };
  function kzHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const F = Array.isArray(d.fotolar) ? d.fotolar : [];
    const foto = i => ` style="background-image:url('${gecerliFoto(F[i]) ? esc(F[i]).replace(/'/g, "%27") : `${KZ}ornek-${i + 1}.webp`}')"`;
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const tarih = t0 ? uzunTarih(d).toLocaleUpperCase(yerel()) : "";
    const kisa = t0 ? `${String(t0.getDate()).padStart(2, "0")}.${String(t0.getMonth() + 1).padStart(2, "0")}.${t0.getFullYear()}` : "";
    const yerVar = d.mekan || d.adres || d.konum;
    const davet = d.not || { "Düğün": "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.", "Nişan": "Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Kına": "Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "Söz": "Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız." }[tur] || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.";
    const mekanAd = { "Düğün": "Düğün", "Nişan": "Nişan", "Kına": "Kına", "Söz": "Tören" }[tur] || "Davet";
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l;
      const ik = `<div class="kz-pi"><img src="${KZ}ikon-${kzIkon(ad, i)}.webp" alt="" loading="lazy" decoding="async"></div>`, yz = `<div class="kz-pt"><span>${esc(ad)}</span>${st ? `<b>${esc(st)}</b>` : ""}</div>`;
      return `<li class="${i % 2 ? "sag" : "sol"}">${i % 2 ? yz + ik : ik + yz}</li>`; }).join("");
    const detay = [saat ? `<div><i>${KZ_SVG.saat}</i><span>${esc(saat)}</span></div>` : "", kisa ? `<div><i>${KZ_SVG.tarih}</i><span>${esc(kisa)}</span></div>` : "", d.mekan ? `<div><i>${KZ_SVG.yer}</i><span>${esc(d.mekan.toLocaleUpperCase(yerel()))}</span></div>` : ""].join("");
    const katilim = katilimBlok(d, "Katılım Bildirimi").replace(/^<section>/, `<section class="kz-kat">`)
      .replace(/<h3>Katılım Bildirimi<\/h3>/, `<h3>Katılım Bildirimi</h3>${d.katilimNotu ? "" : `<p class="knot">Lütfen katılım durumunuzu bildirmeyi unutmayınız.</p>`}`)
      .replace(/<form class="rsvp">/, `<div class="kz-form"><form class="rsvp">`).replace(/<\/form><\/section>$/, "</form></div></section>");
    const albumB = fotoBlok(d, "Fotoğraf").replace(/<section class="foto-pay">/, `<section class="foto-pay kz-alb">`)
      .replace(/<p>.*?<\/p>/, "<p>Bu özel günümüzde çekmiş olduğunuz fotoğrafları bize link üzerinden iletebilirsiniz.</p>");
    return `<div class="inv t-kabuk koleksiyon">
      <section class="hero kz-giris">
        <div class="kz-celenk"><img src="${KZ}kabuk-celenk.webp" alt="" decoding="async"><div class="kz-mono">${kzMono(d, oz)}</div></div>
        <h1 class="kz-isim mm-fit"><span>${oz || !d.damat ? esc(gelinAd) : `${esc(kzIlk(gelinAd))} &amp; ${esc(kzIlk(damatAd))}`}</span></h1>
        ${tarih ? `<div class="kz-tarih">${esc(tarih)}</div>` : ""}
        <p class="kz-davet">${esc(davet)}</p>
        ${d.aile ? `<p class="kz-aile">${esc(d.aile)}</p>` : ""}
      </section>
      ${t0 ? `<section class="kz-sayac"><h3>${oz ? "Güzel Güne Kalan Süre" : "Büyük Güne Kalan Süre"}</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      <section class="kz-fotolar"><div class="kz-cift"><i class="kz-f1"${foto(0)}></i><i class="kz-f2"${foto(1)}></i><img src="${KZ}cerceve-cift.webp" alt="" loading="lazy" decoding="async"></div>
        <img class="kz-ayrac" src="${KZ}kabuk-uzun.webp" alt="" loading="lazy" decoding="async"></section>
      ${program ? `<section class="kz-prog"><h3>Program</h3><ol>${program}</ol></section>` : ""}
      ${detay || yerVar ? `<section class="kz-detay">${detay ? `<div class="kz-oval"><img src="${KZ}inci-oval.webp" alt="" loading="lazy" decoding="async"><div class="kz-oic"><h3>Detaylar</h3><div class="kz-dsat mm-fit">${detay}</div></div></div>` : ""}
        ${d.adres ? `<p class="kz-adres">${esc(d.adres)}</p>` : ""}
        ${yerVar ? `<a class="kz-hlink" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">${esc(mekanAd)} mekanını haritada görüntülemek için tıklayınız.</a>` : ""}
        ${d.kiyafet ? `<p class="kz-adres">${esc(d.kiyafet)}</p>` : ""}
        <img class="kz-ayrac" src="${KZ}kabuk-uzun.webp" alt="" loading="lazy" decoding="async"></section>` : ""}
      ${katilim}
      ${albumB}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <section class="kz-son"><div class="kz-celenk kucuk"><img src="${KZ}kabuk-celenk.webp" alt="" loading="lazy" decoding="async"><div class="kz-mono">${kzMono(d, oz)}</div></div><h3>Teşekkür Ederiz</h3></section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  // ---- Gül Mühür (Premium): bordo güllü, kırmızı mühürlü krem zarf (açılış); açık zarftaki mektupta isimler, yırtık kâğıtta geri sayım,
  // ikonlu yırtık kâğıtta tarih/saat/mekân, güllü kemerin içinde harita, perdeli program akışı, ayakkabılı "Dress Code" (görseller /tasarim/gulmuhur/) ----
  const GM = "/tasarim/gulmuhur/";
  const gmIlk = s => String(s || "").trim().split(/\s+/)[0] || "";
  function gmKapak(d, kart) {
    const oz = ozelMi(d.tur || "Düğün");
    const g = gmIlk(d.gelin) || (oz ? "İsim" : "Gelin"), dm = gmIlk(d.damat) || (oz ? "" : "Damat");
    const mono = oz || !dm ? esc(ilk(g)) : `${esc(ilk(g))}${esc(ilk(dm))}`;
    return `<div class="gm-kapak${kart ? " gm-kart" : ""}"><div class="gm-kic">
      <div class="gm-kad mm-fit"><span>${oz || !dm ? esc(g) : `${esc(g)} &amp; ${esc(dm)}`}</span></div>
      <div class="gm-zarf"><img src="${GM}zarf-kapali.webp" alt="" decoding="async"><span class="gm-muhur" aria-hidden="true">${mono}</span></div>
      <div class="gm-kip">Açmak için tıklayınız</div>
    </div></div>`;
  }
  const gmIkon = (t, i) => { t = String(t).toLocaleLowerCase("tr");
    return /uğurla|veda|araba|kapanış|çıkış/.test(t) ? "araba" : /yemek|akşam|sofra|menü|ikram/.test(t) ? "tabak" : /nik[aâ]h|yüzük|söz|nişan|seremoni|tören|kına|isteme/.test(t) ? "yuzuk" : /karşıla|kokteyl|giriş|hoş ?geldin|eğlence|dans|parti/.test(t) ? "kadeh" : ["kadeh", "yuzuk", "tabak", "araba"][i % 4]; };
  function gmHtml(d, ek, oz, tur) {
    const t0 = hedef(d);
    const gelinAd = d.gelin || (oz ? "İsim" : "Gelin"), damatAd = d.damat || (oz ? "" : "Damat");
    const saatVar = /^\d{1,2}[:.]\d{2}$/.test(String(d.saat || "").trim());
    const saat = saatVar ? String(d.saat).trim().replace(".", ":") : "";
    const p2 = n => String(n).padStart(2, "0");
    const kisa = t0 ? `${p2(t0.getDate())}.${p2(t0.getMonth() + 1)}.${t0.getFullYear()}` : "";
    const nokta = t0 ? `${p2(t0.getDate())} · ${p2(t0.getMonth() + 1)} · ${t0.getFullYear()}` : "";
    const yerVar = d.mekan || d.adres || d.konum;
    const davet = d.not || { "Düğün": "Düğün törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Nişan": "Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.", "Kına": "Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.", "Söz": "Söz törenimizde sizleri de aramızda görmekten mutluluk duyarız." }[tur] || "Bu özel günümüzde sizleri de aramızda görmekten mutluluk duyarız.";
    // Aile isimleri: iki aile (satır satır, "–" ile ya da "X ve Y aileleri") iki yanda, ortada "&"; tek satırsa ortada
    const aile = String(d.aile || "").trim();
    let aileler = aile.split(/\n| [-–] /).map(x => x.trim()).filter(Boolean);
    if (aileler.length === 1) { const m = aile.match(/^(.+?)\s+(?:ve|&)\s+(.+?)\s+aileleri$/i); if (m) aileler = [m[1] + " Ailesi", m[2] + " Ailesi"]; }
    const aileHtml = !aile ? "" : aileler.length >= 2 ? `<div class="gm-aile"><b>${esc(aileler[0])}</b><i>&amp;</i><b>${esc(aileler.slice(1).join(" "))}</b></div>` : `<p class="gm-aile1">${esc(aile)}</p>`;
    const satirlar = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean);
    const program = satirlar.map((l, i) => { const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), st = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l;
      return `<li class="${i % 2 ? "sag" : "sol"}"><b>${esc(st)}</b><span class="gm-pi"><img src="${GM}${gmIkon(ad, i)}.webp" alt="" loading="lazy" decoding="async"></span><span class="gm-pt">${esc(ad)}</span></li>`; }).join("");
    const harita = yerVar ? `https://www.google.com/maps?q=${encodeURIComponent(((d.mekan || "") + " " + (d.adres || "")).trim())}&output=embed` : "";
    const detay = [kisa ? `<div><img src="${GM}ikon-takvim.webp" alt=""><span>${esc(kisa)}</span></div>` : "", saat ? `<div><img src="${GM}ikon-saat.webp" alt=""><span>${esc(saat)}</span></div>` : "", d.mekan ? `<div><img class="pin" src="${GM}ikon-konum.webp" alt=""><span>${esc(d.mekan)}</span></div>` : ""].join("");
    const ornek = d.slug === "ornek" || d._ornek;
    const kiyafet = String(d.kiyafet || "").trim() || (ornek ? "Formal" : "");
    const katilim = katilimBlok(d, "Katılım Bildirimi").replace(/^<section>/, `<section class="gm-kat">`)
      .replace(/<h3>Katılım Bildirimi<\/h3>/, `<h3>Katılım Bildirimi</h3>${d.katilimNotu ? "" : `<p class="knot">Lütfen katılım durumunuzu bildirmeyi unutmayınız.</p>`}`)
      .replace(/<form class="rsvp">/, `<div class="gm-form"><form class="rsvp">`).replace(/<\/form><\/section>$/, "</form></div></section>");
    return `<div class="inv t-gulmuhur koleksiyon">
      <section class="hero gm-giris">
        <div class="gm-acik"><img src="${GM}zarf-acik.webp" alt="" decoding="async">
          <div class="gm-mektup mm-fit"><div class="ust">${esc(UST[tur] || "Evleniyoruz")}</div>
            <div class="ad">${esc(gelinAd)}</div>${oz ? "" : `<div class="ve">&amp;</div><div class="ad">${esc(damatAd)}</div>`}
            ${nokta ? `<div class="tr">${esc(nokta)}</div>` : ""}</div></div>
        <p class="gm-davet">${esc(davet)}</p>
        ${aileHtml}
      </section>
      ${t0 ? `<section class="gm-sayac"><div class="gm-yatay"><img src="${GM}kagit-yatay.webp" alt="" loading="lazy" decoding="async"><div class="gm-yic">
        <h3>${oz ? "Güzel Güne Kalan Süre" : "Büyük Güne Kalan Süre"}</h3><div class="cd" data-t="${t0.getTime()}"></div></div></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      ${detay || yerVar ? `<section class="gm-detay">
        ${detay ? `<div class="gm-kagit"><img src="${GM}kagit-dikey.webp" alt="" loading="lazy" decoding="async"><div class="gm-dic">${detay}</div></div>` : ""}
        ${harita ? `<div class="gm-kemer"><img src="${GM}kemer.webp" alt="" loading="lazy" decoding="async"><div class="gm-harita"><iframe title="Mekân haritası" src="${esc(harita)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>` : ""}
        ${d.adres ? `<p class="gm-adres">${esc(d.adres)}</p>` : ""}
        ${yerVar ? `<a class="gm-hlink" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Konumu Haritada Açmak İçin Tıklayınız</a>` : ""}
      </section>` : ""}
      ${program || kiyafet ? `<section class="gm-prog"><img class="gm-perde sol" src="${GM}perde.webp" alt="" loading="lazy" decoding="async"><img class="gm-perde sag" src="${GM}perde.webp" alt="" loading="lazy" decoding="async">
        ${program ? `<h3>Program Akışı</h3><ol>${program}</ol>` : ""}
        <div class="gm-dress"><img src="${GM}topuklu.webp" alt="" loading="lazy" decoding="async"><div class="gm-dk">${kiyafet ? `<small>Dress Code</small><div class="mm-fit"><span>${esc(kiyafet)}</span></div>` : ""}</div><img src="${GM}ayakkabi.webp" alt="" loading="lazy" decoding="async"></div>
      </section>` : ""}
      ${katilim}
      ${fotoBlok(d, "Fotoğraf")}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <section class="gm-son"><img src="${GM}guvercin.webp" alt="" loading="lazy" decoding="async"><h3>Teşekkür Ederiz</h3><p>${oz ? esc(gmIlk(gelinAd)) : `${esc(gmIlk(gelinAd))} &amp; ${esc(gmIlk(damatAd))}`}${kisa ? ` · ${esc(kisa)}` : ""}</p></section>
      <footer>${imzaLink(d)}</footer>
    </div>`;
  }

  function html(d, ek) {
    ek = ek || {};
    const t = TASARIMLAR.find(x => x.id === d.tasarim) || TASARIMLAR[0];
    const tur = UST[d.tur] ? d.tur : "Düğün";
    const oz = ozelMi(tur);
    const dil = dilOf(d); DIL = dil;
    const pro = t.id === "bordo" ? bordoHtml(d, ek, oz, tur) : t.id === "galeri" ? galeriHtml(d, ek, oz, tur) : t.id === "dantel" ? dantelHtml(d, ek, oz, tur) : t.id === "avize" ? avizeHtml(d, ek, oz, tur) : t.id === "kugu" ? kuguHtml(d, ek, oz, tur) : t.id === "bahce" ? bahceHtml(d, ek, oz, tur) : t.id === "yildiz" ? yildizHtml(d, ek, oz, tur) : t.id === "ortanca" ? ortancaHtml(d, ek, oz, tur) : t.id === "kabin" ? kabinHtml(d, ek, oz, tur) : t.id === "mavimuhur" ? mmHtml(d, ek, oz, tur) : t.id === "kinaperde" ? kpHtml(d, ek, oz, tur) : t.id === "kabuk" ? kzHtml(d, ek, oz, tur) : t.id === "gulmuhur" ? gmHtml(d, ek, oz, tur) : "";
    DIL = "";
    if (pro) return dil ? cevir(pro, dil) : pro;
    // Cinzel gibi büyük harf yazılarda Türkçe "i" noktasız görünmesin: isim tr-TR büyük harfe çevrilir
    const bh = v => t.buyuk ? String(v).toLocaleUpperCase("tr-TR") : v;
    const gelin = esc(bh(d.gelin || (oz ? "İsim" : "Gelin"))), damat = esc(d.damat || (oz ? "" : "Damat"));
    const prog = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean).map(l => {
      const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/);
      return m ? `<li><b>${esc(m[1].replace(".", ":"))}</b><span>${esc(m[2])}</span></li>` : `<li><b></b><span>${esc(l)}</span></li>`;
    }).join("");
    const t0 = hedef(d);
    const akis = String(d.program || "").split(/\n|\s\|\s/).map(l => l.trim()).filter(Boolean).map((l, i) => {
      const m = l.match(/^(\d{1,2}[:.]\d{2})\s*(.*)$/), saat = m ? m[1].replace(".", ":") : "", ad = m ? m[2] : l;
      return `<div class="ak ${i % 2 ? "sag" : "sol"}"><div class="ak-m"><b>${esc(saat)}</b><span>${esc(ad)}</span></div></div>`; }).join("");
    const yazi = ""; // Yazı stili seçimi kaldırıldı: her tasarım kendi yazısını kullanır
    return `<div class="inv t-${t.id}${t.yeni || t.premium ? " koleksiyon" : ""}${yazi}">
      <section class="hero">${t.hero(d)}
        <div class="eyebrow">${esc(UST[tur])}</div>
        ${oz ? `<h1 class="names tek">${gelin}</h1>${damat ? `<div class="altad">${damat}</div>` : ""}` : `<h1 class="names">${gelin}<span class="amp">&amp;</span>${damat}</h1>`}
        <div class="hdate">${esc(uzunTarih(d))}</div>
        ${d.aile ? `<div class="fam">${esc(d.aile)}</div>` : ""}
        <div class="scroll">Aşağı kaydırın</div>
      </section>
      ${d.not ? `<section class="note"><p>${esc(d.not)}</p></section>` : ""}
      ${t0 ? `<section><h3>${tur === "Mevlit" ? "Mevlide kalan" : oz ? "Güzel güne kalan" : "Büyük güne kalan"}</h3><div class="cd" data-t="${t0.getTime()}"></div>
        ${t0.getTime() > Date.now() ? `<div class="takvim"><span>Takvime ekleyin</span><a class="ibtn" href="${esc(googleTakvim(d))}" target="_blank" rel="noopener">Google</a><button type="button" class="ibtn" data-ics>Apple / Diğer</button></div>` : ""}</section>` : ""}
      ${prog && t.cizim ? `<section class="akis-b"><h3>Program</h3><p style="margin-bottom:6cqw;color:var(--soft)">${esc(gun(d))}, ${esc(uzunTarih(d))}</p><div class="akis-sahne"><div class="aks avize">${AK_AVIZE("av")}</div><div class="aks sise">${AK_SISE("ss")}</div><div class="akis">${akis}</div><div class="aks el1">${AK_ELKADEH("e1", "coupe")}</div><div class="aks el2">${AK_ELKADEH("e2", "martini")}</div><div class="aks tepsi">${AK_TEPSI("tp")}</div><div class="aks pasta">${AK_PASTA("ps")}</div></div></section>` : prog ? `<section><h3>Program</h3><p style="margin-bottom:5cqw;color:var(--soft)">${esc(gun(d))}, ${esc(uzunTarih(d))}</p><ol>${prog}</ol></section>` : ""}
      ${d.mekan || d.adres ? `<section><h3>Konum</h3><div class="venue">${esc(d.mekan)}</div><div class="addr">${esc(d.adres)}</div>
        <a class="ibtn" href="${esc(haritaLinki(d))}" target="_blank" rel="noopener">Yol tarifi al</a></section>` : ""}
      ${katilimBlok(d)}
      ${hediyeBlok(d, tur)}
      ${defterBlok(d, ek, tur)}
      <footer>${oz ? gelin : `${gelin} &amp; ${damat}`}${imzaLink(d)}</footer>
    </div>`;
  }

  function mesajKart(m) {
    const z = m.zaman ? new Date(m.zaman).toLocaleDateString(yerel(), { day: "numeric", month: "long" }) : "";
    return `<figure class="mk"><blockquote>${esc(m.mesaj)}</blockquote><figcaption>${esc(m.isim)}${z ? ` · ${esc(z)}` : ""}</figcaption></figure>`;
  }
  function sayac() {
    document.querySelectorAll(".inv .cd[data-t]").forEach(el => {
      const ms = Math.max(0, Number(el.dataset.t) - Date.now());
      if (ms === 0) { if (!el.dataset.bitti) { el.dataset.bitti = "1"; const h = el.previousElementSibling; const dl = el.dataset.l || ""; if (h) h.textContent = tx("Ve o gün geldi", dl); el.outerHTML = `<p class="gecti">${tx("Bu mutlu güne ortak olan herkese teşekkür ederiz.", dl)}</p>`; } return; }
      const g = Math.floor(ms / 864e5), s = Math.floor(ms / 36e5) % 24, dk = Math.floor(ms / 6e4) % 60, sn = Math.floor(ms / 1e3) % 60;
      const di = DILLER.indexOf(el.dataset.l || ""), et = di < 0 ? ["Gün", "Saat", "Dakika", "Saniye"] : SOZ_EK.sayac[di];
      el.innerHTML = [[g, et[0]], [s, et[1]], [dk, et[2]], [sn, et[3]]].map(([n, l]) => `<div><b>${String(n).padStart(2, "0")}</b><small>${l}</small></div>`).join("");
    });
  }
  setInterval(sayac, 1000);

  // kok: kapsayıcı eleman, d: çift bilgileri, yanitGonder: async ({isim,kisi,durum}) => void
  // ek: { mesajlar, mesajGonder: async ({isim,mesaj}) => kayıt }
  // Tek kelimelik uzun başlıklar (NİŞANLANIYORUZ gibi) dar ekranda taşmasın: sığana kadar küçült
  function sigdir(kok) {
    try { yildizSigdir(kok); } catch (_) {}
    try { mmSigdir(kok); } catch (_) {}
    // Uzun isim ve yazılar bulundukları alana sığana kadar küçülür (premium tasarımların çerçeveleri ve açılış ekranları dahil)
    kok.querySelectorAll(".h-kapak .h-kad, .h-acilis .h-oad, .inv .hero .eyebrow, .inv .hero .names:not(.b-adlar), .zarf .kart small, .g-ad, .g-kapak .g-kad, .d-kapak .d-kad, .t-dantel .d-ad, .t-dantel .d-kabartma, .t-dantel .d-td-ic span, .t-dantel .d-td-ic small, .t-galeri .g-yazi b, .t-galeri .g-yazi span, .t-bordo .b-bas, .t-bordo .b-soy, .t-bordo .b-dt b, .t-avize .a-isim, .a-kapak .a-kad, .t-kugu .k-ad, .t-kugu .k-son .k-etiket b, .t-kugu .k-tarih-ic small, .k-kapak .k-kad, .kb-kapak .kb-kad, .t-kabin .kb-kalp b").forEach(el => {
      el.style.fontSize = "";
      const ust = el.parentElement, cs = getComputedStyle(ust);
      // Hepsi yerleşim pikseli (scrollWidth/clientWidth): sayfa yakınlaştırılsa da doğru ölçer
      let sinir = ust.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      // Mutlak konumlu yazılarda (açılış ekranındaki isimler) kendi kutusu sınırdır
      if (getComputedStyle(el).position === "absolute" && el.clientWidth > 0) sinir = Math.min(sinir, el.clientWidth);
      // Satır içi/flex öğelerde kendi genişliği de ölçülür
      const tasma = () => el.scrollWidth > sinir;
      if (!(sinir > 0) || !tasma()) return;
      let fs = parseFloat(getComputedStyle(el).fontSize), n = 0;
      while (tasma() && fs > 7 && n++ < 40) { fs *= .95; el.style.fontSize = fs + "px"; }
    });
  }
  function ciz(kok, d, yanitGonder, ek) {
    ek = ek || {};
    kok.innerHTML = html(d, ek);
    const dil = dilOf(d), en = !!dil, T = x => tx(x, dil);
    if (dil) kok.setAttribute("lang", dil); else kok.removeAttribute("lang");
    requestAnimationFrame(() => sigdir(kok));
    if (!kok._sigdir) { kok._sigdir = 1; let t; const tekrar = () => { clearTimeout(t); t = setTimeout(() => sigdir(kok), 150); }; addEventListener("resize", tekrar); if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener("loadingdone", tekrar); }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => sigdir(kok));
    // Ortanca Arma önizlemesi: yıldız, armaya örnek illüstrasyonu getirir ve 400 ₺'lik çizim teklifini açar
    kok.querySelectorAll(".o-yildiz").forEach(b => b.addEventListener("click", () => {
      const h = b.closest(".o-giris"); if (!h) return; const ac = !h.classList.contains("o-goster");
      h.classList.toggle("o-goster", ac); b.setAttribute("aria-expanded", String(ac));
      const t = h.querySelector(".o-teklif"); if (t) t.hidden = !ac;
      b.querySelector("span").textContent = ac ? "Örneği gizle" : "İllüstrasyon ister misiniz?";
    }));
    // Tıklayınca açılan bölümler (Dantel Mektup: LCV mektubu, detay tepsisi)
    kok.querySelectorAll("[data-ac]").forEach(b => b.addEventListener("click", () => {
      const h = kok.querySelector("#" + b.dataset.ac); if (!h) return;
      const acik = h.hidden; h.hidden = !acik; b.setAttribute("aria-expanded", String(acik)); b.classList.toggle("acik", acik);
      if (acik) { requestAnimationFrame(() => sigdir(kok)); setTimeout(() => h.scrollIntoView({ behavior: "smooth", block: "start" }), 60); }
    }));
    const mf = kok.querySelector("form.mesaj-f");
    if (mf) {
    const mok = mf.querySelector(".rsvp-ok"), mbtn = mf.querySelector("button");
    mf.addEventListener("submit", async e => {
      e.preventDefault();
      const isim = mf.isim.value.trim(), mesaj = mf.mesaj.value.trim();
      if (!isim || !mesaj) { mok.textContent = T("Lütfen adınızı ve mesajınızı yazın."); mok.hidden = false; return; }
      mbtn.disabled = true; mok.hidden = false; mok.textContent = T("Gönderiliyor...");
      try {
        const k = ek.mesajGonder ? await ek.mesajGonder({ isim, mesaj }) : { isim, mesaj, zaman: new Date().toISOString() };
        if (k && k.beklemede) { mf.reset(); mok.textContent = T("Teşekkürler! Mesajınız çiftimizin onayından sonra deftere eklenecek."); }
        else { DIL = dil; const kart = mesajKart(k || { isim, mesaj }); DIL = ""; kok.querySelector(".mesajlar").insertAdjacentHTML("afterbegin", kart); mf.reset(); mok.textContent = T("Teşekkürler, mesajınız deftere eklendi."); }
      } catch { mok.textContent = T("Mesaj gönderilemedi, tekrar deneyin."); }
      finally { mbtn.disabled = false; }
    });
    }
    sayac();
    const ib = kok.querySelector("[data-iban]");
    if (ib) ib.addEventListener("click", async () => {
      const v = ib.dataset.iban;
      try { await navigator.clipboard.writeText(v); ib.textContent = T("Kopyalandı ✓"); }
      catch { const r = document.createRange(), n = kok.querySelector(".iban-no"); r.selectNodeContents(n); const sl = getSelection(); sl.removeAllRanges(); sl.addRange(r); ib.textContent = T("Seçildi, kopyalayın"); }
      setTimeout(() => { ib.textContent = T("IBAN'ı kopyala"); }, 2200);
    });
    const ic = kok.querySelector("[data-ics]");
    if (ic) ic.addEventListener("click", () => icsIndir(d));
    const f = kok.querySelector("form.rsvp");
    const ok = f.querySelector(".rsvp-ok");
    const btn = f.querySelector("button");
    f.addEventListener("submit", async e => {
      e.preventDefault();
      const isim = f.isim.value.trim();
      if (!isim) { ok.textContent = T("Lütfen adınızı yazın."); ok.hidden = false; return; }
      const durum = f.durum.value;
      const veri = { isim, kisi: durum === "Katılacak" ? Number(f.kisi.value) : 0, durum };
      btn.disabled = true; ok.hidden = false; ok.textContent = T("Gönderiliyor...");
      try {
        await yanitGonder(veri);
        f.isim.value = "";
        ok.textContent = durum === "Katılacak" ? T("Teşekkürler, sizi aramızda görmek için sabırsızlanıyoruz.") : T("Yanıtınız için teşekkürler.");
        if (d.slug && d.slug !== "ornek" && !f.querySelector(".lv-oner")) f.insertAdjacentHTML("beforeend",
          `<a class="lv-oner" href="/?ref=d-${esc(d.slug)}" target="_blank" rel="noopener" style="display:block;margin-top:5cqw;padding:4cqw;border:1px dashed var(--line2);color:var(--soft);font-size:3.4cqw;text-decoration:none;line-height:1.5">${en ? `${SOZ_EK.oner[DILLER.indexOf(dil)]} <b style="color:var(--acc)">LaVie Davetiye</b> →` : `Bu davetiyeyi beğendiniz mi? Siz de kendi dijital davetiyenizi <b style="color:var(--acc)">LaVie Davetiye</b> ile oluşturun →`}</a>`);
      } catch (err) {
        ok.textContent = T("Yanıt gönderilemedi. İnternet bağlantınızı kontrol edip tekrar deneyin.");
      } finally { btn.disabled = false; }
    });
  }

  // Anı Karesi: seçilen fotoğrafı tarayıcıda küçültür (uzun kenar 1200 px, JPEG), sunucuya hafif gider
  function fotoHazirla(dosya, uzun, sinir) {
    uzun = uzun || 1200; sinir = sinir || 700000;
    return new Promise((ok, hata) => {
      if (!dosya || !/^image\//.test(dosya.type)) return hata(new Error("tur"));
      const url = URL.createObjectURL(dosya), img = new Image();
      img.onload = () => {
        const k = Math.min(1, uzun / Math.max(img.naturalWidth, img.naturalHeight));
        const c = document.createElement("canvas");
        c.width = Math.round(img.naturalWidth * k); c.height = Math.round(img.naturalHeight * k);
        c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
        URL.revokeObjectURL(url);
        let q = 0.82, d = c.toDataURL("image/jpeg", q);
        while (d.length > sinir && q > 0.3) { q -= 0.1; d = c.toDataURL("image/jpeg", q); }
        ok(d);
      };
      img.onerror = () => { URL.revokeObjectURL(url); hata(new Error("okunamadi")); };
      img.src = url;
    });
  }
  // Düğün/nişan/kına/söz tasarımları ile özel gün tasarımları birbirine karışmaz
  const DUGUN_SECILEBILIR = TASARIMLAR.filter(t => !t.eski && !t.ozel && !t.pro);
  // Profesyonel Tasarım (2.000 TL) koleksiyonu: ayrı sergilenir, ayrı ödenir
  const PRO_SECILEBILIR = TASARIMLAR.filter(t => t.pro && !t.eski);
  const OZEL_SECILEBILIR = TASARIMLAR.filter(t => t.ozel);
  const SECILEBILIR = OZEL ? OZEL_SECILEBILIR : DUGUN_SECILEBILIR;
  // Galeri kartı kapağı: açılış ekranının görünümü (zarf yerine çerçeveli fotoğraf olan tasarımlar)
  function kapakHtml(d) {
    if ((d.tasarim || "") === "ortanca") return ortancaKapak(d, true);
    if ((d.tasarim || "") === "kabin") return kabinKapak(d, true);
    if ((d.tasarim || "") === "mavimuhur") return mmKapak(d, true);
    if ((d.tasarim || "") === "kinaperde") return kpKapak(d, true);
    if ((d.tasarim || "") === "kabuk") return kzKapak(d, true);
    if ((d.tasarim || "") === "gulmuhur") return gmKapak(d, true);
    if ((d.tasarim || "") === "bordo") { const ilk = s => String(s || "").trim().split(/\s+/)[0] || ""; const oz = ozelMi(d.tur || "Düğün");
      return `<div class="a-kapak b-akapak"><div class="a-kad">${oz ? esc(ilk(d.gelin)) : `${esc(ilk(d.gelin))} &amp; ${esc(ilk(d.damat))}`}</div><small>Açmak için dokunun</small></div>`; }
    if ((d.tasarim || "") === "bahce") { const ilk = s => String(s || "").trim().split(/\s+/)[0] || ""; const oz = ozelMi(d.tur || "Düğün");
      return `<div class="h-kapak"><small>Bir davetiyeniz var</small><div class="h-kad">${oz ? esc(ilk(d.gelin)) : `${esc(ilk(d.gelin))} &amp; ${esc(ilk(d.damat))}`}</div><img class="zf" src="/tasarim/bahce/zarf.webp" alt=""><div class="h-kip">Açmak için tıklayınız</div></div>`; }
    if ((d.tasarim || "") === "kugu") { const ilk = s => String(s || "").trim().split(/\s+/)[0] || ""; const oz = ozelMi(d.tur || "Düğün");
      return `<div class="k-kapak"><div class="k-kad">${oz ? esc(ilk(d.gelin)) : `${esc(ilk(d.gelin))} &amp; ${esc(ilk(d.damat))}`}</div><div class="k-kzarf"><img class="zf" src="/tasarim/kugu/zarf.webp" alt=""><img class="mh" src="/tasarim/kugu/muhur.webp" alt=""><img class="kc kc1" src="/tasarim/kugu/cicek-1.webp" alt=""><img class="kc kc2" src="/tasarim/kugu/cicek-2.webp" alt=""></div><small>Açmak için tıklayın</small></div>`; }
    if ((d.tasarim || "") === "avize") { const ilk = s => String(s || "").trim().split(/\s+/)[0] || ""; const oz = ozelMi(d.tur || "Düğün");
      return `<div class="a-kapak"><div class="a-kad">${oz ? esc(ilk(d.gelin)) : `${esc(ilk(d.gelin))} &amp; ${esc(ilk(d.damat))}`}</div><small>Açmak için dokunun</small></div>`; }
    if ((d.tasarim || "") === "dantel") { const ilk = s => String(s || "").trim().split(/\s+/)[0] || ""; const oz = ozelMi(d.tur || "Düğün");
      return `<div class="d-kapak"><small>Size bir mektup var</small><div class="d-kad">${oz ? esc(ilk(d.gelin)) : `${esc(ilk(d.gelin))} &amp; ${esc(ilk(d.damat))}`}</div><div class="d-ktep"><img class="tp" src="/tasarim/dantel/tepsi.webp" alt=""><img class="zf" src="/tasarim/dantel/zarf.webp" alt=""><img class="mh" src="/tasarim/dantel/muhur.webp" alt=""></div><small>Açmak için lütfen tıklayın</small></div>`; }
    if ((d.tasarim || "") !== "galeri") return "";
    const ilk = s => String(s || "").trim().split(/\s+/)[0] || "";
    const oz = ozelMi(d.tur || "Düğün");
    return `<div class="g-kapak"><div class="g-kad">${oz ? esc(ilk(d.gelin)) : `${esc(ilk(d.gelin))} &amp; ${esc(ilk(d.damat))}`}</div><div class="g-ktablo"><div class="g-kft" style="background-image:url(/tasarim/galeri/ornek-cift.webp)"></div><img src="/tasarim/galeri/buyuk.webp" alt=""></div><div class="g-kip">Açmak için tıklayınız</div></div>`;
  }
  // Sıralı fotoğraf alanları (fotoGrup'lu tasarımlar): dosyalar tıklanan kutudan başlayıp aynı gruptaki boş kutulara yerleşir; silinen kutu boş kalır
  function fotoYerlestir(td, F, i, yeni) {
    const N = td.fotoSayi || 4, A = Array.from({ length: N }, (_, k) => F[k] || "");
    const g = (td.fotoGrup || []).find(([a, b]) => i >= a && i < b) || [0, N];
    const bos = []; for (let k = i; k < g[1]; k++) if (!A[k] || k === i) bos.push(k); for (let k = g[0]; k < i; k++) if (!A[k]) bos.push(k);
    yeni.forEach((f, j) => { if (j < bos.length) A[bos[j]] = f; });
    while (A.length && !A[A.length - 1]) A.pop(); return A;
  }
  function fotoBosalt(F, i) { const A = F.slice(); A[i] = ""; while (A.length && !A[A.length - 1]) A.pop(); return A; }
  window.Lavie = { fotoYerlestir, fotoBosalt, AV_RENKLER, AV_VARSAYILAN, kapakHtml, ortancaKapak, kabinKapak, mmKapak, kpKapak, kzKapak, gmKapak, sigdir, cevir, enMi, dilOf, DILLER, ORNEK_PROGRAM, TASARIMLAR, SECILEBILIR, DUGUN_SECILEBILIR, PRO_SECILEBILIR, OZEL_SECILEBILIR, TURLER, DUGUN_TURLER, OZEL_TURLER, TUM_TURLER, ozelMi, adlar, ORNEK_OZEL, UST, YAZILAR, KATILIM_NOTLARI, esc, ciz, uzunTarih, fotoHazirla, ibanGecerli, ibanTemiz, ibanYaz };
})();
