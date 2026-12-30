# One-file 3D films, same system as «شو في جوّا الفاتورة؟».  film.py: from kit import *; LAB,CAP,VO,MUS,FX,KEYS,NF,build(); main(globals())
import sys,os,math,json,time,random,subprocess; sys.path.insert(0,'/home/claude/worlds')
MODE=sys.argv[1] if len(sys.argv)>1 else ''
PI=math.pi; rad=math.radians; FPS=30
cl=lambda x:max(0.,min(1.,x)); sm=lambda x:cl(x)**2*(3-2*cl(x)); eo=lambda x:1-(1-cl(x))**3; ei=lambda x:cl(x)**2.2
def io(x): x=cl(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x,k=1.2): x=cl(x); return 1+(k+1)*(x-1)**3+k*(x-1)**2
lerp=lambda a,b,u:a+(b-a)*u
damp=lambda t,t0,f=16,d=7:0. if t<t0 else math.sin((t-t0)*f)*math.exp(-(t-t0)*d)
C=dict(k0='#00141f',k1='#002333',k2='#063042',k3='#0B3B50',k4='#0f5068',em='#10B77F',em2='#0B7A55',em3='#0F5A52',emL='#46E6AE',si='#C9D6DC',siL='#E6EEF1',si2='#8FB0BD',am='#F2A93B',amL='#FFDD9A',amD='#C0760F')
B3D=MODE in('st','fin','frames','shell')
if B3D:
    from lib import *; import bpy,bmesh; from mathutils import Vector; V=Vector
    MATS={}
    def M(n):
        """named brand materials, built on first use"""
        if n in MATS: return MATS[n]
        D=dict(env=lambda:mat('env','#0C7A57',.5,0,coat=.15),env2=lambda:mat('env2','#0A6A4B',.5,0,coat=.15),env3=lambda:mat('env3','#11906A',.48,0,coat=.18),
         dark=lambda:mat('dark','#0c1c22',.34,.8,coat=.35,bump=(400,.05,(1,1,1),.06)),pet=lambda:mat('pet','#0B3B50',.40,.3,coat=.4),pet2=lambda:mat('pet2','#0f5068',.42,.2,coat=.4),pet3=lambda:mat('pet3','#1a6f85',.4,.1,coat=.4),
         silp=lambda:mat('silp','#dfe8ec',.55,0,coat=.1),silw=lambda:mat('silw','#E6EEF1',.35,.1,coat=.6),sil=lambda:mat('sil','#C9D6DC',.24,1),alu=lambda:mat('alu','#9aa7a9',.30,1,aniso=.6,bump=(9,.10,(1,60,1),.10)),
         emr=lambda:mat('emr','#0FB67C',.18,.2,coat=1,em=.12),emd=lambda:mat('emd','#0B7A55',.3,.1,coat=.6),note=lambda:mat('note','#17A877',.5,0,coat=.1),fre=lambda:mat('fre','#0c8f62',.25,1,coat=.5),
         amb=lambda:mat('amb','#F2A230',.20,.25,coat=1,em=.22),ambf=lambda:mat('ambf','#E0962B',.22,1),gold=lambda:mat('gold','#E5A745',.22,1),blk=lambda:mat('blk','#05080a',.45,.2),rub=lambda:mat('rub','#0a1216',.75,0),
         nk=lambda:mat('nk','#0B8F63',.35,0,em=.12),nw=lambda:mat('nw','#ffffff',.35,0,em=.35),ng=lambda:mat('ng','#25D99A',.3,0,em=.7),na=lambda:mat('na','#FFB43C',.3,0,em=.8),npt=lambda:mat('npt','#0B3B50',.4),
         gla=lambda:mat('gla','#FF9A1F',.3,0,em=7),glg=lambda:mat('glg','#2BE7A4',.3,0,em=6),glw=lambda:mat('glw','#EAFBFF',.3,0,em=4),skin=lambda:mat('skin','#D9A67A',.5),paper=lambda:mat('paper','#eef3f4',.65),
         glass=lambda:glassm())
        MATS[n]=D[n](); return MATS[n]
    def glassm():  # cheap clear glass: thin transparent mix, no refraction cost
        m=bpy.data.materials.new('glass'); m.use_nodes=True; N=m.node_tree; N.nodes.clear(); o=N.nodes.new('ShaderNodeOutputMaterial'); x=N.nodes.new('ShaderNodeMixShader'); t=N.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.72,.93,.90,1); g=N.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.06; g.inputs[0].default_value=(.8,1,.95,1); f=N.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.28; N.links.new(f.outputs[1],x.inputs[0]); N.links.new(t.outputs[0],x.inputs[1]); N.links.new(g.outputs[0],x.inputs[2]); N.links.new(x.outputs[0],o.inputs[0]); return m
    def rnd_poly(Pt,r,n=8):
        Q=[]; L=len(Pt)
        for i in range(L):
            p=V((*Pt[i],0)); a=(V((*Pt[i-1],0))-p); b=(V((*Pt[(i+1)%L],0))-p); ri=min(r[i] if isinstance(r,(list,tuple)) else r,a.length*.45,b.length*.45); a=p+a.normalized()*ri; b=p+b.normalized()*ri
            for k in range(n+1): u=k/n; q=a*(1-u)**2+p*2*u*(1-u)+b*u*u; Q.append((q.x,q.y))
        return Q
    def poly(Pt,t,bev,m,z=0,e=None,holes=()):
        m=M(m) if isinstance(m,str) else m; cu=bpy.data.curves.new('p','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(.0005,t/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=3; cu.offset=-bev
        for pts in [Pt]+list(holes):
            sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=True
            for p,(x,y) in zip(sp.points,pts): p.co=(x,y,0,1)
        o=link(bpy.data.objects.new('p',cu)); cu.materials.append(m); bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
        for p in o.data.polygons: p.use_smooth=abs(p.normal.z)<.999
        o.select_set(False); o.location.z=z; o.parent=e; return o
    def grp(p=None,up=False): e=empty((0,0,0),p); e.rotation_euler=(PI/2,0,0) if up else (0,0,0); return e
    def rect(w,h,r=.12): return rnd_poly([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],r)
    def dec(name,w,h,x,y,z,e,em=.9,rough=.45,alpha=True): return par(decal(imgmat(DD+name+'.png',rough,em,alpha,.3),w,h,(x,y,z)),e)
    def lbl(name,hh,x,y,z,e,em=.9,al='right'):
        im=bpy.data.images.load(DD+name+'.png',check_existing=True); w=hh*im.size[0]/im.size[1]; return dec(name,w,hh,x-w/2 if al=='right' else x+w/2 if al=='left' else x,y,z+.004,e,em)
    FONT=None
    def number(e,m,x,y,sz,al='RIGHT',z=.055,ex=.028,body=''):
        global FONT
        FONT=FONT or bpy.data.fonts.load('/home/claude/tajawal/Tajawal-900Black.ttf'); t=bpy.data.curves.new('n','FONT'); t.font=FONT; t.size=sz; t.align_x=al; t.align_y='CENTER'; t.extrude=ex; t.bevel_depth=min(.006,ex*.4); t.bevel_resolution=1; t.materials.append(M(m) if isinstance(m,str) else m); t.body=body; o=link(bpy.data.objects.new('n',t)); o.location=(x,y,z); o.parent=e; return o
    def width(o,body): b=o.data.body; o.data.body=body; bpy.context.view_layer.update(); w=o.dimensions.x; o.data.body=b; return w
    def plate(e,w,h,m,fm,r=.16,t=.06,y=0): # centred at (0,y) in the local plane
        o=slab('pl',w,h,r,t,.016,M(m),0); o.parent=e; o.location=(0,y,0); q=slab('pf',w+.03,h+.03,r+.015,t*.57,.010,M(fm),0); q.parent=e; q.location=(0,y,-t*.33); return o
    def bx(sz,loc,m,e=None,bev=.02,rot=None): o=par(box(sz,loc,M(m) if isinstance(m,str) else m,bev),e); o.rotation_euler=rot or (0,0,0); return o
    def cy(r,h,loc,m,e=None,bev=.01,v=48,ax='z'): o=par(cyl(r,h,loc,M(m) if isinstance(m,str) else m,bev,v),e); o.rotation_euler={'z':(0,0,0),'y':(PI/2,0,0),'x':(0,PI/2,0)}[ax]; return o
    def sp(r,loc,m,e=None,sc=(1,1,1),seg=32): return par(sphere(r,loc,M(m) if isinstance(m,str) else m,sc,seg),e)
    def tube(pts,r,m,e=None,cyc=False):
        cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; cu.use_fill_caps=True; q=cu.splines.new('POLY'); q.points.add(len(pts)-1); q.use_cyclic_u=cyc
        for p,c_ in zip(q.points,pts): p.co=(*c_,1)
        cu.materials.append(M(m) if isinstance(m,str) else m); o=link(bpy.data.objects.new('h',cu)); o.parent=e; return o
    def half(o,axis,keep):
        bm=bmesh.new(); bm.from_mesh(o.data); no=[0,0,0]; no[axis]=1; r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=no,clear_inner=keep>0,clear_outer=keep<0); bmesh.ops.holes_fill(bm,edges=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]); bm.to_mesh(o.data); bm.free(); return o
    def lathe(pr,m,e=None,n=56,sm_=2):
        for _ in range(sm_): pr=[pr[0]]+[q for a_,b_ in zip(pr,pr[1:]) for q in((a_[0]*.75+b_[0]*.25,a_[1]*.75+b_[1]*.25),(a_[0]*.25+b_[0]*.75,a_[1]*.25+b_[1]*.75))]+[pr[-1]]
        v=[(r_*math.cos(2*PI*k/n),r_*math.sin(2*PI*k/n),z) for r_,z in pr for k in range(n)]; f=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(len(pr)-1) for k in range(n)]
        me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); me.materials.append(M(m) if isinstance(m,str) else m); [setattr(p,'use_smooth',True) for p in me.polygons]; o=link(bpy.data.objects.new('l',me)); o.parent=e; return o
    def pawn(e,m='emr',s=1.): # standing figure, 1.62 tall, z up
        g=grp(e); lathe([(0,0),(.40,0),(.44,.02),(.44,.10),(.38,.16),(.27,.24),(.20,.50),(.165,.86),(.17,.96),(.25,.99),(.25,1.06),(.12,1.10),(0,1.10)],m,g); sp(.27,(0,0,1.34),m,g); g.scale=(s,)*3; return g
    def cp(o,p): # deep copy of a group
        q=o.copy(); link(q); q.parent=p; q.matrix_parent_inverse=o.matrix_parent_inverse.copy(); [cp(k,q) for k in o.children]; return q
    def hide(g,h):
        g.hide_render=h
        for o in g.children_recursive: o.hide_render=h
    def beam(m,r=.014,e=None): # thin light line of unit length along z ; aim() places it
        o=cy(r,1,(0,0,.5),m,None,.0,12); o.data.transform(__import__('mathutils').Matrix.Translation((0,0,.0))); o.location=(0,0,0); g=grp(e); o.parent=g; o.location=(0,0,.5); return g
    def aim(g,a,b,u=1.): a,b=V(a),V(b); d=(b-a); g.location=a; g.rotation_mode='QUATERNION'; g.rotation_quaternion=d.to_track_quat('Z','Y'); g.scale=(1,1,max(.001,d.length*u))
    def car(e,m='emr',s=1.): # side view, 2 long, front towards -x, y up, wheels at y=0
        g=grp(e); g.scale=(s,)*3; body=grp(g); poly(rnd_poly([(-1,.17),(1,.17),(1.0,.50),(.92,.57),(.66,.61),(.38,.93),(-.20,.93),(-.50,.60),(-.93,.52),(-1.0,.42)],[.05,.05,.06,.06,.10,.14,.14,.12,.08,.06]),.84,.05,m,0,body)
        win=grp(g); poly(rnd_poly([(-.40,.61),(-.16,.86),(.06,.86),(.06,.61)],.03),.855,.004,'blk',0,win); poly(rnd_poly([(.12,.61),(.12,.86),(.35,.86),(.56,.62)],.03),.855,.004,'blk',0,win); wh=[]
        for x in(-.60,.60):
            w=grp(g); w.location=(x,.19,0)
            for z in(-.36,.36): cy(.20,.15,(0,0,z),'rub',w,.03,48); cy(.12,.165,(0,0,z),'sil',w,.02,32); [bx((.05,.20,.17),(0,0,z),'alu',w,.006,(0,0,PI*k/3)) for k in range(3)]
            wh.append(w)
        lt=grp(g); [sp(.06,(-.985,.40,z),'glw',lt,(.5,1,1.3),16) for z in(-.28,.28)]; [bx((.03,.09,.12),(.995,.43,z),'gla',lt,.01) for z in(-.28,.28)]; bx((.10,.02,.015),(.02,.52,.425),'sil',body,.004); bx((2.02,.05,.80),(0,.20,0),'dark',body,.02)
        return g,body,win,wh,lt
    # ---- icons, about .8 wide, facing local +z
    def person(e,m='emr',s=1): g=grp(e); sp(.165,(0,.19,.10),m,g); o=half(sp(.30,(0,-.28,.06),m,g,(1,.95,.45)),1,1); g.scale=(s,)*3; return g
    def coins(e,n=5,m='sil'): return [(o,o.location.copy()) for o in [cy(.27,.075,(.02*math.sin(k*2),-.38+.085*k,.27+.012*math.cos(k*3)),m,e,.014,64,'y') for k in range(n)]]
    def bundle(e,k=0): g=grp(e); bx((.66,.115,.36),(0,0,0),'note',g,.012); bx((.13,.121,.368),(0,0,0),'silw',g,.008); cy(.075,.124,(0,0,0),'emr',g,.004,32,'y'); return g
    def building(e,m='ambf',m2='amb'):
        g=grp(e); bx((.44,.74,.24),(0,-.03,.13),m,g,.02); bx((.52,.05,.30),(0,.36,.13),m2,g,.012); bx((.12,.18,.03),(0,-.31,.26),'blk',g,.006)
        for a in range(3):
            for b in range(3):
                if not(b==0 and a==1): bx((.085,.10,.02),(-.13+.13*a,-.13+.18*b,.255),'glw',g,.004)
        return g
    def check(e,r=.3,m='emr'): g=grp(e); cy(r,.08,(0,0,.04),m,g,.02,64); o=tube([(-.42*r,.02*r,.10),(-.10*r,-.32*r,.10),(.46*r,.36*r,.10)],.075*r/.5,'nw',g); return g
    def cross(e,r=.3,m='amb'): g=grp(e); cy(r,.08,(0,0,.04),m,g,.02,64); [tube([(-.36*r*s,-.36*r,.10),(.36*r*s,.36*r,.10)],.075*r/.5,'npt',g) for s in(1,-1)]; return g
    def lock(e,m='ambf',s=1): g=grp(e); bx((.52,.42,.20),(0,-.12,.10),m,g,.05); a=[(.17*math.cos(q),.08+.20*math.sin(q)+.05,.10) for q in [PI*k/14 for k in range(15)]]; sh=tube([(.17,-.02,.10)]+a+[(-.17,-.02,.10)],.045,'sil',g); cy(.055,.03,(0,-.09,.205),'blk',g,.004,24); bx((.035,.11,.02),(0,-.15,.205),'blk',g,.004); g.scale=(s,)*3; return g,sh
    def shield(e,m='emr'): g=grp(e); poly(rnd_poly([(-.32,.34),(0,.42),(.32,.34),(.32,-.02),(0,-.42),(-.32,-.02)],[.05,.10,.05,.14,.08,.14]),.12,.03,m,.08,g); return g
    def bell_(e,m='ambf'):
        g=grp(e); n=40; pr=[(0,.36),(.09,.34),(.16,.26),(.19,.10),(.22,-.10),(.30,-.22),(.33,-.26),(.30,-.29)]; v=[];f=[]
        for (r_,y) in pr:
            for k in range(n): a=2*PI*k/n; v.append((r_*math.cos(a),y,r_*math.sin(a)*.8))
        for j in range(len(pr)-1):
            for k in range(n): f.append((j*n+k,(j+1)*n+k,(j+1)*n+(k+1)%n,j*n+(k+1)%n))
        me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f); me.materials.append(M(m)); o=link(bpy.data.objects.new('b',me)); o.parent=g; [setattr(p,'use_smooth',True) for p in me.polygons]; so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.02; sp(.07,(0,-.33,0),m,g); sp(.05,(0,.40,0),m,g); return g
    def bars(e,hs,w=.12,gap=.06,m='emr',last='amb',d=.16):
        o=[]; n=len(hs); x0=-(n*(w+gap)-gap)/2+w/2
        for i,h in enumerate(hs): q=bx((w,h,d),(x0+i*(w+gap),h/2,d/2),last if i==n-1 else m,e,.018); o.append((q,h))
        return o
    def setbars(B,ks):
        for (o,h),k in zip(B,ks): o.scale.y=max(.01,k); o.location.y=h*max(.01,k)/2
    def cam_setup(P):
        global cam; LENS=P.get('LENS',85); cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); link(cam); s.camera=cam; d=cam.data; d.sensor_fit='VERTICAL'; d.sensor_height=36; d.lens=LENS; d.shift_y=P.get('SHIFT',.085); d.dof.use_dof=True; d.clip_end=200
        bgd=46; hh=36/LENS*bgd; m=bpy.data.materials.new('bg'); m.use_nodes=True; N=m.node_tree; N.nodes.clear(); t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(DD+'bg.png'); e=N.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=P.get('BGE',.42); ot=N.nodes.new('ShaderNodeOutputMaterial'); N.links.new(t.outputs[0],e.inputs[0]); N.links.new(e.outputs[0],ot.inputs[0])
        bpy.ops.mesh.primitive_plane_add(size=1); b=bpy.context.object; b.name='bgp'; b.data.materials.append(m); b.parent=cam; b.location=(0,d.shift_y*hh,-bgd); b.scale=(hh*9/16*1.02,hh*1.02,1); b.visible_shadow=b.visible_diffuse=b.visible_glossy=False
    def dust(n=120,seed=8,r0=2.4,r1=7.5,z=(-3,9)):
        random.seed(seed); a,b=mat('d1','#7fffd0',.5,0,em=3.5),mat('d2','#ffd08a',.5,0,em=3.5)
        for k in range(n): q=random.uniform(0,2*PI); w=random.uniform(r0,r1); o=sphere(random.uniform(.006,.017),(w*math.cos(q),w*math.sin(q),random.uniform(*z)),random.choice((a,a,b)),seg=8); o.name='dust'
    def lights(z=2.4,k=1.,back_=True,warm=False):
        area((-5,-6,z+7),(0,0,z),760*k,3.4,3.4,'#fff6ea'); area((6,-2.5,z+1.6),(0,0,z),520*k,1.2,7,'#3dffb8'); area((-6.5,-1,z-.9),(0,0,z),200*k,1.2,6,'#ffb45a' if warm else '#d9f3ff'); area((1.5,-10,z),(0,0,z),300*k,7,2,'#e8f8ff'); area((0,2,z+8.6),(0,0,z+1.6),420*k,6,2,'#d5fff0')
        if back_: area((5,8,z+4),(0,0,z),700*k,3.6,3.6,'#fff1da'); area((-6.5,5,z),(0,0,z),300*k,1.2,7,'#ffd092'); area((1,10,z),(0,0,z),260*k,6,2,'#eafff6')
