import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(470); accents('#7fd4ff','#ffd9a0','#b58cff','#8fffe0')
bay=ground([(-20,-130),(120,-150),(260,-160),(400,-150),(560,-80),(480,330),(100,560),(-60,420),(-70,120)],top='#33473a')
cbd=ground([(-560,-120),(-420,-190),(-300,-215),(-215,-190),(-170,-110),(-140,20),(-130,200),(-140,420),(-300,500),(-560,300)],top='#4a4a4c'); quay(bay,'#c9a8ff',.6); quay(cbd); skylight(.54)
W_=lin('#d8dbe2')
# ---------- Marina Bay Sands: three 194 m towers under a 340 m sky park ----------
S=xf(*T(150,-10),4,math.radians(-3))
for k in (-1,0,1):
    x=k*96
    for v,le in ((-1,1),(1,.15)):   # front leg leans in, back leg nearly upright
        y=lambda z:v*(7+22*le*max(0,1-z/125)**1.7)
        loft(S,[[(x-33+3*k*z/194,y(z)-6.5,z),(x+33+3*k*z/194,y(z)-6.5,z),(x+33+3*k*z/194,y(z)+6.5,z),(x-33+3*k*z/194,y(z)+6.5,z)] for z in [194*i/16 for i in range(17)]],lin('#9ea3b2'))
        for r in range(44):
            for c in range(15):
                z=3+r*4.3
                if rng.random()<.62:
                    q=lambda u,z:(x-33+3*k*z/194+66*u,y(z)+v*6.9,z); u0,u1=(c+.12)/15,(c+.88)/15; p=[q(u0,z),q(u1,z),q(u1,z+2.5),q(u0,z+2.5)]; W.add(ap(S,p if v<0 else p[::-1]),[(0,1,2,3)],pick(.06))
park=[(-172+344*i/24,-19*math.sin(math.pi*min(1,(i+1.2)/25.5))**.55-6*math.sin(math.pi*i/24)) for i in range(25)]; park+=[(x,-y-12*math.sin(math.pi*i/24)) for i,(x,y) in reversed(list(enumerate(park)))]
prism(park,194,197,W_,S); prism([(x*.985,y*.9) for x,y in park],197,202,lin('#eceef4'),S); prism([(x*.99,y*1.03) for x,y in park],198.2,199.6,dim('#ffdca8',.5),S,b=K)
for i in range(40): x=rng.uniform(-150,150); tree(*(S@Vector((x,rng.uniform(-8,4),0))).xy,6,206)
for i in range(30): dot((-160+i*11,-14,205),.8,'#ffd9a0',S)
flood(S,[(-96,-150,6),(0,-150,6),(96,-150,6)],(0,0,120),3.2e5,'#ffd9a8',75); flood(S,[(-150,-110,120),(150,-110,120)],(0,0,197),5e5,'#dfe8ff',70)
box(0,-62,0,300,40,18,lin('#a9b0bc'),S); windows(0,-62,0,300,40,18,S,1.7,fh=14,cw=9,cool=0,fill=(.8,.7))
for i in range(24): u=-1+2*i/23; beam((u*150,-84,16+9*math.cos(u*4.7)),(u*150,-40,24+9*math.cos(u*4.7)),13,lin('#c9d0dc'),S,.8)
# ---------- ArtScience Museum: the lotus, 60 m ----------
A=xf(*T(-15,-108),4); 
for i in range(10):
    a=2*math.pi*i/10+.2; h=34+24*(.5+.5*math.sin(a*1+.6)); R=A@Matrix.Rotation(a,4,'Z'); s=[]
    for j in range(9): t=j/8; r=6+34*t**.8; z=5+h*t**1.9; w=2.5+7.5*math.sin(math.pi*min(1,t*.62+.05)); th=1+7*math.sin(math.pi*t*.8+.1); s.append([(r,-w,z),(r+th*.4,0,z-th*.9),(r,w,z),(r-th*.5,0,z+th*.25)])
    loft(R,[[p for p in q] for q in s],lin('#f1f0f4')); 
flood(A,ring(62,3,6),(0,0,26),1.5e5,'#c9a8ff',90); lamp('POINT',A@Vector((0,0,24)),None,1.3e5,'#ff9ad8',6)
# ---------- Singapore Flyer, 165 m ----------
wheel(xf(*T(330,-60),4,math.radians(-14)),72,90,('#8f7bff','#5fb4ff','#ff7ad0'),9,28)
# ---------- Supertrees, 25 to 50 m ----------
for x,y,h in ((225,-105,50),(262,-120,38),(290,-98,44),(248,-90,30),(205,-128,30),(312,-125,32)):
    M=xf(*T(x,y),4); lathe([(4.6,0),(2.8,h*.3),(2.5,h*.72),(4.5,h*.84)],lin('#7a4a8a'),n=14,M=M)
    for i in range(18):
        a=2*math.pi*i/18; c,s=math.cos(a),math.sin(a); p=None
        for j in range(5): t=j/4; q=((2.6+h*.36*t**1.5)*c,(2.6+h*.36*t**1.5)*s,h*(.7+.3*t**.7)); p and beam(p,q,.8,lin('#c77adf'),M); p=q
        dot(p,.8,('#ff6ad5','#8f7bff','#5fe0ff')[i%3],M)
    flood(M,[(h*.7,-h*.7,1),(-h*.7,-h*.7,1)],(0,0,h*.75),1.3e5,'#d86aff',80)
