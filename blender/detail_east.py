"""Shared detail for the eastern cities: livelier towers, street light, quays, crowds, harbour craft and festive bits.
Import after kit/more and before begin/start. Sizes given in tray units unless a matrix M is passed (then metres)."""
import kit, common
from kit import *
from more import dome, archwall, clear, wheel, sq, deck, top as hilltop
# lighter facades than the kit's, so street light has something to catch
TOWER[:]=[lin(c) for c in ('#7d8aa3','#93909c','#6f84a0','#a0958a','#838d9b','#8f8478')]
ACCENT=[lin(c) for c in ('#7fd4ff','#ffd9a0','#b58cff','#ff8fc4','#8fffe0')]
def accents(*c): ACCENT[:]=[lin(x) for x in c]
def dim(c,k): return tuple(v*k for v in (lin(c) if isinstance(c,str) else c))

# ---------- light ----------
def skylight(power=.35,col='#8fa3ea',frm=(-.7,-1,1.0),soft=20):
    """A broad cool key so roofs and hills have shape instead of going black."""
    d=bpy.data.lights.new('sky','SUN'); d.energy=power; d.color=lin(col); d.angle=math.radians(soft)
    o=bpy.data.objects.new('sky',d); bpy.context.collection.objects.link(o); o.rotation_euler=(-Vector(frm)).to_track_quat('-Z','Y').to_euler()
def streetglow(t,land_,n=70,power=5e3,cols=('#ffb060','#ffc98a','#ff9d50'),test=None,zf=None,h=8,gap=34):
    """Warm pools of light between the buildings. Call after filling the town."""
    U=kit.U; xs=[p[0] for p in land_];ys=[p[1] for p in land_]; put=[]
    for _ in range(n*60):
        if len(put)>=n: break
        x,y=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys))
        if not t.free(land_,x,y,2.5*U,test) or any(math.hypot(x-a,y-b)<gap*U for a,b in put): continue
        put.append((x,y)); z=(zf(x/U,y/U) if zf else 4)+h*U; lamp('POINT',(x,y,z),None,power*U*U,rng.choice(cols),2*U)
class Streets:
    """A lit street grid. .off(x,y,r) keeps buildings clear; .draw() lays glow, lamps and traffic."""
    def __init__(s,rot=0,gx=74,gy=92,w=13,ox=0,oy=0): s.a=math.radians(rot); s.gx,s.gy,s.w,s.ox,s.oy=gx,gy,w,ox,oy
    def uv(s,x,y): c,n=math.cos(s.a),math.sin(s.a); return x*c+y*n,-x*n+y*c
    def xy(s,u,v): c,n=math.cos(s.a),math.sin(s.a); return u*c-v*n,u*n+v*c
    def off(s,x,y,r):
        U=kit.U; u,v=s.uv(x,y); f=lambda q,g,o:abs((q/U-o+g/2)%g-g/2)*U
        return f(u,s.gx,s.ox)>s.w/2*U+r*.72 and f(v,s.gy,s.oy)>s.w/2*U+r*.72
    def draw(s,land_,test=None,cars=.5,glow=.16,step=12,zf=None,lamps=3):
        U=kit.U; ok=lambda x,y:math.hypot(x,y)<common.TRAY_R-16*U and inside(land_,x,y) and (not test or test(x,y,3*U))
        for ax,(g,o) in enumerate(((s.gx,s.ox),(s.gy,s.oy))):
            for k in range(-int(640/g)-1,int(640/g)+2):
                for i in range(-int(640/step),int(640/step)):
                    p=lambda a,b:s.xy((k*g+o+b)*U,a*U) if ax==0 else s.xy(a*U,(k*g+o+b)*U)
                    c=p((i+.5)*step,0)
                    if not ok(*c): continue
                    z=(zf(c[0]/U,c[1]/U) if zf else 4)+(.5+.12*ax)*U; e=s.w*.36
                    q=[p(i*step,-e),p((i+1)*step,-e),p((i+1)*step,e),p(i*step,e)]
                    if ax==0: q=q[::-1]
                    W.add([(*v,z) for v in q],[(0,1,2,3)],dim('#ff9d48',glow*rng.uniform(.7,1.2)))
                    if i%lamps==0:
                        for v in (-1,1): dot((*p((i+.5)*step,v*s.w*.46),z+4.5*U),.75,'#ffc67a')
                    for v in (-1,1):
                        if rng.random()<cars*.6:
                            m=xf(*p((i+rng.random())*step,v*s.w*.2),z,s.a+(math.pi/2 if ax==0 else 0)); box(0,0,.3*U,4.2*U,1.6*U,1.3*U,lin('#fff2d8') if v<0 else lin('#ff3a26'),m,b=K)
