"""Weapons of the Jungle realm"""
from weapons import *
from weapons_greek import grip
from weapons_china import cane
def plume2(b,c,d,L,sl,w=.030,n=(0,0,1)):c=V(*c);d=V(*d)/np.linalg.norm(d);frond(b,sl,[c,c+d*L*.55+V(0,0,.012),c+d*L],w,n,.16)
def machete():
    b=Bag();Q=[(-.030,.10)]+out((-.032,.14),(-.040,.40),(-.070,.66),(-.055,.80),n=14)+[(.0,.90)]+out((.10,.84),(.115,.66),(.075,.38),(.034,.14),n=16)+[(.032,.10)];steel(b,Q,'Steel','Edge',.016,.024);[knob(b,(x,y,.012),(r,r*1.3,.006),'Rust',8) for x,y,r in((.02,.60,.022),(-.01,.42,.014),(.05,.74,.014))]
    lathe(b,('Wood',),(0,0,0),[(-.22,0),(-.215,.036),(-.18,.042),(-.12,.030),(.02,.030),(.08,.036),(.105,.030)],16);wrap(b,'Vine',-.11,.02,.032,6,.011);tleaf2(b,(.03,.03,.02),(.13,.0,.05));tleaf2(b,(-.03,.02,.02),(-.11,-.04,.05));rod(b,'Rope',curve([(0,-.215),(.05,-.29),(-.01,-.33),(-.02,-.24)],14),.009,.0054);return b
def tleaf2(b,a,c,w=.034,sl='Leaf'):frond(b,sl,[a,(V(*a)+V(*c))/2+V(0,.02,0),c],w,(0,0,1),.22)
def obsidian():
    b=Bag();b.add(lambda p:boxy(p,(0,.46,0),(.072,.34,.030),5),(-.10,.08,-.05),(.10,.84,.05),'Wood',.0066,None,.34)
    for s in(-1,1):
        for i in range(6):y=.20+i*.108;steel(b,[(s*.055,y-.048),(s*.128,y-.022),(s*.150,y+.012),(s*.118,y+.044),(s*.055,y+.046)],'Obs','ObsE',.014,.020)
    steel(b,[(-.055,.77),(-.03,.87),(0,.905),(.035,.86),(.055,.77)],'Obs','ObsE',.014,.020);[rod(b,'Paint',[V(-.050,y,.030),V(0,y+.045,.034),V(.050,y,.030)],.0085,.0052) for y in(.26,.36,.46,.56,.66)];knob(b,(0,.18,.032),(.024,.024,.012),'Jade')
    lathe(b,('Wood',),(0,0,0),[(-.20,0),(-.195,.040),(-.165,.044),(-.13,.028),(.10,.030),(.16,.046)],16);wrap(b,'Red',-.12,.08,.031,8,.011);[plume2(b,(.02*s,-.19,.02),(.35*s,-1,.1),.20,('Blue2','Yellow','Red')[k],.022) for k,s in enumerate((-1,0,1))];return b
def tiki():
    b=Bag();lathe(b,('Wood',),(0,0,0),[(-.34,.026),(.36,.032),(.42,.034)],16);wrap(b,'Vine',-.12,.10,.032,8,.011);round_(b,'Jade',-.38,[(0,0),(.006,.036),(.04,.040),(.06,.028)])
    f=lambda p:boxy(p,(0,.58,0),(.225,.165,.145),6)
    def head(p):q=ax(p);d=sm(.02,f(p),boxy(q,(0,.655,.140),(.150,.030,.040),4),boxy(p,(0,.585,.155),(.036,.055,.035),4));d=cut(d,ell(q,(.085,.590,.155),(.040,.034,.040)),.01);return cut(d,boxy(p,(0,.485,.155),(.120,.038,.045),5),.01)+.0035*S(p[...,0]*60)*S(p[...,1]*50+1)*S(p[...,2]*55)
    b.add(head,(-.25,.38,-.17),(.25,.77,.22),'Stone',.0076,None,.30);[b.ball((s*.085,.590,.135),(.028,.026,.02),'Glow',m=12) for s in(-1,1)];[slab(b,'Bone',(x-.017,.463,.13),(x+.017,.505,.172)) for x in(-.075,-.025,.025,.075)]
    b.add(lambda p:ell(p,(.10,.745,-.03),(.13,.035,.12))+shag(p,60,.006),(-.05,.69,-.17),(.25,.80,.11),'Moss',.0076,None,.24);[wrap(b,'Rope',y,y+.045,.036,3,.012) for y in(.35,)];tleaf2(b,(-.12,.74,.05),(-.24,.86,.08),.045);tleaf2(b,(-.10,.74,.05),(-.08,.90,.08),.042,'Leaf2');return b
