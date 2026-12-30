from kit import *
NAME='سنبل من المتصفح'; NF=840; BG=2; NOTE=True
LAB={'pc':('برنامج المحاسبة','#EAF4F2',1100,'c'),'cs':('رصيد الكاش','#0B3B50',900,'c'),'cw':('رصيد الكاش','#EAF4F2',900,'c'),'db':('بيانات شركتك','#EAF4F2',1000,'c'),'d0':('المكتب','#0B3B50',600,'c'),'d1':('البيت','#0B3B50',500,'c'),'d2':('تلفونك','#0B3B50',600,'c'),'in':('تنصيب','#0B3B50',600,'c'),'sv':('سيرفر','#EAF4F2',600,'c')}
CAP=[('وين برنامج','المحاسبة تبعك؟','a',0,2.6),('على جهاز واحد','بالمكتب؟','a',2.8,4.9),('خرب الجهاز','وقّف الشغل!','a',5.1,7.5),('سُنْبُل بيفتح','من المتصفح','g',7.8,10.2),('لا تنصيب','ولا سيرفر عندك','g',10.5,13.1),('رابط خاص بشركتك','وقاعدة بيانات لحالها','g',13.4,17.5),('من المكتب، من البيت','ومن تلفونك','g',17.8,21.4),('نفس الأرقام','وين ما كنت','g',21.7,25.8),('وين برنامج','المحاسبة تبعك؟','a',26.0,28)]
VO=[[337,.3,0,2.1,.14],[337,2.8,2.1,3.4,.14],[337,3.91,3.4,4.37,.14],[337,5.1,4.37,5.64,.14],[337,6.32,5.64,6.72,.14],[337,7.8,6.72,8.82,.14],[337,10.5,8.82,11.27,.14],[347,13.4,2.27,4.04,.14],[347,14.95,4.04,5.84,.14],[337,17.8,14.47,15.48,.14],[337,18.7,15.48,16.32,.14],[337,19.59,16.32,17.45,.14],[337,21.7,17.45,19.84,.14]]
MUS=dict(style='synthwave',bpm=100,root=49,mode='min',prog=[0,5,3,6],seed=131,sec=[(0,2.8,'intro'),(2.8,7.6,'dark'),(7.6,13.2,'full'),(13.2,17.7,'soft'),(17.7,21.6,'full'),(21.6,25.9,'drop'),(25.9,28,'end')])
FX=[(2.9,'slide',.7),(5.2,'boom',.9),(5.35,'tick'),(5.6,'tick'),(5.9,'stamp',.8),(7.55,'whoosh',1,.8),(8.5,'shine'),(8.9,'count',.8,.8),(10.6,'slide'),(11.1,'stamp',.8),(11.7,'slide'),(12.2,'stamp',.8),(13.0,'whoosh',.8,.6),(13.7,'click'),(13.9,'click'),(14.1,'click'),(15.6,'thud',.8),(16.3,'ding'),(17.7,'whoosh',.9,.7),(18.3,'pop'),(19.0,'pop'),(19.7,'pop'),(22.0,'count',1,.9),(22.9,'shine'),(25.9,'whoosh',.8,.8)]
KEYS=[(0,0,0,1.30,-22,10,11.6),(2.5,0,0,1.30,-13,10,10.9),(4.7,0,0,1.25,8,11,11.0),(6.0,0,0,1.30,13,10,10.4),(7.3,0,0,1.30,15,10,10.3),(8.9,0,0,1.60,-8,7,12.0),(10.2,0,0,1.60,-3,7,11.6),(11.8,0,-.3,1.50,6,8,12.0),(12.9,0,-.3,1.50,9,8,11.8),(14.4,0,-.2,1.75,-5,7,10.4),(16.0,0,0,1.55,-10,9,12.6),(17.3,0,0,1.55,-13,9,12.3),(19.2,0,0,1.42,6,10,14.2),(21.4,0,0,1.42,-1,10,13.8),(23.4,0,0,1.42,-10,10,13.6),(25.6,0,0,1.42,-15,10,13.3),(28,0,0,1.30,-22,10,11.6)]
def build():
    lights(1.9); cy(2.4,.12,(0,0,-.07),'pet',None,.03,96); cy(2.415,.04,(0,0,-.075),'glg',None,.008,96)
    # the only machine in the office
    PC=grp(None); bx((2.5,1.0,.08),(0,0,.62),'silw',PC,.02); [bx((.08,.8,.60),(x,0,.30),'dark',PC,.015) for x in(-1.15,1.15)]; mo=grp(PC,True); mo.location=(-.20,.05,1.45); poly(rect(1.72,1.14,.08),.10,.02,'dark',0,mo); scr=poly(rect(1.60,1.02,.05),.02,.004,'pet3',.055,mo); so_=poly(rect(1.60,1.02,.05),.02,.004,'blk',.056,mo); bx((.12,.40,.08),(0,-.70,-.04),'dark',mo,.02); bx((.60,.05,.40),(0,-.80,0),'dark',mo,.02)
    sc=grp(mo); lbl('pc',.18,0,.30,.075,sc,1.,'c'); sb_=grp(sc); sb_.location=(0,-.36,0); SB=bars(sb_,[.16,.26,.22,.36,.44],.13,.07); [setattr(o.location,'z',.10) for o,_ in SB]; [o.scale.__setitem__(2,.3) for o,_ in SB]; bo=[(o,h) for o,h in SB]
    tw=grp(PC); bx((.42,.78,.92),(.98,.05,1.12),'pet2',tw,.03); [bx((.30,.02,.05),(.98,-.345,1.42-.12*k),'dark',tw,.006) for k in range(2)]; ld=cy(.035,.03,(.98,-.345,1.10),'glg',tw,.004,20,'y'); la=cy(.036,.032,(.98,-.346,1.10),'gla',tw,.004,20,'y')
    kb=bx((1.0,.30,.04),(-.20,-.32,.68),'dark',PC,.012); [bx((.075,.055,.02),(-.60+.095*a,-.40+.075*b,.71),'pet3',PC,.006) for a in range(9) for b in range(3)]
    CHN=[]; # chain from machine to the desk
    for k in range(9): a=k/8; x=lerp(1.20,1.02,a); z=1.02-.42*a-.10*math.sin(PI*a); y=-.38-.10*math.sin(PI*a); o=tube([(.050*math.cos(2*PI*j/16),.075*math.sin(2*PI*j/16),0) for j in range(16)],.017,'ambf',PC,True); o.location=(x,y,z); o.rotation_euler=(PI/2,(PI/2 if k%2 else 0),0); CHN.append(o)
    lk=grp(PC,True); lk.location=(1.02,-.50,.56); lock(lk,'ambf',.42)
    SK=[(sp(.12,(0,0,0),'silw',None,seg=20),k) for k in range(8)]; cr=grp(None,True); cross(cr,.36)
    # the browser window
    BW=grp(None,True); poly(rect(2.44,2.10,.11),.09,.02,'silw',0,BW); poly(rect(2.48,2.14,.125),.05,.012,'glg',-.04,BW); tb=grp(BW); tb.location=(0,.86,.05); poly(rect(2.36,.32,.07),.03,.008,'pet',0,tb); [cy(.045,.03,(-1.02+.13*k,0,.025),['ambf','silw','emr'][k],tb,.005,24) for k in range(3)]; ub=grp(tb); ub.location=(.20,0,.02); poly(rect(1.72,.22,.10),.03,.006,'silw',0,ub); ut=number(ub,'nk',0,-.005,.145,'CENTER',.022,.006,'company.snbel.com')
    k1=grp(BW); k1.location=(.60,.36,.05); poly(rect(1.02,.52,.07),.04,.008,'pet3',0,k1); lbl('cw',.145,0,.13,.025,k1,.95,'c'); n1=number(k1,'ng',0,-.09,.22,'CENTER',.025,.010,'4,215'); k2=grp(BW); k2.location=(-.56,.36,.05); poly(rect(1.02,.52,.07),.04,.008,'emd',0,k2); [bx((w,.05,.015),(0,.10-.12*u,.03),'silw',k2,.004) for u,w in enumerate((.70,.50,.62))]
    ch=grp(BW); ch.location=(0,-.90,.05); bx((2.16,.012,.01),(0,0,0),'sil',ch,.002); CB=bars(ch,[.22,.36,.30,.52,.44,.70,.82],.18,.11,d=.08)
    # what you do not need
    IN=grp(None,True); cy(.42,.03,(0,0,0),'sil',IN,.008,72); cy(.14,.04,(0,0,0),'emd',IN,.006,40); cy(.05,.05,(0,0,0),'dark',IN,.004,24); q=grp(IN); q.location=(0,-.62,.02); poly(rect(.76,.26,.07),.05,.012,'silw',0,q); lbl('in',.18,0,0,.03,q,.9,'c'); c1=grp(IN); c1.location=(.32,.30,.06); cross(c1,.20)
    SV=grp(None,True); [bx((.86,.24,.50),(0,.27-.28*k,0),'dark',SV,.02) for k in range(3)]; [cy(.022,.02,(-.32+.09*j,.27-.28*k,.255),'gla' if j==1 else 'glg',SV,.002,12) for k in range(3) for j in range(3)]; [bx((.34,.03,.01),(.20,.27-.28*k,.255),'pet3',SV,.002) for k in range(3)]; q=grp(SV); q.location=(0,-.62,.12); poly(rect(.76,.26,.07),.05,.012,'pet',0,q); lbl('sv',.18,0,0,.03,q,1.,'c'); c2=grp(SV); c2.location=(.40,.42,.30); cross(c2,.20)
    # own database
    DB=grp(None); [cy(.62,.36,(0,0,.24+.42*k),'emd',DB,.05,72) for k in range(3)]; [cy(.632,.05,(0,0,.45+.42*k),'glg',DB,.01,72) for k in range(2)]; q=grp(DB,True); q.location=(0,-.68,.62); poly(rect(1.24,.34,.10),.07,.016,'pet',0,q); lbl('db',.21,0,0,.04,q,1.,'c'); sh=grp(DB,True); sh.location=(.46,-.60,1.12); shield(sh,'amb').scale=(.62,)*3; ck0=tube([(-.10,.0,.16),(-.02,-.09,.16),(.13,.11,.16)],.028,'npt',sh)
    # cloud
    CL=grp(None); [sp(r_,(x,y,z),'silw',CL,seg=40) for x,y,z,r_ in((0,0,.12,.52),(-.52,.02,-.02,.38),(.54,.02,.0,.40),(-.24,-.10,.26,.36),(.28,-.08,.24,.38),(-.86,.05,-.12,.24),(.90,.05,-.12,.24))]; bx((1.5,.5,.22),(0,0,-.22),'silw',CL,.10); cl_=grp(CL,True); cl_.location=(0,-.58,-.02); poly(rect(.98,.34,.12),.05,.012,'emd',0,cl_); nc=number(cl_,'nw',0,0,.20,'CENTER',.03,.008,'4,215')
    # three places
    PL=[]
    g=grp(None); q=grp(g,True); q.location=(0,0,.46); poly(rect(.92,.62,.05),.05,.012,'dark',0,q); poly(rect(.84,.54,.03),.02,.003,'silw',.028,q); bx((.98,.05,.56),(0,-.35,.24),'alu',q,.014); lbl('cs',.115,0,.12,.042,q,.9,'c'); a0=number(q,'nk',0,-.08,.19,'CENTER',.042,.008,'4,215'); PL.append((g,.88,a0,'d0'))
    g=grp(None); q=grp(g,True); poly([(-.44,0),(.44,0),(.44,.50),(0,.90),(-.44,.50)],.50,.02,'pet3',0,q); poly(rnd_poly([(-.56,.44),(0,.96),(.56,.44),(.56,.54),(0,1.07),(-.56,.54)],.02),.60,.015,'ambf',0,q); w=grp(q); w.location=(0,.30,.26); poly(rect(.62,.40,.05),.03,.006,'silw',0,w); lbl('cs',.085,0,.09,.02,w,.9,'c'); a1=number(w,'nk',0,-.06,.15,'CENTER',.02,.006,'4,215'); PL.append((g,0,a1,'d1'))
    g=grp(None); q=grp(g,True); q.location=(0,0,.52); poly(rect(.52,.98,.09),.07,.016,'dark',0,q); poly(rect(.46,.92,.07),.02,.003,'silw',.036,q); lbl('cs',.082,0,.20,.05,q,.9,'c'); a2=number(q,'nk',0,.05,.145,'CENTER',.05,.006,'4,215'); CB2=bars(q,[.08,.14,.11,.20,.25],.05,.03,d=.03); [setattr(o.location,'z',.06) for o,_ in CB2]; [o.location.__setattr__('y',o.location.y-.36) for o,_ in CB2]; PL.append((g,-.88,a2,'d2'))
    for g,x,n,l in PL: q=grp(g,True); q.location=(0,-.56,.02); q.rotation_euler=(PI/2-.5,0,0); poly(rect(.62,.22,.07),.05,.012,'silw' if l!='d1' else 'amb',0,q); lbl(l,.155,0,0,.03,q,.9,'c')
    BM=[beam('glg',.011) for _ in range(3)]; dust(110,83)
    def apply(t):
        A=1-io((t-7.35)/.6) if t<20 else back((t-25.9)/.8,.9); PC.location=(0,0,0); PC.scale=(max(.001,A),)*3; hide(PC,A<.01); dead=5.2<t<20
        if A>.01:
            fl=dead or (5.05<t<5.2 and int(t*30)%2==0); so_.hide_render=not fl; scr.hide_render=fl; hide(sc,fl); la.hide_render=not dead; ld.hide_render=dead
        mo.rotation_euler=(PI/2,0,.05*damp(t,5.2,24,4))
        for o,k in SK: q=((t-5.2)*.55+k/8)%1.0; w=sm((t-5.2)/.3)*(1-sm((t-7.1)/.35)); o.location=(.98+.10*math.sin(k*2+t*2)+.1*q,.05,1.62+1.1*q); o.scale=(max(.001,w*(.5+1.5*q)*(1-q)*1.5),)*3; o.hide_render=w<.01
        u=back((t-5.85)/.4,2)*(1-sm((t-7.25)/.25)); cr.location=(-.20,-.45,1.50); cr.scale=(max(.001,u*1.1),)*3; hide(cr,u<.01)
        # window
        u=back((t-7.75)/.8,1.0)*(1-io((t-17.55)/.55)); up=io((t-15.25)/.7); BW.location=(0,.35*up,lerp(1.62,2.42,up)-3.6*(1-u)*(t<12)); s_=lerp(1,.62,up)*(1 if t<17 else max(.001,u)); BW.scale=(s_,)*3; BW.rotation_euler=(PI/2+.5*(1-cl(u))*(t<12),0,.03*math.sin(t*1.2)); hide(BW,u<.01 or t<7.7)
        setbars(CB,[back((t-8.7-.08*k)/.5,1.5) for k in range(7)]); n1.data.body=cnt(t,8.8,.9,4215) if t<10 else '4,215'
        z=sm((t-13.5)/.4)*(1-sm((t-15.0)/.3)); ub.scale=(1+.26*z,1+.26*z,1); ub.location.z=.02+.25*z; ub.location.x=.20*(1-z)
        for g,c_,a,x in((IN,c1,10.55,.66),(SV,c2,11.6,-.66)): u=back((t-a)/.5,1.3)*(1-io((t-12.95)/.4)); g.location=(x,-1.05,1.05+.02*math.sin(t*2+x)); g.rotation_euler=(PI/2,0,rad(-6 if x>0 else 6)); g.scale=(max(.001,u*1.12),)*3; hide(g,u<.01); c_.scale=(max(.001,back((t-a-.5)/.35,2.2)),)*3
        u=back((t-15.45)/.65,1.1)*(1-io((t-17.55)/.5)); DB.scale=(max(.001,u),)*3; DB.location=(0,-.2,0); hide(DB,u<.01); q=back((t-16.2)/.4,2); sh.scale=(max(.001,q),)*3
        # cloud and the three places
        w=1-io((t-25.75)/.55); u=back((t-17.75)/.7,1.1)*w; CL.location=(0,.2,2.72+.04*math.sin(t*1.5)); CL.scale=(max(.001,u*.98),)*3; hide(CL,u<.01); v=f'{int(4215+ (5375-4215)*eo((t-22.0)/.9)):,}' if 22<t<22.95 else '5,375' if 22.9<t<26.5 else '4,215'; nc.data.body=v
        for k,(g,x,n,l) in enumerate(PL): a=18.25+.7*k; u=back((t-a)/.5,1.5)*w; g.location=(x,-.55+.25*abs(x)*0,.02); g.scale=(max(.001,u*1.06),)*3; hide(g,u<.01); n.data.body=v; b=BM[k]; q=eo((t-a-.3)/.4)*(1-sm((t-25.7)/.2)); aim(b,(x*.55,.1,2.43),(x,-.50,1.10),q); hide(b,q<.02)
    return apply
main(globals())
