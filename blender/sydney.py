import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
reset(); tray()
CREAM=lin('#f3ead8'); TILE=lin('#e6dcc8'); GRAN=lin('#a88878'); STEEL=lin('#77808a')

# ---------- Opera House: every sail is cut from one 75.2 m sphere ----------
R=75.2
def centre(P,T,B):
    a=T-P;b=B-P;n=a.cross(b); cc=P+(n.cross(a)*b.length_squared+b.cross(n)*a.length_squared)/(2*n.length_squared)
    h=math.sqrt(max(0,R*R-(cc-P).length_squared)); n.normalize()
    return min((cc+n*h,cc-n*h),key=lambda c:c.y*1.0+c.z*.6)
def sail(M,pu,pv,tu,tw,bu,bw,pw=13,ns=18,nt=14):
    P=Vector((pu,pv,pw));T=Vector((tu,0,tw));B=Vector((bu,0,bw));C=centre(P,T,B)
    r=math.hypot(T.x-C.x,T.z-C.z); a0=math.atan2(B.z-C.z,B.x-C.x); a1=math.atan2(T.z-C.z,T.x-C.x)
    grid=[]
    for i in range(ns+1):
        a=a0+(a1-a0)*i/ns; Q=Vector((C.x+r*math.cos(a),0,C.z+r*math.sin(a))); u=P-C;v=Q-C;w=u.angle(v)
        grid.append([C+(u*math.sin((1-t/nt)*w)+v*math.sin(t/nt*w))/math.sin(w) for t in range(nt+1)])
    for sg in (1,-1):
        m=lambda p,off=0:Vector((p.x,sg*(p.y-off),p.z))
        for off,flip in ((0,False),(1.4,True)):
            vs=[m(p,off if t<nt else 0)-Vector((0,0,off*.7)) for g in grid for t,p in enumerate(g)]; fs=[];cs=[]
            for i in range(ns):
                for t in range(nt):
                    k=i*(nt+1)+t; f=(k,k+nt+1,k+nt+2,k+1); a,b,d=(vs[f[q]] for q in (0,1,2)); O_=(b-a).cross(vs[f[3]]-a if (d-b).length<1e-6 else d-a).dot((a+b+d)/3-Vector((C.x,sg*C.y,C.z)))>0; f=f if O_!=flip else f[::-1]
                    fs.append(f); cs.append(CREAM if (i+(t//3)%2)%3 else TILE)
            L.add(ap(M,vs),fs,cs,True)
        for e in (0,-1):
            for t in range(nt): beam(m(grid[e][t]),m(grid[e][t+1]),1.5,CREAM,M)
    # glowing glass wall set back inside the mouth
    d=1 if tu>pu else -1; f=grid[-1]; nc=9
    for t in range(1,nt-1):
        a=f[t];b=f[t+1]; back=lambda p:p.x-d*(3+7*(p.z-pw)/(tw-pw)); k=1.0-.6*t/nt
        for c in range(nc):
            g0,g1=(c+.1)/nc*2-1,(c+.9)/nc*2-1
            q=[(back(a),a.y*.93*g0,a.z-1),(back(a),a.y*.93*g1,a.z-1),(back(b),b.y*.93*g1,b.z-1.6),(back(b),b.y*.93*g0,b.z-1.6)]
            W.add(ap(M,q),[(0,1,2,3)],tuple(x*k for x in lin('#ffae52')))
def hall(M):
    sail(M,34,17,66,42,20,25); sail(M,9,21,45,56,-8,31); sail(M,-17,24,18,67,-38,33); sail(M,-36,20,-68,45,-27,37)
    box(-2,0,13,88,30,9,lin('#6b5140'),M)
    for u in range(-44,42,4):
        for v in (-15.3,15.3): W.add(ap(M,[(u,v,14.5),(u+3,v,14.5),(u+3,v,20),(u,v,20)]),[(0,1,2,3)],lin('#ff9d45'))
OX,OY,OA=35,-265,math.radians(-24)
O=xf(OX,OY,0,OA)
prism([(-108,-62),(62,-62),(100,-40),(112,0),(100,48),(62,66),(-108,66)],-3,5,lin('#9a8c80'),O)
prism([(-98,-52),(54,-52),(84,-32),(92,0),(84,38),(54,56),(-98,56)],5,13,GRAN,O)
for i in range(8): box(-99-i*2.4,2,5,2.4,96,7.2-i*.9,lin('#b39a8a'),O)
hall(O@xf(4,28,0,math.radians(4))); hall(O@xf(2,-24,0,math.radians(-4),.84)@Matrix.Translation((0,0,2.4)))
Rr=O@xf(-84,40,8.5,math.radians(8),.34); sail(Rr,-6,20,34,52,-34,26); sail(Rr,-30,18,-66,42,-20,32)
for u in range(-92,54,7):
    for v in (-52.4,56.4): W.add(ap(O,[(u,v,7),(u+5.4,v,7),(u+5.4,v,9.6),(u,v,9.6)]),[(0,1,2,3)],lin('#ffb868'))
for u in range(-104,66,12):
    for v in (-60,64): bulb((u,v,9),1,lin('#ffd08a'),O); beam((u,v,5),(u,v,9),.45,STEEL,O)
for a,b in (((-60,-190),(0,0,40)),((60,-200),(0,-10,45)),((150,-60),(20,0,40)),((60,190),(0,10,45)),((-60,180),(-10,0,40)),((-190,0),(-40,0,30))):
    p=O@Vector((*a,10)); lamp('SPOT',p,O@Vector(b),2.6e6,'#fff1dc',8,58)

# ---------- Harbour Bridge: 503 m arch, 134 m high, 28 panels ----------
BR=xf(120,215,0,math.radians(9)); S=251.5; N=28
lo=lambda x:12+104*(1-x*x); hi=lambda x:134-66*x*x; DECK=54
for v in (-15,15):
    for i in range(N):
        a,b=-1+2*i/N,-1+2*(i+1)/N; A,B_=(a*S,v),(b*S,v)
        beam((*A,lo(a)),(*B_,lo(b)),4.4,STEEL,BR); beam((*A,hi(a)),(*B_,hi(b)),3.6,STEEL,BR)
        if i%2: beam((*A,lo(a)),(*B_,hi(b)),1.7,STEEL,BR)
        else: beam((*A,hi(a)),(*B_,lo(b)),1.7,STEEL,BR)
    for i in range(N+1):
        a=-1+2*i/N; beam((a*S,v,lo(a)),(a*S,v,hi(a)),2,STEEL,BR)
        beam((a*S,v,min(lo(a),DECK)),(a*S,v,max(lo(a),DECK)),1.1,STEEL,BR); bulb((a*S,v,hi(a)+3),1.5,lin('#ffd9a0'),BR)
for i in range(N+1):
    a=-1+2*i/N; beam((a*S,-15,hi(a)),(a*S,15,hi(a)),1.5,STEEL,BR)
    if i<N: b=-1+2*(i+1)/N; beam((a*S,-15,hi(a)),(b*S,15,hi(b)),1,STEEL,BR)
box(0,0,DECK-3,760,46,5,lin('#4c5058'),BR)
for s in range(-370,371,14):
    for v in (-22,22): bulb((s,v,DECK+8),1.1,lin('#ffc070'),BR); beam((s,v,DECK+2),(s,v,DECK+8),.5,STEEL,BR)
for i in range(70):
    s=rng.uniform(-370,370); v=rng.choice((-13,-8,-3,3,8,13)); box(s,v,DECK+2.4,5,2,1.6,lin('#fff2d8') if v<0 else lin('#ff3a26'),BR,b=K)
for s in (-272,272):
    for v in (-25,25):
        box(s,v,-3,26,17,60,lin('#b3a28c'),BR); box(s,v,57,22,14,29,lin('#bfae98'),BR,.9); box(s,v,86,23,15,3,lin('#cdbda6'),BR)
        for z in (62,): windows(s,v,z,21,13,18,BR,1,fh=16,cw=9,cool=0,fill=(.25,.6))
    for sy in (-60,60): lamp('SPOT',BR@Vector((s,sy*1.4,8)),BR@Vector((s,0,60)),7e5,'#ffc98c',4,70)
for s in (-320,-365,320,365): box(s,0,0,9,34,DECK,lin('#a59480'),BR)
for s in (-190,-100,0,100,190): 
    for v in (-70,70): lamp('SPOT',BR@Vector((s,v,20)),BR@Vector((s*.96,0,105)),6e5,'#ffd2a0',5,75)

# ---------- Land and the city ----------
cbd=land([(-40,-300),(-70,-170),(-135,-60),(-165,70),(-150,150),(-120,215),(-110,300),(-150,420),(-260,470),(-470,300),(-540,60),(-500,-150),(-400,-270),(-300,-250),(-240,-330),(-140,-360)])
north=land([(372,190),(335,260),(290,340),(200,420),(250,520),(420,460),(560,250),(520,120),(430,130)])
shore_lamps(cbd); shore_lamps(north)
# Sydney Tower
T=xf(-285,60,4); lathe([(5,0),(4,225),(4,232)],lin('#b9a886'),n=14,M=T)
lathe([(5,222),(19,232),(20,238),(18,242),(18,249),(14,255),(8,259)],lin('#d8b46c'),n=28,M=T)
for z in (235,245): lathe([(20.4 if z<240 else 18.4,z),(20.4 if z<240 else 18.4,z+2.6)],lin('#ffc05c'),n=28,M=T,b=K)
beam((0,0,259),(0,0,305),1.8,STEEL,T); bulb((0,0,306),2.4,lin('#ff3322'),T)
for i in range(16):
    a=2*math.pi*i/16; beam((9*math.cos(a),9*math.sin(a),0),(16*math.cos(a+.6),16*math.sin(a+.6),228),.5,STEEL,T)
lamp('SPOT',(-250,-20,200),(-285,60,240),8e5,'#ffd89a',4,50)
placed=[(-285,60,22)]
def free(x,y,r): return math.hypot(x-OX,y-OY)>135+r and all(math.hypot(x-a,y-b)>r+c for a,b,c in placed) and all(inside(cbd,x+r*math.cos(t),y+r*math.sin(t)) for t in (0,1.57,3.14,4.71)) and math.hypot(x,y)<490
def off_bridge(x,y,r): q=BR.inverted()@Vector((x,y,0)); return not(-420<q.x<420 and abs(q.y)<28+r)
for _ in range(900):
    x,y=rng.uniform(-480,-110),rng.uniform(-170,430); core=math.exp(-((x+285)**2+(y-90)**2)/170**2)
    w,d=rng.uniform(22,42),rng.uniform(22,38); r=max(w,d)*.6
    if free(x,y,r) and off_bridge(x,y,r):
        h=rng.uniform(22,55)+core*rng.uniform(70,175); placed.append((x,y,r)); tower(x,y,w,d,h,math.radians(rng.choice((-12,-8,-10))),lit=.5)
for _ in range(400):     # Kirribilli's low houses
    x,y=rng.uniform(190,505),rng.uniform(110,480); r=11
    if inside(north,x,y) and math.hypot(x,y)<490 and off_bridge(x,y,r) and all(math.hypot(x-a,y-b)>r+c for a,b,c in placed):
        placed.append((x,y,r)); h=rng.uniform(12,38); box(x,y,4,16,16,h,rng.choice(TOWER)); windows(x,y,4,16,16,h,lit=.55,cool=.05)
for _ in range(520):     # Botanic Garden and street trees
    x,y=rng.uniform(-480,-60),rng.uniform(-290,60); r=4
    if free(x,y,r) and math.hypot(x-OX,y-OY)>125: placed.append((x,y,r*.7)); tree(x,y,rng.uniform(10,19))
for i in range(26):
    x,y=rng.uniform(-430,-120),rng.uniform(-260,-120)
    if inside(cbd,x,y): bulb((x,y,10),1.2,lin('#ffb760')); 
boat(215,-190,math.radians(200)); boat(290,-60,math.radians(160)); boat(60,40,math.radians(20)); boat(-190,-425,math.radians(5),26,'#23466b','#f2f2ee'); boat(330,90,math.radians(100),20,'#e8e4da','#ffffff')

objs=assemble(); args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['preview']
if 'preview' in args:
    preview('sydney_wide',(0,-1080,250),(0,0,85),lens=40); preview('sydney_opera',(190,-640,85),(25,-240,45),lens=48)
if 'bake' in args: bake_export('sydney',objs)
