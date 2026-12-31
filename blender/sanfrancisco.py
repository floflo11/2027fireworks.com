import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import detail_west as D_
from detail_west import Clay,sign,speck,PARTY,festoon,crowd,glow,road,beacon,glass,rooftop,partyboat,dome,archwall,sq,wheel,finish
U=begin(880)
INTL=lin('#d8432b'); WHITE=lin('#e6e1d6')
city=ground([(150,-60),(210,-130),(290,-190),(330,-300),(400,-400),(560,-160),(560,180),(330,430),(130,500),(20,380),(-10,250),(40,120),(95,20)],top='#3c443a')
marin=ground([(-540,-30),(-420,60),(-320,110),(-300,210),(-210,300),(-190,420),(-330,480),(-560,300)],top='#3a3f2c')
def hill(x,y,rx,ry,h,c,rot=0,base=3.5,M=None,rough=.5,pw=1.0): D_.hill(x,y,rx,ry,h,c,rot,base-.5,pw,rough)
for a in ((-430,170,125,85,165,20),(-330,290,125,100,215,-20),(-280,395,75,60,170,10),(-455,310,90,90,230,0),(-370,120,60,40,110,30)): hill(*a[:5],'#6f7a4e',a[5],rough=.8)
for p in ((-300,-160,330),(-120,60,360),(-520,-120,380)): lamp('SPOT',T(*p),T(-370,240,60),4.6e6,'#a9b4e6',30,75)
lamp('SPOT',T(-200,-120,60),T(-380,200,60),2.4e6,'#ffb98a',30,60)
# Sausalito: houses and lights climbing out of the water, oaks on the ridges
for i in range(230):
    x,y=rng.uniform(-530,-290),rng.uniform(20,330); z=D_.top(x,y,3)
    if 5<z<62 and inside(marin,x*U,y*U) and math.hypot(x,y)<492:
        if rng.random()<.42: Mh=xf(x*U,y*U,z-4,rng.uniform(-.5,.5)); w=rng.uniform(14,22); box(0,0,0,w,w*.8,rng.uniform(11,17),lin(rng.choice(('#d9c4a8','#c8b090','#e4dcc8','#b8a89c'))),Mh); windows(0,0,1,w,w*.8,13,Mh,1.1,fh=8,cw=6,cool=0,fill=(.5,.5))
        else: tree(x*U,y*U,rng.uniform(9,14)*U*.8,z-2)
# ---------- Golden Gate Bridge: 1280 m span, 227 m towers ----------
B=xf(*T(20,-55),0,math.radians(136)); 
suspension(B,1280,300,227,67,27,INTL,leg=(17,11),th=8,hang=17,sag=4,lamps='#ffb85a',portals=(.0,.28,.52,.75,.97),approach=0)
for s in (-1,1): # side-span cables in short pieces, so the rim trims them neatly
    for v in (-1,1):
        for i in range(16): f0,f1=i/16,(i+1)/16; beam((s*(640+300*f0),v*13.5,227+(68-227)*f0),(s*(640+300*f1),v*13.5,227+(68-227)*f1),2.6,INTL,B)
