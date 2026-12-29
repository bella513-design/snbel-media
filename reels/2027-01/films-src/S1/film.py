from kit import *
import ui
NAME='شو في جوا سنبل'; NF=930; BG=1; NOTE=True
LAB={'db':('قاعدة بيانات شركتك','#ffffff',1700,'c'),'c1':('المبيعات','#fff'),'only':('لحالها','#46E6AE',700,'c')}
IMG={'u0':ui.dash(),'u1':ui.sales(),'u2':ui.supp(),'u3':ui.cheq(),'u4':ui.income(),'u5':ui.roles()} if MODE=='tex' else {}
CAP=[('شو في جوّا','سُنْبُل؟','g',0,2.35),('شاشة وحدة، وراها','شركة كاملة','g',2.75,5.55),('المبيعات','مين دفع ومين لسا','g',5.85,9.45),('الموردين','شو عليك وإيمتى','g',9.75,12.35),('البنوك والشيكات','بمواعيدها','g',12.65,14.95),('التقارير','ربحك ومصاريفك','g',15.2,18.55),('كل موظف','بيشوف شغله بس','g',18.8,21.25),('قاعدة بيانات','لشركتك لحالها','a',21.5,24.6),('سُنْبُل','شركتك بشاشة وحدة','g',24.85,29.7),('شو في جوّا','سُنْبُل؟','g',29.85,31)]
VO=[[321,.35,.78,2.30,.2],[321,2.75,2.70,5.42,.16],[321,5.9,5.62,6.75,.2],[321,7.05,6.92,9.45,.14],[321,9.8,9.72,10.68,.2],[321,10.75,10.78,12.18,.14],[321,12.7,12.5,14.65,.14],[321,15.25,14.84,15.75,.2],[321,16.25,15.98,18.35,.14],[321,18.85,18.55,20.86,.14],[321,21.55,21.05,24.0,.14],[321,24.95,24.1,24.9,.2],[321,25.85,24.98,26.88,.14]]
T=[2.6,5.7,9.6,12.5,15.05,18.65,21.35]; TB=24.7
MUS=dict(style='future',bpm=100,root=57,mode='maj',prog=[0,4,5,3],seed=11,sec=[(0,2.6,'intro'),(2.6,5.6,'soft'),(5.6,21.2,'full'),(21.2,24.8,'dark'),(24.8,29.6,'drop'),(29.6,31,'end')])
FX=[(2.45,'whoosh',1,.9),(2.7,'shine')]+[(t,'slide') for t in T[1:]]+[(6.6,'pop'),(8.2,'ding'),(11.0,'bell',.7),(13.4,'coins',1,3),(16.1,'count',1,.8),(19.6,'click'),(21.4,'boom',.8),(22.6,'ding'),(24.75,'whoosh',1.2,1.0),(26.0,'shine'),(29.3,'thud')]
FOG=[(5.7,24.4,.0)]
SW,SH=2.2,3.2; Y=[-2.35,-1.5,-.65,.2,1.05,1.9]; ZC=2.0
KEYS=[(0,0,0,ZC,-24,7,12.6),(2.2,0,0,ZC,-17,8,12.0),(3.9,.12,-.1,ZC+.2,-42,17,24.0),(5.4,.12,-.1,ZC+.2,-38,16,23.2)]
for i,(a,b) in enumerate(zip(T[1:6],T[2:7])):
    s_=1 if i%2 else -1; KEYS+=[(a+.85,s_*.06,Y[i+1],ZC+.02,s_*15,7,11.9),(b-.1,s_*.06,Y[i+1],ZC+.02,s_*8,6,11.4)]
