import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(690); accents('#8fffe0','#ffd9a0','#ff8fc4','#7fd4ff')
land_=ground([(-540,-150),(-400,-235),(-180,-255),(40,-270),(230,-245),(420,-210),(560,-90),(460,360),(100,560),(-300,480),(-540,200)],top='#4a4a4c'); quay(land_); skylight(.58)
JADE=lin('#6fa89a')
# ---------- Taipei 101, 508 m ----------
X,Y=T(30,-85); M=xf(X,Y,4,.12)
box(0,-6,0,118,96,26,lin('#8c9a94'),M); windows(0,-6,0,118,96,26,M,1,fh=8,cw=7,cool=.1)
skin(M,lambda z:sq(31-7.5*z/113),0,113,14,JADE,.7,.35,gap=(.12,.25)); z=113
box(0,0,z,50,50,6,lin('#a9c4ba'),M); z+=6
for i in range(8):
    skin(M,lambda q,z=z:sq(22+5*(q-z)/33),z,z+33,5,JADE,.75,.3,gap=(.1,.25)); rloft(M,[(28.4,28.4,z+32.5),(28.8,28.8,z+34)],lin('#a9c4ba'))
    for a in range(4):
        R=M@Matrix.Rotation(a*math.pi/2,4,'Z'); lathe([(.01,0),(3.6,0),(3.6,1.2),(.01,1.2)],lin('#ffd24a'),n=12,M=R@Matrix.Translation((0,-28.9,z+30))@Matrix.Rotation(math.pi/2,4,'X'),b=K)
        beam((-28.5,-28.7,z+33.2),(28.5,-28.7,z+33.2),1.1,lin('#bfffe0'),R,b=K); beam((28.5,-28.5,z+33),(31,-31,z+36),1.6,lin('#d8c878'),R)
    z+=34
for a,h in ((17,26),(13,18),(9,14)): skin(M,lambda q,a=a:sq(a),z,z+h,3,JADE,.9,.2,gap=(.12,.25)); rloft(M,[(a*1.12,a*1.12,z+h-1.5),(a*1.12,a*1.12,z+h)],lin('#a9c4ba')); z+=h
lathe([(4.5,z),(3.5,z+22),(2,z+24),(1.2,508)],lin('#e8e4d4'),n=12,M=M); [dot((0,-4.6 if k<3 else -2.4,z+4+k*7),1.3,'#ffd24a',M) for k in range(8)]; dot((0,0,510),2.2,'#ff3322',M)
flood(M,ring(120,10,6),(0,0,130),1.2e6,'#5fffc4',60); flood(M,ring(110,260,4),(0,0,400),1.15e6,'#7dffd4',55); flood(M,ring(60,400,4,0),(0,0,470),6e5,'#ffe2a0',60)
# ---------- Elephant Mountain and the northern range ----------
for a in ((335,235,200,100,165,-12),(180,365,210,90,230,0),(-110,400,230,85,270,6),(-350,290,185,95,205,14)): hill(*a[:5],'#4e6a4a',a[5],3,1.45,1.8)
moon((60,-160,420),(120,340,90),9.5e6); moon((-300,-200,380),(-260,350,90),9e6); moon((420,-160,340),(330,240,80),6e6)
# ---------- The Grand Hotel, 87 m ----------
G=xf(*T(-285,-60),4,math.radians(10)); box(0,0,0,124,48,10,lin('#c9bfae'),G)
for f in range(9):
    z=10+f*6; box(0,0,z,108,38,5.2,lin('#8f2f22'),G); windows(0,0,z-1.4,108,38,7,G,1.5,fh=5,cw=6,cool=0,fill=(.6,.7)); box(0,0,z+5.2,114,44,.8,lin('#d8a23c'),G)
    for k in range(12):
        for s in (-1,1): beam((-54+k*9.8,s*21,z),(-54+k*9.8,s*21,z+5.4),1.5,lin('#d63a26'),G)
