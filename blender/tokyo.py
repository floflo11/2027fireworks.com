import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from more import wheel
from detail_east import *
U=begin(780); accents('#7fd4ff','#ffd9a0','#ff8fc4','#dfe8ff')
ORANGE=lin('#ff5a1f'); WHITE=lin('#f2ece2'); STEEL=lin('#8d96a3')
bay=ground([(-520,-60),(-420,-210),(-250,-255),(-90,-330),(60,-345),(130,-290),(125,-190),(60,-90),(35,20),(60,130),(150,230),(330,330),(300,460),(0,540),(-400,400)],top='#4a4a4c')
isle=ground([(440,-80),(490,-110),(560,0),(500,170),(420,150),(425,30)],top='#4a4a4c'); quay(bay); quay(isle); skylight(.36)
# ---------- Tokyo Tower, 333 m ----------
X,Y=T(20,-215); M=xf(X,Y,4,math.radians(28))
paint=lambda z: ORANGE if z<105 or 125<z<172 or 196<z<226 or 252<z<276 or 298<z<316 else WHITE
P=[(0,46),(20,39),(40,32.5),(60,27),(80,22.5),(100,18.8),(120,15.8),(145,12.6),(160,11.2),(180,9.4),(200,7.8),(223,6.2),(240,4.6),(252,3.8)]
lattice(M,P,lambda z:5.2-z*.011,lambda z:2.3-z*.004,paint)
for sx,sy in ((0,-1),(1,0),(0,1),(-1,0)):   # the arches between the feet
    pts=[(math.cos(a)*33,24*math.sin(a)+6) for a in (math.pi*i/12 for i in range(13))]
    for (a,z0),(b,z1) in zip(pts,pts[1:]):
        o=39; p=(a,sy*o,z0) if sx==0 else (sx*o,a,z0); q=(b,sy*o,z1) if sx==0 else (sx*o,b,z1); beam(p,q,2.2,ORANGE,M)
box(0,0,0,58,58,17,lin('#8a7f78'),M); windows(0,0,0,58,58,17,M,1.2,fh=8,cw=7,cool=.1)
box(0,0,145,35,35,14,WHITE,M); windows(0,0,146,35,35,14,M,1.6,fh=6.5,cw=4,cool=0,fill=(.8,.6)); box(0,0,142,39,39,3,WHITE,M)
box(0,0,222,16,16,9,WHITE,M); windows(0,0,222,16,16,9,M,2,fh=6,cw=4,cool=0,fill=(.8,.6))
for z0,z1,w in ((252,276,3.6),(276,298,2.8),(298,316,2),(316,333,1.3)): beam((0,0,z0),(0,0,z1),w,paint(z0),M)
dot((0,0,336),1.6,'#ff3322',M)
for z,w in P[1:]:
    for i in range(4): a=math.pi/4+i*math.pi/2; dot((w*1.4142*math.cos(a)*1.03,w*1.4142*math.sin(a)*1.03,z),.75,'#ffb060',M)
flood(M,ring(120,6,8,0),(0,0,70),9.5e5,'#ffb070',62); flood(M,ring(105,60,4,0),(0,0,225),1.5e6,'#ffb680',46); flood(M,ring(14,18,4,0),(0,0,140),7e5,'#ff9a50',80,3)
# ---------- Zojo-ji at its foot ----------
Z=xf(*T(-85,-268),4,math.radians(12)); hall_jp(Z,56,38,15,19); hall_jp(Z@xf(66,-16),24,16,13,9); flood(Z,[(-50,-60,8),(50,-60,8)],(0,0,16),4.2e5,'#ffc890',95)
G=xf(*T(105,-292),4,math.radians(20),1.25)          # five-storey pagoda
for i in range(5): w=20-i*2.3; box(0,0,i*9,w*.62,w*.62,9,lin('#a8442c'),G); windows(0,0,i*9,w*.62,w*.62,9,G,2,fh=7,cw=5,cool=0); roof(G,w,w,i*9+6.6,5,1.25,ridge=.4)
beam((0,0,48),(0,0,62),1.2,lin('#d6a45c'),G); flood(G,ring(42,4),(0,0,24),3.4e5,'#ffd9a8',80)
# ---------- Skytree, 634 m ----------
S=xf(*T(-235,215),4); C=lin('#cfdcec')
lathe([(33,0),(26,90),(20,200),(16,330)],lin('#5d6f8c'),n=12,M=S)
for i in range(12):
    for s in (1,-1):
        p=None
        for j in range(15): z=330*j/14; r=34-18*(z/330)**.75; a=i*math.pi/6+s*j*.32; q=(r*math.cos(a),r*math.sin(a),z); p and beam(p,q,2,C,S); p=q