def cnt(t,t0,d,v,f='{:,.0f}',v0=0): u=cl((int(t*15+.001)/15-t0)/d); return f.format(v0+(v-v0)*(1-(1-u)**3))
def pchip(KEYS):
    import numpy as np
    T=np.array([k[0] for k in KEYS],float); A=np.array([k[1:] for k in KEYS],float); h=np.diff(T); dl=np.diff(A,axis=0)/h[:,None]; m=np.zeros_like(A)
    for i in range(1,len(T)-1): w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1]; ok=dl[i-1]*dl[i]>0; m[i][ok]=(w1+w2)/(w1/dl[i-1][ok]+w2/dl[i][ok])
    m[0]=m[-1]=dl[0]*.5
    def f(t): t=max(T[0],min(T[-1],t)); i=min(len(T)-2,int(np.searchsorted(T,t,'right')-1)); q=h[i]; u=(t-T[i])/q; return A[i]*(1+2*u)*(1-u)**2+m[i]*q*u*(1-u)**2+A[i+1]*u*u*(3-2*u)+m[i+1]*q*u*u*(u-1)
    return f
def mkbg(D,v=0):
    import numpy as np,cv2
    Hh,Ww=960,540; y,x=np.mgrid[0:Hh,0:Ww].astype(np.float32); im=np.zeros((Hh,Ww,3),np.float32); im[:]=(0.006,0.018,0.026)
    def gl(cx,cy_,r,c): return np.exp(-(((x-cx)**2+(y-cy_)**2)/(2*r*r)))[...,None]*np.array(c,np.float32)
    GR,AM_,BL,PT=(.0,.115,.075),(.12,.055,.01),(.004,.05,.085),(.012,.035,.045)
    S=[[(470,430,150,GR),(40,760,140,AM_),(270,150,190,PT)],[(70,330,170,GR),(520,800,150,BL),(300,120,200,PT)],[(270,480,210,BL),(500,860,150,GR),(20,840,120,AM_)],[(270,900,240,GR),(60,260,150,BL),(500,200,150,PT)],[(500,300,190,BL),(40,620,160,GR),(420,900,130,AM_)]][v%5]
    for q in S: im+=gl(*q)
    sr=np.where(im<=.0031308,im*12.92,1.055*np.power(im,1/2.4)-.055); sr+=np.random.default_rng(1).normal(0,.004,sr.shape); cv2.imwrite(D+'bg.png',cv2.resize((sr.clip(0,1)*65535).astype(np.uint16)[...,::-1],(1080,1920),interpolation=cv2.INTER_CUBIC))
