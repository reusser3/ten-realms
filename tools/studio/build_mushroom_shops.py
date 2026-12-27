"""The six new shops of the Mushroom forest, at three levels: fish market, butcher shop, bakery, port, garden, decor shop"""
from shop_goods import *
import sys
from build_mushroom import N as N0,stalk,shroom,glows,roots,hood,ringdeck,vine,house,awning
N={**N0,'CapF':'#3a8fd0','CapM':'#8a2f3f','CapB':'#c98544','CapP':'#f2b632','CapG':'#79ad3a','CapD':'#e2719a','Fish':'#4f9fd6','Fish2':'#f08a5a','Fish3':'#8f7fd0','Belly':'#f4ead6','Ice':'#cfeaf2','Meat':'#c9474a','Roast':'#a8582c','Fat':'#f6d8c4','Bone':'#fbf3e2','Sausage':'#a4452f','Crust':'#d28f45','Crumb':'#f6dfae','Pink':'#f08fb0','Sack':'#dcc79c','Brick':'#b8664a','Pot':'#c96a42','Soil':'#4a3426','Tin':'#8fa3ad','Glass':'#bfe6dc','Night':'#2c3566','Water':'#3fa8b8','Stripe':'#e2483a','Navy':'#2c4a7c','Sail':'#f7efdd'}
ang=lambda x,z,a,y,q:(x+S(a)*q,y,z+C(a)*q)
def cap(b,c,R,H,sl,n=10,seed=3,spot=.15,lean=(0,1,0)):mcap(b,c,R,H,sl,'Spots','Gills',n,seed,spot,lean)
def wins(b,x,z,r,y,A,s=.042):[pane(b,ang(x,z,a,y,r),(S(a),0,C(a)),s) for a in A]
def tower(b,x,z,y,r,h,R,H,sl,A=(-.8,0,.8),seed=5,s=.03):   # an upper room with windows and its own cap
    turn(b,'Stem',(x,y,z),[(-.07,r*1.14),(h*.4,r),(h,r*1.08)],.0076,.003);wins(b,x,z,r*1.02,y+h*.50,A,s);cap(b,(x,y+h+.01,z),R,H,sl,8,seed,.16)
def awn(b,w,d,y0,y1,c1,c2,n=7,z=0):   # a clean striped cloth roof: from y0 at the back down to y1 at the front, with a scalloped edge
    f=lambda u,t:V(u*w,y0+(y1-y0)*t+.016*S(t*PI)-.007*C(u*PI*n)**2*t,z-d/2+d*t)
    for i in range(n):
        A=np.linspace(-.5+i/n,-.5+(i+1)/n,5);P=np.array([[f(u,t) for u in A] for t in np.linspace(0,1,6)]);sl=(c1,c2)[i%2];surf(b,sl,P,lambda p:p*0+V(0,1,.3));surf(b,sl,P-V(0,.010,0),lambda p:p*0-V(0,1,.3));m=f((A[0]+A[-1])/2,1);egg(b,sl,m-V(0,.004,-.002),(w/n/2,0,0),(0,.030,0),(0,0,.007),12,7)
    cyl(b,'Trim',(-w/2,y0,z-d/2),(w/2,y0,z-d/2),.008,6)
def stall(b,c,w,d,c1,c2='Cloth2',r=0,y=.35):
    q=Bag();[post(q,(a*w*.46,0,e*d*.42),(y-.012 if e<0 else y-.082),.012) for a in(-1,1) for e in(-1,1)];awn(q,w*1.10,d*1.12,y+.012,y-.070,c1,c2);block(q,(0,.072,d*.20),(w*.46,.072,d*.16),'Wood',8);block(q,(0,.150,d*.20),(w*.50,.011,d*.22),'Trim',8);move(b,q,c,r)
def signpost(b,c,h=.34,arm=.15,g=1):   # a post with an arm; gives the spot where the sign hangs
    x,y,z=c;post(b,(x,0,z),h,.015,'Wood','Gold');rod(b,'Wood',[V(x,h-.03,z),V(x+g*arm,h-.03,z)],.010,.0056);[cyl(b,'Rope',(x+g*q,h-.035,z),(x+g*q,h-.075,z),.0035,5) for q in(arm*.32,arm*.88)];return V(x+g*arm*.60,h-.075,z)
def fence(b,P,h=.07,sl='Spots'):   # a low picket fence along the points
    P=smooth([V(*p) for p in P],len(P)*7);[cyl(b,sl,a+V(0,y,0),c+V(0,y,0),.0055,5) for a,c in zip(P[:-1],P[1:]) for y in(h*.35,h*.72)];[cyl(b,sl,p-V(0,.01,0),p+V(0,h*(1+.12*(i%2)),0),.009,6,.005) for i,p in enumerate(P[::2])]
