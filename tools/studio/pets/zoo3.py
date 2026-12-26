from zoo2 import *
from zoo2 import PETS as _P
def pear(p,q,x,y,z,w,l,col='Main',inn='Inner',tilt=-20):
    c=q.hc+A(x,y,z);u=rot((-6,0,tilt))@A(0,1,0);ear(p,c,(w,l*.62,w*.55),(-6,0,tilt),col,inn,k=.03);p.c(tuple(c+u*l*.25),tuple(c+u*l*.95),w*.62,w*.14,col,'head',k=.02)
def wolf(p):
    q=quad(p,L=.46,W=.215,D=.235,leg=.44,lr=.068,ur=.125,foot=(.090,.058,.112),neck=(.21,.22),nr=.150,head=(.178,.160,.170),chest=1.12,rump=.92,low='White',seat=-.06);h=q.hc
    muzzle(p,q,.150,(.076,.064),.048,'White',nr=(.036,.028,.022));eyes(p,q,.60,.18,.78,.036,.042,iris='Ice',lid='Dark');pear(p,q,.115,.165,-.02,.058,.13);p.paint((.10,h[1]-.055,h[2]+.12),(.085,.055,.12),'White',only=['Main'])
    p.paint((0,q.y-q.D*.95,0),(q.W*.8,q.D*.6,q.L*1.1),'White',on=BD);p.paint((0,q.y+.02,q.L*1.1),(q.W*.66,q.D*.95,.18),'White',on=BD,only=['Main'])
    for i,(x,y,z) in enumerate(((.12,.02,-.09),(.15,-.10,-.06),(.13,-.20,.0),(.07,.12,-.13),(0,.13,-.15),(.06,-.02,-.19),(0,0,-.21),(.13,-.08,-.18))):tuft(p,h+A(x,y,z)*p.m(1,.9),(x*5,-.25+.5*(y>0),-1),p.m(.15,.09),.066,'Main','head',k=.03)
    if not p.b:
        for x,y,z,l in((0,.0,.55,.15),(.08,-.02,.42,.13),(0,.0,.20,.12),(.10,-.05,.10,.12)):p.c((x,q.top-.05+y,z*q.L),(x*2.2,q.top+l*.75+y,z*q.L-.09),.030,.005,'Crys','body','ice',.004)
        for n,z in(('f',.72),('b',-.74)):
            for a in(-.6,.6,1.6):p.c((q.X+.055*np.sin(a),.16,z*q.L+.05*np.cos(a)),(q.X+.095*np.sin(a),.27,z*q.L+.085*np.cos(a)-.02),.024,.004,'Crys',n,'ice',.004)
    P=tailt(p,q,[(0,0,0),(0,-.08,-.18),(0,-.05,-.40),(0,.08,-.56),(0,.22,-.60)],[.055,.100,.130,.100,.022]);z=P[3];p.paintf(lambda v:-(v[:,1]*.6-v[:,2]*.8-(z[1]*.6-z[2]*.8)),'White',on=('tail','tip'))
def polar(p):
    q=quad(p,L=.50,W=.300,D=.300,leg=.36,lr=.110,ur=.165,foot=(.135,.075,.150),neck=(.15,.26),nr=.200,head=(.205,.180,.200),chest=1.02,rump=1.08,seat=-.06,st=.60);h=q.hc
    muzzle(p,q,.130,(.100,.080),.045,'Main2',nr=(.046,.034,.026));eyes(p,q,.52,.18,.84,.033,.040);ear(p,h+A(.145,.155,-.03),(.055,.055,.034),(0,0,-32))
    for n,z in(('f',.72),('b',-.74)):
        for x in(-.07,0,.07):p.c((q.X+x*p.m(1,.9),.055,z*q.L+p.m(.165,.145)),(q.X+x*p.m(1,.9),.030,z*q.L+p.m(.215,.180)),.022,.008,'Claw',n,'hard',.004)
    t=A(0,q.y+q.D*.35,q.z0-.02);p.e(tuple(t),(.075,.070,.070),'Main','tail',k=.05)
