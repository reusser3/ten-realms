"""Weapons of the Pirate cove realm"""
from weapons import *
from weapons_greek import grip
from weapons_desert import curved
from ship import tentacle
def basket(b,sl='Gold'):   # the round guard of a cutlass
    for a,x in((-.5,.115),(0,.135),(.5,.115)):rod(b,sl,curve([(.02,.085,.03*np.sign(a)),(x,.05,.085*S(a)*1.2),(x*.95,-.08,.085*S(a)*1.2),(.02,-.17,.0)],14),.013,.0056)
    b.add(lambda p:ell(p,(.0,.088,0),(.115,.020,.075)),(-.13,.05,-.09),(.13,.12,.09),sl,.0056,None,.34)
def pistol(b,L=.34,r=.030,y=.085,wood='Wood',iron='Iron'):   # a stock with a curved grip; the barrel points to +x
    b.add(lambda p:sm(.022,boxy(p,(.10,y-.022,0),(.17,.026,.028),5),cone(p,(-.03,y-.02,0),(-.075,-.07,0),.036,.034),ell(p,(-.085,-.10,0),(.042,.034,.036))),(-.16,-.16,-.06),(.29,y+.03,.06),wood,.0060,None,.34)
    along(b,lambda q:lathe(q,(iron,),(0,0,0),[(-.06,0),(-.06,r*1.05),(.05,r),(L-.05,r*.82),(L-.04,r*1.10),(L,r*1.15),(L,r*.62),(L-.06,r*.55),(L-.06,0)],20),(1,0,0),(.05,y+.012,0));[along(b,lambda q,x=x:lathe(q,('Gold',),(0,x,0),[(0,r*.9),(0,r*1.16),(.022,r*1.16),(.022,r*.9)],18),(1,0,0),(.05,y+.012,0)) for x in(.03,.14)]
    rod(b,'Gold',curve([(.05,y-.045),(.045,y-.10),(-.02,y-.10),(-.03,y-.055)],12),.0075,.0052);rod(b,iron,curve([(-.005,y+.03),(-.035,y+.075),(-.005,y+.10)],8),[.014,.013,.012,.011,.011,.010,.010,.013],.0054);knob(b,(-.095,-.125,0),(.030,.016,.030),'Gold')
def cutlass():
    b=Bag();steel(b,curved((.17,.86),.085,-.075),'Steel','Edge',.018,.028,groove=lambda p:np.maximum(abs(p[...,0]+.05-.23*np.clip(p[...,1]-.38,-.3,1)**2)-.008,np.maximum(.2-p[...,1],p[...,1]-.60)));basket(b);grip(b,-.17,.07,.030,'Leather',8);knob(b,(0,-.19,0),.036);tassel(b,(0,-.215,0),1.0,'Red');return b
def baxe():
    b=Bag();lathe(b,('Wood',),(0,0,0),[(-.38,0),(-.375,.034),(-.32,.036),(-.28,.028),(.74,.026),(.75,0)],16);Q=[(.0,.52),(.07,.515)]+out((.08,.51),(.16,.43),(.23,.33),n=8)+out((.24,.335),(.315,.47),(.32,.60),(.26,.735),n=14)+out((.25,.73),(.17,.66),(.08,.625),n=8)+[(0,.62)];steel(b,Q,'Steel','Edge',.022,.034);rod(b,'Steel',curve([(-.02,.575),(-.10,.59),(-.17,.55),(-.215,.45)],12),list(np.linspace(.036,.006,12)),.0060);b.add(lambda p:boxy(p,(0,.57,0),(.044,.075,.040),4),(-.06,.48,-.05),(.06,.66,.05),'Iron',.0058,None,.34);wrap(b,'Rope',-.24,.02,.031,10,.012);wrap(b,'Red',.40,.46,.030,3,.012);rod(b,'Red',curve([(.02,.42,.02),(.09,.36,.03),(.07,.28,.03),(.12,.22,.02)],10),list(np.linspace(.016,.010,10)),.0056);return b
