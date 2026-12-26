"""Weapons of the Volcano forge realm"""
from weapons import *
from weapons_greek import grip
from weapons_viking import shaft,bearded
def lavarock(b,f,lo,hi,seed=1,g=.0070,rockc='Basalt'):   # rock with glowing cracks: the glow lies just under the skin
    r=np.random.RandomState(seed);P=r.rand(26,3)*(np.array(hi)-np.array(lo))+np.array(lo)
    def crack(p):d=np.stack([np.linalg.norm(p-q,axis=-1) for q in P],-1);d.sort(-1);return d[...,1]-d[...,0]
    b.add(lambda p:np.maximum(f(p),.011-crack(p)),lo,hi,rockc,g,None,.34);b.add(lambda p:f(p)+.012,lo,hi,'Lava',g*1.2,None,.24)
def smith():
    b=Bag();shaft(b,-.34,.52);wrap(b,'Leather',-.22,.06,.031,9,.012);b.add(lambda p:sm(.01,boxy(p,(.02,.58,0),(.105,.075,.070),6),boxy(p,(.145,.58,0),(.045,.090,.085),6),cone(p,(-.08,.58,0),(-.215,.565,0),.058,.030)),(-.26,.46,-.11),(.21,.70,.11),'Iron',.0066,None,.34);b.add(lambda p:boxy(p,(.02,.58,0),(.030,.082,.077),6),(-.03,.48,-.09),(.07,.68,.09),'Bronze',.0058,None,.34);round_(b,'Iron',-.38,[(0,0),(.005,.040),(.04,.044),(.06,.032)]);return b
def baxe2():
    b=Bag();shaft(b,-.38,.66,.028,'Dark');wrap(b,'Leather',-.26,.04,.032,10,.012);F=Flat2([(x*1.15,(y-.56)*1.25+.56) for x,y in bearded()]);lavarock(b,lambda p:np.maximum(F(p[...,0],p[...,1])*.9,abs(p[...,2])-.012-np.clip(-F(p[...,0],p[...,1])*.5,0,.030)),V(-.01,.15,-.06),V(.37,.80,.06),3,.0062);b.add(lambda p:boxy(p,(0,.565,0),(.052,.080,.052),4),(-.07,.46,-.07),(.07,.67,.07),'Iron',.0060,None,.34);[gem(b,'Basalt',(-.03,.565+.05*k,0),(-.17+.02*abs(k),.60+.09*k,0),.026) for k in(-1,0,1)];round_(b,'Bronze',.65,[(0,.03),(.02,.036),(.06,0)]);return b
def flail():
    b=Bag();shaft(b,-.40,.30,.030);wrap(b,'Leather',-.28,.02,.034,10,.012);round_(b,'Iron',.26,[(0,.028),(.01,.044),(.06,.040),(.075,0)]);P=curve([(0,.33),(.06,.44),(.17,.50),(.27,.46)],14)
    for i,q in enumerate(P[:-1]):
        d=P[i+1]-q;d/=np.linalg.norm(d);n=np.cross(d,V(0,0,1)) if i%2 else V(0,0,1);m=(q+P[i+1])/2;rod(b,'Iron',[m+d*.026*C(t)+n*.015*S(t) for t in np.linspace(0,6.283,10)],.0078,.0050,None,.4)
    c=V(.36,.36,0);lavarock(b,lambda p:np.linalg.norm(p-c,axis=-1)-.125,c-.14,c+.14,5,.0066)
    for i in range(14):t=np.arccos(1-2*(i+.5)/14);a=i*2.4;d=V(S(t)*C(a),C(t),S(t)*S(a));cyl(b,'Iron',c+d*.112,c+d*.195,.026,7,.002)
    round_(b,'Iron',-.44,[(0,0),(.005,.040),(.04,.044),(.06,.032)]);return b