def mammoth(p):
    q=quad(p,L=.46,W=.300,D=.320,leg=.40,lr=.115,ur=.150,foot=(.128,.070,.135),neck=(.24,.22),nr=.200,head=(.225,.235,.200),chest=1.06,rump=.92,seat=-.12,st=.58,bk=-.10,baby=dict(head=1.05,leg=.62));h=q.hc;m=p.m(1,.88)
    p.e(tuple(h+A(0,.17*m,-.05)),(.145*m,.135*m,.140*m),'Fur','head','skin',.06);eyes(p,q,.70,.02,.70,.032,.042);ear(p,h+A(.225*m,-.01,-.06),(.095*m,.130*m,.032),(0,28,-14))
    T=[(0,-.03,.15),(0,-.17,.27),(0,-.36,.32),(0,-.50,.37),(0,-.52,.49),(0,-.42,.55)];T=[tuple(h+A(*t)*A(1,p.m(1,.72),p.m(1,.86))) for t in T];p.bone('s1','head',T[1]);p.t(T[:3],[.105*m,.085*m,.070*m],'Main','head',k=.05);p.t(T[2:],[.070*m,.060*m,.052*m,.044*m],'Main','s1',k=.04);p.stud(T[-1],(0,.8,.5),(.026,.026,.008),'Inner','s1')
    k=p.m(1,.34);o=h+A(.110*m,-.13*m,.13*m);p.t([tuple(o),tuple(o+A(.06,-.17,.10)*k),tuple(o+A(.09,-.25,.28)*k),tuple(o+A(.03,-.16,.44)*k),tuple(o+A(-.03,-.02,.48)*k)],[.050*m,.047*m,.040*m,.028*m,.012],'Tusk','head','hard',.01)
    for i in range(9):
        a=(i-4)/4*1.0
        if a<0:continue
        z=a*2-1
    for z in np.linspace(-.95,.95,p.m(9,7)):
        for y0,l,r in((-.30,.17,.062),):p.c((q.W*.93*np.sqrt(max(.2,1-(z*.86)**2)),q.y+y0*q.D+.02,z*q.L*1.15),(q.W*.90*np.sqrt(max(.2,1-(z*.86)**2)),q.y+(y0-.62)*q.D-.05,z*q.L*1.15-.02),r*p.m(1.05,.95),r*.35,'Fur','body','fur',.02)
    p.add(lambda v:ell(v,A(0,q.y+q.D*.18,-.02),A(q.W*1.10,q.D*.98,q.L*1.38),None),A(-q.W*1.1,q.y-q.D*.8,-q.L*1.45),A(q.W*1.1,q.y+q.D*1.2,q.L*1.45),'Fur','body','fur',.02,False)
    for x,y,z in((0,.30,-.02),(.055,.28,-.04),(0,.27,-.10),(.10,.22,-.04)):tuft(p,h+A(x,y,z)*m,(x*4,.65,.25),.085*m,.050,'Fur','head',k=.03)
    P=tailt(p,q,[(0,-.05,0),(0,-.18,-.10),(0,-.34,-.10)],[.040,.032,.026],n=6);p.e(tuple(P[-1]),(.038,.060,.038),'Fur','tip','fur',.02)
def hook(p,q,s,cols=('Beak','Beak')):
    h=q.hc;n=A(0,h[1]-.005,h[2]+q.hr[2]*.70);p.t([tuple(n),tuple(n+A(0,.020,.10)*s),tuple(n+A(0,-.045,.175)*s),tuple(n+A(0,-.140,.165)*s)],[.092*s,.080*s,.052*s,.010],cols[0],'head','hard',.02);p.e(tuple(n+A(0,-.080,.045)*s),(.058*s,.040*s,.072*s),cols[1],'head','hard',.004)
def parrot(p):
    q=bird(p,dict());h=q.hc;g=q.g;hook(p,q,p.m(1.05,.95),('Beak','Beak2'));p.stud(h,(.78,.08,.70),(.064,.066,.014),'White','head',.3);eyes(p,q,.78,.16,.68,.032,.038,iris='Gold')
    for x,z,l in((0,-.02,.20),(.045,-.05,.17),(0,-.10,.18),(.03,.03,.13)):tuft(p,h+A(x,.13,z)*g,(x*4,1,-.75),l*p.m(1,.6),.040,'Gold' if x else 'Main','head','crest',.01)
    p.paint((0,q.y-.05,.20),(.16,.23,.22),'Gold',on=('body',));wing(p,(q.f*.19,q.y+.13,.03),p.m(.76,.34),('Main','Gold','Blue'));tailfeathers(p,q,.72,['Blue','Main','Gold','Main','Blue'],n=5,spread=.32,drop=.55,w=.050)
