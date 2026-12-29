from kit import *
NAME='لوحة التحكم'; NF=840; BG=2; NOTE=True
LAB={'q':('؟','#FFC257',400,'c'),'l0':('رصيد الكاش','#24505f',900,'c'),'l1':('ذمم الزباين','#24505f',900,'c'),'l2':('للموردين','#24505f',800),'l3':('إيرادات','#0A7A55',600),'l4':('مصاريف','#A86505',600),'hd_':('لوحة التحكم','#EAF4F2',1000,'c'),'jd':('دينار','#4d707d',420),'f0':('الكاش','#FFFFFF',600,'c'),'f1':('الزباين','#0B3B50',700,'c'),'f2':('الموردين','#FFFFFF',800,'c'),'f3':('المصاريف','#0B3B50',800,'c')}
CAP=[('الصبح، أول سؤال','كيف وضعنا؟','a',0,3.7),('الجواب','بأول شاشة','g',4.0,7.0),('رصيد الكاش','4,215 دينار','g',7.35,9.85),('مين عليه مصاري','18,770 دينار','g',10.1,13.0),('شو لازم تدفع','للموردين 6,345','a',13.25,16.0),('إيرادات ومصاريف','شهر بشهر','g',16.25,19.7),('بدل ما تدوّر','بأربع ملفات','a',19.95,22.0),('لوحة التحكم','شركتك كلها قدّامك','g',22.3,26.7),('الصبح، أول سؤال','كيف وضعنا؟','a',26.9,28)]
VO=[[323,.4,0,3.12,.15],[323,4.0,3.30,6.15,.15],[323,7.5,6.42,7.55,.15],[323,10.2,7.68,9.75,.15],[323,13.4,9.92,11.7,.15],[323,16.4,11.95,14.65,.15],[323,20.0,14.95,16.85,.15],[323,22.3,17.0,18.4,.15],[323,24.0,18.64,20.6,.1]]
MUS=dict(style='afro',bpm=104,root=55,mode='min',prog=[0,5,3,4],seed=23,sec=[(0,3.9,'intro'),(3.9,7.2,'soft'),(7.2,19.8,'full'),(19.8,22.3,'dark'),(22.3,26.6,'drop'),(26.6,28,'end')])
FX=[(2.6,'pop',.6)]+[(4.95+.13*k,'click',.8) for k in range(4)]+[(5.6,'shine')]+[(t,'slide') for t in(7.25,10.05,13.2,16.2)]+[(8.0,'notes',.8),(8.1,'count',1,.8),(10.7,'pop'),(10.95,'pop'),(11.2,'pop'),(11.0,'count',1,1),(13.9,'pop'),(14.15,'pop'),(14.4,'pop'),(14.2,'count',1,.8)]+[(16.9+.18*k,'pop',.5) for k in range(6)]+[(19.9,'whoosh',.8,.7),(22.35,'whoosh',1.1,.8),(24.0,'slide',1.2),(24.6,'shine'),(26.35,'slide'),(26.85,'click'),(27.0,'click')]
FOG=[(16.1,19.5,.85)]
W,H=2.5,3.75; ZC=2.15
CELL=[(-.61,1.02,1.16,1.06),(.61,1.02,1.16,1.06),(0,-.10,2.38,.98),(0,-1.17,2.38,.98)]  # cash is on the right (rtl)
OPEN=[(7.25,9.75),(10.05,12.95),(13.2,15.95),(16.2,19.6)]
KEYS=[(0,0,0,ZC-.05,-20,10,13.4),(3.0,0,0,ZC-.05,-14,11,12.9),(4.6,0,0,ZC-.02,-6,9,12.2),(6.8,0,0,ZC,6,9,12.0),
(8.1,.52,-.7,ZC+1.18,20,19,9.6),(9.6,.52,-.7,ZC+1.18,13,18,9.2),(11.0,-.52,-.7,ZC+1.18,-19,18,9.7),(12.8,-.52,-.7,ZC+1.18,-12,17,9.3),(14.1,0,-.8,ZC+.28,17,20,11.6),(15.8,0,-.8,ZC+.28,10,19,11.2),(17.1,0,-.8,ZC-.70,-15,20,11.7),(19.4,0,-.8,ZC-.70,-7,18,11.2),
(20.6,0,-.6,ZC,-3,10,14.6),(22.1,0,-.6,ZC,3,10,14.0),(23.6,0,0,ZC,8,12,13.0),(24.8,0,-1.2,ZC+.16,-12,24,17.4),(26.2,0,-1.2,ZC+.16,-17,23,16.8),(28,0,0,ZC-.05,-20,10,13.4)]
def build():
    lights(2.3); cab=grp(None,True); cab.location=(0,0,ZC)
    hol=[[(cx+x,cy_+y) for x,y in rect(w,h,.10)] for cx,cy_,w,h in CELL]
    poly(rect(W+.24,H+.20,.22),.14,.03,'pet',-.02,cab,hol); poly(rect(W+.27,H+.23,.235),.05,.012,'glg',-.085,cab,hol)
    o=slab('body',W+.16,H+.12,.18,1.5,.03,M('dark'),0); o.parent=cab; o.location=(0,0,-.98); lbl('hd_',.17,0,H/2-.105,.058,cab,1.,'c')
    cy(2.5,.16,(0,0,ZC-H/2-.24),'pet',None,.03,96); cy(2.515,.05,(0,0,ZC-H/2-.25),'glg',None,.01,96)
    D=[]
    for i,(cx,cy_,w,h) in enumerate(CELL):
        cx=-cx if i<2 else cx; d=grp(cab); d.location=(cx,cy_,0); f=grp(d); w_,h_=w-.03,h-.03
        a=slab('cf',w_,h_,.09,.07,.014,M('silw'),0); a.parent=f; b=slab('cb',w_-.004,h_-.004,.088,.035,.006,M('pet2'),0); b.parent=f; b.location=(0,0,-.045)
        g=grp(f); g.rotation_euler=(PI,0,0); g.location=(0,0,0); lbl('q',h*.62,0,0,.070,g,1.0,'c')
        tr=grp(d); hh=h*.42; bx((w_*.96,.035,1.30),(0,-h_/2+.04,-.70),'pet3',tr,.008)
        for sx in(-1,1): bx((.035,hh,1.30),(sx*w_*.465,-h_/2+.04+hh/2,-.70),'pet3',tr,.008); bx((.045,.018,1.30),(sx*w_*.465,-h_/2+.05+hh,-.70),'glg',tr,.004)
        D.append((d,f,tr,w_,h_))
    N=[]
    for i,v in((0,'4,215'),(1,'18,770')): f=D[i][1]; lbl(f'l{i}',.215,0,.27,.040,f,.9,'c'); n=number(f,'nk',0,-.10,.36,'CENTER',.05,.02,v); j=lbl('jd',.15,.0,-.38,.040,f,.8,'right'); j.location.x=.0+.0; N.append((n,v))
    f=D[2][1]; lbl('l2',.24,1.02,0,.040,f,.9); n=number(f,'nk',-.10,0,.44,'RIGHT',.05,.02,'6,345'); w0=width(n,'6,345'); lbl('jd',.17,-.10-w0-.08,-.02,.040,f,.8); N.append((n,'6,345')); n.location.x=-.10
    f=D[3][1]; lbl('l3',.20,1.04,.22,.040,f,.9); lbl('l4',.20,1.04,-.22,.040,f,.9); n=number(f,'nk',.20,.22,.30,'RIGHT',.05,.02,'4,800'); N.append((n,'4,800')); m_=number(f,'ambf',.20,-.22,.30,'RIGHT',.05,.02,'900'); N.append((m_,'900'))
    for y in(.22,-.22): lbl('jd',.13,-.72,y-.01,.040,f,.8)
    # contents ; local y is up, z to the camera
    K=[]
    k=grp(D[0][0]); [setattr(bundle(k,j),'location',(-.20+.02*(j%2),-.36+.125*j,.0)) for j in range(5)]; cg=grp(k); cg.location=(.33,-.02,-.12); cc=coins(cg,6,'ambf'); K.append(k)
    k=grp(D[1][0]); T_=[]
    for j,(x,v,m) in enumerate(((-.36,'2,620','emr'),(0,'1,830','silw'),(.36,'994','emd'))): p=person(k,m,.62); p.location=(x,-.12+.02*(j==1),.02*(j==1)); q=grp(k); q.location=(x,.28+.06*(j==1),.02); poly(rect(.36,.17,.05),.04,.01,'amb',0,q); number(q,'npt',0,-.0,.125,'CENTER',.026,.008,v); T_.append((p,q))
    K.append(k); k=grp(D[2][0]); B2=[]
    for j,(x,v,m,s_) in enumerate(((.72,'1,100','pet3',.50),(0,'1,945','emd',.58),(-.72,'700','pet3',.46))):
        q=grp(k); q.location=(x,-.34,0); bx((s_,s_*.86,s_),(0,s_*.43,0),m,q,.035); bx((.10,s_*.87,s_+.012),(0,s_*.43,0),'silw',q,.006); z=grp(q); z.location=(0,s_*.86+.17,.06); poly(rect(.46,.22,.06),.05,.012,'amb',0,z); number(z,'npt',0,0,.165,'CENTER',.032,.010,v); B2.append((q,z))
    K.append(k); k=grp(D[3][0]); R=[]; rev=[.10,.16,.52,.46,.90,.40]; exp=[.05,.07,.26,.36,.22,.10]
    for j in range(6):
        x=.92-.368*j; e=grp(k); e.location=(x,-.40,0); a=bx((.135,rev[j]*1.0,.16),(.07,rev[j]*.5,0),'emr',e,.02); b=bx((.135,exp[j]*1.0,.16),(-.075,exp[j]*.5,0),'amb',e,.02); m=number(e,'nw',0,-.085,.13,'CENTER',.14,.01,str(7+j)); R.append((e,a,rev[j],b,exp[j],m))
    K.append(k)
    # four paper files
    FL=[]
    for j,(m,x,z,r) in enumerate((('emd',-.66,1.12,-13),('ambf',.68,.86,10),('pet3',-.62,-.78,9),('silw',.66,-1.0,-12))):
        q=grp(None,True); poly(rnd_poly([(-.56,-.42),(.56,-.42),(.56,.42),(.10,.42),(.02,.54),(-.50,.54),(-.56,.46)],.05),.045,.012,m,-.05,q)
        for u in range(3): p=poly(rect(1.02,.80,.02),.012,.002,'paper',-.012+.014*u,q); p.location.x=.03*(u-1); p.location.y=.04+.05*u; p.rotation_euler.z=.03*(u-1)
        w=grp(q); w.rotation_euler=(rad(13),0,0); w.location=(0,-.42,.035); poly([(x_,y_+.36) for x_,y_ in rect(1.14,.76,.06)],.035,.01,m,0,w); lbl(f'f{j}',.27,0,.36,.022,w,.9,'c'); FL.append((q,x,z,r))
    cup=grp(None); cup.location=(-.98 if 0 else .86,-1.25,ZC-H/2-.13); cy(.20,.36,(0,0,.19),'silw',cup,.03,48); cy(.165,.02,(0,0,.372),'blk',cup,.004,40); tube([(.19+.13*math.sin(PI*u/10),0,.30-.20*u/10) for u in range(11)],.028,'silw',cup); cy(.30,.025,(0,0,.0),'emd',cup,.01,48); stm=[]
    for u in range(3): stm.append(tube([(.03*math.sin(v*.9+u*2)+.07*(u-1),0,.42+.045*v) for v in range(9)],.008,'glw',cup))
    dust(110,14)
    def apply(t):
        al=io((t-24.0)/.75)*(1-io((t-26.2)/.7)); fold=eo((t-19.9)/.8)
        for i,((d,f,tr,w_,h_),(a,b)) in enumerate(zip(D,OPEN)):
            o=max(back((t-a)/.75,.7)*(1-io((t-b)/.55)) if t<b+.7 else 0,al*(.75,.75,1.5,2.25)[i]); d.location.z=1.28*o; tr.scale=(1,1,max(1,o*1.05)); tr.hide_render=False
            for q in tr.children: q.hide_render=o<.01
            fr=1-back((t-4.9-.13*i)/.65,1.)+back((t-26.75-.08*i)/.6,1.); f.rotation_euler=(PI*fr,0,0); f.location.z=.55*math.sin(PI*cl(1-abs(1-2*cl(fr)) if 0 else (1-abs(2*cl(fr)-1))))*.5
            if t<3.8: f.location.z+=.05*damp(t,2.62+.05*i,18,4)
            c_=max(sm((t-a-.35)/.3)*(1-sm((t-b+.05)/.3)),sm((t-24.35)/.3)*(1-sm((t-26.1)/.3))); K[i].scale=(max(.001,c_),)*3; rise=back((t-a-.4)/.7,1.3) if t<b+.4 else back((t-24.4)/.7,1.3); K[i].location=(0,(-.05 if i!=3 else -.02)+(.72 if i<2 else .60 if i==2 else .62)*rise,-.62)
            for ob in K[i].children_recursive: ob.hide_render=c_<.01
        for j,(o,l) in enumerate(cc): q=eo((t-8.0-.10*j)/.3) if t<20 else 1; o.location=(l.x,l.y+.7*(1-q),l.z); o.hide_render=q<.02 or K[0].scale.x<.01
        for j,(p,q) in enumerate(T_): u=back((t-10.6-.25*j)/.45,1.8) if t<20 else 1; q.scale=(max(.001,back((t-10.9-.25*j)/.4,2) if t<20 else 1),)*3; p.scale=(.62*max(.001,u),)*3
        for j,(q,z) in enumerate(B2): u=back((t-13.8-.25*j)/.45,1.6) if t<20 else 1; q.scale=(max(.001,u),)*3; z.scale=(max(.001,back((t-14.1-.25*j)/.4,2) if t<20 else 1),)*3; z.rotation_euler=(0,.22*math.sin(t*1.5+j),0)
        for j,(e,a,ra,b,rb_,m) in enumerate(R):
            u=back((t-16.85-.18*j)/.5,1.5) if t<20 else back((t-24.5-.05*j)/.5,1.4); a.scale.y=max(.01,u); a.location.y=ra*.5*max(.01,u); b.scale.y=max(.01,u); b.location.y=rb_*.5*max(.01,u)
        for i,(t0,d_) in enumerate(((8.1,.8),(11.0,1.0),(14.2,.8))):
            n,v=N[i]; n.data.body=cnt(t,t0,d_,float(v.replace(',',''))) if t0-.9<t<t0+d_+.1 else v
        for j,(q,x,z,r) in enumerate(FL):
            u=back((t-19.9-.12*j)/.7,1.0); g=ei((t-22.3-.05*j)/.7); s_=-1 if x<0 else 1; q.location=(x+s_*2.6*(1-u),-1.75-.12*j,ZC+z+.05*math.sin(t*2.2+j*1.7)-4.2*g); q.rotation_euler=(PI/2-.10+.05*math.sin(t*1.7+j),0,rad(r)+.05*math.sin(t*1.9+2*j)+.5*g*s_)
            for ob in q.children_recursive: ob.hide_render=not(19.85<t<23.3)
        k=1-sm((t-6.6)/.5)+sm((t-26.6)/.6); cup.scale=(max(.001,k),)*3
        for u,o in enumerate(stm): o.scale=(1,1,.9+.12*math.sin(t*2+u)); o.rotation_euler=(0,0,.5*math.sin(t*.9+u)) 
    return apply
main(globals())