for s in (-1,1):
    for v in (-1,1):
        for z0,z1,w in ((0,67,1.35),(67,112,1.22),(112,155,1.1)): box(s*640,v*13.5,z0,17*w,11*w,z1-z0,INTL,B)
    box(s*640,0,-4,46,60,14,lin('#a39b8c'),B)
    flood(B,[(s*640+a*150,b*140,20) for a in (-1,1) for b in (-1,1)],(s*640,0,150),3.4e6,'#ffb98a',70)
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
KP=[]
for x,y,w_,d_,h,c,cr,tp,ch in ((215,45,50,40,237,'#5a4238','#ffb35c',1,.3),(318,20,30,30,245,'#8fa4bc','#dcebff',.8,.5),(255,-15,30,34,197,'#a8b0bc','#ffd9a0',.92,0),(330,85,32,30,212,'#6f8aa6','#5fd0ff',1,.3),(240,110,34,34,184,'#b8a890','#ffd9a0',.86,0),(200,100,30,30,150,'#8a8f9c',None,1,0),(290,125,30,30,176,'#7a869c','#ff9ad0',1,0),(350,-15,30,28,168,'#a09484','#ffd9a0',1,0)): glass(*T(x,y),w_,d_,h,.3,c,.4,.64,cr,tp,ch); KP.append((*T(x,y),30))
# ---------- Coit Tower on Telegraph Hill, the Ferry Building ----------
hill(120,75,58,50,84,'#3f5238',0); C=xf(*T(120,75),84); lathe([(8.5,0),(7.6,46),(8.6,47),(8.6,60),(7,60),(7,64)],WHITE,n=20,M=C); lathe([(8.7,50),(8.7,57)],lin('#ffd9a0'),n=20,M=C,b=W); flood(C,ring(60,0,4),(0,0,40),4e5,'#fff0d8',75)
F=xf(*T(212,-112),4,math.radians(-42)); box(0,0,0,200,22,17,WHITE,F); windows(0,0,0,200,22,17,F,1.1,fh=14,cw=9,cool=0,fill=(.5,.6)); box(0,0,17,10,10,42,WHITE,F); rloft(F,[(5.6,5.6,59),(3.8,3.8,60),(3.6,3.6,68),(.2,.2,76)],WHITE); flood(F,[(-60,-70,2),(0,-80,2),(60,-70,2)],(0,0,28),3.5e5,'#ffd9a0',90)
for d in range(4): R=F@Matrix.Rotation(d*math.pi/2,4,'Z')@Matrix.Translation((0,-5.2,49))@Matrix.Rotation(math.pi/2,4,'X'); K.add(ap(R,[(3.6*math.cos(math.pi*i/8),3.6*math.sin(math.pi*i/8),0) for i in range(16)]),[tuple(range(16))],tuple(v*.6 for v in lin('#fff3d0')))
hill(420,190,95,80,150,'#3f4a38',10); hill(300,300,80,70,100,'#3f4a38',0)
# ---------- the Palace of Fine Arts, drawn a little large ----------
PF=xf(*T(238,-196),4,math.radians(-36),1.55); oc=lin('#d8a878'); lathe([(15,24),(15.6,26),(14,28),(14,31)],oc,0,0,8,PF); lathe([(13.6*math.cos(math.pi/2*i/8),31+12*math.sin(math.pi/2*i/8)) for i in range(8)]+[(.01,43)],lin('#d88a5a'),0,0,24,PF)
for i in range(8):
    a=2*math.pi*(i+.5)/8; c,q=math.cos(a),math.sin(a); [beam((14.5*math.cos(a+v),14.5*math.sin(a+v),0),(14.5*math.cos(a+v),14.5*math.sin(a+v),24),2,oc,PF) for v in (-.13,.13)]; box(16.6*c,16.6*q,0,2.4,2.4,18,oc,PF)
for i in range(22): a=math.pi*(.02+.96*i/21); c,q=math.cos(a),math.sin(a); beam((42*c,2+26*q,0),(42*c,2+26*q,13),1.7,oc,PF); i<21 and (lambda a2:beam((42*c,2+26*q,14),(42*math.cos(a2),2+26*math.sin(a2),14),2.6,oc,PF))(math.pi*(.02+.96*(i+1)/21))
lamp('POINT',PF@Vector((0,0,10)),None,1.5e5,'#ffb45a',5); flood(PF,[(-30,-44,2),(0,-50,2),(30,-44,2)],(0,0,22),2.0e5,'#ffc27a',85)
# ---------- Pier 39, its tree and carousel; ferries' piers fan out from the Embarcadero ----------
for i,(x,y) in enumerate(((190,-140),(172,-116),(256,-176))):
    Pq=xf(*T(x,y),0,math.radians(-126)); box(40*U*.6,0,-2,60*U,14*U,6.4,lin('#7a6a54'),Pq); box(26*U,0,4,40*U,9*U,11,lin(('#c8b89a','#b8c4c8','#d8a88a')[i]),Pq); windows(26*U,0,3,40*U,9*U,12,Pq,1.5,fh=9,cw=7,cool=0,fill=(.6,.6)); [dot(((2+j*7)*U,v*7*U,9),.9,'#ffd08a',Pq) for j in range(8) for v in (-1,1)]