def quay(q,col='#ffb45e',k=.55,z=2.3,front=None):
    """A thin line of light under the edge of the quay; the water doubles it."""
    U=kit.U; n=len(q); ar=sum(q[i][0]*q[(i+1)%n][1]-q[(i+1)%n][0]*q[i][1] for i in range(n)); sg=1 if ar>0 else -1; c=dim(col,k)
    for i in range(n):
        a,b=Vector((*q[i],0)),Vector((*q[(i+1)%n],0)); d=b-a
        if d.length<.01 or a.length>common.TRAY_R-9*U and b.length>common.TRAY_R-9*U: continue
        o=Vector((d.y,-d.x,0)).normalized()*sg*.5*U
        if o.y>.3*U or (front and not front(a.x/U,a.y/U)): continue
        z0,z1=1.6,1.6+z*.5*U; W.add([a+o+Vector((0,0,z0)),b+o+Vector((0,0,z0)),b+o+Vector((0,0,z1)),a+o+Vector((0,0,z1))],[(0,1,2,3)],c)
def crowd(q,n=220,test=None,depth=(3,13),cols=('#fff4dc','#ffffff','#cfe4ff','#ffd08a','#ff9ac8')):
    """Phone lights of the people waiting along the water."""
    U=kit.U; c=[i for i in range(len(q)) if math.hypot(*q[i])<common.TRAY_R-20*U and q[i][1]<0]
    for _ in range(n):
        i=rng.choice(c); a,b=Vector(q[i]),Vector(q[(i+1)%len(q)]); p=a.lerp(b,rng.random()); d=(b-a)
        if d.length<.01: continue
        m=Vector((-d.y,d.x)).normalized()*rng.uniform(*depth)*U
        for s in (1,-1):
            v=p+m*s
            if inside(q,v.x,v.y) and v.length<common.TRAY_R-15*U and (not test or test(v.x,v.y,2*U)): dot((v.x,v.y,4+rng.uniform(1.6,2.8)*U),rng.uniform(.38,.62),rng.choice(cols)); break
def festoon(p,q,sag,n,cols=('#ffd9a0','#ff8fc4','#8fd8ff','#fff4dc'),r=.8,M=Matrix()):
    p,q=Vector(p),Vector(q)
    for i in range(n+1): t=i/n; v=p.lerp(q,t); v.z-=sag*4*t*(1-t); dot(tuple(v),r,cols[i%len(cols)],M)
def text(M,s,size,col,b=None,depth=.12,k=1.0):
    """Upright lettering facing the viewer, centred on x, standing on z=0."""
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size/.7; c.align_x='CENTER'; c.extrude=size*depth/2; c.resolution_u=3; c.offset=size*.018
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=o.evaluated_get(dg).to_mesh()
    R=M@Matrix.Rotation(math.pi/2,4,'X'); (b or K).add([R@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons],dim(col,k)); bpy.data.objects.remove(o)

