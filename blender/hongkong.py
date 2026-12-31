import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(800); HILL_ROADS=((-400,-80,205,14),(-330,20,170,10),(20,330,196,16),(60,430,165,10)); accents('#7fd4ff','#ffd9a0','#ff8fc4','#b58cff','#8fffe0')
isl=ground([(-540,-60),(-400,-140),(-220,-160),(-60,-175),(110,-165),(280,-150),(430,-110),(560,-20),(460,360),(100,560),(-300,480),(-540,200)],top='#4a4a4c')
kow=ground([(-470,-420),(-400,-350),(-300,-330),(-235,-370),(-260,-470),(-400,-520)],top='#54504a'); quay(isl); quay(kow); skylight(.58)
for a in ((-180,270,260,120,430,6),(130,300,250,110,370,-6),(385,235,190,105,290,-10),(-400,230,180,105,300,10)): hill(*a[:5],'#4c6446',a[5],3,1.45,1.9)
moon((-120,-200,480),(-140,260,140),9e6); moon((260,-200,420),(200,280,120),8.5e6); moon((-420,-160,360),(-400,230,100),6e6)
for i in range(120):
    x=rng.uniform(-380,400); y=170+rng.uniform(-30,75); z=top(x,y)
    if z<40 or z>270 or abs(x+272)<34: continue
    H_=xf(x*U,y*U,z-10,rng.uniform(-.2,.2)); h=rng.uniform(40,95); box(0,0,-30,18,16,h+30,rng.choice(TOWER),H_); windows(0,0,0,18,16,h,H_,.7,fh=7,cw=6,cool=.05)
P=xf(*T(-272,250),top(-272,250)-14,0,.85); box(0,0,0,50,24,30,lin('#b4bac4'),P); windows(0,0,8,50,24,22,P,1.6,fh=7,cw=6,cool=0); rloft(P,[(22,14,28),(42,17,38),(42,17,44)],lin('#c8ced8')); windows(0,0,35,84,34,9,P,1.8,fh=6,cw=6,cool=0); flood(P,[(-30,-70,-10),(30,-70,-10)],(0,0,30),3e5,'#ffe2b8',80)
# ---------- Two IFC, 415 m ----------
AX,AY=T(-150,-85); A=xf(AX,AY,4,.1); f=lambda z:sq(29 if z<150 else 28 if z<270 else 26 if z<350 else 26-9*((z-350)/50)**2)
skin(A,f,0,398,44,lin('#8e99ab'),.6,.6,gap=(.1,.26))
for a in range(4):
    R=A@Matrix.Rotation(a*math.pi/2,4,'Z')
    for k in range(-4,5): beam((k*3.8,-f(398)[0][0]*-1-.0,392),(k*3.3,-15.5,415),1.3,lin('#eef4ff'),R,b=K)
flood(A,ring(110,300,4,0),(0,0,395),1.6e6,'#e6f0ff',45)
# ---------- Bank of China Tower, 367 m: four triangular shafts ----------
BX,BY=T(75,-70); B=xf(BX,BY,4,math.radians(24)); a=26; GL=lin('#66788f'); EDGE=dim('#dfeaff',.5)
co=[(-a,-a),(a,-a),(a,a),(-a,a)]
for i,h in enumerate((150,232,315,190)):
    p,q=co[i],co[(i+1)%4]; tri=[p,q,(0,0)]; loft(B,[[(x,y,0) for x,y in tri],[(p[0],p[1],h-26),(q[0],q[1],h-26),(0,0,h+(26 if h<300 else 0))]],GL)
    n=Vector((p[0]+q[0],p[1]+q[1],0)).normalized()*.5; R=[Vector((*p,0)),Vector((*q,0))]
    for r in range(int((h-30)/7)):
        for c in range(8):
            if rng.random()<.5: u0,u1=(c+.15)/8,(c+.85)/8; z=r*7+2; e=lambda u,z:tuple(R[0]*(1-u)+R[1]*u+n+Vector((0,0,z))); W.add(ap(B,[e(u0,z),e(u1,z),e(u1,z+4),e(u0,z+4)]),[(0,1,2,3)],pick(.6))
    z=0
    while z+52<=h: P0=lambda c,z:(c[0]*1.02,c[1]*1.02,z); beam(P0(p,z),P0(q,z+52),1.7,EDGE,B,b=K); beam(P0(q,z),P0(p,z+52),1.7,EDGE,B,b=K); beam(P0(p,z),P0(q,z),1.4,EDGE,B,b=K); z+=52
    beam((p[0],p[1],0),(p[0],p[1],h-26),1.7,EDGE,B,b=K); beam((q[0],q[1],0),(q[0],q[1],h-26),1.7,EDGE,B,b=K)
