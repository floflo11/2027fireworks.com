import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
U=begin(880)
INTL=lin('#d8432b'); WHITE=lin('#e6e1d6')
city=ground([(150,-60),(210,-130),(290,-190),(330,-300),(400,-400),(560,-160),(560,180),(330,430),(130,500),(20,380),(-10,250),(40,120),(95,20)],top='#3c443a')
marin=ground([(-540,-30),(-420,60),(-320,110),(-300,210),(-210,300),(-190,420),(-330,480),(-560,300)],top='#3a3f2c')
def hill(x,y,rx,ry,h,c,rot=0,base=3.5,M=None):
    n,m=40,12; o=rng.uniform(0,9); M=xf(x*U,y*U,0,math.radians(rot))
    S=[]
    for j in range(m+1):
        t=j/m; r=1-t; S.append([(rx*U*r*(1+.13*math.sin(3*a+o)+.07*math.sin(7*a+o*2))*math.cos(a),ry*U*r*(1+.13*math.sin(3*a+o)+.07*math.sin(7*a+o*2))*math.sin(a),base+h*(.5+.5*math.cos(math.pi*r))*(1+.09*math.sin(4*a+t*6)+.05*math.sin(9*a+o))) for a in (2*math.pi*i/n for i in range(n))])
    loft(M,S,lin(c),smooth=True)
for a in ((-430,170,125,85,165,20),(-330,290,125,100,215,-20),(-280,395,75,60,170,10),(-455,310,90,90,230,0),(-370,120,60,40,110,30)): hill(*a[:5],'#55603a',a[5])
for p in ((-300,-160,330),(-120,60,360),(-520,-120,380)): lamp('SPOT',T(*p),T(-370,240,60),2.6e6,'#a9b4e6',30,75)
# ---------- Golden Gate Bridge: 1280 m span, 227 m towers ----------
B=xf(*T(20,-55),0,math.radians(136)); 
suspension(B,1280,300,227,67,27,INTL,leg=(17,11),th=8,hang=17,sag=4,lamps='#ffb85a',portals=(.0,.28,.52,.75,.97),approach=0)
for s in (-1,1):
    for v in (-1,1):
        for z0,z1,w in ((0,67,1.35),(67,112,1.22),(112,155,1.1)): box(s*640,v*13.5,z0,17*w,11*w,z1-z0,INTL,B)
    box(s*640,0,-4,46,60,14,lin('#a39b8c'),B)
    flood(B,[(s*640+a*150,b*140,20) for a in (-1,1) for b in (-1,1)],(s*640,0,150),2.6e6,'#ffb98a',70)
    for z in (232,): [dot((s*640,v*13.5,z),1.3,'#ff3322',B) for v in (-1,1)]