# ---------- buildings ----------
def roofkit(M,w,d,h,col,big=True):
    U=kit.U; r=rng.random(); box(0,0,h,w*.94,d*.94,1.2*U,dim(col,.8),M); a,b=rng.uniform(-.2,.2)*w,rng.uniform(-.2,.2)*d
    if r<.35: box(a,b,h+U,w*.42,d*.42,4.5*U,col,M); lathe([(1.7*U,h+5*U),(1.7*U,h+9*U),(.1,h+10.5*U)],lin('#9a7a5c'),a,b,8,M)
    elif r<.6: box(a,b,h+U,w*.5,d*.36,5*U,col,M); beam((a,b,h+5*U),(a,b,h+15*U),.6*U,col,M); dot((a,b,h+15.6*U),.8,'#ff4433',M)
    elif r<.8:
        for s in (-1,1): box(s*w*.22,b,h+U,w*.26,d*.5,3.2*U,col,M)
    else: lathe([(min(w,d)*.36,h+1.3*U),(min(w,d)*.36,h+2.4*U)],lin('#5f7a5a'),0,0,12,M)
def edge(M,w,d,z,c,t=.8):
    U=kit.U; t*=U
    for sx,sy,ax,ay in ((w,t,0,-d/2-.3*U),(t,d,-w/2-.3*U,0),(t,d,w/2+.3*U,0)): box(ax,ay,z,sx,sy,1.5*U,c,M,b=K)
def spire(M,z,h,col): U=kit.U; lathe([(1.5*U,z),(.9*U,z+h*.6),(.25*U,z+h)],col,n=6,M=M); dot((0,0,z+h+U),1.1,'#ff3322',M)
def rich(x,y,w,d,h,rot,lit=.55,cool=.25,zf=None):
    """Drop-in for kit.high with a dozen silhouettes instead of three."""
    U=kit.U; M=xf(x,y,(zf(x/U,y/U)-1 if zf else 4),rot); col=rng.choice(TOWER); a=rng.choice(ACCENT); q=h/U; kw=dict(M=M,lit=lit,cool=cool,fill=rng.choice(((.62,.5),(.8,.42),(.45,.62),(.7,.55))),fh=rng.uniform(5.6,7.2)*U,cw=rng.uniform(4.8,6.4)*U)
    k=rng.random()
    if q<38 or k<.24:
        box(0,0,0,w,d,h,col,M); windows(0,0,0,w,d,h,**kw); roofkit(M,w,d,h,col)
        if q>30 and rng.random()<.3: edge(M,w,d,h-1.8*U,dim(a,.7))
        if rng.random()<.35: box(0,-d/2-.6*U,.4*U,w*.9,.8*U,3*U,dim(rng.choice(WARM+ACCENT),.6),M,b=W)    # lit shopfronts
    elif k<.40:   # setbacks and a mast
        z=0
        for f,t in ((1,rng.uniform(.5,.64)),(.8,rng.uniform(.76,.86)),(.56,1)): box(0,0,z,w*f,d*f,h*t-z,col,M); windows(0,0,z,w*f,d*f,h*t-z,**kw); rng.random()<.5 and edge(M,w*f,d*f,h*t-1.6*U,dim(a,.6)); z=h*t
        if q>75: spire(M,h,rng.uniform(16,30)*U,col)
        else: roofkit(M,w*.5,d*.5,h,col)
    elif k<.56:   # tapering glass
        t=rng.uniform(.62,.85); nz=max(4,int(q/8)); f=lambda z:[(px*(w/2)*(1-(1-t)*(z/h)**1.5),py*(d/2)*(1-(1-t)*(z/h)**1.5)) for px,py in ((-1,-1),(-.34,-1),(.34,-1),(1,-1),(1,-.34),(1,.34),(1,1),(0,1),(-1,1),(-1,.34),(-1,-.34))]
        skin(M,f,0,h,nz,col,lit*1.1,cool+.2,gap=(.12,.26)); box(0,0,h,w*t*.7,d*t*.7,4*U,col,M); edge(M,w*t,d*t,h-1.6*U,dim(a,.7)); q>105 and spire(M,h+4*U,22*U,col)
    elif k<.70:   # round
        r=min(w,d)*.52; n=12; nz=max(4,int(q/7.5)); skin(M,lambda z:[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)],0,h,nz,col,lit*1.1,cool,gap=(.12,.26))
        lathe([(r*1.02,h-1.5*U),(r*1.02,h)],dim(a,.7),n=12,M=M,b=K); lathe([(r*.7,h),(r*.7,h+5*U),(.1,h+6.5*U)],col,n=12,M=M); q>95 and spire(M,h+6*U,18*U,col)
    elif k<.82:   # wedge top
        e=min(h*.22,26*U); box(0,0,0,w,d,h-e,col,M); windows(0,0,0,w,d,h-e,**kw); s=rng.choice((-1,1)); lo,hi=h-e,h
        zz=lambda sx:hi if sx==s else lo+1*U; v=[(-w/2,-d/2,lo),(w/2,-d/2,lo),(w/2,d/2,lo),(-w/2,d/2,lo),(-w/2,-d/2,zz(-1)),(w/2,-d/2,zz(1)),(w/2,d/2,zz(1)),(-w/2,d/2,zz(-1))]; L.add(ap(M,v),[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],col)
        beam((-w/2,-d/2-.4*U,zz(-1)),(w/2,-d/2-.4*U,zz(1)),1.2*U,dim(a,.8),M,b=K)
    elif k<.93:   # vertical ribs of light
        box(0,0,0,w,d,h,col,M); windows(0,0,0,w,d,h,**kw); c=dim(a,.55); roofkit(M,w,d,h,col)
        for sx in (-1,1): box(sx*w/2,-d/2-.2*U,0,1.0*U,1.0*U,h+2*U,c,M,b=K)
        edge(M,w,d,h+.6*U,c)
    else:         # split twin
        for s,f in ((-1,1),(1,rng.uniform(.8,.93))): box(s*w*.27,0,0,w*.44,d,h*f,col,M); windows(s*w*.27,0,0,w*.44,d,h*f,**kw); edge(M@Matrix.Translation((s*w*.27,0,0)),w*.44,d,h*f-1.6*U,dim(a,.6))
        box(0,0,0,w*.2,d*.7,h*.78,dim(col,.7),M)
