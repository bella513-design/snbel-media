from kit import *
NAME='شو في جوا عرض السعر'; NF=840; BG=4; NOTE=True
LAB={'cv':('عرض سعر','#EAF4F2',900,'c'),'jd':('دينار','#bfe9da',420,'c'),'va':('صالح لـ','#0B3B50',700,'c'),'dy':('يوم','#0B3B50',400,'c'),'i0':('تركيب','#0B3B50',700),'i1':('توصيل','#0B3B50',700),'i2':('صيانة','#0B3B50',700),'p0':('مقدّم','#0B3B50',600,'c'),'p1':('عند التسليم','#FFFFFF',1000,'c'),'sg':('توقيع الزبون','#0B3B50',1100,'c'),'q':('؟','#FFC257',400,'c')}
CAP=[('شو في جوّا','عرض السعر؟','g',0,2.7),('مش بس','رقم!','a',2.95,5.1),('المدّة: صالح','لـ14 يوم','g',5.35,8.0),('شو داخل بالسعر','وشو لأ','g',8.3,11.6),('الدفعات','40% مقدّم','g',11.9,15.4),('وتوقيع','الزبون','g',15.7,17.7),('عرض بلا شروط؟','خلاف مؤجّل!','a',17.95,21.1),('اكتبهم اليوم','بترتاح بعدين','g',21.35,25.5),('شو في جوّا','عرض السعر؟','g',25.8,28)]
VO=[]
MUS=dict(style='afro',bpm=104,root=54,mode='maj',prog=[0,4,5,3],seed=167,sec=[(0,2.8,'intro'),(2.8,5.2,'soft'),(5.2,17.8,'full'),(17.8,21.2,'break'),(21.2,25.6,'drop'),(25.6,28,'end')])
FX=[(2.7,'whoosh',1,.8),(3.35,'thud',.7),(3.7,'pop'),(3.9,'count',1,.7),(5.5,'slide'),(5.9,'pop'),(6.4,'count',.8,.5),(8.4,'slide'),(9.0,'click'),(9.6,'click'),(10.3,'bell',.6),(12.0,'slide'),(12.5,'pop'),(13.8,'pop'),(15.8,'slide'),(16.3,'click',.8),(18.0,'motor',.7,.5),(18.5,'thud',.6),(19.0,'boom',.8),(21.4,'rise',.6,.6),(21.7,'pop'),(21.9,'pop'),(22.1,'pop'),(22.3,'pop'),(23.4,'ding'),(25.4,'whoosh',.9,.8),(26.3,'thud',.7)]
KEYS=[(0,0,0,1.10,-20,10,10.0),(2.5,0,0,1.10,-11,10,9.4),(4.2,0,.1,.72,6,24,10.6),(5.0,0,.1,.72,9,24,10.4),(6.5,.48,-.1,.70,-11,22,9.4),(7.8,.48,-.1,.70,-15,22,9.2),(9.6,-.50,-.1,.70,12,22,9.4),(11.4,-.50,-.1,.70,16,22,9.2),(13.0,.30,-.5,.60,-8,24,9.6),(15.2,.30,-.5,.60,-13,24,9.3),(16.6,-.45,-.6,.55,8,24,9.2),(17.6,-.45,-.6,.55,10,24,9.1),(19.4,0,0,.80,-6,20,11.0),(21.0,0,0,.80,-10,20,10.7),(23.2,0,0,.72,6,25,11.6),(25.3,0,0,.72,12,25,11.3),(28,0,0,1.10,-20,10,10.0)]
PW_,PH_=1.36,2.24
def build():
    lights(1.8); cy(2.35,.12,(0,0,-.07),'pet',None,.03,96); cy(2.365,.04,(0,0,-.075),'glg',None,.008,96)
    BKx=grp(None); L=grp(BKx); R_=grp(BKx)
    for g,s_ in((L,-1),(R_,1)): o=bx((PW_,PH_,.06),(s_*(PW_/2+.02),0,.0),'emd',g,.025); p=bx((PW_-.10,PH_-.12,.05),(s_*(PW_/2+.0),0,.035),'paper',g,.010)
    sp_=cy(.055,PH_,(0,0,-.01),'emd',BKx,.02,32,'y'); c_=grp(R_); c_.rotation_euler=(0,PI,0); c_.location=(PW_/2+.02,0,-.032); poly(rect(1.04,.40,.10),.05,.012,'pet',.02,c_).location.y=.35; lbl('cv',.27,0,.35,.05,c_,1.,'c'); [bx((w,.045,.02),(0,-.10-.15*k,.012),'silw',c_,.006) for k,w in enumerate((.84,.60,.74))]; poly(rnd_poly([(.18*(1 if k%2==0 else .84)*math.sin(PI*k/12),.18*(1 if k%2==0 else .84)*math.cos(PI*k/12)) for k in range(24)],.008),.04,.01,'amb',.02,c_).location.y=-.74
    # things standing on the pages
    IT=[]
    def stand(x,y): g=grp(BKx); g.location=(x,y,.06); q=grp(g,True); IT.append((g,q)); return q
    q=stand(0,.62); poly(rect(1.56,.72,.13),.09,.02,'pet',.0,q).location.y=.46; poly(rect(1.60,.76,.145),.05,.010,'glg',-.03,q).location.y=.46; [cy(.03,.14,(x,.05,-.01),'sil',q,.006,16,'y') for x in(-.5,.5)]; nv=number(q,'ng',.52,.46,.42,'RIGHT',.045,.016,'1,160'); lbl('jd',.17,-.55,.45,.05,q,.9,'c')
    q=stand(.72,.08); poly(rect(.86,.90,.09),.08,.014,'silw',0,q).location.y=.47; bx((.86,.22,.06),(0,.81,.012),'emr',q,.015); [cy(.025,.10,(x,.92,.02),'sil',q,.005,16,'y') for x in(-.25,.25)]; lbl('va',.13,0,.81,.047,q,1.,'c'); n14=number(q,'nk',.0,.42,.40,'CENTER',.045,.014,'14'); lbl('dy',.14,0,.13,.045,q,.9,'c')
    q=stand(-.72,.08); poly(rect(.98,.90,.09),.08,.014,'silw',0,q).location.y=.47; RW=[]
    for k in range(3): g=grp(q); g.location=(0,.74-.27*k,.045); lbl(f'i{k}',.155,.42,0,.0,g,.9); j=grp(g); j.location=(-.32,0,.0); (check if k<2 else cross)(j,.095); RW.append((g,j))
    q=stand(.66,-.66); cy(.42,.10,(0,.44,0),'pet3',q,.02,72); PI_=[]
    def pie(a0,a1,r_,m,n=26): return poly([(0,0)]+[(r_*math.sin(rad(a0+(a1-a0)*k/n)),r_*math.cos(rad(a0+(a1-a0)*k/n))) for k in range(n+1)],.10,.014,m,0,None)
    for a0,a1,m,v,nm,(tx_,ty) in((1,143,'amb','40%','npt',(.17,.07)),(145,359,'emr','60%','nw',(-.16,-.06))): g=grp(q); g.location=(0,.44,.09); o=pie(a0,a1,.38,m); o.parent=g; number(g,nm,tx_,ty-.02,.135,'CENTER',.055,.006,v); PI_.append(g)
    pl=[]
    for l,m,x,y in(('p0','amb',.40,.93),('p1','emd',-.40,.17)): g=grp(q); g.location=(x,y,.14); poly(rect(.42 if l=='p0' else .70,.19,.06),.04,.008,m,0,g); lbl(l,.125,0,0,.022,g,.95,'c'); pl.append(g)
    q=stand(-.66,-.66); poly(rect(1.06,.58,.09),.08,.014,'silw',0,q).location.y=.32; bx((.84,.012,.01),(0,.20,.045),'sil',q,.002); lbl('sg',.12,0,.50,.045,q,.9,'c'); SGN=[]
    pts=[(-.34+.68*k/26,.27+.075*math.sin(k*1.15)*(1-.02*k)+.02*math.sin(k*.5),.055) for k in range(27)]
    for a,b in zip(pts,pts[1:]): SGN.append(tube([a,b],.011,'nk',q))
    pen=grp(None); cy(.040,.62,(0,0,.42),'ambf',pen,.01,24); lathe([(0,0),(.010,.02),(.040,.10),(.040,.12),(0,.12)],'npt',pen,24,0); cy(.042,.09,(0,0,.70),'silw',pen,.01,24)
    qm=grp(None,True); lbl('q',.95,0,0,.03,qm,1.,'c'); ck=grp(None,True); check(ck,.32)
    CKL=[tube([(x,-.02,z) for x,z in P],.012,'gla',None) for P in([(-.02,.80),(.06,.66),(-.04,.52),(.05,.36),(0,.18)],[(.05,.66),(.22,.60),(.30,.48)],[(-.04,.50),(-.22,.44),(-.34,.52)])]
    dust(110,127)
    def apply(t):
        op=back((t-2.75)/.85,.55)*(1 if t<20 else 1-io((t-25.35)/.9)); op=max(0,op); up=1-cl(io((t-2.75)/.75)) if t<20 else io((t-25.35)/.95)
        th=rad(78)*up+rad(7)*(1-up); BKx.rotation_euler=(th,0,0); xo=(PW_/2)*(1-cl(op)); BKx.location=(xo,lerp(-.05,.10,up),lerp(.20,1.16,up)+.02*math.sin(t*1.5)*up); R_.location=(0,0,.135*(1-cl(op))); R_.rotation_euler=(0,-PI*(1-min(1.03,op)),0); BKx.scale=(1.0,)*3
        T0=(3.6,5.75,8.55,12.1,15.85); T1=(99,18.0,18.12,18.24,18.36); T2=(0,21.5,21.7,21.9,22.1)
        for k,(g,q) in enumerate(IT):
            u=back((t-T0[k])/.55,1.2); 
            if k>0: u*=(1-io((t-T1[k])/.4)); u=u if t<21 else back((t-T2[k])/.5,1.3)
            u*=(1-io((t-24.95)/.4)); g.scale=(max(.001,cl(u*1.5)),)*3; q.rotation_euler=(PI/2*u-th*cl(u),0,0) if u>.02 else (0,0,0); hide(g,u<.02)
        nv.data.body=cnt(t,3.85,.75,1160) if t<5 else '1,160'; n14.data.body=cnt(t,6.35,.5,14) if t<7.5 else '14'
        if t>5.7:
            for k,(g,j) in enumerate(RW): j.scale=(max(.001,back((t-9.0-.65*k)/.35,2.2)),)*3
            a,b=(back((t-12.5)/.45,1.5),back((t-13.75)/.45,1.5)); PI_[0].scale=(max(.001,a),)*3; PI_[1].scale=(max(.001,b),)*3; e=.05*math.sin(PI*cl((t-13.0)/.5)); PI_[0].location.x=.05*sm((t-13.0)/.3); PI_[0].location.y=.44+.03*sm((t-13.0)/.3); pl[0].scale=(max(.001,back((t-12.8)/.4,1.7)),)*3; pl[1].scale=(max(.001,back((t-14.1)/.4,1.7)),)*3
            pr=cl((t-16.35)/.95); [setattr(o,'hide_render',o.hide_render or i/26>=pr) for i,o in enumerate(SGN)]
        w=back((t-16.0)/.4,1.4)*(1-io((t-17.4)/.35)); i=min(26,int(cl((t-16.35)/.95)*26)); p=pts[i]; pen.scale=(max(.001,w),)*3; pen.location=(-.66+p[0],-.80,.16+p[1]); pen.rotation_euler=(rad(38),rad(26),0); hide(pen,w<.02)
        for k,o in enumerate(CKL): o.location=(0,.60,.12); o.hide_render=True
        u=back((t-18.95)/.5,1.6)*(1-sm((t-21.2)/.25)); qm.location=(0,.35,1.72+.04*math.sin(t*2)); qm.scale=(max(.001,u*(1+.05*math.sin(t*5))),)*3; hide(qm,u<.01)
        u=back((t-23.3)/.5,1.8)*(1-sm((t-24.9)/.25)); ck.location=(0,-.15,1.86); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
        if 18.9<t<21.3: IT[0][1].rotation_euler=(IT[0][1].rotation_euler[0],.05*math.sin(t*22)*math.exp(-(t-19)*2.2),0)
    return apply
main(globals())
