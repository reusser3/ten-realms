"""The five buildings of the Sky islands realm"""
from build import *
from build_mushroom import awning
from build_viking import panel3
from ships_sky import cloud,bolt,envelope,prop
N=dict(Wall='#fbf5e8',Wall2='#dfe7f0',Roof='#5a9fe0',Roof2='#4686c8',Wood='#a87a4a',Trim='#f0b43a',Iron='#6d86a4',Stone='#e4e8ee',Stone2='#c9d2de',Gold='#f7bf45',Brass='#f7bf45',Glow='#fff0a8',Sand='#f2e4bd',Rope='#e8d8b0',Cloth='#5fb0e8',Cloth2='#fffaf0',Emblem='#fffaf0',Red='#e2604f',White='#ffffff',Cloud='#ffffff',Cloud2='#e6f1fb',Straw='#dcb95e',Bark='#8a6a48',Cut='#d9b27a',Fire='#ff9a3a',Core='#fff0a0',Pink='#f6a8c4',Purple='#a98ae0',Green='#7fcf8a',Yellow='#ffd75a',Orange='#ffad5a',Bolt='#ffd83a',Mast='#a87a4a',Wicker='#d9a860',Rock='#b7a893',Leaf='#8fcf7a',Dark='#1a1c26',Fruit='#f6a8c4',Water='#7fd0f0')
def spire(b,x,y,z,r,h,sl='Roof'):   # a curved pointed roof with golden bands
    turn(b,sl,(x,y,z),[(-.012,r*1.05),(0,r*1.22),(.02,r*1.20),(h*.18,r*.86),(h*.40,r*.52),(h*.70,r*.22),(h,.008)],.0084,0,.24);hoop(b,'Gold',V(*(x,y,z))+V(0,-.014,0),r*1.24,(.008)-(-.014));hoop(b,'Gold',V(*(x,y+h*.40,z))+V(0,0,0),r*.545,(.014)-(0));b.ball((x,y+h+.012,z),(.022,.022,.022),'Gold',m=12);b.ball((x,y+h+.045,z),(.010,.018,.010),'Gold',m=8)
def ports(b,c,r,L,s,n=None):[pane(b,V(*c)+V(S(a)*r,0,C(a)*r),(S(a),0,C(a)),s) for a in L]
def tower(b,x,z,r,h,y=0,rh=None,win=(0,),wy=.60):   # a round white tower
    turn(b,'Wall',(x,y,z),[(-.01,r*1.14),(h*.08,r*1.06),(h*.5,r*.95),(h*.88,r*.98),(h,r*1.10)],.0090,0,.22);[hoop(b,'Gold',V(*(x,y+h*k,z))+V(0,0,0),r*q,(.014)-(0)) for k,q in((.10,1.075),(.84,1.0))];spire(b,x,y+h,z,r,rh or r*2.5);ports(b,(x,y+h*wy,z),r*.955,win,r*.36)
def base(b,rx,rz,seed=1,y=.02,n=16,r=.10):cloud(b,(0,y,0),rx,rz,'Cloud',n,r,.055,seed,.0125);cloud(b,(0,y-.01,0),rx*1.06,rz*1.06,'Cloud2',n-3,r*.7,.040,seed+4,.0125)
def puff(b,c,s=1,sl='Cloud',seed=0):   # a small loose cloud
    c=V(*c);q=np.random.RandomState(seed);puffs(b,sl,[(c[0]+x*s,c[1]+y*s,c[2]+z*s,r*s) for x,y,z,r in((0,0,0,.062),(.065,-.012,.01,.048),(-.065,-.010,.0,.050),(.115,-.022,0,.034),(-.115,-.020,.01,.034),(.02,.030,-.01,.045),(-.02,-.01,.04,.040),(.03,-.012,-.04,.040))],.02,.0095,None,.22)
def isle(b,c,r,s=1):   # a little floating rock with grass on top
    c=V(*c);b.add(lambda p:(lambda q,y:np.maximum((q-r*np.clip(1+y/(r*1.35),0,1)**.62*(1+.10*S(np.arctan2(p[...,2]-c[2],p[...,0]-c[0])*5+y*30)))*.7,y))(np.hypot(p[...,0]-c[0],p[...,2]-c[2]),p[...,1]-c[1]),c-V(r*1.2,r*1.4,r*1.2),c+V(r*1.2,.02,r*1.2),'Rock',.0092,None,.26);b.ball(c,(r*1.04,.026,r*1.04),'Leaf',m=20)