# ---------- The Merlion (drawn 3 times real size) and Esplanade ----------
m=xf(*T(-190,-195),4,math.radians(-28),3.3); wc=lin('#f2efe6'); box(0,0,-2,7,7,3,lin('#b8b0a0'),m); lathe([(2.9,1),(2.6,1.6)],lin('#8fc4d8'),n=14,M=m)
lathe([(2.0,1.4),(2.35,2.3),(2.1,3.6),(1.55,5.0),(1.45,6.4)],wc,n=16,M=m)                    # upright fish body
for r_ in range(4): lathe([(2.34-.22*r_-.05*r_*r_,2.2+r_*.85),(2.46-.22*r_-.05*r_*r_,2.3+r_*.85),(2.2-.22*r_-.05*r_*r_,2.55+r_*.85)],lin('#cfcabb'),n=16,M=m)      # rows of scales
p=None
for k in range(10): t_=k/9; q=(-1.2-2.6*math.sin(t_*2.3),0,1.5+4.6*t_*t_+.6*t_); p and beam(p,q,1.7*(1-t_*.5),wc,m); p=q
for v in (-1,1): beam(p,(p[0]-.9,v*1.7,p[2]+1.9),.6,wc,m); beam(p,(p[0]-.2,v*.7,p[2]+2.3),.5,wc,m)     # tail fin
S_=[]
for x_,r_,z_ in ((-1.9,.9,7.9),(-1.5,2.1,7.9),(-.6,2.75,7.8),(.2,2.6,7.8),(.6,1.9,7.9)): S_.append([(x_,r_*(1+.09*(k%2))*math.cos(2*math.pi*k/20),z_+r_*(1+.09*(k%2))*math.sin(2*math.pi*k/20)) for k in range(20)])
loft(m,S_,lin('#dcd6c6'))                                                                        # the mane, a ridged ruff
lathe([(.01,6.3),(1.35,6.7),(1.75,7.7),(1.5,8.8),(.01,9.5)],wc,1.0,0,14,m)                        # head
loft(m,[[(x_,y_*w_,7.3+z_*h_) for y_,z_ in ((-1,-1),(1,-1),(1,1),(-1,1))] for x_,w_,h_ in ((1.6,1.15,.95),(2.7,.95,.72),(3.3,.8,.5))],wc); box(3.2,0,7.65,.45,.7,.45,lin('#8a8478'),m); beam((1.7,0,6.25),(2.9,0,6.15),1.1,wc,m,.4)      # muzzle, nose, open jaw
for s_ in (-1,1): lathe([(.6,0),(.45,.6),(.05,1.0)],wc,.5,s_*1.55,8,m@Matrix.Translation((0,0,9.1))); box(2.02,s_*.72,8.25,.4,.42,.36,lin('#1e1e26'),m)
for v in (-.35,0,.35):
    p=None
    for i in range(12): t_=i/11; q=(3.1+9.5*t_,v*(1+1.5*t_),6.75+1.4*t_-9.2*t_*t_); p and beam(p,q,.26,dim('#cfe8ff',.75),m,b=K); p=q
flood(m,[(8,-14,.5),(-8,-15,.5),(14,4,.5)],(0,0,5.5),9e4,'#fff2dc',80)
for x,y,r in ((-105,40,34),(-60,64,30)):
    E_=xf(*T(x,y),4,.5); dome(E_,0,0,0,r,lin('#a59a7c'),30,False,.72)
    for i in range(1,8):
        for j in range(26): th=math.pi/2*i/8.5; a=2*math.pi*(j+.5*(i%2))/26; e=r+.7; dot((e*math.cos(th)*math.cos(a),e*math.cos(th)*math.sin(a),e*.72*math.sin(th)),.75,'#ffd58a',E_)
# ---------- the Fullerton Hotel, the Helix Bridge, the glass sphere on the water, the garden domes ----------
FH=xf(*T(-245,-172),4,math.radians(10),1.0); temple(FH,64,30,24,12,lin('#e6d9bd'),b=4); box(0,3,31,58,24,7,lin('#d9ccb0'),FH); windows(0,3,30,58,24,8,FH,1.6,fh=7,cw=5,cool=0); flood(FH,[(-30,-48,2),(0,-54,2),(30,-48,2)],(0,0,18),1.5e5,'#ffc070',95)
a_,b_=Vector((*T(-32,-60),0)),Vector((*T(-138,-6),0)); HX=xf((a_.x+b_.x)/2,(a_.y+b_.y)/2,0,math.atan2((a_-b_).y,(a_-b_).x)); ln=(a_-b_).length; box(0,0,7,ln,7,1.2,lin('#8f8aa0'),HX)
for o_ in (0,math.pi):
    p=None
    for i in range(57): x=-ln/2+ln*i/56; a=o_+i*.5; q=(x,6.2*math.cos(a),12.5+6.2*math.sin(a)); p and beam(p,q,1.0,lin('#c9c4e0'),HX); i%2==0 and dot(q,.8,'#b58cff' if o_ else '#ff8fd0',HX); p=q
