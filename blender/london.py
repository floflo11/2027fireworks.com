import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from detail_west import *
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
flood(S,ring(75,30,6),(8,0,66),1.7e5,'#e9ecff',75); flood(S,[(-40,-70,2),(10,-80,2),(60,-70,2)],(0,0,18),2.2e5,'#ffd9a0',95)
for i in range(18): beam((-70+i*8.4,-18.6,1),(-70+i*8.4,-18.6,26),1.3,lin('#efe9da'),S)
box(0,-18.6,27,152,2.4,2.4,lin('#efe9da'),S); box(8,-37.6,0,30,3,30,WP,S); L.add(ap(S,[(-8,-39.4,30),(24,-39.4,30),(8,-39.4,40)]),[(0,1,2)],WP); [beam((-5+i*5.2,-40,0),(-5+i*5.2,-40,29),1.7,lin('#efe9da'),S) for i in range(6)]
for a in [2*math.pi*i/24 for i in range(24)]: dot((8+18*math.cos(a),18*math.sin(a),59),.6,'#ffd890',S)
beam((8,0,108),(8,0,116),.8,lin('#ffc445'),S); beam((5.8,0,113),(10.2,0,113),.8,lin('#ffc445'),S)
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
beam((0,28,0),(0,28,229),5,lin('#e8c83a'),C); [beam((-24+48*i,-26+50*z0/225-.6,z0),(-24+48*(1-i),-26+50*z1/225-.6,z1),1.2,lin('#dfe6f0'),C) for z0,z1 in ((0,56),(56,112),(112,168),(168,222)) for i in (0,1)]
for i in range(9): a=lambda q:(-24+q*5.25,-15+3*abs(q-4)/4); beam((*a(i),157),(*a(i),165+3*math.sin(math.pi*i/8)),1,lin('#dfe9ff'),WT); i<8 and beam((*a(i),165+3*math.sin(math.pi*i/8)),(*a(i+1),165+3*math.sin(math.pi*(i+1)/8)),1.2,lin('#ffd9a0'),WT,b=K)
skin(xf(*T(-85,190),4,.2),lambda z:[(17*(1-.5*max(0,z-120)/80)*math.cos(a),17*(1-.5*max(0,z-120)/80)*math.sin(a)) for a in [2*math.pi*i/14 for i in range(14)]],0,200,27,lin('#5a6a80'),.7,.6,gap=(.1,.2)); dot((*T(-85,190),206),1.5,'#ff3322')
glass(*T(150,235),30,30,190,.4,'#54606e',.5,.7,'#bcd8ff',.8,.4); glass(*T(-55,140),24,24,128,-.2,'#6a6f7c',.3,.7,'#ffd9a0')
# ---------- the O2 dome and its yellow masts ----------
O=xf(*T(462,-20),4); lathe([(48,0),(47,4),(38,11),(22,16),(.01,18)],lin('#f0f0ee'),0,0,36,O)
for i in range(12): a=2*math.pi*i/12; c,q=math.cos(a),math.sin(a); beam((26*c,26*q,8),(33*c,33*q,34),1.5,lin('#f2b01e'),O); beam((33*c,33*q,34),(48*c,48*q,3),.4,lin('#dddddd'),O); dot((33*c,33*q,35),1,'#ff5a4a',O)
flood(O,ring(80,16,6),(0,0,8),1.3e5,'#c8a0ff',90)
# ---------- Nelson's Column, the National Gallery and Buckingham's gilded Victoria stand behind Westminster ----------
J=xf(*T(-372,-70),4,.1); box(0,24,0,96,18,17,lin('#d8ccb0'),J); windows(0,24,0,96,18,17,J,.8,fh=12,cw=6,cool=0,fill=(.4,.6)); [beam((-13+i*3.8,13,0),(-13+i*3.8,13,16),1.4,lin('#efe6d0'),J) for i in range(8)]; L.add(ap(J,[(-16,13,17),(16,13,17),(0,13,24)]),[(0,1,2)],STONE); lathe([(6,24),(5.6,30),(3,34),(.1,38)],lin('#8b98a0'),0,24,14,J)
rloft(J,[(4,4,0),(3.4,3.4,8),(2,2,9)],STONE); lathe([(1.7,8),(1.5,46),(2.6,47),(2.6,49),(1.2,50),(.9,55),(.1,56)],STONE,0,0,12,J); flood(J,[(-22,-24,2),(22,-24,2)],(0,0,30),1.5e5,'#ffe2b0',75)
for v in (-1,1): lathe([(5,0),(5,1.2),(.6,1.4),(.3,5)],lin('#c8c0b0'),v*15,-2,14,J); lathe([(4.4,1.3),(.2,1.6)],lin('#7fd0ff'),v*15,-2,14,J,K)
W2=xf(*T(-330,-15),4,-.05); box(0,0,0,150,26,34,lin('#d8d0bf'),W2); windows(0,0,0,150,26,34,W2,.8,fh=8,cw=6,cool=.05,fill=(.42,.6)); rloft(W2,[(75,13,34),(70,6,40)],SLATE)
# ---------- Westminster Abbey ----------
A_=xf(*T(-125,-88),4,math.radians(4)); q_=lin('#d9cdb2'); box(10,0,0,90,20,30,q_,A_); rloft(A_,[(45,10,30,10,0),(44,.6,38,10,0)],SLATE); [(box(-38,v*7.4,0,10,9,66,q_,A_),[box(-38+a*4.4,v*7.4+b*4,66,1.6,1.6,7,q_,A_,.2) for a in (-1,1) for b in (-1,1)],windows(-38,v*7.4,20,10,9,40,A_,1.2,fh=18,cw=5,cool=0,fill=(.4,.7))) for v in (-1,1)]
windows(10,0,2,90,20,28,A_,1.2,fh=24,cw=7,cool=0,fill=(.4,.75)); [beam((-28+i*9,-10,28),(-28+i*9,-17,4),1.5,q_,A_) for i in range(9)]; flood(A_,[(-50,-34,2),(20,-40,2)],(-10,0,34),1.3e5,'#ffe0b0',90)
# ---------- Tower of London ----------
K_=xf(*T(196,-52),4,.15); wc=lin('#d6cbb2'); box(0,0,0,30,30,24,wc,K_); [box(-14+i*4,-14.6,24,2,1,1.8,wc,K_) for i in range(8)]; windows(0,0,2,30,30,22,K_,.9,fh=9,cw=6,cool=0,fill=(.3,.6)); [(lathe([(3.3,0),(3.3,30)],wc,a*15,b*15,10,K_),lathe([(3.5,30),(2.6,33),(.1,36)],SLATE,a*15,b*15,10,K_)) for a in (-1,1) for b in (-1,1)]
for i in range(8):
    p,q=[(32*(1 if c>0 else -1)*min(1,abs(c)*1.42),32*(1 if d>0 else -1)*min(1,abs(d)*1.42)) for c,d in ((math.cos(a),math.sin(a)) for a in (2*math.pi*i/8+.785,2*math.pi*(i+1)/8+.785))]; beam((*p,3.5),(*q,3.5),2.4,wc,K_,7); lathe([(3,0),(3,11),(3.4,11),(3.4,13)],wc,*p,10,K_)