def jaguar():
    b=Bag();Q=[(-.040,.20)]+out((-.045,.24),(-.10,.48),(-.075,.72),(.04,.93),n=18)+out((.04,.93),(.045,.72),(.075,.50),(.050,.24),n=18)+[(.042,.20)];Q=[(x+.0,y) for x,y in Q];steel(b,Q,'Obs','ObsG',.020,.026);[knob(b,(x,y,.019),(.013,.017,.007),'Glow',9) for x,y in((-.004,.34),(-.016,.47),(-.012,.60),(.004,.73))]
    def hd(q):
        q.add(lambda p:(lambda q0:sm(.02,ell(q0,(0,.02,0),(.088,.078,.075)),ell(q0,(.030,-.012,.060),(.036,.030,.040)),ell(q0,(0,-.040,.048),(.034,.022,.036)),ell(q0,(.062,.090,-.01),(.026,.030,.016))))(ax(p)),(-.11,-.08,-.09),(.11,.14,.12),'Gold',.0058,None,.38);b0=q;[b0.ball((s*.036,.034,.066),(.015,.015,.010),'Eye',m=10) for s in(-1,1)];b0.ball((0,.004,.098),(.014,.010,.009),'Dark',m=8);[b0.ball((s*x,y,z),(.013,.010,.008),'Spot',(s*x,y-.02,z),m=8) for s in(-1,1) for x,y,z in((.050,.070,.045),(.074,.040,.035),(.078,.000,.030),(.025,.088,.035),(.083,.035,-.010))];[cyl(b0,'Bone',(s*.018,-.022,.085),(s*.018,-.058,.088),.0075,6,.001) for s in(-1,1)]
    into(b,mul((lambda q:(hd(q),q)[1])(Bag()),t=(0,.115,.012),s=1.15));rod(b,'Gold',curve([(-.05,.10),(-.13,.12),(-.18,.20),(-.155,.26)],12),list(np.linspace(.024,.007,12)),.0058);rod(b,'Gold',curve([(.05,.10),(.13,.12),(.18,.20),(.155,.26)],12),list(np.linspace(.024,.007,12)),.0058);grip(b,-.20,.03,.031,'Spot',8,'Gold');knob(b,(0,-.225,0),.034,'Jade',14);[plume2(b,(0,-.24,.0),(.5*s,-1,0),.17,sl,.022) for s,sl in((-1,'Red'),(0,'Yellow'),(1,'Teal2'))];return b
