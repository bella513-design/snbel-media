import bpy,math,sys,time,random
from mathutils import Vector
D='/home/claude/hero/'
W,H,S,OUT,FR=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
c.max_bounces=7; c.transmission_bounces=6; c.glossy_bounces=3; c.diffuse_bounces=2; c.transparent_max_bounces=12; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6
s.render.resolution_x=W; s.render.resolution_y=H; s.view_settings.view_transform='AgX'
try: s.view_settings.look='AgX - High Contrast'
except Exception as e: print(e)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.05,.06,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
def lin(h):
    k=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in k]+[1]
def mat(n,h,r=.35,m=0,em=0,tr=0,coat=0,ior=1.45,aniso=0,bump=None):
    M=bpy.data.materials.new(n); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(h); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Transmission Weight'].default_value=tr; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08; I['Anisotropic'].default_value=aniso
    if em: I['Emission Color'].default_value=lin(h); I['Emission Strength'].default_value=em
    if bump:
        t=N.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bump[0]; t.inputs['Detail'].default_value=6
        tc=N.nodes.new('ShaderNodeTexCoord'); mp=N.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=bump[2]; N.links.new(tc.outputs['Object'],mp.inputs[0]); N.links.new(mp.outputs[0],t.inputs['Vector'])
        bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump[1]; bp.inputs['Distance'].default_value=.01; N.links.new(t.outputs[0],bp.inputs['Height']); N.links.new(bp.outputs[0],I['Normal'])
        if len(bump)>3:
            r2=N.nodes.new('ShaderNodeMapRange'); r2.inputs[3].default_value=r-bump[3]; r2.inputs[4].default_value=r+bump[3]; N.links.new(t.outputs[0],r2.inputs[0]); N.links.new(r2.outputs[0],I['Roughness'])
    return M
def link(o): bpy.context.collection.objects.link(o); return o
def rr(w,h,r,n=14):
    P=[]
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return P
def slab(name,w,h,r,t,bev,m,z,holes=()):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(.0005,t/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=5; cu.offset=-bev
    for pts in [rr(w,h,r)]+list(holes):
        sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=True
        for p,(x,y) in zip(sp.points,pts): p.co=(x,y,0,1)
    o=link(bpy.data.objects.new(name,cu)); o.location.z=z; cu.materials.append(m)
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    for p in o.data.polygons: p.use_smooth=abs(p.normal.z)<.999
    o.select_set(False); return o
def tplane(img,w,h,z,em=0,rough=.4,metal=0,alpha=True,curl=False,bump=0,tint=None):
    n=90 if curl else 1
    vs=[];fs=[];uv=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n; x,y=(u-.5)*w,(v-.5)*h; zz=0
            if curl:
                a=max(0,u-.62)/.38; b=max(0,v-.55)/.45; zz=.24*(a*b)**1.6*1.6+.10*max(0,.22-v)/.22*max(0,.35-u)/.35+.022*math.sin(u*5+v*3)+.03*(1-(2*u-1)**2)*0
            vs.append((x,y,zz))
    for j in range(n):
        for i in range(n): k=j*(n+1)+i; fs.append((k,k+1,k+n+2,k+n+1))
    me=bpy.data.meshes.new(img); me.from_pydata(vs,[],fs); ul=me.uv_layers.new()
    for l in me.loops: ul.data[l.index].uv=(vs[l.vertex_index][0]/w+.5,vs[l.vertex_index][1]/h+.5)
    o=link(bpy.data.objects.new(img,me)); o.location.z=z
    for p in me.polygons: p.use_smooth=True
    M=bpy.data.materials.new(img); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+img)
    N.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.12 if curl else .5; b.inputs['Metallic'].default_value=metal
    if alpha: N.links.new(t.outputs[1],b.inputs['Alpha'])
    if em: N.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    if bump:
        ns=N.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=260; ns.inputs['Detail'].default_value=8; tc=N.nodes.new('ShaderNodeTexCoord'); N.links.new(tc.outputs['Object'],ns.inputs['Vector'])
        bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004; N.links.new(ns.outputs[0],bp.inputs['Height']); N.links.new(bp.outputs[0],b.inputs['Normal'])
    me.materials.append(M); return o
