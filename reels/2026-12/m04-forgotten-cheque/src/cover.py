import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/sea/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{window.words=(g,t)=>{{const q=g.createLinearGradient(0,0,0,690);q.addColorStop(0,'rgba(0,22,33,.97)');q.addColorStop(.66,'rgba(0,28,42,.95)');q.addColorStop(1,'rgba(0,30,44,0)');g.fillStyle=q;g.fillRect(0,0,W,690)}g.fillStyle=lg(g,0,1660,0,H,'rgba(0,26,39,0)','rgba(0,22,33,.90)');g.fillRect(0,1660,W,260);T(g,'الشيك اللي',540,392,112,'#fff');T(g,'نسيته',540,566,196,P.emL);T(g,'أرقام للتوضيح',540,1768,30,P.si2,{w:700});T(g,'snbelsystem@',540,1816,36,P.siL,{w:700})}}""")
    for f in map(int,sys.argv[1].split(',')): open(f'cover_{f}.jpg' if ',' in sys.argv[1] else 'cover.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({f},1)')))
    b.close()
