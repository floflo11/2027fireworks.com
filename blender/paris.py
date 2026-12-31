import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from detail_west import *
U=begin(500)
STONE=lin('#d9c7a4'); ZINC=lin('#66717f'); IRON=lin('#b98d45')
left=ground([(-540,-60),(-430,-190),(-300,-215),(-150,-255),(0,-275),(150,-250),(290,-180),(420,-90),(540,10),(420,420),(0,560),(-420,420)],top='#39443a',wall='#b8a888')
right=ground([(250,-370),(330,-330),(430,-240),(540,-150),(480,-330),(380,-420),(290,-430)],top='#4a463e',wall='#b8a888')
cite=ground([(-400,-300),(-330,-335),(-250,-345),(-215,-325),(-250,-295),(-340,-265)],top='#4a463e',wall='#b8a888')
# ---------- Eiffel Tower, 330 m ----------
X,Y=T(15,-120); M=xf(X,Y,4,math.radians(38))
hw=[(0,62.5),(14,54),(28,46.5),(42,40),(57,34.5),(71,29.6),(86,25.2),(100,21.6),(115,18.6),(132,15.6),(150,13),(170,10.6),(190,8.7),(212,7.2),(236,5.9),(260,4.9),(276,4.4)]
lw=lambda z:25-15.5*(z/115) if z<115 else 9.5
gold=lambda z:IRON
for (z0,a0),(z1,a1) in zip(hw,hw[1:]):
    if z0<115: # four separate legs, each its own truss
        for sx in (-1,1):
            for sy in (-1,1):
                g=lambda z,a:[(sx*a,sy*a,z),(sx*(a-lw(z)),sy*a,z),(sx*(a-lw(z)),sy*(a-lw(z)),z),(sx*a,sy*(a-lw(z)),z)]; p,q=g(z0,a0),g(z1,a1)
                for i in range(4):
                    j=(i+1)%4; beam(p[i],q[i],2.3,IRON,M); beam(p[i],q[j],1.05,IRON,M); beam(p[j],q[i],1.05,IRON,M); beam(q[i],q[j],1.05,IRON,M)
    else: lattice(M,[(z0,a0),((z0+z1)/2,(a0+a1)/2),(z1,a1)],lambda z:2.3-z*.003,lambda z:1.0,gold)
for z,a,h in ((57,37.5,6),(115,21,5),(276,7.5,6)):
    rloft(M,[(a,a,z-3),(a*1.05,a*1.05,z),(a*1.05,a*1.05,z+h)],IRON); windows(0,0,z-1,a*2.1,a*2.1,h+2,M,1.6,fh=5,cw=3.6,cool=0,fill=(.7,.55))
for d in range(4):
    R=Matrix.Rotation(d*math.pi/2,4,'Z')
    for r in (37,33.5):
        p=None
        for i in range(17): a=math.pi*i/16; q=(r*math.cos(a),-(58-.42*(12+r*math.sin(a))),12+r*1.06*math.sin(a)); p and beam(p,q,1.5,IRON,M@R); p=q
    for i in range(1,16): a=math.pi*i/16; f=lambda r:(r*math.cos(a),-(58-.42*(12+r*math.sin(a))),12+r*1.06*math.sin(a)); beam(f(33.5),f(37),.8,IRON,M@R)
for sx in (-1,1):
    for sy in (-1,1): box(sx*50,sy*50,-1,31,31,5,STONE,M)
rloft(M,[(4.5,4.5,282),(3.4,3.4,292),(1.6,1.6,300)],IRON); beam((0,0,300),(0,0,330),1.3,IRON,M); dot((0,0,332),1.8,'#fff4d8',M)
for i in range(330): # the hourly sparkle
    z=rng.random()**1.6*270; a=0
    for (z0,a0),(z1,a1) in zip(hw,hw[1:]):
        if z0<=z<=z1: a=a0+(a1-a0)*(z-z0)/(z1-z0)
    k=lw(z) if z<115 else a; s=[rng.choice((-1,1))*(a+.8),rng.choice((-1,1))*(a-rng.random()*k)]; rng.random()<.5 and s.reverse(); dot((s[0],s[1],z),.62,'#fff2cf' if i%3 else '#ffffff',M)
