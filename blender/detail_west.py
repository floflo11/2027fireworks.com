"""Shared detail parts for the western cities. Everything takes real metres unless a name says tray units.
Import after start()/begin() has run: these read kit.U, common.TRAY_R at call time."""
import bpy, math
import kit, common
from more import *

# ---------- sculpted shapes: overlap simple solids, fuse them into one skin ----------
class Clay:
    """Collect ellipsoids, limbs and lofts, then fuse() them into a single smooth mesh in the lit layer."""
    def __init__(s): s.v=[]; s.f=[]
    def _add(s,vs,fs): o=len(s.v); s.v+=[tuple(v) for v in vs]; s.f+=[[o+k for k in f] for f in fs]
    def rings(s,secs):
        n=len(secs[0]); m=len(secs); s._add([p for q in secs for p in q],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)]+[tuple(range(n))[::-1],tuple((m-1)*n+i for i in range(n))])
    def ell(s,c,r,rot=(0,0,0),n=18):
        from mathutils import Euler
        R=Euler([math.radians(a) for a in rot]).to_matrix(); r=(r,r,r) if not isinstance(r,tuple) else r; S=[]
        for j in range(1,n//2):
            t=-math.pi/2+math.pi*j/(n//2); S.append([Vector(c)+R@Vector((r[0]*math.cos(t)*math.cos(2*math.pi*i/n),r[1]*math.cos(t)*math.sin(2*math.pi*i/n),r[2]*math.sin(t))) for i in range(n)])
        s.rings(S)
    def limb(s,pts,n=12,flat=1.0):
        """pts: (x, y, z, radius) along a path."""
        P=[Vector(p[:3]) for p in pts]; S=[]
        for i,p in enumerate(P):
            d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=Vector((0,0,1)) if abs(d.z)<.95 else Vector((1,0,0)); u=d.cross(a).normalized(); w=u.cross(d).normalized(); r=pts[i][3]
            S.append([p+u*(r*math.cos(2*math.pi*k/n))+w*(r*flat*math.sin(2*math.pi*k/n)) for k in range(n)])
        s.rings(S); [s.ell(P[i],pts[i][3]*.98,n=10) for i in (0,len(P)-1)]
    def block(s,c,size,taper=1.0,k=1):
        x,y,z=c; a,b,h=size[0]/2,size[1]/2,size[2]; s.rings([[(x-a*t,y-b*t,z+h*f),(x+a*t,y-b*t,z+h*f),(x+a*t,y+b*t,z+h*f),(x-a*t,y+b*t,z+h*f)] for f,t in ((0,1),(1,taper))])
    def fuse(s,M,col,voxel=.3,smooth=4,faces=6000,dest=None,flat=False):
        """col may be a colour or a function of the local (point, normal)."""
        me=bpy.data.meshes.new('clay'); me.from_pydata(s.v,[],s.f); me.update(); ob=bpy.data.objects.new('clay',me); bpy.context.collection.objects.link(ob)
        m=ob.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=voxel
        if smooth: m=ob.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=smooth
        dg=bpy.context.evaluated_depsgraph_get(); n=len(ob.evaluated_get(dg).to_mesh().polygons)
        if n*2>faces: m=ob.modifiers.new('d','DECIMATE'); m.ratio=faces/(n*2)
        dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg).to_mesh(); c=[col(p.center,p.normal) for p in e.polygons] if callable(col) else col
        (dest or L).add([M@v.co for v in e.vertices],[tuple(p.vertices) for p in e.polygons],c,not flat); bpy.data.objects.remove(ob)

def sign(M,text,h,col,depth=1.0,b=None,gap=1.0):
    """Upright letters facing the viewer, h metres tall, centred on the origin of M. One colour, or one per letter."""
    cu=bpy.data.curves.new('t','FONT'); cu.body=text; cu.size=h/.7; cu.extrude=depth/2; cu.align_x='CENTER'; cu.space_character=gap; cu.resolution_u=2; cu.offset=h*.012
    ob=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(ob); me=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    R=M@Matrix.Rotation(math.pi/2,4,'X'); xs=[v.co.x for v in me.vertices]; x0,x1=min(xs),max(xs)
    c=[lin(col[min(len(col)-1,int((p.center.x-x0)/(x1-x0)*len(col)))]) for p in me.polygons] if isinstance(col,(list,tuple)) else lin(col)
    (b or K).add([R@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons],c); bpy.data.objects.remove(ob)

# ---------- small lights ----------
def speck(p,r,c,M=Matrix()):
    """The cheapest light: four faces, for crowds and strings of bulbs."""
    x,y,z=p; r*=kit.U; K.add(ap(M,[(x+r,y+r,z+r),(x-r,y-r,z+r),(x-r,y+r,z-r),(x+r,y-r,z-r)]),[(0,2,1),(0,1,3),(0,3,2),(1,2,3)],lin(c) if isinstance(c,str) else c)
PARTY=('#ff5a6e','#ffd05a','#5fd0ff','#7dff9a','#ff8ae0','#fff1d0')
def festoon(p,q,sag,n=10,cols=('#ffd9a0',),r=.6,M=Matrix(),wire=False):
    """Bulbs on a hanging wire between two points."""
    p,q=Vector(p),Vector(q); a=None
    for i in range(n+1):
        t=i/n; v=p.lerp(q,t)-Vector((0,0,sag*4*t*(1-t))); speck(v,r,cols[i%len(cols)],M)
        if wire and a: beam(a,v,.25*kit.U,lin('#3a3632'),M)
        a=v
def crowd(land_,n,depth=16,test=None,cols=('#ffe2b8','#ffffff','#ffd28a','#bcd8ff','#ff9ac0'),z=4,front=True):
    """People with phones and sparklers along the water's edge."""
    U=kit.U; m=len(land_); k=0
    for _ in range(n*12):
        if k>=n: break
        i=rng.randrange(m); a,b=Vector(land_[i]),Vector(land_[(i+1)%m]); p=a.lerp(b,rng.random()); d=(b-a)
        if d.length<1e-6 or p.length>common.TRAY_R-20*U or (front and d.x<abs(d.y)*.25): continue   # land is counter-clockwise or not: only edges running left to right face the viewer
        nn=Vector((-d.y,d.x)).normalized(); p=p+nn*rng.uniform(1.5,depth)*U
        if not inside(land_,p.x,p.y) or (test and not test(p.x,p.y,U)): continue
        k+=1; speck((p.x,p.y,z+rng.uniform(1.5,2.6)*U),rng.uniform(.28,.5),rng.choice(cols))
def glow(t,land_,n,power=6e3,col='#ffb265',h=13,gap=30,test=None):
    """Baked street light pooled between the buildings, so towns never read as black boxes. Costs nothing in the page."""
    U=kit.U; xs=[p[0] for p in land_];ys=[p[1] for p in land_]; got=[]
    for _ in range(n*30):
        if len(got)>=n: break
        x,y=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys))
        if math.hypot(x,y)>common.TRAY_R-16*U or not inside(land_,x,y) or any(math.hypot(x-a,y-b)<gap*U for a,b in got) or (test and not test(x,y,U)): continue
        if any(math.hypot(x-a,y-b)<r*.95 for a,b,r in t.p if r<60*U): continue
        got.append((x,y)); lamp('POINT',(x,y,4+h*U),None,power*U*U,col,2.5*U)