def temple(M,w,d,h,n,col,roofc='#8a8f94',b=3):
    """Classical front: steps, columns, pediment."""
    box(0,0,0,w*1.12,d*1.16,b,col,M); box(0,d*.08,b,w*.96,d*.8,h,col,M); windows(0,d*.02,b,w*.9,d*.8,h,M,1.3,fh=h*.8,cw=w/n,cool=0,fill=(.5,.7))
    for i in range(n+1): x=-w*.47+w*.94*i/n; lathe([(w*.017,b),(w*.014,b+h*.9),(w*.022,b+h*.92),(w*.022,b+h)],col,x,-d*.44,8,M)
    box(0,0,b+h,w*1.02,d,h*.14,col,M)
def pediment(M,w,d,z,h,col): L.add(ap(M,[(-w/2,-d/2,z),(w/2,-d/2,z),(0,-d/2,z+h),(-w/2,d/2,z),(w/2,d/2,z),(0,d/2,z+h)]),[(0,1,2),(4,3,5),(1,4,5,2),(3,0,2,5)],col)
def clock(M,x,y,z,r,yaw=0): lathe([(.01,0),(r,.01)],lin('#fff2cf'),n=14,M=M@Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),b=K)

# ---------- harbour ----------
def cruise(x,y,deg,l=130,hull='#f2f3f6',band='#1d3f73',funnel='#d8362c'):
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U*l/130); w=17; P=lambda e,z0,z1,c,s=1:prism([(-64*s,-w/2*e),(38*s,-w/2*e),(54*s,-w*.3*e),(65*s,0),(54*s,w*.3*e),(38*s,w/2*e),(-64*s,w/2*e)],z0,z1,lin(c),M)
    P(1,-1,3,band); P(1,3,8,hull)
    for i in range(4): z=8+i*3.6; ln=98-i*9; box(-9-i*1.5,0,z,ln,w*.86,3.4,lin(hull),M); windows(-9-i*1.5,0,z-1.2,ln,w*.86,5.6,M,1.6,fh=3.4,cw=3.2,cool=.05,fill=(.72,.5))
    box(-13,0,22.4,60,w*.6,2.6,lin(hull),M); rloft(M,[(6,3.4,25,-32,0),(4.4,2.8,34,-35,0)],lin(funnel)); beam((18,0,24),(18,0,36),.8,lin(hull),M)
    for i in range(25): t=i/24; X=-62+124*t; dot((X,0,(10+26*(t/.35) if t<.35 else 36+4*math.sin((t-.35)*12) if t<.65 else 36-24*((t-.65)/.35))),.85/U*U,'#ffe2a8',M)
    for i in range(16): bulb((-58+i*6.6,-w/2-.4,6.4),.6,lin('#ffd9a0'),M)
