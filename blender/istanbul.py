import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(470); accents('#ffd9a0','#7fd4ff','#ff8fc4','#b58cff')
old=ground([(-560,-60),(-440,-170),(-280,-215),(-110,-205),(10,-150),(30,-70),(-40,10),(-180,50),(-330,60),(-540,120)],top='#55503f')
gal=ground([(-430,230),(-250,150),(-80,105),(30,100),(70,190),(30,330),(-60,560),(-400,460)],top='#55503f')
asia=ground([(330,-60),(440,-150),(560,-140),(560,300),(330,470),(270,330),(300,140)],top='#55503f'); quay(old,'#ffc060',.8); quay(gal); quay(asia); skylight(.6)
ST=lin('#cfc8ba'); LEAD=lin('#8b9aab')
hill(-230,-80,250,95,34,'#5a6348',0,3,.4,.25); hill(395,150,112,150,60,'#5a6348',0,3,.8,.3)
def mosque(M,r,wall,minar,mh,half=True,n=4):
    k=r/12; box(0,0,0,52*k,52*k,20*k,wall,M); windows(0,0,0,52*k,52*k,20*k,M,1.1,fh=8*k,cw=6*k,cool=0,fill=(.4,.62))
    for sx in (-1,1):
        for sy in (-1,1): dome(M,sx*20*k,sy*20*k,20*k,5.4*k,LEAD,14); lathe([(3.4*k,16*k),(3.4*k,30*k),(.1,34*k)],wall,sx*14.5*k,sy*14.5*k,10,M)
    for a in range(4): c,s=(0,-1,0,1)[a],(1,0,-1,0)[a]; dome(M,c*13*k,s*13*k,20*k,10*k,LEAD,20,False); dome(M,c*24*k,s*24*k,17*k,5*k,LEAD,14,False)
    lathe([(13*k,20*k),(13*k,31*k)],wall,0,0,28,M); [dot((13.4*k*math.cos(2*math.pi*i/20),13.4*k*math.sin(2*math.pi*i/20),28*k),.7,'#ffd58a',M) for i in range(20)]; dome(M,0,0,31*k,12.4*k,LEAD,28)
    for x,y in minar: minaret(M,x*k,y*k,mh,1.9*k,wall)
    for a in (-1,1):
        for q_ in (-17,-6,6,17): box(q_*k,a*27.4*k,0,2.6*k,3.6*k,17*k,wall,M); box(a*27.4*k,q_*k,0,3.6*k,2.6*k,17*k,wall,M)
    for i in range(18): dot((-26*k+i*52*k/17,-27*k,20.8*k),.55,'#ffd08a',M)
    flood(M,[(-60*k,-75*k,8),(0,-85*k,8),(60*k,-75*k,8),(-85*k,0,10),(85*k,0,10)],(0,0,28*k),4.4e5*k*k,'#ffcf96',90)
# ---------- Blue Mosque (six minarets) and Hagia Sophia, on the old city hill ----------
z=top; BL=xf(*T(-265,-112),z(-265,-112)-1,0,1.25); mosque(BL,12.5,ST,[(-29,-29),(29,-29),(-29,29),(29,29),(-29,-66),(29,-66)],64); box(0,-49,0,58,34,9,ST,BL); windows(0,-49,0,58,34,9,BL,1.4,fh=7,cw=5,cool=0,fill=(.6,.7))
HS=xf(*T(-110,-100),z(-110,-100)-1,math.radians(-10),1.25); mosque(HS,15,lin('#c98a72'),[(-31,-31),(31,-31),(-31,31),(31,31)],60)
# ---------- Galata Tower, 63 m ----------
hill(-120,200,185,85,54,'#5a6348',0,3,.5,.3); X,Y=T(6,158); GT=xf(X,Y,top(6,158)-3,0,1.75)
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
flood(BL,[(-50,-125,3),(50,-125,3)],(0,-62,34),3e5,'#ffd6a4',75)
# ---------- Suleymaniye on the western hill, Ortakoy mosque at the water's edge ----------
SM=xf(*T(-398,-28),top(-398,-28)-1,math.radians(12),1.15); mosque(SM,11.5,ST,[(-29,-29),(29,-29),(-29,29),(29,29)],62)
OK=xf(*T(56,118),4,math.radians(-20),1.1); w2=lin('#efe8da'); box(0,0,0,24,24,20,w2,OK); windows(0,0,0,24,24,20,OK,1.8,fh=9,cw=5,cool=0,fill=(.45,.75)); lathe([(10,20),(10,24)],w2,0,0,20,OK); dome(OK,0,0,24,10,LEAD,22); [minaret(OK,x,12,46,1.5,w2,balc=(.5,.72)) for x in (-15,15)]
for a in (-1,1):
    for b in (-1,1): lathe([(2.2,0),(2.2,25),(.1,30)],w2,a*12,b*12,8,OK)