def cyl(r,h,loc,m,bev=.01,v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,vertices=v); o=bpy.context.object; o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else bpy.ops.object.shade_smooth(); return o
def box(sz,loc,m,bev=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=5; bpy.ops.object.shade_smooth(); 
    wn=o.modifiers.new('wn','WEIGHTED_NORMAL'); o.data.materials.append(m); return o
ALU=mat('alu','#9aa7a9',.30,1,aniso=.6,bump=(9,.10,(1,60,1),.10)); DARK=mat('dark','#0c1c22',.34,.85,coat=.35,bump=(400,.05,(1,1,1),.06)); GOLD=mat('gold','#E5A745',.22,1); EMR=mat('emr','#0FB67C',.16,.2,coat=1,em=.16); AMB=mat('amb','#F2A230',.18,.2,coat=1,em=.2); BLK=mat('blk','#05080a',.45,.2)
GLASS=mat('glass','#bff5e2',.03,0,tr=1,ior=1.42); GLOWG=mat('gg','#2BE7A4',.3,0,em=5); GLOWA=mat('ga','#FF7A00',.3,0,em=1.5); FRG=mat('frg','#0c8f62',.25,1,coat=.5)
SW,SH,R=2.1,2.8,.24; G=.96
Z=[4*G,3*G,2*G,1*G,0]
LAY={}; _seen=set(bpy.data.objects)
def take(k):
    global _seen
    n=set(bpy.data.objects)-_seen; _seen=set(bpy.data.objects); e=link(bpy.data.objects.new('L%d'%k,None)); _seen.add(e); LAY[k]=e
    for o in n:
        if o.parent is None: o.parent=e
# 1 paper
p=tplane('paper.png',SW*1.0,SH*1.0,Z[0]+.12,rough=.72,alpha=False,curl=True,bump=.35); p.shape_key_add(name='B'); kf=p.shape_key_add(name='flat'); [setattr(kf.data[i],'co',(v.co.x,v.co.y,.012*math.sin(v.co.x*2+v.co.y))) for i,v in enumerate(p.data.vertices)]; so=p.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=-1
take(0)
# 2 glass with green metal frame
slab('g',SW-.10,SH-.10,R-.04,.085,.018,GLASS,Z[1]); tplane('glass.png',SW-.12,SH-.12,Z[1]+.047,em=1.5,rough=.3)
slab('gf',SW+.03,SH+.03,R+.02,.13,.03,FRG,Z[1],holes=[rr(SW-.09,SH-.09,R-.04)])
take(1)
# 3 sales: dark plate + bars
slab('s',SW,SH,R,.15,.03,DARK,Z[2]); slab('sf',SW+.012,SH+.012,R+.006,.035,.012,GOLD,Z[2]-.02)
tplane('sales.png',SW,SH,Z[2]+.077,em=.9,rough=.4)
hs=[.20,.30,.25,.40,.36,.52,.68]
slab('tray',1.80,.62,.09,.012,.004,BLK,Z[2]+.078).location.y=-.42
BARS=[]
for i,h in enumerate(hs):
    BARS.append((h,box((.17,.40,h),(-.75+i*.25,-.42,Z[2]+.08+h/2),AMB if i==6 else EMR,.028)))
take(2)
# 4 tax gauge
slab('t',SW,SH,R,.15,.03,DARK,Z[3]); slab('tf',SW+.012,SH+.012,R+.006,.035,.012,ALU,Z[3]-.02)
tplane('tax.png',SW,SH,Z[3]+.077,em=.9,rough=.4)
def arc(r,a0,a1,rad,m,z,y):
    cu=bpy.data.curves.new('arc','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=8; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); n=96; sp.points.add(n)
    for i,q in enumerate(sp.points): a=math.radians(a0+(a1-a0)*i/n); q.co=(r*math.cos(a),y+r*math.sin(a),z,1)
    o=link(bpy.data.objects.new('arc',cu)); cu.materials.append(m); return o
ge=link(bpy.data.objects.new('ge',None)); q0=set(bpy.data.objects)
cyl(.43,.07,(0,0,0),ALU,.018,96); cyl(.30,.10,(0,0,.01),BLK,.02,96)
arc(.36,-90+57.6,270,.036,mat('trk','#22343b',.4,.6),.045,0); ARC=arc(.36,-90,-90+57.6,.052,GLOWA,.055,0)
for k in range(50):
    a=math.radians(k*7.2); o=box((.007,.022 if k%5 else .04,.012),(.405*math.cos(a),.405*math.sin(a),.036),GOLD,.002); o.rotation_euler.z=a+math.pi/2
fc=bpy.data.fonts.load('/home/claude/tajawal/Tajawal-900Black.ttf'); tx=bpy.data.curves.new('pc','FONT'); tx.body='16%'; tx.font=fc; tx.size=.24; tx.align_x='CENTER'; tx.align_y='CENTER'; tx.extrude=.0; o=link(bpy.data.objects.new('pc',tx)); o.location=(0,0,.066); tx.materials.append(mat('wt','#ffffff',.6,0,em=1.1))
for o in set(bpy.data.objects)-q0: o.parent=ge
ge.location=(0,-.69,Z[3]+.20); ge.rotation_euler=(math.radians(14),0,0); ge.scale=(.92,.92,.92)
GB=cyl(.13,.12,(0,-.68,Z[3]+.11),ALU,.02,48)
take(3)
# 5 ledger board in brushed tray
slab('bt',SW+.10,SH+.10,R+.05,.22,.045,ALU,Z[4]-.05); slab('b',SW-.02,SH-.02,R-.01,.05,.012,mat('pcb','#06251f',.35,.1,coat=.6),Z[4]+.075)
tplane('board.png',SW-.10,SH-.10,Z[4]+.102,em=.55,rough=.35)
random.seed(3)
for x,y,a,b in ((-.55,.85,.42,.42),(.35,.95,.55,.30),(.70,.45,.26,.26),(-.15,.35,.30,.20),(-.78,.25,.18,.34)):
    box((a,b,.06),(x,y,Z[4]+.13),BLK,.012)
    for k in range(6):
        for sd in (-1,1): box((a/12,.05,.02),(x-a/2+a*(k+.5)/6,y+sd*(b/2+.02),Z[4]+.112),GOLD,.004)
take(4)
ROD=link(bpy.data.objects.new('ROD',None))
# corner posts, guide rods and floating screws
for sx in (-1,1):
    for sy in (-1,1):
        x,y=sx*(SW/2-.17),sy*(SH/2-.17)
        rd=cyl(.007,Z[1]+.24,(x,y,(Z[1]+.24)/2),mat('rod','#E8C27A',.2,1,em=.25),.001,12); rd.parent=ROD
        for zi,z in enumerate(Z[1:4]):
            for q in (cyl(.062,.17 if z!=Z[1] else .15,(x,y,z),GOLD,.012),cyl(.03,.012,(x,y,z+.09),BLK,.003,6)): q.parent=LAY[zi+1]
# dust
random.seed(8); d1=mat('d1','#7fffd0',.5,0,em=3.5); d2=mat('d2','#ffd08a',.5,0,em=3.5)
for k in range(110):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=random.uniform(.006,.017),location=(random.uniform(-3,3),random.uniform(-6,7),random.uniform(-2.5,7))); bpy.context.object.data.materials.append(random.choice((d1,d1,d2)))
# camera
mid=Vector((0,-.05,Z[0]/2-.10)); el,az,dist=math.radians(31.5),math.radians(-22),24
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); link(cam); s.camera=cam
cam.location=mid+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*dist
cam.rotation_euler=(mid-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36; cam.data.lens=119; cam.data.shift_y=.099
cam.data.dof.use_dof=True; cam.data.dof.focus_distance=(cam.location-Vector((0,-1.2,Z[2]))).length; cam.data.dof.aperture_fstop=.55
for k in range(26):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=random.uniform(.004,.009),location=(random.uniform(-3.2,3.2),random.uniform(-7.5,-2.6),random.uniform(.3,7.5))); bpy.context.object.data.materials.append(random.choice((d1,d2)))
# bg plane
bgd=dist+14; hh=36/119*bgd; M=bpy.data.materials.new('bg'); M.use_nodes=True; N=M.node_tree; N.nodes.clear(); t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'bg.png'); e=N.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=.42; ot=N.nodes.new('ShaderNodeOutputMaterial'); N.links.new(t.outputs[0],e.inputs[0]); N.links.new(e.outputs[0],ot.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1); b=bpy.context.object; b.data.materials.append(M); b.parent=cam; b.location=(0,.099*hh,-bgd); b.scale=(hh*9/16*1.02,hh*1.02,1); b.visible_shadow=False; b.visible_diffuse=False; b.visible_glossy=False
# lights
def area(loc,tgt,e,sx,sy,col):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.color=col; o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
area((-5,-3.5,9.5),(0,0,3),560,3.2,3.2,(1,.97,.92))
area((5.5,1.5,4),(0,0,2),620,1.0,7,(.25,1,.72))
area((-6,1.5,1.0),(0,0,1.2),420,1.0,6,(1,.62,.25))
area((1.5,-9,3.0),(0,0,2),260,6,1.6,(.9,.97,1))
BL=area((0,5,8),(0,0,3),500,6,1.2,(.8,1,.95))
s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=96