# ---------- fish market: blue caps, ice, a net, and at level 3 a tower of glowing water with fish swimming round it
def market(l):
    b=Bag();r,h=[.195,.225,.245][l-1],[.34,.42,.48][l-1];x,z=-.12,-.20;R,H=[.36,.42,.46][l-1],[.24,.28,.30][l-1];house(b,x,z,r,h,R,H,'CapF',6+l);hood(b,(x,.335,z+r*1.14),.115,'Cap3')
    fish(b,(x+.02,h+H+.095,z),(1,.12,.45),.115+.012*l,'Fish2');cyl(b,'Gold',(x,h+H-.03,z),(x,h+H+.06,z),.011,8)   # the fish on the roof shows the wind
    w=.40 if l==1 else .44;stall(b,(.30,0,.20),w,.26,'CapF');icebox(b,(.205,.161,.262),.080,.055,.045,s=.046);icebox(b,(.395,.161,.262),.080,.055,.045,('Fish2','Fish3'),s=.046)
    pebbles(b,[(-.12,.16,.052),(-.05,.29,.048),(-.12,.42,.044),(-.03,.55,.040)]);glows(b,[(-.52,-.26,1.,'Teal'),(-.46,-.37,.8,'Violet'),(.52,-.02,.9,'Teal')])
    kx,kz=(-.42,.10) if l<3 else (-.30,.40);keg(b,(kx,.062,kz),.055,.062);[fish(b,(kx+C(a)*.018,.155,kz+S(a)*.018),(C(a)*.3,1,S(a)*.3),.040,('Fish','Fish3','Fish2')[i],up=(S(a),0,-C(a))) for i,a in enumerate((0,2.1,4.2))];crab(b,(-.30,0,.30) if l<3 else (-.18,0,.52),.042,'Red',.5)
    if l==1:   # one rack to dry fish
        [cyl(b,'Wood',(-.60+.0,0,.12+q),(-.60,.26,.18),.010,6) for q in(-.02,.16)];[cyl(b,'Wood',(-.36,0,.42+q),(-.36,.26,.48),.010,6) for q in(-.06,.10)];hangfish(b,(-.60,.25,.18),(-.36,.25,.48),4,.040)
    if l>1:   # a kitchen under its own cap, where the fish is cooked
        fx,fz=.36,-.24;[post(b,(fx+a*.15,0,fz+c*.13),.36,.016,'Stem') for a in(-1,1) for c in(-1,1)];cap(b,(fx,.375,fz),.25,.155,'Cap3',8,3,.16);oven(b,(fx,0,fz-.02),.82,.35,.0);lathe(b,('Stone2',),(fx+.03,.46,fz-.05),[(0,.044),(.13,.036),(.132,.048),(.16,.048),(.16,.03)],12);puffs(b,'Steam',[(fx+.03,.66,fz-.05,.036),(fx,.73,fz-.04,.048),(fx-.05,.80,fz-.05,.058)],.02,.0080)
        S1=signpost(b,(.02,0,.50),.36,.17,1) if 0 else None;(hangfish(b,(-.60,.30,.02),(-.36,.27,.42),5,.040),post(b,(-.60,0,.02),.31,.014),post(b,(-.36,0,.42),.28,.014)) if l==2 else None;wins(b,x,z,r*1.0,.24,(-1.75,),.040)
        board(b,(-.02,.115,.40),.070,(.15,.18,1),'Fish',True)
    if l>2:
        y=h+H*.80;tx,tz=-.45,.02   # the water tower: a big glass jar with glowing water
        lathe(b,('Stone2',),(tx,0,tz),[(-.02,.155),(.07,.150),(.08,.165),(.10,.165),(.10,.12)],22);lathe(b,('Teal',),(tx,.10,tz),[(0,.125),(.30,.140),(.60,.125),(.60,0)],24);[cyl(b,'Brass',(tx+C(a)*.142,.09,tz+S(a)*.142),(tx+C(a)*.130,.71,tz+S(a)*.130),.010,6) for a in np.arange(6)*1.047+.3];[ring(b,'Brass',(tx,yy,tz),q,.011) for yy,q in((.12,.135),(.38,.146),(.695,.134))]
        for i in range(7):a=i*.9+.4;q=.150;fish(b,(tx+C(a)*q,.19+.075*i,tz+S(a)*q),(-S(a),.15,C(a)),.050,('Fish2','CapF','Gold')[i%3],up=(0,1,0))
        cap(b,(tx,.72,tz),.225,.150,'Cap2',8,9,.16);b.L=[(v+V(.045,0,0) if 0 else v,*q) for v,*q in b.L]
        lights(b,(-.58,.36,.02) if 0 else (.10,.40,.02),(.53,.34,.33),('Glow','Teal','Violet'),.05,5);post(b,(.545,0,.345),.34,.012,'Wood','Gold');icebox(b,(.56,0,.10),.055,.060,.05,('Fish3',),2,.038,.3);keg(b,(.10,.055,.36),.045,.055)
    return b
# ---------- butcher shop: a fat old trunk with shelf mushrooms, a smokehouse and a roasting fire
def shelfcap(b,x,z,r,a,y,s,sl='CapM'):   # a half cap that grows out of the wall
    d=V(S(a),0,C(a));c=V(x,y,z)+d*r*.92;b.add(lambda p:np.maximum(np.sqrt((np.linalg.norm((p-c)*V(1,0,1),axis=-1)/s)**2+(np.maximum(p[...,1]-y,0)/(s*.42))**2+(np.minimum(p[...,1]-y,0)/(s*.13))**2+1e-9)*s-s,-((p-c)@d)-.02)*.6,c-V(s,s*.3,s)*1.1,c+V(s,s*.5,s)*1.1,sl,.0076,None,.28);b.add(lambda p:np.maximum(np.maximum(np.linalg.norm((p-c)*V(1,0,1),axis=-1)-s*.93,abs(p[...,1]-y+s*.09)-s*.05),-((p-c)@d)-.02),c-V(s,s*.3,s)*1.1,c+V(s,s*.3,s)*1.1,'Gills',.0076,None,.28);[egg(b,'Spots',c+d*s*.55*C(q)+np.cross(V(0,1,0),d)*s*.60*S(q)+V(0,s*(.30 if q else .27),0),V(0,.008,0)+d*.004,d*s*.12,np.cross(V(0,1,0),d)*s*.13,8,4) for q in(-.9,.1,1.0)]
