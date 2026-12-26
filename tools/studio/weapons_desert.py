"""Weapons of the Desert realm"""
from weapons import *
from weapons_greek import grip
def curved(tip,w,c,y0=.10,k=0):   # the outline of a curved blade: tip (x, y), widest w, how far it bends
    X,Y=tip;t=np.linspace(0,1,22);mid=[V(c*S(np.pi*q*.92)+X*q**2,y0+(Y-y0)*q) for q in t];W=np.interp(t,(0,.55,.80,1),(.034,w*.80,w,0));L=[m-V(q,0) for m,q in zip(mid,W)];R=[m+V(q,0) for m,q in zip(mid,W)];return [tuple(q) for q in L]+[tuple(q) for q in R[::-1][1:]]
def dagger():
    b=Bag();steel(b,curved((.20,.72),.062,-.075),'Steel','Edge',.018,.024);b.add(lambda p:boxy(p,(0,.085,0),(.088,.024,.036),4),(-.11,.05,-.05),(.11,.12,.05),'Gold',.0058,None,.34);lathe(b,('Wood',),(0,0,0),[(-.20,0),(-.195,.044),(-.16,.048),(-.11,.028),(.03,.028),(.065,.036)],16);wrap(b,'Red',-.10,.025,.030,6,.011);knob(b,(0,-.178,.044),(.018,.018,.010),'Blue');knob(b,(0,.085,.036),(.020,.016,.010),'Blue');return b
def scimitar():
    b=Bag();steel(b,curved((.27,.98),.082,-.13),'Steel','Edge',.020,.030,groove=lambda p:np.maximum(abs(p[...,0]+.105-.36*np.clip(p[...,1]-.40,-.3,1)**2)-.008,np.maximum(.25-p[...,1],p[...,1]-.66)))
    P=curve([(-.15,.045),(-.13,.09),(.0,.09),(.13,.09),(.16,.14)],20);rod(b,'Gold',P,list(np.interp(np.linspace(0,1,20),(0,.5,1),(.022,.024,.018))),.0058);[knob(b,q,.026,'Gold',12) for q in(P[0],P[-1])];rod(b,'Gold',curve([(.14,.09),(.13,-.06),(.03,-.16)],14),.012,.0056);grip(b,-.16,.08,.030,'Blue',8,'Gold');b.add(lambda p:sm(.01,ell(p,(-.012,-.195,0),(.042,.034,.036)),ell(p,(-.050,-.215,0),(.030,.022,.024))),(-.10,-.26,-.05),(.05,-.14,.05),'Gold',.0056,None,.36);knob(b,(0,.092,.026),(.022,.022,.012),'Gem');tassel(b,(-.055,-.225,0),1.0,'Red');return b
def scarab():
    b=Bag();lathe(b,('Wood',),(0,0,0),[(-.30,.027),(.34,.030)],16);[round_(b,'Gold',y,[(0,.026),(0,.036),(.02,.036),(.02,.026)]) for y in(-.17,.09,.24)];wrap(b,'Leather',-.15,.09,.031,8,.011);round_(b,'Gold',-.36,[(0,0),(.006,.040),(.045,.044),(.07,.028)]);round_(b,'Gold',.32,[(0,.030),(.03,.060),(.07,.075)])
    c=V(0,.56,0)
    b.add(lambda p:ell(p,c,(.150,.185,.115)),c-.21,c+.21,'Blue',.0072,None,.32);b.add(lambda p:np.maximum(ell(p,c+V(0,-.012,.006),(.158,.190,.121)),np.minimum(abs(p[...,0])-.010,abs(p[...,1]-c[1]-.085+abs(p[...,0])*.25)-.012)),c-.22,c+.22,'Gold',.0060,None,.36)
    b.ball(c+V(0,.185,.0),(.085,.060,.070),'Gold',(0,1,0),m=18);[b.ball(c+V(s*.050,.215,.040),(.020,.020,.018),'Glow',m=10) for s in(-1,1)]
    for s in(-1,1):
        rod(b,'Gold',curve([c+V(s*.05,.225,.02),c+V(s*.12,.30,.02),c+V(s*.06,.36,.02)],10),list(np.linspace(.018,.008,10)),.0056)
        for y,dy in((.09,.10),(0,.0),(-.09,-.10)):rod(b,'Gold',curve([c+V(s*.12,y,0),c+V(s*.225,y+dy*.6+.02,.0),c+V(s*.245,y+dy-.055,.0)],9),list(np.linspace(.022,.009,9)),.0058)
    knob(b,c+V(0,-.03,.122),(.030,.030,.014),'Gem');return b
