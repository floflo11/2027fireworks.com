import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(360); accents('#ffd9a0','#7fd4ff','#ff8fc4','#ffb45e')
land_=ground([(-560,-90),(-430,-190),(-260,-225),(-90,-215),(20,-170),(60,-60),(40,90),(90,230),(60,560),(-300,480),(-540,200)],top='#54504a')
far=ground([(400,120),(470,60),(560,60),(520,330),(400,330),(370,220)],top='#54504a'); quay(land_,'#ffc060',.8); quay(far); skylight(.55)
BAS=lin('#c99a5c'); CR=lin('#d9c9aa'); RED=lin('#b04a34')
# ---------- Gateway of India, 26 m ----------
G=xf(*T(-55,-162),4,0,1.6)
archwall(G,16,15,13,8.4,8.5,4.6,BAS); lamp('POINT',G@Vector((0,0,7)),None,2.6e4,'#ff9a4a',1)
for v in (-1,1): archwall(G,15,15,13,4.6,6,2.4,BAS,v*15.5); lamp('POINT',G@Vector((v*15.5,2,5)),None,1.2e4,'#ff9a4a',1); box(v*15.5,0,11,9,14,.7,lin('#e0b87a'),G)
box(0,0,15,48,13,3.5,BAS,G); box(0,0,18.5,49.5,14.5,.8,lin('#e0b87a'),G); box(0,0,19.3,24,12,2.2,BAS,G); dome(G,0,0,21,5.4,BAS,20)
for x in (-12,12,-23,23):
    for y in (-5.5,5.5): lathe([(1.5,0 if abs(x)>20 else 15),(1.4,22.5),(1.9,23),(1.3,25),(.05,27.4)],BAS,x,y,10,G)
flood(G,[(-26,-38,1),(0,-42,1),(26,-38,1)],(0,0,12),3.4e5,'#ffbe6a',90); flood(G,[(0,14,1)],(0,0,14),3e4,'#ff8a3a',150)
# ---------- Taj Mahal Palace hotel ----------
P=xf(*T(-215,-120),4,math.radians(5)); box(0,0,0,132,26,24,CR,P); windows(0,0,0,132,26,24,P,1.15,fh=5,cw=4.4,cool=0,fill=(.5,.66)); rloft(P,[(67,14,24),(62,5,32)],RED)
box(0,-2,0,24,32,34,CR,P); windows(0,-2,0,24,32,34,P,1.2,fh=5.5,cw=5,cool=0,fill=(.5,.66)); lathe([(10,34),(10,40)],CR,0,0,16,P); onion(P,0,0,40,11,RED); beam((0,0,58),(0,0,66),.8,lin('#ffc445'),P)
for x in (-64,-38,38,64): lathe([(6,0),(6,30)],CR,x,-10,14,P); onion(P,x,-10,30,6.2,RED,14); [windows(x,-10,3+k*7,9.4,9.4,6,P,1,fh=5,cw=4,cool=0) for k in range(4)]
T2=xf(*T(-105,-92),4,.1); box(0,0,0,34,24,86,lin('#cfc4b0'),T2); windows(0,0,0,34,24,86,T2,.8,fh=4.6,cw=4.2,cool=0,fill=(.55,.55)); rloft(T2,[(19,14,86),(17,12,91)],RED)
flood(P,[(-60,-62,2),(-20,-66,2),(20,-66,2),(60,-62,2)],(0,0,24),2e5,'#ffc27a',95)
# ---------- CST railway station ----------
C=xf(*T(-370,-60),4,math.radians(12)); st=lin('#b98a5e'); box(0,0,0,96,24,22,st,C); windows(0,0,0,96,24,22,C,1.2,fh=9,cw=5.5,cool=0,fill=(.5,.72)); box(0,0,22,18,18,16,st,C); lathe([(8,38),(8.6,44),(7,51),(3,56),(1.2,58),(1,62),(.05,66)],lin('#8d9a8a'),n=8,M=C,smooth=False)
for x in (-46,-24,24,46): box(x,-8,0,8,8,34,st,C); rloft(C,[(4.6,4.6,34,x,-8),(.1,.1,48,x,-8)],lin('#8d9a8a'))
lathe([(.01,0),(3,.01)],lin('#fff2cf'),n=14,M=C@Matrix.Translation((0,-9.3,31))@Matrix.Rotation(math.pi/2,4,'X'),b=K); flood(C,[(-40,-55,2),(0,-60,2),(40,-55,2)],(0,0,26),2e5,'#ff9ad0',95)
# ---------- Bandra-Worli Sea Link, 126 m pylons ----------
B=xf(*T(235,70),0,math.radians(16)); D=lin('#c9c4ba')
for v in (-11,11): cables(B@Matrix.Translation((0,v,0)),125,125,126,20,9,D,14)
deck(B,-300,330,42,20,D,'#ffc070',12)
for x in range(-280,320,40): abs(x)>140 and [box(x,v*11,-4,4,10,22,D,B) for v in (-1,1)]
flood(B,[(-70,-120,8),(70,-120,8),(0,-150,8),(-60,110,8),(60,110,8)],(0,0,85),4e5,'#8fb4ff',80)
# ---------- finer points: Gateway lattice, plaza lamps ----------
for x in (-15.5,15.5): [box(x+k*2.1,-6.8,9.3,.9,.5,2.2,dim('#ff9a4a',.8),G,b=W) for k in (-2,-1,0,1,2)]
for x in range(-22,23,4): lathe([(.8,19.3),(.8,20.6),(.05,21.6)],BAS,x,-6.4,6,G)
# ---------- Rajabai clock tower, 85 m of Bombay Gothic ----------
RT=xf(*T(-318,-98),4,math.radians(6),1.12); rs=lin('#d2b184'); box(0,0,0,30,20,14,rs,RT); windows(0,0,0,30,20,14,RT,1.4,fh=10,cw=4,cool=0,fill=(.45,.7)); box(0,0,14,11,11,38,rs,RT); windows(0,0,16,11,11,24,RT,1.4,fh=9,cw=3.6,cool=0,fill=(.4,.7)); box(0,0,52,12.6,12.6,1.4,lin('#ead4a8'),RT)
clock(RT,0,-5.7,45,3.6); clock(RT,5.7,0,45,3.6,math.pi/2); clock(RT,-5.7,0,45,3.6,-math.pi/2); lathe([(5.4,53),(5.2,66),(5.8,67)],rs,n=8,M=RT,smooth=False); lathe([(5.4,67),(2.2,78),(.1,88)],lin('#c98a5a'),n=8,M=RT,smooth=False)
for k in range(8): a=k*math.pi/4; dot((5.6*math.cos(a),5.6*math.sin(a),67.6),.9,'#ffd24a',RT); k%2 and lathe([(1,52),(.9,60),(.05,65)],rs,7.6*math.cos(a),7.6*math.sin(a),6,RT)
flood(RT,[(-9,-22,30),(9,-22,30)],(0,0,56),4e4,'#ffc27a',70)
# ---------- the Imperial Towers, 254 m twins with pointed crowns; Antilia, 173 m of stacked gardens ----------
for x,y in ((-268,118),(-214,138)):
    I=xf(*T(x,y),4,.1,.8); c=lin('#b9a48c'); skin(I,lambda z:[(px*(15 if z<180 else 12.5),py*13) for px,py in sq(1,1,3)],0,212,30,c,.72,.12,gap=(.14,.25)); rloft(I,[(12,11,212),(8,8,226),(.4,.4,254)],lin('#e2cfae'))
    for sx in (-1,1): beam((sx*12.6,-13.2,180),(sx*8.2,-8.2,226),1.1,dim('#ffd24a',.8),I,b=K); beam((sx*15.2,-13.4,0),(sx*15.2,-13.4,178),.9,dim('#ffb45e',.6),I,b=K)
    flood(I,[(-24,-40,176),(24,-40,176)],(0,0,226),2.2e5,'#ffd08a',80); dot((0,0,256),1.6,'#ff3322',I)
