from kit import *
NAME='مين بيشوف شو'; NF=840; BG=3; NOTE=False
LAB={'r0':('الرواتب','#0B3B50',700,'c'),'r1':('الفواتير','#0B3B50',700,'c'),'r2':('البنك','#0B3B50',700,'c'),'r3':('التقارير','#0B3B50',700,'c'),'p0':('المبيعات','#ffffff',800,'c'),'p1':('المندوب','#0B3B50',800,'c'),'co':('شركتك','#EAF4F2',800,'c'),'ro':('شوف بس','#0B3B50',800,'c'),
'b0':('محاسب','#0B3B50',700,'c'),'b1':('مبيعات','#0B3B50',700,'c'),'b2':('مندوب','#0B3B50',700,'c'),'h':('دور: مبيعات','#FFFFFF',1000,'c'),'h1':('بيشوف','#7FF0C6',700,'c'),'h2':('بيعدّل','#FFD08A',700,'c'),'w0':('الفواتير','#EAF4F2',800),'w1':('الزباين','#EAF4F2',800),'w2':('الرواتب','#EAF4F2',800),'w3':('البنك','#EAF4F2',800),
'f0':('فرع إربد','#0B3B50',800,'c'),'f1':('فرع عمّان','#0B3B50',800,'c'),'g0':('سارة عدّلت فاتورة','#0B3B50',1500),'g1':('عمر أضاف زبون','#0B3B50',1500),'g2':('ليلى وافقت عإجازة','#0B3B50',1500),'g3':('سامي سجّل دفعة','#0B3B50',1500)}
CAP=[('بشركتك','مين بيشوف كل إشي؟','a',0,3.0),('موظف المبيعات','ما بده يشوف الرواتب','g',3.25,6.45),('والمندوب','ما بده يعدّل الفواتير','g',6.75,9.75),('بسُنْبُل','كل مستخدم إله دور','g',10.05,13.0),('إنت بتحدد','شو بيشوف وشو بيعدّل','g',13.25,16.25),('وكل فرع','لحاله','g',16.55,18.4),('سجل النشاط','مين عمل شو، وإيمتى','g',18.65,22.6),('المفتاح','معك إنت','a',22.95,26.5),('بشركتك','مين بيشوف كل إشي؟','a',26.7,28)]
VO=[[324,.35,0,2.45,.15],[324,3.2,2.55,5.55,.15],[324,6.7,5.70,8.45,.15],[324,10.0,8.64,11.4,.15],[324,13.2,11.6,14.32,.15],[324,16.5,14.42,15.8,.15],[324,18.6,15.88,19.5,.15],[324,23.0,19.62,21.5,.1]]
MUS=dict(style='trailer',bpm=96,root=50,mode='min',prog=[0,5,2,6],seed=31,sec=[(0,3,'intro'),(3,10,'soft'),(10,16.4,'full'),(16.4,18.5,'soft'),(18.5,22.8,'full'),(22.8,26.5,'drop'),(26.5,28,'end')])
FX=[(4.9,'motor',.8,.7),(5.55,'thud',1),(5.8,'pop'),(8.0,'motor',.8,.7),(8.65,'thud',.8),(8.9,'pop'),(10.7,'whoosh',.8,.6),(10.95,'click'),(11.15,'click'),(11.35,'click'),(13.1,'slide')]+[(t,'click') for t in(14.1,14.5,14.95,15.3,15.65)]+[(16.35,'whoosh',1,.7),(17.0,'boom',.6),(18.5,'slide')]+[(18.9+.45*k,'pop',.8) for k in range(4)]+[(22.9,'whoosh',1.1,.8),(23.6,'shine'),(25.0,'ding'),(26.35,'motor',.7,.8)]
FOG=[(10.4,12.9,.6)]
ZC=2.0; W,H=2.72,2.90; CELL=[(.66,.70),(-.66,.70),(.66,-.70),(-.66,-.70)]
KEYS=[(0,0,-.3,ZC+.02,-20,9,14.6),(2.8,0,-.3,ZC+.02,-13,10,13.9),(4.5,.34,-.2,ZC+.42,-9,9,10.6),(6.2,.34,-.2,ZC+.42,-3,9,10.2),(7.9,-.34,-.2,ZC+.42,9,9,10.6),(9.6,-.34,-.2,ZC+.42,3,9,10.2),(11.0,0,-1.2,ZC+.1,-7,7,13.2),(12.8,0,-1.2,ZC+.1,2,7,12.7),
(13.9,0,-2.0,ZC-.02,14,8,12.4),(16.0,0,-2.0,ZC-.02,7,7,11.9),(17.2,0,0,ZC-.05,-9,13,14.4),(18.2,0,0,ZC-.05,-5,12,13.9),(19.4,0,-1.9,ZC-.02,-13,7,12.4),(22.3,0,-1.9,ZC-.02,-4,7,11.8),(23.7,0,-1.6,ZC+.08,6,8,12.8),(25.8,0,-1.6,ZC+.08,-8,8,12.2),(28,0,-.3,ZC+.02,-20,9,14.6)]
def build():
    lights(2.2)
    R0=grp(None,True); bx((W,H,.08),(0,0,-1.0),'pet2',R0,.01)
    for y in(-H/2,0,H/2): bx((W+.10,.10,1.06),(0,y,-.48),'silw',R0,.02)
    for x in(-W/2,0,W/2): bx((.10,H,1.06),(x,0,-.48),'silw',R0,.02)
    q=grp(R0); q.location=(0,H/2+.24,-.35); poly(rect(1.30,.36,.10),.10,.02,'pet',0,q); lbl('co',.26,0,0,.056,q,1.,'c')
    for i,(cx,cy_) in enumerate(CELL): bx((1.0,.025,.07),(cx,cy_+.625,-.30),'glw',R0,.004); g=grp(R0); g.location=(cx,cy_+.52,-.05); poly(rect(.74,.20,.06),.04,.01,'silw',0,g); lbl(f'r{i}',.175,0,0,.024,g,.9,'c')
    g=grp(R0); g.location=(.66,.66,-.48); [setattr(bundle(g,k),'location',(-.12+.02*(k%2),-.52+.125*k,0)) for k in range(4)]; e_=grp(g); e_.location=(.30,-.22,-.02); e_.scale=(.8,)*3; coins(e_,4,'ambf')
    g=grp(R0); g.location=(-.66,.60,-.45); pp=grp(g); pp.rotation_euler=(0,rad(6),0); poly(rect(.66,.86,.04),.03,.006,'paper',0,pp); pp.location=(0,-.06,0); [bx((w_,.05,.012),(x_,y_,.02),m,pp,.004) for w_,x_,y_,m in((.30,.14,.30,'emd'),(.50,0,.16,'si2' if 0 else 'sil'),(.50,0,.05,'sil'),(.50,0,-.06,'sil'),(.24,-.13,-.24,'ambf'))]
    pen=grp(R0); pen.location=(-.28,.52,-.20); cy(.035,.44,(0,0,0),'ambf',pen,.004,20,'y'); o=cy(.022,.09,(0,-.26,0),'npt',pen,.004,20,'y'); pen.rotation_euler=(0,0,rad(-32))
    g=grp(R0); g.location=(.66,-.80,-.50); building(g,'emd','emr').scale=(1.05,)*3
    g=grp(R0); g.location=(-.66,-1.34,-.55); bars(g,[.22,.36,.30,.52,.66],.13,.06)
    # shutters
    def shutter(cx,cy_,glass=False):
        g=grp(R0); g.location=(cx,cy_+.60,.03)
        if glass: bx((1.20,1.26,.03),(0,-.63,0),'glass',g,.004); [bx((1.22,.05,.06),(0,y,0),'sil',g,.01) for y in(-.02,-1.25)]; [bx((.05,1.26,.06),(x,-.63,0),'sil',g,.01) for x in(-.59,.59)]
        else: [bx((1.21,.148,.05),(0,-.08-.157*k,.012*(k%2)),'pet3',g,.018) for k in range(8)]
        return g
    s0=shutter(.66,.70); s1=shutter(-.66,.70,True); l0=grp(R0); l0.location=(.66,.68,.08); lock(l0,'ambf',1.0); l1=grp(R0); l1.location=(-.66,.26,.08); poly(rect(.72,.24,.07),.05,.012,'amb',0,l1); lbl('ro',.20,0,0,.03,l1,.9,'c')
    # a copy of the whole house for the second branch
    def cp(o,p): q=o.copy(); link(q); q.parent=p; q.matrix_parent_inverse=o.matrix_parent_inverse.copy(); [cp(k,q) for k in o.children]; return q
    R1=grp(None,True); [cp(k,R1) for k in list(R0.children) if k not in(s0,s1,l0,l1)]
    ring=[]
    for m in('glg','gla'): r_=cy(1.18,.05,(0,0,0),m,None,.01,96); r2=cy(1.14,.09,(0,0,.01),'pet',r_,.02,96); ring.append(r_)
    sg=[]
    for i in range(2): q=grp(None,True); poly(rect(1.05,.32,.09),.07,.016,'silw',0,q); lbl(f'f{i}',.25,0,0,.04,q,.9,'c'); sg.append(q)
    # people in front
    PP=[]
    for i,(x,m,pm) in enumerate(((.62,'emr','emd'),(-.62,'silw','amb'))): g=grp(None,True); person(g,m,1.15); q=grp(g); q.location=(0,-.40,.24); poly(rect(.84,.24,.08),.06,.014,pm,0,q); lbl(f'p{i}',.20,0,0,.034,q,1.,'c'); PP.append((g,x))
    base=cy(2.35,.14,(0,0,ZC-H/2-.13),'pet',None,.03,96); br=cy(2.365,.045,(0,0,ZC-H/2-.14),'glg',None,.01,96)
    # badges
    BD=[]
    for i,(x,m) in enumerate(((.92,'silw'),(0,'emr'),(-.92,'amb'))):
        g=grp(None,True); poly(rect(.80,1.10,.09),.05,.014,'silw',0,g); poly(rect(.70,.20,.05),.03,.006,['pet3','emd','ambf'][i],.03,g).location.y=.40; q=person(g,['pet3','emr','amb'][i],.62); q.location=(0,.04,.03); lbl(f'b{i}',.24,0,-.38,.032,g,.9,'c'); [tube([(sx*.12,.52,0),(sx*.34,3.6,0)],.022,['pet3','emd','ambf'][i],g) for sx in(-1,1)]; cy(.06,.06,(0,.52,0),'sil',g,.01,24); BD.append((g,x))
    # permission panel
    pn=grp(None,True); poly(rect(2.44,2.56,.16),.10,.02,'pet',0,pn); poly(rect(2.48,2.60,.175),.05,.012,'glg',-.04,pn); lbl('h',.30,0,1.02,.055,pn,1.,'c'); lbl('h1',.20,-.10,.70,.055,pn,1.,'c'); lbl('h2',.20,-.80,.70,.055,pn,1.,'c'); TG=[]
    off={(0,1):14.95,(1,1):None,(2,0):14.1,(2,1):15.3,(3,0):14.5,(3,1):15.65}; off[(0,1)]=None; off[(1,1)]=14.95
    for r_ in range(4):
        y=.34-.44*r_; bx((2.2,.012,.01),(0,y+.22,.055),'pet3',pn,.002); lbl(f'w{r_}',.25,1.06,y,.055,pn,1.)
        for c_ in range(2):
            x=[-.10,-.80][c_]; a=poly(rect(.46,.24,.12),.06,.014,'emr',.07,pn); a.location=(x,y,.07); b=poly(rect(.46,.24,.12),.06,.014,'alu',.07,pn); b.location=(x,y,.07); k=cy(.10,.06,(x,y,.12),'silw',pn,.014,32); TG.append((a,b,k,x,off.get((r_,c_))))
    # activity log
    LG=[]; bar=grp(None,True); cy(.02,2.5,(0,0,0),'glg',bar,.004,16,'y')
    for k,(tm,m) in enumerate((('9:12','emr'),('10:05','silw'),('10:40','emd'),('11:25','amb'))):
        g=grp(None,True); poly(rect(2.42,.50,.12),.08,.018,'silw',0,g); lbl(f'g{k}',.25,.70,0,.045,g,.9); number(g,'nk',-.86,-.0,.24,'CENTER',.045,.012,tm); q=person(g,m,.40); q.location=(.95,.02,.05); LG.append(g)
    # the key
    ky=grp(None,True); tube([(.34*math.sin(2*PI*k/40),.62+.34*math.cos(2*PI*k/40),0) for k in range(40)],.095,'gold',ky,True); sp(.16,(0,.62,0),'emr',ky,(1,1,.55)); cy(.085,1.35,(0,-.38,0),'gold',ky,.02,40,'y'); cy(.13,.09,(0,.22,0),'gold',ky,.02,40,'y'); [bx((.30,.12,.11),(.17,y,0),'gold',ky,.02) for y in(-.78,-.98)]; bx((.20,.10,.11),(.12,-.58,0),'gold',ky,.02)
    dust(110,21)
    for o in bpy.data.objects: 
        if o.name.startswith('dust'): o.name=o.name
    def hide(g,h): 
        for o in g.children_recursive: o.hide_render=h
    def apply(t):
        far=sm((t-10.4)/.9)*(1-io((t-26.0)/1.1)); br_=io((t-16.3)/.8)*(1-io((t-18.35)/.6)); 
        k=lerp(1,.60,br_); R0.location=(lerp(0,-.80,br_),lerp(0,3.4,far*(1-br_)),ZC+lerp(0,-.20,br_)); R0.scale=(k,)*3; R0.rotation_euler=(PI/2,0,rad(4)*br_)
        R1.location=(lerp(3.4,.80,br_),0,ZC-.20); R1.scale=(.60,)*3; hide(R1,br_<.01)
        for i,r_ in enumerate(ring): r_.location=((-.80,.80)[i],-.25,ZC-1.22); r_.scale=(max(.001,back((t-16.8-.15*i)/.5,1.3)*(1-sm((t-18.3)/.25))*.72),)*2+(1,); hide(r_,not(16.7<t<18.7)); r_.hide_render=not(16.7<t<18.7)
        for i,q in enumerate(sg): u=back((t-17.05-.2*i)/.45,1.8)*(1-sm((t-18.25)/.25)); q.scale=(max(.001,u),)*3; q.location=((-.80,.80)[i],-1.0,ZC-1.12); hide(q,u<.01)
        op=1-io((t-26.35)/.85); a=(io((t-4.9)/.7))*op; s0.scale=(1,max(.012,a),1); hide(s0,a<.01); b=io((t-8.0)/.7)*op; s1.scale=(1,max(.012,b),1); hide(s1,b<.01)
        u=back((t-5.75)/.45,2)*(1-sm((t-26.2)/.25)); l0.scale=(max(.001,u),)*3; hide(l0,u<.01); l0.rotation_euler=(0,0,.22*damp(t,5.8,20,4)); u=back((t-8.85)/.45,2)*(1-sm((t-26.2)/.25)); l1.scale=(max(.001,u),)*3; hide(l1,u<.01); l1.rotation_euler=(0,0,rad(-6))
        pen.location=(-.28+.03*math.sin(t*7)*(t<8),.52+.03*math.sin(t*9)*(t<8),-.20); w=sm((t-8.1)/.4)*(1-sm((t-26.6)/.6)); pen.scale=(max(.001,1-w),)*3
        for i,(g,x) in enumerate(PP):
            foc=sm((t-3.0)/.7) if i==0 else sm((t-6.4)/.7); go=io((t-10.2)/.7)*(1-io((t-26.2)/.9)); lk=.38*math.sin(t*1.2+i*2)*(1-sm((t-3)/.4)); hop=.07*abs(math.sin(PI*cl((t-(3.3 if i==0 else 6.8))/.6)))
            g.location=(x+(.0)+(3.2 if x>0 else -3.2)*go,-1.05,ZC-H/2-.06+.42+hop); g.rotation_euler=(PI/2,0,lk*.6+(.25*math.sin(t*2)*0)); hide(g,go>.97)
        h=not(t<10.6 or t>25.9); base.hide_render=br.hide_render=False; base.location.z=ZC-H/2-.13-.0; base.scale=br.scale=((1-.0*far),)*2+(1,)
        z=lerp(0,-3.0,sm((t-10.3)/.7)*(1-sm((t-26.2)/1.0))); base.location.z+=z; br.location.z=ZC-H/2-.14+z
        for i,(g,x) in enumerate(BD): u=back((t-10.7-.2*i)/.65,1.1); v=ei((t-12.95-.06*i)/.55); g.location=(x,-1.7+.02*i,ZC-.05+4.2*(1-u)+4.4*v); g.rotation_euler=(PI/2,.16*math.exp(-max(0,t-11.0-.2*i)*1.3)*math.sin((t-11)*6),rad(5)*math.sin(t*1.6+i*1.3)); hide(g,not(10.6<t<13.7))
        u=back((t-13.05)/.75,.9); v=io((t-16.15)/.55); pn.location=(0,-2.0,ZC-.12-3.8*(1-u)-4.0*v); pn.rotation_euler=(PI/2-.5*(1-cl(u)),0,0); hide(pn,not(13.0<t<16.8))
        if 13.0<t<16.8:
            for a_,b_,k_,x,t0 in TG: q=0 if t0 is None else sm((t-t0)/.16); a_.hide_render=q>.5; b_.hide_render=q<=.5; k_.location.x=x+lerp(-.11,.11,q)
        for k,g in enumerate(LG): u=back((t-18.85-.45*k)/.55,1.1); v=io((t-22.35-.05*k)/.55); g.location=(4*v,-1.9,ZC+.85-.62*k-.5*(1-cl(u))); g.scale=(max(.001,u),)*3; hide(g,not(18.8+.45*k<t<23.0))
        bar.hide_render=True; hide(bar,True)
        u=back((t-22.85)/.9,1.0)*(1-io((t-26.0)/.7)); ky.scale=(max(.001,1.32*u),)*3; ky.location=(0,-1.75,ZC-.02+.04*math.sin(t*1.8)); ky.rotation_euler=(PI/2,rad(10),2.6*(1-eo((t-22.85)/1.9))+.42*math.sin((t-24)*1.2)); hide(ky,u<.01)
    return apply
main(globals())
