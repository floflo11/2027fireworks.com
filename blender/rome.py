import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_west import *
U=start(400)
main=ground([(-560,-40),(-460,-190),(-300,-245),(-90,-260),(110,-235),(200,-160),(170,-40),(110,60),(140,190),(90,560),(-300,480),(-540,200)],top='#4a4638')
vat=ground([(290,-190),(400,-250),(560,-110),(520,330),(330,470),(230,300),(215,170),(200,70),(260,-40)],top='#4a4638')
TR=lin('#d2b48a'); W_=lin('#e4dcca'); TILE=[lin(c) for c in ('#a8583c','#b4683f','#96503a')]
# ---------- The Colosseum: 189 by 156 m, 48 m high ----------
CX,CY=T(-170,-110); C=xf(CX,CY,4,math.radians(8)); n=80; A,B_=94.5,78
e=lambda a,k=1.0,d=0:((A*k-d)*math.cos(a),(B_*k-d)*math.sin(a))
for i in range(n):
    a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; am=(a0+a1)/2; broken=math.pi*1.52<am<math.pi*1.98; tiers=2 if broken else 3; k=.9 if broken else 1
    p,q=Vector(e(a0,k)),Vector(e(a1,k)); m=(p+q)/2; u=(q-p); ln=u.length; R=C@xf(m.x,m.y,0,math.atan2(u.y,u.x)); H_=tiers*11.6
    for z in range(tiers):
        b=z*11.6; [box(s*ln*.4,3,b,ln*.2,7,11.6,TR,R) for s in (-1,1)]; box(0,3,b+8.6,ln,7,3,TR,R); box(0,-.6,b+11,ln*1.02,1.3,.7,lin('#e6cca0'),R)
        w=ln*.3; arc=[(-w,0),(w,0),(w,5.6),(w*.7,7.4),(0,8.4),(-w*.7,7.4),(-w,5.6)]; W.add(ap(R,[(x,5.4,b+y+.4) for x,y in arc]),[tuple(range(7))],tuple(v*rng.uniform(.55,.95) for v in lin('#ff9a3c')))
    if not broken: box(0,3,H_,ln*1.02,5,12.5,TR,R); (i%2) and W.add(ap(R,[(-.9,.3,H_+5),(.9,.3,H_+5),(.9,.3,H_+8),(-.9,.3,H_+8)]),[(0,1,2,3)],lin('#ffb45a')); box(0,2.6,H_+12,ln*1.02,6.4,1,lin('#e6cca0'),R)
for a,sg in ((math.pi*1.52,1),(math.pi*1.98,-1)): # the brick buttresses that hold the broken ring
    for k_,h_ in ((0,46),(1,38),(2,31),(3,26)): am=a+sg*(k_+.4)*.045; p=Vector(e(am,.985)); box(p.x,p.y,0,5.6,5.6,h_,lin('#b98a5c'),C)
