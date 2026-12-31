"""Extra parts for the second dozen cities."""
import kit
from kit import *
from mathutils import noise
from mathutils.bvhtree import BVHTree
def start(r):
    global U
    U=kit.begin(r); return U
HILLS=[]
def hill(x,y,rx,ry,h,c,rot=0,base=3,pw=1.0,rough=1.0):
    """Tray units for place and spread, metres for height. pw<1 is blunter, >1 is sharper."""
    U=kit.U; n,m=60,20; o=rng.uniform(0,99); M=xf(x*U,y*U,0,math.radians(rot)); S=[]; f=3.2/((rx+ry)/2)
    for j in range(m+1):
        r=1-j/m; q=[]
        for i in range(n):
            a=2*math.pi*i/n; w=1+rough*.1*r*math.sin(3*a+o); X,Y=rx*r*w*math.cos(a),ry*r*w*math.sin(a)
            k=noise.fractal(Vector((X*f+o,Y*f,o)),1.0,2.0,4); q.append((X*U,Y*U,base-1+h*max(0,(.5+.5*math.cos(math.pi*r))**pw+rough*.2*k*(4*r*(1-r))**.8)))
        S.append(q)
    loft(M,S,lin(c),smooth=True); v=[M@Vector(p) for q in S for p in q]
    HILLS.append(BVHTree.FromPolygons(v,[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(m) for i in range(n)]))
def top(x,y,d=3):
    """Height of the hills at a point in tray units."""
    z=[t.ray_cast(Vector((x*kit.U,y*kit.U,2000)),Vector((0,0,-1)))[0] for t in HILLS]; return max([p.z for p in z if p]+[d])
def archwall(M,w,h,d,aw,ah,rise,col,x=0,n=12):
    """Wall w wide and h high with an arched opening aw wide, springing at ah and rising by rise."""
    for s in (-1,1): box(x+s*(w+aw)/4,0,0,(w-aw)/2,d,h,col,M)
    p=[(x-aw/2*math.cos(math.pi*i/n),ah+rise*math.sin(math.pi*i/n)) for i in range(n+1)]
    for (a,za),(b,zb) in zip(p,p[1:]): L.add(ap(M,[(a,-d/2,za),(b,-d/2,zb),(b,-d/2,h),(a,-d/2,h),(a,d/2,za),(b,d/2,zb),(b,d/2,h),(a,d/2,h)]),[(0,1,2,3),(5,4,7,6),(4,5,1,0),(3,2,6,7)],col)
def onhill(x,y,rx,ry,h,pw=1.0): return lambda px,py:(lambda r:3+h*((.5+.5*math.cos(math.pi*min(1,r)))**pw))(math.hypot((px-x)/rx,(py-y)/ry))
def moon(p,to,power=2.6e6): lamp('SPOT',T(*p),T(*to),1.7*power*kit.U**2,'#a9b4e6',30,75)
def dome(M,x,y,z,r,col,n=24,tip=True,squash=1.0,b=None):
    lathe([(r*math.cos(math.pi/2*i/9) if i<9 else .01,z+r*squash*math.sin(math.pi/2*i/9)) for i in range(10)],col,x,y,n,M,b)
    if tip: beam((x,y,z+r*squash),(x,y,z+r*squash+r*.35),r*.06+.2,lin('#ffc445'),M)
def onion(M,x,y,z,r,col,n=20): lathe([(r*.86,z),(r,z+r*.3),(r*.95,z+r*.65),(r*.6,z+r*1.1),(r*.22,z+r*1.45),(.01,z+r*1.75)],col,x,y,n,M)
def minaret(M,x,y,h,r,col,cap='#7d8994',balc=(.45,.66,.82)):
    lathe([(r*1.5,0),(r*1.5,h*.12),(r,h*.17),(r*.86,h*.84),(r*.95,h*.84)],col,x,y,12,M); lathe([(r*1.05,h*.84),(.05,h)],lin(cap),x,y,12,M)
    for f in balc: lathe([(r,h*f-r*1.2),(r*1.5,h*f),(r*1.5,h*f+r*.7)],col,x,y,12,M); [dot((x+r*1.9*math.cos(a),y+r*1.9*math.sin(a),h*f+r),.38,'#ffd9a0',M) for a in (0,1.57,3.14,4.71)]