def bridge(b,A,B2,w=.045,dip=.03):   # a rope bridge
    A,B2=V(*A),V(*B2);d=B2-A;x=np.cross(V(0,1,0),d);x/=np.linalg.norm(x);G=lambda t:A+d*t-V(0,dip*4*t*(1-t),0);n=max(4,int(np.linalg.norm(d)/.032));[panel3(b,'Wood',G((i+.5)/n),d/n*.40,V(0,.005,0),x*w) for i in range(n)]
    for s in(-1,1):P=[G(t)+x*s*w+V(0,.050,0) for t in np.linspace(0,1,7)];[cyl(b,'Rope',p,q,.005,5) for p,q in zip(P[:-1],P[1:])];[cyl(b,'Wood',G(t)+x*s*w,G(t)+x*s*w+V(0,.058,0),.006,5) for t in np.linspace(0,1,4)]
def rainbow(b,c,R,w=.018,a0=0,a1=np.pi,n=26):
    c=V(*c);[rod(b,sl,[c+V(C(a),S(a),0)*(R-i*w*1.72) for a in np.linspace(a0,a1,n)],w,.0088,None,.2) for i,sl in enumerate(('Red','Orange','Yellow','Green','Roof','Purple'))]
def balloon(b,c,r,s1='Cloth',s2='Cloth2',basket=True):   # c is the middle of the balloon
    c=V(*c);T=np.linspace(0,1,13);lathe(b,(s1,s2),c,[((C(np.pi*(1-t))*1.10-(.18*np.clip(1-t*2.2,0,1)))*r,max(S(np.pi*(1-t))*r*(1-.10*np.clip(1-t*2,0,1)),.26*r if t<.12 else .0)) for t in T],24,2);lathe(b,('Gold',),c,[(-1.30*r,.27*r),(-1.22*r,.30*r)],16)
    if basket:y=c[1]-r*1.75;block(b,(c[0],y,c[2]),(r*.24,r*.18,r*.24),'Wicker',6);[slab(b,'Wood',(c[0]-r*.27,y+r*.17,c[2]-r*.27),(c[0]+r*.27,y+r*.22,c[2]+r*.27))];[cyl(b,'Rope',(c[0]+a*r*.22,y+r*.2,c[2]+e*r*.22),(c[0]+a*r*.40,c[1]-r*.80,c[2]+e*r*.40),.0045,5) for a in(-1,1) for e in(-1,1)]
def gdoor(b,c,w,h):   # a blue door with a golden arch
    door(b,c,w,h,wood='Roof2',frame='Gold')