S=[[(*e(a,k),z) for a in [2*math.pi*i/60 for i in range(60)]] for k,z in ((.88,30),(.78,24),(.77,19),(.64,12),(.63,8),(.47,3))]
for a,b in zip(S,S[1:]): L.add(ap(C,a+b),[(i,(i+1)%60,60+(i+1)%60,60+i) for i in range(60)],lin('#b89a70'))
for i in range(-5,6): box(i*6.5,0,0,1.6,2*34*math.sqrt(max(.05,1-(i*6.5/44)**2)),4,lin('#a88a62'),C)
flood(C,[(0,0,14)],(0,30,14),2.6e5,'#ffa850',170); flood(C,[(120*math.cos(a),104*math.sin(a),2) for a in (3.5,4.1,4.7,5.3,5.9)],(0,0,22),2.0e5,'#ffbf74',95)
flood(C,[(150*math.cos(a),135*math.sin(a),16) for a in (3.6,4.2,4.8)],(0,-40,44),2.4e5,'#ffbf74',40)
for i in range(60): a=2*math.pi*i/60; dot((*e(a,1.13),2),.7,'#ffb45a',C)
for i in range(160): a=rng.uniform(3.3,6.1); speck((*e(a,rng.uniform(1.12,1.3)),rng.uniform(1.5,2.6)),rng.uniform(.4,.6),rng.choice(('#ffe2b8','#ffffff','#bcd8ff','#ff9ac0')),C)
# ---------- St Peter's Basilica, 136 m, and its square ----------
P=xf(*T(355,95),4,math.radians(-14)); box(0,46,0,58,130,45,W_,P); box(0,40,0,120,46,45,W_,P); box(0,-24,0,115,16,45,W_,P); windows(0,-24,2,115,16,42,P,1.3,fh=19,cw=11,cool=0,fill=(.36,.62)); box(0,-24,45,117,17,3,lin('#f0e9d8'),P); L.add(ap(P,[(-17,-33,45),(17,-33,45),(0,-33,54)]),[(0,1,2)],W_)
for i in range(10): beam((-49.5+i*11,-33.2,2),(-49.5+i*11,-33.2,36),3,W_,P); dot((-49.5+i*11,-31,50),.7,'#ffe9c0',P)
def cup(x,y,z,r,h,c,m=P): lathe([(r,z),(r,z+h*.34),(r*1.06,z+h*.36)],W_,x,y,24,m); [beam((x+r*1.12*math.cos(q),y+r*1.12*math.sin(q),z),(x+r*1.12*math.cos(q),y+r*1.12*math.sin(q),z+h*.33),r*.11,W_,m) for q in (2*math.pi*i/16 for i in range(16))]; lathe([(r*1.02*math.cos(math.pi/2*i/9*.93),z+h*.36+h*.36*math.sin(math.pi/2*i/9)) for i in range(10)],c,x,y,28,m); lathe([(r*.19,z+h*.71),(r*.17,z+h*.86),(.05,z+h*.95)],W_,x,y,10,m); dot((x,y,z+h*.96+1),1.1,'#fff2cf',m)
cup(0,40,45,23,90,lin('#8fa0aa')); [cup(s*30,12,45,8.5,32,lin('#8fa0aa')) for s in (-1,1)]
for s in (-1,1):
    for i in range(30): a=-1.15+2.5*i/29; [beam((s*(30+66*math.cos(a)*k),-108+58*math.sin(a)*k,0),(s*(30+66*math.cos(a)*k),-108+58*math.sin(a)*k,13),1.9,W_,P) for k in (1,1.1)]; box(s*(30+66*math.cos(a)*1.05),-108+58*math.sin(a)*1.05,13,9,9,3,W_,P); i%2==0 and dot((s*(30+66*math.cos(a)*.95),-108+58*math.sin(a)*.95,4),.9,'#ffc470',P)