def road(t,pts,w=13,gap=20,lampc='#ffc070',z=4,cars=.6,surface='#3a3a40',lampson=True):
    """A street through the town, in tray units: keeps buildings off it, adds lamps and traffic. Call before Town.fill."""
    U=kit.U; P=[Vector((x*U,y*U)) for x,y in pts]; w*=U; acc=0
    for a,b in zip(P,P[1:]):
        d=b-a; ln=d.length; u=d/ln; nn=Vector((-u.y,u.x)); n=max(1,int(ln/(w*.7)))
        if t:
            for i in range(n+1): p=a.lerp(b,i/n); t.p.append((p.x,p.y,w*.62))
        e=[a-nn*w/2,b-nn*w/2,b+nn*w/2,a+nn*w/2]; L.add([(p.x,p.y,z+.35) for p in e],[(0,1,2,3)],lin(surface))
        if lampson:
            for i in range(int(ln/(gap*U))+1):
                for s in (-1,1): p=a+u*min(ln,i*gap*U)+nn*s*w*.56; dot((p.x,p.y,z+5.5*U),.85,lampc)
        for i in range(int(ln/(7*U)*cars)):
            s=rng.choice((-1,1)); p=a+u*rng.uniform(0,ln)+nn*s*w*rng.uniform(.12,.34); M=xf(p.x,p.y,z+.6,math.atan2(u.y,u.x)); box(0,0,0,4.2*U,1.7*U,1.4*U,lin('#fff2d8') if (s*(1 if abs(u.x)>abs(u.y) and u.x>0 else -1))<0 else lin('#ff3a26'),M,b=K)