def khopesh():
    b=Bag();Q=[(-.030,.12),(-.030,.36)]+out((-.030,.36),(-.115,.46),(-.150,.64),(-.075,.82),(.075,.90),n=20)+[(.10,.945),(.135,.86)]+out((.12,.845),(.0,.76),(-.045,.63),(.0,.48),(.030,.36),n=20)+[(.030,.12)];Q=[(-x,y) for x,y in Q]
    steel(b,Q,'Gold','Shine',.022,.026)
    for i in range(5):y=.15+i*.043;slab(b,'Blue',(-.031,y,-.0235),(.031,y+.020,.0235))
    b.add(lambda p:boxy(p,(0,.105,0),(.085,.022,.036),4),(-.11,.07,-.05),(.11,.14,.05),'Blue',.0056,None,.34)
    for i in range(7):round_(b,('Gold','Blue')[i%2],-.19+i*.040,[(0,.026),(.004,.034),(.036,.034),(.040,.026)],n=16)
    q=Bag();q.add(lambda p:sm(.018,ell(p,(0,.0,0),(.040,.036,.034)),ell(p,(.036,-.004,0),(.030,.020,.022))),(-.05,-.05,-.05),(.08,.05,.05),'Gold',.0052,None,.4);[fin(q,('Blue','Gold')[s>0],V(-.02,.0,s*.030),V(-.05,-.075,s*.045),.026,.010,(1,0,0)) for s in(-1,1)];[q.ball((.022,.012,s*.028),(.010,.010,.007),'Glow',m=8) for s in(-1,1)];into(b,mul(q,t=(0,-.225,0),s=1.25));[knob(b,(.062+.020*C(a),.635+.15*S(a),.021),(.013,.013,.007),'Glow',9) for a in(-.7,-.1,.5)];return b
def jackal():
    b=Bag();cyl(b,'Dark',(0,-.62,0),(0,.42,0),.024,14);[round_(b,'Gold',y,[(0,.022),(0,.033),(.024,.033),(.024,.022)]) for y in(-.42,-.18,.15,.32)];wrap(b,'Gold',-.155,.145,.026,6,.010)
    def bl(q,s=1):steel(q,[(x*s,y*s) for x,y in curved((.24,.62),.085,-.10,.0)],'Gold','Shine',.022,.028)
    q=Bag();bl(q,.82);into(b,mul(q,t=(0,-.60,0),ax=(0,-1,0),front=(0,0,1)));q=Bag();bl(q);into(b,mul(q,t=(0,.62,0)))
    def hd(q):
        q.add(lambda p:(lambda k:sm(.02,ell(k,(0,.02,0),(.058,.072,.060)),cone(k,(0,.0,.03),(0,-.035,.165),.040,.018)))(ax(p)),(-.08,-.08,-.08),(.08,.12,.20),'Dark',.0056,None,.38);q.ball((0,-.028,.182),(.012,.010,.010),'Gold',m=8)
        for s in(-1,1):fin(q,'Dark',V(s*.034,.07,-.01),V(s*.060,.235,-.02),.026,.012,(s*.4,0,1));fin(q,'Gold',V(s*.036,.09,.004),V(s*.056,.20,-.004),.013,.008,(s*.4,0,1));q.ball((s*.040,.030,.046),(.016,.011,.011),'Glow',m=10);fin(q,('Blue'),V(s*.050,.04,-.01),V(s*.075,-.115,.02),.034,.014,(s,0,.4));[slab(q,'Gold',(s*.064-.024,y,-.012),(s*.064+.024,y+.012,.034)) for y in(-.08,-.045,-.01)]
        q.add(lambda p:np.maximum(ell(p,(0,-.09,.0),(.095,.040,.085)),.0*p[...,0]-1),(-.11,-.14,-.10),(.11,-.04,.10),'Gold',.0062,None,.34)
    along(b,hd,(0,1,0),(0,.53,0),1.15);knob(b,(0,.435,.095),(.026,.026,.014),'Gem');return b
def knives():
    b=Bag()
    for i,a in enumerate((-.40,0,.40)):
        def f(q):steel(q,[(x*.62,.06+(y-.10)*.52) for x,y in curved((.20,.82),.075,-.08)],'Steel','Edge',.015,.018);lathe(q,('Wood',),(0,0,0),[(-.13,0),(-.125,.024),(.05,.020)],12);wrap(q,('Red','Blue','Gold')[i],-.09,.03,.021,5,.009);round_(q,'Gold',.045,[(0,.02),(.004,.044),(.018,.044),(.022,.02)],n=16)
        along(b,f,(C(a),S(a),0),V(.02,.24*S(a),.035*(i-1)))
    return b
