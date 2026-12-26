"""The five buildings of the Volcano forge realm"""
from build import *
from build_mushroom import awning
from build_desert import merlons
from build_viking import panel3
from ships_volcano import cells,rocky,gear,coal
N=dict(Rock='#4b4249',Rock2='#5f5560',Brick='#8a5c50',Brick2='#724a42',Roof='#a83a28',Roof2='#8c2c20',Wood='#6e4b38',Trim='#4d5560',Iron='#6b7480',Iron2='#4d5560',Stone='#6f6570',Stone2='#5a515a',Gold='#e0a03a',Brass='#e0a03a',Glow='#ffd060',Lava='#ff5414',Fire='#ffab2e',Core='#fff0a0',Coal='#2a252c',Steam='#f0e8e4',Sand='#7a6a62',Rope='#c9a878',Cloth='#d8482c',Cloth2='#f3dfc0',Emblem='#ffc84a',Red='#d8432f',White='#fff6ec',Straw='#c9a060',Bark='#4a3a34',Cut='#c49a6c',Gem='#ff8a3a',Gem2='#8a5ad8',Gem3='#3fc0b0',Dark='#171316',Water='#4fa8c0',Dragon='#c8402a',Belly='#ffb04a',Bone='#f0dfc0',Leaf='#e8632c')
def wall(b,x,z,w,d,h,y=0,sl='Rock',teeth=True,batter=.12):   # a stone keep that leans in a little, with block lines
    f=lambda p:(lambda k:np.maximum(np.maximum(abs(p[...,0]-x)-w+k,abs(p[...,2]-z)-d+k),abs(p[...,1]-y-h/2)-h/2))((p[...,1]-y)*batter)*.95
    b.add(lambda p:f(p)+.0045*np.clip(1-abs(((p[...,1]-y)/.062%1)-.5)*10,0,1)+.0035*np.clip(1-abs(((p[...,0]+p[...,2])/.13+np.floor((p[...,1]-y)/.062)*.5)%1-.5)*14,0,1),(x-w-.02,y-.01,z-d-.02),(x+w+.02,y+h+.01,z+d+.02),sl,.0105,None,.22)
    k=h*batter;slab(b,'Iron2',(x-w+k-.022,y+h-.012,z-d+k-.022),(x+w-k+.022,y+h+.016,z+d-k+.022));teeth and merlons(b,x,z,w-k,d-k,y+h+.012,.034,.044,'Rock2')
def tower(b,x,z,r,h,y=0,roof=True,win=True,fr=(0,)):   # a round tower with a pointed iron roof
    turn(b,'Rock2',(x,y,z),[(-.01,r*1.20),(h*.10,r*1.08),(h*.80,r*.94),(h*.83,r*1.18),(h,r*1.18)],.0092,.003,.24);[turn(b,'Iron2',(x,y+h*k,z),[(0,r*1.12),(.016,r*1.10)],.0068) for k in(.12,.60)]
    if roof:turn(b,'Roof',(x,y+h,z),[(-.012,r*1.42),(.012,r*1.40),(r*.8,r*.86),(r*1.7,r*.40),(r*2.6,.008)],.0086,0,.26);[ribs1(b,x,y+h,z,r,a) for a in np.arange(8)*.785];b.ball((x,y+h+r*2.62,z),(.018,.024,.018),'Gold',m=10)
    else:[slab(b,'Rock2',(x+C(a)*r*1.08-.014,y+h-.01,z+S(a)*r*1.08-.014),(x+C(a)*r*1.08+.014,y+h+.036,z+S(a)*r*1.08+.014)) for a in np.arange(8)*.785];[fire(b,('Fire','Core')[i],(x,y+h-.01,z+.012*i),(x+.015-.02*i,y+h+.15-.06*i,z+.012*i),.050-.018*i,(.014,0,0)) for i in(0,1)]
    win and [glowin(b,(x+S(a)*r*.985,y+h*.42,z+C(a)*r*.985),r*.34,(S(a),0,C(a))) for a in fr]
