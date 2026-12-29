import sys,math,random,os,time; sys.path.insert(0,'/home/claude/worlds'); from lib import *
import numpy as np
W,H,S,OUT,FR=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]; D='/home/claude/worlds/salary/'
s,c=init(W,H,S,('#04161e',.35)); PI=math.pi; rad=math.radians
FPS=30; NF=975; V=Vector
cl=lambda x:max(0.,min(1.,x)); sm=lambda x:cl(x)**2*(3-2*cl(x)); eo=lambda x:1-(1-cl(x))**3
def io(x): x=cl(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x,k=1.2): x=cl(x); return 1+(k+1)*(x-1)**3+k*(x-1)**2
# ---- materials
ENV=mat('env','#0C7A57',.52,0,coat=.12,bump=(320,.05,(1,1,1),.05)); ENV2=mat('env2','#0A6A4B',.52,0,coat=.12); ENV3=mat('env3','#11906A',.50,0,coat=.15)
DARK=mat('dark','#0c1c22',.34,.8,coat=.35,bump=(400,.05,(1,1,1),.06)); SILP=mat('silp','#dfe8ec',.55,0,coat=.1); EMR=mat('emr','#0FB67C',.18,.2,coat=1,em=.12); SIL=mat('sil','#C9D6DC',.24,1); SILW=mat('silw','#E6EEF1',.35,.1,coat=.6)
AMB=mat('amb','#F2A230',.20,.25,coat=1,em=.22); AMBF=mat('ambf','#E0962B',.22,1); FRE=mat('fre','#0c8f62',.25,1,coat=.5); BLK=mat('blk','#05080a',.45,.2); PET=mat('pet','#0B3B50',.4,.3,coat=.4)
NK=mat('nk','#0B8F63',.35,0,em=.12); NW=mat('nw','#ffffff',.35,0,em=.35); NG=mat('ng','#25D99A',.3,0,em=.7); NA=mat('na','#FFB43C',.3,0,em=.8); GLA=mat('gla','#FF9A1F',.3,0,em=7); GLG=mat('glg','#2BE7A4',.3,0,em=6)
FONT=bpy.data.fonts.load('/home/claude/tajawal/Tajawal-900Black.ttf')
def rnd_poly(P,r,n=8):
    Q=[]; L=len(P)
    for i in range(L):
        p=V((*P[i],0)); a=(V((*P[i-1],0))-p); b=(V((*P[(i+1)%L],0))-p); ri=min(r[i] if isinstance(r,(list,tuple)) else r,a.length*.45,b.length*.45); a=p+a.normalized()*ri; b=p+b.normalized()*ri
        for k in range(n+1): u=k/n; q=a*(1-u)**2+p*2*u*(1-u)+b*u*u; Q.append((q.x,q.y))
    return Q