rloft(P,[(1.9,1.9,0,0,-108),(1.3,1.3,36,0,-108),(.1,.1,40,0,-108)],lin('#c99a80')); flood(P,[(-50,-90,3),(0,-95,3),(50,-90,3)],(0,-10,35),3.2e5,'#ffdca8',95); flood(P,[(-60,-20,55),(60,-20,55),(0,-22,58)],(0,40,95),1.7e5,'#ffe9c4',75); flood(P,[(-90,-60,40),(90,-60,40)],(0,40,112),3e5,'#fff0d8',34)
for i in range(13): beam((-52+i*8.7,-24,48),(-52+i*8.7,-24,53),1.9,W_,P)   # the saints along the roof
for a in [2*math.pi*i/20 for i in range(20)]: dot((25*math.cos(a),40+25*math.sin(a),77),.75,'#ffd890',P)
prism([(s_*(30*(1 if abs(math.cos(a))>.05 else 0)+0)+(30+60*abs(math.cos(a)))*(1 if math.cos(a)>0 else -1)*1.0,-108+52*math.sin(a)) for a in [2*math.pi*(i+.5)/40 for i in range(40)] for s_ in (0,)],-.4,.5,lin('#a89a84'),P)
for k in range(5): box(0,-36-2.4*k,0,100-3*k,2.4,3-.6*k,lin('#d8cdb8'),P)
for v in (-1,1): lathe([(6,0),(6,1.6),(1,1.8),(1,5),(3.4,5.6),(.5,6),(.4,9)],lin('#d8d0c0'),v*42,-108,14,P); lathe([(5.4,1.9),(.2,2)],lin('#7fd8ff'),v*42,-108,14,P,K); lamp('POINT',P@Vector((v*42,-108,8)),None,3e4,'#9fdcff',2)
def xmas(M,h,star='#ffe27a'):
    n=5
    for i in range(n): z=h*(.12+.17*i); k=h*.27*(1-i/n*.86); lathe([(k,z),(k*.45,z+h*.2),(.05,z+h*.25)],lin('#1f5a34'),0,0,12,M); [dot((k*1.02*math.cos(a+i*.4),k*1.02*math.sin(a+i*.4),z+.2),.8,PARTY[(j+i)%6],M) for j,a in enumerate([2*math.pi*j/(10-i) for j in range(10-i)])]
    beam((0,0,0),(0,0,h*.2),h*.05,lin('#5a3c28'),M); dot((0,0,h*1.02),1.7,star,M)
xmas(P@xf(17,-118,0),34); box(74,-52,0,46,56,38,lin('#cda878'),P); windows(74,-52,0,46,56,38,P,.8,fh=7,cw=5.5,cool=0,fill=(.4,.6)); rloft(P,[(24,29,38,74,-52),(18,22,43,74,-52)],TILE[0])
for i in range(200): a=rng.uniform(0,6.28); q=rng.random()**.5; speck(((30+58*q)*math.cos(a),-108+48*q*math.sin(a),rng.uniform(1.5,2.6)),rng.uniform(.4,.6),rng.choice(('#ffe2b8','#ffffff','#bcd8ff','#ff9ac0')),P)
# ---------- Castel Sant'Angelo and its bridge ----------
Q=xf(*T(268,-45),4,math.radians(-30)); box(0,0,0,86,86,12,lin('#b8946a'),Q); lathe([(32,12),(32,33),(33,34),(33,37),(30,37)],lin('#c29a6c'),n=40,M=Q); box(0,0,34,30,34,14,lin('#c8a880'),Q); windows(0,0,34,30,34,14,Q,1,fh=9,cw=7,cool=0); beam((0,0,48),(0,0,54),1.6,lin('#6a8a78'),Q); [dot((33.6*math.cos(q),33.6*math.sin(q),38),.8,'#ffc470',Q) for q in (2*math.pi*i/28 for i in range(28))]; flood(Q,[(-60,-60,3),(10,-75,3),(65,-45,3)],(0,0,22),3e5,'#ffb868',95)
a,b=Vector(T(165,-85)),Vector(T(268,-92)); d=b-a; bM=xf(*((a+b)/2),0,math.atan2(d.y,d.x)); ln=d.length; box(0,0,8,ln,11,2,W_,bM)
for i in range(5):
    x0=-ln/2+ln*i/5; box(x0+1.8,0,-3,3.6,11,11,W_,bM)
    for k in range(7): t_=(k+.5)/7; z=8*math.sqrt(max(0,1-(2*t_-1)**2)); box(x0+3.6+(ln/5-3.6)*t_,0,z*.86,(ln/5-3.6)/7,11,8.2-z*.86,W_,bM)
