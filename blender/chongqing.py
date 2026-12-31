import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(680); accents('#ffb45c','#ffd9a0','#ff7a5c','#7fd4ff','#ff8fc4')
# The peninsula where the Jialing (left) meets the Yangtze (right), seen from the water off Chaotianmen
yz=ground([(-10,-262),(70,-255),(190,-205),(330,-190),(395,-120),(420,20),(430,220),(300,430),(0,490),(-300,430),(-370,200),(-345,20),(-310,-120),(-240,-190),(-110,-215)],top='#4a4844')
jb=ground([(-425,-300),(-405,-230),(-425,-120),(-440,0),(-450,110),(-560,140),(-560,-200)],top='#4c4a46'); na=ground([(455,-235),(445,-160),(470,-60),(500,60),(560,60),(560,-200)],top='#4c4a46')
for q in (yz,jb,na): quay(q)
skylight(.56)
for a in ((-150,150,330,230,95,8),(170,170,300,210,80,-10),(-250,360,250,110,300,8),(40,400,280,95,250,-4),(310,340,230,110,330,-12)): hill(*a[:5],'#3f5a40',a[5],3,1.2 if a[4]>200 else .8,1.7 if a[4]>200 else .5)
moon((-300,-160,460),(-230,330,150),8e6); moon((300,-160,460),(280,330,150),8e6)
low=lambda x,y:min(hilltop(x+a,y+b,4) for a,b in ((-9,-9),(9,-9),(-9,9),(9,9),(0,0)))
# ---------- Raffles City: curved sails, 250 and 350 m, with a glass street lying across four roofs ----------
RX,RY=T(45,-120); R=xf(RX,RY,4); GL=lin('#8fa0b8'); RIB=dim('#e4efff',.55)
def sail(x,y,w,h,bulge,lit=.62):
    M=R@xf(x,y,0,-x*.0011); n=6
    def sec(z):
        k=z/h; f=-13-bulge*math.sin(math.pi*min(1,k)**.85); a=w/2*(1-.16*k**3)
        p=[(-a+2*a*i/n,f-3.2*math.sin(math.pi*i/n)) for i in range(n+1)]; return p+[(a,2),(a,14),(0,14),(-a,14),(-a,2)]
    skin(M,sec,0,h,int(h/7.4),GL,lit,.45,gap=(.08,.27))
    for i in (0,n):
        for j in range(24): z0,z1=h*j/24,h*(j+1)/24; a,b=sec(z0)[i],sec(z1)[i]; beam((a[0],a[1]-.8,z0),(b[0],b[1]-.8,z1),1.7,RIB,M,b=K)
    return M,sec
for x in (-111,-37,37,111): sail(x,0,43,246,12)
for x in (-74,74):
    M,sec=sail(x,52,47,326,15,.68); c=sec(326); loft(M,[[(px,py,326) for px,py in c],[(px*.92,py*.8-2,340) for px,py in c],[(px*.7,-14+py*.12,354) for px,py in c]],lin('#c5d4ea')); lathe([(3,340),(.3,366)],lin('#dfe8f6'),0,-10,8,M); dot((0,-10,368),1.6,'#ff3322',M)
    lamp('SPOT',M@Vector((0,-120,270)),M@Vector((0,0,344)),1.5e6,'#d8e8ff',6,50)
for x in (-166,166): sail(x,46,40,214,9,.55)
def tube(k): return lambda x:[(x,-3-.0011*x*x*0+k*17*math.cos(a),256+4.5*(1-(x/152)**2)+k*13*math.sin(a)*(1 if math.sin(a)>0 else .8)) for a in (2*math.pi*i/14 for i in range(14))]
g=tube(1); N=38; X=[-152+304*i/N for i in range(N+1)]
loft(R,[tube(.35)(-157)]+[g(x) for x in X]+[tube(.35)(157)],lin('#a9bdd6'),smooth=True)
for i in range(N):
    p,q=g(X[i]),g(X[i+1])
    for j in range(5,14):
        a,b,c,d=(Vector(v) for v in (p[j],q[j],q[(j+1)%14],p[(j+1)%14])); m=(a+b+c+d)/4; o=(m-Vector((m.x,-3,258))).normalized()*.5; s=lambda v:m+(v-m)*.8+o
        W.add(ap(R,[s(a),s(b),s(c),s(d)]),[(0,1,2,3),(3,2,1,0)],dim(('#ffd08a','#ffe2b8','#ffc070')[(i+j)%3],rng.uniform(.5,1)))
