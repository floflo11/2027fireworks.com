import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_west import *
tree=kit.tree=lite_tree
U=start(640)
city=ground([(-560,-60),(-440,-150),(-300,-170),(-170,-150),(-60,-95),(40,-60),(100,20),(90,140),(180,260),(100,560),(-300,480),(-540,200)])
urca=ground([(110,-190),(210,-250),(300,-240),(370,-170),(380,-60),(320,20),(230,10),(170,-70)],top='#35482f',wall='#7a6e58')
GR=lin('#3f5a38'); ROCK='#6b6458'; HA,HB=320,150   # both rocks lowered to fit the tray
# ---------- Sugarloaf, 396 m, and Urca hill, 220 m ----------
def loaf(x,y,rx,ry,h,lean,pw):
    M=xf(x*U,y*U,1); S=[]; o=rng.uniform(0,99); J,N_=44,72
    for j in range(J+1):
        t=(j/J)**.9; k=(1-t**pw)**.52; q=[]
        for i in range(N_):
            a=2*math.pi*i/N_; c,s=math.cos(a),math.sin(a); w=1+.34*noise.fractal(Vector((c*1.1+o,s*1.1,t*1.5)),1,2,4)+.07*noise.noise(Vector((c*7,s*7+o,t*1.2)))+.035*noise.noise(Vector((c*15,s*15+o,t*2)))+.03*noise.noise(Vector((c*3+o,s*3,t*11))); q.append((rx*U*k*w*c+lean*U*t,ry*U*k*w*s,h*t))
        S.append(q)
    C_=[]; pal=[lin(q) for q in ('#8d8272','#5d564c','#b5a48a','#3b4a34')]
    for j in range(J):
        for i in range(N_):
            a=2*math.pi*i/N_; t=j/J; c,s=math.cos(a),math.sin(a); st=noise.noise(Vector((c*6+o,s*6,t*.8))); lg=noise.noise(Vector((c*2+o,s*2,t*5))); sm=lambda v:max(0,min(1,v))**2*(3-2*max(0,min(1,v))); k=sm(.5+st*.9); q=[u+(v-u)*k for u,v in zip(pal[1],pal[2])]; k=sm(.5+lg)*.5; q=[u+(v-u)*k for u,v in zip(q,pal[0])]
            k=max(sm((lg-.12)*3)*.7*(t<.9),sm((t-.9)*14)*.8,sm((-st-.2)*3)*.6*sm((.8-t)*3)); q=[u+(v-u)*k for u,v in zip(q,pal[3])]
            C_.append(tuple(q))
    loft(M,S,C_+[pal[3]],smooth=True); HILLS.append(BVHTree.FromPolygons([M@Vector(p) for q in S for p in q],[(a*N_+i,a*N_+(i+1)%N_,(a+1)*N_+(i+1)%N_,(a+1)*N_+i) for a in range(J) for i in range(N_)])); return M
A=loaf(296,-105,66,60,HA,-6,2.6); B=loaf(178,-125,54,44,HB,2,2.4)
hill(285,-105,112,88,75,'#3f5a38',0,2,.75,1); hill(180,-125,82,58,46,'#3f5a38',0,2,.75,1)
for M,h,l in ((A,HA-4,-6),(B,HB-3,2)):
    box(l*U,0,h,34,22,9,lin('#d8d4cc'),M); windows(l*U,0,h-1,34,22,10,M,1.7,fh=7,cw=5,cool=0); prism([(l*U+30*math.cos(a),20*math.sin(a)) for a in [2*math.pi*i/20 for i in range(20)]],h-4,h,lin('#a8a094'),M); [dot((l*U+30*math.cos(a),20*math.sin(a),h+3),.8,'#ffd9a0',M) for a in [2*math.pi*i/20 for i in range(20)]]
    box(l*U,0,h+9,38,25,1.4,lin('#f0ece2'),M)