for i in range(9): [dot((-ln/2+ln*i/8,v*5.2,14),1,'#ffd08a',bM) for v in (-1,1)]
flood(bM,[(0,-45,2)],(0,0,6),5e4,'#ffd08a',120)
for i in range(5): [(rloft(bM,[(1,1,10,-ln/2+ln*(i+.5)/5,v*5),(.6,.6,13,-ln/2+ln*(i+.5)/5,v*5),(1.1,.5,15,-ln/2+ln*(i+.5)/5,v*5),(.2,.2,18,-ln/2+ln*(i+.5)/5,v*5)],W_)) for v in (-1,1)]
g=Clay(); g.limb([(0,0,0,1.5),(0,0,3,1.1),(0,0,5.2,1.2)],10); g.ell((0,0,7),.8); [g.rings([[(v*.4,.9,4),(v*5,1.6,2.4),(v*5,2,2.4),(v*.4,1.4,4)][::v],[(v*.4,.9,5.6),(v*4.6,1.6,8.4),(v*4.6,2,8.4),(v*.4,1.4,5.6)][::v]]) for v in (-1,1)]; g.limb([(1,0,5,.4),(2.4,-.6,7.4,.3)],8); g.fuse(Q@xf(0,0,47,0,1.7),lin('#c8a860'),.22,2,900)
flood(Q,[(-14,-24,40)],(0,0,55),6e4,'#fff0d0',50)
# ---------- Altar of the Fatherland and the Pantheon ----------
V=xf(*T(20,35),4,math.radians(-6)); w=lin('#ece8e0'); box(0,0,0,125,60,14,w,V); box(0,6,14,118,44,12,w,V); box(0,14,26,112,26,8,w,V); [beam((-52+i*6.9,2,34),(-52+i*6.9,2,54),2.4,w,V) for i in range(16)]; box(0,14,34,108,12,20,lin('#c9c0b0'),V); box(0,8,54,114,26,6,w,V)
for s in (-1,1): box(s*50,6,54,17,28,14,w,V); box(s*50,2,68,7,9,6,lin('#8a7a4a'),V)
rloft(V,[(5,3,26,0,-14),(4,2.4,36,0,-14)],w); box(0,-14,36,8,3,6,lin('#a88a4a'),V); flood(V,[(-50,-62,3),(0,-68,3),(50,-62,3)],(0,0,38),2.0e5,'#ffeccc',95)
for s,m_ in ((-1,1),(1,1)): # the bronze four-horse chariots
    for k in range(4): x=s*50-3+k*2; beam((x,-3,72),(x,-8,74),1.3,lin('#6a5a3a'),V); beam((x,-8,73.6),(x,-9.4,77),1,lin('#6a5a3a'),V); beam((x,-7.6,72),(x,-9,69),.6,lin('#6a5a3a'),V)
    beam((s*50,2,74),(s*50,2,81),1.4,lin('#6a5a3a'),V); [beam((s*50,2,80),(s*50+v*5,3,84),.8,lin('#6a5a3a'),V) for v in (-1,1)]
    [box(s*50,-9+0*k,58,0,0,0,w,V) for k in range(0)]
