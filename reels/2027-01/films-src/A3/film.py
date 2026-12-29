from kit import *
NAME='شو في جوا كشف البنك'; NF=840; BG=0; NOTE=True
LAB={'cv':('كشف البنك','#EAF4F2',900,'c'),'hb':('البنك','#EAF4F2',700,'c'),'hk':('دفترك','#EAF4F2',700,'c'),'r0':('قبض','#0B3B50',600),'r1':('إيجار','#0B3B50',600),'r2':('كهربا','#0B3B50',600),'r3':('مورد','#0B3B50',600),'ch':('شيك','#0B3B50',600),'cm':('عمولة','#0B3B50',700),'jd':('دينار','#cfe3e6',420,'c')}
CAP=[('شو في جوّا','كشف البنك؟','g',0,3.1),('البنك بيقول','8,200 دينار','g',3.7,6.5),('دفترك بيقول','7,500 دينار','a',6.8,9.6),('مين','الصح؟','a',9.8,11.05),('شيك 800 دينار','لسا ما انصرف','a',11.25,14.5),('عمولة 100 دينار','إنت ما سجّلتها','a',14.75,18.7),('الاثنين','7,400 دينار','g',18.95,22.2),('طابقهم','كل شهر','g',22.5,26.2),('شو في جوّا','كشف البنك؟','g',26.45,28)]
VO=[[327,.35,.93,2.85,.1],[327,3.9,3.25,5.75,.1],[327,6.9,5.9,8.65,.1],[327,9.9,8.85,9.75,.1],[327,11.3,9.85,12.45,.1],[327,14.8,12.6,16.2,.1],[327,19.0,16.25,19.15,.1],[327,22.6,19.22,22.16,.1]]
MUS=dict(style='future',bpm=102,root=54,mode='min',prog=[0,5,2,6],seed=53,sec=[(0,3.1,'intro'),(3.1,9.7,'soft'),(9.7,11.2,'break'),(11.2,18.9,'full'),(18.9,22.4,'drop'),(22.4,26.3,'full'),(26.3,28,'end')])
FX=[(3.05,'whoosh',1,.8),(3.35,'slide'),(4.9,'count',1,.9),(8.0,'count',1,.9),(10.0,'bell',.7),(11.4,'pop'),(13.0,'tick'),(13.35,'tick'),(13.7,'tick'),(14.9,'pop'),(17.3,'thud',.7),(19.3,'whoosh',1,.7),(20.0,'stamp'),(20.3,'count',1,.8),(21.2,'ding'),(22.7,'slide'),(23.3,'shine'),(26.2,'whoosh',.9,.8)]
FOG=[(11.2,18.6,.9)]
ZC=1.95; YR=[.70,.36,.02,-.32]; YU=-.68
KEYS=[(0,0,-.3,ZC,-24,8,12.4),(2.8,0,-.3,ZC,-15,9,11.8),(4.3,.62,0,ZC-.10,-14,8,11.2),(6.3,.62,0,ZC-.10,-6,8,10.8),(7.4,-.62,0,ZC-.10,14,8,11.2),(9.2,-.62,0,ZC-.10,7,8,10.8),(10.3,0,0,ZC,0,10,14.4),(11.0,0,0,ZC,-3,10,14.2),(12.3,-.60,-.3,ZC-.16,16,9,9.9),(14.3,-.60,-.3,ZC-.16,9,9,9.5),(15.6,.60,-.3,ZC-.16,-16,9,9.9),(18.4,.60,-.3,ZC-.16,-8,9,9.5),(19.7,0,0,ZC-.15,3,9,13.8),(22.0,0,0,ZC-.15,-4,9,13.2),(24.0,0,0,ZC-.05,9,10,12.6),(25.9,0,0,ZC-.05,2,10,12.2),(28,0,-.3,ZC,-24,8,12.4)]
def build():
    lights(2.1); cy(2.3,.12,(0,0,.38),'pet',None,.03,96); cy(2.315,.04,(0,0,.375),'glg',None,.008,96)
    S=[]
    for i,(lab,mm) in enumerate((('hb','glg'),('hk','gla'))):
        g=grp(None,True); bx((1.16,2.72,.05),(0,0,-.03),'glass',g,.01); [bx((1.24,.06,.12),(0,y,-.02),'sil',g,.02) for y in(-1.37,1.37)]; [bx((.06,2.76,.12),(x,0,-.02),'sil',g,.02) for x in(-.60,.60)]
        q=grp(g); q.location=(0,1.10,.04); poly(rect(1.06,.40,.08),.07,.016,'pet',0,q); lbl(lab,.27,-.10,0,.042,q,1.,'c')
        if i==0: b=building(q,'silw','emr'); b.scale=(.36,)*3; b.location=(.36,0,.04)
        else: poly(rect(.24,.29,.03),.05,.01,'amb',.05,q).location.x=.38; bx((.012,.29,.06),(.31,0,.05),'silw',q,.002)
        for k,(a,v) in enumerate((('r0','1,500'),('r1','450'),('r2','90'),('r3','620'))): p=grp(g); p.location=(0,YR[k],.04); poly(rect(1.02,.27,.06),.05,.012,'silw',0,p); lbl(a,.185,.44,0,.031,p,.9); number(p,'nk',-.42,0,.17,'LEFT',.031,.008,v)
        t_=grp(g); t_.location=(0,-1.08,.05); poly(rect(1.08,.44,.08),.08,.018,'pet',0,t_); n=number(t_,'ng' if i==0 else 'na',.02,.02,.31,'CENTER',.05,.016,'8,200' if i==0 else '7,500'); S.append((g,t_,n))
    BM=[beam('glg',.012) for _ in range(4)]
    CQ=grp(None,True); poly(rect(1.02,.30,.06),.06,.014,'amb',0,CQ); lbl('ch',.20,.44,0,.036,CQ,.9); number(CQ,'npt',-.42,0,.19,'LEFT',.036,.01,'800'); CO=grp(None,True); poly(rect(1.02,.30,.06),.06,.014,'amb',0,CO); lbl('cm',.20,.44,0,.036,CO,.9); number(CO,'npt',-.42,0,.19,'LEFT',.036,.01,'100')
    gp=[]
    for i in range(2): g=grp(None,True); [bx((.10,.018,.02),(-.45+.18*k,y,0),'gla',g,.002) for k in range(6) for y in(-.14,.14)]; [bx((.018,.10,.02),(x,0,0),'gla',g,.002) for x in(-.51,.51)]; gp.append(g)
    CV=grp(None,True); poly(rect(1.62,2.92,.12),.12,.03,'pet',0,CV); poly(rect(1.66,2.96,.14),.05,.012,'glg',-.05,CV); b=building(CV,'silw','emr'); b.scale=(1.35,)*3; b.location=(0,.42,.06); lbl('cv',.36,0,-.55,.065,CV,1.,'c'); [bx((w,.05,.02),(0,-.90-.14*k,.066),'emd',CV,.004) for k,w in enumerate((.90,.62,.76))]
    ck=grp(None,True); check(ck,.42); q_=[]
    clk=grp(None,True); cy(.19,.06,(0,0,0),'silw',clk,.014,40); hnd=grp(clk); bx((.022,.13,.02),(0,.055,.04),'npt',hnd,.004); bx((.09,.022,.02),(.035,0,.04),'npt',clk,.004)
    dust(110,17)
    def apply(t):
        op=back((t-3.2)/.9,.9)*(1-io((t-25.9)/.8)); mg=io((t-22.6)/.8)*(1-sm((t-25.9)/.1)*0); 
        P=[]
        for i,(g,t_,n) in enumerate(S):
            s_=1 if i==0 else -1; x=s_*lerp(0,.70,op)*(1-.94*mg*(1 if t<26.7 else 1)); y=lerp(.0,.0,op)+(.10+.22*i)*(1-op)+(.18*i)*mg; g.location=(x,y,ZC+.012*math.sin(t*1.5+i)); g.rotation_euler=(PI/2,0,-s_*rad(12)*op*(1-mg)); P.append(g)
            e=back((t-(4.7 if i==0 else 7.8))/.4,1.5) if t<20 else 1; t_.scale=(1,)*3
        a=20.25; S[0][2].data.body=cnt(t,4.85,.9,8200) if t<9 else cnt(t,a,.8,7400,v0=8200) if t<27 else '8,200'; S[1][2].data.body='?' if 0 else (cnt(t,7.95,.9,7500) if t<15 else cnt(t,a,.8,7400,v0=7500) if t<27 else '7,500')
        S[0][2].hide_render=t<4.8 or t>26.9; S[1][2].hide_render=t<7.9 or t>26.9
        # matched rows light up with lines
        for k,b in enumerate(BM):
            u=eo((t-10.1-.12*k)/.45)*(1-sm((t-22.5)/.3)); hide(b,u<.02 or (11.5<t<19.0 and False)); aim(b,(P[0].location.x-.55,-.02,ZC+YR[k]),(P[1].location.x+.55,-.02,ZC+YR[k]),u)
        fl=io((t-19.25)/.8); 
        def slot(i,zz): g=P[i]; s_=1 if i==0 else -1; return V((g.location.x,g.location.y-.09,ZC+zz))
        A,B=slot(1,YU),slot(0,YU); arc=math.sin(PI*fl)
        vis=(3.6<t<26.4); u=back((t-7.6)/.5,1.4) if t<9 else 1; pul=1+.05*math.sin(t*7)*sm((t-11.3)/.3)*(1-sm((t-14.4)/.3)); CQ.location=A.lerp(B,fl)+V((0,-.75*arc,.18*arc)); CQ.rotation_euler=(PI/2,0,lerp(rad(12),-rad(12),fl)*op*(1-mg)); CQ.scale=(max(.001,u*pul*(1-sm((t-25.7)/.3))),)*3; hide(CQ,t<7.55 or t>26.1)
        u=back((t-4.6)/.5,1.4) if t<6 else 1; pul=1+.05*math.sin(t*7)*sm((t-14.8)/.3)*(1-sm((t-18.6)/.3)); CO.location=B.lerp(A,fl)+V((0,-.35*arc,-.22*arc)); CO.rotation_euler=(PI/2,0,lerp(-rad(12),rad(12),fl)*op*(1-mg)); CO.scale=(max(.001,u*pul*(1-sm((t-25.7)/.3))),)*3; hide(CO,t<4.55 or t>26.1 or (t>23.3))
        for i,g in enumerate(gp): # empty dashed places on the other side
            t0=(15.9,12.0)[i]; q=slot(1,YU) if i==0 else slot(0,YU); q=slot(1,YU-.0) if i==0 else q; g.location=q+V((0,.05,0)); g.rotation_euler=(PI/2,0,(rad(12) if i==0 else -rad(12))*op); g.scale=(.98,)*3; hide(g,True)
        cu=back((t-13.0)/.4,1.8)*(1-sm((t-14.5)/.3)); clk.location=A+V((.56,-.12,.22)); clk.scale=(max(.001,cu),)*3; hnd.rotation_euler=(0,0,-t*2.6); hide(clk,cu<.01)
        u=ei((t-2.95)/.75); v=eo((t-26.05)/.95); z=5.2*u if t<15 else 5.2*(1-v); CV.location=(0,-.16,ZC+z); CV.rotation_euler=(PI/2+.25*min(1,z/3),0,.03*math.sin(t*1.7)*(z<.1)); hide(CV,z>5.1)
        u=back((t-23.2)/.5,1.8)*(1-sm((t-25.7)/.3)); ck.location=(.52,-.30,ZC+1.30); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
