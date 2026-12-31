import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from detail_west import *
U=begin(730)
LIME=lin('#cbbd9e'); COP=lin('#78b79c'); GRAN=lin('#b79f7c'); STEEL=lin('#aeb9c6')
man=ground([(-540,40),(-420,-130),(-270,-190),(-120,-215),(10,-240),(70,-222),(78,-150),(62,-70),(110,40),(210,160),(330,330),(150,540),(-300,470)])
bk=ground([(430,-190),(500,-230),(560,-50),(520,130),(440,60),(415,-60)])
# ---------- Empire State Building, 443 m to the tip ----------
X,Y=T(-12,-135); E=xf(X,Y,4,math.radians(24)); z=0
for hx,hy,h in ((62,29,26),(50,27,54),(42,24,30),(35,21,150),(31,18,52),(24,15,40),(18,13,21)):
    box(0,0,z,hx*2,hy*2,h,LIME,E); windows(0,0,z,hx*2,hy*2,h,E,.62,fh=9.5,cw=6.4,cool=.05,fill=(.44,.66))
    if z>=260: # crown floodlights
        for sx,sy,ax,ay in ((hx*2,1.1,0,-hy-.6),(hx*2,1.1,0,hy+.6),(1.1,hy*2,-hx-.6,0),(1.1,hy*2,hx+.6,0)): box(ax,ay,z+h-3,sx,sy,3,lin('#ffd27a'),E,b=K)
    z+=h
