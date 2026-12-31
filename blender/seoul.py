import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(800); accents('#8fc4ff','#ffd9a0','#ff8fc4','#b58cff')
north=ground([(-540,-130),(-380,-190),(-200,-175),(-20,-195),(140,-170),(330,-195),(560,-120),(460,360),(100,560),(-300,480),(-540,200)],top='#4a4a4c'); quay(north); skylight(.58)
G=lin('#b9b4aa')
# ---------- N Seoul Tower, 236 m, on Namsan ----------
hx,hy=-40,60; hill(hx,hy,190,120,165,'#3c5238',0,3,.9,.6); hill(-335,335,190,95,215,'#5a6260',10,3,1.5,2.2); hill(-150,400,190,85,300,'#626a6a',0,3,1.7,2.4); hill(60,410,170,80,215,'#5a6260',4,3,1.6,2.2); hill(270,380,190,85,250,'#5a6260',-8,3,1.6,2.3); moon((-100,-200,400),(-140,380,120),8.5e6); moon((260,-160,420),(230,380,110),7e6); moon((-200,-260,300),(-40,60,60),1.4e6)
M=xf(*T(hx,hy),160); lathe([(9,0),(6.5,20),(6.3,112)],G,n=18,M=M); lathe([(7,104),(15,112),(18,117),(18,126),(16,130),(16,138),(11,143),(6,146)],lin('#a9b0bc'),n=30,M=M)
for z,r in ((114,16.8),(120,18.4),(133,16.4)): lathe([(r,z),(r,z+3)],lin('#ffe0b0' if z==120 else '#6fb8ff'),n=30,M=M,b=K)
lathe([(4,146),(3.2,180),(1.8,184),(1.4,214),(.6,236)],lin('#d8d4dc'),n=10,M=M); [dot((0,-3.6,z),1.1,'#6fb8ff',M) for z in range(150,232,8)]; dot((0,0,238),1.8,'#ff3322',M)
flood(M,ring(75,12,5),(0,0,80),1.6e6,'#6fb0ff',65); flood(M,ring(60,90,4),(0,0,170),7e5,'#8fc4ff',65)
# ---------- Lotte World Tower, 555 m ----------
LX,LY=T(280,-40); Q=xf(LX,LY,4,.3)
def lt(z): k=34*(1-.62*(z/555)**1.9); return [(k*math.copysign(abs(math.cos(a))**.7,math.cos(a)),k*math.copysign(abs(math.sin(a))**.7,math.sin(a))) for a in (2*math.pi*i/20 for i in range(20))]
skin(Q,lt,0,500,50,lin('#93a0b6'),.62,.6,gap=(.1,.28))
for s in (-1,1): loft(Q,[[(x*.5+s*lt(z)[0][0]*.5,y*.96,z) for x,y in lt(z)] for z in (498,520,540,555)],lin('#cfdcf0'))
for z in range(0,555,9):
    for i in (3,13): a=lt(z)[i];b=lt(min(z+9,555))[i]; beam((a[0]*1.02,a[1]*1.02,z),(b[0]*1.02,b[1]*1.02,z+9),1.6,lin('#d8ecff'),Q,b=K)
flood(Q,ring(120,380,4,0),(0,0,520),1.8e6,'#d8e8ff',45); dot((0,0,558),2.2,'#ff3322',Q)
# ---------- 63 Building, 249 m of gold glass ----------
KX,KY=T(-330,-85); P=xf(KX,KY,4,-.2); skin(P,lambda z:sq(30-9*(z/249)**2,14),0,249,30,lin('#c08a3c'),.75,0,gap=(.08,.25)); flood(P,[(-60,-90,5),(60,-90,5)],(0,0,130),1.8e6,'#ffb84a',75)
# ---------- Gyeongbokgung: gate and throne hall (drawn about twice real size) ----------
def hall(x,y,w,d,tiers,base=10,s=1.9):
    A=xf(*T(x,y),4,0,s); box(0,0,0,w*1.35,d*1.5,base*.45,lin('#cfc8b8'),A); z=base*.45; ww,dd=w,d
    for k in range(tiers):
        box(0,0,z,ww*.86,dd*.8,8,lin('#a63f2c'),A); windows(0,0,z-1,ww*.86,dd*.8,9,A,1.6,fh=7,cw=5,cool=0,fill=(.6,.7)); box(0,0,z+7,ww*.95,dd*.95,1.6,lin('#3f8a72'),A); roof(A,ww,dd,z+8.6,8,1.28,'#4a5a66',.62); z+=13; ww*=.8; dd*=.78
    flood(A,[(-w,-d*2.2,2),(w,-d*2.2,2),(0,-d*2.6,1)],(0,0,18),9e5,'#ffc98a',85); return A
