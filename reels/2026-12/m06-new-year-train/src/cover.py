import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/train/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{const oc=cam;cam=t=>{const c=oc(t);c[3]+=135;c[2]*=.95;return c};window.words=(g,t)=>{{const q=g.createLinearGradient(0,0,0,730);q.addColorStop(0,'rgba(0,22,33,.99)');q.addColorStop(.74,'rgba(0,22,33,.95)');q.addColorStop(1,'rgba(0,22,33,0)');g.fillStyle=q;g.fillRect(0,0,W,730)}g.fillStyle=lg(g,0,1700,0,H,[0,'rgba(0,22,33,0)'],[.4,'rgba(0,22,33,.92)'],[1,'rgba(0,22,33,.98)']);g.fillRect(0,1700,W,220);T(g,'ليلة راس السنة',540,412,140,'#fff');T(g,'شو بصير بدفاترك؟',540,572,120,P.amL);T(g,'أرقام للتوضيح',540,1800,30,P.si2,{w:700});T(g,'snbelsystem@',540,1848,36,P.siL,{w:700})}}""")
    for f in map(int,sys.argv[1].split(',')): open(f'cover_{f}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({f},1)')))
    b.close()
