import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(800)
north=ground([(-540,-130),(-380,-190),(-200,-175),(-20,-195),(140,-170),(330,-195),(560,-120),(460,360),(100,560),(-300,480),(-540,200)])
G=lin('#b9b4aa')
# ---------- N Seoul Tower, 236 m, on Namsan ----------
hx,hy=-40,60; hill(hx,hy,190,120,165,'#3c5238',0,3,.9,.6); hill(-300,380,150,90,260,'#465044',10,3,1.2,1.6); hill(-120,430,130,80,300,'#465044',0,3,1.3,1.6); hill(180,420,150,80,230,'#465044',-8,3,1.2,1.6); moon((-100,-200,400),(-100,380,100)); moon((-200,-260,300),(-40,60,60),1.4e6)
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
    flood(A,[(-w,-d*2.2,2),(w,-d*2.2,2),(0,-d*2.6,1)],(0,0,14),5e5,'#ffc98a',90); return A
hall(-150,-120,44,20,2); hall(-150,-60,40,26,2,12)
for s in (-1,1): W_=xf(*T(-150+s*62,-120),4); box(0,0,0,70,5,11,lin('#b8ad98'),W_); roof(W_,70,7,11,4,1.2,'#4a5a66',.95)
# ---------- Banpo Bridge and its rainbow fountain ----------
B=xf(*T(10,-330),0,math.radians(3)); deck(B,-660,660,26,22,lin('#9aa0a8'))
for x in range(-640,641,64): box(x,0,-4,8,20,24,lin('#8c9098'),B)
R=['#ff3b30','#ff8a2a','#ffd24a','#4dff88','#3f8cff','#b061ff']
for i in range(170):
    x=-420+i*5; c=tuple(v*.75 for v in lin(R[int(i/170*18)%6])); 
    for s in (-1,1):
        p=None
        for k in range(7): u=k/6; q=(x,s*(13+34*u),20+13*u*1.2-34*u*u); p and beam(p,q,1.5,c,B,b=K); p=q
# ---------- the rest ----------
t=Town((LX,LY,48*U),(KX,KY,40*U),(*T(-150,-90),84*U),(*T(-215,-120),30*U),(*T(-85,-120),30*U)); tst=clear((LX,LY,46*U),(KX,KY,38*U),(*T(-150,-60),76*U)); off=lambda x,y,r:tst(x,y,r) and math.hypot((x/U-hx)/185,(y/U-hy)/115)>1 and y/U<330
t.fill(north,1800,lambda x,y:(rng.uniform(14,42)+(rng.uniform(20,90) if x>120 and y>-60 else 0))*U,(16,32),6,off,cool=.35); t.trees(north,300,(6,11),test=off)
for i in range(260):
    a=rng.uniform(0,6.28);r=rng.uniform(.2,.95);x,y=hx+185*r*math.cos(a),hy+115*r*math.sin(a); tree(x*U,y*U,rng.uniform(6,11)*U,top(x,y)-2)
ship(-200,-420,8,40,'#23466b','#ffffff'); ship(180,-400,175,34); ship(-330,-270,12,30)
finish('seoul',(-40,-800,150),(30,0,170),37)