roof(G,112,44,64,9,1.16,'#d8932c',.86); box(0,0,71,66,24,7,lin('#8f2f22'),G); windows(0,0,70,66,24,8,G,1.6,fh=6,cw=6,cool=0); roof(G,66,28,78,13,1.25,'#d8932c',.7)
flood(G,[(-70,-90,4),(0,-100,4),(70,-90,4)],(0,0,50),7e5,'#ffc27a',90)
# ---------- Memorial hall gate with blue roofs ----------
A=xf(*T(272,-168),4,math.radians(-8),1.35)
for i,x in enumerate((-36,-22,-8,8,22,36)): box(x,0,0,4.2,6,22,lin('#eee9de'),A)
box(0,0,20,80,5,5,lin('#eee9de'),A)
for x,w,z in ((0,20,27),(-15,16,25),(15,16,25),(-30,16,23),(30,16,23)): box(x,0,z-2,w*.8,5,3,lin('#eee9de'),A); roof(A,w,12,z,8,1.3,'#3f74e6',.75)
flood(A,[(-30,-55,2),(30,-55,2)],(0,0,18),2.2e5,'#fff0dc',95)
# ---------- the year, one digit to a storey block, up the face of the tower ----------
for i,d in enumerate('2027'): box(0,-28.7,119+34*(6-i)+2.5,31,1,27,dim('#0b2a5a',.35),M,b=W); text(M@Matrix.Translation((0,-30.6,119+34*(6-i)+5)),d,22,'#ffb82e',k=.62)
for z_ in (119,):
    for sx in (-1,1): beam((sx*31.4,-31.6,4),(sx*23.8,-24.2,113),1.5,dim('#8fffe0',.8),M,b=K)
# ---------- Chiang Kai-shek Memorial Hall behind its gate, 76 m ----------
H8=xf(*T(292,-72),4,math.radians(-8),1.2); mw=lin('#f0ece4'); [box(0,0,k*4,110-k*12,110-k*12,4,mw,H8) for k in range(4)]; box(0,0,16,58,58,28,mw,H8); archwall(H8@Matrix.Translation((0,-29.5,16)),20,24,2.5,11,12,5,lin('#e4dfd2')); box(0,-29.2,16,11,1.2,14,dim('#ffb45a',.9),H8,b=W)
bl=lin('#3f74e6'); loft(H8,[circ(r,z,8,math.pi/8) for r,z in ((43,44),(40,46.5),(31,51),(25,56))],bl); loft(H8,[circ(23,z,8,math.pi/8) for z in (55,61)],mw); loft(H8,[circ(r,z,8,math.pi/8) for r,z in ((31,61),(28,63.5),(16,69),(6,76),(.5,83))],bl); dot((0,0,85),1.6,'#ffd24a',H8)
for k in range(8): a=math.pi/8+k*math.pi/4; dot((44*math.cos(a),44*math.sin(a),46),1,'#ffd9a0',H8); dot((32*math.cos(a),32*math.sin(a),63),1,'#ffd9a0',H8)
flood(H8,[(-60,-95,6),(60,-95,6),(0,-110,4)],(0,0,40),4.6e5,'#fff0dc',85)
# ---------- Longshan Temple, dragons and lanterns ----------
LT=xf(*T(150,-214),4,math.radians(-3),1.5); rd=lin('#b03a26')
for x,w,h,rz in ((0,34,10,9),(-27,20,8,7),(27,20,8,7)):
    box(x,0,0,w,16,h,rd,LT); windows(x,0,-1,w,16,h+1,LT,2,fh=h,cw=4,cool=0,fill=(.6,.7)); R=LT@Matrix.Translation((x,0,0)); roof(R,w,18,h,rz,1.28,'#e08a34',.7)
    for v in (-1,1): beam((v*w*.3,0,h+rz*1.02),(v*w*.46,0,h+rz*1.02+5),1.1,lin('#4fc08a'),R)
    for i in range(7): dot(((i/6-.5)*w*1.2,-12,h+.6),.85,('#ff4a30','#ffb04a')[i%2],R)
