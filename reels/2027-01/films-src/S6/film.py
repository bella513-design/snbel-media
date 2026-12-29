from kit import *
NAME='كل موظف إله ملف'; NF=825; BG=0; NOTE=True
LAB={'nb':('دوام','#0B3B50',500,'c'),'c0':('بدي إجازة بكره','#0B3B50',1000,'c'),'c1':('تمام','#0B3B50',400,'c'),'c2':('مين وافق؟','#0B3B50',800,'c'),'xl':('رواتب','#FFFFFF',600,'c'),
'f0':('الدوام','#EAF4F2',700,'c'),'f1':('الإجازات','#EAF4F2',800,'c'),'f2':('السلف','#EAF4F2',700,'c'),'d0':('الأحد','#EAF4F2',600),'d1':('الإثنين','#EAF4F2',600),'d2':('الثلاثا','#EAF4F2',600),'lf':('باقي 9 أيام','#46E6AE',900,'c'),'lo':('سلفة','#EAF4F2',500),'jd':('دينار','#bfe9da',420,'c'),
'pt':('قسيمة الراتب','#0B3B50',1000,'c'),'p0':('الراتب','#0B3B50',600),'p1':('الضمان','#0B3B50',600),'p2':('السلفة','#0B3B50',600),'p3':('الصافي','#FFFFFF',600)}
CAP=[('كم موظف عندك؟','وكم ورقة؟','a',0,2.95),('الدوام','على دفتر','a',3.2,4.8),('الإجازة','على واتساب','a',5.0,7.1),('والراتب','على إكسل','a',7.3,9.2),('بسُنْبُل، كل موظف إله','ملف واحد','g',9.5,12.4),('ملف الموظف','دوامه','g',12.6,14.1),('ملف الموظف','إجازاته','g',14.3,15.9),('ملف الموظف','وسُلفه','g',16.1,17.7),('آخر الشهر','الراتب جاهز','g',17.9,21.1),('لا ورقة ضايعة','ولا إجازة منسية','g',21.3,25.7),('كم موظف عندك؟','وكم ورقة؟','a',25.9,27.5)]
VO=[[332,.35,0,1.35,.1],[332,1.8,1.45,2.6,.1],[332,3.2,2.8,4.25,.1],[332,5.0,4.42,6.42,.1],[332,7.3,6.42,8.05,.1],[332,9.5,8.22,10.95,.1],[332,12.6,11.1,12.02,.1],[332,14.3,12.03,13.08,.08],[332,16.1,13.06,13.95,.08],[332,17.9,14.0,16.6,.1],[332,21.3,16.85,19.84,.1]]
MUS=dict(style='future',bpm=106,root=52,mode='maj',prog=[0,3,4,5],seed=97,sec=[(0,3.1,'intro'),(3.1,9.3,'soft'),(9.3,9.9,'break'),(9.9,17.7,'full'),(17.7,21.3,'soft'),(21.3,25.8,'drop'),(25.8,27.5,'end')])
FX=[(1.9,'whoosh',.7,.8),(3.25,'slide'),(3.6,'tick'),(5.05,'slide'),(5.5,'pop'),(6.0,'pop'),(6.5,'pop'),(7.35,'slide'),(7.8,'click'),(8.1,'click'),(8.4,'click'),(9.45,'whoosh',1.1,.8),(10.0,'motor',.8,.8),(10.8,'thud'),(12.8,'pop'),(13.1,'pop',.7),(13.4,'pop',.7),(14.1,'slide'),(14.8,'ding',.7),(15.9,'slide'),(16.4,'coins',.9,.6),(17.8,'whoosh',.8,.6),(18.6,'click'),(18.95,'click'),(19.3,'click'),(19.75,'stamp'),(20.0,'ding'),(23.0,'shine'),(25.6,'whoosh',.8,.8)]
KEYS=[(0,0,-.2,1.15,-16,10,11.0),(2.6,0,-.2,1.15,-9,10,10.6),(3.9,.42,-.4,1.22,-10,9,10.2),(4.8,.42,-.4,1.22,-7,9,10.0),(6.0,-.42,-.4,1.22,10,9,10.2),(7.0,-.42,-.4,1.22,7,9,10.0),(8.2,0,-.2,1.75,2,9,12.6),(9.2,0,-.2,1.75,-3,9,12.4),(11.0,0,0,1.75,-15,10,13.4),(12.3,0,0,1.75,-10,10,12.8),(13.4,0,-.4,1.34,-7,8,11.4),(15.6,0,-.4,1.34,5,8,11.1),(17.2,0,-.4,1.34,-4,8,11.3),(19.0,0,-1.6,1.45,6,8,11.8),(21.0,0,-1.6,1.45,1,8,11.4),(22.6,0,-.4,1.75,-10,10,13.2),(25.3,0,-.4,1.75,-4,10,12.7),(27.5,0,-.2,1.15,-16,10,11.0)]
def build():
    lights(1.7); cy(2.4,.12,(0,0,-.07),'pet',None,.03,96); cy(2.415,.04,(0,0,-.075),'glg',None,.008,96)
    he=pawn(None,'emr',1.0); random.seed(12)
    PPp=[]
    for k in range(9): g=grp(None,True); poly(rect(.40,.54,.03),.018,.003,'paper',0,g); [bx((w,.028,.008),(0,.14-.10*j,.012),'emd' if j==0 else 'sil',g,.002) for j,w in enumerate((.20,.30,.30,.24))]; PPp.append((g,random.uniform(0,6.28),random.uniform(1.0,1.6),random.uniform(.35,2.3),random.uniform(-.5,.5)))
    # notebook
    NB=grp(None,True); poly(rect(1.02,1.36,.07),.10,.02,'ambf',0,NB); poly(rect(.96,1.30,.05),.05,.008,'paper',.045,NB); [cy(.035,.16,(-.42+.105*k,.66,.02),'sil',NB,.006,20,'y') for k in range(9)]; q=grp(NB); lbl('nb',.24,0,.44,.075,NB,.9,'c')
    [bx((.80,.012,.006),(0,.24-.17*k,.073),'sil',NB,.001) for k in range(5)]; [number(NB,'npt',-.38,.32-.17*k,.115,'LEFT',.075,.004,v) for k,v in enumerate(('8:05','8:40','7:58','?'))]; [tube([(.10+.05*j,.31-.17*k+.03*math.sin(j*2.1+k),.078) for j in range(6)],.008,'pet3',NB) for k in range(3)]
    # phone with a chat
    PH=grp(None,True); poly(rect(.98,1.86,.17),.12,.03,'dark',0,PH); poly(rect(.88,1.76,.13),.02,.004,'silp',.06,PH); BB=[]
    for k,(l,w,x,y,m) in enumerate((('c0',.74,-.04,.48,'emr'),('c1',.36,.22,.12,'silw'),('c2',.60,-.10,-.24,'amb'))): b=grp(PH); b.location=(x,y,.09); poly(rect(w,.26,.10),.05,.012,m,0,b); lbl(l,.155,0,0,.028,b,.9,'c'); BB.append(b)
    # sheet
    XL=grp(None,True); poly(rect(1.70,1.16,.06),.07,.015,'silw',0,XL); poly(rect(1.70,.24,.06),.075,.015,'emd',.004,XL).location.y=.46; lbl('xl',.18,0,.46,.046,XL,1.,'c'); [bx((1.62,.010,.006),(0,.30-.19*k,.037),'sil',XL,.001) for k in range(5)]; [bx((.010,.86,.006),(-.50+.42*k,-.10,.037),'sil',XL,.001) for k in range(3)]; EC=[]
    for a in range(4):
        for b in range(3): n=number(XL,'nk' if (a+b)%3 else 'ambf',-.70+.42*b,.205-.19*a,.10,'CENTER',.04,.004,('600','45','55','500','480','36','?','444','700','52','100','548')[a*3+b]); EC.append(n)
    # the turning file: three faces
    PR=grp(None); H_=1.80; R_=1.24; pts=[(R_*math.cos(rad(a)),R_*math.sin(rad(a))) for a in(-30,90,210)]; b=poly(rnd_poly(pts,.16),H_,.05,'pet',H_/2,PR); b2=poly(rnd_poly([(1.04*x,1.04*y) for x,y in pts],.17),.07,.015,'glg',.08,PR); b3=poly(rnd_poly([(1.03*x,1.03*y) for x,y in pts],.17),.08,.02,'silw',H_+.01,PR); FC=[]
    for i in range(3): a=rad(-90+120*i); f=grp(PR); f.location=(.635*math.cos(a),.635*math.sin(a),H_/2+.04); f.rotation_euler=(PI/2,0,rad(120*i)); q=grp(f); q.location=(0,.62,.0); poly(rect(1.30,.30,.09),.06,.014,'emd' if i!=2 else 'pet3',0,q); lbl(f'f{i}',.225,0,0,.034,q,1.,'c'); FC.append(f)
    P0=[]; f=FC[0]
    for k,v in enumerate(('8:00','8:03','7:58')): g=grp(f); g.location=(0,.24-.33*k,.02); bx((1.44,.27,.03),(0,0,0),'pet3',g,.01); lbl(f'd{k}',.17,.66,0,.02,g,1.); number(g,'ng',-.42,0,.17,'LEFT',.02,.006,v); q=grp(g); q.location=(-.58,0,.02); check(q,.10); P0.append(g)
    P1=[]; f=FC[1]; g=grp(f); g.location=(0,.02,.02)
    for k in range(21): x,y=k%7,k//7; o=bx((.17,.17,.045),(.60-.20*x,.24-.21*y,.0),'emr' if k in(8,9,10) else 'amb' if k==17 else 'silw',g,.012); P1.append(o)
    g2=grp(f); g2.location=(0,-.60,.02); lbl('lf',.27,0,0,.01,g2,1.,'c')
    f=FC[2]; g3=grp(f); g3.location=(-.34,.30,.24); g3.scale=(.78,)*3; C_=coins(g3,5,'ambf'); g4=grp(f); g4.location=(.0,-.55,.02); bx((1.44,.30,.03),(0,0,0),'pet3',g4,.01); lbl('lo',.18,.66,0,.02,g4,1.); number(g4,'na',.02,0,.22,'RIGHT',.02,.008,'55'); lbl('jd',.14,-.46,0,.02,g4,.9,'c'); g5=grp(f); g5.location=(.36,.04,.12); bundle(g5).scale=(.9,)*3
    # payslip
    PS=grp(None,True); poly(rect(1.86,2.16,.12),.10,.02,'silw',0,PS); poly(rect(1.90,2.20,.135),.05,.010,'glg',-.04,PS); lbl('pt',.27,0,.84,.055,PS,.9,'c'); RW=[]
    for k,(v,m) in enumerate((('600','npt'),('-45','ambf'),('-55','ambf'),('500','nw'))): g=grp(PS); g.location=(0,(.44,.08,-.28,-.74)[k],.05); (poly(rect(1.70,.40,.09),.06,.014,'emd',0,g) if k==3 else bx((1.64,.012,.01),(0,-.18,0),'sil',g,.002)); lbl(f'p{k}',.225,.78,0,.035,g,.9); number(g,m,-.76,0,.25 if k==3 else .22,'LEFT',.035,.012,v); RW.append(g)
    ck=grp(None,True); check(ck,.30); dust(110,57)
    def apply(t):
        A=1-io((t-9.45)/.55); z=io((t-25.75)/.8)
        for k,(g,a,r_,zz,tl) in enumerate(PPp): u=(sm((t-1.75-.07*k)/.45)*(1-io((t-9.4-.03*k)/.5)))*1.0 if t<25 else 0; q=a+t*.55; c_=1-io((t-9.4-.03*k)/.5); g.location=(r_*math.cos(q)*lerp(.2,1,c_),r_*math.sin(q)*.75+.35,lerp(.9,zz,c_)+.10*math.sin(t*1.3+k)); g.rotation_euler=(PI/2+.35*math.sin(t*1.1+k),tl*.4,.5*math.sin(t*.8+2*k)); g.scale=(max(.001,u),)*3; hide(g,u<.01)
        def pop(g,t0,pos,rz,s_=1.): u=back((t-t0)/.55,1.2)*A; g.location=(pos[0]*lerp(.1,1,cl(u)),pos[1],lerp(.9,pos[2],cl(u))+.03*math.sin(t*1.6+t0)); g.rotation_euler=(PI/2,0,rz+.03*math.sin(t*1.3+t0)); g.scale=(max(.001,u*s_),)*3; hide(g,u<.01)
        k1=io((t-7.25)/.6); pop(NB,3.2,(lerp(.80,.86,k1),-.62,lerp(1.18,.92,k1)),rad(-7),lerp(1.,.86,k1)); pop(PH,5.0,(lerp(-.80,-.86,k1),-.62,lerp(1.25,1.0,k1)),rad(7),lerp(1.,.86,k1)); pop(XL,7.3,(0,.15,2.62),rad(-2),1.12)
        for k,b_ in enumerate(BB): b_.scale=(max(.001,back((t-5.4-.5*k)/.35,1.8)),)*3
        for k,n in enumerate(EC): n.scale=(max(.001,cl((t-7.6-.06*k)/.12)),)*3
        u=back((t-9.95)/.85,.8)*(1-z); PR.location=(0,0,-2.0*(1-u)); hide(PR,u<.01); ro=sum(io((t-a)/.75) for a in(13.95,15.75,17.65)); PR.rotation_euler=(0,0,-rad(120)*ro+rad(-40)*(1-eo((t-9.95)/1.4))*(t<12))
        top=max(0,1.86-2.0*(1-u)); he.location=(0,0,top); he.scale=(lerp(1,.70,cl(u)),)*3; he.rotation_euler=(0,0,0)
        for k,g in enumerate(P0): g.scale=(max(.001,back((t-12.75-.28*k)/.4,1.5)),)*3
        for k,o in enumerate(P1): o.scale=(max(.001,back((t-14.45-.025*k)/.3,1.5)),)*3; o.location.z=.05*math.sin(PI*cl((t-15.1-.05*(k%7))/.35))*(k in(8,9,10))
        g2.scale=(max(.001,back((t-15.1)/.4,1.5)),)*3
        for k,(o,l) in enumerate(C_): q=eo((t-16.35-.09*k)/.28); o.location=(l.x,l.y+.5*(1-q),l.z); o.scale=(max(.001,min(1,q*3)),)*3
        g4.scale=(max(.001,back((t-16.55)/.4,1.5)),)*3; g5.scale=(max(.001,back((t-16.25)/.4,1.5)),)*3
        u=back((t-17.95)/.7,1.0); v=io((t-21.35)/.7); PS.location=(0,lerp(-1.7,-.80,v),lerp(lerp(.2,1.52,u),1.0,v)); PS.scale=(max(.001,cl(u*1.2)*lerp(1,.05,v)),)*3; PS.rotation_euler=(PI/2+.4*(1-cl(u)),0,rad(-2)+.02*math.sin(t*1.5)); hide(PS,t<17.95 or v>.98)
        if 17.8<t<22.2:
            for k,g in enumerate(RW): g.scale=(max(.001,back((t-18.5-.36*k)/.35,1.6)),)*3
        u=back((t-22.9)/.5,1.8)*(1-sm((t-25.4)/.25)); ck.location=(.62,-.62,2.62); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
