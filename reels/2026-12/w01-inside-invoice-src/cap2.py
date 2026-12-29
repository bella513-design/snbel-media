from playwright.sync_api import sync_playwright
import sys; sys.path.insert(0,'/home/claude/worlds'); from tx import css
import os; os.makedirs('/home/claude/hero/cap',exist_ok=True); os.makedirs('/home/claude/hero/cap2',exist_ok=True)
C0=[('بتسجّل','فاتورة وحدة'),('بتنزل على','حساب الزبون'),('بتدخل على','المبيعات'),('وبتنحسب','الضريبة'),('والقيد بيطلع','لحاله')]
C=[('هاي بس','فاتورة وحدة'),('وكلها بتترتّب','لحالها')]+[('وباليوم بيصيروا',f"<span class=n style='font-size:190px;line-height:1.05'>{max(1,round(1+49*(i/24)**1.25)) if i else 1}</span>") for i in range(25)]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1080,height=420))
    for i,(a,c) in enumerate(C):
        for k,t in (('a',f"<div style='font-size:72px;font-weight:700;color:#F4F1E8;text-align:center;line-height:1.2;padding-top:20px'>{a}</div>"),('b',f"<div style='font-size:150px;font-weight:900;color:#1FD494;text-align:center;line-height:1.25;text-shadow:0 4px 0 #0a7d56,0 8px 0 #075c40,0 20px 36px rgba(0,0,0,.6);white-space:nowrap'>{c}</div>")):
            g.set_content(f"<meta charset=utf8><style>{css}</style>{t}"); g.goto('about:blank'); f=f'/home/claude/hero/cap2/{i}{k}.html'; open(f,'w').write(f"<meta charset=utf8><style>{css}</style>{t}"); g.goto('file://'+f); g.evaluate('document.fonts.ready'); g.wait_for_timeout(120); g.screenshot(path=f.replace('.html','.png'),omit_background=True)
    h="<div style='font-size:34px;font-weight:500;color:#cfd8d6;direction:ltr;text-align:center;padding-top:20px'>@snbelsystem</div>"; f='/home/claude/hero/cap/handle.html'; open(f,'w').write(f"<meta charset=utf8><style>{css}</style>{h}"); g.goto('file://'+f); g.wait_for_timeout(120); g.screenshot(path=f.replace('.html','.png'),omit_background=True)
    b.close()
