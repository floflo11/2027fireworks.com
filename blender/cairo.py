import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(560)
des=ground([(-560,-80),(-420,-215),(-220,-260),(-20,-245),(110,-190),(140,-60),(110,120),(150,300),(100,560),(-300,480),(-560,200)],top='#8f7446',wall='#a88a58')
east=ground([(270,-250),(340,-320),(470,-300),(560,-100),(520,330),(330,470),(270,320),(240,120),(250,-90)],top='#4a4a38',wall='#8b8070')
isle=ground([(165,-120),(205,-150),(225,-60),(215,70),(190,150),(165,60),(158,-40)],top='#34472f')
SAND=lin('#d8b476'); 
# ---------- The pyramids at Giza: 139, 136 and 62 m ----------
def pyramid(x,y,b,h,cap=0,n=46):
    M=xf(*T(x,y),3,math.radians(9)); s=[]
    for i in range(n): k=b/2*(1-i/n); s+=[(k,k,h*i/n),(k,k,h*(i+1)/n)] if (i/n)<1-cap else [(k,k,h*i/n)]
    s.append((.2,.2,h)); rloft(M,s,SAND)
    if cap: rloft(M,[(b/2*cap*1.035,b/2*cap*1.035,h*(1-cap)),(.2,.2,h+1.5)],lin('#eddcb4'))
    d=b*(.78 if x==-60 else 1.05); flood(M,[(-d*.5,-d,6),(d*.45,-d,6),(-d*1.02,-d*.2,6),(d*1.02,-d*.1,6)],(0,0,h*.42),h*h*(110 if x==-60 else 150),'#ffb25a',85); return M
pyramid(-60,60,230,139); pyramid(-275,120,215,136,.2); pyramid(-440,40,104,62)
for i,x in enumerate((-395,-365,-335)): pyramid(x-60,-55-i*4,42,26)
# ---------- The Sphinx, 73 m long ----------
S=xf(*T(-175,-175),3,math.radians(-24),1.9); c=lin('#cda468'); 
loft(S,[[(-26,y,z) for y,z in ((-9,0),(9,0),(8,9),(4,13),(-4,13),(-8,9))][::-1],[(22,y,z) for y,z in ((-9.5,0),(9.5,0),(9,11),(5,15),(-5,15),(-9,11))][::-1]],c); box(-26,0,0,5,16,10,c,S); box(22,0,0,5,18,13,c,S)
for v in (-1,1): box(36,v*6,0,28,4.6,4.6,c,S); box(-20,v*9.5,0,18,4,6,c,S)
box(23,0,12,7,7,3,c,S); rloft(S,[(3,8.2,12.5,21.5,0),(3.6,8.4,16,21,0),(4,6.6,21,21,0),(3.2,4.4,25,21,0),(1.6,2.4,26.4,21,0)],c); [beam((23.4,v*(6.6+.2*k),20-k*1.6),(25.2,v*(6.9+.2*k),20-k*1.6),.7,lin('#a8804a'),S) for v in (-1,1) for k in range(5)]; lathe([(2,13.4),(3.9,16),(4.3,19),(3.9,22),(2,24)],lin('#e6c48c'),23.2,0,18,S); box(27.4,0,17.6,1,1.1,1.8,c,S); [box(27,v*1.6,20,.5,1.5,.6,lin('#6a4a28'),S) for v in (-1,1)]; box(27,0,16.3,.5,2.4,.5,lin('#8a6236'),S)
for k in range(6): beam((21+k*.4,-7.9+k*.1,14+k*1.5),(21+k*.4,7.9-k*.1,14+k*1.5),.5,lin('#a8804a'),S)
flood(S,[(55,-40,2),(10,-50,2),(62,12,2),(-25,-45,2)],(12,0,10),4.2e5,'#ffc070',85)
# ---------- Cairo Tower, 187 m: a lattice lotus ----------
C=xf(*T(192,-20),4); r=lambda z:7.6-1.6*math.sin(math.pi*z/150)+(3.2*max(0,(z-135)/20) if z<156 else 3.2)
lathe([(r(z)*.82,z) for z in range(0,157,12)],lin('#8a7a66'),n=16,M=C)
for i in range(16):
    for d in (-1,1):
        p=None
        for k in range(27): zz=k*6; a=2*math.pi*(i/16+d*k/64); q=(r(zz)*math.cos(a),r(zz)*math.sin(a),zz); p and beam(p,q,.7,lin('#e8c89a'),C); p=q