def ribs1(b,x,y,z,r,a):Q=[(r*1.41,.014),(r*.88,r*.8),(r*.42,r*1.7),(.012,r*2.55)];[cyl(b,'Iron2',(x+C(a)*q0,y+h0,z+S(a)*q0),(x+C(a)*q1,y+h1,z+S(a)*q1),.0065,5) for (q0,h0),(q1,h1) in zip(Q[:-1],Q[1:])]
def glowin(b,c,s,n=(0,0,1)):   # a glowing arrow slit
    c=V(*c);n=V(*n);x=np.cross(V(0,1,0),n);panel3(b,'Iron2',c,x*s*.95,V(0,s*1.65,0),n*.010);panel3(b,'Glow',c+n*.003,x*s*.62,V(0,s*1.32,0),n*.010);panel3(b,'Iron2',c+n*.006,x*s*.10,V(0,s*1.3,0),n*.010);panel3(b,'Iron2',c+n*.006,x*s*.6,V(0,s*.12,0),n*.010)
def flow(b,P,r=.030,m=12):   # a stream of lava with a bright middle
    P=smooth(P,m);rod(b,'Lava',P,r,.0080);rod(b,'Fire',[V(*q)+V(0,r*.42,r*.40) for q in P],r*.62,.0070);[b.ball(V(*P[i])+V(.35*r*(-1)**i,r*.85,r*.85),(r*.28,)*3,'Core',m=7) for i in range(2,m-1,3)]
def gate(b,c,w,h):   # a big door in a stone arch, with iron bars and rivets
    c=V(*c);door(b,c,w,h,wood='Wood',frame='Rock2');[b.ball(c+V(C(a)*w*.60,h-w/2+S(a)*w*.60,.034),(.010,)*3,'Gold',m=7) for a in np.linspace(0,np.pi,7)]
def fumes(b,x,y,z,s=1):puffs(b,'Steam',[(x,y+.03*s,z,.034*s),(x-.03*s,y+.095*s,z+.01,.046*s),(x-.075*s,y+.175*s,z,.056*s)],.03,.0086)
def chimney(b,x,z,y,h,r=.045):turn(b,'Brick2',(x,y,z),[(0,r*1.15),(h*.86,r),(h*.87,r*1.25),(h,r*1.25)],.0076,.002);turn(b,'Lava',(x,y+h-.012,z),[(0,r*.9),(.014,r*.9)],.0064);fumes(b,x,y+h+.01,z,r/.05)
def torchv(b,c,s=1):c=V(*c);turn(b,'Iron2',c,[(0,.036*s),(.014*s,.014*s),(.12*s,.014*s),(.14*s,.050*s),(.165*s,.054*s)],.0064);[fire(b,('Fire','Core')[i],c+V(0,.15*s,.010*i),c+V(.012*(1-i),.28*s-.06*s*i,.010*i),(.034-.013*i)*s,(.010,0,0)) for i in(0,1)]
def hall(l):   # half size: a castle that is also a forge
    b=Bag();w=[.29,.31,.33][l-1];d=w*.86;h=[.32,.38,.42][l-1];b.ball((0,-.004,.02),(.63,.034,.63),'Rock',m=34);Y=.018
    wall(b,0,-.06,w,d,h,Y);zf=-.06+d;t=Y+h;k=h*.12;gate(b,(0,Y+.008,zf-.012),.160,.235);[glowin(b,(s*w*.62,Y+h*.50,zf-h*.5*.12+.004),.034) for s in(-1,1)];[glowin(b,(s*(w-h*.06+.004),Y+h*.55,-.06+q),.032,(s,0,0)) for s in(-1,1) for q in(-.12,.10)]
    slab(b,'Iron2',(-.13,Y+.265,zf-.05),(.13,Y+.285,zf+.045));[cyl(b,'Iron2',(s*.11,Y+.275,zf+.035),(s*.11,Y+.33,zf-.035),.006,5) for s in(-1,1)]
    for s in(-1,1):tower(b,s*(w+.01),zf-.03,.078,[.40,.50,.58][l-1],.0,True,True,(0,s*1.57))
    if l>1:[tower(b,s*(w-.0),-.06-d+.02,.066,[0,.44,.52][l-1],.0,l>2,False) for s in(-1,1)]
    # the forge on top: a bowl of lava that runs down
    q=[.105,.120,.135][l-1];H=[.07,.15,.20][l-1];turn(b,'Brick',(0,t,-.10),[(0,q*1.25),(H,q*1.02),(H+.012,q*1.30),(H+.075,q*1.45)],.0092,.003);T=t+H+.066;b.ball((0,T,-.10),(q*1.30,.020,q*1.30),'Lava',m=24);[b.ball((C(a)*q*.6*r,T+.014,-.10+S(a)*q*.6*r),(.024,.010,.024),('Fire','Core')[i%2],m=9) for i,(a,r) in enumerate(((0,1),(1.3,1.3),(2.7,.9),(4,1.4),(5.2,1.1)))];[fire(b,('Fire','Core')[i%2],(-.05+.05*i,T,-.10),(-.045+.05*i,T+.13-.03*(i%2),-.10),.034-.006*(i%2),(.012,0,0)) for i in range(3)]
    if l>1:
        for s in((-1,1) if l>2 else (1,)):X=s*w*.60;flow(b,[(s*q*.95,T+.004,-.05),(s*q*1.36,T-.01,-.02),(s*(q*1.38+.02),t+.05,.02),(X-.0,t+.050,zf-k-.02),(X,t+.02,zf-k+.045),(X+.0,Y+h*.45,zf+.040),(X,.045,zf+.070),(X+s*.05,.024,zf+.17),(X+s*.02,.020,zf+.28)],.026,17)
        [gear(b,(s*.215,t+.115,zf-k-.05) if 0 else (0,Y+.355,zf-.018),.052,1,'Brass',9,.013) for s in(1,)];b.ball((0,.004,.40),(.46,.026,.16),'Lava',m=26) if 0 else None
    if l>2:   # a lava moat with a bridge, smoke stacks and banners
        A=np.linspace(np.pi*.5+.30,np.pi*2.5-.30,30);rod(b,'Lava',[V(C(a)*.565,.020,.02+S(a)*.545) for a in A],.036,.0095);[b.ball((C(a)*.565,.052,.02+S(a)*.545),(.020,.008,.020),('Fire','Core')[i%2],m=8) for i,a in enumerate(A[1::3])]
        [chimney(b,s*.16,-.06-d+.075,t,.24,.040) for s in(-1,1)];[banner2(b,(s*.155,Y+.345,zf+.022),.070,.16,'Cloth',lambda u,v:np.maximum(abs(u)*1.7+v-.026,-v-.022)) for s in()]
    for s in(-1,1):torchv(b,(s*.145,.022,zf+.12),1.0)
    coal(b,(-.44,.02,.30),.075,.07,9);pebbles(b,[(0,zf+.12,.045),(.02,zf+.24,.040)],'Stone');return b
