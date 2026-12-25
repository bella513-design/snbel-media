import base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/motion/inside/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
    g.evaluate("""()=>{window.words=(g,t)=>{g.fillStyle=lg(g,0,0,0,640,'rgba(0,22,33,.96)','rgba(0,24,36,.80)','rgba(0,26,39,0)');g.fillRect(0,0,W,640);g.fillStyle=lg(g,0,1660,0,H,'rgba(0,26,39,0)','rgba(0,22,33,.92)');g.fillRect(0,1660,W,260);T(g,'شركتك',540,424,176,P.emL);T(g,'من جوّا',540,556,112,'#fff');T(g,'أرقام للتوضيح',540,1768,30,P.si2,{w:700});T(g,'snbelsystem@',540,1816,36,P.siL,{w:700})}}""")
    open('cover.jpg','wb').write(base64.b64decode(g.evaluate('frame(855,1)'))); b.close()
