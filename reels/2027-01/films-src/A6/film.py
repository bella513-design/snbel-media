from kit import *
NAME='شو في جوا ضريبة المبيعات'; NF=840; BG=0; NOTE=True
LAB={'hd_':('ضريبة المبيعات','#EAF4F2',1100,'c'),'r0':('قبضت','#0B3B50',600),'r1':('دفعت','#0B3B50',600),'r2':('بتدفع','#FFFFFF',600),'n0':('الزبون','#0B3B50',700,'c'),'n1':('إنت','#0B3B50',500,'c'),'n2':('الدائرة','#EAF4F2',700,'c'),'iv':('فاتورة مورّد','#FFFFFF',1000,'c'),'fl':('فواتير الشراء','#EAF4F2',1100,'c')}
CAP=[('شو في جوّا','ضريبة المبيعات؟','g',0,2.8),('قبضت من زباينك','1,600 دينار','g',3.0,6.6),('دفعت لمورّدينك','900 دينار','a',6.9,10.2),('بتدفع الفرق بس','700 دينار','g',10.5,13.3),('مش من جيبتك','إنت بس بتوصّلها','g',13.6,16.9),('ضاعت فاتورة؟','بتدفعها إنت!','a',17.2,20.8),('كل فاتورة شرا','احفظها','g',21.1,25.3),('شو في جوّا','ضريبة المبيعات؟','g',25.6,28)]
VO=[[345,.35,.8,3.03,.14],[345,3,3.03,4.87,.14],[345,4.6,4.87,6.13,.14],[345,6.9,6.13,8.2,.14],[345,8.78,8.2,9.17,.14],[345,10.5,9.17,10.77,.14],[345,11.98,10.77,11.76,.14],[345,13.6,11.76,13.84,.14],[345,15.55,13.84,15.26,.14],[345,17.2,15.26,16.88,.14],[345,18.7,16.88,18.05,.14],[345,21.1,18.05,19.55,.14],[345,22.45,19.55,20.4,.14]]
MUS=dict(style='trailer',bpm=102,root=49,mode='min',prog=[0,5,2,6],seed=173,sec=[(0,2.9,'intro'),(2.9,10.4,'full'),(10.4,13.4,'break'),(13.4,17,'soft'),(17,21,'dark'),(21,25.4,'drop'),(25.4,28,'end')])
FX=[(2.85,'motor',.8,.8),(3.7,'count',1,.8),(4.2,'notes',.8),(6.9,'motor',.8,.8),(7.7,'count',.9,.7),(10.5,'motor',.7,.6),(11.35,'boom',1),(11.4,'stamp',1),(11.5,'count',.9,.4),(13.6,'whoosh',.8,.6),(14.2,'coins',.8,.6),(15.2,'coins',.8,.6),(17.2,'whoosh',.8,.6),(18.0,'slide'),(18.8,'whoosh',1,.8),(19.4,'bell',.8),(19.5,'count',1,.6),(21.3,'whoosh',.9,.7),(22.1,'thud',.8),(22.3,'count',.9,.6),(23.4,'ding'),(25.4,'whoosh',.8,.8)]
KEYS=[(0,0,0,1.42,-20,10,12.6),(2.6,0,0,1.42,-11,10,12.0),(4.4,0,-.2,1.45,7,9,10.4),(6.4,0,-.2,1.45,11,9,10.2),(8.2,0,-.2,1.40,-8,9,10.4),(10.0,0,-.2,1.40,-12,9,10.2),(11.4,0,-.2,1.25,4,10,10.8),(13.1,0,-.2,1.25,7,10,10.4),(14.8,0,-.1,.90,-9,15,13.4),(16.7,0,-.1,.90,-14,15,13.0),(18.4,0,-.2,1.35,6,10,12.0),(20.6,0,-.2,1.35,10,10,11.6),(22.4,0,-.3,1.25,-6,11,12.4),(25.1,0,-.3,1.25,-12,11,12.0),(28,0,0,1.42,-20,10,12.6)]
def build():
    lights(1.9); cy(2.35,.12,(0,0,-.07),'pet',None,.03,96); cy(2.365,.04,(0,0,-.075),'glg',None,.008,96)
    # the printer base with a tall slip
    PR=grp(None); bx((2.20,1.0,.50),(0,.05,.25),'emd',PR,.08); bx((2.22,1.02,.06),(0,.05,.07),'dark',PR,.02); bx((1.80,.16,.05),(0,-.02,.505),'blk',PR,.01); f=grp(PR,True); f.location=(0,-.46,.27); poly(rect(1.60,.32,.10),.05,.012,'pet',0,f); lbl('hd_',.23,0,0,.024,f,1.,'c'); [cy(.045,.04,(x,-.46,.27),m,PR,.01,24,'y') for x,m in((.94,'glg'),(-.94,'gla'))]
    SL=grp(None,True); poly(rnd_poly([(-.80,-1.42),(.80,-1.42),(.80,1.30)]+[(.80-.16*(k+.5),1.30+(.08 if k%2==0 else 0)) for k in range(10)]+[(-.80,1.30)],.012),.05,.008,'silw',0,SL); RW=[]
    for k,(l,v,m,y) in enumerate((('r0','1,600','nk',.88),('r1','-900','ambf',.34),('r2','700','nw',-.24))): g=grp(SL); g.location=(0,y,.028); (poly(rect(1.46,.56,.10),.05,.012,'emd',.012,g) if k==2 else bx((1.44,.012,.008),(0,-.27,0),'sil',g,.002)); lbl(l,.24,.66,0,.040 if k==2 else .004,g,.95); n=number(g,m,-.66,0,.34,'LEFT',.040 if k==2 else .004,.014,v); RW.append((g,n))
    # rubber stamp
    ST=grp(None); lathe([(0,.62),(.13,.62),(.16,.74),(.24,.90),(.25,1.02),(.17,1.14),(0,1.17)],'ambf',ST,48,2); cy(.10,.42,(0,0,.44),'ambf',ST,.02,36); bx((.96,.66,.16),(0,0,.17),'pet3',ST,.04); bx((.92,.62,.08),(0,0,.05),'gla',ST,.01); ST.rotation_mode='XYZ'
    mk=grp(SL); mk.location=(-.30,-.80,.03); mk.rotation_euler=(0,0,rad(10)); poly(rect(1.0,.46,.09),.03,.006,'amb',0,mk,[rect(.90,.36,.06)]); number(mk,'ambf',0,0,.24,'CENTER',.0,.010,'700')
    # who carries the tax
    ND=[]
    for x,m,l in((1.12,'emr','n0'),(0,'silw','n1'),(-1.12,None,'n2')):
        g=grp(None); 
        if m: pawn(g,m,.82)
        else: b=grp(g,True); building(b,'pet3','amb').scale=(1.55,)*3; b.location=(0,.10,.62)
        q=grp(g,True); q.location=(0,-.52,.20); poly(rect(.76,.28,.08),.06,.012,'silw' if l!='n2' else 'pet',0,q); lbl(l,.19,0,0,.034,q,.95,'c'); ND.append((g,x))
    CN=[cy(.13,.045,(0,0,0),'ambf',None,.01,36,'y') for _ in range(7)]
    # the supplier invoice that gets lost, and the binder
    IV=grp(None,True); poly(rect(.92,1.14,.08),.06,.014,'silw',0,IV); q=grp(IV); q.location=(0,.40,.03); poly(rect(.82,.26,.06),.03,.008,'pet3',0,q); lbl('iv',.145,0,0,.018,q,1.,'c'); [bx((w,.03,.008),(.39-w/2,.14-.10*j,.033),'sil',IV,.001) for j,w in enumerate((.74,.56,.66))]; number(IV,'ambf',0,-.36,.24,'CENTER',.034,.010,'160')
    BN=grp(None); bx((1.50,.10,1.56),(0,.30,.80),'emd',BN,.04); bx((1.50,.10,1.02),(0,-.30,.53),'emd',BN,.04); bx((1.50,.60,.08),(0,0,.05),'emd',BN,.03); [bx((1.36,.02,1.42),(0,.16-.10*k,.78-.03*k),'paper',BN,.004) for k in range(3)]; f=grp(BN,True); f.location=(0,-.36,.58); poly(rect(1.24,.36,.09),.05,.012,'pet',0,f); lbl('fl',.215,0,0,.026,f,1.,'c')
    ck=grp(None,True); check(ck,.33); dust(110,131)
    def apply(t):
        A=1-io((t-13.35)/.6)+io((t-16.95)/.6) if t<20.9 else 1-io((t-20.95)/.55)+(io((t-25.35)/.85) if t>25 else 0); PR.scale=(max(.001,A),)*3; hide(PR,A<.02)
        rise=lerp(.44,1.26,io((t-2.85)/.8)); rise=lerp(rise,1.50,io((t-6.9)/.7)); rise=lerp(rise,1.96,io((t-10.45)/.65)); rise=lerp(rise,.44,io((t-25.3)/.6)) if t>24 else rise; 
        jig=.006*math.sin(t*60)*max(sm((t-2.85)/.1)*(1-sm((t-3.6)/.1)),sm((t-6.9)/.1)*(1-sm((t-7.6)/.1)),sm((t-10.45)/.1)*(1-sm((t-11.0)/.1)))
        SL.location=(0,-.02,(rise-.30+jig)*A); SL.scale=(max(.001,A),)*3; SL.rotation_euler=(PI/2+.02,0,0); hide(SL,A<.02)
        if A>=.02:
            RW[0][1].data.body=cnt(t,3.6,.8,1600) if 3<t<5 else '1,600'; RW[1][1].data.body='-'+(cnt(t,7.6,.7,900) if 7<t<9 else cnt(t,19.4,.6,740,v0=900) if 19.4<t<21 else '740' if 20.9<t<25.2 else '900')
            for k,(g,n) in enumerate(RW): a=(2.95,7.05,10.6)[k]; v=back((t-a-.25)/.4,1.5); v=v if t<24 else (0 if t>25.9 else 1); g.scale=(max(.001,v),)*3; hide(g,v<.02)
            n2=RW[2][1]; n2.data.body='700' if t<19.4 else cnt(t,19.4,.6,860,v0=700) if t<21 else '860'
            hide(mk,not(11.42<t<19.3))
        # stamp : waits beside at the start, slams at 11.35
        rest=(.0,-.60,2.62); 
        if t<3: z=lerp(1.86,4.8,ei((t-2.3)/.6)); w=1
        elif t<20: u=ei((t-10.95)/.42); w=1 if 10.6<t<13.3 else 0; z=lerp(4.2,1.22,u); z=z+1.9*io((t-11.75)/.6)
        else: w=io((t-26.0)/.01); z=lerp(4.8,1.86,eo((t-26.0)/1.0))
        if t<3 or t>20: ST.location=(0,-.10,z+.04*math.sin(t*1.6)); ST.rotation_euler=(rad(8),0,.15*math.sin(t*.9)) if t<3 else (rad(8),0,.15*math.sin((t-28)*.9))
        else: ST.location=(-.30,-.10-.95*(1-0),0); ST.rotation_euler=(PI/2,0,0); ST.location=(-.30,-.12-(z-1.22)*.9,1.96-.30-.80+.02); 
        ST.scale=(1.0,)*3 if w else (.001,)*3; hide(ST,not w)
        if 11.35<t<12.2: SL.location.y+=.05*damp(t,11.37,22,5)
        # the tax passes through you
        B=back((t-13.65)/.6,1.1)*(1-io((t-16.85)/.5))
        for k,(g,x) in enumerate(ND): u=back((t-13.65-.12*k)/.5,1.3)*(1-io((t-16.85)/.45)); g.location=(x,-.1,0); g.scale=(max(.001,u),)*3; hide(g,u<.02)
        for k,o in enumerate(CN):
            u=(t-14.1-.20*k)/1.7; on=0<u<1 and B>.02; x=lerp(1.12,-1.12,cl(u)); v=cl(u)*2%1.0 if u<1 else 0; o.location=(x,-.45,1.0+.85*math.sin(PI*v)); o.rotation_euler=(PI/2,0,t*4+k); s_=min(1,cl(u)*8,(1-cl(u))*8); o.scale=(max(.001,s_),)*3; o.hide_render=not on
        # lost invoice, then the binder
        u=back((t-17.6)/.5,1.3); fly=ei((t-18.65)/.8); ret=io((t-21.55)/.7)
        if t<21.2: IV.location=(.84+2.6*fly,-.95+.4*math.sin(fly*5),1.0+2.4*fly+.03*math.sin(t*2)); IV.rotation_euler=(PI/2+1.3*fly,1.6*fly,rad(-6)-2.2*fly); IV.scale=(max(.001,u),)*3; hide(IV,t<17.55 or fly>.98)
        else: w=1-io((t-25.2)/.4); IV.location=(lerp(2.6,0,ret),lerp(-1.4,-.12,ret),lerp(3.2,1.02,ret)+.7*math.sin(PI*ret)); IV.rotation_euler=(PI/2-.04,lerp(.8,0,ret),lerp(-1.2,rad(3),ret)); IV.scale=(max(.001,w),)*3; hide(IV,t<21.5 or w<.02)
        u=back((t-21.1)/.55,1.1)*(1-io((t-25.2)/.45)); BN.scale=(max(.001,u),)*3; BN.location=(0,0,0); hide(BN,u<.02)
        u=back((t-23.3)/.5,1.8)*(1-sm((t-25.0)/.25)); ck.location=(.84,-.55,1.78); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