for zs in ([(16,330),(25,346),(27,356),(27,366),(20,372)],[(10,372),(10,438)],[(10,438),(17,446),(18.5,456),(14,464)],[(6,464),(5,540)],[(3,540),(1.4,634)]): lathe(zs,C,n=24,M=S)
for r,z in ((27.6,352),(27.8,361),(19,450)): lathe([(r,z),(r,z+4)],lin('#a9c8ff'),n=24,M=S,b=K)
for i in range(1,14):
    z=330*i/14; r=35-18*(z/330)**.75
    for j in range(6): dot((r*math.cos(j*1.047+i*.5),r*math.sin(j*1.047+i*.5),z),.9,'#7fb0ff',S)
dot((0,0,637),2,'#ff3322',S); flood(S,ring(150,120,4),(0,0,240),4e6,'#8fb8ff',70); flood(S,ring(120,330,4),(0,0,470),2.5e6,'#c4d8ff',70)
# ---------- Rainbow Bridge, 570 m span ----------
B=xf(*T(262,-30),0,math.radians(-7)); suspension(B,570,60,126,52,29,WHITE,leg=(9,8),sag=7,portals=(.3,.97),approach=0)
for s in (-285,285): flood(B,[(s,-70,14),(s,70,14)],(s,0,90),1.3e6,'#f3f0ff',70)
# ---------- Mount Fuji, far behind the bay ----------
peak(205,325,185,330,.55); lamp('SPOT',T(120,-60,420),T(205,300,130),1.5e7,'#b9c6ff',30,60)
# ---------- Tokyo Metropolitan Government, 243 m twin towers ----------
def tocho(x,y):
    V=xf(*T(x,y),4,math.radians(-6),1.12); c=lin('#a3a6b4'); kw=dict(M=V,lit=.7,fh=8,cw=6,cool=.35,fill=(.6,.5)); box(0,0,0,92,40,34,c,V); windows(0,0,0,92,40,34,**kw); box(0,2,34,86,34,116,c,V); windows(0,2,34,86,34,116,**kw)
    for s in (-1,1):
        R=V@Matrix.Translation((s*26,0,150)); box(0,0,0,30,32,34,c,R); windows(0,0,0,30,32,34,R,.8,fh=8,cw=6,cool=.3)
        for a in (-1,1):
            W2=R@Matrix.Translation((a*8.5,0,34))@Matrix.Rotation(math.pi/4,4,'Z'); box(0,0,0,16,16,46,c,W2); windows(0,0,0,16,16,46,W2,.9,fh=7,cw=5,cool=.3); edge(W2,16,16,45,dim('#8fc4ff',.7))
        dot((s*26,0,232),1.4,'#ff3322',V)
    flood(V,[(-60,-90,60),(60,-90,60)],(0,0,170),6e5,'#b9c4ff',75)
