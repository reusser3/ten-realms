"""Weapons of the Viking realm"""
from weapons import *
from weapons_greek import grip
def rune(b,c,s,z,k,sl='Glow'):   # one of four made-up glowing signs, on the side z. Real runes are left out on purpose: hate groups use some of them
    M=[[((0,-1),(.6,0)),((.6,0),(0,1)),((0,1),(-.6,0)),((-.6,0),(0,-1))],[((-.6,-.7),(0,.0)),((0,0),(.6,-.7)),((-.6,.1),(0,.8)),((0,.8),(.6,.1))],[((-.4,-1),(-.4,1)),((.4,-1),(.4,1)),((-.4,.35),(.4,.35)),((-.4,-.35),(.4,-.35))],[((-.6,-.7),(.6,-.7)),((.6,-.7),(0,.8)),((0,.8),(-.6,-.7))]][k%4]
    for p,q in M:rod(b,sl,[V(c[0]+p[0]*s,c[1]+p[1]*s,z),V(c[0]+q[0]*s,c[1]+q[1]*s,z)],s*.17,.0050)
def shaft(b,y0,y1,r=.027,sl='Wood'):lathe(b,(sl,),(0,0,0),[(y0,0),(y0+.004,r*1.15),(y0+.05,r*1.2),(y0+.09,r),(y1,r)],16)
def bearded(s=1,y=.56,k=1):   # the outline of a bearded axe head, to +x
    return [(x*s,y+v*k) for x,v in [(.0,-.045),(.06,-.045)]+out((.06,-.05),(.12,-.11),(.16,-.23),(.19,-.26),n=10)+out((.20,-.255),(.285,-.12),(.30,.02),(.255,.155),n=14)+out((.245,.15),(.17,.075),(.06,.055),n=8)+[(.0,.055)]]
def axe1():
    b=Bag();shaft(b,-.36,.66);steel(b,bearded(),'Steel','Edge',.022,.036);b.add(lambda p:boxy(p,(0,.563,0),(.044,.062,.040),4),(-.06,.49,-.05),(.06,.64,.05),'Iron',.0058,None,.34);wrap(b,'Leather',-.24,.06,.030,10,.012);wrap(b,'Rope',.42,.48,.030,3,.011);return b
def vsword():
    b=Bag();Q=[(-.056,.11)]+out((-.056,.14),(-.052,.55),(-.040,.86),n=8)+[(0,.97)]+out((.040,.86),(.052,.55),(.056,.14),n=8)+[(.056,.11)];steel(b,Q,'Steel','Edge',.020,.022,groove=lambda p:np.maximum(abs(p[...,0])-.013,np.maximum(.10-p[...,1],p[...,1]-.78)))
    b.add(lambda p:boxy(p,(0,.095,0),(.135,.028,.036),6),(-.15,.05,-.05),(.15,.14,.05),'Gold',.0058,None,.34);[rune(b,(x,.095),.016,.037,i,'Dark') for i,x in enumerate((-.09,-.03,.03,.09))];grip(b,-.14,.07,.030,'Leather',8);b.add(lambda p:sm(.02,*[ell(p,(x,-.180,0),(r,r*1.0,.034)) for x,r in((-.045,.034),(0,.044),(.045,.034))]),(-.10,-.24,-.05),(.10,-.12,.05),'Gold',.0058,None,.34);knob(b,(0,-.180,.034),(.018,.018,.010),'Red');return b
def runeh():
    b=Bag();shaft(b,-.34,.46,.030);wrap(b,'Leather',-.22,.12,.033,11,.012);rod(b,'Leather',curve([(0,-.33),(.06,-.41),(.0,-.46),(-.03,-.36)],14),.010,.0056)
    b.add(lambda p:both(boxy(p,(0,.58,0),(.235,.130,.130),9),np.maximum(abs(p[...,0])*.72+abs(p[...,1]-.58)*.72-.222,abs(p[...,0])*.72+abs(p[...,2])*.72-.222),.01),(-.26,.43,-.15),(.26,.73,.15),'Steel',.0074,None,.32)
    for s in(-1,1):b.add(lambda p,s=s:both(boxy(p,(s*.160,.58,0),(.026,.139,.139),9),abs(p[...,1]-.58)*.72+abs(p[...,2])*.72-.166,.008),(s*.16-.05,.42,-.16),(s*.16+.05,.74,.16),'Gold',.0066,None,.34)
    for z in(-1,1):[rune(b,(x,.58),.052,z*.131,i+(z>0)) for i,x in enumerate((-.072,0,.072))]
    round_(b,'Gold',.40,[(0,.032),(.01,.050),(.045,.055)]);round_(b,'Gold',.71,[(0,.05),(.02,.04),(.035,0)]);return b