# ---------- the Painted Ladies on their hill, and Lombard Street's zigzag ----------
PL=(('#7fb4d8','#f4f0e0'),('#e8d88a','#c8604a'),('#d88a9a','#f4ece0'),('#8fc4a0','#e8e0c8'),('#b8a0d8','#f0e8f0'),('#e8a878','#f4ecdc'),('#a8c8d8','#e0d8c0'))
for i,(c1,c2) in enumerate(PL):
    x,y=352+i*11.5,82-i*1.5; z=D_.top(x,y,3); V_=xf(x*U,y*U,z-3,math.radians(-6),U*1.35); a_,b_=lin(c1),lin(c2); box(0,0,0,7,11,11+i%2,a_,V_); L.add(ap(V_,[(-3.8,-6,11),(3.8,-6,11),(0,-6,17),(-3.8,5.6,11),(3.8,5.6,11),(0,5.6,17)]),[(0,1,2),(1,4,5,2),(3,0,2,5)],[b_,lin('#6a5a54'),lin('#6a5a54')]); prism([(-3.2,-5.4),(-2.6,-7),(-.4,-7),(.2,-5.4)],0,10,b_,V_)
    for zz in (2,6): W.add(ap(V_,[(-2.5,-7.2,zz),(-.5,-7.2,zz),(-.5,-7.2,zz+2.6),(-2.5,-7.2,zz+2.6)]),[(0,1,2,3)],lin('#ffc878')); W.add(ap(V_,[(1.2,-5.8,zz),(2.8,-5.8,zz),(2.8,-5.8,zz+2.6),(1.2,-5.8,zz+2.6)]),[(0,1,2,3)],lin('#ffb45a'))
    lamp('POINT',V_@Vector((0,-13,6)),None,2.4e4,'#ffd9a0',2)
p=None
for i in range(33): f=i/32; x=120+7*math.sin(i*1.57)*(1-.2*f); y=72-46*(.35+.6*f); z=D_.top(x,y,3)+3; q=(x*U,y*U,z); p and beam(p,q,2.4,lin('#ff5a3a' if i%2 else '#ffe2b0'),b=K); p=q
# ---------- Alcatraz ----------
A=smooth_poly([(x*U,y*U) for x,y in ((-215,-270),(-160,-300),(-105,-285),(-110,-245),(-175,-235))]); prism(A,-3,9,lin('#6d6452'),side=lin('#8a7d66')); hill(-160,-268,44,24,34,'#565340',-8,8)
AZ=xf(*T(-160,-268),38,math.radians(8)); box(0,0,0,86,24,15,lin('#cfc5b0'),AZ); windows(0,0,0,86,24,15,AZ,.9,fh=7,cw=5,cool=0,fill=(.4,.5)); lathe([(3,0),(2.2,26),(3,27),(3,30),(.2,33)],WHITE,-54,0,12,AZ); dot((-54,0,29),2.6,'#fff6da',AZ); shore(A,20); flood(AZ,[(-20,-90,-26),(40,-90,-26)],(0,0,6),4.5e5,'#ffd9a0',90); [box(x_,-22,-14,16,12,12,lin('#b8a88c'),AZ) or windows(x_,-22,-14,16,12,12,AZ,1.2,fh=8,cw=5,cool=0,fill=(.5,.5)) for x_ in (-30,0,30)]; beam((44,8,-6),(44,8,22),2.4,WHITE,AZ); lathe([(4.6,22),(4.6,28),(.2,31)],lin('#c8bca4'),44,8,10,AZ); lamp('SPOT',T(-300,-420,120),T(-160,-268,20),9e5,'#a9b4e6',20,40)
# ---------- the city on its hills ----------
ground_z=lambda x,y:4
near=lambda x,y,r:(lambda q:not(abs(q.x)<960 and abs(q.y)<34+r))(B.inverted()@Vector((x,y,0)))
t=Town(*KP,(*T(238,-196),52*U),(*T(386,78),46*U),(X,Y,42*U*.8),(SX,SY,36*U*.8),(*T(120,75),50*U),(*T(212,-112),64*U),(*T(420,190),88*U),(*T(300,300),74*U))
VIC=[lin(c) for c in ('#e3c4b4','#cfdcd8','#e9dfb8','#c9b8d4','#d9d2c4','#b8cfe0')]
def vic(x,y,w,d,h,rot,lit,cool,z=4):
    if h>42*U: return high(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,z,rot); c=rng.choice(VIC); box(0,0,0,w,d,h,c,M); windows(0,0,0,w,d,h,M,.6,fh=6*U,cw=5.5*U,cool=.03,fill=(.45,.55)); rloft(M,[(w/2,d/2,h),(w/2,.3,h+5*U)],lin('#5a5450'))
