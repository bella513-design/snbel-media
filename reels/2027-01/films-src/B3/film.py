from kit import *
NAME='قرارك احساس ولا رقم'; NF=810; BG=3; NOTE=True
LAB={'q':('؟','#FFC257',400,'c'),'fe':('إحساس','#0B3B50',700,'c'),'nu':('رقم','#EAF4F2',500,'c'),'b0':('المنتج','#FFFFFF',800,'c'),'r0':('بيع','#0B3B50',500),'r1':('تكلفة','#0B3B50',600),'r2':('خسارة','#0B3B50',700),'pr':('السعر','#bfe9da',600,'c'),'th':('التكلفة','#0B3B50',700,'c')}
CAP=[('قرارك الجاي','إحساس ولا رقم؟','a',0,3.0),('الإحساس بيقول','المنتج ماشي!','g',3.2,6.2),('الرقم بيقول','كل بيعة بتخسّرك','a',6.5,9.8),('الإحساس','بيعطيك السؤال','g',10.2,13.4),('والرقم','بيعطيك الجواب','g',13.6,16.2),('اسأل: شو الرقم','اللي بيغيّر رأيي؟','a',16.5,21.4),('وبعدين','قرّر','g',21.7,25.3),('قرارك الجاي','إحساس ولا رقم؟','a',25.5,27)]
VO=[[334,.22,0,1.21,.14],[334,1.42,1.21,3.23,.14],[334,3.2,3.23,4.68,.14],[334,4.43,4.68,5.97,.14],[334,6.5,5.97,7.29,.14],[334,7.53,7.29,9.3,.14],[334,10.2,9.3,10.75,.14],[334,11.39,10.75,12.82,.14],[334,13.6,12.82,13.8,.14],[334,14.38,13.8,15.14,.14],[334,16.5,15.14,16.93,.14],[334,18,16.93,17.73,.14],[334,18.5,17.73,19.89,.14],[334,21.7,19.89,20.88,.14],[334,22.55,20.88,21.68,.14]]
MUS=dict(style='future',bpm=100,root=51,mode='min',prog=[0,5,2,6],seed=107,sec=[(0,3.1,'intro'),(3.1,10,'full'),(10,16.3,'soft'),(16.3,21.5,'full'),(21.5,25.4,'drop'),(25.4,27,'end')])
FX=[(3.1,'whoosh',.8,.6),(3.7,'thud',.7),(4.3,'pop'),(4.7,'coins',.7,.8),(6.6,'whoosh',.9,.7),(7.6,'click'),(8.0,'click'),(8.5,'stamp',.8),(10.0,'whoosh',.8,.7),(11.9,'pop'),(13.8,'slide'),(14.3,'ding'),(16.4,'whoosh',.8,.6),(17.4,'count',.9,1.2),(19.0,'rise',.7,1.0),(19.9,'ding',.8),(21.7,'whoosh',.8,.6),(22.7,'click',1.3),(22.75,'boom',.9),(23.2,'shine'),(25.3,'whoosh',.8,.7)]
KEYS=[(0,0,0,1.72,-17,6,11.2),(2.7,0,0,1.72,-9,6,10.6),(4.2,0,-.2,1.35,12,14,12.2),(6.1,0,-.2,1.35,17,14,11.8),(7.6,0,-.2,1.38,-6,10,11.0),(9.6,0,-.2,1.38,-12,10,10.6),(11.2,0,0,1.62,8,9,12.4),(13.2,0,0,1.62,4,9,12.0),(14.4,0,0,1.62,-4,8,11.8),(16.0,0,0,1.62,-9,8,11.5),(17.6,0,0,1.62,9,7,11.4),(21.2,0,0,1.62,-5,7,10.8),(23.0,0,0,1.05,-10,21,10.8),(25.0,0,0,1.05,-16,20,10.4),(27,0,0,1.72,-17,6,11.2)]
def build():
    lights(1.8); cy(2.4,.12,(0,0,-.07),'pet',None,.03,96); cy(2.415,.04,(0,0,-.075),'glg',None,.008,96)
    # the compass
    CP=grp(None,True); cb=grp(CP); lathe([(0,-.16),(.98,-.16),(1.06,-.10),(1.08,.04),(1.02,.10),(.96,.10),(.94,.02),(0,.02)],'ambf',cb,96,2); cy(.945,.02,(0,0,.01),'silw',cb,.004,96); cy(.16,.14,(0,1.17,-.03),'ambf',cb,.03,32); tube([(.17*math.cos(2*PI*k/28),1.36+.17*math.sin(2*PI*k/28),-.03) for k in range(28)],.035,'gold',cb,True)
    [bx((.03 if k%4 else .055,.09 if k%4 else .15,.012),(.82*math.sin(PI*k/8),.82*math.cos(PI*k/8),.026),'npt' if k%4 else 'emd',cb,.002,(0,0,-PI*k/8)) for k in range(16)]; cy(.60,.008,(0,0,.024),'sil',cb,.001,72); cy(.585,.010,(0,0,.024),'silw',cb,.001,72)
    nd=grp(cb); poly([(0,.70),(.115,0),(-.115,0)],.045,.008,'amb',.075,nd); poly([(0,-.70),(-.115,0),(.115,0)],.045,.008,'pet3',.075,nd); cy(.075,.08,(0,0,.085),'sil',nd,.012,32)
    si=[]
    for l,x,m in(('fe',.72,'amb'),('nu',-.72,'emd')): g=grp(None,True); poly(rect(1.04,.40,.12),.08,.018,m,0,g); lbl(l,.29,0,0,.045,g,1.,'c'); si.append((g,x))
    # the product : nice front, honest back
    PB=grp(None); bx((1.50,1.16,1.62),(0,0,.81),'emd',PB,.05); bx((1.52,.22,1.64),(0,0,.81),'silw',PB,.02); f=grp(PB,True); f.location=(0,-.585,.86); poly(rnd_poly([((.50 if k%2==0 else .22)*math.sin(PI*k/5),(.50 if k%2==0 else .22)*math.cos(PI*k/5)) for k in range(10)],.03),.08,.02,'amb',.05,f); 
    b=grp(PB); b.rotation_euler=(PI/2,0,PI); b.location=(0,.60,.86); poly(rect(1.36,1.42,.09),.04,.01,'silw',0,b); BR=[]
    for k,(l,v,m) in enumerate((('r0','900','npt'),('r1','1,000','npt'),('r2','-100','npt'))): g=grp(b); g.location=(0,.42-.42*k,.025); (poly(rect(1.24,.38,.08),.04,.01,'amb',0,g) if k==2 else bx((1.20,.012,.008),(0,-.20,0),'sil',g,.002)); lbl(l,.21,.56,0,.026,g,.9); number(g,m,-.56,0,.24,'LEFT',.026,.010,v); BR.append(g)
    CN=[]; random.seed(5)
    for k in range(9): o=cy(.16,.05,(0,0,0),'ambf',None,.01,40,'y'); CN.append((o,random.uniform(-1.25,1.25),random.uniform(-.2,.5),random.uniform(0,6)))
    up_=grp(None,True); poly(rnd_poly([(0,.36),(.32,.012),(.13,.04),(.13,-.34),(-.13,-.341),(-.13,.043),(-.32,.015)],.03),.10,.02,'ng',0,up_)
    # question -> answer
    QA=grp(None,True); o=lbl('q',1.15,0,0,.05,QA,1.,'c'); o2=grp(QA); o2.rotation_euler=(0,PI,0); poly(rect(1.50,.80,.14),.09,.02,'emd',0,o2); number(o2,'nw',-.18,0,.40,'CENTER',.05,.016,'-100'); ck=grp(o2); ck.location=(.52,0,.04); check(ck,.17)
    # the gauge
    GA=grp(None,True); SG=[]
    def seg(a0,a1,r0,r1,m,n=10): p=[(r1*math.cos(rad(a0+(a1-a0)*k/n)),r1*math.sin(rad(a0+(a1-a0)*k/n))) for k in range(n+1)]+[(r0*math.cos(rad(a1-(a1-a0)*k/n)),r0*math.sin(rad(a1-(a1-a0)*k/n))) for k in range(n+1)]; return poly(p,.13,.02,m,0,GA)
    for k in range(9): a1=205-25.6*k; SG.append((seg(a1-23.4,a1,.86,1.14,'pet3'),seg(a1-23.4,a1,.86,1.14,'amb' if k<5 else 'emr')))
    cy(.74,.10,(0,0,-.03),'pet',GA,.02,72); n2=grp(GA); poly([(.0,.98),(.055,0),(-.055,0)],.05,.01,'nw',.09,n2); cy(.10,.10,(0,0,.09),'sil',n2,.015,32); pl=grp(GA); pl.location=(0,-.50,.05); poly(rect(1.16,.60,.11),.09,.018,'pet',0,pl); lbl('pr',.17,0,.17,.05,pl,.9,'c'); gn=number(pl,'ng',0,-.08,.30,'CENTER',.05,.014,'900')
    fl=grp(GA); fa=rad(205-25.6*5+.8); fl.location=(1.36*math.cos(fa),1.36*math.sin(fa),.04); poly(rect(.80,.40,.09),.05,.012,'silw',0,fl); lbl('th',.14,0,.09,.03,fl,.9,'c'); number(fl,'npt',0,-.075,.18,'CENTER',.03,.008,'1,000'); 
    # the button
    BT=grp(None); lathe([(0,0),(1.05,0),(1.10,.06),(1.05,.34),(.96,.42),(.80,.42),(.78,.36),(0,.36)],'silw',BT,96,2); cap_=lathe([(0,.70),(.40,.68),(.68,.58),(.74,.46),(.74,.20),(0,.20)],'emr',BT,96,2); hd=pawn(None,'silw',.95); wv=[tube([(math.cos(2*PI*k/90),math.sin(2*PI*k/90),0) for k in range(90)],.013,'glg',None,True) for _ in range(2)]
    dust(110,67)
    def apply(t):
        A=1-io((t-2.95)/.6); C1=io((t-9.95)/.7)*(1-io((t-16.2)/.5)); Z=io((t-25.35)/.8); big=max(A,C1,Z); vis=A if t<9 else C1 if t<20 else Z
        # compass : centre when it matters, corner while the box talks
        side=(1-A)*(1-io((t-9.95)/.7)) if t<12 else 0; s_=(1.0*A+.44*side if t<9.9 else lerp(.44,.86,C1) if t<16 else .86*C1 if t<20 else Z); x=-1.02*side; z=lerp(1.72,.72,side) if t<9.9 else lerp(.72,1.02,C1) if t<16 else 1.02 if t<20 else 1.72; y=-.95*side
        CP.location=(x,y,z+.02*math.sin(t*1.4)); CP.scale=(max(.001,s_),)*3; CP.rotation_euler=(PI/2,0,.03*math.sin(t*1.1)); hide(CP,s_<.01)
        an=(.75*math.sin(t*2.6)+.35*math.sin(t*4.3+1)) if t<3 else lerp(.75*math.sin(7.8)+.35*math.sin(13.9),-1.0,eo((t-3)/.7))+.10*damp(t,3.4,12,2) if t<10 else lerp(-1.0,0,eo((t-10.2)/.8))+.10*damp(t,10.8,11,2) if t<20 else .75*math.sin((t-27)*2.6)+.35*math.sin((t-27)*4.3+1); nd.rotation_euler=(0,0,an)
        for i,(g,x_) in enumerate(si): u=(1-sm((t-2.85)/.3)) if t<5 else back((t-25.7-.12*i)/.5,1.5); g.location=(x_,-.42,.36); g.scale=(max(.001,u*(1+.04*math.sin(t*3+i*3))),)*3; hide(g,u<.01)
        # box
        u=back((t-3.35)/.6,1.1)*(1-io((t-9.75)/.5)); tr=io((t-6.55)/.95); PB.scale=(max(.001,u),)*3; PB.location=(.26,.15,0); PB.rotation_euler=(0,0,PI*tr+rad(4)*math.sin(t*1.5)); hide(PB,u<.01 or t>10.4)
        for k,g in enumerate(BR): g.scale=(max(.001,back((t-7.55-.42*k)/.35,1.7)),)*3
        for k,(o,x_,y_,ph) in enumerate(CN): u=sm((t-4.4-.07*k)/.3)*(1-sm((t-6.45)/.3)); q=((t-4.4)*.55+ph)%1.0; o.location=(x_,y_-.6,.4+2.4*q); o.rotation_euler=(PI/2,0,t*2+k); w=u*math.sin(PI*q); o.scale=(max(.001,w),)*3; o.hide_render=w<.02
        u=back((t-4.3)/.45,1.8)*(1-sm((t-6.4)/.3)); up_.location=(.26,-.1,2.22+.06*math.sin(t*4)); up_.scale=(max(.001,u*1.15),)*3; hide(up_,u<.01)
        u=back((t-11.8)/.6,1.3)*(1-io((t-16.2)/.45)); fp=io((t-13.7)/.8); QA.location=(0,-.25,2.45+.04*math.sin(t*1.8)); QA.scale=(max(.001,u*1.05),)*3; QA.rotation_euler=(PI/2,PI*fp*0,0); QA.rotation_euler=(PI/2,0,PI*fp+.04*math.sin(t*1.5)); hide(QA,u<.01); 
        if u>.01: o.hide_render=False; hide(o2,fp<.5); QA.children[0].hide_render=False
        # gauge
        u=back((t-16.5)/.65,1.0)*(1-io((t-21.55)/.5)); GA.location=(0,0,1.66); GA.scale=(max(.001,u*1.02),)*3; hide(GA,u<.01)
        if u>.01:
            v=.36+.09*math.sin(t*1.5)*(t<18.9); v=lerp(v,.80,io((t-19.0)/1.1))+.02*damp(t,20.0,14,3); v=lerp(0,v,eo((t-17.0)/.9)); n2.rotation_euler=(0,0,rad(205-230*v-90)); gn.data.body=f'{int(round((900+(1100-900)*io((t-19.0)/1.1))/10)*10):,}'
            for k,(a,b_) in enumerate(SG): on=v*9>k+.35; a.hide_render=on; b_.hide_render=not on
            fl.scale=(max(.001,back((t-17.9)/.45,1.7)*(1+.12*math.sin(PI*cl((t-19.7)/.4)))),)*3
        # decide
        u=back((t-21.75)/.6,1.0)*(1-io((t-25.2)/.5)); BT.scale=(max(.001,u),)*3; hide(BT,u<.01); pr=ei((t-22.45)/.28)*(1-.55*eo((t-22.9)/.5)); cap_.location.z=-.20*pr; hz=lerp(4.3,.72,ei((t-22.05)/.68)); hd.location=(0,0,hz-.20*pr); w=(1-io((t-25.1)/.45)); hd.scale=(max(.001,.95*w),)*3; hide(hd,t<22.0 or w<.01 or t>25.6)
        for k,a in enumerate(wv): q=cl((t-22.75-.22*k)/1.1); r_=1.05+1.25*eo(q); a.location=(0,0,.012); a.scale=(r_,r_,1); a.hide_render=not(0<q<1)
    return apply
main(globals())