def quetzal():
    b=Bag();cyl(b,'Wood',(0,-.60,0),(0,.42,0),.022,14);[round_(b,'Gold',y,[(0,.021),(0,.031),(.02,.031),(.02,.021)]) for y in(-.38,-.17,.15)];wrap(b,'Red',-.14,.145,.026,9,.010);round_(b,'Gold',-.68,[(0,0),(.05,.028),(.09,.030),(.11,.022)])
    steel(b,[(-.018,.66),(-.055,.74),(-.040,.86),(0,1.02),(.040,.86),(.055,.74),(.018,.66)],'JadeB','JadeE',.022,.020);knob(b,(0,.80,0),(.020,.038,.032),'Glow',12)
    b.add(lambda p:(lambda q:cut(sm(.022,ell(q,(0,.545,0),(.075,.088,.070)),ell(q,(.020,.625,.010),(.040,.060,.036))),boxy(q,(0,.66,0),(.02,.07,.06),4),.01))(ax(p)),(-.10,.44,-.09),(.10,.70,.09),'Snake',.0060,None,.38);[b.ball((s*.052,.575,.046),(.020,.020,.014),'Eye',m=11) for s in(-1,1)];[b.ball((s*.055,.577,.058),(.008,.011,.006),'Dark',m=7) for s in(-1,1)];b.add(lambda p:sm(.01,*[ell(p,(s*.045,.600,.048),(.030,.010,.022)) for s in(-1,1)]),(-.09,.58,.01),(.09,.62,.08),'Gold',.0052,None,.4)
    for k in range(11):a=-1.75+k*.35;d=V(S(a),-C(a)*.55+.35,-.02);plume2(b,V(0,.505,-.02)+d*.05,d,.215-.02*abs(k-5)*.6,('Red','Teal2','Yellow','Snake')[k%4],.030)
    for k in range(9):a=-1.6+k*.4;d=V(S(a),-C(a)*.6+.2,.03);plume2(b,V(0,.500,.02)+d*.04,d,.125,('Yellow','Red')[k%2],.024)
    for s in(-1,1):rod(b,'Rope',[V(s*.012,.44,.02),V(s*.05,.34,.03),V(s*.045,.27,.03)],.006,.0052);plume2(b,(s*.045,.275,.03),(s*.2,-1,0),.14,('Blue2','Red')[s>0],.022)
    return b
def bolas():
    b=Bag()
    def nut(q,s=1):
        q.add(lambda p:ell(p,(0,0,0),(.098,.105,.098))+.004*S(p[...,1]*70+S(p[...,0]*40)*2)*S(np.arctan2(p[...,2],p[...,0])*9),(-.12,-.12,-.12),(.12,.12,.12),'Coco',.0066,None,.34);[q.ball((x,y,.092),(.014,.016,.010),'Dark',m=8) for x,y in((-.028,.03),(.028,.03),(0,-.02))];wrap(q,'Rope',.075,.105,.045,2,.010)
    C0=[(.36,.20),(.44,-.12),(.10,-.32)]
    for i,(x,y) in enumerate(C0):
        e=V(x,y,.03*(i-1));d=V(0,.02,0)-e;d/=np.linalg.norm(d);along(b,nut,d,e,(1,1,.9)[i]);m=(e+d*.09);rod(b,'Rope',curve([tuple(m),tuple(m*.5+V(.02,.04*(1-i),0)),(0,.02,0)],14),.0095,.0056)
    rod(b,'Rope',[V(.030*C(a),.02+.030*S(a),0) for a in np.linspace(0,6.283,16)],.014,.0056);rod(b,'Red',curve([(0,.0),(-.06,-.04),(-.10,.03),(-.16,-.01)],10),list(np.linspace(.016,.010,10)),.0056);return b
def boomer():
    b=Bag();Q=out((-.33,-.30),(-.40,-.20),(-.20,.06),(-.06,.27),(.10,.32),(.33,.14),(.44,.0),n=36)+out((.44,-.02),(.37,-.07),(.20,.08),(.05,.14),(-.05,.02),(-.20,-.20),(-.27,-.32),n=36);plate2(b,Q,'Wood',.022,0,.014)
    for s in(-1,1):[plate2(b,L,sl,.004,s*.022,.003,.0050) for L,sl in(([(.32,.105),(.375,.055),(.335,.0),(.275,.050)],'Red'),([(.245,.160),(.285,.125),(.235,.075),(.195,.105)],'Yellow'),([(-.345,-.185),(-.295,-.110),(-.235,-.150),(-.285,-.235)],'Teal2'),([(-.255,-.060),(-.215,.0),(-.155,-.045),(-.195,-.10)],'Yellow'))];rod(b,'Bone',[V(.03+.060*C(a),.215+.060*S(a),s*.022) for a in np.linspace(0,6.283,18)],.008,.0050);b.ball((.03,.215,s*.021),(.030,.030,.010),'Red',(0,0,1),m=14)
    m=Bag();m.L=[(v-V(-.24,-.14,0),*r) for v,*r in b.L];m.F=b.F;return m
