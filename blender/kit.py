"""Parts shared by the later cities. common.py keeps Sydney reproducible; this adds scale and landmark parts.
T(x) turns tray units (520 = rim) into real metres for this city, so placement stays simple while models stay real size."""
import common
from common import *
U=1.0
def begin(radius):
    global U
    U=radius/520; common.TRAY_R=radius; reset()
    R=radius; k=U
    lathe([(.01,-34*k),(R-14*k,-34*k),(R+6*k,-24*k),(R+6*k,3*k),(R+3*k,5.5*k),(R-3*k,5.5*k),(R-5*k,3*k),(R-5*k,-14*k)],lin('#d6a45c'),n=128)
    for i in range(72):
        a=2*math.pi*i/72; lamp('POINT',((R+42*k)*math.cos(a),(R+42*k)*math.sin(a),6*k),None,1.5e4*k*k,'#ffcf92',6*k)
    return U
def T(*v): return tuple(x*U for x in v) if len(v)>1 else v[0]*U
def poly(p): return [(x*U,y*U) for x,y in p]
def ground(p,**kw): 
    q=land(poly(p),**kw); shore(q); return q
def shore(q,step=24):
    acc=0
    for i in range(len(q)):
        a=Vector(q[i]);b=Vector(q[(i+1)%len(q)]); acc+=(b-a).length
        if acc>step*U and a.length<common.TRAY_R-14*U: acc=0; dot((a.x*.99,a.y*.99,4+4*U),1.1,'#ffc67a')
def dot(p,r,c,M=Matrix()): bulb(p,r*U,lin(c) if isinstance(c,str) else c,M)
def flood(M,pts,to,power=1e6,col='#fff1dc',ang=60,size=6):
    for p in pts: lamp('SPOT',M@Vector(p),M@Vector(to),power,col,size,ang)
def ring(r,z,n=4,o=.785): return [(r*math.cos(o+2*math.pi*i/n),r*math.sin(o+2*math.pi*i/n),z) for i in range(n)]

def loft(M,secs,col,b=None,smooth=False,cap=True):
    """secs: list of point rings [(x,y,z)...], bottom to top, counter-clockwise."""
    n=len(secs[0]); vs=[p for s in secs for p in s]
    fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(secs)-1) for i in range(n)]
    if cap: fs.append(tuple((len(secs)-1)*n+i for i in range(n)))
    (b or L).add(ap(M,vs),fs,col,smooth)
def rect(hx,hy,z,cx=0,cy=0): return [(cx-hx,cy-hy,z),(cx+hx,cy-hy,z),(cx+hx,cy+hy,z),(cx-hx,cy+hy,z)]
def circ(r,z,n=16,rot=0,ry=None,cx=0,cy=0): return [(cx+r*math.cos(rot+2*math.pi*i/n),cy+(ry or r)*math.sin(rot+2*math.pi*i/n),z) for i in range(n)]
def rloft(M,prof,col,b=None): loft(M,[rect(*p) for p in prof],col,b)