dot((*T(290,-105),HA+18),1.8,'#ff3322')
flood(A,[(-260,-170,10)],(0,0,170),4.6e6,'#ffc48a',65); flood(A,[(230,-190,10)],(0,0,190),4.2e6,'#8fa8ff',62); flood(A,[(-30,-260,6)],(-10,0,290),2.0e6,'#ffe2b8',42); flood(B,[(-170,-130,6)],(0,0,95),1.1e6,'#ffc48a',70); flood(B,[(130,-190,6)],(0,0,95),9e5,'#8fa8ff',70)
p,q=Vector((*T(178,-125),HB+8)),Vector((*T(282,-105),HA+7)); [dot(tuple(p.lerp(q,i/16)),.6,'#fff0d0') for i in range(1,16)]; [beam(p+Vector((0,s*3,0)),q+Vector((0,s*3,0)),.9,lin('#e8e4dc')) for s in (-1,1)]; g=Vector((*T(60,-60),12)); [dot(tuple(g.lerp(p,i/12)),.6,'#fff0d0') for i in range(1,12)]; [beam(g+Vector((0,s*3,0)),p+Vector((0,s*3,0)),.9,lin('#e8e4dc')) for s in (-1,1)]
for P0,P1,f in ((p,q,.45),(g,p,.6)): c=P0.lerp(P1,f); box(c.x,c.y,c.z-9,12,7,7,lin('#ffe6b0'),b=K); beam(c,c-Vector((0,0,3)),1,lin('#888888'))
# ---------- Corcovado and Christ the Redeemer (hill lowered, statue drawn twice real size) ----------
hx,hy=-150,130; hill(hx,hy,185,120,330,'#567545',0,3,1.55,1.4); hill(-370,190,150,100,230,'#567545',14,3,1.2,1.6); hill(40,300,150,90,240,'#567545',-10,3,1.3,1.6); hill(-180,330,200,90,280,'#567545',0,3,1.2,1.6); moon((-60,-240,420),(-150,130,130),6e6); moon((-380,-200,380),(-330,190,90),4.5e6); moon((160,-220,400),(60,280,110),4.5e6)
C=xf(*T(hx,hy),top(hx,hy)-7,math.radians(6),2.0); s=lin('#ece8de'); box(0,0,-7,8.4,8.4,9,lin('#8a8478'),C); box(0,0,2,6.4,6.4,8,lin('#55524c'),C)
g=Clay(); g.rings([[(r*(1+.07*math.cos(9*a+z*.12))*math.cos(a),ry*(1+.07*math.cos(9*a+z*.12))*math.sin(a),z) for a in [2*math.pi*i/40 for i in range(40)]] for r,ry,z in ((3.7,3.1,9.5),(3.2,2.7,14),(2.9,2.5,20),(3.0,2.4,26),(3.5,2.4,30),(3.8,2.3,33),(2.6,1.9,35),(1.2,1.2,36))])
for v in (-1,1):
    g.rings([[(v*x,y,z) for y,z in ((-w,zc-dp),(w,zc-dp),(w*.9,zc+w*.8),(-w*.9,zc+w*.8))][::v] for x,w,zc,dp in ((1.5,1.9,33,3.4),(5,1.6,33.2,3.0),(9,1.35,33.3,2.6),(12.4,1.15,33.4,2.3))]); g.limb([(v*12,0,33.3,.75),(v*13.4,0,33.3,.6),(v*14.8,0,33.4,.4)],8,.7); g.limb([(v*13.5,-.2,33.4,.25),(v*14.2,-.8,33.9,.2)],6)
    g.limb([(v*1.9,-2.2,32.5,.4),(v*1.0,-2.9,24,.4),(v*1.6,-3.1,12,.4)],6)