def pbow():
    b=Bag();P=bow(b,[(-.25,-.55),(-.13,-.53),(-.05,-.36),(.02,-.13),(0,0),(.02,.13),(-.05,.36),(-.13,.53),(-.25,.55)],[.010,.018,.026,.032,.030,.018,.010],'Wood');wrap(b,'Red',-.08,.08,.035,7,.011,.004);[wrap(b,'Rope',P[i][1]-.02,P[i][1]+.02,.030,2,.009,P[i][0]) for i in(8,17)]
    for i in(3,4,5,6,7,18,19,20,21,22):
        s=1 if i>12 else -1;plume2(b,P[i]+V(.01,0,.012),(1,.55*s,.1),.17-.012*abs((i if s>0 else 25-i)-20),('Red','Yellow','Blue2','Leaf','Teal2')[i%5],.028)
    arrow(b,-.27,.36,.012,.038,feather='Red',head='Obs',shaft='Bamboo',s=1.15,loose=True);return b
def piranha():
    b=Bag()
    def f(q):cane(q,-.30,.24,.095,3,k=24);[wrap(q,'Rope',y,y+.045,.099,3,.012) for y in(-.27,.165)]
    along(b,f,(1,0,0),(.10,.13,0));c=V(.42,.135,0)
    b.add(lambda p:(lambda q:cut(sm(.02,ell(q,(-.05,0,0),(.13,.098,.070)),ell(q,(.035,-.045,0),(.085,.050,.058))),boxy(q,(.085,-.004,0),(.075,.020,.08),4),.008))(p-c),c-V(.20,.12,.09),c+V(.16,.12,.09),'Fish',.0060,None,.38);b.ball(c+V(.02,-.012,0),(.075,.030,.050),'Mouth',m=14)
    for s in(-1,1):b.ball(c+V(.025,.050,s*.058),(.024,.024,.014),'White',(0,0,s),m=12);b.ball(c+V(.032,.050,s*.070),(.010,.011,.006),'Dark',(0,0,s),m=8);[cyl(b,'White',c+V(x,.018,s*z),c+V(x+.004,-.012,s*z),.010,6,.001) for x,z in((.090,.018),(.066,.036),(.040,.046))];[cyl(b,'White',c+V(x,-.030,s*z),c+V(x+.002,.004,s*z),.010,6,.001) for x,z in((.100,.015),(.076,.034),(.050,.044))];fin(b,'FishF',c+V(-.04,-.02,s*.066),c+V(-.13,-.07,s*.13),.030,.007,(0,1,0))
    fin(b,'FishF',c+V(-.03,.08,0),c+V(-.13,.19,0),.045,.009);lathe(b,('Wood',),(0,0,0),[(-.15,0),(-.145,.036),(.03,.034)],14);wrap(b,'Vine',-.12,.0,.036,5,.012);rod(b,'Wood',[V(.26,-.10,0),V(.26,.03,0)],[.028,.030],.0058);tleaf2(b,(-.02,.225,.04),(-.14,.30,.09),.042);tleaf2(b,(.02,.23,.03),(.0,.35,.06),.040,'Leaf2')
    [knob(b,(x,y,z),r,'Water',9) for x,y,z,r in((.62,.17,.02,.016),(.66,.11,-.01,.011),(.60,.08,.03,.010))];return b
