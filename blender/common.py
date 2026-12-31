"""Shared kit for every city. Metres, Z up, origin at base centre of the tray.
The viewer stands at -Y looking toward +Y."""
import bpy, math, random, os, sys
import numpy as np
from mathutils import Vector, Matrix
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAY_R = 520.0
LM_SCALE = 4.0          # lightmap range: stored value 1.0 == irradiance 4.0

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)

class Builder:
    """Collects faces, then becomes one mesh with per-corner colour."""
    def __init__(s): s.v=[]; s.f=[]; s.c=[]; s.sm=[]
    def add(s, verts, faces, col, smooth=False):
        o=len(s.v); s.v += [tuple(v) for v in verts]
        many = isinstance(col, list)
        for i,f in enumerate(faces):
            s.f.append([o+k for k in f]); s.c.append(col[i] if many else col); s.sm.append(smooth)
    def obj(s, name, mat):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f)
        at=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
        n=np.array([len(f) for f in s.f]); c=np.array(s.c, dtype=np.float32)
        c=np.concatenate([c, np.ones((len(c),1),np.float32)],1)
        at.data.foreach_set('color', np.repeat(c, n, axis=0).ravel())
        me.polygons.foreach_set('use_smooth', s.sm); me.materials.append(mat); me.update()
        ob=bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); return ob

L=Builder(); W=Builder(); K=Builder()      # lit surfaces, windows, bulbs
rng=random.Random(2027)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'
    p=bpy.context.preferences.addons['cycles'].preferences
    try:
        p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use = True
        s.cycles.device='GPU'
    except Exception as e: print('GPU unavailable', e)
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(*lin('#22305e'),1); bg.inputs[1].default_value=.34

def xf(x=0,y=0,z=0,rot=0,s=1): return Matrix.Translation((x,y,z)) @ Matrix.Rotation(rot,4,'Z') @ Matrix.Scale(s,4)
def ap(M, vs): return [M @ Vector(v) for v in vs]

def box(cx,cy,z0,sx,sy,sz,col,M=Matrix(),taper=1.0,b=None):
    a,d=sx/2,sy/2; t=taper
    vs=[(cx-a,cy-d,z0),(cx+a,cy-d,z0),(cx+a,cy+d,z0),(cx-a,cy+d,z0),
        (cx-a*t,cy-d*t,z0+sz),(cx+a*t,cy-d*t,z0+sz),(cx+a*t,cy+d*t,z0+sz),(cx-a*t,cy+d*t,z0+sz)]
    (b or L).add(ap(M,vs),[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],col)

def prism(poly,z0,z1,col,M=Matrix(),b=None,side=None):
    n=len(poly); ar=sum(poly[i][0]*poly[(i+1)%n][1]-poly[(i+1)%n][0]*poly[i][1] for i in range(n))
    if ar<0: poly=poly[::-1]
    vs=[(x,y,z0) for x,y in poly]+[(x,y,z1) for x,y in poly]
    fs=[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    (b or L).add(ap(M,vs),fs,[col]+[side or col]*n)

def lathe(prof,col,cx=0,cy=0,n=32,M=Matrix(),b=None,smooth=True):
    vs=[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]
    fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    (b or L).add(ap(M,vs),fs,col,smooth)

def beam(p,q,w,col,M=Matrix(),h=None,b=None):
    p=Vector(p);q=Vector(q);d=(q-p); 
    if d.length<1e-6: return
    d.normalize(); up=Vector((0,0,1)) if abs(d.z)<.98 else Vector((1,0,0))
    s=d.cross(up).normalized()*w/2; u=d.cross(s.normalized())*(h or w)/2   # right-handed, so faces point outward
    vs=[p-s-u,p+s-u,p+s+u,p-s+u,q-s-u,q+s-u,q+s+u,q-s+u]
    (b or L).add(ap(M,vs),[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],col)

def bulb(p,r,col,M=Matrix()):
    x,y,z=p; vs=[(x+r,y,z),(x-r,y,z),(x,y+r,z),(x,y-r,z),(x,y,z+r),(x,y,z-r)]
    K.add(ap(M,vs),[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)],col)

WARM=[lin(c) for c in ('#ffc274','#ffb35c','#ffd9a0','#ffe9c8')]; COOL=[lin(c) for c in ('#bcd8ff','#d9ecff')]
def pick(cool=.2):
    c=rng.choice(COOL if rng.random()<cool else WARM); k=rng.uniform(.25,1)**1.3
    return tuple(x*k for x in c)