for j,c in ((7,'#8fd0ff'),(12,'#8fd0ff')):
    for i in range(N): beam(g(X[i])[j],g(X[i+1])[j],1.8,dim(c,.8),R,b=K)
for x in (-111,-37,37,111): box(x,-2,240,30,22,12,GL,R)
flood(R,[(x,-150,150) for x in (-110,0,110)],(0,0,262),1.3e6,'#ffe6c0',60)
# the podium, and the stone prow of Chaotianmen stepping down to the water
box(0,22,0,372,96,20,lin('#a89f92'),R); windows(0,22,0,372,96,20,R,1.8,fh=8,cw=7,cool=.05,fill=(.8,.68)); [box(0,-26.8+0,z,372,1.2,1.4,dim('#ffc46e',.8),R,b=K) for z in (9.5,19)]
for i in range(5): z=4+i*2.6; prism([(x*U*(1-.07*i),(y-i*0)*U) for x,y in ((-105,-168-i*2),(-45,-222+i*11),(28,-243+i*13),(100,-226+i*11),(175,-172-i*2))],z-.2,z+2.6,lin('#a3988a')); [dot(((x*(1-.07*i))*U,y*U,z+5),.8,'#ffcf80') for x,y in [(-45+145*k/16,-222+i*11-21*math.sin(math.pi*k/16)) for k in range(17)]]
text(xf(28*U,-203*U,15,0),'2027',19*U,'#ffc24a',k=.8)
# ---------- Hongya Cave: eleven gold-lit storeys of stilt houses climbing the cliff ----------
HX,HY=T(-212,-150); H=xf(HX,HY,4,math.radians(-7),1.5); WOOD=[lin(c) for c in ('#7a4424','#8a5230','#6b3a20')]; GOLD=dim('#ffb03c',.85); ROOF='#5a4632'
ROCK=lin('#4a4436')
prism([(-56,16),(-50,8),(50,8),(57,16),(54,52),(-54,52)],0,54,ROCK,H)
for i in range(60):
    s=rng.choice((-1,1)); y=rng.uniform(8,50); z=rng.uniform(0,44); d=rng.uniform(7,13); lathe([(.01,z-d*.5),(d*.62,z-d*.15),(d*.55,z+d*.3),(.01,z+d*.5)],rng.choice((ROCK,lin('#565040'),lin('#3d4a38'),lin('#3d4a38'))),s*(56-d*.1),y,6,H,smooth=False)
def house(x,y,z,w,d,h,rh,ends=True):
    glow=rng.uniform(.6,1.15)
    box(x,y,z,w,d,h,rng.choice(WOOD),H); q=H@Matrix.Translation((x,y,z))
    n=max(2,int(w/3.2))
    for r in range(max(1,int(h/5.2))):
        for i in range(n):
            u0,u1=-w/2+w*(i+.14)/n,-w/2+w*(i+.86)/n; z0=1+r*5.2; W.add(ap(q,[(u0,-d/2-.2,z0),(u1,-d/2-.2,z0),(u1,-d/2-.2,z0+3.5),(u0,-d/2-.2,z0+3.5)]),[(0,1,2,3)],dim(rng.choice(('#ffb040','#ffc060','#ff8c28','#ffd088')),rng.uniform(.2,.85)*glow))
        beam((-w/2-.8,-d/2-1,r*5.2+.3),(w/2+.8,-d/2-1,r*5.2+.3),.55,GOLD,q,b=K)
    if rh:
        roof(q,w,d,h,rh,1.22,ROOF); e=1.22
        for a,b in (((-w/2*e,-d/2*e),(w/2*e,-d/2*e)),((-w/2*e,-d/2*e),(-w/2*e,d/2*e)),((w/2*e,-d/2*e),(w/2*e,d/2*e))): beam((*a,h+rh*.03),(*b,h+rh*.03),.6,GOLD,q,b=K)
        for s in (-1,1): beam((s*w/2*e,-d/2*e,h+rh*.05),(s*w*.29,0,h+rh),.5,GOLD,q,b=K)
        beam((-w*.29,0,h+rh*1.02),(w*.29,0,h+rh*1.02),.6,GOLD,q,b=K)
