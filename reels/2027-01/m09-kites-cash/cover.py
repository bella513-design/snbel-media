import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/kites/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{const oc=cam;cam=t=>{const c=oc(t);c[2]*=.94;c[3]+=150;return c};window.words=(g,t)=>{{const q=g.createLinearGradient(0,0,0,860);q.addColorStop(0,'rgba(0,24,36,.97)');q.addColorStop(.62,'rgba(0,26,39,.88)');q.addColorStop(1,'rgba(0,26,39,0)');g.fillStyle=q;g.fillRect(0,0,W,860)}{const q=g.createLinearGradient(0,1640,0,H);q.addColorStop(0,'rgba(0,20,31,0)');q.addColorStop(.45,'rgba(0,20,31,.88)');q.addColorStop(1,'rgba(0,20,31,.96)');g.fillStyle=q;g.fillRect(0,1640,W,H-1640)}T(g,'بعت كثير…',540,402,150,'#ffffff',{sh:0});T(g,'وين الكاش؟',540,606,172,P.amL,{sh:0});T(g,'أرقام للتوضيح',540,1800,30,P.si,{w:700,sh:0});T(g,'snbelsystem@',540,1848,36,P.siL,{w:700,sh:0})}}""")
    for f in map(int,sys.argv[1].split(',')): open(f'cover_{f}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({f},1)')))
    b.close()