hall(-150,-128,40,18,2,8,1.7); hall(-150,-38,46,30,2,22,2.35)
for s in (-1,1): W_=xf(*T(-150+s*62,-128),4); box(0,0,0,70,5,11,lin('#b8ad98'),W_); roof(W_,70,7,11,4,1.2,'#4a5a66',.95)
# ---------- Banpo Bridge and its rainbow fountain ----------
B=xf(*T(10,-330),0,math.radians(3)); deck(B,-660,660,26,22,lin('#9aa0a8'))
for x in range(-576,577,64): box(x,0,-4,8,20,24,lin('#8c9098'),B)
R=['#ff3b30','#ff8a2a','#ffd24a','#4dff88','#3f8cff','#b061ff']
for i in range(140):
    x=-420+i*6; c=tuple(v*.75 for v in lin(R[int(i/140*18)%6])); 
    for s in (-1,1):
        p=None
        for k in range(6): u=k/5; q=(x,s*(13+34*u),20+13*u*1.2-34*u*u); p and beam(p,q,1.5,c,B,b=K); p=q
# ---------- hanok roofs around the palace ----------
hz=[]
for i in range(150):
    x,y=rng.uniform(-262,-62),rng.uniform(-118,20)
    if abs(x+150)<62 or any(math.hypot(x-a,y-b)<19 for a,b in hz) or not inside(north,x*U,(y-14)*U): continue
    hz.append((x,y)); h=xf(*T(x,y),4,rng.choice((0,math.pi/2))+.05); w,d=rng.uniform(18,24)*U,11*U; box(0,0,0,w,d,6*U,lin('#e6d8bc'),h); windows(0,0,0,w,d,6*U,h,1.6,fh=5*U,cw=4*U,cool=0,fill=(.7,.6)); roof(h,w,d,6*U,5.5*U,1.25,'#5a6874',.8)
for i in range(16): x=-222+i*9.6; dot((*T(x,-139),4+7*U),1.0,('#ff5a4a','#ffd24a','#5fb4ff')[i%3])
# ---------- Parc1, 333 m, with its red corner columns ----------
for x,y,h in ((-428,-92,300),(-392,-52,235)):
    P1=xf(*T(x,y),4,.08); box(0,0,0,54,46,h,lin('#8d98a8'),P1); windows(0,0,0,54,46,h,P1,.7,fh=9,cw=7,cool=.5,fill=(.7,.5)); box(0,0,h,44,36,8,lin('#8d98a8'),P1)
    for sx in (-1,1): beam((sx*28,-24,0),(sx*28,-24,h+12),4.2,lin('#ff3a2a'),P1,b=K); beam((sx*28,24,0),(sx*28,24,h+12),4.2,lin('#d8362c'),P1)
    beam((-28,-24,h+10),(28,-24,h+10),3.2,lin('#ff3a2a'),P1,b=K); dot((0,0,h+13),1.4,'#ff3322',P1)
# ---------- Dongdaemun Design Plaza: a silver wave ----------
DD=xf(*T(88,-128),4,math.radians(4),1.25); S=[]; n=40; f=lambda t:26+13*math.sin(t*math.pi*1.7+.5)
for j in range(9):
    b=j/8; k=math.sqrt(max(0,1-b**2.4)); S.append([(98*(.2+.8*k)*math.copysign(abs(math.cos(a))**.8,math.cos(a)),36*k*math.copysign(abs(math.sin(a))**.9,math.sin(a)),b*f((math.cos(a)+1)/2)+.2*j) for a in (2*math.pi*i/n for i in range(n))])
