import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(470)
old=ground([(-560,-60),(-440,-170),(-280,-215),(-110,-205),(10,-150),(30,-70),(-40,10),(-180,50),(-330,60),(-540,120)])
gal=ground([(-430,230),(-250,150),(-80,105),(30,100),(70,190),(30,330),(-60,560),(-400,460)])
asia=ground([(330,-60),(440,-150),(560,-140),(560,300),(330,470),(270,330),(300,140)])
ST=lin('#cfc8ba'); LEAD=lin('#76838f')
hill(-230,-80,250,95,34,'#46503f',0,3,.4,.25)
def mosque(M,r,wall,minar,mh,half=True,n=4):
    k=r/12; box(0,0,0,52*k,52*k,20*k,wall,M); windows(0,0,0,52*k,52*k,20*k,M,1.1,fh=8*k,cw=6*k,cool=0,fill=(.4,.62))
    for sx in (-1,1):
        for sy in (-1,1): dome(M,sx*20*k,sy*20*k,20*k,5.4*k,LEAD,14); lathe([(3.4*k,16*k),(3.4*k,30*k),(.1,34*k)],wall,sx*14.5*k,sy*14.5*k,10,M)
    for a in range(4): c,s=(0,-1,0,1)[a],(1,0,-1,0)[a]; dome(M,c*13*k,s*13*k,20*k,10*k,LEAD,20,False); dome(M,c*24*k,s*24*k,17*k,5*k,LEAD,14,False)
    lathe([(13*k,20*k),(13*k,31*k)],wall,0,0,28,M); [dot((13.4*k*math.cos(2*math.pi*i/20),13.4*k*math.sin(2*math.pi*i/20),28*k),.7,'#ffd58a',M) for i in range(20)]; dome(M,0,0,31*k,12.4*k,LEAD,28)
    for x,y in minar: minaret(M,x*k,y*k,mh,1.9*k,wall)
    flood(M,[(-60*k,-75*k,8),(0,-85*k,8),(60*k,-75*k,8),(-85*k,0,10),(85*k,0,10)],(0,0,28*k),4.4e5*k*k,'#ffcf96',90)
# ---------- Blue Mosque (six minarets) and Hagia Sophia, on the old city hill ----------
z=top; BL=xf(*T(-265,-112),z(-265,-112)-1,0,1.25); mosque(BL,12.5,ST,[(-29,-29),(29,-29),(-29,29),(29,29),(-29,-66),(29,-66)],64); box(0,-49,0,58,34,9,ST,BL); windows(0,-49,0,58,34,9,BL,1.4,fh=7,cw=5,cool=0,fill=(.6,.7))
HS=xf(*T(-110,-100),z(-110,-100)-1,math.radians(-10),1.25); mosque(HS,15,lin('#c98a72'),[(-31,-31),(31,-31),(-31,31),(31,31)],60)
# ---------- Galata Tower, 63 m ----------
hill(-120,190,170,75,50,'#46503f',0,3,.5,.3); X,Y=T(-60,160); GT=xf(X,Y,top(-60,160)-2,0,1.35)
lathe([(8.8,0),(8.2,36),(8.9,37),(8.9,46),(7.6,46),(7.6,51)],lin('#c4ae8c'),n=24,M=GT); lathe([(8.6,51),(.1,68)],lin('#5a6a78'),n=24,M=GT); dot((0,0,69.5),1.4,'#ffd24a',GT)
for zz in (40,48): [dot(((9.2 if zz<46 else 7.9)*math.cos(2*math.pi*i/16),(9.2 if zz<46 else 7.9)*math.sin(2*math.pi*i/16),zz),.95,'#ffc470',GT) for i in range(16)]
flood(GT,[(-40,-55,2),(40,-55,2)],(0,0,36),3.4e5,'#ffb45a',75)
# ---------- Galata Bridge, then the Bosphorus Bridge: 1074 m span, 165 m towers ----------
g=xf(*T(-5,18),0,math.radians(100)); deck(g,-110*U,100*U,34,13,lin('#9aa0a8')); [box(x*U,0,-3,8,28,14,lin('#8c9098'),g) for x in range(-90,100,30)]
B=xf(*T(145,235),0,math.radians(-8)); suspension(B,500,110,165,64,33,lin('#b9b4c4'),cable=lin('#d8c8f4'),leg=(8,9),th=4,hang=15,sag=6,lamps='#ff6ad5',portals=(.0,.5,.97))
for i in range(33): x=-250+i*15.6; zc=70+95*(2*x/500)**2; [dot((x,v*16.5,zc),1.1,('#ff4f9a','#b061ff','#5f8cff')[i//3%3],B) for v in (-1,1)]
flood(B,[(s*250+a*70,-120,10) for s in (-1,1) for a in (-1,1)],(0,0,120),1e6,'#c08cff',110)
# ---------- Maiden's Tower on its islet ----------
q=smooth_poly([(x*U,y*U) for x,y in ((205,-95),(240,-108),(262,-90),(240,-72))]); prism(q,-3,5,lin('#8b8070')); m=xf(*T(234,-91),5,0,1.7); box(0,0,0,20,11,7,lin('#e8e0d0'),m); windows(0,0,0,20,11,7,m,1.8,fh=5,cw=3.4,cool=0); box(3,0,7,7,7,12,lin('#e8e0d0'),m); lathe([(3,19),(3,22),(2.8,24),(.1,28)],LEAD,3,0,12,m); dot((3,0,29),1,'#ffffff',m); flood(m,[(0,-26,0),(-22,-10,0)],(2,0,10),1.1e5,'#ffd9a0',90); shore(q,18)
# ---------- the rest ----------
RF=[lin(c) for c in ('#a8543a','#b4623f','#8f4a36')]
def house(x,y,w,d,h,rot,lit,cool,zf=lambda x,y:3):
    M=xf(x,y,zf(x/U,y/U)-1.5,rot); box(0,0,0,w,d,h,rng.choice((lin('#d8c8ae'),lin('#cdb89a'),lin('#e0d4c0'))),M); windows(0,0,0,w,d,h,M,.65,fh=5*U,cw=4.6*U,cool=.02,fill=(.45,.6)); rloft(M,[(w*.54,d*.54,h),(w*.3,.5,h+4*U)],rng.choice(RF))
t=Town((*T(-265,-112),56*U),(*T(-110,-100),50*U),(X,Y,22*U)); tst=clear((*T(-265,-112),44*U),(*T(-110,-100),42*U),(X,Y,18*U)); zg=top
t.fill(old,1500,lambda x,y:rng.uniform(9,17)*U,(12,21),8,tst,make=lambda *a:house(*a,zf=z),pad=.56); t.fill(gal,1500,lambda x,y:rng.uniform(10,19)*U,(12,21),-10,tst,make=lambda *a:house(*a,zf=zg),pad=.56); t.fill(asia,900,lambda x,y:(rng.uniform(10,20)+(rng.uniform(30,90) if rng.random()<.06 else 0))*U,(13,22),14,make=lambda *a:(high(*a) if a[4]>30*U else house(*a)),pad=.56)
t.trees(asia,240,(7,12)); t.trees(gal,200,(6,10),test=lambda x,y,r:y/U>270)
for x,y,d in ((110,-200,12),(60,-300,-8),(-90,-300,170),(200,20,60),(-240,-330,6),(150,-380,20)): ship(x,y,d,38,'#23466b','#ffffff')
finish('istanbul',(-110,-740,130),(-60,0,85),36)