def poly(P,t,bev,m,z=0,e=None):
    cu=bpy.data.curves.new('p','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(.0005,t/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=3; cu.offset=-bev
    sp=cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u=True
    for p,(x,y) in zip(sp.points,P): p.co=(x,y,0,1)
    o=link(bpy.data.objects.new('p',cu)); cu.materials.append(m); bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    for p in o.data.polygons: p.use_smooth=abs(p.normal.z)<.999
    o.select_set(False); o.location.z=z; o.parent=e; return o
def grp(par_=None,up=True): e=empty((0,0,0),par_); e.rotation_euler=(PI/2,0,0) if up else (0,0,0); return e
def dec(name,w,h,x,y,z,e,em=.9,rough=.45): return par(decal(imgmat(D+name+'.png',rough,em,True,.3),w,h,(x,y,z)),e)
def lbl(name,wpx,hh,xr,y,z,e,em=.9):  # right-aligned label: hh = plane height for 230px texture
    w=hh*wpx/230; return dec(name,w,hh,xr-w/2,y,z,e,em)
# ---- envelope (local: x right, y up, z to the viewer)
EW,EH=3.1,2.0; EV=grp(); DZ=.42
BK=poly(rnd_poly([(-EW/2,0),(EW/2,0),(EW/2,EH),(-EW/2,EH)],.06),.03,.008,ENV,0,EV)
FT=grp(EV,False)
poly(rnd_poly([(-EW/2,0),(.10,EH*.52),(-EW/2,EH)],[.06,.10,.05]),.022,.007,ENV2,-.012,FT); poly(rnd_poly([(EW/2,0),(EW/2,EH),(-.10,EH*.52)],[.06,.05,.10]),.022,.007,ENV2,-.012,FT)
poly(rnd_poly([(-EW/2,0),(EW/2,0),(0,EH*.60)],[.06,.06,.16]),.024,.008,ENV,.014,FT)
SIDES=[]
for x in (-1,1): o=box((.02,EH-.04,1),(0,0,0),ENV2,.004); o.location=(x*(EW/2-.012),EH/2,0); o.parent=EV; SIDES.append(o)
o=box((EW-.04,.02,1),(0,0,0),ENV2,.004); o.location=(0,.012,0); o.parent=EV; SIDES.append(o)
FL=grp(EV,False); FH=1.22; fp=rnd_poly([(-EW/2+.01,0),(0,-FH),(EW/2-.01,0)],[.03,.17,.03])
poly(fp,.022,.007,ENV3,0,FL)
o=poly(rnd_poly([(-EW/2+.16,-.05),(0,-FH+.13),(EW/2-.16,-.05)],[.03,.15,.03]),.004,.001,mat('lin0','#0F5A52',.5),-.0125,FL)
M=imgmat(D+'lin.png',.5,.15,False,.3); o.data.materials.clear(); o.data.materials.append(M); ul=o.data.uv_layers.new()
for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; ul.data[l.index].uv=(v.x/EW+.5,v.y/FH+1)
SEAL=grp(FL,False); SEAL.location=(0,-FH+.30,.016)
for r_,h_,m_ in ((.235,.05,AMBF),(.175,.075,AMB),(.06,.10,AMBF)): par(cyl(r_,h_,(0,0,h_/2),m_,.012,64),SEAL)
for k in range(24): a=2*PI*k/24; par(sphere(.022,(.205*math.cos(a),.205*math.sin(a),.05),AMBF,seg=12),SEAL)
# secret pocket on the back
PK=poly(rnd_poly([(-1.42,.06),(1.42,.06),(1.42,1.52),(-1.42,1.52)],.08),.024,.008,ENV3,-.17,EV)
PKG=par(box((2.62,.012,.012),(0,0,0),GLA,.003),EV); PKG.location=(0,1.527,-.165)
pd=dec('pk',1.7,.34,0,.86,-.186,EV,.5); pd.rotation_euler=(0,PI,0)
# ---- cards
CW,CH=2.72,1.86
def frame_plate(e,m,fm): 
    o=slab('pl',CW,CH,.16,.06,.016,m,0); o.parent=e; o.location=(0,-CH/2,0)
    o=slab('pf',CW+.03,CH+.03,.175,.034,.010,fm,0); o.parent=e; o.location=(0,-CH/2,-.02)
def number(e,m,x,y,sz):
    t=bpy.data.curves.new('n','FONT'); t.font=FONT; t.size=sz; t.align_x='RIGHT'; t.align_y='CENTER'; t.extrude=.028; t.bevel_depth=.006; t.bevel_resolution=2; t.materials.append(m); o=link(bpy.data.objects.new('n',t)); o.location=(x,y,.055); o.parent=e; return o
XR=.50; CARDS=[]
def card(m,fm,label,lw,nm,final,dn,lh=.33):
    e=grp(); frame_plate(e,m,fm); L0=lbl(label,lw,lh,XR,-.30,.036,e); n=number(e,nm,XR,-.74,.60); n.data.body=final; bpy.context.view_layer.update(); w=n.dimensions.x
    L1=lbl(dn,520,.27,XR-w-.12,-.80,.036,e); ic=grp(e,False); ic.location=(.93,-.56,.05); return dict(e=e,n=n,final=final,ic=ic,lb=(L0,L1))
C1=card(SILP,SIL,'l1',1400,NK,'600','dK'); sl=dec('slip',CW-.1,(CW-.1)*1520/2160,0,-CH/2-.02,.033,C1['e'],0)
C2=card(DARK,FRE,'l2',1400,NW,'-45','dW'); C3=card(DARK,SIL,'l3',1400,NW,'-100','dW'); C4=card(PET,FRE,'l4',1400,NG,'455','dG'); C5=card(PET,AMBF,'l5',1400,NA,'+85.5','dA')
CARDS=[C1,C2,C3,C4,C5]
# icon 1 person
i=C1['ic']; par(sphere(.165,(0,.17,.10),EMR),i); o=par(sphere(.30,(0,-.24,.06),EMR,(1,.95,.45)),i)
import bmesh
def half(o,axis,keep):
    bm=bmesh.new(); bm.from_mesh(o.data); no=[0,0,0]; no[axis]=1; g=bm.verts[:]+bm.edges[:]+bm.faces[:]; r=bmesh.ops.bisect_plane(bm,geom=g,plane_co=(0,0,0),plane_no=no,clear_inner=keep>0,clear_outer=keep<0); ed=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]; bmesh.ops.holes_fill(bm,edges=ed); bm.to_mesh(o.data); bm.free()