def captex(G):
    import tx,re; tx.css=re.sub(r'\.n\{[^}]*\}','',tx.css)+'.n{direction:ltr;unicode-bidi:isolate;font-variant-numeric:tabular-nums;display:inline-block}'; D=G['DD']; Q={}; P_={}
    for k,v in G.get('LAB',{}).items():
        t,c=v[0],v[1]; w=v[2] if len(v)>2 else 1400; P_[k]=(w,230,f"<div style='width:{w}px;height:230px;display:flex;align-items:center;justify-content:{'center' if len(v)>3 and v[3]=='c' else 'flex-start'};font-size:150px;font-weight:800;color:{c};white-space:nowrap;line-height:1.2'>{t}</div>")
    P_.update(G.get('IMG',{})); COL={'g':('#1FD494','0 4px 0 #0a7d56,0 8px 0 #075c40'),'a':('#F7B23F','0 4px 0 #a5690c,0 8px 0 #7a4c06'),'w':('#F4F1E8','0 4px 0 #6d8791,0 8px 0 #45606b')}
    for i,c in enumerate(G['CAP']):
        a,b,k=c[:3]; col,sh=COL[k]; n=len(re.sub('<[^>]*>','',b)); fs=min(150,int(150*11.5/max(11.5,n)))
        Q[f'{i}a']=(1080,130,f"<div style='font-size:72px;font-weight:700;color:#F4F1E8;text-align:center;line-height:1.2;padding-top:20px;text-shadow:0 3px 16px rgba(0,16,24,.7)'>{a}</div>"); Q[f'{i}b']=(1080,300,f"<div style='text-align:center;height:300px;line-height:190px'><span id=b style='display:inline-block;font-size:150px;font-weight:900;color:{col};line-height:1.25;white-space:nowrap;vertical-align:top;text-shadow:{sh},0 20px 34px rgba(0,16,24,.65)'>{b}</span></div><script>document.fonts.ready.then(()=>{{const e=document.getElementById('b');let f=150;while(e.offsetWidth>980&&f>70){{f-=2;e.style.fontSize=f+'px'}}}})</script>")
    nt="<div style='font-size:28px;font-weight:500;color:#cfd8d6;line-height:1.5'>أرقام للتوضيح</div>" if G.get('NOTE',True) else "<div style='height:42px'></div>"
    Q['hd']=(1080,140,f"<div style='text-align:center;text-shadow:0 2px 10px rgba(0,16,24,.8)'>{nt}<div style='font-size:35px;font-weight:700;color:#E6EEF1;direction:ltr;line-height:1.4'>@snbelsystem</div></div>")
    os.makedirs(D+'cap',exist_ok=True); tx.make(D[:-1],P_); tx.make(D+'cap',Q); mkbg(D,G.get('BG',0))