def barge(x,y,deg=0,l=46):
    """Fireworks barge: racks of mortars and warning lights."""
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U*l/46); box(0,0,-1,46,15,4,lin('#5b4a40'),M)
    for i in range(9):
        for j in range(3): X=-18+i*4.5; Y=-4+j*4; beam((X,Y,3),(X+(i-4)*.5,Y,8.5),1.5,lin('#c0563a') if (i+j)%2 else lin('#c9b48c'),M); bulb((X+(i-4)*.5,Y,9),.45,lin('#ffb04a'),M)
    for sx in (-1,1):
        for sy in (-1,1): bulb((sx*22,sy*6.6,5),.9,lin('#ff4a30'),M)
def pier(x,y,deg,l,w=12,col='#6f6a62',lamps='#ffc67a',z=3.6):
    """Finger wharf from (x,y) running l units along deg; returns its matrix."""
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U); box(l/2,0,z-1.4,l,w,1.8,lin(col),M)
    for i in range(int(l/14)+1):
        for v in (-1,1): beam((4+i*14*(l-8)/max(1,14*int(l/14)),v*w*.42,-3),(4+i*14*(l-8)/max(1,14*int(l/14)),v*w*.42,z),1.1,lin('#4a4038'),M); bulb((2+i*14*(l-4)/max(1,14*int(l/14)),v*w*.46,z+4),.75,lin(lamps),M)
    return M
def launch(x,y,deg,l=20,c='#fff4dc'):
    """Small motor launch, bright enough to read as traffic on the water."""
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U*l/20); prism([(-10,-2.6),(5,-2.6),(10,0),(5,2.6),(-10,2.6)],-1,2.2,lin('#eceef2'),M); box(-2,0,2.2,9,4,2.6,lin('#dfe3ea'),M); windows(-2,0,1.4,9,4,4.6,M,2,fh=3,cw=2.2,cool=0,fill=(.8,.6)); bulb((-2,0,6.4),.7,lin(c),M); bulb((8,0,3),.5,lin('#8fd8ff'),M)
def crane(M,h=52,col='#d8dde4'):
    c=lin(col)
    for sx in (-1,1):
        for sy in (-1,1): beam((sx*9,sy*8,0),(sx*9,sy*8,h*.72),1.8,c,M)
        beam((sx*9,-8,h*.36),(sx*9,8,h*.36),1.4,c,M)
    beam((-9,-40,h*.74),(-9,22,h*.74),2,c,M); beam((9,-40,h*.74),(9,22,h*.74),2,c,M); beam((0,-4,h*.74),(0,-4,h),2,c,M); beam((0,-4,h),(0,-39,h*.75),.8,c,M); beam((0,-4,h),(0,21,h*.75),.8,c,M)
    for y in (-38,-20,0,20): bulb((0,y,h*.76),1,lin('#ffd9a0'),M)