half(o,1,1); o.location.y=-.30
# icon 2 umbrella
i=C2['ic']; UM=grp(i,False); UM.rotation_euler=(0,0,rad(-14)); UM.location=(.02,-.02,.14)
n=48; mr=9; R=.40; v=[(0,R*.86,0)]; f=[]; mi=[]
for j in range(1,mr+1):
    a=PI/2*j/mr
    for k in range(n): th=2*PI*k/n; sc_=1-.07*(j/mr)**3*abs(math.cos(4*th))*0; dy=.045*(j/mr)**4*abs(math.sin(4*th)); v.append((R*math.sin(a)*math.cos(th),R*.86*math.cos(a)+dy,R*math.sin(a)*math.sin(th)))
for k in range(n): f.append((0,1+(k+1)%n,1+k)); mi.append((k*8//n)%2)
for j in range(mr-1):
    for k in range(n): A=1+j*n; f.append((A+k,A+(k+1)%n,A+n+(k+1)%n,A+n+k)); mi.append((k*8//n)%2)
me=bpy.data.meshes.new('um'); me.from_pydata(v,[],f); me.materials.append(EMR); me.materials.append(SILW)
for p,q in zip(me.polygons,mi): p.material_index=q; p.use_smooth=True
DOME=link(bpy.data.objects.new('um',me)); DOME.parent=UM; so=DOME.modifiers.new('s','SOLIDIFY'); so.thickness=.012
cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.020; cu.bevel_resolution=4; cu.use_fill_caps=True; pts=[(0,.40),(0,-.34)]+[(.075-.075*math.cos(a),-.34-.075*math.sin(a)) for a in [PI*q/10 for q in range(1,11)]]; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
for p,(x,y) in zip(sp.points,pts): p.co=(x,y,0,1)
cu.materials.append(SIL); o=link(bpy.data.objects.new('h',cu)); o.parent=UM
# icon 3 coins
i=C3['ic']; COI=[]
for k in range(6):
    o=cyl(.27,.075,(0,0,0),SIL,.014,64); o.rotation_euler=(PI/2,0,0); o.location=(.02*math.sin(k*2),-.38+.085*k,.27+.012*math.cos(k*3)); o.parent=i; COI.append((o,o.location.copy()))
# icon 4 banknotes
i=C4['ic']; NOTE=mat('note','#17A877',.5,0,coat=.1); NT=[]
for k in range(4):
    e=grp(i,False); e.location=(0,-.36+.135*k,.24); e.rotation_euler=(rad(16),rad([-14,-20,-9,-17][k]),0); par(box((.66,.115,.36),(0,0,0),NOTE,.012),e); par(box((.13,.121,.368),(0,0,0),SILW,.008),e); par(cyl(.075,.124,(0,0,0),EMR,.004,32),e).rotation_euler=(PI/2,0,0); NT.append((e,e.location.copy()))
# icon 5 building
i=C5['ic']; par(box((.44,.74,.24),(0,-.03,.13),AMBF,.02),i); par(box((.52,.05,.30),(0,.36,.13),AMB,.012),i); par(box((.12,.18,.03),(0,-.31,.26),BLK,.006),i)
for a in range(3):
    for b in range(3):
        if b==0 and a==1: continue
        par(box((.085,.10,.02),(-.13+.13*a,-.13+.18*b,.255),mat(f'w{a}{b}','#FFF0CF',.3,0,em=1.6),.004),i)
# ---- dust, camera, bg, lights
random.seed(8); d1=mat('d1','#7fffd0',.5,0,em=3.5); d2=mat('d2','#ffd08a',.5,0,em=3.5)
for k in range(130):
    a=random.uniform(0,2*PI); q=random.uniform(2.3,7.5); sphere(random.uniform(.006,.017),(q*math.cos(a),q*math.sin(a),random.uniform(-3,9)),random.choice((d1,d1,d2)),seg=8)
LENS=85; cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); link(cam); s.camera=cam; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36; cam.data.lens=LENS; cam.data.shift_y=.085; cam.data.dof.use_dof=True; cam.data.clip_end=200
bgd=46; hh=36/LENS*bgd; M=bpy.data.materials.new('bg'); M.use_nodes=True; N=M.node_tree; N.nodes.clear(); t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'bg.png'); BGE=N.nodes.new('ShaderNodeEmission'); BGE.inputs[1].default_value=.42; ot=N.nodes.new('ShaderNodeOutputMaterial'); N.links.new(t.outputs[0],BGE.inputs[0]); N.links.new(BGE.outputs[0],ot.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1); b=bpy.context.object; b.data.materials.append(M); b.parent=cam; b.location=(0,.085*hh,-bgd); b.scale=(hh*9/16*1.02,hh*1.02,1); b.visible_shadow=b.visible_diffuse=b.visible_glossy=False
area((-5,-6,9.5),(0,0,2.4),760,3.4,3.4,'#fff6ea'); area((6,-2.5,4),(0,0,2.4),520,1.2,7,'#3dffb8'); area((-6.5,-1,1.5),(0,0,2),200,1.2,6,'#d9f3ff'); area((1.5,-10,2.5),(0,0,2.2),300,7,2,'#e8f8ff'); area((0,2,11),(0,0,4),420,6,2,'#d5fff0')
BA=area((5,8,6.5),(0,0,2.2),760,3.6,3.6,'#fff1da'); BB=area((-6.5,5,2.5),(0,0,2),300,1.2,7,'#ffd092'); BC=area((1,10,2.5),(0,0,2.2),260,6,2,'#eafff6')
s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=96
# ---- timing
T1,T2,T3,T4,T5=2.45,4.75,8.75,12.85,19.35; TUP=24.2; TC=28.75
L=[T1,T2,T3,T4]
def slot(k,t):
    """top of card k (0..3)"""
    IN=1.93; a=back((t-L[k])/.85,1.1); z=IN+(3.02-IN)*a
    for q in range(k+1,4): z+=1.0*back((t-L[q]-.02)/.85,.8)
    d=TC+.16*k; u=io((t-d)/.95); return z*(1-u)+IN*u
def bob(k,t): return .016*math.sin(t*1.9+k*1.4)*sm((t-L[k]-.9)/.6)*(1-sm((t-TC+.3)/.4))
YS=[.27,.09,-.09,-.27]
def openv(t): return sm((t-1.95)/.7)*(1-sm((t-31.05)/.6))
KEYS=[(0,0,0,1.05,-22,12,15.6),(1.9,0,0,1.2,-15,13,14.9),(3.3,0,0,2.15,14,12,13.6),(4.6,0,0,2.2,9,11,13.1),(5.8,.03,0,2.28,-17,10,13.0),(8.6,.03,0,2.28,-9,11,12.5),(9.8,0,0,2.28,16,11,13.0),(12.7,0,0,2.28,8,11,12.5),(13.9,0,0,2.3,-10,9,13.2),(15.4,0,0,3.05,-14,9,21.5),(17.0,0,0,3.05,-6,9,20.8),(19.5,0,.2,2.2,163,11,14.4),(21.2,0,.2,2.35,170,10,13.2),(24.0,0,.2,2.4,178,10,12.7),(26.4,0,0,3.45,347,8,24.2),(28.6,0,0,3.45,350,8,23.6),(31.2,0,0,1.15,340,12,15.5),(32.5,0,0,1.05,338,12,15.6)]
KT=np.array([k[0] for k in KEYS]); KV=np.array([k[1:] for k in KEYS],float)
h_=np.diff(KT); dl=np.diff(KV,axis=0)/h_[:,None]; MM=np.zeros_like(KV)
for i in range(1,len(KT)-1):
    w1,w2=2*h_[i]+h_[i-1],h_[i]+2*h_[i-1]; ok=dl[i-1]*dl[i]>0; MM[i][ok]=(w1+w2)/(w1/dl[i-1][ok]+w2/dl[i][ok])
MM[0]=MM[-1]=(dl[0]*[1,1,1,1,1,1]*.5)
def pose(t):
    t=max(0,min(32.5,t)); i=min(len(KT)-2,int(np.searchsorted(KT,t,'right')-1)); h=h_[i]; u=(t-KT[i])/h; return KV[i]*(1+2*u)*(1-u)**2+MM[i]*h*u*(1-u)**2+KV[i+1]*u*u*(3-2*u)+MM[i+1]*h*u*u*(u-1)
def cnt(t,t0,d,v,f='{:,.0f}'): return f.format(v*(1-(1-cl((t-t0)/d))**3))
AN=[cam,FT,FL,BK,PK,PKG,SEAL,pd,UM,DOME]+SIDES+[x['e'] for x in CARDS]+[x['ic'] for x in CARDS]+[o for o,_ in COI]+[o for o,_ in NT]+[EV]
def apply(t,key=None):
    x,y,z,az,el,dist=pose(t); T=V((x,y,z)); az,el=rad(az),rad(el); cam.location=T+V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*dist; cam.rotation_euler=(T-cam.location).to_track_quat('-Z','Y').to_euler()
    if key is not None and key>0: cam.rotation_mode='XYZ'
    op=openv(t); dz=.10+(DZ-.10)*op; fr=T+V((math.sin(az),-math.cos(az),0))*(.35*op+.1); cam.data.dof.focus_distance=(cam.location-fr).length; cam.data.dof.aperture_fstop=.75 if dist<18 else .9
    br=.018*math.sin(t*1.7)*(1-sm((t-31.5)/.8)) if t>.0 else 0; EV.location.z=br+(-.06*math.sin(PI*cl((t-1.75)/.35))); sw=rad(1.2)*math.sin(t*1.1)*op*op; EV.rotation_euler=(PI/2,0,sw)
    for q in L+[T5]: EV.location.z-=.07*math.exp(-max(0,(t-q))*7)*math.sin(max(0,(t-q))*16)
    BK.location.z=-dz; FT.location.z=dz; 
    for o in SIDES: o.scale.z=2*dz
    PK.location.z=-dz-.17; PKG.location.z=-dz-.165; pd.location.z=-dz-.186; PKG.scale=(max(.001,sm((t-18.6)/.8)*(1-sm((t-26)/.6))),1,1)
    th=sm((t-1.95)/.85)*(1-io((t-31.0)/.9)); FL.rotation_euler=(rad(-176)*th,0,0); FL.location=(0,EH-.01,(dz+.035)*(1-sm(th*1.6))-(dz+.0)*sm(th*1.6)); SEAL.scale=(1+.10*math.sin(PI*cl((t-1.7)/.3)),)*2+(1,)
    for k in range(4): e=CARDS[k]['e']; e.location=(0,YS[k]*(dz-.02)/(DZ-.02),slot(k,t)+bob(k,t)); e.rotation_euler=(PI/2,0,rad(5)*math.sin(cl((t-L[k])/1.0)*PI)*(1 if k%2 else -1)); 
    for k,t0 in enumerate((T1,T2,T3,T4,T5)): q=back((t-t0-.45)/.6,1.6)*(1-sm((t-TC-.16*min(k,3)-.1)/.4)); CARDS[k]['ic'].scale=(max(.001,q),)*3; CARDS[k]['ic'].rotation_euler=(0,.18*math.sin(t*1.3+k),0)
    ub=back((t-T2-.75)/.7,1.8); DOME.scale=(.18+.82*ub,1.25-.25*ub,.18+.82*ub); UM.rotation_euler=(rad(10),0,rad(-14)+rad(5)*math.sin(t*2))
    for k,(o,l) in enumerate(COI): u=cl((t-T3-.75-.13*k)/.35); o.location=l+V((0,1.3*(1-u**1.5),.1*(1-u)))
    for k,(o,l) in enumerate(NT): u=cl((t-T4-.70-.14*k)/.35); o.location=l+V((0,1.2*(1-u**1.5),.1*(1-u)))
    for k,(o,_) in enumerate(COI): o.hide_render=t<T3+.75+.13*k
    for k,(o,_) in enumerate(NT):
        for ch in o.children: ch.hide_render=t<T4+.70+.14*k
    # hidden plate
    e=CARDS[4]['e']; up=back((t-T5)/.95,1.0); u=io((t-TUP)/1.7); dn=io((t-TC+.25)/1.0); z=1.48+(3.27-1.48)*up; yb=dz+.13; hz=z+(7.05-z)*u+.35*math.sin(PI*u); hy=yb+(.30-yb)*sm(u*1.2)+.40*math.sin(PI*u); 
    e.location=(0,hy*(1-dn)+(.36)*dn,hz*(1-dn)+1.90*dn+.016*math.sin(t*1.9)*(up if t<TUP else 1-dn)); e.rotation_euler=(PI/2,0,PI*(1-io((t-TUP-.1)/1.6)))
    for o in e.children_recursive: o.hide_render=t<T5-.15
    C1['n'].data.body=cnt(t,T1+.45,.7,600); C2['n'].data.body='-'+cnt(t,T2+1.75,.7,45); C3['n'].data.body='-'+cnt(t,T3+2.55,.6,100); C4['n'].data.body=cnt(t,T4+1.35,.9,455); C5['n'].data.body='+'+cnt(t,T5+2.15,.8,85.5,'{:.1f}')
    C2['n'].hide_render=t<T2+1.72; C3['n'].hide_render=t<T3+2.52; C4['n'].hide_render=t<T4+1.32; C5['n'].hide_render=t<T5+2.1
    for k,t0 in enumerate((T1,T2,T3,T4)):
        hid=t<t0-.02 or t>TC+.16*k+.97
        for o in CARDS[k]['lb']: o.hide_render=hid
        if hid: CARDS[k]['n'].hide_render=True
        elif k==0: CARDS[0]['n'].hide_render=t<T1+.4
    CARDS[1]['lb'][1].hide_render|=t<T2+1.7; CARDS[2]['lb'][1].hide_render|=t<T3+2.5; CARDS[3]['lb'][1].hide_render|=t<T4+1.3; sl.hide_render=t<T1-.02 or t>TC+.97
    if t<T5+2.1: CARDS[4]['lb'][1].hide_render=True
    for q in CARDS:
        e=q['e']; x_,y_,z_=e.location; e.location=(x_*math.cos(sw)-y_*math.sin(sw),x_*math.sin(sw)+y_*math.cos(sw),z_); e.rotation_euler.z+=sw
    if key is not None:
        for o in AN:
            for q in ('location','rotation_euler','scale'): o.keyframe_insert(q,frame=key)
        cam.data.dof.keyframe_insert('focus_distance',frame=key)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); st='s' in sys.argv[6:]
    if '-' in FR: q=[int(x) for x in FR.replace(':','-').split('-')]; F=list(range(q[0],q[1],q[2] if len(q)>2 else 1))
    else: F=[int(q) for q in FR.split(',')]
    if 'x' in sys.argv[6:]: F=[int(q) for q in open('frames.txt').read().split()][int(FR.split('-')[0]):int(FR.split('-')[1])]
    F=[f for f in F if st or not os.path.exists(f'{OUT}/{f:04d}.jpg')]
    for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
    c.use_light_tree=False; c.max_bounces=4; c.glossy_bounces=2; c.diffuse_bounces=2; c.transmission_bounces=1; c.transparent_max_bounces=8; c.sample_clamp_indirect=3
    if not st:
        s.render.use_persistent_data=True; s.render.use_motion_blur=True; s.render.motion_blur_shutter=.45
        for f in sorted(set(g for f in F for g in (f-1,f,f+1))): apply(max(0,f/FPS),key=f)
        for o in AN:
            if o.animation_data and o.animation_data.action:
                try:
                    for fc in o.animation_data.action.fcurves:
                        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
                except Exception: pass
    for f in F:
        t0=time.time(); s.frame_set(f); apply(f/FPS)
        if not st: s.frame_set(f)
        s.render.filepath=f'{OUT}/tmp{os.getpid()}.jpg'; bpy.ops.render.render(write_still=True); os.rename(s.render.filepath,f'{OUT}/{f:04d}.jpg'); print('T',f,round(time.time()-t0,1),flush=True)
