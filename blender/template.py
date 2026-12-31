"""Copy this file to <your city>.py. Preview it with: ./all.sh <your city> preview
Lengths are real metres. T(x, y) turns tray units into metres: the tray's rim is always at 520 units."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from more import *
U=start(700)                      # radius of the tray in metres: about 150 for one site, 800 for a downtown
# Land, in tray units. Whatever you leave out is water. The viewer looks from negative y.
city=ground([(-440,-120),(-200,-190),(80,-150),(300,-190),(460,-60),(420,250),(200,460),(-150,470),(-420,240)])
# ---------- a landmark: build it around its own origin, then place it with M ----------
X,Y=T(-60,0); M=xf(X,Y,4,math.radians(10))
box(0,0,0,40,40,120,lin('#8c867a'),M)                          # x, y, bottom, width, depth, height, colour
windows(0,0,0,40,40,120,M,.7,fh=9,cw=6,cool=.2)                # lit windows on all four sides
rloft(M,[(16,16,120),(8,8,150),(.5,.5,190)],lin('#d8c49c'))    # half width, half depth, height
dot((0,0,192),1.5,'#ff3322',M)                                 # a small light
flood(M,ring(70,6,4),(0,0,100),1.6e6,'#ffdf9e',60)             # floodlights around it
# ---------- the rest of the city: h(x, y) gives heights, and Town keeps clear of the circles you list ----------
t=Town((X,Y,60*U))
t.fill(city,500,lambda x,y:(rng.uniform(25,60)+80*max(0,1-math.hypot(x+60,y-80)/300))*1.2,lit=.5)
t.trees(city,200)
ship(120,-300,10); yacht(-160,-330,25)
finish('template',(-300,-620,210),(-40,0,90),45)               # your id, then the close-up: camera, target, lens
