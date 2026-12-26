"""Weapons of the Chinese temple realm"""
from weapons import *
from weapons_greek import grip
def cane(b,y0,y1,r,n,slot='Bamboo',k=18):   # bamboo with its rings
    L=[(y0,0),(y0,r)];h=(y1-y0)/n
    for i in range(1,n):L+=[(y0+i*h-.014,r*.94),(y0+i*h-.006,r*1.16),(y0+i*h+.004,r*1.16),(y0+i*h+.010,r*.96)]
    lathe(b,(slot,),(0,0,0),L+[(y1,r*.96),(y1,r*.72)],k);lathe(b,('Dark',),(0,0,0),[(y1-.004,r*.73),(y1-.004,0)],k)
def staff():
    b=Bag();cane(b,-.62,.72,.030,7);wrap(b,'Red',-.13,.13,.033,9,.012);[wrap(b,'Rope',y,y+.05,.033,3,.010) for y in(-.50,.56)];[frond(b,('Leaf','Leaf2')[i%2],[V(.026*s,y,.01),V((.10)*s,y+dy*.6,.03),V(.20*s,y+dy,.03)],.026,(0,0,1),.15) for i,(s,y,dy) in enumerate(((1,.44,.06),(1,.43,-.05),(-1,.36,.08),(-1,.35,-.02)))];tassel(b,(.030,.135,.02),.95,'Red');return b
def dao():
    b=Bag();Q=[(-.034,.10)]+out((-.036,.16),(-.052,.40),(-.075,.62),(-.055,.80),n=16)+[(.035,.955)]+out((.115,.82),(.125,.66),(.075,.40),(.036,.16),n=18)+[(.034,.10)]
    steel(b,Q,'Steel','Edge',.018,.030)
    round_(b,'Gold',.060,[(0,.030),(.008,.092),(.020,.100),(.034,.092),(.042,.030)]);grip(b,-.17,.06,.031,'Red',9);round_(b,'Gold',.028,[(0,.026),(.01,.038),(.035,.034)]);rod(b,'Gold',[V(.044*C(a),-.225+.044*S(a),0) for a in np.linspace(0,2*np.pi,20)],.013,.0054);knob(b,(0,-.180,0),(.034,.018,.034))
    P=curve([(.0,-.265),(.05,-.32),(.02,-.39),(.07,-.46)],12);Q0=curve([(.0,-.265),(-.02,-.33),(-.055,-.39),(-.02,-.47)],12)
    for P1 in(P,Q0):b.add(lambda p,P1=P1:tube([V(q[0],q[1],0) for q in P1],list(np.linspace(.012,.034,12)))(p*V(1,1,2.6))*.5,(-.12,-.52,-.03),(.13,-.24,.03),'Red',.0058,None,.34)
    return b
def halberd():
    b=Bag();cyl(b,'Red',(0,-.52,0),(0,.44,0),.026,16);round_(b,'Gold',-.58,[(0,0),(.02,.030),(.06,.036),(.10,.027)]);[round_(b,'Gold',y,[(0,.023),(0,.032),(.022,.032),(.022,.023)]) for y in(-.36,-.16,.15,.30)];wrap(b,'Leather',-.13,.145,.027,8,.011)
    K=lambda L:[(x*1.55,.50+(y-.50)*1.25) for x,y in L];Q=K([(-.030,.50)]+out((-.040,.54),(-.085,.66),(-.078,.80),n=10)+[(-.135,.86),(-.055,.89)]+out((-.03,.93),(.03,1.04),(.12,1.12),n=8)+out((.125,1.11),(.19,.95),(.17,.76),(.06,.60),(.030,.50),n=20));steel(b,Q,'Steel','Edge',.022,.034)
    q=Bag();dragon(q,'Gold','Red','Bone','Glow');into(b,mul(q,(-1,0,0),(0,0,1),(0,.42,0),.80));tassel(b,(.034,.33,.03),1.25,'Red');return b