for i in range(9): x=-560+i*140; flood(B,[(x,-120,14)],(x,0,80),6e5,'#ffb080',95)
# ---------- Transamerica Pyramid, 260 m ----------
X,Y=T(165,0); P=xf(X,Y,4,math.radians(18)); PY=lambda z:(lambda k:[(k*(-1+2*i/5),-k) for i in range(5)]+[(k,k*(-1+2*i/5)) for i in range(5)]+[(k*(1-2*i/5),k) for i in range(5)]+[(-k,k*(1-2*i/5)) for i in range(5)])(26.5*(1-z/262)+.4)
skin(P,PY,0,204,28,lin('#d9d5c9'),.62,.3,gap=(.12,.28)); rloft(P,[(PY(204)[5][0],PY(204)[5][0],204),(.3,.3,260)],lin('#f0ece0'))
for s in (-1,1): rloft(P,[(3,4.2,95,s*17,0),(3,4.2,170,s*10.5,0),(1,2,196,s*6.5,0)],lin('#d9d5c9'))
dot((0,0,263),2.4,'#fff6da',P); flood(P,ring(95,60,4,0),(0,0,190),8e5,'#fff2dc',65)
# ---------- Salesforce Tower, 326 m ----------
SX,SY=T(285,50); S=xf(SX,SY,4,.3); sf=lambda z:(lambda k:[(k*math.copysign(abs(math.cos(a))**.6,math.cos(a)),k*math.copysign(abs(math.sin(a))**.6,math.sin(a))) for a in (2*math.pi*i/20 for i in range(20))])(26*(1-.36*(z/326)**2.4))
skin(S,sf,0,290,32,lin('#8593a8'),.6,.6,gap=(.08,.22)); skin(S,sf,290,326,6,lin('#a9b8cc'),2,0,gap=(.1,.12),tint=lambda t:tuple(a+(b-a)*t for a,b in zip(lin('#ff5fa8'),lin('#5f9bff'))))
# ---------- Coit Tower on Telegraph Hill, the Ferry Building ----------
hill(120,75,58,50,84,'#3f5238',0); C=xf(*T(120,75),84); lathe([(8.5,0),(7.6,46),(8.6,47),(8.6,60),(7,60),(7,64)],WHITE,n=20,M=C); lathe([(8.7,50),(8.7,57)],lin('#ffd9a0'),n=20,M=C,b=W); flood(C,ring(60,0,4),(0,0,40),4e5,'#fff0d8',75)
F=xf(*T(212,-112),4,math.radians(-42)); box(0,0,0,200,22,17,WHITE,F); windows(0,0,0,200,22,17,F,1.1,fh=14,cw=9,cool=0,fill=(.5,.6)); box(0,0,17,10,10,42,WHITE,F); rloft(F,[(5.6,5.6,59),(3.8,3.8,60),(3.6,3.6,68),(.2,.2,76)],WHITE); flood(F,[(-60,-70,2),(0,-80,2),(60,-70,2)],(0,0,28),3.5e5,'#ffd9a0',90)
for d in range(4): R=F@Matrix.Rotation(d*math.pi/2,4,'Z')@Matrix.Translation((0,-5.2,49))@Matrix.Rotation(math.pi/2,4,'X'); K.add(ap(R,[(3.6*math.cos(math.pi*i/8),3.6*math.sin(math.pi*i/8),0) for i in range(16)]),[tuple(range(16))],tuple(v*.6 for v in lin('#fff3d0')))
hill(420,190,95,80,150,'#3f4a38',10); hill(300,300,80,70,100,'#3f4a38',0)
# ---------- Alcatraz ----------
A=smooth_poly([(x*U,y*U) for x,y in ((-215,-270),(-160,-300),(-105,-285),(-110,-245),(-175,-235))]); prism(A,-3,9,lin('#6d6452'),side=lin('#8a7d66')); hill(-160,-268,44,24,34,'#565340',-8,8)
AZ=xf(*T(-160,-268),38,math.radians(8)); box(0,0,0,86,24,15,lin('#cfc5b0'),AZ); windows(0,0,0,86,24,15,AZ,.9,fh=7,cw=5,cool=0,fill=(.4,.5)); lathe([(3,0),(2.2,26),(3,27),(3,30),(.2,33)],WHITE,-54,0,12,AZ); dot((-54,0,29),2.6,'#fff6da',AZ); shore(A,20); flood(AZ,[(-20,-90,-26),(40,-90,-26)],(0,0,6),3e5,'#ffd9a0',90)
# ---------- the city on its hills ----------
ground_z=lambda x,y:4
near=lambda x,y,r:(lambda q:not(abs(q.x)<960 and abs(q.y)<34+r))(B.inverted()@Vector((x,y,0)))
t=Town((X,Y,42*U*.8),(SX,SY,36*U*.8),(*T(120,75),50*U),(*T(212,-112),64*U),(*T(420,190),88*U),(*T(300,300),74*U))
VIC=[lin(c) for c in ('#e3c4b4','#cfdcd8','#e9dfb8','#c9b8d4','#d9d2c4','#b8cfe0')]
def vic(x,y,w,d,h,rot,lit,cool,z=4):
    if h>42*U: return high(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,z,rot); c=rng.choice(VIC); box(0,0,0,w,d,h,c,M); windows(0,0,0,w,d,h,M,.6,fh=6*U,cw=5.5*U,cool=.03,fill=(.45,.55)); rloft(M,[(w/2,d/2,h),(w/2,.3,h+5*U)],lin('#5a5450'))
t.fill(city,1900,lambda x,y:(11+rng.uniform(0,9)+max(0,math.exp(-((x-255)**2+(y-20)**2)/95**2)*rng.uniform(45,125)))*U,(15,26),18,near,make=vic,lit=.5,cool=.2,pad=.56)
for hx,hy,rx,hh in ((420,190,70,150),(300,300,58,100)):     # houses climbing the hills
    for i in range(70):
        a=rng.uniform(0,6.28); r=rng.uniform(.25,.85); x,y=(hx+rx*r*math.cos(a))*U,(hy+rx*.85*r*math.sin(a))*U
        if math.hypot(x,y)<common.TRAY_R-30*U: vic(x,y,13*U,12*U,rng.uniform(8,13)*U,a,.5,0,3+hh*(.5+.5*math.cos(math.pi*r*.95))-6)
t.trees(city,420,(7,12),test=near); t.trees(marin,160,(6,10),test=near)
beam((*T(420,190),150),(*T(420,190),150+128),4,lin('#d8d2c8')); dot((*T(420,190),282),2,'#ff3322')   # the mast on the hill
def sail(x,y,deg):
    M=xf(x*U,y*U,0,math.radians(deg),U*.9); prism([(-9,-2.6),(5,-2.6),(12,0),(5,2.6),(-9,2.6)],-1,2.6,WHITE,M); beam((1,0,2),(1,0,27),.6,WHITE,M); L.add(ap(M,[(-8,.2,5),(.6,.2,5),(.6,.2,26)]),[(0,1,2),(2,1,0)],WHITE); L.add(ap(M,[(1.6,0,4),(10.5,0,4),(1.4,0,22)]),[(0,1,2),(2,1,0)],WHITE); bulb((1,0,28),.9,(1,1,1),M); bulb((-7,0,5),1.1,lin('#ffcf80'),M)
sail(-20,-350,20); sail(70,-300,-15); sail(-330,-140,40); ship(120,-190,150,38,'#23466b','#ffffff'); ship(-60,120,30,34); ship(-300,-330,12,28)
finish('sanfrancisco',(-60,-850,170),(30,-60,120),36)
