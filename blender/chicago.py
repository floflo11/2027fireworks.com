import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_west import *
U=start(760)
city=ground([(-560,-20),(-440,-130),(-300,-175),(-120,-190),(60,-200),(80,-110),(110,-105),(125,-205),(260,-200),(400,-160),(560,-50),(460,360),(100,560),(-300,480),(-540,200)])
box(0,0,-3,*T(24,420),6.5,lin('#0c1a2c'),xf(*T(97,90),0))   # the river
BK=lin('#3a3d44')
# ---------- Willis Tower, 442 m (527 m with antennas): nine bundled tubes ----------
WX,WY=T(-170,-40); Q=xf(WX,WY,4,.1); s=22.9
HT=[[205,368,270],[442,442,368],[270,368,205]]
for i in range(3):
    for j in range(3): R=Q@Matrix.Translation(((i-1)*s,(j-1)*s,0)); skin(R,lambda z:sq(s/2-.1,k=4),0,HT[j][i],int(HT[j][i]/8),BK,.6,.25,gap=(.14,.26)); box(0,0,HT[j][i],s*1.0,s*1.0,2.2,lin('#6a6f7a'),R)
for x in (-s,0): lathe([(3,442),(2.4,480),(1.2,482),(.6,527)],lin('#f4f4f6'),x,0,10,Q); [dot((x,-3.2,z),1.3,('#ffffff','#ff3b30','#4dff88')[z//9%3],Q) for z in range(446,525,9)]; dot((x,0,530),2,'#ff3322',Q)
for z in (204,269,367,440): box(0,0,z-4,s*3+.8 if z<210 else s*2.0,s*3+.8 if z<210 else s*3+.6,1.4,lin('#ffe2b0'),Q,b=K) if z<210 else None
flood(Q,ring(150,30,4,0),(0,0,250),2e6,'#cfdcff',60); flood(Q,ring(80,380,4),(0,0,480),7e5,'#ffffff',60)
# ---------- 875 North Michigan (the Hancock), 344 m, 457 m with antennas ----------
JX,JY=T(270,-20); J=xf(JX,JY,4,-.06); a=lambda z:(40-15.5*z/344,25-9.8*z/344); skin(J,lambda z:sq(*a(z)),0,344,42,lin('#2c2e34'),.62,.1,gap=(.14,.28))
for n in range(5):
    z0,z1=n*62+6,(n+1)*62+6; (x0,y0),(x1,y1)=a(z0),a(z1); e=.8
    for v in (-1,1): beam((-x0,v*(y0+e),z0),(x1,v*(y1+e),z1),2.4,lin('#8f939c'),J); beam((x0,v*(y0+e),z0),(-x1,v*(y1+e),z1),2.4,lin('#8f939c'),J); beam((v*(x0+e),-y0,z0),(v*(x1+e),y1,z1),2.4,lin('#8f939c'),J); beam((v*(x0+e),y0,z0),(v*(x1+e),-y1,z1),2.4,lin('#8f939c'),J); beam((-x1,v*(y1+e),z1),(x1,v*(y1+e),z1),2,lin('#8f939c'),J)
rloft(J,[(25,15.8,338),(24.8,15.6,343)],lin('#ffffff'),b=K); [lathe([(2.4,344),(2,400),(1,402),(.6,457)],lin('#f0f0f2'),x,0,8,J) or [dot((x,-3,z),1.2,'#ff3b30' if z//10%2 else '#ffffff',J) for z in range(350,455,10)] for x in (-12,12)]
flood(J,ring(120,20,4),(0,0,170),1.6e6,'#d8dcf0',65)
# ---------- Trump Tower shape by the river, Aon Center, Marina City, Crain diamond ----------
def slab(x,y,secs,c,lit,cool,rot=0):
    P=xf(*T(x,y),4,rot); z=0
    for a_,b_,h in secs: skin(P,lambda q,a_=a_,b_=b_:sq(a_,b_),z,h,max(3,int((h-z)/8)),lin(c),lit,cool,gap=(.1,.28)); z=h
    return P
P=slab(150,-60,((34,18,70),(30,17,150),(26,15,250),(16,13,357)),'#8fa4c0',.6,.7,.15); lathe([(4,357),(3,385),(.7,423)],lin('#dfe8f4'),n=10,M=P); dot((0,0,425),1.8,'#ffffff',P)
Ao=slab(20,-10,((29,29,346),),'#e4e2dc',.55,.2); flood(Ao,ring(110,150,4,0),(0,0,300),5.5e5,'#ffe9c8',62); [box(sx*29.6*(sy==0),sy*29.6*(sx==0),336,1.2 if sy==0 else 58,1.2 if sx==0 else 58,9,lin(c),Ao,b=K) for sx,sy,c in ((0,-1,'#5f9bff'),(1,0,'#ffffff'),(-1,0,'#ffffff'),(0,1,'#5f9bff'))]
for dx in (0,30):
    N=xf(*T(52+dx,-128),4)
    lathe([(8,0),(8,179),(5,190)],lin('#b8b0a0'),n=16,M=N)
    for f in range(50): z=6+f*3.4; c=lin('#cfc6b4'); prism([((16.5+(1.7 if i%2 else 0))*math.cos(math.pi*i/16),(16.5+(1.7 if i%2 else 0))*math.sin(math.pi*i/16)) for i in range(32)],z,z+1.1,c,N); [rng.random()<.6 and dot((15.4*math.cos(q),15.4*math.sin(q),z+2.2),.85,'#ffc27a' if f>16 else '#ff9a4a',N) for q in (math.pi*i/8 for i in range(16))]
D=xf(*T(-55,-95),4,.7); skin(D,lambda z:sq(21),0,140,18,lin('#dcdcd8'),.5,.2); loft(D,[rect(21,21,140),[(-21,-21,140),(21,-21,152),(21,21,177),(-21,21,152)]],lin('#ffffff'))
beam((-21,-21,141),(21,21,178),1.4,lin('#ffe2b0'),D,b=K)
# ---------- Cloud Gate (the Bean, drawn 3 times real size) ----------
G=xf(*T(-75,-165),4,0,3.0); S=[]
for j in range(13): th=math.pi*j/12; S.append([(10*math.sin(th)*math.cos(q),6.4*math.sin(th)*math.sin(q),max(.25,5.2-5.2*math.cos(th)*1.0-(2.6*math.exp(-(10*math.sin(th)*math.cos(q)/4.5)**2) if j>9 else 0)+(2.8*math.exp(-(10*math.sin(th)*math.cos(q)/4)**2) if j<6 else 0))) for q in (2*math.pi*i/26 for i in range(26))])
loft(G,S,lin('#dfe8f4'),smooth=True); flood(G,[(-14,-20,1),(14,-20,1),(0,-24,6)],(0,0,5),8e4,'#cfe0ff',80); [dot((12*math.cos(q),8.5*math.sin(q),.7),.3,'#ffc470',G) for q in (2*math.pi*i/18 for i in range(18))]
# ---------- Wrigley Building and Tribune Tower at the bridge ----------
KP=[]
w=lin('#f0ece0'); M=xf(*T(128,-150),4,.12,1.15); box(0,0,0,52,28,62,w,M); windows(0,0,0,52,28,62,M,.7,fh=5.6,cw=4.4,cool=.05,fill=(.42,.62)); box(0,0,62,54,30,2,w,M); box(0,0,64,15,15,34,w,M); windows(0,0,64,15,15,20,M,.8,fh=6,cw=4,cool=0,fill=(.4,.6)); KP.append((*T(128,-150),34))
for d in range(4): F=M@Matrix.Rotation(d*math.pi/2,4,'Z')@Matrix.Translation((0,-7.8,90))@Matrix.Rotation(math.pi/2,4,'X'); K.add(ap(F,[(5*math.cos(math.pi*i/10),5*math.sin(math.pi*i/10),0) for i in range(20)]),[tuple(range(20))],tuple(v*.55 for v in lin('#fff3d0'))); beam((0,0,.4),(0,4.2,.4),.7,lin('#222222'),F); beam((0,0,.4),(-1.4,2.8,.4),.9,lin('#222222'),F)
rloft(M,[(8.4,8.4,98),(6,6,100),(5.4,5.4,110),(3,3,112),(2.8,2.8,120),(.2,.2,132)],w); flood(M,[(-34,-50,2),(0,-54,2),(34,-50,2)],(0,0,56),1.4e5,'#fff0dc',80); flood(M,[(-20,-30,66),(20,-30,66)],(0,0,100),5e4,'#fff0d8',70)
M=xf(*T(186,-128),4,-.05,1.1); q=lin('#cfc4ae'); box(0,0,0,34,30,96,q,M); windows(0,0,0,34,30,96,M,.7,fh=6,cw=3.9,cool=.05,fill=(.36,.7)); lathe([(11,96),(11,122),(12,123),(9,126),(8,134),(.3,141)],q,0,0,8,M); KP.append((*T(186,-128),28))
for i in range(8): a=2*math.pi*(i+.5)/8; beam((16*math.cos(a),15*math.sin(a),100),(10.5*math.cos(a),10.5*math.sin(a),118),1.4,q,M); rloft(M,[(1.2,1.2,96,16*math.cos(a),15*math.sin(a)),(.1,.1,112,16*math.cos(a),15*math.sin(a))],q)
flood(M,ring(34,84,4),(0,0,122),7e4,'#ffd9a0',80); [beam((x,-15.6,2),(x,-15.6,94),.9,lin('#e4dac4'),M) for x in (-15,-9,-3,3,9,15)]
# ---------- St Regis, 365 m: three wavering towers of teal glass; and Aqua beside it ----------
for i,(dx,h,c) in enumerate(((-30,248,'#5f9aa8'),(0,300,'#5390a6'),(30,365,'#4a86a4'))):
    G=xf(*T(211,-62),4,-.12)@xf(dx,(-6,0,6)[i],0); pr=lambda z,i=i:15+3.2*math.sin(2*math.pi*(z/104+.5*(i%2))); skin(G,lambda z:[(x*pr(z)/15,y*pr(z)/15) for x,y in sq(15,15,4)],0,h,int(h/6),lin(c),.66,.6,gap=(.08,.24)); [beam(p_,q_,1.1,lin('#8fe8ff'),G,b=K) for p_,q_ in (((-pr(h),-pr(h),h+.6),(pr(h),-pr(h),h+.6)),)]
dot((*T(241,-60),374),1.6,'#ff3322'); KP.append((*T(211,-62),62))
G=xf(*T(-5,-85),4,.1)
for f in range(48): z=f*5.4; k=lambda x,s_:14+2.6*math.sin(x*.21+f*.33+s_)*math.sin(f*.12+x*.05); prism([(x,-k(x,0)) for x in range(-22,23,4)]+[(x,k(x,2)) for x in range(22,-23,-4)],z,z+.9,lin('#e6e8ee'),G)
skin(G,lambda z:sq(20.5,11.6,5),0,259,48,lin('#5f7f98'),.66,.5,gap=(.08,.3)); KP.append((*T(-5,-85),30))
# ---------- more of the skyline ----------
for x,y,w_,d_,h,c,cr,tp,ch in ((-110,-20,34,34,290,'#a8746a','#ffd27a',.86,.35),(-225,-85,30,34,293,'#7f9fb8','#5fd0ff',1,.3),(-60,20,40,30,220,'#8a8f98','#ffffff',1,0),(85,30,30,30,262,'#b8a58e','#ffb35c',.82,0),(-250,20,30,28,210,'#5f748c','#bcd8ff',.94,0),(205,40,30,30,265,'#c0b39c','#ffd9a0',.8,0),(330,-60,28,26,200,'#a08c7a','#ffd9a0',1,0),(318,60,30,28,232,'#7f8fa8','#bcd8ff',.9,.4),(-320,-20,28,28,165,'#6a7a90',None,1,0),(-20,75,30,30,240,'#4a5468','#ff9a5a',1,.5)): glass(*T(x,y),w_,d_,h,.08,c,.4,.62,cr,tp,ch); KP.append((*T(x,y),28))
# ---------- Millennium Park: the bandshell, the rink, the tree; Buckingham Fountain ----------
M=xf(*T(-8,-152),4,0,1.35); box(0,8,0,38,12,12,lin('#c8a070'),M); box(0,1.8,1,30,1,10,lin('#ffc070'),M,b=W); g=Clay()
for i,(x,z,r_,y_) in enumerate(((-17,13,7,0),(-10,20,8,-3),(0,24,9.5,-5),(10,20,8,-3),(17,13,7,0),(-22,6,5,1),(22,6,5,1))): g.rings([[(x+r_*math.cos(a)*(1+.18*t),y_+4-9*t-2.5*math.sin(a)*t,z+r_*.72*math.sin(a)*(1-.2*t)+3*t*t) for a in [2*math.pi*j/12 for j in range(12)]] for t in (0,.5,1)][::-1])
g.fuse(M,lin('#e4eaf4'),.5,1,2600); flood(M,[(-24,-34,2),(24,-34,2)],(0,0,17),1.1e5,('#8f9bff'),85); flood(M,[(0,-40,2)],(0,0,17),8e4,'#ff9ad0',85)
for i in range(-3,4): p=None; [(lambda q_,p_:p_ and beam(p_,q_,.7,lin('#cfd6e2'),M))((i*9*(1-.0*j)+0,-6-j*5.5,17*math.sin(math.pi*(1-j/8)*.5+.0)),(i*9,-6-(j-1)*5.5,17*math.sin(math.pi*(1-(j-1)/8)*.5)) if j else None) for j in range(9)]
for i in range(150): speck((rng.uniform(-26,26),rng.uniform(-48,-6),rng.uniform(1.4,2)),.5,rng.choice(('#ffe2b8','#ffffff','#bcd8ff','#ff9ac0')),M)
M=xf(*T(-118,-168),4,0,1.5); lathe([(18,0),(18,1.6),(16.6,1.6),(16.6,1)],lin('#d8b8a8'),0,0,28,M); lathe([(16.4,1.1),(.2,1.2)],lin('#3f8fd0'),0,0,28,M,W); lathe([(7.5,1),(7.5,4.6),(2.4,4.8),(2.2,7.6),(4.2,8),(4.2,8.6),(.8,8.8)],lin('#e0c8b8'),0,0,20,M)
for i in range(16):
    a=2*math.pi*i/16; c,q_=math.cos(a),math.sin(a); P_=[(r_*c,r_*q_,z) for r_,z in ((15.5,1.6),(13,6.6),(10,8.2),(7,5))]; [beam(p_,n_,.4,lin(('#8fd8ff','#ff9ae0','#b8a0ff')[i%3]),M,b=K) for p_,n_ in zip(P_,P_[1:])]
beam((0,0,8),(0,0,24),1.1,lin('#dff4ff'),M,b=K); [beam((0,0,23),(3.6*math.cos(a),3.6*math.sin(a),14),.5,lin('#bfe6ff'),M,b=K) for a in [2*math.pi*i/8 for i in range(8)]]; lamp('POINT',M@Vector((0,-8,9)),None,6e4,'#a8c8ff',3)
M=xf(*T(-42,-172),4,0,1.2)
for i in range(6): z=2+i*5; k=10*(1-i/6.6); lathe([(k,z),(k*.5,z+6),(.05,z+8)],lin('#1f5a34'),0,0,12,M); [dot((k*1.03*math.cos(a+i*.4),k*1.03*math.sin(a+i*.4),z+.3),.85,PARTY[(j+i)%6],M) for j,a in enumerate([2*math.pi*j/(12-i) for j in range(12-i)])]
dot((0,0,37),2.2,'#fff4c0',M)
# ---------- the Field Museum, the planetarium, the CHICAGO marquee ----------
M=xf(*T(-300,-135),4,.12,1.2); w=lin('#e6dfcc'); box(0,0,0,130,40,16,w,M); box(0,-6,0,40,44,20,w,M); [beam((-58+i*5.3,-21.6,0),(-58+i*5.3,-21.6,14),1.6,lin('#f2ecdc'),M) for i in range(23) if abs(-58+i*5.3)>22]; [beam((-15+i*6,-30,0),(-15+i*6,-30,18),2.2,lin('#f2ecdc'),M) for i in range(6)]; L.add(ap(M,[(-21,-31,20),(21,-31,20),(0,-31,29),(-21,10,20),(21,10,20),(0,10,29)]),[(0,1,2),(1,4,5,2),(3,0,2,5)],w); windows(0,0,1,130,40,15,M,1,fh=12,cw=5.3,cool=0,fill=(.4,.7)); flood(M,[(-50,-56,2),(0,-62,2),(50,-56,2)],(0,0,10),1.5e5,'#ffd9a0',95); KP+=[(*T(-300+k*28,-135),30) for k in (-2,-1,0,1,2)]
M=xf(*T(30,-108),4,.05); box(0,0,0,30,26,34,lin('#a8483a'),M); windows(0,0,8,30,26,26,M,.7,fh=6,cw=5,cool=0); box(-10,-14,8,7,2,46,lin('#c8202c'),M); [sign(M@xf(-10,-15.6,46.5-6*i),ch_,5,'#ffe9b0',.4) for i,ch_ in enumerate('CHICAGO')]; [dot((-10+v*3.8,-15.4,9+i*2.5),.6,'#ffd27a',M) for v in (-1,1) for i in range(19)]; box(4,-16,7,20,6,5,lin('#ffe0a0'),M,b=K); KP.append((*T(30,-108),24))
# ---------- the river's red bascule bridges ----------
for y in (-183,-142,-100,-55,-5):
    M=xf(*T(97,y),0); box(0,0,8,38*U,9*U,1.6,lin('#8a2f2a'),M)
    for v in (-1,1):
        p=None
        for i in range(9): x=(-16+4*i)*U; q_=(x,v*4.4*U,9.6+5.5*abs(math.cos(math.pi*i/8))*1.0+1.5); p and beam(p,q_,1.4,lin('#b8433a'),M); beam((x,v*4.4*U,9),q_,.9,lin('#b8433a'),M); p=q_; i%2==0 and dot((x,v*4.6*U,18),.7,'#ffd08a',M)
        [box(v*17*U,k*5*U,4,5*U,4*U,15,lin('#d8cdb4'),M) for k in (-1,1)]
    [box(rng.uniform(-14,14)*U,v*2*U,10,5,2.4,2.2,lin('#fff2d8' if v<0 else '#ff3a26'),M,b=K) for v in (-1,1) for _ in range(3)]
for i in range(30): y=-190+i*9; [dot((*T(97+v*13.4,y),9),.8,'#ffc67a') for v in (-1,1)]
# ---------- Navy Pier and its wheel, 60 m ----------
N=xf(*T(300,-262),0,math.radians(-72)); box(0,0,-3,190*U*.9,52*U*.8,8,lin('#8b8070'),N); box(-20*U,0,5,110*U,20*U,16,lin('#c98a62'),N); windows(-20*U,0,4,110*U,20*U,16,N,1.5,fh=12,cw=9,cool=0,fill=(.6,.7)); [dot((-80*U+i*9*U,v*20*U,10),1,'#ffd08a',N) for i in range(19) for v in (-1,1)]
wheel(xf(*T(290,-228),5,.05),30*1.5,52,('#5f9bff','#ffffff','#ff5a6a'),7,20)
# ---------- the rest ----------
t=Town(*KP,(WX,WY,52*U*.8),(JX,JY,50*U*.8),(*T(150,-60),42*U*.8),(*T(20,-10),42*U*.8),(*T(67,-128),40*U),(*T(-55,-95),32*U*.8),(*T(-75,-165),36*U)); tst=clear((WX,WY,36*U),(JX,JY,40*U),(*T(-75,-165),26*U),(*T(67,-128),30*U),(*T(150,-60),28*U)); ok=lambda x,y,r:tst(x,y,r) and abs(x/U-97)>14+r/U and not(-160<x/U<40 and y/U<-122)
road(t,[(-430,-80),(-330,-105),(-160,-112),(40,-118)],13,18); road(t,[(-135,-105),(-130,40),(-120,220)],11,18); road(t,[(180,-190),(178,-60),(180,120)],11,18); road(t,[(300,-160),(300,20),(290,200)],11,18)
t.fill(city,2800,lambda x,y:(rng.uniform(18,45)+rng.uniform(25,140)*math.exp(-((x-20)**2/210**2+(y-20)**2/110**2)))*U,(16,29),4,ok,cool=.3); glow(t,city,125,8e3,'#ffb668',13,30,lambda x,y,r:abs(x/U-97)>16); crowd(city,320,14); t.trees(city,420,(7,12),test=lambda x,y,r:abs(x/U-97)>14 and math.hypot(x/U+75,y/U+165)>30)
for a in ((-60,-330,10),(80,-300,-12),(-180,-290,16),(180,-390,6),(-280,-250,-20),(20,-420,14)): yacht(*a)
ship(97,-60,90,30,'#a8322a','#ffe9c0'); partyboat(-130,-390,174,40,'#f0f0f0',PARTY); ship(97,-120,90,26,'#f0f0f0','#ffe9c0'); partyboat(120,-345,8,36,'#23466b',('#5f9bff','#ffffff','#ff5a6a')); ship(200,-280,20,32)
finish('chicago',(-30,-800,140),(30,0,180),37)
