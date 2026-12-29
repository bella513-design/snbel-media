from kit import *
NAME='ليش النظام الجديد ما حل المشكلة'; NF=795; BG=2; NOTE=False
LAB={'sy':('النظام','#EAF4F2',700,'c'),'a0':('مين بيعمل شو؟','#0B3B50',1300),'a1':('إيمتى؟','#0B3B50',900),'a2':('مين بيوافق؟','#0B3B50',1200)}
CAP=[('اشتريت نظام جديد','والمشكلة مكانها؟','a',0,3.9),('لأنه النظام','ما بيخترع طريقة شغل','w',4.1,7.0),('بتدخّل فوضى','بتطلع فوضى','a',7.2,9.6),('بس','أسرع!','a',9.7,10.9),('قبل أي نظام','3 أسئلة','g',11.1,13.55),('السؤال الأول','مين بيعمل شو؟','g',13.8,15.35),('السؤال الثاني','إيمتى؟','g',15.5,16.75),('السؤال الثالث','مين بيوافق؟','g',16.9,18.35),('رتّب الطريق','أول','g',18.55,20.45),('وبعدين','شغّل المكنة','g',20.65,25.0),('اشتريت نظام جديد','والمشكلة مكانها؟','a',25.2,26.5)]
VO=[[329,.35,0,3.4,.1],[329,4.1,3.6,6.25,.1],[329,7.2,6.35,9.75,.1],[329,11.1,10.0,12.15,.1],[329,13.8,12.4,13.65,.1],[329,15.5,13.78,14.65,.1],[329,16.9,14.75,15.7,.1],[329,18.5,16.0,17.4,.1],[329,20.6,17.45,19.36,.1]]
MUS=dict(style='afro',bpm=108,root=53,mode='min',prog=[0,3,5,4],seed=71,sec=[(0,1,'intro'),(1,9.6,'full'),(9.6,11,'break'),(11,18.4,'soft'),(18.4,20.6,'dark'),(20.6,25,'drop'),(25,26.5,'end')])
FX=[(1.0,'motor',.7,1.2),(1.6,'pop',.5),(2.2,'pop',.5),(2.8,'pop',.5),(3.4,'pop',.5),(7.3,'thud',.6),(8.5,'pop',.6),(9.7,'rise',.9,.9),(10.75,'boom',.9),(11.3,'bell',.6),(13.8,'slide'),(14.1,'pop'),(15.5,'slide'),(15.7,'tick'),(16.0,'tick'),(16.9,'slide'),(17.3,'ding'),(18.5,'whoosh',.9,.6),(20.7,'click',1.2),(20.8,'motor',.9,1.2),(21.6,'ding',.7),(22.4,'ding',.6),(23.2,'ding',.5),(24.0,'shine')]
KEYS=[(0,0,-.8,1.42,-20,15,13.6),(2.6,0,-.8,1.42,-13,16,13.2),(5.2,0,-.5,1.40,-4,12,10.9),(6.9,0,-.5,1.40,3,12,10.6),(8.2,0,-1.1,1.45,16,19,13.8),(10.6,0,-1.1,1.45,22,19,13.2),(12.2,0,-.8,1.40,4,12,13.6),(14.4,0,-1.2,1.42,-7,9,12.6),(17.9,0,-1.2,1.42,6,9,12.2),(19.6,0,-.8,1.62,-6,13,14.2),(21.4,0,-1.1,1.42,-16,17,13.6),(24.4,0,-1.1,1.42,-24,17,13.0),(26.5,0,-.8,1.42,-20,15,13.6)]
FOG=[(1.1,10.9,.9),(18.6,25.0,.9)]
W_=((1.0,10.35),(18.75,24.5))
def build():
    lights(1.8); cy(2.55,.12,(0,.15,-.07),'pet',None,.03,96); cy(2.565,.04,(0,.15,-.075),'glg',None,.008,96)
    MC=grp(None); bx((1.75,1.10,1.55),(0,.35,.98),'pet3',MC,.14); bx((1.86,1.20,.16),(0,.35,.16),'dark',MC,.05); bx((1.50,.92,.12),(0,.35,1.80),'sil',MC,.04)
    lathe([(.20,1.78),(.24,1.92),(.34,2.05),(.70,2.42),(.76,2.44),(.77,2.50),(.72,2.50),(.66,2.44),(.30,2.05),(.18,1.90)],'sil',MC,64,1).location=(0,.35,0)
    F=grp(MC,True); F.location=(0,-.205,1.12); [bx((.90,.40,.10),(0,-.66,.0),'blk',F,.03)]; poly(rect(1.02,.52,.09),.08,.02,'sil',-.02,F,[rect(.88,.38,.05)]).location.y=-.66
    cy(.36,.05,(.40,.10,.0),'blk',F,.01,64); cy(.40,.04,(.40,.10,-.005),'sil',F,.01,64); GR=[]
    def gear(r,n,m): return poly([((r*(1.0 if (k%4 in(1,2)) else .80))*math.cos(2*PI*k/(4*n)),(r*(1.0 if (k%4 in(1,2)) else .80))*math.sin(2*PI*k/(4*n))) for k in range(4*n)],.05,.008,m,0,None)
    for x,y,r,n,m in((.31,.17,.17,9,'ambf'),(.52,.02,.14,8,'sil')): g=gear(r,n,m); g.parent=F; g.location=(x,y,.05); GR.append(g)
    q=grp(F); q.location=(-.38,.30,.02); poly(rect(.76,.30,.08),.06,.014,'pet',0,q); lbl('sy',.23,0,0,.034,q,1.,'c'); LG=[]
    for i,m in enumerate(('gla','glg')): o=cy(.07,.05,(-.62,-.06,.03),m,F,.012,32); LG.append(o)
    bt=cy(.13,.08,(-.24,-.06,.03),'emr',F,.02,40); cy(.17,.04,(-.24,-.06,.01),'sil',F,.01,40); [bx((.05,.10,.03),(-.62+.08*k,-.24,.02),'emd',F,.006) for k in range(6)]
    BL=grp(None); bx((.92,2.75,.10),(0,-1.60,.42),'blk',BL,.04); [bx((.07,2.80,.18),(x,-1.60,.44),'sil',BL,.02) for x in(-.50,.50)]; [bx((.07,.07,.42),(x,y,.20),'sil',BL,.01) for x in(-.46,.46) for y in(-1.0,-2.6)]; ST=[bx((.84,.035,.012),(0,0,.475),'pet2',BL,.002) for _ in range(9)]
    random.seed(3)
    def shape(k):
        g=grp(None); m=['amb','emd','silw','ambf','emr','pet3','sil','amb'][k%8]
        if k%4==0: poly(rnd_poly([(-.24,-.17),(.24,-.17),(.24,.17),(.04,.17),(0,.22),(-.21,.22),(-.24,.18)],.03),.09,.014,m,0,g)
        elif k%4==1: bx((.28,.28,.28),(0,0,0),m,g,.04)
        elif k%4==2: tube([(.17*math.cos(2*PI*j/24),.17*math.sin(2*PI*j/24),0) for j in range(24)],.055,m,g,True)
        else: cy(.17,.08,(0,0,0),m,g,.015,40)
        return g
    IC=[shape(k) for k in range(7)]; OC=[shape(k+1) for k in range(9)]
    def neat(k,c):
        g=grp(None); bx((.40,.40,.34),(0,0,0),'emr' if k%2==0 else 'silw',g,.035); bx((.09,.41,.35),(0,0,0),'silw' if k%2==0 else 'emd',g,.006)
        if c: q=grp(g,True); q.location=(0,-.21,0); check(q,.13)
        return g
    IN=[neat(k,False) for k in range(7)]; ON=[neat(k,True) for k in range(6)]
    QP=[]
    for k in range(3):
        g=grp(None,True); poly(rect(2.36,.66,.15),.11,.022,'silw',0,g); bx((.08,.66,.115),(1.12,0,0),['emr','amb','pet3'][k],g,.02); lbl(f'a{k}',.34,.60,0,.06,g,.9); ic=grp(g); ic.location=(.84,0,.06)
        if k==0: person(ic,'emr',.60)
        elif k==1: cy(.21,.07,(0,0,.03),'ambf',ic,.014,48); cy(.175,.02,(0,0,.075),'silw',ic,.004,48); bx((.022,.13,.02),(0,.055,.095),'npt',ic,.003); bx((.10,.022,.02),(.04,0,.095),'npt',ic,.003)
        else: check(ic,.22)
        QP.append(g)
    dust(110,37); rnd=lambda a,b:(math.sin(a*127.1+b*311.7)*43758.5453)%1.0
    def flow(L,P,T,w,rate,t,vf):
        for k,o in enumerate(L):
            ph=rate(t); c=math.floor((ph-k*T/len(L))/T); p0=c*T+k*T/len(L); u=(ph-p0)/T; ok=rate(w[0])<=p0<=rate(w[1]); 
            if ok: vf(o,u,k,c)
            hide(o,not ok)
    def apply(t):
        ra=lambda q:q+1.1*max(0,min(q,10.35)-9.6); on1=sm((t-1.0)/.4)*(1-sm((t-10.65)/.25)); on2=sm((t-20.75)/.35)*(1-sm((t-25.1)/.5)); on=max(on1,on2)
        sk=on1*(1+1.4*sm((t-9.6)/.3)); MC.location=(.016*sk*math.sin(t*41),.012*sk*math.sin(t*37+1),.010*abs(math.sin(t*29))*sk+.006*on2*math.sin(t*20)); MC.rotation_euler=(0,.012*sk*math.sin(t*23),0)
        spin=3.2*min(t,10.7)+4*max(0,min(t,10.7)-9.6)+3.0*max(0,t-20.75)*(1)
        if t>25.3: spin=3.2*10.7+4*1.1+3.0*4.55
        GR[0].rotation_euler=(0,0,spin*(1 if t>1 else 1)); GR[1].rotation_euler=(0,0,-spin*9/8+.2); LG[0].hide_render=20.7<t<25.4; LG[1].hide_render=not(20.7<t<25.4); bt.location.z=.03-.03*(1-abs(1-2*cl((t-20.6)/.35)))
        bp=ra(min(t,10.7))*1.31+1.31*max(0,min(t,25.2)-20.75)
        for j,o in enumerate(ST): o.location.y=-.30-((bp+j*2.6/9)%2.6)
        def fall(o,u,k,c): v=ei(cl(u/.55)); x0=.85*(rnd(k,c)-.5)*2; o.location=(lerp(x0,0,sm(u/.5)),lerp(.35+.3*(rnd(k,c+9)-.5),.35,cl(u*2)),lerp(4.7,1.85,v)); o.rotation_euler=(5*u*(rnd(k,1)-.2)+k,4*u*(rnd(k,2)-.3)+c,3*u+k); s_=1-sm((u-.44)/.10); o.scale=(max(.001,s_*1.1),)*3
        def out(o,u,k,c): y=-.30-2.72*u; z=.62; dr=cl((u-.93)/.07); x=.62*(rnd(k,c+3)-.5); o.location=(x,y,z-.5*dr*dr); o.rotation_euler=(2.6*(rnd(k,c)-.5),2.6*(rnd(k,c+5)-.5),6*rnd(k,c+7)); s_=min(1,u/.06)*(1-dr); o.scale=(max(.001,s_*1.05),)*3
        flow(IC,None,2.1,W_[0],ra,t,fall); flow(OC,None,2.05,(1.75,10.35),ra,t,out)
        def fall2(o,u,k,c): v=cl(u/.80); o.location=(0,.35,lerp(5.0,1.92,v)); o.rotation_euler=(0,0,0); s_=(1-sm((v-.93)/.07))*min(1,u/.05); o.scale=(max(.001,s_),)*3
        def out2(o,u,k,c): y=-.30-2.72*u; dr=cl((u-.93)/.07); o.location=(0,y,.665-.5*dr*dr); o.rotation_euler=(0,0,0); s_=back(cl(u/.08),1.4)*(1-dr); o.scale=(max(.001,s_),)*3
        r2=lambda q:18.75+.0*q+(min(q,20.0)-18.75)*1.0+max(0,min(q,20.0)-20.0)+max(0,q-20.75) if q>20.75 else min(q,20.0)
        flow(IN,None,3.4,(18.75,23.3),r2,t,fall2) if t>18.6 else [hide(o,True) for o in IN]; flow(ON,None,3.0,(20.6,24.0),r2,t,out2) if t>20.75 else [hide(o,True) for o in ON]
        if t>24.7:
            for o in IN+ON: o.scale=tuple(max(.001,q*(1-sm((t-24.7)/.4))) for q in o.scale); hide(o,t>25.1)
        for k,g in enumerate(QP): a=(13.75,15.45,16.85)[k]; u=back((t-a)/.6,1.1); v=ei((t-18.35-.06*k)/.5); g.location=((3.4*(1-u))*(1 if k%2==0 else -1),-3.35,1.98-.70*k+4.4*v); g.scale=(.86,)*3; g.rotation_euler=(PI/2,0,(1-cl(u))*.5+.02*math.sin(t*1.5+k)); hide(g,not(a<t<18.95+.06*k))
    return apply
main(globals())
