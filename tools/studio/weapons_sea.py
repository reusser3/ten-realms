"""Weapons of the Undersea realm"""
from weapons import *
from weapons_greek import grip
from build_sea import half,pearl,star,coral
from wear import shell
def ribbed(b,y0,y1,r,sl='Coral'):lathe(b,(sl,),(0,0,0),[(y0,0),(y0+.004,r*1.2)]+[(y0+.02+(y1-y0-.03)*k/10,r*(1.12 if k%2 else .95)) for k in range(11)]+[(y1,r*.9)],16)
def coralclub():
    b=Bag();rod(b,'Coral',curve([(0,-.24),(.01,.0),(-.015,.25),(.02,.50),(0,.68)],16),list(np.interp(np.linspace(0,1,16),(0,.3,.75,1),(.030,.028,.060,.070))),.0066);r=np.random.RandomState(4)
    for i in range(15):
        y=.26+.030*i;a=i*2.4;d=V(C(a),.45,S(a));d/=np.linalg.norm(d);o=V(0,y,0)+d*.045;e=o+d*(.105+.03*(i%3));rod(b,('Coral','Coral2')[i%2],[o,(o+e)/2+V(0,.012,0),e],[.026,.022,.018],.0058);b.ball(e,(.024,)*3,('Coral2','Cream')[i%2],m=9)
    b.ball((0,.71,0),(.062,.05,.062),'Coral2',(0,1,0),m=14);wrap(b,'Weed',-.17,.10,.034,8,.013);b.ball((0,-.25,0),(.046,.036,.046),'Shell',(0,1,0),m=14);star(b,(.045,.20,.055),(.4,.3,1),.048);return b
def swordf():
    b=Bag();steel(b,[(-.030,.34),(-.026,.60),(-.012,.88),(0,1.08),(.012,.88),(.026,.60),(.030,.34)],'Steel','Edge',.018,.016)
    b.add(lambda p:(lambda q:sm(.03,ell(q,(0,.20,0),(.078,.150,.062)),cone(q,(0,.30,0),(0,.385,0),.052,.022),cone(q,(0,.10,0),(0,-.0,0),.050,.030)))(ax(p)),(-.11,-.06,-.09),(.11,.43,.09),'Fish',.0062,None,.36);b.add(lambda p:ell(p,(.028,.20,0),(.060,.135,.052)),(-.05,.05,-.07),(.10,.35,.07),'Belly',.0060,None,.36)
    [b.ball((-.008,.285,s*.050),(.018,.020,.010),'White',(0,0,s),m=11) for s in(-1,1)];[b.ball((-.008,.288,s*.059),(.009,.011,.006),'Dark',(0,0,s),m=8) for s in(-1,1)];fin(b,'Fin',V(-.055,.23,0),V(-.235,.10,0),.075,.012);[fin(b,'Fin',V(.03,.17,s*.045),V(.10,.06,s*.13),.028,.009,(1,0,0)) for s in(-1,1)];grip(b,-.17,.03,.028,'Weed',8);fin(b,'Fin',V(0,-.16,0),V(-.13,-.27,0),.040,.013);fin(b,'Fin',V(0,-.16,0),V(.13,-.27,0),.040,.013);return b
def clawh():
    b=Bag();lathe(b,('Wood',),(0,0,0),[(-.36,0),(-.355,.034),(-.30,.036),(-.26,.028),(.34,.032)],16);wrap(b,'Rope',-.20,.10,.032,9,.013);c=V(0,.56,0)
    b.add(lambda p:sm(.03,ell(p,(0,.42,0),(.085,.075,.075)),ell(p,(-.03,.56,0),(.165,.125,.100)),cone(p,(-.11,.60,0),(-.085,.84,0),.082,.020),cone(p,(-.085,.80,0),(.02,.885,0),.040,.010))+.003*S(p[...,0]*50)*S(p[...,1]*50),(-.23,.32,-.13),(.16,.93,.13),'Crab',.0072,None,.34);b.add(lambda p:sm(.02,cone(p,(.10,.58,0),(.17,.74,0),.062,.044),cone(p,(.17,.74,0),(.085,.865,0),.044,.010)),(.02,.50,-.09),(.25,.91,.09),'Crab2',.0066,None,.36);[b.ball((x,y,.0),(.022,.022,.03),'Cream',m=9) for x,y in((-.045,.70),(-.035,.77),(.115,.72),(.10,.79))];[b.ball((x,y,z),(.020,.020,.012),'Cream',(0,0,1),m=9) for x,y,z in((-.10,.56,.088),(-.02,.60,.096),(.05,.52,.090),(-.13,.66,.066))];round_(b,'Shell',.30,[(0,.03),(.012,.060),(.045,.064),(.06,.04)]);round_(b,'Gold',-.41,[(0,0),(.006,.040),(.04,.044),(.06,.030)]);return b