def scene(G,W,H,S):
    global s,c,DD; import builtins
    s,c=init(W,H,S,('#04161e',G.get('AMBI',.35))); import lib; lib.s,lib.c=s,c
    G['s']=s; ap=G['build'](); cam_setup(G); s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=96
    for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
    c.use_light_tree=False; c.max_bounces=4; c.glossy_bounces=2; c.diffuse_bounces=2; c.transmission_bounces=1; c.transparent_max_bounces=8; c.sample_clamp_indirect=3; pose=pchip(G['KEYS'])
    def apply(t):
        x,y,z,az,el,ds=pose(t)[:6]; T=V((x,y,z)); a,e=rad(az),rad(el); cam.location=T+V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*ds; cam.rotation_euler=(T-cam.location).to_track_quat('-Z','Y').to_euler()
        ff=G.get('FOC',.35); cam.data.dof.focus_distance=max(1,ds-ff); cam.data.dof.aperture_fstop=G.get('FST',.8)*(1 if ds<18 else 1.2); ap(t)
    return apply
def analyse(G,apply):
    """how fast the picture moves at every frame -> 1,2 or 3 frame steps"""
    import numpy as np; from bpy_extras.object_utils import world_to_camera_view as wv
    NF=G['NF']; ob=[o for o in bpy.data.objects if o.name[:4] not in('dust','bgp','cam') and o.type in('MESH','CURVE','FONT') and o.name!='bgp']; TX=[o for o in ob if o.type=='FONT']; prev=None; sp_=np.zeros(NF); vis=[]; txt=[]
    for f in range(0,NF):
        apply(f/FPS); bpy.context.view_layer.update(); P=np.array([[*wv(s,cam,o.matrix_world@V(k))[:2]] for o in ob for k in (o.bound_box[0],o.bound_box[6])]); h=[bool(o.hide_render or max(abs(v) for v in o.matrix_world.to_scale())<.02) for o in ob]
        if prev is not None:
            on=np.repeat([not a and not b for a,b in zip(h,vis[-1])],2)&(np.abs(P-.5).max(1)<.75); d=np.hypot((P-prev)[:,0]*720,(P-prev)[:,1]*1280)[on]; sp_[f]=np.percentile(d,97) if len(d) else 0
        prev=P; vis.append(h); txt.append([o.data.body for o in TX])
    F={0,NF-1}; f=0; sp_[0]=sp_[1]
    while f<NF: 
        F.add(f); v=sp_[f:f+3].max(); f+=1 if v>15 else 2 if v>5.5 else 3 if max(v,sp_[min(f+3,NF-1)])>1.6 else 4
    for f in range(1,NF):
        if vis[f]!=vis[f-1]: F|={f-1,f}
        elif txt[f]!=txt[f-1]: F.add(f)
    return sorted(F),sp_
