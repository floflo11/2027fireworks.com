import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from more import wheel
from detail_east import *
U=begin(1080); accents('#ffd9a0','#7fd4ff','#fff0d0','#b58cff')
SAND='#7d6a50'
main=ground([(-530,-140),(-400,-230),(-290,-215),(-215,-120),(-110,-60),(40,-45),(150,-80),(215,-20),(300,40),(420,60),(560,140),(420,420),(0,560),(-420,420)],top=SAND,wall='#b59a70')
fut=ground([(-330,-330),(-230,-360),(-150,-310),(-160,-240),(-240,-215),(-330,-240)],top=SAND,wall='#b59a70')
isl=ground([(265,-215),(330,-250),(385,-215),(380,-160),(320,-135),(268,-165)],top='#8d7654',wall='#c9ae80'); quay(main,'#ffc878',.7); quay(fut); quay(isl); skylight(.5)
GL=lin('#9fb2c8'); WHITE=lin('#e8ecf0')
# ---------- Burj Khalifa, 828 m: 24 setbacks spiralling up a Y plan ----------
X,Y=T(-5,45); M=xf(X,Y,4,math.radians(30))
circle=lambda cx,cy,r,n=12:(lambda z:[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)])
def silver(q):      # the New Year light show: gold at the foot, rose and violet, ice at the top
    st_=[(0,'#ffc860'),(.3,'#ffe2b0'),(.52,'#ff9ac4'),(.72,'#a98cff'),(1,'#a8e4ff')]; q=min(.999,max(0,q)); k=max(i for i in range(4) if st_[i][0]<=q); u=(q-st_[k][0])/(st_[k+1][0]-st_[k][0]); a,b=lin(st_[k][1]),lin(st_[k+1][1]); m=rng.choice((.85,1,1.1)); return tuple(m*(x*(1-u)+y*u) for x,y in zip(a,b))
for i in range(3):
    a=i*2*math.pi/3; c,s=math.cos(a),math.sin(a)
    for j in range(8):
        h=590-(3*j+i)*23.5; d=11+j*7.6; r=12.5-.35*j
        skin(M,circle(d*c,d*s,r),0,h,max(4,int(h/17)),GL,.62,.5,gap=(.2,.16),tint=lambda q,h=h:silver(q*h/640)); dot((d*c+r*c,d*s+r*s,h+3),1,'#fff6e0',M)
        for z in range(40,int(h),46): dot(((d+r+1)*c,(d+r+1)*s,z),.55,'#fff6e0',M)
skin(M,circle(0,0,13),560,640,6,GL,.9,.4,tint=lambda q:silver(.9+q*.1))
lathe([(10,640),(10,672),(7.5,676),(7.5,706),(5,710),(5,742),(2.8,746),(2,790),(.8,828)],WHITE,n=12,M=M); dot((0,0,831),2.2,'#ff3322',M)
for z in (640,676,710,746): lathe([(11.5-(z-640)*.075,z),(11.5-(z-640)*.075,z+4)],lin('#fff0cc'),n=12,M=M,b=K)
flood(M,ring(230,8,6,0),(0,0,260),1.3e6,'#ffd9a4',62); flood(M,ring(150,420,3),(0,0,690),1.1e6,'#c4dcff',55)
# ---------- the fountain in the lake at its foot ----------
def jet(x,y,h,lean=0,dr=0):
    for sp in (-1,0,1):          # each nozzle throws three thin, arching threads
        p=(x,y,1); n=7; dx=math.cos(dr)*lean*h+sp*.10*h
        for k in range(1,n+1):
            t=k/n*1.55; q=(x+dx*t,y+math.sin(dr)*lean*h*t,max(1,h*(2*t-t*t)*(1-.10*abs(sp)))); g=(1-.5*t)*.75
            beam(p,q,(.34+.3*t)*U,tuple(v*g for v in lin('#ffe9c6')),b=W); p=q
