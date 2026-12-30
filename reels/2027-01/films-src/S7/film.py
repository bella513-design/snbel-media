from kit import *
NAME='من عرض السعر للفاتورة'; NF=795; BG=4; NOTE=True
LAB={'a0':('عرض سعر','#FFFFFF',800,'c'),'a1':('أمر بيع','#FFFFFF',700,'c'),'a2':('فاتورة','#FFFFFF',700,'c'),'to':('المجموع','#0B3B50',700),'d':('تسليم','#0B3B50',600,'c')}
CAP=[('كم مرة كتبت','نفس الأرقام؟','a',0,2.7),('بالعرض، بالطلب','وبالفاتورة','a',2.9,5.0),('وكل مرة','فرصة لغلطة','a',5.15,7.2),('بسُنْبُل','عرض السعر','g',7.5,9.4),('وبعده','أمر البيع','g',9.55,11.4),('وبعده','الفاتورة','g',11.55,13.7),('سلّمت','على دفعات؟','a',14.0,16.9),('بتجمعهم','بفاتورة وحدة','g',17.1,20.3),('نفس الرقم من أول','لآخر يوم','g',20.6,24.6),('كم مرة كتبت','نفس الأرقام؟','a',24.8,26.5)]
VO=[[335,.3,0,2.34,.14],[335,2.9,2.34,3.31,.14],[335,3.69,3.31,4.33,.14],[335,4.49,4.33,5.44,.14],[335,5.49,5.44,6.57,.14],[335,6.47,6.57,7.85,.14],[335,7.64,7.85,8.81,.14],[335,8.43,8.81,9.89,.14],[335,9.55,9.89,10.98,.14],[335,10.5,10.98,11.91,.14],[335,11.55,11.91,12.98,.14],[335,12.49,12.98,13.95,.14],[335,14,13.95,15.53,.14],[335,17.1,15.53,17.9,.14],[335,20.6,17.9,19.07,.14],[335,21.58,19.07,21.28,.14]]
MUS=dict(style='maqsum',bpm=108,root=54,mode='maj',prog=[0,4,5,3],seed=113,sec=[(0,2.9,'intro'),(2.9,7.3,'soft'),(7.3,14,'full'),(14,17,'soft'),(17,20.5,'full'),(20.5,24.7,'drop'),(24.7,26.5,'end')])
FX=[(3.0,'click'),(3.7,'click'),(4.4,'click'),(5.2,'bell',.8),(5.6,'stamp',.7),(7.3,'whoosh',1,.7),(7.7,'motor',.7,.8),(8.4,'ding',.7),(9.6,'motor',.7,.9),(10.4,'ding',.7),(11.6,'motor',.7,1.1),(12.7,'ding',.8),(13.9,'whoosh',.7,.6),(14.4,'thud',.6),(15.0,'thud',.6),(15.6,'thud',.6),(17.3,'pop'),(17.6,'pop'),(17.9,'pop'),(18.4,'whoosh',.8,.6),(19.0,'stamp',.8),(19.2,'count',.8,.6),(20.9,'shine'),(22.0,'ding'),(24.6,'whoosh',.8,.7)]
KEYS=[(0,0,-.2,1.28,-15,9,11.8),(2.6,0,-.2,1.28,-7,9,11.2),(4.8,0,-.2,1.28,7,9,11.2),(5.9,-.55,-.2,1.25,9,9,9.2),(7.0,-.55,-.2,1.25,12,9,9.0),(8.5,.50,-.5,.86,9,19,9.8),(9.4,.50,-.5,.86,5,19,9.6),(10.6,-.50,-.5,.86,-6,19,9.8),(11.4,-.50,-.5,.86,-9,19,9.6),(12.8,0,.4,1.02,-14,17,10.2),(13.6,0,.4,1.02,-16,17,10.0),(15.2,0,-.2,.95,-4,18,11.8),(16.8,0,-.2,.95,3,17,11.6),(18.4,0,-.4,1.30,8,10,12.4),(20.2,0,-.4,1.30,4,10,11.8),(22.0,0,-.4,1.30,-6,9,11.0),(24.2,0,-.4,1.30,-12,9,10.8),(26.5,0,-.2,1.28,-15,9,11.8)]
def build():
    lights(1.8); cy(2.35,.12,(0,0,-.07),'pet',None,.03,96); cy(2.365,.04,(0,0,-.075),'glg',None,.008,96)
    def doc(w,h,hd,m='emd'):
        g=grp(None,True); poly(rect(w,h,.08),.07,.016,'silw',0,g); t_=[]
        for k in hd: q=grp(g); q.location=(0,h/2-.17*h/1.0-.02,.035); poly(rect(w*.86,.26*h,.06),.04,.010,['pet3','emd','emd'][k],0,q); lbl(f'a{k}',(.15 if k==0 else .17)*h,0,0,.025,q,1.,'c'); t_.append(q)
        [bx((w*x,.03*h,.010),(w*(.42-x/2),h*(.10-.09*j),.037),'sil',g,.001) for j,x in enumerate((.80,.62,.74))]; q=grp(g); q.location=(0,-h*.33,.036); poly(rect(w*.86,.24*h,.05),.03,.008,m,0,q); return g,t_,q
    # three hand written papers
    DD_=[]
    for k,(x,v) in enumerate(((.92,'1,160'),(0,'1,160'),(-.92,'1,610'))): g,_,q=doc(.86,1.30,(k,),'pet3' if k<2 else 'amb'); n=number(q,'nw' if k<2 else 'npt',0,0,.22,'CENTER',.02,.010,v); DD_.append((g,x,n,v))
    cr=grp(None,True); cross(cr,.27); pen=grp(None); cy(.045,.70,(0,0,.45),'ambf',pen,.01,24); lathe([(0,0),(.012,.02),(.045,.10),(.045,.12),(0,.12)],'npt',pen,24,0); cy(.047,.10,(0,0,.78),'silw',pen,.01,24)
    # the rail
    TR=grp(None); R=1.12; [tube([(r_*math.cos(2*PI*k/96),r_*math.sin(2*PI*k/96),.075) for k in range(96)],.022,'sil',TR,True) for r_ in(R-.11,R+.11)]; [bx((.36,.055,.035),(R*math.cos(2*PI*k/36),R*math.sin(2*PI*k/36),.035),'pet3',TR,.006,(0,0,2*PI*k/36)) for k in range(36)]
    SP=(-38,-142,-270); LP=[]
    for k,a in enumerate(SP): 
        q=grp(TR); r_=1.62 if k<2 else .95; a=a if k<2 else -218; q.location=(r_*math.cos(rad(a)),r_*math.sin(rad(a)),0); cy(.035,.62,(0,0,.31),'sil',q,.006,20); cy(.10,.03,(0,0,.015),'dark',q,.006,24); of=sp(.10,(0,0,.68),'pet3',q); on=sp(.11,(0,0,.68),'glg',q); LP.append((of,on))
    EN=grp(None); bx((.52,.26,.08),(0,0,.16),'dark',EN,.02); cy(.125,.34,(.09,0,.30),'emr',EN,.02,40,'x'); bx((.18,.28,.34),(-.17,0,.34),'emd',EN,.03); bx((.22,.32,.04),(-.17,0,.53),'ambf',EN,.012); cy(.035,.16,(.17,0,.46),'ambf',EN,.008,24); cy(.055,.035,(.17,0,.55),'ambf',EN,.008,24); sp(.045,(.275,0,.30),'glw',EN,(.6,1,1),16); EW=[cy(.075,.04,(x,y,.12),'sil',EN,.008,24,'y') for x in(-.16,.0,.16) for y in(-.14,.14)]
    sm_=[sp(.06,(0,0,0),'silw',None,seg=16) for _ in range(5)]
    WG=grp(None); bx((.56,.30,.06),(0,0,.17),'pet3',WG,.015); [cy(.07,.04,(x,y,.11),'sil',WG,.008,24,'y') for x in(-.17,.17) for y in(-.14,.14)]
    dc,hd,q=doc(.78,.94,(0,1,2),'emd'); number(q,'nw',0,0,.17,'CENTER',.02,.008,'1,160')
    # partial deliveries -> one invoice
    BX=[]
    for k,(x,v,m) in enumerate(((.88,'400','emr'),(0,'400','silw'),(-.88,'360','emd'))): g=grp(None); bx((.62,.62,.56),(0,0,.28),m,g,.04); bx((.13,.63,.57),(0,0,.28),'amb' if k!=1 else 'emd',g,.008); f=grp(g,True); f.location=(0,-.33,.26); poly(rect(.50,.36,.07),.03,.008,'pet',0,f); number(f,'nw',0,0,.20,'CENTER',.02,.008,v); BX.append((g,x))
    IV,_,q=doc(1.62,2.05,(2,),'emd'); lbl('to',.24,.60,0,.022,q,1.) if 0 else None; ni=number(q,'nw',0,0,.42,'CENTER',.02,.014,'1,160'); ck=grp(None,True); check(ck,.33)
    dust(110,71)
    def apply(t):
        A=1-io((t-7.2)/.5)+io((t-24.7)/.7); A=cl(A) if t<20 else back((t-24.7)/.7,1.0)
        for k,(g,x,n,v) in enumerate(DD_): g.location=(x,-.05*abs(k-1)*2,.80+.02*math.sin(t*1.6+k)); g.rotation_euler=(PI/2,0,rad((-9,0,9)[k])+.02*math.sin(t*1.2+k)+(.10*damp(t,5.25,20,3) if k==2 else 0)); g.scale=(max(.001,A*(1+(.10*sm((t-5.2)/.4)*(1-sm((t-7.0)/.3)) if k==2 else 0))),)*3; hide(g,A<.01); a=3.05+.68*k; n.data.body=v if (t>a+.45 or t<2.7) else v[:max(1,int((t-a)/.45*5)+1)] if t>a else '-'
        w=sm((t-2.75)/.25)*(1-sm((t-5.0)/.3)); k=min(2,max(0,(t-3.05)/.68)); i=int(k); u=sm((k-i-.75)/.25) if i<2 else 0; px=lerp((.92,0,-.92)[i],(.92,0,-.92)[min(2,i+1)],u); pen.location=(px+.10+.06*math.sin(t*22),-.30-.12*u,.42+.02*math.sin(t*31)); pen.rotation_euler=(rad(28),rad(24),0); pen.scale=(max(.001,w),)*3; hide(pen,w<.01)
        u=back((t-5.55)/.4,2)*(1-sm((t-7.1)/.25)); cr.location=(-1.30,-.42,1.42); cr.scale=(max(.001,u),)*3; hide(cr,u<.01)
        # train
        B=back((t-7.4)/.7,.9)*(1-io((t-13.75)/.55)); TR.scale=(max(.001,B),)*3; hide(TR,B<.01)
        ph=lerp(10,SP[0],eo((t-7.6)/.95)); ph=lerp(ph,SP[1],io((t-9.5)/1.05)); ph=lerp(ph,SP[2],io((t-11.5)/1.25)); ph=lerp(ph,SP[2]-60,ei((t-13.3)/.6))
        for g,off in((EN,-37),(WG,0)): a=rad(ph+off); g.location=(R*math.cos(a),R*math.sin(a),.02); g.rotation_euler=(0,0,a-PI/2); g.scale=(max(.001,1.2*B),)*3; hide(g,B<.01)
        a=rad(ph); dc.location=(R*math.cos(a),R*math.sin(a),.80+.012*math.sin(t*9)); dc.rotation_euler=(PI/2,0,0); hop=1+.10*sum(math.sin(PI*cl((t-q_)/.35)) for q_ in(8.4,10.4,12.65)); dc.scale=(max(.001,1.22*B*hop),)*3; hide(dc,B<.01); st=0 if t<10.45 else 1 if t<12.7 else 2
        if B>.01: [hide(h,k!=st) for k,h in enumerate(hd)]
        for k,(of,on) in enumerate(LP): l_=t>(8.35,10.4,12.65)[k] and B>.01; on.hide_render=not l_; of.hide_render=l_ or B<.01
        for k,o in enumerate(sm_): q=((t*1.1+k/5)%1.0); a=rad(ph-37-10); o.location=(R*math.cos(a),R*math.sin(a),.74+.62*q); o.scale=(max(.001,B*(.4+1.2*q)*(1-q)*1.3),)*3; o.hide_render=B<.05
        # boxes
        for k,(g,x) in enumerate(BX): a=14.25+.6*k; u=ei((t-a)/.38); v=io((t-17.25-.28*k)/.6); s_=1-sm((t-17.65-.28*k)/.25); g.location=(lerp(x,0,v),lerp(-.35,-.1,v),lerp(3.6,.02,u)+.9*math.sin(PI*v)+.7*v); g.rotation_euler=(0,0,rad((-10,0,10)[k])+.1*damp(t,a+.38,16,6)); g.scale=(max(.001,s_),)*3; hide(g,t<a or s_<.01)
        u=back((t-17.6)/.75,1.0)*(1-io((t-24.6)/.5)); IV.location=(0,-.25,1.22+.02*math.sin(t*1.5)); IV.scale=(max(.001,u*(1+.03*sum(math.sin(PI*cl((t-q_)/.25)) for q_ in(17.95,18.23,18.51)))),)*3; IV.rotation_euler=(PI/2,0,.03*math.sin(t*1.1)); hide(IV,u<.01); ni.data.body='0' if t<17.9 else cnt(t,17.9,.2,400) if t<18.2 else cnt(t,18.2,.2,800,v0=400) if t<18.5 else cnt(t,18.5,.25,1160,v0=800)
        u=back((t-21.9)/.5,1.8)*(1-sm((t-24.4)/.25)); ck.location=(.80,-.62,2.02); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
