from playwright.sync_api import sync_playwright
T='/home/claude/tajawal/'
css="".join(f"@font-face{{font-family:T;src:url('file://{T}Tajawal-{n}.ttf');font-weight:{w}}}" for n,w in (('500Medium',500),('700Bold',700),('800ExtraBold',800),('900Black',900)))+"*{margin:0;box-sizing:border-box}html,body{background:transparent;font-family:T;direction:rtl}.n{direction:ltr;unicode-bidi:isolate;font-variant-numeric:tabular-nums}"
def make(D,P):
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,(w,h,html) in P.items():
            g=b.new_page(viewport=dict(width=w,height=h)); f=f'{D}/{k}.html'; open(f,'w').write(f"<meta charset=utf8><style>{css}</style>{html}"); g.goto('file://'+f); g.evaluate('document.fonts.ready'); g.wait_for_timeout(150); g.screenshot(path=f'{D}/{k}.png',omit_background=True); g.close()
        b.close()
