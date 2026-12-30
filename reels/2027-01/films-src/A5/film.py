from kit import *
NAME='شو في جوا الربح'; NF=810; BG=1; NOTE=True
LAB={'sa':('المبيعات','#EAF4F2',800,'c'),'l0':('تكلفة البضاعة','#EAF4F2',1200,'c'),'l1':('إيجار ورواتب','#0B3B50',1100,'c'),'l2':('مصاريف صغيرة','#0B3B50',1200,'c'),'pf':('ربحك','#EAF4F2',600,'c')}
CAP=[('شو في جوّا','الربح؟','g',0,2.7),('بعت بـ10,000','بس مش ربحك!','a',3.0,6.45),('شيل تكلفة البضاعة','6,000 دينار','a',6.8,9.8),('شيل الإيجار والرواتب','2,500 دينار','a',10.1,13.2),('شيل المصاريف الصغيرة','500 دينار','a',13.5,16.25),('بيضل بالنص','1,000 دينار','g',16.6,20.6),('كل طبقة بتصغّرها','بتكبّر ربحك','g',20.9,24.8),('شو في جوّا','الربح؟','g',25.0,27)]
VO=[]
MUS=dict(style='afro',bpm=106,root=56,mode='min',prog=[0,3,5,4],seed=103,sec=[(0,2.9,'intro'),(2.9,6.6,'soft'),(6.6,16.3,'full'),(16.3,20.7,'break'),(20.7,24.9,'drop'),(24.9,27,'end')])
FX=[(3.2,'pop'),(3.4,'count',1,.8),(5.2,'bell',.7),(6.95,'motor',.7,.6),(7.3,'thud',.7),(7.9,'count',.9,.6),(10.25,'motor',.7,.6),(10.6,'thud',.7),(11.3,'count',.9,.6),(13.65,'motor',.6,.5),(14.0,'pop'),(14.5,'count',.8,.4),(16.6,'boom',.8),(17.3,'shine'),(17.5,'count',1,.6),(21.2,'rise',.8,1.2),(22.6,'ding'),(24.8,'whoosh',.9,.8),(25.9,'thud',.8)]
R=1.36; RR=[R,.632*R,.387*R,.316*R]; H=1.55
T0=(6.95,10.25,13.65)
KEYS=[(0,0,0,.95,-20,29,12.0),(2.5,0,0,.95,-11,28,11.3),(4.2,0,0,1.00,4,22,11.6),(6.4,0,0,1.00,10,22,11.3),(8.2,0,-.3,.90,-6,26,13.0),(9.7,0,-.3,.90,-11,26,12.6),(11.5,0,-.3,.90,8,25,12.8),(13.1,0,-.3,.90,12,25,12.4),(14.8,0,-.3,.95,-6,22,10.8),(16.1,0,-.3,.95,-10,22,10.4),(17.8,0,0,1.02,8,15,8.8),(20.4,0,0,1.02,18,14,8.3),(22.4,0,0,1.10,-6,20,12.4),(24.6,0,0,1.10,-14,21,12.0),(27,0,0,.95,-20,29,12.0)]
def build():
    lights(1.7); cy(2.6,.12,(0,0,-.07),'pet',None,.03,96); cy(2.615,.04,(0,0,-.075),'glg',None,.008,96)
    def arc(r0,r1,a0,a1,n=40): return [(r1*math.cos(rad(a0+(a1-a0)*k/n)),r1*math.sin(rad(a0+(a1-a0)*k/n))) for k in range(n+1)]+[(r0*math.cos(rad(a1-(a1-a0)*k/n)),r0*math.sin(rad(a1-(a1-a0)*k/n))) for k in range(n+1)]
    SH=[]
    for i,(m,tm) in enumerate((('pet3','sil'),('silw','emd'),('amb','silw'))):
        h=H+.05*i; hv=[]
        for s_ in(1,-1):
            g=grp(None); a0=-90 if s_>0 else 90; o=poly(arc(RR[i+1]+.012,RR[i]-.012,a0+.4,a0+179.6),h,.028,m,h/2,g); q=poly(arc(RR[i+1]+.03,RR[i]-.03,a0+1,a0+179),.03,.008,tm,h+.012,g); hv.append((g,s_))
        SH.append(hv)
    co=grp(None); cy(RR[3]-.012,H+.16,(0,0,(H+.16)/2),'emr',co,.045,72); [cy(RR[3]-.002,.03,(0,0,z),'glg',co,.006,72) for z in(.40,.80,1.20)]; q=grp(co,True); q.rotation_euler=(0,0,0); q.location=(0,0,H+.175); number(q,'nw',0,0,.42,'CENTER',.0,.012,'$' if 0 else '')
    gl=cy(.62,.02,(0,0,.012),'glg',None,.004,72)
    # tags
    def tag(m,l,n,nm,w=1.62): g=grp(None,True); poly(rect(w,.70,.12),.09,.02,m,0,g); lbl(l,.225,0,.16,.05,g,1.,'c'); k=number(g,nm,0,-.15,.31,'CENTER',.05,.014,n); return g,k
    ts,ns=tag('pet','sa','10,000','ng'); tl=[tag('pet','l0','-6,000','na'),tag('silw','l1','-2,500','ambf'),tag('amb','l2','-500','npt')]; tp,np_=tag('pet','pf','1,000','ng')
    cr=grp(None,True); cross(cr,.30)
    up_=grp(None,True); poly(rnd_poly([(0,.34),(.30,.012),(.12,.04),(.12,-.32),(-.12,-.321),(-.12,.043),(-.30,.015)],.03),.10,.02,'ng',0,up_)
    dust(110,61)
    def apply(t):
        cl_=io((t-24.75)/1.1); wob=1+.012*math.sin(t*2)*(t<2.5)
        for i,hv in enumerate(SH):
            a=T0[i]; op=back((t-a)/.8,.8); out=io((t-a-2.55)/.6); bk=io((t-21.0-.12*i)/.9); 
            for g,s_ in hv:
                if t<a+3.3: x=s_*(1.02-.12*i)*op; y=-.10*op; z=-2.6*out; sc=1; rz=s_*rad(16)*op
                else: x=s_*lerp(1.60-.24*i,0,cl_)*1.0; y=lerp(.35-.30*i,0,cl_); z=lerp(-2.6,0,bk); sc=lerp(.62,1,cl_); rz=s_*rad(18)*(1-cl_)
                if t>26.0: x=y=0; z=0; sc=1; rz=0
                g.location=(x,y,z); g.scale=(sc,sc,sc); g.rotation_euler=(0,0,rz); hide(g,z<-2.0)
            g,_=tl[i]; u=back((t-a-.55)/.45,1.5)*(1-sm((t-a-2.5)/.3)); g.scale=(max(.001,u),)*3; g.location=(0,-1.62,.62+.02*math.sin(t*2)); g.rotation_euler=(PI/2-.12,0,.03*math.sin(t*1.4)); hide(g,u<.01)
        for i,v in enumerate((6000,2500,500)): n=tl[i][1]; a=T0[i]+.95; n.data.body='-'+cnt(t,a,.6,v) if a-.5<t<a+.7 else '-'+f'{v:,}'
        u=back((t-3.1)/.5,1.5)*(1-sm((t-6.5)/.3)); ts.scale=(max(.001,u),)*3; ts.location=(0,-1.62,.72); ts.rotation_euler=(PI/2-.12,0,.03*math.sin(t*1.4)); hide(ts,u<.01); ns.data.body=cnt(t,3.35,.8,10000)
        u=back((t-5.15)/.4,2)*(1-sm((t-6.5)/.3)); cr.scale=(max(.001,u*.95),)*3; cr.location=(.80,-1.74,1.14); cr.rotation_euler=(PI/2-.1,0,.2*damp(t,5.2,18,5)); hide(cr,u<.01)
        gr=back((t-21.3)/1.3,.8)*(1-io((t-24.6)/.7)); pl=1+.05*math.exp(-3*max(0,t-16.8))*math.sin((t-16.8)*14)*(t>16.8); co.scale=(pl*(1+.55*gr),pl*(1+.55*gr),1+.18*gr); co.rotation_euler=(0,0,0)
        gv=sm((t-16.5)/.5)*(1-sm((t-24.6)/.5)); gl.scale=(max(.001,gv*(1+.5*gr+.05*math.sin(t*4))),)*2+(1,); gl.hide_render=gv<.01
        u=back((t-17.2)/.5,1.5)*(1-sm((t-24.5)/.3)); tp.scale=(max(.001,u*.86),)*3; tp.location=(0,-.82-.40*gr,.62); tp.rotation_euler=(PI/2-.10,0,.03*math.sin(t*1.4)); hide(tp,u<.01); np_.data.body=cnt(t,17.4,.6,1000) if t<19 else cnt(t,21.4,1.1,1800,v0=1000)
        u=back((t-22.4)/.45,1.8)*(1-sm((t-24.5)/.3)); up_.scale=(max(.001,u),)*3; up_.location=(0,-.2,2.32+.05*math.sin(t*4)); hide(up_,u<.01)
    return apply
main(globals())