def butcher(l):
    b=Bag();r,h=[.24,.265,.285][l-1],[.36,.44,.50][l-1];x,z=.06,-.20
    b.add(lambda p:(lambda y,q,a:np.maximum((q-np.interp(y,[-.02,.05,.2,h*.8,h],[r*1.26,r*1.13,r*1.02,r*.94,r*1.02])-.007*S(a*13+3*S(y*9)))*.85,np.maximum(-.02-y,y-h)))(p[...,1],np.hypot(p[...,0]-x,p[...,2]-z),np.arctan2(p[...,2]-z,p[...,0]-x)),(x-r*1.35,-.03,z-r*1.35),(x+r*1.35,h+.01,z+r*1.35),'Bark',.0080,None,.3)   # rough bark in place of a smooth stem
    R,H=[.37,.41,.44][l-1],[.17,.19,.21][l-1];cap(b,(x,h+.01,z),R,H,'CapM',11,4,.15);door(b,(x,.012,z+r*1.06),.155,.235);shelfcap(b,x,z,r,0,.315,.155,'Cap')
    wins(b,x,z,r*1.0,.225,(-1.0,1.0),.044)
    y=.285;A=(x-.33,y,z+r+.14);B2=(x-.33+.0,y,z+r-.18)
    # the meat rail beside the door
    X0,X1,Z=-.52,-.20,.16;[post(b,(q,0,Z),.30,.014) for q in(X0,X1)];hangmeat(b,(X0-.02,.285,Z),(X1+.02,.285,Z),5,.038);stump(b,(.42,0,.30),.070,.10);cleaver(b,(.425,.150,.305),.062,(.2,.1,1),-1.15);steak(b,(.395,.104,.345),.036,.5);pebbles(b,[(.06,.18,.05),(.01,.31,.048),(.08,.44,.044),(.0,.56,.04)]);glows(b,[(.52,-.22,.9,'Violet'),(-.40,-.32,1.,'Teal')])
    logs(b,(-.36,0,-.10) if l==1 else (.30,0,.52),2,.075,.026,(1,0,.3))
    if l==1:S1=signpost(b,(.52,0,.02),.36,.17,-1);ham(b,S1-V(0,.055,0),.048,(1,-.12,0.001))
    if l>1:   # the smokehouse
        X,Z2=-.36,-.20;turn(b,'Bark',(X,0,Z2),[(-.02,.150),(.05,.135),(.28,.115),(.40,.122)],.0076,.004);cap(b,(X,.41,Z2),.215,.125,'Cap3',7,8,.17);door(b,(X,.01,Z2+.128),.090,.165,sill=False);lathe(b,('Stone2',),(X-.03,.47,Z2-.03),[(0,.046),(.17,.038),(.172,.052),(.20,.052),(.20,.03)],12);puffs(b,'Steam',[(X-.03,.72,Z2-.03,.040),(X-.07,.80,Z2-.02,.054),(X-.02,.88,Z2-.03,.062)],.03,.0086)
        shelfcap(b,X,Z2,.115,.0,.245,.080,'CapM');shelfcap(b,x,z,r,1.75,.20,.105);shelfcap(b,x,z,r,1.55,.33,.080,'Cap3');grill(b,(.44,0,.05),.95);board(b,(-.13,.115,.42),.070,(-.1,.18,1),'Meat',True);keg(b,(-.56,.055,-.02),.045,.055)
    if l>2:   # an upper room with a big cleaver over the door, a balcony of shelf caps and a roasting fire
        tower(b,x-.03,z-.02,h+H*.86,.115,.155,.205,.140,'Cap',(-.7,0,.7),5,.032)
        cleaver(b,(x+.265,h+H*.98,z+.10),.185,(-.45,.1,1),-1.05)
        shelfcap(b,x,z,r,-.62,h-.075,.100,'Cap3');shelfcap(b,x,z,r,.62,h-.075,.100,'Cap3');spit(b,(-.36,0,.45),1.02);lights(b,(-.52,.33,.16),(x-.20,h-.05,.10),('Glow','Red','Gold'),.03,4);[lamp(b,(x+q*.150,.235,z+r*1.12),.72,.03) for q in(-1,1)]
    return b
# ---------- bakery: a round puffball with a crusty roof, a brick oven, and at level 3 a windmill
def crustcap(b,c,R,H,k=1):   # a cap that looks like a scored loaf, dusted with flour
    c=V(*c);cap(b,c,R,H,'CapB',0,1);dy=lambda u:np.sqrt(max(0,1-u*u))
    for i in range(-1,2):   # three cuts in the crust
        P=[]
        for t in np.linspace(-.62,.62,9):u,v=t*.70+.0,i*.42+t*.34;q=min(.97,np.hypot(u,v));P.append(c+V(u*R,H*dy(q)*1.005,v*R))
        rod(b,'Crumb',P,[.006+.017*k*np.sin(PI*j/8)**.7*R/.4 for j in range(9)],.0062)
    rn=np.random.RandomState(3)
    for i in range(12):a,q=rn.rand()*2*PI,.45+.45*rn.rand();n=V(C(a)*q/R,dy(q)/H,S(a)*q/R);n/=np.linalg.norm(n);o=c+V(C(a)*q*R,dy(q)*H,S(a)*q*R);d,u,s=frame(n,(.3,.1,1));egg(b,'White',o,n*.004,u*R*.035,s*R*.03,7,4)