loft(DD,S,lin('#d4dae4'),smooth=True); flood(DD,[(-80,-90,3),(0,-100,3),(80,-90,3)],(0,0,18),3.6e5,'#cfd8ff',95)
for j in range(1,6):
    b=j/8; k=math.sqrt(max(0,1-b**2.4))
    for i in range(46):
        a=math.pi+math.pi*(i+.5*(j%2))/46; dot((99.5*(.2+.8*k)*math.copysign(abs(math.cos(a))**.8,math.cos(a)),-37.4*k*abs(math.sin(a))**.9,b*f((math.cos(a)+1)/2)+.3*j),.42,('#ffffff','#b58cff','#8fd8ff')[(i//6+j)%3],DD)
# ---------- Lotte World's Magic Island castle ----------
MC=xf(*T(214,-143),4,0,1.55); pk=lin('#f2dfe8'); box(0,0,0,38,22,13,pk,MC); windows(0,0,0,38,22,13,MC,1.5,fh=9,cw=6,cool=0,fill=(.4,.6))
for x,y,r,h,c in ((-19,-11,4,22,'#4f7fe0'),(19,-11,4,22,'#4f7fe0'),(-9,-2,4.6,32,'#e05a9a'),(9,-2,4.6,30,'#4f7fe0'),(0,2,6,44,'#4f7fe0'),(-19,11,4,20,'#e05a9a'),(19,11,4,20,'#e05a9a')):
    lathe([(r,0),(r,h),(r*1.25,h+1)],pk,x,y,12,MC); lathe([(r*1.3,h+1),(.1,h+r*3)],lin(c),x,y,12,MC); dot((x,y,h+r*3.1),1,'#ffd24a',MC)
    for k in range(8): dot((x+r*1.3*math.cos(k*.785),y+r*1.3*math.sin(k*.785),h+.6),.5,('#ff8fc4','#8fd8ff')[k%2],MC)
flood(MC,[(-26,-46,2),(26,-46,2)],(0,0,20),2.6e5,'#e8c4ff',90)
# ---------- Some Sevit, the floating islands by the bridge ----------
for x,y,r,c in ((338,-258,23,'#b58cff'),(388,-246,17,'#5fd0ff'),(296,-262,15,'#ff8fc4')):
    SV=xf(*T(x,y),0,rng.uniform(-.3,.3),U); lathe([(r*1.25,-1),(r*1.25,3)],lin('#d8dce4'),n=24,M=SV); loft(SV,[circ(r*k,z,18,0,r*k*.8) for k,z in ((.8,3),(1.02,8),(1.08,13),(.9,18),(.55,20.5))],lin('#e6eaf2'),smooth=True)
    for z,k in ((6,.98),(10.5,1.09),(15,1.04)): loft(SV,[circ(r*k,z,18,0,r*k*.8),circ(r*k,z+1.6,18,0,r*k*.8)],dim(c,.8),K,cap=False)
# ---------- the old city wall climbing Namsan, and the cable car ----------
p=None
for i in range(46):
    t=i/45; a=math.radians(248-70*t); k=.97-.80*t; x,y=hx+190*k*math.cos(a)*(1+.05*math.sin(t*20)),hy+120*k*math.sin(a); q=(x*U,y*U,top(x,y)+3)
    if p: beam(p,q,4,lin('#c9b48c'),h=8); dot((q[0],q[1]-3,q[2]+5),1.15,'#ffc46e')
    p=q
a0,a1=Vector((*T(hx+118,hy-88),24)),Vector((*T(hx+14,hy-10),top(hx+14,hy-10)+14)); beam(a0,a1,.8,lin('#c8d0e0'))
for t in (.25,.6,.85): q=a0.lerp(a1,t); box(q.x,q.y,q.z-9,9,6,7,lin('#ffd9a0'),Matrix(),b=K)
# ---------- the rest ----------
st=Streets(4,98,92,13,ox=30,oy=-28); t=Town((LX,LY,48*U),(KX,KY,40*U),(*T(-150,-90),92*U),(*T(-215,-120),30*U),(*T(-85,-120),30*U),(*T(-428,-92),36*U),(*T(-392,-52),36*U),(*T(88,-128),76*U),(*T(30,-130),36*U),(*T(148,-130),36*U),(*T(214,-143),42*U),*[(*T(a,b),12*U) for a,b in hz])
tst=clear((LX,LY,42*U),(KX,KY,34*U),(*T(-150,-60),76*U),(*T(88,-128),66*U),(*T(214,-143),34*U)); notn=lambda x,y,r:math.hypot((x/U-hx)/185,(y/U-hy)/115)>1 and y/U<285; off=lambda x,y,r:tst(x,y,r) and notn(x,y,r) and st.off(x,y,r)
for i in range(7):
    x,y=332+i*20,-160+i*4.5; w=17*U
    if t.free(north,x*U,y*U,w*.6): t.p.append((x*U,y*U,w*.68)); neon(x,y,.08,w,rng.uniform(36,62)*U)
t.fill(north,5200,lambda x,y:(rng.uniform(16,46)+(rng.uniform(25,100) if x>120 and y>-60 else 0)+(rng.uniform(10,60) if x<-300 else 0))*U,(16,31),4,off,make=rich,lit=.62,cool=.35)
st.draw(north,lambda x,y,r:notn(x,y,r) and math.hypot(x-LX,y-LY)>44*U and abs(x/U+150)>66 and not(y/U<-88 and 10<x/U<250),cars=.6); streetglow(t,north,70,test=notn); t.trees(north,400,(6,11),test=off)
for i in range(430):
    a=rng.uniform(0,6.28);r=rng.uniform(.13,.97);x,y=hx+185*r*math.cos(a),hy+115*r*math.sin(a); tree(x*U,y*U,rng.uniform(7,12)*U,top(x,y)-2)
crowd(north,320,test=lambda x,y,r:True)
ship(-200,-420,8,40,'#23466b','#ffffff'); ship(120,-430,175,34); ship(-330,-270,12,30); yakata(-60,-400,-8,40); yakata(-320,-385,14,34,'#ffb04a'); barge(30,-262,2); launch(-120,-250,10); launch(200,-250,172)
done('seoul',(-40,-800,150),(30,0,170),37)