AN=xf(*T(-20,20),4,-.12,.92); z=0
for k in range(12): h=(13,9,16,8,14,10,17,9,13,12,15,12)[k]; w=(24,34,26,36,28,38,26,34,30,36,28,24)[k]; dx=(0,3,-2,4,0,-3,3,0,-4,2,0,0)[k]; box(dx,0,z,w,18,h-1.6,lin('#c4c8d0' if k%2 else '#a9b0bc'),AN); windows(dx,0,z-1,w,18,h,AN,1.2,fh=5,cw=4,cool=.2,fill=(.7,.6)); box(dx,0,z+h-1.6,w*1.03,19,.8,lin('#4f7a4a'),AN); z+=h
# ---------- Haji Ali Dargah on its causeway ----------
q=smooth_poly([(x*U,y*U) for x,y in ((222,-182),(262,-196),(300,-184),(300,-162),(258,-152),(224,-162))]); prism(q,-3,4,lin('#a39a8a')); shore(q,16); quay(q,'#8fe0c4',.6)
HA=xf(*T(262,-173),4,math.radians(-6),.92); wt=lin('#f3f1ea'); box(-3,0,0,44,16,9,wt,HA); windows(-3,0,-.5,44,16,9,HA,1.0,fh=7,cw=4.2,cool=0,fill=(.55,.7)); box(-3,0,9,45,17,.9,lin('#dfe8e0'),HA); dome(HA,-2,0,10,7,wt,22); [dome(HA,x,0,10,3,wt,12) for x in (-18,13)]
minaret(HA,24,-2,30,1.7,wt,'#5fa88a',(.5,.8)); [lathe([(1,0),(1,12),(.05,15)],wt,x,-8,8,HA) for x in (-25,-11,6,19)]
for i in range(22): dot((-25+i*2.1,-8.9,10.4),.55,'#8fffc4' if i%2 else '#fff4dc',HA)
flood(HA,[(-26,-32,1),(0,-36,1),(26,-32,1)],(0,0,9),1.7e4,'#c4ffe4',95)
a_,b_=Vector((*T(300,-164),0)),Vector((*T(402,98),0)); n=22
for i in range(n): u=a_.lerp(b_,i/n); v=a_.lerp(b_,(i+1)/n); beam((u.x,u.y,1.6),(v.x,v.y,1.6),5,lin('#8f877a'),h=2.4); dot((u.x,u.y,5),.8,'#ffd08a')
# ---------- the rest ----------
st=Streets(9,78,82,11,ox=-12,oy=30)
t=Town((*T(-215,-120),84*U),(*T(-105,-92),34*U),(*T(-370,-60),66*U),(*T(-55,-165),40*U),(*T(-318,-98),26*U),(*T(-268,118),26*U),(*T(-214,138),26*U),(*T(-20,20),30*U)); tst=clear((*T(-55,-165),44*U),(*T(-215,-120),100*U),(*T(-370,-60),70*U),(*T(-318,-98),20*U),(*T(-20,20),14*U))
inb=lambda x,y,r:tst(x,y,r) and (lambda q:not(abs(q.y)<30+r and q.x<0))(B.inverted()@Vector((x,y,0))); inn=lambda x,y,r:inb(x,y,r) and st.off(x,y,r)
def chawl(x,y,w,d,h,rot,lit,cool):
    """Painted low-rise with balconies, or a tower where the plan wants one."""
    if h>58*U: return rich(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,4,rot); c=lin(rng.choice(('#c98a6a','#6fa09a','#d0b070','#b87a8a','#8a9cc0','#d8c8a8'))); box(0,0,0,w,d,h,c,M); windows(0,0,0,w,d,h,M,.85,fh=6.4*U,cw=5*U,cool=.05,fill=(.5,.6)); roofkit(M,w,d,h,c)
    for k in range(1,int(h/(6.4*U))+1): box(0,-d/2-.8*U,k*6.4*U-.4*U,w*.94,1.5*U,.7*U,dim(c,1.25),M)