def idolm():
    b=Bag();c=V(.02,.20,0);q=Bag()
    q.add(lambda p:(lambda k:cut(cut(sm(.018,both(ell(p,(0,0,0),(.225,.285,.10)),-p[...,2]-.02,.02),boxy(k,(0,.085,.090),(.150,.022,.032),4),ell(p,(0,-.005,.115),(.036,.070,.040)),ell(k,(.165,-.05,.05),(.040,.045,.040))),ell(k,(.080,.030,.115),(.046,.028,.050)),.008),boxy(p,(0,-.130,.10),(.085,.030,.045),4),.008))(ax(p)),(-.26,-.31,-.05),(.26,.31,.17),'Gold',.0070,None,.34)
    [q.ball((s*.080,.030,.074),(.036,.021,.020),'Glow',m=12) for s in(-1,1)];q.ball((0,-.130,.066),(.075,.024,.020),'Glow',m=14);[slab(q,'Gold',(x-.010,-.16,.07),(x+.010,-.10,.100)) for x in(-.045,0,.045)];[q.ball((s*.165,-.05,.085),(.018,.018,.012),'Jade',m=10) for s in(-1,1)];q.ball((0,.165,.088),(.034,.034,.018),'Jade',m=14)
    for k in range(13):
        a=-1.5+k*.25;d=V(S(a),C(a),0);o=V(d[0]*.215,d[1]*.265,.02);(plume2(q,o,d,.21,('Red','Teal2','Yellow')[k//2%3],.034) if k%2==0 else fin(q,'Gold',o,o+d*.12,.026,.012))
    into(b,mul(q,(0,1,0),(0,0,1),(0,.30,0),1.0));lathe(b,('Wood',),(0,0,0),[(-.22,0),(-.215,.034),(.05,.034),(.09,.040)],16);wrap(b,'Red',-.17,.03,.034,7,.011);knob(b,(0,-.235,0),.036,'Jade',14);return b
W0=dict(Steel='#8b8f86',Edge='#e6e9e2',Rust='#a5673a',Wood='#8a5a34',Vine='#4f8a3a',Leaf='#4f9a3c',Leaf2='#8cc25a',Rope='#d8bf90',Obs='#2a2733',ObsE='#8f86a8',ObsG='#ff9a3a',Paint='#e8b13c',Jade='#3fb08a',JadeB='#2fa884',JadeE='#bdf5dc',Red='#d63a2c',Yellow='#ffc83d',Blue2='#2f6fc0',Teal2='#1fa79a',Stone='#9a9a8a',Glow='#ffb52e',Bone='#f6ead0',Moss='#6fa04a',Gold='#e6ab2e',Eye='#ffe04a',Dark='#1f1a1c',Spot='#4a2c1c',Snake='#2f9a5a',Coco='#7a4c2c',Bamboo='#b9c25a',String='#f2e6cf',Fish='#3f86a8',FishF='#e2553a',Mouth='#7a1f2a',White='#fbf8f0',Water='#9fe8ff')
FAT.update(machete=(1.3,1,1.4),obsidian=(1.15,1,1.4),tiki=(1.05,1,1.05),jaguar=(1.15,1,1.2),quetzal=(1.2,1,1.3),boomer=(1,1,1.3))
w=lambda **k:{**W0,**k}
publish_weapons([
('machete','Machete','Cuts through vines and trouble. Every Jungle player begins with it.',machete,(3,7,3),'up',.74,None,W0),
('obsidian','Obsidian Club','A wooden club with teeth of black volcanic glass.',obsidian,(6,5,3),'up',.72,None,W0),
('tiki','Stone Idol Hammer','An angry stone face from the old temple. It hates being used as a hammer.',tiki,(9,3,4),'up',.76,None,W0),
('jaguar','Jaguar Blade','A golden jaguar holds a blade that glows like embers.',jaguar,(7,8,4),'up',.76,None,W0),
('quetzal','Feathered Serpent Spear','A snake with feathers and a jade tooth. Very long reach.',quetzal,(8,6,9),'up',.72,None,w(Glow='#aaffd8')),
('bolas','Coconut Bolas','Three coconuts on a rope. Every Jungle player begins with them.',bolas,(4,5,5),'throw',.70,'#7a4c2c',W0),
('boomer','Boomerang','Hits on the way out and on the way back.',boomer,(4,7,5),'throw',.78,'#8a5a34',W0),
('pbow','Parrot Bow','Bright feathers and fast bamboo arrows.',pbow,(6,7,7),'bow',.76,'#b9c25a',W0),
('piranha','Piranha Launcher','Shoots a hungry fish. The fish comes back by itself.',piranha,(8,4,6),'aim',.80,'#3f86a8',W0),
('idolm','Golden Sun Mask','Its eyes light up, and then a beam of sunlight.',idolm,(9,6,8),'face',.74,'#ffc83d',w(Glow='#ff6a1f'))],'jungle') if __name__=='__main__' else 0