def bloom(x,y,h,cols=('#c8242a','#a81f2c','#d8402f'),z=4):
    """Pohutukawa, flame tree or cherry: a round crown in flower."""
    beam((x,y,z),(x,y,z+h*.4),h*.1,lin('#4a3a2c')); r=h*.5; lathe([(.01,z+h*.26),(r*.85,z+h*.4),(r,z+h*.6),(r*.7,z+h*.85),(.01,z+h)],lin(rng.choice(cols)),x,y,n=8)
def palm(x,y,h,z=4):
    U=kit.U; beam((x,y,z),(x,y,z+h),.7*U,lin('#7a6044'))
    for i in range(7): a=i*.9; e=(x+math.cos(a)*h*.45,y+math.sin(a)*h*.45,z+h*.82); m=(x+math.cos(a)*h*.26,y+math.sin(a)*h*.26,z+h*1.1); beam((x,y,z+h),m,.9*U,lin('#4f7a48')); beam(m,e,.7*U,lin('#4f7a48'))
def fairytree(x,y,h,z=4,cols=('#ffd24a','#ff5a4a','#5fd0ff','#fff4dc')):
    """New Year tree wound with lights."""
    U=kit.U; lathe([(h*.34,z+h*.08),(h*.22,z+h*.42),(h*.24,z+h*.42),(h*.12,z+h*.72),(h*.14,z+h*.72),(.01,z+h)],lin('#2f5a3a'),x,y,12); n=34
    for i in range(n): t=i/n; r=h*.33*(1-t)+.6; a=t*26; dot((x+r*math.cos(a),y+r*math.sin(a),z+h*(.08+.9*t)),.62,cols[i%len(cols)])
    dot((x,y,z+h*1.04),1.6,'#fff2b0')
def done(name,*a,**k):
    """finish(), minus the windows nobody can see: the page only turns about 40 degrees either way."""
    keep=[]
    for i,f in enumerate(W.f):
        p=[Vector(W.v[j]) for j in f[:3]]; n=(p[1]-p[0]).cross(p[2]-p[0])
        if n.length==0 or n.y/n.length<.78: keep.append(i)
    W.f=[W.f[i] for i in keep];W.c=[W.c[i] for i in keep];W.sm=[W.sm[i] for i in keep]; used=sorted({j for f in W.f for j in f}); m={j:i for i,j in enumerate(used)}; W.v=[W.v[j] for j in used]; W.f=[[m[j] for j in f] for f in W.f]
    print('EXPORT faces',[len(b.f) for b in (L,W,K)]); finish(name,*a,**k)
def peak(x,y,r,h,snow=.62,cols=('#4a5878','#eef2fb'),pw=1.7,base=3,ragged=.09):
    """A concave volcano with a snow cap, such as Fuji. Tray units for x, y, r; metres for h."""
    U=kit.U; n,m1,m2=108,12,14; m=m1+m2; ph=[rng.uniform(0,6.28) for _ in range(4)]; S=[]; F=[]; C=[]
    ln=lambda a:snow+ragged*(math.sin(9*a+ph[2])+.8*math.sin(17*a+ph[3])+.5*math.sin(31*a+ph[0]))     # rows bend so the snow line is a clean edge
    for j in range(m+1):
        for i in range(n):
            a=2*math.pi*i/n; l=ln(a); t=l*j/m1 if j<=m1 else l+(1-l)*(j-m1)/m2; rr=r*U*(1-t*.93); w=1+.03*math.sin(7*a+ph[0])*(1-t)+.012*math.sin(19*a+ph[1])
            S.append((x*U+rr*w*math.cos(a),y*U+rr*.8*w*math.sin(a),base+h*t**pw))
    for j in range(m):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)); C.append(lin(cols[1] if j>=m1 else cols[0]))
    F.append(tuple(m*n+i for i in range(n))); C.append(lin(cols[1])); L.add(S,F,C,True)
