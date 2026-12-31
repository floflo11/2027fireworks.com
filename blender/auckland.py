import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(520)
city=ground([(-150,-215),(-20,-235),(110,-230),(210,-190),(330,-170),(470,-120),(560,60),(420,420),(60,560),(-60,300),(-120,120),(-175,-40),(-190,-140)])
north=ground([(-560,40),(-440,10),(-395,80),(-400,190),(-300,260),(-240,400),(-330,560),(-560,360)],top='#33432f')
hill(-130,390,250,95,85,'#3a4a34',0,3,1.35,.5); hill(330,330,90,60,60,'#3f5238'); moon((-300,-60,330),(-120,400,60),1.6e6)
C=lin('#c9c4ba')
# ---------- Sky Tower, 328 m ----------
X,Y=T(70,-95); M=xf(X,Y,4)
lathe([(8,0),(6.2,60),(6,195)],C,n=20,M=M)
for i in range(8): a=math.pi*i/4+.39; beam((19*math.cos(a),19*math.sin(a),0),(6*math.cos(a),6*math.sin(a),34),3,C,M)
lathe([(6,178),(12,186),(16,190),(16.5,196),(15.5,205),(15.5,214),(13,220),(9,226),(6.5,232)],lin('#b9bcc6'),n=32,M=M)
for z,r,c in ((191,16.9,'#8fd0ff'),(198,16.6,'#ff5fa8'),(207,15.9,'#ffd9a0'),(212,15.9,'#ffd9a0'),(222,12.4,'#b061ff')): lathe([(r,z),(r,z+2.6)],lin(c),n=32,M=M,b=K)
lathe([(5,232),(4.4,264),(2.6,268),(2,296),(1,300),(.6,328)],lin('#dedbe4'),n=12,M=M)
for z in range(236,322,7): dot((0,-5.4 if z<266 else -2.8,z),1.1,'#ff5fa8' if z//7%2 else '#8f7bff',M)
dot((0,0,331),2,'#ff3322',M); flood(M,ring(80,4,5),(0,0,120),1.7e6,'#c58bff',60); flood(M,ring(70,150,4),(0,0,215),9e5,'#ffd0e8',60)
# ---------- Harbour Bridge: 243 m main span, 1020 m in all ----------
B=xf(*T(-300,60),0,math.radians(12)); S=lin('#8d99a6'); hw=9
arch=lambda x:43+22*max(0,1-(x/122)**2)**.8 if abs(x)<122 else 43+10*max(0,1-abs(abs(x)-122)/60)
xs=[-190+i*13.6 for i in range(29)]
for a,b in zip(xs,xs[1:]):
    for v in (-hw,hw): beam((a,v,arch(a)),(b,v,arch(b)),2.6,S,B); beam((a,v,arch(a)),(b,v,43),1.4,S,B); beam((b,v,arch(b)),(b,v,43),1.2,S,B); dot((a,v,arch(a)+2.5),1,'#7fd4ff' if int(a)%2 else '#ffffff',B)
deck(B,-300,330,26,43,S)
for x in (-122,122,-200,200,-270,270): box(x,0,-4,10,24,44,lin('#9b958a'),B)
flood(B,[(0,-150,8),(-140,-140,8),(140,-140,8),(0,140,8)],(0,0,55),5e5,'#9fd4ff',95)
# ---------- the rest, and a harbour full of sails ----------
t=Town((X,Y,30*U)); t.fill(city,1500,lambda x,y:(14+rng.uniform(0,18)+rng.uniform(30,110)*math.exp(-((x-110)**2+(y-20)**2)/125**2))*U,(18,34),8,clear((X,Y,34*U)),cool=.4); t.fill(north,350,lambda x,y:rng.uniform(8,16)*U,(12,20),20,lit=.4,cool=.05)
t.trees(city,420,(8,14)); t.trees(north,420,(8,14))
for x,y,d,s in ((-60,-330,20,1.2),(40,-380,-14,1.1),(160,-330,30,1),(-180,-300,10,1.1),(-260,-190,25,1),(-330,-90,-20,.9),(280,-280,12,1.1),(-120,-410,-8,1.2),(-240,-60,40,.8),(100,-300,8,.8)): yacht(x,y,d,s)
ship(-30,-275,4,40,'#23466b','#ffffff'); ship(-380,-200,30,34)
finish('auckland',(-120,-760,120),(20,0,130),38)