def eyestalk(p,x,y,z,l,r,par='head'):
    top=(x*1.18,y+l,z+.03);p.bone('st',par,(x,y,z),True);p.c((x,y-.02,z),top,.030,.026,'Main','st','skin',.02);p.e(top,(r,r*1.08,r),'White','st','hard',.004);p.stud(top,(.05,.05,1),(r*.62,r*.74,r*.42),'Eye','st',.5,g='hard',also=lambda P,put,n,u,xx:put(P+n*r*.30+u*r*.25+xx*r*.18,(r*.20,)*2+(r*.08,),'Shine',n))
def crab(p):
    b=p.b;p.scale=.54 if b else 1;p.bone('body','root',(0,.34,0));p.bone('head','body',(0,.36,.25));p.e((0,.32,.05),(.42,.175,.33),'Main','body');p.e((0,.30,.24),(.30,.14,.17),'Main','head',k=.06);p.paint((0,.18,.1),(.40,.09,.40),'Belly');q=NS(hc=A(0,.32,.2));eyestalk(p,.115,.42,.29,p.m(.20,.17),p.m(.070,.082));smile(p,A(0,.33,.18),.11,-.10,.20,.010);p.stud((0,.33,.18),(.70,-.02,.72),(.040,.026,.008),'Cheek','head')
    w,hh,d=p.m((.36,.20,.25),(.29,.155,.215));c=A(0,.46+hh*.5,-.10);p.x(tuple(c),(w,hh*.62,d),'Wood','body','box',e=.02);y=c[1]+hh*.60;dt=d
    p.add(lambda v:np.maximum(np.hypot((v[...,1]-y)*1.25,v[...,2]-c[2])-dt,np.maximum(abs(v[...,0])-w,y-v[...,1])).astype(np.float32),A(-w,y,c[2]-dt),A(w,y+dt,c[2]+dt),'Wood','body','box',.004,False)
    p.gh['box']=.013;I=['Wood']
    p.paintf(lambda v:np.minimum(abs(abs(v[:,0])-w*.68)-.032,np.minimum(abs(v[:,1]-y)-.022,abs(abs(v[:,0])-w)-.012)),'Gold',g='box');p.paintf(lambda v:abs(np.sin((v[:,1]-c[1])*38))*.02-.0050,'Wood2',g='box',only=I)
    p.x((0,y-.02,c[2]+d+.012),(.060,.070,.022),'Gold','body','hard',e=.012,m=False);p.stud((0,y-.02,c[2]+d-.03),(0,0,1),(.018,.026,.008),'Eye','body',g='hard')
    if not b:
        R=np.random.RandomState(5)
        for i in range(9):a=i/9*2*np.pi;p.e((np.sin(a)*(.40+.03*(i%2)),.455+.01*(i%3),-.10+np.cos(a)*.29),(.045,.014,.045),'Gold','body','coins',.002,(R.randint(-25,25),0,R.randint(-25,25)),False)
        for x,z,cc in((.36,.13,'Gem'),(-.37,.10,'Gem2'),(-.30,-.38,'Gem')):p.e((x,.475,z),(.036,.036,.036),cc,'body','coins',.002,None,False)
    for i,(z,a) in enumerate(((.12,.30),(-.02,-.05),(-.17,-.42))):
        n=f'l{i+1}';p.bone(n,'body',(.36,.30,z),True);D=A(np.cos(a),0,np.sin(a));o=A(.34,.30,z);p.t([tuple(o),tuple(o+D*.18+A(0,.09,0)),tuple(o+D*.31+A(0,-.10,0)),tuple(A(o[0],.022,o[2])+D*.36)],[.056,.050,.040,.016],'Leg',n,'legs',.01)
    p.bone('f','body',(.32,.33,.24),True);p.t([(.31,.33,.22),(.50,.37,.30),(.50,.42,.44)],[.062,.058,.058],'Leg','f','legs',.02);p.e((.48,.47,.55),(.145,.125,.130),'Main','f','claw',.03,(-25,0,0));p.t([(.56,.52,.60),(.56,.64,.70),(.46,.70,.74)],[.070,.056,.014],'Main','f','claw',.03);p.t([(.42,.52,.62),(.38,.60,.70),(.41,.67,.74)],[.050,.040,.012],'Main','f','claw',.02)
    p.seat=(c[2],0)