flood(OK,[(-26,-40,2),(26,-40,2)],(0,0,18),1.3e5,'#ffe0b0',95)
# ---------- Topkapi Palace on the point, and the old sea walls ----------
TP=xf(*T(-22,-118),top(-22,-118)-1,math.radians(24),1.15); cr=lin('#d8ccb2')
for x,y,w,d,h in ((0,0,46,14,10),(-24,16,14,30,9),(22,16,14,26,9),(0,30,40,12,9)): box(x,y,0,w,d,h,cr,TP); windows(x,y,0,w,d,h,TP,1.5,fh=8,cw=4.4,cool=0,fill=(.5,.65)); rloft(TP,[(w*.54,d*.56,h,x,y),(w*.4,.5,h+5,x,y)],LEAD)
box(-6,20,0,8,8,26,cr,TP); windows(-6,20,8,8,8,18,TP,1.6,fh=8,cw=4,cool=0); rloft(TP,[(4.6,4.6,26,-6,20),(4,4,31,-6,20),(.1,.1,45,-6,20)],LEAD)
for x in (-14,-4,6,16): dome(TP,x,30,11,3.2,LEAD,12)
flood(TP,[(-30,-34,1),(0,-40,1),(30,-34,1)],(0,10,8),1.3e5,'#ffcf90',95)
sw=[p for p in old if p[1]<-60*U and math.hypot(*p)<common.TRAY_R-22*U]; wl=lin('#c4b390')
for a,b in zip(sw,sw[1:]):
    a,b=Vector(a)*.972,Vector(b)*.972
    if (b-a).length>70*U: continue
    beam((a.x,a.y,5.5),(b.x,b.y,5.5),2.4,wl,h=7); n=max(1,int((b-a).length/(4*U)))
    for q_ in range(n): u=a.lerp(b,(q_+.5)/n); box(u.x,u.y,9,2,2.4,1.8,wl)
for q_ in range(0,len(sw),4):
    u=Vector(sw[q_])*.972; box(u.x,u.y,3,8,8,13,wl); lamp('SPOT',(u.x,u.y-16*U,3),(u.x,u.y,8),4e4*U*U,'#ffb45e',3,110)
# ---------- Camlica Tower on the Asian hill, 221 m ----------
cx,cy=402,120; CA=xf(*T(cx,cy),top(cx,cy)-3); wt=lin('#e2e6ee'); lathe([(13,0),(8,18),(6.5,60),(7,100),(12,116),(15,128),(14.4,142),(11,152),(13,164),(12,176),(7,190),(2.4,198),(1.2,221)],wt,n=26,M=CA)
for z_,r in ((120,13.7),(130,15.5),(141,15),(163,13.5),(174,12.8)): lathe([(r,z_),(r,z_+2.4)],lin(('#5fd0ff','#ff5a6a')[z_%2]),n=26,M=CA,b=K)
for q_ in range(30): a=q_*.5; dot((8.2*math.cos(a),8.2*math.sin(a),18+q_*2.9),.9,'#8fc4ff',CA)
flood(CA,ring(60,6,4),(0,0,90),4e5,'#b9ccff',70); flood(CA,ring(50,90,4),(0,0,160),2.4e5,'#dfe8ff',70); dot((0,0,223),1.5,'#ff3322',CA)
# ---------- the rest ----------
RF=[lin(c) for c in ('#c4623f','#cc7048','#a8563c')]
def house(x,y,w,d,h,rot,lit,cool,zf=lambda x,y:3):
    M=xf(x,y,zf(x/U,y/U)-1.5,rot); box(0,0,0,w,d,h,rng.choice([lin(c) for c in ('#e8d6b8','#d8a88a','#efe4cc','#b9c4c0','#dcb87a')]),M); windows(0,0,0,w,d,h,M,.85,fh=5*U,cw=4.6*U,cool=.02,fill=(.45,.6)); rloft(M,[(w*.54,d*.54,h),(w*.3,.5,h+4*U)],rng.choice(RF))
