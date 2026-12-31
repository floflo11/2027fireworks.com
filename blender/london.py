import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
U=begin(440)
GOTH=lin('#cdaa6c'); STONE=lin('#d8d0bf'); SLATE=lin('#4d565e'); BLUE=lin('#6fa3c4')
north=ground([(-540,-20),(-450,-175),(-300,-205),(-120,-212),(-20,-205),(60,-222),(190,-190),(215,-110),(170,-20),(200,70),(330,190),(420,330),(100,560),(-400,420)],top='#3b453c')
south=ground([(420,-150),(480,-190),(560,0),(500,190),(425,90),(405,-30)],top='#3b453c')
def clock(M,z,off,r):
    for d in range(4):
        F=M@Matrix.Rotation(d*math.pi/2,4,'Z')@Matrix.Translation((0,-off,z))@Matrix.Rotation(math.pi/2,4,'X')
        lathe([(r*1.13,0),(r*1.13,.25),(r,.3)],lin('#d6a45c'),n=24,M=F); K.add(ap(F,[(r*math.cos(2*math.pi*i/24),r*math.sin(2*math.pi*i/24),.4) for i in range(24)]),[tuple(range(24))],tuple(v*.62 for v in lin('#fff3d0')))
        beam((0,0,.8),(0,r*.86,.8),.55,lin('#141414'),F); beam((0,0,.8),(-r*.12,r*.6,.8),.8,lin('#141414'),F)   # two minutes to midnight
def pinn(x,y,z,h,M,w=1.3): rloft(M,[(w,w,z,x,y),(w,w,z+h*.4,x,y),(.1,.1,z+h,x,y)],GOTH)
# ---------- Elizabeth Tower, 96 m ----------
X,Y=T(-62,-165); E=xf(X,Y,4,math.radians(9))
box(0,0,0,12.4,12.4,50,GOTH,E)
for d in range(4):
    R=E@Matrix.Rotation(d*math.pi/2,4,'Z')
    for i in range(7): x=-5.4+i*1.8; beam((x,-6.4,3),(x,-6.4,49),.5,lin('#e2c48a'),R)
    for z in (12,24,36): 
        for i in range(6): x=-4.5+i*1.8; W.add(ap(R,[(x-.45,-6.5,z),(x+.45,-6.5,z),(x+.45,-6.5,z+6),(x-.45,-6.5,z+6)]),[(0,1,2,3)],lin('#ffbf66'))
rloft(E,[(6.2,6.2,50),(7.3,7.3,52),(7.3,7.3,62.5),(7.7,7.7,63.5),(6.6,6.6,65)],GOTH); clock(E,57.2,7.35,3.9)
box(0,0,65,11.6,11.6,6.5,GOTH,E); windows(0,0,64,11.6,11.6,9,E,3,fh=7,cw=1.9,cool=0,fill=(.6,.7))
rloft(E,[(6.4,6.4,71.5),(3.9,3.9,79)],SLATE); box(0,0,79,6.6,6.6,3.6,GOTH,E); windows(0,0,77.5,6.6,6.6,6,E,3,fh=5,cw=1.6,cool=0,fill=(.6,.6)); rloft(E,[(3.8,3.8,82.6),(.9,.9,91),(.1,.1,96)],SLATE); dot((0,0,96.6),.7,'#fff2cf',E)
for sx in (-1,1):
    for sy in (-1,1): pinn(sx*7,sy*7,63,10,E,.8)
flood(E,ring(46,3,4,0),(0,0,46),3.0e5,'#ffc766',85,3)
# ---------- Palace of Westminster, 265 m of riverfront ----------
P=xf(*T(-232,-160),4,math.radians(3)); PL=250
box(0,0,0,PL,34,21,GOTH,P); rloft(P,[(PL/2,17,21),(PL/2-3,3,29)],SLATE)
for i in range(51):
    x=-PL/2+i*PL/50; box(x,-17.4,0,1.5,1.6,23,lin('#dfc084'),P); pinn(x,-17.4,22,6,P,.7)
    if i<50:
        for z in (4,12): W.add(ap(P,[(x+1.5,-17.3,z),(x+3.6,-17.3,z),(x+3.6,-17.3,z+5.4),(x+1.5,-17.3,z+5.4)]),[(0,1,2,3)],tuple(v*rng.uniform(.4,1) for v in lin('#ffb85c')))