def eel():
    b=Bag();P=[(0,.05,0),(.04,.18,0),(-.055,.34,0),(.055,.52,0),(-.04,.70,0),(.02,.84,.0)];Q=curve(P,34);R=np.interp(np.linspace(0,1,34),(0,.2,.8,1),(.030,.052,.044,.046));f=tube(Q,list(R));lo,hi=box(Q,.07);b.add(lambda p:f(p*V(1,1,1)),lo,hi,'Eel',.0064,None,.34);b.add(lambda p:sm(.02,ell(p,(.028,.885,0),(.056,.078,.048)),ell(p,(.040,.95,.0),(.040,.045,.040))),(-.05,.78,-.07),(.12,1.02,.07),'Eel',.0058,None,.38);[b.ball((.028,.925,s*.044),(.016,.018,.010),'Glow',(0,0,s),m=11) for s in(-1,1)];[b.ball((.030,.927,s*.052),(.007,.010,.005),'Dark',(0,0,s),m=8) for s in(-1,1)];b.ball((.055,.985,0),(.022,.014,.030),'Mouth',(1,1,0),m=11);[cyl(b,'White',(.05,.985,z),(.063,1.015,z),.006,5,.001) for z in(-.016,0,.016)]
    for i in range(4,31,3):d=Q[i+1]-Q[i-1];d/=np.linalg.norm(d);n=V(-d[1],d[0],0);fin(b,'EelF',Q[i]+n*R[i]*.7,Q[i]+n*(R[i]+.055)-d*.03,.030,.008)
    for i in range(3,31,3):b.ball(Q[i]+V(0,0,R[i]*.93),(.014,.017,.008),'Glow',(0,0,1),m=9)
    [bolt3(b,x,y,s,g) for x,y,s,g in((.17,.40,.13,1),(-.16,.60,.13,-1),(.15,.76,.10,1))];grip(b,-.20,.06,.031,'Weed',9,'Gold');round_(b,'Shell',.045,[(0,.03),(.010,.075),(.03,.080),(.05,.05)]);pearl(b,(0,-.235,0),.038);return b
def bolt3(b,x,y,s,g):plate2(b,[(x+a*s*g,y+c*s) for a,c in BOLT],'Glow',.010,0,.004,.0050)
def trid():
    b=Bag();cyl(b,'Gold',(0,-.62,0),(0,.44,0),.024,16);wrap(b,'Teal',-.15,.15,.028,9,.011);[round_(b,'Gold',y,[(0,.023),(0,.038),(.026,.038),(.026,.023)]) for y in(-.42,-.19,.16,.34)];round_(b,'Gold',-.70,[(0,0),(.05,.028),(.09,.034),(.11,.024)])
    rod(b,'Gold',curve([(-.175,.70),(-.180,.56),(-.09,.47),(0,.455),(.09,.47),(.180,.56),(.175,.70)],26),.026,.0064)
    for x,y0,y1 in((-.175,.66,.90),(0,.62,1.04),(.175,.66,.90)):steel(b,[(x-.018,y0),(x-.020,y0+.07),(x-.056,y0+.055),(x-.030,y0+.15),(x,y1),(x+.030,y0+.15),(x+.056,y0+.055),(x+.020,y0+.07),(x+.018,y0)],'Gold','Shine',.022,.016)
    rod(b,'Gold',[V(0,.44,0),V(0,.66,0)],.024,.0060);shell(b,'Shell','Shell2',(0,.50,.040),.090,(0,0,1));pearl(b,(0,.475,.075),.034);[b.ball((s*.105,.485,.028),(.018,.018,.012),'Glow',(0,0,1),m=10) for s in(-1,1)];rod(b,'Coral',curve([(.02,.20,.02),(-.03,.27,.0),(.02,.34,-.02),(.03,.40,.02),(.08,.44,.03)],14),list(np.linspace(.016,.007,14)),.0056);[knob(b,(x,y,z),r,'Bubble',9) for x,y,z,r in((.10,.98,.02,.018),(-.09,1.0,-.01,.014),(.06,1.08,0,.011))];return b