def ember():
    b=Bag();t=np.linspace(0,1,24);x=.10*t**2-.03*S(t*3.1);Q=[(a-.036,.12+.78*k) for a,k in zip(x,t)]+[(x[-1]+.045,1.0)]+[(a+.036,.12+.78*k) for a,k in zip(x[::-1],t[::-1])];steel(b,Q,'Dark','GlowO',.018,.022)
    for i in range(7):y=.20+i*.095;xx=np.interp((y-.12)/.78,t,x);rod(b,'Lava',[V(xx-.016,y,.0185),V(xx+.012,y+.035,.0185),V(xx-.008,y+.062,.0185)],.0055,.0046)
    round_(b,'Bronze',.075,[(0,.03),(.008,.088),(.022,.094),(.036,.086),(.044,.03)]);grip(b,-.24,.07,.029,'Red',11,'Dark');round_(b,'Bronze',-.275,[(0,0),(.006,.036),(.035,.038),(.05,.030)]);tassel(b,(0,-.28,0),1.1,'Fire');return b
def molten():
    b=Bag();Q=[(-.062,.20),(-.075,.42),(-.098,.50),(-.072,.56),(-.080,.76),(-.105,.83),(-.070,.88),(0,1.10),(.070,.88),(.105,.83),(.080,.76),(.072,.56),(.098,.50),(.075,.42),(.062,.20)];F=Flat2(Q);lavarock(b,lambda p:np.maximum(F(p[...,0],p[...,1])*.9,abs(p[...,2])-.010-np.clip(-F(p[...,0],p[...,1])*.75,0,.032)),V(-.13,.18,-.055),V(.13,1.12,.055),8,.0064);plate2(b,[(-.014,.24),(-.018,.80),(0,.96),(.018,.80),(.014,.24)],'GlowO',.046,0,.006)
    b.add(lambda p:(lambda q:sm(.02,boxy(q,(0,.155,0),(.085,.050,.062),4),cone(q,(.08,.155,0),(.20,.185,0),.040,.030)))(ax(p)),(-.25,.08,-.09),(.25,.24,.09),'Basalt',.0066,None,.34)
    for s in(-1,1):rod(b,'Bronze',curve([(s*.19,.18),(s*.27,.20),(s*.31,.30),(s*.27,.40)],12),list(np.linspace(.032,.007,12)),.0060);b.ball((s*.036,.165,.060),(.022,.016,.012),'GlowO',m=10)
    fire(b,'Fire',(0,.205,.045),(0,.30,.052),.028,g=.0056);grip(b,-.24,.10,.034,'Leather',11,'Dark');b.ball((0,-.27,0),(.050,)*3,'Lava',m=18);[rod(b,'Bronze',[V(C(a)*.034,-.235,S(a)*.034),V(C(a)*.056,-.275,S(a)*.056),V(0,-.335,0)],.011,.0054) for a in np.arange(4)*1.571];return b
def coals():
    b=Bag()
    for i,(x,y,z,r) in enumerate(((0,.02,.02,.115),(.17,-.05,0,.090),(.07,.16,-.03,.085))):c=V(x,y,z);lavarock(b,lambda p,c=c,r=r,i=i:np.linalg.norm((p-c)*V(1,1.12,1),axis=-1)-r+.012*S(p[...,0]*40+i)*S(p[...,1]*38)*S(p[...,2]*42),c-r-.02,c+r+.02,i+3,.0060)
    [fire(b,('Fire','GlowO')[k%2],(x,y,z),(x+.03,y+h,z),.032-.008*(k%2),g=.0054) for k,(x,y,z,h) in enumerate(((.0,.09,.02,.16),(.005,.09,.03,.11),(.17,.0,.0,.13),(.17,.0,.012,.09),(.07,.22,-.03,.14),(.07,.22,-.02,.09)))];return b