def cables(M,span,back,top,deck,width,col,n=12,cab=None):
    """One cable-stayed pylon at the origin, deck along x."""
    U=kit.U; cab=cab or lin('#e9eef7')
    for s in (-1,1): beam((0,s*width*.85,-4),(0,s*width*.62,deck),6,col,M); beam((0,s*width*.62,deck),(0,s*1.6,top*.72),5,col,M)
    rloft(M,[(2.6,3.4,top*.7),(2,2.4,top)],col); dot((0,0,top+2),1.4,'#ff3322',M)
    for i in range(1,n+1):
        z=top*(.72+.26*i/n)
        for x in (span*i/n,-back*i/n):
            for v in (-1,1): beam((0,0,z),(x,v*width*.45,deck),.42*U,cab,M)
def deck(M,x0,x1,width,z,col,lamps='#ffc070',gap=16):
    U=kit.U; ln=x1-x0; n=max(4,int(ln/18)); [box(x0+ln*(i+.5)/n,0,z-3,ln/n,width,3,col,M) for i in range(n)]
    for i in range(int(ln/(gap*U))+1):
        for v in (-1,1): dot((x0+i*gap*U,v*width*.48,z+4*U),.9,lamps,M)
    for i in range(int(ln/(10*U))): v=rng.choice((-1,1)); box(rng.uniform(x0,x1),v*width*rng.uniform(.1,.32),z+.4,5*U,1.8*U,1.5*U,lin('#fff2d8') if v<0 else lin('#ff3a26'),M,b=K)
def wheel(M,r,z,cols,w=6,pods=28,leg='#e8e8ee',hub=True):
    """Ferris wheel facing the viewer (axis along y)."""
    f=lambda a,q,y=0:(q*math.cos(a),y,z+q*math.sin(a)); n=48; U=kit.U
    for s in (-1,1):
        for i in range(n): beam(f(2*math.pi*i/n,r,s*w/2),f(2*math.pi*(i+1)/n,r,s*w/2),.9*U,lin(cols[i%len(cols)]),M,b=K)
        beam((0,s*w*.7,z),(-r*.55,s*w*1.6,0),1.6*U,lin(leg),M); beam((0,s*w*.7,z),(r*.55,s*w*1.6,0),1.6*U,lin(leg),M)
    for i in range(pods):
        a=2*math.pi*i/pods; beam(f(a,1),f(a,r),.35*U,lin('#c8d0e0'),M); dot(f(a,r*1.05),1.5,cols[i%len(cols)],M)
def clear(*h):
    """Keep the view open in front of each landmark: (x, y, half width) in metres."""
    return lambda x,y,r:not any(y<b+20*kit.U and abs(x-a)<w+r for a,b,w in h)
def yacht(x,y,deg,s=1.0,c='#f4f1ea'):
    U=kit.U; M=xf(x*U,y*U,0,math.radians(deg),U*s); prism([(-9,-2.6),(5,-2.6),(12,0),(5,2.6),(-9,2.6)],-1,2.6,lin('#f4f1ea'),M); beam((1,0,2),(1,0,27),.6,lin('#f4f1ea'),M)
    L.add(ap(M,[(-8,.2,5),(.6,.2,5),(.6,.2,26)]),[(0,1,2),(2,1,0)],lin(c)); L.add(ap(M,[(1.6,0,4),(10.5,0,4),(1.4,0,22)]),[(0,1,2),(2,1,0)],lin(c)); bulb((1,0,28),.9,(1,1,1),M); bulb((-7,0,5),1.2,lin('#ffcf80'),M); bulb((6,0,4),.8,lin('#ffcf80'),M); lamp('SPOT',M@Vector((2,-34,4)),M@Vector((1,0,13)),6e4*(U*s)**2,'#ffe6c4',3,60)
def sq(a,b=None,k=5):
    b=b or a; return [(a*(-1+2*i/k),-b) for i in range(k)]+[(a,b*(-1+2*i/k)) for i in range(k)]+[(a*(1-2*i/k),b) for i in range(k)]+[(-a,b*(1-2*i/k)) for i in range(k)]
