from playwright.sync_api import sync_playwright
T='/home/claude/tajawal/'
css=f"""@font-face{{font-family:T;src:url('file://{T}Tajawal-500Medium.ttf');font-weight:500}}
@font-face{{font-family:T;src:url('file://{T}Tajawal-700Bold.ttf');font-weight:700}}
@font-face{{font-family:T;src:url('file://{T}Tajawal-800ExtraBold.ttf');font-weight:800}}
@font-face{{font-family:T;src:url('file://{T}Tajawal-900Black.ttf');font-weight:900}}
*{{margin:0;box-sizing:border-box}}html,body{{background:transparent;font-family:T;direction:rtl}} .n{{direction:ltr;unicode-bidi:isolate;font-variant-numeric:tabular-nums}}"""
P={}
rows=[('خدمات استشارية','2','250.000','500.000'),('تركيب وتدريب','1','300.000','300.000'),('دعم فني سنوي','1','200.000','200.000')]
tr=''.join(f"<div style='display:grid;grid-template-columns:2.4fr .6fr 1.2fr 1.2fr;padding:34px 0;border-bottom:3px solid #b9beb9;font-size:58px;font-weight:500'><div>{a}</div><div class=n style='text-align:center'>{b}</div><div class=n style='text-align:left'>{c}</div><div class=n style='text-align:left;font-weight:700'>{d}</div></div>" for a,b,c,d in rows)
import random; random.seed(5)
bar=''.join(f"<i style='display:inline-block;height:150px;width:{random.choice([5,5,8,12,16])}px;margin-left:{random.choice([5,7,10])}px;background:#14202a'></i>" for _ in range(52))
P['paper']=(2100,2800,f"""<div style='width:2100px;height:2800px;background:#ece9df;color:#0a141b;padding:150px 160px'>
<div style='display:flex;justify-content:space-between;align-items:flex-start'><div><div style='font-size:170px;font-weight:900;line-height:1'>فاتورة مبيعات</div><div style='font-size:58px;font-weight:500;margin-top:26px;color:#2c3a43'>شركة الأفق التجارية</div></div>
<div style='text-align:left;font-size:52px;font-weight:500;color:#2c3a43;line-height:1.55'><div class=n style='font-size:74px;font-weight:800;color:#0c8f62'>INV-0248</div><div class=n>24/12/2026</div></div></div>
<div style='height:10px;background:#14202a;margin:80px 0 20px'></div>
<div style='display:grid;grid-template-columns:2.4fr .6fr 1.2fr 1.2fr;font-size:46px;font-weight:700;color:#46545d;padding:18px 0'><div>البيان</div><div style='text-align:center'>الكمية</div><div style='text-align:left'>السعر</div><div style='text-align:left'>المجموع</div></div>{tr}
<div style='margin-top:80px;margin-right:760px;font-size:62px;font-weight:500'><div style='display:flex;justify-content:space-between;padding:16px 0'><span>المجموع</span><span class=n>1,000.000</span></div><div style='display:flex;justify-content:space-between;padding:16px 0'><span>ضريبة المبيعات 16%</span><span class=n>160.000</span></div></div>
<div style='margin-top:46px;background:#079463;color:#fff;border-radius:34px;padding:52px 60px;display:flex;justify-content:space-between;align-items:center'><span style='font-size:92px;font-weight:800'>الإجمالي</span><span class=n style='font-size:150px;font-weight:900;line-height:1'>1,160.000</span></div>
<div style='margin-top:120px;display:flex;justify-content:space-between;align-items:flex-end'><div class=n>{bar}</div><div style='font-size:44px;color:#46545d;font-weight:500'>مثال توضيحي</div></div></div>""")
def lab(t,v,c1='#ffffff',c2='#10B77F',extra=''):
    return f"<div style='width:2100px;height:2800px;position:relative'><div style='position:absolute;bottom:185px;left:350px;right:310px;white-space:nowrap;display:flex;justify-content:space-between;align-items:flex-end'><div style='font-size:158px;font-weight:900;color:{c1};line-height:1.1'>{t}</div><div class=n style='font-size:225px;font-weight:900;color:{c2};line-height:.95'>{v}</div></div>{extra}</div>"
