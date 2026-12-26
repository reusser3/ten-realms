"""Weapons of the Sky islands realm"""
from weapons import *
from weapons_greek import grip
from build_sky import puff
def cloudp(b,L,sl='Cloud',k=.04,g=.0072):puffs(b,sl,L,k,g)
def bolt2(b,c,s,sl='Bolt',tilt=0):   # a chunky lightning bolt
    M=np.array([[C(tilt),-S(tilt)],[S(tilt),C(tilt)]]);plate2(b,[tuple(M@np.array([a*s,d*s])+np.array(c[:2])) for a,d in BOLT],sl,.018,c[2],.006,.0052)
def star2(b,c,r,sl='Gold',th=.018,n=5,tilt=0,ax=None):
    P=[(c[0]+r*(1 if i%2==0 else .48)*S(i*np.pi/n+tilt),c[1]+r*(1 if i%2==0 else .48)*C(i*np.pi/n+tilt)) for i in range(2*n)];plate2(b,P,sl,th,c[2],.008,.0052)
def featherb():
    b=Bag();n=24;t=np.linspace(0,1,n);x=.09*t**2-.03*S(t*3.1);wd=.085*np.sin(np.clip(t*.93+.05,0,1)*np.pi)**.55
    Q=[]
    for i in range(n):Q.append((x[i]-wd[i]-(.012 if i%4==0 else 0),.14+.76*t[i]));
    R=[]
    for i in range(n):R.append((x[i]+wd[i]+(.012 if i%4==2 else 0),.14+.76*t[i]))
    steel(b,Q+[(x[-1]+.015,.97)]+R[::-1],'Feather','White',.014,.030);rod(b,'Gold',[V(a,.10+.80*k,.0) for a,k in zip(x,t)],list(np.linspace(.024,.008,n)),.0058);[plate2(b,[(x[i]-.0,.14+.76*t[i]),(x[i]+s*wd[i]*.98,.14+.76*t[i]+.085),(x[i]+s*wd[i]*.98,.14+.76*t[i]+.125),(x[i],.14+.76*t[i]+.045)],('Blue','Sky')[i%2],.0165,0,.002) for i in range(4,20,4) for s in(-1,1)]
    [fin(b,'White',V(s*.02,.10,0),V(s*(.14+.03*k),.10+.05*k,.0),.030,.012) for s in(-1,1) for k in(0,1)];grip(b,-.18,.08,.029,'Blue',8);round_(b,'Gold',.085,[(0,.028),(.008,.050),(.028,.050),(.036,.028)]);knob(b,(0,-.205,0),.036,'Gold');return b
def vane():
    b=Bag();cyl(b,'Wood',(0,-.60,0),(0,.44,0),.022,14);wrap(b,'Blue',-.14,.14,.026,9,.010);[round_(b,'Gold',y,[(0,.021),(0,.032),(.022,.032),(.022,.021)]) for y in(-.40,-.17,.15,.34)];round_(b,'Gold',-.68,[(0,0),(.05,.026),(.09,.030),(.11,.022)]);steel(b,[(-.016,.60),(-.055,.70),(-.034,.80),(0,.98),(.034,.80),(.055,.70),(.016,.60)],'Steel','Edge',.020,.020)
    rod(b,'Gold',[V(-.20,.42,0),V(.20,.42,0)],.013,.0056);[knob(b,(s*.21,.42,0),.026,'Gold') for s in(-1,1)];b.add(lambda p:(lambda q:sm(.018,ell(q,(-.005,.515,0),(.082,.058,.026)),ell(q,(.075,.575,0),(.036,.040,.024)),cone(q,(.05,.53,0),(.075,.575,0),.034,.026)))(p),(-.11,.43,-.05),(.13,.64,.05),'Gold',.0056,None,.38);[fin(b,('Red','Gold')[k%2],V(-.06,.53,0),V(-.17+.03*k,.56+.045*k,0),.026,.010) for k in range(4)];[fin(b,'Red',V(.07+.014*k,.605,0),V(.065+.024*k,.650,0),.012,.008) for k in range(3)];fin(b,'Bronze',V(.105,.575,0),V(.150,.562,0),.013,.009);[knob(b,(.082,.583,s*.022),(.007,.008,.005),'Dark',7) for s in(-1,1)];rod(b,'Gold',[V(0,.43,0),V(0,.62,0)],.018,.0056);tassel(b,(.18,.40,0),.9,'Blue');return b
