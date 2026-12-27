import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
import re
base=open(ROOT+'index.html').read()

COMMON_JS = r'''
<script>
/* ===== Deko-Ebene: Aufkleber & Graffiti (Variante) ===== */
(function(){
  let seed = 2001; const rnd = () => (seed = (seed*16807) % 2147483647) / 2147483647;
  const pick = a => a[Math.floor(rnd()*a.length)];
  const NS = 'http://www.w3.org/2000/svg';
  // Filter für Sprühfarbe: raue Kanten + Overspray
  document.body.insertAdjacentHTML('afterbegin', `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
    <filter id="spray" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feGaussianBlur in="d" stdDeviation=".6" result="b"/>
      <feGaussianBlur in="SourceGraphic" stdDeviation="6" result="o"/><feComponentTransfer in="o" result="o2"><feFuncA type="linear" slope=".45"/></feComponentTransfer>
      <feMerge><feMergeNode in="o2"/><feMergeNode in="b"/></feMerge></filter>
    <filter id="worn"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="7" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -9 6.2" result="m"/>
      <feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
  </defs></svg>`);

  const STICKERS = window.GG_STICKERS;
  function sticker(spec){
    const el = document.createElement('div');
    el.className = 'stk stk-' + spec.shape;
    el.style.cssText = `--bg:${spec.bg};--fg:${spec.fg};--r:${spec.rot}deg;left:${spec.x}%;top:${spec.y}%;font-size:${spec.size||14}px`;
    el.innerHTML = spec.html;
    return el;
  }
  function throwUp(text, opt){ // Bubble-Letters mit Outline + Tropfen
    const svg = document.createElementNS(NS,'svg');
    svg.setAttribute('viewBox','0 0 600 200'); svg.setAttribute('class','graf');
    svg.style.cssText = `left:${opt.x}%;top:${opt.y}%;width:${opt.w}px;--r:${opt.rot}deg;opacity:${opt.o||.85}`;
    let drips = '';
    for(let i=0;i<opt.drips;i++){ const x = 60 + rnd()*480, l = 20 + rnd()*60;
      drips += `<path d="M${x} 140 v${l}" stroke="${opt.fill}" stroke-width="${3+rnd()*3}" stroke-linecap="round"/>`; }
    svg.innerHTML = `<g filter="url(#spray)" transform="skewX(-12)">
      <text x="310" y="140" text-anchor="middle" font-family="Arial Black,Impact,sans-serif" font-weight="900" font-size="150" letter-spacing="-8"
        fill="${opt.fill}" stroke="${opt.line}" stroke-width="14" paint-order="stroke" stroke-linejoin="round">${text}</text>${drips}</g>`;
    return svg;
  }
  function tag(text, opt){ // schnelle Signatur
    const svg = document.createElementNS(NS,'svg');
    svg.setAttribute('viewBox','0 0 400 120'); svg.setAttribute('class','graf');
    svg.style.cssText = `left:${opt.x}%;top:${opt.y}%;width:${opt.w}px;--r:${opt.rot}deg;opacity:${opt.o||.8}`;
    svg.innerHTML = `<g filter="url(#spray)"><text x="20" y="85" font-family="'Marker Felt','Brush Script MT','Segoe Script','Comic Sans MS',cursive" font-style="italic" font-weight="700"
      font-size="78" fill="none" stroke="${opt.color}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" transform="skewX(-18)">${text}</text>
      <path d="M20 100 q120 ${-10-rnd()*20} 330 -4" fill="none" stroke="${opt.color}" stroke-width="4" stroke-linecap="round"/></g>`;
    return svg;
  }
  function layer(host){
    let l = host.querySelector(':scope > .deco'); if(l) return l;
    l = document.createElement('div'); l.className = 'deco'; l.setAttribute('aria-hidden','true'); host.prepend(l); return l;
  }
  window.GG_DECO = { rnd, pick, sticker, throwUp, tag, layer };
  window.GG_DECORATE && window.GG_DECORATE(window.GG_DECO);
})();
</script>
'''