g.limb([(0,0,34.6,1.1),(0,-.3,36.6,1)],10); g.ell((0,-.5,38.1),(1.35,1.5,1.9),(12,0,0)); g.ell((0,.4,37.7),(1.6,1.3,2.1)); g.ell((0,-1.5,36.8),(.7,.7,.9)); g.fuse(C,s,.26,2,6500)
flood(C,[(-34,-26,8)],(0,0,27),7e4,'#fff0dc',60); flood(C,[(30,-34,4)],(0,0,27),3.2e4,'#cfdcff',60); flood(C,[(0,34,20)],(0,0,30),6e4,'#8fa8ff',60)
# ---------- Maracana ----------
m=xf(*T(-385,-30),4); f=lambda k,z:circ(118*k,z,56,0,100*k); loft(m,[f(.92,0),f(1,22),f(1.02,30)],lin('#cfd4dc'),cap=False); [L.add(ap(m,a+b),[(i,(i+1)%56,56+(i+1)%56,56+i) for i in range(56)],lin(c)) for a,b,c in ((f(1.02,30),f(.55,33),'#e8ecf2'),(f(.55,30),f(.42,4),'#3f68b8'))]; [beam(p_,q_,1.4,lin('#aeb6c4'),m) for p_,q_ in list(zip(f(1.02,31),f(.55,34)))[::2]]; [dot((p_[0]*.55/1.0,p_[1]*.55,35),.8,'#ffffff',m) for p_ in f(1,0)[::2]]; prism([(x,y) for x,y,_ in f(.42,0)],0,2,lin('#4fae5a'),m); flood(m,[(0,0,60)],(0,0,0),6e5,'#f4fff0',120); [dot((118*1.03*math.cos(a),100*1.03*math.sin(a),27),.9,('#4dff88','#ffd24a')[i%2],m) for i,a in enumerate(2*math.pi*i/44 for i in range(44))]
# ---------- the wave pavement and white sand of Copacabana ----------
edge=[(-300,-165),(-240,-162),(-170,-148),(-115,-124),(-60,-93),(-10,-78),(40,-58)]
for (x0,y0),(x1,y1) in zip(edge,edge[1:]):
    for f0,f1,c in ((1,15,'#d9c292'),(15,21,'#cfcabd')): L.add([(x0*U,(y0+f0)*U,4.6),(x1*U,(y1+f0)*U,4.6),(x1*U,(y1+f1)*U,4.6),(x0*U,(y0+f1)*U,4.6)],[(0,1,2,3)],lin(c))
    n=5
    for i in range(n):
        for w_ in range(3): u,v=(i+.0)/n,(i+.5)/n; X=lambda t:x0+(x1-x0)*t; Y=lambda t:y0+(y1-y0)*t; y_=16+w_*1.8; L.add([(X(u)*U,(Y(u)+y_)*U,4.8),(X(v)*U,(Y(v)+y_+1)*U,4.8),(X(v)*U,(Y(v)+y_+1.8)*U,4.8),(X(u)*U,(Y(u)+y_+.8)*U,4.8)],[(0,1,2,3)],lin('#23221f'))
        dot(((x0+(x1-x0)*i/n)*U,(y0+(y1-y0)*i/n+22)*U,16),1.25,'#fff0c8')
        if i%2: X_,Y_=(x0+(x1-x0)*i/n),(y0+(y1-y0)*i/n+8); lathe([(4.5*U,8.6),(.01,10.6)],lin(rng.choice(('#e8404a','#f0c040','#3f9fd0','#f0f0e8'))),X_*U,Y_*U,8); beam((X_*U,Y_*U,4),(X_*U,Y_*U,9),.6,lin('#dddddd'))
    lamp('POINT',((x0+x1)/2*U,((y0+y1)/2+6)*U,22),None,3.4e4,'#ffd9a0',5)
def palm(x,y,h,z=4):
    M=xf(x*U,y*U,z,rng.uniform(0,6),U); beam((0,0,0),(1,0,h),1,lin('#8a6a44'),M)
    for i in range(8): a=2*math.pi*i/8; c,q=math.cos(a),math.sin(a); beam((1,0,h),(1+4*c,4*q,h+1.4),1.4,lin('#4a7a40'),M,.4); beam((1+4*c,4*q,h+1.4),(1+7*c,7*q,h-2),1.2,lin('#4a7a40'),M,.4)