for i in range(16): beam((-55+i*7.3,-9.5,-4),(-55+i*7.3,-9.5,9),1.1,lin('#5a3420'),H)      # the stilts
rows=((0,-3,122,10.4),(10,0,116,10.4),(20,4,112,10.4),(30,8,104,10.4),(40,12,96,10.4),(49,15,88,8))
for k,(z,y,ln,h) in enumerate(rows):
    x=-ln/2+rng.uniform(-3,3)
    while x<ln/2-7:
        w=min(rng.uniform(13,23),ln/2-x); f=rng.random(); house(x+w/2,y-(2.4 if f<.45 else 0),z+4,w-.8,13,h if f>.3 else h-2,4.6 if f<.6 or k==5 else 2.6); x+=w
for x,z,w,h in ((-42,56,17,10),(-14,58,22,15),(16,57,18,10),(41,55,19,14)): house(x,25,z,w,13,h,7.5)
house(-14,25,79.5,13,9,6,6.5)
for i in range(46): bulb((-60+i*2.65,-11.8,8.5+.8*math.sin(i*1.4)),.62,lin('#ff3a20'),H)
for k in range(1,5):
    for i in range(17): bulb((-52+i*6.5+k,-10.4+4*k-4,k*10+3.4),.6,lin('#ff4a26'),H)
flood(H,[(x,-70,3) for x in (-60,-20,20,60)],(0,4,32),7e5,'#ffa040',95); flood(H,[(-50,-42,2),(50,-42,2)],(0,6,58),4e5,'#ffb860',95)
# ---------- Qiansimen Bridge: one spindle pylon, a red-orange truss ----------
Q=xf(*T(-382,-105),0,math.radians(4)); OR=lin('#d8502c'); DK=46; TP=168
for s in (-1,1):
    pr=[(0,3),(DK*.8,13),(DK+14,15),(110,8),(TP,1.2)]
    for (z0,a),(z1,b) in zip(pr,pr[1:]): beam((0,s*a,z0-3),(0,s*b,z1),7-3*z0/TP,lin('#e6e0d6'),Q)
dot((0,0,TP+3),1.8,'#ff3322',Q)
for s in (-1,1):
    for i in range(1,10):
        x=s*(14+i*11.5); beam((0,0,TP*.62+i*6),(x,0,DK+2),1.0,lin('#f2efe8'),Q); dot((x*.5,0,(TP*.62+i*6+DK)/2),.75,'#ffe2b0',Q)
for i in range(26):
    x0,x1=-156+i*12,-144+i*12
    for v in (-1,1):
        beam((x0,v*11,DK),(x1,v*11,DK),2,OR,Q); beam((x0,v*11,DK-11),(x1,v*11,DK-11),2,OR,Q); beam((x0,v*11,DK if i%2 else DK-11),(x1,v*11,DK-11 if i%2 else DK),1.5,OR,Q)
        dot((x0,v*11.6,DK+4),1.05,'#ffc070',Q); v<0 and beam((x0,-12.3,DK-11.6),(x1,-12.3,DK-11.6),.9,dim('#ff8a3c',.9),Q,b=K)
    box((x0+x1)/2,0,DK-.5,12,21,1.4,lin('#5b5a5e'),Q); rng.random()<.7 and box(x0+6,rng.choice((-5,5)),DK+1,6,2.4,2,lin(rng.choice(('#fff2d8','#ff3a26'))),Q,b=K)