for x in (-85,-30,30,85): box(x,-14,0,11,12,31,GOTH,P); [pinn(x+a*5,-14+b*5.5,30,9,P,.9) for a in (-1,1) for b in (-1,1)]
box(0,10,20,13,13,38,GOTH,P); rloft(P,[(6.5,6.5,58,0,10),(.3,.3,91,0,10)],SLATE)   # Central Tower
box(-PL/2+4,6,0,22,22,80,GOTH,P); windows(-PL/2+4,6,8,22,22,68,P,1.1,fh=22,cw=6,cool=0,fill=(.35,.7)); [pinn(-PL/2+4+a*11,6+b*11,70,28,P,1.9) for a in (-1,1) for b in (-1,1)]; beam((-PL/2+4,6,80),(-PL/2+4,6,104),.7,SLATE,P)
for i in range(9): x=-110+i*27; lamp('SPOT',P@Vector((x,-52,-1)),P@Vector((x,-10,16)),1.7e5,'#ffc25a',3,95)
flood(P,[(-160,-40,2),(-PL/2+4,-50,2)],(-PL/2+4,0,55),3e5,'#ffc25a',70)
# ---------- London Eye, 135 m ----------
Q=xf(*T(118,-178),4,math.radians(-16)); r0,hz=60,72
for rr,y in ((r0,-2.4),(r0,2.4),(r0-5,0)):
    for i in range(64): f=lambda k:(rr*math.cos(2*math.pi*k/64),y,hz+rr*math.sin(2*math.pi*k/64)); beam(f(i),f(i+1),1.0,lin('#f2f4f7'),Q)
for i in range(64): a=2*math.pi*i/64; b=2*math.pi*(i+1)/64; beam((r0*math.cos(a),0,hz+r0*math.sin(a)),(r0*math.cos(b),0,hz+r0*math.sin(b)),1.1,lin('#ff3d74'),Q,b=K)
for i in range(32):
    a=2*math.pi*i/32; beam((0,-3 if i%2 else 3,hz),((r0-5)*math.cos(a),0,hz+(r0-5)*math.sin(a)),.32,lin('#c8ced6'),Q)
    c,s=math.cos(a+.05),math.sin(a+.05); cx,cz=(r0+4)*c,hz+(r0+4)*s
    lathe([(.01,-3.4),(1.6,-2.6),(2.1,0),(1.6,2.6),(.01,3.4)],lin('#dfe7ee'),n=8,M=Q@Matrix.Translation((cx,0,cz))@Matrix.Rotation(math.pi/2,4,'Y')); lathe([(2.2,-1),(2.2,1)],tuple(v*.7 for v in lin('#ffd9ea')),n=8,M=Q@Matrix.Translation((cx,0,cz))@Matrix.Rotation(math.pi/2,4,'Y'),b=K)
beam((0,-6,hz),(0,13,hz),4,STONE,Q)
for s in (-1,1): beam((s*25,28,0),(0,10,hz),3,lin('#e9edf2'),Q)
beam((0,64,2),(0,12,hz),.6,STONE,Q); flood(Q,[(-50,-60,2),(50,-60,2)],(0,0,hz),6e5,'#ff9dbd',85); box(0,40,0,120,24,24,STONE,Q); windows(0,40,0,120,24,24,Q,.8,fh=6,cw=5,cool=.05,fill=(.45,.6))
# ---------- Tower Bridge, 65 m towers, 61 m apart ----------
B=xf(*T(312,-70),0,math.radians(4)); 
box(0,0,7,250,18,2.2,lin('#5a6470'),B)
for s in (-1,1):
    x=s*38; prism([(x-12,-17),(x,-24),(x+12,-17),(x+12,17),(x,24),(x-12,17)],-3,6,STONE,B); 
    for d in (-1,1): box(x+0,d*7.2,6,17,5.6,14,STONE,B)
    box(x,0,18,17,20,27,STONE,B); windows(x,0,18,17,20,27,B,1.4,fh=9,cw=4,cool=0,fill=(.36,.62)); rloft(B,[(8.5,10,45,x,0),(3,3.6,57,x,0),(.2,.2,65,x,0)],SLATE)
    for a in (-1,1):
        for b in (-1,1): lathe([(2.1,6),(2.1,49),(2.6,50),(.1,61)],STONE,x+a*8.5,b*10,8,B)
    for b in (-1,1):
        p=None
        for i in range(13): t=i/12; q=(x+s*(8+79*t),b*8.4,9+34*(1-t)**2.1); p and beam(p,q,1.7,BLUE,B); beam(q,(q[0],q[1],9),.5,BLUE,B); i%2==0 and dot((q[0],q[1],q[2]+1.5),.6,'#bfe4ff',B); p=q
    box(s*125,0,-2,12,20,24,STONE,B); flood(B,[(x,-62,2),(x,62,2),(x+s*50,-55,2)],(x,0,34),2.6e5,'#e8f0ff',80)