def windows(cx,cy,z0,sx,sy,sz,M=Matrix(),lit=.5,fh=8,cw=6.5,cool=.2,fill=(.62,.5)):
    a,d,e=sx/2,sy/2,.25
    for ox,oy,ux,uy,w in ((cx-a,cy-d-e,1,0,sx),(cx+a+e,cy-d,0,1,sy),(cx+a,cy+d+e,-1,0,sx),(cx-a-e,cy+d,0,-1,sy)):
        nc=max(1,int((w-2)/cw)); nr=max(1,int((sz-3)/fh)); g=w/nc
        for r in range(nr):
            rowlit = lit*(1.7 if rng.random()<.15 else rng.uniform(.5,1.15))
            for c in range(nc):
                if rng.random()>rowlit: continue
                s0=g*(c+.5-fill[0]/2); s1=g*(c+.5+fill[0]/2); z=z0+2+fh*r+fh*.25; z1=z+fh*fill[1]
                W.add(ap(M,[(ox+ux*s0,oy+uy*s0,z),(ox+ux*s1,oy+uy*s1,z),(ox+ux*s1,oy+uy*s1,z1),(ox+ux*s0,oy+uy*s0,z1)]),[(0,1,2,3)],pick(cool))

TOWER=[lin(c) for c in ('#5b6478','#6d6a72','#4b5a70','#7a7068','#59606a')]
def tower(x,y,w,d,h,rot=0,z=4,style=None,lit=.5,cool=.25):
    M=xf(x,y,z,rot); col=rng.choice(TOWER); style=style or rng.choice(('slab','step','crown','slab'))
    if style=='step':
        h1=h*rng.uniform(.55,.72); h2=h*.88
        for a,(z0,z1) in ((1,(0,h1)),(.78,(h1,h2)),(.5,(h2,h))):
            box(0,0,z0,w*a,d*a,z1-z0,col,M); windows(0,0,z0,w*a,d*a,z1-z0,M,lit,cool=cool)
    else:
        box(0,0,0,w,d,h,col,M); windows(0,0,0,w,d,h,M,lit,cool=cool)
        box(0,0,h,w*.6,d*.6,6,col,M)
        if style=='crown':
            c=rng.choice(WARM+COOL)
            for sx,sy,ax,ay in ((w,.8,0,-d/2-.3),(w,.8,0,d/2+.3),(.8,d,-w/2-.3,0),(.8,d,w/2+.3,0)): box(ax,ay,h-3,sx,sy,2.2,c,M,b=K)
    if h>120:
        beam((0,0,h),(0,0,h+22),1.4,col,M); bulb((0,0,h+23),1.8,lin('#ff3322'),M)

def smooth_poly(p,k=6):
    n=len(p);o=[]
    for i in range(n):
        a,b,c,d=(Vector(p[(i+j)%n]) for j in (-1,0,1,2))
        for s in range(k):
            t=s/k; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o
def land(p,h=4,top='#39423d',wall='#8b8070',k=6):
    q=smooth_poly(p,k) if k else p
    q=[(x,y) if math.hypot(x,y)<TRAY_R-6 else ((TRAY_R-6)*x/math.hypot(x,y),(TRAY_R-6)*y/math.hypot(x,y)) for x,y in q]
    prism(q,-3,h,lin(top),side=lin(wall)); return q