for (x0,y0),(x1,y1) in zip(edge,edge[1:]): [palm(x0+(x1-x0)*f,y0+(y1-y0)*f+13,rng.uniform(11,15)) for f in (.2,.7)]
# a stage on the sand: Rio's New Year concert
M=xf(*T(-205,-140),4,math.radians(8),U); box(0,0,0,38,14,3,lin('#33333a'),M); box(0,6,3,34,1.4,16,lin('#8a5cff'),M,b=W); [box(-14.4+i*4.8,5,4.2,4.2,.6,13,tuple(v*.9 for v in lin(('#ff4fa0','#ffb02e','#3fd87a','#2fa8ff')[i%4])),M,b=K) for i in range(7)]; [beam((v*18,-5,0),(v*18,-5,20),1,lin('#b8bcc8'),M) for v in (-1,1)]; beam((-18,-5,20),(18,-5,20),1.2,lin('#b8bcc8'),M); [dot((-16+i*4,-5,19),.8,PARTY[i%6],M) for i in range(9)]; lamp('SPOT',M@Vector((0,-4,18)),M@Vector((0,-20,0)),1.2e5,'#ff8ae0',4,110)
# Lapa arches, the cone of the cathedral, and the spiky Museum of Tomorrow
M=xf(*T(30,30),4,math.radians(14),U*1.15); wc=lin('#ece8dc')
for i in range(9):
    for z_,h_ in ((0,9),(10,8)): archwall(M@xf(-40+i*10,0,z_),10,h_+1,3.4,6.4,h_-4,3,wc)