for b in (-1,1): 
    box(0,b*6,40,60,3.4,4.6,BLUE,B); beam((-30,b*8,41),(30,b*8,41),1,lin('#8fd0ff'),B,b=K)
for i in range(18):
    for v in (-1,1): dot((-119+i*14,v*8.8,12.5),.9,'#ffd08a',B)
for x,v in ((-95,-4),(12,4),(80,-4)): box(x,v,9.2,9,2.6,4.4,lin('#c8201c'),B); windows(x,v,8,9,2.6,6,B,3,fh=2.4,cw=2,cool=0,fill=(.7,.5))
# ---------- St Paul's, 111 m ----------
S=xf(*T(-150,30),4,math.radians(-14)); WP=lin('#ded8c8')
box(0,0,0,150,36,28,WP,S); box(8,0,0,34,74,28,WP,S); windows(0,0,2,150,36,24,S,.8,fh=12,cw=8,cool=0,fill=(.35,.6)); rloft(S,[(75,18,28),(73,2,36)],SLATE)
lathe([(19,28),(19,38),(21,38),(21,54),(17.5,55),(17.5,62)],WP,8,0,28,S); lathe([(17,62),(16.4,70),(13.5,79),(8.5,86),(3.4,89.5)],lin('#8b98a0'),8,0,28,S); lathe([(3.4,89),(3.4,99),(2,101),(1.4,105),(.1,111)],lin('#d6a45c'),8,0,12,S)
for i in range(24): a=2*math.pi*i/24; beam((8+20.6*math.cos(a),20.6*math.sin(a),38),(8+20.6*math.cos(a),20.6*math.sin(a),53),1.2,lin('#efe9da'),S)
for s in (-1,1): box(-70,s*17,0,11,11,44,WP,S); lathe([(5,44),(5,52),(3.4,58),(.2,66)],WP,-70,s*17,10,S)
flood(S,ring(75,30,6),(8,0,66),3.6e5,'#e6ecff',75)
# ---------- the City cluster and the Shard ----------
GX,GY=T(35,180); ge=lambda z:[(28*math.sin(math.pi*(.27+.70*z/180))**.62*math.cos(a+z*.012),28*math.sin(math.pi*(.27+.70*z/180))**.62*math.sin(a+z*.012)) for a in (2*math.pi*i/18 for i in range(18))]
G=xf(GX,GY,4); skin(G,ge,0,176,26,lin('#6d8a8a'),.75,.5,gap=(.12,.18))
for k in range(6):
    p=None
    for i in range(27): z=176*i/26; q_=ge(z)[0]; rr=math.hypot(*q_)+.5; a=k*math.pi/3+z*.021; q=(rr*math.cos(a),rr*math.sin(a),z); p and beam(p,q,1.1,lin('#9fe0d0'),G,b=K); p=q
