import base64,re,os,sys
os.chdir(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'final')); s=open('index.html').read()
def uri(p):
    mt={'jpg':'image/jpeg','woff2':'font/woff2'}[p.rsplit('.',1)[1]]
    return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
for r in set(re.findall(r'url\(["\']?((?:assets|fonts)/[^)"\']+)',s)):
    s=re.sub(r'url\((["\']?)'+re.escape(r)+r'\1\)',f'url("{uri(r)}")',s)
open('vorschau.html','w').write(s); print(os.path.getsize('vorschau.html')//1024,'KB')
