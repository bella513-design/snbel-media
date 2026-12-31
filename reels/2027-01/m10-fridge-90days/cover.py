import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/fridge/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{const oc=cam;cam=t=>{const c=oc(t);c[3]+=170;return c};window.dayhud=()=>{};dayhud=()=>{};words=(g,t)=>{{const q=g.createLinearGradient(0,0,0,860);q.addColorStop(0,'rgba(0,22,33,.97)');q.addColorStop(.62,'rgba(0,24,36,.86)');q.addColorStop(1,'rgba(0,26,39,0)');g.fillStyle=q;g.fillRect(0,0,W,860)}{const q=g.createLinearGradient(0,1640,0,H);q.addColorStop(0,'rgba(0,26,39,0)');q.addColorStop(.45,'rgba(0,24,36,.88)');q.addColorStop(1,'rgba(0,22,33,.96)');g.fillStyle=q;g.fillRect(0,1640,W,H-1640)}T(g,'الدَّين زي الحليب',540,402,128,'#ffffff',{});T(g,'إله تاريخ!',540,590,168,P.amL,{});T(g,'أرقام للتوضيح',540,1788,30,P.si,{w:700});T(g,'snbelsystem@',540,1836,36,P.siL,{w:700})}}""")
    for f in map(int,sys.argv[1].split(',')): open(f'cover_{f}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({f},1)')))
    b.close()