def starfs():
    b=Bag()
    for k,(x,y,z,r,sl) in enumerate(((.10,.10,.0,.20,'Coral'),(-.13,-.02,.04,.14,'Fin'))):
        P=[V(x+r*S(i*2*np.pi/5+.2*k),y+r*C(i*2*np.pi/5+.2*k),z) for i in range(5)];c=V(x,y,z);b.add(lambda p,P=P,c=c,r=r:sm(.03,*[cone(p*V(1,1,1.5)-V(0,0,.5)*c,q0*V(1,1,1),c*V(1,1,1),r*.13,r*.33) for q0 in P]),c-V(r+.05,r+.05,.09),c+V(r+.05,r+.05,.09),sl,.0070,None,.34)
        for q in P:[b.ball(c+(q-c)*t+V(0,0,r*(.22-.13*t)),(r*.07*(1.2-t*.5),)*2+(r*.05,),'Cream',(0,0,1),m=8) for t in(.35,.62,.86)]
        [b.ball(c+V(s*r*.16,r*.06,r*.235),(r*.085,r*.10,r*.05),'Dark',(0,0,1),m=9) for s in(-1,1)];b.ball(c,(r*.05,)*3,'Cream',m=6)
    return b
def bubblep():
    b=Bag();P=curve([(-.37,0),(-.20,-.02),(-.04,-.06),(.14,-.06),(.30,.03),(.36,.13)],24);rod(b,'Shell',P,list(np.interp(np.linspace(0,1,24),(0,.5,1),(.028,.038,.060))),.0064);[along(b,lambda q,i=i:lathe(q,('Gold',),(0,0,0),[(-.014,.04),(-.014,np.interp(i/23,(0,.5,1),(.028,.038,.060))+.012),(.014,np.interp(i/23,(0,.5,1),(.028,.038,.060))+.012),(.014,.04)],20),P[i]-P[i-1],P[i]) for i in(3,9,16)];c=V(.375,.17,0)
    half(b,c,.120,.100,True,'Shell',9,'Shell2');b.ball(c+V(0,.05,0),(.100,.030,.100),'Bubble',(0,1,0),m=20);[pearl(b,c+V(x,y,z),r) if 0 else b.ball(c+V(x,y,z),(r,)*3,'Bubble',m=14) for x,y,z,r in((.02,.13,.02,.052),(-.06,.20,0,.034),(.09,.24,-.02,.040),(.03,.31,.01,.024))];[b.ball(c+V(x-.016,y+.02,z+r*.75),(r*.22,r*.22,r*.12),'White',(-.3,.5,.8),m=7) for x,y,z,r in((.02,.13,.02,.052),(.09,.24,-.02,.040))]
    along(b,lambda q:lathe(q,('Gold',),(0,0,0),[(-.01,.0),(-.01,.036),(.02,.042),(.045,.030)],18),(1,0,0),(-.38,0,0));coral(b,(-.02,-.02,.0),.55,'Coral',2,5);return b
