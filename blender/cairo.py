import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_west import *
U=start(560)
des=ground([(-560,-80),(-420,-215),(-220,-260),(-20,-245),(110,-190),(140,-60),(110,120),(150,300),(100,560),(-300,480),(-560,200)],top='#8f7446',wall='#a88a58')
east=ground([(270,-250),(340,-320),(470,-300),(560,-100),(520,330),(330,470),(270,320),(240,120),(250,-90)],top='#4a4a38',wall='#8b8070')
isle=ground([(165,-120),(205,-150),(225,-60),(215,70),(190,150),(165,60),(158,-40)],top='#34472f')
SAND=lin('#d8b476'); NOI=lambda *p:noise.noise(Vector(p))
# ---------- The pyramids at Giza: 139, 136 and 62 m, course by course ----------
def pyramid(x,y,b,h,cap=0,n=38,k=8,fl=('#ffb25a','#7a5cff')):
    M=xf(*T(x,y),3,math.radians(9)); R=[]; C=[]
    for i in range(n):
        q=b/2*(1-i/n)
        if (i/n)>1-cap: break
        for z in (h*i/n,h*(i+1)/n):
            R.append([(X*(1+(.006*NOI(X*.13,Y*.13,i) if k>5 else 0)),Y,z) for X,Y in sq(q,k=k)])
        for tread in (0,1): C+=[tuple(c*(.93+.05*tread+rng.uniform(-.13,.13)+.16*NOI(j*.4,i*.25,x)) for c in SAND) for j in range(4*k)]
    m=4*k; L.add(ap(M,[p for r in R for p in r]),[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(len(R)-1) for i in range(m)],C[:(len(R)-1)*m])
    if cap: rloft(M,[(b/2*cap*1.035,b/2*cap*1.035,h*(1-cap)),(.2,.2,h+1.5)],lin('#f3e6c6'))
    d=b*(.78 if x==-60 else 1.05); e=h*h*(110 if x==-60 else 150); flood(M,[(-d*.5,-d,6),(d*.45,-d,6)],(0,0,h*.42),e*1.1,fl[0],85); flood(M,[(d*1.02,-d*.1,6)],(0,0,h*.42),e*.8,fl[0],85); flood(M,[(-d*1.02,-d*.2,6)],(0,0,h*.45),e*1.5,fl[1],85); return M
pyramid(-60,60,230,139); pyramid(-275,120,215,136,.2); pyramid(-440,40,104,62,n=20,k=5)
for i,x in enumerate((-395,-365,-335)): pyramid(x-60,-55-i*4,42,26,n=9,k=4,fl=(('#ff7ad0','#8a5cff'),('#ffb25a','#ff7a3a'),('#5fd0ff','#5f7aff'))[i])
for i in range(5): # the mastaba tombs, in their streets
    for j in range(4):
        M=xf(*T(38+i*14,-95-j*13),3.5,math.radians(9)); rloft(M,[(6,4,0),(5.4,3.4,4)],lin('#c39c62')); dot((-6.5,-5,2),.5,'#ffc070',M)
hill(-435,-88,48,24,10,'#a5854e',10,3,1.2,.5); hill(-20,215,150,60,14,'#a5854e',0,3,1.0,.5); hill(-330,-120,75,26,7,'#a5854e',-14,3,1.2,.5)
# ---------- The Sphinx, 73 m long, sculpted ----------
S=xf(*T(-165,-158),3,math.radians(-52),2.15); g=Clay(); H=lambda x,y,z:(14+(x-14)*1.22,y*1.22,11.5+(z-11.5)*1.22)
g.limb([(-30,0,6,6.3),(-15,0,6.6,6.2),(0,0,7,6.1),(11,0,8,6.4)],16)
for v in (-1,1):
    g.ell((-26,v*6,5.6),(9.5,4,6.6)); g.limb([(-26,v*9.4,1.7,2),(-9,v*9.6,1.6,1.8)]); g.ell((11,v*5.2,6.8),(6,3.6,7.6)); g.limb([(9,v*6.3,2.6,2.8),(33,v*6.3,2.1,2.3)]); g.ell((35,v*6.3,2),(3.4,2.9,2.3))
    g.block((16.8,v*5,8.5),(2.4,2.7,7)); g.ell(H(18.9,v*1.6,18.3),(1.1,1.5,1.2)); g.ell(H(15.5,v*4.0,17.6),(1,.9,1.7))