def brickhouse(b,x,z,w,d,h,rh,seed=0,roof='Roof'):   # a brick house with an iron roof
    b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]-x)-w,abs(p[...,2]-z)-d),abs(p[...,1]-h/2)-h/2)+.0040*np.clip(1-abs((p[...,1]/.045%1)-.5)*8,0,1)+.0035*np.clip(1-abs(((p[...,0]+p[...,2])/.10+np.floor(p[...,1]/.045)*.5)%1-.5)*12,0,1),(x-w-.02,-.01,z-d-.02),(x+w+.02,h+.01,z+d+.02),'Brick',.0095,None,.24)
    for i in range(7):   # the ends under the roof
        t0,t1=i/7,(i+1)/7;[slab(b,'Brick2',(x-w*(1-t1),h+rh*t0-.002,z+s*(d-.015)-.012),(x+w*(1-t1),h+rh*t1-.002,z+s*(d-.015)+.012)) for s in(-1,1)]
    for s in(-1,1):e=V(x+s*(w+.045),h-.040*rh/w,z-d-.045);a=V(x,h+rh+.004,z-d-.045);panel(b,roof,a,e,V(0,0,2*d+.09),.022);ribs(b,'Roof2',a+V(0,.010,0),e+V(0,.010,0),V(0,0,2*d+.09),5,.010)
    cyl(b,'Iron2',(x,h+rh+.012,z-d-.05),(x,h+rh+.012,z+d+.05),.017,8);[cyl(b,'Iron2',(x+a*w,0,z+c*d),(x+a*w,h,z+c*d),.016,7) for a in(-1,1) for c in(-1,1)]
def bigforge(b,x,z,s=1):   # an open oven with a hood
    block(b,(x,.075*s,z),(.115*s,.078*s,.100*s),'Brick2',9);b.ball((x,.155*s,z+.01),(.085*s,.022*s,.070*s),'Lava',m=14);[fire(b,('Fire','Core')[i%2],(x+(-.035+.035*i)*s,.15*s,z+.02),(x+(-.03+.035*i)*s,(.25-.025*(i%2))*s,z+.02),.024*s,(.01,0,0)) for i in range(3)];[cyl(b,'Iron2',(x+a*.095*s,.15*s,z+c*.08*s),(x+a*.085*s,.30*s,z+c*.07*s),.010,6) for a in(-1,1) for c in(-1,1)];turn(b,'Iron',(x,.29*s,z),[(0,.125*s),(.02,.120*s),(.10*s,.050*s),(.24*s,.042*s),(.245*s,.054*s),(.275*s,.054*s)],.0076);fumes(b,x,.57*s,z,.95)