def firepot():
    b=Bag();turn(b,'Clay',(.0,-.02,0),[(-.20,.075),(-.17,.105),(-.02,.185),(.07,.170),(.13,.095),(.17,.070),(.21,.090),(.225,.088)],.0080);round_(b,'Dark',.195,[(.008,.078),(.008,0)][::-1]);[rod(b,'Clay',curve([(s*.085,.165),(s*.175,.17),(s*.165,.07)],10),.018,.0060) for s in(-1,1)]
    for i in range(16):
        a=i*np.pi/8;d=V(S(a),0,C(a));b.ball(d*.186+V(0,-.01+.018*(i%2),0),(.014,.020,.010),('Blue','Cream')[i%2],d,m=8)
    wrap(b,'Cream',.085,.098,.150,1,.008);wrap(b,'Cream',-.085,-.075,.163,1,.008);rod(b,'Rope',curve([(0,.18,.02),(.02,.25,.0),(-.03,.31,.0)],10),.022,.0060);[fire(b,('Fire','Glow')[k],(-.03,.29,0),(.00+.02*k,.50-.07*k,0),(.055,.032)[k],g=.0058) for k in(0,1)];fire(b,'Fire',(-.05,.30,.02),(-.10,.41,.02),.028,g=.0056);return b
def hornbow():
    b=Bag();P=bow(b,[(-.10,-.58),(-.22,-.52),(-.17,-.36),(.01,-.20),(-.02,0),(.01,.20),(-.17,.36),(-.22,.52),(-.10,.58)],[.009,.016,.028,.036,.030,.036,.028,.016,.009],'Bone',n=34);
    for i in(6,7,8,25,26,27):rod(b,'Gold',[P[i],P[i+1]],.036-.002*abs(i-16.5)*.5,.0058)
    wrap(b,'Red',-.10,.10,.036,8,.011,-.012);[knob(b,P[i]+V(.0,0,.030),(.015,.015,.009),'Gem',9) for i in(10,23)];[tassel(b,P[i]-V(0,.01,0),.85,'Red') for i in(-1,)];arrow(b,-.215,.38,.012,.038,feather='Blue',head='Gold',shaft='Wood',s=1.15,loose=True);return b
def lampm():
    b=Bag();c=V(.08,.12,0)
    b.add(lambda p:(lambda q:sm(.03,ell(q,(0,0,0),(.185,.088,.115)),cone(q,(.13,.0,0),(.33,.085,0),.052,.026)))(p-c),c-V(.22,.12,.14),c+V(.38,.13,.14),'Gold',.0072,None,.34);b.add(lambda p:cone(p,c+V(.31,.078,0),c+V(.365,.115,0),.020,.034),c+V(.26,.02,-.06),c+V(.42,.17,.06),'Gold',.0058,None,.36);lathe(b,('Gold',),c,[(-.155,0),(-.15,.075),(-.125,.080),(-.10,.040),(-.08,.05)],22);lathe(b,('Gold',),c,[(.070,.088),(.085,.088),(.105,.060),(.130,.025),(.145,.0)],22);knob(b,c+V(0,.160,0),.022,'Gem')
    rod(b,'Gold',curve([c+V(-.15,.045,0),c+V(-.27,.085,0),c+V(-.30,-.02,0),c+V(-.17,-.04,0)],16),list(np.interp(np.linspace(0,1,16),(0,.5,1),(.022,.018,.020))),.0058)
    for i in range(12):a=i*np.pi/6;d=V(S(a)*.187,0,C(a)*.117);n=V(S(a)/.187,0,C(a)/.117);b.ball(c+d,(.013,.013,.008),('Gem','Blue')[i%2],n,m=8)
    e=c+V(.36,.13,0);puffs(b,'Smoke',[(e[0]+x,e[1]+y,z,r) for x,y,z,r in((.0,.02,0,.036),(.05,.075,.01,.052),(.02,.155,0,.066),(.10,.21,.01,.078),(.06,.31,-.01,.062))],.03);[knob(b,e+V(x,y,.055),.013,'Glow',8) for x,y in((.02,.09),(.09,.17),(.03,.22),(.10,.28))];b.ball(e+V(.052,.235,.060),(.013,.017,.010),'Dark',m=8);b.ball(e+V(.118,.235,.055),(.013,.017,.010),'Dark',m=8);m=Bag();m.L=[(v-V(-.20,.15,0),*r) for v,*r in b.L];m.F=b.F;return m
