"""The five buildings of the Chinese temple realm"""
from build import *
from build_mushroom import awning
N=dict(Wall='#f3e6cf',Red='#b5302a',Red2='#8c2018',Roof='#2f7a68',Roof2='#24604f',Edge='#e8b53a',Wood='#6b3a24',Trim='#8c2018',Stone='#cfc7b8',Stone2='#b5ac9c',Iron='#59606b',Gold='#e8b53a',Brass='#e8b53a',Glow='#ffd873',Lamp='#e2392e',Sand='#dccfa8',Rope='#d9b77a',Cloth='#c8412c',Cloth2='#f3dfae',Emblem='#f7d98a',White='#fffaf0',Straw='#dcb95e',Bark='#6b4a36',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f4ece6',Bamboo='#9fae4a',Bamboo2='#7f8f3a',Porc='#f7f7f4',Paint='#3f6fb0',Leaf='#7fae4a',Pink='#f3a9c0',Pink2='#f7c9d8',Water='#4fb8c8',Bronze='#b98a3a',Dark='#1a1613',Fruit='#f0903a',Fish='#f0803a')
def eaves(b,c,rx,rz,h,up=.06):   # a roof with raised corners and light tiles
    roof(b,'Roof','Edge',c,rx,rz,h,up,.016,1);c=V(*c)
    for sx,sz in((0,1),(0,-1),(1,0),(-1,0)):
        n=int((rx if sz else rz)*2/.07)
        for i in range(n):
            t=(i+.5)/n*2-1;P=[]
            for q in np.linspace(1,max(abs(t),.10)+.015,5):P.append(c+V((t*rx if sz else sx*q*rx),h*(1-q)**1.55+up*abs(t)**4*q**4+.018,(sz*q*rz if sz else t*rz)))
            if len(P)>1 and np.linalg.norm(P[0]-P[-1])>.05:
                for a,z in zip(P[1:],P[:-1]):W=V(.0001,0,0) if sz else V(0,0,.0001);ribs(b,'Roof2',a,z,W,1,.0095,4)
def fence(b,L,h=.09,sl='Red'):   # a low railing along the points
    for a,c in zip(L[:-1],L[1:]):
        a,c=V(*a),V(*c);n=max(1,int(np.linalg.norm(c-a)/.09));[(cyl(b,sl,a+(c-a)*i/n,a+(c-a)*i/n+V(0,h,0),.010,7),b.ball(a+(c-a)*i/n+V(0,h+.006,0),(.013,)*3,'Gold',m=7)) for i in range(n+1)];[cyl(b,sl,a+V(0,h*k,0),c+V(0,h*k,0),.0065,6) for k in(.45,.85)]
def pil(b,x,y,h,z,r=.019):cyl(b,'Red',(x,y,z),(x,y+h,z),r);bar(b,'Gold',(x,y+.010,z),(.028,.010,.028));bar(b,'Gold',(x,y+h-.044,z),(.026,.008,.026))
def floor1(b,x,y,z,w,d,h,front=True,cols=4):   # one floor: white walls, red pillars and lattice windows
    block(b,(x,y+h/2,z),(w*.90,h/2,d*.90),'Wall',10)
    for q in np.linspace(-w,w,cols):[pil(b,x+q,y,h,z+s*d) for s in(-1,1)]
    for q in(-1,1):pil(b,x+q*w,y,h,z)
    block(b,(x,y+h-.018,z),(w+.02,.018,d+.02),'Red',12)
    for s in((1,-1) if not front else (1,)):
        for q in np.linspace(-w,w,cols)[:-1]+w/(cols-1):
            if front and abs(q)<.05:continue
            lattice(b,(x+q,y+h*.50,z+s*d*.90),w/(cols-1)*.62,h*.27,(0,0,s))
    for s in(-1,1):[lattice(b,(x+s*w*.90,y+h*.50,z+q*d*.48),d*.28,h*.27,(s,0,0)) for q in(-1,1)]
def lattice(b,c,w,h,n):   # a glowing window behind a wooden grid
    c=V(*c);n=V(*n);x=np.cross(V(0,1,0),n);R=lambda u,v,d:V(abs(x[0])*u+abs(n[0])*d,v,abs(x[2])*u+abs(n[2])*d);bar(b,'Glow',c,R(w,h,.007));[bar(b,'Trim',c+x*q*w+n*.008,R(.0062,h+.006,.006)) for q in(-1,-.33,.33,1)];[bar(b,'Trim',c+V(0,q*h,0)+n*.009,R(w+.006,.0062,.006)) for q in(-1,0,1)]
def gates(b,c,w,h,n=(0,0,1)):   # a red double door with gold studs
    c=V(*c);block(b,c+V(0,h/2,0),(w,h/2,.012),'Trim',10)
    for s in(-1,1):block(b,c+V(s*w*.49,h/2,.008),(w*.44,h/2-.012,.010),'Red',12);[b.ball(c+V(s*w*(.28+.34*i),h*(.25+.25*j),.019),(.0085,)*3,'Gold',m=6) for i in(0,1) for j in range(3)]
    block(b,c+V(0,h+.012,.004),(w+.022,.014,.020),'Gold',10)
def plaque(b,c,s=1):c=V(*c);block(b,c,(.075*s,.030*s,.010),'Red2',9);rod(b,'Gold',[c+V(a*.075*s,q*.030*s,.004) for a,q in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],.0065*s,.0052);[b.ball(c+V((i-1)*.038*s,0,.011),(.012*s,.012*s,.004),'Gold',m=8) for i in range(3)]
def base2(b,w,d,n=1,h=.045):   # a stone terrace with stairs in front
    for i in range(n):k=(n-1-i)*.055;block(b,(0,h*(i+.5),0),(w+k,h/2+.002,d+k),('Stone2','Stone')[(i+n)%2],14)
    y=n*h;[block(b,(0,h*.5*(j+.5),d+(n-1)*.055+.028*(2*n-j)),(.105,h*.25+.003,.018),'Stone',10) for j in range(2*n)];return y
def finial(b,c,s=1):c=V(*c);turn(b,'Gold',c,[(0,.034*s),(.02*s,.020*s),(.035*s,.036*s),(.055*s,.018*s),(.070*s,.028*s),(.088*s,.012*s),(.15*s,.003*s)],.0060)
def lion(b,c,s,m=1):   # a stone guard
    c=V(*c);turn(b,'Stone2',c,[(0,.055*s),(.035*s,.050*s)],.0062);o=c+V(0,.035*s,0);b.add(lambda p:sm(.02*s,ell(p,o+V(0,.045*s,-.005*s),(.038*s,.050*s,.045*s)),ell(p,o+V(0,.105*s,.020*s),(.040*s,.038*s,.036*s)),cone(p,o+V(.020*s,.0,.040*s),o+V(.018*s,.06*s,.020*s),.014*s,.016*s),cone(p,o+V(-.020*s,.0,.040*s),o+V(-.018*s,.06*s,.020*s),.014*s,.016*s)),o-V(.06,.02,.07)*s,o+V(.06,.16,.08)*s,'Stone',.0064,None,.3);[b.ball(o+V(C(a)*.042*s,.105*s+S(a)*.040*s,.004*s),(.016*s,)*3,'Stone2',m=8) for a in np.linspace(-.6,3.74,8)];[b.ball(o+V(q*.016*s,.114*s,.053*s),(.0065*s,)*3,'Dark',m=6) for q in(-1,1)];b.ball(o+V(0,.098*s,.056*s),(.010*s,.007*s,.006*s),'Dark',m=6)
def hall(l):   # half size: a pagoda
    b=Bag();n=[2,3,4][l-1];w=[.36,.39,.41][l-1];y=base2(b,w+.12,w+.10,[1,1,2][l-1],.045);y0=y
    for i in range(n):
        q=w-.075*i;h=[.205,.150,.135,.125][i]*(1.08 if l<3 else 1);floor1(b,0,y,0,q,q,h,i==0,4 if i<2 else 3)
        if i==0:gates(b,(0,y,q*.90+.006),.085,.155);plaque(b,(0,y+h+.004,q+.030),.95)
        y+=h;eaves(b,(0,y-.004,0),q+.155,q+.155,.105 if i<n-1 else .20,.060)
        if i<2 or l>2:[paper(b,(sx*(q+.125),y-.030,sz*(q+.125)),.72) for sx in(-1,1) for sz in(-1,1)]
        y+=.062
    finial(b,(0,y+.128,0),1.25)
    for s in(-1,1):lion(b,(s*.185,0,w+.215+.055*(l>2)),1.15);paper(b,(s*.115,y0+.150,w+.045),.62)
    if l>1:
        L=w+.095;[fence(b,[(s*.14,y0-.002,L),(s*L,y0-.002,L),(s*L,y0-.002,-L)],.07) for s in(-1,1)]
    if l>2:[(turn(b,'Bronze',(s*.40,.0,.60),[(0,.040),(.015,.034),(.03,.016),(.05,.045),(.09,.052),(.10,.058)],.0062),puffs(b,'Steam',[(s*.40,.135,.60,.018),(s*.40+.012,.175,.60,.024),(s*.40+.03,.22,.60,.028)],.012,.0070)) for s in(-1,1)]
    pebbles(b,[(.03,w+.30,.035)]) if l<3 else None;return b
def kiln(b,x,z):   # a round oven for porcelain
    k=V(x,0,z);b.add(lambda p:np.maximum(np.maximum(ell(p,k,(.155,.23,.155)),-p[...,1]),-ell(p,k+V(0,.06,.15),(.050,.070,.10)))+.0035*np.clip(1-abs(S(p[...,1]*np.pi/.040))*4,0,1),k-V(.17,.01,.17),k+V(.17,.25,.17),'Stone2',.0084,None,.28);b.ball(k+V(0,.045,.10),(.046,.034,.03),'Fire',m=12);fire(b,'Core',k+V(0,.04,.12),k+V(.006,.125,.115),.020,(.01,0,0));turn(b,'Stone',k+V(0,.21,0),[(0,.045),(.08,.036),(.085,.048),(.11,.048)],.0064);puffs(b,'Steam',[(x,.36,z,.038),(x-.04,.43,z+.01,.050),(x-.10,.51,z,.060)],.03,.0086)
def vase(b,c,s=1,sl='Porc',p='Paint'):c=V(*c);turn(b,sl,c,[(0,.028*s),(.01*s,.024*s),(.06*s,.052*s),(.10*s,.050*s),(.135*s,.022*s),(.16*s,.030*s)],.0060);turn(b,p,c+V(0,.068*s,0),[(0,.0545*s),(.022*s,.0550*s)],.0054);turn(b,p,c+V(0,.018*s,0),[(0,.0335*s),(.008*s,.0375*s)],.0052)
def small(b,x,z,w,d,h,rh=.17,y=0,door_=True):floor1(b,x,y,z,w,d,h,door_,4);eaves(b,(x,y+h-.004,z),w+.125,d+.125,rh,.055);rod(b,'Edge',[V(x-w*.35,y+h+rh+.012,z),V(x+w*.35,y+h+rh+.012,z)],.018,.0064) if 0 else finial(b,(x,y+h+rh-.012,z),.75);door_ and gates(b,(x,y,z+d*.90+.006),.080,.190)
def work(l):
    b=Bag();w=[.225,.235,.245][l-1];x,z=-.17,-.20;block(b,(x,.015,z+.01),(w+.09,.015,.29),'Stone',14);small(b,x,z,w,.19,[.29,.31,.33][l-1],.16,.03);kiln(b,.38,-.24)
    turn(b,'Bark',(.32,0,.28),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.32,.113,.28),[(0,.058),(.007,.056)],.0060);anvil2(b,(.31,.120,.28),.9);hammer2(b,(.43,.02,.38),(.37,.25,.32),1.05);[vase(b,q,s,*c) for q,s,c in(((-.52,0,.18),1.05,('Porc','Paint')),((-.42,0,.30),.8,('Red','Gold')),((-.55,0,.33),.7,('Porc','Paint')))];pebbles(b,[(-.17,.19,.05),(-.10,.31,.05),(-.16,.43,.045)]);paper(b,(x+w+.075,.255,z+.265),.9)
    if l>1:   # shelves with porcelain under a small roof, and bamboo poles
        for q in(-1,1):post(b,(.03+q*.13+.0,0,.46),.27,.013,'Red','Gold')
        for y in(.08,.17):block(b,(.03,y,.46),(.135,.007,.045),'Wood',9);[vase(b,(.03+(i-1)*.085,y+.007,.46),.40,*((('Porc','Paint'),('Red','Gold'))[(i+int(y*20))%2])) for i in range(3)]
        eaves(b,(.03,.275,.46),.185,.095,.055,.025);[rod(b,('Bamboo','Bamboo2')[i%2],[V(.54+.018*(i%3),0,-.02+.035*i),V(.49+.02*(i%2),.46+.04*(i%3),-.10+.045*i)],.014,.0060) for i in range(5)]
    if l>2:   # an upper floor and a water wheel
        small(b,x,z,.140,.115,.125,.12,.03+.33+.085,False);W=V(-.555,.17,-.22);[rod(b,'Wood',[W+V(q*.045,C(a)*.165,S(a)*.165) for a in np.linspace(0,2*np.pi,25)],.011,.0060) for q in(-1,1)];[rod(b,'Wood',[W+V(q*.045,0,0),W+V(q*.045,C(a)*.16,S(a)*.16)],.007,.0054) for q in(-1,1) for a in np.arange(6)*1.047];[block(b,W+V(0,C(a)*.155,S(a)*.155),(.050,.007+.018*abs(C(a)),.007+.018*abs(S(a))),'Red',7) for a in np.arange(12)*.5236];b.ball(W+V(-.055,0,0),(.022,.03,.03),'Gold',m=12);b.add(lambda p:np.maximum(boxy(p,(-.555,.018,-.20),(.085,.030,.27),8),-boxy(p,(-.555,.045,-.20),(.062,.035,.245),8)),(-.66,-.02,-.50),(-.45,.06,.10),'Stone',.0084,None,.28);block(b,(-.555,.026,-.20),(.064,.006,.246),'Water',8)
    return b