def fan():
    b=Bag();n=13;A=np.linspace(-1.25,1.25,n);c=V(0,-.03,0)
    for i,a in enumerate(A):
        d=V(S(a),C(a),0);z=.012*(1 if i%2 else -1);cyl(b,'Dark',c+V(0,0,z),c+d*.30+V(0,0,z),.010,7,.013);T=V(C(a),-S(a),0);o=c+d*.60;plate2(b,[(q@V(1,0,0),q@V(0,1,0)) for q in(c+d*.57-T*.030,c+d*.66-T*.022,c+d*.74,c+d*.66+T*.022,c+d*.57+T*.030)],'Edge',.008,z,.004,.0052)
    f=lambda p:(lambda x,y:(np.arctan2(x,y),np.hypot(x,y)))(p[...,0]-c[0],p[...,1]-c[1]);w=A[1]-A[0];zz=lambda a:.012*np.interp((a+1.25)/w%2,(0,1,2),(-1,1,-1))
    def paperf(p,r0,r1,k=0):a,r=f(p);return np.maximum(np.maximum(abs(p[...,2]-zz(a))-.0085-k,np.maximum(r-r1,r0-r)),(abs(a)-1.30)*r)*.75
    lo,hi=(-.62,.0,-.04),(.62,.62,.04);b.add(lambda p:paperf(p,.25,.60),lo,hi,'Red',.0070,None,.36);b.add(lambda p:np.minimum(paperf(p,.565,.592,.005),paperf(p,.255,.280,.005)),lo,hi,'Gold',.0062,None,.34)
    def art(p):a,r=f(p);u=a*.42;v=r-.42;return np.maximum(paperf(p,.29,.555,.0045),np.minimum(np.hypot(u,v)-.050,np.minimum.reduce([np.maximum(abs(np.hypot(u-s*k*.115,v+.035*k)-.036)-.009,-(v+.035*k+.02)) for s in(-1,1) for k in(1,2,3)])))
    b.add(art,lo,hi,'Gold',.0054,None,.36);along(b,lambda q:lathe(q,('Gold',),(0,-.035,0),[(0,0),(0,.026),(.008,.032),(.062,.032),(.070,.026),(.070,0)],18),(0,0,1),c,front=(0,1,0));tassel(b,c+V(0,-.03,0),1.35,'Red');return b
def jade():
    b=Bag();Q=[(-.050,.20)]+out((-.050,.24),(-.044,.55),(-.038,.82),n=8)+[(0,.98)]+out((.038,.82),(.044,.55),(.050,.24),n=8)+[(.050,.20)];steel(b,Q,'Jade','JadeE',.022,.022,groove=lambda p:np.maximum(abs(p[...,0])-.008,np.maximum(.2-p[...,1],p[...,1]-.78)));[knob(b,(0,y,.0),(.018,.026,.030),'Glow',12) for y in(.36,.50,.64)]
    q=Bag();dragon(q,'Gold','JadeM','Bone','GlowR');into(b,mul(q,(-1,0,0),(0,0,1),(0,.115,0),.86));grip(b,-.20,.03,.030,'JadeM',8,'Gold');round_(b,'Gold',-.245,[(0,.0),(.004,.034),(.03,.042),(.055,.028)]);knob(b,(0,-.262,0),.030,'Glow',14)
    rod(b,'Gold',curve([(.0,.02,.03),(-.10,.03,.05),(-.17,.09,.02),(-.15,.16,.0)],12),list(np.linspace(.018,.007,12)),.0056);rod(b,'Gold',curve([(.0,.02,-.03),(.10,.03,-.0),(.17,.09,.02),(.15,.16,.0)],12),list(np.linspace(.018,.007,12)),.0056);tassel(b,(0,-.285,0),1.2,'Red');return b