def beacon(M,h,c='#ff3322'): beam((0,0,0),(0,0,h),.8*kit.U,lin('#8890a0'),M); dot((0,0,h),1.4,c,M)

# ---------- buildings ----------
def glass(x,y,w,d,h,rot=0,col='#46546a',cool=.5,lit=.6,crown=None,taper=1.0,chamfer=0,z=4,fl=None):
    """A modern tower whose windows follow its shape. taper is the top width as a share of the base."""
    U=kit.U; M=xf(x,y,z,rot); c=chamfer*min(w,d)/2; fl=fl or max(4,int(h/(5.6*U)))
    def sec(zz):
        k=1-(1-taper)*zz/h; a,b=w/2*k,d/2*k; q=c*k; nx=max(3,int(w/(4.6*U))); ny=max(3,int(d/(4.6*U)))
        r=[(-a+q+(2*a-2*q)*i/nx,-b) for i in range(nx+(1 if q else 0))]+[(a,-b+q+(2*b-2*q)*i/ny) for i in range(ny+(1 if q else 0))]+[(a-q-(2*a-2*q)*i/nx,b) for i in range(nx+(1 if q else 0))]+[(-a,b-q-(2*b-2*q)*i/ny) for i in range(ny+(1 if q else 0))]
        return r
    skin(M,sec,0,h,fl,lin(col),lit,cool)
    if crown:
        k=taper; a,b=w/2*k,d/2*k; [beam(p,q,1.1*U,lin(crown),M,b=K) for p,q in zip(*(lambda r:(r,r[1:]+r[:1]))([(-a,-b,h+.8),(a,-b,h+.8),(a,b,h+.8),(-a,b,h+.8)]))]
    box(0,0,h,w*taper*.5,d*taper*.5,4*U,lin(col),M); return M
def rooftop(x,y,w,d,z,rot=0,k=None):
    """Something on top: tank, plant room, garden or billboard."""
    U=kit.U; M=xf(x,y,z,rot); k=k or rng.choice(('tank','plant','garden','mast'))
    if k=='tank': [box(sx*1.6*U,sy*1.6*U,0,.5*U,.5*U,3*U,lin('#3a3430'),M) for sx in (-1,1) for sy in (-1,1)]; lathe([(2.4*U,3*U),(2.4*U,7*U),(.01,9*U)],lin('#6e4a32'),n=9,M=M)
    elif k=='plant': box(-w*.15,0,0,w*.4,d*.45,4*U,lin('#6a6e78'),M); box(w*.22,d*.1,0,w*.2,d*.3,2.6*U,lin('#7d8088'),M)
    elif k=='garden': [tree(*(M@Vector((rng.uniform(-.3,.3)*w,rng.uniform(-.3,.3)*d,0))).xy,5*U,z) for _ in range(4)]; [speck((w*.42*(-1+2*i/5),-d*.42,1.5*U),.5,'#ffd9a0',M) for i in range(6)]
    else: beacon(M,16*U)