def anchorh():
    b=Bag();lathe(b,('Wood',),(0,0,0),[(-.36,0),(-.355,.032),(-.30,.036),(-.26,.029),(.30,.030)],16);wrap(b,'Rope',-.20,.10,.032,10,.013);rod(b,'Iron',[V(0,.26,0),V(0,.78,0)],[.038,.044],.0066);P=curve([(-.335,.52),(-.29,.70),(-.15,.82),(0,.85),(.15,.82),(.29,.70),(.335,.52)],22);rod(b,'Iron',P,list(np.interp(np.linspace(-1,1,22),(-1,0,1),(.026,.056,.026))),.0068)
    for s in(-1,1):steel(b,[(s*.335,.42),(s*.42,.56),(s*.335,.60),(s*.245,.56)],'Iron','Edge',.026,.020)
    rod(b,'Iron',[V(-.20,.36,0),V(.20,.36,0)],.026,.0062);[knob(b,(s*.215,.36,0),.036,'Gold') for s in(-1,1)];[knob(b,(x,y,.046),(.016,.016,.010),'Gold',10) for x,y in((0,.50),(0,.62),(0,.74))];rod(b,'Rope',[V(.055*C(a),.30+a*.028,.055*S(a)) for a in np.linspace(0,8,46)],.013,.0058);knob(b,(0,-.37,0),(.040,.028,.040),'Iron');return b
def shark():
    b=Bag();steel(b,curved((.10,.98),.080,-.045,.26),'Tooth','Edge',.020,.026)
    for i in range(6):y=.36+i*.09;x=-.09-.018*S(i*.6)+.02*i*.4;steel(b,[(x+.02,y-.035),(x-.055,y+.018),(x+.02,y+.035)],'Edge','Edge',.012,.012)
    b.add(lambda p:(lambda q:cut(sm(.025,ell(q,(0,.12,0),(.098,.135,.082)),ell(q,(0,.215,.0),(.090,.075,.078))),boxy(q,(0,.275,0),(.056,.075,.10),4),.012))(ax(p)),(-.13,-.04,-.11),(.13,.31,.11),'Shark',.0064,None,.36);b.add(lambda p:ell(p,(0,.13,.030),(.066,.105,.062)),(-.08,.0,-.05),(.08,.25,.10),'Belly',.0060,None,.36)
    [cyl(b,'White',(s*x,.262,z),(s*x*.9,.312,z),.013,6,.001) for s in(-1,1) for x,z in((.066,.045),(.072,.005),(.062,-.035))];[b.ball((s*.072,.165,.040),(.014,.017,.010),'Dark',(s,0,.6),m=9) for s in(-1,1)];[rod(b,'Dark',[V(s*.088,y,.022),V(s*.080,y+.035,.040)],.0045,.0048) for s in(-1,1) for y in(.055,.08,.105)]
    for s in(-1,1):fin(b,'Shark',V(s*.07,.09,0),V(s*.21,.155,0),.050,.014)
    fin(b,'Shark',V(0,.09,-.06),V(0,.02,-.19),.05,.013,(1,0,0));grip(b,-.20,.0,.031,'Leather',8);fin(b,'Shark',V(0,-.20,0),V(-.10,-.31,0),.036,.013);fin(b,'Shark',V(0,-.20,0),V(.10,-.29,0),.034,.013);return b
def krakenb():
    b=Bag();n=36;t=np.linspace(0,1,n);w=.066*(1-t**3*.8);x=.035*S(t*np.pi*2.4);L=[(a-c,.20+.72*k) for a,c,k in zip(x,w,t)];R=[(a+c,.20+.72*k) for a,c,k in zip(x,w,t)];steel(b,L+[(x[-1],1.02)]+R[::-1],'Ghost','GlowG',.021,.026);[knob(b,(.035*S(k*np.pi*2.4),.20+.72*k,.022),(.015,.020,.008),'GlowG',10) for k in(.15,.35,.55,.75)]
    b.add(lambda p:sm(.03,ell(p,(0,.13,0),(.098,.092,.080)),ell(p,(0,.075,0),(.070,.050,.062))),(-.12,.0,-.10),(.12,.24,.10),'Kraken',.0064,None,.34);[b.ball((s*.045,.135,.066),(.026,.022,.016),'Eye',m=12) for s in(-1,1)];[b.ball((s*.045,.133,.081),(.007,.017,.006),'Dark',m=8) for s in(-1,1)]
    for s in(-1,1):
        tentacle(b,[(s*.06,.10,0),(s*.16,.07,.02),(s*.24,.13,.0),(s*.235,.24,-.01),(s*.17,.255,.0),(s*.175,.205,.01)],.034,'Kraken','Sucker',(0,1,.4),7,.20);tentacle(b,[(s*.05,.08,.03),(s*.10,.0,.05),(s*.045,-.08,.045),(s*-.035,-.13,.03),(s*-.03,-.20,-.01)],.024,'Kraken','Sucker',(s,0,1),5,.35,26);tentacle(b,[(s*.05,.17,.0),(s*.09,.27,.03),(s*.045,.37,.035),(s*.075,.46,.01)],.022,'Kraken','Sucker',(0,0,1),5,.25,24)
    lathe(b,('Gold',),(0,0,0),[(-.20,.024),(.08,.026)],14);round_(b,'Gold',-.27,[(0,0),(.01,.032),(.035,.042),(.06,.028),(.075,.024)]);knob(b,(0,-.24,.036),(.02,.02,.012),'GlowG');return b