def darts():
    b=Bag()
    for i,a in enumerate((-.42,0,.42)):
        d=(C(a),S(a),0);o=V(.03*C(a),.26*S(a),.03*(i-1))
        def f(q):steel(q,[(-.014,.05),(-.052,.12),(-.030,.24),(0,.42),(.030,.24),(.052,.12),(.014,.05)],'Steel','Edge',.016,.018);cyl(q,'Dark',(0,-.12,0),(0,.07,0),.017,12);wrap(q,'Gold',-.02,.05,.018,3,.009);rod(q,'Gold',[V(.026*C(t),-.142+.026*S(t),0) for t in np.linspace(0,6.283,14)],.0085,.0050);[rod(q,'Red',curve([(0,-.165,0),(.03*k,-.24,.012*k),(.02*k+.02,-.33,-.01*k)],8),list(np.linspace(.013,.007,8)),.0056) for k in(-1,0,1)]
        along(b,f,d,o)
    return b
def meteor():
    b=Bag();P=curve([(-.05,.06),(-.13,-.10),(-.02,-.24),(.13,-.18),(.18,.02),(.30,.14),(.42,.12)],26)
    for i,q in enumerate(P[:-1]):
        d=P[i+1]-q;d/=np.linalg.norm(d);n=np.cross(d,V(0,0,1)) if i%2 else V(0,0,1);m=(q+P[i+1])/2;rod(b,'Iron',[m+d*.024*C(t)+n*.013*S(t) for t in np.linspace(0,6.283,10)],.0062,.0048,None,.4)
    def ballf(q,r):
        q.ball((0,0,0),(r,)*3,'Iron',m=26);lathe(q,('Gold',),(0,-.016,0),[(0,r*.98),(.0,r*1.06),(.032,r*1.06),(.032,r*.98)],28)
        for t,k in((0,1),(.95,5),(2.19,5),(3.14,1)):
            for j in range(k):a=j*2*np.pi/k+t;d=V(S(t)*C(a),C(t),S(t)*S(a));cyl(q,'Edge',d*r*.92,d*r*1.45,r*.20,8,.002)
        [cyl(q,'Edge',V(C(a),0,S(a))*r,V(C(a),0,S(a))*r*1.45,r*.20,8,.002) for a in np.arange(6)*1.047+.5]
    along(b,lambda q:ballf(q,.135),(.35,1,.3),(.55,.10,0));along(b,lambda q:ballf(q,.080),(-.35,1,.3),(-.06,.13,0))
    def gr(q):cyl(q,'Wood',(0,-.10,0),(0,.10,0),.030,14);wrap(q,'Red',-.08,.08,.032,6,.012);[round_(q,'Gold',y,[(0,0),(.004,.036),(.026,.036),(.03,0)]) for y in(-.125,.095)]
    along(b,gr,(0,1,0),(-.135,-.09,0));m=Bag();m.L=[(v-V(-.135,-.09,0),*r) for v,*r in b.L];m.F=b.F;return m