def sealion(p):
    b=p.b;p.scale=.54 if b else 1;f=p.m(1,.92);p.bone('body','root',(0,.32,.05));p.bone('head','body',(0,.58,.26));p.bone('tail','body',(0,.20,-.42));p.bone('tip','tail',(0,.12,-.72))
    hc=A(0,p.m(.90,.72),p.m(.40,.32));g=p.m(1,1.16);p.t([tuple(hc-A(0,.08,.04)),(0,.60,p.m(.27,.24)),(0,.42,.16)],[.150*g,.180,.215],'Main','head',k=.06);p.t([(0,.44,.16),(0,.33,-.05),(0,.24,-.34)],[.235*f,.250*f,.185*f],'Main',k=.08);p.t([(0,.24,-.34),(0,.14,-.58),(0,.09,-.74)],[.185*f,.105*f,.060],'Main','tail',k=.06);p.e(tuple(hc),(.158*g,.150*g,.165*g),'Main','head')
    q=NS(hc=hc,hr=A(.158,.15,.165)*g);muzzle(p,q,.090,(.085,.066),.040,'Belly',nr=(.036,.026,.02));eyes(p,q,.62,.20,.76,.040,.048);p.c(tuple(hc+A(.150*g,.02,-.03)),tuple(hc+A(.180*g,-.03,-.07)),.020,.012,'Dark','head',k=.01);p.paint((0,.42,.36),(.17,.30,.17),'Belly',only=['Main'])
    m=q.m;[p.t([tuple(m+A(.060,y,.05)),tuple(m+A(.14,y+.01+dy,.06)),tuple(m+A(.21,y-.02+dy*2,.03))],[.006,.005,.003],'White','head','wh',.002) for y,dy in((.012,.018),(-.012,0),(-.034,-.016))];p.gh['wh']=.006
    p.bone('f','body',(.20,.30,.18),True);p.t([(.19*f,.34,.17),(.31*f,.19,.19)],[.095,.070],'Main','f',k=.05);p.add_flat(A(.27*f,.20,.20),A(.47*f,.030,.33),.100,.034,'Dark','f','skin');p.bone('b','tip',(.03,.09,-.72),True);p.add_flat(A(.02,.10,-.70),A(.20,.035,-1.0),.080,.030,'Dark','b','skin');p.seat=(-.10,0)
def salamander(p):
    b=p.b;q=quad(p,L=.48,W=.235,D=.195,leg=.17,lr=.076,ur=.105,foot=(.090,.050,.100),neck=(.10,.26),nr=.165,head=(.230,.155,.215),low='Main',seat=.0,st=.98,baby=dict(leg=.8,head=1.02));h=q.hc
    muzzle(p,q,.090,(.175,.080),.045,'Belly',None,mouth=False);smile(p,q.m,.135,-.10,.12,.010);p.stud(q.m,(.24,.62,1),(.013,.011,.007),'Eye','head');p.e((.135,h[1]+.110,h[2]+.02),(.074,.070,.074),'Main','head',k=.03);p.eye((.135,h[1]+.110,h[2]+.02),(.45,.18,.9),p.m(.050,.056),p.m(.056,.066),iris='Gold');p.paint((0,q.y-q.D*.8,.05),(q.W*.85,q.D*.55,q.L*1.6),'Belly',on=BD)
    for z,x,r in((.70,.40,.052),(.42,0,.062),(.30,.72,.050),(.02,.32,.064),(-.12,.95,.050),(-.36,0,.060),(-.48,.62,.056),(-.82,.28,.050),(.60,1.15,.040),(-.70,1.0,.042)):
        s=p.m(1,.85)*r;p.stud((0,q.y,z*q.L),(np.sin(x),np.cos(x),0),(s,s,.014),'Lava','body',.25);p.stud((0,q.y,z*q.L),(np.sin(x),np.cos(x),0),(s*.55,s*.55,.018),'Fire','body',.05)
    P=tailt(p,q,[(0,-.05,.04),(0,-.13,-.22),(0,-.16,-.48),(0,-.04,-.70),(0,.12,-.80)],[.135,.110,.086,.066,.044]);e=P[-1];l=p.m(1,.75)
    for x,y,z,s,c in((0,.05,-.02,.090,'Lava'),(0,.15,-.05,.066,'Lava'),(.04,.11,.0,.046,'Lava')):p.c(tuple(e+A(x,y-.02,z)*l),tuple(e+A(x*2.0,y+.17,z-.05)*l),s*l,.008,c,'tip','fire',.02)
    p.c(tuple(e+A(0,.06,.045)*l),tuple(e+A(0,.20,.0)*l),.052*l,.006,'Fire','tip','fire2',.02)
    for i in range(3):p.stud(P[i+1],(0,1,.0),(.036,.036,.014),'Lava','tail' if i<2 else 'tip')
    for x,y,z,d in((.215,.06,-.08,(1,.45,-.6)),(.235,-.02,-.08,(1,.05,-.6)),(.205,-.09,-.07,(1,-.35,-.6))):o=h+A(x,y,z)*p.m(1,.86);dd=A(*d)/np.linalg.norm(d);p.c(tuple(o),tuple(o+dd*p.m(.17,.12)),.030,.022,'Lava','head','gill',.01);p.e(tuple(o+dd*p.m(.18,.13)),(.032,)*3,'Fire','head','gill',.01)
