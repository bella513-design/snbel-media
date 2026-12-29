from kit import *
NAME='هاذ الزبون قديش عليه'; NF=825; BG=1; NOTE=True
LAB={'q':('؟','#FFC257',400,'c'),'inv':('فاتورة','#FFFFFF',700,'c'),'pay':('دفعة','#0B3B50',700,'c'),'bal':('الرصيد','#0B3B50',800,'c'),'l0':('جديد','#0B3B50',700,'c'),'l1':('30 يوم','#0B3B50',700,'c'),'l2':('60 يوم','#0B3B50',700,'c'),'cl':('مطعم السنابل','#EAF4F2',1200,'c'),'jd':('دينار','#9fd8c6',420,'c'),'sh':('كشف حساب','#0B3B50',900,'c'),'z0':('فاتورة','#0B3B50',600),'z1':('دفعة','#0A6A4B',600),'z4':('الرصيد','#FFFFFF',700),'cll':('اتصال','#0B3B50',700,'c')}
CAP=[('هاذ الزبون','قدّيش عليه؟','a',0,2.6),('الجواب بياخد','نص ساعة!','a',2.9,6.1),('بسُنْبُل','افتح كشف حسابه','g',6.4,8.95),('كل','فاتورة','g',9.15,10.7),('وكل','دفعة','g',10.9,13.35),('الرصيد بآخر سطر','900 دينار','g',13.6,15.6),('أعمار الذمم','بترتّب الزباين','g',15.9,18.6),('مين صارله','60 يوم؟','a',18.85,21.4),('بترن','للزبون الصح','g',21.7,25.9),('هاذ الزبون','قدّيش عليه؟','a',26.1,27.5)]
VO=[[328,.35,0,1.95,.1],[328,2.9,2.26,5.35,.1],[328,6.5,5.68,7.75,.1],[328,9.2,7.95,8.85,.1],[328,10.9,9.03,9.85,.1],[328,13.6,10.1,11.85,.1],[328,15.9,12.1,14.7,.1],[328,18.8,14.85,17.15,.1],[328,21.7,17.32,18.85,.1],[328,23.6,18.88,20.16,.1]]
MUS=dict(style='synthwave',bpm=104,root=57,mode='min',prog=[0,5,3,6],seed=61,sec=[(0,2.8,'intro'),(2.8,6.4,'dark'),(6.4,9,'soft'),(9,15.7,'full'),(15.7,18.7,'soft'),(18.7,21.6,'full'),(21.6,25.9,'drop'),(25.9,27.5,'end')])
FX=[(1.3,'pop',.6),(2.9,'whoosh',.8,.6)]+[(3.2+.3*k,'tick',.8) for k in range(9)]+[(6.55,'whoosh',1,.7)]+[(7.05+.14*k,'click',.6) for k in range(5)]+[(7.7,'shine',.7),(9.2,'thud',.7),(9.35,'pop'),(11.0,'thud',.7),(11.15,'coins',.7,.6),(12.05,'thud',.7),(12.2,'pop'),(12.95,'thud',.7),(13.1,'coins',.7,.6),(13.75,'ding'),(16.0,'whoosh',.9,.7)]+[(17.0+.22*k,'pop',.6) for k in range(6)]+[(20.0,'bell',.9),(21.8,'slide'),(22.2,'bell',.7),(22.7,'bell',.7),(23.8,'ding'),(26.0,'whoosh',.8,.8)]
FOG=[]
X=[1.02,.34,-.34,-1.02]; HB=[1.32,.77,1.65,.99]; TB=[9.15,10.95,12.0,12.9]; LX=[1.02,0,-1.02]
KEYS=[(0,0,0,1.25,-18,8,9.6),(2.5,0,0,1.25,-10,8,9.1),(3.7,0,0,1.45,8,9,12.0),(6.0,0,0,1.45,15,9,11.5),(7.4,0,0,1.55,3,8,12.8),(9.0,.25,0,1.45,-14,11,12.6),(10.6,.25,0,1.45,-9,11,12.0),(11.6,0,0,1.45,-2,11,12.8),(13.2,0,0,1.45,6,11,12.6),(14.3,-.70,0,1.50,16,9,10.0),(15.5,-.70,0,1.50,20,9,9.7),
(17.0,0,-.1,1.05,-4,22,14.4),(18.6,0,-.1,1.05,4,20,13.9),(19.9,-.72,0,.95,15,12,10.4),(21.4,-.72,0,.95,10,11,10.0),(22.6,-.05,-.6,1.20,-6,8,12.2),(25.6,-.05,-.6,1.20,-14,8,11.6),(27.5,0,0,1.25,-18,8,9.6)]
def build():
    lights(1.7); cy(2.6,.12,(0,0,-.07),'pet',None,.03,96); cy(2.615,.04,(0,0,-.075),'glg',None,.008,96)
    he=pawn(None,'amb',1.0); qm=grp(None,True); lbl('q',1.1,0,0,.03,qm,1.,'c'); pd=cy(.72,.14,(0,0,.06),'pet3',None,.03,64)
    ck=grp(None,True); cy(.98,.14,(0,0,-.05),'silw',ck,.03,72); cy(1.03,.10,(0,0,-.07),'ambf',ck,.02,72); [bx((.045,.15 if k%3 else .22,.03),(.80*math.sin(PI*k/6),.80*math.cos(PI*k/6),.03),'npt',ck,.006,(0,0,-PI*k/6)) for k in range(12)]; h1=grp(ck); bx((.06,.62,.035),(0,.27,.05),'npt',h1,.01); h2=grp(ck); bx((.075,.42,.035),(0,.17,.075),'ambf',h2,.01); cy(.07,.05,(0,0,.08),'npt',ck,.01,32)
    PPp=[]; random.seed(4)
    for k in range(9): g=grp(None,True); poly(rect(.42,.56,.03),.018,.003,'paper',0,g); [bx((w,.030,.008),(0,.14-.10*j,.012),'emd' if j==0 else 'sil',g,.002) for j,w in enumerate((.20,.30,.30,.24))]; PPp.append((g,random.uniform(0,6.28),random.uniform(1.25,1.75),random.uniform(.45,2.5),random.uniform(-.5,.5)))
    SH=grp(None,True); poly(rect(2.05,2.55,.14),.09,.02,'silw',0,SH); poly(rect(2.09,2.59,.155),.05,.012,'glg',-.04,SH); lbl('sh',.33,0,1.0,.05,SH,.9,'c'); RS=[]
    for k,(a,v,m) in enumerate((('z0','1,200','npt'),('z1','500','nk'),('z0','800','npt'),('z1','600','nk'),('z4','900','nw'))):
        g=grp(SH); g.location=(0,.58-.40*k,.05); (poly(rect(1.84,.36,.08),.05,.012,'emd',0,g) if k==4 else bx((1.80,.012,.01),(0,-.20,0),'sil',g,.002)); lbl(a,.235,.82,0,.03,g,.9); number(g,m,-.82,0,.23,'LEFT',.03,.010,v); RS.append(g)
    BK=[]
    for k in range(4):
        inv=k%2==0; g=grp(None); m='pet3' if inv else 'silw'; b=bx((.60,.60,1),(0,0,.5),m,g,.03); tp=bx((.62,.62,.05),(0,0,0),'emr' if not inv else 'amb',g,.015); f=grp(g,True); f.location=(0,-.312,0); lbl('inv' if inv else 'pay',.185,0,.12,.01,f,.95,'c'); number(f,'na' if inv else 'nk',0,-.13,.20,'CENTER',.02,.012,('+1,200','-500','+800','-600')[k]); BK.append((g,b,tp,f))
    fg=grp(None,True); cy(.022,.85,(0,.42,0),'sil',fg,.004,16,'y'); w=grp(fg); w.location=(.0,1.02,0); poly(rect(1.02,.52,.10),.07,.016,'silw',0,w); lbl('bal',.17,0,.13,.04,w,.9,'c'); nb=number(w,'nk',0,-.09,.27,'CENTER',.04,.014,'900')
    LN=[]
    for i,(m,lm) in enumerate((('emr','l0'),('silw','l1'),('amb','l2'))): g=grp(None); g.location=(LX[i],0,0); bx((.92,2.1,.05),(0,-.05,.02),'pet3',g,.02); s_=grp(g,True); s_.location=(0,-1.15,.16); poly(rect(.84,.30,.08),.08,.016,m,0,s_); lbl(lm,.22,0,0,.043,s_,.9,'c'); LN.append(g)
    CS=[]
    for k,(i,y,m,v) in enumerate(((0,.45,'emr','350'),(1,.45,'silw','700'),(2,.45,'emd','240'),(0,-.35,'emd','160'),(1,-.35,'emr','500'))): p=pawn(None,m,.62); t_=grp(None,True); poly(rect(.50,.22,.06),.05,.012,'pet',0,t_); number(t_,'nw',0,0,.16,'CENTER',.028,.010,v); CS.append((p,t_,LX[i],y))
    t9=grp(None,True); poly(rect(.62,.28,.08),.06,.014,'amb',0,t9); number(t9,'npt',0,0,.21,'CENTER',.034,.012,'900'); rg=grp(None); cy(.50,.02,(0,0,.055),'gla',rg,.004,64); cy(.45,.024,(0,0,.056),'pet3',rg,.004,64)
    ph=grp(None,True); poly(rect(1.20,2.30,.20),.14,.035,'dark',0,ph); poly(rect(1.08,2.18,.15),.02,.004,'pet',.07,ph); person(ph,'amb',.95).location=(0,.52,.09); lbl('cl',.20,0,-.02,.086,ph,1.,'c'); number(ph,'ng',0,-.33,.34,'CENTER',.09,.014,'900'); lbl('jd',.17,0,-.60,.086,ph,.9,'c'); cb=grp(ph); cb.location=(0,-.90,.08); poly(rect(.80,.26,.13),.06,.016,'emr',.02,cb); lbl('cll',.18,0,0,.056,cb,.9,'c'); wv=[tube([(s_*(.72+.14*j)+0,(.30+.08*j)*math.sin(a),.0) if 0 else (s_*(.66+.13*j)*math.cos(a)+0,1.05+(.20+.13*j)*math.sin(a),.0) for a in [(-.9+1.8*q/10) for q in range(11)]],.022,'glg',ph) for s_ in(-1,1) for j in range(2)]
    dust(110,29)
    hop=lambda t,a,d=.45:cl((t-a)/d)
    def apply(t):
        st=1-io((t-8.4)/.6)+io((t-26.0)/.7); st=cl(st); pd.scale=(max(.001,st),)*2+(max(.001,st),); hide(pd,st<.02)
        u=back((t-1.2)/.5,1.6)*(1-sm((t-6.2)/.35)) if t<20 else back((t-26.6)/.5,1.6); u=1 if t<.01 else (max(u,1-sm((t-6.2)/.35)) if t<20 else u); qm.scale=(max(.001,u*(1+.03*math.sin(t*3))),)*3; qm.location=(.62,-.35,1.95+.04*math.sin(t*1.6)); qm.rotation_euler=(PI/2,0,rad(-8)+.06*math.sin(t*1.3)); hide(qm,u<.01)
        u=back((t-2.85)/.6,1.1)*(1-io((t-6.15)/.5)); ck.location=(0,1.05,1.62); ck.scale=(max(.001,u*1.12),)*3; h1.rotation_euler=(0,0,-(t-2.85)*5.2); h2.rotation_euler=(0,0,-(t-2.85)*.55); hide(ck,u<.01)
        for k,(g,a,r_,z,tl) in enumerate(PPp): u=sm((t-3.1-.05*k)/.4)*(1-io((t-6.15)/.5)); q=a+t*.95; g.location=(r_*math.cos(q),r_*math.sin(q)*.8,z+.12*math.sin(t*1.4+k)); g.rotation_euler=(PI/2+.35*math.sin(t*1.1+k),tl*.4,.5*math.sin(t*.9+2*k)); g.scale=(max(.001,u),)*3; hide(g,u<.01)
        u=back((t-6.55)/.7,1.0)*(1-io((t-8.55)/.6)); SH.location=(0,.95,1.62-3.0*(1-u)); SH.rotation_euler=(PI/2-.08,0,.04*math.sin(t*1.3)); hide(SH,u<.02)
        if u>.02:
            for k,g in enumerate(RS): q=back((t-7.0-.14*k)/.35,1.5); g.scale=(max(.001,q),)*3
        # running balance blocks
        gone=io((t-15.75)/.55)
        for k,(g,b,tp,f) in enumerate(BK):
            u=back((t-TB[k])/.55,1.0); h=max(.02,HB[k]*u*(1-gone)); g.location=(X[k],0,0); b.scale=(1,1,h); b.location.z=h/2; tp.location.z=h+.01; f.location.z=max(.02,h-.36); q=back((t-TB[k]-.3)/.35,1.6)*(1-sm((t-15.7)/.2)); f.scale=(max(.001,q),)*3; hide(g,u<.01 or gone>.99)
        # where he stands
        pts=[(0,0,.13)]+[(X[k],0,HB[k]+.035) for k in range(4)]+[(LX[2],-.35,.05),(0,0,.13)]; tm=[8.35 if 0 else 8.7,TB[1]+.15,TB[2]+.15,TB[3]+.15,16.0,26.0]; tm=[TB[0]+.15]+tm[1:]; x,y,z=pts[0]
        for k,a in enumerate(tm):
            u=hop(t,a,.45 if k<4 else .7)
            if u>0: p0,p1=pts[k],pts[k+1]; e=sm(u); x,y,z=[lerp(p0[j],p1[j],e) for j in range(3)]; z+=(.40 if k<4 else .9)*math.sin(PI*u); 
        sc=lerp(1,.52,io((t-8.4)/.6)*(1-io((t-15.9)/.7))); sc=lerp(sc,.66,io((t-15.9)/.7)*(1-io((t-26.0)/.7))) if t>15.9 else sc
        he.location=(x,y,z); he.scale=(sc,)*3
        u=back((t-13.55)/.5,1.5)*(1-sm((t-15.6)/.25)); fg.location=(X[3]-.0,-.18,HB[3]+.62); fg.scale=(max(.001,u),)*3; hide(fg,u<.01); nb.data.body=cnt(t,13.6,.6,900) if 13.5<t<14.5 else '900'
        for i,g in enumerate(LN): u=back((t-16.15-.12*i)/.55,1.1)*(1-io((t-25.9-.05*i)/.6)); g.scale=(max(.001,u),)*2+(max(.001,u),); hide(g,u<.01)
        for k,(p,g,x_,y_) in enumerate(CS): a=17.0+.22*k; u=ei((t-a)/.35); q=back((t-a-.3)/.35,1.6)*(1-sm((t-25.7)/.25)); s1=(1-io((t-25.8)/.5)); p.location=(x_,y_,.05+2.8*(1-u)); p.scale=(max(.001,.62*s1),)*3; hide(p,t<a-.02 or s1<.01); g.location=(x_,y_-.05,1.28 if y_<0 else 1.30); g.scale=(max(.001,q),)*3; hide(g,q<.01)
        u=back((t-19.7)/.45,1.8)*(1-sm((t-25.7)/.25)); t9.location=(LX[2],-.42,1.40+.03*math.sin(t*3)); t9.scale=(max(.001,u),)*3; hide(t9,u<.01); rg.location=(LX[2],-.35,0); rg.scale=(max(.001,u*(1+.10*math.sin(t*6))),)*2+(1,); hide(rg,u<.01)
        u=back((t-21.75)/.7,1.0)*(1-io((t-25.75)/.6)); sh=.05*math.sin(t*46)*(sm((t-22.1)/.05)*(1-sm((t-22.6)/.1))+sm((t-22.7)/.05)*(1-sm((t-23.2)/.1))); ph.location=(.36,-1.35,1.35-3.2*(1-u)); ph.scale=(.92,)*3; ph.rotation_euler=(PI/2,sh,rad(-10)); hide(ph,u<.01 or t<21.7)
        if t>21.7:
            for j,o in enumerate(wv): o.hide_render=not(22.1<t<25.5) or math.sin(t*9-(j%2)*1.4)<-.1
    return apply
main(globals())