def repeater():
    b=Bag();b.add(lambda p:sm(.02,boxy(p,(.10,.04,0),(.36,.034,.038),6),boxy(p,(-.29,.0,0),(.080,.060,.034),4)),(-.40,-.08,-.06),(.48,.10,.06),'Wood',.0062,None,.34);b.add(lambda p:boxy(p,(.05,.165,0),(.20,.085,.045),7),(-.17,.06,-.06),(.27,.27,.06),'Red',.0062,None,.34);[slab(b,'Gold',(x-.010,.078,-.050),(x+.010,.254,.050)) for x in(-.13,.05,.23)];slab(b,'Gold',(-.155,.244,-.050),(.255,.258,.050))
    [b.add(lambda p,s=s:(lambda r:np.minimum(abs(r-.040)-.008,r-.016))(np.hypot(p[...,0]-.14,p[...,1]-.165))+np.maximum(abs(p[...,2]-s*.048)-.006,0)*2,(.08,.10,s*.048-.02),(.20,.23,s*.048+.02),'Gold',.0050,None,.36) for s in(-1,1)]
    [rod(b,'Wood',curve([(-.02,.04,s*.050),(-.10,.17,s*.054),(-.17,.31,s*.050)],8),.013,.0056) for s in(-1,1)];cyl(b,'Gold',(-.17,.31,-.075),(-.17,.31,.075),.020,14);rod(b,'Wood',[V(0,-.15,0),V(.010,.02,0)],[.033,.036],.0058);wrap(b,'Leather',-.12,-.02,.037,4,.012)
    for s in(-1,1):P=curve([(.40,.050,s*.03),(.43,.050,s*.20),(.36,.050,s*.36),(.40,.050,s*.44)],12);rod(b,'Bamboo',P,list(np.linspace(.030,.014,12)),.0060);knob(b,P[-1],.020,'Gold',10);cyl(b,'String',P[-1]+V(-.02,0,0),(-.02,.080,s*.012),.0052,6);[rod(b,'Red',[P[k]+V(.020*C(t),.036*S(t),0) for t in np.linspace(0,6.283,10)],.008,.0052) for k in(3,8)]
    arrow(b,.10,.52,.088,0,'Bamboo','Edge','Red',.012,1.2);return b
def rockets():
    b=Bag();R=[(0,.075),(-.070,-.045),(.070,-.045)]
    def f(q):
        for i,(x,z) in enumerate(R):
            lathe(q,('Red',),(x,0,z),[(-.24,0),(-.24,.058),(-.22,.066),(.24,.066),(.24,.052),(.10,.05)],24);[lathe(q,('Gold',),(x,y,z),[(0,.064),(0,.072),(.030,.072),(.030,.064)],24) for y in(-.21,.0,.205)];lathe(q,(('Yellow','Leaf','Blue')[i],),(x,.10,z),[(0,.040),(.19,.042),(.20,.052),(.33,0)],18);lathe(q,('Dark',),(x,.0,z),[(.12,.052),(.12,0)],18)
            for a in np.arange(5)*1.257:knob(q,(x+C(a)*.067,-.10,z+S(a)*.067),.012,'Gold',8)
        wrap(q,'Rope',.08,.14,.140,3,.013)
    along(b,f,(1,0,0),(.12,.13,0),1.0,front=(0,1,0));cyl(b,'Wood',(0,-.14,0),(0,.06,0),.034,14);wrap(b,'Leather',-.12,-.02,.036,5,.012);round_(b,'Gold',-.165,[(0,0),(.004,.04),(.03,.04),(.034,0)])
    for y,z in((.205,.0),(.085,.07),(.085,-.07)):P=curve([(-.12,y,z),(-.20,y+.01,z*.7),(-.26,.17,z*.3)],10);rod(b,'Rope',P,.0085,.0054)
    rod(b,'Rope',curve([(-.26,.17,0),(-.32,.19,0),(-.34,.25,0)],8),.011,.0054);[fin(b,'Glow',V(-.34,.25,0),V(-.34+.07*C(a),.25+.07*S(a),.02*S(a*3)),.012,.008,g=.0050) for a in np.arange(7)*.8976];knob(b,(-.34,.25,0),.022,'Glow',10);tassel(b,(.02,-.155,0),.9,'Red');return b
