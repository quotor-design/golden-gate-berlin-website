import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
import base64, json, re
D=ROOT
RES={}
def tok(kind, name):
    if name not in RES:
        mime = 'image/jpeg' if kind=='assets' else 'font/woff2'
        RES[name] = f'data:{mime};base64,' + base64.b64encode(open(f'{D}{kind}/{name}','rb').read()).decode()
    return f'@@R:{name}@@'
def tokenize(html):
    return re.sub(r'(assets|fonts)/([\w-]+\.(?:jpg|woff2))', lambda m: tok(m.group(1), m.group(2)), html)

def bundle(out, title, V, note):
    global RES; RES = {}
    pages=[tokenize(open(D+f).read()) for _,f in V]
    data=json.dumps({'pages':pages,'res':RES}).replace('</','<\\/')
    btns='\n'.join(f'  <button data-i="{i}"{" class=on" if i==0 else ""}>{t}</button>' for i,(t,_) in enumerate(V))
    html=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
html,body{{margin:0;height:100%;background:#060101;color:#f1e2da;font:14px/1.4 "Helvetica Neue",Helvetica,Arial,sans-serif}}
.bar{{position:fixed;top:0;left:0;right:0;z-index:2;display:flex;gap:8px;align-items:center;padding:10px 14px;background:#110504;border-bottom:1px solid #3b1510;overflow-x:auto;-webkit-overflow-scrolling:touch}}
.bar b{{font:900 13px/1 "Arial Black",sans-serif;text-transform:uppercase;margin-right:8px;white-space:nowrap}}
.bar button{{flex:none;background:none;border:1.5px solid #f1e2da;color:#f1e2da;border-radius:999px;padding:8px 14px;font:700 12px/1 inherit;text-transform:uppercase;letter-spacing:.06em;cursor:pointer}}
.bar button.on{{background:#ff2a1a;border-color:#ff2a1a;color:#fff}}
iframe{{position:fixed;top:55px;left:0;width:100%;height:calc(100% - 55px);border:0;background:#060101}}
</style></head><body>
<div class="bar"><b>{note}</b>
{btns}
</div>
<iframe id="f" title="Variante"></iframe>
<script id="data" type="application/json">{data}</script>
<script>
// Fotos und Schriften liegen nur einmal in dieser Datei und werden beim Umschalten in die Variante eingesetzt.
const DATA = JSON.parse(document.getElementById('data').textContent);
const f = document.getElementById('f');
function show(i){{ f.srcdoc = DATA.pages[i].replace(/@@R:([^@]+)@@/g, (m, n) => DATA.res[n]);
  document.querySelectorAll('.bar button').forEach(b => b.classList.toggle('on', +b.dataset.i === i)); }}
document.querySelectorAll('.bar button').forEach(b => b.onclick = () => show(+b.dataset.i));
show(0);
</script>
</body></html>'''
    open(D+out,'w').write(html); print(out, len(html)//1024,'KB')

bundle('varianten.html','Golden Gate – Varianten',[('M · Tapete','variante-m-auswahl.html'),('N · Wandfoto','variante-n-wandfoto.html')],'Varianten')
bundle('varianten-archiv.html','Golden Gate – ältere Varianten',[('J · Stencil','variante-j-stencil.html'),('K · Glitch','variante-k-glitch.html'),('L · Tektur','variante-l-tektur.html'),
   ('F · Megatype','variante-f-megatype.html'),('G · Gold-GG','variante-g-gold.html'),('H · Dot-Matrix','variante-h-dotmatrix.html'),('I · Sticker','variante-i-sticker.html'),
   ('A · Raumschiff','index.html'),('B · Wrack','variante-b-wrack.html'),('C · Stickerwand','variante-c-stickerwand.html'),('Alt · Clean','index-v1-clean.html')],'Archiv')