HB=(150,232,315,190)
for i,h in enumerate(HB):      # the inner faces that rise above the shaft next door
    for c,nb in ((co[i],HB[i-1]),(co[(i+1)%4],HB[(i+1)%4])):
        if nb>=h: continue
        e=lambda u,z,k=1.02:(c[0]*(1-u)*k,c[1]*(1-u)*k,z); sgn=Vector((-c[1],c[0],0)).normalized()*(.6 if c is co[i] else -.6)*-1
        for r in range(int(nb/7)+1,int((h-28)/7)):
            for q in range(5):
                if rng.random()<.5: u0,u1=(q+.15)/5,(q+.85)/5; z=r*7+2; p=[Vector(e(u,zz,1))+sgn for u,zz in ((u0,z),(u1,z),(u1,z+4),(u0,z+4))]; W.add(ap(B,p+p[::-1]),[(0,1,2,3),(4,5,6,7)],pick(.6))
        z=nb-nb%52
        while z+52<=h: beam(e(0,z),e(1,z+52),1.6,EDGE,B,b=K); beam(e(1,z),e(0,z+52),1.6,EDGE,B,b=K); z+=52
        beam(e(0,h-26),e(1,h+(26 if h<300 else 0)),1.6,EDGE,B,b=K)
beam((0,0,232),(0,0,315),1.7,EDGE,B,b=K)
for s in (-1,1): beam((s*5,8,312),(s*5,8,367),1.6,EDGE,B,b=K)
# ---------- Central Plaza, 374 m, and The Center ----------
CX,CY=T(235,-40); C=xf(CX,CY,4,.4); tri=lambda k:[(k*math.cos(2*math.pi*i/18)*(1+.12*math.cos(3*2*math.pi*i/18)),k*math.sin(2*math.pi*i/18)*(1+.12*math.cos(3*2*math.pi*i/18))) for i in range(18)]
skin(C,lambda z:tri(27),0,272,30,lin('#9a8f7a'),.6,.1,gap=(.12,.26)); loft(C,[[(x,y,272) for x,y in tri(27)],[(x,y,309) for x,y in tri(4)]],lin('#d8b45a')); beam((0,0,305),(0,0,374),1.8,lin('#e8e4d4'),C); [dot((0,-3,310+k*12),1.4,c,C) for k,c in enumerate(('#ff5fa8','#ff8a2a','#ffd24a','#4dff88','#3f8cff'))]; flood(C,ring(90,230,3),(0,0,290),9e5,'#ffd070',60)
DX,DY=T(-265,-70); D=xf(DX,DY,4,.2); skin(D,lambda z:sq(22),0,292,34,lin('#5b6478'),.3,.6); [beam((-22.6,-22.8,z),(22.6,-22.8,z),1.6,tuple(.7*v for v in lin(('#ff5fa8','#b061ff','#3f8cff')[z//14%3])),D,b=K) for z in range(8,290,14)]; beam((0,0,292),(0,0,346),1.6,lin('#dfe4ee'),D)
# ---------- ICC, 484 m, across the water on the left; the clock tower ----------
ck=xf(*T(-300,-372),4,0,2.0); box(0,0,0,9,9,34,lin('#b0563c'),ck); box(0,0,34,10,10,2,lin('#e8dcc4'),ck); lathe([(3.4,36),(3.4,42),(2.6,44),(.1,48)],lin('#e8dcc4'),n=8,M=ck); flood(ck,[(0,-40,2),(-30,-20,2)],(0,0,22),1.6e5,'#ffc88a',80)
for a in range(4): lathe([(.01,0),(2.6,.01)],lin('#fff2cf'),n=14,M=ck@Matrix.Rotation(a*math.pi/2,4,'Z')@Matrix.Translation((0,-4.7,28))@Matrix.Rotation(math.pi/2,4,'X'),b=K)
for a in HILL_ROADS:      # lamps along the hill roads
    for i in range(70):
        x=a[0]+(a[1]-a[0])*i/69; y=a[2]+a[3]*math.sin(i*.17+a[0]); z=top(x,y); z>30 and dot((x*U,y*U-3,z+6),.85,'#ffc87a')
for i in range(170):
    x,y=rng.uniform(-420,440),rng.uniform(150,250); z=top(x,y)
    if z>45: k_=rng.uniform(5,9)*U; H2=xf(x*U,y*U,z-26,rng.uniform(-.3,.3)); box(0,0,0,k_,k_,26+5*U,rng.choice(TOWER),H2); windows(0,0,21,k_,k_,6+5*U,H2,1.5,fh=4*U,cw=3.4*U,cool=0,fill=(.7,.6))
p=None      # the Peak Tram's lit track
for i in range(40):
    t_=i/39; x,y=-226-44*t_,112+134*t_; q=(x*U,y*U,top(x,y)+4); p and beam(p,q,2.4,lin('#8a7f70')); i%2 and dot((q[0],q[1],q[2]+3),1.0,'#ffc46e'); p=q
# ---------- the harbour wheel, Jardine House and the Convention Centre ----------
wheel(xf(*T(-72,-148),4,math.radians(4),1.5),30,34,('#8f7bff','#5fd0ff','#ff7ad0'),6,24)
JH=xf(*T(-105,-62),4,.06,1.1); wc=lin('#d2d4da'); box(0,0,0,44,44,178,wc,JH); box(0,0,178,34,34,8,wc,JH)
for fy,R in ((0,JH),(1,JH@Matrix.Rotation(math.pi/2,4,'Z')),(2,JH@Matrix.Rotation(-math.pi/2,4,'Z'))):
    for r in range(21):
        for c in range(6):
            if rng.random()<.72: v=[(-18.5+c*7.4+2.5*math.cos(a),-22.4,8+r*8.2+2.5*math.sin(a)) for a in (2*math.pi*q/8 for q in range(8))]; W.add(ap(R,v),[tuple(range(8))],pick(.3))
prism(poly([(150,-150),(165,-205),(205,-222),(262,-218),(292,-196),(300,-150)]),-3,4,lin('#5a5650')); EC=xf(*T(226,-176),4,math.radians(-3),1.3); gl=lin('#9fb4cc')
box(0,6,0,106,44,26,gl,EC); windows(0,6,0,106,44,26,EC,1.7,fh=8,cw=6,cool=.4,fill=(.8,.7)); box(0,-17.3,2.5,62,1.2,21,dim('#5a2aa8',.22),EC,b=W); text(EC@Matrix.Translation((0,-19.4,4.5)),'2027',17,'#ffc24a',k=.8)
for k_,(z,w,dp,l) in enumerate(((24,66,30,6),(33,50,24,8),(43,32,17,9))):       # three sweeping wing roofs
    S=[]
    for i in range(17): u=-1+2*i/16; zz=z+l*(1-abs(u)**1.7)-3*abs(u); y0=-dp*(1-.55*u*u); S.append([(u*w,y0,zz-2),(u*w,y0-1,zz),(u*w,26,zz+5),(u*w,26,zz+2)])
    loft(EC,S,lin('#eef1f6')); L.add(ap(EC,S[0]),[(0,1,2,3)],lin('#eef1f6'))
    for i in range(16): a,b=S[i][1],S[i+1][1]; beam((a[0],a[1]-.8,a[2]),(b[0],b[1]-.8,b[2]),1.2,dim(('#8fd8ff','#b58cff','#ff8fc4')[k_],.8),EC,b=K)
flood(EC,[(-60,-70,4),(0,-80,4),(60,-70,4)],(0,0,30),4.5e5,'#cfd8ff',95)
for x in (-196,-222,-248):      # the ferry piers in Central
    Q=pier(x,-158,-90,34,17); box(18,0,3.5,30,13,7,lin('#e8dcc0'),Q); windows(18,0,2.6,30,13,8,Q,1.8,fh=6,cw=4,cool=0,fill=(.7,.6)); rloft(Q,[(16,7.6,10.5,18,0),(14,.5,14,18,0)],lin('#3f7a5a'))
Q=xf(*T(-222,-176),7,0,U*1.2); box(0,0,0,6,6,24,lin('#efe6d0'),Q); clock(Q,0,-3.2,19,2.2); rloft(Q,[(3.6,3.6,24),(.3,.3,31)],lin('#3f7a5a')); flood(Q,[(-10,-30,2),(10,-30,2)],(0,0,14),5e4*U*U,'#ffe2b0',80)
# ---------- the rest ----------
st=Streets(6,92,104,12,ox=28,oy=-32)
t=Town((AX,AY,42*U),(BX,BY,38*U),(CX,CY,36*U),(DX,DY,31*U),(*T(-300,-372),26*U),(*T(-72,-148),24*U),(*T(-105,-62),28*U)); tst=clear((AX,AY,24*U),(BX,BY,28*U),(CX,CY,24*U),(DX,DY,20*U),(*T(-105,-62),20*U)); ok=lambda x,y,r:tst(x,y,r) and y/U<118 and st.off(x,y,r)
t.fill(isl,9000,lambda x,y:(rng.uniform(34,80)+rng.uniform(0,105)*max(0,1-abs(y+20)/130)*(y>-95))*U,(14,25),6,ok,lit=.66,cool=.35,make=rich); t.fill(kow,300,lambda x,y:rng.uniform(16,34)*U,(15,24),10,clear((*T(-300,-372),20*U)),make=rich)
st.draw(isl,lambda x,y,r:y/U<105,cars=.7); streetglow(t,isl,60,test=lambda x,y,r:y/U<110); streetglow(t,kow,7); t.trees(isl,260,(6,10),test=lambda x,y,r:y/U<-60 and st.off(x,y,r)); crowd(isl,260); crowd(kow,150,depth=(2,20))
# ---------- the junk with red sails, and Star Ferries ----------
def junk(x,y,deg,s):
    M=xf(x*U,y*U,0,math.radians(deg),U*s); prism([(-20,-4.5),(12,-4.5),(20,0),(12,4.5),(-20,4.5)],-1,4,lin('#5a3420'),M); box(-14,0,4,11,8.4,4,lin('#6b4028'),M); windows(-14,0,3,11,8.4,6,M,1.6,fh=4,cw=3,cool=0)
    for mx,h,w in ((9,24,11),(-1,32,16),(-13,22,10)):
        beam((mx,0,3),(mx,0,h+4),.7,lin('#5a3420'),M); q=[(mx-w*.62,.3,8),(mx+w*.38,.3,7),(mx+w*.46,.3,h*.8),(mx-w*.1,.3,h+2),(mx-w*.66,.3,h*.72)]; L.add(ap(M,q),[(0,1,2,3,4),(4,3,2,1,0)],lin('#c8281e')); [beam((mx-w*.62,0,8+k*(h-8)/5),(mx+w*.42,0,7.5+k*(h-8)/5),.45,lin('#7a1812'),M) for k in range(1,5)]
    for v in (-1,1): lamp('SPOT',M@Vector((4,v*46,7)),M@Vector((-1,0,18)),2.2e5*U*U,'#ff9a70',4,70)
    [bulb((-18+i*5,-4.8,5),.7,lin('#ffcf80'),M) for i in range(8)]
junk(70,-330,10,1.5); junk(-110,-270,-8,1.0); junk(330,-300,14,.85); ship(200,-270,8,42,'#1f5a44','#ffffff'); ship(-60,-420,172,42,'#1f5a44','#ffffff'); ship(365,-210,20,34)
barge(-20,-250,3); launch(130,-400,14); launch(-190,-310,-12); launch(270,-370,170)
done('hongkong',(60,-780,120),(-10,0,170),37)