road(t,[(200,-95),(270,-155),(325,-245)],11,16); road(t,[(180,-90),(250,40),(300,170),(330,260)],12,16); road(t,[(140,-20),(100,60),(80,200),(110,380)],10,18); road(t,[(300,-140),(370,-20),(450,80)],11,18); road(t,[(400,-300),(420,-150),(500,-40)],11,18)
t.fill(city,2900,lambda x,y:(11+rng.uniform(0,9)+max(0,math.exp(-((x-255)**2+(y-20)**2)/95**2)*rng.uniform(45,125)))*U,(15,26),18,near,make=vic,lit=.5,cool=.2,pad=.56)
for hx,hy,rx,hh in ((420,190,70,150),(300,300,58,100)):     # houses climbing the hills
    for i in range(70):
        a=rng.uniform(0,6.28); r=rng.uniform(.25,.85); x,y=(hx+rx*r*math.cos(a))*U,(hy+rx*.85*r*math.sin(a))*U
        if math.hypot(x,y)<common.TRAY_R-30*U: vic(x,y,13*U,12*U,rng.uniform(8,13)*U,a,.5,0,D_.top(x/U,y/U)-5)
glow(t,city,150,9e3,'#ffb668',13,27,near); crowd(city,240,14,lambda x,y,r:near(x,y,r)); t.trees(city,420,(7,12),test=near); [tree(x*U,y*U,rng.uniform(8,14)*U,z-2) for x,y,z in [(x,y,D_.top(x,y,0)) for x,y in [(rng.uniform(300,480),rng.uniform(120,360)) for _ in range(150)]] if z>40 and math.hypot(x,y)<480]
Z=xf(*T(420,190),D_.top(420,190)-4,.3); lg=[(2*math.pi*i/3) for i in range(3)]; sr=lambda z:22-15*min(1,z/150)+(9*(z-150)/110 if z>150 else 0)   # Sutro Tower, pinched at the waist
for a in lg:
    p=None
    for i in range(14): z=i*20; q=(sr(z)*math.cos(a),sr(z)*math.sin(a),z); p and beam(p,q,3.2,lin('#d8583a' if (i//2)%2 else '#eee8e0'),Z); p=q
    dot((*p[:2],264),1.5,'#ff3322',Z); dot((sr(150)*math.cos(a),sr(150)*math.sin(a),150),1.2,'#ff3322',Z)
for z in (50,100,150,205): [beam((sr(z)*math.cos(a),sr(z)*math.sin(a),z),(sr(z)*math.cos(b),sr(z)*math.sin(b),z),2.4,lin('#eee8e0'),Z) for a,b in zip(lg,lg[1:]+lg[:1])]
flood(Z,[(-90,-120,10),(90,-120,10)],(0,0,150),9e5,'#ffd0b0',60)   # the mast on the hill
sail=lambda x,y,d:D_.yacht(x,y,d,.95)
sail(-20,-350,20); sail(70,-300,-15); sail(-330,-140,40); ship(120,-190,150,38,'#23466b','#ffffff'); ship(-60,120,30,34); partyboat(-300,-345,12,40,'#f4f1ea',PARTY); partyboat(60,-420,-6,44,'#23466b',('#ffd27a','#ff5a3a','#ffffff')); sail(-90,-400,14); sail(170,-330,-20); ship(-250,-60,30,30,'#f0f0f0','#ffffff')
finish('sanfrancisco',(-60,-850,170),(30,-60,120),36)