g.limb([(-34,0,7,1),(-36,5,3,1),(-30,11,1.2,1),(-20,12.5,1.2,1.2)]); g.ell((14,0,8.5),(5.5,6,8)); g.limb([(12.5,0,11,4.6),(14.6,0,15,4)])
g.ell(H(16,0,17.6),(4.6,4.2,5.2)); g.ell(H(17.9,0,15.2),(2.5,2.9,2)); g.ell(H(19.7,0,17.2),(1.1,.9,1.5)); g.ell(H(19.5,0,15.1),(1,1.7,.6)); g.limb([(*H(18.7,-2.7,19.5),.6),(*H(19.5,0,19.9),.6),(*H(18.7,2.7,19.5),.6)]); g.ell(H(17.2,0,17.6),(3.5,3.6,4.2))
g.rings([[H(11.2+dx,y,z) for dx,y in ((0,-w),(3.6,-w),(5.4,-w*.72),(5.4,w*.72),(3.6,w),(0,w))] for z,w in ((11.8,4.6),(14,6.2),(17,6.0),(19.5,5.1),(21.6,3.8),(22.7,2.2))])
def sand(p,n):
    k=1+.13*math.sin(p.z*2.3+1.4*NOI(p.x*.12,p.y*.12,0))+.14*NOI(p.x*.3,p.y*.3,p.z*.6)
    if p.z>12 and p.x<18.2 and abs(p.y)>3.4: k*=1.12 if math.sin(p.z*3.6)>0 else .74
    if p.x>19 and p.z>14 and min((p-Vector(H(19.9,v*1.6,18.2))).length for v in (-1,1))<.85: k*=.4
    if p.x>19 and abs(p.z-H(0,0,15.1)[2])<.22 and abs(p.y)<1.7: k*=.5
    return tuple(c*k for c in lin('#d2a96a'))
g.fuse(S,sand,.3,3,8500)
flood(S,[(56,-44,3),(-14,-52,2)],(8,0,9),4.6e5,'#ffc070',85); flood(S,[(50,-22,3)],(17,0,18),1.7e5,'#fff0d0',36); flood(S,[(30,40,4)],(12,0,12),2.6e5,'#7a6cff',70)
for v in (-1,1): # the Sphinx temple walls and its lamps
    dot((41,v*13,3),.6,'#ffc070',S)
# ---------- a camel caravan ----------
cam=Clay(); cam.ell((0,0,2),(1.15,.5,.55)); cam.ell((0,0,2.55),(.5,.32,.5)); cam.limb([(1,0,2,.3),(1.65,0,1.9,.24),(2,0,2.7,.17)],8); cam.limb([(1.95,0,2.8,.2),(2.5,0,2.7,.13)],8); [cam.limb([(x,v*.25,1.8,.17),(x+.05,v*.25,0,.13)],6) for x in (-.8,.8) for v in (-1,1)]
for i in range(6):
    M=xf(*T(-80+i*19,-222+i*2.4+1.5*math.sin(i)),4,math.radians(6),3.6); cam.fuse(M,lin('#d2a062'),.11,1,260); box(-.1,0,2.5,.9,1.1,.5,lin(('#c8404a','#3f7fa8','#d8a03a')[i%3]),M); lamp('SPOT',M@Vector((1,-7,.6)),M@Vector((0,0,2)),3.2e4,'#ffc47a',2,80); rloft(M,[(.28,.25,3),(.2,.18,3.9)],lin('#efe8da')); lathe([(.01,3.8),(.2,3.95),(.2,4.15),(.01,4.3)],lin('#8a5a3a'),n=6,M=M); bulb((.6,-.6,2.9),.16,lin('#ffc060'),M)
# ---------- Cairo Tower, 187 m: a lattice lotus ----------
C=xf(*T(192,-20),4); r=lambda z:7.6-1.6*math.sin(math.pi*z/150)+(3.2*max(0,(z-135)/20) if z<156 else 3.2)
lathe([(r(z)*.82,z) for z in range(0,157,12)],lin('#8a7a66'),n=16,M=C)
for i in range(16):
    for d in (-1,1):
        p=None
        for k in range(27): zz=k*6; a=2*math.pi*(i/16+d*k/64); q=(r(zz)*math.cos(a),r(zz)*math.sin(a),zz); p and beam(p,q,.7,lin('#e8c89a'),C); p=q