def bakery(l):
    b=Bag();r=[.235,.265,.285][l-1];x,z=-.10,-.18;hh=[.33,.38,.41][l-1]
    turn(b,'Stem',(x,0,z),[(-.02,r*.92),(hh*.15,r*1.06),(hh*.42,r*1.12),(hh*.75,r*1.02),(hh,r*.82)],.0086,.004);R,H=[.345,.385,.41][l-1],[.215,.235,.25][l-1];crustcap(b,(x,hh+.01,z),R,H);door(b,(x,.012,z+r*1.10),.155,.235);wins(b,x,z,r*1.10,.215,(-.95,.95),.046)
    # window sill with bread that cools
    for g in(-1,1):a=g*.95;p=V(*ang(x,z,a,.145,r*1.20));bun(b,p,.022);bun(b,p+V(C(a)*.038,0,-S(a)*.038),.020,'Crumb') if 0 else bun(b,p+V(C(a)*.040,0,-S(a)*.040),.020);d=V(C(a),0,-S(a));panel(b,'Trim',p-d*.07+V(S(a),0,C(a))*-.03+V(0,-.004,0),p-d*.07+V(S(a),0,C(a))*.03+V(0,-.004,0),d*.14,.012)
    ox,oz=.36,-.12;oven(b,(ox,0,oz),1.0 if l<3 else 1.05,.25,.30);puffs(b,'Steam',[(ox,.60,oz-.03,.036),(ox-.03,.67,oz-.02,.048),(ox+.02,.745,oz-.03,.056)],.02,.0080)
    sack(b,(-.44,0,.06),.062);sack(b,(-.52,0,.17),.054,top='White');wheat(b,(.16,0,.10) if l==1 else (.17,0,.06),.17);pebbles(b,[(-.10,.24,.05),(-.04,.36,.046),(-.11,.48,.042)]);glows(b,[(-.52,-.22,.9,'Teal'),(-.46,-.34,.8,'Violet')])
    if l==1:S1=signpost(b,(-.36,0,.40),.36,.18,1);pretzel(b,S1-V(0,.060,0),.070);tabl(b,.30,.32,.15,.075,.115);loaf(b,(.21,.129,.32),.042,1.1);loaf(b,(.31,.129,.32),.042,1.1);basket(b,(.405,.129,.32),.038,.035)
    if l>1:
        stall(b,(.31,0,.24),.44,.26,'CapB','Cloth2');loaf(b,(.18,.168,.315),.038,1.1);loaf(b,(.25,.168,.315),.038,1.1);cake(b,(.335,.168,.31),.036,2);basket(b,(.43,.168,.315),.036,.034);basket(b,(.055,0,.40),.045,.055,'long') if 0 else basket(b,(.03,0,.36),.045,.055,'long')
        pretzel(b,(x,hh+.045,z+R+.035),.095,(0,.25,1));tower(b,x,z,hh+H*.88,.110,.145,.195,.130,'Cap3',(-.8,0,.8),4,.032) if l==2 else None;board(b,(-.40,.115,.36),.070,(-.2,.18,1),'Crust',True)
    if l>2:   # the windmill stands on the roof of the bakery
        y=hh+H*.70;turn(b,'Stem',(x,y,z),[(-.08,.150),(.06,.128),(.30,.100),(.32,.108)],.0080,.003);ringdeck2(b,x,z,y+.055,.125,.060);wins(b,x,z,.118,y+.125,(-1.1,1.1),.028);crustcap(b,(x,y+.33,z),.165,.140,.8)
        o=V(x,y+.285,z+.155);cyl(b,'Wood',o-V(0,0,.09),o+V(0,0,.02),.018,9);egg(b,'Gold',o+V(0,0,.025),(0,0,.016),(.026,0,0),(0,.026,0),12,6)
        for i in range(4):
            a=.5+i*PI/2;d=V(C(a),S(a),0);s=V(-S(a),C(a),0);L=.285;cyl(b,'Wood',o+d*.015,o+d*L,.0085,6);panel(b,'Sail',o+d*.075+s*.006+V(0,0,.004),o+d*L*.97+s*.006+V(0,0,.004),s*.075+V(0,0,-.018),.007);[cyl(b,'Wood',o+d*q+s*.0+V(0,0,.010),o+d*q+s*.085+V(0,0,-.010),.0045,5) for q in(.08,.145,.21,.275)]
        lights(b,(.085,.34,.36),(-.30,.34,.36),('Glow','Gold','Pink'),.05,5) if 0 else None;[lamp(b,(x+q*.150,.235,z+r*1.17),.72,.03) for q in(-1,1)];wheat(b,(-.60,0,.02),.15)
    return b
def ringdeck2(b,x,z,y,r,w):   # a round balcony around x, z
    q=Bag();lathe(q,('Wood',),(0,0,0),[(y-.012,r*.8),(y-.012,r+w),(y+.010,r+w),(y+.010,r*.8)],26);R=r+w*.9;ring(q,'Trim',(0,y+.070,0),R,.0075,k=22);[cyl(q,'Trim',(C(a)*R,y,S(a)*R),(C(a)*R,y+.072,S(a)*R),.0065,5) for a in np.arange(14)*2*PI/14];[cyl(q,'Trim',(C(a)*r*.95,y-.075,S(a)*r*.95),(C(a)*(r+w*.8),y-.010,S(a)*(r+w*.8)),.010,6) for a in np.arange(7)*2*PI/7];move(b,q,(x,0,z))
# ---------- port: stands on the dock over the water (y 0 is the top of the dock). A lighthouse at level 3
def pier(b,x0,x1,z0,z1,n=None):   # planks on poles
    n=n or int(round((z1-z0)/.078));[slab(b,('Wood','Dock')[(i*3)%5<2],(x0+.012*S(i*7),-.030,z0+(z1-z0)*i/n+.003),(x1+.012*S(i*5+1),0,z0+(z1-z0)*(i+1)/n-.003)) for i in range(n)];[slab(b,'Trim',(q-.014,-.055,z0),(q+.014,-.030,z1)) for q in(x0+.05,x1-.05)]
    for q in(x0+.02,x1-.02):
        for w in(z0+.03,(z0+z1)/2,z1-.03):cyl(b,'Bark',(q,-.20,w),(q,.045,w),.021,9);egg(b,'CapP',(q,.048,w),(0,.020,0),(.029,0,0),(0,0,.029),10,6)
def minis(b,c,k,s,sl='Sail',hull='Wood',r=0):   # a little model ship
    q=Bag();egg(q,hull,(0,.30,0),(.9,0,0),(0,.34,0),(0,0,.34),14,8);egg(q,'Cut',(0,.42,0),(.78,0,0),(0,.26,0),(0,0,.27),12,7);cyl(q,'Trim',(0,.4,0),(0,1.55,0),.04,6);A=np.linspace(-.5,.5,5);P=np.array([[V(u*(1.05-.35*t)+.05,.72+.72*t,.10+.16*C(u*2.6)*S(t*PI*.9+.2)) for u in A] for t in np.linspace(0,1,5)]);surf(q,sl,P,lambda p:p*0+V(0,0,1));surf(q,sl,P-V(0,0,.012),lambda p:p*0-V(0,0,1));cap2=('Cap','Cap4','Cap2','CapP')[k%4];egg(q,cap2,(0,1.60,0),(0,.13,0),(.22,0,0),(0,0,.22),10,6);cyl(q,'Trim',(-.85,.36,0),(-1.25,.56,0),.035,6);move(b,q,c,r,s)
