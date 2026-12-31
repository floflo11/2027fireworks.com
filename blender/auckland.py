import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_east import *
U=start(520); accents('#7fd4ff','#ffd9a0','#b58cff','#8fffe0')
city=ground([(-150,-215),(-20,-235),(110,-230),(210,-190),(330,-170),(470,-120),(560,60),(420,420),(60,560),(-60,300),(-120,120),(-175,-40),(-190,-140)],top='#4a4a48')
north=ground([(-560,40),(-440,10),(-395,80),(-400,190),(-300,260),(-240,400),(-330,560),(-560,360)],top='#3f5238'); quay(city); quay(north,k=.35)
# Rangitoto: one long, even volcanic cone behind the harbour; Mount Eden and One Tree Hill behind the city
rgx,rgy=-170,400; hill(rgx,rgy,330,95,118,'#4a5c4a',0,3,1.55,.35)
hill(350,300,165,90,78,'#4f6a44',0,3,1.0,.3); hill(415,-15,95,62,34,'#4f6a44',0,3,.6,.2); moon((-300,-60,330),(-120,400,60),2.6e6); moon((420,-80,300),(350,300,70),1.6e6); skylight(.38)
C=lin('#d6d1c8')
# ---------- Sky Tower, 328 m ----------
X,Y=T(70,-95); M=xf(X,Y,4)
lathe([(8,0),(6.2,60),(6,195)],C,n=20,M=M)
for i in range(8): a=math.pi*i/4+.39; beam((19*math.cos(a),19*math.sin(a),0),(6*math.cos(a),6*math.sin(a),34),3,C,M)
box(0,2,0,64,40,12,lin('#a9a4b0'),M); windows(0,2,0,64,40,12,M,1.6,fh=10,cw=6,cool=0,fill=(.75,.6)); edge(M@Matrix.Translation((0,2,0)),64,40,11,dim('#ff5fa8',.7))
lathe([(6,178),(12,186),(16,190),(16.5,196),(15.5,205),(15.5,214),(13,220),(9,226),(6.5,232)],lin('#b9bcc6'),n=32,M=M)
for z,r,c in ((191,16.9,'#8fd0ff'),(198,16.6,'#ff5fa8'),(207,15.9,'#ffd9a0'),(212,15.9,'#ffd9a0'),(222,12.4,'#b061ff')): lathe([(r,z),(r,z+2.6)],lin(c),n=32,M=M,b=K)
lathe([(5,232),(4.4,264),(2.6,268),(2,296),(1,300),(.6,328)],lin('#dedbe4'),n=12,M=M)
for z in range(236,322,7): dot((0,-5.4 if z<266 else -2.8,z),1.1,'#ff5fa8' if z//7%2 else '#8f7bff',M)
for i in range(44): a=i*.62; z=16+i*3.7; dot((7*math.cos(a),7*math.sin(a),z),.8,('#ff5fa8','#8f7bff','#5fd0ff')[i//5%3],M)     # light climbing the shaft
dot((0,0,331),2,'#ff3322',M); flood(M,ring(80,4,5),(0,0,120),1.7e6,'#c58bff',60); flood(M,ring(70,150,4),(0,0,215),9e5,'#ffd0e8',60)
# ---------- Harbour Bridge: 243 m main span, 1020 m in all ----------
B=xf(*T(-300,60),0,math.radians(12)); S=lin('#a9b4c0'); hw=9
arch=lambda x:43+22*max(0,1-(x/122)**2)**.8 if abs(x)<122 else 43+10*max(0,1-abs(abs(x)-122)/60)
xs=[-190+i*13.6 for i in range(29)]
for a,b in zip(xs,xs[1:]):
    for v in (-hw,hw): beam((a,v,arch(a)),(b,v,arch(b)),2.6,S,B); beam((a,v,arch(a)),(b,v,43),1.4,S,B); beam((b,v,arch(b)),(b,v,43),1.2,S,B); dot((a,v,arch(a)+2.5),1.25,('#5fd0ff','#8f7bff','#ff5fa8','#ffffff')[int(a//13.6)%4],B)
    dot((a,-14,38),.9,'#5fb4ff',B)
deck(B,-300,330,26,43,S)
for x in (-122,122,-200,200,-270,270): box(x,0,-4,10,24,44,lin('#b5afa2'),B)
flood(B,[(0,-150,8),(-140,-140,8),(140,-140,8),(0,140,8)],(0,0,55),7e5,'#8fbcff',95); flood(B,[(-122,-60,3),(122,-60,3),(200,-60,3)],(60,0,25),1.6e5,'#c58bff',110)
# ---------- Ferry Building, drawn a little large: striped sandstone and a clock tower ----------
F=xf(*T(-22,-212),4,math.radians(-5),1.35); br=lin('#c98a58'); cr=lin('#eadfc6')
box(0,0,0,46,17,5,lin('#8f8a84'),F); box(0,0,5,46,17,15,br,F); windows(0,0,1,46,17,20,F,1.5,fh=6,cw=4,cool=0,fill=(.5,.66)); [box(0,0,z,47,18,.9,cr,F) for z in (5,11,20)]
for s in (-1,1): box(s*19,0,20,9,17,5,br,F); rloft(F,[(5,9,25,s*19,0),(.4,.4,30,s*19,0)],cr)
box(0,0,20,10,10,15,br,F); box(0,0,35,11.5,11.5,1.2,cr,F); clock(F,0,-5.2,30,3.1); clock(F,5.2,0,30,3.1,math.pi/2); clock(F,-5.2,0,30,3.1,-math.pi/2); lathe([(4.4,36),(4.4,41),(4.9,42),(3.4,45),(.1,49)],cr,n=10,M=F); beam((0,0,48),(0,0,57),.5,cr,F); dot((0,0,57.5),1,'#ffd24a',F)
flood(F,[(-24,-36,2),(0,-42,2),(24,-36,2)],(0,0,18),1.5e5,'#ffc27a',95)
# ---------- wharves: ferries, a cruise ship at Queens Wharf, superyachts in the Viaduct, port cranes ----------
P=pier(8,-222,-84,74,16); W_=lin('#eef2f8')
for i in range(9): x=8+i*6.4; h=5+2.4*math.sin(i*1.1); lathe([(6.6,0),(6.2,h*.6),(3.4,h)],W_,n=14,M=P@Matrix.Translation((x,0,4)))       # The Cloud
for i in range(9): bulb((5+i*7,-7.4,7),.9,lin('#b58cff'),P)
flood(P,[(20,-40,3),(50,-40,3)],(34,0,8),1.1e5,'#c9b2ff',95)
cruise(80,-268,8,122); pier(150,-212,-74,56,13)
for y in (-150,-180): pier(-182,y,184,44,7)
for i,(x,y,d) in enumerate(((-196,-138,95),(-212,-138,88),(-206,-166,92),(-222,-168,95),(-198,-196,80),(-216,-198,95))): yacht(x,y,d,.62) if i%2 else launch(x,y,d,24)
for i,x in enumerate((262,300,338)):
    crane(xf(*T(x,-172+i*5),4,math.radians(6),1.15),56,'#ff8a3a' if i%2 else '#e8ecf2')
for i in range(34): x=rng.uniform(244,372); box(*T(x,-140+(x-244)*.14+rng.uniform(-7,7)),4+rng.choice((0,0,4)),11,4.6,4.4,lin(rng.choice(('#c8442e','#2f6fae','#d8a23c','#3f8a62','#d8dce2'))),Matrix())
flood(xf(*T(300,-160),4),[(-40,-50,40),(40,-50,40)],(0,12,4),2.6e5,'#ffd9a0',100)
# ---------- War Memorial Museum on the Domain, white and floodlit ----------
mz=top(415,-20)-2; N=xf(*T(412,-24),mz,math.radians(-14),1.15); temple(N,62,34,15,10,lin('#efece4')); box(0,2,20,50,26,5,lin('#e4e0d6'),N); dome(N,0,8,25,9,lin('#b9a878'),20); flood(N,[(-34,-46,2),(0,-52,2),(34,-46,2)],(0,0,12),2.4e5,'#fff0dc',95)
# One Tree Hill obelisk
oz=top(350,296)-1; O=xf(*T(350,296),oz); rloft(O,[(3.4,3.4,0),(2.2,2.2,36),(.1,.1,42)],lin('#d8d2c4')); flood(O,[(-30,-30,2),(30,-30,2)],(0,0,24),2e5,'#ffe0b0',70); dot((0,0,44),1.4,'#fff4dc',O)
# ---------- Vero Centre with its halo; PwC Tower at Commercial Bay ----------
def vero(x,y):
    V=xf(*T(x,y),4,.2); skin(V,lambda z:[(18*math.cos(a)*1.1,14*math.sin(a)) for a in (2*math.pi*i/16 for i in range(16))],0,166,24,lin('#8fa2b8'),.72,.5,gap=(.1,.26)); lathe([(20,170),(23,173),(23,176),(20,176)],lin('#dfe8f2'),n=28,M=V); lathe([(23.4,173),(23.4,175.6)],lin('#a9dcff'),n=28,M=V,b=K)
    for i in range(6): a=i*math.pi/3; beam((15*math.cos(a),12*math.sin(a),164),(20.5*math.cos(a),20.5*math.sin(a),172),1.2,lin('#dfe8f2'),V)
    flood(V,ring(50,150,3),(0,0,172),2e5,'#d8ecff',60)
vero(168,-62)
PW=xf(*T(6,-128),4,-.1); skin(PW,lambda z:[(px*(17-3*z/180),py*13) for px,py in sq(1,1,4)],0,172,25,lin('#93a7bd'),.75,.6,gap=(.08,.25)); rloft(PW,[(14,13,172),(14,2,186)],lin('#a9bccf')); [beam((s*17,-13.4,0),(s*14,-13.4,172),1.1,dim('#7fd4ff',.7),PW,b=K) for s in (-1,1)]
# ---------- the rest, and a harbour full of sails ----------
st=Streets(8,104,96,12,ox=18,oy=-16); vis=clear((X,Y,30*U),(*T(-22,-212),40*U),(*T(168,-62),20*U),(*T(6,-128),18*U)); hillt=lambda x,y,r:math.hypot((x/U-415)/95,(y/U+15)/62)>1 and y/U<240
ok=lambda x,y,r:vis(x,y,r) and hillt(x,y,r) and st.off(x,y,r) and not(238<x/U<380 and y/U<-108)
t=Town((X,Y,38*U),(*T(168,-62),24*U),(*T(6,-128),24*U),(*T(-22,-212),40*U))
t.fill(city,6000,lambda x,y:(15+rng.uniform(0,20)+rng.uniform(40,135)*math.exp(-((x-90)**2+(y-10)**2)/140**2))*U,(17,30),8,ok,make=rich,lit=.62,cool=.4); t.fill(north,420,lambda x,y:rng.uniform(8,16)*U,(12,20),20,lit=.6,cool=.05,make=rich)
st.draw(city,lambda x,y,r:hillt(x,y,r) and not(238<x/U<380 and y/U<-108),cars=.5); streetglow(t,city,64); streetglow(t,north,16,3.5e3)
for i in range(420):
    q=rng.choice((city,city,north)); x,y=rng.uniform(-520,520)*U,rng.uniform(-230,450)*U
    if t.free(q,x,y,4*U,lambda x,y,r:not(238<x/U<380 and y/U<-108) and math.hypot(x/U-412,y/U+30)>44): t.p.append((x,y,3*U)); (bloom if rng.random()<.42 else tree)(x,y,rng.uniform(9,14)*U,z=max(4,top(x/U,y/U)-1))
crowd(city,300); [festoon((*T(-140+i*24,-219-i*2.6),12),(*T(-116+i*24,-221.6-i*2.6),12),2.6,7) for i in range(4)]
for x,y,d,s in ((-60,-345,20,1.2),(30,-400,-14,1.1),(190,-345,30,1),(-170,-310,10,1.1),(-270,-210,25,1),(-330,-90,-20,.9),(300,-290,12,1.1),(-130,-420,-8,1.2),(-240,-60,40,.8)): yacht(x,y,d,s,rng.choice(('#f4f1ea','#f4f1ea','#ff9a8a','#9fd0ff')))
barge(110,-352,4); ship(-90,-275,-12,40,'#23466b','#ffffff'); ship(-380,-200,30,34); launch(-300,-300,14); launch(250,-235,-8)
done('auckland',(-120,-760,120),(20,0,130),38)