FPS=30; END=11.5
def cl(x): return max(0.,min(1.,x))
def sm(x): x=cl(x); return x*x*(3-2*x)
def io(x):
    x=cl(x); return 16*x**5 if x<.5 else 1-(-2*x+2)**5/2
def back(x,k=1.35): x=cl(x); return 1+(k+1)*(x-1)**3+k*(x-1)**2
ZC=[.755-.12,.64,.45,.26,0]   # collapsed centres (paper plane sits +.12)
def expl(t,i): return back((t-(.92+.035*i))/.85)
# camera poses: target, az, el, dist, focus point, fstop
HX,HY,HZ=0,-.05,Z[0]/2-.10
POSE={'a':((0,0,.36),-58,33,22.5,(0,-1.2,.4),.8),'h':((HX,HY,HZ),-22,31.5,24,(0,-1.2,Z[2]),.55),'h2':((HX,HY,HZ),-20.6,31.5,23.6,(0,-1.2,Z[2]),.55),
'p':((.0,.02,Z[0]+.16),-9,54,13.4,(0,-.4,Z[0]+.12),1.1),'p2':((.0,-.08,Z[0]+.16),-3,51,12.8,(0,-.4,Z[0]+.12),1.1),
'g':((0,-.55,Z[1]+.02),17,39,12.9,(0,-.8,Z[1]),1.1),'g2':((0,-.62,Z[1]+.02),11,37,12.3,(0,-.8,Z[1]),1.1),
's':((0,-.62,Z[2]+.22),-19,30,13.0,(0,-.75,Z[2]+.2),1.2),'s2':((0,-.66,Z[2]+.22),-12,31,12.4,(0,-.75,Z[2]+.2),1.2),
't':((0,-.80,Z[3]+.10),15,40,12.7,(0,-.85,Z[3]+.1),1.2),'t2':((0,-.82,Z[3]+.10),9,41,12.1,(0,-.85,Z[3]+.1),1.2),
'b':((0,-.90,Z[4]+.10),-14,45,12.6,(0,-.9,Z[4]+.1),1.2),'b2':((0,-.92,Z[4]+.10),-7,46,12.0,(0,-.9,Z[4]+.1),1.2)}
SEG=[(0,.0,'a','a'),(0,.95,'a','a'),(.95,2.0,'a','h'),(2.0,2.5,'h','h2'),(2.45,3.05,'h2','p'),(3.05,4.0,'p','p2'),(3.95,4.55,'p2','g'),(4.55,5.5,'g','g2'),(5.45,6.05,'g2','s'),(6.05,7.0,'s','s2'),(6.95,7.55,'s2','t'),(7.55,8.5,'t','t2'),(8.45,9.05,'t2','b'),(9.05,10.5,'b','b2'),(10.45,11.05,'b2','h2'),(11.05,11.5,'h2','h')]
def mix(A,B,u):
    f=lambda a,b:a+(b-a)*u
    return (tuple(f(a,b) for a,b in zip(A[0],B[0])),f(A[1],B[1]),f(A[2],B[2]),f(A[3],B[3]),tuple(f(a,b) for a,b in zip(A[4],B[4])),f(A[5],B[5]))
