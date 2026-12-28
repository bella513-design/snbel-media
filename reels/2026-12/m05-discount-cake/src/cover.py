import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/cake/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{const oc=cam;folks=()=>{};cam=t=>{const c=oc(t);c[3]+=125;c[2]*=.93;return c};window.words=(g,t)=>{{const q=g.createLinearGradient(0,0,0,690);q.addColorStop(0,'rgba(0,22,33,.97)');q.addColorStop(.66,'rgba(0,28,42,.95)');q.addColorStop(1,'rgba(0,30,44,0)');g.fillStyle=q;g.fillRect(0,0,W,690)}g.fillStyle=lg(g,0,1660,0,H,[0,'rgba(0,26,39,0)'],[.4,'rgba(0,24,36,.88)'],[1,'rgba(0,22,33,.95)']);g.fillRect(0,1660,W,260);T(g,'خصم 10%',540,404,150,'#fff');T(g,'أكل نصّ ربحك!',540,566,138,P.amL);T(g,'أرقام للتوضيح',540,1788,30,P.si2,{w:700});T(g,'snbelsystem@',540,1836,36,P.siL,{w:700})}}""")
    for f in map(int,sys.argv[1].split(',')): open(f'cover_{f}.jpg' if ',' in sys.argv[1] else 'cover.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({f},1)')))
    b.close()
