# wird von build.py am Ende eingebunden: Mega-Typo-Varianten F–I auf Basis von B (Wrack)
def ff(name, file, weight=400):
    return f'@font-face{{font-family:"{name}";src:url(fonts/{file}.woff2) format("woff2");font-weight:{weight};font-display:swap}}\n'

MEGA_CSS = """
/* ===== Mega-Typo & Technoid-HUD ===== */
h1,h2,h3{font-family:var(--h,var(--display))}
.hero h1{line-height:.82;letter-spacing:-.02em;margin-top:24px}
h2{line-height:.84;letter-spacing:-.02em;overflow-wrap:anywhere}
.sec-head{display:block;position:relative}
.sec-head p{margin-top:28px;max-width:520px}
.bignum{position:absolute;right:-.02em;top:-.42em;font:900 clamp(140px,30vw,460px)/1 var(--h,var(--display));color:transparent;
  -webkit-text-stroke:1.5px rgba(255,42,26,.4);pointer-events:none;z-index:-1;letter-spacing:-.04em;text-shadow:none}
.ev h3{font-size:clamp(34px,6vw,92px);line-height:.9}
.ev .date .d{font-size:clamp(64px,9vw,124px);font-family:var(--h,var(--display))}
.next h3{font-size:clamp(40px,5vw,76px);line-height:.9}
.hud{position:absolute;font:600 10px/1.6 var(--mono);letter-spacing:.18em;text-transform:uppercase;color:var(--muted);z-index:1;pointer-events:none}
.hud.tl{top:22px;left:24px}.hud.tr{top:22px;right:24px;text-align:right}
.barcode{display:inline-block;width:120px;height:14px;margin-top:6px;opacity:.6;
  background:repeating-linear-gradient(90deg,currentColor 0 2px,transparent 2px 3px,currentColor 3px 4px,transparent 4px 7px,currentColor 7px 10px,transparent 10px 11px)}
.ticker{position:relative;z-index:2;overflow:hidden;background:var(--tick-bg,var(--red));color:var(--tick-fg,#0a0000);white-space:nowrap;border-block:2px solid #000}
.ticker div{display:inline-block;padding:14px 0 10px;font:400 clamp(20px,2.6vw,36px)/1 var(--h,var(--display));text-transform:uppercase;animation:tick 60s linear infinite}
@keyframes tick{to{transform:translateX(-50%)}}
@media(max-width:760px){.hud.tr{display:none}.bignum{top:-.2em}}
"""

MEGA_JS = r"""
<script>
/* Mega-Typo: riesige Sektornummern, HUD-Beschriftung, Laufband mit dem Programm */
(function(){
  const names = ['Programm','Merch','Records','Navigation'];
  document.querySelectorAll('section.block').forEach((s,i) => {
    const h = s.querySelector('.sec-head');
    if(h){ const n = document.createElement('div'); n.className = 'bignum'; n.setAttribute('aria-hidden','true'); n.textContent = String(i+1).padStart(2,'0'); h.prepend(n); }
    s.insertAdjacentHTML('beforeend', `<div class="hud tl" aria-hidden="true">GG/SEC-0${i+1} · ${names[i]}<br><span class="barcode"></span></div>
      <div class="hud tr" aria-hidden="true">52.52°N · 13.42°E<br>Deck −1 · Sektor ${i+1}</div>`);
  });
  const up = EVENTS.filter(e => e.published && e.date >= todayISO()).sort((a,b) => a.date.localeCompare(b.date));
  const items = up.length ? up.map(e => { const d = parseD(e.date); return `${WD[d.getDay()]} ${d.getDate()}.${d.getMonth()+1}. ${e.title} — ${(e.lineup||[]).join(' · ')}`; }) : ['Nächstes Programm folgt in Kürze'];
  const txt = ('+++ ' + items.join(' +++ ') + ' +++ Tickets an der Tür +++ Dircksenstraße 77–78 ').repeat(3);
  const t = document.createElement('div'); t.className = 'ticker'; t.setAttribute('aria-hidden','true');
  t.innerHTML = `<div>${esc(txt)}${esc(txt)}</div>`; document.querySelector('.hero').after(t);
})();
</script>
"""