def anchor(b,c,s=.12,n=(0,0,1),slot='Iron'):
    c=V(*c);z,y,x=frame(n);cyl(b,slot,c+y*s*.75,c-y*s*.80,s*.09,7);ring(b,slot,c+y*s*.92,s*.17,s*.055,n,12);cyl(b,slot,c+y*s*.45-x*s*.38,c+y*s*.45+x*s*.38,s*.075,7);Q=[c+x*S(a)*s*.72-y*(C(a)*s*.72+s*.08) for a in np.linspace(-1.25,1.25,11)];[cyl(b,slot,p,q,s*.085,7) for p,q in zip(Q[:-1],Q[1:])];[egg(b,slot,Q[i],(x*g*.35+y)*s*.24,(x-y*g*.35)*s*.13,z*s*.07,8,5) for i,g in((0,-1),(10,1))]
def lifebuoy(b,c,r=.05,n=(0,0,1)):c=V(*c);z,y,x=frame(n);Q=[c+(x*C(a)+y*S(a))*r for a in np.linspace(0,2*PI,17)];[cyl(b,('Stripe','White')[(i//2)%2],p,q,r*.30,8) for i,(p,q) in enumerate(zip(Q[:-1],Q[1:]))]
def coil(b,c,r=.045,n=3):[ring(b,'Rope',V(*c)+V(0,.008+.013*i,0),r*(1-.10*i),.0085,k=14) for i in range(n)]
def port(l):
    b=Bag();x,z=-.12,-.24
    pier(b,-.57 if l>2 else -.50 if l>1 else -.44,.50 if l>1 else .40,-.52 if l>1 else -.46,.30);pier(b,-.17,.17,.30,.66,5)
    if l==1:   # a little stand with a cap, and a tiny hut behind it
        stalk(b,(x,0,z),.165,.34,.003,.0080);cap(b,(x,.35,z),.31,.205,'CapP',9,5,.16);door(b,(x,.006,z+.180),.130,.210,sill=False);cx,cz=.23,-.02;[post(b,(cx+a*.13,0,cz+c*.11),.30,.013,'Stem') for a in(-1,1) for c in(-1,1)];cap(b,(cx,.315,cz),.205,.105,'Cap',7,2,.17);block(b,(cx,.070,cz+.06),(.145,.070,.050),'Wood',8);block(b,(cx,.146,cz+.06),(.160,.010,.066),'Trim',8);minis(b,(cx-.07,.156,cz+.06),0,.050,r=.4);minis(b,(cx+.07,.156,cz+.06),1,.046,'Cap4',r=.4)
    else:   # the harbor house, with a boat hanging from a crane
        r,h=[.21,.225][l-2],[.44,.50][l-2];stalk(b,(x,0,z),r,h,.003,.0086);R,H=[.38,.41][l-2],[.245,.26][l-2];cap(b,(x,h+.01,z),R,H,'CapP',11,5,.15);door(b,(x,.006,z+r*1.09),.150,.240,sill=False);hood(b,(x,.345,z+r*1.14),.120,'Cap');wins(b,x,z,r,.225,(-1.0,1.0),.046)
        cx,cz=.31,.09;block(b,(cx,.070,cz),(.165,.070,.055),'Wood',8);block(b,(cx,.146,cz),(.182,.010,.072),'Trim',8);[minis(b,(cx-.11+.11*i,.156,cz),i,.050,('Sail','Cap4','Cloth')[i],r=.4) for i in range(3)];[post(b,(cx+a*.175,0,cz+c*.09),.30-.03*(c>0),.012) for a in(-1,1) for c in(-1,1)];q=Bag();f=lambda p:np.maximum(np.maximum(abs(p[...,1]-(.320-.22*p[...,2]-.010*C(p[...,0]*50)))-.009,abs(p[...,0])-.205),abs(p[...,2])-.125)*.8;q.add(f,(-.22,.26,-.14),(.22,.38,.14),'Navy',.0068,None,.3);q.add(lambda p:np.maximum(f(p)-.004,(abs(((p[...,0]/.126+.5)%1)-.5)-.25)*.126),(-.22,.26,-.14),(.22,.38,.14),'Cloth2',.0062,None,.3);move(b,q,(cx,0,cz))
        A=V(.44,0,-.36);cyl(b,'Wood',A,A+V(0,.52,0),.022,9,.017);E=A+V(.02,.56,.32);cyl(b,'Wood',A+V(0,.48,0),E,.014,8);cyl(b,'Wood',A+V(0,.30,0),A+V(.010,.52,.155),.011,7);cyl(b,'Rope',E,E-V(0,.10,0),.005,5);q=Bag();egg(q,'CapP',(0,0,0),(.13,0,0),(0,.045,0),(0,0,.052),14,8);egg(q,'Wood',(0,.012,0),(.115,0,0),(0,.040,0),(0,0,.042),12,7);[slab(q,'Trim',(w-.012,.040,-.045),(w+.012,.050,.045)) for w in(-.05,.04)];move(b,q,E-V(0,.165,0),PI/2-.1);[cyl(b,'Rope',E-V(0,.10,0),E+V(0,-.13,g*.09),.004,5) for g in(-1,1)]
        board(b,(-.42,.115,.14),.066,(-.15,.18,1),'',True);lifebuoy(b,ang(x,z,-.52,.27,r*1.05),.040,(S(-.52),0,C(-.52)))
    anchor(b,(-.36,.118,.20) if l==1 else (-.30,.118,.235),.105,(.2,.15,1));coil(b,(.11,0,.44));keg(b,(.33,.055,-.36) if l==1 else (-.42,.055,-.02),.045,.055);crate2(b,(-.10,0,.56) if l<3 else (-.10,0,.58),.040,('Red','Fruit'),.3);lifebuoy(b,(.0,.20,z+.175) if 0 else (x-.115,.235,z+.125),.036,(-.68,0,.73)) if l==1 else None
    for i,(q,w) in enumerate(((-.155,.645),(.155,.645))):post(b,(q,0,w),.20,.012,'Stem');shroom(b,q,w,.050,.02,'CapP',.19,3+i,(0,1,0),4);lamp(b,(q,.135,w+.03),.50,.02)
    if l>2:   # the lighthouse
        X,Z=-.43,-.24;k=6;P=[(-.03,.150),(.0,.145),(.24,.122),(.48,.104),(.72,.092),(.90,.086)]
        for i in range(k):y0,y1=.90*i/k,.90*(i+1)/k;R0=lambda y:np.interp(y,[q[0] for q in P],[q[1] for q in P]);lathe(b,(('White','Stripe')[i%2],),(X,0,Z),[(y0,R0(y0)),(y1,R0(y1))],26)
        ringdeck2(b,X,Z,.905,.080,.058);cyl(b,'Glow',(X,.91,Z),(X,1.045,Z),.064,16);[cyl(b,'Trim',(X+C(a)*.068,.91,Z+S(a)*.068),(X+C(a)*.068,1.05,Z+S(a)*.068),.0075,5) for a in np.arange(8)*PI/4];cap(b,(X,1.055,Z),.150,.110,'Cap',7,2,.18);cyl(b,'Gold',(X,1.14,Z),(X,1.21,Z),.007,6);egg(b,'Gold',(X,1.215,Z),(0,.016,0),(.016,0,0),(0,0,.016),9,6);wins(b,X,Z,.128,.18,(.3,),.030);wins(b,X,Z,.100,.54,(.5,),.028)
        F=[V(X,1.09,Z),V(.03,.88,-.10),V(E[0],E[1]+.03,E[2])];Q=[F[0]*(1-t)+F[2]*t-V(0,.10*4*t*(1-t),0) for t in np.linspace(0,1,14)];[cyl(b,'Rope',a,c,.004,5) for a,c in zip(Q[:-1],Q[1:])];[panel(b,('Stripe','White','Navy','CapP')[i%4],Q[i]-V(0,.002,0),Q[i]-V(0,.062,0),(Q[i+1]-Q[i])*.72,.005) for i in range(1,12)]
        cyl(b,'Gold',(x,h+H-.02,z),(x,h+H+.05,z),.010,7);minis(b,(x,h+H+.045,z),3,.075,'Sail','Gold',r=.3)
    return b
# ---------- garden: green caps and flower beds, a greenhouse at level 2, a glass dome for a roof at level 3
def bed(b,x,z,w,d,L,h=.045):   # a wooden flower bed
    [slab(b,'Wood',(x+a,0,z+c),(x+e,h,z+f)) for a,e,c,f in((-w,w,-d,-d+.012),(-w,w,d-.012,d),(-w,-w+.012,-d,d),(w-.012,w,-d,d))];slab(b,'Soil',(x-w+.01,0,z-d+.01),(x+w-.01,h*.8,z+d-.01));n=len(L);[f(b,(x-w*.72+w*1.44*i/max(1,n-1),h*.75,z+d*.25*(-1)**i)) for i,f in enumerate(L)]
glowcap=lambda b,c,s=1:[(cyl(b,'Stem',V(*c)+V(q,0,w)*s,V(*c)+V(q*1.1,e,w*1.1)*s,.007*s,6),egg(b,'Teal',V(*c)+V(q*1.1,e,w*1.1)*s,V(0,.017,0)*s,V(.024,0,0)*s,V(0,0,.024)*s,10,6)) for q,w,e in((0,0,.065),(.022,.012,.042),(-.020,.010,.035))]
def redcap(b,c,s=1):c=V(*c);cyl(b,'Stem',c,c+V(0,.06,0)*s,.013*s,8,.010*s);egg(b,'Cap',c+V(0,.062,0)*s,V(0,.026,0)*s,V(.040,0,0)*s,V(0,0,.040)*s,13,7);[egg(b,'Spots',c+V(C(a)*.024,.081,S(a)*.024)*s,V(C(a)*.5,1,S(a)*.5)*.003*s,V(.007,0,0)*s,V(0,0,.007)*s,6,4) for a in np.arange(5)*1.257]
def fairyring(b,c,s=1):c=V(*c);egg(b,'Moss',c,V(0,.008,0)*s,V(.040,0,0)*s,V(0,0,.040)*s,12,5);[(cyl(b,'Stem',c+V(C(a)*.030,0,S(a)*.030)*s,c+V(C(a)*.030,.022,S(a)*.030)*s,.004*s,5),egg(b,'White',c+V(C(a)*.030,.023,S(a)*.030)*s,V(0,.008,0)*s,V(.010,0,0)*s,V(0,0,.010)*s,7,5)) for a in np.arange(8)*PI/4]
def mosspuff(b,c,s=1):c=V(*c);[egg(b,('Moss','Leaf')[i%2],c+V(q,e,w)*s,V(0,e,0)*s*1.02,V(e,0,0)*s*1.15,V(0,0,e)*s*1.15,11,7) for i,(q,w,e) in enumerate(((0,0,.034),(.028,.014,.022),(-.026,.016,.020)))]
def moonbell(b,c,s=1):
    c=V(*c);Q=[c+V(.045*S(t*2.2)*t,.105*S(t*1.75),0)*s for t in np.linspace(0,1,8)];[cyl(b,'Leaf',p,q,.0045*s,5) for p,q in zip(Q[:-1],Q[1:])];leafs(b,c,3,.045*s,.012*s,.7)
    for i in(4,6,7):p=Q[i]-V(0,.004,0)*s;lathe(b,('Violet',),p,[(-.032*s,.016*s),(-.024*s,.012*s),(-.006*s,.008*s),(0,0)],9)
SEEDS=(glowcap,redcap,fairyring,mosspuff,moonbell);flw=lambda sl,h=.075:lambda b,c,s=1:(bloom(b,c,h*s,sl,.021*s),leafs(b,c,3,.035*s,.010*s,.6))
def garden(l):
    b=Bag();r,h=[.19,.215,.25][l-1],[.32,.38,.42][l-1];x,z=(-.14,-.20) if l<3 else (-.10,-.18);house(b,x,z,r,h,[.35,.39,.40][l-1],[.23,.25,.06][l-1],'CapG',3+l) if l<3 else None
    if l==3:   # the roof is a glass dome full of plants
        stalk(b,(x,0,z),r,h,.004);cap(b,(x,h+.01,z),.43,.10,'CapG',0,1);d=ang(x,z,0,.012,r*1.09);door(b,d,.155,.245);wins(b,x,z,r,.225,(-1.,1.),.046);glass(b,(x,h+.075,z),.325,.33,14,rib='Stem',t=.0085,seed=4);cyl(b,'Gold',(x,h+.40,z),(x,h+.46,z),.012,7);moonbell(b,(x-.02,h+.44,z),1.7)
        [egg(b,'Spots',(x+C(a)*.385,h+.065,z+S(a)*.385),(C(a)*.004,.012,S(a)*.004),(.026,0,0),(0,0,.026),8,4) for a in np.arange(12)*PI/6]
    hood(b,(x,.345,z+r*1.14),.115,'Cap2');vine(b,[ang(x,z,-.55,h-.01,r*1.02),ang(x,z,-.62,h*.6,r*1.04),ang(x,z,-.50,h*.25,r*1.12)],7);vine(b,[ang(x,z,.55,h-.01,r*1.02),ang(x,z,.50,h*.55,r*1.05),ang(x,z,.60,h*.3,r*1.12)],6)
    bed(b,-.44,.22,.13,.055,(glowcap,redcap,moonbell));bed(b,-.44,.37,.13,.055,(mosspuff,flw('Pink'),flw('Gold')));pebbles(b,[(-.13,.16,.05),(-.08,.28,.046),(-.14,.40,.044),(-.07,.52,.04)])
    # a table with plants for sale
    tx,tz=(.27,.24) if l==1 else (.20,.36);tabl(b,tx,tz,.17,.075,.105)
    for i in range(3):c=(tx-.11+.11*i,.119,tz);potp(b,c,.036,.045,('Pot','Cap4','Cap2')[i]);SEEDS[(0,1,4)[i]](b,(c[0],.156,c[2]),.95)
    can(b,(.05,0,.30) if l==1 else (.02,0,.46),.052,'Tin',.5);sack(b,(.46,0,.16) if l==1 else (-.58,0,.08),.046,top='Soil');[potp(b,(q,e,w),.032,.044) for q,e,w in(((.45,0,.34),(.52,0,.30),(.485,.044,.32)) if l==1 else ((.44,0,.46),(.51,0,.42),(.475,.044,.44)))]
    if l==1:fence(b,[(-.60,0,.05),(-.62,0,.28),(-.56,0,.46),(-.30,0,.52)],.085)
    if l>1:   # the greenhouse
        gx,gz=.36,-.10;q=.235 if l==2 else .225;lathe(b,('Stone2',),(gx,0,gz),[(-.02,q*1.05),(.06,q*1.05),(.06,q*.9)],30);glass(b,(gx,.06,gz),q,.31 if l==2 else .30,12,rib='Stem',t=.008,seed=2);egg(b,'CapG',(gx,.375 if l==2 else .365,gz),(0,.035,0),(.065,0,0),(0,0,.065),14,7);egg(b,'Gold',(gx,.415 if l==2 else .405,gz),(0,.016,0),(.016,0,0),(0,0,.016),8,5);door(b,(gx+.07,.01,gz+q*.965),.095,.165,(.28,0,1),sill=False)
        fence(b,[(-.62,0,.12),(-.64,0,.30),(-.58,0,.47),(-.32,0,.54)],.085);wins(b,x,z,h and .001 or 0,-9,()) 
    if l>2:   # a flower arch over the path
        A=[V(-.13+.20*C(a),max(0,.17+.20*S(a)) if S(a)>=0 else .17*(1+S(a)*9 if S(a)>-.11 else 0),.50) for a in np.linspace(0,PI,15)];A=[V(.07,0,.50)]+A+[V(-.33,0,.50)]
        for w in(-.03,.03):[cyl(b,'Wood',p+V(0,0,w),q+V(0,0,w),.0085,6) for p,q in zip(A[:-1],A[1:])]
        [cyl(b,'Wood',p-V(0,0,.03),p+V(0,0,.03),.006,5) for p in A[1:-1:2]];[leafs(b,p,5,.050,.015,.4,('Leaf','Moss')[i%2],i) for i,p in enumerate(A[1:-1])];[egg(b,('Pink','Violet','White','Gold')[i%4],p+V(0,.012,.035*(-1)**i),(.017,0,0),(0,.017,0),(0,0,.012),8,5) for i,p in enumerate(A[1:-1])]
        tower(b,0,0,-9,.1,.1,.1,.1,'Cap') if 0 else None
    return b
# ---------- decor shop: a pink house with a big show window; every level adds a floor
def showwin(b,x,z,r,a,y,s,pic):   # a big round show window with furniture standing in it
    d=V(S(a),0,C(a));e=np.cross(V(0,1,0),d);c=V(x,y,z)+d*r;egg(b,'Glow',c,d*.012,e*s,V(0,s,0),26,5);Q=[c+e*C(t)*s*1.03+V(0,S(t)*s*1.03,0)+d*.008 for t in np.linspace(0,2*PI,29)];[cyl(b,'Trim',p,q,s*.115,7) for p,q in zip(Q[:-1],Q[1:])];q=Bag();pic(q);move(b,q,c-V(0,s*.80,0)+d*.050,a);p=c-V(0,s*.88,0)+d*.055;q=Bag();lathe(q,('Trim',),(0,0,0),[(-.020,s*.60),(0,s*.86),(.012,s*.86),(.012,0)],20);move(b,q,p,a)
def decor(l):
    b=Bag();r,h=[.215,.245,.265][l-1],[.36,.40,.42][l-1];x,z=-.06,-.20;stalk(b,(x,0,z),r,h,.004);R,H=[.37,.41,.44][l-1],[.24,.22,.22][l-1];cap(b,(x,h+.01,z),R,H,'CapD',11,8,.15)
    door(b,ang(x,z,-.42,.012,r*1.08),.145,.235,(S(-.42),0,C(-.42)));hood(b,ang(x,z,-.42,.335,r*1.12),.105,'Cap2')
    showwin(b,x,z,r*1.03,.58,.205,.098,lambda q:armchair(q,(0,0,-.012),.068,'Cap2',0))
    # what stands outside: a rug with a chair and a lamp
    q=.012;lathe(b,('Cloth',),(.34,0,.33),[(0,.175),(.008,.175),(.008,0)],30);lathe(b,('Cloth2',),(.34,.0085,.33),[(0,.150),(.002,.150),(.002,0)],30);lathe(b,('Cap4',),(.34,.0105,.33),[(0,.125),(.002,.125),(.002,0)],30);armchair(b,(.34,.012,.31),.105,'Cap4',.35);flamp(b,(.48,.010,.27),.25,'Cap3')
    pebbles(b,[(-.22,.12,.05),(-.20,.25,.048),(-.27,.37,.044),(-.21,.49,.04)]);glows(b,[(-.50,-.22,.9,'Violet'),(-.44,-.34,.8,'Teal')]);vase(b,(-.42,0,.14),.062,'Cap4');vase(b,(-.50,0,.06),.045,'CapP','Violet')
    if l==1:S1=signpost(b,(-.46,0,.34),.36,.17,1);q=Bag();armchair(q,(0,0,0),.055,'CapD');move(b,q,S1-V(0,.085,0))
    if l>1:   # a second floor with its own show window, and a side wing
        y=h+H*.72;r2=.165 if l==2 else .185;h2=.17 if l==2 else .19;turn(b,'Stem',(x,y,z),[(-.08,r2*1.15),(h2*.4,r2),(h2,r2*1.06)],.0080,.003);showwin(b,x,z,r2*1.0,.05,y+h2*.52,.068,lambda q:flamp(q,(0,0,0),.105,'Cap4'));wins(b,x,z,r2,y+h2*.52,(-.95,1.05),.032);R2,H2=(.285,.19) if l==2 else (.315,.17);cap(b,(x,y+h2+.01,z),R2,H2,'Cap2',9,4,.16)
        X,Z=.36,-.20;turn(b,'Stem',(X,0,Z),[(-.02,.145),(.05,.130),(.24,.115),(.32,.122)],.0076,.003);cap(b,(X,.33,Z),.215,.140,'Cap4',8,7,.16);showwin(b,X,Z,.122,.25,.165,.070,lambda q:clock(q,(0,0,-.01),.122))
        clock(b,(-.55,0,.24),.27,.55);mirror(b,(-.40,.125,.40),.115,(.35,.18,1));[cyl(b,'Wood',(-.40+g*.05,.05,.385),(-.40+g*.06,0,.36),.008,6) for g in(-1,1)]
    if l>2:   # a third floor, a crown of lamps and a giant armchair on the roof
        y=y+h2+H2*.70;turn(b,'Stem',(x,y,z),[(-.06,.125),(.05,.110),(.13,.118)],.0076,.003);wins(b,x,z,.114,y+.066,(-.8,0,.8),.030);cap(b,(x,y+.14,z),.215,.125,'CapP',8,6,.16);armchair(b,(x,y+.245,z+.005),.105,'CapD',0)
        [lamp(b,(x+S(a)*R*.93,h-.03,z+C(a)*R*.93),.62,.05) for a in(-1.15,-.75,.0,.95,1.35)];lights(b,(x+.29,h+H*.95+.10,z+.05),(.56,.32,.12),('Glow','Pink','Teal'),.05,5);post(b,(.565,0,.12),.32,.012,'Wood','Gold');sofa(b,(.05,0,.50),.078,'CapD',.0)
    return b
SHOPS=[('fish','Fish market',market),('butcher','Butcher shop',butcher),('bakery','Bakery',bakery),('port','The port',port),('garden','Garden',garden),('decor','Decor shop',decor)]
ABOUT={'fish':'Have your fish cut and cooked, or sell it for credits.','butcher':'Have your meat cut and cooked, or sell it for credits.','bakery':'The baker turns your wheat into bread.','port':'A man on your dock who sells ships.','garden':'Seeds for your island, plants for the Realm House, and pots.','decor':'Furniture for the Realm House and decorations for outside.'}
N['Dock']='#8d6040'
def publish_shops(L,N,name,only=None):
    f0=f'beans/shops-{name}.json';old={q['id']:q for q in json.load(open(f0))} if os.path.exists(f0) else {};o=[]
    for kind,n,f in L:
        if only and kind not in only and kind in old:o.append(old[kind]);continue
        M=[]
        for l in(1,2,3):
            bean.LIMIT=60000;b=f(l);r=max(np.hypot(v[:,0],v[:,2]).max() for v,*_ in b.L);k=min(1,.76/r);b.L=[(v*k,*q) for v,*q in b.L];M.append(b.save());top=max(v[:,1].max() for v,*_ in b.L);print(name,kind,l,M[-1]['t'],'top %.2f radius %.2f k %.2f'%(top,r,k),[s for s in M[-1]['slots'] if s not in N],flush=True)
        S0={s for m in M for s in m['slots']};o.append(dict(id=kind,name=n,about=ABOUT[kind],build=1,size=1,colors={a:v for a,v in N.items() if a in S0},meshes=M))
    json.dump(o,open(f0,'w'))
if __name__=='__main__':publish_shops(SHOPS,N,'mushroom',sys.argv[1:])