flood(M,ring(120,5,8),(0,0,70),1.7e6,'#ffb347',62); flood(M,ring(26,60,4,0),(0,0,180),1.0e6,'#ffb347',85,3); flood(M,ring(70,120,4),(0,0,250),1.3e6,'#ffbb58',55); flood(M,ring(22,3,4),(0,0,60),7e5,'#ffa63a',110,3)
# ---------- Haussmann blocks ----------
def hauss(x,y,w,d,h,rot,lit,cool):
    B=xf(x,y,4,rot); h=max(16,min(24,h)); box(0,0,0,w,d,h,STONE,B); windows(0,0,0,w,d,h,B,.72,fh=5.4,cw=4.6,cool=.03,fill=(.42,.62)); W.add(ap(B,[(-w*.46,-d/2-.4,.6),(w*.46,-d/2-.4,.6),(w*.46,-d/2-.4,3.4),(-w*.46,-d/2-.4,3.4)]),[(0,1,2,3)],tuple(c*rng.uniform(.3,1) for c in lin(rng.choice(('#ffb45a','#ffd9a0','#ffca80','#ff9a5a')))));  box(0,0,h,w*1.03,d*1.03,.9,lin('#e6d8b8'),B)
    rloft(B,[(w*.5,d*.5,h+.9),(w*.45,d*.45,h+6.5),(w*.34,d*.34,h+8.5)],ZINC); windows(0,0,h-1,w*.95,d*.95,8,B,.5,fh=6,cw=6,cool=.03,fill=(.3,.5))
    for i in range(3): box(rng.uniform(-.3,.3)*w,rng.uniform(-.3,.3)*d,h+7,2.2,1.4,5,lin('#b06a4a'),B)
# ---------- Arc de Triomphe, 50 m ----------
A=xf(*T(265,60),4,math.radians(-12))
for s in (-1,1): box(s*15.2,0,0,14.6,22,30,STONE,A)
for i in range(8):
    a0,a1=math.pi*i/8,math.pi*(i+1)/8; z=22+7.5*min(math.sin(a0),math.sin(a1)); xm=-7.8*math.cos((a0+a1)/2); box(xm,0,z,2.1,21.5,31-z,STONE,A)
box(0,0,30,45,22,12,STONE,A); box(0,0,42,47,24,2,lin('#ecdfc2'),A); box(0,0,44,43,20,6,STONE,A); flood(A,[(-30,-60,3),(30,-60,3),(0,55,3)],(0,0,26),2.7e5,'#ffd08a',80); lamp('POINT',A@Vector((0,0,12)),None,9e4,'#ffb45a',3); dot((0,-4,4),1.2,'#ff8a3a',A)
for s in (-1,1): box(s*15.2,-11.6,5,7,1.6,13,lin('#ecdfc2'),A); box(s*15.2,-11.4,22,9,1,5,lin('#c9b78e'),A)
box(0,-11.6,34.5,43,1,4.5,lin('#c9b78e'),A); [box(-20+i*3.6,-10.6,45.5,2.4,.8,3,lin('#c9b78e'),A) for i in range(12)]
for i,c in enumerate(('#2a4a9a','#f4f0e8','#c8303a')): box(-2.2+i*2.2,0,14.5,2.2,.4,9,lin(c),A)
# ---------- Sacre-Coeur on its hill ----------
H=xf(*T(-245,215)); lathe([(118,3),(100,20),(74,42),(46,52),(.01,53)],lin('#33432f'),n=30,M=H); W_=lin('#efe9dc'); S=H@xf(0,0,52)
box(0,0,0,36,44,24,W_,S); windows(0,0,0,36,44,24,S,.9,fh=14,cw=9,cool=0,fill=(.3,.6))
def dome(x,y,z,r,h): lathe([(r,z),(r,z+h*.35),(r*1.02,z+h*.45),(r*.88,z+h*.68),(r*.55,z+h*.88),(r*.16,z+h),(r*.16,z+h*1.12),(.01,z+h*1.22)],W_,x,y,18,S)
dome(0,2,24,9,38); [dome(sx*13,2+sy*14,24,4.3,18) for sx in (-1,1) for sy in (-1,1)]; box(0,28,0,10,10,62,W_,S); flood(S,[(-60,-75,-12),(60,-75,-12),(0,-95,-20)],(0,0,34),1.35e5,'#ffe2bc',75); flood(S,[(-70,10,-10),(70,10,-10)],(0,8,45),1.1e5,'#cfc4ff',70)
for i in range(3): box(-9+9*i,-23,0,6,3,13,lin('#d8cdb8'),S); W.add(ap(S,[(-11.2+9*i,-24.7,1),(-6.8+9*i,-24.7,1),(-6.8+9*i,-24.7,8),(-9+9*i,-24.7,10.5),(-11.2+9*i,-24.7,8)]),[(0,1,2,3,4)],lin('#ffb45a'))
L.add(ap(S,[(-14,-22.6,24),(14,-22.6,24),(0,-22.6,33),(-14,-10,24),(14,-10,24),(0,-10,33)]),[(0,1,2),(1,4,5,2),(3,0,2,5)],W_)
for i in range(16): a=2*math.pi*i/16; dot((9.4*math.cos(a),2+9.4*math.sin(a),36),.55,'#ffe0a8',S)
for k in range(7): # the long stairs down the butte
    z=-6-6.4*k; y=-34-9.5*k; box(0,y,z-2,17+k*2,9.5,3,lin('#cfc4ae'),S); [dot((v*(10+k),y,z+4),.75,'#ffd08a',S) for v in (-1,1)]
