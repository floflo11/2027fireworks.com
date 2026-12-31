import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(800)
isl=ground([(-540,-60),(-400,-140),(-220,-160),(-60,-175),(110,-165),(280,-150),(430,-110),(560,-20),(460,360),(100,560),(-300,480),(-540,200)])
kow=ground([(-470,-420),(-400,-350),(-300,-330),(-235,-370),(-260,-470),(-400,-520)])
for a in ((-180,270,230,120,420,6),(120,300,220,110,380,-6),(370,220,140,100,270,-14),(-420,210,120,100,260,16)): hill(*a[:5],'#33472f',a[5],3,1.05,1.6)
moon((-120,-200,480),(-140,260,140),3e6); moon((260,-200,420),(200,280,120),2.6e6)
for i in range(60):
    x=rng.uniform(-330,260); y=170+rng.uniform(-30,60); z=top(x,y)
    if z<40 or z>230: continue
    H_=xf(x*U,y*U,z-10,rng.uniform(-.2,.2)); h=rng.uniform(40,95); box(0,0,0,18,16,h,rng.choice(TOWER),H_); windows(0,0,0,18,16,h,H_,.7,fh=7,cw=6,cool=.05)
P=xf(*T(-180,268),top(-180,268)-15); box(0,0,0,46,20,14,lin('#9aa0aa'),P); rloft(P,[(16,14,14),(38,16,24),(38,16,30)],lin('#b8bec8')); windows(0,0,22,76,32,9,P,1.5,fh=6,cw=6,cool=0)
# ---------- Two IFC, 415 m ----------
AX,AY=T(-150,-85); A=xf(AX,AY,4,.1); f=lambda z:sq(29 if z<150 else 28 if z<270 else 26 if z<350 else 26-9*((z-350)/50)**2)
skin(A,f,0,398,44,lin('#8e99ab'),.6,.6,gap=(.1,.26))
for a in range(4):
    R=A@Matrix.Rotation(a*math.pi/2,4,'Z')
    for k in range(-4,5): beam((k*3.8,-f(398)[0][0]*-1-.0,392),(k*3.3,-15.5,415),1.3,lin('#eef4ff'),R,b=K)
flood(A,ring(110,300,4,0),(0,0,395),1.6e6,'#e6f0ff',45)
# ---------- Bank of China Tower, 367 m: four triangular shafts ----------
BX,BY=T(75,-70); B=xf(BX,BY,4,math.radians(24)); a=26; GL=lin('#66788f'); EDGE=lin('#f4f8ff')
co=[(-a,-a),(a,-a),(a,a),(-a,a)]
for i,h in enumerate((150,232,315,190)):
    p,q=co[i],co[(i+1)%4]; tri=[p,q,(0,0)]; loft(B,[[(x,y,0) for x,y in tri],[(p[0],p[1],h-26),(q[0],q[1],h-26),(0,0,h+(26 if h<300 else 0))]],GL)
    n=Vector((p[0]+q[0],p[1]+q[1],0)).normalized()*.5; R=[Vector((*p,0)),Vector((*q,0))]
    for r in range(int((h-30)/7)):
        for c in range(8):
            if rng.random()<.5: u0,u1=(c+.15)/8,(c+.85)/8; z=r*7+2; e=lambda u,z:tuple(R[0]*(1-u)+R[1]*u+n+Vector((0,0,z))); W.add(ap(B,[e(u0,z),e(u1,z),e(u1,z+4),e(u0,z+4)]),[(0,1,2,3)],pick(.6))
    z=0
    while z+52<=h: P0=lambda c,z:(c[0]*1.02,c[1]*1.02,z); beam(P0(p,z),P0(q,z+52),1.7,EDGE,B,b=K); beam(P0(q,z),P0(p,z+52),1.7,EDGE,B,b=K); beam(P0(p,z),P0(q,z),1.4,EDGE,B,b=K); z+=52
    beam((p[0],p[1],0),(p[0],p[1],h-26),1.7,EDGE,B,b=K); beam((q[0],q[1],0),(q[0],q[1],h-26),1.7,EDGE,B,b=K)
HB=(150,232,315,190)
for i,h in enumerate(HB):      # the inner faces that rise above the shaft next door
    for c,nb in ((co[i],HB[i-1]),(co[(i+1)%4],HB[(i+1)%4])):
        if nb>=h: continue
        e=lambda u,z,k=1.02:(c[0]*(1-u)*k,c[1]*(1-u)*k,z); sgn=Vector((-c[1],c[0],0)).normalized()*(.6 if c is co[i] else -.6)*-1
        for r in range(int(nb/7)+1,int((h-28)/7)):
            for q in range(5):
                if rng.random()<.5: u0,u1=(q+.15)/5,(q+.85)/5; z=r*7+2; p=[Vector(e(u,zz,1))+sgn for u,zz in ((u0,z),(u1,z),(u1,z+4),(u0,z+4))]; W.add(ap(B,p+p[::-1]),[(0,1,2,3),(4,5,6,7)],pick(.6))
        z=nb-nb%52
        while z+52<=h: beam(e(0,z),e(1,z+52),1.6,EDGE,B,b=K); beam(e(1,z),e(0,z+52),1.6,EDGE,B,b=K); z+=52
        beam(e(0,h-26),e(1,h+(26 if h<300 else 0)),1.6,EDGE,B,b=K)
