"""The five buildings of the Jungle realm"""
from build import *
from ships_jungle import idol as idolx,vines
from build_mushroom import awning
N=dict(Stone='#a5a48e',Stone2='#8a8b74',Moss='#6f9a3f',Wood='#8a6238',Trim='#6b4526',Iron='#59606b',Gold='#e8b53a',Brass='#e8b53a',Glow='#ffc84a',Straw='#d9b45c',Straw2='#c49a48',Sand='#d8c08a',Rope='#d9b77a',Cloth='#5fae4a',Cloth2='#f2e3b8',Emblem='#f2e3b8',Red='#d6452f',Blue='#2fa0a8',Pine='#e0a52f',White='#fffaf0',Bark='#6b4a2e',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f4ece6',Fruit='#f0803a',Leaf='#5fae4a',Leaf2='#8fc84a',Vein='#3a7a30',Bamboo='#c9a850',Bamboo2='#a88a3c',Dark='#1a1613',Water='#4fb8c8',Jade='#3fc08a',Petal='#e8537a')
def spin(b,f):   # turns what f makes: +x becomes +z
    q=Bag();f(q);join(b,q);k=len(q.L)
    for i in range(len(b.L)-k,len(b.L)):v,n,I,sl,w,bo=b.L[i];T=lambda a:np.stack([-a[:,2],a[:,1],a[:,0]],-1);b.L[i]=(T(v),T(n),I,sl,w,bo);b.F.pop(i,None)
def idol(b,c,s):c=V(*c);q=Bag();spin(q,lambda k:idolx(k,(0,0,0),s));join(b,q,c)
def torch(b,x,z,h=.26,y=0):cyl(b,'Trim',(x,y-.02,z),(x,y+h,z),.012,8,.016);turn(b,'Brass',(x,y+h,z),[(0,.018),(.018,.032),(.028,.030)],.0056);fire(b,'Fire',(x,y+h+.018,z),(x+.012,y+h+.125,z),.027,(.012,0,0),.0062);fire(b,'Core',(x+.004,y+h+.018,z+.010),(x+.010,y+h+.080,z+.012),.016,g=.0056)
def thatchr(b,c,rx,rz,h,layers=2):   # a straw roof in layers
    c=V(*c)
    for i in range(layers):k=1-.34*i;thatch(b,('Straw','Straw2')[i%2],c+V(0,h*.33*i,0),rx*k,rz*k,h*(1-.33*i));A=np.linspace(0,2*np.pi,25);rod(b,'Rope',[c+V(C(a)*rx*k*.80,h*.33*i+h*(1-.33*i)*.20,S(a)*rz*k*.80) for a in A],.0065,.0058)
    b.ball(c+V(0,h+.004,0),(.030,.024,.030),'Rope',m=10)
def leafs(b,c,s=1,n=5,sl=('Leaf','Leaf2')):   # broad leaves at the foot of a wall
    from plants import blade
    c=V(*c)
    for i in range(n):a=i*2*np.pi/n+c[0]*7;d=V(C(a),0,S(a));blade(b,sl[i%2],[c,c+d*.05*s+V(0,.075*s,0),c+d*.115*s+V(0,.095*s,0),c+d*.175*s+V(0,.055*s,0)],.040*s,(0,1,0),.2,.8)
def vine2(b,P,n=6):
    Q=smooth(P,18);rod(b,'Moss',Q,.0075,.0056)
    from plants import blade
    [blade(b,'Leaf',[Q[i],V(*Q[i])+V(.018*(-1)**i,-.010,.016),V(*Q[i])+V(.030*(-1)**i,-.036,.022)],.015,(0,0,1)) for i in range(1,18,max(1,18//n))]
def hut(b,x,z,r,h,y=0,rh=.24,cols=8):   # a round bamboo hut with a straw roof
    turn(b,'Bamboo',(x,y,z),[(0,r),(h,r*.96)],.0080,.004,.28,18);[turn(b,'Bamboo2',(x,y+k,z),[(0,r+.008),(.016,r+.008)],.0062) for k in(.02,h*.55)];thatchr(b,(x,y+h-.05,z),r*1.62,r*1.62,rh);door(b,(x,y+.004,z+r*1.0),.135,.215);[pane(b,(x+S(a)*r,y+h*.56,z+C(a)*r),(S(a),0,C(a)),.036) for a in(-.95,.95)]
def moss2(b,c,r):b.add(lambda p:ell(p,c,r)+shag(p,60,.007),V(*c)-V(*r)-.02,V(*c)+V(*r)+.02,'Moss',.0085,None,.22)
def hall(l):   # half size: a stepped pyramid
    b=Bag();n=[3,4,5][l-1];w0=[.46,.52,.56][l-1];h=[.120,.120,.118][l-1];dw=w0*[.17,.150,.135][l-1];y=0
    for i in range(n):
        w=w0-dw*i;b.add(lambda p:boxy(p,(0,y+h/2,0),(w,h/2+.004,w),14)+.0045*np.clip(1-abs(S(p[...,1]*np.pi/(h/2)))*6,0,1)+.0035*np.clip(1-abs(S((p[...,0]+p[...,2])*np.pi/.095+np.floor(p[...,1]/(h/2))*1.6))*9,0,1),(-w-.02,y-.01,-w-.02),(w+.02,y+h+.01,w+.02),('Stone','Stone2')[i%2],.0100,None,.24)
        for k,(a,c) in enumerate(((1,.3),(-.5,1),(-1,-.6),(.7,-1))):
            if (i+k)%2==0:moss2(b,(a*w*.9 if abs(a)==1 else a*w,y+h,c*w*.9 if abs(c)==1 else c*w),(.075,.022,.075))
        y+=h
    m=n*2;[slab(b,'Stone',(-.115,0,w0-dw*n*j/m-.005+.0),(.115,h/2*(j+1),w0+.060-dw*n*j/m)) for j in range(m)] if 0 else [slab(b,('Stone2','Stone')[j%2],(-.110,h/2*j,-.05),(.110,h/2*(j+1),w0+.075-dw/2*j)) for j in range(m)]
    for s in(-1,1):rod(b,'Stone',[V(s*.135,.03,w0+.080),V(s*.135,y+.02,w0+.080-dw*n)],.030,.0084);torch(b,s*.135,w0+.105,.20)
    t=w0-dw*n+.02;block(b,(0,y+.095,-.02),(t*.80,.095,t*.72),'Stone',9);door(b,(0,y,-.02+t*.72),.095,.150);block(b,(0,y+.205,-.02),(t*.96,.022,t*.88),'Stone2',10);[b.ball((s*t*.55,y+.105,-.02+t*.72+.004),(.026,.026,.010),'Glow',m=12) for s in(-1,1)]
    if l==1:thatchr(b,(0,y+.215,-.02),t*1.25,t*1.18,.16)
    else:b.ball((0,y+.330,-.02),(.095,.095,.022),'Gold',m=26);b.ball((0,y+.330,0),(.050,.050,.014),'Core',m=18);[fin(b,'Gold',V(0,y+.330,-.02)+V(C(a),S(a),0)*.085,V(0,y+.330,-.02)+V(C(a),S(a),0)*.150,.024,.012,(0,0,1),.7,g=.0062) for a in np.arange(12)*.5236]
    for s in(-1,1):leafs(b,(s*(w0*.70),0,w0+.05),.8);leafs(b,(s*(w0+.04),0,-.1),.8)
    vine2(b,[(.26,y*.62,w0*.55),(.28,y*.45,w0*.78),(.25,y*.22,w0*.95),(.29,.03,w0+.02)],7)
    if l>1:[idol(b,(s*.31,.145,w0+.045),.95) for s in(-1,1)]
    if l>2:   # water falls down one side, jade and gold on the steps
        P=[]
        for i in range(n-1,-1,-1):w=w0-dw*i;P+=[V(-.40+.03*i,h*(i+1)+.004,w-.06) if i<n-1 else V(-.27,h*(i+1)+.004,w-.05),V(-.40+.03*i,h*(i+1)-.006,w+.012)]
        P+=[V(-.40,.012,w0+.03),V(-.42,.006,w0+.10)];rod(b,'Water',P,.030,.0080);[b.ball((-.42+.05*C(a),.008,w0+.09+.045*S(a)),(.030,.010,.030),'White' if i%2 else 'Water',m=9) for i,a in enumerate(np.arange(6)*1.047)]
        for i in(1,2,3):w=w0-dw*i;[b.ball((q*w*.86,h*(i+1)+.018,w*.88),(.020,.024,.020),('Jade','Gold')[i%2],m=10) for q in((-1,1) if i!=1 else (1,))]
        for s in(-1,1):torch(b,s*(w0-dw*2)*.86,-(w0-dw*2)*.0+.10,.13,h*3)
    return b
def work(l):
    b=Bag();x,z=-.17,-.16;H=[.0,.02,.06][l-1]
    for a in np.arange(6)*1.047+.3:cyl(b,'Trim',(x+C(a)*.22,-.02,z+S(a)*.22),(x+C(a)*.22,.10+H,z+S(a)*.22),.018)
    turn(b,'Wood',(x,.09+H,z),[(0,.300),(.028,.300)],.0082);hut(b,x,z,[.205,.215,.225][l-1],[.24,.27,.29][l-1],.118+H,.24);[slab(b,('Wood','Cut')[i%2],(x-.075,.030*i+(H*.25*i),z+.30),(x+.075,.030*(i+1)+(H*.25*(i+1)),z+.415-.030*i)) for i in range(4)]
    turn(b,'Bark',(.31,0,.30),[(-.01,.080),(.02,.070),(.115,.064)],.0066,.003);turn(b,'Cut',(.31,.113,.30),[(0,.060),(.007,.058)],.0060);anvil2(b,(.30,.120,.30),.9);hammer2(b,(.42,.02,.40),(.36,.25,.34),1.05);logs(b,(-.48,0,.28),3,.10,.032,(.3,0,1));leafs(b,(-.55,0,-.02),.8);leafs(b,(.16,0,-.42),.9)
    k=V(.36,0,-.22);turn(b,'Stone2',k,[(0,.115),(.05,.105),(.09,.115),(.10,.100)],.0076,.005);b.ball(k+V(0,.095,0),(.080,.020,.080),'Fire',m=14);[fire(b,('Fire','Core')[i%2],k+V(C(a)*.03,.09,S(a)*.03),k+V(C(a)*.045,.21-.03*(i%2),S(a)*.045),.026,(.01,0,0)) for i,a in enumerate(np.arange(4)*1.571)]
    if l>1:   # a roof over the fire and a drying rack
        for a,c in((-1,-1),(1,-1),(-1,1),(1,1)):cyl(b,'Bamboo',(k[0]+a*.15,-.02,k[2]+c*.15),(k[0]+a*.14,.36,k[2]+c*.14),.014)
        thatchr(b,k+V(0,.33,0),.24,.24,.17,2);[cyl(b,'Bamboo2',(.02+q*.0,-.02,.42+q*.10),(.02,.27,.42+q*.02),.011) for q in(-1,1)];[cyl(b,'Bamboo2',(-.20,-.02,.46+q*.08),(-.20,.27,.46+q*.02),.011) for q in(-1,1)] if 0 else None;cyl(b,'Bamboo',(.02,.26,.42),(.56,.26,.10),.010);[fin(b,('Leaf2','Red','Pine')[i%3],(.10+.11*i,.255,.375-.065*i),(.10+.11*i,.135,.375-.065*i),.030,.007,(.5,0,.85),.7,g=.0060) for i in range(4)];cyl(b,'Bamboo2',(.56,-.02,.10),(.56,.27,.10),.012)
    if l>2:   # a lookout hut higher up with a ladder
        X,Z=.02,-.34;cyl(b,'Bark',(X,-.02,Z),(X,.66,Z),.052,10,.042);turn(b,'Wood',(X,.62,Z),[(0,.175),(.022,.175)],.0076);hut(b,X,Z,.115,.155,.642,.165);[cyl(b,'Rope',(X+q*.034+.13,-.0,Z+.19),(X+q*.034+.10,.64,Z+.13),.0065,6) for q in(-1,1)];[cyl(b,'Bamboo2',(X-.036+.13-.0033*i,.07*i+.05,Z+.19-.0066*i),(X+.036+.13-.0033*i,.07*i+.05,Z+.19-.0066*i),.0062,6) for i in range(9)];vine2(b,[(X-.10,.62,Z+.12),(X-.14,.45,Z+.16),(X-.10,.30,Z+.15)],5);torch(b,.54,.40,.22)
    return b
def market(l):
    b=Bag();hut(b,0,-.28,[.21,.225,.235][l-1],[.26,.29,.31][l-1],.0,[.25,.27,.28][l-1])
    L=[(-.04,.22,.46,.24)] if l==1 else [(-.36,.18,.42,.25),(.36,.18,.42,.25)]
    for i,(sx,sz,w,d) in enumerate(L):
        for a,c in((-1,-1),(1,-1),(-1,1),(1,1)):cyl(b,'Bamboo',(sx+a*w*.46,-.02,sz+c*d*.44),(sx+a*w*.46,.29,sz+c*d*.44),.013)
        thatchr(b,(sx,.265,sz),w*.66,d*.80,.15,2);block(b,(sx,.075,sz+d*.28),(w*.44,.075,d*.12),'Bamboo2',8);block(b,(sx,.155,sz+d*.28),(w*.49,.012,d*.17),'Trim',8);[crate2(b,(sx+(j-1)*w*.30,.166,sz+d*.27),.040,(('Fruit','Red'),('Leaf2','Pine'),('Petal','Pine'))[(j+i)%3]) for j in range(3)]
    keg(b,(.40 if l==1 else .0,.055,.22 if l==1 else .47),.048,.055);leafs(b,(-.42,0,-.22),1.0);leafs(b,(.42,0,-.25),1.0);pebbles(b,[(.10,.47,.05),(.03,.57,.045)] if l==1 else [(0,.04,.05),(.02,.18,.05),(-.02,.32,.045)])
    if l==1:idol(b,(.36,.14,.42),.75)
    if l>1:   # a parrot on a perch
        for s in((-1,1) if l>2 else (1,)):
            o=V(s*.155,0,.40);cyl(b,'Bamboo2',o-V(0,.02,0),o+V(0,.27,0),.011);cyl(b,'Bamboo2',o+V(-.055,.27,0),o+V(.055,.27,0),.009);q=o+V(0,.285,0);sl=('Red','Blue')[s<0];b.add(lambda p:sm(.012,ell(p,q+V(0,.045,0),(.030,.045,.028)),ell(p,q+V(0,.095,.008),(.027,.026,.027)),cone(p,q+V(0,.02,-.015),q+V(0,-.075,-.040),.018,.006)),q-V(.05,.10,.07),q+V(.05,.14,.06),sl,.0060,None,.3);fin(b,'Pine',q+V(0,.098,.030),q+V(0,.080,.052),.012,.010,(1,0,0),.6,g=.0052);[(b.ball(q+V(e*.018,.103,.022),(.007,)*3,'White',m=7),b.ball(q+V(e*.021,.104,.026),(.0036,)*3,'Dark',m=6),fin(b,('Pine','Leaf')[s>0],q+V(e*.028,.070,.0),q+V(e*.034,-.005,-.022),.018,.007,(1,0,0),.6,g=.0054)) for e in(-1,1)]
    if l>2:   # a second roof, tall masks and lights
        turn(b,'Bamboo',(0,.49,-.28),[(0,.105),(.09,.100)],.0076,.003,.28,12);thatchr(b,(0,.56,-.28),.185,.185,.175,2);[pane(b,(S(a)*.105,.535,-.28+C(a)*.105),(S(a),0,C(a)),.024) for a in(-.6,.6)]
        for s in(-1,1):
            A,B2=V(s*.155,.29,.40),V(s*.57,.29,.29);Q=[A*(1-t)+B2*t-V(0,.07*4*t*(1-t),0) for t in np.linspace(0,1,9)];rod(b,'Rope',Q,.0045,.0048);[b.ball(Q[i]-V(0,.02,0),(.018,.022,.018),('Glow','Petal')[i%4==1],m=9) for i in(1,3,5,7)];torch(b,s*.60,.42,.24);idol(b,(s*.44,.13,-.44),.85)
    return b
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.60
    for i in range(15):
        a=np.pi/2+.52+i*(2*np.pi-1.04)/14;o=V(C(a)*R,0,S(a)*R);cyl(b,('Bark','Wood')[i%2],o-V(0,.02,0),o+V(0,.13+.05*((i*3)%3),0),.030,9);cyl(b,'Cut',o+V(0,.128+.05*((i*3)%3),0),o+V(0,.136+.05*((i*3)%3),0),.026,9)
    rod(b,'Moss',[V(C(a)*R,.10+.012*S(a*9),S(a)*R) for a in np.linspace(np.pi/2+.52,np.pi/2+2*np.pi-.52,37)],.012,.0064)
    hut(b,-.24,-.30,.145,.21,0,.20) if l<3 else None;target(b,(.24,.17,-.30),.115,(-.4,0,1));dummy(b,(-.30,0,.12),1.05,.3)
    for s in(-1,1):cyl(b,'Bamboo',(.34+s*.0,-.02,.10+s*.10),(.34,.36,.10+s*.02),.013)   # a swinging log
    for s in(-1,1):cyl(b,'Bamboo',(.12,-.02,.16+s*.10),(.12,.36,.16+s*.02),.013) if 0 else None
    rod(b,'Rope',[V(.34,.35,.10),V(.28,.18,.13)],.006,.0052);b.add(lambda p:np.maximum(np.hypot(p[...,0]-.27,p[...,1]-.16)-.038,abs(p[...,2]-.135)-.085),(.22,.11,.04),(.32,.21,.23),'Bark',.0066,None,.3);[b.ball((.27,.16,.135+s*.084),(.034,.034,.006),'Cut',(0,0,s),m=14) for s in(-1,1)]
    if l>1:
        dummy(b,(.02,0,-.08),.95,-.4);X0=.02
        for q in(-1,1):cyl(b,'Bamboo2',(X0+q*.11,-.02,-.44),(X0+q*.11,.24,-.44),.013)
        [cyl(b,'Bamboo2',(X0-.13,y,-.44),(X0+.13,y,-.44),.009,7) for y in(.09,.20)];[(cyl(b,'Wood',(X0-.075+.05*i,0,-.41),(X0-.075+.05*i,.33,-.43),.0068,6),fin(b,'Iron',(X0-.075+.05*i,.32,-.43),(X0-.075+.05*i,.39,-.435),.016,.007,(0,0,1),.6,g=.0050),b.ball((X0-.075+.05*i,.315,-.43),(.011,.011,.011),('Red','Blue')[i%2],m=7)) for i in range(4)];[torch(b,s*.33,.55,.26) for s in(-1,1)]
    if l>2:   # carved poles as a gate, a tree house and masks
        for s in(-1,1):
            for j in range(2):idol(b,(s*.25,.15+.235*j,.545),.72) if j==1 else (block(b,(s*.25,.13,.545),(.075,.13,.055),'Stone2',6),b.ball((s*.25-.030,.165,.602),(.016,.020,.008),'Glow',m=9),b.ball((s*.25+.030,.165,.602),(.016,.020,.008),'Glow',m=9),block(b,(s*.25,.085,.600),(.045,.018,.008),'Dark',5))
        block(b,(0,.495,.545),(.36,.024,.040),'Wood',8);[fin(b,('Red','Pine','Blue')[i%3],((i-3)*.050,.515,.545),((i-3)*.062,.63-.012*abs(i-3),.535),.022,.007,(0,0,1),.6,g=.0058) for i in range(7)]
        X,Z=-.24,-.30;cyl(b,'Bark',(X,-.02,Z),(X,.44,Z),.060,11,.046);turn(b,'Wood',(X,.40,Z),[(0,.200),(.024,.200)],.0078);hut(b,X,Z,.135,.175,.424,.19);[cyl(b,'Rope',(X+q*.034+.10,0,Z+.22),(X+q*.034+.06,.42,Z+.17),.0065,6) for q in(-1,1)];[cyl(b,'Bamboo2',(X-.036+.10-.006*i,.07*i+.05,Z+.22-.008*i),(X+.036+.10-.006*i,.07*i+.05,Z+.22-.008*i),.0062,6) for i in range(6)]
    leafs(b,(-.60,0,-.20),.7);leafs(b,(.58,0,-.28),.7);return b
def mon(l):
    b=Bag();y=0
    for i in range(l+1):
        r=.52-.095*i;b.add(lambda p:boxy(p,(0,y+.036,0),(r,.038,r),12)+.0035*np.clip(1-abs(S((p[...,0]+p[...,2])*np.pi/.12+i))*9,0,1),(-r-.02,y-.01,-r-.02),(r+.02,y+.085,r+.02),('Stone2','Stone')[i%2],.0100,None,.24);moss2(b,(((-1)**i)*r*.8,y+.074,r*.75),(.09,.018,.07));y+=.072
    s=[1.35,1.75,2.15][l-1];idol(b,(0,y+.150*s,-.02),s)
    if l>1:   # gold on the face, and a jade necklace
        [b.ball((q*.028*s*1.8,y+.195*s,-.02+.078*s),(.014*s,.018*s,.007*s),'Jade',m=12) for q in(-1,1)];[b.ball((C(a)*.105*s,y+.040*s-S(a)*.022*s,-.02+.066*s),(.014*s,)*3,('Jade','Gold')[i%2],m=9) for i,a in enumerate(np.linspace(.25,np.pi-.25,7))]
    [torch(b,a*.42,c*.42,.24,.07) for a,c in((-1,1),(1,1))+(((-1,-1),(1,-1)) if l>1 else ())];[leafs(b,(a*.56,0,c),.85) for a,c in((-1,.1),(1,-.1))]
    vine2(b,[(.115*s,y+.26*s,-.02),(.130*s,y+.14*s,.02),(.120*s,y+.02,.04)],5)
    if l>2:   # a ring of carved stones and a stone arch
        for s2 in(-1,1):block(b,(s2*.40,.46,-.34),(.055,.40,.055),'Stone2',7);block(b,(s2*.40,.46,-.34),(.066,.020,.066),'Moss',7);b.ball((s2*.40,.62,-.282),(.028,.028,.010),'Glow',m=12)
        block(b,(0,.895,-.34),(.50,.050,.070),'Stone',8);moss2(b,(-.2,.945,-.34),(.16,.022,.07));vine2(b,[(-.30,.86,-.27),(-.27,.70,-.26),(-.31,.55,-.27)],6);vine2(b,[(.28,.86,-.27),(.25,.74,-.26),(.28,.62,-.27)],5);b.ball((0,.985,-.34),(.070,.070,.018),'Gold',m=20);[fin(b,'Gold',V(0,.985,-.34)+V(C(a),S(a),0)*.062,V(0,.985,-.34)+V(C(a),S(a),0)*.115,.018,.010,(0,0,1),.7,g=.0058) for a in np.arange(10)*.628]
    return b
BUILDS=[('hall','Jungle Pyramid',hall,N,('explorer',.21,.66)),('work','Workshop',work,N,('starter',.10,.36)),('market','Market',market,N,('starter',.24,.50)),('yard','Training yard',yard,N,('jaguar',.03,.24)),('mon','Monument',mon,N,('starter',.20,.60))]
if __name__=='__main__':publish_builds(BUILDS,'jungle')