# ---------- Notre-Dame on its island ----------
N=xf(*T(-305,-305),4,math.radians(12),.95); ST=lin('#cdbd9c')
for s in (-1,1): box(-52,s*13.5,0,15,14,69,ST,N); windows(-52,s*13.5,30,15,14,39,N,1,fh=30,cw=7,cool=0,fill=(.35,.6))
box(-52,0,0,14,14,46,ST,N); box(4,0,0,100,30,26,ST,N); rloft(N,[(50,15,26),(47,.6,44)],ZINC); 
loft(N,[[(x+4,y,z) for x,y,z in rect(50,15,26)],[(x+4,y,z) for x,y,z in rect(48,.6,44)]],ZINC); windows(4,0,0,100,30,28,N,1,fh=22,cw=9,cool=0,fill=(.35,.6)); box(14,0,0,14,50,27,ST,N)
for s in (-1,1):
    for x in (-55.5,-48.5): W.add(ap(N,[(x-1.7,s*13.5-7.4,36),(x+1.7,s*13.5-7.4,36),(x+1.7,s*13.5-7.4,58),(x,s*13.5-7.4,62),(x-1.7,s*13.5-7.4,58)]),[(0,1,2,3,4)],lin('#ffb45a'))
    for z in (26,46,67): box(-52,s*13.5,z,16.6,15.6,1.6,lin('#e4d6b8'),N)
    [box(-52+a*7,s*13.5+b*6.5,69,1.8,1.8,5,ST,N,.4) for a in (-1,1) for b in (-1,1)]
L.add(ap(N,[(7,-25.2,27),(21,-25.2,27),(14,-25.2,43),(14,0,43),(7,0,27),(21,0,27)]),[(0,1,2),(1,5,3,2),(4,0,2,3)],lin('#66717f')); box(7,-25.4,0,2.4,2.4,36,ST,N); box(21,-25.4,0,2.4,2.4,36,ST,N)
for ring_,(ra,rb,cols) in enumerate(((0,2,('#ffd27a',)),(2.3,4.1,('#6f8cff','#ff6a8a')),(4.4,6.2,('#ffb45a','#8f7bff')))):
    for i in range(12): a0,a1=2*math.pi*(i+.08)/12,2*math.pi*(i+.92)/12; W.add(ap(N,[(14+q*math.cos(a),-25.7,20+q*math.sin(a)) for q,a in ((ra,a0),(rb,a0),(rb,a1),(ra,a1))]),[(0,1,2,3)],lin(cols[i%len(cols)]))
for i in range(12): x=-40+i*8.2; box(x,-15.6,0,1.6,1.8,31,ST,N); box(x,-15.6,31,1.2,1.2,5,ST,N,.2)
rloft(N,[(3,3,42,16,0),(2.4,2.4,60,16,0),(.2,.2,96,16,0)],ZINC)
for i in range(6): 
    for s in (-1,1): beam((-10+i*11,s*15,24),(-10+i*11,s*24,2),1.7,ST,N)