def pose(t):
    if t<=2.0:   # one continuous swing, still at t=0
        u=.16*sm(t/1.05)*1.0 if t<.95 else .16*sm(.95/1.05)+(1-.16*sm(.95/1.05))*(1-(1-cl((t-.95)/1.05))**3.2)
        return mix(POSE['a'],POSE['h'],u)
    cur=None
    for a,b,A,B in SEG[3:]:
        if t>=a:
            u=(t-a)/(b-a); whip=(A[0]!=B[0]) and (b-a)<.7 and not (A[0]=='h' and B[0]=='h')
            if cur is not None and not whip and t>b: continue
            cur=mix(POSE[A],POSE[B],io(u) if whip else cl(u))
    return cur
def count(t,t0,d=.8): return cl((t-t0)/d)
IMG={k:[None]*23 for k in ('glass','sales','tax')}
def img(k,i):
    if IMG[k][i] is None: IMG[k][i]=bpy.data.images.load(D+f'num/{k}_{i:02d}.png')
    return IMG[k][i]
def nodes(n): N=bpy.data.materials[n].node_tree; return N.nodes['Image Texture'],N.nodes['Principled BSDF'].inputs['Emission Strength']
gsc=ge.scale.x
def state(t,final=False):
    """everything animatable at time t"""
    full=t<4.12 or t>=10.9
    R={}
    for i in range(5):
        e=expl(t,i) if i<4 else 1; z=ZC[i]+(Z[i]-ZC[i])*e; bob=(.010*math.sin(t*2.1+i*1.3))*cl((t-1.6)/.6) if t<11.2 else .010*math.sin(t*2.1+i*1.3)*cl((11.5-t)/.3)
        if abs(t-2.0)<1e-6: bob=bob
        R[('L',i)]=z-Z[i]+(bob if i<4 else 0)
        # peel: layers above the one in focus fly up out of frame
        for k,t0 in ((1,4.0),(2,5.5),(3,7.0),(4,8.5)):
            if i<k: 
                prev=sum(1 for kk,_ in ((1,0),(2,0),(3,0),(4,0)) if i<kk and kk<k)
                R[('L',i)]+=(2.3 if prev==0 else .5)*io((t-t0)/.62)
        R[('L',i)]=R[('L',i)] if t<10.4 else (z-Z[i]+(bob if i<4 else 0))+(R[('L',i)]-(z-Z[i]+(bob if i<4 else 0)))*(1-io((t-10.4)/.68))
    e0=expl(t,0)
    R['paperrot']=math.sin(cl((t-.95)/1.0)*math.pi)*math.radians(9); R['flat']=1-cl(expl(t,0))
    R['rod']=max(.05,(Z[1]+.24+R[('L',1)]-0)/(Z[1]+.24)) if True else 1
    def grow(t0,d=.55): return 1.0 if full else back((t-t0)/d,2.0)
    ex=cl((t-1.05)/.6)
    R['bars']=[max(.02,(back((t-1.12-.03*i)/.55,1.6) if t<4.12 else (1 if full else back((t-5.72-.07*i)/.5,2.0)))) for i in range(7)]
    R['gauge']=max(.02,back((t-1.15)/.6,1.6)) if t<7.0 else 1
    R['arc']=1 if full else max(.02,1-(1-cl((t-7.4)/.7))**3)
    R['pct']=16 if full else round(16*(1-(1-cl((t-7.4)/.7))**3))
    n=lambda t0:22 if full else int(round(22*cl((t-t0)/.75)))
    R['ng'],R['ns'],R['nt']=n(4.35),n(5.95),n(7.4)
    f=lambda a,b:.55 if a<=t<=b else 0
    R['eg'],R['es'],R['et'],R['eb']=1.5+f(4.4,5.5)*.6,.9+f(5.9,7.0)*.6,.9+f(7.4,8.5)*.6,.55+f(8.9,10.5)*.8
    return R
