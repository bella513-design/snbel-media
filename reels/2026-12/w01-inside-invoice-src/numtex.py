# count-up textures for glass / sales / tax labels
import re
from playwright.sync_api import sync_playwright
import os; os.makedirs('num',exist_ok=True)
N=22
def f(v): return f"{v:,}"
J={'glass':('+1,160',1160),'sales':('+1,000',1000),'tax':('+160',160)}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=2100,height=2800),device_scale_factor=.75)
    for k,(s,v) in J.items():
        g.goto(f'file:///home/claude/hero/{k}.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(200)
        for i in range(N+1):
            x=i/N; e=1-(1-x)**3; val='+'+f(round(v*e))
            g.evaluate("(t)=>{const n=[...document.querySelectorAll('.n')]; n[n.length-1].textContent=t}",val)
            if k=='glass':
                g.evaluate("""(e)=>{const s=document.querySelector('svg'); s.style.clipPath=`inset(-60px ${(1-e)*100}% -60px -60px)`}""",e)
            g.screenshot(path=f'num/{k}_{i:02d}.png',omit_background=True)
    b.close()