COMMON_CSS = '''
/* ===== Deko-Ebene ===== */
.hero,section.block,footer{position:relative;isolation:isolate}
.deco{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:0}
.hero .eye{z-index:-1}
.hero .wrap,section.block .wrap,footer .wrap{position:relative;z-index:1}
.stk,.graf{position:absolute;transform:translate(-50%,-50%) rotate(var(--r))}
.stk{background:linear-gradient(135deg,rgba(255,255,255,.16),transparent 38%,transparent 70%,rgba(0,0,0,.18)),var(--bg);color:var(--fg);font:900 1em/1 var(--display);
  text-transform:uppercase;text-align:center;padding:.7em .9em;outline:.22em solid #e7ddd0;outline-offset:0;opacity:.92;
  box-shadow:0 1px 0 rgba(0,0,0,.5),0 6px 14px rgba(0,0,0,.5);filter:url(#worn) saturate(.85)}
.stk small{display:block;font:700 .55em/1.2 var(--mono);letter-spacing:.12em;margin-top:.35em}
.stk-circle,.stk-ring{outline:none;box-shadow:0 0 0 .22em #e7ddd0,0 6px 14px rgba(0,0,0,.5)}
.stk-circle{border-radius:50%;width:7.5em;height:7.5em;display:grid;place-content:center;padding:0}
.stk-pill{border-radius:999px}
.stk-burst{width:8em;height:8em;display:grid;place-content:center;padding:0;clip-path:polygon(50% 0,61% 18%,80% 8%,79% 29%,100% 31%,87% 48%,100% 65%,79% 69%,80% 90%,61% 81%,50% 100%,39% 81%,20% 90%,21% 69%,0 65%,13% 48%,0 31%,21% 29%,20% 8%,39% 18%)}
.stk-burst,.stk-torn{outline:none}
.stk-torn{clip-path:polygon(0 4%,8% 0,22% 3%,40% 0,58% 4%,76% 1%,100% 5%,97% 30%,100% 55%,96% 78%,100% 100%,80% 96%,62% 100%,41% 95%,20% 100%,3% 96%,0 70%,4% 42%)}
.stk-warn{border:.25em solid var(--fg);border-radius:.3em}
.stk-ring{border-radius:50%;width:7em;height:7em;display:grid;place-content:center;padding:0;border:.35em double var(--fg)}
.stk svg.gg{width:5em;margin:0 auto;color:var(--fg)}
.graf{overflow:visible;mix-blend-mode:screen}
@media(max-width:760px){.stk{font-size:10px!important}.graf{max-width:70vw}}
'''