def firebow():
    b=Bag();P=bow(b,[(-.24,-.56),(-.10,-.50),(-.10,-.34),(.03,-.14),(0,0),(.03,.14),(-.10,.34),(-.10,.50),(-.24,.56)],[.009,.020,.030,.038,.034,.038,.030,.020,.009],'Basalt','String',.0055,34)
    for i in(5,8,11,22,25,28):s=1 if i>16 else -1;fire(b,('Fire','GlowO')[i%2],P[i]+V(.01,0,0),P[i]+V(.10,s*.085,0),.026,g=.0056)
    for i in(4,7,10,23,26,29):b.ball(P[i]+V(.0,0,.028),(.012,.016,.008),'Lava',m=8)
    wrap(b,'Leather',-.085,.085,.040,7,.012,.002);[wrap(b,'Bronze',P[i][1]-.012,P[i][1]+.012,.036,2,.009,P[i][0]) for i in(12,21)];arrow(b,-.235,.36,.012,.040,feather='Fire',head='GlowO',shaft='Dark',r=.0105,s=1.25,loose=True);return b
def steam():
    b=Bag()
    def f(q):
        lathe(q,('Bronze',),(0,0,0),[(-.26,0),(-.25,.07),(-.21,.105),(.04,.108),(.09,.085),(.13,.055)],28);lathe(q,('Iron',),(0,0,0),[(.12,.052),(.34,.050),(.42,.082),(.44,.084),(.44,.070),(.34,.038),(.34,0)],24);[lathe(q,('Iron',),(0,y,0),[(0,.10),(0,.118),(.028,.118),(.028,.10)],28) for y in(-.20,-.07,.03)]
        for y in(-.185,-.056,.044):[q.ball((C(a)*.118,y,S(a)*.118),(.010,.010,.010),'Gold',(C(a),0,S(a)),m=7) for a in np.arange(10)*.628]
    along(b,f,(1,0,0),(.08,.14,0));c=V(-.02,.262,0);along(b,lambda q:lathe(q,('Iron',),(0,0,0),[(0,.020),(.03,.020),(.03,.052),(.05,.056),(.062,.050),(.062,0)],22),(0,.55,1),c,1.0,(0,1,-.55));n=V(0,.55,1)/np.linalg.norm(V(0,.55,1));b.ball(c+n*.060,(.044,.044,.008),'White',n,m=20);rod(b,'Red',[c+n*.070,c+n*.070+V(.022,.020,-.012)],.005,.0046)
    rod(b,'Bronze',curve([(.12,.235),(.17,.31),(.28,.31),(.31,.21)],16),.020,.0060);lathe(b,('Wood',),(0,0,0),[(-.15,0),(-.145,.038),(.04,.036)],14);wrap(b,'Leather',-.12,-.0,.038,4,.013);rod(b,'Wood',[V(.24,-.08,0),V(.24,.09,0)],[.028,.028],.0058);puffs(b,'Smoke',[(.60,.15,0,.038),(.66,.19,.01,.048),(.73,.15,0,.036)],.03);return b
def mortar():
    b=Bag();c0=V(.10,.17,0)
    def f(q):lavarock(q,lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-np.interp(p[...,1],(-.26,-.2,.05,.24,.32),(.09,.14,.145,.115,.135))+.006*S(p[...,1]*50)*S(np.arctan2(p[...,2],p[...,0])*5),abs(p[...,1]-.03)-.29),.082-np.hypot(p[...,0],p[...,2])-np.clip(.17-p[...,1],0,1)*4),V(-.17,-.28,-.17),V(.17,.34,.17),11,.0074);q.ball((0,.24,0),(.082,.030,.082),'GlowO',(0,1,0),m=20);[lathe(q,('Iron',),(0,y,0),[(0,.13),(0,.160),(.036,.158),(.036,.13)],28) for y in(-.16,.06)];[fire(q,('Fire','GlowO')[k],(0,.22,0),(.02*k,.46-.07*k,0),(.055,.034)[k],g=.0060) for k in(0,1)]
    along(b,f,(1,.10,0),c0);lathe(b,('Dark',),(0,0,0),[(-.16,0),(-.155,.040),(.05,.038)],14);wrap(b,'Leather',-.13,-.0,.040,4,.013);rod(b,'Iron',curve([(-.06,.33),(.03,.40),(.16,.40),(.22,.34)],12),.018,.0060);return b
