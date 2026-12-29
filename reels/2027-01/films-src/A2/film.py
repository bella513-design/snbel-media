from kit import *
NAME='شو في جوا السعر'; NF=750; BG=0
LAB={'t1':('الضريبة','#0B3B50'),'t2':('التكلفة','#ffffff'),'t3':('إيجار ورواتب','#ffffff'),'t4':('ربحك','#ffffff'),'dk':('دينار','#0B3B50',520),'dw':('دينار','#C9D6DC',520),'tag':('السعر','#0B3B50',700,'c'),'no':('مش إلك','#0B3B50',900,'c')}
CAP=[('شو في جوّا','السعر؟','g',0,2.3),('سعر البيع','<span class=n>1,160</span> دينار','g',2.7,5.75),('أول طبقة','الضريبة','g',6.05,8.6),('هاي','مش إلك!','a',8.72,9.65),('التكلفة','<span class=n>700</span> دينار','g',9.85,11.95),('الإيجار والرواتب','<span class=n>200</span> دينار','g',12.15,14.75),('بيضل إلك','<span class=n>100</span> بس!','g',15.0,17.3),('لو خصمت <span class=n>100</span>','بعتها بدون ربح','a',17.5,20.4),('اعرف شو جوّا','سعرك','g',20.7,23.85),('شو في جوّا','السعر؟','g',24.0,25)]
VO=[[322,.35,.90,2.24,.2],[322,2.7,2.62,3.68,.2],[322,3.8,3.98,6.0,.14],[322,6.1,6.30,7.78,.14],[322,7.75,7.98,8.84,.2],[322,8.85,9.18,9.82,.2],[322,9.95,10.10,10.92,.2],[322,10.95,10.98,11.76,.2],[322,12.2,11.96,13.44,.14],[322,13.8,13.5,14.04,.2],[322,15.05,14.28,15.16,.2],[322,16.05,15.22,16.0,.2],[322,17.55,16.18,17.6,.14],[322,19.1,17.7,18.75,.14],[322,20.75,19.1,20.55,.14],[322,22.2,20.8,22.24,.14]]
MUS=dict(style='synthwave',bpm=104,root=57,mode='min',prog=[0,5,2,6],seed=23,sec=[(0,2.4,'intro'),(2.4,17.4,'full'),(17.4,20.6,'break'),(20.6,23.9,'drop'),(23.9,25,'end')])
FX=[(2.3,'whoosh',.8),(2.45,'pop'),(2.5,'slide'),(2.62,'slide'),(2.74,'slide'),(4.0,'count',1,.9),(7.7,'count',1,.6),(8.85,'stamp',.7),(10.95,'count',1,.7),(13.75,'count',1,.4),(15.1,'shine'),(16.0,'count',1,.4),(16.9,'notes',.8,3),(17.5,'whoosh',1,.6),(18.25,'stamp'),(18.4,'whoosh',.9,.8),(19.1,'thud',.7),(20.7,'whoosh',.8,1.0),(21.6,'ding'),(23.0,'slide',.8),(23.15,'slide',.8),(23.35,'thud')]
FOG=[(9.6,23.0,.92)]
S=2.35; HH=[.44,1.62,.54,.34]; GP=.62    # tax, cost, rent, profit (top to bottom)
Zc=[]; z=sum(HH)
for h in HH: Zc.append(z-h/2); z-=h
Ze=[Zc[i]+GP*(3-i) for i in range(4)]
KEYS=[(0,0,0,1.35,-31,17,14.2),(2.1,0,0,1.4,-24,18,13.6),(3.8,0,0,2.3,-30,13,19.6),(5.8,0,0,2.3,-25,12,18.8),(6.9,.05,0,Ze[0]-.12,-15,13,13.0),(9.5,.05,0,Ze[0]-.12,-8,12,12.5),(10.6,0,0,Ze[1]+.05,13,9,13.7),(11.9,0,0,Ze[1]+.05,9,9,13.3),(12.9,0,0,Ze[2]+.05,-14,11,13.2),(14.7,0,0,Ze[2]+.05,-8,11,12.6),(15.7,0,0,Ze[3]+.18,12,14,12.8),(17.3,0,0,Ze[3]+.18,7,14,12.2),(18.4,0,0,Ze[3]+.25,2,13,12.4),(20.2,.05,0,Ze[2]-.05,-8,11,13.0),(21.6,0,0,2.3,-26,12,19.2),(22.8,0,0,2.2,-22,12,18.6),(24.1,0,0,1.38,-30,17,14.0),(25,0,0,1.35,-31,17,14.2)]
def build():
    lights(2.0); SL=[]; MT=['silw','pet2','pet','emr']; fy=-S/2-.012
    for i,h in enumerate(HH):
        e=grp(None); o=bx((S,S,h-.02),(0,0,0),MT[i],e,.045); f=grp(e,True); f.location=(0,fy,0); SL.append((e,f,o))
    N=[]; LL=[]; DN=[]
    def face(i,lab,lh,lx,ly,nm,v,nx,ny,sz,dn,ix,ic):
        f=SL[i][1]; LL.append(lbl(lab,lh,lx,ly,.012,f)); n=number(f,nm,nx,ny,sz,'RIGHT',.02,.03,v); w=width(n,v); DN.append(lbl(dn,sz*.46,nx-w-.09,ny-.03*sz,.012,f)); g=grp(f); g.location=(ix,0,.03); ic(g); N.append((n,g))
    def pct(g): cy(.20,.10,(0,0,.05),'ambf',g,.02,48,'z'); number(g,'npt',0,-.005,.17,'CENTER',.105,.012,'16%')
    def gear(g):
        for k in range(3): bx((.36,.30,.30),(-.02+.05*(k%2),-.36+.33*k,.17),['ambf','sil','emr'][k],g,.03); bx((.08,.31,.31),(-.02+.05*(k%2),-.36+.33*k,.17),'silw',g,.006)
    def ppl(g): a=person(g,'emr',.50); a.location=(.14,.02,.02); q=person(g,'amb',.44); q.location=(-.13,-.0,-.02)
    def nts(g): [setattr(bundle(g,k),'location',(.06*(k%2),-.02+.13*k,.24)) for k in range(3)]
    face(0,'t1',.24,1.03,0,'npt','160',.24,0,.28,'dk',-.90,pct); face(1,'t2',.34,.52,.30,'nw','700',.52,-.24,.56,'dw',.84,gear); face(2,'t3',.21,1.04,0,'nw','200',.02,0,.26,'dw',-.84,ppl); face(3,'t4',.22,1.04,0,'nw','100',.50,0,.25,'dw',-.80,nts)
    ns=SL[0][1]; st_=grp(ns); st_.location=(-.30,-.46,.10); st_.rotation_euler=(0,0,rad(9)); poly(rect(1.50,.46,.08),.04,.010,'amb',0,st_); lbl('no',.34,0,0,.028,st_,1.,'c')
    # ribbon and bow
    H=sum(HH); rb=grp(None); 
    for a in range(2): o=bx((S+.05,.30,H+.05) if a==0 else (.30,S+.05,H+.05),(0,0,H/2-.0),'ambf',rb,.02)
    bow=grp(None); bow.location=(0,0,H+.03)
    for sx in(-1,1): tube([(sx*(.05+.42*math.sin(PI*k/16)),-.02+.0*k,.05+.30*math.sin(PI*k/16)*math.cos(PI*k/16-.6)+.10*math.sin(PI*k/16)) for k in range(17)],.055,'amb',bow)
    sp(.12,(0,0,.08),'amb',bow)
    tg=grp(None,True); tg.location=(.45,-S/2-.16,2.35); tr_=grp(tg); poly(rnd_poly([(-.52,-.62),(.52,-.62),(.52,.18),(.22,.44),(-.22,.44),(-.52,.18)],.09),.05,.014,'silw',0,tr_); cy(.055,.06,(0,.27,.0),'ambf',tr_,.008,24); lbl('tag',.24,0,.02,.03,tr_,.9,'c'); nt=number(tr_,'nk',0,-.27,.34,'CENTER',.04,.02,'1,160')
    # the discount : a pair of blades of light, and a tag −100
    dc=grp(None,True); poly(rnd_poly([(-.62,-.24),(.62,-.24),(.62,.24),(-.62,.24)],.12),.06,.016,'amb',0,dc); number(dc,'npt',0,0,.36,'CENTER',.045,.02,'-100')
    dust(110,5)
    def apply(t):
        for i,(e,f,o) in enumerate(SL):
            u=back((t-2.45-.06*i)/.95,1.0)*(1-io((t-22.7-.05*(3-i))/.95)); zz=lerp(Zc[i],Ze[i],u)+.014*math.sin(t*1.8+i)*u; e.location.z=zz; e.rotation_euler.z=rad([4,-3,3,-2][i])*math.sin(PI*cl((t-2.45)/1.6))+0
        g=1-io((t-18.35)/.75)*(1-sm((t-20.9)/.9)); SL[3][0].scale=(max(.02,g),max(.02,g),max(.02,g)); SL[3][2].hide_render=g<.05
        fall=io((t-18.95)/.5)*(1-io((t-20.7)/.8)); 
        for i in range(3): SL[i][0].location.z-=.42*fall+.05*damp(t,19.42,18,8)
        ro=ei((t-2.2)/.35); rb.scale=(1+.25*ro,1+.25*ro,1); hr=(t>2.52 and t<23.62); q=back((t-23.62)/.3,1.6) if t>23.6 else 1; 
        for o in rb.children: o.hide_render=hr
        if t>23.6: rb.scale=(1,1,max(.02,q))
        bow.location.z=sum(HH)+.03+3.2*ei((t-2.2)/.7)*(1 if t<12 else 0); bow.scale=(max(.001,(1-sm((t-2.5)/.4)) if t<12 else back((t-23.75)/.4,1.8)),)*3
        up=back((t-2.45)/.95,1.0)*(1-io((t-22.7)/.95)); tg.location=(lerp(.45,.98,up),-S/2-.20,lerp(2.35,Ze[0]+1.12,up)); tr_.rotation_euler=(0,.18*math.sin(t*1.3),.07*math.sin(t*2.1)+.25*damp(t,2.5,8,1.6)); tr_.scale=(1-.0*up,)*3; nt.data.body=cnt(t,3.9,.9,1160) if 3.9<t<5 else '1,160'
        k=sm((t-6.0)/.5)*(1-sm((t-21.0)/.6)); tg.scale=(max(.001,1-k),)*3
        for i,(t0,v) in enumerate(((7.7,160),(10.95,700),(13.75,200),(16.0,100))): N[i][0].data.body=cnt(t,t0,[.6,.7,.4,.4][i],v); N[i][1].scale=(max(.001,back((t-t0+.55)/.5,1.8)),)*3; N[i][0].hide_render=t<t0-.02 or t>24.2; DN[i].hide_render=t<t0-.02 or t>24.2; LL[i].hide_render=t<[6.1,9.9,12.2,15.05][i]-.3 or t>24.2; N[i][1].scale=(max(.001,back((t-t0+.55)/.5,1.8)*(1-sm((t-23.6)/.3))),)*3
        N[3][0].data.body=cnt(t,16.0,.4,100) if t<18.3 else cnt(t,18.35,.5,0,v0=100) if t<20.8 else '100'
        q=back((t-8.85)/.3,2.2)*(1-sm((t-22.6)/.3)); st_.scale=(max(.001,q),)*3
        a=eo((t-17.5)/.75); b_=sm((t-18.9)/.4); dc.location=(lerp(2.6,.0,a),-S/2-.55,lerp(Ze[3]+1.5,Ze[3]+.02,a)+.0); dc.rotation_euler=(PI/2,0,rad(-10)*(1-a)); dc.scale=(max(.001,(1.0+.25*math.exp(-abs(t-18.3)*9))*(1-b_)*(1 if t>17.45 else 0)),)*3
    return apply
main(globals())
