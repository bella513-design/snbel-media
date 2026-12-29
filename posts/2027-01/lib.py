import asyncio,pathlib,html as H
from playwright.async_api import async_playwright
F='/home/claude/engine-snbel-marketing/assets/fonts'
ff="".join(f"@font-face{{font-family:T;src:url('file://{F}/tajawal-{s}-{w}-normal.woff2');font-weight:{w}{';unicode-range:U+0000-00FF' if s=='latin' else ''}}}" for s in('arabic','latin') for w in(500,700,800))
K0,K1,K2,K3,K4,EM,EM2,EM3,EL,SI,SL,S2,AM,AL,AD='#00141f','#002333','#063042','#0B3B50','#0f5068','#10B77F','#0B7A55','#0F5A52','#46E6AE','#C9D6DC','#E6EEF1','#8FB0BD','#F2A93B','#FFDD9A','#A85F00'
BASE=ff+"""*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}body{font-family:T;direction:rtl;position:relative}
.tag{position:absolute;top:70px;left:80px;padding:10px 26px;border-radius:40px;font-size:28px;font-weight:700}.prob{position:absolute;top:142px;right:80px;font-size:32px;font-weight:800}
h1{position:absolute;top:196px;right:80px;left:50px;font-size:86px;line-height:1.17;font-weight:800;white-space:nowrap}h1 em{font-style:normal}
svg.v{position:absolute;left:0;top:450px}svg text{font-family:T;direction:rtl}
.sol{position:absolute;top:1078px;right:60px;left:60px;text-align:center;font-size:40px;line-height:1.5;font-weight:500;color:#E6EEF1}.sol b{color:#46E6AE;font-weight:800}
.nt{position:absolute;top:1214px;width:100%;text-align:center;font-size:26px;font-weight:500;color:#8FB0BD}.foot{position:absolute;bottom:48px;width:100%;text-align:center;font-size:30px;font-weight:700;direction:ltr;color:#fff}.end{position:absolute;bottom:0;width:100%;height:14px;background:#10B77F}"""
TH={'d':"body{background:radial-gradient(900px 620px at 82% 60%,rgba(15,90,82,.55),transparent 70%),linear-gradient(180deg,#002333,#063042 45%,#001a28);color:#fff}.tag{color:#46E6AE;border:2px solid rgba(70,230,174,.45)}.prob{color:#F2A93B}h1 em{color:#46E6AE}",
's':"body{background:linear-gradient(180deg,#E6EEF1 0,#E6EEF1 33%,#002333 33%,#063042 100%);color:#002333}.tag{color:#0B7A55;border:2px solid rgba(11,122,85,.5)}.prob{color:#A85F00}h1 em{color:#0B7A55}",
'm':"body{background:linear-gradient(180deg,#002333 0,#002333 33.5%,#0f5068 33.5%,#0B3B50 76%,#001a28 76%);color:#fff}.tag{color:#46E6AE;border:2px solid rgba(70,230,174,.45)}.prob{color:#F2A93B}h1 em{color:#F2A93B}",
'e':"body{background:linear-gradient(180deg,#0B7A55 0,#0F5A52 33%,#002333 33%,#00141f 100%);color:#fff}.tag{color:#E6EEF1;border:2px solid rgba(230,238,241,.5)}.prob{color:#FFDD9A}h1 em{color:#FFDD9A}"}
def T(x,y,t,s=36,c='#fff',a='middle',w=800,o=1,x_=''): return f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}" opacity="{o}" {x_}>{t}</text>'
def R(x,y,w,h,r=20,f='#fff',st=None,sw=4,d='',o=1,x_=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" opacity="{o}" '+(f'stroke="{st}" stroke-width="{sw}" '+(f'stroke-dasharray="{d}" ' if d else '') if st else '')+x_+'/>'
def L(p,c,w=6,d='',o=1): return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" '+(f'stroke-dasharray="{d}"' if d else '')+'/>'
def P(p,c,x_=''): return f'<path d="{p}" fill="{c}" {x_}/>'
def Ci(x,y,r,f,st=None,sw=5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" '+(f'stroke="{st}" stroke-width="{sw}"' if st else '')+'/>'
def ck(x,y,r=26,f=EM,s='#fff'): k=r/26; return Ci(x,y,r,f)+L(f'M{x-11*k} {y+1*k}l{8*k} {9*k}l{15*k} {-18*k}',s,5.5*k)
SH='filter="url(#sh)"'
DEF='<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".38"/></filter><pattern id="hz" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="28" height="28" fill="#F2A93B"/><rect width="13" height="28" fill="#ffc566"/></pattern></defs>'
def page(p):
    return f"<html><head><meta charset=utf-8><style>{BASE}{TH[p['th']]}{p.get('css','')}</style></head><body><div class=tag>{p.get('tag','مشاكل أصحاب الأعمال')}</div><div class=prob>{p.get('prob','المشكلة')}</div><h1>{p['h1']}</h1><svg class=v width=1080 height=620 viewBox='0 0 1080 620'>{DEF}{p['v']}</svg><div class=sol>{p['sol']}</div>{'<div class=nt>أرقام للتوضيح</div>' if p.get('nt',1) else ''}<div class=foot>@snbelsystem</div><div class=end></div></body></html>"
def render(PO,only=None):
    async def m():
        async with async_playwright() as pw:
            b=await pw.chromium.launch(); g=await b.new_page(viewport=dict(width=1080,height=1350))
            for k,p in PO.items():
                if only and k not in only: continue
                f=pathlib.Path(f'/home/claude/pjan/out/{k}.html'); f.write_text(page(p)); await g.goto(f'file://{f}'); await g.evaluate("document.fonts.ready"); await g.wait_for_timeout(150); await g.screenshot(path=f'out/{k}.jpg',type='jpeg',quality=92)
            await b.close()
    asyncio.run(m())