tocho(-395,-15)
# ---------- Odaiba: the wheel and the Fuji TV building with its ball ----------
wheel(xf(*T(456,-26),4,math.radians(10),1.5),50,58,('#ff5fa8','#8f7bff','#5fd0ff','#8fff9a','#ffd24a'),7,24)
FT=xf(*T(462,72),4,math.radians(8),1.3); sv=lin('#c4ccd8')
for x in (-46,46): box(x,0,0,24,26,96,sv,FT); windows(x,0,0,24,26,96,FT,.8,fh=9,cw=6,cool=.5)
for z in (42,60,78): box(0,0,z,70,12,8,sv,FT); windows(0,0,z,70,12,8,FT,1.4,fh=7,cw=6,cool=.4)
lathe([(max(.01,17*math.sin(math.pi*i/12)),74-17*math.cos(math.pi*i/12)) for i in range(13)],lin('#e4e9f2'),18,0,24,FT); lathe([(17.3,72.6),(17.3,75.4)],lin('#bfe0ff'),18,0,24,FT,b=K); flood(FT,[(-20,-90,10),(50,-90,10)],(10,0,60),8e5,'#cfe0ff',75)
# ---------- the city ----------
clear=lambda x,y,r:not(y<Y+20*U and -165*U<x-X<118*U)
off=lambda x,y,r:(lambda q:not(-400<q.x<400 and abs(q.y)<26+r))(B.inverted()@Vector((x,y,0)))
st=Streets(-8,98,96,13,ox=10,oy=-10); fuji=lambda x,y,r:math.hypot(x/U-205,(y/U-325)/.8)>178
both=lambda x,y,r:off(x,y,r) and clear(x,y,r) and st.off(x,y,r) and fuji(x,y,r)
t=Town((X,Y,62*U),(*T(-72,-272),58*U),(*T(105,-292),22*U),(*T(-235,215),36*U),(*T(-395,-15),62*U),(*T(478,-22),30*U),(*T(462,72),52*U))
hero=lambda x,y:math.hypot(x-20,y+215)
H=lambda x,y:(20+min(1,max(0,(hero(x,y)-90)/170))*(rng.uniform(25,90)+125*math.exp(-((x+60)**2+(y-120)**2)/190**2)*rng.random()))*U
CX,CY=T(-265,-20); t.p.append((CX,CY,30*U)); co=lambda z:[(29*math.sin(math.pi*(.18+.8*z/204))**.6*math.cos(a)*1.05,25*math.sin(math.pi*(.18+.8*z/204))**.6*math.sin(a)) for a in (2*math.pi*i/18 for i in range(18))]
CT=xf(CX,CY,4,0,1.15); skin(CT,co,0,204,20,lin('#aab6cc'),1.1,.8,gap=(.1,.3))          # Mode Gakuen Cocoon Tower, 204 m, with its white web
for i in range(9):
    for s in (-1,1):
        p=None
        for k in range(13): z=k*17; c=co(min(z,203))[0][0]/1.05; a=2*math.pi*i/9+s*k*.24; q=(c*1.09*math.cos(a),c*.94*math.sin(a),z); p and beam(p,q,1.3,lin('#eef2fa'),CT); p=q
flood(CT,[(-50,-80,10),(50,-80,10)],(0,0,110),1.1e6,'#cfe0ff',75)
# neon streets of Shibuya and Shinjuku along the water on the left
for i in range(15):
    x=-398+i*20.5+rng.uniform(-2,2); y=-168-min(1,(i/6))*44-max(0,i-9)*5.5; w=rng.uniform(15,19)*U
    if t.free(bay,x*U,y*U,w*.55): t.p.append((x*U,y*U,w*.66)); neon(x,y,math.radians(-8 if i>4 else -18),w,rng.uniform(34,66)*U)
t.fill(bay,5200,H,(17,34),-8,both,make=rich,lit=.62,cool=.25); t.fill(isle,500,lambda x,y:rng.uniform(25,85)*U,(20,34),12,off,lit=.65,make=rich)
st.draw(bay,lambda x,y,r:off(x,y,r) and clear(x,y,r) and fuji(x,y,r) and math.hypot(x-CX,y-CY)>34*U,cars=.6); streetglow(t,bay,66,test=lambda x,y,r:fuji(x,y,r)); streetglow(t,isle,8)
# winter illuminations: an avenue of blue-lit trees up to the tower
for i in range(9):
    for s in (-1,1):
        x,y=-16+i*2+s*13,-338+i*8.2
        if inside(bay,x*U,y*U): bloom(x*U,y*U,10*U,('#4f7fe0','#6a9cf0')); [dot((x*U+rng.uniform(-4,4)*U,y*U-rng.uniform(0,4)*U,4+rng.uniform(4,10)*U),.5,rng.choice(('#6fb0ff','#bfe0ff'))) for _ in range(7)]
t.trees(bay,700,(7,13),test=lambda x,y,r:off(x,y,r) and st.off(x,y,r) and fuji(x,y,r) and not(abs(x/U)<18 and y<Y)); crowd(bay,320)
ship(230,-215,195,40,'#7a2f22'); ship(-250,-330,8,34,'#23466b','#ffffff')
yakata(-140,-400,8,40); yakata(60,-435,-10,40); yakata(170,-370,24,36,'#ffb04a'); yakata(350,-215,160,34); yakata(-60,-440,14,34,'#ffb04a'); barge(250,-330,-14); launch(310,-120,20)
done('tokyo',(170,-700,120),(-10,-150,110),42)