for i in range(22): a=2*math.pi*i/22; jet(*T(-5+64*math.cos(a),-160+27*math.sin(a)),(24+9*math.sin(3*a))*U,.35,a)
for i in range(9): x=-52+i*13; jet(*T(-5+x,-160+10*math.sin(x/16)),(50+20*math.cos(x/18))*U)
# ---------- Burj Al Arab, 321 m: a sail on its own island ----------
A=xf(*T(318,-190),4,math.radians(-24),1.32); n=16
def sail(z): # curved Teflon wall in front, straight spine behind
    t=z/270; b=52*(1-t**2.1)*1.02+3; return [(b*math.cos(q)*1.0-26,30*(1-.55*t)*math.sin(q)) for q in (-math.pi/2+math.pi*i/(n-1) for i in range(n))]
loft(A,[[(x,y,270*i/18) for x,y in sail(270*i/18)] for i in range(19)],lin('#f4f1ea'))
for i in range(2,17):
    p=[(x*1.0+(.6 if x>-26 else 0),y*1.012,270*i/18) for x,y in sail(270*i/18)]
    for a,b in zip(p,p[1:]): beam(a,b,1.6,lin('#7fc4ff') if i%2 else lin('#ffd9a0'),A,b=K)
beam((-28,0,0),(-28,0,321),5,WHITE,A)
for s in (-1,1):
    p=None
    for i in range(15): z=300*i/14; q=(-28+58*math.sin(math.pi*(.5+.5*i/14)),s*(31*(1-i/14)+1.5),z); p and beam(p,q,4,WHITE,A); p=q
lathe([(.01,212),(13,214),(13,217),(.01,217)],WHITE,-42,0,18,A); dot((-28,0,324),1.6,'#ff3322',A)
flood(A,[(150,-60,5),(150,60,5),(110,0,5)],(0,0,130),1.0e6,'#dceaff',70)
# ---------- Museum of the Future, 77 m: the torus with an eye ----------
F=xf(*T(-240,-288),4,math.radians(14),1.55); lathe([(62,0),(56,8),(44,15),(28,18),(.01,18)],lin('#4d6a45'),n=32,M=F); ny,nx=14,40
pt=lambda i,j,e=0:(lambda a,b:((38+(13.5+e)*math.cos(b)+4*math.sin(a))*math.cos(a)*1.0,(12.5+e)*math.sin(b),16+34+(27+(9.5+e)*math.cos(b))*math.sin(a)*1.0))(2*math.pi*i/nx,2*math.pi*j/ny)
vs=[pt(i,j) for i in range(nx) for j in range(ny)]; L.add(ap(F,vs),[(i*ny+j,((i+1)%nx)*ny+j,((i+1)%nx)*ny+(j+1)%ny,i*ny+(j+1)%ny) for i in range(nx) for j in range(ny)],lin('#c7d2dc'),True)
for k in range(9): # script-like strokes of light
    p=None; o=rng.uniform(0,6.28); kk=dim('#cfe6ff',.55)
    for i in range(nx+1):
        q=pt(i,ny*(.02+k/9)+1.5*math.sin(i*.55+o)+.8*math.sin(i*1.3+o),.6); (p and i%7) and beam(p,q,1.15,kk,F,b=K); p=q