def main(G):
    global DD; DD=G['DD']=os.path.dirname(os.path.abspath(G['__file__']))+'/'; os.chdir(DD); A=sys.argv[2:]; m=MODE
    if m=='tex': captex(G)
    elif m=='st':
        W,H,S=(int(A[1]),int(int(A[1])*16/9),int(A[2]) if len(A)>2 else 6) if len(A)>1 else (360,640,6); ap=scene(G,W,H,S); os.makedirs('st',exist_ok=True); [os.remove('st/'+q) for q in os.listdir('st')]
        for f in map(int,A[0].split(',')): t0=time.time(); ap(f/FPS); s.render.filepath=f'{DD}st/{f:04d}.jpg'; bpy.ops.render.render(write_still=True); print('T',f,round(time.time()-t0,1),flush=True)
        import cv2,numpy as np; I=[cv2.imread('st/'+p) for p in sorted(os.listdir('st'))]; [cv2.putText(i,p[:4],(6,i.shape[0]-8),0,.6,(255,255,255),1) for i,p in zip(I,sorted(os.listdir('st')))]; n=min(7,len(I)); I+= [np.zeros_like(I[0])]*((-len(I))%n); X=np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]); q=min(1,2000/X.shape[1]); cv2.imwrite('st.png',cv2.resize(X,None,fx=q,fy=q,interpolation=3))
    elif m in('fin','frames'):
        import numpy as np; ap=scene(G,720,1280,5); os.makedirs('fin',exist_ok=True); t0=time.time()
        if not os.path.exists('frames.json'): F,sp_=analyse(G,ap); json.dump(dict(F=F,v=[round(float(x),1) for x in sp_]),open('frames.json','w')); print('FRAMES',len(F),'of',G['NF'],round(time.time()-t0,1),flush=True)
        J=json.load(open('frames.json')); F=J['F']; sv=J['v']
        if m=='frames': return
        L=[f for f in F if not os.path.exists(f'fin/{f:04d}.jpg')]; fast=lambda f:sv[f]>13
        samp=[]; AN=[]
        for t in map(float,np.linspace(0,G['NF']/FPS,60)): ap(t); samp.append({o.name:(tuple(o.location),tuple(o.rotation_euler),tuple(o.scale)) for o in bpy.data.objects})
        AN=[o for o in bpy.data.objects if any(q[o.name]!=samp[0][o.name] for q in samp)]
        s.render.use_persistent_data=True; s.render.motion_blur_shutter=.45
        for f in sorted(set(g for f in L for g in ((f-1,f,f+1) if fast(f) else (f,)))):
            ap(max(0,f/FPS))
            for o in AN:
                for q in ('location','rotation_euler','scale'): o.keyframe_insert(q,frame=f)
            cam.data.dof.keyframe_insert('focus_distance',frame=f); cam.data.dof.keyframe_insert('aperture_fstop',frame=f)
        print('KEYS',len(L),len(AN),round(time.time()-t0,1),flush=True)
        for f in L:
            t0=time.time(); s.render.use_motion_blur=bool(fast(f)); s.frame_set(f); ap(f/FPS); s.frame_set(f); s.render.filepath=f'{DD}fin/tmp{os.getpid()}.jpg'; bpy.ops.render.render(write_still=True); os.rename(s.render.filepath,f'{DD}fin/{f:04d}.jpg'); print('T',f,round(time.time()-t0,1),flush=True)
        open('fin.done','w').write('ok')
    elif m=='snd': import music; music.make(G['MUS'],G['NF']/FPS,G['FX'])
    elif m in('cap','asm','mix','pre','cov'):
        import post,cv2,numpy as np; from post import over,base,bloom,fin as finish,grains,fogtab,fog,bk,sm as sm_; TOT=G['NF']; CC=post.caps(); GR=grains(2.6); dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[0:1280,0:720].astype(np.float32); ex=lambda i:os.path.exists(f'fin/{i:04d}.jpg'); rdj=lambda i:cv2.imread(f'fin/{i:04d}.jpg')
        SV=json.load(open('frames.json'))['v'] if os.path.exists('frames.json') else [99.]*TOT
        def clean(f,g,lim): # drop flow that is too long or does not come back to where it started, fill from good neighbours
            m=np.hypot(f[...,0],f[...,1]); gb_=cv2.remap(g,xx+f[...,0],yy+f[...,1],1,borderMode=1); e=np.hypot(f[...,0]+gb_[...,0],f[...,1]+gb_[...,1]); w=((m<=lim)&(e<1.2+.12*m)).astype(np.float32)
            if w.mean()>.9995: return f
            n=cv2.blur(f*w[...,None],(25,25)); d=cv2.blur(w,(25,25)); n2=cv2.blur(f*w[...,None],(121,121)); d2=cv2.blur(w,(121,121)); q=np.where(d[...,None]>.12,n/(d[...,None]+1e-4),n2/(d2[...,None]+1e-3)); return np.where(w[...,None]>0,f,q).astype(np.float32)
        def src(i):
            if m=='cap': q=sorted(int(p[:4]) for p in os.listdir('st')); j=min(q,key=lambda a:abs(a-i)); return cv2.resize(cv2.imread(f'st/{j:04d}.jpg'),(720,1280),interpolation=2)
            if ex(i): return rdj(i)
            a=i-1
            while a>0 and not ex(a): a-=1
            b=i+1
            while b<TOT and not ex(b): b+=1
            if b>=TOT: return rdj(a)
            u=(i-a)/(b-a); X,Y=rdj(a),rdj(b); ga,gb=[cv2.cvtColor(q,6) for q in (X,Y)]; f=dis.calc(ga,gb,None); g=dis.calc(gb,ga,None); lim=2.5+1.35*(b-a)*max(SV[a:b+1]); f,g=clean(f,g,lim),clean(g,f,lim); return cv2.addWeighted(cv2.remap(X,xx-f[...,0]*u,yy-f[...,1]*u,1,borderMode=1),1-u,cv2.remap(Y,xx-g[...,0]*(1-u),yy-g[...,1]*(1-u),1,borderMode=1),u,0)
        TAB=fogtab(600,390.,1.15,.95); FOG=G.get('FOG',[])
        def plate(v):
            t=v/30; im=base(src(v)); im=bloom(im,112,.40,.45); im=finish(im,GR[v%6],.32); k=max([q*sm_((t-a)/.5)*(1-sm_((t-b)/.6)) for a,b,q in FOG]+[0])
            if k>.01: fog(im,TAB,(30,20,4),k)
            return im
        if m=='cov': # reel cover: the hook lowered into the 3:4 grid crop
            im=plate(int(A[0]) if A else 36); TB=fogtab(900,700.,1.3,.9); fog(im,TB,(30,20,4),1); over(im,CC['0a'],0,282,1.,1.12); over(im,CC['0b'],0,392,1.,1.08); over(im,CC['hd'],0,1752); cv2.imwrite('cov.jpg',im,[1,92]); print('COV',os.path.getsize('cov.jpg')>>10,'KB'); return
        if m=='pre': # everything except captions and sound, kept so that a caption or voice change costs a minute
            p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','11','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','bgtmp.mp4'],stdin=subprocess.PIPE)
            for v in range(TOT): p.stdin.write(plate(v).tobytes())
            p.stdin.close(); p.wait(); os.rename('bgtmp.mp4','bg.mp4'); print('PRE',TOT,p.returncode,os.path.getsize('bg.mp4')>>20,'MB'); return
        if m=='asm' and os.path.exists('bg.mp4'):
            P=subprocess.Popen(['ffmpeg','-loglevel','error','-i','bg.mp4','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); plate=lambda v:np.frombuffer(P.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3).copy()
        def frame(v):
            t=v/30; im=plate(v)
            for i,c_ in enumerate(G['CAP']):
                a,b=c_[3],c_[4]; loop0=a<=0
                if a<=t<b or (loop0 and t<b):
                    q=1-cl((t-(b-.16))/.16) if b<TOT/30-.05 else 1; u=9 if loop0 else (t-a)/.28; over(im,CC[f'{i}a'],0,70-26*(1-eo(u))-34*(1-q),cl(u*1.5)*q); u=9 if loop0 else (t-a-(c_[5] if len(c_)>5 else .12))/.34
                    if u>0: over(im,CC[f'{i}b'],0,158-34*(1-q),cl(u*2.2)*q,.76+.24*bk(u))
            over(im,CC['hd'],0,1752); return im
        if m=='cap':
            I=[cv2.resize(frame(v),(300,533),interpolation=3) for v in map(int,A[0].split(','))]; n=min(7,len(I)); I+=[np.zeros_like(I[0])]*((-len(I))%n); cv2.imwrite('cap.png',np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)])); return
        if m=='asm': post.main([0,'v.mp4'],frame,TOT)
        if m in('asm','mix'):
            NAME=G['NAME']; json.dump(G['VO'],open('vo.json','w')); print(subprocess.run(['python3','/home/claude/worlds/vomix2.py',DD+'v.mp4',DD+'n.mp4',DD+'vo.json'],cwd='/home/claude/worlds',capture_output=True,text=True).stdout)
            subprocess.run(['ffmpeg','-v','error','-y','-i','n.mp4','-c:v','libx264','-preset','medium','-crf','25','-aq-mode','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar','48000','-af','aresample=192000,alimiter=limit=0.84:attack=2:release=60:level=false,aresample=48000','-movflags','+faststart',NAME+'.mp4']); print(os.path.getsize(NAME+'.mp4')); print(subprocess.run(f"ffmpeg -hide_banner -i '{NAME}.mp4' -af loudnorm=print_format=summary -vn -f null - 2>&1 | grep -E 'Input Integrated|Input True'",shell=True,capture_output=True,text=True).stdout)