def bomb():
    b=Bag();b.ball((0,.02,0),(.185,)*3,'Iron',m=34);along(b,lambda q:lathe(q,('Dark',),(0,.165,0),[(0,.05),(0,.062),(.055,.060),(.055,.0)],18),(.25,1,0),(0,.02,0));rod(b,'Rope',curve([(.055,.235),(.09,.31),(.04,.37),(.10,.43)],14),.018,.0058);e=V(.10,.43,0);[fin(b,'Glow',e,e+V(C(a),S(a),.3*S(a*2))*.085,.014,.008,g=.0050) for a in np.arange(8)*.7854];knob(b,e,.026,'Glow',12)
    c=V(0,.02,.178);b.add(lambda p:np.maximum(sm(.012,ell(p,(0,.045,0),(.082,.072,.2)),boxy(p,(0,-.035,0),(.045,.032,.2),4)),abs(np.linalg.norm(p-V(0,.02,0),axis=-1)-.186)-.006)*.9+0*p[...,0],(-.10,-.09,.12),(.10,.13,.22),'Bone',.0052,None,.4);[b.ball((s*.034,.045,.183),(.022,.024,.014),'Dark',(0,0,1),m=12) for s in(-1,1)];b.ball((0,.008,.190),(.009,.012,.008),'Dark',(0,0,1),m=8);[rod(b,'Dark',[V(x,-.030,.186),V(x,-.058,.180)],.0045,.0046) for x in(-.022,0,.022)];return b
def flint():b=Bag();pistol(b);knob(b,(.0,.07,.032),(.030,.022,.008),'Gold');return b
def blunder():
    b=Bag();pistol(b,.40,.036,.10);along(b,lambda q:lathe(q,('Gold',),(0,0,0),[(0,.036),(.06,.050),(.13,.090),(.145,.092),(.145,.080),(.06,.040),(.0,.0)],26),(1,0,0),(.43,.112,0));b.add(lambda p:sm(.02,boxy(p,(-.20,.055,0),(.13,.040,.030),4),ell(p,(-.33,.035,0),(.045,.070,.032))),(-.40,-.06,-.05),(-.04,.13,.05),'Wood',.0062,None,.34);[knob(b,(x,.055,.031),(.012,.012,.007),'Gold',8) for x in(-.14,-.21,-.28)];return b
def deckc():
    b=Bag()
    def f(q):
        lathe(q,('Iron',),(0,0,0),[(-.30,0),(-.295,.075),(-.26,.105),(-.12,.110),(.12,.092),(.30,.084),(.32,.108),(.36,.112),(.36,.074),(.24,.066),(.24,0)],30);knob(q,(0,-.335,0),.036);[lathe(q,('Gold',),(0,y,0),[(0,.10),(0,.122),(.034,.120),(.034,.10)],28) for y in(-.22,-.02)];lathe(q,('Gold',),(0,.17,0),[(0,.085),(0,.102),(.03,.100),(.03,.085)],28)
    along(b,f,(1,0,0),(.12,.15,0));b.add(lambda p:boxy(p,(.06,.045,0),(.19,.034,.075),6),(-.15,0,-.09),(.27,.09,.09),'Wood',.0062,None,.34);lathe(b,('Wood',),(0,0,0),[(-.15,0),(-.145,.038),(.03,.036)],14);wrap(b,'Rope',-.12,-.0,.038,4,.013);rod(b,'Wood',[V(.20,-.10,0),V(.20,.03,0)],[.030,.030],.0058);rod(b,'Rope',curve([(-.09,.25),(-.10,.31),(-.15,.33)],8),.010,.0054);e=V(-.15,.335,0);[fin(b,'Glow',e,e+V(C(a),S(a),0)*.055,.011,.007,g=.0050) for a in np.arange(6)*1.047]
    c=V(.02,.262,0);[knob(b,(.10+x,.155,s*.112),(.022,.022,.010),'Bone',10) for x in(0,) for s in(-1,1)];return b