flood(Q,[(-40,-90,4),(40,-90,4)],(0,0,100),1.1e6,'#ffd0a0',60); flood(Q,[(-100,-70,4),(100,-70,4)],(0,0,40),4e5,'#ff9a60',100)
# ---------- Liziba: the train that runs through an apartment block ----------
Z=xf(*T(292,-140),4,math.radians(-60),2.15); AP=lin('#c9b79c'); dz,dh=24,12
box(0,0,0,30,46,dz,AP,Z); box(0,0,dz+dh,30,46,36,AP,Z)
for s in (-1,1): box(0,s*16.5,dz,30,13,dh,AP,Z)
for z,h in ((0,dz),(dz+dh,36)): windows(0,0,z,30,46,h,Z,1.05,fh=4.4,cw=4.2,cool=.08,fill=(.6,.6))
for s in (-1,1): windows(0,s*16.5,dz,30,13,dh,Z,1.0,fh=4.4,cw=4.2,cool=.05)
for i in range(1,8): beam((-15.4,-23.4,dz+dh+i*4.4),(15.4,-23.4,dz+dh+i*4.4),.4,lin('#e8dcc4'),Z); beam((15.4,-23,dz+dh+i*4.4),(15.4,23,dz+dh+i*4.4),.4,lin('#e8dcc4'),Z)
box(-4,0,dz+dh+36,16,20,5,AP,Z); box(0,0,dz+dh+36,31.5,47.5,1.2,lin('#e8dcc4'),Z)
for (y0,z0),(y1,z1) in (((-10,dz),(-10,dz+dh)),((-10,dz+dh),(10,dz+dh)),((10,dz+dh),(10,dz))): beam((15.6,y0,z0),(15.6,y1,z1),1.1,dim('#6dffb0',.9),Z,b=K)
W.add(ap(Z,[(-13,-9.9,dz),(-13,9.9,dz),(-13,9.9,dz+dh),(-13,-9.9,dz+dh)]),[(0,1,2,3)],dim('#ffcf90',.7))
for v in (-4.6,4.6):
    box(6,v,dz-2,128,1.7,3,lin('#b9b4aa'),Z)
    for i in range(20): bulb((-55+i*6.5,v,dz-2.6),.42,lin('#8fffd0'),Z)
for x in (-46,-28,30,48,64): box(x,0,-4,3,4,dz+1,lin('#aaa59b'),Z); box(x,0,dz-3.6,3.4,12,1.8,lin('#aaa59b'),Z)
for c in range(4):      # the train, half out of the building
    x=46-c*13.4; box(x,-4.6,dz+1.2,12.6,4.6,6.6,lin('#eef2f0'),Z); box(x,-4.6,dz+1.9,12.7,4.75,1.2,dim('#3ddf86',.8),Z,b=K); box(x,-4.6,dz+4,12,4.8,2.4,dim('#ffe9c0',1.3),Z,b=W)
box(52.6,-4.6,dz+3.8,.4,3.6,2.8,dim('#fff4dc',1.5),Z,b=W); [bulb((53,-4.6+s*1.6,dz+2.4),.75,(1,1,1),Z) for s in (-1,1)]
flood(Z,[(70,-46,4),(80,20,4)],(6,0,34),3.4e5,'#ffd9a8',85); flood(Z,[(56,-14,8)],(16,0,30),1.4e5,'#a8ffd0',70)
# ---------- the Yangtze cable car ----------
A=Vector((*T(383,-70),0)); B=Vector((*T(486,-120),0)); ch=150
for p in (A,B):
    m=xf(p.x,p.y,4); lattice(m,[(0,9),(60,5),(ch,3)],lambda z:1.7,lambda z:.8,lambda z:lin('#c04a34')); box(0,0,ch-2,9,16,5,lin('#d8c8b0'),m); dot((0,0,ch+6),1.5,'#ff3322',m); flood(m,[(-30,-40,2)],(0,0,70),2.4e5,'#ffb890',80)