def tent(x,y,s=5,c='#ffd08a'):
    """A glowing market stall, tray units."""
    U=kit.U; M=xf(x*U,y*U,4,rng.uniform(-.2,.2),U); box(0,0,0,s,s*.8,2.6,lin(c),M,b=W); loft(M,[rect(s*.6,s*.5,2.6),rect(.1,.1,5)],lin(rng.choice(('#c8404a','#e8e0d0','#3f6fa8'))))

# ---------- boats ----------
def partyboat(x,y,deg,l=44,hull='#e8e4da',cols=('#ffd9a0',),decks=2,glowc='#ffd9a0'):
    """River cruiser dressed in strings of bulbs, tray units."""
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U); w=l*.2
    prism([(-l/2,-w/2),(l*.34,-w/2),(l/2,0),(l*.34,w/2),(-l/2,w/2)],-1,3,lin(hull),M); h=3
    for i in range(decks): k=.8-.16*i; box(-l*.05,0,h,l*k,w*.8,3.2,lin('#8a8f98'),M); windows(-l*.05,0,h-1.4,l*k,w*.8,6.4,M,2,fh=4,cw=3,cool=0,fill=(.82,.6)); h+=3.6; box(-l*.05,0,h-.4,l*k*1.04,w*.86,.5,lin('#f4f1ea'),M)
    beam((0,0,h),(0,0,h+9),.5,lin('#f4f1ea'),M); [festoon((0,0,h+9),(s*l*.46,0,4),1.5,9,cols,.62,M) for s in (-1,1)]
    for i in range(int(l/5)): bulb((-l*.44+i*5*.88,-w/2-.2,2.6),.55,lin(glowc),M)

# ---------- keep the download small ----------
TRAY=lin('#d6a45c')
def slim(b):
    """Drop faces nobody can see: undersides at ground level and walls turned away from every camera angle.
    The page orbits 41 degrees at most and perspective adds 25, so only walls facing within 25 degrees of straight back go."""
    keep=[]
    for i,f in enumerate(b.f):
        p=[b.v[k] for k in f]; n=Vector((0,0,0))
        for (x0,y0,z0),(x1,y1,z1) in zip(p,p[1:]+p[:1]): n+=Vector(((y0-y1)*(z0+z1),(z0-z1)*(x0+x1),(x0-x1)*(y0+y1)))
        if n.length<1e-9: continue
        cx,cy=sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p)   # nothing but the brass tray itself may cross the rim
        if b.c[i]!=TRAY and (math.hypot(cx,cy)>common.TRAY_R-3*kit.U or max(math.hypot(q[0],q[1]) for q in p)>common.TRAY_R+9*kit.U): continue
        n.normalize()
        if n.y>.91 or (n.z<-.98 and max(q[2] for q in p)<12): continue
        keep.append(i)
    b.f=[b.f[i] for i in keep]; b.c=[b.c[i] for i in keep]; b.sm=[b.sm[i] for i in keep]
def side_cables(M,span,side,top,deck,width,col,n=16):
    """Side-span cables in short pieces, so the rim trims them neatly."""
    for s in (-1,1):
        for v in (-1,1): pts=[(s*(span/2+side*i/n),v*width/2,top+(deck+1-top)*i/n) for i in range(n+1)]; [beam(p,q,1.5*kit.U,col,M) for p,q in zip(pts,pts[1:])]
def finish(name,*a,**k):
    n=len(L.f); slim(L); slim(W); print('EXPORT faces',name,n,'->',len(L.f),len(W.f),len(K.f)); kit.finish(name,*a,**k)
def lite_tree(x,y,h,z=4):
    """A tree at half the faces of kit.tree, for forests. Assign it to kit.tree before Town.trees."""
    r=h*.42; c=lin(rng.choice(('#3d5f42','#4a704a','#345238'))); lathe([(r*.7,z+h*.28),(r,z+h*.58),(r*.62,z+h*.86),(.01,z+h)],c,x,y,6); beam((x,y,z-1),(x,y,z+h*.35),h*.1,lin('#4a3a2c'))