flood(F,[(0,-130,6),(-110,-60,6),(110,-60,6),(0,130,6)],(0,0,50),9e4,'#b9d0ff',75); lamp('POINT',F@Vector((0,0,50)),None,1.2e5,'#8fb4ff',5)
# ---------- Dubai Frame, 150 m ----------
D=xf(*T(-352,-150),4,math.radians(12),1.5); gold=lin('#e0ac4c')
for s in (-1,1): box(s*41,0,0,11,8,150,gold,D); windows(s*41,0,0,11,8,150,D,1.3,fh=15,cw=9,cool=0,fill=(.5,.6))
box(0,0,139,93,8,11,gold,D); box(0,0,0,93,10,8,gold,D); beam((-35,-5,139),(35,-5,139),2.2,lin('#ffd27a'),D,b=K); beam((-35,-5,9),(-35,-5,139),2.2,lin('#ffd27a'),D,b=K); beam((35,-5,9),(35,-5,139),2.2,lin('#ffd27a'),D,b=K); flood(D,[(-60,-110,5),(60,-110,5)],(0,0,80),1.3e6,'#ffcf80',80)
# ---------- the towers of Sheikh Zayed Road ----------
def needle(x,y,w,d,h,rot,lit,cool):
    if h<150*U or rng.random()<.45: return rich(x,y,w,d,h,rot,lit,cool)
    N=xf(x,y,4,rot); k=rng.randint(0,2); c=rng.choice(TOWER)
    sec=(lambda z:[(w*.5*(1-.35*z/h)*math.cos(q),w*.5*(1-.35*z/h)*math.sin(q)) for q in (2*math.pi*i/10+(z/h*1.57 if k==0 else 0) for i in range(10))])
    skin(N,sec,0,h,int(h/(8*U)),c,.6,.4,gap=(.14,.25)); r=w*.32
    lathe([(r,h),(r*.4,h+18*U),(.6*U,h+20*U),(.4*U,h+40*U)],lin('#c9d2dc'),n=10,M=N); lathe([(r*1.02,h),(r*1.02,h+2*U)],rng.choice(WARM+COOL),n=10,M=N,b=K); dot((0,0,h+41*U),1.4,'#ff3322',N)
# ---------- Emirates Towers, the twisting Cayan Tower, JW Marriott twins, Ain Dubai ----------
for x,y,h,s_ in ((112,2,355,1),(152,28,309,-1)):
    E=xf(*T(x,y),4,math.radians(20*s_)); c=lin('#aebccb'); r=30; tri=[(r*math.cos(a),r*math.sin(a)) for a in (math.radians(q) for q in (-90,30,150))]; ed=[(tri[i][0]*(1-u/4)+tri[(i+1)%3][0]*u/4,tri[i][1]*(1-u/4)+tri[(i+1)%3][1]*u/4) for i in range(3) for u in range(4)]
    skin(E,lambda z:ed,0,h*.8,26,c,.7,.5,gap=(.1,.26)); loft(E,[[(px,py,h*.8) for px,py in ed],[(px*.96,py*.96,h*.8+4+(h*.2)*max(0,(py+30)/45)) for px,py in ed]],lin('#d8e2ec')); beam((0,14,h*.9),(0,14,h+18),2,lin('#d8e2ec'),E); dot((0,14,h+20),1.5,'#ff3322',E)
    beam((0,-30.6,0),(0,-30.6,h*.8),2,dim('#bfe0ff',.7),E,b=K); flood(E,[(-40,-110,h*.45),(40,-110,h*.45)],(0,0,h*.88),7e5,'#cfe4ff',60)
CY_=xf(*T(-112,-12),4,0,1.15); skin(CY_,lambda z:[(a*math.cos(q)-b*math.sin(q),a*math.sin(q)+b*math.cos(q)) for q in (z/306*1.5708,) for a,b in ((-22,-17),(-7,-17),(7,-17),(22,-17),(22,-6),(22,6),(22,17),(7,17),(-7,17),(-22,17),(-22,6),(-22,-6))],0,306,40,lin('#b9c2d0'),.75,.3,gap=(.14,.25))
for c0 in ((-22,-17),(22,-17)):
    p=None
    for i in range(25): z=306*i/24; q=z/306*1.5708; v=(1.03*(c0[0]*math.cos(q)-c0[1]*math.sin(q)),1.03*(c0[0]*math.sin(q)+c0[1]*math.cos(q)),z); p and beam(p,v,2.2,dim('#8fd8ff',.75),CY_,b=K); p=v