def apply(t,key=None):
    R=state(t); T,az,el,dist,fp,fst=pose(t); T=Vector(T); az,el=math.radians(az),math.radians(el)
    cam.location=T+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*dist
    cam.rotation_euler=(T-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.dof.focus_distance=(cam.location-Vector(fp)).length; cam.data.dof.aperture_fstop=fst
    for i in range(5): LAY[i].location.z=R[('L',i)]
    LAY[0].rotation_euler.z=R['paperrot']; p.data.shape_keys.key_blocks['flat'].value=R['flat']; ROD.scale.z=R['rod']
    for (h,o),k in zip(BARS,R['bars']): o.scale.z=k; o.location.z=Z[2]+.08+h*k/2
    ge.scale=(gsc*R['gauge'],)*3; GB.scale.z=max(.02,cl(R['gauge'])); ARC.data.bevel_factor_end=R['arc']
    if key is not None:
        for o,pth in [(cam,'location'),(cam,'rotation_euler'),(cam.data.dof,'focus_distance'),(cam.data.dof,'aperture_fstop'),(LAY[0],'rotation_euler'),(p.data.shape_keys.key_blocks['flat'],'value'),(ROD,'scale'),(ge,'scale'),(GB,'scale'),(ARC.data,'bevel_factor_end')]+[(LAY[i],'location') for i in range(5)]+[(o,q) for _,o in BARS for q in ('scale','location')]: o.keyframe_insert(pth,frame=key)
    return R

# ---- act 2: fifty invoices (inserted after frame 331)
import os,math
AL=7.0; TLAND=[1.75,2.15,2.5,2.8,3.08,3.33,3.56,3.78]; NS=24
SHEETS=[]; rs=random.Random(4)
for k in range(8):
    o=bpy.data.objects.new('ps%d'%k,p.data); link(o); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.012; m_.offset=-1; o.rotation_mode='XYZ'
    SHEETS.append((o,Vector((rs.uniform(-.05,.05),rs.uniform(-.05,.05),Z[0]+.12+.024*(k+1))),math.radians(rs.uniform(-6,6)),rs.uniform(-1,1)))
HA=((HX,HY,HZ+.10),13,29.5,24.6,(0,-1.2,Z[2]),.6); PH0=2.1*11.05; WB=4*math.pi/AL
def nstep(a):
    if a<1.55: return 0
    if a<5.95: return int(round(NS*cl((a-1.55)/2.35)))
    return int(round(NS*(1-cl((a-5.95)/.85))))
def aapply(a,key=None):
    R=state(11.05); u=sm(a/2.4)*(1-sm((a-4.9)/2.2)); T,az,el,dist,fp,fst=mix(POSE['h2'],HA,u); T=Vector(T); az,el=math.radians(az),math.radians(el)
    sh=sum(.018*math.exp(-(a-q)*13)*math.sin((a-q)*80) for q in TLAND if a>=q)
    cam.location=T+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*dist+Vector((0,0,sh)); cam.rotation_euler=(T-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.dof.focus_distance=(cam.location-Vector(fp)).length; cam.data.dof.aperture_fstop=fst
    pul=[sum(math.exp(-(a-q-.06*i)*9) for q in TLAND if a>=q+.06*i) for i in range(5)]
    for i in range(5): LAY[i].location.z=(.010*math.sin(PH0+i*1.3+WB*a) if i<4 else 0)-.05*min(1.2,pul[i])*(1 if i<4 else 0)
    LAY[0].rotation_euler.z=R['paperrot']; p.data.shape_keys.key_blocks['flat'].value=R['flat']; ROD.scale.z=R['rod']; gk=nstep(a)/NS
    for j,((h,o),k) in enumerate(zip(BARS,R['bars'])): k=k*(1+.20*gk)+.10*min(1,pul[2]); o.scale.z=k; o.location.z=Z[2]+.08+h*k/2
    ge.scale=(gsc*R['gauge']*(1+.05*min(1,pul[3])),)*3; GB.scale.z=max(.02,cl(R['gauge'])); ARC.data.bevel_factor_end=R['arc']
    for k,(o,L_,ry,sd) in enumerate(SHEETS):
        t0=TLAND[k]-.55; x=(a-t0)/.55; w_=(a-5.95-.05*(7-k))/.5
        if x<0: q=min(2.4,1-x*1.9); o.location=L_+Vector((sd*.9*q,-.5*q,4.6*q)); o.rotation_euler=(-.55*q,sd*.75*q,ry+sd*1.0*q)
        elif w_>0: w_=min(w_,1.7); q=w_**2; o.location=L_+Vector((sd*1.2*q,.6*q,5.2*q)); o.rotation_euler=(.5*q,sd*.9*q,ry+sd*1.2*q)
        else:
            x=cl(x); q=1-x**1.7; o.location=L_+Vector((sd*.9*q,-.5*q,4.6*q-.045*min(1,pul[0]) )); o.rotation_euler=(-.55*q+.10*math.sin(9*x)*q,sd*.75*q,ry+sd*1.0*q)
    if key is not None:
        for o,pth in [(cam,'location'),(cam,'rotation_euler'),(cam.data.dof,'focus_distance'),(cam.data.dof,'aperture_fstop'),(LAY[0],'rotation_euler'),(ROD,'scale'),(ge,'scale'),(GB,'scale'),(ARC.data,'bevel_factor_end')]+[(LAY[i],'location') for i in range(5)]+[(o,q) for _,o in BARS for q in ('scale','location')]+[(q[0],w) for q in SHEETS for w in ('location','rotation_euler')]: o.keyframe_insert(pth,frame=key)
    return R,pul
CI={}
def cimg(k,i):
    if i==0: return img(k,22)
    if (k,i) not in CI: CI[(k,i)]=bpy.data.images.load(D+f'num50/{k}_{i:02d}.png')
    return CI[(k,i)]
if __name__=='__main__':
    import os
    os.makedirs(OUT,exist_ok=True)
    L=[int(q) for q in FR.split(',')] if ',' in FR else list(range(*[int(q) for q in FR.split('-')]))
    L=[f for f in L if not os.path.exists(f'{OUT}/{f:04d}.jpg')]
    need=sorted(set(g for f in L for g in (f-1,f,f+1)))
    for f in need: aapply(max(0,(f+1)/FPS),key=f)
    for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
    c.use_light_tree=False; c.max_bounces=5; c.transmission_bounces=5; c.glossy_bounces=2; c.diffuse_bounces=1; c.transparent_max_bounces=6
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    s.render.use_persistent_data=True; s.render.use_motion_blur=True; s.render.motion_blur_shutter=.45
    for f in L:
        t0=time.time(); s.frame_set(f); a_=(f+1)/FPS; R,pul=aapply(a_); s.frame_set(f); j=nstep(a_)
        for nm,k,e0,i in (('glass.png','glass',1.5,1),('sales.png','sales',.9,2),('tax.png','tax',.9,3)): a,b=nodes(nm); a.image=cimg(k,j); b.default_value=e0+.9*min(1.2,pul[i])
        nodes('board.png')[1].default_value=.55+1.1*min(1.2,pul[4]); BL.data.energy=500; BL.visible_glossy=True; p.visible_glossy=True
        if tx.body!='16%': tx.body='16%'
        s.render.filepath=f'{OUT}/tmp{os.getpid()}.jpg'; bpy.ops.render.render(write_still=True); os.rename(s.render.filepath,f'{OUT}/{f:04d}.jpg'); print('T',f,round(time.time()-t0,1),flush=True)
