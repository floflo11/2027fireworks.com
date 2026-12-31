import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
# Snowy Great Wall at Beijing. A small tray (300 m across) so the wall and its towers read at a glance.
U=start(150)
SNOW=lin('#dfe7f5'); SHADE=lin('#b9c6dd'); BRICK=lin('#8d857c'); DARK=lin('#6f6862'); RED=lin('#a8261c'); GOLD=lin('#e0b050'); MARBLE=lin('#d9d6cf')
g=ground([(-470,-170),(-330,-215),(-170,-200),(-40,-235),(90,-215),(210,-250),(380,-215),(480,-120),(520,60),(430,330),(200,490),(-60,510),(-320,410),(-500,200),(-515,0)],top='#d5deee',wall='#6d6a68')
for a in ((-290,190,250,200,50,10),(70,275,290,200,66,0),(355,170,200,180,46,-10),(-95,40,190,190,31,20),(190,20,170,120,14,0),(-430,60,130,150,26,0),(-120,330,260,150,58,0)): hill(*a[:4],a[4],'#dfe7f5',rot=a[5],base=4,pw=1.15,rough=1.25)
# ---------- red lanterns ----------
def lantern(p,r=.62,glow=0):
    x,y,z=p; M=xf(x,y,z); lathe([(r*.42,-r*.86),(r*.85,-r*.5),(r,0),(r*.85,r*.5),(r*.42,r*.86)],lin('#ff1a08'),n=10,M=M,b=K)
    for s in (-1,1): lathe([(r*.44,s*r*.86-.08*r),(r*.46,s*r*.86+.1*r),(.01,s*r*.86+.12*r)],GOLD,n=8,M=M)
    beam((0,0,-r*.95),(0,0,-r*1.75),r*.16,lin('#ff8a3c'),M,b=K)
    if glow: lamp('POINT',(x,y,z-.2),None,glow,'#ff4a2a',.5)
def string(a,b,n,sag,r=.5,every=99):
    a,b=Vector(a),Vector(b); f=lambda t:a.lerp(b,t)-Vector((0,0,4*sag*t*(1-t)))
    for i in range(n): beam(f(i/n),f((i+1)/n),.12,DARK)
    for i in range(1,n): p=f(i/n); lantern((p.x,p.y,p.z-r*1.1),r,160 if i%every==0 else 0)
# ---------- the wall: a walkway that climbs with the ridge ----------
def curve(P,step=1.6):
    P=[Vector(T(*p)) for p in P]; P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]; n=max(2,int((c-b).length/step))
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-2]]
def ztop(p): return top(p.x/U,p.y/U,4)
PATHS=[]
def wall(P,w=5.2,h=6.2):
    c=curve(P); z=[ztop(p) for p in c]
    for _ in range(3): z=[(z[max(0,i-1)]+z[i]+z[min(len(z)-1,i+1)])/3 for i in range(len(z))]
    z=[max(a,ztop(p)-1.5) for a,p in zip(z,c)]; N=[]
    for i in range(len(c)): d=(c[min(len(c)-1,i+1)]-c[max(0,i-1)]).normalized(); N.append(Vector((-d.y,d.x)))
    V=lambda i,s,q:(c[i].x+N[i].x*s,c[i].y+N[i].y*s,z[i]+q); I=range(len(c)); M=Matrix()
    loft(M,[[V(i,-w*.62,-6),V(i,w*.62,-6),V(i,w/2,h),V(i,-w/2,h)] for i in I],BRICK)
    loft(M,[[V(i,-w*.42,h-.2),V(i,w*.42,h-.2),V(i,w*.42,h+.18),V(i,-w*.42,h+.18)] for i in I],SNOW)
    for s in (-1,1):
        o=s*(w/2-.22)
        loft(M,[[V(i,o-.3,h-.5),V(i,o+.3,h-.5),V(i,o+.3,h+.85),V(i,o-.3,h+.85)] for i in I],BRICK)
        acc=0
        for i in range(1,len(c)):
            acc+=(c[i]-c[i-1]).length
            if acc<2.3: continue
            acc=0; p=V(i,o,h+.8); m=xf(p[0],p[1],p[2],math.atan2(-N[i].x,N[i].y)); box(0,0,0,1.35,.62,.95,BRICK,m); box(0,0,.95,1.45,.74,.28,SNOW,m)
        # lamps along the inside edge wash the snow with gold
        acc=0
        for i in range(1,len(c)):
            acc+=(c[i]-c[i-1]).length
            if acc<6.2: continue
            acc=0; p=V(i,o*1.32,h-.7); lantern(p,.6)
    for i in range(6,len(c),13): p=V(i,0,h+1.6); lamp('POINT',p,None,260,'#ffb45c',.6)
    for i in range(8,len(c),11):
        for s in (-1,1): p=V(i,s*(w*.62+4.2),.4); lamp('SPOT',p,V(i,0,h*.8),900,'#ffa04a',.6,110)
    PATHS.append((c,z,N,h)); return c,z,N,h