def stormh():
    b=Bag();lathe(b,('Wood',),(0,0,0),[(-.36,0),(-.355,.034),(-.30,.036),(-.26,.028),(.44,.030)],16);wrap(b,'Blue',-.22,.10,.031,10,.012);[round_(b,'Gold',y,[(0,.027),(0,.040),(.028,.040),(.028,.027)]) for y in(-.27,.13,.36)]
    cloudp(b,[(0,.60,0,.150),(-.16,.575,.01,.115),(.17,.585,0,.125),(-.08,.69,.02,.105),(.09,.70,-.02,.110),(-.25,.55,0,.075),(.27,.56,0,.080),(.02,.57,.10,.105),(.02,.58,-.10,.105)],'Storm');cloudp(b,[(-.10,.745,.02,.070),(.02,.785,0,.075),(.13,.745,0,.060)],'Cloud');[bolt2(b,(x,y,z),s,'Bolt',tt) for x,y,z,s,tt in((-.17,.44,.05,.24,.15),(.18,.44,.04,.26,-.15),(.03,.60,.185,.22,0))];round_(b,'Gold',-.41,[(0,0),(.006,.038),(.04,.044),(.06,.030)]);[knob(b,(x,y,.20),.012,'Bolt',8) for x,y in((-.12,.62),(.14,.64))];return b
def rainbow_():
    b=Bag();N=6;cs=('Red','Orange','Yellow','Green','Sky','Purple');t=np.linspace(0,1,24);cx=.24*t**1.9-.10*S(t*2.7)
    for i,cl in enumerate(cs):w=.030;o=(i-2.5)*w;s=lambda k,e:np.interp(k,(0,.12,.8,1),(.85,1,1,.12));L=[(a+(o-w/2-.001)*s(k,0),.16+.80*k-.10*abs(i-2.5)/2.5*k**6) for a,k in zip(cx,t)];R=[(a+(o+w/2+.001)*s(k,0),.16+.80*k-.10*abs(i-2.5)/2.5*k**6) for a,k in zip(cx,t)];plate2(b,L+R[::-1],cl,.020-.0022*abs(i-2.5),0,.004,.0052)
    cloudp(b,[(0,.12,0,.070),(-.085,.115,.0,.058),(.085,.12,0,.060),(-.15,.13,0,.040),(.15,.135,0,.042),(0,.115,.05,.052)],'Cloud',.03,.0062);star2(b,(0,.125,.092),.034,'Gold',.012);grip(b,-.19,.07,.030,'Blue',9,'White');star2(b,(0,-.24,0),.066,'Gold',.020);return b
def starsaber():
    b=Bag();Q=[(-.040,.20)]+out((-.042,.24),(-.050,.50),(-.060,.72),n=8)+[(-.045,.80),(0,1.06),(.045,.80)]+out((.060,.72),(.050,.50),(.042,.24),n=8)+[(.040,.20)];steel(b,Q,'Night','GlowB',.022,.024);[star2(b,(x,y,.0),r,'Glow',.027,4,.2*i) for i,(x,y,r) in enumerate(((-.012,.30,.017),(.016,.40,.024),(-.018,.50,.016),(.012,.60,.028),(-.014,.70,.018),(.0,.82,.022)))]
    star2(b,(0,.115,0),.150,'Gold',.030);star2(b,(0,.115,0),.095,'Shine',.038);b.ball((0,.115,0),(.034,.034,.050),'Glow',(0,0,1),m=16);A=np.linspace(-2.5,2.5,26);rod(b,'Gold',[V(.215*S(a),.115-.215*C(a)*.62+.02,0) for a in np.linspace(-1.9,1.9,26)],list(np.interp(np.linspace(-1,1,26),(-1,0,1),(.006,.024,.006))),.0058)
    grip(b,-.21,.02,.030,'Purple',9,'Gold');round_(b,'Gold',-.245,[(0,.0),(.006,.034),(.035,.034)]);b.ball((0,-.275,0),(.036,)*3,'Glow',m=16);[knob(b,(x,y,z),.010,'Glow',8) for x,y,z in((-.15,.42,.03),(.15,.56,-.02),(-.13,.80,.02),(.12,.92,.02))];return b
