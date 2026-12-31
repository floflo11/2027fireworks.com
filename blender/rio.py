import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(640)
city=ground([(-560,-60),(-440,-150),(-300,-170),(-170,-150),(-60,-95),(40,-60),(100,20),(90,140),(180,260),(100,560),(-300,480),(-540,200)])
urca=ground([(110,-190),(210,-250),(300,-240),(370,-170),(380,-60),(320,20),(230,10),(170,-70)],top='#35482f',wall='#7a6e58')
GR=lin('#3f5a38'); ROCK='#6b6458'; HA,HB=320,150   # both rocks lowered to fit the tray
# ---------- Sugarloaf, 396 m, and Urca hill, 220 m ----------
def loaf(x,y,rx,ry,h,lean,pw):
    M=xf(x*U,y*U,1); S=[]; o=rng.uniform(0,99)
    for j in range(27):
        t=(j/26)**.9; k=(1-t**pw)**.52; q=[]
        for i in range(52):
            a=2*math.pi*i/52; c,s=math.cos(a),math.sin(a); w=1+.34*noise.fractal(Vector((c*1.1+o,s*1.1,t*1.5)),1,2,4)+.07*noise.noise(Vector((c*7,s*7+o,t*1.2))); q.append((rx*U*k*w*c+lean*U*t,ry*U*k*w*s,h*t))
        S.append(q)
    loft(M,S,lin(ROCK),smooth=True); HILLS.append(BVHTree.FromPolygons([M@Vector(p) for q in S for p in q],[(a*52+i,a*52+(i+1)%52,(a+1)*52+(i+1)%52,(a+1)*52+i) for a in range(26) for i in range(52)])); return M
