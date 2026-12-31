import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(470)
bay=ground([(-20,-130),(120,-150),(260,-160),(400,-150),(560,-80),(480,330),(100,560),(-60,420),(-70,120)],top='#33473a')
cbd=ground([(-560,-120),(-420,-190),(-300,-215),(-215,-190),(-170,-110),(-140,20),(-130,200),(-140,420),(-300,500),(-560,300)])
W_=lin('#d8dbe2')
# ---------- Marina Bay Sands: three 194 m towers under a 340 m sky park ----------
S=xf(*T(150,-10),4,math.radians(-3))
for k in (-1,0,1):
    x=k*96
    for v,le in ((-1,1),(1,.15)):   # front leg leans in, back leg nearly upright
        y=lambda z:v*(7+22*le*max(0,1-z/125)**1.7)
        loft(S,[[(x-33+3*k*z/194,y(z)-6.5,z),(x+33+3*k*z/194,y(z)-6.5,z),(x+33+3*k*z/194,y(z)+6.5,z),(x-33+3*k*z/194,y(z)+6.5,z)] for z in [194*i/16 for i in range(17)]],W_)
        for r in range(44):
            for c in range(15):
                z=3+r*4.3
                if rng.random()<.62:
                    q=lambda u,z:(x-33+3*k*z/194+66*u,y(z)+v*6.9,z); u0,u1=(c+.12)/15,(c+.88)/15; p=[q(u0,z),q(u1,z),q(u1,z+2.5),q(u0,z+2.5)]; W.add(ap(S,p if v<0 else p[::-1]),[(0,1,2,3)],pick(.06))
park=[(-172+344*i/24,-19*math.sin(math.pi*min(1,(i+1.2)/25.5))**.55-6*math.sin(math.pi*i/24)) for i in range(25)]; park+=[(x,-y-12*math.sin(math.pi*i/24)) for i,(x,y) in reversed(list(enumerate(park)))]
prism(park,194,197,W_,S); prism([(x*.985,y*.9) for x,y in park],197,202,lin('#eceef4'),S); prism([(x*.99,y*1.03) for x,y in park],198.2,199.6,lin('#ffdca8'),S,b=K)
for i in range(40): x=rng.uniform(-150,150); tree(*(S@Vector((x,rng.uniform(-8,4),0))).xy,6,206)
for i in range(30): dot((-160+i*11,-14,205),.8,'#ffd9a0',S)
flood(S,[(-96,-150,6),(0,-150,6),(96,-150,6)],(0,0,120),7.5e5,'#ffe6c0',75); flood(S,[(-150,-110,120),(150,-110,120)],(0,0,197),5e5,'#dfe8ff',70)
box(0,-62,0,300,40,18,lin('#a9b0bc'),S); windows(0,-62,0,300,40,18,S,1.7,fh=14,cw=9,cool=0,fill=(.8,.7))
for i in range(24): u=-1+2*i/23; beam((u*150,-84,16+9*math.cos(u*4.7)),(u*150,-40,24+9*math.cos(u*4.7)),13,lin('#c9d0dc'),S,.8)
# ---------- ArtScience Museum: the lotus, 60 m ----------
A=xf(*T(-15,-108),4); 
for i in range(10):
    a=2*math.pi*i/10+.2; h=34+24*(.5+.5*math.sin(a*1+.6)); R=A@Matrix.Rotation(a,4,'Z'); s=[]
    for j in range(9): t=j/8; r=6+34*t**.8; z=5+h*t**1.9; w=2.5+7.5*math.sin(math.pi*min(1,t*.62+.05)); th=1+7*math.sin(math.pi*t*.8+.1); s.append([(r,-w,z),(r+th*.4,0,z-th*.9),(r,w,z),(r-th*.5,0,z+th*.25)])
    loft(R,[[p for p in q] for q in s],lin('#f1f0f4')); 