def manta():
    b=Bag();P=bow(b,[(-.26,-.62),(-.17,-.50),(-.10,-.32),(-.01,-.14),(0,0),(-.01,.14),(-.10,.32),(-.17,.50),(-.26,.62)],[.007,.016,.026,.034,.036,.034,.026,.016,.007],'Manta','String',.0055,34)
    for s in(-1,1):plate2(b,[(.0,s*.08),(.105,s*.12),(.07,s*.27),(-.035,s*.46),(-.17,s*.57),(-.155,s*.48),(-.085,s*.30),(-.005,s*.13)],'Manta',.013,0,.008);plate2(b,[(.02,s*.11),(.070,s*.135),(.045,s*.25),(-.045,s*.40),(-.06,s*.32),(.0,s*.16)],'MantaB',.018,0,.006);rod(b,'Manta',curve([(.085,s*.045),(.150,s*.055),(.185,s*.02)],8),list(np.linspace(.022,.012,8)),.0058);b.ball((.075,s*.062,.030),(.016,.016,.011),'Glow',(0,0,1),m=10);[b.ball((x,s*y,.018),(.010,.012,.007),'GlowB',(0,0,1),m=8) for x,y in((.045,.17),(.015,.25),(-.03,.33))]
    b.add(lambda p:ell(p,(.045,0,0),(.070,.095,.034)),(-.05,-.12,-.05),(.14,.12,.05),'Manta',.0062,None,.36);wrap(b,'Weed',-.07,.07,.040,6,.011,.0);arrow(b,-.255,.40,.012,.044,feather='Coral',head='Shell',shaft='Gold',r=.0095,s=1.2,loose=True);return b
def puffer():
    b=Bag();c=V(.30,.16,0);along(b,lambda q:(lathe(q,('Brass',),(0,0,0),[(-.30,0),(-.29,.07),(-.26,.088),(.05,.092),(.16,.125),(.18,.128),(.18,.10),(.0,.07)],28),[lathe(q,('Gold',),(0,y,0),[(0,.086),(0,.106),(.03,.106),(.03,.086)],28) for y in(-.22,-.05)]),(1,0,0),(.06,.16,0));b.ball(c,(.160,.158,.158),'Puff',m=30);b.add(lambda p:ell(p,c+V(.012,-.035,0),(.152,.130,.150)),c-.17,c+.18,'Belly',.0072,None,.32)
    for i in range(26):t=np.arccos(1-2*(i+.5)/26);a=i*2.4;d=V(S(t)*C(a),C(t),S(t)*S(a));(d[0]>-.35 and not(d[0]>.55 and abs(d[1])<.45)) and cyl(b,'Cream',c+d*.150,c+d*.205,.014,6,.001)
    for s in(-1,1):b.ball(c+V(.085,.070,s*.115),(.040,.044,.028),'White',(.5,.3,s),m=14);b.ball(c+V(.108,.074,s*.128),(.020,.024,.014),'Dark',(.6,.2,s),m=10);fin(b,'Fin',c+V(-.04,-.02,s*.15),c+V(-.12,.02,s*.25),.045,.010,(0,1,0))
    b.ball(c+V(.155,-.010,0),(.022,.034,.044),'Coral',(1,0,0),m=14);b.ball(c+V(.172,-.010,0),(.012,.018,.026),'Mouth',(1,0,0),m=10);fin(b,'Fin',c+V(-.03,.14,0),c+V(-.12,.23,0),.045,.010);lathe(b,('Wood',),(0,0,0),[(-.15,0),(-.145,.037),(.10,.034)],14);wrap(b,'Weed',-.12,.02,.037,5,.013);[b.ball(c+V(x,y,z),(r,)*3,'Bubble',m=10) for x,y,z,r in((.24,.04,.02,.020),(.29,-.02,0,.014),(.27,.09,-.02,.012))];return b