def phoenix():
    b=Bag();rod(b,'Dark',curve([(.02,-.58),(-.012,-.28),(.01,.02),(-.008,.30),(.0,.48)],16),list(np.linspace(.022,.030,16)),.0062);wrap(b,'Bronze',-.13,.13,.031,7,.011);[round_(b,'Gold',y,[(0,.026),(0,.038),(.024,.038),(.024,.026)]) for y in(-.17,.15,.44)];round_(b,'Gold',-.66,[(0,0),(.05,.026),(.09,.030),(.10,.022)],x=.02)
    c=V(0,.62,0);b.add(lambda p:sm(.03,ell(p,c,(.070,.105,.066)),ell(p,c+V(.012,.125,.012),(.048,.046,.046)),cone(p,c+V(0,-.08,0),c+V(0,-.15,0),.045,.022)),c-V(.10,.20,.10),c+V(.10,.20,.10),'Fire',.0060,None,.36);b.add(lambda p:cone(p,c+V(.045,.128,.020),c+V(.115,.105,.040),.022,.005),c+V(.01,.05,-.02),c+V(.13,.17,.08),'Gold',.0052,None,.4);[b.ball(c+V(.030+.0*s,.140,.012+s*.040),(.011,.013,.009),'Dark',m=8) for s in(-1,1)]
    for s in(-1,1):
        for k in range(7):a=.35+k*.20;fin(b,('Fire','GlowO','Red')[k%3],c+V(s*.05,.05-.018*k,-.01),c+V(s*(.05+.30*C(a-.55)),.05+.30*S(1.55-a*.95),-.015*k),.036,.011)
    [fire(b,('Fire','GlowO','Red')[k%3],c+V(.012*k,.150,.01),c+V(-.05+.045*k,.265-.012*abs(k-1),.0),.018,g=.0052) for k in range(3)];[fin(b,('Red','Fire','GlowO')[k%3],c+V(.012*(k-2),-.10,-.02),c+V(.075*(k-2),-.29+.02*abs(k-2),-.04),.026,.010) for k in range(5)];return b
W0=dict(String='#ffb02e',Iron='#565d68',Wood='#7a5236',Leather='#5a3222',Bronze='#c07a34',Gold='#e6ab2e',Dark='#2a2429',Basalt='#3d3840',Lava='#ff6a1c',GlowO='#ffb02e',Fire='#ff5a1c',Red='#c8302a',White='#f6f1e6',Smoke='#e6e8ec')
FAT.update(smith=(1.15,1,1.15),baxe2=(1.05,1,1.2),flail=(1.05,1,1.05),ember=(1.35,1,1.45),molten=(1.15,1,1.2))
publish_weapons([
('smith','Smith Hammer','Made for hot iron. Every Volcano player begins with it.',smith,(5,5,3),'up',.74,None,W0),
('baxe2','Lava Axe','Black rock that never cooled down inside.',baxe2,(7,4,4),'up',.72,None,W0),
('flail','Magma Flail','A ball of magma with iron spikes, on a chain.',flail,(8,4,5),'up',.80,None,W0),
('ember','Ember Blade','A thin dark blade with a burning edge.',ember,(7,9,4),'up',.76,None,W0),
('molten','Molten Greatsword','A piece of the volcano with a handle.',molten,(10,5,7),'up',.78,None,W0),
('coals','Hot Coals','Straight out of the forge. Every Volcano player begins with them.',coals,(4,6,4),'throw',.70,'#ff6a1c',W0),
('firebow','Fire Bow','The arrows light themselves.',firebow,(6,7,7),'bow',.76,'#ff5a1c',W0),
('steam','Steam Cannon','Wait for the needle to reach red. Then let go.',steam,(7,5,5),'aim',.80,'#e6e8ec',W0),
('mortar','Lava Mortar','A little volcano that you aim yourself.',mortar,(10,3,6),'aim',.78,'#ff6a1c',W0),
('phoenix','Phoenix Staff','The bird at the top wakes up when you lift it.',phoenix,(9,7,8),'staff',.74,'#ff5a1c',W0)],'volcano') if __name__=='__main__' else 0