def lantern():
    b=Bag();rod(b,'Wood',curve([(.02,-.56),(-.012,-.25),(.01,.05),(-.01,.40),(.0,.60)],14),.026,.0062);rod(b,'Wood',curve([(.0,.58),(.03,.74),(.16,.80),(.26,.72)],14),list(np.linspace(.028,.016,14)),.0060);wrap(b,'Rope',-.13,.13,.034,8,.012);[round_(b,'Iron',y,[(0,.026),(0,.038),(.024,.038),(.024,.026)]) for y in(-.17,.15,.54)];round_(b,'Iron',-.63,[(0,0),(.04,.026),(.08,.030),(.09,.022)],x=.02)
    c=V(.26,.50,0);rod(b,'Iron',[V(.26,.71,0),c+V(0,.15,0)],.008,.0052);lathe(b,('Iron',),c,[(-.135,0),(-.13,.085),(-.10,.090),(-.10,.0)],20);lathe(b,('Iron',),c,[(.095,.0),(.095,.092),(.115,.088),(.155,.030),(.165,0)],20);[rod(b,'Iron',[c+V(C(a)*.078,-.10,S(a)*.078),c+V(C(a)*.088,0,S(a)*.088),c+V(C(a)*.078,.10,S(a)*.078)],.009,.0052) for a in np.arange(6)*1.047]
    fire(b,'GlowG',c-V(0,.07,0),c+V(0,.085,0),.050,g=.0058);[b.ball(c+V(s*.022,-.012,.046),(.010,.014,.008),'Dark',m=8) for s in(-1,1)];b.ball(c+V(0,-.042,.044),(.012,.008,.008),'Dark',m=8);rod(b,'Bone',curve([(-.02,.56,.02),(-.07,.62,.02),(-.12,.60,.02)],8),.012,.0054);tentacle(b,[(-.02,.18,.02),(.055,.24,.02),(-.01,.31,.045),(-.055,.38,.0),(.03,.45,-.02),(.10,.50,.01)],.020,'Kraken','Sucker',(0,0,1),6,.3,28);return b
W0=dict(Steel='#7f8c9e',Edge='#dfe7ee',Iron='#4d555f',Wood='#8a5a34',Leather='#6b3f26',Rope='#d8bf90',Gold='#e0a83a',Red='#c8372f',Tooth='#aeb8c4',Shark='#5a7d99',Belly='#e6edf2',White='#fbf8f0',Dark='#22242c',Kraken='#8a3f8f',Sucker='#f0b8cf',Eye='#ffd23a',Ghost='#2f8f7a',GlowG='#7dffd0',Glow='#ffc21a',Bone='#f3ead6')
FAT.update(cutlass=(1.2,1,1.2),anchorh=(1.05,1,1.15),shark=(1.2,1,1.2),krakenb=(1.1,1,1.15),baxe=(1.15,1,1.3))
w=lambda **k:{**W0,**k}
publish_weapons([
('cutlass','Cutlass','Short, wide and made for a crowded deck. Every Pirate player begins with it.',cutlass,(4,6,3),'up',.74,None,W0),
('baxe','Boarding Axe','The hook on the back holds a ship close.',baxe,(6,5,3),'up',.74,None,W0),
('anchorh','Anchor Hammer','A real anchor on a stick. Slow, but nobody stays standing.',anchorh,(10,2,4),'up',.76,None,W0),
('shark','Shark Saber','A shark bites the blade, and the blade bites too.',shark,(7,8,4),'up',.76,None,W0),
('krakenb','Kraken Blade','A small kraken holds on to a ghost blade and never lets go.',krakenb,(9,7,6),'up',.76,None,W0),
('bomb','Black Bomb','Light it, throw it, duck. Every Pirate player begins with it.',bomb,(6,3,4),'throw',.72,'#4d555f',W0),
('flint','Flintlock','One shot, one puff of smoke.',flint,(5,6,6),'aim',.90,'#ffc21a',W0),
('blunder','Blunderbuss','A wide mouth full of old coins. Best from close by.',blunder,(8,5,4),'aim',.84,'#e0a83a',W0),
('deckc','Deck Cannon','Somebody carried a ship cannon to land.',deckc,(10,2,7),'aim',.82,'#4d555f',W0),
('lantern','Ghost Lantern','The flame inside is somebody. Set it free and it finds your enemy.',lantern,(8,7,8),'staff',.72,'#7dffd0',W0)],'pirate') if __name__=='__main__' else 0