SX,SY=T(245,140); sh=lambda z:(lambda k:[(29*k,-7*k),(22*k,-24*k),(4*k,-27*k),(-20*k,-22*k),(-28*k,-3*k),(-22*k,20*k),(0,26*k),(23*k,18*k)][::-1])(1-.94*z/306)
H=xf(SX,SY,4); sh3=lambda z:(lambda P:[tuple(P[i][k]+(P[(i+1)%8][k]-P[i][k])*j/4 for k in (0,1)) for i in range(8) for j in range(4)])(sh(z)); skin(H,sh3,0,262,40,lin('#8397ad'),.75,.6,gap=(.06,.2))
for i in range(8): a=sh(262)[i]; b=sh(306)[i]; beam((*a,262),(*b,(306,298,309,300,306,296,304,300)[i]),1.5,lin('#d8ecff'),H,b=K)
for i in (0,3,6): 
    for z in range(0,262,12): beam((*[v*1.02 for v in sh(z)[i]],z),(*[v*1.02 for v in sh(z+12)[i]],z+12),.9,lin('#bcd8ff'),H,b=K)
CX,CY=T(-25,235); C=xf(CX,CY,4,.1); skin(C,lambda z:[(-24,-26+50*z/225),(-8,-26+50*z/225),(8,-26+50*z/225),(24,-26+50*z/225),(24,26),(8,26),(-8,26),(-24,26)],0,222,26,lin('#6b7a90'),.6,.6,gap=(.08,.2))
WX,WY=T(100,120); WT=xf(WX,WY,4,-.15); skin(WT,lambda z:(lambda k:[(-20*k,-14*k),(-7*k,-17*k),(7*k,-17*k),(20*k,-14*k),(21*k,14*k),(7*k,17*k),(-7*k,17*k),(-21*k,14*k)])(.92+.42*(z/160)**1.6),0,156,19,lin('#7e8898'),.6,.35,gap=(.1,.2))
BX,BY=T(75,245); BT=xf(BX,BY,4); skin(BT,lambda z:[(24*math.cos(a),21*math.sin(a)) for a in (2*math.pi*i/12 for i in range(12))],0,278,32,lin('#66768e'),.55,.6,gap=(.1,.22)); lathe([(24.5,272),(24.5,276)],lin('#cfe4ff'),n=12,M=BT,b=K)
# ---------- brick and stone ----------
def terrace(x,y,w,d,h,rot,lit,cool):
    if h>34: return high(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,4,rot); c=rng.choice((lin('#a8705a'),lin('#c4b69a'),lin('#8f5f4c'),lin('#b9ab92'))); box(0,0,0,w,d,h,c,M); windows(0,0,0,w,d,h,M,.6,fh=5.2,cw=4.4,cool=.04,fill=(.42,.6)); rloft(M,[(w/2,d/2,h),(w/2,.4,h+5)],SLATE)
    for s in (-1,1): box(s*w*.38,0,h+2,2.4,1.6,5.4,c,M)
t=Town((X,Y,16*U),*[(*T(-232+k*52,-160),34*U) for k in range(-3,4)],(*T(118,-178),48*U),(*T(128,-140),62*U),(*T(-150,30),92*U),(GX,GY,34*U),(SX,SY,36*U),(CX,CY,38*U),(WX,WY,34*U),(BX,BY,32*U))
near=lambda x,y,r:not(abs(x-T(118))<78*U and y<T(-120)) and (lambda q:not(abs(q.x)<134 and abs(q.y)<14+r))(B.inverted()@Vector((x,y,0)))
t.fill(north,2400,lambda x,y:rng.uniform(13,26)+(62 if math.hypot(x-50,y-200)<130 and rng.random()<.6 else 0)*rng.uniform(.6,1.6),(17,33),4,near,make=terrace,cool=.1,pad=.56)
t.fill(south,500,lambda x,y:rng.uniform(13,24),(17,28),-8,near,make=terrace,pad=.56); t.trees(north,1100,(7,13),test=near); t.trees(south,120,(7,12),test=near)
for x in (-330,-190,-10,40): box(*T(x,-200),4.3,9,2.6,4.4,lin('#c8201c')); windows(*T(x,-200),3,9,2.6,6,lit=3,fh=2.4,cw=2,cool=0,fill=(.7,.5))
ship(60,-300,8,32,'#23466b'); ship(-180,-320,176,36,'#7a2f22'); ship(300,-250,20,30); ship(310,60,95,26); ship(-40,-420,-6,30,'#e8e4da','#ffffff')
finish('london',(60,-610,85),(10,-120,75),36)
