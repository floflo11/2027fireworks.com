import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from detail_east import *
U=begin(830); accents('#7fd4ff','#ffd9a0','#ff8fc4','#b58cff','#ffe2a8')
pud=ground([(-150,-215),(-20,-290),(130,-270),(280,-200),(420,-190),(560,-60),(540,260),(330,430),(60,500),(-90,380),(-130,200),(-185,30),(-195,-120)],top='#4a4a4c')
bund=ground([(-300,-330),(-255,-220),(-290,-60),(-290,100),(-245,260),(-240,420),(-330,440),(-540,200),(-540,-150),(-420,-330)],top='#4e4a44'); quay(pud); quay(bund,'#ffc060',.8); skylight(.54)
PINK=lin('#e0708e'); GREY=lin('#a7a3ad')
# ---------- Oriental Pearl, 468 m ----------
X,Y=T(-35,-165); M=xf(X,Y,4)
def ball(z,r,col,band):
    lathe([(max(.01,r*math.sin(math.pi*i/14)),z-r*math.cos(math.pi*i/14)) for i in range(15)],col,n=28,M=M)
    n=26
    for i in range(3,12):
        for j in range(n):
            if (i+j)%2 and rng.random()<.93:
                th=math.pi*i/14; a=2*math.pi*j/n; e=(r+.7); f=lambda dt,da:(e*math.sin(th+dt)*math.cos(a+da),e*math.sin(th+dt)*math.sin(a+da),z-e*math.cos(th+dt))
                W.add(ap(M,[f(-.075,-.085),f(-.075,.085),f(.075,.085),f(.075,-.085)]),[(0,1,2,3)],lin(band[(i+j//3)%len(band)]))
for i in range(3):
    a=math.pi/2+i*2*math.pi/3; c,s=math.cos(a),math.sin(a)
    lathe([(4.6,0),(4.6,262)],GREY,12.5*c,12.5*s,12,M); beam((62*c,62*s,0),(12*c,12*s,88),7,GREY,M)
    for z in range(120,256,9): dot(((17.4)*c,(17.4)*s,z),1,'#ff5fa8' if z//9%2 else '#8f7bff',M)
    for k in range(9): f=k/8; dot(((62-50*f)*c*1.05,(62-50*f)*s*1.05,88*f+4),.9,'#ff7ab8',M)
lathe([(48,0),(48,9),(30,12)],lin('#8f8794'),n=32,M=M); lathe([(48.5,3),(48.5,7)],lin('#ff8a5c'),n=32,M=M,b=K)
ball(94,26,PINK,('#ff4f9a','#ff86c0','#c05cff')); ball(272,23,PINK,('#ff4f9a','#c05cff','#ff86c0')); ball(345,8.5,PINK,('#ffb0d8','#ff4f9a'))
for z in (138,161,184,207,230): lathe([(max(.01,6.5*math.sin(math.pi*i/8)),z-6.5*math.cos(math.pi*i/8)) for i in range(9)],PINK,n=14,M=M)
lathe([(5,294),(4.4,337)],GREY,n=12,M=M); lathe([(3.4,353),(2.6,400)],GREY,n=10,M=M); lathe([(1.6,400),(.6,468)],GREY,n=8,M=M); dot((0,0,470),2,'#ff3322',M)
for z in range(300,336,7): dot((5.6,0,z),.9,'#8f7bff',M); dot((-5.6,0,z),.9,'#8f7bff',M); dot((0,-5.6,z),.9,'#8f7bff',M)
flood(M,ring(130,8,6),(0,0,95),2.2e6,'#ff8fc4',55); flood(M,ring(110,150,4),(0,0,270),2.6e6,'#ff8fd0',55); flood(M,ring(60,300,3),(0,0,370),6e5,'#c9a8ff',70)
# ---------- Shanghai Tower, 632 m: a rounded triangle turning 120 degrees ----------
SX,SY=T(175,55); f_=lambda z:1-.45*z/632
def stw(z):
    o=[];t=math.radians(120)*z/632
    for i in range(30):
        a=2*math.pi*i/30; r=41*f_(z)*(1+.13*math.cos(3*a)); r*=.9 if i==0 else 1; o.append((r*math.cos(a+t),r*math.sin(a+t)))
    return o
Q=xf(SX,SY,4); skin(Q,stw,0,606,56,lin('#7f93b5'),.62,.85,gap=(.08,.3)); loft(Q,[[(x,y,606) for x,y in stw(606)],[(x*.95,y*.95,632 if x+y>0 else 612) for x,y in stw(606)]],lin('#a9bcdc'))
for z0 in range(0,632,4): p=stw(min(z0,606)); q=stw(min(z0+4,606)); 0 or beam((p[0][0]*1.02,p[0][1]*1.02,z0),(q[0][0]*1.02,q[0][1]*1.02,z0+4),1.5,lin('#bcd8ff'),Q,b=K)
lamp('SPOT',Q@Vector((0,-160,520)),Q@Vector((0,0,615)),2.5e6,'#d8e8ff',6,50); lathe([(23.5,600),(23.5,609)],lin('#cfe4ff'),n=24,M=Q,b=K)
# ---------- World Financial Center, 492 m, the bottle opener ----------
F=xf(*T(268,-25),4,math.radians(-38)); hw=lambda z:29; hd=lambda z:29*(1-.86*(z/492)**1.7)
def wf(z):
    x,y=hw(z),hd(z); o=[]
    for (ax,ay),(bx,by) in (((-x,-y),(x,-y)),((x,-y),(x,y)),((x,y),(-x,y)),((-x,y),(-x,-y))):
        for i in range(6): o.append((ax+(bx-ax)*i/6,ay+(by-ay)*i/6))
    return o
skin(F,wf,0,424,42,lin('#6f819f'),.55,.7,gap=(.1,.3))
for s in (-1,1): loft(F,[[(s*24-5,-hd(z),z),(s*24+5,-hd(z),z),(s*24+5,hd(z),z),(s*24-5,hd(z),z)] for z in (424,450,474)],lin('#8a9cba'))
rloft(F,[(29,hd(474),474),(29,hd(492),492)],lin('#8a9cba'))
for s in (-1,1): beam((s*19,-hd(424)-1,425),(s*19,-hd(474)-1,474),1.8,lin('#bfe0ff'),F,b=K); beam((-19,s*(hd(474)+1),474),(19,s*(hd(474)+1),474),1.8,lin('#bfe0ff'),F,b=K); beam((-19,s*(hd(424)+1),424),(19,s*(hd(424)+1),424),1.8,lin('#bfe0ff'),F,b=K)
# ---------- Jin Mao, 421 m ----------
J=xf(*T(110,-45),4,math.radians(20)); z=0; w=27
for i,h in enumerate((100,76,58,44,32,24,16,10)):
    box(0,0,z,w*2,w*2,h,lin('#8c867a'),J); windows(0,0,z,w*2,w*2,h,J,.65,fh=9,cw=6,cool=.1,fill=(.5,.62)); rloft(J,[(w*1.07,w*1.07,z+h-3),(w*.98,w*.98,z+h+1)],lin('#c9bfa8'))
    for sx in (-1,1):
        for sy in (-1,1): dot((sx*w*1.05,sy*w*1.05,z+h),1,'#ffe2a8',J)
    z+=h; w*=.9
rloft(J,[(w*.7,w*.7,z),(w*.4,w*.4,z+22),(1,1,z+34)],lin('#e2d6b8')); beam((0,0,z+34),(0,0,421),1.6,lin('#e2d6b8'),J); dot((0,0,423),1.5,'#ff3322',J)
flood(J,ring(60,z-150,4,0),(0,0,z),1.8e6,'#ffdf9e',60)
# ---------- The Bund: gold-lit stone along the west bank ----------
st=lin('#d8c49c'); t=Town((X,Y,66*U),(SX,SY,46*U),(*T(268,-25),42*U),(*T(110,-45),40*U)); x0=[(-300,-255),(-296,-205),(-302,-155),(-308,-105),(-310,-55),(-310,-5),(-308,45),(-304,95),(-296,145),(-286,195)]
for i,(x,y) in enumerate(x0):
    B=xf(*T(x,y),4,math.radians(90+(-4 if y<0 else 5))); w,d,h=66,46,rng.uniform(34,50); t.p.append((*T(x,y),27*U))
    box(0,0,0,w,d,h,st,B); windows(0,0,0,w,d,h,B,1,fh=10,cw=8.5,cool=0,fill=(.42,.62)); box(0,0,h,w*1.04,d*1.04,2.5,lin('#ead9b4'),B)
    if i==3: # Customs House clock tower
        box(0,0,h,17,17,34,st,B); rloft(B,[(9.5,9.5,h+34),(6,6,h+42),(5,5,h+50),(.5,.5,h+62)],lin('#c9ae78'))
        for s in (-1,1): lathe([(.01,0),(5,.01)],lin('#fff2cf'),n=16,M=B@Matrix.Translation((0,s*8.9,h+24))@Matrix.Rotation(-s*math.pi/2,4,'X').inverted(),b=K)
    elif i==5: rloft(B,[(13,13,h+2),(13,13,h+20),(1,1,h+47)],lin('#5f9a7c'))
    elif i in (1,8): lathe([(12,h+2),(12,h+11),(10.5,h+18),(6,h+24),(.01,h+27)],lin('#c9ae78'),n=18,M=B); dot((0,0,h+29),1.2,'#ffe2a8',B)
    lamp('SPOT',B@Vector((0,-62,3)),B@Vector((0,0,h*.7)),9e5,'#ffc068',5,95)
    for k in range(-3,4): dot((k*9.5,-d/2-1.5,h+2),.8,'#ffcf80',B)
for i in range(26):      # the Bund promenade: a double row of lamps and a crowd
    y=-318+i*21.5; xs=[-262-9*math.sin((y+320)/170)]
    for dx in (0,-14):
        a=xs[0]+dx-4
        if inside(bund,a*U,y*U): dot((a*U,y*U,4+7*U),1.15,'#ffd08a'); beam((a*U,y*U,4),(a*U,y*U,4+7*U),.5*U,lin('#4a4038'))
# ---------- Yu Garden: upturned roofs drawn in gold light ----------
YG=xf(*T(-352,-288),4,math.radians(18),U*.95); rd=lin('#a03a28'); hall_=[(0,0,44,24,2),(-36,6,20,18,1),(36,4,20,18,1)]
for x,y,w,d,n in hall_:
    z=3; box(x,y,0,w*1.2,d*1.25,3,lin('#c8bda6'),YG)
    for k in range(n+1):
        R=YG@Matrix.Translation((x,y,0)); box(0,0,z,w*.8,d*.75,8,rd,R); windows(0,0,z-1,w*.8,d*.75,9,R,2,fh=7,cw=4,cool=0,fill=(.7,.75)); roof(R,w,d,z+7,7,1.3,'#4a4f58',.6)
        for v in (-1,1):
            for i in range(9): e_=i/8-.5; dot((e_*w*1.24,v*d*.62,z+8+10*e_*e_),.6,'#ffc445',R)
        z+=12; w*=.78; d*=.78
    dot((x,y,z+7),1.1,'#ffd24a',YG)
for i in range(14): dot((-46+i*7,-21,8+1.5*math.sin(i*1.3)),1.25,('#ff4a30','#ff7a3a')[i%2],YG)
flood(YG,[(-40,-50,3),(0,-56,3),(40,-50,3)],(0,0,16),1.6e5*U*U,'#ffb45a',90)
# ---------- the Convention Centre with its two globes ----------
CC=xf(*T(-128,-88),4,math.radians(68),1.2); wh=lin('#d5d3dc'); box(0,0,0,84,26,34,wh,CC); windows(0,0,0,84,26,34,CC,1.2,fh=8,cw=7,cool=0,fill=(.7,.55)); 
for x,r in ((-46,24),(46,17)):
    S=[(max(.01,r*math.sin(math.pi*i/14)),r*.86-r*math.cos(math.pi*i/14)) for i in range(15)]; lathe(S,lin('#6f86b8'),x,-6,26,CC)
    for i in range(2,12):
        for j in range(22):
            if rng.random()<.6: th=math.pi*(i+.5)/14; a=2*math.pi*j/22; e=r+.6; dot((x+e*math.sin(th)*math.cos(a),-6+e*math.sin(th)*math.sin(a),r*.86-e*math.cos(th)),.62,('#5fb4ff','#8fe0ff','#5f8cff')[(i+j//4)%3],CC)
flood(CC,[(-50,-90,4),(50,-90,4)],(0,0,18),5e5,'#b9ccff',85)
# ---------- riverside screens: the gold Aurora tower and the Citi tower counting in the year ----------
def screen(x,y,w,d,h,c,rot,s,tc,k=.16):
    A=xf(*T(x,y),4,rot); box(0,0,0,w,d,h,c,A); windows(0,0,0,w,d,h,A,.5,fh=9,cw=7,cool=.1); box(0,-d/2-.8,h*.30,w*.86,1.2,h*.62,dim(tc,k),A,b=W)
    for sx in (-1,1): beam((sx*w/2,-d/2-.6,0),(sx*w/2,-d/2-.6,h),1.7,dim(tc,.7),A,b=K)
    n=max(1,len(s))
    for i,l in enumerate(s): text(A@Matrix.Translation((0,-d/2-2.2,h*(.92-.62*(i+1)/n)+h*.62/n*.16)),l,h*.62/n*.72,'#fff2cf',k=.9)
    box(0,0,h,w*.6,d*.6,7,c,A); return A
AU=screen(62,-212,66,34,176,lin('#c8a050'),.05,('20','27'),'#ff9a2a'); flood(AU,[(-60,-90,5),(60,-90,5)],(0,0,100),1.3e6,'#ffc050',75)
CI=screen(232,-146,64,36,190,lin('#7f8aa6'),-.12,(),'#4f7cff',.13)
text(CI@Matrix.Translation((-14,-20.2,130)),'I',34,'#fff2cf',k=.9); text(CI@Matrix.Translation((0,-20.2,74)),'SH',34,'#fff2cf',k=.9); hp=[(16*math.sin(a)**3,13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)) for a in (2*math.pi*i/28 for i in range(28))]; K.add(ap(CI,[(11+hx*.98,-20.6,148+hy*1.05) for hx,hy in hp][::-1]),[tuple(range(28))],dim('#ff2a4a',.9))
flood(CI,[(-60,-90,5),(60,-90,5)],(0,0,100),6e5,'#a9b8ff',75)
# ---------- the rest ----------
hero=lambda x,y:math.hypot(x+35,y+165); st=Streets(15,100,96,14,ox=-6,oy=-24)
t.p+=[(*T(-128,-88),54*U),(*T(62,-212),32*U),(*T(232,-146),32*U),(*T(-352,-288),52*U)]; vis=clear((SX,SY,24*U),(*T(110,-45),22*U),(*T(268,-25),24*U),(*T(62,-212),26*U),(*T(232,-146),26*U))
ptest=lambda x,y,r:not(y<Y+30*U and abs(x-X)<92*U) and st.off(x,y,r) and not(y/U<-100 and 250<x/U<290) and not(x/U<-82 and y/U<-52)
H=lambda x,y:(22+min(1,max(0,(hero(x,y)-70)/160))*(rng.uniform(25,75)+100*math.exp(-((x-190)**2+(y-60)**2)/170**2)))*(1 if vis(x*U,y*U,14*U) else .5)*U
t.fill(pud,5200,H,(18,34),15,test=ptest,lit=.62,cool=.4,make=rich)
t.fill(bund,2600,lambda x,y:rng.uniform(16,44)*U+max(0,-x-330)*.3*U,(16,29),6,lit=.62,cool=.1,make=rich); t.trees(pud,520,(7,13),test=st.off); t.trees(bund,220,(6,11))
st.draw(pud,lambda x,y,r:math.hypot(x-X,y-Y)>68*U and math.hypot(x-SX,y-SY)>40*U,cars=.6); streetglow(t,pud,58); streetglow(t,bund,20)
crowd(pud,240); crowd(bund,300,depth=(2,16))
for i in range(20): a=2*math.pi*i/20; dot((X+66*math.cos(a),Y+66*math.sin(a),9),1.0,'#ff8fc4')
ship(-225,-190,95,44,'#5a2130','#ffe0b0'); ship(-235,60,85,34); ship(150,-385,5,40,'#5a2130','#ffe0b0'); ship(260,-330,190,34,'#1f5a44')
yakata(-60,-345,6,48,'#ff5fa8'); yakata(-180,-400,20,48,'#ffc445'); yakata(60,-430,-6,42,'#5fd0ff'); yakata(-222,-60,88,38,'#ffc445'); barge(-20,-420,8); launch(-215,150,85); launch(340,-290,10)
done('shanghai',(-230,-760,130),(40,-60,190),36)