lathe([(.01,0),(5.4,.01)],lin('#ff9a5a'),n=16,M=N@Matrix.Translation((-59.6,0,38))@Matrix.Rotation(-math.pi/2,4,'Y'),b=K)
flood(N,[(-105,-30,3),(-105,30,3),(0,-75,1),(50,-70,1)],(-10,0,30),1.5e5,'#ffd9a0',85)
# ---------- Les Invalides: the gilded dome, 107 m ----------
I=xf(*T(-150,-30),4,math.radians(6)); GD=lin('#ffc64a'); box(0,34,0,150,30,20,STONE,I); windows(0,34,0,150,30,20,I,.9,fh=6,cw=5,cool=0,fill=(.42,.62)); rloft(I,[(76,16,20,0,34),(70,6,28,0,34)],ZINC)
box(0,0,0,44,44,28,STONE,I); box(0,-23,0,20,4,34,STONE,I); [beam((-8.5+i*3.4,-26,0),(-8.5+i*3.4,-26,28),1.5,lin('#ecdfc2'),I) for i in range(6)]; L.add(ap(I,[(-11,-27,29),(11,-27,29),(0,-27,37)]),[(0,1,2)],STONE)
lathe([(14.5,28),(14.5,46),(15.2,47),(13,48),(13,56)],STONE,0,0,28,I); [beam((15.4*math.cos(a),15.4*math.sin(a),29),(15.4*math.cos(a),15.4*math.sin(a),46),1.4,lin('#ecdfc2'),I) for a in [2*math.pi*i/20 for i in range(20)]]
lathe([(13.4*math.cos(math.pi/2*i/10*.93),56+19*math.sin(math.pi/2*i/10)) for i in range(11)],GD,0,0,28,I); [dot((13.8*math.cos(a),13.8*math.sin(a),56),.6,'#ffe0a0',I) for a in [2*math.pi*i/18 for i in range(18)]]; lathe([(2.8,75),(2.6,84),(.3,95)],GD,0,0,10,I); beam((0,0,94),(0,0,103),.7,GD,I)
flood(I,[(-40,-62,3),(40,-62,3)],(0,0,45),4.2e5,'#ffd896',70); flood(I,[(-50,-30,30),(50,-30,30)],(0,0,66),1.6e5,'#ffe6b0',50)
# ---------- Grand Palais: the glass nave ----------
G_=xf(*T(168,-92),4,math.radians(18)); box(0,0,0,128,44,16,STONE,G_); [beam((-62+i*5.4,-23.4,0),(-62+i*5.4,-23.4,15),1.5,lin('#ecdfc2'),G_) for i in range(24)]; box(0,0,16,130,46,1.5,lin('#ecdfc2'),G_)
IR=lin('#5f7a70'); ar=lambda x,a,k=1:(x,-19*k*math.cos(a),17+17*k*math.sin(a)); m_=8
loft(G_,[[ar(x,math.pi*j/m_) for j in range(m_+1)] for x in (60,-60)],IR,smooth=True)
for i in range(24):
    for j in range(m_//2+1): p_=[ar(-60+5*(i+u),math.pi*(j+v)/m_,1.02) for u,v in ((.1,.08),(.9,.08),(.9,.92),(.1,.92))]; W.add(ap(G_,p_),[(0,1,2,3)],tuple(c*rng.uniform(.5,.85) for c in lin('#ffd9a0')))
lathe([(17*math.cos(math.pi/2*i/7),30+15*math.sin(math.pi/2*i/7)+(0 if i<7 else 1)) for i in range(8)],lin('#8fd8c0'),0,0,20,G_); [beam((17.3*math.cos(a)*math.cos(b),17.3*math.sin(a)*math.cos(b),30+15.3*math.sin(b)),(17.3*math.cos(a)*math.cos(b+.4),17.3*math.sin(a)*math.cos(b+.4),30+15.3*math.sin(b+.4)),.7,lin('#ffe2b0'),G_,b=K) for a in [2*math.pi*i/14 for i in range(14)] for b in (0,.4,.8)]
beam((0,0,45),(0,0,64),.8,IR,G_); [box(-1+0*i,0,56+i*0,.1,.1,.1,IR,G_) for i in range(1)]; [L.add(ap(G_,[(k*4,0,57),(k*4+4,0,57),(k*4+4,0,64),(k*4,0,64)]),[(0,1,2,3)],lin(c)) for k,c in enumerate(('#2a4a9a','#f4f0e8','#c8303a'))]; flood(G_,[(-45,-60,3),(0,-64,3),(45,-60,3)],(0,0,16),1.5e5,'#ffcf90',95)
# ---------- the big wheel of the Concorde, and the obelisk ----------
wheel(xf(*T(352,-28),4,math.radians(-16)),30,35,('#fff4e0','#ffe2b0'),5,28); rloft(xf(*T(318,-85),4),[(3,3,0),(2.4,2.4,6),(1.2,1.2,7),(.9,.9,27),(.1,.1,30)],lin('#e0b890')); dot((*T(318,-85),35),.9,'#ffd27a')
# ---------- the Moulin Rouge ----------
Z=xf(*T(-222,-168),4,math.radians(6),1.75); RD=lin('#c8202c'); box(0,2,0,26,14,8,lin('#8a2028'),Z); windows(0,2,0,26,14,8,Z,1.6,fh=6,cw=3,cool=0,fill=(.6,.6)); lathe([(4,8),(3.2,17),(3.6,17.4),(.01,21)],RD,0,0,12,Z); hb=(0,-4.6,16); lathe([(3.7,17.2),(3.7,17.7)],lin('#ff5a4a'),0,0,12,Z,K)
for i in range(4):
    a=math.pi/4+.2+i*math.pi/2; u=Vector((math.cos(a),0,math.sin(a))); v=Vector((-math.sin(a),0,math.cos(a))); h0=Vector(hb); [beam(h0+v*k,h0+u*11+v*k,.35,lin('#ff4a3a'),Z,b=K) for k in (0,2.4)]; [beam(h0+u*q,h0+u*q+v*2.4,.3,lin('#ff8a6a'),Z,b=K) for q in (3,5,7,9,11)]
sign(Z@xf(0,-5.4,8.4),'MOULIN ROUGE',2.6,'#ff3a2a',.5); flood(Z,[(-12,-20,1),(12,-20,1)],(0,0,12),6e4*3,'#ff6a4a',80)
# ---------- La Defense, straight behind the Arc: the Grande Arche and its towers ----------
F=xf(*T(385,225),4,math.radians(-14)); wt=lin('#d8dce4'); [box(s*46,0,0,18,60,110,wt,F) for s in (-1,1)]; box(0,0,96,110,60,14,wt,F); [windows(s*46,0,0,18,60,110,F,1.2,fh=7,cw=5,cool=.7) for s in (-1,1)]; windows(0,0,94,110,60,15,F,1.5,fh=7,cw=5,cool=.7); [beam(p_,q_,1.6,lin('#e8f0ff'),F,b=K) for p_,q_ in (((-37,-30.6,0),(-37,-30.6,96)),((37,-30.6,0),(37,-30.6,96)),((-37,-30.6,96),(37,-30.6,96)))]
DF=((462,125,30,26,165,'#9fc8ff'),(292,322,28,28,150,'#ffd9a0'),(452,168,26,30,130,None),(240,372,26,24,120,'#bcd8ff'),(322,285,24,24,118,'#ffb35c'))
[glass(*T(x,y),w,d,h,-.2+i*.13,('#46566e','#5a6270')[i%2],.6,.62,c,(1,.8,1,.9,1)[i],(0,.5,0,0,.6)[i]) for i,(x,y,w,d,h,c) in enumerate(DF)]
# ---------- Louvre pyramid across the river ----------
P=xf(*T(385,-335),4,math.radians(35)); rloft(P,[(17.7,17.7,0),(.3,.3,21.6)],lin('#54606a'))
for d in range(4):
    R=P@Matrix.Rotation(d*math.pi/2,4,'Z')
    for i in range(7):
        a=17.7*(1-i/7); b=17.7*(1-(i+1)/7); n=7-i
        for k in range(n): f=lambda u,w,z:(w*(2*u-1),-w-.25,z); W.add(ap(R,[f((k+.1)/n,a,i*3.08+.2),f((k+.9)/n,a,i*3.08+.2),f((k+.9)/n,b,i*3.08+2.8),f((k+.1)/n,b,i*3.08+2.8)]),[(0,1,2,3)],tuple(v*(.95-.07*i) for v in lin('#ffc46e')))
# ---------- Seine bridges, from bank to bank ----------
def pont(a,b,n,w=15,gild=False):
    a,b=Vector(T(*a)),Vector(T(*b)); d=b-a; ln=d.length; B=xf((a.x+b.x)/2,(a.y+b.y)/2,0,math.atan2(d.y,d.x)); box(0,0,8,ln,w,2.2,STONE,B); s=ln/n
    for i in range(n):
        x0=-ln/2+s*i; box(x0,0,-3,4,w,11,STONE,B)
        for k in range(8): t=(k+.5)/8; z=8*math.sqrt(max(0,1-(2*t-1)**2)); box(x0+2+(s-4)*t,0,z*.86,(s-4)/8,w,8.2-z*.86,STONE,B)
    for i in range(int(ln/11)+1):
        for v in (-1,1): x=-ln/2+i*11; dot((x,v*w*.47,14),.95,'#ffd08a',B); beam((x,v*w*.47,10),(x,v*w*.47,14),.5,lin('#444444'),B)
    if gild:
        for sx in (-1,1):
            for v in (-1,1): box(sx*(ln/2-4),v*w*.62,0,4,4,24,STONE,B); rloft(B,[(1.8,1.8,24,sx*(ln/2-4),v*w*.62),(.4,.4,31,sx*(ln/2-4),v*w*.62)],lin('#ffc445'))
    for s_ in (-1,1): flood(B,[(0,s_*50,2)],(0,0,5),2.5e5,'#ffd08a',120)
pont((205,-215),(330,-318),4,17,True); pont((-250,-222),(-262,-300),3); pont((400,-95),(478,-205),3)
# ---------- fill ----------
t=Town(*[(*T(x,y),24) for x,y,*_ in DF],(*T(385,225),66),(*T(-150,-18),84),(*T(168,-92),62),(*T(352,-28),32),(*T(318,-85),8),(*T(-222,-168),30),(X,Y,96*U),(*T(265,60),42*U),(*T(-245,215),125*U),(*T(-305,-305),75*U),(*T(385,-335),34*U))
ax=Vector(T(265,60)); road(t,[(225,30),(150,-20),(92,-60)],20,15); road(t,[(272,85),(312,140),(350,180)],15,18); road(t,[(-420,20),(-300,45),(-150,70),(0,60),(120,95),(240,75)],13,20); road(t,[(-40,60),(-120,180),(-60,330),(-20,470)],12,22); road(t,[(285,50),(360,10),(470,20)],12,20)
mars=lambda x,y,r:not(abs(x-X)<74 and y>Y-20) and not(y<Y-30 and abs(x-X)<150)
t.fill(left,2600,lambda x,y:rng.uniform(16,24),(20,38),0,mars,make=hauss,pad=.56); t.fill(right,500,lambda x,y:20,(18,30),-35,make=hauss,pad=.56); t.fill(cite,200,lambda x,y:18,(14,22),12,make=hauss,pad=.56)
glow(t,left,110,7e3,'#ffb060',11,34,lambda x,y,r:not(abs(x-X)<74 and y>Y-20)); glow(t,right,12,7e3,'#ffb060',10,26); glow(t,cite,8,6e3,'#ffb060',9,24); crowd(left,210,20); crowd(cite,40,14); crowd(right,50,14)
t.trees(left,1500,(7,13)); t.trees(right,150,(6,10)); t.trees(cite,80,(5,9))
for i in range(9):
    for s in (-1,1): dot((X+s*30,Y+70+i*36,10),1,'#ffd08a')
for i in range(150): speck((X+rng.uniform(-26,26),Y+rng.uniform(62,330),4+rng.uniform(1.5,3)),rng.uniform(.3,.5),rng.choice(('#ffe2b8','#ffffff','#bcd8ff','#ff9ac0')))
for i in range(120): a=rng.uniform(0,6.28); speck((X+rng.uniform(60,92)*math.cos(a),Y+rng.uniform(60,92)*math.sin(a),4+rng.uniform(1.5,3)),rng.uniform(.3,.5),rng.choice(('#ffe2b8','#ffffff','#bcd8ff','#ff9ac0')))
def mouche(x,y,deg,l=46):
    B=xf(x*U,y*U,0,math.radians(deg)); prism([(-l/2,-5),(l*.38,-5),(l/2,0),(l*.38,5),(-l/2,5)],-1,2.6,lin('#e8e4da'),B); box(-2,0,2.6,l*.78,8.6,3,lin('#6b7480'),B); windows(-2,0,1.2,l*.78,8.6,6,B,2,fh=4,cw=3,cool=0,fill=(.85,.6))
    for i in range(9): bulb((-l*.4+i*l*.1,-5.3,3),.7,lin('#ffe2a8'),B)
mouche(60,-345,8); mouche(-120,-310,172); mouche(180,-315,28,36); partyboat(-60,-420,-5,50,'#f0ece2',('#ffe2a8','#fff6e0')); partyboat(150,-425,12,44,'#23466b',('#5f8cff','#f6f4ff','#ff5a6e'))
finish('paris',(110,-640,60),(5,-120,125),40)
