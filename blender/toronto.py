import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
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
flood(R,ring(180,30,5),(0,0,50),9e5,'#b8ccff',80)
# ---------- First Canadian Place, Scotia Plaza, TD towers, Commerce Court ----------
def tw(x,y,a,b,h,c,lit,cool,cap=None): 
    Q=xf(*T(x,y),4,.12); skin(Q,lambda z:sq(a,b),0,h,int(h/8),lin(c),lit,cool,gap=(.12,.28)); cap and [box(sx*(a+.5)*(sy==0),sy*(b+.5)*(sx==0),h-9,1.2 if sy==0 else 2*a,1.2 if sx==0 else 2*b,8,lin(cap),Q,b=K) for sx,sy in ((0,-1),(1,0),(-1,0),(0,1))]; return (*T(x,y),max(a,b)*1.35)
H_=[tw(70,-20,27,27,298,'#d8d8dc',.6,.4,'#5f9bff'),tw(135,-10,24,24,275,'#a85a44',.6,.05,'#ff5a4a'),tw(20,20,22,30,223,'#2f3238',.75,0),tw(105,55,22,30,239,'#a9b0bc',.6,.3),tw(180,-50,20,28,236,'#7f93b5',.55,.7,'#4dff88'),tw(230,-20,22,22,263,'#8593a8',.6,.5)]
beam((*T(70,-20),302),(*T(70,-20),355),1.8,lin('#e8e8ec')); dot((*T(70,-20),358),2,'#ff3322')
# ---------- the harbourfront sign, islands, sails ----------
wheelM=xf(*T(330,-140),4,-.1); wheel(wheelM,46,56,('#ff3b30','#ffffff'),7,20)
t=Town((X,Y,34*U),(*T(-195,-105),78*U),(*T(330,-140),40*U),*H_); tst=clear((X,Y,40*U),(*T(-195,-105),70*U),(*T(70,-20),24*U),(*T(135,-10),20*U),(*T(180,-50),20*U),(*T(330,-140),40*U))
t.fill(city,2000,lambda x,y:(rng.uniform(18,48)+rng.uniform(20,120)*math.exp(-((x-110)**2+(y-40)**2)/170**2))*U,(15,28),5,tst,cool=.45); t.trees(city,300,(6,11),test=tst); t.trees(isl,260,(7,13))
beam((*T(-60,-385),3),(*T(-60,-385),22),5,lin('#ece6d8')); dot((*T(-60,-385),25),2.4,'#fff2c8')
for a in ((60,-300,14),(150,-360,-10),(-30,-290,24),(240,-290,8),(330,-260,-16),(20,-430,10),(-330,-270,18)): yacht(*a)
ship(-150,-290,4,40,'#a8322a','#ffffff'); ship(210,-420,174,36)
finish('toronto',(-10,-800,140),(10,0,180),37)