def raven():
    b=Bag();shaft(b,-.42,.50,.026,'Dark');grip(b,-.28,.04,.029,'Red',10);[round_(b,'Gold',y,[(0,.026),(0,.038),(.022,.038),(.022,.026)]) for y in(-.32,.05,.40)]
    steel(b,bearded(1.15,.58,1.15),'RavenS','GlowE',.022,.034)
    b.add(lambda p:(lambda q:sm(.022,ell(q,(0,.63,0),(.075,.088,.066)),cone(q,(0,.50,0),(0,.60,0),.036,.060)))(p),(-.10,.44,-.08),(.10,.74,.08),'Dark',.0062,None,.36);b.add(lambda p:cone(p*V(1,1,1.25)-V(0,0,0),(-.055,.655,0),(-.215,.600,0),.040,.007),(-.24,.57,-.05),(-.0,.71,.05),'Gold',.0056,None,.38);[b.ball((-.035,.665,s*.054),(.019,.019,.012),'Glow',m=11) for s in(-1,1)]
    for s in(-1,1):
        for k in range(5):fin(b,('Dark','RavenF')[k%2],V(.0+.012*k,.62-.035*k,s*.050),V(.19-.010*k,.74-.085*k,s*(.075+.006*k)),.030,.010,(0,.2,s))
    [fin(b,'Dark',V(-.02+.03*k,.70,0),V(.03+.055*k,.80-.012*k,0),.022,.010) for k in range(3)];[rune(b,(.20,y),.030,s*.024,k) for s in(-1,1) for k,y in enumerate((.46,.58,.70))];[tassel(b,(.028,.40,.01),1.0,'RavenF')];return b
def frost():
    b=Bag();Q=[(-.060,.20)]+out((-.062,.24),(-.085,.40),n=4)+[(-.125,.46),(-.080,.52)]+out((-.076,.54),(-.080,.70),n=4)+[(-.115,.78),(-.066,.82),(.0,1.08),(.066,.82),(.115,.78)]+out((.080,.70),(.076,.54),n=4)+[(.080,.52),(.125,.46)]+out((.085,.40),(.062,.24),n=4)+[(.060,.20)];steel(b,Q,'Ice','IceE',.028,.030)
    [rune(b,(0,y),.036,s*.030,i,'Glow') for s in(-1,1) for i,y in enumerate((.36,.50,.64,.78))]
    q=Bag();dragon(q,'Iron','Ice','IceE','Glow');into(b,mul(q,(-1,0,0),(0,0,1),(0,.13,0),.95));[gem(b,'IceE',(s*.05,.10,0),(s*(.17+.04*k),.13+.09*k,.01*k),.022-.003*k) for s in(-1,1) for k in(0,1)]
    grip(b,-.22,.03,.031,'Fur',9,'Dark');round_(b,'Iron',-.265,[(0,0),(.006,.036),(.035,.042),(.055,.028)]);gem(b,'IceE',(0,-.24,0),(0,-.36,0),.026);return b
def taxe():
    b=Bag()
    def f(q):shaft(q,-.24,.30,.022);k=Bag();steel(k,bearded(.80,.0,.80),'Steel','Edge',.018,.028);into(q,mul(k,t=(0,.24,0)));q.add(lambda p:boxy(p,(0,.243,0),(.035,.050,.032),4),(-.05,.18,-.04),(.05,.30,.04),'Iron',.0056,None,.36);wrap(q,'Red',-.15,.02,.025,7,.010)
    along(b,f,(-.35,1,0),(0,-.0,0));return b