def tower(W,f,s=1.0,roofed=False):
    c,z,N,h=W; i=min(len(c)-1,int(f*(len(c)-1))); a=math.atan2(-N[i].x,N[i].y); M=xf(c[i].x,c[i].y,z[i],a,s); w=9.6; H=13.5
    box(0,0,-8,w*1.1,w*1.1,8+H,BRICK,M,taper=.91); box(0,0,H-1.6,w*1.05,w*1.05,.45,DARK,M); box(0,0,H,w*.9,w*.9,.25,SNOW,M)
    for t in range(4):
        R=M@Matrix.Rotation(t*math.pi/2,4,'Z')
        for x in (-2.7,0,2.7): # arched windows, lit from inside
            y=-w*.5-.12; zz=7.2; p=[(x-.75,zz),(x+.75,zz),(x+.75,zz+1.7)]+[(x+.75*math.cos(q),zz+1.7+.75*math.sin(q)) for q in (.8,1.57,2.34)]+[(x-.75,zz+1.7)]
            W_=[(u,y,v) for u,v in p]; globals()['W'].add(ap(R,W_),[tuple(range(len(p)))],lin('#ffb14e'))
        for k in range(5): x=-w/2+.75+k*(w-1.5)/4; box(x,-w/2+.3,H,1.25,.6,1.25,BRICK,R); box(x,-w/2+.3,H+1.25,1.35,.72,.3,SNOW,R)
        for x in (-w*.36,w*.36): q=R@Vector((x,-w/2-.95,5.4)); lantern(q,.95*s,420); beam(R@Vector((x,-w/2,6.8)),R@Vector((x,-w/2-1,6.8)),.16,DARK)
        lamp('SPOT',R@Vector((0,-w*1.25,-.5)),R@Vector((0,0,H*.75)),2600*s*s,'#ffae5a',.8,85)
    if roofed: 
        box(0,0,H,6,4.6,3,RED,M); windows(0,0,H-1.2,6,4.6,4.6,M,3,fh=3,cw=1.5,cool=0,fill=(.6,.6)); srooF(M,6.4,5,H+3,2.8)
def srooF(M,w,d,z,h,tile='#7a2f22'):
    """Hipped roof with upturned eaves, snow lying on the upper slope."""
    roof(M,w,d,z,h,1.32,tile); S=[]
    for t in (.1,.3,.55,.8,1.0): S.append(rect(w/2*max(.55,.55+.77*(1-t)**1.5)*.985+.05,d/2*max(.06,1.32*(1-t)**1.35)*.985+.05,z+h*(t+.05*(1-t))+.22))
    loft(M,S,SNOW); beam((-w*.28,0,z+h*1.05),(w*.28,0,z+h*1.05),.35,GOLD,M)