def lampsky(b,c,s=1):c=V(*c);post(b,c,.17*s,.011*s,'Wall2','Gold');b.ball(c+V(0,.20*s,0),(.032*s,)*3,'Glow',m=14);turn(b,'Gold',c+V(0,.155*s,0),[(0,.014*s),(.012*s,.030*s)],.0058)
def hall(l):   # half size: a palace on clouds
    b=Bag();r=[.205,.215,.225][l-1];h=[.36,.42,.46][l-1];Y=.050;plat(b,'Stone',(0,0,0),.49,.050);base(b,.50,.48,2)
    turn(b,'Wall',(0,Y,-.04),[(-.01,r*1.16),(.02,r*1.10),(h*.9,r*1.0),(h,r*1.08)],.0100,0,.24);[hoop(b,'Gold',V(*(0,Y+h*k,-.04))+V(0,0,0),r*q,(.018)-(0)) for k,q in((.02,1.13),(.62,1.045),(.93,1.06))];gdoor(b,(0,Y,-.04+r*1.06),.150,.225);ports(b,(0,Y+h*.78,-.04),r*1.01,(-.75,0,.75,1.7,-1.7),.036);ports(b,(0,Y+h*.36,-.04),r*1.045,(-.85,.85,1.8,-1.8),.036)
    [slab(b,('Stone','Stone2')[i%2],(-.10,0,.24+.0),(.10,.058-.016*i,.30+.045*i)) for i in range(3)]
    t=Y+h
    if l==1:spire(b,0,t,-.04,r*1.0,.38)
    else:   # a smaller round floor with a golden dome
        k=r*.66;H=[0,.17,.20][l-1];turn(b,'Roof',(0,t,-.04),[(-.008,r*1.18),(.020,r*1.16),(.075,k*1.05)],.0092,0,.28);turn(b,'Wall',(0,t+.055,-.04),[(0,k),(H,k*.98),(H+.02,k*1.12)],.0086,0,.26);ports(b,(0,t+.055+H*.55,-.04),k*.985,(-.8,0,.8,1.6,-1.6,2.4,-2.4),.032);hoop(b,'Gold',V(*(0,t+.065+H,-.04))+V(0,0,0),k*1.15,(.014)-(0));spire(b,0,t+.080+H,-.04,k*.95,[0,.34,.40][l-1])
    for s in(-1,1):tower(b,s*(r+.085),.05,.072,[.30,.36,.40][l-1],.03,None,(0,s*1.3));l>1 and tower(b,s*(r+.055),-.24,.064,[0,.46,.52][l-1],.03,None,(s*1.57,))
    if l>2:   # floating towers with bridges
        for s in(-1,1):
            x,y,z=s*.545,.40 if s<0 else .33,-.10 if s<0 else .0;isle(b,(x,y,z),.105);tower(b,x,z,.054,.20,y+.012,None,(0,s*1.3),.55);puff(b,(x+s*.02,y-.13,z+.03),.62,'Cloud',3);bridge(b,(s*(r+.02),Y+h*.74 if s<0 else Y+h*.60,-.05),(x-s*.075,y+.026,z),.036,.025);lampsky(b,(x-s*.055,y+.020,z+.055),.55)
        [banner2(b,(s*.150,Y+h*.62,-.04+r*1.04+.0),.060,.12,'Cloth') for s in()]
    if l>1:[(post(b,(s*.17,.04,.34),.26,.010,'Wall2','Gold'),banner2(b,(s*.17,.295,.352),.075,.15,'Cloth',lambda u,v:np.minimum.reduce([np.hypot(u-a,v-e)-q for a,e,q in((-.014,-.004,.011),(.0,.005,.015),(.014,-.004,.011))]))) for s in(-1,1)]
    for s in(-1,1):lampsky(b,(s*.125,.02,.45),.95)
    puff(b,(-.36,.05,.36),.95,'Cloud',5);return b
def house(b,x,z,w,h,rh,y=0,win=True,dr=True):   # a round little house
    turn(b,'Wall',(x,y,z),[(-.01,w*1.08),(.03,w*1.03),(h,w*.97)],.0092,0,.24);hoop(b,'Gold',V(*(x,y+.012,z))+V(0,0,0),w*1.085,(.016)-(0));spire(b,x,y+h,z,w*1.02,rh);dr and gdoor(b,(x,y,z+w*1.02),.140,.215);win and ports(b,(x,y+h*.62,z),w*.99,(-.95,.95),.038)
def windmill(b,x,y,z,r,a0=.2):   # white sails that turn in the wind
    b.ball((x,y,z),(.022,.022,.030),'Gold',m=12)
    for i in range(4):
        a=a0+i*np.pi/2;d=V(C(a),S(a),0);e=V(-S(a),C(a),0);o=V(x,y,z+.012);cyl(b,'Wood',o,o+d*r,.008,6);panel3(b,('Cloth','Cloth2')[i%2],o+d*r*.60+e*.030,d*r*.36,e*.026,V(0,0,.004));cyl(b,'Wood',o+d*r*.24+e*.058,o+d*r*.96+e*.058,.004,5)