def harpoon():
    b=Bag()
    def f(q):
        cyl(q,'Wood',(0,-.56,0),(0,.44,0),.022,14);steel(q,[(-.014,.46),(-.020,.56),(-.080,.50),(-.052,.64),(0,.82),(.052,.64),(.080,.50),(.020,.56),(.014,.46)],'Steel','Edge',.018,.018);round_(q,'Iron',.38,[(0,.024),(.01,.034),(.07,.030),(.10,.020)]);wrap(q,'Leather',-.10,.10,.025,8,.010);round_(q,'Iron',-.58,[(0,0),(.004,.03),(.03,.03)]);rod(q,'Iron',[V(.030*C(a),-.605+.030*S(a),0) for a in np.linspace(0,6.283,14)],.009,.0052)
    along(b,f,(1,0,0));P=[(-.63,0,0),(-.58,-.10,.02),(-.40,-.17,.03)];rod(b,'Rope',curve(P,12),.012,.0056);c=V(-.26,-.17,.0);[rod(b,'Rope',[c+V(.115*C(a)+.006*k,.115*S(a),.020*k) for a in np.linspace(0,6.283,20)],.013,.0058) for k in(-1,0,1)];wrap_=[rod(b,'Rope',[c+V(.115+.030*C(a),.0+.02*S(a)*0,.045*S(a)) for a in np.linspace(0,6.283,12)],.011,.0056)];return b
def longbow():
    b=Bag();P=bow(b,[(-.26,-.62),(-.16,-.50),(-.04,-.26),(0,0),(-.04,.26),(-.16,.50),(-.26,.62)],[.012,.024,.034,.036,.034,.024,.012],'Wood');wrap(b,'Leather',-.09,.09,.040,7,.012);[wrap(b,'Rope',P[i][1]-.024,P[i][1]+.024,.034,3,.010,P[i][0]) for i in(7,18)]
    for i,s in((0,-1),(-1,1)):rod(b,'Gold',[P[i]+V(0,-s*.05,0),P[i],P[i]+V(.03,s*.035,0),P[i]+V(.07,s*.030,0)],[.024,.022,.016,.008],.0056)
    b.add(lambda p:np.minimum(cone(p,P[3],P[5],.036,.040),cone(p,P[20],P[22],.040,.036))+shag(p,55,.008),V(-.25,-.62,-.07),V(.05,.62,.07),'Fur',.0090,None,.24) if 0 else None
    [rune(b,(P[i][0]+.0,P[i][1]),.026,.034,k) for k,i in enumerate((10,15))];arrow(b,-.27,.42,.012,.040,feather='Feather',head='Steel',shaft='Shaft',r=.0105,s=1.3,loose=True);return b
def horn():
    b=Bag();P=curve([(-.34,.30),(-.30,.14),(-.13,.03),(.10,.05),(.30,.17),(.44,.34)],26);R=np.linspace(.022,.120,26);rod(b,'Bone',P,list(R),.0076);d=P[-1]-P[-2];d/=np.linalg.norm(d)
    along(b,lambda q:(lathe(q,('Gold',),(0,0,0),[(-.05,.112),(-.05,.132),(.0,.142),(.075,.156),(.085,.150),(.085,.128),(.02,.110)],32),lathe(q,('Dark',),(0,0,0),[(.030,.115),(.030,0)],28)),d,P[-1]);along(b,lambda q:lathe(q,('Gold',),(0,0,0),[(-.04,.030),(.0,.034),(.05,.030),(.075,.040),(.085,.034),(.085,0)],18),P[0]-P[1],P[0]+V(0,-.01,0))
    for i in(8,17):e=P[i]-P[i-1];along(b,lambda q,i=i:lathe(q,('Gold',),(0,0,0),[(-.022,R[i]),(-.022,R[i]+.012),(.022,R[i]+.014),(.022,R[i])],26),e,P[i])
    [rune(b,(P[i][0],P[i][1]),.030,R[i]+.004,k) for k,i in enumerate((11,14,20))];rod(b,'Leather',curve([tuple(P[8]),(-.16,-.13),(.04,-.17),tuple(P[17]-V(0,.06,0))],18),.012,.0056);tassel(b,(-.06,-.155,0),1.0,'Red')
    c=P[-1]+d*.15
    x=np.cross(d,V(0,0,1))
    for k in range(3):o=c+d*.085*k;r=.10+.045*k;rod(b,'GlowB',[o+x*C(a)*r+V(0,0,1)*S(a)*r for a in np.linspace(0,2*np.pi,26)],.0105-.002*k,.0052)
    return b