def rhino(p):
    q=quad(p,L=.50,W=.285,D=.290,leg=.31,lr=.105,ur=.155,foot=(.120,.070,.130),neck=(.06,.30),nr=.200,head=(.190,.175,.230),chest=1.06,rump=1.0,seat=-.06,st=.62);h=q.hc
    p.e(tuple(h+A(0,-.05,.20*p.m(1,.85))),(.140,.110,.135),'Main','head',k=.06);m=h+A(0,-.055,.25*p.m(1,.85));q.m=m;smile(p,m,.085,-.42,.16,.009);p.stud(m,(.55,.35,1),(.016,.020,.008),'Eye','head');eyes(p,q,.86,.18,.45,.034,.040,iris='Gold',lid='Plate');ear(p,h+A(.130,.175,-.10),(.042,.075,.030),(0,18,-22));H=p.m(1,.38);o=h+A(0,.045,.27*p.m(1,.85))
    p.t([tuple(o),tuple(o+A(0,.17,.09)*H),tuple(o+A(0,.36,.05)*H)],[.082*p.m(1,.75),.058*p.m(1,.75),.012],'Plate','head','hard',.01);zz=o[1]+.17*H;p.paintf(lambda v:np.maximum(zz-v[:,1],-(v[:,2]-h[2]-.12)),'Lava',g='hard',on=('head',));zy=o[1]+.27*H;p.paintf(lambda v:np.maximum(zy-v[:,1],-(v[:,2]-h[2]-.12)),'Fire',g='hard',on=('head',))
    if not p.b:p.t([tuple(h+A(0,.12,.13)),tuple(h+A(0,.24,.16))],[.056,.014],'Plate','head','hard',.01)
    # plates of black rock over glowing cracks
    p.paint((0,q.y+.08,0),(q.W*1.3,q.D*1.15,q.L*1.45),'Lava',on=BD[:1])
    for z,l in((.74,.215),(.27,.225),(-.22,.235),(-.72,.225)):
        z*=q.L;R=np.sqrt(max(.15,1-(z/(q.L*1.30))**2));l*=p.m(1,.72);p.e((0,q.y+q.D*.32,z),(q.W*1.16*R+.01,q.D*.86*R+.01,l*.98),'Plate','body','plate',.004)
    for z in(.74,-.72):p.e((q.X*1.12,q.y-q.D*.10,z*q.L),(.115*p.m(1,.85),.165*p.m(1,.8),.150*p.m(1,.75)),'Plate','body','plate',.004)
    for n,z in(('f',.72),('b',-.74)):
        for x in(-.06,0,.06):p.stud((q.X+x*p.m(1,.9),.05,z*q.L+.04),(0,-.05,1),(.026,.030,.014),'Plate',n,.3)
        p.paintf(lambda v:abs(v[:,1]-.175*p.m(1,.75)-.018*np.sin(np.arctan2(v[:,0],v[:,2]*2)*9+v[:,2]*20))-.011,'Lava',on=(n,))
    P=tailt(p,q,[(0,0,0),(0,-.12,-.10),(0,-.28,-.09)],[.040,.030,.024],n=6);p.c(tuple(P[-1]+A(0,.02,0)),tuple(P[-1]-A(0,.13,.02)*p.m(1,.6)),.040,.008,'Lava','tip','hard',.01)
