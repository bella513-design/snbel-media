import bpy,math,sys,time,random
from mathutils import Vector
D='/home/claude/hero/'
W,H,S,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
c.max_bounces=10; c.transmission_bounces=8; c.glossy_bounces=5; c.diffuse_bounces=3; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6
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
ALU=mat('alu','#9aa7a9',.30,1,aniso=.6,bump=(9,.10,(1,60,1),.10)); DARK=mat('dark','#0c1c22',.34,.85,coat=.35,bump=(400,.05,(1,1,1),.06)); GOLD=mat('gold','#E5A745',.22,1); EMR=mat('emr','#0FB67C',.16,.35,coat=1); AMB=mat('amb','#F2A230',.18,.3,coat=1); BLK=mat('blk','#05080a',.45,.2)
GLASS=mat('glass','#bff5e2',.03,0,tr=1,ior=1.42); GLOWG=mat('gg','#2BE7A4',.3,0,em=5); GLOWA=mat('ga','#FF8A12',.3,0,em=2.6); FRG=mat('frg','#0c8f62',.25,1,coat=.5)
SW,SH,R=2.1,2.8,.24; G=.96
Z=[4*G,3*G,2*G,1*G,0]
# 1 paper
p=tplane('paper.png',SW*1.0,SH*1.0,Z[0]+.12,rough=.72,alpha=False,curl=True,bump=.35); so=p.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=-1
# 2 glass with green metal frame
slab('g',SW-.10,SH-.10,R-.04,.085,.018,GLASS,Z[1]); tplane('glass.png',SW-.12,SH-.12,Z[1]+.047,em=1.5,rough=.3)
slab('gf',SW+.03,SH+.03,R+.02,.13,.03,FRG,Z[1],holes=[rr(SW-.09,SH-.09,R-.04)])
# 3 sales: dark plate + bars
slab('s',SW,SH,R,.15,.03,DARK,Z[2]); slab('sf',SW+.012,SH+.012,R+.006,.035,.012,GOLD,Z[2]-.02)
tplane('sales.png',SW,SH,Z[2]+.077,em=.9,rough=.4)
hs=[.20,.30,.25,.40,.36,.52,.68]
slab('tray',1.80,.62,.09,.012,.004,BLK,Z[2]+.078).location.y=-.42
for i,h in enumerate(hs):
    box((.17,.40,h),(-.75+i*.25,-.42,Z[2]+.08+h/2),AMB if i==6 else EMR,.028)
# 4 tax gauge
slab('t',SW,SH,R,.15,.03,DARK,Z[3]); slab('tf',SW+.012,SH+.012,R+.006,.035,.012,ALU,Z[3]-.02)
tplane('tax.png',SW,SH,Z[3]+.077,em=.9,rough=.4)
def arc(r,a0,a1,rad,m,z,y):
    cu=bpy.data.curves.new('arc','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=8; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); n=96; sp.points.add(n)
    for i,q in enumerate(sp.points): a=math.radians(a0+(a1-a0)*i/n); q.co=(r*math.cos(a),y+r*math.sin(a),z,1)
    o=link(bpy.data.objects.new('arc',cu)); cu.materials.append(m); return o
ge=link(bpy.data.objects.new('ge',None)); q0=set(bpy.data.objects)
cyl(.43,.07,(0,0,0),ALU,.018,96); cyl(.30,.10,(0,0,.01),BLK,.02,96)
arc(.36,-90+57.6,270,.036,mat('trk','#22343b',.4,.6),.045,0); arc(.36,-90,-90+57.6,.052,GLOWA,.055,0)
for k in range(50):
    a=math.radians(k*7.2); o=box((.007,.022 if k%5 else .04,.012),(.405*math.cos(a),.405*math.sin(a),.036),GOLD,.002); o.rotation_euler.z=a+math.pi/2
fc=bpy.data.fonts.load('/home/claude/tajawal/Tajawal-900Black.ttf'); tx=bpy.data.curves.new('pc','FONT'); tx.body='16%'; tx.font=fc; tx.size=.24; tx.align_x='CENTER'; tx.align_y='CENTER'; tx.extrude=.012; tx.bevel_depth=.003; o=link(bpy.data.objects.new('pc',tx)); o.location=(0,0,.075); tx.materials.append(mat('wt','#ffffff',.3,0,em=1.6))
for o in set(bpy.data.objects)-q0: o.parent=ge
ge.location=(0,-.69,Z[3]+.20); ge.rotation_euler=(math.radians(14),0,0); ge.scale=(.92,.92,.92)
cyl(.13,.12,(0,-.68,Z[3]+.11),ALU,.02,48)
# 5 ledger board in brushed tray
slab('bt',SW+.10,SH+.10,R+.05,.22,.045,ALU,Z[4]-.05); slab('b',SW-.02,SH-.02,R-.01,.05,.012,mat('pcb','#06251f',.35,.1,coat=.6),Z[4]+.075)
tplane('board.png',SW-.10,SH-.10,Z[4]+.102,em=.55,rough=.35)
random.seed(3)
for x,y,a,b in ((-.55,.85,.42,.42),(.35,.95,.55,.30),(.70,.45,.26,.26),(-.15,.35,.30,.20),(-.78,.25,.18,.34)):
    box((a,b,.06),(x,y,Z[4]+.13),BLK,.012)
    for k in range(6):
        for sd in (-1,1): box((a/12,.05,.02),(x-a/2+a*(k+.5)/6,y+sd*(b/2+.02),Z[4]+.112),GOLD,.004)
# corner posts, guide rods and floating screws
for sx in (-1,1):
    for sy in (-1,1):
        x,y=sx*(SW/2-.17),sy*(SH/2-.17)
        cyl(.007,Z[1]+.24,(x,y,(Z[1]+.24)/2),mat('rod','#E8C27A',.2,1,em=.25),.001,12)
        for z in Z[1:4]: cyl(.062,.17 if z!=Z[1] else .15,(x,y,z),GOLD,.012); cyl(.03,.012,(x,y,z+.09),BLK,.003,6)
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
for k in range(9):
    f=random.uniform(10,17); hx=random.choice((-1,1))*random.uniform(.25,.5); hy=random.uniform(-.5,.5); hv=36/119*f
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=random.uniform(.004,.008)); o=bpy.context.object; o.data.materials.append(random.choice((d1,d2))); o.parent=cam; o.location=(hx*hv*9/16,(hy+.099)*hv,-f)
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
area((0,5,8),(0,0,3),500,6,1.2,(.8,1,.95))
s.render.image_settings.file_format='PNG'; s.render.image_settings.color_depth='16' if W>800 else '8'; s.render.filepath=OUT
if __name__=='__main__':
    t0=time.time(); bpy.ops.render.render(write_still=True); print('SEC',time.time()-t0)