flood(M,[(-30,-34,2),(0,-38,2),(30,-34,2)],(0,0,9),1.1e5*U*U,'#ffe2b0',95)
M=xf(*T(-20,75),4); lathe([(53,0),(50,8),(26,72),(22,75),(.01,76)],lin('#a89c8a'),0,0,32,M); [W.add(ap(M@Matrix.Rotation(d*math.pi/2+.3,4,'Z'),[(-3.4,-51.6,6),(3.4,-51.6,6),(2.6,-27.6,68),(-2.6,-27.6,68)]),[(0,1,2,3)],lin(c)) for d,c in enumerate(('#ff5a6e','#4dff9a','#5f9bff','#ffd05a'))]; [lathe([(53-24*z/64+.9-.4,z),(53-24*z/64+.9-.4,z+1.2)],lin('#7a7060'),0,0,32,M) for z in range(10,70,7)]; flood(M,[(-80,-90,4),(80,-90,4)],(0,0,36),6e5,'#ffd9a8',75)
M=xf(*T(72,-35),4,math.radians(28),U); [beam((-34+i*4,-6-2*math.sin(i*.35),7+3*math.sin(i*.35)),(-34+i*4,6+2*math.sin(i*.35),7+3*math.sin(i*.35)),1.2,lin('#f4f6fa'),M) for i in range(19)]; loft(M,[[(-44,-1.5,9),(-44,1.5,9),(-44,1.5,11),(-44,-1.5,11)],[(-20,-4,0),(-20,4,0),(-20,4,12),(-20,-4,12)],[(20,-4,0),(20,4,0),(20,4,14),(20,-4,14)],[(56,-1,13),(56,1,13),(56,1,15),(56,-1,15)]],lin('#e4e8f0')); box(0,0,1,42,8.6,5,lin('#8fd8ff'),M,b=W)
# the floating Christmas tree of the Lagoa
M=xf(*T(66,-240),0,0,U); box(0,0,-1,16,16,3,lin('#33363c'),M); [[dot((9.5*(1-i/15)*math.cos(a+i*.35),9.5*(1-i/15)*math.sin(a+i*.35),3+i*3),.8,('#4dff88','#ffd05a','#ff5a6e','#5fd0ff')[(i//2+j)%4],M) for j,a in enumerate([2*math.pi*k/9 for k in range(9)])] for i in range(15)]; [beam((9.3*math.cos(a),9.3*math.sin(a),2),(0,0,50),.4,lin('#2f6a44'),M) for a in [2*math.pi*k/9 for k in range(9)]]; dot((0,0,52),2.2,'#fff4c0',M)
# ---------- the rest, Copacabana lights and sails ----------
z=lambda x,y:3; t=Town((*T(-385,-30),96*U),(*T(-205,-138),24*U),(*T(-20,75),50*U),*[(*T(30+k*11,30+k*2.7),10*U) for k in range(-4,5)],*[(*T(72+k*9,-35+k*5),9*U) for k in range(-3,5)]); ok=lambda x,y,r:math.hypot((x/U-hx)/190,(y/U-hy)/125)>.95 and y/U<190 and not(abs(x/U+385)<100 and y/U<-30) and not any(min(x0,x1)-4<x/U<max(x0,x1)+4 and y/U<max(y0,y1)+28 for (x0,y0),(x1,y1) in zip(edge,edge[1:]))
t.fill(city,2200,lambda x,y:(rng.uniform(16,46)+(rng.uniform(10,50) if rng.random()<.2 else 0))*U,(13,23),6,ok,lit=.6,cool=.12)
FV=[lin(c) for c in ('#d8704a','#e0a04a','#5f9ab8','#c8586a','#7aa86a','#d8c090')]
hz=top
for i in range(260):
    a=rng.uniform(3.3,6.1); r=rng.uniform(.62,.95); x,y=hx+185*r*math.cos(a),hy+120*r*math.sin(a); M=xf(x*U,y*U,hz(x,y)-4,rng.uniform(-.4,.4)); w=rng.uniform(9,13); box(0,0,0,w,w*.8,rng.uniform(9,16),rng.choice(FV),M); windows(0,0,1,w,w*.8,10,M,1,fh=7,cw=5,cool=0,fill=(.5,.5))
for i in range(320): a=rng.uniform(0,6.28);r=rng.uniform(.15,.62);x,y=hx+185*r*math.cos(a),hy+120*r*math.sin(a); tree(x*U,y*U,rng.uniform(8,13),hz(x,y)-2)
glow(t,city,95,8e3,'#ffb668',12,30); crowd(city,520,21,lambda x,y,r:-310<x/U<60); crowd(urca,60,12)
road(None,[(p_[0],p_[1]+26) for p_ in edge],8,1e9,cars=.9,lampson=False)
for i in range(26): a=rng.uniform(3.4,6.0); r_=rng.uniform(.68,.95); x,y=hx+185*r_*math.cos(a),hy+120*r_*math.sin(a); lamp('POINT',(x*U,(y-7)*U,top(x,y-7)+20),None,1.6e4,'#ffb060',4)
t.trees(urca,260,(6,11),test=lambda x,y,r:top(x/U,y/U)<8)
for i in range(420):
    x,y=rng.uniform(110,390),rng.uniform(-200,-10); z=top(x,y); 8<z<72 and tree(x*U,y*U,rng.uniform(7,11),z-2); t.trees(city,260,(7,12),test=ok)
for a in ((-60,-230,12),(40,-190,-14),(-170,-270,20),(20,-300,8),(-280,-280,-10),(0,-370,16),(240,-340,30)): yacht(*a)
def liner(x,y,deg):
    M=xf(x*U,y*U,0,math.radians(deg),U*1.1); prism([(-42,-7),(26,-7),(46,0),(26,7),(-42,7)],-1,7,lin('#f4f5f8'),M); z=7
    for i,(l,o_) in enumerate(((66,-6),(60,-7),(52,-8),(40,-8))): box(o_,0,z,l,12-i,3.6,lin('#e8eaf0'),M); windows(o_,0,z-1.6,l,12-i,7,M,2,fh=4,cw=2.6,cool=.1,fill=(.7,.55)); z+=3.8
    loft(M,[rect(4,2.6,z,-18),rect(3,2,z+8,-20)],lin('#2a5a9a')); festoon((42,0,7),(4,0,z+8),2,14,('#fff0d0',),.6,M); festoon((4,0,z+8),(-40,0,8),2,14,('#fff0d0',),.6,M); [bulb((-38+i*5,-7.3,4.5),.5,lin('#ffd9a0'),M) for i in range(14)]
liner(-120,-370,6); liner(130,-420,-8); ship(80,-110,60,28)
finish('rio',(60,-780,150),(40,0,170),37)