CALM_CSS = """
/* ===== Ruhige Basis: Licht wie auf den Club-Fotos, kaum Flackern, kein Computer-Auge ===== */
.eye{display:none}
h1,h2,.hero h1,.hero h1 em,.eyebrow::before,.hero::before,section.block h2{animation:none!important}
.hero::before{inset:0;background:
  radial-gradient(26% 20% at 22% 0%,rgba(255,70,40,.55),transparent 72%),
  radial-gradient(24% 18% at 80% 0%,rgba(255,40,20,.5),transparent 72%),
  radial-gradient(45% 40% at 64% 58%,rgba(140,20,90,.16),transparent 72%),
  radial-gradient(12% 9% at 72% 74%,rgba(255,170,80,.14),transparent 72%)}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:-1;opacity:.55;
  background:conic-gradient(from 166deg at 22% -4%,transparent 0deg,rgba(255,40,20,.16) 8deg,rgba(255,40,20,.16) 26deg,transparent 34deg),
             conic-gradient(from 162deg at 80% -4%,transparent 0deg,rgba(255,40,20,.14) 8deg,rgba(255,40,20,.14) 26deg,transparent 34deg)}
section.block{background:radial-gradient(60% 260px at 50% 0,rgba(255,30,10,.10),transparent 100%)}
body::after{background:repeating-linear-gradient(0deg,rgba(0,0,0,.08) 0 1px,transparent 1px 4px),radial-gradient(ellipse at center,transparent 55%,rgba(0,0,0,.7) 100%)}
#grime{opacity:.3}
"""