def skin(M,sec,z0,z1,nz,col,lit=.6,cool=.4,gap=(.16,.22),tint=None,off=.35,glass=None):
    """A facade that follows any section: sec(z) -> ring of (x,y). Windows sit just proud of it."""
    zs=[z0+(z1-z0)*i/nz for i in range(nz+1)]; R=[[Vector((x,y,z)) for x,y in sec(z)] for z in zs]; n=len(R[0])
    loft(M,[[tuple(p) for p in r] for r in R],col)
    for i in range(nz):
        row=lit*(1.6 if rng.random()<.12 else rng.uniform(.6,1.15))
        for j in range(n):
            if rng.random()>row: continue
            a,b,c,d=R[i][j],R[i][(j+1)%n],R[i+1][(j+1)%n],R[i+1][j]; nn=(b-a).cross(d-a)
            if nn.length<1e-6: continue
            o=nn.normalized()*off*U; f=lambda u,v:(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v+o; g,h=gap
            k=rng.uniform(.35,1); W.add(ap(M,[f(g,h),f(1-g,h),f(1-g,1-h),f(g,1-h)]),[(0,1,2,3)],tuple(x*k for x in tint(i/nz)) if tint else pick(cool))

def lattice(M,prof,leg,brace,colf,faces=True):
    """Four-legged truss. prof: [(z, half width)]; colf(z) gives the paint."""
    for (z0,w0),(z1,w1) in zip(prof,prof[1:]):
        c0=[(-w0,-w0,z0),(w0,-w0,z0),(w0,w0,z0),(-w0,w0,z0)]; c1=[(-w1,-w1,z1),(w1,-w1,z1),(w1,w1,z1),(-w1,w1,z1)]; col=colf(z0)
        for i in range(4):
            j=(i+1)%4; beam(c0[i],c1[i],leg(z0),col,M)
            if faces: beam(c0[i],c1[j],brace(z0),col,M); beam(c0[j],c1[i],brace(z0),col,M); beam(c1[i],c1[j],brace(z0),col,M)

def suspension(M,span,side,top,deck,width,col,cable=None,leg=(9,12),th=3.5,hang=18,sag=None,lamps='#ffc070',portals=(.35,.65,.98),stone=False,approach=0):
    cable=cable or col; lowest=deck+(sag or 8); cz=lambda x:lowest+(top-lowest)*(2*x/span)**2
    for s in (-1,1):
        for v in (-1,1):
            y=v*width/2
            if not stone: rloft(M,[(leg[0]/2,leg[1]/2,-4,s*span/2,y),(leg[0]/2*.72,leg[1]/2*.8,top,s*span/2,y)],col)
            N=28
            for i in range(N): a=-span/2+span*i/N;b=a+span/N; s>0 and beam((a,y,cz(a)),(b,y,cz(b)),1.5*U,cable,M)
            beam((s*span/2,y,top),(s*(span/2+side),y,deck+1),1.5*U,cable,M)
            if s>0:
                m=int(span/hang/U)
                for i in range(1,m): x=-span/2+span*i/m; beam((x,y,deck),(x,y,cz(x)),.45*U,cable,M); (i%2==0) and dot((x,y,cz(x)+U),.8,'#ffe2b0',M)
            for i in range(1,8):
                x=s*(span/2+side*i/9); beam((x,y,deck),(x,y,top+(deck-top)*i/9),.45*U,cable,M)
        if not stone:
            for f in portals: z=deck+(top-deck)*f if f>0 else deck*.5; box(s*span/2,0,z-leg[0]*.5,leg[0]*.8,width,leg[0]*.95,col,M)
        dot((s*span/2,0,top+3*U),1.7,'#ff3322',M)
    ln=span+2*side+2*approach; [box(-ln/2+ln*(i+.5)/60,0,deck-th,ln/60,width*.96,th,col,M) for i in range(60)]
    n=int(ln/(16*U))
    for i in range(n+1):
        x=-ln/2+ln*i/n
        for v in (-1,1): dot((x,v*width*.47,deck+4*U),.95,lamps,M)
    for i in range(int(ln/(9*U))):
        x=rng.uniform(-ln/2,ln/2); v=rng.choice((-1,1)); box(x,v*width*rng.uniform(.1,.32),deck+.4,5*U,1.8*U,1.5*U,lin('#fff2d8') if v<0 else lin('#ff3a26'),M,b=K)

def roof(M,w,d,z,h,over=1.25,col='#3d4a52',ridge=.55):
    """East Asian hipped roof with upturned eaves."""
    c=lin(col); S=[]
    for t in (0,.12,.3,.55,.8,1): 
        k=1-t; f=over*(1-t)**1.25 if t<1 else 0
        S.append(rect(w/2*max(ridge*.9,ridge+(over-ridge)*(1-t)**1.5),d/2*max(.02,over*(1-t)**1.35),z+h*(t+.05*(1-t))))
    loft(M,S,c)
    for sx in (-1,1):
        for sy in (-1,1): a=(sx*w/2*over,sy*d/2*over,z+h*.05); beam(a,(a[0]*1.04,a[1]*1.04,z+h*.22),max(.6,.06*h),c,M)
def hall_jp(M,w,d,h,rh,wall='#a8583c',col='#3d4a52'):
    box(0,0,0,w,d,h,lin(wall),M); windows(0,0,0,w,d,h,M,1.2,fh=h*.8,cw=w/9,cool=0,fill=(.6,.6)); roof(M,w,d,h,rh,1.3,col)

class Town:
    """Places buildings without overlaps. Coordinates in metres."""
    def __init__(s,*keep): s.p=list(keep)   # keep: circles (x,y,r) left clear
    def free(s,land_,x,y,r,test=None):
        return math.hypot(x,y)<common.TRAY_R-24*U and all(math.hypot(x-a,y-b)>r+c for a,b,c in s.p) and all(inside(land_,x+r*math.cos(t),y+r*math.sin(t)) for t in (0,1.05,2.1,3.14,4.19,5.24)) and (not test or test(x,y,r))
    def fill(s,land_,n,height,w=(22,42),rot=0,test=None,lit=.5,cool=.25,make=None,pad=.6):
        xs=[p[0] for p in land_];ys=[p[1] for p in land_]
        for _ in range(n):
            x,y=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys)); a,b=rng.uniform(*w)*U,rng.uniform(*w)*U; r=max(a,b)*pad
            if not s.free(land_,x,y,r,test): continue
            h=height(x/U,y/U)
            if h<=0: continue
            s.p.append((x,y,r)); R=math.radians(rot+rng.uniform(-3,3))
            (make or high)(x,y,a,b,h,R,lit,cool)
    def trees(s,land_,n,h=(9,17),area=None,test=None):
        xs=[p[0] for p in area or land_];ys=[p[1] for p in area or land_]
        for _ in range(n):
            x,y=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys))
            if s.free(land_,x,y,4*U,test): s.p.append((x,y,3*U)); tree(x,y,rng.uniform(*h)*U)