# ---------------- Variante B: Wrack ----------------
B_CSS = COMMON_CSS + '''
/* ===== Variante B: Wrack ===== */
:root{--rust:#7a2a12}
body::before{opacity:.22}
/* Kratzer & Rost */
#grime{position:fixed;inset:0;pointer-events:none;z-index:89;opacity:.55;mix-blend-mode:screen}
/* Stromausfall */
#blackout{position:fixed;inset:0;background:#000;pointer-events:none;z-index:95;opacity:0}
/* stärkeres Flackern */
.hero::before{animation:flicker 3.3s infinite}
.hero h1{animation:flicker 11s infinite}
h2{animation:flicker 13s infinite}
section.block:nth-of-type(2n) h2{animation-delay:-5s}
/* Gaffa-Tape an den Karten */
.card::after{content:"";position:absolute;top:-10px;left:50%;width:84px;height:24px;transform:translateX(-50%) rotate(-4deg);
  background:rgba(170,160,150,.55);z-index:3;clip-path:polygon(2% 0,98% 4%,100% 50%,97% 100%,3% 96%,0 45%);box-shadow:0 1px 2px rgba(0,0,0,.4)}
.card:nth-child(2n)::after{transform:translateX(-50%) rotate(5deg);left:38%}
.card:nth-child(3n)::after{display:none}
/* verbeulte Konsolen-Panels */
.card,.next{background-image:linear-gradient(180deg,rgba(255,255,255,.03),transparent 40%),radial-gradient(120% 80% at 100% 100%,rgba(122,42,18,.35),transparent 60%)}
.card:nth-child(4n+1){transform:rotate(-.6deg)}
.card:nth-child(4n+3){transform:rotate(.5deg)}
.ev .date .d{text-shadow:0 0 18px rgba(255,42,26,.5)}
/* Warnschild-Streifen breiter */
section.block::before{height:8px;opacity:.5}
'''
B_DATA = r'''
<script>
const S = (shape,bg,fg,html,size) => ({shape,bg,fg,html,size});
window.GG_STICKERS = true;
window.GG_DECORATE = d => {
  const logo = () => document.querySelector('#tpl-logo').innerHTML;
  const put = (host, x, y, rot, spec) => d.layer(host).append(d.sticker({...spec, x, y, rot}));
  const hero = document.querySelector('.hero');
  put(hero, 8, 14, -9, S('circle','#ff2a1a','#0a0000','Save<br>the<br>Gate',16));
  put(hero, 49, 88, 6, S('warn','#ece3d6','#111','Achtung<small>Bass-Reaktor · nicht berühren</small>',13));
  put(hero, 93, 12, 11, S('torn','#e9d6cc','#2a0603','GG-9000<small>Bordcomputer · bitte nicht füttern</small>',13));
  d.layer(hero).append(d.tag('gg crew', {x:40,y:9,w:300,rot:-6,color:'#e9d6cc',o:.55}));
  const secs = document.querySelectorAll('section.block');
  // Programm
  d.layer(secs[0]).append(d.throwUp('GATE', {x:80,y:20,w:520,rot:-5,fill:'#140505',line:'#ff5a36',drips:6,o:.7}));
  put(secs[0], 93, 70, -8, S('pill','#111','#ff2a1a','Kein Notausgang',13));
  put(secs[0], 4, 92, 7, S('burst','#ece3d6','#0a0a0a','Tür<br>23:59',15));
  // Shop
  d.layer(secs[1]).append(d.tag('motörgate', {x:58,y:8,w:340,rot:-3,color:'#ece3d6',o:.6}));
  put(secs[1], 95, 6, 12, S('ring','#0b0b0b','#e9d6cc','Wach<br>+ Schön',13));
  put(secs[1], 3, 55, -12, S('torn','#ff2a1a','#fff','Merch<small>Sektor 02</small>',14));
  // Records
  d.layer(secs[2]).append(d.throwUp('GGCR', {x:72,y:18,w:480,rot:4,fill:'#e9d6cc',line:'#120303',drips:4,o:.35}));
  put(secs[2], 92, 86, -6, S('circle','#e9d6cc','#120303','33⅓<small>RPM</small>',15));
  // Kontakt
  put(secs[3], 88, 22, 8, S('warn','#ff2a1a','#fff','Lost<br>&amp; Found',14));
  d.layer(secs[3]).append(d.tag('wer das liest ist drin', {x:62,y:86,w:420,rot:-4,color:'#ff5a36',o:.5}));
  const ft = document.querySelector('footer');
  d.layer(ft).append(d.throwUp('GG', {x:88,y:30,w:260,rot:-10,fill:'#ff2a1a',line:'#000',drips:3,o:.5}));
};
</script>
'''
B_JS = r'''
<div id="grime" aria-hidden="true"></div><div id="blackout" aria-hidden="true"></div>
<script>
/* Kratzer + Rostflecken als einmal erzeugtes SVG */
(function(){
  let s = 77; const r = () => (s = (s*16807) % 2147483647) / 2147483647;
  const W = 1600, H = 1000; let g = '';
  for(let i=0;i<70;i++){ const x=r()*W, y=r()*H, l=40+r()*260, a=(r()-.5)*1.2;
    g += `<path d='M${x|0} ${y|0} l${(Math.cos(a)*l)|0} ${(Math.sin(a)*l)|0}' stroke='rgba(255,220,200,${(.05+r()*.12).toFixed(2)})' stroke-width='${(.5+r()).toFixed(1)}'/>`; }
  for(let i=0;i<14;i++){ const x=r()*W, y=r()*H, rr=40+r()*160;
    g += `<circle cx='${x|0}' cy='${y|0}' r='${rr|0}' fill='url(%23rust)' />`; }
  const svg = `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 ${W} ${H}' preserveAspectRatio='none'><defs><radialGradient id='rust'><stop offset='0' stop-color='rgba(150,50,15,.28)'/><stop offset='1' stop-color='rgba(150,50,15,0)'/></radialGradient></defs>${g}</svg>`;
  document.getElementById('grime').style.background = `url("data:image/svg+xml,${svg.replace(/#/g,'%23').replace(/</g,'%3C').replace(/>/g,'%3E')}") center/cover`;
})();
/* Stromausfall: ab und zu geht kurz das Licht aus, nur das rote Auge glüht weiter */
(function(){
  if(matchMedia('(prefers-reduced-motion: reduce)').matches || document.body.classList.contains('calm')) return;
  const b = document.getElementById('blackout');
  const seq = [.95,.15,.9,.9,.3,.97,0];
  function outage(){
    let i = 0; const eye = document.querySelector('.eye');
    if(eye) eye.style.zIndex = 96, eye.style.position = 'fixed';
    const t = setInterval(() => { b.style.opacity = seq[i++];
      if(i >= seq.length){ clearInterval(t); if(eye) eye.style.position = '', eye.style.zIndex = ''; setTimeout(outage, 45000 + Math.random()*45000); } }, 70 + Math.random()*60);
  }
  setTimeout(outage, 20000);
})();
</script>
'''