t.fill(land_,4200,lambda x,y:(rng.uniform(16,44)+(rng.uniform(25,175) if y>50 and rng.random()<.42 else 0))*U,(17,30),9,inn,cool=.12,lit=.66,make=chawl); t.fill(far,500,lambda x,y:rng.uniform(20,105)*U,(16,28),0,cool=.2,lit=.64,make=rich)
st.draw(land_,lambda x,y,r:inb(x,y,r) and math.hypot(x/U+20,y/U-20)>32,cars=.7); streetglow(t,land_,54); streetglow(t,far,8)
for i in range(420):
    x,y=rng.uniform(-520,90)*U,rng.uniform(-230,300)*U
    if t.free(land_,x,y,4*U,lambda x,y,r:inb(x,y,r) and st.off(x,y,r)): t.p.append((x,y,3*U)); (palm if y<-60*U else tree)(x,y,rng.uniform(10,15)*U)
for i in range(13): x=-306+i*18.5; y=-205-6*math.sin(i*.35); inside(land_,x*U,y*U) and palm(x*U,y*U,15*U)
crowd(land_,420,depth=(2,20))
# the Queen's Necklace along Marine Drive
qn=[p for p in land_ if p[0]>5*U and -190*U<p[1]<230*U]
for a,b in zip(qn,qn[1:]):
    d=math.hypot(b[0]-a[0],b[1]-a[1])
    for k in range(max(1,int(d/(7*U)))): t_=k*7*U/d; dot((a[0]+(b[0]-a[0])*t_-2*U,a[1]+(b[1]-a[1])*t_,4+8*U),1.35,'#ffd070')
cols=('#ffb02a','#ff7a2a','#ff5a8a'); L0=[(-94+i*13,-214+1.2*abs(i-3)) for i in range(7)]
for (a,b),(c,d) in zip(L0,L0[1:]): beam((a*U,b*U,4),(a*U,b*U,4+13*U),.7*U,lin('#7a5a3a')); festoon((a*U,b*U,4+13*U),(c*U,d*U,4+13*U),4*U,8,cols,.75)
for i in range(110):     # diyas, little clay lamps set afloat
    a=rng.uniform(0,6.28); r_=rng.random()**.6; x,y=-40+130*r_*math.cos(a),-268+34*r_*math.sin(a); inside(land_,x*U,y*U) or dot((x*U,y*U,1*U),rng.uniform(.7,1.05),rng.choice(('#ffb02a','#ff8a2a','#ffd060')))
def dhow(x,y,d,c='#e8dcc0'): yacht(x,y,d,1,c)
[dhow(*p) for p in ((60,-330,14,'#ffb06a'),(-150,-335,-10),(200,-262,30),(-30,-405,6,'#ff8a6a'),(350,-120,20))]; ship(120,-190,20,34,'#a8322a','#ffe9c0'); ship(-250,-300,8,34,'#23466b','#ffe9c0'); ship(170,-90,14,28,'#1f5a44','#ffe9c0'); yakata(130,-395,-8,34,'#ffb02a'); yakata(-300,-255,10,32,'#ff7a2a'); barge(50,-245,4); launch(210,-330,160)
done('mumbai',(-120,-640,70),(-60,-40,75),36)