def pearlst():
    b=Bag();ribbed_=rod(b,'Coral',curve([(.02,-.58),(-.015,-.28),(.012,.02),(-.01,.30),(.0,.50)],16),list(np.linspace(.022,.034,16)),.0062);wrap(b,'Weed',-.13,.13,.033,7,.012);[round_(b,'Gold',y,[(0,.028),(0,.040),(.024,.040),(.024,.028)]) for y in(-.17,.15)];round_(b,'Gold',-.66,[(0,0),(.05,.026),(.09,.030),(.10,.022)],x=.02);c=V(0,.62,0)
    q=Bag();half(q,(0,0,0),.185,.130,True,'Shell',9,'Shell2');into(b,mul(q,(0,1,.10),(0,0,1),tuple(c+V(0,-.02,.0))));q=Bag();half(q,(0,0,0),.185,.130,True,'Shell',9,'Shell2');into(b,mul(q,(0,-.35,1),(0,1,.35),tuple(c+V(0,.215,-.155))));pearl(b,c+V(0,.085,.02),.090);[b.ball(c+V(x,y,z),(r,)*3,'Glow',m=10) for x,y,z,r in((-.15,.13,.06,.020),(.16,.11,.05,.017),(.10,.05,.12,.014),(-.09,.04,.13,.012))]
    for s in(-1,1):rod(b,'Coral',curve([(s*.02,.36,0),(s*.11,.40,.02),(s*.15,.50,.03)],10),list(np.linspace(.022,.012,10)),.0056);rod(b,'Coral',[V(s*.10,.40,.02),V(s*.18,.40,.03)],[.016,.010],.0054);b.ball((s*.15,.505,.03),(.018,)*3,'Coral2',m=9);b.ball((s*.185,.40,.03),(.015,)*3,'Coral2',m=9)
    star(b,(.035,.22,.035),(.3,.2,1),.044);return b
W0=dict(String='#8ff0ff',Star='#ffb03a',Coral='#f0605a',Coral2='#ff9a7a',Cream='#fff0dc',Weed='#3f9a5a',Shell='#f6b8c4',Shell2='#fbe2e0',Steel='#7f8c9e',Edge='#dfe7ee',Fish='#2f6fb8',Belly='#e8f4fa',Fin='#ffb03a',White='#ffffff',Dark='#1c222c',Wood='#9a6a44',Rope='#d8bf90',Crab='#d8402c',Crab2='#f06a42',Gold='#e6ab2e',Eel='#26496a',EelF='#4a7fa8',Glow='#ffe14a',Mouth='#7a1f2a',Shine='#ffe9a0',Teal='#1f9a94',Pearl='#fdf4fb',Bubble='#c4f0ff',Manta='#2f4a86',MantaB='#5a86c8',GlowB='#8ff0ff',Brass='#b98a3a',Puff='#f2b84a')
w=lambda **k:{**W0,**k}
FAT.update(coralclub=(1.15,1,1.15),swordf=(1.25,1,1.3),clawh=(1,1,1),eel=(1.1,1,1.2),trid=(1.1,1,1.3))
publish_weapons([
('coralclub','Coral Club','It grew into a club all by itself. Every Undersea player begins with it.',coralclub,(4,6,3),'up',.76,None,W0),
('swordf','Swordfish Sword','Nobody asked the fish. It seems proud, though.',swordf,(5,7,5),'up',.74,None,W0),
('clawh','Crab Claw Hammer','The biggest claw on the reef. It still snaps now and then.',clawh,(9,3,4),'up',.76,None,W0),
('eel','Electric Eel Blade','Wild, bright and full of sparks.',eel,(7,8,5),'up',.76,None,W0),
('trid','Trident of the Sea King','The sea listens to whoever holds it.',trid,(9,6,9),'up',.72,None,w(Glow='#8ff0ff')),
('starfs','Starfish Stars','They spin, they stick and they giggle. Every Undersea player begins with them.',starfs,(3,8,4),'throw',.74,'#f0605a',W0),
('bubble','Bubble Horn','Blows bubbles that carry people away.',bubblep,(4,7,5),'mouth',.74,'#c4f0ff',W0),
('manta','Manta Bow','Its wings beat when the arrow leaves.',manta,(6,7,8),'bow',.76,'#8ff0ff',W0),
('puffer','Pufferfish Cannon','Do not make him nervous.',puffer,(9,3,6),'aim',.80,'#f2b84a',W0),
('pearl','Giant Pearl Staff','The clam opens, and the pearl sends out waves of light.',pearlst,(8,7,8),'staff',.72,'#c4f0ff',w(Glow='#c4f0ff'))],'sea') if __name__=='__main__' else 0
