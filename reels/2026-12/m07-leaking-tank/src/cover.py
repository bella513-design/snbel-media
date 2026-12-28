import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/tank/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{const oc=cam;cam=t=>{const c=oc(t);c[3]+=135;c[2]*=.95;return c};window.words=(g,t)=>{{const q=g.createLinearGradient(0,0,0,730);q.addColorStop(0,'rgba(232,244,242,.99)');q.addColorStop(.74,'rgba(232,244,242,.95)');q.addColorStop(1,'rgba(232,244,242,0)');g.fillStyle=q;g.fillRect(0,0,W,730)}g.fillStyle=lg(g,0,1700,0,H,[0,'rgba(214,226,231,0)'],[.4,'rgba(214,226,231,.92)'],[1,'rgba(214,226,231,.98)']);g.fillRect(0,1700,W,220);T(g,'صندوق محلّك',540,402,146,P.k1,{sh:0});T(g,'بينقّط!',540,606,168,'#A85F00',{sh:0});T(g,'أرقام للتوضيح',540,1800,30,P.k3,{w:700,sh:0});T(g,'snbelsystem@',540,1848,36,P.k2,{w:700,sh:0})}}""")
    for f in map(int,sys.argv[1].split(',')): open(f'cover_{f}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({f},1)')))
    b.close()