def high(x,y,w,d,h,rot,lit=.5,cool=.25):
    """tower() with windows and trim sized for this tray."""
    M=xf(x,y,4,rot); col=rng.choice(TOWER); st=rng.choice(('slab','step','crown','slab')); kw=dict(M=M,lit=lit,fh=7.5*U,cw=6.3*U,cool=cool)
    if st=='step' and h>60:
        z=0
        for a,t in ((1,rng.uniform(.55,.7)),(.78,.88),(.5,1)): box(0,0,z,w*a,d*a,h*t-z,col,M); windows(0,0,z,w*a,d*a,h*t-z,**kw); z=h*t
    else:
        box(0,0,0,w,d,h,col,M); windows(0,0,0,w,d,h,**kw); box(0,0,h,w*.55,d*.55,5*U,col,M)
        if st=='crown' and h>70*U:
            c=rng.choice(WARM+COOL); t=.8*U
            for sx,sy,ax,ay in ((w,t,0,-d/2-.3),(w,t,0,d/2+.3),(t,d,-w/2-.3,0),(t,d,w/2+.3,0)): box(ax,ay,h-3*U,sx,sy,2*U,c,M,b=K)
    if h>130*U: beam((0,0,h),(0,0,h+20*U),1.3*U,col,M); dot((0,0,h+21*U),1.6,'#ff3322',M)
def ship(x,y,deg,l=30,hull='#23466b',cabin='#efe3c4'): 
    # real boats, drawn a little large so they read
    M=xf(x*U,y*U,0,math.radians(deg),U); w=l*.27
    prism([(-l/2,-w/2),(l*.3,-w/2),(l/2,0),(l*.3,w/2),(-l/2,w/2)],-1,3.4,lin(hull),M)
    for z,s in ((3.4,.78),(7,.6)): box(-l*.04,0,z,l*s,w*.74,3.4,lin(cabin),M); windows(-l*.04,0,z-2.6,l*s,w*.74,8,M,1.3,fh=5,cw=3.4,cool=0,fill=(.7,.36))
    bulb((0,0,13),1,(1,1,1),M)
def trim(b):
    """Cut whatever overhangs the rim, so bridges end at the edge of the tray."""
    keep=[]
    for i,f in enumerate(b.f):
        x=sum(b.v[k][0] for k in f)/len(f);y=sum(b.v[k][1] for k in f)/len(f);z=sum(b.v[k][2] for k in f)/len(f)
        if math.hypot(x,y)<common.TRAY_R-1*U or z<6*U: keep.append(i)
    b.f=[b.f[i] for i in keep];b.c=[b.c[i] for i in keep];b.sm=[b.sm[i] for i in keep]
def finish(name,cam2=None,to2=None,lens2=50):
    for b in (L,W,K): trim(b)
    objs=assemble(); args=sys.argv[sys.argv.index('--')+1:]
    if 'preview' in args:
        preview(name+'_wide',(0,-1260*U,240*U),(15*U,0,165*U),lens=43)
        if cam2: preview(name+'_close',T(*cam2),T(*to2),lens=lens2)
    if 'bake' in args: bake_export(name,objs,spp=256)