def sunstaff():
    b=Bag();cyl(b,'Blue',(0,-.58,0),(0,.44,0),.024,14);[round_(b,'Gold',y,[(0,.022),(0,.034),(.024,.034),(.024,.022)]) for y in(-.44,-.30,-.16,.13,.27,.41)];wrap(b,'Gold',-.13,.13,.026,6,.010);round_(b,'Gold',-.65,[(0,0),(.05,.026),(.08,.028),(.09,.022)]);c=V(0,.68,0)
    along(b,lambda q:lathe(q,('Gold',),(0,0,0),[(-.022,.120),(-.028,.150),(-.016,.172),(.016,.172),(.028,.150),(.022,.120)],36),(0,0,1),c,front=(0,1,0))
    b.add(lambda p:(lambda u,v:np.maximum(np.maximum(np.hypot(u,v+.075)-.125,np.hypot(u,v-.075)-.125),abs(p[...,2])-.030))(p[...,0]-c[0],p[...,1]-c[1]),c-V(.12,.08,.05),c+V(.12,.08,.05),'Cream',.0056,None,.36);[b.ball(c+V(0,0,s*.026),(.040,.040,.018),'Glow',(0,0,s),m=16) for s in(-1,1)];[b.ball(c+V(0,0,s*.040),(.015,.018,.008),'Dark',(0,0,s),m=10) for s in(-1,1)]
    for i in range(14):a=i*np.pi/7;d=V(S(a),C(a),0);(d[1]>-.8) and fin(b,('Gold','Glow')[i%2],c+d*.165,c+d*(.275 if i%2==0 else .235),.026,.013)
    for s in(-1,1):[fin(b,('Blue','Gold','Red')[k],V(s*.03,.47+.012*k,.0+.004*k),V(s*(.235-.045*k),.545+.065*k,.0),.034,.011) for k in range(3)]
    return b
W0=dict(Steel='#7f8c9e',Edge='#dfe7ee',Wood='#8a5a34',Gold='#e6ab2e',Shine='#ffe9a0',Red='#c8372f',Blue='#2f6fb8',Gem='#d8374a',Glow='#ffc21a',Leather='#6b3f26',Dark='#26222c',Bone='#f0e2c4',Clay='#c4703a',Cream='#f7ecd2',Rope='#d8bf90',Fire='#ff7a1f',String='#f2e6cf',Smoke='#7fb4ff')
FAT.update(jackal=(1.45,1,1.5),scarab=(1.1,1,1.15),sunstaff=(1.1,1,1.3),khopesh=(1.25,1,1.4))
w=lambda **k:{**W0,**k}
publish_weapons([
('dagger','Curved Dagger','Small, sharp and quick. Every Desert player begins with it.',dagger,(3,8,2),'up',.72,None,W0),
('scimitar','Scimitar','A long curved sword of the palace guard.',scimitar,(5,6,4),'up',.72,None,W0),
('scarab','Scarab Mace','A giant golden beetle on a stick. It crunches.',scarab,(9,3,4),'up',.72,None,W0),
('khopesh','Pharaoh Blade','The hooked golden sword of the old kings.',khopesh,(7,7,5),'up',.76,None,W0),
('jackal','Jackal Glaive','A blade at both ends and a jackal who keeps watch.',jackal,(9,6,8),'up',.68,None,w(Glow='#5affc8')),
('knives','Throwing Knives','Three knives in one throw. Every Desert player begins with them.',knives,(3,8,4),'throw',.72,'#dfe7ee',W0),
('firepot','Fire Pot','A clay pot with a burning wick. It bursts where it lands.',firepot,(7,4,4),'throw',.66,'#ff7a1f',W0),
('hornbow','Horn Bow','A bow of polished horn, made for riders.',hornbow,(6,7,7),'bow',.76,'#e6ab2e',W0),
('lampm','Magic Lamp','Rub it and the spirit inside throws balls of smoke.',lampm,(8,6,6),'lamp',.74,'#7fb4ff',w(Glow='#e8f6ff')),
('sunstaff','Eye of the Sun','The eye opens, and then comes the heat of the desert.',sunstaff,(9,6,8),'staff',.74,'#ffc21a',W0)],'desert') if __name__=='__main__' else 0