flood(A,ring(62,3,6),(0,0,26),3.4e5,'#d9c2ff',90); lamp('POINT',A@Vector((0,0,24)),None,1.6e5,'#d9c2ff',6)
# ---------- Singapore Flyer, 165 m ----------
wheel(xf(*T(330,-60),4,math.radians(-14)),72,90,('#8f7bff','#5fb4ff','#ff7ad0'),9,28)
# ---------- Supertrees, 25 to 50 m ----------
for x,y,h in ((225,-105,50),(262,-120,38),(290,-98,44),(248,-90,30),(205,-128,30),(312,-125,32)):
    M=xf(*T(x,y),4); lathe([(4.6,0),(2.8,h*.3),(2.5,h*.72),(4.5,h*.84)],lin('#7a4a8a'),n=14,M=M)
    for i in range(18):
        a=2*math.pi*i/18; c,s=math.cos(a),math.sin(a); p=None
        for j in range(5): t=j/4; q=((2.6+h*.36*t**1.5)*c,(2.6+h*.36*t**1.5)*s,h*(.7+.3*t**.7)); p and beam(p,q,.8,lin('#c77adf'),M); p=q
        dot(p,.8,('#ff6ad5','#8f7bff','#5fe0ff')[i%3],M)
    flood(M,[(h*.7,-h*.7,1),(-h*.7,-h*.7,1)],(0,0,h*.75),1.3e5,'#d86aff',80)
# ---------- The Merlion (drawn 3 times real size) and Esplanade ----------
m=xf(*T(-190,-195),4,math.radians(25),3); wc=lin('#f0ede4'); box(0,0,-2,6,6,3,lin('#b8b0a0'),m); lathe([(2.2,1),(2,2.2),(1.2,3.2),(1.1,4.6),(1.5,5.6)],wc,n=12,M=m); beam((-.6,0,1.4),(-3,0,2.6),1.1,wc,m); beam((-3,0,2.4),(-3.6,0,4.2),.9,wc,m)
lathe([(.01,5.2),(1.7,5.6),(2.1,6.8),(1.7,8),(.01,8.6)],wc,n=12,M=m); box(1.6,0,6,1.5,1.5,1.4,wc,m); [box(.2,s*.9,8.1,.6,.5,.8,wc,m) for s in (-1,1)]
p=None
for i in range(12): t=i/11; q=(2.4+9*t,0,6.6+1.2*t-9*t*t); p and beam(p,q,.45,lin('#cfe8ff'),m,b=K); p=q
flood(m,[(8,-14,.5),(-10,-14,.5)],(0,0,5),2.6e5,'#fff2dc',80)
for x,y,r in ((-105,40,34),(-60,64,30)):
    E_=xf(*T(x,y),4,.5); dome(E_,0,0,0,r,lin('#a59a7c'),30,False,.72)
    for i in range(1,8):
        for j in range(26): th=math.pi/2*i/8.5; a=2*math.pi*(j+.5*(i%2))/26; e=r+.7; dot((e*math.cos(th)*math.cos(a),e*math.cos(th)*math.sin(a),e*.72*math.sin(th)),.75,'#ffd58a',E_)
# ---------- the rest ----------
t=Town((*T(150,-10),0)); keep=lambda x,y,r:not(-40*U<x<360*U and y<70*U) and not(math.hypot(x+85*U,y-50*U)<52*U)
t.fill(cbd,1500,lambda x,y:(rng.uniform(20,50)+rng.uniform(70,175)*math.exp(-((x+270)**2+(y+40)**2)/115**2))*U,(20,34),12,lambda x,y,r:math.hypot(x-T(-190),y-T(-195))>40*U and y>-175*U-.0,lit=.6,cool=.45); t.fill(bay,700,lambda x,y:rng.uniform(16,60)*U,(20,34),5,keep,cool=.3)
t.trees(bay,700,(7,13),test=lambda x,y,r:not(-10*U<x<310*U and -95*U<y<40*U)); t.trees(cbd,200,(7,11))
for x,y,d in ((-60,-280,10),(60,-250,-6),(-150,-330,24),(190,-300,170),(40,-380,4)): ship(x,y,d,30,'#7a2a20','#ffe0b0')
finish('singapore',(-70,-720,80),(60,-40,105),36)
