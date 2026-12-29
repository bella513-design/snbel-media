import bpy,math,random
from mathutils import Vector,Matrix
def init(W,H,S,world=('#0a1a1f',.35),view='AgX',look='AgX - High Contrast',exposure=0):
    global s,c
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
    c.max_bounces=7; c.transmission_bounces=6; c.glossy_bounces=3; c.diffuse_bounces=3; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED' if S<40 else 'HIGH'
    s.render.resolution_x=W; s.render.resolution_y=H; s.view_settings.view_transform=view; s.view_settings.exposure=exposure
    if look:
        try: s.view_settings.look=look
        except Exception as e: print('LOOK',e)
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=lin(world[0]); w.node_tree.nodes['Background'].inputs[1].default_value=world[1]
    s.render.image_settings.file_format='PNG'; return s,c
def area(loc,tgt,e,sx,sy,col='#ffffff',cam=False,spread=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.color=lin(col)[:3]; o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam
    if spread: l.spread=math.radians(spread)
    return o
def sun(d,e,ang=1.0,col='#ffffff'):
    l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=lin(col)[:3]; o=link(bpy.data.objects.new('sun',l)); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler(); return o
def point(loc,e,r,col): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.shadow_soft_size=r; l.color=lin(col)[:3]; o=link(bpy.data.objects.new('p',l)); o.location=loc; return o
def camera(loc,tgt,lens=50,fstop=None,focus=None,ortho=None,shift=(0,0)):
    cd=bpy.data.cameras.new('c'); cd.lens=lens; cd.sensor_width=36; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; o=link(bpy.data.objects.new('c',cd)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cd.shift_x,cd.shift_y=shift; cd.clip_end=500
    if ortho: cd.type='ORTHO'; cd.ortho_scale=ortho
    if fstop: cd.dof.use_dof=True; cd.dof.aperture_fstop=fstop; cd.dof.focus_distance=(Vector(focus or tgt)-Vector(loc)).length
    bpy.context.scene.camera=o; return o
def empty(loc=(0,0,0),parent=None): o=link(bpy.data.objects.new('e',None)); o.location=loc; o.parent=parent; return o
def par(o,p): o.parent=p; return o
def sphere(r,loc,m,sc=(1,1,1),seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=loc); o=bpy.context.object; o.scale=sc; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def imgmat(path,rough=.5,em=0,alpha=True,spec=.3,bump=0,coat=0):
    M=bpy.data.materials.new(path); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); t.extension='CLIP' if alpha else 'EXTEND'
    N.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat
    if alpha: N.links.new(t.outputs[1],b.inputs['Alpha'])
    if em: N.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    if bump:
        ns=N.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=260; tc=N.nodes.new('ShaderNodeTexCoord'); N.links.new(tc.outputs['Object'],ns.inputs['Vector']); bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004; N.links.new(ns.outputs[0],bp.inputs['Height']); N.links.new(bp.outputs[0],b.inputs['Normal'])
    return M
def decal(m,w,h,loc,rot=(0,0,0)):
    me=bpy.data.meshes.new('d'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); ul=me.uv_layers.new()
    for l,uv in zip(ul.data,((0,0),(1,0),(1,1),(0,1))): l.uv=uv
    o=link(bpy.data.objects.new('d',me)); o.location=loc; o.rotation_euler=rot; me.materials.append(m); return o
def cyclo(m,w=60,y0=10,r=6,front=-30,h=30):
    P=[(front,0)]+[(y0-r+r*math.sin(a),r-r*math.cos(a)) for a in [math.pi/2*i/20 for i in range(21)]]+[(y0,h)]
    v=[];f=[]
    for y,z in P: v+=[(-w,y,z),(w,y,z)]
    for i in range(len(P)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('cy'); me.from_pydata(v,[],f); o=link(bpy.data.objects.new('cy',me)); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    return o
def shoot(path):
    import time; t=time.time(); s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True); print('T',path,round(time.time()-t,1),flush=True)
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
    M=bpy.data.materials.new(img); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img)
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