P['glass']=(2100,2800,lab('ذمم الزبون','+1,160','#ffffff','#3DF0B0',"<svg style='position:absolute;left:170px;right:170px;bottom:560px;width:1760px;height:620px' viewBox='0 0 1760 620'><defs><linearGradient id=g x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color='#3DF0B0' stop-opacity='.55'/><stop offset=1 stop-color='#3DF0B0' stop-opacity='0'/></linearGradient></defs>"+''.join(f"<line x1=0 x2=1760 y1={y} y2={y} stroke='#fff' stroke-opacity='.16' stroke-width=4 />" for y in (40,220,400,580))+"<path d='M0 520 C200 500 280 400 460 420 S760 480 900 330 1200 300 1330 230 1600 120 1760 60 V620 H0Z' fill='url(#g)'/><path d='M0 520 C200 500 280 400 460 420 S760 480 900 330 1200 300 1330 230 1600 120 1760 60' fill=none stroke='#3DF0B0' stroke-width=18 stroke-linecap=round /><circle cx=1740 cy=66 r=34 fill='#fff'/></svg>"))
P['sales']=(2100,2800,lab('المبيعات','+1,000','#ffffff','#ffffff'))
P['tax']=(2100,2800,lab('ضريبة المبيعات','+160','#ffffff','#FFC25C').replace('font-size:158px','font-size:138px').replace('font-size:225px','font-size:205px'))
# ledger board
random.seed(11); tr=''
for k in range(46):
    x,y=random.randrange(60,2040,40),random.randrange(60,2740,40); L=random.randrange(160,760,40); d=random.choice([-1,1]); s=random.choice([40,80,120])
    tr+=f"<path d='M{x} {y} h{d*L//2} l{d*s} {s} h{d*L//2}' stroke='#C98F3A' stroke-opacity='.55' stroke-width='9' fill='none'/><circle cx={x} cy={y} r=17 fill='#E8B35A'/>"
def jr(a,b,c,col): return f"<div style='display:flex;justify-content:space-between;align-items:center;padding:16px 40px;border-radius:26px;background:rgba(3,22,30,.88);border:5px solid {col};font-size:88px;font-weight:800;color:#fff;margin-top:18px'><span style='color:{col};font-weight:700;font-size:70px;width:170px'>{a}</span><span style='flex:1'>{b}</span><span class=n style='font-weight:900;font-size:112px'>{c}</span></div>"
P['board']=(2100,2800,f"<div style='width:2100px;height:2800px;background:#06251f;position:relative'><svg style='position:absolute;inset:0' width=2100 height=2800>{tr}</svg><div style='position:absolute;bottom:130px;left:330px;right:330px'><div style='font-size:112px;font-weight:900;color:#E8B35A;margin-bottom:0'>القيد المحاسبي</div>{jr('مدين','ذمم الزبون','1,160','#3DF0B0')}{jr('دائن','المبيعات','1,000','#FFC25C')}{jr('دائن','ضريبة المبيعات','160','#FFC25C')}</div></div>")
P['title']=(1080,1920,"<div style='position:absolute;top:86px;width:1080px;text-align:center'><div style='font-size:74px;font-weight:700;color:#F4F1E8'>شو في جوّا</div><div style='font-size:176px;font-weight:900;line-height:1.05;color:#1FD494;text-shadow:0 5px 0 #0a7d56,0 10px 0 #075c40,0 22px 40px rgba(0,0,0,.55)'>الفاتورة؟</div></div><div style='position:absolute;bottom:44px;width:1080px;text-align:center;font-size:34px;font-weight:500;color:#cfd8d6;direction:ltr'>@snbelsystem</div>")
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(w,h,html) in P.items():
        g=b.new_page(viewport=dict(width=w,height=h)); open(f'{k}.html','w').write(f"<meta charset=utf8><style>{css}</style>{html}")
        g.goto(f'file:///home/claude/hero/{k}.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=f'{k}.png',omit_background=True); g.close()
    b.close()
# background glows
import numpy as np, cv2
H,W=960,540; y,x=np.mgrid[0:H,0:W].astype(np.float32); im=np.zeros((H,W,3),np.float32); im[:]=(0.006,0.018,0.026)
def gl(cx,cy,r,c):
    d=np.exp(-(((x-cx)**2+(y-cy)**2)/(2*r*r)))[...,None]; return d*np.array(c,np.float32)
im+=gl(470,430,150,(.0,.115,.075))+gl(40,760,140,(.12,.055,.01))+gl(270,150,190,(.012,.035,.045))
srgb=np.where(im<=.0031308,im*12.92,1.055*np.power(im,1/2.4)-.055); srgb+=np.random.default_rng(1).normal(0,.004,srgb.shape)
cv2.imwrite('bg.png',cv2.resize((srgb.clip(0,1)*65535).astype(np.uint16)[...,::-1],(1080,1920),interpolation=cv2.INTER_CUBIC))