beam((0,0,232),(0,0,315),1.7,EDGE,B,b=K)
for s in (-1,1): beam((s*5,8,312),(s*5,8,367),1.6,EDGE,B,b=K)
# ---------- Central Plaza, 374 m, and The Center ----------
CX,CY=T(235,-40); C=xf(CX,CY,4,.4); tri=lambda k:[(k*math.cos(2*math.pi*i/18)*(1+.12*math.cos(3*2*math.pi*i/18)),k*math.sin(2*math.pi*i/18)*(1+.12*math.cos(3*2*math.pi*i/18))) for i in range(18)]
skin(C,lambda z:tri(27),0,272,30,lin('#9a8f7a'),.6,.1,gap=(.12,.26)); loft(C,[[(x,y,272) for x,y in tri(27)],[(x,y,309) for x,y in tri(4)]],lin('#d8b45a')); beam((0,0,305),(0,0,374),1.8,lin('#e8e4d4'),C); [dot((0,-3,310+k*12),1.4,c,C) for k,c in enumerate(('#ff5fa8','#ff8a2a','#ffd24a','#4dff88','#3f8cff'))]; flood(C,ring(90,230,3),(0,0,290),9e5,'#ffd070',60)
DX,DY=T(-265,-70); D=xf(DX,DY,4,.2); skin(D,lambda z:sq(22),0,292,34,lin('#5b6478'),.3,.6); [beam((-22.6,-22.8,z),(22.6,-22.8,z),1.6,tuple(.7*v for v in lin(('#ff5fa8','#b061ff','#3f8cff')[z//14%3])),D,b=K) for z in range(8,290,14)]; beam((0,0,292),(0,0,346),1.6,lin('#dfe4ee'),D)
# ---------- ICC, 484 m, across the water on the left; the clock tower ----------
ck=xf(*T(-300,-372),4,0,2.0); box(0,0,0,9,9,34,lin('#b0563c'),ck); box(0,0,34,10,10,2,lin('#e8dcc4'),ck); lathe([(3.4,36),(3.4,42),(2.6,44),(.1,48)],lin('#e8dcc4'),n=8,M=ck); flood(ck,[(0,-40,2),(-30,-20,2)],(0,0,22),1.6e5,'#ffc88a',80)
for a in range(4): lathe([(.01,0),(2.6,.01)],lin('#fff2cf'),n=14,M=ck@Matrix.Rotation(a*math.pi/2,4,'Z')@Matrix.Translation((0,-4.7,28))@Matrix.Rotation(math.pi/2,4,'X'),b=K)
# ---------- the rest ----------
t=Town((AX,AY,44*U*.9),(BX,BY,40*U*.9),(CX,CY,38*U*.9),(DX,DY,32*U*.9),(*T(-300,-372),26*U)); tst=clear((AX,AY,32*U),(BX,BY,34*U),(CX,CY,30*U)); ok=lambda x,y,r:tst(x,y,r) and y/U<120
t.fill(isl,2300,lambda x,y:(rng.uniform(34,85)+rng.uniform(0,95)*max(0,1-abs(y+20)/130)*(y>-90))*U,(14,25),6,ok,lit=.62,cool=.35); t.fill(kow,120,lambda x,y:rng.uniform(16,36)*U,(16,26),10,clear((*T(-300,-372),24*U)))
# ---------- the junk with red sails, and Star Ferries ----------
def junk(x,y,deg,s):
    M=xf(x*U,y*U,0,math.radians(deg),U*s); prism([(-20,-4.5),(12,-4.5),(20,0),(12,4.5),(-20,4.5)],-1,4,lin('#5a3420'),M); box(-14,0,4,11,8.4,4,lin('#6b4028'),M); windows(-14,0,3,11,8.4,6,M,1.6,fh=4,cw=3,cool=0)
    for mx,h,w in ((9,24,11),(-1,32,16),(-13,22,10)):
        beam((mx,0,3),(mx,0,h+4),.7,lin('#5a3420'),M); q=[(mx-w*.62,.3,8),(mx+w*.38,.3,7),(mx+w*.46,.3,h*.8),(mx-w*.1,.3,h+2),(mx-w*.66,.3,h*.72)]; L.add(ap(M,q),[(0,1,2,3,4),(4,3,2,1,0)],lin('#c8281e')); [beam((mx-w*.62,0,8+k*(h-8)/5),(mx+w*.42,0,7.5+k*(h-8)/5),.45,lin('#7a1812'),M) for k in range(1,5)]
    for v in (-1,1): lamp('SPOT',M@Vector((4,v*46,7)),M@Vector((-1,0,18)),2.2e5*U*U,'#ff9a70',4,70)
    [bulb((-18+i*5,-4.8,5),.7,lin('#ffcf80'),M) for i in range(8)]
junk(70,-330,10,1.5); junk(-110,-270,-8,1.0); ship(230,-280,8,42,'#1f5a44','#ffffff'); ship(-60,-420,172,42,'#1f5a44','#ffffff'); ship(330,-230,20,34)
finish('hongkong',(60,-780,120),(-10,0,170),37)
