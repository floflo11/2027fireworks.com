import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(690)
land_=ground([(-540,-150),(-400,-235),(-180,-255),(40,-270),(230,-245),(420,-210),(560,-90),(460,360),(100,560),(-300,480),(-540,200)])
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
flood(M,ring(120,10,6),(0,0,130),2.4e6,'#7dffd0',60); flood(M,ring(110,260,4),(0,0,400),2.2e6,'#a8ffe0',55); flood(M,ring(60,400,4,0),(0,0,470),8e5,'#fff0c0',60)
# ---------- Elephant Mountain and the northern range ----------
for a in ((330,240,150,90,150,-12),(180,360,160,80,210,0),(-120,410,170,70,240,6),(-360,300,130,80,190,14)): hill(*a[:5],'#3c5238',a[5],3,1.2,1.4)
moon((60,-160,420),(120,340,90)); moon((-300,-200,380),(-260,350,90),1.8e6)
# ---------- The Grand Hotel, 87 m ----------
G=xf(*T(-285,-60),4,math.radians(10)); box(0,0,0,124,48,10,lin('#c9bfae'),G)
for f in range(9):
    z=10+f*6; box(0,0,z,108,38,5.2,lin('#8f2f22'),G); windows(0,0,z-1.4,108,38,7,G,1.5,fh=5,cw=6,cool=0,fill=(.6,.7)); box(0,0,z+5.2,114,44,.8,lin('#d8a23c'),G)
    for k in range(12):
        for s in (-1,1): beam((-54+k*9.8,s*21,z),(-54+k*9.8,s*21,z+5.4),1.5,lin('#d63a26'),G)
roof(G,112,44,64,9,1.16,'#d8932c',.86); box(0,0,71,66,24,7,lin('#8f2f22'),G); windows(0,0,70,66,24,8,G,1.6,fh=6,cw=6,cool=0); roof(G,66,28,78,13,1.25,'#d8932c',.7)
flood(G,[(-70,-90,4),(0,-100,4),(70,-90,4)],(0,0,50),7e5,'#ffc27a',90)
# ---------- Memorial hall gate with blue roofs ----------
A=xf(*T(260,-150),4,math.radians(-8),1.25)
for i,x in enumerate((-36,-22,-8,8,22,36)): box(x,0,0,4.2,6,22,lin('#eee9de'),A)
box(0,0,20,80,5,5,lin('#eee9de'),A)
for x,w,z in ((0,20,27),(-15,16,25),(15,16,25),(-30,16,23),(30,16,23)): box(x,0,z-2,w*.8,5,3,lin('#eee9de'),A); roof(A,w,9,z,5,1.2,'#2f58b8',.75)
flood(A,[(-30,-55,2),(30,-55,2)],(0,0,18),2.6e5,'#fff0dc',95)
# ---------- the rest ----------
t=Town((X,Y,74*U),(*T(-285,-60),80*U),(*T(260,-150),52*U)); tst=clear((X,Y,60*U),(*T(-285,-60),66*U),(*T(260,-150),46*U)); ok=lambda x,y,r:tst(x,y,r) and y/U<250-.12*abs(x/U)
t.fill(land_,1900,lambda x,y:(rng.uniform(14,38)+rng.uniform(0,75)*math.exp(-((x-110)**2+(y-20)**2)/140**2))*U,(16,32),7,ok,cool=.2); t.trees(land_,500,(7,12),test=ok)
def lantern(x,y,z,c): lathe([(1.6,0),(3.4,2),(3.6,6),(1.8,8.5)],lin(c),x*U,y*U,10,Matrix.Translation((0,0,z*U)),b=K)
for x,y,z in ((-160,-290,60),(-120,-310,95),(-205,-280,120),(180,-300,75),(225,-290,120),(150,-280,150),(-70,-330,40),(110,-330,45)): lantern(x,y,z,rng.choice(('#ff8a3a','#ffb04a','#ff6a3a')))
ship(-240,-350,10,34,'#a8322a','#ffe0b0'); ship(120,-390,172,34); ship(330,-330,20,30)
finish('taipei',(-90,-780,130),(10,-40,170),37)