def work(l):
    b=Bag();x,z=-.17,-.18;w=[.205,.215,.225][l-1];h=[.26,.28,.30][l-1];house(b,x,z,w,h,.27);puff(b,(-.42,.045,-.30),1.0,'Cloud',1);puff(b,(.10,.040,-.40),.9,'Cloud2',2)
    turn(b,'Stone',(.36,0,-.22),[(0,.115),(.06,.105),(.085,.112),(.095,.10)],.0078);b.ball((.36,.092,-.22),(.078,.020,.078),'Fire',m=14);[fire(b,('Fire','Core')[i%2],(.33+.03*i,.09,-.20),(.33+.03*i,.185-.02*(i%2),-.20),.022,(.01,0,0)) for i in range(3)]
    turn(b,'Bark',(.31,0,.27),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.31,.113,.27),[(0,.058),(.007,.056)],.0060);anvil2(b,(.30,.120,.27),.9);hammer2(b,(.42,.02,.37),(.36,.25,.31),1.05);pebbles(b,[(-.17,.13,.055),(-.11,.26,.05),(-.16,.39,.045)],'Stone')
    [rod(b,sl,[V(-.55+.0*i,.035+.0,.13+.075*i),V(-.40,.035,.15+.075*i)],.034,.0064) for i,sl in enumerate(('Cloth','Red','Yellow'))];[b.ball((-.40,.035,.15+.075*i),(.006,.022,.022),'Cut',(1,0,0),m=10) for i in range(3)]   # rolls of cloth
    if l>1:windmill(b,x,h+.10,z+w*.90,.19) if 0 else (cyl(b,'Wall2',(.53,-.02,-.02),(.53,.52,-.02),.022,9,.015),windmill(b,.53,.52,0.0,.17));rack(b,(.02,0,.47),4,'spear');[cyl(b,'Wood',(q,-.02,zz),(q,.37 if zz<0 else .33,zz),.012) for q in(.21,.51) for zz in(-.36,-.07)];panel(b,'Cloth',(.18,.385,-.40),(.18,.330,-.03),V(.36,0,0),.012);[panel(b,'Cloth2',(.18+.072*(2*i+.0),.391,-.40),(.18+.072*(2*i),.336,-.03),V(.072,0,0),.012) for i in range(3)]
    if l>2:   # a balloon that carries a box, and an upper tower
        balloon(b,(-.42,.72,.06),.115,'Red','Cloth2',False);[cyl(b,'Rope',(-.42+a*.045,.625,.06),(-.42+a*.030,.455,.06),.0045,5) for a in(-1,1)];crate2(b,(-.42,.395,.06),.045,('Yellow','Cloth'));tower(b,x+w-.03,z-.12,.062,.44,0,None,(0,1.57));prop(b,(x,h+.0,z) if 0 else (.53,.52,-.045),(0,0,-1),.0001,'Wood') if 0 else None
    return b
def market(l):
    b=Bag();w=[.205,.215,.225][l-1];h=[.26,.28,.29][l-1];z=-.28;house(b,0,z,w,h,.25);puff(b,(-.30,.045,-.44),1.0,'Cloud',1);puff(b,(.30,.040,-.42),.9,'Cloud2',2)
    L=[(-.12,.19,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.36,.17,.42,.25,'Cloth','Cloth2'),(.36,.17,.42,.25,'Pink','Cloth2')]
    for i,(sx,sz,ww,d,c1,c2) in enumerate(L):awning(b,sx,sz,ww,d,.28,c1,c2);[crate2(b,(sx+(j-1)*ww*.30,.166,sz+d*.27),.040,(('Pink','Yellow'),('Glow','Cloud'),('Orange','Green'))[(j+i)%3]) for j in range(3)]
    def bunch(x,z,y,n=5):   # balloons on strings
        for i in range(n):a=i*2.4;t=V(x+C(a)*.055,y+.045*(i%3),z+S(a)*.045);b.ball(t,(.036,.043,.036),('Red','Yellow','Cloth','Pink','Green')[i%5],m=12);cyl(b,'Rope',(x,.17,z),t-V(0,.040,0),.0028,4)
    if l==1:cyl(b,'Wood',(.36,-.02,.22),(.36,.17,.22),.012);bunch(.36,.22,.36);lampsky(b,(.24,0,.42),1.1);pebbles(b,[(.10,.42,.05)],'Stone')
    else:
        cyl(b,'Wood',(0,-.02,.44),(0,.17,.44),.012);bunch(0,.44,.36,5);pebbles(b,[(0,.0,.05),(.02,.14,.05),(-.02,.28,.045)],'Stone');[lampsky(b,(s*.60,0,-.03),1.2) for s in(-1,1)]
    if l>2:   # a big balloon above the shop
        balloon(b,(0,.985,z),.185,'Cloth','Cloth2',True);[cyl(b,'Rope',(s*.045,.62,z),(s*.12,h+.05,z),.005,5) for s in(-1,1)]
        for s in(-1,1):post(b,(s*.145,0,.38),.32,.012,'Wall2','Gold');post(b,(s*.61,0,.38),.30,.012,'Wall2','Gold');lights(b,(s*.145,.31,.38),(s*.61,.29,.38),('Glow','Pink','Glow','Cloth'));tower(b,s*(w+.055),z+.02,.052,.36,0,None,(0,))
    return b