flood(K_,[(-24,-26,2),(24,-26,2)],(0,0,16),7e4,'#ffe0b0',95)
# ---------- brick and stone ----------
def terrace(x,y,w,d,h,rot,lit,cool):
    if h>34: return high(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,4,rot); c=rng.choice((lin('#a8705a'),lin('#c4b69a'),lin('#8f5f4c'),lin('#b9ab92'))); box(0,0,0,w,d,h,c,M); windows(0,0,0,w,d,h,M,.6,fh=5.2,cw=4.4,cool=.04,fill=(.42,.6)); rloft(M,[(w/2,d/2,h),(w/2,.4,h+5)],SLATE)
    for s in (-1,1): box(s*w*.38,0,h+2,2.4,1.6,5.4,c,M)
t=Town((*T(-85,190),20),(*T(150,235),22),(*T(-55,140),18),(*T(462,-20),52),(*T(-372,-50),52),*[(*T(-330+k*34,-15),22) for k in (-2,-1,0,1,2)],*[(*T(-125+k*26,-88),20) for k in (-2,-1,0,1,2)],(*T(196,-52),40),(X,Y,16*U),*[(*T(-232+k*52,-160),34*U) for k in range(-3,4)],(*T(118,-178),48*U),(*T(128,-140),62*U),(*T(-150,30),92*U),(GX,GY,34*U),(SX,SY,36*U),(CX,CY,38*U),(WX,WY,34*U),(BX,BY,32*U))
near=lambda x,y,r:not(abs(x-T(118))<78*U and y<T(-120)) and (lambda q:not(abs(q.x)<134 and abs(q.y)<14+r))(B.inverted()@Vector((x,y,0)))
road(t,[(-440,-110),(-300,-105),(-200,-60),(-80,-40),(60,-40),(150,20)],10,18); road(t,[(-80,-40),(0,90),(30,110)],9,18); road(t,[(-60,-125),(-80,-40)],9,16)
t.fill(north,2400,lambda x,y:rng.uniform(13,26)+(62 if math.hypot(x-50,y-200)<130 and rng.random()<.6 else 0)*rng.uniform(.6,1.6),(17,33),4,near,make=terrace,cool=.1,pad=.56)
t.fill(south,500,lambda x,y:rng.uniform(13,24),(17,28),-8,near,make=terrace,pad=.56); glow(t,north,120,5.5e3,'#ffac58',12,28,near); glow(t,south,16,5.5e3,'#ffac58',12,28,near); crowd(north,260,14); crowd(south,40,14); t.trees(north,900,(7,13),test=near); t.trees(south,120,(7,12),test=near)
for x in (-330,-190,-10,40): box(*T(x,-200),4.3,9,2.6,4.4,lin('#c8201c')); windows(*T(x,-200),3,9,2.6,6,lit=3,fh=2.4,cw=2,cool=0,fill=(.7,.5))
ship(60,-300,8,32,'#23466b'); ship(-180,-320,176,36,'#7a2f22'); ship(300,-250,20,30); ship(310,60,95,26); partyboat(-40,-420,-6,46,'#e8e4da',PARTY); partyboat(150,-370,10,40,'#23466b',('#ff5a6e','#ffffff','#5f8cff'))
for x in range(-440,60,18): festoon((x*U,(-205 if x>-300 else -192+(-x-300)*.12)*U,4+9*U),((x+18)*U,(-205 if x+18>-300 else -192+(-x-318)*.12)*U,4+9*U),2.4*U,6,('#fff0d0','#ffd9a0'),.55) if -300<x<55 else None
finish('london',(60,-610,85),(10,-120,75),36)