KEYS+=[(22.5,0,3.0,1.55,-20,15,12.2),(24.4,0,3.0,1.55,-10,14,11.6),(26.3,.12,-.1,ZC+.2,-38,15,23.6),(27.9,.12,-.1,ZC+.2,-33,13,22.6),(29.4,0,0,ZC,-26,8,13.0),(31,0,0,ZC,-24,7,12.6)]
FST=.7
def build():
    G=[]; lights(2.2)
    dev=grp(None,True); o=slab('bez',SW+.20,SH+.20,.22,.12,.03,M('dark'),0); o.parent=dev; o.location=(0,0,-.09); q=slab('rim',SW+.24,SH+.24,.24,.07,.02,M('sil'),0); q.parent=dev; q.location=(0,0,-.10); cy(.03,.012,(0,SH/2+.05,-.03),'glg',dev,.003,16); dev.location=(0,0,ZC)
    for i in range(6):
        e=grp(None,True); o=slab('sh',SW,SH,.13,.045,.012,M('silw'),0); o.parent=e; o.location=(0,0,-.024); dec(f'u{i}',SW,SW*1600/1100,0,0,.004,e,.24,.6); G.append(e)
    # pop-outs in front of each sheet
    P=[]
    p=grp(G[1]); p.location=(.70,-1.34,.16); check(p,.28); P.append(p)
    p=grp(G[2]); p.location=(-.66,-1.34,.16); poly(rect(.78,.80,.10),.10,.025,'silw',.05,p); poly(rnd_poly([(-.39,.16),(.39,.16),(.39,.40),(-.39,.40)],[.01,.01,.10,.10]),.115,.02,'amb',.055,p); d5=number(p,'npt',0,-.12,.46,'CENTER',.105,.02,'5'); [cy(.035,.16,(x,.42,.08),'sil',p,.01,20,'y') for x in(-.2,.2)]; P.append(p)
    p=grp(G[3]); p.location=(-.66,-1.30,.14); building(p,'emd','emr').scale=(1.05,)*3; P.append(p)
    p=grp(G[4]); p.location=(0,-1.52,.10); B=bars(p,[.18,.26,.22,.36,.32,.48,.62],.20,.07); P.append(p)
    p=grp(G[5]); p.location=(0,-1.40,.16); lk,_=lock(p,'ambf',.85); P.append(p)
    # the database at the back
    db=grp(None); db.location=(0,3.0,0); rings=[]
    for k in range(3): r_=cy(1.02,.50,(0,0,.62+.62*k),'emd',db,.07,96); g1=cy(1.035,.07,(0,0,.62+.62*k-.11),'glg',db,.02,96); rings.append((r_,g1)); [sp(.035,(.98*math.sin(a),-.98*math.cos(a)-.02,.62+.62*k+.10),'glw',db,seg=12) for a in(.45,.58,.71)]
    dl=lbl('db',.27,0,-1.16,2.72,None,1.0,'c'); dl.rotation_euler=(PI/2,0,0); dl.location=(0,3.0-1.10,2.62); sd=grp(db,True); sd.location=(0,-1.13,1.22); shield(sd,'amb').scale=(1.5,)*3; ck=tube([(-.17,.0,.20),(-.04,-.15,.20),(.22,.18,.20)],.045,'npt',sd)
    dust(120,8,2.6,7.5)
    def apply(t):
        ex_=back((t-T[0])/1.05,.9)*(1-io((t-28.3)/1.05)); bob=lambda i:.018*math.sin(t*1.7+i)*sm((t-3.6)/.6)*(1-sm((t-28)/.5))
        fl=.02*math.sin(t*1.5)*(1-sm((t-29.5)/1.2)); dev.location=(0,Y[5]*ex_*0+2.25*ex_*.0+(.16)*(1-0),ZC+fl); hide=sm((t-T[6]+.2)/.8)*(1-sm((t-TB)/.8))
        for i,e in enumerate(G):
            y=lerp(.13-.045*(5-i)*.5,Y[i],ex_); up=0
            for k,t0 in enumerate(T[1:7]):
                if i<=k: up=max(up,(5.2 if i==k else 5.2)*io((t-t0)/.75))
            up*=1-io((t-TB-.05*(5-i))/.95); e.location=(0,y,ZC+(.10*(i-2.5)*ex_)+up+bob(i)+fl*(1-ex_)); e.rotation_euler=(PI/2+.10*min(1,up/2),0,0)
        dev.location.y=lerp(.16,2.45,ex_); dev.location.z=ZC+.30*ex_+fl
        for o in dev.children_recursive: o.hide_render=False
        dev.location.z+=5.4*hide
        for k,(p,t0) in enumerate(zip(P,(6.6,10.6,13.3,16.0,19.5))):
            q=back((t-t0)/.55,2.)*(1-sm((t-TB-.6)/.3)*0); p.scale=(max(.001,q*(1-sm((t-28.2)/.35))),)*3; p.rotation_euler=(0,.25*math.sin(t*1.4+k),0)
        setbars(B,[back((t-16.1-.08*k)/.5,1.6) for k in range(7)]); d5.data.body='5' if t<11.35 else '12' if t<11.75 else '20'
        q=back((t-T[6]-.05)/.9,1.0)*(1-io((t-TB)/.6)); db.scale=(max(.001,q),)*3; dl.scale=(max(.001,back((t-21.9)/.5,1.4)*(1-sm((t-TB)/.3))),)*3; db.rotation_euler=(0,0,0); sd.scale=(max(.001,back((t-22.5)/.5,2.)),)*3
        for k,(a,b) in enumerate(rings): z=.62+.62*k+1.3*(1-back((t-T[6]-.10*k)/.6,1.1)) if t<TB else .62+.62*k; a.location.z=z; b.location.z=z-.11
    return apply
main(globals())