for i in range(16): dot((-52+i*6.9,4,35.5),.8,'#ffd08a',V)
for i,c in enumerate(('#1f9a4a','#f4f4f0','#d8303a')): flood(V,[(-36+36*i,8,35)],(-36+36*i,18,46),1.2e4,c,120)
for k in range(7): box(0,-31-2.2*k,0,46-2*k,2.2,12-1.6*k,w,V)
[ (beam((v*66,-34,0),(v*66,-34,22),.7,lin('#e8e8e8'),V)) for v in (-1,1)]
xmas(xf(*T(62,-62),4),30)
N=xf(*T(-10,-170),4,math.radians(6),1.15); lathe([(28,0),(28,30),(27,31),(26,31.6),(26,34),(24,34.4),(24,37),(21.6,37.6),(17,41),(11,43.4),(4.4,44.6)],lin('#c2a888'),0,18,36,N); box(0,-16,18,34,16,3,W_,N); L.add(ap(N,[(-18,-25,21),(18,-25,21),(0,-25,29),(-18,-6,21),(18,-6,21),(0,-6,29)]),[(0,1,2),(1,4,5,2),(3,0,2,5)],W_); [beam((-15+i*4.3,-23,0),(-15+i*4.3,-23,18),1.7,W_,N) for i in range(8)]; box(0,-8,0,30,3,18,lin('#ffb868'),N,b=W); flood(N,[(-30,-55,2),(30,-55,2)],(0,0,18),1.3e5,'#ffcf96',95)
# ---------- Spanish Steps and Trinita dei Monti ----------
def steps(x,y,rot,k):
    M=xf(*T(x,y),4,math.radians(rot),k); c=lin('#e0cda8'); box(0,14,0,58,30,20,lin('#b89a70'),M)
    for i in range(12): f=i/12; wd=22+10*abs(math.sin(f*6.3))+(6 if i<3 else 0); box(0,-26+i*3.4-0,0,wd,3.5,1.6*(i+1),c,M)
    for i in range(4): [dot((v*(13+i%2*4),-24+i*10,3+4.8*i),.75,'#ffc878',M) for v in (-1,1)]
    box(0,24,20,30,26,24,lin('#ead9b8'),M); [(box(v*11,12,20,8,8,34,lin('#ead9b8'),M),W.add(ap(M,[(v*11-1.6,7.6,45),(v*11+1.6,7.6,45),(v*11+1.6,7.6,51),(v*11-1.6,7.6,51)]),[(0,1,2,3)],lin('#ffb45a')),dome(M,v*11,12,54,3.8,lin('#8fa0aa'),12)) for v in (-1,1)]; L.add(ap(M,[(-7,10.6,44),(7,10.6,44),(0,10.6,49)]),[(0,1,2)],c); W.add(ap(M,[(-2,10.8,20),(2,10.8,20),(2,10.8,28),(-2,10.8,28)]),[(0,1,2,3)],lin('#ffb45a')); lathe([(1.7,30),(.1,34)],lin('#ffcf80'),0,10.6,10,M,K)
    rloft(M,[(1.3,1.3,20,0,3),(.9,.9,36,0,3),(.1,.1,39,0,3)],lin('#c99a80')); [(box(v*27,-6,0,20,30,24,lin(q),M),windows(v*27,-6,0,20,30,24,M,.8,fh=6,cw=4.6,cool=0,fill=(.4,.6)),rloft(M,[(10.6,15.6,24,v*27,-6),(6,.6,28,v*27,-6)],TILE[1])) for v,q in ((-1,'#d8a070'),(1,'#dba878'))]
    for i in range(46): q=rng.randrange(12); speck((rng.uniform(-10,10),-26+q*3.4,1.6*(q+1)+1.6),.5,rng.choice(('#ffe2b8','#ffffff','#bcd8ff','#ff9ac0')),M)
    flood(M,[(-14,-50,3),(14,-50,3)],(0,10,26),1.2e5*k*k,'#ffd49a',85)