# ---------------- Variante C: Stickerwand ----------------
C_CSS = COMMON_CSS + '''
/* ===== Variante C: Stickerwand ===== */
body{background:#0a0202 radial-gradient(90% 50% at 50% 0,#3a0805,transparent 70%) fixed}
/* Wand: lackierte Fliesen / Rauputz */
.hero,section.block{background:
  repeating-linear-gradient(0deg,transparent 0 79px,rgba(0,0,0,.35) 79px 81px),
  repeating-linear-gradient(90deg,transparent 0 79px,rgba(0,0,0,.35) 79px 81px)}
/* Dymo-Prägeband für Überschriften-Labels */
.eyebrow{display:inline-block;background:#d8150b;color:#fff;padding:7px 10px 6px;border-radius:3px;font:800 13px/1 var(--mono);letter-spacing:.22em;
  text-shadow:0 -1px 0 rgba(0,0,0,.45),0 1px 0 rgba(255,255,255,.35);box-shadow:inset 0 0 0 1px rgba(0,0,0,.25),0 3px 8px rgba(0,0,0,.5);transform:rotate(-1.5deg)}
.eyebrow::before{content:none}
.sec-head h2{margin-top:14px}
/* Überschriften gesprüht */
h2{color:#f1e2da;-webkit-text-stroke:2px #000;text-shadow:4px 4px 0 #ff2a1a,0 0 30px rgba(255,42,26,.35);transform:rotate(-1deg)}
/* Karten = angeklebte Flyer */
.card{border-radius:0;border:0;background:#e9d6cc;color:#120303;box-shadow:0 10px 25px rgba(0,0,0,.6)}
.card .body{color:#120303}
.card .price{color:#b5150b}.card .price.na{color:#6d5049}
.card .rec .cat,.rec .cat{color:#b5150b}
.card div[style*="muted"]{color:#6d5049!important}
.card::before{display:none}
.card::after{content:"";position:absolute;top:-12px;left:50%;width:92px;height:26px;transform:translateX(-50%) rotate(-3deg);background:rgba(240,230,200,.6);
  clip-path:polygon(3% 0,97% 6%,100% 40%,96% 100%,2% 94%,0 55%);z-index:3}
.card:nth-child(odd){transform:rotate(-1.4deg)}
.card:nth-child(even){transform:rotate(1.2deg)}
.card:nth-child(3n){transform:rotate(-.4deg)}
.card:hover{transform:rotate(0) scale(1.02)}
.rec .art{background:#120303}
/* Event-Zeilen wie getackerte Streifen */
.ev{background:linear-gradient(90deg,rgba(233,214,204,.04),transparent);margin:6px 0;border-bottom:1px dashed var(--line)}
.ev h3{display:inline-block;background:#ff2a1a;color:#fff;padding:6px 10px 2px;transform:rotate(-.8deg);box-shadow:3px 3px 0 #000}
.next{background:#e9d6cc;color:#120303;border:0;transform:rotate(1.2deg);box-shadow:0 14px 30px rgba(0,0,0,.6)}
.next p{color:#6d5049}.next .when{color:#b5150b}.next::before{display:none}
.next .eyebrow{color:#fff}
.next::after{content:"";position:absolute;top:-12px;left:30px;width:100px;height:26px;transform:rotate(-6deg);background:rgba(240,230,200,.6)}
.stk{filter:url(#worn)}
'''
C_DATA = r'''
<script>
window.GG_STICKERS = true;
window.GG_DECORATE = d => {
  const LOGO = document.querySelector('#tpl-logo').innerHTML;
  const S = [
    ['circle','#ff2a1a','#0a0000','Save<br>the<br>Gate'], ['burst','#ece3d6','#0a0a0a','Tür<br>23:59'],
    ['pill','#111','#ff2a1a','Golden Gate Club Records'], ['torn','#e9d6cc','#2a0603','Motörgate<small>Est. Dircksenstr.</small>'],
    ['ring','#0b0b0b','#e9d6cc','Wach<br>+ Schön'], ['warn','#ece3d6','#111','Achtung<small>Bassgefahr</small>'],
    ['circle','#e9d6cc','#ff2a1a', LOGO], ['pill','#ff2a1a','#fff','Tanzen ist Pflicht'], ['torn','#0d0d0d','#fff','Klubnacht<small>+ Afterhour</small>'],
    ['circle','#111','#e9d6cc','GGCR<small>Vinyl only</small>'], ['warn','#ff2a1a','#fff','Lost<br>&amp; Found'],
    ['torn','#bdb6ad','#111','Nightshade<small>Family</small>'], ['burst','#ff2a1a','#fff','100%<br>Gate'],
    ['pill','#e9d6cc','#111','Kein Notausgang'], ['circle','#ece3d6','#111','Smāland'], ['ring','#ff2a1a','#fff','Jannowitz-<br>brücke'],
  ];
  let k = 0;
  const next = () => { const [shape,bg,fg,html] = S[k++ % S.length]; return {shape,bg,fg,html,size:12 + Math.round(d.rnd()*6)}; };
  // dicht beklebte Ränder: links/rechts der Inhalte, oben in Ecken
  function bomb(host, n, zones){
    const l = d.layer(host);
    for(let i=0;i<n;i++){ const z = d.pick(zones);
      l.append(d.sticker({...next(), x: z[0] + d.rnd()*(z[1]-z[0]), y: z[2] + d.rnd()*(z[3]-z[2]), rot: (d.rnd()-.5)*40})); }
  }
  const narrow = innerWidth < 760;
  bomb(document.querySelector('.hero'), narrow?6:14, narrow?[[0,100,0,10],[0,100,90,100]]:[[0,6,0,60],[93,100,0,100],[20,90,0,7]]);
  const secs = document.querySelectorAll('section.block');
  secs.forEach((s,i) => bomb(s, narrow?3:7, narrow?[[60,100,0,6]]:[[62,100,0,14],[96,100,10,100]]));
  bomb(document.querySelector('footer'), narrow?3:6, [[30,100,0,8]]);
  // Graffiti quer drüber
  const L = h => d.layer(h);
  L(document.querySelector('.hero')).append(d.throwUp('GATE', {x:62,y:97,w:560,rot:-4,fill:'#ff2a1a',line:'#f1e2da',drips:8,o:.3}));
  L(document.querySelector('.hero')).append(d.tag('anarchy in the gate', {x:70,y:12,w:440,rot:-5,color:'#f1e2da',o:.55}));
  L(secs[0]).append(d.tag('bis 10 Uhr morgens', {x:72,y:94,w:380,rot:-3,color:'#ece3d6',o:.55}));
  L(secs[1]).append(d.throwUp('MERCH', {x:68,y:90,w:520,rot:3,fill:'#0d0d0d',line:'#000',drips:5,o:.45}));
  L(secs[2]).append(d.tag('ggcr forever', {x:60,y:92,w:360,rot:-6,color:'#bdb6ad',o:.6}));
  L(secs[3]).append(d.throwUp('GG', {x:86,y:22,w:280,rot:-8,fill:'#ece3d6',line:'#000',drips:4,o:.4}));
};
</script>
'''