def cart(b,c,s=1,goods=('Gem','Gem2','Gem3'),a=0):   # a mine cart on rails
    def f(q):
        [cyl(q,'Iron',(-.20,.012,z),(.20,.012,z),.008,6) for z in(-.055,.055)];[slab(q,'Wood',(x-.014,-.004,-.085),(x+.014,.008,.085)) for x in np.linspace(-.17,.17,5)];[(b_:=q.ball((x,.036,z),(.028,.028,.012),'Iron2',(0,0,1),m=14)) for x in(-.065,.065) for z in(-.062,.062)]
        q.add(lambda p:(lambda k:np.maximum(np.maximum(np.maximum(abs(p[...,0])-.090-k,abs(p[...,2])-.058-k),abs(p[...,1]-.098)-.052),-np.maximum(np.maximum(abs(p[...,0])-.076-k,abs(p[...,2])-.044-k),.07-p[...,1])))((p[...,1]-.05)*.25)*.95,(-.13,.03,-.10),(.13,.16,.10),'Wood',.0070,None,.28);[slab(q,'Iron2',(x-.009,.046,-.085),(x+.009,.152,.085)) for x in(-.075,.075)] if 0 else None
        for i in range(8):t=i*2.4;r=.050*np.sqrt(i/8);gem(q,goods[i%len(goods)],(C(t)*r,.125,S(t)*r*.7),(C(t)*r*1.5,.195+.012*(i%3),S(t)*r*1.0),.016) if goods[0]!='Coal' else q.ball((C(t)*r,.145,S(t)*r*.7),(.026,)*3,'Coal',m=8)
        q.L=[(v*s,*r) for v,*r in q.L]
    g=Bag();spun(g,f,a);join(b,g,V(*c))
def work(l):
    b=Bag();x,z=-.18,-.19;w=[.215,.225,.235][l-1];h=[.25,.27,.29][l-1];brickhouse(b,x,z,w,.185,h,.17);door(b,(x,0,z+.190),.145,.215,frame='Iron2');[glowin(b,(x+s*w*.68,h*.60,z+.188),.026) for s in(-1,1)];chimney(b,x-.10,z-.07,h+.05,[.22,.25,.26][l-1],.038);bigforge(b,.36,-.23,[.9,1,1][l-1])
    turn(b,'Bark',(.31,0,.27),[(-.01,.085),(.02,.076),(.115,.070)],.0066,.003);turn(b,'Cut',(.31,.113,.27),[(0,.066),(.007,.064)],.0060);anvil2(b,(.30,.120,.27),1.05);hammer2(b,(.44,.02,.38),(.37,.27,.31),1.25);keg(b,(-.50,.058,.13),.050,.058);b.ball((-.50,.112,.13),(.040,.008,.040),'Water',m=14);coal(b,(-.42,.0,.30),.075,.07,9);pebbles(b,[(-.18,.13,.055),(-.12,.26,.05),(-.17,.39,.045)],'Stone')
    if l>1:rack(b,(.02,0,.46),4,'sword');gear(b,(x,h+.085,z+.200),.055,1,'Brass',9,.013);gear(b,(x+.075,h+.035,z+.200),.036,1,'Iron',8,.011);[cyl(b,'Iron2',(q,-.02,zz),(q,.40 if zz<0 else .36,zz),.012) for q in(.20,.52) for zz in(.10,)];panel(b,'Roof',(.17,.395,-.02) if 0 else (.17,.400,-.02),(.17,.345,.14),V(.38,0,0),.014);ribs(b,'Roof2',(.17,.408,-.02),(.17,.353,.14),V(.38,0,0),7,.009)
    if l>2:   # a steam hammer, and lava that runs from the forge to a basin
        o=V(-.44,0,.44) if 0 else V(-.36,0,.45);block(b,o+V(0,.035,0),(.090,.036,.070),'Iron2',8);b.ball(o+V(0,.078,0),(.032,.010,.026),'Lava',m=12);[cyl(b,'Iron',o+V(q*.070,.05,0),o+V(q*.060,.40,0),.014,8) for q in(-1,1)];block(b,o+V(0,.40,0),(.092,.030,.045),'Iron2',8);cyl(b,'Brass',o+V(0,.40,0),o+V(0,.24,0),.015,9);block(b,o+V(0,.205,0),(.046,.045,.042),'Iron',8);turn(b,'Brass',o+V(0,.42,0),[(0,.034),(.07,.034),(.08,.040),(.09,.040)],.0062);fumes(b,o[0],.52,o[2],.7)
        flow(b,[(.47,.140,-.20),(.50,.12,-.17),(.525,.03,-.13),(.53,.012,-.02),(.52,.010,.06)],.020,11);b.ball((.52,.004,.075),(.060,.016,.050),'Lava',m=16)
        brickhouse2=Bag();tower(b,x+w-.01,z-.10,.058,.40,0,True,True,(0,1.57));glowin(b,(x-w-.002,.15,z),.030,(-1,0,0))
    return b
