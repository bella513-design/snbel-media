from kit import *
NAME='نظامك على قد شركتك'; NF=810; BG=0; NOTE=False
LAB={'b0':('فواتير','#0B3B50',700,'c'),'b1':('مصاريف','#0B3B50',700,'c'),'b2':('تقارير','#0B3B50',700,'c'),'ba':('الأساس','#EAF4F2',800,'c'),'f0':('الموارد البشرية','#0B3B50',1300),'f1':('العقود','#0B3B50',900),'f2':('المشاريع','#0B3B50',900),'f3':('الأصول الثابتة','#0B3B50',1300),'co':('شركتك','#EAF4F2',800,'c')}
CAP=[('كم زر بنظامك','عمرك ما كبسته؟','a',0,3.2),('بسُنْبُل','بتبدا بالأساس','g',3.7,7.9),('عندك موظفين؟','فعّل الموارد البشرية','g',8.2,11.3),('عندك عقود؟','فعّل العقود','g',11.6,14.1),('مشاريع؟ أصول؟','نفس الإشي','g',14.4,17.6),('كل إضافة','بتركب عاللي قبلها','g',18.0,21.2),('نظامك بيكبر','على قد شركتك','g',21.5,25.2),('كم زر بنظامك','عمرك ما كبسته؟','a',25.4,27)]
VO=[]
MUS=dict(style='future',bpm=110,root=53,mode='maj',prog=[0,4,5,3],seed=127,sec=[(0,3.3,'intro'),(3.3,8,'soft'),(8,17.8,'full'),(17.8,21.3,'soft'),(21.3,25.3,'drop'),(25.3,27,'end')])
FX=[(1.0,'click',.6),(1.5,'click',.5),(2.0,'click',.4),(3.3,'whoosh',1,.7),(4.0,'thud',.9),(5.5,'pop'),(6.2,'pop'),(6.9,'pop'),(9.3,'slide'),(9.85,'thud',.8),(10.3,'click',1.1),(12.2,'slide'),(12.75,'thud',.8),(13.2,'click',1.1),(14.6,'slide'),(15.15,'thud',.8),(15.45,'click',1.1),(16.1,'slide'),(16.65,'thud',.8),(16.95,'click',1.1),(18.3,'rise',.8,1.6),(20.0,'shine'),(22.6,'ding'),(25.2,'whoosh',.8,.7)]
FOG=[(16.0,25.0,.75)]
T=(9.25,12.15,14.55,16.05); HB_=.86; FH=.56
KEYS=[(0,.30,0,1.55,-24,12,8.6),(1.6,0,0,1.65,-10,11,9.6),(3.0,-.1,0,1.65,0,10,10.6),(4.6,0,0,1.05,-14,12,12.0),(7.6,0,0,1.05,-7,12,11.4),(9.6,0,0,1.18,9,11,11.9),(11.2,0,0,1.18,5,11,11.5),(12.7,0,0,1.42,-9,11,12.0),(14.0,0,0,1.44,-6,11,11.8),(15.3,0,0,1.62,8,10,12.0),(17.4,0,0,1.75,4,10,13.0),(19.4,0,0,1.72,-14,11,13.6),(21.0,0,0,1.72,-20,11,13.2),(23.0,0,0,1.72,-8,10,14.6),(25.0,0,0,1.72,2,10,14.2),(27,.30,0,1.55,-24,12,8.6)]
def build():
    lights(1.9); cy(2.35,.12,(0,0,-.07),'pet',None,.03,96); cy(2.365,.04,(0,0,-.075),'glg',None,.008,96)
    # a wall of buttons nobody presses
    PN=grp(None,True); poly(rect(2.66,3.10,.18),.16,.03,'dark',0,PN); poly(rect(2.70,3.14,.195),.06,.012,'sil',-.05,PN); BT=[]; random.seed(8)
    for a in range(7):
        for b in range(6):
            x,y=-1.05+.42*b,1.26-.42*a; on=(a,b) in((2,1),(4,3),(1,4)); k=random.random(); cy(.165,.05,(x,y,.09),'alu',PN,.01,36); o=(cy(.13,.12,(x,y,.13),'emr' if on else ('pet3' if k<.75 else 'alu'),PN,.025,36) if k<.55 or on else bx((.23,.23,.11),(x,y,.12),'pet3' if k<.85 else 'silw',PN,.03)); BT.append((o,on,o.location.z,a,b))
            if on: BT[-1]+=(cy(.18,.02,(x,y,.12),'glg',PN,.004,36),)
    # the building
    G0=grp(None); bx((2.30,1.30,HB_),(0,0,HB_/2),'pet3',G0,.05); bx((2.34,1.34,.07),(0,0,.05),'dark',G0,.02); f=grp(G0,True); f.location=(0,-.66,0); BL=[]
    q=grp(f); q.location=(0,.17,.0); lbl('ba',.20,0,0,.012,q,1.,'c')
    for k,x in enumerate((.74,0,-.74)): g=grp(f); g.location=(x,.54,.03); poly(rect(.68,.40,.09),.09,.018,'silw',0,g); lbl(f'b{k}',.21,0,0,.05,g,.9,'c'); BL.append(g)
    RF=grp(None); bx((2.40,1.40,.12),(0,0,.06),'silw',RF,.03); sg=grp(RF,True); sg.location=(0,-.45,.38); poly(rect(1.20,.38,.11),.10,.02,'emd',0,sg); lbl('co',.25,0,0,.055,sg,1.,'c'); [cy(.03,.12,(x,-.45,.16),'sil',RF,.006,16) for x in(-.4,.4)]
    FL=[]
    for k,m in enumerate(('silw','silw','silw','silw')):
        g=grp(None); bx((2.30,1.30,FH-.04),(0,0,FH/2),m,g,.045); bx((2.31,1.31,.05),(0,0,.03),['emr','amb','emd','ambf'][k],g,.01); f=grp(g,True); f.location=(0,-.655,FH/2+.01); lbl(f'f{k}',.25,.56,0,.012,f,.9); ic=grp(f); ic.location=(.84,0,.03); poly(rect(.42,.42,.10),.05,.012,['emr','amb','emd','ambf'][k],0,ic); j=grp(ic); j.location=(0,0,.03)
        if k==0: person(j,'silw',.48)
        elif k==1: poly(rect(.20,.28,.02),.02,.004,'silw',.01,j); [bx((.13,.016,.01),(0,.07-.05*u,.024),'npt',j,.001) for u in range(3)]; bx((.02,.18,.02),(.09,-.06,.04),'npt',j,.004,(0,0,rad(-35)))
        elif k==2: [bx((.05,h,.05),(-.10+.10*u,-.12+h/2,.03),'silw',j,.008) for u,h in enumerate((.10,.17,.24))]
        else: building(j,'silw','npt').scale=(.38,)*3
        tg=grp(f); tg.location=(-.86,0,.02); a=poly(rect(.46,.24,.12),.05,.012,'emr',.03,tg); b=poly(rect(.46,.24,.12),.05,.012,'alu',.03,tg); kn=cy(.10,.06,(0,0,.075),'silw',tg,.014,32); FL.append((g,a,b,kn))
    ln=[grp(None) for _ in range(5)]; [bx((2.36,.02,.03),(0,-.67,0),'glg',q,.004) or bx((.02,1.34,.03),(1.165,0,0),'glg',q,.004) or bx((.02,1.34,.03),(-1.165,0,0),'glg',q,.004) for q in ln]
    PW=[(pawn(None,m,.42),x) for m,x in(('emr',1.52),('silw',-1.52),('amb',1.30))]
    ck=grp(None,True); check(ck,.32); dust(110,79)
    def apply(t):
        A=1-io((t-3.15)/.7) if t<20 else back((t-25.25)/.8,.9); PN.location=(0,-.3 if 0 else 0,1.62-4.2*(1-A)); PN.rotation_euler=(PI/2-.10+.5*(1-cl(A)),0,0); hide(PN,A<.02 and t>3.8 and t<25.2)
        for e in BT:
            o,on,z=e[:3]; tp=.0
            if on: w=max(0,math.sin((t+e[3]*.37)*2.6)); o.location.z=z-.04*(w>.9)
            else:
                ph=(e[3]*3+e[4]*5)%11; tp=0; o.location.z=z
        B=back((t-3.75)/.7,1.0)*(1-io((t-25.0)/.55)); G0.location=(0,0,-1.6*(1-B)); hide(G0,B<.02)
        for k,g in enumerate(BL): g.scale=(max(.001,back((t-5.45-.7*k)/.45,1.7)),)*3
        top=HB_
        for k,(g,a,b,kn) in enumerate(FL):
            s_=1 if k%2==0 else -1; u=io((t-T[k])/.6); lift=sm((t-T[k]+.35)/.35); dn=.30*lift*(1-ei((t-T[k]-.55)/.18)); q=sm((t-T[k]-1.0)/.16); x=s_*4.2*(1-u); g.location=(x,0,(HB_+FH*k)+.12*(1-ei((t-T[k]-.55)/.18))*(t<T[k]+.8)-5*io((t-25.0)/.55)*0); g.scale=(1,1,1); w=1-io((t-25.0-.04*(3-k))/.5); g.location.z=lerp(-1.2,g.location.z,w); hide(g,t<T[k]-.02 or w<.02); a.hide_render=a.hide_render or q<=.5; b.hide_render=b.hide_render or q>.5; kn.location.x=lerp(.11,-.11,q); top+=FH*u*(1 if u>=1 else 1)+dn
        w=1-io((t-25.0)/.55); RF.location=(0,0,lerp(-1.0,top+.0+(-1.6*(1-B)),w)); hide(RF,B<.02 or w<.02)
        for k,q in enumerate(ln): z=(HB_,HB_+FH,HB_+2*FH,HB_+3*FH,HB_+4*FH)[k]; on=sm((t-18.3-.32*k)/.25)*(1-sm((t-24.9)/.2)); q.location=(0,0,z+.0); q.scale=(1,1,max(.01,on)); hide(q,on<.02)
        for k,(p,x) in enumerate(PW): u=back((t-(8.35+.2*k))/.5,1.4)*(1-io((t-24.9)/.4)); p.location=(x,-.55-.55*(k==2),0); p.scale=(max(.001,.42*u),)*3; hide(p,u<.01)
        u=back((t-22.5)/.5,1.8)*(1-sm((t-24.9)/.25)); ck.location=(.98,-.85,HB_+4*FH+.62); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
