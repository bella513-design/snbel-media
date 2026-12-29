# count-up textures for glass / sales / tax labels
import re
from playwright.sync_api import sync_playwright
import os; os.makedirs('num50',exist_ok=True)
N=24
def f(v): return f"{v:,}"
J={'glass':('+1,160',1160),'sales':('+1,000',1000),'tax':('+160',160)}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=2100,height=2800),device_scale_factor=.75)
    for k,(s,v) in J.items():
        g.goto(f'file:///home/claude/hero/{k}.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(200)
        for i in range(1,N+1):
            c=max(2,round(1+49*(i/N)**1.25)); g.evaluate("(t)=>{const K='"+k+"'; const n=[...document.querySelectorAll('.n')]; n[n.length-1].textContent=t; n[n.length-1].style.fontSize=(t.length>6?165:t.length>5?(document.title,K==='tax'?150:180):200)+'px'}",'+'+f(v*c)); g.screenshot(path=f'num50/{k}_{i:02d}.png',omit_background=True)
    b.close()