wire=lambda t,v:A.lerp(B,t)+Vector((0,v,ch+4-20*4*t*(1-t)))
for v in (-6,6): [beam(wire(i/24,v),wire((i+1)/24,v),1.0,lin('#cfd4dc')) for i in range(24)]
for t,v,c in ((.36,-6,'#e23a2c'),(.74,6,'#2f74d0')):
    p=wire(t,v); m=Matrix.Translation(p)@Matrix.Scale(2.1,4); beam((0,0,0),(0,0,-5),.5,lin('#d0d4dc'),m); box(0,0,-11,9.5,4.6,6,lin(c),m); box(0,0,-8.6,9,4.8,2.6,dim('#ffe6b0',1.5),m,b=W); box(0,0,-5.2,9.8,5,.5,lin('#f0ece0'),m); [bulb((s*4.9,-2.4,-10.6),.5,lin('#ffd9a0'),m) for s in (-1,1)]
    lamp('POINT',p+Vector((0,-26,-16)),None,5e4,'#ffe0b0',4)
# ---------- the mountain city: towers climbing over each other ----------
t=Town((RX,RY+20,205*U),(HX,HY+30,112*U),(*T(292,-140),72*U),(A.x,A.y,20*U),(B.x,B.y,16*U),(*T(-425,-100),24*U),(*T(-300,-98),24*U)); back=lambda x,y,r:y/U<255
up=lambda *a:rich(*a,zf=low); view=clear((*T(292,-140),40*U),(A.x,A.y,12*U))
st=Streets(-5,88,96,11,ox=20,oy=10); ok=lambda x,y,r:back(x,y,r) and view(x,y,r) and st.off(x,y,r)
t.fill(yz,9000,lambda x,y:(rng.uniform(34,66)+rng.uniform(0,84)*max(0,1-abs(y-70)/200))*U*(.72 if y<-60 else 1),(14,24),-5,ok,lit=.66,cool=.16,make=up)
for i in range(420):      # homes stepping up the slopes behind
    x,y=rng.uniform(-400,410),rng.uniform(235,345); z=low(x,y)
    if z<30 or z>235 or math.hypot(x,y)>470 or hilltop(x,y,4)-z>26: continue
    h=rng.uniform(16,46)*U; w=rng.uniform(9,14)*U; m=xf(x*U,y*U,z-8,rng.uniform(-.3,.3)); box(0,0,0,w,w,h,rng.choice(TOWER),m); windows(0,0,6,w,w,h-6,m,.85,fh=5.6*U,cw=4.6*U,cool=.06)
t.fill(jb,500,lambda x,y:rng.uniform(26,74)*U,(14,22),8,make=rich,lit=.65); t.fill(na,400,lambda x,y:rng.uniform(22,58)*U,(13,20),-8,make=rich,lit=.65)
st.draw(yz,lambda x,y,r:-60<y/U<215,cars=.7,zf=lambda x,y:hilltop(x,y,4)+1); streetglow(t,yz,70,zf=lambda x,y:hilltop(x,y,4),test=lambda x,y,r:y/U<215); streetglow(t,jb,8); streetglow(t,na,7)
t.trees(yz,200,(6,10),test=lambda x,y,r:y/U<-120); crowd(yz,280); crowd(jb,50); crowd(na,40)
# ---------- the two rivers ----------
cruise(-95,-372,5,96,'#f4efe4','#7a2a1c','#d8a02c'); cruise(205,-335,-9,88,'#f4efe4','#7a2a1c','#d8362c')
yakata(-300,-262,-14,42); yakata(60,-400,8,44,'#ffb03c'); ship(345,-262,14,34); launch(-20,-300,10); launch(300,-355,170); launch(-250,-385,14); barge(-60,-440,4)
done('chongqing',(-60,-840,170),(20,0,120),36)
