from kit import *
NAME='كل طلب إله طريق'; NF=810; BG=3; NOTE=True
LAB={'rq':('طلب شراء','#FFFFFF',800,'c'),'p0':('الموظف','#0B3B50',700,'c'),'p1':('المدير','#0B3B50',700,'c'),'p2':('المالية','#0B3B50',700,'c'),'t0':('سامي طلب','#EAF4F2',900),'t1':('ليلى وافقت','#EAF4F2',1000),'t2':('المالية صرفت','#EAF4F2',1200)}
CAP=[('طلب شراء، أسبوع','بيستنّى توقيع؟','a',0,3.2),('وينه؟','على مكتب مين؟','a',3.4,5.7),('بسُنْبُل كل طلب','إله طريق إنت بترسمه','g',6.0,9.1),('الموظف','بيطلب','g',9.4,11.3),('مديره','بيوافق','g',11.6,13.6),('والمالية','بتصرف','g',13.9,16.0),('كل خطوة مكتوب','مين وافق، وإيمتى','g',16.4,20.3),('ما في طلب','بيضيع عالطريق','g',20.6,25.0),('طلب شراء، أسبوع','بيستنّى توقيع؟','a',25.2,27)]
VO=[[338,.3,0,.85,.14],[338,1.09,.85,2.84,.14],[338,3.4,2.84,3.67,.14],[338,4.1,3.67,4.87,.14],[338,6,4.87,5.87,.14],[338,6.7,5.87,7.42,.14],[338,8.05,7.42,8.71,.14],[338,9.4,8.71,10.36,.14],[338,11.6,10.36,11.7,.14],[338,13.9,11.7,13.43,.14],[338,16.4,13.43,14.86,.14],[338,17.6,14.86,15.95,.14],[338,18.65,15.95,16.79,.14],[338,20.6,16.79,17.91,.14],[338,21.59,17.91,19.04,.14]]
MUS=dict(style='trailer',bpm=104,root=52,mode='min',prog=[0,5,3,4],seed=137,sec=[(0,3.3,'intro'),(3.3,5.9,'dark'),(5.9,9.2,'soft'),(9.2,16.2,'full'),(16.2,20.4,'soft'),(20.4,25.1,'drop'),(25.1,27,'end')])
FX=[(1.0,'tick'),(1.6,'tick'),(2.2,'tick'),(2.8,'tick'),(4.0,'bell',.7),(5.8,'motor',.9,.7),(6.6,'shine'),(7.4,'pop',.7),(7.7,'pop',.7),(8.0,'pop',.7),(9.6,'slide'),(10.5,'stamp',.9),(10.7,'ding',.7),(11.8,'slide'),(12.8,'stamp',.9),(13.0,'ding',.7),(14.1,'slide'),(15.1,'stamp',.9),(15.3,'notes',1),(16.8,'pop'),(17.7,'pop'),(18.6,'pop'),(22.0,'shine'),(23.0,'ding'),(25.0,'motor',.9,.7)]
KEYS=[(0,0,-.1,.35,-24,47,12.4),(3.0,0,-.1,.35,-10,50,11.6),(5.5,0,-.1,.35,4,46,11.2),(7.6,0,.3,.75,-13,27,14.0),(9.0,0,.3,.75,-9,25,13.6),(10.6,.0,-.8,.80,8,19,11.0),(12.9,.0,.45,.85,-9,19,11.4),(15.2,.0,1.5,.90,6,19,11.6),(16.0,.0,1.4,.90,4,20,11.8),(17.6,0,.2,1.05,-9,23,14.2),(20.2,0,.2,1.05,-14,22,13.8),(22.4,0,.3,.95,5,20,14.4),(24.8,0,.3,.95,11,20,14.0),(27,0,-.1,.35,-24,47,12.4)]
ST_=[-1.35,.35,2.05]
MZ=["#########","#...#...#","#.#.#.#.#","#.#...#.#","#.#####.#","#.#...#.#","#.#.#.#.#","#...#...#","#########"]
PATH=[(1,1),(1,3),(3,3),(3,5),(1,5),(1,7),(7,7),(7,5),(5,5),(5,3),(7,3),(7,1)]
def build():
    lights(1.7); cy(3.1,.12,(0,.2,-.07),'pet',None,.03,96); cy(3.115,.04,(0,.2,-.075),'glg',None,.008,96)
    W0=.30; P=lambda r,c:((c-4)*W0,(4-r)*W0)
    WL=grp(None); BXS=[]
    for r in range(9):
        c=0
        while c<9:
            if MZ[r][c]=='#':
                c1=c
                while c1+1<9 and MZ[r][c1+1]=='#': c1+=1
                x0,y=P(r,c); x1,_=P(r,c1); 
                if c1>c or True: BXS.append(bx((x1-x0+W0*.62,W0*.62,.42),((x0+x1)/2,y,.21),'pet3' if (r+c)%2 else 'pet2',WL,.03))
                c=c1+1
            else: c+=1
    for c in range(9):
        for r in range(8):
            if MZ[r][c]=='#' and MZ[r+1][c]=='#': x,y0=P(r,c); _,y1=P(r+1,c); BXS.append(bx((W0*.62,W0*1.3,.419),(x,(y0+y1)/2,.2095),'pet3' if (r+c)%2 else 'pet2',WL,.03))
    qs=[]
    # the request
    def doc(w,h): 
        g=grp(None,True); poly(rect(w,h,.07),.06,.014,'silw',0,g); q=grp(g); q.location=(0,h/2-.17*h,.032); poly(rect(w*.88,.24*h,.05),.03,.008,'emd',0,q); lbl('rq',.16*h,0,0,.02,q,1.,'c'); [bx((w*x,.03*h,.008),(w*(.42-x/2),h*(.08-.10*j),.033),'sil',g,.001) for j,x in enumerate((.80,.62))]; number(g,'nk',0,-h*.31,.18*h,'CENTER',.034,.008,'1,160'); return g
    rq=doc(.78,.98); lt=sp(.075,(0,0,0),'gla',None,seg=20); tr_=[sp(.022,(0,0,.05),'gla',None,seg=10) for _ in range(16)]
    # the road : three gates
    RD=grp(None); bx((1.02,5.3,.05),(0,.45,.025),'pet3',RD,.02); SEG=[]
    for y0,y1 in((-2.2,-1.35),(-1.35,.35),(.35,2.05),(2.05,3.0)): SEG.append([bx((.045,y1-y0-.04,.02),(x,(y0+y1)/2,.06),'glg',RD,.004) for x in(-.47,.47)])
    GT=[]
    for k,y in enumerate(ST_):
        s_=1 if k%2==0 else -1; g=grp(RD); g.location=(0,y,0); [cy(.055,.62,(x,0,.31),'silw',g,.01,24) for x in(-.62,.62)]; [sp(.075,(x,0,.66),'ambf',g,seg=20) for x in(-.62,.62)]; ar=grp(g); ar.location=(.62*s_,-.02,.46); ln=1.18; [bx((ln/5-.004,.055,.085),(-s_*(ln/5*(j+.5)),0,0),['amb','silw'][j%2],ar,.006) for j in range(5)]
        p=pawn(g,['emr','silw','amb'][k],.74); p.location=(1.12*s_,.10,0); sg=grp(g,True); sg.location=(1.10*s_,-.42,.16); poly(rect(.80,.26,.08),.06,.012,'silw',0,sg); lbl(f'p{k}',.19,0,0,.034,sg,.9,'c'); ck=grp(g,True); ck.location=(1.10*s_,-.05,1.52); check(ck,.21)
        tg=grp(g,True); tg.location=(0,-.10,1.02); poly(rect(1.02,.52,.09),.06,.014,'pet',0,tg); lbl(f't{k}',.145,.44,.11,.034,tg,1.); number(tg,'ng',0,-.10,.18,'CENTER',.034,.008,('9:10','10:25','11:40')[k]); GT.append((g,ar,s_,ck,tg,p))
    CS=grp(RD,True); CS.location=(0,2.72,.14); [setattr(bundle(CS,k),'location',(.36*(k%2)*2-.36,.115*(k//2),0)) for k in range(6)]; fk=grp(None,True); check(fk,.36)
    dust(110,89)
    def along(u): # position in the maze for 0..1
        L=[math.dist(a,b) for a,b in zip(PATH,PATH[1:])]; d=u*sum(L)
        for (a,b),l in zip(zip(PATH,PATH[1:]),L):
            if d<=l: q=d/l; return P(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q)
            d-=l
        return P(*PATH[-1])
    def apply(t):
        A=1-io((t-5.7)/.8) if t<20 else back((t-25.05)/.85,.8); WL.location=(0,0,-.62*(1-A)); WL.scale=(1.06,)*3; hide(WL,A<.02)
        def mp(tt): return along(cl(.06+tt*.115)) if tt<6 else along(cl(.06+(tt-27)*.115+.0))
        tt=t if t<20 else t-27; x,y=mp(max(0,tt)) if t<20 else along(.06); w=A if t<20 else A; q=(t<6.1 or t>25.0); lt.location=(x*1.06,y*1.06,.09+.03*math.sin(t*6)*0); lt.scale=(max(.001,w*(1+.12*math.sin(t*6))),)*3; lt.hide_render=not q or w<.02
        for k,o in enumerate(tr_): tk=t-.13*(k+1); on=t<6 and tk>0 and w>.05; x1,y1=mp(tk) if tk>0 else (0,0); o.location=(x1*1.06,y1*1.06,.05); s_=(1-k/16)*w; o.scale=(max(.001,s_),)*3; o.hide_render=not on
        # request floats above the maze, then travels
        g1=[(9.55,-2.02,-1.62),(10.75,-1.62,.06),(13.05,.06,1.76),(15.3,1.76,2.45)]; yy=-2.02; 
        for a,y0,y1 in g1: yy=lerp(yy,y1,io((t-a)/(.75 if a<10 else .95))) if t>a else yy
        n=1-io((t-15.5)/.5); u=back((t-6.7)/.6,1.2); hv=(1-sm((t-5.55)/.35)) if t<6.5 else 0; hv=hv if t<20 else back((t-25.6)/.6,1.3)
        if t<6.3 or t>20: rq.location=(0,.55,1.28+.04*math.sin(t*1.5)); rq.rotation_euler=(PI/2-.62,0,rad(-6)+.05*math.sin(t*1.2)); rq.scale=(max(.001,1.12*hv),)*3; hide(rq,hv<.01)
        else: rq.location=(0,yy,.62+.03*abs(math.sin(t*5))*(1 if 9.5<t<15.6 else 0)); rq.rotation_euler=(PI/2-.05,0,0); rq.scale=(max(.001,.95*u*n),)*3; hide(rq,u*n<.01)
        R=back((t-6.15)/.75,.9)*(1-io((t-24.75)/.6)); RD.location=(0,0,-.10*(1-cl(R))); RD.scale=(max(.001,cl(R)),1,1) if t<8 else (1,)*3; RD.location.z=-2.6*io((t-24.75)/.6) if t>20 else RD.location.z; hide(RD,R<.02 or t<6.1)
        if R>.02 and t>6.1:
            op=(10.5,12.8,15.05)
            for k,(g,ar,s_,ck,tg,p) in enumerate(GT):
                b=back((t-7.3-.3*k)/.5,1.4); g.scale=(max(.001,b),)*3; o=io((t-op[k]-.05)/.45); ar.rotation_euler=(0,s_*rad(78)*o,0); u=back((t-op[k])/.4,2); ck.scale=(max(.001,u),)*3; hide(ck,u<.01); u=back((t-16.75-.9*k)/.5,1.5); tg.scale=(max(.001,u),)*3; hide(tg,u<.01); p.location.z=.10*abs(math.sin(PI*cl((t-op[k]+.25)/.35)))
            for k,sg in enumerate(SEG): on=t>(9.6,10.6,12.9,15.15)[k]; [setattr(o,'hide_render',not on) for o in sg]
            u=back((t-15.45)/.5,1.4); CS.scale=(max(.001,.95*u),)*3; hide(CS,u<.01)
        u=back((t-22.9)/.5,1.8)*(1-sm((t-24.6)/.25)); fk.location=(0,2.75,2.05); fk.scale=(max(.001,1.15*u),)*3; hide(fk,u<.01)
    return apply
main(globals())