lathe([(10,152),(11.5,157),(11.5,163),(9,166)],lin('#d8c4a0'),n=20,M=C); lathe([(11.8,158),(11.8,161)],lin('#ff7ad0'),n=20,M=C,b=K); lathe([(4,166),(3,172),(1,175),(.5,187)],lin('#d8c4a0'),n=10,M=C); dot((0,0,189),1.6,'#ff3322',C); flood(C,ring(48,4,4),(0,0,90),8e5,'#c08cff',75)
for i in range(8): # the LED net that climbs the real tower
    for d in (-1,1):
        for k in range(25): zz=3+k*6; a=2*math.pi*(i/8+d*zz/384); dot(((r(zz)+.5)*math.cos(a),(r(zz)+.5)*math.sin(a),zz),.62,('#ff8ad8','#d08aff','#8f9bff','#ffd08a')[(k//5)%4],C)
flood(C,ring(30,3,4,0),(0,0,70),5e5,'#ff9ad8',100)
# ---------- Mosque of Muhammad Ali on the Citadel ----------
hill(400,150,110,85,62,'#7d6a48',0,3,.5,.4); M=xf(*T(395,130),64,math.radians(6),1.32); w=lin('#e2d3b2'); G=lin('#a7bcc8')
box(0,0,-16,72,66,16,lin('#c2a878'),M); box(0,0,0,48,48,20,w,M); windows(0,0,0,48,48,20,M,1.4,fh=8,cw=6,cool=0,fill=(.4,.6)); box(0,0,19.5,50,50,1,lin('#f0e6cc'),M)
for i in range(9): # arcaded front of the terrace
    x=-32+8*i; lathe([(1.1,-15),(1.1,-3)],w,x,-34,7,M); i<8 and W.add(ap(M,[(x+1.6,-33.3,-14),(x+6.4,-33.3,-14),(x+6.4,-33.3,-6),(x+4,-33.3,-3.4),(x+1.6,-33.3,-6)]),[(0,1,2,3,4)],lin('#c88a40'))
box(0,-33.6,-3,70,3,2.4,w,M)
lathe([(12.6,20),(12.6,31)],w,n=26,M=M); [dot((13*math.cos(a),13*math.sin(a),26),.75,'#ffe0a0',M) for a in [2*math.pi*i/18 for i in range(18)]]; dome(M,0,0,31,13,G,28); [(lathe([(5.6,20),(5.6,24)],w,sx*17.5,sy*17.5,14,M),dome(M,sx*17.5,sy*17.5,24,5.8,G,16)) for sx in (-1,1) for sy in (-1,1)]; [dome(M,*p,20,9.6,G,20,False) for p in ((0,-15),(0,15),(15,0),(-15,0))]; [minaret(M,s*25,-25,88,2.1,w,'#a7bcc8') for s in (-1,1)]
flood(M,[(-46,-54,4),(0,-60,4),(46,-54,4)],(0,-4,30),2.1e5,'#c8ffd0',105); flood(M,[(-60,-100,-30),(60,-100,-30)],(0,-50,0),2.0e5,'#ffc27a',90); flood(M,[(s*36,-50,0) for s in (-1,1)],(0,-25,62),1.3e5,'#eafff0',50)
# the Citadel walls: a ring of ramparts and round towers climbing the hill
def rampart(cx,cy,rx,ry,a0,a1,n,h,tr=6.5):
    c=lin('#c9a873'); P=[]
    for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); P.append((cx+rx*math.cos(a),cy+ry*math.sin(a)))
    Z=[top(*p)+h for p in P]
    for i,((x,y),z) in enumerate(zip(P,Z)):
        X,Y=x*U,y*U; lathe([(tr*1.12,z-h-9),(tr,z+3),(tr*1.15,z+3.4),(tr*1.15,z+6)],c,X,Y,12); prism([(X+tr*math.cos(2*math.pi*k/12),Y+tr*math.sin(2*math.pi*k/12)) for k in range(12)],z+4,z+5,c); [box(X+tr*1.05*math.cos(a),Y+tr*1.05*math.sin(a),z+6,1.6,1.6,2,c) for a in [2*math.pi*k/8 for k in range(8)]]; dot((X,Y,z+9),.9,'#ffc070')
        if i<n:
            x1,y1=P[i+1]; ln=math.hypot(x1-x,y1-y)*U; W_=xf((x+x1)/2*U,(y+y1)/2*U,0,math.atan2(y1-y,x1-x)); zz=min(z,Z[i+1]); box(0,0,zz-h-9,ln,3.4,h+9,c,W_); [box(-ln/2+ln*(k+.5)/9,-1,zz,ln/22,1.2,2.2,c,W_) for k in range(9)]; lamp('SPOT',W_@Vector((0,-20,zz-h+1)),W_@Vector((0,0,zz-h*.4)),6e4,'#ffb765',3,110)
rampart(400,150,74,58,190,352,8,14); rampart(402,152,98,76,200,344,9,9,5)
M=xf(*T(452,120),top(452,120)-2,0,1.1); box(0,0,0,30,24,14,lin('#c9ab7c'),M); dome(M,4,0,14,6,lin('#5f9a7a')); minaret(M,-11,-8,40,1.7,lin('#d8bd8c'),'#5fae8a'); windows(0,0,0,30,24,14,M,1.2,fh=9,cw=5,cool=0,fill=(.4,.6)); flood(M,[(0,-34,3)],(0,0,20),1.2e5,'#ffd08a',90)
# ---------- the rest: palms, feluccas, houses ----------
def palm(x,y,h,z=3):
    M=xf(x,y,z,rng.uniform(0,6),U*1.05); beam((0,0,0),(1,0,h),1.1,lin('#7a5c3a'),M)
    for i in range(9): a=2*math.pi*i/9; c,s=math.cos(a),math.sin(a); beam((1,0,h),(1+4*c,4*s,h+1.4),1.4,lin('#3f6a38'),M,.4); beam((1+4*c,4*s,h+1.4),(1+7.5*c,7.5*s,h-2),1.2,lin('#3f6a38'),M,.4)
def adobe(x,y,w,d,h,rot,lit,cool): 
    if h>40*U: rooftop(x,y,w,d,4+h+5*U,rot,'mast' if rng.random()<.3 else 'plant'); return high(x,y,w,d,h,rot,.62,cool)
    M=xf(x,y,4,rot); box(0,0,0,w,d,h,rng.choice((lin('#c2a47a'),lin('#b3946c'),lin('#cfb890'))),M); windows(0,0,0,w,d,h,M,.6,fh=5.4*U,cw=5*U,cool=.04,fill=(.4,.5)); k=rng.random(); k<.35 and box(w*.2,d*.1,h,w*.35,d*.4,3.4*U,lin('#a88c66'),M); k>.8 and lathe([(1.5*U,h),(1.5*U,h+3*U),(.01,h+3.6*U)],lin('#d8d8d8'),-w*.25,0,7,M)
def mosque(x,y,rot,s,c='#cdae7c',g='#c8a868',n=1,col='#ffcf8a'):
    M=xf(*T(x,y),4,math.radians(rot),s*U); w=lin(c); box(0,0,0,40,30,15,w,M); windows(0,0,0,40,30,15,M,1.5,fh=11,cw=5,cool=0,fill=(.38,.7)); [box(-19+38*i/12,-14.6,15,1.6,1,2.2,w,M) for i in range(13)]; lathe([(8.6,15),(8.6,21)],w,4,0,18,M); onion(M,4,0,21,8.8,lin(g)); minaret(M,-16,-11,58,1.9,w,g); n>1 and minaret(M,17,-11,52,1.9,w,g); flood(M,[(-16,-34,2),(16,-34,2)],(0,0,24),1.1e5*(s*U)**2,col,95)
mosque(330,-130,8,1.25,n=2); mosque(300,20,-6,1.1,'#bfa27a','#6aa88a',1,'#a8ffc8'); mosque(462,-60,4,1.15,'#c8a878','#a7bcc8',2)
# the Nile corniche: Maspero, the Ramses Hilton, the Nile City twins
glass(*T(292,-190),20*U,20*U,96*U,.2,'#8f7f6a',.1,.7,'#5fd0ff'); lathe([(27*U,4),(27*U,30*U),(25*U,31*U)],lin('#a08e74'),*T(292,-190),24); [windows(27.3*U*math.cos(a)+T(292),27.3*U*math.sin(a)+T(-190),4,3*U,3*U,28*U,Matrix(),.7,fh=6*U,cw=3*U,cool=.1) for a in [math.pi+math.pi*i/14 for i in range(15)]]
glass(*T(268,-72),24*U,20*U,112*U,.5,'#a08a6c',.05,.7,'#ffd27a',.92,.6); [glass(*T(x,y),21*U,24*U,h*U,-.1,'#5d7086',.6,.75,c,.86,.5) for x,y,h,c in ((262,168,140,'#8fd0ff'),(292,176,134,'#8fd0ff'))]; glass(*T(345,250),24*U,24*U,120*U,.1,'#7a7068',.2,.6,'#ffb35c')
t=Town((*T(395,130),92*U),(*T(192,-20),20*U),(*T(292,-190),33*U),(*T(268,-72),18*U),(*T(262,168),17*U),(*T(292,176),17*U),(*T(345,250),18*U),(*T(330,-130),29*U),(*T(300,20),26*U),(*T(462,-60),27*U))
road(t,[(272,-240),(262,-150),(256,-90),(252,60),(262,200),(282,330)],11,22); road(t,[(256,-90),(380,-40),(520,-20)],10,24)
def eh(x,y):
    front=abs(x-395)<75 and y<120
    return (rng.uniform(11,21) if front else rng.uniform(13,32)+(rng.uniform(25,75) if rng.random()<.14 else 0))*U
t.fill(east,3000,eh,(13,23),6,None,make=adobe,pad=.54); t.fill(des,1500,lambda x,y:rng.uniform(9,18)*U,(13,22),9,lambda x,y,r:x/U>62 and y/U>-60 or y/U>270,make=adobe,pad=.54)
glow(t,east,70,9e3,'#ffb060',12,34); glow(t,des,26,9e3,'#ffb060',12,30,lambda x,y,r:x/U>55 and y/U>-60)
crowd(des,170,20,lambda x,y,r:x/U>-330); crowd(east,120,14)
for x,y in ((95,-150),(108,-140),(120,-128),(84,-160)): tent(x,y,8)
for i in range(70): x,y=rng.uniform(98,136),rng.uniform(-200,140); inside(des,x*U,y*U) and palm(x*U,y*U,rng.uniform(13,20))
for i in range(26): x,y=rng.uniform(165,222),rng.uniform(-135,130); inside(isle,x*U,y*U) and math.hypot(x-192,y+20)>20 and palm(x*U,y*U,rng.uniform(12,18),4)
def felucca(x,y,d,s=1.2):
    M=xf(x*U,y*U,0,math.radians(d),U*s); prism([(-12,-3),(8,-3),(15,0),(8,3),(-12,3)],-1,2.6,lin('#f0e6d0'),M); beam((2,0,2),(2,0,20),.7,lin('#8a6a44'),M); beam((9,0,7),(-7,0,36),.6,lin('#8a6a44'),M); L.add(ap(M,[(9,.2,7),(-7,.2,36),(-10,.2,6)]),[(0,1,2),(2,1,0)],lin('#fbf3e0')); bulb((-9,0,5),1.3,lin('#ffcf80'),M); bulb((8,0,4),1,lin('#ffcf80'),M); lamp('SPOT',M@Vector((0,-34,4)),M@Vector((-2,0,18)),9e4*U*U,'#ffd9a8',3,70)
[felucca(*p) for p in ((180,-240,20),(120,-330,-12),(-40,-350,10),(215,-350,30),(240,190,70),(-190,-360,-6),(40,-420,14))]
for x0,x1,y,z in ((118,172,-46,9),(212,262,-46,9)): deck(xf(0,T(y),0),T(x0),T(x1),11*U,z*U,lin('#b8a68a'),gap=8); [box(T(x0+(x1-x0)*k),T(y),-3,4*U,9*U,(z-1)*U,lin('#a8967a')) for k in (.33,.67)]
deck(xf(0,T(98),0),T(105),T(262),13*U,15*U,lin('#8a8478'),gap=11); [box(T(x),T(98),-3,4*U,9*U,15*U,lin('#7a7468')) for x in range(118,262,18)]
partyboat(60,-300,6,50,'#f0e6d0',PARTY); partyboat(330,-385,24,46,'#f0e6d0',('#5fd0ff','#ffd9a0')); partyboat(-250,-330,-8,46,'#f0e6d0',('#ffd05a','#ff5a6e'))
finish('cairo',(-60,-740,110),(-40,-20,80),36)