def make(name, title, body_cls, css, data, extra=''):
    s = base.replace('</style>', css + '\n</style>', 1)
    s = s.replace('<body>', f'<body class="{body_cls}">', 1)
    s = s.replace('</body>', extra + data + COMMON_JS + '\n</body>', 1)
    s = s.replace('<title>Golden Gate Berlin</title>', f'<title>Golden Gate Berlin – {title}</title>')
    open(ROOT+name, 'w').write(s)

make('variante-b-wrack.html', 'Variante B: Wrack', 'v-wrack', B_CSS, B_DATA, B_JS)
make('variante-c-stickerwand.html', 'Variante C: Stickerwand', 'v-sticker', C_CSS, C_DATA)

# ---------------- Variante D: Tapete (nach Fotos aus dem Club) ----------------
D_CSS = COMMON_CSS + """
/* ===== Variante D: Tapete ===== */
:root{--gold:#d8a94a;--gold2:#8a6420}
/* Damast-Tapete aus dem Club, eingefärbt: rot angestrahlt */
body{background:#0b0202}
section.block,footer{background:
  linear-gradient(90deg,rgba(150,6,0,.35),rgba(40,6,2,.5) 55%,rgba(70,45,10,.4)),
  url(assets/damast.jpg) center/300px auto;background-blend-mode:normal,multiply;background-color:#8a140a}
section.block{box-shadow:inset 0 40px 80px rgba(0,0,0,.6),inset 0 -40px 80px rgba(0,0,0,.6)}
footer{background-color:#2a0503}
/* Hero: echtes Foto der Wand */
.hero{background:linear-gradient(90deg,rgba(0,0,0,.25),rgba(0,0,0,.55) 60%,rgba(0,0,0,.35)),linear-gradient(0deg,#0b0202,transparent 30%),url(assets/wand.jpg) center/cover}
.hero::before{background:radial-gradient(closest-side at 22% 8%,rgba(255,30,10,.55),transparent 70%)}
/* LED-Strahler (wie die PAR-Lampe im Club) statt Auge */
.eye{background:none;filter:drop-shadow(0 0 30px rgba(255,0,0,.8)) drop-shadow(0 0 110px rgba(255,0,0,.5));width:min(40vw,440px);right:3vw;top:34%;opacity:1}
.eye::after,.eye .core{display:none}
.eye svg{width:100%;height:100%;display:block;animation:flicker 8s infinite}
/* Flyer/Karten mit Lametta */
.next{background:rgba(10,14,14,.86);border:0}
.card{border-radius:0}
.tinsel{position:absolute;width:110px;height:110px;pointer-events:none;z-index:4;transform:translate(-50%,-50%)}
/* Edding-Gekritzel */
.scrawl{position:absolute;font:700 32px/1 'Marker Felt','Segoe Print','Bradley Hand',var(--body);color:rgba(255,235,225,.55);white-space:nowrap;
  transform:translate(-50%,-50%) rotate(var(--r));letter-spacing:.04em;text-transform:uppercase}
.scrawl.black{color:rgba(10,0,0,.75);text-transform:none}
h2{text-shadow:0 0 30px rgba(255,30,10,.6),0 3px 0 rgba(0,0,0,.6)}
.ev{background:rgba(0,0,0,.35)}
.events{border-top:0}
/* Sticker-Formen aus der Wand */
.stk-strip{writing-mode:vertical-rl;padding:.8em .5em;letter-spacing:.06em}
.stk-oct{width:6.5em;height:6.5em;display:grid;place-content:center;padding:0;clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%);font-size:1em}
.stk-oct span{display:block;background:#fff;color:#1e4fa3;width:5.6em;height:5.6em;margin:auto;display:grid;place-content:center;clip-path:inherit;border:0;font:900 .9em/1.1 var(--body)}
.stk-bumper{border-radius:.3em;border:.15em solid #fff;padding:.6em 1em;font-size:1.05em}
"""
D_DATA = r"""
<script>
window.GG_STICKERS = true;
window.GG_DECORATE = d => {
  const put = (host, x, y, rot, shape, bg, fg, html, size) => d.layer(host).append(d.sticker({shape,bg,fg,html,size,x,y,rot}));
  const scrawl = (host, x, y, rot, text, black) => { const el = document.createElement('div'); el.className = 'scrawl' + (black?' black':'');
    el.style.cssText = `left:${x}%;top:${y}%;--r:${rot}deg`; el.textContent = text; d.layer(host).append(el); };
  const hero = document.querySelector('.hero'), secs = document.querySelectorAll('section.block'), ft = document.querySelector('footer');
  // Sticker wie an der Säule
  put(hero, 2.5, 30, 0, 'strip', '#0d0d0d', '#e9d6cc', 'GATE&nbsp;BLEIBT', 15);
  put(hero, 50, 92, -6, 'bumper', '#efe7dc', '#111', 'Wat soll ick sagen …<br><b style="color:#c01">ick tanze!</b>', 14);
  put(hero, 4, 82, 8, 'oct', '#1e4fa3', '#1e4fa3', '<span>GOLDEN<br>GATE<br><small style="font-size:.6em">geprüft</small></span>', 14);
  scrawl(hero, 44, 8, -6, 'tanz mit mir');
  scrawl(hero, 40, 96, 3, 'schaun wa mal', true);
  // LED-Strahler: Gehäuse + LEDs im Raster
  const eye = document.querySelector('.eye'); if(eye){ let leds = '';
    for(let y=-4;y<=4;y++) for(let x=-4;x<=4;x++){ const cx = 100 + x*17 + (y%2?8.5:0), cy = 100 + y*15; if(Math.hypot(cx-100,cy-100) > 70) continue;
      leds += `<circle cx="${cx}" cy="${cy}" r="5.2" fill="url(#led)"/>`; }
    eye.innerHTML = `<svg viewBox="0 0 200 200"><defs><radialGradient id="led"><stop offset="0" stop-color="#fff1e6"/><stop offset=".35" stop-color="#ff5a3a"/><stop offset="1" stop-color="#b00800"/></radialGradient>
      <radialGradient id="lens"><stop offset="0" stop-color="#ff2a10" stop-opacity=".85"/><stop offset="1" stop-color="#5a0000"/></radialGradient></defs>
      <circle cx="100" cy="100" r="92" fill="#141414" stroke="#3a3a3a" stroke-width="4"/><circle cx="100" cy="100" r="82" fill="url(#lens)"/>${leds}
      <rect x="10" y="92" width="10" height="16" fill="#2a2a2a"/><rect x="180" y="92" width="10" height="16" fill="#2a2a2a"/></svg>`; }
  // Sektionen
  scrawl(secs[0], 82, 12, -8, 'bis die sonne kommt');
  put(secs[0], 95, 86, 6, 'bumper', '#efe7dc', '#111', 'Polsterzeit<br><b style="color:#c01">ab 6 Uhr</b>', 13);
  scrawl(secs[1], 76, 92, 5, 'jacke weg, tanzen!', true);
  put(secs[1], 97, 10, -10, 'strip', '#0d0d0d', '#e9d6cc', 'MOTÖRGATE', 14);
  scrawl(secs[2], 80, 10, -4, 'vinyl oder nix');
  put(secs[2], 95, 88, 12, 'oct', '#1e4fa3', '#1e4fa3', '<span>GGCR<br><small style="font-size:.6em">33⅓ geprüft</small></span>', 13);
  scrawl(secs[3], 70, 85, -3, 'wer suchet der findet', false);
  scrawl(ft, 80, 18, -5, 'bis nächstes wochenende', true);
  // Lametta an den Ecken der Flyer
  const tinsel = () => { let p = ''; for(let i=0;i<90;i++){ const a = d.rnd()*Math.PI*2, l = 18 + d.rnd()*36, c = d.pick(['#e8e8f0','#c9c9d6','#ff9a9a','#ffffff','#b0b0c0']);
      p += `<line x1="55" y1="55" x2="${(55+Math.cos(a)*l).toFixed(1)}" y2="${(55+Math.sin(a)*l).toFixed(1)}" stroke="${c}" stroke-width="${(.6+d.rnd()).toFixed(1)}"/>`; }
    const s = document.createElementNS('http://www.w3.org/2000/svg','svg'); s.setAttribute('viewBox','0 0 110 110'); s.setAttribute('class','tinsel'); s.innerHTML = p; return s; };
  const addTinsel = el => { [[0,0],[100,0]].forEach(([x,y]) => { const t = tinsel(); t.style.left = x+'%'; t.style.top = y+'%'; el.append(t); }); };
  addTinsel(document.querySelector('.next'));
  document.querySelectorAll('#shop .card:nth-child(3n+1), .rec:nth-child(2)').forEach(addTinsel);
};
</script>
"""
# Variante D entfernt (gefiel nicht)