def market(l):
    b=Bag();w=[.20,.215,.23][l-1];h=[.25,.27,.28][l-1];z=-.28;brickhouse(b,0,z,w,.17,h,.17);door(b,(0,0,z+.175),.140,.210,frame='Iron2');[glowin(b,(s*w*.70,h*.60,z+.173),.025) for s in(-1,1)]
    L=[(-.12,.19,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.36,.17,.42,.25,'Cloth','Cloth2'),(.36,.17,.42,.25,'Iron2','Emblem')]
    for i,(sx,sz,ww,d,c1,c2) in enumerate(L):
        awning(b,sx,sz,ww,d,.28,c1,c2);crate2(b,(sx-ww*.30,.166,sz+d*.27),.040,('Gem','Gem2','Gem3'));crate2(b,(sx+ww*.30,.166,sz+d*.27),.040,('Red','Gold'));[slab(b,('Gold','Iron')[(j+i)%2],(sx-.030+.026*(j%2),.168+.016*(j//2),sz+d*.27-.028),(sx-.008+.026*(j%2),.183+.016*(j//2),sz+d*.27+.028)) for j in range(4)]
    if l==1:cart(b,(.38,0,.26),1.1,a=-.5);pebbles(b,[(.10,.40,.05)],'Stone')
    else:cart(b,(0,0,.45),1.05,a=.15);pebbles(b,[(0,.0,.05),(.02,.14,.05),(-.02,.28,.045)],'Stone');chimney(b,.10,z-.06,h+.05,.20,.036);gear(b,(0,h+.080,z+.186),.050,1,'Brass',9,.013)
    if l>2:   # two towers and chains with lanterns
        [tower(b,s*(w+.055),z+.0,.056,.42,0,True,True,(0,)) for s in(-1,1)]
        for s in(-1,1):post(b,(s*.145,0,.36),.33,.013,'Iron2','Gold');post(b,(s*.61,0,.38),.31,.013,'Iron2','Gold');lights(b,(s*.145,.32,.36),(s*.61,.30,.38),('Glow','Red','Glow','Gem2'));torchv(b,(s*.60,0,-.04),1.0)
    return b
def yard(l):
    b=Bag();disc(b,'Sand',.545,.018);R=.585;q=np.random.RandomState(3);A=np.linspace(np.pi/2+.50,np.pi/2+2*np.pi-.50,41);b.ball((0,-.010,0),(.665,.022,.665),'Rock',m=36)
    rod(b,'Lava',[V(C(a)*R,.012,S(a)*R) for a in A],.036,.0095);[b.ball((C(a)*R,.044,S(a)*R),(.024,.008,.024),('Fire','Core')[i%2],m=8) for i,a in enumerate(A[1::4])]
    from plants import rock
    for i,a in enumerate(np.linspace(np.pi/2+.60,np.pi/2+2*np.pi-.60,9 if l<2 else 7)):gem(b,'Rock2',(C(a)*(R+.055),-.02,S(a)*(R+.055)),(C(a+.1)*(R+.085),.15+.05*(i%3)+.03*l,S(a+.1)*(R+.085)),.038);gem(b,'Rock',(C(a+.09)*(R+.055),-.02,S(a+.09)*(R+.055)),(C(a+.16)*(R+.09),.10+.03*(i%2),S(a+.16)*(R+.09)),.028)
    target(b,(.26,.18,-.28),.115,(-.4,0,1));dummy(b,(-.27,.01,.04),1.05,.3);sword(b,(.34,.03,.10),(.30,.28,.13),1.1);block(b,(-.36,.05,-.22),(.055,.045,.050),'Stone',6);cyl(b,'Iron',(-.36,.09,-.22),(-.36,.13,-.22),.010,6);[b.ball((-.36+s*.0,.05,-.22),(.01,)*3,'Iron') for s in()]
    [(cyl(b,'Iron',(.36,.045,z),(.50,.045,z),.010,7),[b.ball((x,.045,z),(.016,.042,.042),'Iron2',(1,0,0),m=14) for x in(.375,.485)]) for z in(-.06,)]   # a weight to lift
    if l>1:dummy(b,(.05,.01,-.08),.95,-.4);rack(b,(-.08,.01,-.40),4,'axe',w='Iron2');[torchv(b,(s*.33,0,.53),1.15) for s in(-1,1)]
    if l>2:   # a gate with crossed hammers, and two fire towers
        for s in(-1,1):tower(b,s*.30,.52,.056,.36,0,False,True,(0,))
        block(b,(0,.335,.52),(.27,.030,.034),'Iron2',9);[(cyl(b,'Wood',(-s*.11,.33,.560),(s*.09,.50,.560),.012,7),panel3(b,'Iron',V(s*.098,.507,.560),V(.030,-s*.036,0)*1.2 if s>0 else V(.030,.036,0)*1.2,V(.020,.024*s,0) if s>0 else V(-.020,.024,0),V(0,0,.022))) for s in(-1,1)];gear(b,(0,.415,.555),.040,1,'Brass',9,.012);[cyl(b,'Iron',(s*.24,.31,.52),(s*.24,.24,.52),.004,4) for s in(-1,1)];[banner2(b,(s*.165,.310,.545),.080,.13,'Cloth',lambda u,v:np.hypot(u,v)-.018) for s in(-1,1)]
        [tower(b,X,Z,.050,.30,0,False,False) for X,Z in((-.47,-.36),(.47,-.36))]
    return b
def egg(b,c,s=1):   # a dragon egg with glowing cracks
    c=V(*c);f=lambda p:(lambda q:ell(q,(0,0,0),(.105*(1),.140,.105))*1.0)((p-c)/s*np.stack([1+.55*np.clip((p[...,1]-c[1])/s,-.1,.2)]*3,-1)*V(1,1,1))*s*.8;rocky(b,f,cells(4,34,c-.16*s,c+.16*s),c-.17*s,c+.17*s,'Rock2',.020*s,.0082,.30)
def dragon(b,c,s=1):   # a lava dragon that curls around the egg
    c=V(*c);P=[(-.05,.03,-.36),(-.27,.035,-.27),(-.325,.05,.0),(-.20,.06,.24),(.06,.07,.285),(.285,.09,.13),(.275,.14,-.10),(.115,.24,-.225),(-.04,.36,-.18),(-.05,.45,-.055),(.0,.475,.05)];Q=[c+V(*q)*s for q in smooth(P,181)];R=np.interp(np.linspace(0,1,181),[0,.15,.40,.62,.82,1],[.012,.040,.066,.070,.052,.046])*s;Qa=np.array(Q);tr=cKDTree(Qa)
    def f(p):d,j=tr.query(p.reshape(-1,3),3);return (np.min(d-R[j],-1)).reshape(p.shape[:-1])
    b.add(f,Qa.min(0)-.10*s,Qa.max(0)+.10*s,'Dragon',.0100,None,.24)
    for i in range(16,168,12):t=Qa[i+1]-Qa[i-1];t/=np.linalg.norm(t);u=V(0,1,0)-t*t[1];u=u/np.linalg.norm(u) if np.linalg.norm(u)>.35 else V(-t[1],0,0)*0+V(0,0,-1.);o=Qa[i]+u*R[i]*.8;fin(b,'Belly',o,o+u*(.030*s+R[i]*.6)-t*.03*s,(.016*s+R[i]*.18),.009,np.cross(u,t),.6,g=.0062)
    k=Qa[-1]+V(0,.012,.015)*s;b.add(lambda p:sm(.022*s,ell(p,k,(.062*s,.054*s,.070*s)),boxy(p,k+V(0,-.010,.085)*s,(.038*s,.028*s,.055*s),3)),k-V(.09,.08,.09)*s,k+V(.09,.08,.17)*s,'Dragon',.0072,None,.3)
    for e in(-1,1):b.ball(k+V(e*.044,.020,.040)*s,(.020*s,)*3,'Core',m=12);b.ball(k+V(e*.053,.021,.052)*s,(.007*s,.013*s,.007*s),'Dark',m=8);rod(b,'Bone',[k+V(e*.030,.040,-.02)*s,k+V(e*.055,.095,-.07)*s,k+V(e*.045,.135,-.075)*s],[.016*s,.012*s,.004*s],.0060);b.ball(k+V(e*.018,.012,.138)*s,(.009*s,)*3,'Dark',m=7);[fin(b,'White',k+V(e*(.026-.004*i),-.026,.118-.03*i)*s,k+V(e*(.026-.004*i),-.056,.120-.03*i)*s,.008*s,.007,(0,0,1),.6,g=.0050) for i in(0,1)]
    for e in(-1,1):   # wings
        A=Qa[120]+V(e*.02,.05,-.02)*s;T=[A+V(e*.17,.20,-.10)*s,A+V(e*.34,.13,-.08)*s,A+V(e*.35,-.02,-.05)*s,A+V(e*.23,-.09,-.04)*s];rod(b,'Dragon',[A,T[0]],[.022*s,.016*s],.0064);[rod(b,'Dragon',[T[0],x],[.013*s,.006*s],.0058) for x in T[1:]];O=[A]+[T[1],(T[1]+T[2])/2*.86+T[0]*.14,T[2],(T[2]+T[3])/2*.86+T[0]*.14,T[3]]
        for a1,a2 in zip([T[0]]*6,range(5)):
            v0,v1,v2=T[0],O[a2+1] if a2<5 else O[5],O[a2+2] if a2<4 else A;m=np.cross(v1-v0,v2-v0);m/=np.linalg.norm(m);b.put(np.array([v0,v1,v2,v0,v1,v2]),np.array([m]*3+[-m]*3),np.array([[0,1,2],[3,5,4]]),'Belly')
def mon(l):
    b=Bag();y=0
    for i in range(l if l<3 else 2):r=.54-.115*i;turn(b,('Rock','Rock2')[i%2],(0,y,0),[(0,r),(.060,r-.004),(.070,r-.020)],.0094,.006,.28,9);y+=.070
    if l==1:anvil2(b,(0,y,0),2.0);hammer2(b,(-.33,y+.02,.12),(-.17,y+.40,.06),2.0) if 0 else hammer2(b,(.30,y+.015,.20),(.15,y+.33,.12),1.9);[torchv(b,(s*.38,y-.01,-.18),1.1) for s in(-1,1)]
    elif l==2:
        for i in range(10):a=i*.628;gem(b,('Rock2','Coal')[i%2],(C(a)*.13,y-.02,S(a)*.13),(C(a)*.27,y+.17+.05*(i%3),S(a)*.27),.040)
        egg(b,(0,y+.20,0),1.55);[torchv(b,(s*.40,.07,.25),1.2) for s in(-1,1)];b.ball((0,y,0),(.20,.030,.20),'Lava',m=20)
    else:
        b.ball((0,y,0),(.36,.030,.35),'Lava',m=26);[gem(b,('Rock2','Coal')[i%2],(C(a)*.10,y-.02,S(a)*.10),(C(a)*.17,y+.13+.03*(i%2),S(a)*.17),.034) for i,a in enumerate(np.arange(8)*.785)];egg(b,(0,y+.20,0),1.15);dragon(b,(0,y+.02,0),1.08);[torchv(b,(s*.44,.07,.20),1.25) for s in(-1,1)]
        [gem(b,('Rock2','Coal')[i%2],(C(a)*.50,.03,S(a)*.50),(C(a+.08)*.555,.24+.06*(i%3),S(a+.08)*.555),.040) for i,a in enumerate(np.linspace(np.pi+.25,2*np.pi-.25,7))]
    pebbles(b,[(.03,.60,.045)],'Stone');return b
BUILDS=[('hall','Great Forge',hall,N,('knight',.07,.52)),('work','Workshop',work,N,('starter',.14,.30)),('market','Market',market,N,('starter',.20,.44)),('yard','Training yard',yard,N,('smith',.05,.26)),('mon','Monument',mon,N,('starter',.27,.56))]
if __name__=='__main__':publish_builds(BUILDS,'volcano')