def ringt(b,c,r=.10,n=(0,0,1)):   # a golden hoop on a pole to jump through
    c=V(*c);n=V(*n);x=np.cross(V(0,1,0),n);rod(b,'Gold',[c+(x*C(a)+V(0,S(a),0))*r for a in np.linspace(0,2*np.pi,27)],.014,.0066);cyl(b,'Wall2',(c[0],-.02,c[2]),c-V(0,r,0),.011,7);[b.ball(c+(x*C(a)+V(0,S(a),0))*r,(.019,)*3,'Cloth',m=8) for a in(0,1.57,3.14,4.71)]
def yard(l):
    b=Bag();disc(b,'Sand',.545,.016);R=.60;A=np.linspace(np.pi/2+.55,np.pi/2+2*np.pi-.55,17);q=np.random.RandomState(2);L=[(C(a)*R,.045+.02*q.rand(),S(a)*R,.066+.030*q.rand()) for a in A];puffs(b,'Cloud',L[:9],.03,.0125,None,.2);puffs(b,'Cloud',L[8:],.03,.0125,None,.2);[b.ball((x*1.07,.030,z*1.07),(.050,.040,.050),'Cloud2',m=12) for x,y,z,r in L[::2]]
    def ftarget(c,r,n):   # a target that hangs from a small balloon
        target(b,c,r,n,False);c=V(*c);t=c+V(0,r+.20,0);b.ball(t,(.075,.090,.075),'Red',m=18);turn(b,'Gold',t-V(0,.105,0),[(0,.012),(.014,.022)],.0056);[cyl(b,'Rope',t-V(0,.095,0),c+V(s*.05,r*.86,0),.0045,5) for s in(-1,1)]
    ftarget((.26,.24,-.28),.115,(-.4,0,1));dummy(b,(-.27,0,.04),1.05,.3);ringt(b,(.36,.17,.12),.105,(-.5,0,.86));sword(b,(-.38,.02,-.14),(-.42,.27,-.11),1.1)
    if l>1:dummy(b,(.05,0,-.06),.95,-.4);rack(b,(-.10,0,-.42),4,'spear');ringt(b,(.44,.30,-.06),.085,(-.8,0,.6)) ;[lampsky(b,(s*.33,0,.55),1.5) for s in(-1,1)]
    if l>2:   # a gate with wings and a bolt, and a floating step
        for s in(-1,1):
            turn(b,'Wall',(s*.28,0,.53),[(-.01,.046),(.03,.040),(.36,.034),(.38,.046)],.0078);[hoop(b,'Gold',V(*(s*.28,k,.53))+V(0,0,0),.048,(.014)-(0)) for k in(.03,.36)];b.ball((s*.28,.41,.53),(.032,)*3,'Glow',m=14)
            [fin(b,('White','Cloud2')[i%2],(s*.045,.47-.030*i,.54),(s*(.27-.045*i),.555-.075*i,.535),.034,.012,(0,0,1),.5,g=.0068) for i in range(4)]
        rod(b,'Gold',[V(-.28,.385,.53),V(0,.415,.53),V(.28,.385,.53)],.018,.0064);b.ball((0,.475,.545),(.062,.062,.022),'Roof',m=20);bolt(b,V(0,.475,.572),.30) if 0 else flatbolt(b,(0,.475,.566),.042);isle(b,(-.40,.24,-.32),.090);tower(b,-.40,-.32,.042,.13,.25,None,(0,),.5);puff(b,(-.40,.13,-.30),.5,'Cloud',4)
    return b