tops=lambda x,y:max(4,top(x,y))
t=Town((*T(-265,-112),56*U),(*T(-110,-100),50*U),(X,Y,22*U),(*T(-398,-28),50*U),(*T(56,118),28*U),(*T(-22,-104),44*U),(cx*U,cy*U,24*U))
tst=clear((*T(-265,-112),44*U),(*T(-110,-100),42*U),(X,Y,16*U),(*T(-398,-28),30*U),(*T(56,118),24*U),(*T(-22,-110),34*U)); wall=lambda x,y,r:all(math.hypot(x-p[0]*.972,y-p[1]*.972)>r+6*U for p in sw)
t.fill(old,3200,lambda x,y:rng.uniform(9,17)*U,(11,19),8,lambda x,y,r:tst(x,y,r) and wall(x,y,r),make=lambda *a:house(*a,zf=top),pad=.56)
t.fill(gal,3200,lambda x,y:rng.uniform(10,19)*U,(12,20),-10,lambda x,y,r:tst(x,y,r) and y/U<285,make=lambda *a:house(*a,zf=top),pad=.56)
t.fill(gal,900,lambda x,y:rng.uniform(70,150)*U*(1.5 if rng.random()<.16 else 1),(18,28),-10,lambda x,y,r:y/U>300,make=lambda *a:rich(*a,zf=tops),lit=.66,cool=.35)      # Levent's towers on the skyline
t.fill(asia,1800,lambda x,y:(rng.uniform(10,20)+(rng.uniform(30,85) if rng.random()<.05 else 0))*U,(13,21),14,make=lambda *a:(rich(*a,zf=tops) if a[4]>30*U else house(*a,zf=top)),pad=.56)
for q,n in ((old,30),(gal,40),(asia,26)): streetglow(t,q,n,4e3,zf=tops,gap=30)
def cypress(x,y,h,z): beam((x,y,z),(x,y,z+h*.2),h*.06,lin('#4a3a2c')); lathe([(.01,z+h*.08),(h*.13,z+h*.3),(h*.11,z+h*.62),(.01,z+h)],lin('#36563a'),x,y,7)
for _ in range(900):     # gardens around the mosques: cypresses, planes, Judas trees
    x,y=rng.uniform(-330,40),rng.uniform(-195,-40)
    if inside(old,x*U,y*U) and wall(x*U,y*U,3*U) and all(math.hypot(x-a,y-b)>r for a,b,r in ((-265,-118,54),(-110,-100,44),(-22,-104,38))) and all(math.hypot(x*U-p[0],y*U-p[1])>p[2]+2*U for p in t.p[7:]): 
        t.p.append((x*U,y*U,2.6*U)); z_=top(x,y)-1; k_=rng.random(); cypress(x*U,y*U,rng.uniform(13,20)*U,z_) if k_<.5 else tree(x*U,y*U,rng.uniform(8,12)*U,z_) if k_<.85 else bloom(x*U,y*U,9*U,('#c46a9a','#d880a8'),z_)
for i in range(46):      # lamps along the garden paths
    x,y=-330+i*7.6,-158+16*math.sin(i*.35); inside(old,x*U,y*U) and wall(x*U,y*U,2*U) and dot((x*U,y*U,top(x,y)+5*U),1.0,'#ffd08a')
t.trees(asia,300,(7,12),test=lambda x,y,r:math.hypot(x/U-395,y/U-150)>118); t.trees(gal,200,(6,10),test=lambda x,y,r:y/U>285)
crowd(old,260); crowd(asia,70)
for x,y,d in ((110,-200,12),(50,-300,-8),(-90,-300,170),(200,20,60),(-240,-320,6),(150,-380,20)):
    ship(x,y,d,40,'#f2ead8','#fff4e0'); m=xf(x*U,y*U,0,math.radians(d),U*40/38); lathe([(1.9,9),(1.7,16)],lin('#f0b02a'),-5,0,10,m); [bulb((-15+k*4.4,-5.6,4.4),.6,lin('#ffd08a'),m) for k in range(8)]
yakata(-20,-395,-6,34,'#ffb04a'); yakata(300,-235,14,32,'#ffb04a'); barge(110,-105,-6,40); launch(-170,-370,12); launch(230,-300,170); launch(120,90,80); launch(-300,-300,-8); yacht(280,-330,14,1); yacht(20,-245,-16,.9)
done('istanbul',(-110,-740,130),(-60,0,85),36)