def dcannon():
    b=Bag();q=Bag();dragon(q,'Gold','Red','Bone','GlowR');into(b,mul(q,(0,1,0),(0,0,1),(.40,.13,0),1.18))
    def f(q):
        lathe(q,('Red',),(0,0,0),[(-.34,0),(-.33,.060),(-.30,.082),(-.10,.092),(.12,.084),(.30,.080)],28);[lathe(q,('Gold',),(0,y,0),[(0,.078),(0,.106),(.012,.112),(.030,.112),(.042,.106),(.042,.078)],28) for y in(-.31,-.13,.08,.24)];knob(q,(0,-.365,0),.036)
        for r in range(2):
            for a in np.arange(8)*.7854+r*.39:d=V(C(a),0,S(a));y=-.225+r*.0+.0;q.ball(d*.086+V(0,(-.21,.0)[r],0),(.030,.040,.030),'Scale',d,m=8)
    along(b,f,(1,0,0),(.06,.12,0),front=(0,1,0));[fin(b,'Red',V(x,.20,0),V(x-.09,.325,0),.034,.013) for x in(.02,.13,.24,-.09)]
    knob(b,(.565,.120,0),(.050,.030,.040),'Glow',14);[fire(b,('Fire','Glow')[k],(.55,.12,0),(.76-.06*k,.12+.012*k,0),(.050,.030)[k],g=.0056) for k in(0,1)];rod(b,'Wood',[V(-.03,-.14,0),V(.012,.05,0)],[.036,.040],.0058);wrap(b,'Leather',-.10,.0,.041,4,.013,-.008);round_(b,'Gold',-.175,[(0,0),(.004,.042),(.03,.042),(.034,0)],x=-.035);rod(b,'Gold',curve([(.035,.04),(.10,.0),(.09,-.06),(.02,-.075)],10),.009,.0052);tassel(b,(-.31,.10,.0),1.0,'Red');return b
W0=dict(Bamboo='#b9c25a',Steel='#7f8c9e',Edge='#dfe7ee',Red='#cf2f28',Gold='#e6ab2e',Rope='#d8bf90',Leaf='#4f9a45',Leaf2='#8cc25a',Dark='#33241f',Leather='#5a3222',Bone='#f6ead0',Glow='#7dffc0',GlowR='#ff8a3a',Jade='#2f9f78',JadeE='#b5f2cf',JadeM='#1f7a5c',Iron='#59616b',Wood='#8a4f2c',Yellow='#ffc83d',Blue='#3f7ad0',Mouth='#8a1f22',White='#fff8ea',Scale='#e2543a',Fire='#ff7a1f',String='#f2e6cf')
FAT.update(staff=(1.5,1,1.5),halberd=(1.3,1,1.4),fan=(1,1,1.25),dao=(1.35,1,1.4),jade=(1.25,1,1.35))
w=lambda **k:{**W0,**k}
publish_weapons([
('staff','Bamboo Staff','Light and quick. Every Chinese temple player begins with it.',staff,(3,6,5),'up',.68,None,W0),
('dao','Broad Saber','A wide curved blade with red silk at the end.',dao,(5,6,4),'up',.72,None,W0),
('halberd','Moon Halberd','A dragon bites a huge blade on a very long pole.',halberd,(8,3,9),'up',.66,None,w(Glow='#ff8a3a')),
('fan','War Fan','Opens in a flash. Every rib ends in a blade.',fan,(6,10,3),'up',.80,None,W0),
('jade','Jade Dragon Sword','A golden dragon holds a blade of glowing jade.',jade,(9,8,6),'up',.76,None,W0),
('darts','Tassel Darts','Three darts in one throw. Every Chinese temple player begins with them.',darts,(3,8,4),'throw',.72,'#dfe7ee',W0),
('meteor','Meteor Hammer','An iron star on a chain. Swing it round and let go.',meteor,(7,4,5),'throw',.80,'#59616b',W0),
('repeater','Repeating Crossbow','The box on top holds ten bolts, so it hardly ever stops.',repeater,(4,10,6),'aim',.80,'#b9c25a',W0),
('rockets','Firework Launcher','Three rockets at once. They burst in three colors.',rockets,(9,3,8),'aim',.80,'#ffc83d',w(Glow='#ffd23a')),
('dcannon','Dragon Cannon','Breathes a ball of dragon fire.',dcannon,(10,5,7),'aim',.82,'#ff7a1f',w(Glow='#ffd23a',Edge='#dfe7ee'))],'china') if __name__=='__main__' else 0