def flatbolt(b,c,s,n=1,sl='Bolt'):   # a flat lightning bolt that faces the front
    c=V(*c);T=[(.35,1),(-.55,-.12),(-.02,-.12),(-.35,-1),(.55,.18),(.05,.18)];I=[(0,1,5),(1,2,5),(2,3,4),(2,4,5)]
    for q in(-1,1):
        P=np.array([c+V(x*s,y*s,q*s*.22) for x,y in T]);J=[]
        for t in I:f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);J.append(t if f[2]*q>0 else t[::-1])
        b.put(P,np.array([V(0,0,q*1.)]*6),np.array(J),sl)
    for i in range(6):
        a,e=T[i],T[(i+1)%6];P=np.array([c+V(x*s,y*s,q*s*.22) for x,y in(a,e) for q in(-1,1)]);m=np.cross(P[2]-P[0],P[1]-P[0]);m/=np.linalg.norm(m);o=(P.mean(0)-c)@m;m=m if o>0 else -m;J=[]
        for t in((0,1,2),(1,3,2)):f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);J.append(t if f@m>0 else t[::-1])
        b.put(P,np.array([m]*4),np.array(J),sl)
def sphere(b,c,r):   # a golden globe of rings around a glowing sun
    c=V(*c);b.ball(c,(r*.42,)*3,'Glow',m=24);[rod(b,'Gold',[c+r*(1-.10*i)*(V(C(a),0,S(a))*1.0 if 0 else (lambda u,w:u*C(a)+w*S(a))(V(C(t),0,S(t)),V(-S(t)*S(k),C(k),C(t)*S(k)))) for a in np.linspace(0,2*np.pi,41)],r*.065,.0074,None,.22) for i,(t,k) in enumerate(((0,0),(.9,.75),(2.1,1.2)))];cyl(b,'Gold',c-V(.30,1.15,0)*r,c+V(.30,1.15,0)*r,r*.035,7);[b.ball(c+V(.30,1.15,0)*r*s,(r*.10,)*3,'Gold',m=10) for s in(-1,1)];b.ball(c+r*V(C(.6),.0,S(.6))*1.0,(r*.13,)*3,'Roof',m=12);b.ball(c+r*.8*V(-.62,.55,.55),(r*.09,)*3,'Pink',m=10)
def mon(l):
    b=Bag();y=0
    for i in range(l if l<3 else 2):r=.52-.115*i;plat(b,('Stone2','Stone')[i%2],(0,y,0),r,.070);hoop(b,'Gold',V(*(0,y+.054,0))+V(0,0,0),r+.004,(.012)-(0));y+=.070
    base(b,.55,.55,7,.005,17,.080)
    if l==1:turn(b,'Wall',(0,y,0),[(0,.085),(.03,.075),(.05,.050),(.24,.045),(.26,.080),(.285,.085)],.0076);hoop(b,'Gold',V(*(0,y+.255,0))+V(0,0,0),.084,(.014)-(0));flatbolt(b,(0,y+.44,0),.155)
    elif l==2:turn(b,'Wall',(0,y,0),[(0,.13),(.03,.12),(.06,.07),(.14,.06),(.165,.105),(.185,.11)],.0078);puff(b,(0,y+.22,0),1.05,'Cloud',2);sphere(b,(0,y+.455,0),.205)
    else:
        rainbow(b,(0,.10,-.16),.525,.020);turn(b,'Wall',(0,y,.03),[(0,.15),(.03,.14),(.06,.08),(.14,.07),(.165,.115),(.185,.12)],.0078);puff(b,(0,y+.225,.03),1.25,'Cloud',2);sphere(b,(0,y+.50,.03),.235);[puff(b,(s*.44,.115,-.14),1.25,'Cloud',3+s) for s in(-1,1)]
        for s in(-1,1):isle(b,(s*.36,y+.30+.05*s,.22),.062);b.ball((s*.36,y+.36+.05*s,.22),(.030,)*3,'Glow',m=12)
    if l>1:[lampsky(b,(s*.38,.06,.27),1.4) for s in(-1,1)]
    return b
BUILDS=[('hall','Sky Palace',hall,N,('cloud',.0,.50)),('work','Workshop',work,N,('starter',.15,.30)),('market','Market',market,N,('starter',.20,.44)),('yard','Training yard',yard,N,('pilot',.05,.26)),('mon','Monument',mon,N,('starter',.24,.60))]
if __name__=='__main__':publish_builds(BUILDS,'sky')
