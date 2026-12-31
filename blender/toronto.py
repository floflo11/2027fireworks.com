import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
from detail_west import *
U=start(780)
city=ground([(-560,-60),(-420,-150),(-260,-185),(-80,-195),(120,-190),(300,-170),(440,-120),(560,-30),(460,360),(100,560),(-300,480),(-540,200)])
isl=ground([(-330,-370),(-230,-400),(-90,-395),(-40,-370),(-120,-345),(-250,-335)],top='#33472f')
C=lin('#bdb8ae')
# ---------- CN Tower, 553 m ----------
X,Y=T(-60,-110); M=xf(X,Y,4,.3)
def leg(z): 
    k=max(0,1-z/335); r=9+25*k**1.7; o=[]
    for i in range(3): a=2*math.pi*i/3; w=.14+.14*(1-k)*2.2; o+=[(r*math.cos(a-w),r*math.sin(a-w)),(r*math.cos(a+w),r*math.sin(a+w)),(6.5*math.cos(a+1.047),6.5*math.sin(a+1.047))]
    return o
loft(M,[[(x,y,z) for x,y in leg(z)] for z in range(0,341,20)],C)
for z in range(10,335,7):
    for i in range(3): a=2*math.pi*i/3+1.047; dot((7.4*math.cos(a),7.4*math.sin(a),z),1.2,('#ff3b30','#ff5f8a','#c05cff')[z//30%3],M)
lathe([(8,330),(14,335),(21,339),(23,344),(22,349),(18,352),(18,358),(15,363),(9,367),(6,372)],lin('#c9ccd4'),n=36,M=M)
for z,r,c in ((341,22.4,'#ff3b30'),(346,23,'#ffe0b0'),(354,18.5,'#ffe0b0'),(360,17,'#ff5f8a')): lathe([(r,z),(r,z+2.4)],lin(c),n=36,M=M,b=K)
lathe([(5.4,370),(4.4,440)],C,n=12,M=M); lathe([(4.4,440),(7.6,444),(7.6,450),(4,455)],lin('#d8dae0'),n=20,M=M); lathe([(7.9,446),(7.9,448.5)],lin('#ffe0b0'),n=20,M=M,b=K); lathe([(2.8,455),(2,500),(1.1,502),(.6,553)],lin('#eceae6'),n=8,M=M)
for z in range(376,440,8): dot((0,-6,z),1.3,'#ff3b30',M); 
for z in range(460,550,9): dot((0,-3,z),1.2,'#ffffff',M)
dot((0,0,556),2.2,'#ff3322',M); flood(M,ring(130,6,6),(0,0,150),2.6e6,'#ff8a8a',62); flood(M,ring(120,220,4),(0,0,345),1.6e6,'#ffd8d8',50); flood(M,ring(60,372,4),(0,0,440),7e5,'#ff9a9a',70)
# ---------- Rogers Centre dome ----------
R=xf(*T(-195,-105),4); lathe([(104,0),(104,30),(100,32)],lin('#a8a49c'),n=44,M=R); windows(0,0,0,146,146,28,R,.9,fh=9,cw=9,cool=.1)
for i in range(4): k=1-i*.02; lathe([(100*k*math.cos(math.pi/2*j/10),32+46*k*math.sin(math.pi/2*j/10)) for j in range(10)]+[(.01,32+46*k)],lin('#dfe3ea') if i==0 else lin('#c4c9d2'),0,0,44,R)
for i in range(5): [beam((100*math.cos(a),-60+i*30,32+max(0,46*math.sqrt(max(0,1-((-60+i*30)/100)**2-(math.cos(a))**2)))),(100*math.cos(a+.12),-60+i*30,32+max(0,46*math.sqrt(max(0,1-((-60+i*30)/100)**2-(math.cos(a+.12))**2)))),2,lin('#8fb4ff'),R,b=K) for a in (.7+j*.12 for j in range(15)) if (math.cos(a)**2+((-60+i*30)/100)**2)<1 and (math.cos(a+.12)**2+((-60+i*30)/100)**2)<1]
for i in range(18): a=2*math.pi*i/18; [beam((100.6*math.cos(math.pi/2*j/8)*math.cos(a),100.6*math.cos(math.pi/2*j/8)*math.sin(a),32+46.4*math.sin(math.pi/2*j/8)),(100.6*math.cos(math.pi/2*(j+1)/8)*math.cos(a),100.6*math.cos(math.pi/2*(j+1)/8)*math.sin(a),32+46.4*math.sin(math.pi/2*(j+1)/8)),1.1,lin('#9aa4b4'),R) for j in range(7)]
lathe([(104.6,26),(104.6,29)],lin('#4f8cff'),n=44,M=R,b=K); flood(R,ring(180,30,5),(0,0,50),4.2e5,'#9fb8ff',80); flood(R,[(-110,-120,3),(0,-165,3),(110,-120,3)],(0,0,14),3e5,'#ffc890',90); sign(R@xf(0,-108,12),'ROGERS CENTRE',10,'#ffffff',1)
# ---------- First Canadian Place, Scotia Plaza, TD towers, Commerce Court ----------
def tw(x,y,a,b,h,c,lit,cool,cap=None): 
    Q=xf(*T(x,y),4,.12); skin(Q,lambda z:sq(a,b),0,h,int(h/8),lin(c),lit,cool,gap=(.12,.28)); cap and [box(sx*(a+.5)*(sy==0),sy*(b+.5)*(sx==0),h-9,1.2 if sy==0 else 2*a,1.2 if sx==0 else 2*b,8,lin(cap),Q,b=K) for sx,sy in ((0,-1),(1,0),(-1,0),(0,1))]; return (*T(x,y),max(a,b)*1.35)
H_=[tw(70,-20,27,27,298,'#d8d8dc',.6,.4,'#5f9bff'),tw(135,-10,24,24,275,'#a85a44',.6,.05,'#ff5a4a'),tw(20,20,22,30,223,'#2f3238',.75,0),tw(105,55,22,30,239,'#a9b0bc',.6,.3),tw(180,-50,20,28,236,'#7f93b5',.55,.7,'#4dff88'),tw(230,-20,22,22,263,'#8593a8',.6,.5)]
beam((*T(70,-20),302),(*T(70,-20),355),1.8,lin('#e8e8ec')); dot((*T(70,-20),358),2,'#ff3322')
# ---------- City Hall: two curved towers around the council chamber, the rink and the sign ----------
Z=xf(*T(78,-128),4,.06,1.25); wc=lin('#dcd8d0'); box(0,4,0,92,56,7,wc,Z); windows(0,4,0,92,56,8,Z,1.4,fh=6,cw=5,cool=0,fill=(.7,.6))
for sx,h,a0,a1 in ((-1,79,100,235),(1,99,-55,80)):
    A_=[math.radians(a0+(a1-a0)*i/12) for i in range(13)]; o_=[(36*math.cos(a),6+30*math.sin(a)) for a in A_]; i_=[(29*math.cos(a),6+23*math.sin(a)) for a in A_]; prism(o_+i_[::-1],7,h,wc,Z)
    for ring_,sg in ((o_,1),(i_,-1)):
        for (x0,y0),(x1,y1) in zip(ring_,ring_[1:]):
            for f in range(int((h-8)/4.4)):
                if rng.random()<.72: n_=Vector((y1-y0,x0-x1)).normalized()*.4*sg; z=9+f*4.4; W.add(ap(Z,[(x0+(x1-x0)*u+n_.x,y0+(y1-y0)*u+n_.y,zz) for u,zz in ((.12,z),(.88,z),(.88,z+2.6),(.12,z+2.6))[::sg]]),[(0,1,2,3)],pick(.25))
lathe([(5,7),(5,12),(17,17),(18.5,20),(14,24),(6,26.5),(.01,27)],lin('#eceae4'),0,2,28,Z); lathe([(18.2,18),(18.6,19.6)],lin('#ffd9a0'),0,2,28,Z,K); flood(Z,[(-30,-60,3),(30,-60,3)],(0,4,40),4.4e5,'#ffcf98',85)
prism([(-26,-50),(26,-50),(26,-32),(-26,-32)],0,.8,lin('#e8f4ff'),Z); prism([(-24.6,-48.6),(24.6,-48.6),(24.6,-33.4),(-24.6,-33.4)],.8,1,tuple(.4*v for v in lin('#cfe6ff')),Z,W)
for i in range(3): p=None; [((lambda q_:(p_ and beam(p_,q_,1,lin('#f4f4f4'),Z)))((-18+i*18+16*math.cos(math.pi*j/8)*.52,-41,1+13*math.sin(math.pi*j/8)))) for j,p_ in [(j,(-18+i*18+16*math.cos(math.pi*(j-1)/8)*.52,-41,1+13*math.sin(math.pi*(j-1)/8)) if j else None) for j in range(9)]]; [dot((-18+i*18+8.3*math.cos(math.pi*j/8),-41,1.8+13*math.sin(math.pi*j/8)),.7,PARTY[j%6],Z) for j in range(9)]
for i in range(26): x,y=rng.uniform(-23,23),rng.uniform(-47,-35); beam((x,y,1),(x,y,3),.8,lin(rng.choice(('#c8404a','#2f4a8a','#f0c040','#3f8a5a'))),Z)
sign(Z@xf(0,-57,1),'TORONTO',15,('#ff4a4a','#ff9a3a','#ffd84a','#4dff88','#4dc8ff','#5f7bff','#d86aff'),3,gap=1.1); lamp('POINT',Z@Vector((0,-66,10)),None,1.4e5,'#ff9ad0',6)
# ---------- Royal York Hotel, Union Station, Casa Loma ----------
Y_=xf(*T(8,-60),4,.1); lc=lin('#cdbf9f'); cu=lin('#5fa88a')
for w_,d_,z,h in ((78,34,0,62),(54,30,62,24),(30,26,86,20)): box(0,0,z,w_,d_,h,lc,Y_); windows(0,0,z,w_,d_,h,Y_,.7,fh=6.4,cw=5,cool=.02,fill=(.42,.6))
rloft(Y_,[(15.6,13.6,106),(11,9,120),(8,2,126)],cu); [rloft(Y_,[(6,8,62,v*33,0),(3.6,5,72,v*33,0),(.4,.4,77,v*33,0)],cu) for v in (-1,1)]; sign(Y_@xf(0,-13.4,92),'ROYAL YORK',6,'#ff4a3a',.6); flood(Y_,[(-40,-50,40),(40,-50,40)],(0,0,100),1.8e5,'#ffe2b0',75)
Q=xf(*T(5,-118),4,.03); box(0,0,0,170,24,20,lin('#d4c8ae'),Q); box(0,-3,0,64,24,25,lin('#dfd4bc'),Q); [beam((-29+i*4.5,-16.5,0),(-29+i*4.5,-16.5,20),1.9,lin('#efe6d0'),Q) for i in range(14)]; box(0,-16.5,20,64,4,4,lin('#efe6d0'),Q); windows(0,0,0,170,24,20,Q,1,fh=16,cw=9,cool=0,fill=(.4,.66)); flood(Q,[(-60,-55,2),(0,-60,2),(60,-55,2)],(0,0,12),1.6e5,'#ffd9a0',95)
# ---------- the Absolute towers, twisting ----------
for x,y,h,rx,ry,tw_ in ((-385,20,179,27,19,209),(-345,70,161,27,19,-160)):
    G=xf(*T(x,y),4); f_=lambda z:[((rx*math.cos(a))*math.cos(q)-(ry*math.sin(a))*math.sin(q),(rx*math.cos(a))*math.sin(q)+(ry*math.sin(a))*math.cos(q)) for q in (math.radians(tw_)*z/h,) for a in [2*math.pi*i/20 for i in range(20)]]; n_=int(h/6); skin(G,f_,0,h,n_,lin('#c8ccd4'),.7,.4,gap=(.08,.34)); lathe([(9,h),(9,h+6)],lin('#aab0bc'),0,0,14,G); flood(G,[(-70,-90,4),(70,-90,4)],(0,0,h*.55),6e5,'#dfe6ff',70)
XT=[]
for x,y,w_,d_,h,c,cr,tp,ch in ((275,30,28,28,257,'#8fa4bc','#ffd9a0',1,.5),(-10,120,30,30,272,'#6f8aa6','#bcd8ff',.9,0),(-120,40,24,30,186,'#8a9ab0','#ffd9a0',1,0),(235,-85,24,24,205,'#5f7a96','#8fd0ff',.94,.3),(320,-40,26,24,190,'#7a7f8c','#ff9ad0',1,0),(60,95,26,26,240,'#3f4654','#dcebff',.88,0),(-60,60,24,24,160,'#a08f7c','#ffb35c',1,0),(395,-60,24,26,150,'#6f8aa6','#5fd0ff',1,.4),(-290,-30,24,24,140,'#7d8ea6',None,1,0)): glass(*T(x,y),w_,d_,h,.12,c,.5,.62,cr,tp,ch); XT.append((*T(x,y),26))
# ---------- the harbourfront sign, islands, sails ----------
wheelM=xf(*T(330,-140),4,-.1); wheel(wheelM,46,56,('#ff3b30','#ffffff'),7,20)
t=Town(*XT,(*T(78,-128),66),(*T(8,-60),48),*[(*T(5+k*18,-118),24) for k in (-2,-1,0,1,2)],(*T(-385,20),36),(*T(-345,70),36),(X,Y,34*U),(*T(-195,-105),78*U),(*T(330,-140),40*U),*H_); tst=clear((X,Y,40*U),(*T(-195,-105),70*U),(*T(78,-128),40*U),(*T(330,-140),40*U),(*T(5,-118),50*U))
road(t,[(-420,-95),(-300,-60),(-120,-10),(60,5),(260,-5),(420,-30)],12,18); road(t,[(40,-140),(45,-30),(60,60),(80,240)],12,18); road(t,[(-110,-160),(-100,0),(-80,180)],12,18); road(t,[(180,-160),(190,-10),(210,200)],12,18)
t.fill(city,2800,lambda x,y:rng.uniform(16,34)*U if y<-105 else (rng.uniform(18,48)+rng.uniform(20,120)*math.exp(-((x-110)**2+(y-40)**2)/170**2))*U,(15,28),5,tst,cool=.45); glow(t,city,120,8e3,'#ffb668',13,30); crowd(city,360,18); crowd(isl,60,14); t.trees(city,300,(6,11),test=tst); t.trees(isl,260,(7,13))
beam((*T(-60,-385),3),(*T(-60,-385),22),5,lin('#ece6d8')); dot((*T(-60,-385),25),2.4,'#fff2c8')
for a in ((60,-300,14),(150,-360,-10),(-30,-290,24),(240,-290,8),(330,-260,-16),(20,-430,10),(-330,-270,18)): yacht(*a)
ship(-150,-290,4,40,'#a8322a','#ffffff'); partyboat(210,-420,174,40,'#f0f0f0',PARTY); partyboat(60,-385,-6,36,'#a8322a',('#ff5a5a','#ffffff')); festoon((*T(-300,-372),4+9*U),(*T(-60,-388),4+9*U),4*U,40,PARTY,.8)
finish('toronto',(-10,-800,140),(10,0,180),37)
