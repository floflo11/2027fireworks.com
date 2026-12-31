import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(760)
city=ground([(-560,-20),(-440,-130),(-300,-175),(-120,-190),(60,-200),(80,-110),(110,-105),(125,-205),(260,-200),(400,-160),(560,-50),(460,360),(100,560),(-300,480),(-540,200)])
box(0,0,-3,*T(24,420),6.5,lin('#0c1a2c'),xf(*T(97,90),0))   # the river
BK=lin('#3a3d44')
# ---------- Willis Tower, 442 m (527 m with antennas): nine bundled tubes ----------
WX,WY=T(-170,-40); Q=xf(WX,WY,4,.1); s=22.9
HT=[[205,368,270],[442,442,368],[270,368,205]]
for i in range(3):
    for j in range(3): R=Q@Matrix.Translation(((i-1)*s,(j-1)*s,0)); skin(R,lambda z:sq(s/2-.1,k=4),0,HT[j][i],int(HT[j][i]/8),BK,.6,.25,gap=(.14,.26)); box(0,0,HT[j][i],s*1.0,s*1.0,2.2,lin('#6a6f7a'),R)
for x in (-s,0): lathe([(3,442),(2.4,480),(1.2,482),(.6,527)],lin('#f4f4f6'),x,0,10,Q); [dot((x,-3.2,z),1.3,('#ffffff','#ff3b30','#4dff88')[z//9%3],Q) for z in range(446,525,9)]; dot((x,0,530),2,'#ff3322',Q)
for z in (204,269,367,440): box(0,0,z-4,s*3+.8 if z<210 else s*2.0,s*3+.8 if z<210 else s*3+.6,1.4,lin('#ffe2b0'),Q,b=K) if z<210 else None
flood(Q,ring(150,30,4,0),(0,0,250),2e6,'#cfdcff',60); flood(Q,ring(80,380,4),(0,0,480),7e5,'#ffffff',60)
# ---------- 875 North Michigan (the Hancock), 344 m, 457 m with antennas ----------
JX,JY=T(270,-20); J=xf(JX,JY,4,-.06); a=lambda z:(40-15.5*z/344,25-9.8*z/344); skin(J,lambda z:sq(*a(z)),0,344,42,lin('#2c2e34'),.62,.1,gap=(.14,.28))
for n in range(5):
    z0,z1=n*62+6,(n+1)*62+6; (x0,y0),(x1,y1)=a(z0),a(z1); e=.8
    for v in (-1,1): beam((-x0,v*(y0+e),z0),(x1,v*(y1+e),z1),2.4,lin('#8f939c'),J); beam((x0,v*(y0+e),z0),(-x1,v*(y1+e),z1),2.4,lin('#8f939c'),J); beam((v*(x0+e),-y0,z0),(v*(x1+e),y1,z1),2.4,lin('#8f939c'),J); beam((v*(x0+e),y0,z0),(v*(x1+e),-y1,z1),2.4,lin('#8f939c'),J); beam((-x1,v*(y1+e),z1),(x1,v*(y1+e),z1),2,lin('#8f939c'),J)
rloft(J,[(25,15.8,338),(24.8,15.6,343)],lin('#ffffff'),b=K); [lathe([(2.4,344),(2,400),(1,402),(.6,457)],lin('#f0f0f2'),x,0,8,J) or [dot((x,-3,z),1.2,'#ff3b30' if z//10%2 else '#ffffff',J) for z in range(350,455,10)] for x in (-12,12)]
flood(J,ring(120,20,4),(0,0,170),1.6e6,'#d8dcf0',65)
# ---------- Trump Tower shape by the river, Aon Center, Marina City, Crain diamond ----------
def slab(x,y,secs,c,lit,cool,rot=0):
    P=xf(*T(x,y),4,rot); z=0
    for a_,b_,h in secs: skin(P,lambda q,a_=a_,b_=b_:sq(a_,b_),z,h,max(3,int((h-z)/8)),lin(c),lit,cool,gap=(.1,.28)); z=h
    return P
P=slab(150,-60,((34,18,70),(30,17,150),(26,15,250),(16,13,357)),'#8fa4c0',.6,.7,.15); lathe([(4,357),(3,385),(.7,423)],lin('#dfe8f4'),n=10,M=P); dot((0,0,425),1.8,'#ffffff',P)
Ao=slab(20,-10,((29,29,346),),'#e4e2dc',.55,.2); flood(Ao,ring(90,240,4,0),(0,0,335),1.3e6,'#ffffff',55)
for dx in (0,30):
    N=xf(*T(52+dx,-128),4)
    lathe([(8,0),(8,179),(5,190)],lin('#b8b0a0'),n=16,M=N)
    for f in range(50): z=6+f*3.4; c=lin('#cfc6b4'); prism([((16.5+(1.7 if i%2 else 0))*math.cos(math.pi*i/16),(16.5+(1.7 if i%2 else 0))*math.sin(math.pi*i/16)) for i in range(32)],z,z+1.1,c,N); [rng.random()<.6 and dot((15.4*math.cos(q),15.4*math.sin(q),z+2.2),.85,'#ffc27a' if f>16 else '#ff9a4a',N) for q in (math.pi*i/8 for i in range(16))]
D=xf(*T(-55,-95),4,.7); skin(D,lambda z:sq(21),0,140,18,lin('#dcdcd8'),.5,.2); loft(D,[rect(21,21,140),[(-21,-21,140),(21,-21,152),(21,21,177),(-21,21,152)]],lin('#ffffff'))
beam((-21,-21,141),(21,21,178),1.4,lin('#ffe2b0'),D,b=K)
# ---------- Cloud Gate (the Bean, drawn 3 times real size) ----------
G=xf(*T(-75,-165),4,0,3.0); S=[]
for j in range(13): th=math.pi*j/12; S.append([(10*math.sin(th)*math.cos(q),6.4*math.sin(th)*math.sin(q),max(.25,5.2-5.2*math.cos(th)*1.0-(2.6*math.exp(-(10*math.sin(th)*math.cos(q)/4.5)**2) if j>9 else 0)+(2.8*math.exp(-(10*math.sin(th)*math.cos(q)/4)**2) if j<6 else 0))) for q in (2*math.pi*i/26 for i in range(26))])
loft(G,S,lin('#dfe8f4'),smooth=True); flood(G,[(-14,-20,1),(14,-20,1),(0,-24,6)],(0,0,5),1.5e5,'#cfe0ff',80); [dot((12*math.cos(q),8.5*math.sin(q),.7),.3,'#ffc470',G) for q in (2*math.pi*i/18 for i in range(18))]
# ---------- Navy Pier and its wheel, 60 m ----------
N=xf(*T(300,-262),0,math.radians(-72)); box(0,0,-3,190*U*.9,52*U*.8,8,lin('#8b8070'),N); box(-20*U,0,5,110*U,20*U,16,lin('#c98a62'),N); windows(-20*U,0,4,110*U,20*U,16,N,1.5,fh=12,cw=9,cool=0,fill=(.6,.7)); [dot((-80*U+i*9*U,v*20*U,10),1,'#ffd08a',N) for i in range(19) for v in (-1,1)]
wheel(xf(*T(290,-228),5,.05),30*1.5,52,('#5f9bff','#ffffff','#ff5a6a'),7,20)
# ---------- the rest ----------
t=Town((WX,WY,52*U*.8),(JX,JY,50*U*.8),(*T(150,-60),42*U*.8),(*T(20,-10),42*U*.8),(*T(67,-128),40*U),(*T(-55,-95),32*U*.8),(*T(-75,-165),36*U)); tst=clear((WX,WY,36*U),(JX,JY,40*U),(*T(-75,-165),26*U),(*T(67,-128),30*U),(*T(150,-60),28*U)); ok=lambda x,y,r:tst(x,y,r) and abs(x/U-97)>14+r/U and not(-150<x/U<40 and y/U<-120)
t.fill(city,2100,lambda x,y:(rng.uniform(18,45)+rng.uniform(25,140)*math.exp(-((x-20)**2/210**2+(y-20)**2/110**2)))*U,(16,29),4,ok,cool=.3); t.trees(city,420,(7,12),test=lambda x,y,r:abs(x/U-97)>14 and math.hypot(x/U+75,y/U+165)>30)
for a in ((-60,-330,10),(80,-300,-12),(-180,-290,16),(180,-390,6),(-280,-250,-20),(20,-420,14)): yacht(*a)
ship(97,-60,90,30,'#a8322a','#ffe9c0'); ship(-130,-390,174,36); ship(200,-280,20,32)
finish('chicago',(-30,-800,140),(30,0,180),37)