A=loaf(296,-105,66,60,HA,-6,2.6); B=loaf(178,-125,54,44,HB,2,2.4)
hill(285,-105,112,88,75,'#3f5a38',0,2,.75,1); hill(180,-125,82,58,46,'#3f5a38',0,2,.75,1)
for M,h,l in ((A,HA-4,-6),(B,HB-3,2)): box(l*U,0,h,34,22,9,lin('#d8d4cc'),M); windows(l*U,0,h-1,34,22,10,M,1.7,fh=7,cw=5,cool=0)
flood(A,[(-190,-260,10),(120,-290,10)],(0,0,190),3.4e6,'#cfd8ff',65); flood(A,[(-150,-190,6),(150,-170,6)],(-10,0,260),1.1e6,'#ffd9a8',40); flood(B,[(-80,-190,6),(90,-190,6)],(0,0,95),6e5,'#d8dcff',70)
p,q=Vector((*T(178,-125),HB+8)),Vector((*T(282,-105),HA+7)); [beam(p+Vector((0,s*3,0)),q+Vector((0,s*3,0)),.9,lin('#e8e4dc')) for s in (-1,1)]; g=Vector((*T(60,-60),12)); [beam(g+Vector((0,s*3,0)),p+Vector((0,s*3,0)),.9,lin('#e8e4dc')) for s in (-1,1)]
for P0,P1,f in ((p,q,.45),(g,p,.6)): c=P0.lerp(P1,f); box(c.x,c.y,c.z-9,12,7,7,lin('#ffe6b0'),b=K); beam(c,c-Vector((0,0,3)),1,lin('#888888'))
# ---------- Corcovado and Christ the Redeemer (hill lowered, statue drawn twice real size) ----------
hx,hy=-150,130; hill(hx,hy,185,120,330,'#38502f',0,3,1.55,1.4); hill(-370,190,150,100,230,'#38502f',14,3,1.2,1.6); hill(40,300,150,90,240,'#38502f',-10,3,1.3,1.6); hill(-180,330,200,90,280,'#38502f',0,3,1.2,1.6); moon((-60,-240,420),(-150,130,130),3e6); moon((-380,-200,380),(-330,190,90),1.8e6)
C=xf(*T(hx,hy),top(hx,hy)-7,math.radians(6),2.0); s=lin('#ece8de'); box(0,0,-4,14,14,6,lin('#8a8478'),C); box(0,0,2,6.4,6.4,8,lin('#55524c'),C)
loft(C,[circ(r,z,16,0,ry) for r,ry,z in ((3.6,3,10),(3.1,2.6,15),(2.9,2.4,22),(3.4,2.5,29),(3.9,2.4,33),(2.6,1.9,35),(1.2,1.2,35.8))],s,smooth=True)
for v in (-1,1): loft(C,[[(v*x,y*v,z) for y,z in ((-w,zc-w*1.5),(w,zc-w*1.5),(w,zc+w),(-w,zc+w))] for x,w,zc in ((2,1.7,32.6),(8,1.35,33),(12.2,1.0,33.2),(12.6,.6,33.2),(14.3,.45,33.1))],s)
lathe([(.01,35.4),(1.25,36),(1.5,37.4),(1.2,39),(.01,39.8)],s,n=14,M=C); flood(C,[(-16,-34,6),(16,-34,6),(0,-42,2),(-34,-14,16),(34,-14,16)],(0,0,27),4.4e5,'#f4f6ff',70)
# ---------- Maracana ----------
m=xf(*T(-385,-30),4); f=lambda k,z:circ(118*k,z,56,0,100*k); loft(m,[f(.92,0),f(1,22),f(1.02,30)],lin('#cfd4dc'),cap=False); [L.add(ap(m,a+b),[(i,(i+1)%56,56+(i+1)%56,56+i) for i in range(56)],lin(c)) for a,b,c in ((f(1.02,30),f(.55,33),'#e8ecf2'),(f(.55,30),f(.42,4),'#3f68b8'))]; prism([(x,y) for x,y,_ in f(.42,0)],0,2,lin('#4fae5a'),m); flood(m,[(0,0,60)],(0,0,0),6e5,'#f4fff0',120); [dot((118*1.03*math.cos(a),100*1.03*math.sin(a),27),.9,('#4dff88','#ffd24a')[i%2],m) for i,a in enumerate(2*math.pi*i/44 for i in range(44))]
# ---------- the rest, Copacabana lights and sails ----------
z=lambda x,y:3; t=Town((*T(-385,-30),96*U)); ok=lambda x,y,r:math.hypot((x/U-hx)/190,(y/U-hy)/125)>.95 and y/U<190 and not(abs(x/U+385)<100 and y/U<-30)
t.fill(city,2200,lambda x,y:(rng.uniform(16,46)+(rng.uniform(10,50) if rng.random()<.2 else 0))*U,(13,23),6,ok,lit=.6,cool=.12)
FV=[lin(c) for c in ('#d8704a','#e0a04a','#5f9ab8','#c8586a','#7aa86a','#d8c090')]
hz=top
for i in range(260):
    a=rng.uniform(3.3,6.1); r=rng.uniform(.62,.95); x,y=hx+185*r*math.cos(a),hy+120*r*math.sin(a); M=xf(x*U,y*U,hz(x,y)-4,rng.uniform(-.4,.4)); w=rng.uniform(9,13); box(0,0,0,w,w*.8,rng.uniform(9,16),rng.choice(FV),M); windows(0,0,1,w,w*.8,10,M,1,fh=7,cw=5,cool=0,fill=(.5,.5))
for i in range(320): a=rng.uniform(0,6.28);r=rng.uniform(.15,.62);x,y=hx+185*r*math.cos(a),hy+120*r*math.sin(a); tree(x*U,y*U,rng.uniform(8,13),hz(x,y)-2)
t.trees(urca,260,(6,11),test=lambda x,y,r:top(x/U,y/U)<8)
for i in range(420):
    x,y=rng.uniform(110,390),rng.uniform(-200,-10); z=top(x,y); 8<z<72 and tree(x*U,y*U,rng.uniform(7,11),z-2); t.trees(city,260,(7,12),test=ok)
for a in ((-60,-230,12),(40,-190,-14),(-170,-270,20),(100,-330,8),(-280,-280,-10),(0,-370,16),(240,-340,30)): yacht(*a)
ship(-120,-370,6,42,'#ffffff','#ffffff'); ship(80,-110,60,28)
finish('rio',(60,-780,150),(40,0,170),37)
