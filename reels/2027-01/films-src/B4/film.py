from kit import *
NAME='ليش كل إشي بيستناك'; NF=840; BG=1; NOTE=False
LAB={'b0':('وافق','#0B3B50',600,'c'),'b1':('شوف','#0B3B50',600,'c'),'b2':('وقّع','#0B3B50',600,'c'),'b3':('قرّر','#0B3B50',600,'c'),'me':('إنت','#0B3B50',400,'c'),'s0':('لحالهم','#FFFFFF',800,'c'),'s1':('بيخبّروك','#0B3B50',800,'c'),'s2':('بيرجعلك','#0B3B50',800,'c'),'cl':('مكالمة جديدة','#EAF4F2',1200,'c'),'q':('؟','#FFC257',400,'c')}
CAP=[('تلفونك','ما بيسكت','a',0,2.5),('وافق، شوف','وقّع، قرّر','a',2.7,5.55),('كل إشي واقف','بيستنّاك إنت','a',5.8,8.1),('السبب','ما في قاعدة','a',8.4,11.3),('الحل: حط','3 خطوط','g',11.6,13.1),('خط أول','بيقرروا لحالهم','g',13.3,15.1),('خط ثاني','بيخبّروك وبيكمّلوا','g',15.3,17.1),('خط ثالث','بيرجعلك إنت','a',17.3,19.25),('الشغل بيمشي','وإنت بتكبّر الشركة','g',19.5,25.4),('تلفونك','ما بيسكت','a',25.7,28)]
VO=[[339,.3,0,1.88,.14],[339,2.7,1.88,2.86,.14],[339,3.45,2.86,3.62,.14],[339,4.1,3.62,4.55,.14],[339,4.83,4.55,5.36,.14],[339,5.8,5.36,6.56,.14],[339,6.88,6.56,7.83,.14],[339,8.4,7.83,9.52,.14],[339,9.85,9.52,10.97,.14],[339,11.6,10.97,12.26,.14],[339,13.3,12.26,13.95,.14],[339,15.3,13.95,15.25,.14],[339,16.51,15.25,16.09,.14],[339,17.3,16.09,17.66,.14],[339,19.5,17.66,19.41,.14],[339,21.1,19.41,21.12,.14]]
MUS=dict(style='maqsum',bpm=104,root=51,mode='min',prog=[0,5,6,4],seed=139,sec=[(0,2.6,'intro'),(2.6,8.2,'soft'),(8.2,11.4,'dark'),(11.4,19.3,'full'),(19.3,25.5,'drop'),(25.5,28,'end')])
FX=[(.3,'bell',.7),(1.1,'bell',.7),(1.9,'bell',.6),(2.85,'pop'),(3.5,'pop'),(4.15,'pop'),(4.8,'pop'),(5.7,'whoosh',.8,.7),(8.8,'boom',.6),(11.55,'whoosh',1,.6),(12.1,'thud',.9),(12.5,'pop'),(13.35,'ding',.8),(13.5,'motor',.7,1.0),(15.35,'ding',.8),(15.5,'motor',.7,1.0),(17.35,'ding',.8),(17.5,'motor',.7,1.0),(19.6,'rise',.7,1.0),(21.0,'shine'),(25.4,'whoosh',.8,.8)]
LX=(.80,0,-.80); OPN=(13.45,15.45,17.45)
KEYS=[(0,.10,-1.0,.86,-20,10,8.8),(2.3,.10,-1.0,.86,-12,10,8.4),(4.0,.0,.1,.72,-15,27,11.2),(5.4,.0,.1,.72,-12,27,10.9),(7.0,0,1.4,.40,-9,25,14.2),(8.0,0,1.4,.40,-12,25,13.9),(10.0,0,-.3,.80,6,14,10.8),(11.2,0,-.3,.80,9,14,10.5),(12.7,0,.2,.95,-5,17,13.0),(14.8,0,.2,.95,-9,17,12.6),(16.8,0,.2,.95,4,17,12.6),(18.9,0,.2,.95,9,17,12.4),(21.0,0,.5,1.00,-8,18,14.4),(25.0,0,.5,1.00,-15,17,13.8),(28,.10,-1.0,.86,-20,10,8.8)]
def build():
    lights(1.7); rd=bx((2.72,14.5,.12),(0,3.6,-.06),'pet',None,.03); [bx((.03,14.5,.03),(x,3.6,.005),'glg',None,.004) for x in(-1.34,1.34)]; fl=cy(3.4,.10,(0,0,-.17),'pet3',None,.03,96); cy(3.415,.035,(0,0,-.175),'glg',None,.008,96)
    CA=[]
    for i in range(9):
        h=grp(None); g=grp(h); g.rotation_euler=(PI/2,0,PI/2); c_=car(g,['silw','emr','amb','emd','silw','ambf','emr','silw','amb'][i],.46); q=grp(h,True); q.location=(0,-.05,.66); bb=None
        if i<4: poly(rect(.56,.28,.10),.05,.012,['amb','silw','amb','silw'][i],0,q); poly([(-.06,-.12),(.06,-.121),(0,-.22)],.04,.006,['amb','silw','amb','silw'][i],0,q); lbl(f'b{i}',.185,0,.0,.03,q,.9,'c'); bb=q
        CA.append((h,c_,bb))
    ow=pawn(None,'silw',.86); mt=grp(ow,True); mt.location=(0,-.50,.24); poly(rect(.46,.26,.08),.06,.012,'amb',0,mt); lbl('me',.21,0,0,.034,mt,.9,'c')
    ba=grp(None); [cy(.05,.52,(x,0,.26),'silw',ba,.01,24) for x in(-.60,.60)]; [bx((.232,.05,.085),(-.47+.235*j,0,.40),['amb','silw'][j%2],ba,.006) for j in range(5)]
    PH=grp(None,True); poly(rect(.62,1.18,.11),.09,.02,'dark',0,PH); poly(rect(.55,1.10,.085),.02,.004,'pet',.045,PH); person(PH,'amb',.52).location=(0,.24,.06); lbl('cl',.10,0,-.06,.058,PH,1.,'c'); cy(.09,.04,(-.13,-.34,.07),'emr',PH,.008,32); cy(.09,.04,(.13,-.34,.07),'amb',PH,.008,32); WV=[tube([(s_*(.36+.10*j)*math.cos(a),.42+(.14+.10*j)*math.sin(a),.0) for a in [(-.9+1.8*q/10) for q in range(11)]],.015,'glg',PH) for s_ in(-1,1) for j in range(2)]
    # the gantry with three lanes
    GA=grp(None); [cy(.06,1.62,(x,0,.81),'silw',GA,.012,28) for x in(-1.26,1.26)]; bx((2.72,.16,.12),(0,0,1.62),'silw',GA,.03); bx((2.74,.17,.03),(0,0,1.57),'glg',GA,.006); SG=[]
    for k,m in enumerate(('emd','silw','amb')): q=grp(GA,True); q.location=(LX[k],-.08,1.26); poly(rect(.76,.36,.08),.07,.014,m,0,q); lbl(f's{k}',.20,0,0,.04,q,1.,'c'); [cy(.012,.16,(x,.22,0),'sil',q,.002,12,'y') for x in(-.25,.25)]; SG.append(q)
    LN=[bx((.035,1.0,.012),(x,-2.4+1.6*k,.006),'nw',None,.002) for x in(-.40,.40) for k in range(7)]
    LT=[[sp(.055,(LX[k],-.10,1.50 if 0 else 1.745),'glg',GA,seg=16),sp(.055,(LX[k],-.10,1.745),'gla',GA,seg=16)] for k in range(3)]
    qm=grp(None,True); lbl('q',.95,0,0,.03,qm,1.,'c'); hrn=[sp(.03,(0,0,0),'gla',None,seg=10) for _ in range(6)]
    dust(100,97,3.0,8)
    TOT=11.6; Y0=.42; DY=1.02
    def dist(t,a,v): u=max(0,t-a); r=1.0; return v*(u*u/(2*r) if u<r else u-r/2)
    def apply(t):
        end=t>25.2
        for i,(h,c_,bb) in enumerate(CA):
            L=i%3; j=i//3; y0=Y0+DY*i; sc=1.
            if not end:
                a=OPN[L]+.18*j; d=dist(t,a,(2.0,1.7,1.25)[L]); x=LX[L]*io((t-a+.05)/.9); y=y0-d; 
                if t>19: 
                    y=((y+3.3)%TOT)-3.3
                sc=sm((y+3.3)/.7)*sm((8.2-y)/.8) if d>0 else 1.; sc*=1-io((t-24.75)/.4)
            else: x=0; y=y0+1.8*(1-eo((t-25.5-.05*i)/.8)); d=0; sc=back((t-25.4-.05*i)/.5,1.)
            jit=.012*math.sin(t*34+i*2)*(5.6<t<11.4); h.location=(x+(.05*math.sin(i*2.4) if d==0 else 0),y,.0+abs(jit)); h.scale=(max(.001,sc),)*3; hide(h,sc<.02); h.rotation_euler=(0,0,(.22*math.sin(PI*cl((t-OPN[L]-.18*j)/.9))*(1 if LX[L]>0 else -1 if LX[L]<0 else 0)) if d>0 and not end else 0)
            for w in c_[3]: w.rotation_euler=(0,0,(y0-y)/.092 if not end else 0)
            if bb: u=back((t-2.8-.65*i)/.45,1.7)*(1-sm((t-11.35)/.3)); bb.scale=(max(.001,u*(1+.06*math.sin(t*9+i)*(5.6<t<8.2))),)*3; hide(bb,u<.01 or sc<.02)
        # you : the only gate, then above the lanes
        u=io((t-11.6)/.8)*(1-io((t-25.2)/.8)); ow.location=(0,lerp(-.42,.0,u),lerp(.0,1.68,u)+.75*math.sin(PI*u)); ow.scale=(lerp(.86,.74,u),)*3; ow.rotation_euler=(0,0,.35*math.sin(t*2.3)*(t<8.2 or t>26.4)*.6)
        u=1-io((t-11.5)/.4) if t<20 else back((t-25.9)/.5,1.2); ba.location=(0,-.10,-.9*(1-cl(u))); ba.scale=(1,1,1); hide(ba,u<.02)
        u=(1-io((t-5.5)/.45)) if t<20 else back((t-26.0)/.6,1.2); ring=max(0,math.sin(t*2*PI/.8))>.25; sh=.05*math.sin(t*48)*(1 if ring else .1); PH.location=(.80,-1.05,.72); PH.rotation_euler=(PI/2,sh,rad(-10)); PH.scale=(max(.001,1.05*u),)*3; hide(PH,u<.01)
        if u>.01: [setattr(o,'hide_render',not ring) for o in WV]
        u=back((t-8.7)/.5,1.6)*(1-sm((t-11.35)/.25)); qm.location=(.0,-.55,1.82+.04*math.sin(t*2)); qm.scale=(max(.001,u),)*3; hide(qm,u<.01)
        u=back((t-11.75)/.65,.8)*(1-io((t-25.1)/.5)); GA.location=(0,0,3.6*(1-u) if t<20 else -2.4*(1-u)); hide(GA,u<.02 if t<20 else u<.02)
        if u>.02:
            for k,q in enumerate(SG): q.scale=(max(.001,back((t-OPN[k]+.15)/.45,1.7)),)*3; on=t>OPN[k]; LT[k][0].hide_render=not on; LT[k][1].hide_render=on
        for k,o in enumerate(LN): w=back((t-12.2-.05*(k%7))/.4,1.2)*(1-io((t-25.0)/.4)); o.scale=(max(.001,w),max(.001,w),1); o.hide_render=w<.02
        for k,o in enumerate(hrn): o.hide_render=True
    return apply
main(globals())