steps(-385,-118,-14,1.15)
# ---------- Trevi fountain ----------
M=xf(*T(112,-172),4,math.radians(10),1.3); c=lin('#ece2ce'); box(0,0,0,42,9,22,c,M); box(0,-1,22,43,11,2,c,M); box(0,-1.5,24,18,9,5,c,M); [beam((x,-5.6,3),(x,-5.6,21),1.7,c,M) for x in (-19,-12,-6,6,12,19)]; windows(0,0,3,42,9,18,M,1,fh=8,cw=6,cool=0,fill=(.35,.6)); W.add(ap(M,[(-3.6*math.cos(a),-4.9,12+3.6*math.sin(a)) for a in [math.pi*i/8 for i in range(9)][::-1]]+[(3.6,-4.9,3),(-3.6,-4.9,3)][::-1]),[tuple(range(11))],lin('#c88a4a')); lathe([(1.2,3),(1,7),(.6,9),(.01,10.4)],c,0,-7,8,M)
for i in range(16): x=rng.uniform(-15,15); box(x,-9-rng.uniform(0,4),0,rng.uniform(2,5),3,rng.uniform(1.5,5)*(1-abs(x)/24),lin('#d8cbb2'),M)
prism([(-20,-7),(-17,-19),(0,-23),(17,-19),(20,-7)],0,1.6,c,M); prism([(-18.6,-8),(-16,-18),(0,-21.6),(16,-18),(18.6,-8)],1.6,1.9,lin('#2f9fc0'),M,K); lamp('AREA',M@Vector((0,-17,5)),M@Vector((0,0,10)),1.6e4,'#6fd0ff',14); flood(M,[(-20,-30,2),(20,-30,2)],(0,0,17),4.5e4,'#ffcf90',90)
# ---------- Arch of Constantine and the Forum ----------
def arco(M,c):
    archwall(M,25.7,15,7.4,6.5,7,3.2,c); [archwall(M@xf(v*8.6,-.1,0),7,11,7.6,3.4,4.4,1.7,c) for v in (-1,1)]; box(0,0,15,26.5,8.4,1,c,M); box(0,0,16,25,7.2,5,c,M); [beam((x,-4.6,0),(x,-4.6,14),1.1,lin('#e6cca0'),M) for x in (-12,-5,5,12)]; lamp('POINT',M@Vector((0,0,5)),None,2.4e4,'#ffb45a',2); flood(M,[(-16,-24,1),(16,-24,1)],(0,0,10),5e4,'#ffd49a',90)
arco(xf(*T(-87,-232),4,math.radians(10),1.35),lin('#dcc7a0'))
M=xf(*T(118,-70),4,math.radians(-16),1.25); st=lin('#d8c6a4'); box(0,0,0,30,22,5,st,M); [beam((-12+i*4.8,-9,5),(-12+i*4.8,-9,17),1.5,st,M) for i in range(6)]; [beam((x,-3,5),(x,-3,17),1.5,st,M) for x in (-12,12)]; box(0,-9,17,27,2.6,3,st,M); [beam((26+i*4.6,6,0),(26+i*4.6,6,15),1.5,st,M) for i in range(3)]; box(30.6,6,15,12,2.2,2.4,st,M)
for i in range(12): box(rng.uniform(-30,44),rng.uniform(-22,-14),0,rng.uniform(2,6),rng.uniform(2,4),rng.uniform(1,4),st,M)
flood(M,[(-14,-28,1),(20,-28,1)],(4,0,10),6e4,'#ffbf74',95)
lathe([(3.4,4),(3.4,8),(2,9),(1.9,38),(2.8,39),(2.8,40),(1.2,41),(.7,46)],st,*T(100,18),14); flood(xf(*T(100,18),4),[(0,-22,1)],(0,0,26),6e4,'#ffd9a0',60)
# ---------- the many domes ----------
def chiesa(x,y,rot,k,c='#dcc09a',d='#8fa0aa',tower_=True):
    M=xf(*T(x,y),4,math.radians(rot),k); q=lin(c); box(0,14,0,18,40,19,q,M); rloft(M,[(9.6,20.6,19,0,14),(.6,20.6,25,0,14)],TILE[0]); box(0,20,0,34,14,19,q,M); box(0,-6.4,0,22,2,23,q,M); L.add(ap(M,[(-11,-7.4,23),(11,-7.4,23),(0,-7.4,29)]),[(0,1,2)],q); [beam((v,-7.8,0),(v,-7.8,22),1.3,lin('#efe0c2'),M) for v in (-9.5,-4,4,9.5)]; W.add(ap(M,[(-2,-7.7,0),(2,-7.7,0),(2,-7.7,8),(-2,-7.7,8)]),[(0,1,2,3)],lin('#ffb45a')); cup(0,20,19,8,32,lin(d),M)
    if tower_: box(-14,2,0,5.5,5.5,36,lin('#b8744c'),M); windows(-14,2,24,5.5,5.5,12,M,2,fh=6,cw=3,cool=0,fill=(.5,.6)); rloft(M,[(3.2,3.2,36,-14,2),(.1,.1,42,-14,2)],TILE[2])
    flood(M,[(-12,-30,2),(12,-30,2)],(0,0,22),5.5e4*k*k,'#ffd6a0',90)