def market(l):
    b=Bag();w=[.26,.29,.30][l-1];block(b,(0,.015,-.27),(w+.12,.015,.26),'Stone',14);small(b,0,-.27,w,.185,[.29,.31,.31][l-1],.17,.03)
    L=[(-.05,.22,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.35,.20,.42,.25,'Cloth','Cloth2'),(.35,.20,.42,.25,'Roof','Cloth2')]
    for sx,sz,ww,d,c1,c2 in L:awning(b,sx,sz,ww,d,.28,c1,c2);[crate2(b,(sx+(i-1)*ww*.30,.166,sz+d*.27),.040,(('Fruit',),('Leaf','Bamboo'),('Red','Pink'))[(i+(sx>0))%3]) for i in range(3)]
    if l==1:post(b,(.36,0,.30),.36,.015,'Red','Gold');rod(b,'Red',[V(.36,.32,.30),V(.50,.32,.30)],.010,.0056);paper(b,(.48,.25,.30),1.15);vase(b,(.30,0,.40),.9);keg(b,(.45,.055,.12),.048,.055)
    pebbles(b,[(.12,.45,.05),(.04,.55,.045)] if l==1 else [(0,.10,.05),(.02,.24,.05),(-.02,.38,.045)])
    if l>1:[vase(b,(s*.17,0,.44),.8,*(('Porc','Paint') if s<0 else ('Red','Gold'))) for s in(-1,1)]
    if l>2:   # an upper floor, a gate and strings of lanterns
        small(b,0,-.27,.180,.120,.120,.13,.03+.31+.085,False)
        for s in(-1,1):post(b,(s*.215,0,.565),.40,.020,'Red','Gold')
        for y,k in((.33,.24),(.385,.27)):rod(b,'Red',[V(-k,y+.012,.565),V(0,y,.565),V(k,y+.012,.565)],.016,.0062)
        eaves(b,(0,.405,.565),.30,.075,.055,.030);plaque(b,(0,.358,.585),.9)
        for s in(-1,1):
            A,B2=V(s*.215,.36,.56),V(s*.60,.30,.36);post(b,(s*.60,0,.36),.31,.013,'Red','Gold');Q=[A*(1-t)+B2*t-V(0,.07*4*t*(1-t),0) for t in np.linspace(0,1,9)];rod(b,'Rope',Q,.0045,.0048);[paper(b,Q[i]-V(0,.028,0),.50,('Lamp','Glow')[i//2%2]) for i in(1,3,5,7)]
    return b
def drum(b,c,s=1):   # a big red drum on a stand
    c=V(*c);b.add(lambda p:np.maximum(np.hypot(p[...,0]-c[0],p[...,1]-c[1])-.105*s+.018*s*((p[...,2]-c[2])/(.075*s))**2,abs(p[...,2]-c[2])-.075*s),c-V(.12,.12,.09)*s,c+V(.12,.12,.09)*s,'Red',.0072,None,.28);[b.ball(c+V(0,0,q*.074*s),(.092*s,.092*s,.010*s),'Cloth2',(0,0,q),m=22) for q in(-1,1)];[b.ball(c+V(C(a)*.092*s,S(a)*.092*s,.070*s),(.008*s,)*3,'Gold',m=6) for a in np.arange(12)*.5236];[rod(b,'Wood',[c+V(q*.07*s,-.06*s,k*.05*s),V(c[0]+q*.10*s,0,c[2]+k*.07*s)],.012*s,.0056) for q in(-1,1) for k in(-1,1)]
def yard(l):
    b=Bag();block(b,(0,.012,0),(.50,.014,.47),'Sand',12);[block(b,(0,.014,s*.475),(.52,.018,.018),'Stone',12) or block(b,(s*.505,.014,0),(.018,.018,.49),'Stone',12) for s in(-1,1)]
    small(b,0,-.33,[.26,.30,.32][l-1],.13,[.23,.25,.26][l-1],.14,.02);fence(b,[(-.50,.02,.46),(-.50,.02,-.30)],.10);fence(b,[(.50,.02,.46),(.50,.02,-.30)],.10);fence(b,[(-.50,.02,.46),(-.17,.02,.46)],.10);fence(b,[(.50,.02,.46),(.17,.02,.46)],.10)
    for i,(x,z,h) in enumerate(((.18,.10,.14),(.29,.15,.19),(.22,.24,.10),(.33,.27,.15))):rod(b,'Wood',[V(x,0,z),V(x,h,z)],.022,.0062);b.ball((x,h+.002,z),(.023,.008,.023),'Red',m=12)   # poles to jump on
    dummy(b,(-.27,.02,.10),1.0,.3);target(b,(-.36,.17,-.10),.095,(.5,0,1))
    if l>1:
        drum(b,(.36,.20,-.07),.95);X0=-.33
        for q in(-1,1):post(b,(X0+q*.09,0,.34),.20,.012,'Red')
        for y in(.08,.17):rod(b,'Red',[V(X0-.10,y,.34),V(X0+.10,y,.34)],.009,.0054)
        [sword(b,(X0-.055+.055*i,.03,.350),(X0-.055+.055*i,.25,.335),.85) for i in range(3)];[banner2(b,(s*.50,.40,.46),.10,.20,'Cloth',lambda u,v:abs(np.hypot(u,v)-.024)-.007) or post(b,(s*.50,0,.455),.41,.012,'Red','Gold') for s in(-1,1)]
    if l>2:   # a gate and an upper floor
        small(b,0,-.33,.20,.080,.105,.11,.02+.26+.075,False)
        for s in(-1,1):post(b,(s*.165,0,.50),.36,.020,'Red','Gold');lion(b,(s*.26,0,.56),.95)
        for y in(.29,.345):rod(b,'Red',[V(-.20,y+.01,.50),V(0,y,.50),V(.20,y+.01,.50)],.015,.0062)
        eaves(b,(0,.365,.50),.25,.070,.055,.030);plaque(b,(0,.318,.520),.8);dummy(b,(-.10,.02,.0),.95,-.4)
    return b
def koi(b,c,s=1,sl='Gold',f2='Edge'):   # a carp that leaps out of the water
    c=V(*c);P=smooth([c+V(-.02,.02,-.03)*s,c+V(.06,.13,.02)*s,c+V(.05,.27,.03)*s,c+V(-.04,.38,.06)*s,c+V(-.10,.43,.12)*s],16);R=np.interp(np.linspace(0,1,16),[0,.15,.45,.75,.92,1],[.020,.055,.088,.082,.062,.044])*s;b.add(lambda p:sm(.01*s,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],R[:-1],R[1:])])-.003*np.cos(p[...,1]*120/s)*np.cos(p[...,0]*90/s),np.min(P,0)-.10*s,np.max(P,0)+.10*s,sl,.0082,None,.28);h=V(*P[-1]);d=h-P[-3];d/=np.linalg.norm(d);e=np.cross(d,V(0,1,0));e/=np.linalg.norm(e)
    for q in(-1,1):b.ball(h-d*.012*s+e*q*.050*s+V(0,.020,0)*s,(.022*s,)*3,'White',e*q,m=12);b.ball(h-d*.010*s+e*q*.066*s+V(0,.022,0)*s,(.012*s,)*3,'Dark',e*q,m=8);rod(b,f2,[h+d*.035*s+e*q*.020*s,h+d*.075*s+e*q*.050*s,h+d*.070*s+e*q*.085*s-V(0,.02,0)*s],[.008*s,.006*s,.003*s],.0052);fin(b,f2,V(*P[9])+e*q*.06*s,V(*P[9])+e*q*.17*s-V(0,.06,0)*s,.045*s,.009*s,d,.6,g=.0062)
    b.ball(h+d*.042*s,(.030*s,.024*s,.022*s),f2,d,m=12);k=np.cross(e,d);[fin(b,f2,V(*P[i])-k*R[i]*.7*-1,V(*P[i])+k*(R[i]+.050*s),.030*s,.008*s,e,.6,g=.0060) for i in(6,8,10)];[fin(b,f2,V(*P[0]),V(*P[0])+V(-.05*q-.07,.02+.05*(q>0),-.12)*s,.040*s,.009*s,(1,.2,-.4),.55,g=.0062) for q in(-1,1)]