def inside(p,x,y):
    r=False;j=len(p)-1
    for i in range(len(p)):
        if (p[i][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0]: r=not r
        j=i
    return r
def shore_lamps(q,step=22,z=4,h=5):
    acc=0
    for i in range(len(q)):
        a=Vector(q[i]);b=Vector(q[(i+1)%len(q)]); acc+=(b-a).length
        if acc>step and math.hypot(*a)<TRAY_R-14:
            acc=0; c=a*.985; bulb((a.x,a.y,z+h),1.15,lin('#ffc67a')); beam((a.x,a.y,z),(a.x,a.y,z+h),.5,lin('#333333'))
def tree(x,y,h,z=4):
    g=[lin('#2f4a34'),lin('#3a5a3a'),lin('#28402f')]
    beam((x,y,z),(x,y,z+h*.4),h*.1,lin('#4a3a2c')); r=h*.42
    lathe([(0.01,z+h*.28),(r*.8,z+h*.4),(r,z+h*.6),(r*.7,z+h*.85),(.01,z+h)],rng.choice(g),x,y,n=8)
def boat(x,y,rot,l=34,hull='#1f5a44',cabin='#efe3c4'):
    M=xf(x,y,0,rot); w=l*.27
    prism([(-l/2,-w/2),(l*.3,-w/2),(l/2,0),(l*.3,w/2),(-l/2,w/2)],-1,3.4,lin(hull),M)
    for z,s in ((3.4,.78),(7,.6)):
        box(-l*.04,0,z,l*s,w*.74,3.4,lin(cabin),M); windows(-l*.04,0,z-2.6,l*s,w*.74,8,M,1.3,fh=5,cw=3.4,cool=0,fill=(.7,.36))
    beam((0,0,10),(0,0,17),.6,lin(cabin),M); bulb((0,0,17.4),.9,(1,1,1),M)

def lamp(kind,p,to=None,power=1e5,col='#ffffff',size=6,angle=60):
    d=bpy.data.lights.new('l',kind); d.energy=power; d.color=lin(col)
    if kind=='SPOT': d.spot_size=math.radians(angle); d.spot_blend=.7; d.shadow_soft_size=size
    elif kind=='AREA': d.size=size
    else: d.shadow_soft_size=size
    o=bpy.data.objects.new('l',d); o.location=p; bpy.context.collection.objects.link(o)
    if to is not None: o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler()

def tray():
    R=TRAY_R; lathe([(.01,-34),(R-14,-34),(R+6,-24),(R+6,3),(R+3,5.5),(R-3,5.5),(R-5,3),(R-5,-14)],lin('#d6a45c'),n=128)
    for i in range(72):
        a=2*math.pi*i/72; lamp('POINT',((R+42)*math.cos(a),(R+42)*math.sin(a),6),None,1.5e4,'#ffcf92',6)

def material(name,kind):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Color'
    if kind=='lit':
        b=nt.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.62
        nt.links.new(at.outputs[0],b.inputs['Base Color'])
    else:
        b=nt.nodes.new('ShaderNodeEmission'); b.inputs[1].default_value=kind; nt.links.new(at.outputs[0],b.inputs[0])
    nt.links.new(b.outputs[0],out.inputs[0]); return m

def assemble():
    return L.obj('lit',material('lit','lit')), W.obj('windows',material('windows',2.2)), K.obj('bulbs',material('bulbs',9.0))

def preview(name,cam=(0,-1150,330),to=(0,40,70),lens=42,res=(768,768),spp=48,water=True):
    s=bpy.context.scene; o=None
    if water:
        bpy.ops.mesh.primitive_circle_add(vertices=128,radius=TRAY_R-5,fill_type='NGON'); o=bpy.context.object
        m=bpy.data.materials.new('water'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value=(.003,.006,.014,1); b.inputs['Roughness'].default_value=.09; o.data.materials.append(m)
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=1e5; co=bpy.data.objects.new('c',c); co.location=cam
    co.rotation_euler=(Vector(to)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(co); s.camera=co
    s.render.resolution_x,s.render.resolution_y=res; s.cycles.samples=spp; s.cycles.use_denoising=True
    s.view_settings.view_transform='AgX'; s.render.image_settings.file_format='JPEG'
    s.render.filepath=os.path.join(ROOT,'previews',name+'.jpg'); bpy.ops.render.render(write_still=True)
    if o: bpy.data.objects.remove(o)

def bake_export(city,objs,size=2048,spp=384):
    lit=objs[0]; s=bpy.context.scene
    bpy.ops.object.select_all(action='DESELECT'); lit.select_set(True); bpy.context.view_layer.objects.active=lit
    lit.data.uv_layers.new(name='UVMap')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.0006,area_weight=0); bpy.ops.object.mode_set(mode='OBJECT')
    img=bpy.data.images.new('lm',size,size,float_buffer=True); nt=lit.data.materials[0].node_tree
    n=nt.nodes.new('ShaderNodeTexImage'); n.image=img; nt.nodes.active=n
    s.cycles.samples=spp; s.render.bake.margin=3
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
    px=np.empty(size*size*4,np.float32); img.pixels.foreach_get(px); px=px.reshape(-1,4)
    px[:,:3]=np.clip(px[:,:3]/LM_SCALE,0,1)**(1/2.2); px[:,3]=1
    out=bpy.data.images.new('lm8',size,size); out.colorspace_settings.name='Non-Color'; out.pixels.foreach_set(px.ravel())
    d=os.path.join(ROOT,'public','cities'); out.filepath_raw=os.path.join(d,city+'.webp'); out.file_format='WEBP'
    s.render.image_settings.file_format='WEBP'; out.save(quality=82)
    nt.nodes.remove(n)
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw',city+'.glb'),use_selection=True,export_materials='PLACEHOLDER',
        export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_yup=True,export_apply=True)
    print('EXPORT',city,[len(o.data.polygons) for o in objs],os.path.getsize(os.path.join(d,city+'.webp'))//1024)
