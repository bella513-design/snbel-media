from kit import *
NAME='شو في جوا سيارة الشركة'; NF=840; BG=2; NOTE=True
LAB={'pr':('السعر','#EAF4F2',600,'c'),'yr':('سنة','#0B3B50',400,'c'),'c0':('إهلاك','#0B3B50',700,'c'),'c1':('بنزين','#0B3B50',700,'c'),'c2':('تأمين','#0B3B50',700,'c'),'c3':('صيانة','#0B3B50',700,'c'),'tt':('كلفة السنة','#EAF4F2',900,'c'),'jd':('دينار','#bfe9da',420,'c')}
CAP=[('شو في جوّا','سيارة الشركة؟','g',0,2.8),('اشتريتها بـ','12,000 دينار','g',3.0,5.4),('مش مصروف يوم','بتخدمك 5 سنين','g',5.7,8.8),('كل سنة بتنزل','2,400 دينار','a',9.1,12.4),('اسمها','الإهلاك','a',12.6,14.2),('وفوقها بنزين','تأمين وصيانة','a',14.5,18.6),('كلفتها بالسنة','4,800 دينار','a',18.9,21.9),('احسبها صح','قبل ما تشتري الثانية','g',22.1,25.7),('شو في جوّا','سيارة الشركة؟','g',25.9,28)]
VO=[[341,.35,.82,3.04,.14],[341,3,3.04,4.9,.14],[341,5.7,4.9,6.76,.14],[341,7.3,6.76,8.4,.14],[341,9.1,8.4,9.7,.14],[341,10.3,9.7,11.11,.14],[341,12.6,11.11,12,.14],[341,13.37,12,13.02,.14],[341,15,13.02,15.97,.14],[341,18.9,15.97,17.15,.14],[341,20.04,17.15,18.79,.14],[341,22.1,18.79,19.77,.14],[341,23.04,19.77,21.36,.14]]
MUS=dict(style='synthwave',bpm=108,root=50,mode='min',prog=[0,3,5,4],seed=151,sec=[(0,2.9,'intro'),(2.9,8.9,'soft'),(8.9,18.7,'full'),(18.7,22,'break'),(22,25.8,'drop'),(25.8,28,'end')])
FX=[(.2,'motor',.6,1.2),(3.1,'pop'),(3.4,'count',1,.9),(5.6,'whoosh',1.1,.7),(5.9,'thud',.7),(6.6,'click'),(6.9,'click'),(7.2,'click'),(7.5,'click'),(7.8,'click'),(9.3,'count',.9,.5),(9.9,'slide',.8),(10.4,'tick'),(10.8,'tick'),(11.2,'tick'),(11.6,'tick'),(12.8,'stamp',.9),(14.6,'pop'),(15.6,'pop'),(16.6,'pop'),(17.6,'pop'),(19.0,'whoosh',.9,.6),(19.8,'count',1,.9),(20.8,'stamp',.8),(23.0,'ding'),(25.4,'whoosh',.8,.8),(26.2,'thud',.7)]
KEYS=[(0,0,0,.62,-28,13,9.6),(2.6,0,0,.62,-16,12,9.0),(4.0,0,0,.85,10,12,10.4),(5.3,0,0,.85,14,12,10.2),(6.6,0,0,1.15,-14,13,13.4),(8.5,0,0,1.15,-22,13,13.0),(10.2,0,-.3,1.05,8,13,12.4),(12.2,0,-.3,1.05,13,12,12.0),(13.8,0,-.3,1.05,9,12,11.6),(15.6,0,-.4,1.20,-10,14,13.2),(18.4,0,-.4,1.20,-16,14,12.8),(20.2,0,-.2,1.15,4,10,11.4),(21.7,0,-.2,1.15,8,10,11.0),(23.6,0,0,.85,-10,13,12.2),(25.4,0,0,.85,-18,13,11.8),(28,0,0,.62,-28,13,9.6)]
def build():
    lights(1.8); cy(2.35,.12,(0,0,-.07),'pet',None,.03,96); cy(2.365,.04,(0,0,-.075),'glg',None,.008,96)
    # the car, able to come apart
    C0=grp(None,True); g,body,win,wh,lt=car(C0,'emr',1.18); EN=grp(g); bx((.40,.26,.44),(-.66,.42,0),'alu',EN,.03); [cy(.05,.46,(-.78+.12*k,.58,0),'sil',EN,.01,24) for k in range(3)]; bx((.14,.10,.30),(-.66,.60,0),'ambf',EN,.02); CH=grp(g); bx((1.86,.06,.10),(0,.20,-.26),'dark',CH,.02); bx((1.86,.06,.10),(0,.20,.26),'dark',CH,.02); [bx((.08,.06,.52),(x,.20,0),'dark',CH,.02) for x in(-.6,0,.6)]; cy(.045,1.5,(.05,.13,.12),'sil',CH,.01,20,'x'); SE=grp(g)
    for x in(-.10,.34):
        for z in(-.18,.18): bx((.24,.08,.26),(x,.38,z),'ambf',SE,.03); bx((.07,.34,.26),(x+.12,.54,z),'ambf',SE,.03,(0,0,rad(-10)))
    tp=grp(None,True); poly(rect(1.36,.62,.13),.09,.02,'pet',0,tp); poly(rect(1.40,.66,.145),.05,.010,'glg',-.03,tp); lbl('pr',.17,0,.19,.045,tp,1.,'c'); np_=number(tp,'ng',0,-.09,.33,'CENTER',.045,.014,'12,000')
    # five years : five slices of value
    YR=[]
    for k in range(5): g_=grp(None,True); poly(rect(.46,.86,.08),.10,.02,['emr','emd','emr','emd','emr'][k],0,g_); o2=poly(rect(.46,.86,.08),.10,.02,'alu',0,g_); q=grp(g_); q.location=(0,.20,.055); number(q,'nw',0,.02,.30,'CENTER',.0,.012,str(k+1)); q2=grp(g_); q2.location=(0,-.22,.055); n2=number(q2,'nw',0,0,.145,'CENTER',.0,.008,'2,400'); YR.append((g_,g_.children[0],o2,n2))
    # yearly cost as a stack of four boxes
    CB=[]; CV=[('c0','2,400','amb',.86),('c1','1,300','silw',.52),('c2','600','emr',.34),('c3','500','silw',.31)]; z=0
    for l,v,m,h in CV: g_=grp(None); bx((1.62,.80,h-.02),(0,0,h/2),m,g_,.035); f=grp(g_,True); f.location=(0,-.405,h/2); lbl(l,min(.27,h*.66),.66,0,.008,f,.9); number(f,'npt',-.68,0,min(.29,h*.68),'LEFT',.008,.010,v); CB.append((g_,z,h)); z+=h
    tt=grp(None,True); poly(rect(1.72,.74,.14),.10,.02,'pet',0,tt); poly(rect(1.76,.78,.155),.05,.010,'gla',-.03,tt); lbl('tt',.20,0,.20,.055,tt,1.,'c'); nt=number(tt,'na',0,-.10,.36,'CENTER',.055,.016,'4,800')
    C2=grp(None,True); car(C2,'silw',.62); qm=None; dust(110,107)
    def apply(t):
        A=1-io((t-8.75)/.6)+ (back((t-22.0)/.7,1.0) if t>21.9 else 0); x0=0; roll=0
        ex_=back((t-5.75)/.8,1.0)*(1-io((t-7.95)/.7)); sc=max(.001,A); 
        C0.location=(-.1+(.0),0,.02+.10*ex_+.012*abs(math.sin(t*9))*(t<2.6)); C0.scale=(sc,)*3; C0.rotation_euler=(PI/2,0,rad(-6)*math.sin(t*.8)); hide(C0,A<.02)
        body.location=(0,1.30*ex_,0); win.location=(0,1.72*ex_,0); SE.location=(0,.56*ex_,0); EN.location=(-.42*ex_,.40*ex_-.22*(1-ex_),0); [hide(q_,abs(ex_)<.02 or A<.02) for q_ in(EN,SE,CH)]; CH.location=(0,-.0,0); lt.location=(-.0,1.30*ex_,0)
        for k,w in enumerate(wh): w.location=((-.60,.60)[k]+(-.36,.36)[k]*ex_,.19,.0); w.scale=(1,1,1+.75*ex_); w.rotation_euler=(0,0,t*3.2 if t<2.9 else 2.9*3.2+.3*(t-2.9) if t<20 else (t-28)*3.2)
        C0.location.x+=(-.12*math.sin(t*1.1))*(t<2.9)*0
        u=back((t-3.0)/.5,1.4)*(1-sm((t-5.55)/.25)); tp.location=(0,-.55,1.72); tp.scale=(max(.001,u),)*3; tp.rotation_euler=(PI/2,0,.03*math.sin(t*1.4)); hide(tp,u<.01); np_.data.body=cnt(t,3.3,.9,12000)
        # the five years line up in front, then fall one by one
        for k,(g_,a,b,n2) in enumerate(YR):
            u=back((t-6.45-.30*k)/.45,1.5); m=io((t-8.95)/.6); out=io((t-14.2-.05*k)/.45); x=(1.04-.52*k); g_.location=(x,lerp(-1.25,-.55,m),lerp(.50,1.05,m)-3.2*out*0); g_.scale=(max(.001,u*lerp(.86,1.08,m)*(1-out)),)*3; g_.rotation_euler=(PI/2,0,0); hide(g_,u<.01 or out>.99)
            if u>.01 and out<.99: dn=t>9.95+.42*k; a.hide_render=dn; b.hide_render=not dn; n2.data.body='2,400' if t>9.25 else ''; n2.hide_render=t<9.25; g_.location.z-=.34*sm((t-9.85-.42*k)/.3); g_.rotation_euler=(PI/2-.22*sm((t-9.85-.42*k)/.3),0,0)
        # stack of yearly cost
        mv=io((t-19.0)/.6)
        for k,(g_,z,h) in enumerate(CB): a=14.45+1.0*k; u=ei((t-a)/.36); w=1-io((t-21.75-.04*k)/.45); g_.location=(0,-.2,lerp(4.2,z*1.02,u)); g_.scale=(max(.001,w*(1+.05*math.sin(PI*cl((t-a-.34)/.2)))),max(.001,w),max(.001,w*(1-.12*math.sin(PI*cl((t-a-.34)/.2))))); hide(g_,t<a or w<.01)
        u=back((t-19.3)/.55,1.4)*(1-sm((t-21.8)/.3)); tt.location=(0,-.60,2.66); tt.scale=(max(.001,u*1.08),)*3; tt.rotation_euler=(PI/2,0,.03*math.sin(t*1.4)); hide(tt,u<.01); nt.data.body=cnt(t,19.7,.9,4800)
        u=back((t-22.8)/.6,1.3)*(1-io((t-25.4)/.5)); C2.location=(.55,-1.25,.02); C2.scale=(max(.001,u),)*3; C2.rotation_euler=(PI/2,0,rad(-14)); hide(C2,u<.01)
        if t>21.9: C0.location.x=lerp(-.1,-.1,1); C0.location.y=.35*(1-io((t-25.5)/.8))
    return apply
main(globals())