# ---------------- Variante E: Dancefloor (Tapete + Fotos vom Floor) ----------------
E_CSS = D_CSS + """
/* ===== Variante E: Dancefloor ===== */
/* Hero = DJ-Pult mit leuchtendem GG */
/* Foto so platziert, dass das leuchtende GG am Pult rechts oben über der Event-Karte steht
   (GG sitzt im Foto bei 43 % / 68 %) */
.hero{background:#0b0202}
.booth{position:absolute;width:120vw;aspect-ratio:4/3;left:calc(74% - 51.6vw);top:calc(36% - 61.2vw);z-index:-2;pointer-events:none;
  background:url(assets/booth.jpg) center/cover;-webkit-mask:radial-gradient(ellipse 60% 55% at 43% 60%,#000 40%,transparent 100%);mask:radial-gradient(ellipse 60% 55% at 43% 60%,#000 40%,transparent 100%)}
.hero .wrap::before{content:"";position:absolute;inset:-60px -100vw;z-index:-1;background:linear-gradient(90deg,rgba(8,0,0,.85) 0%,rgba(8,0,0,.55) 48%,rgba(8,0,0,0) 62%);pointer-events:none}
.hero::before{background:radial-gradient(closest-side at 70% 10%,rgba(255,30,10,.35),transparent 70%)}
.eye{display:none}
@media(max-width:900px){.booth{width:230vw;left:calc(50% - 98.9vw);top:calc(66% - 117.3vw);opacity:.8}.hero .wrap::before{background:linear-gradient(0deg,rgba(8,0,0,.9) 30%,rgba(8,0,0,.35) 70%)}}
/* Deckenleuchten wie im Club */
.ceil{position:absolute;top:-30px;width:150px;height:110px;transform:perspective(400px) rotateX(58deg);z-index:0;pointer-events:none;
  background:radial-gradient(ellipse at center,#fff4e6 0 8%,#ff5a3a 22%,#ff1a0a 55%,#8a0000 100%);border:6px solid #2a0505;
  box-shadow:0 0 60px 20px rgba(255,20,0,.45),0 40px 120px rgba(255,20,0,.35);animation:flicker 10s infinite}
/* Discokugel */
.ball{position:absolute;top:0;width:90px;z-index:0;pointer-events:none}
.ball .wire{width:2px;height:70px;margin:0 auto;background:#555}
.ball svg{width:90px;height:90px;display:block;filter:drop-shadow(0 0 12px rgba(255,90,90,.6))}
.spot{position:fixed;width:6px;height:6px;border-radius:50%;background:#fff;box-shadow:0 0 8px 2px rgba(255,200,200,.8);pointer-events:none;z-index:88;opacity:.0;transition:opacity 1s}
/* abblätternde Farbe als Textur für Events und Kontakt */
#programm .ev{background:linear-gradient(90deg,rgba(20,0,0,.82),rgba(20,0,0,.55)),url(assets/farbe.jpg) center/280px auto}
#kontakt{background:linear-gradient(180deg,rgba(11,2,2,.92),rgba(11,2,2,.55) 50%,rgba(11,2,2,.92)),url(assets/raum.jpg) center 60%/cover}
"""
E_DATA = D_DATA.replace("const hero = document.querySelector('.hero'), secs","""const hero0 = document.querySelector('.hero');
  { const b = document.createElement('div'); b.className = 'booth'; hero0.prepend(b); }
  // Deckenleuchten + Discokugel in den Hero
  [[18,-6]].forEach(([x,r]) => { const c = document.createElement('div'); c.className = 'ceil'; c.style.left = x+'%'; c.style.rotate = r+'deg'; d.layer(hero0).append(c); });
  const ball = document.createElement('div'); ball.className = 'ball'; ball.style.left = innerWidth < 900 ? '84%' : '64%';
  let facets = ''; for(let y=0;y<10;y++) for(let x=0;x<14;x++){ const v = Math.floor(40 + d.rnd()*200);
    facets += `<rect x="${x*7}" y="${y*9}" width="6.4" height="8.4" fill="rgb(${v},${Math.floor(v*.55)},${Math.floor(v*.55)})"/>`; }
  ball.innerHTML = `<div class="wire"></div><svg viewBox="0 0 90 90"><defs><clipPath id="bc"><circle cx="45" cy="45" r="44"/></clipPath>
    <radialGradient id="bs" cx=".35" cy=".3"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient></defs>
    <g clip-path="url(#bc)"><g class="fac">${facets}<g transform="translate(98 0)">${facets}</g></g><circle cx="45" cy="45" r="44" fill="url(#bs)"/></g></svg>`;
  // echte Discokugel ist im Foto – eigene nur ohne Foto-Platz (Handy)
  if(innerWidth < 900) d.layer(hero0).append(ball);
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const g = ball.querySelector('.fac'); let off = 0; (function spin(){ off = (off + .25) % 98; g.setAttribute('transform', `translate(${-off} 0)`); requestAnimationFrame(spin); })();
    // Lichtpunkte der Kugel wandern über die Seite
    const spots = Array.from({length:18}, () => { const s = document.createElement('div'); s.className = 'spot'; document.body.append(s); return s; });
    let t = 0; (function drift(){ t += .0025; spots.forEach((s,i) => { const a = t*(1+i%3*.3) + i*.7;
      s.style.left = (50 + 48*Math.cos(a)) + 'vw'; s.style.top = (40 + 35*Math.sin(a*1.3+i)) + 'vh'; s.style.opacity = .25 + .45*Math.max(0,Math.sin(a*3+i)); }); requestAnimationFrame(drift); })();
  }
  const hero = document.querySelector('.hero'), secs""")
# Variante E entfernt (gefiel nicht)

exec(open(os.path.join(ROOT,'tools','mega.py')).read())
print('ok')