def plane():
    b=Bag();T=[V(.36,0,0),V(-.30,.05,.24),V(-.30,.05,-.24),V(-.30,.02,.03),V(-.30,.02,-.03),V(-.28,-.13,0)]
    def tri(P,sl,th=.006):
        P=[V(*q) for q in P];n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);b.put(np.array(P+P),np.array([n]*3+[-n]*3),np.array([[0,1,2],[3,5,4]]),sl)
    for s,i,j in((1,1,3),(-1,2,4)):tri([T[0],T[i],T[j]],'Paper');tri([T[0],T[j],T[5]],'Paper2');rod(b,'Blue',[T[0]*.55+T[i]*.45+V(0,.004,0),T[0]*.55+T[j]*.45+V(0,.004,0)],.008,.0050);rod(b,'Red',[T[0]*.35+T[i]*.65+V(0,.004,0),T[0]*.35+T[j]*.65+V(0,.004,0)],.008,.0050);rod(b,'Paper',[T[0],T[i]],.0055,.0048);rod(b,'Paper',[T[i],T[j]],.0055,.0048)
    rod(b,'Paper2',[T[0],T[5]],.007,.0048);rod(b,'Paper',[T[5],T[3]],.0055,.0048);cyl(b,'Edge',(.32,0,0),(.45,0,0),.018,8,.002);star2(b,(-.17,-.035,.022),.032,'Gold',.006);m=Bag();m.L=[(v+V(.12,.06,0),*r) for v,*r in b.L];m.F=b.F;return m
def chakram():
    b=Bag();along(b,lambda q:(lathe(q,('Cloud',),(0,0,0),[(-.030,.17),(-.040,.21),(-.030,.255),(0,.27),(.030,.255),(.040,.21),(.030,.17),(0,.155),(-.030,.17)],44),lathe(q,('Gold',),(0,0,0),[(.036,.195),(.046,.205),(.046,.222),(.036,.232)],40),lathe(q,('Gold',),(0,0,0),[(-.036,.232),(-.046,.222),(-.046,.205),(-.036,.195)],40)),(0,0,1),front=(0,1,0))
    for i in range(6):a=i*np.pi/3;Q=[(.25*C(a-.18),.25*S(a-.18)),(.355*C(a+.02),.355*S(a+.02)),(.385*C(a+.30),.385*S(a+.30)),(.255*C(a+.24),.255*S(a+.24))];steel(b,Q,'Sky','White',.014,.018);b.ball((.212*C(a+.5),.212*S(a+.5),.046),(.014,.014,.008),'Blue',(0,0,1),m=9)
    rod(b,'Gold',[V(-.165,0,0),V(.165,0,0)],.018,.0056);wrap_=along(b,lambda q:wrap(q,'Blue',-.07,.07,.021,6,.010),(1,0,0));return b
def harpbow():
    b=Bag();P=bow(b,[(-.26,-.60),(-.12,-.56),(-.02,-.40),(.04,-.18),(0,0),(.04,.18),(-.02,.40),(-.12,.56),(-.26,.60)],[.010,.022,.032,.036,.032,.036,.032,.022,.010],'Gold','String',.0055,34)
    for i in(6,8,10):q,r=P[i],P[33-i]
    for s in(-1,1):
        rod(b,'Gold',curve([P[1 if s<0 else -2]+V(.0,0,0),P[1 if s<0 else -2]+V(.09,s*.05,0),P[1 if s<0 else -2]+V(.12,-s*.03,0),P[1 if s<0 else -2]+V(.06,-s*.04,0)],14),list(np.linspace(.018,.007,14)),.0056)
        for k in range(5):o=V(.045-.004*k,s*(.12+.055*k),0);fin(b,('White','Feather','Sky')[k%3],o,o+V(.16-.012*k,s*(.085+.012*k),.015*k),.030,.010)
    wrap(b,'Blue',-.085,.085,.038,7,.012,.004);[knob(b,P[i]+V(0,0,.030),(.017,.017,.010),'GlowB',10) for i in(7,26)];arrow(b,-.255,.38,.012,.040,feather='White',head='GlowB',shaft='Gold',r=.0095,s=1.2,loose=True);return b
def balloong():
    b=Bag();c=V(.02,.36,0);cs=('Red','White')
    lathe(b,cs,c,[(-.185,.035),(-.13,.090),(-.04,.150),(.05,.165),(.12,.140),(.17,.080),(.19,0)],24,2);[rod(b,'Rope',[c+V(C(a)*.085,-.135,S(a)*.085),V(.02+C(a)*.075,.135,S(a)*.060)],.0055,.0050) for a in np.arange(4)*1.571+.78]
    b.add(lambda p:np.maximum(boxy(p,(.02,.085,0),(.100,.060,.075),5)+.003*S(p[...,1]*150)*S((p[...,0]+p[...,2])*90),-boxy(p,(.02,.135,0),(.080,.055,.056),5)),(-.10,.01,-.10),(.14,.16,.10),'Wicker',.0060,None,.34);along(b,lambda q:lathe(q,('Gold',),(0,0,0),[(-.02,.036),(.16,.036),(.24,.066),(.255,.068),(.255,.054),(.16,.022),(.16,0)],24),(1,0,0),(.12,.085,0));lathe(b,('Wood',),(0,0,0),[(-.16,0),(-.155,.036),(.04,.034)],14);wrap(b,'Blue',-.13,-.01,.036,5,.012);[b.ball((.02+.062*((i%2)*2-1),-.0+.06,s*.088),(.026,.030,.020),('Red','Sky')[i%2],m=10) for i in(0,1) for s in(-1,1)];rod(b,'Gold',curve([(.05,.02),(.10,-.03),(.07,-.08),(.01,-.08)],10),.008,.0052);return b
