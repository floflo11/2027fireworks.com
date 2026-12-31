import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(360)
land_=ground([(-560,-90),(-430,-190),(-260,-225),(-90,-215),(20,-170),(60,-60),(40,90),(90,230),(60,560),(-300,480),(-540,200)])
far=ground([(400,120),(470,60),(560,60),(520,330),(400,330),(370,220)])
BAS=lin('#c99a5c'); CR=lin('#d9c9aa'); RED=lin('#b04a34')
# ---------- Gateway of India, 26 m ----------
G=xf(*T(-55,-165),4,0,1.35)
archwall(G,16,15,13,8.4,8.5,4.6,BAS); lamp('POINT',G@Vector((0,0,7)),None,2.6e4,'#ff9a4a',1)
for v in (-1,1): archwall(G,15,15,13,4.6,6,2.4,BAS,v*15.5); lamp('POINT',G@Vector((v*15.5,2,5)),None,1.2e4,'#ff9a4a',1); box(v*15.5,0,11,9,14,.7,lin('#e0b87a'),G)
box(0,0,15,48,13,3.5,BAS,G); box(0,0,18.5,49.5,14.5,.8,lin('#e0b87a'),G); box(0,0,19.3,24,12,2.2,BAS,G); dome(G,0,0,21,5.4,BAS,20)
for x in (-12,12,-23,23):
    for y in (-5.5,5.5): lathe([(1.5,0 if abs(x)>20 else 15),(1.4,22.5),(1.9,23),(1.3,25),(.05,27.4)],BAS,x,y,10,G)
flood(G,[(-26,-38,1),(0,-42,1),(26,-38,1)],(0,0,12),1.3e5,'#ffb45a',90); flood(G,[(0,14,1)],(0,0,14),3e4,'#ff8a3a',150)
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
# ---------- the rest ----------
t=Town((*T(-215,-120),84*U),(*T(-105,-92),34*U),(*T(-370,-60),66*U),(*T(-55,-165),40*U)); tst=clear((*T(-55,-165),44*U),(*T(-215,-120),100*U),(*T(-370,-60),70*U)); inb=lambda x,y,r:tst(x,y,r) and (lambda q:not(abs(q.y)<30+r and q.x<0))(B.inverted()@Vector((x,y,0)))
t.fill(land_,1300,lambda x,y:(rng.uniform(16,46)+(rng.uniform(20,170) if y>60 and rng.random()<.35 else 0))*U,(18,32),9,inb,cool=.15); t.fill(far,200,lambda x,y:rng.uniform(20,90)*U,(16,28),0,cool=.2); t.trees(land_,420,(8,14),test=inb)
for i in range(16): dot((*T(-160+i*14,-212+abs(i-8)*1.2),4+5*U),1.2,'#ffc070')
def dhow(x,y,d): yacht(x,y,d,1,'#e8dcc0')
[dhow(*p) for p in ((60,-320,14),(-120,-330,-10),(200,-250,30),(-30,-400,6))]; ship(120,-190,20,34,'#a8322a','#ffe9c0'); ship(-230,-300,8,34,'#23466b','#ffe9c0'); ship(260,-130,14,28,'#1f5a44','#ffe9c0')
finish('mumbai',(-120,-640,70),(-60,-40,75),36)