CH=((-345,40,-8,1.15),(-90,120,5,1.1),(110,190,4,1.1),(-230,170,0,1.2),(-440,60,-14,1.0),(262,120,10,.95),(-20,260,0,1.2),(-330,270,0,1.1)); [chiesa(x,y,a,k) for x,y,a,k in CH]
# ---------- the rest ----------
def casa(x,y,w,d,h,rot,lit,cool): M=xf(x,y,4,rot); box(0,0,0,w,d,h,rng.choice((lin('#d8a878'),lin('#cf9a6a'),lin('#e0c49a'),lin('#c98a62'))),M); windows(0,0,0,w,d,h,M,.62,fh=5.2,cw=4.8,cool=.02,fill=(.4,.6)); rloft(M,[(w*.53,d*.53,h),(w*.3,.6,h+4)],rng.choice(TILE))
iP=P.inverted()
def okP(x,y,r_): q=iP@Vector((x,y,4)); return not(abs(q.x)<66+r_ and -46<q.y<116) and not((q.x/(108+r_))**2+((q.y+108)/(72+r_))**2<1) and not(48-r_<q.x<100+r_ and -84-r_<q.y<-22+r_)
t=Town(*[(*T(x,y+10),32) for x,y,*_ in CH],(*T(-385,-108),52),(*T(112,-178),34),(*T(-87,-232),20),(*T(122,-72),42),(*T(100,18),8),(*T(62,-62),16),(CX,CY,108),(*T(268,-45),56),(*T(20,35),76),(*T(-10,-160),46)); tst=clear((CX,CY,90),(*T(355,0),92),(*T(20,35),50),(*T(-10,-170),34),(*T(268,-45),40))
road(t,[(302,-119),(284,-185)],12,14); road(t,[(20,-60),(-10,-120)],11,16); road(t,[(-10,90),(-30,210),(-10,420)],10,20); road(t,[(-300,10),(-160,70),(-10,90),(110,110)],9,20)
t.fill(main,3000,lambda x,y:rng.uniform(14,24)+max(0,y)*.02,(15,27),7,tst,make=casa,pad=.56); t.fill(vat,1800,lambda x,y:rng.uniform(13,20),(14,24),-14,lambda x,y,r_:okP(x,y,r_) and (iP@Vector((x,y,4))).y<30,make=casa,pad=.56)
def pine(x,y,h): beam((x,y,4),(x,y,4+h*.75),.9,lin('#5a4430')); lathe([(.01,4+h*.68),(h*.42,4+h*.74),(h*.46,4+h*.84),(h*.25,4+h*.96),(.01,4+h)],lin('#34502f'),x,y,10)
glow(t,main,120,6e3,'#ffac58',12,27); glow(t,vat,34,6e3,'#ffac58',12,27,lambda x,y,r_:okP(x,y,4)); crowd(main,190,16); crowd(vat,60,16)
for i in range(26):
    a=rng.uniform(0,6.28); q=P@Vector((rng.uniform(-95,95),rng.uniform(20,150),0)); okP(q.x,q.y,6) and inside(vat,q.x,q.y) and (lathe([(.6,4),(2.4,9),(2.2,16),(.01,27)],lin('#25432b'),q.x,q.y,8))
for i in range(700):
    x,y=rng.uniform(-530,530)*U,rng.uniform(-260,500)*U
    if (t.free(main,x,y,5) or t.free(vat,x,y,5,okP)): t.p.append((x,y,5)); pine(x,y,rng.uniform(12,20))
ship(200,-300,30,30,'#7a2a20','#ffe0b0'); partyboat(60,-330,8,44,'#f0e6d8',('#3fd87a','#f8f8f0','#ff4a4a')); ship(-120,-350,-6,30,'#1f5a44','#ffe9c0')
finish('rome',(-20,-700,130),(20,-20,65),36)
