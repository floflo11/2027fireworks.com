import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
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
    B=xf(x,y,4,rot); h=max(16,min(24,h)); box(0,0,0,w,d,h,STONE,B); windows(0,0,0,w,d,h,B,.72,fh=5.4,cw=4.6,cool=.03,fill=(.42,.62)); box(0,0,h,w*1.03,d*1.03,.9,lin('#e6d8b8'),B)
    rloft(B,[(w*.5,d*.5,h+.9),(w*.45,d*.45,h+6.5),(w*.34,d*.34,h+8.5)],ZINC); windows(0,0,h-1,w*.95,d*.95,8,B,.5,fh=6,cw=6,cool=.03,fill=(.3,.5))
    for i in range(3): box(rng.uniform(-.3,.3)*w,rng.uniform(-.3,.3)*d,h+7,2.2,1.4,5,lin('#b06a4a'),B)
# ---------- Arc de Triomphe, 50 m ----------
A=xf(*T(265,60),4,math.radians(-28))
for s in (-1,1): box(s*15.2,0,0,14.6,22,30,STONE,A)
for i in range(8):
    a0,a1=math.pi*i/8,math.pi*(i+1)/8; z=22+7.5*min(math.sin(a0),math.sin(a1)); xm=-7.8*math.cos((a0+a1)/2); box(xm,0,z,2.1,21.5,31-z,STONE,A)
box(0,0,30,45,22,12,STONE,A); box(0,0,42,47,24,2,lin('#ecdfc2'),A); box(0,0,44,43,20,6,STONE,A); flood(A,[(-30,-60,3),(30,-60,3),(0,55,3)],(0,0,26),4e5,'#ffd08a',80); dot((0,-4,4),1.2,'#ff8a3a',A)
# ---------- Sacre-Coeur on its hill ----------
H=xf(*T(-245,215)); lathe([(118,3),(100,20),(74,42),(46,52),(.01,53)],lin('#33432f'),n=30,M=H); W_=lin('#efe9dc'); S=H@xf(0,0,52)
box(0,0,0,36,44,24,W_,S); windows(0,0,0,36,44,24,S,.9,fh=14,cw=9,cool=0,fill=(.3,.6))
def dome(x,y,z,r,h): lathe([(r,z),(r,z+h*.35),(r*1.02,z+h*.45),(r*.88,z+h*.68),(r*.55,z+h*.88),(r*.16,z+h),(r*.16,z+h*1.12),(.01,z+h*1.22)],W_,x,y,18,S)
dome(0,2,24,9,38); [dome(sx*13,2+sy*14,24,4.3,18) for sx in (-1,1) for sy in (-1,1)]; box(0,28,0,10,10,62,W_,S); flood(S,[(-60,-75,-12),(60,-75,-12),(0,-95,-20)],(0,0,34),4.5e5,'#fff0dc',70)
# ---------- Notre-Dame on its island ----------
N=xf(*T(-305,-305),4,math.radians(12),.95); ST=lin('#cdbd9c')
for s in (-1,1): box(-52,s*13.5,0,15,14,69,ST,N); windows(-52,s*13.5,30,15,14,39,N,1,fh=30,cw=7,cool=0,fill=(.35,.6))
box(-52,0,0,14,14,46,ST,N); box(4,0,0,100,30,26,ST,N); rloft(N,[(50,15,26),(47,.6,44)],ZINC); 
loft(N,[[(x+4,y,z) for x,y,z in rect(50,15,26)],[(x+4,y,z) for x,y,z in rect(48,.6,44)]],ZINC); windows(4,0,0,100,30,28,N,1,fh=22,cw=9,cool=0,fill=(.35,.6)); box(14,0,0,14,50,27,ST,N)
rloft(N,[(3,3,42,16,0),(2.4,2.4,60,16,0),(.2,.2,96,16,0)],ZINC)
for i in range(6): 
    for s in (-1,1): beam((-10+i*11,s*15,24),(-10+i*11,s*24,2),1.7,ST,N)
lathe([(.01,0),(5.4,.01)],lin('#ff9a5a'),n=16,M=N@Matrix.Translation((-59.6,0,38))@Matrix.Rotation(-math.pi/2,4,'Y'),b=K)
flood(N,[(-105,-30,3),(-105,30,3),(0,-75,1),(50,-70,1)],(-10,0,30),2.4e5,'#ffd9a0',85)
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
t=Town((X,Y,96*U),(*T(265,60),42*U),(*T(-245,215),125*U),(*T(-305,-305),75*U),(*T(385,-335),34*U))
mars=lambda x,y,r:not(abs(x-X)<74 and y>Y-20) and not(y<Y-30 and abs(x-X)<150)
t.fill(left,2600,lambda x,y:rng.uniform(16,24),(20,38),0,mars,make=hauss,pad=.56); t.fill(right,500,lambda x,y:20,(18,30),-35,make=hauss,pad=.56); t.fill(cite,200,lambda x,y:18,(14,22),12,make=hauss,pad=.56)
t.trees(left,1500,(7,13)); t.trees(right,150,(6,10)); t.trees(cite,80,(5,9))
for i in range(9):
    for s in (-1,1): dot((X+s*30,Y+70+i*36,10),1,'#ffd08a')
def mouche(x,y,deg,l=46):
    B=xf(x*U,y*U,0,math.radians(deg)); prism([(-l/2,-5),(l*.38,-5),(l/2,0),(l*.38,5),(-l/2,5)],-1,2.6,lin('#e8e4da'),B); box(-2,0,2.6,l*.78,8.6,3,lin('#6b7480'),B); windows(-2,0,1.2,l*.78,8.6,6,B,2,fh=4,cw=3,cool=0,fill=(.85,.6))
    for i in range(9): bulb((-l*.4+i*l*.1,-5.3,3),.7,lin('#ffe2a8'),B)
mouche(60,-345,8); mouche(-120,-310,172); mouche(180,-315,28,36); mouche(-60,-420,-5)
finish('paris',(110,-640,60),(5,-120,125),40)