A=wall([(-500,95),(-410,120),(-330,185),(-250,205),(-160,260),(-60,300),(60,285),(150,250),(240,205),(330,185),(410,150),(490,75)])
B=wall([(60,285),(20,215),(45,150),(-20,105),(-95,65),(-135,5),(-90,-50),(-20,-85),(40,-120)])
for f in (.09,.27,.41,.7,.83,.95): tower(A,f)
tower(A,.555,1.25,True); tower(B,.27); tower(B,.55,1.1,True); tower(B,.78)
# ---------- the pass: gate tower at the foot of the wall ----------
G=xf(*T(78,-140),4,math.radians(8)); BW,BD,BH=25,12,10
archwall(G@Matrix.Translation((0,-BD/2+.5,0)),BW,BH,1.2,5,4,2.6,BRICK); archwall(G@Matrix.Translation((0,BD/2-.5,0)),BW,BH,1.2,5,4,2.6,BRICK)
for s in (-1,1): box(s*(BW+5)/4,0,-2,(BW-5)/2,BD,BH+2,BRICK,G)
box(0,0,BH-1.4,5.2,BD-1,1.4,BRICK,G); box(0,0,BH,BW,BD,.3,SNOW,G); box(0,1,0,4.8,.3,6.4,lin('#ffb14e'),G,b=W)
for s in (-1,1):
    for k in range(11): x=-BW/2+.8+k*(BW-1.6)/10; box(x,s*(BD/2-.3),BH,1.4,.6,1.2,BRICK,G); box(x,s*(BD/2-.3),BH+1.2,1.5,.72,.28,SNOW,G)
for lv,(w,d,z,h) in enumerate(((17,7.4,BH+.3,4.4),(13.5,5.8,BH+7,3.6))):
    box(0,0,z,w,d,h,RED,G); windows(0,0,z-1,w,d,h+1.8,G,4,fh=h*.8,cw=1.7,cool=0,fill=(.62,.62)); srooF(G,w+1.4,d+1.2,z+h,3 if lv==0 else 4.2)
    for k in range(8): x=-w/2+k*w/7; beam((x,-d/2-.7,z),(x,-d/2-.7,z+h),.42,lin('#c23220'),G)
    for k in range(5 if lv==0 else 4): n=4 if lv==0 else 3; lantern(G@Vector((-w*.42+k*w*.84/n,-d/2-1.5,z+h-1.3)),.85,300 if k%2==0 else 0)
for x in (-9,9): lantern(G@Vector((x,-BD/2-1.2,6)),1.6,1500); beam(G@Vector((x,-BD/2,8.8)),G@Vector((x,-BD/2-1.3,8.8)),.2,DARK)
for x in (-11,0,11): lamp('SPOT',G@Vector((x,-22,.5)),G@Vector((x*.6,0,12)),6500,'#ffb060',1,80)
# ---------- Temple of Heaven, Hall of Prayer, 38 m ----------
H=xf(*T(312,-112),4); BLUE=lin('#2f57b0')
for i,(r,z) in enumerate(((19.5,0),(16.6,1.9),(13.9,3.8))):
    lathe([(r,z),(r,z+1.6),(r-.2,z+1.9),(.01,z+1.9)],MARBLE,n=48,M=H,smooth=False); lathe([(r-.7,z+1.92),(r-2.6,z+1.94)][::-1],SNOW,n=48,M=H)
    n=40-6*i
    for k in range(n): a=2*math.pi*k/n; beam((r*.985*math.cos(a),r*.985*math.sin(a),z+1.8),(r*.985*math.cos(a),r*.985*math.sin(a),z+3),.32,MARBLE,H); (k%4==0) and lantern(H@Vector((r*1.03*math.cos(a),r*1.03*math.sin(a),z+2.2)),.42)
def tier(z,r,h,ro,rise,top_):
    lathe([(r,z),(r,z+h)],RED,n=36,M=H); n=24
    for k in range(n):
        a=2*math.pi*(k+.5)/n; e=r+.12; f=lambda da,q:(e*math.cos(a+da),e*math.sin(a+da),q); W.add(ap(H,[f(-.09,z+h*.14),f(.09,z+h*.14),f(.09,z+h*.74),f(-.09,z+h*.74)]),[(0,1,2,3)],lin('#ffb858')); b=2*math.pi*k/n; beam((e*math.cos(b),e*math.sin(b),z),(e*math.cos(b),e*math.sin(b),z+h),.4,GOLD if k%6==0 else lin('#c23220'),H)
    P=[(ro,z+h-.2),(ro*1.01,z+h+.25)]+[(top_+(ro-top_)*(1-t)**1.35,z+h+.25+rise*t) for t in (.25,.5,.75,1)]; lathe([(r,z+h-.1),(ro,z+h-.2)],GOLD,n=48,M=H); lathe(P,BLUE,n=48,M=H)
    lathe([(a+.05,b+.22) for a,b in P[3:]],SNOW,n=48,M=H); lathe([(ro*1.012,z+h+.02),(ro*1.012,z+h+.3)],lin('#ffcf7a'),n=48,M=H,b=K)