flood(LT,[(-26,-38,2),(0,-42,2),(26,-38,2)],(0,0,9),1.5e5,'#ffb87a',95)
# ---------- Miramar wheel on its rooftop ----------
box(*T(-418,-108),4,*T(92,44),26*U,lin('#a59a94')); windows(*T(-418,-108),4,*T(92,44),26*U,lit=1.4,fh=8*U,cw=6*U,cool=0,fill=(.75,.6)); wheel(xf(*T(-418,-108),4+26*U,math.radians(10)),44*U,52*U,('#ff5fa8','#5fd0ff','#ffd24a','#8fff9a'),6*U,24)
# ---------- Nan Shan Plaza, 272 m, folded like praying hands ----------
NX,NY=T(122,-38); NS=xf(NX,NY,4,.12)
for sx in (-1,1): skin(NS,lambda z,sx=sx:[(sx*13+px*(12-5*z/272)+(-sx*7*z/272),py*(20-8*z/272)) for px,py in sq(1,1,3)],0,262+sx*10,32,lin('#9db0c4'),.72,.5,gap=(.1,.25))
beam((0,-20,0),(0,-12.4,262),1.4,dim('#bfe0ff',.8),NS,b=K); flood(NS,[(-60,-90,5),(60,-90,5)],(0,0,150),7e5,'#cfe0ff',75)
# ---------- the rest ----------
st=Streets(7,96,94,13,ox=-22,oy=-34)
t=Town((X,Y,70*U),(*T(-285,-60),76*U),(*T(272,-168),50*U),(*T(292,-72),66*U),(*T(150,-214),46*U),(*T(-418,-108),52*U),(NX,NY,28*U)); tst=clear((X,Y,52*U),(*T(-285,-60),62*U),(*T(280,-110),60*U),(*T(-418,-108),46*U),(NX,NY,18*U)); hz=lambda x,y,r:y/U<215-.12*abs(x/U); ok=lambda x,y,r:tst(x,y,r) and hz(x,y,r) and st.off(x,y,r)
for i in range(14):      # night market along the river
    x=-190+i*14.6; y=-222-i*1.3; w=12.5*U
    if abs(x-30)>52 and t.free(land_,x*U,y*U,w*.6): t.p.append((x*U,y*U,w*.7)); neon(x,y,rng.uniform(-.03,.03),w,rng.uniform(17,34)*U)
t.fill(land_,5600,lambda x,y:(rng.uniform(16,40)+rng.uniform(0,95)*math.exp(-((x-110)**2+(y-20)**2)/150**2))*U,(16,30),7,ok,cool=.2,lit=.64,make=rich); t.trees(land_,560,(7,12),test=lambda x,y,r:hz(x,y,r) and st.off(x,y,r) and abs(x-X)>12*U)
st.draw(land_,lambda x,y,r:hz(x,y,r) and math.hypot(x-X,y-Y)>76*U and math.hypot(x/U+285,y/U+60)>70 and math.hypot(x/U-285,y/U+100)>74,cars=.6); streetglow(t,land_,70,test=hz)
for i in range(7):
    for s in (-1,1): x,y=30+s*17,-146-i*15; fairytree(x*U,y*U,11*U)
crowd(land_,380)
for a,b in (((-60,-150),(-10,-150)),((70,-150),(120,-150))): festoon((*T(*a),20*U),(*T(*b),20*U),6*U,12)
def lantern(x,y,z,c,k=1): loft(xf(x*U,y*U,z*U,rng.uniform(0,1),U*k),[circ(r,h,10) for r,h in ((2.5,0),(3.3,3.4),(3.7,6.6),(3.0,9),(1.2,10.4))],[dim(c,f) for f in (1,)*10+(.8,)*10+(.55,)*10+(.4,)*11],K)
for i in range(30):
    x,y=rng.uniform(-330,330),rng.uniform(-360,60); z=rng.uniform(70,330)*(.55+.45*abs(x)/330)
    if abs(x-30)>46 or z<60: lantern(x,y,z,rng.choice(('#ff7a28','#ff9a3a','#ff5f28')),rng.uniform(.8,1.25))
ship(-240,-350,10,34,'#a8322a','#ffe0b0'); ship(120,-390,172,34); ship(330,-330,20,30); yakata(-60,-340,-6,38); yakata(220,-300,8,34,'#ffb04a'); barge(20,-320,2); launch(-140,-400,12); launch(-330,-290,10)
done('taipei',(-90,-780,130),(10,-40,170),37)