rloft(E,[(9,9,373),(8,8,381),(5.6,5.6,390),(5.2,5.2,404),(2.4,2.4,412)],lin('#e8e2d2')); windows(0,0,380,10.6,10.6,24,E,3,fh=8,cw=3,cool=.5,fill=(.6,.8))
beam((0,0,410),(0,0,443),1.7,STEEL,E); dot((0,0,445),1.7,'#ff3322',E); flood(E,ring(75,255,4,0),(0,0,345),1.1e6,'#ffd27a',80); flood(E,ring(120,70,4),(0,0,200),3.5e5,'#ffd9a0',70)
# ---------- Chrysler Building, 319 m ----------
CX,CY=T(150,35); C=xf(CX,CY,4,math.radians(24)); 
for h0,h1,w in ((0,62,30),(62,110,24),(110,238,16.5)): box(0,0,h0,w*2,w*2,h1-h0,lin('#b9b6ae'),C); windows(0,0,h0,w*2,w*2,h1-h0,C,.6,fh=9,cw=6,cool=.1,fill=(.45,.62))
prof=[(238+44*t,16.5*(1-t**1.9)*.98+.9) for t in (i/9 for i in range(10))]; rloft(C,[(w,w,zz) for zz,w in prof]+[(.3,.3,319)],lin('#d5dde4'))
for d in range(4):
    R=C@Matrix.Rotation(d*math.pi/2,4,'Z')
    for k in range(6):
        zz=240+k*6.4; r=15.2-k*2.15; w=prof[min(9,int((zz-238)/44*9))][1]
        for i in range(7-k//2): a=math.pi*(i+.5)/(7-k//2); x=r*.86*math.cos(a); y0=zz+r*.62*math.sin(a); W.add(ap(R,[(x-1.1,-w-.8+k*.25,y0),(x+1.1,-w-.8+k*.25,y0),(x,-w-.4+k*.25,y0+4.2)]),[(0,1,2)],lin('#fff1c8'))
flood(C,ring(55,215,4,0),(0,0,275),1.0e5,'#fff6e0',70)
# ---------- One World Trade Center, 541 m ----------
OX,OY=T(-215,-70); O=xf(OX,OY,4,math.radians(10)); s_=30.5
lo=[(-s_,-s_),(0,-s_),(s_,-s_),(s_,0),(s_,s_),(0,s_),(-s_,s_),(-s_,0)]; q=31.1; hi=[(-q/2,-q/2),(0,-q),(q/2,-q/2),(q,0),(q/2,q/2),(0,q),(-q/2,q/2),(-q,0)]
def wtc(z):
    t=max(0,(z-57)/360); P=[tuple(a+(b-a)*t for a,b in zip(u,v)) for u,v in zip(lo,hi)]; return [tuple(P[i][k]+(P[(i+1)%8][k]-P[i][k])*j/2 for k in (0,1)) for i in range(8) for j in range(2)]
skin(O,wtc,0,417,44,lin('#7f97b4'),.62,.75,gap=(.07,.24)); lathe([(22,417),(22,421)],lin('#dcebff'),n=24,M=O,b=K); lathe([(17,417),(17,425)],STEEL,n=20,M=O); beam((0,0,420),(0,0,541),2.6,lin('#e8eef5'),O)
for z in range(430,540,12): dot((0,0,z),1.5,'#dcebff',O)
dot((0,0,544),2,'#ff3322',O); flood(O,ring(60,425,3),(0,0,490),5e5,'#dcebff',75)
# ---------- One Times Square: the ball, waiting ----------
TX,TY=T(-108,-170); N=xf(TX,TY,4,math.radians(-6)); box(0,0,0,24,34,100,lin('#6a6470'),N)
for i,(c1,c2) in enumerate((('#ff2f6e','#ffb02e'),('#2fa8ff','#8f5bff'),('#ffcf3a','#ff5a2a'),('#36e0a0','#2f8cff'),('#ff4fb0','#ffd9f0'))):
    z=9+i*18
    for a in range(6):
        for b in range(4): col=tuple(u+(v-u)*(a+b)/8 for u,v in zip(lin(c1),lin(c2))); f=(1 if (a*7+b*3+i)%4 else .45); W.add(ap(N,[(-11+a*3.7,-17.5,z+b*3.9),(-11+a*3.7+3.4,-17.5,z+b*3.9),(-11+a*3.7+3.4,-17.5,z+b*3.9+3.6),(-11+a*3.7,-17.5,z+b*3.9+3.6)]),[(0,1,2,3)],tuple(v*f*1.4 for v in col))
sign(N@xf(0,-15.5,101),'2027',19,('#ffe9a8','#ffd0f0','#cfe4ff','#ffe9a8'),1.6); flood(N,[(-20,-50,60),(20,-50,60)],(0,0,110),1e5,'#ffd0f0',60); beam((0,-6,100),(0,-6,142),1.2,STEEL,N); BR=5.5
for i in range(7):
    for j in range(12):
        f=lambda i,j:(BR*math.sin(math.pi*i/7)*math.cos(2*math.pi*j/12),-6+BR*math.sin(math.pi*i/7)*math.sin(2*math.pi*j/12),134-BR*math.cos(math.pi*i/7)); K.add(ap(N,[f(i,j),f(i,j+1),f(i+1,j+1),f(i+1,j)]),[(0,1,2,3)],tuple(v*(1 if (i+j)%2 else .5) for v in lin(rng.choice(('#fff4d8','#ffd5f0','#cfe8ff')))))
for i,c in enumerate(('#ff2f6e','#2fa8ff','#ffcf3a')): 
    M2=xf(*T(-150-i*7,-182+i*26),4,math.radians(-6)); h=(58,74,92)[i]; box(0,0,0,30,26,h,rng.choice(TOWER),M2); windows(0,0,0,30,26,h,M2,.6,fh=9,cw=7)
    box(0,-13.6,h*.35,24,.6,h*.5,tuple(v*.8 for v in lin(c)),M2,b=W)
# more of Times Square: a canyon of screens either side of the ball
SC=(('#ff2f6e','#ffd0e4'),('#2fa8ff','#e8f6ff'),('#ffb02e','#fff0c8'),('#36e0a0','#eafff4'),('#8f5bff','#f0e4ff'),('#ff5a2a','#ffe2c8'))
for i,(x,y,h,w) in enumerate(((-72,-186,66,34),(-62,-158,104,32),(-186,-184,50,30),(-136,-150,118,30),(-82,-140,130,30))):
    M2=xf(*T(x,y),4,math.radians(-6)); box(0,0,0,w,28,h,rng.choice(TOWER),M2); windows(0,0,0,w,28,h,M2,.6,fh=8,cw=5); z=6
    while z<h*.8:
        hh=rng.uniform(9,20); ww=rng.uniform(.55,.95)*w; a_,b_=SC[(i+int(z))%6]; n=5
        for j in range(n): W.add(ap(M2,[(-ww/2+ww*j/n,-14.6,z),(-ww/2+ww*(j+1)/n,-14.6,z),(-ww/2+ww*(j+1)/n,-14.6,z+hh),(-ww/2+ww*j/n,-14.6,z+hh)]),[(0,1,2,3)],tuple(1.25*(u+(v-u)*(j/n if i%2 else abs(j-2)/2)) for u,v in zip(lin(a_),lin(b_))))
        z+=hh+3
    lamp('POINT',M2@Vector((0,-24,14)),None,5e4,a_,5); rooftop(*T(x,y),w,28,4+h,0,'tank' if i%2 else 'mast')
# ---------- the rink and the great tree, in front of the Empire State ----------
R_=xf(*T(18,-207),4,math.radians(4),1.25); prism([(26*math.cos(a),15*math.sin(a)) for a in [2*math.pi*i/28 for i in range(28)]],0,.8,lin('#dff0ff'),R_); prism([(23*math.cos(a),12.6*math.sin(a)) for a in [2*math.pi*i/28 for i in range(28)]],.8,1,tuple(.42*v for v in lin('#cfe6ff')),R_,W)
for a in [2*math.pi*i/20 for i in range(20)]: beam((27*math.cos(a),16*math.sin(a),0),(27*math.cos(a),16*math.sin(a),7),.4,lin('#d8d8d8'),R_); dot((27*math.cos(a),16*math.sin(a),7.6),.8,PARTY[int(a*3)%6],R_)
for i in range(30): a=rng.uniform(0,6.28); q=rng.uniform(.2,.9); beam((22*q*math.cos(a),12*q*math.sin(a),1),(22*q*math.cos(a),12*q*math.sin(a),3),.8,lin(rng.choice(('#c8404a','#2f4a8a','#f0c040','#3f8a5a'))),R_)
for i in range(6): z=2+i*5.2; k=11*(1-i/6.6); lathe([(k,z),(k*.5,z+6),(.05,z+8)],lin('#1f5a34'),0,23,12,R_); [dot((k*1.02*math.cos(a+i*.4),23+k*1.02*math.sin(a+i*.4),z+.3),.85,PARTY[(j+i)%6],R_) for j,a in enumerate([2*math.pi*j/(12-i) for j in range(12-i)])]
dot((0,23,38),2.4,'#fff4c0',R_); lamp('POINT',R_@Vector((0,0,10)),None,9e4,'#cfe4ff',6)
# ---------- the supertall skyline ----------
SK=[]
def tall(x,y,r): SK.append((*T(x,y),r))
M2=xf(*T(62,120),4,math.radians(24)); wh=lin('#e4e2dc'); box(0,0,0,28,28,426,wh,M2); tall(62,120,24)   # 432 Park, a white grid of square windows
for d in range(4):
    Rd=M2@Matrix.Rotation(d*math.pi/2,4,'Z')
    for f in range(36):
        for c in range(5):
            if rng.random()<.62: x=-13+c*5.3; W.add(ap(Rd,[(x,-14.3,6+f*11.6),(x+4,-14.3,6+f*11.6),(x+4,-14.3,14+f*11.6),(x,-14.3,14+f*11.6)]),[(0,1,2,3)],pick(.15))
M2=glass(*T(18,205),30,34,455,math.radians(24),'#7d93ad',.7,.6,'#dcebff',.8); beacon(M2@xf(0,0,455),16); tall(18,205,26)
for k,(w,h) in enumerate(((18,250),(15,330),(11,390),(7,425))): M2=glass(*T(108,190),18,w,h,math.radians(24),'#b8a184',.2,.5); 
beacon(M2@xf(0,0,425),10); tall(108,190,18)
M2=glass(*T(88,-18),46,44,215,math.radians(24),'#7f9bb8',.55,.65,None,.86); glass(*T(88,-18),36,34,335,math.radians(24),'#7f9bb8',.55,.65,'#dcebff',.8); rloft(M2,[(13,12,335),(8,7,380),(1.6,1.6,390),(.4,.4,427)],lin('#a9c0d8')); dot((0,0,429),1.6,'#ff3322',M2); flood(M2,ring(50,300,4,0),(0,0,370),2.2e5,'#e8f2ff',60); tall(88,-18,36)
M2=glass(*T(-338,-20),42,38,372,math.radians(10),'#6f8aa6',.65,.65,'#bcd8ff',.72); prism([(-15,-13),(15,-13),(22,-26),(0,-37),(-20,-26)],330,334,lin('#c8d4e2'),M2); beam((-20,-26,335),(0,-37,335),1.6,lin('#dcebff'),M2,b=K); beam((0,-37,335),(22,-26,335),1.6,lin('#dcebff'),M2,b=K); tall(-338,-20,34)   # Hudson Yards and its sky deck
glass(*T(-385,25),36,34,280,math.radians(10),'#8296ac',.6,.6,'#ffd9a0',.82,.3); tall(-385,25,28)
M2=xf(*T(-262,-135),4,math.radians(10)); gc=lin('#e4dcc6')   # the Woolworth Building
for a_,b_,h0,h1 in ((44,40,0,118),(25,25,118,172),(20,20,172,196)): box(0,0,h0,a_,b_,h1-h0,gc,M2); windows(0,0,h0,a_,b_,h1-h0,M2,.6,fh=8,cw=4.2,cool=.05,fill=(.42,.7))
rloft(M2,[(10.5,10.5,196),(5,5,222),(3,3,223),(2.6,2.6,230),(.2,.2,241)],lin('#5fae90')); [rloft(M2,[(1.6,1.6,172,a_*11,b_*11),(1.4,1.4,190,a_*11,b_*11),(.1,.1,200,a_*11,b_*11)],lin('#5fae90')) for a_ in (-1,1) for b_ in (-1,1)]; flood(M2,ring(42,150,4,0),(0,0,205),1.6e5,'#ffe2b0',70); tall(-262,-135,34)
# ---------- Manhattan Bridge, 448 m span ----------
suspension(xf(*T(318,28),0,math.radians(-5)),420,70,102,41,30,lin('#6f93b4'),leg=(9,9),sag=5,hang=14,lamps='#bcd8ff',portals=(.4,.95)); flood(xf(*T(318,28),0,math.radians(-5)),[(s_*210+a*60,-90,6) for s_ in (-1,1) for a in (-1,1)],(0,0,70),3e5,'#a8c8ff',100)
# ---------- Brooklyn Bridge, 486 m span ----------
B=xf(*T(282,-120),0,math.radians(-7)); suspension(B,486,120,84,41,26,lin('#8f7f6a'),cable=lin('#b9b2a4'),sag=3,stone=True,hang=13)
side_cables(B,486,120,84,41,26,lin('#b9b2a4'))
for s in (-1,1):
    x=s*243
    for y in (-14.5,0,14.5): box(x,y,-4,17,6.6,74,GRAN,B)
    box(x,0,70,17.6,36,10,GRAN,B); box(x,0,80,19.5,38,3.5,lin('#cdb894'),B); box(x,0,-4,19,38,40,GRAN,B)
    for y in (-7.2,7.2): # pointed arches
        for k in range(5): box(x,y+3.3-(k*.72),58+k*2.6,16.6,1.5+k*.1,13-k*2.6,GRAN,B); box(x,y-3.3+(k*.72),58+k*2.6,16.6,1.5+k*.1,13-k*2.6,GRAN,B)
    flood(B,[(x+a*55,b*70,4) for a in (-1,1) for b in (-1,1)],(x,0,58),4.5e5,'#ffd9a0',75)
    for v in (-1,1):
        for i in range(1,12): beam((x,v*12.5,83),(x-s*i*12,v*12.5,42),.42*U,lin('#b9b2a4'),B); beam((x,v*12.5,83),(x+s*i*9,v*12.5,42),.42*U,lin('#b9b2a4'),B)
# ---------- Statue of Liberty, 93 m ----------
isl=smooth_poly([(x*U,y*U) for x,y in ((-262,-335),(-205,-368),(-150,-345),(-158,-295),(-225,-285))]); prism(isl,-3,4,lin('#33432f'),side=lin('#8b8070')); shore(isl,18)
S=xf(*T(-205,-325),4,math.radians(14),1.5)
prism([((34 if i%2 else 25)*math.cos(math.pi*i/11),(34 if i%2 else 25)*math.sin(math.pi*i/11)) for i in range(22)],0,10,GRAN,S); rloft(S,[(14,14,10),(12,12,20),(9.5,9.5,24),(8.3,8.3,42),(9.8,9.8,44),(9.8,9.8,47)],LIME)
rb=lambda r,z,tw,ry=.86,dx=0:[(dx+(r*(1+.09*math.cos(9*a+tw)))*math.cos(a),(r*ry*(1+.09*math.cos(9*a+tw)))*math.sin(a),47+z) for a in (2*math.pi*i/36 for i in range(36))]
loft(S,[rb(6.1,0,0),rb(5.7,5,.3),rb(5,12,.7),rb(4.7,18,1),rb(4.5,22,1.3),rb(4.9,26,1.5,.74),rb(4.6,29,1.6,.66),rb(2.0,31.2,1.6,.8),rb(1.5,32.4,1.6,1)],COP,smooth=True)
lathe([(.01,79),(1.6,79.6),(2.3,82),(2.1,84.4),(1,85.8),(.01,86)],COP,n=14,M=S); lathe([(2.6,84),(2.9,85.6)],COP,n=14,M=S)
for i in range(7): a=math.pi*(1.0+i/6); a=-math.pi*(i/6); beam((2.4*math.cos(a),1.8*math.sin(a),85),(6.2*math.cos(a),3.4*math.sin(a),88.2+1.6*math.sin(math.pi*i/6)),.62,COP,S)
beam((-3.6,0,74.5),(-6.2,-.6,82),2.5,COP,S); beam((-6.2,-.6,82),(-6.7,-.9,89.4),1.8,COP,S); lathe([(.5,88.6),(1.9,90),(2,91),(1.2,91.2)],COP,-6.7,-.9,12,S); lathe([(1.2,91),(1.5,92.4),(.8,94.6),(.01,96.6)],lin('#ffc445'),-6.7,-.9,10,S,b=K)
beam((3.8,-.6,74.5),(5.2,-3.2,68),2.4,COP,S); box(4.6,-4.6,65,3.8,1.1,7.6,COP,S)
flood(S,[(-45,-50,2),(40,-55,2),(0,60,2),(-60,0,2)],(0,0,66),6.4e5,'#eafff4',60); flood(S,[(-30,-60,2),(30,-60,2)],(0,0,24),2.4e5,'#ffd9a0',70); [dot((26*math.cos(a),26*math.sin(a),11),.8,'#ffd08a',S) for a in [2*math.pi*i/16 for i in range(16)]]
# ---------- the island of towers ----------
near=lambda x,y,r:(lambda q:not(abs(q.x)<372 and abs(q.y)<24+r) and not(x>T(150) and abs(y-T(28))<30+r))(B.inverted()@Vector((x,y,0)))
t=Town(*SK,*[(*T(x,y),26) for x,y in ((-72,-186),(-62,-158),(-186,-184),(-136,-150),(-82,-140))],(*T(18,-200),54),(X,Y,68*U*.8),(CX,CY,36),(OX,OY,48),(TX,TY,28),*[(*T(-150-i*7,-182+i*26),24) for i in range(3)])
ok=lambda x,y,r:near(x,y,r) and not(y<Y-5 and abs(x-X)<70*U*.8) and not(y<TY+30 and abs(x-TX)<45*U)
def nyc(x,y,w,d,h,rot,lit,cool):
    if h<110*U and rng.random()<.45: rooftop(x,y,w,d,4+h+(5*U if rng.random()<0 else 0),rot,rng.choice(('tank','tank','garden')))
    if h<115*U or rng.random()<.5: return high(x,y,w,d,h,rot,lit,cool)
    M=xf(x,y,4,rot); c=rng.choice((LIME,lin('#a38f78'),lin('#8f8a86'),lin('#9c7a62'))); z=0
    for a,f in ((1,.42),(.8,.68),(.62,.86),(.42,1)): box(0,0,z,w*a,d*a,h*f-z,c,M); windows(0,0,z,w*a,d*a,h*f-z,M,lit,fh=8.5*U,cw=6*U,cool=.08); z=h*f
    rloft(M,[(w*.2,d*.2,h),(.5,.5,h+rng.uniform(12,30)*U)],rng.choice((lin('#5f9a7c'),lin('#c9ae78'),lin('#77808a')))); lamp('POINT',(x+w*.35,y-d*.45,h*.9),None,3e4,'#ffd9a0',3)
for p_ in ([(-40,-60),(-10,60),(30,200),(80,380)],[(-170,-160),(-140,-20),(-110,120),(-60,330)],[(-300,-150),(-270,0),(-235,160)],[(66,-190),(56,-90),(100,40)]): road(t,p_,14,20,'#ffc070')
t.fill(man,2600,lambda x,y:(24+min(1,max(0,(math.hypot(x+12,y+135)-60)/150))*(rng.uniform(35,95)+100*max(math.exp(-((x-40)**2+(y-140)**2)/150**2),.8*math.exp(-((x+230)**2+(y+40)**2)/110**2))*rng.random()))*U,(17,33),24,ok,make=nyc,lit=.52,cool=.2,pad=.56)
t.fill(bk,400,lambda x,y:rng.uniform(12,45)*U,(17,30),-9,near); glow(t,man,110,8e3,'#ffb668',13,30,near); glow(t,bk,14,8e3,'#ffb668',13,30,near); crowd(man,330,16); crowd(bk,40,14); crowd(isl,40,12,z=4); t.trees(man,350,(6,11),test=near); t.trees(bk,60,(6,10),test=near)
ship(-60,-345,6,40,'#e07a1f','#f0c27a'); ship(150,-300,170,30); ship(-330,-250,30,28,'#23466b','#ffffff'); ship(300,-250,-14,26,'#ffcf3a','#ffffff'); partyboat(40,-425,-4,38,'#23466b',PARTY); partyboat(210,-370,10,36,'#f0f0f0',('#ff5a6e','#ffffff','#5f8cff')); ship(-20,-285,2,36,'#e07a1f','#f0c27a')
finish('newyork',(-130,-760,120),(-10,-120,130),37)