tier(5.7,10.6,5.6,15,3.6,9.2); tier(15,8.6,2.7,12,3.4,7); tier(21.2,6.6,2.7,9.6,8.6,.9)
lathe([(.9,32),(1.5,33.4),(1.3,35),(.5,36.4),(.01,38)],lin('#ffc445'),n=14,M=H,b=K)
for a in range(8): q=a*math.pi/4+.39; lamp('SPOT',H@Vector((29*math.cos(q),29*math.sin(q),1)),H@Vector((0,0,17)),9000,'#ffc27a',1,70)
lamp('SPOT',H@Vector((0,-34,22)),H@Vector((0,0,29)),9000,'#b9ccff',1,50)
# ---------- a courtyard village under snow ----------
t=Town((*T(312,-112),27),(*T(78,-140),19),*[(p.x,p.y,8) for p in A[0][::4]+B[0][::4]])
def house(x,y,w,d,h,rot,lit,cool):
    z=ztop(Vector((x,y)))-.4; M=xf(x,y,z,rot); w,d,h=w,w*.62,3; box(0,0,-3,w,d,h+3,lin('#7c6f66'),M); windows(0,0,-.4,w,d,4,M,2.4,fh=2.2,cw=1.6,cool=0,fill=(.6,.62)); srooF(M,w,d,h,2.7,'#4c5058')
    for s in (-1,1): lantern(M@Vector((s*w*.4,-d/2-.9,2.4)),.52,130 if s>0 else 0)
vill=poly([(-450,-160),(-190,-190),(-160,-90),(-230,-40),(-440,-20)]); t.fill(vill,260,lambda x,y:1,w=(20,30),make=house,pad=.62)
vill2=poly([(120,-215),(225,-235),(215,-90),(140,-60)]); t.fill(vill2,70,lambda x,y:1,w=(18,26),make=house,pad=.62)
V=[p[:2] for p in t.p if p[2]>3 and inside(vill,p[0],p[1])]
for i in range(0,len(V)-1,2):
    a,b=V[i],min(V[:i]+V[i+1:],key=lambda q:math.dist(q,V[i])); string((*a,ztop(Vector(a))+6.4),(*b,ztop(Vector(b))+6.4),7,1.1,.42,3)
# posts with lanterns along the shore
for i in range(17):
    x=-430+i*54; y=min((q[1] for q in g if abs(q[0]/U-x)<30),default=-900)/U+16
    if math.hypot(x,y)<492: p=T(x,y); beam((*p,4),(*p,8.4),.25,DARK); lantern((p[0],p[1],7.6),.8,260 if i%2 else 0)
# ---------- snowy pines ----------
def pine(x,y,z,h):
    beam((x,y,z-1),(x,y,z+h*.3),h*.07,lin('#3d3028'))
    for k in range(3): r=h*(.3-.075*k); q=z+h*(.16+.24*k); lathe([(r,q),(.02,q+h*.38)],lin('#24402f'),x,y,8); lathe([(r*.9,q+h*.055),(.02,q+h*.41)],SNOW,x,y,8)
n=0
for _ in range(2600):
    x,y=rng.uniform(-490,490),rng.uniform(-215,430); p=Vector(T(x,y)); 
    if n<230 and inside(g,p.x,p.y) and math.hypot(x,y)<485 and noise.noise(Vector((x*.011,y*.011,3)))>-.02 and t.free(g,p.x,p.y,1.3): t.p.append((p.x,p.y,1.7)); pine(p.x,p.y,ztop(p),rng.uniform(4.2,7.6)); n+=1
# moonlight on the ridges, cool against the lanterns
moon((-700,-900,900),(0,120,80),3.4e6); moon((800,-500,700),(100,200,60),1.1e6)
finish('beijing',(-330,-560,190),(-20,60,95),40)