# ---------- F: Megatype (Anton, rot) ----------
F_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Anton','anton-latin-400-normal') + ff('Space Mono','space-mono-latin-400-normal') + ff('Space Mono','space-mono-latin-700-normal',700) + """
/* ===== F: Megatype ===== */
:root{--h:"Anton",var(--display);--mono:"Space Mono",ui-monospace,monospace}
h1,h2,h3,.ev .date .d,.ticker div{font-weight:400}
.hero h1{font-size:clamp(96px,17vw,310px);line-height:.78}
@media(min-width:901px){.hero .wrap{grid-template-columns:1.25fr 1fr}}
h2{font-size:clamp(96px,20vw,340px);line-height:.78}
.ev h3{font-size:clamp(44px,7vw,110px)}
.next h3{font-size:clamp(48px,6vw,92px)}
.card h3{font-family:var(--display);font-size:17px}
.bignum{-webkit-text-stroke:2px rgba(255,42,26,.45)}
"""

# ---------- G: Gold (Unbounded, GG in Gold) ----------
G_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Unbounded','unbounded-latin-900-normal',900) + ff('Chakra Petch','chakra-petch-latin-400-normal') + ff('Chakra Petch','chakra-petch-latin-700-normal',700) + """
/* ===== G: Gold-GG (nur das Logo ist gold, alles andere bleibt rot/schwarz) ===== */
:root{--h:"Unbounded",var(--display);--body:"Chakra Petch",Helvetica,Arial,sans-serif}
body{font-family:var(--body);font-size:17px}
h1,h2,h3{font-weight:900}
.hero h1{font-size:clamp(46px,8.6vw,156px);line-height:.92}
h2{font-size:clamp(44px,10vw,180px);line-height:.9}
.ev h3{font-size:clamp(28px,4.4vw,64px)}
.next h3{font-size:clamp(30px,3.6vw,54px)}
.card h3{font-size:15px}
.ev .date .d{font-size:clamp(54px,7vw,100px)}
.gg{filter:drop-shadow(0 0 10px rgba(242,196,75,.4)) drop-shadow(0 0 40px rgba(255,42,26,.25))!important}
"""
GOLD_DEFS = '''<linearGradient id="goldGrad" gradientUnits="userSpaceOnUse" x1="0" y1="140" x2="40" y2="380">
      <stop offset="0" stop-color="#fff4c2"/><stop offset=".28" stop-color="#f2c44b"/><stop offset=".5" stop-color="#a8761e"/>
      <stop offset=".56" stop-color="#6e4b12"/><stop offset=".75" stop-color="#d9a53a"/><stop offset="1" stop-color="#fff0b0"/></linearGradient>
    <g id="g-arrow">'''

# ---------- H: Dot-Matrix (Doto, LED) ----------
H_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Doto','doto-latin-900-normal',900) + ff('Doto','doto-latin-700-normal',700) + ff('Space Mono','space-mono-latin-400-normal') + ff('Space Mono','space-mono-latin-700-normal',700) + """
/* ===== H: Dot-Matrix ===== */
:root{--h:"Doto",ui-monospace,monospace;--mono:"Space Mono",ui-monospace,monospace;--body:"Space Mono",ui-monospace,monospace;--tick-bg:#0a0000;--tick-fg:#ff3a22}
body{font-size:15px}
h1,h2,h3,.ev .date .d,.ticker div{font-weight:900}
.hero h1{font-size:clamp(64px,11.5vw,200px);line-height:.86;color:#ffd9cf;text-shadow:0 0 10px rgba(255,80,50,.9),0 0 40px rgba(255,42,26,.6)}
.hero h1 em{color:#ff3a22}
h2{font-size:clamp(60px,13vw,220px);line-height:.86;color:#ff3a22;text-shadow:0 0 10px rgba(255,42,26,.95),0 0 46px rgba(255,42,26,.55);letter-spacing:0}
.ev h3,.next h3{color:#ffd9cf;text-shadow:0 0 10px rgba(255,80,50,.7)}
.ticker{border-color:#ff2a1a}
.ticker div{text-shadow:0 0 8px #ff2a1a}
/* GG aus LED-Punkten, wie am DJ-Pult */
.hero .gg,#intro .gg{-webkit-mask:radial-gradient(circle,#000 52%,transparent 58%) 0 0/11px 11px;mask:radial-gradient(circle,#000 52%,transparent 58%) 0 0/11px 11px;
  filter:drop-shadow(0 0 6px #ff2a1a) drop-shadow(0 0 30px rgba(255,42,26,.7))!important;color:#ff4a2e}
.bignum{color:rgba(255,42,26,.08);-webkit-text-stroke:0;text-shadow:none}
.ev{font-family:var(--mono)}
.ev .lineup{font-family:var(--mono);font-size:15px;text-transform:uppercase}
.card h3{font-family:var(--mono);font-size:15px}
"""

# ---------- I: Sticker-Kacheln (Rubik Mono One, alles schief geklebt) ----------
I_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Rubik Mono One','rubik-mono-one-latin-400-normal') + ff('Chakra Petch','chakra-petch-latin-400-normal') + ff('Chakra Petch','chakra-petch-latin-700-normal',700) + """
/* ===== I: Sticker-Kacheln ===== */
:root{--h:"Rubik Mono One",var(--display);--body:"Chakra Petch",Helvetica,Arial,sans-serif}
/* Rubik Mono One ist reine Versalschrift; ihr großes Ä ist fehlerhaft (sieht aus wie À).
   Darum hier kein text-transform: Kleinbuchstaben erscheinen ohnehin als Versalien, ä korrekt. */
h1,h2,h3,.ticker div,.ev .date .d{text-transform:none}
body{font-family:var(--body);font-size:17px}
h1,h2,h3{font-weight:400}
.hero h1{font-size:clamp(40px,7.4vw,130px);line-height:1.08}
h2{font-size:clamp(38px,8.6vw,150px);line-height:1.1;text-shadow:none;animation:none}
.w{display:inline-block;background:var(--sbg);color:var(--sfg);padding:.1em .22em .04em;margin:.05em .12em .05em 0;border:.07em solid #f1e2da;
  border-radius:.14em;transform:rotate(var(--sr));box-shadow:.03em .08em .2em rgba(0,0,0,.7);text-shadow:none}
.hero h1 em{animation:none;text-shadow:none}
/* Kacheln = Aufkleber, schief geklebt */
.grid{gap:40px 32px}
.card,.next{border:7px solid #f1e2da!important;border-radius:18px;transform:rotate(var(--sr,0deg));box-shadow:0 14px 30px rgba(0,0,0,.65)}
.card:hover{transform:rotate(0deg) scale(1.04);z-index:5}
.card::before,.next::before{display:none}
.card::after,.next::after{content:"";position:absolute;right:-7px;bottom:-7px;width:44px;height:44px;z-index:3;display:block;left:auto;top:auto;transform:none;clip-path:none;
  background:linear-gradient(135deg,transparent 50%,#d9c6bb 50%,#fff 85%);border-bottom-right-radius:18px;box-shadow:-4px -4px 8px rgba(0,0,0,.35)}
.ev{transform:rotate(var(--sr,0deg));background:#120504;border:4px solid #f1e2da;border-radius:14px;padding:26px 24px;margin:18px 0}
.ev h3{font-size:clamp(24px,4vw,58px)}
.next h3{font-size:clamp(26px,3.4vw,50px)}
.card h3{font-family:var(--body);font-weight:700;font-size:17px}
.bignum{-webkit-text-stroke:2px rgba(241,226,218,.25)}
"""
I_JS = r"""
<script>
/* Sticker-Kacheln: jedes Wort der Headlines wird ein eigener Aufkleber, alle Kacheln schief geklebt */
(function(){
  let s = 13; const r = () => (s = (s*16807) % 2147483647) / 2147483647;
  const PAL = [['#ff2a1a','#fff'],['#f1e2da','#120303'],['#0b0b0b','#ff2a1a'],['#bdb6ad','#111'],['#f1e2da','#ff2a1a']];
  const tilt = (min,max) => { const v = min + r()*(max-min); return (r() < .5 ? -v : v).toFixed(1) + 'deg'; };
  function stickerize(el){
    const parts = [];
    el.childNodes.forEach(n => { if(n.nodeType === 3) n.textContent.split(/\s+/).filter(Boolean).forEach(w => parts.push([w,false])); else parts.push([n.textContent, true]); });
    el.innerHTML = parts.map(([w,em]) => { const [bg,fg] = em ? PAL[0] : PAL[1 + Math.floor(r()*(PAL.length-1))];
      return `<span class="w" style="--sbg:${bg};--sfg:${fg};--sr:${tilt(2,7)}">${esc(w)}</span>`; }).join(' ');
  }
  document.querySelectorAll('.hero h1, section.block h2').forEach(stickerize);
  const apply = () => {
    document.querySelectorAll('.card').forEach(c => c.style.setProperty('--sr', tilt(3,10)));
    document.querySelectorAll('.ev').forEach(c => c.style.setProperty('--sr', tilt(.6,2.2)));
    document.querySelector('.next')?.style.setProperty('--sr', tilt(2,5));
  };
  apply(); const orig = renderSite; renderSite = function(){ orig(); apply(); };
})();
</script>
"""

def make_gold(name, title, cls, css, data):
    global base
    keep = base
    base = base.replace('<defs>\n    <g id="g-arrow">', '<defs>\n    ' + GOLD_DEFS, 1)
    base = base.replace('stroke="currentColor" stroke-width="54"', 'stroke="url(#goldGrad)" stroke-width="54"', 1)
    base = base.replace('<polygon points="252,262 150,262 252,364" fill="currentColor" stroke="currentColor"', '<polygon points="252,262 150,262 252,364" fill="url(#goldGrad)" stroke="url(#goldGrad)"', 1)
    assert 'goldGrad' in base and base.count('url(#goldGrad)') == 3
    make(name, title, cls, css, data)
    base = keep

make('variante-f-megatype.html', 'Variante F: Megatype', 'v-wrack v-mega calm', F_CSS, B_DATA + MEGA_JS, B_JS)
make_gold('variante-g-gold.html', 'Variante G: Gold-GG', 'v-wrack v-gold calm', G_CSS, B_DATA + MEGA_JS + B_JS)
make('variante-h-dotmatrix.html', 'Variante H: Dot-Matrix', 'v-wrack v-dot calm', H_CSS, B_DATA + MEGA_JS, B_JS)
make('variante-i-sticker.html', 'Variante I: Sticker-Kacheln', 'v-wrack v-stk calm', I_CSS, B_DATA + MEGA_JS + I_JS, B_JS)


# ---------- J: Stencil (Big Shoulders Stencil) ----------
J_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Big Shoulders Stencil','big-shoulders-stencil-display-latin-900-normal',900) + ff('Kode Mono','kode-mono-latin-400-normal') + ff('Kode Mono','kode-mono-latin-700-normal',700) + """
/* ===== J: Stencil – wie aufgesprüht mit Schablone ===== */
:root{--h:"Big Shoulders Stencil",var(--display);--mono:"Kode Mono",ui-monospace,monospace}
h1,h2,h3,.ev .date .d,.ticker div{font-weight:900}
.hero h1{font-size:clamp(90px,16vw,290px);line-height:.8;letter-spacing:0}
h2{font-size:clamp(90px,18vw,310px);line-height:.8;letter-spacing:0}
.ev h3{font-size:clamp(44px,7vw,110px)}
.next h3{font-size:clamp(48px,6vw,96px)}
.card h3{font-family:var(--display);font-size:17px}
"""

# ---------- K: Glitch (Rubik Glitch, zerhackt) ----------
K_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Rubik Glitch','rubik-glitch-latin-400-normal') + ff('Kode Mono','kode-mono-latin-400-normal') + ff('Kode Mono','kode-mono-latin-700-normal',700) + """
/* ===== K: Glitch – zerhackte Headlines ===== */
:root{--h:"Rubik Glitch",var(--display);--mono:"Kode Mono",ui-monospace,monospace}
h1,h2,h3,.ev .date .d,.ticker div{font-weight:400}
.hero h1{font-size:clamp(56px,10vw,180px);line-height:.92}
h2{font-size:clamp(52px,11.5vw,200px);line-height:.9}
.ev h3{font-size:clamp(30px,4.6vw,70px)}
.next h3{font-size:clamp(32px,3.8vw,58px)}
.card h3{font-family:var(--display);font-size:16px}
"""

# ---------- L: Tektur (technoid, kantig) ----------
L_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Tektur','tektur-latin-900-normal',900) + ff('Tektur','tektur-latin-500-normal',500) + ff('Kode Mono','kode-mono-latin-400-normal') + ff('Kode Mono','kode-mono-latin-700-normal',700) + """
/* ===== L: Tektur – technoid und kantig ===== */
:root{--h:"Tektur",var(--display);--mono:"Kode Mono",ui-monospace,monospace}
h1,h2,h3,.ev .date .d,.ticker div{font-weight:900}
.hero h1{font-size:clamp(56px,10.4vw,186px);line-height:.88}
h2{font-size:clamp(54px,12vw,210px);line-height:.86}
.ev h3{font-size:clamp(30px,4.8vw,72px)}
.next h3{font-size:clamp(32px,4vw,60px)}
.card h3{font-family:"Tektur",var(--display);font-weight:500;font-size:16px}
"""

make('variante-j-stencil.html', 'Variante J: Stencil', 'v-wrack v-j calm', J_CSS, B_DATA + MEGA_JS, B_JS)
make('variante-k-glitch.html', 'Variante K: Glitch', 'v-wrack v-k calm', K_CSS, B_DATA + MEGA_JS, B_JS)
make('variante-l-tektur.html', 'Variante L: Tektur', 'v-wrack v-l calm', L_CSS, B_DATA + MEGA_JS, B_JS)

# ---------- M: Auswahl – Unbounded (13) für Logo-Schriftzug, Kode Mono (7) für Überschriften + Text ----------
M_CSS = B_CSS + MEGA_CSS + CALM_CSS + ff('Unbounded','unbounded-latin-900-normal',900) + ff('Kode Mono','kode-mono-latin-400-normal') + ff('Kode Mono','kode-mono-latin-500-normal',500) + ff('Kode Mono','kode-mono-latin-700-normal',700) + """
/* ===== M: Unbounded + Kode Mono ===== */
:root{--logo:"Unbounded",var(--display);--h:"Kode Mono",ui-monospace,monospace;--body:"Kode Mono",ui-monospace,monospace;--mono:"Kode Mono",ui-monospace,monospace}
body{font-family:var(--body);font-size:16px;line-height:1.6}
/* Schriftzug „Golden Gate“ = Logo-Schrift */
.hero h1,header.top .brand span:last-child,.legal span:first-child{font-family:var(--logo);font-weight:900}
.hero h1{font-size:clamp(46px,8.6vw,156px);line-height:.92;letter-spacing:-.01em}
header.top .brand span:last-child{font-size:14px;letter-spacing:.02em}
/* Überschriften + Fließtext = Kode Mono */
h2,h3,.ev .date .d,.ticker div,.bignum{font-family:var(--h);font-weight:700}
h2{font-size:clamp(50px,10.5vw,184px);line-height:.92;letter-spacing:-.03em}
.ev h3{font-size:clamp(28px,4.4vw,64px);line-height:1}
.next h3{font-size:clamp(30px,3.6vw,54px);line-height:1}
.card h3{font-size:16px;font-weight:700}
.ev .lineup{font-weight:500}
.btn,nav.main a{font-family:var(--body);font-weight:700}
.sec-head p,.next p,.contact p{font-size:15px}
"""
WALL_CSS = """
/* ===== Tapete statt Stickerwand: Damast aus dem Club-Foto, nur sichtbar wo das Licht hinfällt ===== */
.wall{position:absolute;inset:0;z-index:-1;pointer-events:none;
  background:url(assets/damast.jpg) center top/340px auto,linear-gradient(100deg,#a3140a 0%,#8a1208 55%,#6e4a14 100%);
  background-blend-mode:multiply;opacity:.75;
  -webkit-mask:radial-gradient(75% 100% at 50% 0,#000 0%,rgba(0,0,0,.45) 50%,transparent 100%);
          mask:radial-gradient(75% 100% at 50% 0,#000 0%,rgba(0,0,0,.45) 50%,transparent 100%)}
.hero .wall{opacity:1;
  -webkit-mask:radial-gradient(42% 85% at 22% 0,#000 10%,transparent 78%),radial-gradient(40% 80% at 80% 0,#000 10%,transparent 78%),linear-gradient(#0003,#0003);
          mask:radial-gradient(42% 85% at 22% 0,#000 10%,transparent 78%),radial-gradient(40% 80% at 80% 0,#000 10%,transparent 78%),linear-gradient(#0003,#0003)}
#grime{opacity:.15}
"""
WALL_JS = r"""
<script>
/* keine Sticker/Graffiti; stattdessen Tapete in Hero und Sektionen */
window.GG_DECORATE = null;
document.querySelectorAll('.hero, section.block').forEach(el => { const w = document.createElement('div'); w.className = 'wall'; w.setAttribute('aria-hidden','true'); el.prepend(w); });
</script>
"""
make('variante-m-auswahl.html', 'Variante M: Unbounded + Kode Mono', 'v-wrack v-m calm', M_CSS + WALL_CSS, WALL_JS + MEGA_JS, B_JS)

# ---------- N: wie M, aber das ganze Wandfoto (bearbeitet) als festes Hintergrundbild ----------
PHOTO_CSS = """
/* ===== Wandfoto als Hintergrund: rot getont, leicht weich, fremder Flyer unkenntlich ===== */
#bgwall{position:fixed;inset:0;z-index:-2;pointer-events:none;
  background:linear-gradient(90deg,#060101 0%,#060101 34%,rgba(6,1,1,.55) 52%,rgba(6,1,1,.25) 100%),url(assets/wand-bg.jpg) right 22%/64vw auto no-repeat,#060101}
@media(max-width:900px){#bgwall{background:linear-gradient(0deg,rgba(6,1,1,.6),rgba(6,1,1,.35)),url(assets/wand-bg.jpg) center 15%/cover}}
body{background:#060101}
.hero::before,.hero::after{opacity:.6}
section.block{background:linear-gradient(180deg,rgba(6,1,1,.55),rgba(6,1,1,.78))}
footer{background:rgba(4,0,0,.9)}
#grime{opacity:.12}
"""
PHOTO_JS = r"""
<script>
window.GG_DECORATE = null;
{ const b = document.createElement('div'); b.id = 'bgwall'; b.setAttribute('aria-hidden','true'); document.body.prepend(b); }
</script>
"""
make('variante-n-wandfoto.html', 'Variante N: Wandfoto', 'v-wrack v-m calm', M_CSS + PHOTO_CSS, PHOTO_JS + MEGA_JS, B_JS)

# ---------- Hintergrund-Varianten auf Basis von M (Tapeten-Muster aus dem Foto) ----------
BG_BASE_CSS = """
/* gemeinsame Basis: fester Hintergrund #bgwall, Inhalte laufen darüber */
body{background:#060101}
#bgwall{position:fixed;inset:0;z-index:-2;pointer-events:none;overflow:hidden}
#bgwall::before,#bgwall::after{content:"";position:absolute;top:0;bottom:0}
section.block{background:linear-gradient(180deg,rgba(6,1,1,.35),rgba(6,1,1,.7))}
footer{background:rgba(4,0,0,.92)}
#grime{opacity:.12}
"""
# O: geteilt – links rot angestrahlt, Säule, rechts Gold (wie auf dem Foto)
O_CSS = BG_BASE_CSS + """
#bgwall{background:radial-gradient(40% 45% at 18% 0,rgba(255,50,25,.35),transparent 75%),#060101}
#bgwall::before{left:0;width:47%;background:url(assets/damast.jpg) 0 0/320px auto,linear-gradient(180deg,#d01a0c,#7a0c06 70%,#2a0503);background-blend-mode:multiply;opacity:.85}
#bgwall::after{left:53%;right:0;background:url(assets/damast.jpg) 160px 0/320px auto,linear-gradient(180deg,#e0a63a,#9a5f1a 60%,#3a2008);background-blend-mode:multiply;opacity:.75}
/* die Säule dazwischen */
#bgwall{box-shadow:inset 0 0 160px rgba(0,0,0,.8)}
.pillar{position:fixed;top:0;bottom:0;left:47%;width:6%;z-index:-1;pointer-events:none;
  background:linear-gradient(90deg,#0b0404,#1c0a08 30%,#2a1210 50%,#120606 70%,#050101);box-shadow:0 0 40px rgba(0,0,0,.9)}
@media(max-width:900px){#bgwall::before{width:38%}#bgwall::after{left:46%}.pillar{left:38%;width:8%}}
"""
# P: Samt – dunkles Relief der Tapete, nur im Lichtkegel der Deckenleuchten sichtbar
P_CSS = BG_BASE_CSS + """
#bgwall{background:#070101}
#bgwall::before{left:0;right:0;background:url(assets/damast-relief.jpg) 0 0/340px auto,#8a1208;background-blend-mode:overlay;opacity:1;
  -webkit-mask:radial-gradient(38% 75% at 22% 0,#000 15%,transparent 80%),radial-gradient(36% 70% at 80% 0,#000 15%,transparent 80%),linear-gradient(#0005,#0005);
          mask:radial-gradient(38% 75% at 22% 0,#000 15%,transparent 80%),radial-gradient(36% 70% at 80% 0,#000 15%,transparent 80%),linear-gradient(#0005,#0005)}
"""
# Q: groß – Muster stark vergrößert, rot geflutet, wie ganz nah an der Wand
Q_CSS = BG_BASE_CSS + """
#bgwall{background:#060101}
#bgwall::before{left:0;right:0;background:url(assets/damast.jpg) center 0/760px auto,radial-gradient(70% 60% at 50% 0,#ff2a14,#9a0e06 55%,#300402);background-blend-mode:multiply;opacity:.9}
#bgwall::after{left:0;right:0;background:radial-gradient(ellipse at center,transparent 35%,rgba(0,0,0,.75) 100%)}
@media(max-width:900px){#bgwall::before{background-size:520px auto,cover}}
"""
BG_JS = r"""
<script>
window.GG_DECORATE = null;
{ const b = document.createElement('div'); b.id = 'bgwall'; b.setAttribute('aria-hidden','true'); document.body.prepend(b);
  if(document.body.classList.contains('v-o')){ const p = document.createElement('div'); p.className = 'pillar'; p.setAttribute('aria-hidden','true'); document.body.prepend(p); } }
</script>
"""
# make('variante-o-geteilt.html', 'Variante O: Tapete geteilt', 'v-wrack v-m v-o calm', M_CSS + O_CSS, BG_JS + MEGA_JS, B_JS)
# entfernt: make('variante-p-samt.html', 'Variante P: Tapete Samt', 'v-wrack v-m v-p calm', M_CSS + P_CSS, BG_JS + MEGA_JS, B_JS)
# entfernt: make('variante-q-gross.html', 'Variante Q: Tapete groß', 'v-wrack v-m v-q calm', M_CSS + Q_CSS, BG_JS + MEGA_JS, B_JS)