def mon(l):
    b=Bag();y=0
    for i in range(l+1):r=.50-.085*i;block(b,(0,y+.034,0),(r,.036,r),('Stone2','Stone')[i%2],16);y+=.070
    if l==1:   # a bronze bell
        for s in(-1,1):post(b,(s*.23,y,0),.42,.022,'Red','Gold')
        rod(b,'Red',[V(-.28,y+.36,0),V(.28,y+.36,0)],.020,.0062);eaves(b,(0,y+.385,0),.33,.12,.085,.035);turn(b,'Bronze',(0,y+.06,0),[(0,.125),(.02,.120),(.10,.098),(.19,.085),(.225,.050),(.235,.02)],.0072);[turn(b,'Gold',(0,y+.06+k,0),[(0,r+.004),(.010,r+.004)],.0056) for k,r in((.030,.117),(.150,.091))];rod(b,'Gold',[V(0,y+.29,0),V(0,y+.35,0)],.012,.0056);rod(b,'Wood',[V(.13,y+.13,.12),V(.13,y+.13,.30)],.018,.0060) if 0 else None
    else:   # a golden carp above the waves
        turn(b,'Stone2',(0,y,0),[(0,.21),(.05,.20),(.07,.215),(.09,.215)],.0080,.003);turn(b,'Water',(0,y+.075,0),[(0,.195),(.018,.195)],.0074);s=1.05 if l==2 else 1.25;[rod(b,'Water',smooth([V(C(a)*.17,y+.09,S(a)*.17),V(C(a)*.21,y+.17,S(a)*.21),V(C(a+.25)*.17,y+.215,S(a+.25)*.17),V(C(a+.32)*.135,y+.180,S(a+.32)*.135)],9),list(np.linspace(.042,.014,9)),.0074) for a in np.arange(6)*1.047];[b.ball((C(a+.32)*.133,y+.178,S(a+.32)*.133),(.022,)*3,'White',m=8) for a in np.arange(6)*1.047];koi(b,(.02,y+.10,-.03),s)
    q=.43;C4=[(a,c) for a in(-1,1) for c in(-1,1)]
    if l<3:[(turn(b,'Stone',(a*q,.07,c*q),[(0,.045),(.02,.038),(.03,.018),(.14,.018),(.15,.045),(.165,.045)],.0062),block(b,(a*q,.07+.200,c*q),(.030,.034,.030),'Glow',7),eaves(b,(a*q,.07+.240,c*q),.065,.065,.045,.014)) for a,c in C4]
    else:   # a red gate behind it, lions and lanterns
        for s in(-1,1):post(b,(s*.33,.07,-.36),.86,.026,'Red','Gold');paper(b,(s*.24,.72,-.36),1.0);lion(b,(s*.36,.07,.40),1.25);[paper(b,(s*.24,.55,-.36),.7)]
        for y1,k in((.76,.40),(.86,.45)):rod(b,'Red',[V(-k,y1+.018,-.36),V(0,y1,-.36),V(k,y1+.018,-.36)],.024,.0068)
        eaves(b,(0,.895,-.36),.50,.12,.095,.050);plaque(b,(0,.812,-.330),1.35);[rod(b,'Red',[V(-.33,.62,-.36),V(.33,.62,-.36)],.016,.0060)]
    return b
BUILDS=[('hall','Pagoda',hall,N,('tea',.10,.62)),('work','Workshop',work,N,('starter',.12,.30)),('market','Market',market,N,('starter',.12,.50)),('yard','Training yard',yard,N,('warrior',.02,.22)),('mon','Monument',mon,N,('starter',.24,.58))]
if __name__=='__main__':publish_builds(BUILDS,'china')
