from kit import *
NAME='شو في جوا قسط القرض'; NF=825; BG=3; NOTE=True
LAB={'qs':('القسط','#EAF4F2',700,'c'),'jd':('دينار','#EAF4F2',420,'c'),'fa':('فايدة','#0B3B50',600),'as':('أصل القرض','#FFFFFF',1000),'bk':('البنك','#EAF4F2',600,'c'),'f1':('أول قسط','#0B3B50',800,'c'),'fl':('آخر قسط','#0B3B50',800,'c'),'ms':('مصروف','#0B3B50',700,'c'),'dn':('دين بيتسكّر','#0B3B50',1100,'c')}
CAP=[('شو في جوّا','قسط القرض؟','g',0,2.8),('القسط الشهري','500 دينار','g',3.0,5.6),('القسط الأول','200 منه فايدة!','a',5.9,9.2),('ومن أصل القرض','300 بس','g',9.5,12.2),('ومع الوقت','الفايدة بتصغر','g',12.5,17.0),('القسط الأخير','تقريباً كله أصل','g',17.3,20.2),('سجّلهم لحال','مصروف ودين','g',20.5,25.2),('شو في جوّا','قسط القرض؟','g',25.5,27.5)]
VO=[[348,.35,.82,3.08,.14],[348,3,3.08,5.31,.14],[348,5.9,5.31,6.58,.14],[348,7,6.58,8.12,.14],[343,9.5,8.11,9.35,.14],[343,10.67,9.35,10.7,.14],[343,12.5,10.7,11.75,.14],[343,13.41,11.75,12.93,.14],[343,14.9,12.93,14.2,.14],[348,17.3,8.12,9.4,.14],[348,18.35,9.4,11.36,.14],[343,20.5,16.81,18.91,.14],[343,22.35,18.91,20.19,.14],[343,23.51,20.19,22.16,.14]]
MUS=dict(style='future',bpm=98,root=50,mode='min',prog=[0,5,3,4],seed=163,sec=[(0,2.9,'intro'),(2.9,12.3,'full'),(12.3,17.2,'soft'),(17.2,20.4,'full'),(20.4,25.3,'drop'),(25.3,27.5,'end')])
FX=[(3.1,'count',1,.8),(5.75,'slide'),(6.0,'whoosh',.8,.6),(6.8,'count',.9,.5),(9.6,'count',.9,.5)]+[(12.6+.38*k,'thud',.45) for k in range(9)]+[(17.4,'shine'),(18.4,'ding',.7),(20.4,'whoosh',.9,.7),(21.4,'thud',.8),(22.3,'thud',.8),(23.4,'ding'),(25.1,'whoosh',.8,.8),(26.2,'thud',.7)]
KEYS=[(0,0,0,1.18,-24,13,11.0),(2.6,0,0,1.18,-14,13,10.4),(4.4,0,-.2,1.05,8,12,9.8),(5.6,0,-.2,1.05,11,12,9.6),(7.4,0,-.2,1.22,-10,10,10.4),(11.9,0,-.2,1.22,8,10,10.0),(13.4,.65,-.4,1.02,18,15,9.6),(15.4,.0,-.4,1.02,4,15,9.4),(17.0,-.60,-.4,1.02,-14,15,9.6),(18.4,-.55,-.4,1.05,-12,12,9.2),(20.0,-.50,-.4,1.05,-8,12,9.4),(21.8,0,-.4,.95,6,14,12.0),(24.9,0,-.4,.95,-6,14,11.6),(27.5,0,0,1.18,-24,13,11.0)]
def build():
    lights(1.8); cy(2.35,.12,(0,0,-.07),'pet',None,.03,96); cy(2.365,.04,(0,0,-.075),'glg',None,.008,96)
    BK=grp(None); BK.location=(0,1.15,0); b=grp(BK,True); building(b,'silw','emr').scale=(2.55,)*3; b.location=(0,0,1.02); q=grp(BK,True); q.location=(0,-.42,2.12); poly(rect(.92,.34,.09),.08,.016,'pet',0,q); lbl('bk',.24,0,0,.044,q,1.,'c')
    # the instalment : one block made of two parts
    S=1.42; Ha,Hb=.62,.93; A=grp(None); bx((S,S*.8,Hb),(0,0,Hb/2),'emr',A,.05); B=grp(None); bx((S,S*.8,Ha),(0,0,Ha/2),'amb',B,.05)
    fa=grp(A,True); fa.location=(0,-S*.4-.012,Hb/2); lbl('as',.215,.62,.15,.0,fa,1.); na=number(fa,'nw',.0,-.16,.36,'CENTER',.0,.016,'300'); fb=grp(B,True); fb.location=(0,-S*.4-.012,Ha/2); lbl('fa',.23,.60,0,.0,fb,.95); nb=number(fb,'npt',-.60,0,.34,'LEFT',.0,.016,'200')
    CV=grp(None); bx((S+.08,S*.8+.08,Ha+Hb+.08),(0,0,(Ha+Hb)/2),'pet3',CV,.07); bx((S+.10,S*.8+.10,.05),(0,0,Hb),'glg',CV,.01); fc=grp(CV,True); fc.location=(0,-S*.4-.052,.0); lbl('qs',.30,0,1.10,.0,fc,1.,'c'); nq=number(fc,'ng',0,.52,.52,'CENTER',.0,.02,'500')
    # nine instalments, same height, different inside
    CL=[]; n=9; HT=1.42
    for k in range(n):
        x=1.12-.28*k; r=.40*(1-(k/(n-1))**1.15)+.02; g=grp(None); g.location=(x,-.75,0); a=bx((.235,.44,HT*(1-r)-.008),(0,0,HT*(1-r)/2),'emr',g,.02); c_=bx((.235,.44,HT*r-.008),(0,0,HT*(1-r)+HT*r/2),'amb',g,min(.02,HT*r*.3)); CL.append((g,x))
    TG=[]
    for l,x in(('f1',1.12),('fl',-1.12)): g=grp(None,True); poly(rect(.76,.26,.08),.06,.012,'silw',0,g); lbl(l,.17,0,0,.032,g,.9,'c'); TG.append((g,x))
    nn=[]
    for x,z,m,v in((1.12,1.18,'npt','200'),(1.12,.42,'nw','300'),(-1.12,.70,'nw','490')): g=grp(None,True); number(g,m,0,0,.135,'CENTER',.0,.008,v); g.location=(x,-.982,z); nn.append(g)
    # two shelves in the books
    SH=[]
    for x,l,m in((.70,'ms','silw'),(-.70,'dn','silw')): g=grp(None); cy(.62,.14,(0,0,.07),'pet3',g,.03,64); cy(.632,.035,(0,0,.06),'gla' if x>0 else 'glg',g,.008,64); q=grp(g,True); q.location=(0,-.70,.10); q.rotation_euler=(PI/2-.35,0,0); poly(rect(1.10,.30,.09),.06,.014,m,0,q); lbl(l,.20,0,0,.034,q,.9,'c'); SH.append((g,x))
    ck=grp(None,True); check(ck,.30); dust(110,113)
    def apply(t):
        end=io((t-25.05)/.9) if t>20 else 0
        # bank stands behind, leaves for the columns
        bz=1-io((t-12.2)/.6)+ (io((t-25.0)/.7) if t>20 else 0); BK.scale=(1,1,max(.001,bz)); hide(BK,bz<.02); BK.location.z=0
        op=back((t-5.75)/.6,.9)*(1-end); cz=2.9*ei((t-5.7)/.45) if t<20 else 2.9*(1-eo((t-25.75)/.8)); CV.location=(0,-.35,.02+cz); cs=1 if cz<2.6 else max(.001,1-(cz-2.6)/.3); CV.scale=(cs,)*3; hide(CV,cz>2.88); nq.data.body=cnt(t,3.1,.8,500) if 3.0<t<20 else '500'
        # parts : split, shrink into column one, come back on the shelves
        sp_=back((t-5.95)/.6,1.0); g1=io((t-12.15)/.55); g2=back((t-20.55)/.6,1.0) if t>20.4 else 0
        if t<20.4:
            s_=1-g1; A.location=(0,-.35,.02); A.scale=(max(.001,s_),)*3; B.location=(0,-.35,.02+(Hb*s_)+.30*sp_*s_+.03*math.sin(t*2)*sp_); B.scale=(max(.001,s_),)*3; hide(A,t<5.7 or s_<.02); hide(B,t<5.7 or s_<.02)
            nb.data.body=cnt(t,6.6,.6,200) if t<8 else '200'; na.data.body=cnt(t,9.4,.6,300) if t<11 else '300'; na.hide_render=na.hide_render or t<9.35; fa.scale=(1,)*3
        else:
            fin=io((t-25.0)/.75); u=ei((t-21.05)/.35); v=ei((t-21.95)/.35); B.location=(lerp(.70,0,fin),lerp(-.75,-.35,fin),lerp(lerp(3.2,.15,u),.02+Hb,fin)); A.location=(lerp(-.70,0,fin),lerp(-.75,-.35,fin),lerp(lerp(3.2,.15,v),.02,fin)); s_=lerp(.68,1,fin); A.scale=B.scale=(s_,)*3; hide(B,t<21.05 or t>26.6); hide(A,t<21.95 or t>26.6); nb.data.body='200'; na.data.body='300'
        for k,(g,x) in enumerate(CL): a=12.55+.38*k; u=back((t-a)/.45,1.2); w=1-io((t-20.3-.03*k)/.4); s_=max(.001,min(u,9)*w); g.scale=(1,1,s_) if u>.02 else (.001,)*3; g.location=(x,-.75-.0*k,0); hide(g,t<a or w<.02); hl=(k==0 and 12.5<t<14.2) or (k==8 and 17.2<t<20.2); g.location.y=-.75-.10*(sm((t-17.3)/.4)*(1-sm((t-20.0)/.3)) if k==8 else 0)
        for i,(g,x) in enumerate(TG): a=(13.0,17.35)[i]; u=back((t-a)/.45,1.6)*(1-sm((t-20.2)/.25)); g.location=(x+(-.16 if i==0 else .16),-.95,1.68); g.scale=(max(.001,u),)*3; hide(g,u<.01)
        for i,g in enumerate(nn): a=(13.1,13.2,17.6)[i]; u=back((t-a)/.4,1.6)*(1-sm((t-20.1)/.2)); g.scale=(max(.001,u),)*3; g.location.y=-.982-(.10*(sm((t-17.3)/.4)) if i==2 else 0); hide(g,u<.01)
        for i,(g,x) in enumerate(SH): u=back((t-20.6-.15*i)/.5,1.3)*(1-io((t-25.0)/.45)); g.location=(x,-.75,0); g.scale=(max(.001,u),)*3; hide(g,u<.01)
        u=back((t-23.3)/.5,1.8)*(1-sm((t-24.9)/.25)); ck.location=(0,-.95,1.72); ck.scale=(max(.001,u),)*3; hide(ck,u<.01)
    return apply
main(globals())
