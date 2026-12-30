from kit import *
NAME='شو في جوا الصندوق'; NF=810; BG=1; NOTE=True
LAB={'sn':('الصندوق','#EAF4F2',800,'c'),'l0':('لازم','#EAF4F2',500,'c'),'l1':('الفعلي','#EAF4F2',600,'c'),'td':('اليوم','#0B3B50',600,'c'),'mo':('بعد شهر','#0B3B50',800,'c'),'q':('؟','#FFC257',400,'c'),'wh':('باقي للزبون','#0B3B50',1100,'c')}
CAP=[('شو في جوّا','الصندوق؟','g',0,2.7),('بدينا اليوم بـ','200 دينار','g',3.0,4.85),('بعنا كاش','900 دينار','g',5.05,7.1),('دفعنا مصاريف','150 دينار','a',7.3,9.45),('لازم يكون فيه','950 دينار','g',9.7,12.0),('عدّينا','920 دينار!','a',12.2,14.0),('وين','الـ30 دينار؟','a',14.2,16.5),('اليوم بتعرف السبب','بعد شهر لأ','a',16.8,20.9),('عدّ الصندوق','كل يوم','g',21.2,24.9),('شو في جوّا','الصندوق؟','g',25.1,27)]
VO=[[342,.35,.9,2.61,.14],[342,3,2.61,4.7,.14],[342,5.05,4.7,5.85,.14],[342,6.09,5.85,6.73,.14],[342,7.3,6.73,8.08,.14],[342,8.56,8.08,9.2,.14],[342,9.65,9.2,10.64,.14],[342,10.96,10.64,11.94,.14],[342,12.2,11.94,12.89,.14],[342,12.99,12.89,14.23,.14],[342,14.25,14.23,15.46,.14],[342,16.8,15.46,16.3,.14],[342,17.52,16.3,17.58,.14],[342,18.75,17.58,18.55,.14],[342,19.62,18.55,19.84,.14],[342,21.2,19.84,21.14,.14],[342,22.35,21.14,22,.14]]
MUS=dict(style='maqsum',bpm=106,root=55,mode='maj',prog=[0,5,3,4],seed=157,sec=[(0,2.8,'intro'),(2.8,9.6,'full'),(9.6,12.1,'soft'),(12.1,16.6,'break'),(16.6,21,'soft'),(21,25,'drop'),(25,27,'end')])
FX=[(2.75,'click'),(2.85,'bell',.9),(2.95,'slide'),(3.4,'notes',.7),(5.2,'notes',1),(5.6,'notes',.9),(6.0,'notes',.8),(5.4,'count',1,1.0),(7.5,'whoosh',.8,.5),(7.7,'count',.9,.7),(9.8,'ding'),(10.9,'motor',.6,.6),(12.0,'whoosh',.8,.6)]+[(12.35+.09*k,'coins',.35,.3) for k in range(9)]+[(13.6,'bell',.7),(14.5,'pop'),(17.0,'slide'),(18.0,'ding',.7),(18.9,'whoosh',.8,.7),(19.6,'boom',.6),(21.1,'whoosh',.8,.6),(22.0,'tick'),(22.4,'tick'),(22.8,'tick'),(23.3,'ding'),(25.0,'motor',.7,.7),(25.7,'thud',.7)]
KEYS=[(0,0,0,1.00,-26,15,10.2),(2.6,0,0,1.00,-16,15,9.6),(3.9,0,-.5,.95,-6,25,10.6),(4.8,0,-.5,.95,-3,25,10.4),(6.4,0,-.5,1.10,10,25,11.6),(9.2,0,-.5,1.10,15,24,11.2),(10.6,0,0,1.30,2,10,10.8),(11.9,0,0,1.30,-2,10,10.5),(13.2,0,-.8,1.10,-8,11,12.0),(14.0,0,-.8,1.10,-6,11,11.8),(15.4,-.45,-.8,1.20,8,10,9.8),(16.4,-.45,-.8,1.20,11,10,9.6),(18.0,-.1,-.8,1.15,3,10,12.0),(20.7,-.1,-.8,1.15,-4,10,11.6),(22.4,0,-.3,1.00,-14,16,11.4),(24.7,0,-.3,1.00,-20,16,11.0),(27,0,0,1.00,-26,15,10.2)]
def build():
    lights(1.9); cy(2.3,.12,(0,0,-.07),'pet',None,.03,96); cy(2.315,.04,(0,0,-.075),'glg',None,.008,96)
    CR=grp(None); W=2.0; bx((W,1.42,.10),(0,.05,.09),'dark',CR,.03); bx((W,.10,.62),(0,.70,.42),'pet3',CR,.02); [bx((.10,1.40,.62),(x,.05,.42),'pet3',CR,.02) for x in(-.95,.95)]; bx((W,1.42,.10),(0,.05,.77),'pet3',CR,.03)
    # sloped key deck and the display
    sd=grp(CR,True); sd.rotation_euler=(PI/2,0,PI/2); o=poly(rnd_poly([(-.55,.80),(.72,.80),(.72,1.50),(.42,1.50),(-.50,.98)],.05),1.84,.03,'emd',0,sd); 
    kd=grp(CR); kd.location=(0,-.07,1.27); ang=math.atan2(.52,.92); kd.rotation_euler=(ang,0,0); KY=[]
    for a in range(4):
        for b in range(6): KY.append((bx((.20,.155,.08),(-.65+.26*b,-.36+.215*a,.03),'amb' if b==5 and a<2 else 'silw' if b<4 else 'emr',kd,.025),a,b))
    ds=grp(CR,True); ds.location=(0,.42,1.86); poly(rect(1.70,.62,.12),.24,.03,'dark',0,ds); poly(rect(1.52,.46,.08),.02,.004,'pet',.125,ds); poly(rect(1.74,.66,.135),.05,.010,'glg',.05,ds); cy(.07,.20,(0,-.38,0),'sil',ds,.01,24,'y'); nd=number(ds,'ng',.60,0,.36,'RIGHT',.14,.012,'200')
    DR=grp(CR); bx((1.78,.07,.54),(0,-.66,.42),'silw',DR,.03); bx((.50,.05,.06),(0,-.72,.42),'ambf',DR,.02); lb=grp(DR,True); lb.location=(0,-.700,.57); poly(rect(.80,.22,.07),.03,.006,'pet',0,lb); lbl('sn',.16,0,0,.016,lb,1.,'c'); bx((1.70,1.30,.04),(0,0,.19),'pet2',DR,.008); [bx((.03,1.28,.30),(x,0,.34),'pet2',DR,.006) for x in(-.84,-.42,0,.42,.84)]; bx((1.70,.03,.24),(0,-.24,.32),'pet2',DR,.006)
    BN=[]
    for k in range(11): g=grp(None); bundle(g).rotation_euler=(PI/2,0,PI/2); g.scale=(.60,.60,.60); BN.append(g)
    CO=[cy(.10,.035,(-.63+.42*(k%4)+.02*(k//4),-.45+.03*(k%3),.24+.035*(k//4)),'ambf' if k%2 else 'sil',DR,.006,28) for k in range(16)]
    # two columns : what should be there, what is there
    CL=[]
    for x,l,n,m,mt in((.62,'l0',10,'950','emr'),(-.62,'l1',9,'920','silw')):
        g=grp(None); cy(.50,.08,(0,0,.04),'pet3',g,.02,64); D=[cy(.40,.125,(0,0,.15+.135*k),mt,g,.022,56) for k in range(n)]; p=grp(g,True); p.location=(0,-.52,.20); poly(rect(.94,.52,.10),.07,.016,'pet',0,p); lbl(l,.155,0,.13,.035,p,1.,'c'); number(p,'ng' if n==10 else 'na',0,-.09,.24,'CENTER',.035,.010,m); CL.append((g,x,D))
    gh=grp(None); [tube([(.40*math.cos(2*PI*k/48),.40*math.sin(2*PI*k/48),z) for k in range(48)],.012,'gla',gh,True) for z in(-.06,.06)]; [cy(.010,.12,(.40*math.cos(2*PI*k/10),.40*math.sin(2*PI*k/10),0),'gla',gh,.001,8) for k in range(10)]
    t3=grp(None,True); poly(rect(.70,.34,.10),.06,.014,'amb',0,t3); number(t3,'npt',0,0,.25,'CENTER',.03,.010,'30'); q=grp(None,True); lbl('q',.80,0,0,.03,q,1.,'c')
    tw=grp(None,True); poly(rect(1.24,.36,.10),.06,.014,'silw',0,tw); lbl('wh',.20,0,0,.033,tw,.9,'c')
    CA=grp(None,True); poly(rect(1.02,1.02,.10),.07,.016,'silw',0,CA); bx((1.02,.24,.08),(0,.40,.005),'emd',CA,.02); [cy(.03,.12,(x,.52,.02),'sil',CA,.006,16,'y') for x in(-.3,.3)]; ct=[grp(CA),grp(CA)]; lbl('td',.22,0,.40,.05,ct[0],1.,'c') if 0 else None; DS=[bx((.105,.105,.03),(.39-.13*(k%7),.17-.14*(k//7),.045),'sil',CA,.008) for k in range(30)]; DG=[bx((.107,.107,.034),(.39-.13*(k%7),.17-.14*(k//7),.045),'amb',CA,.008) for k in range(30)]
    ck=grp(None,True); check(ck,.33); dust(110,109)
    def apply(t):
        A=1-io((t-11.9)/.6)+(io((t-21.0)/.7) if t>20.9 else 0); CR.scale=(max(.001,A),)*3; CR.location=(0,.0,0); hide(CR,A<.02)
        op=back((t-2.9)/.55,.9)*(1-io((t-10.0)/.6)) if t<20 else back((t-21.7)/.55,.9)*(1-io((t-24.9)/.7)); DR.location=(0,-1.02*op,0)
        nd.data.body='0' if t<3.35 and t>=2.9 else '200' if t<5.35 else cnt(t,5.35,1.0,1100,v0=200) if t<7.6 else cnt(t,7.6,.6,950,v0=1100) if t<20 else '950' if t<25 else ('950' if t<25.4 else '200')
        if t<2.9: nd.data.body='200'
        nd.scale=(1+.10*math.sin(PI*cl((t-9.8)/.5)),)*2+(1,)
        for o,a,b in KY: ph=(a*7+b*3)%9; o.location.z=.03-.035*max(0,math.sin(PI*cl((t-(2.55+.02*ph))/.18))) if t<4 else .03-.035*max(0,math.sin(PI*(((t*2.4+ph/9)%1.0)/.25))) if 5.2<t<8.6 and ((t*2.4+ph/9)%1.0)<.25 else .03
        slots=[(-.63,.28,.30),(-.21,.28,.30),(.21,.28,.30),(.63,.28,.30)]
        for k,g in enumerate(BN):
            s0=slots[k%4]; L=k//4; dst=(s0[0],s0[1]-1.02*op,s0[2]+.075*L)
            if k<2: u=1; a=0; src=dst
            else: a=5.2+.13*(k-2); u=io((t-a)/.55); src=((2.4 if k%2 else -2.4),-1.6,2.6)
            p=[lerp(s_,d_,u) for s_,d_ in zip(src,dst)]; p[2]+=.5*math.sin(PI*u)*(k>1); out=0
            if k in(9,10): out=io((t-7.5-.12*(k-9))/.6); p=[lerp(a_,b_,out) for a_,b_ in zip(p,(2.6,-2.2,2.2))]; p[2]+=.4*math.sin(PI*out)
            vis=(k<2 or t>a) and out<.99 and A>.02 and not(t>20.9 and k in(9,10)); w=A if t<20 or t>20.9 else 0; 
            if k>1 and t>25.3: w=0
            g.location=[q_*1 for q_ in p]; g.rotation_euler=(.6*math.sin(PI*u)*(k>1),0,.8*math.sin(PI*u)*(k>1)); g.scale=(max(.001,.60*w),)*3; hide(g,not vis or w<.02 or op<.01)
        # columns
        for i,(g,x,D) in enumerate(CL):
            u=back((t-(12.05+.12*i))/.55,1.1)*(1-io((t-20.85)/.5)); g.location=(x,-.95,0); g.scale=(max(.001,cl(u)),)*3; hide(g,u<.02)
            if u>=.02:
                for k,o in enumerate(D): v=ei((t-12.25-.09*k-.05*i)/.3); o.location.z=lerp(2.6,.15+.135*k,v); o.hide_render=t<12.25+.09*k-.05*i
        u=back((t-13.5)/.45,1.8)*(1-io((t-20.85)/.4)); gz=.15+.135*9; gh.location=(-.62,-.95,gz+.03*math.sin(t*3)); gh.scale=(max(.001,u),)*3; hide(gh,u<.01)
        u=back((t-14.4)/.45,1.8)*(1-sm((t-16.55)/.25)); t3.location=(-.62,-1.42,gz+.02); t3.scale=(max(.001,u*(1+.05*math.sin(t*7))),)*3; hide(t3,u<.01)
        u=(back((t-14.6)/.45,1.8)*(1-sm((t-17.7)/.25))+back((t-19.3)/.45,1.8)*(1-sm((t-20.8)/.25))); q.location=(-.62,-.95,gz+.62+.04*math.sin(t*2)); q.scale=(max(.001,u),)*3; hide(q,u<.01)
        u=back((t-17.9)/.45,1.8)*(1-sm((t-19.15)/.25)); tw.location=(-.62,-1.2,gz+.46); tw.scale=(max(.001,u),)*3; hide(tw,u<.01)
        u=back((t-16.95)/.55,1.3)*(1-io((t-20.85)/.45)); CA.location=(.62,-1.55,1.18+.02*math.sin(t*1.7)); CA.scale=(max(.001,u),)*3; CA.rotation_euler=(PI/2,0,rad(-5)); hide(CA,u<.01)
        if u>.01: n=1 if t<18.8 else int(lerp(1,30,sm((t-18.9)/.9))); [(setattr(a,'hide_render',k<n),setattr(b,'hide_render',k>=n)) for k,(a,b) in enumerate(zip(DS,DG))]
        u=back((t-23.2)/.5,1.8)*(1-sm((t-24.7)/.25)); ck.location=(1.0,-.55,2.22); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