def comet():
    b=Bag();rod(b,'Wood',curve([(0,-.60),(0,-.2),(0,.2),(0,.50)],12),.024,.0060);wrap(b,'Purple',-.13,.13,.029,7,.011);[round_(b,'Gold',y,[(0,.023),(0,.036),(.024,.036),(.024,.023)]) for y in(-.42,-.17,.15,.40)];round_(b,'Gold',-.68,[(0,0),(.05,.026),(.09,.030),(.10,.022)]);c=V(0,.72,0)
    rod(b,'Gold',[c+V(.205*S(a),-.205*C(a),0) for a in np.linspace(-2.55,2.55,34)],list(np.interp(np.linspace(-1,1,34),(-1,0,1),(.007,.030,.007))),.0060);star2(b,c,.125,'Glow',.034);star2(b,c,.075,'White',.042);[star2(b,c+V(.205*S(a),-.205*C(a),.0),.030,'Shine',.034,4) for a in(-1.5,1.5)]
    for k,(sl,o) in enumerate((('Sky',0),('GlowB',.02),('Glow',-.02))):rod(b,sl,curve([c+V(-.06,.06,o),c+V(-.20,.22,o+.02),c+V(-.10,.34,o),c+V(.08+.03*k,.33-.03*k,-o)],16),list(np.linspace(.034-.006*k,.004,16)),.0058)
    [knob(b,c+V(x,y,z),r,'Glow',8) for x,y,z,r in((.16,.24,.03,.014),(.20,.15,-.02,.010),(-.26,.10,.02,.012),(.05,.42,0,.010))];return b
W0=dict(String='#8fdcff',Cloud='#fdfdff',Storm='#7c88a8',Bolt='#ffd23a',Gold='#e6ab2e',Shine='#ffe9a0',Wood='#a87a4c',Blue='#3f7fd0',Sky='#8fd0ff',Feather='#d8ecff',White='#ffffff',Red='#e2504a',Orange='#ff9a3a',Yellow='#ffd84a',Green='#5fc45a',Purple='#8a5cd0',Bronze='#c07a34',Steel='#7f8c9e',Edge='#dfe7ee',Dark='#26222c',Night='#2f3a78',Glow='#ffe06a',GlowB='#8fdcff',Paper='#fffdf6',Paper2='#e4e8f0',Rope='#d8bf90',Wicker='#c79a5e')
FAT.update(featherb=(1.15,1,1.3),vane=(1.15,1,1.4),stormh=(1,1,1),rainbow_=(1.15,1,1.4),starsaber=(1.1,1,1.3))
publish_weapons([
('featherb','Feather Blade','As light as it looks. Every Sky player begins with it.',featherb,(3,9,3),'up',.76,None,W0),
('vane','Weathercock Spear','The golden rooster always points at trouble.',vane,(5,5,8),'up',.68,None,W0),
('stormh','Storm Cloud Hammer','A small angry cloud on a stick. It thunders when it hits.',stormh,(9,3,4),'up',.76,None,W0),
('rainbow','Rainbow Blade','All the colors at once, and all of them are sharp.',rainbow_,(7,8,5),'up',.76,None,W0),
('starsaber','Star Saber','A piece of the night sky, with the stars still in it.',starsaber,(9,8,6),'up',.76,None,W0),
('plane','Paper Plane','Folded with great care. Every Sky player begins with it.',plane,(3,8,6),'throw',.72,'#ffffff',W0),
('chakram','Cloud Ring','A flying ring with six blades. It comes back to your hand.',chakram,(5,7,5),'throw',.74,'#8fd0ff',W0),
('harpbow','Harp Bow','Every shot plays a note.',harpbow,(6,7,8),'bow',.76,'#8fdcff',W0),
('balloong','Balloon Blaster','A tiny hot air balloon that shoots back.',balloong,(8,4,6),'aim',.80,'#e2504a',W0),
('comet','Comet Staff','Calls down a shooting star. Make a wish.',comet,(10,6,8),'staff',.72,'#ffe58a',W0)],'sky') if __name__=='__main__' else 0