def phoenix(p):
    q=bird(p,dict(headc='Main',chest='Ash2'));h=q.hc;g=q.g;hook(p,q,p.m(.82,.72),('Gold','Gold'));eyes(p,q,.74,.18,.70,.036,.042,iris='Gold',lid='Fire')
    for x,z,l,c in((0,.02,.30,'Lava'),(.05,-.03,.24,'Fire'),(0,-.09,.26,'Fire'),(.07,-.10,.20,'Lava')):tuft(p,h+A(x,.12,z)*g,(x*4,1,-.8),l*p.m(1,.55),.045,c,'head','crest',.01)
    for i,(y,r) in enumerate(((.08,1.0),(-.04,1.05),(-.16,.92))):
        for a in(0,.55,1.05):p.stud((0,q.y+y,.02),(np.sin(a),.05,np.cos(a)),(.052*q.f,.062*q.f,.012),('Lava','Ember','Ash2')[i],'body',.2)
    wing(p,(q.f*.19,q.y+.13,.03),p.m(.86,.36),('Main','Lava','Fire'))
    for x,l,a in((0,1.0,0),(.10,.86,.22),(.20,.70,.42)):
        o=A(x*.3,q.y-.04,-.22*q.f);l*=p.m(1,.50);P=[o,o+A(x*.9,-.10,-.24)*l,o+A(x*1.8,-.20,-.52)*l,o+A(x*2.4,-.12,-.80)*l];p.t([tuple(z) for z in P],[.040,.034,.028,.020],'Ember','tail','tailf',.01,n=4);p.e(tuple(P[-1]+A(0,.01,-.03)),(.062*p.m(1,.7),.024,.085*p.m(1,.7)),'Lava','tail','tailf',.01);p.stud(tuple(P[-1]+A(0,.01,-.03)),(0,1,0),(.030*p.m(1,.7),.040*p.m(1,.7),.012),'Fire','tail',g='tailf')
PETS=[
('viking','wolf','Frost wolf','Ice grows in its fur','Runs through deep snow',wolf,'walk',dict(Main='#8fa9c4',White='#f4f9ff',Dark='#5a7390',Crys='#9fe8ff',Ice='#5fd0ff',Inner='#d9b3c0',Nose='#232c3a')),
('viking','polar','Polar bear','A warm, heavy hug','Strong, swims well',polar,'walk',dict(Main='#f7f5ee',Main2='#fffdf8',Inner='#e2c0b0',Nose='#26222a',Claw='#6a6470',Scar='#d9cfc4')),
('viking','mammoth','Woolly mammoth','Walks like an earthquake','Slow, smashes rocks',mammoth,'walk',dict(Main='#a8704a',Fur='#7a4526',Tusk='#fff3d9',Inner='#d99a86')),
('pirate','parrot','Giant parrot','Repeats what you say in chat','Glides between hills',parrot,'bird',dict(Main='#dd3427',Gold='#ffc52e',Blue='#2a78d0',White='#fff6e8',Beak='#f5ead2',Beak2='#3a3036',Leg='#6a6068')),
('pirate','crab','Treasure crab','A treasure chest for a shell','Runs sideways',crab,'crab',dict(Main='#e8482f',Leg='#c93a26',Belly='#ffd9b0',Wood='#8a5430',Wood2='#5f361c',Gold='#f2b830',White='#ffffff',Gem='#2fc6a8',Gem2='#8a4fd0',Cheek='#ffb09a')),
('pirate','sealion','Sea lion','Balances anything on its nose','Slides on land, quick in water',sealion,'swim',dict(Main='#8a5f45',Belly='#e6c39c',Dark='#5a3b2c',White='#fff6e8',Nose='#2a1c18')),
('volcano','salamander','Lava salamander','Burning spots and a flame tail','Walks on lava',salamander,'low',dict(Main='#3b2f3a',Belly='#6b4a4a',Lava='#ff6a1f',Fire='#ffd23a',Gold='#ffc83d')),
('volcano','rhino','Ember rhino','Rock plates over glowing cracks','Charges through rocks',rhino,'walk',dict(Main='#6b5550',Plate='#37303a',Lava='#ff6a1f',Fire='#ffd23a',Gold='#ffc83d',Inner='#a8705f')),
('volcano','phoenix','Ash phoenix','Made of ash and embers','Leaves a trail of sparks',phoenix,'bird',dict(Main='#4a4048',Ash2='#6a5a5e',Ember='#c93a1a',Lava='#ff6a1f',Fire='#ffd23a',Gold='#ffb52e',Leg='#d98a2a')),
]