lathe([(10,152),(11.5,157),(11.5,163),(9,166)],lin('#d8c4a0'),n=20,M=C); lathe([(11.8,158),(11.8,161)],lin('#ff7ad0'),n=20,M=C,b=K); lathe([(4,166),(3,172),(1,175),(.5,187)],lin('#d8c4a0'),n=10,M=C); dot((0,0,189),1.6,'#ff3322',C); flood(C,ring(48,4,4),(0,0,90),8e5,'#c08cff',75)
# ---------- Mosque of Muhammad Ali on the Citadel ----------
hill(400,150,110,85,62,'#8a7450',0,3,.5,.4); M=xf(*T(395,130),62,math.radians(6),1.25); w=lin('#dccba8'); box(0,0,0,48,48,20,w,M); windows(0,0,0,48,48,20,M,1.1,fh=8,cw=6,cool=0,fill=(.4,.6)); G=lin('#93a3ac')
lathe([(12,20),(12,30)],w,n=26,M=M); dome(M,0,0,30,12.4,G,26); [dome(M,sx*17,sy*17,20,6,G,16) for sx in (-1,1) for sy in (-1,1)]; [dome(M,*p,20,9,G,18,False) for p in ((0,-14),(0,14),(14,0),(-14,0))]; [minaret(M,s*23,-24,82,1.9,w,'#93a3ac') for s in (-1,1)]
flood(M,[(-46,-50,8),(0,-52,8),(46,-50,8)],(0,-4,30),1.7e5,'#c8ffd0',110); flood(M,[(-60,-120,-30),(60,-120,-30)],(0,-50,0),2.2e5,'#ffc27a',90)
q=[(-60,-56),(60,-56),(66,40),(-66,40)]; [box((a[0]+b[0])/2,(a[1]+b[1])/2,-16,max(8,abs(a[0]-b[0])),max(8,abs(a[1]-b[1])),20,lin('#c2a878'),M) for a,b in zip(q,q[1:]+q[:1])]
# ---------- the rest: palms, feluccas, houses ----------
def palm(x,y,h,z=3):
    M=xf(x,y,z,rng.uniform(0,6),U*1.05); beam((0,0,0),(1,0,h),1.1,lin('#7a5c3a'),M)
    for i in range(9): a=2*math.pi*i/9; c,s=math.cos(a),math.sin(a); beam((1,0,h),(1+4*c,4*s,h+1.4),1.4,lin('#3f6a38'),M,.4); beam((1+4*c,4*s,h+1.4),(1+7.5*c,7.5*s,h-2),1.2,lin('#3f6a38'),M,.4)
def adobe(x,y,w,d,h,rot,lit,cool): 
    if h>40*U: return high(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,4,rot); box(0,0,0,w,d,h,rng.choice((lin('#c2a47a'),lin('#b3946c'),lin('#cfb890'))),M); windows(0,0,0,w,d,h,M,.6,fh=5.4*U,cw=5*U,cool=.04,fill=(.4,.5))
t=Town((*T(395,130),88*U),(*T(192,-20),20*U)); tst=clear((*T(395,130),60*U))
t.fill(east,1500,lambda x,y:(rng.uniform(13,32)+(rng.uniform(25,75) if rng.random()<.12 else 0))*U,(14,26),6,tst,make=adobe,pad=.56); t.fill(des,900,lambda x,y:rng.uniform(9,18)*U,(13,22),9,lambda x,y,r:x/U>60 or y/U>270,make=adobe,pad=.56)
for i in range(70): x,y=rng.uniform(75,135),rng.uniform(-200,140); inside(des,x*U,y*U) and palm(x*U,y*U,rng.uniform(13,20))
for i in range(26): x,y=rng.uniform(165,222),rng.uniform(-135,130); inside(isle,x*U,y*U) and math.hypot(x-192,y+20)>20 and palm(x*U,y*U,rng.uniform(12,18),4)
def felucca(x,y,d,s=1.2):
    M=xf(x*U,y*U,0,math.radians(d),U*s); prism([(-12,-3),(8,-3),(15,0),(8,3),(-12,3)],-1,2.6,lin('#f0e6d0'),M); beam((2,0,2),(2,0,20),.7,lin('#8a6a44'),M); beam((9,0,7),(-7,0,36),.6,lin('#8a6a44'),M); L.add(ap(M,[(9,.2,7),(-7,.2,36),(-10,.2,6)]),[(0,1,2),(2,1,0)],lin('#fbf3e0')); bulb((-9,0,5),1.3,lin('#ffcf80'),M); bulb((8,0,4),1,lin('#ffcf80'),M); lamp('SPOT',M@Vector((0,-34,4)),M@Vector((-2,0,18)),9e4*U*U,'#ffd9a8',3,70)
[felucca(*p) for p in ((180,-240,20),(120,-330,-12),(-40,-350,10),(215,-350,30),(240,190,70),(-190,-360,-6),(40,-420,14))]
finish('cairo',(-60,-740,110),(-40,-20,80),36)