flood(CY_,[(-70,-110,5),(70,-110,5)],(0,0,150),1.1e6,'#cfdcff',75)
for s_ in (-1,1):
    J=xf(*T(226+s_*17,64),4,.1); skin(J,lambda z:[(px*22*(1-.12*(z/355)**3),py*20) for px,py in sq(1,1,3)],0,318,34,lin('#a8a49c'),.7,.2,gap=(.14,.24)); rloft(J,[(19,19,318),(10,10,340),(.6,.6,366)],lin('#d8c49a')); flood(J,[(0,-70,300)],(0,0,340),2.6e5,'#ffd890',80); dot((0,0,368),1.5,'#ff3322',J)
wheel(xf(*T(-458,-86),4,math.radians(18)),112,128,('#5fb4ff','#8f7bff','#5fe0ff','#ff7ad0'),14,30)
# ---------- fill ----------
st=Streets(9,96,92,14,ox=30,oy=22); vis=clear((*T(-352,-150),62*U),(*T(112,2),18*U),(*T(152,28),18*U),(*T(-112,-12),20*U),(*T(-458,-86),52*U),(*T(226,64),30*U))
t=Town((X,Y,84*U),(*T(-352,-150),36*U),(*T(-458,-86),34*U),(*T(112,2),22*U),(*T(152,28),22*U),(*T(-112,-12),22*U),(*T(209,64),18*U),(*T(243,64),18*U)); ok=lambda x,y,r:st.off(x,y,r) and vis(x,y,r) and not(abs(x-X)<74*U and y<Y)
t.fill(main,5200,lambda x,y:(15+min(1,max(0,(math.hypot(x+5,y-45)-60)/140))*(rng.uniform(20,65)+125*math.exp(-((y-170)/100)**2)*rng.random()))*U,(17,31),9,ok,make=needle,lit=.64,cool=.3)
st.draw(main,lambda x,y,r:math.hypot(x-X,y-Y)>80*U,cars=.7); streetglow(t,main,64); streetglow(t,fut,6); streetglow(t,isl,5)
crowd(main,330); crowd(fut,60)
def palm(x,y,h):
    beam((x,y,4),(x,y,4+h),.7*U,lin('#7a6044'))
    for i in range(5): a=i*1.257; e=(x+math.cos(a)*h*.45,y+math.sin(a)*h*.45,4+h*.82); m=(x+math.cos(a)*h*.26,y+math.sin(a)*h*.26,4+h*1.1); beam((x,y,4+h),m,.9*U,lin('#3f6a3c')); beam(m,e,.7*U,lin('#3f6a3c'))
for q,n in ((main,420),(fut,130),(isl,80)):
    xs=[p[0] for p in q];ys=[p[1] for p in q]
    for _ in range(n):
        x,y=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys))
        if t.free(q,x,y,4*U) and math.hypot(x-T(-240),y-T(-288))>104 and math.hypot(x-T(325),y-T(-190))>92 and (q is not main or st.off(x,y,4*U)): t.p.append((x,y,5*U)); palm(x,y,rng.uniform(8,13)*U)
def dhow(x,y,deg):
    B=xf(x*U,y*U,0,math.radians(deg),U*1.1); prism([(-14,-4),(9,-4.5),(18,0),(9,4.5),(-14,4)],-1,4.5,lin('#6a3f22'),B); beam((0,0,4),(0,0,26),.9,lin('#6a3f22'),B); L.add(ap(B,[(-11,.3,7),(9,.3,9),(1,.3,30)]),[(0,1,2),(2,1,0)],lin('#efe3cc'))
    for i in range(7): bulb((-12+i*4,-5,6),.8,lin('#ffcf80'),B)
dhow(110,-330,12); dhow(200,-120,150); dhow(-60,-400,-8); ship(-90,-250,20,24); ship(215,-370,185,30,'#e8e4da','#ffffff')
yakata(40,-262,-6,36,'#ffd24a'); yakata(-70,-318,10,34,'#ffb04a'); barge(20,-380,3,50); launch(150,-250,12); launch(270,-330,-14); launch(-400,-290,20)
done('dubai',(120,-740,120),(20,-60,200),38)