def neon(x,y,rot,w,h,cols=('#ff4f8f','#5fd0ff','#ffd24a','#8fff9a','#ff6a3a','#b58cff'),z=4):
    """A narrow shop building covered in signs and screens. Metres for w, h."""
    U=kit.U; M=xf(x*U,y*U,z,rot); d=w*.8; box(0,0,0,w,d,h,rng.choice(TOWER),M); windows(0,0,0,w,d,h,M,.7,fh=6*U,cw=5*U,cool=.5); zz=.12*h; roofkit(M,w,d,h,TOWER[0])
    while zz<h*.86:
        hh=rng.uniform(.10,.2)*h; box(rng.uniform(-.12,.12)*w,-d/2-.8*U,zz,w*rng.uniform(.5,.72),.9*U,hh*.8,dim(rng.choice(cols),rng.uniform(.35,.7)),M,b=W); zz+=hh
    for s in (-1,1):
        if rng.random()<.75: q=rng.uniform(.4,.7)*h; box(s*(w/2-1.2*U),-d/2-1.8*U,h*.95-q,1.9*U,2.6*U,q,dim(rng.choice(cols),.6),M,b=K)
def yakata(x,y,deg,l=34,c='#ff5a3a'):
    """Low roofed pleasure boat strung with paper lanterns."""
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U*l/34); prism([(-17,-4),(10,-4),(17,0),(10,4),(-17,4)],-1,2.6,lin('#5a3020'),M); box(-3,0,2.6,22,6.6,3.4,lin('#c9a878'),M); windows(-3,0,1.8,22,6.6,5,M,2.2,fh=3.6,cw=2.6,cool=0,fill=(.8,.7)); rloft(M,[(12.4,4.2,6,-3,0),(11,.4,8.4,-3,0)],lin('#4a4f58'))
    for i in range(10): bulb((-14+i*2.5,-4.5,6),.75,lin(c),M)
    bulb((13,0,4.4),.9,lin('#ffd9a0'),M)
def _tree(x,y,h,z=4):
    """Same silhouette as common.tree with a third of the faces; there are hundreds per city."""
    r=h*.42; o=rng.uniform(0,1); c=rng.choice((lin('#3a5a40'),lin('#476a47'),lin('#33503a'))); ring_=lambda k,q:[(x+r*k*math.cos(o+2*math.pi*i/6),y+r*k*math.sin(o+2*math.pi*i/6),z+h*q) for i in range(6)]
    beam((x,y,z),(x,y,z+h*.35),h*.1,lin('#4a3a2c')) if h>9*kit.U else None; loft(Matrix(),[ring_(.55,.2),ring_(1,.5),ring_(.62,.86),ring_(.08,1)],c,smooth=True)
kit.tree=common.tree=tree=_tree
_done=done
def done(name,*a,**k):
    """Also drop the undersides that rest on the ground, so the light map spends its pixels on what shows."""
    keep=[]
    for i,f in enumerate(L.f):
        p=[Vector(L.v[j]) for j in f[:3]]
        if max(q.z for q in p)<4.6 and (p[1]-p[0]).cross(p[2]-p[0]).normalized().z<-.95: continue
        keep.append(i)
    L.f=[L.f[i] for i in keep];L.c=[L.c[i] for i in keep];L.sm=[L.sm[i] for i in keep]; _done(name,*a,**k)
_done2=done
def done(name,*a,**k):
    """trim() spares anything low, so hill feet and piers could hang past the rim. Cut those, but not the tray (its 7 x 128 faces come first)."""
    keep=list(range(896)); lim=common.TRAY_R-4*kit.U
    for i in range(896,len(L.f)):
        f=L.f[i]; x=sum(L.v[j][0] for j in f)/len(f); y=sum(L.v[j][1] for j in f)/len(f)
        if math.hypot(x,y)<lim: keep.append(i)
    L.f=[L.f[i] for i in keep];L.c=[L.c[i] for i in keep];L.sm=[L.sm[i] for i in keep]; _done2(name,*a,**k)