def aurora():
    b=Bag();P=curve([(.02,-.58),(-.015,-.3),(.012,0),(-.01,.28),(.0,.44)],16);rod(b,'Wood',P,list(np.linspace(.022,.034,16)),.0062);wrap(b,'Fur',-.13,.13,.036,7,.014);[round_(b,'Iron',y,[(0,.028),(0,.040),(.024,.040),(.024,.028)]) for y in(-.17,.16)];round_(b,'Iron',-.66,[(0,0),(.05,.026),(.09,.030),(.10,.022)],x=.02)
    for s in(-1,1):rod(b,'Bone',curve([(0,.38,0),(s*.13,.44,0),(s*.21,.58,0),(s*.17,.74,0)],14),list(np.linspace(.032,.010,14)),.0060);rod(b,'Bone',[V(s*.185,.51,0),V(s*.27,.57,.01)],[.018,.006],.0056)
    gem(b,'Ice',(0,.44,0),(0,.86,0),.072);gem(b,'IceE',(.055,.46,.03),(.115,.64,.05),.030);gem(b,'IceE',(-.055,.46,.02),(-.110,.60,.04),.028);[rune(b,(0,y),.034,.068,k) for k,y in enumerate((.56,.68))]
    for k,(sl,r,y) in enumerate((('GlowG',.285,.60),('GlowB',.330,.68),('GlowV',.300,.78))):A=np.linspace(-.4+k*1.2,3.9+k*1.2,26);Q=[V(C(a)*r,y+.045*S(a*2.5+k),S(a)*r*.42) for a in A];b.add(lambda p,Q=Q:np.minimum.reduce([cone(p*V(1,.32,1),x*V(1,.32,1),z*V(1,.32,1),.0085,.0085) for x,z in zip(Q[:-1],Q[1:])]),V(-.36,.45,-.18),V(.36,.92,.18),sl,.0074,None,.36)
    return b
W0=dict(Steel='#7f8c9e',Edge='#dfe7ee',Iron='#59616b',Wood='#8a5a34',Shaft='#c79a5e',Leather='#6b3f26',Rope='#d8bf90',Gold='#e0a83a',Red='#b8332a',Dark='#262a33',Glow='#7fe8ff',GlowE='#9fe0ff',GlowB='#7fd8ff',GlowG='#7dffb0',GlowV='#c08aff',RavenS='#3a4356',RavenF='#4a5a86',Ice='#5fb8e8',IceE='#d8f4ff',Fur='#d8c8b0',Bone='#f0e6d0',Feather='#f4f0e6',String='#f2e6cf',Bone2='#fff',Mouth='#2a4a6a',White='#f4fbff')
FAT.update(axe1=(1.2,1,1.3),vsword=(1.3,1,1.4),runeh=(1.05,1,1.05),raven=(1.1,1,1.2),frost=(1.2,1,1.3),harpoon=(1,1.25,1.25))
w=lambda **k:{**W0,**k}
publish_weapons([
('axe1','Wood Axe','Good for trees, better for pirates. Every Viking player begins with it.',axe1,(4,6,3),'up',.74,None,W0),
('vsword','Viking Sword','A wide straight sword with old signs on the guard.',vsword,(5,6,4),'up',.72,None,W0),
('runeh','Rune Hammer','Its signs light up before it strikes.',runeh,(9,3,3),'up',.76,None,W0),
('raven','Raven Axe','A black raven with a blade under its wing.',raven,(7,7,5),'up',.76,None,W0),
('frost','Frost Dragon Sword','An ice dragon that breathes a blade.',frost,(10,6,7),'up',.78,None,W0),
('taxe','Throwing Axe','A small axe that spins. Every Viking player begins with it.',taxe,(4,6,4),'throw',.84,'#7f8c9e',W0),
('harpoon','Harpoon','Comes back on its rope.',harpoon,(5,5,6),'throw',.74,'#8a5a34',W0),
('longbow','Longbow','Taller than most Vikings. Shoots very far.',longbow,(6,5,9),'bow',.76,'#c79a5e',W0),
('horn','War Horn','One blow and the sound knocks everyone over.',horn,(8,5,5),'mouth',.74,'#7fd8ff',W0),
('aurora','Northern Light Staff','Bends the lights of the night sky into a beam.',aurora,(9,6,8),'staff',.74,'#7dffb0',W0)],'viking') if __name__=='__main__' else 0