for x in range(-40,41,40): box(x,0,-3,4,6,10,lin('#8f8aa0'),HX)
AP=xf(*T(118,-184),0); lathe([(17,-1),(17,3)],lin('#4a4a50'),n=28,M=AP); lathe([(17*math.cos(math.pi/2*i/8) if i<8 else .01,3+17*math.sin(math.pi/2*i/8)) for i in range(9)],lin('#7a6a58'),n=20,M=AP,smooth=False); lamp('POINT',AP@Vector((0,-26,6)),None,3e4,'#ffd9a0',4)
for i in range(7):
    for j in range(20): th=math.pi/2*(i+.12)/8; t1=math.pi/2*(i+.88)/8; a0,a1=2*math.pi*(j+.1)/20,2*math.pi*(j+.9)/20; e=17.3; f=lambda th,a:(e*math.cos(th)*math.cos(a),e*math.cos(th)*math.sin(a),3+e*math.sin(th)); W.add(ap(AP,[f(th,a0),f(th,a1),f(t1,a1),f(t1,a0)]),[(0,1,2,3)],dim('#ffc878',.85-.05*i))
deck(xf(*T(118,-158),0,math.pi/2),-14*U,14*U,5,4.4,lin('#8a8680'),gap=9)
for x,y,rx,ry,h in ((398,-116,52,24,30),(444,-66,34,22,42)):
    G=xf(*T(x,y),4,math.radians(18)); S=[[(rx*k*math.cos(a)*U,ry*k*math.sin(a)*U,h*z*(1+.18*math.cos(a))) for a in (2*math.pi*i/28 for i in range(28))] for k,z in ((1,0),(.99,.2),(.93,.45),(.8,.68),(.58,.87),(.3,.97),(.05,1))]
    loft(G,S,lin('#7fa0a8'),smooth=True); lamp('POINT',G@Vector((0,-ry*U-22,10)),None,5e4,'#8fffd0',5)
    for i in range(14):
        a=2*math.pi*i/28*1.0+math.pi; r_=[q[(i+14)%28] for q in S]; [beam(tuple(v*1.012 for v in u),tuple(v*1.012 for v in w_),.9,dim('#8fffe0',.6),G,b=K) for u,w_ in zip(r_,r_[1:])]
# ---------- the rest ----------
t=Town((*T(150,-10),0),(*T(-245,-172),38*U),(*T(-190,-195),24*U),(*T(398,-116),52*U),(*T(444,-66),36*U)); keep=lambda x,y,r:not(-40*U<x<370*U and y<70*U) and not(math.hypot(x+85*U,y-50*U)<52*U) and not(x>330*U and y<-20*U)
st=Streets(12,82,88,11,ox=-20,oy=6); vis=clear((*T(-245,-172),32*U),(*T(-190,-195),18*U)); H=lambda x,y:(rng.uniform(22,55)+rng.uniform(80,200)*math.exp(-((x+285)**2+(y+30)**2)/120**2))*U
t.fill(cbd,5200,H,(19,32),12,lambda x,y,r:vis(x,y,r) and st.off(x,y,r) and y>-172*U,lit=.66,cool=.4,make=rich); t.fill(bay,1700,lambda x,y:rng.uniform(16,64)*U,(18,32),5,keep,cool=.3,lit=.64,make=rich)
st.draw(cbd,cars=.6); streetglow(t,cbd,34); streetglow(t,bay,30,test=lambda x,y,r:y>20*U)
for i in range(420):
    q=rng.choice((bay,bay,cbd)); x,y=rng.uniform(-440,460)*U,rng.uniform(-215,300)*U
    if t.free(q,x,y,4*U,lambda x,y,r:not(-10*U<x<345*U and -75*U<y<40*U) and (q is bay or st.off(x,y,r))): t.p.append((x,y,3*U)); (palm if y<-60*U and rng.random()<.6 else bloom if rng.random()<.12 else tree)(x,y,rng.uniform(8,13)*U)
crowd(bay,260); crowd(cbd,240)
for i in range(95):     # the wishing spheres that float on the bay for the countdown
    a=rng.uniform(0,6.28); r_=rng.random()**.5; x,y=-108+62*r_*math.cos(a),-222+26*r_*math.sin(a)
    if not inside(cbd,x*U,y*U): dot((x*U,y*U,1.2*U),rng.uniform(.9,1.3),dim(rng.choice(('#c98aff','#fff0dc','#ff9ad0','#8fc8ff')),.6))
for x,y,d in ((-60,-290,10),(200,-250,-6),(-190,-330,24),(250,-310,170)): ship(x,y,d,30,'#7a2a20','#ffe0b0')
yakata(40,-370,4,34); yakata(-90,-385,-10,32); barge(60,-240,0,40); launch(330,-235,12); launch(-300,-285,8); launch(140,-330,175)
done('singapore',(-70,-720,80),(60,-40,105),36)
