"""Fish: three for every realm, an easy, a medium and a tough one. They swim at y=.5 and face +z."""
from zoo5 import *
from zoo5 import _flat2
Y=.52
def vfin(p,a,b,w,col='Fin',bone='body',th=.018,g='fin'):_flat2(p,A(*a),A(*b),th,w,col,bone,g)
def fish(p,L=.40,H=.20,W=.13,s=.6,tail=(.24,.075,.62),dors=((.10,.14,.075),(-.06,.12,.07)),side=.17,mad=None,eye=(.050,.060),iris='White',mouth=.08,curve=.22,belly=-.04,low=True,snout=0):
    p.scale=s;p.bone('body','root',(0,Y,0));p.bone('s1','body',(0,Y,-L*.35));p.bone('tail','s1',(0,Y,-L*.92))
    p.e((0,Y,.02),(W,H,L*.66),'Main');p.e((0,Y-.01,L*.40),(W*.92,H*.78,L*.36),'Main',k=.08);p.t([(0,Y,-L*.32),(0,Y+.01,-L*.70),(0,Y+.02,-L*.98)],[min(W,H)*.86,min(W,H)*.50,min(W,H)*.30],'Main','s1',k=.08)
    if snout:p.c((0,Y-.02,L*.55),(0,Y-.03,L*.55+snout),H*.42,H*.22,'Main',k=.06)
    if belly is not None:p.paintf(lambda v:v[:,1]-(Y+belly*1.0)-.10*np.clip(-v[:,2]-.15,0,1),'Belly',only=['Main'])
    l,w,a=tail
    for t in(a,-a):vfin(p,(0,Y+.02,-L*.93),(0,Y+.02+l*S_(t),-L*.93-l*C(t)),w,'Fin','tail')
    for z,h,w in dors:vfin(p,(0,Y+H*.72,z),(0,Y+H*.80+h,z-h*.55),w)
    if low:vfin(p,(0,Y-H*.7,-.10),(0,Y-H*.8-.09,-.17),.055)
    p.bone('f','body',(W*.9,Y-.05,.10),True)
    if side:p.add_flat(A(W*.80,Y-.05,.12),A(W*.80+side*.8,Y-.11,.12-side*.75),.060,.018,'Fin','f','fin')
    p.eye((0,Y+.03,L*.38),(.86,.22,.42),*eye,iris=iris,bone='body',lid=mad)
    if mouth:smile(p,A(0,Y-.02,L*.40+snout*.8),mouth,-.12,curve,.009,bone='body')
def spots(p,L,col='Spot',r=.03,d=.008):[p.stud((0,Y+y,z),(x,yy,0),(r*k,r*k,d),col,'body' if z>-.14 else 's1') for z,y,x,yy,k in L]
def whisk(p,d,z=.15,l=.20,col='Fin',r=.012):
    """A whisker that starts on the skin, looking along d from inside the head"""
    p.kk=1;d=A(*d)/np.linalg.norm(d);o=p.surf(A(0,Y,z),d)-d*.012;p.t([tuple(o),tuple(o+A(.07,-.01,.06)),tuple(o+A(.12,-.09,.04)),tuple(o+A(.14,-.09-l*.5,-.03))],[r,r,r*.8,r*.5],col,'body','wh',.002);p.gh['wh']=.008
def eel(p,L=1.5,r=.10,s=.62,n=5,amp=.10):
    p.scale=s;p.bone('body','root',(0,Y,L*.30));Q=[(amp*S_(i/11*2*np.pi*1.3),Y+.02*S_(i),L*.42-L*i/11) for i in range(12)];R=[r*x for x in(.9,1.05,1.05,1.0,.98,.94,.88,.8,.7,.56,.40,.18)];par='body'
    for k in range(n):
        a=k*2+(k>0);b=min(11,k*2+3);bn='body' if k==0 else f's{k}'
        if k:p.bone(bn,par,Q[a]);par=bn
        p.t([Q[i] for i in range(a,b+1)],[R[i] for i in range(a,b+1)],'Main',bn,k=.03,m=False)
    h=A(Q[0][0],Y,L*.42);p.e(tuple(h+A(0,.0,.04)),(r*1.2,r*1.05,r*1.5),'Main','body','skin',.05,None,False);return Q,R,h
def eelface(p,h,r,mad='Fin',iris='White',w=.042):
    for s in(1,-1):p.eye(tuple(h+A(s*1e-4,.01,.05)),(s*.80,.42,.45),w,w*1.2,iris=iris,bone='body',lid=mad)
    for z in p.late[-2:]:z.m=False
    smile(p,h+A(0,-.01,.06),r*.85,-.16,.16,.009,bone='body')
def bandz(p,zs,w,col,only=('Main',),slant=0):
    for z in zs:p.paintf(lambda v,z=z:abs(v[:,2]-z-slant*abs(v[:,1]-Y))-w,col,only=list(only))
# --- the fish
def spotcap(p):fish(p,.34,.21,.15,.52);[p.stud((0,Y,z),(x,y,0),(r,r,.012),'Dot','body') for x,y,z,r in((.5,.8,.10,.055),(.9,.35,-.02,.045),(.3,1,-.10,.040),(.95,.05,.12,.030),(.7,.6,-.14,.036))]
def mosscat(p):
    fish(p,.46,.19,.19,.72,mad='Moss',mouth=.13,curve=.10,dors=((.06,.13,.07),),belly=-.07);whisk(p,(.6,-.10,1));whisk(p,(.35,-.40,1),l=.10)
    for x,y,z in((0,.19,.10),(.07,.17,.02),(0,.18,-.10),(.09,.14,-.14),(.08,.14,.18)):p.e((x,Y+y,z),(.075,.040,.075),'Moss','body','skin',.02)
    shroom(p,(.06,Y+.19,-.05),(.3,1,-.1),.055,'Cap','Stem','body',False)
def glowgill(p):
    fish(p,.44,.24,.17,.92,mad='Glow',iris='Glow',curve=-.05,mouth=.10,tail=(.32,.09,.6),dors=((.04,.18,.08),(-.12,.14,.07)));p.t([(0,Y+.20,.26),(0,Y+.38,.36),(0,Y+.38,.52)],[.022,.016,.013],'Main','body','hard',.004);shroom(p,(0,Y+.40,.52),(0,-1,.2),.075,'Glow','Glow2','body',False,False);spots(p,((.14,.06,1,.1,1.2),(.02,.10,1,.2,1.4),(-.10,.03,1,0,1.1),(.08,-.02,1,-.1,.9),(-.22,.03,1,.2,.9)),'Glow',.034,.010)
def sardine(p):fish(p,.44,.13,.095,.52,side=.13,tail=(.20,.055,.6),dors=((-.02,.09,.055),));p.paintf(lambda v:.07+Y-v[:,1]-.0,'Back',only=['Main']);spots(p,((.12,.02,1,0,1),(.02,.02,1,0,1),(-.08,.02,1,0,.9)),'Back',.017)
def perch(p):fish(p,.38,.23,.14,.70,mad='Back',dors=((.10,.15,.07),(.0,.17,.07),(-.10,.14,.07)));bandz(p,(.12,.0,-.12,-.24),.024,'Back');[p.e((x,Y+.345,z),(.034,.046,.034),'Olive','body','hard',.004,None,False) for x,z in((.02,.0),(-.03,-.07))]
def marble(p):
    fish(p,.62,.17,.15,.92,mad='Gold',snout=.16,mouth=.07,tail=(.30,.075,.7),dors=((-.22,.14,.075),),belly=None)
    for f in(lambda v:v[:,1]-Y-.07*S_(v[:,2]*11)+.02,lambda v:v[:,1]-Y-.10-.05*S_(v[:,2]*7+2),lambda v:v[:,2]-.12-.5*(v[:,1]-Y)):p.paintf(lambda v,f=f:abs(f(v))-.008,'Gold',only=['Main'])
    for i in range(7):z=.30-i*.105;p.c((0,Y+.155-.02*abs(i-2)*.6,z),(0,Y+.225-.02*abs(i-2)*.6,z-.05),.036,.008,'Gold','body' if z>-.15 else 's1','hard',.004)
    whisk(p,(.35,-.40,1),.35,.05,'Gold')
def koi(p):fish(p,.40,.17,.14,.56,tail=(.26,.085,.5),side=.20,belly=None);p.paint((.04,Y+.16,.20),(.11,.12,.12),'Spot',m=False);p.paint((-.05,Y+.14,-.06),(.13,.13,.11),'Spot',m=False);p.paint((.07,Y+.09,-.24),(.10,.12,.09),'Spot',m=False);p.paint((-.10,Y+.05,.20),(.05,.06,.07),'Dark',m=False);whisk(p,(.35,-.35,1),.12,.02,'Red',.009)
def bamboo(p):
    Q,R,h=eel(p,1.35,.095,.72);Qs=spline(Q,6)
    def f(v):d=((v[:,None]-Qs[None])**2).sum(2);i=d.argmin(1);return abs(((i+3)%10)-3)*.02-.017
    p.paintf(f,'Ring');eelface(p,h,.095,'Leaf');[_flat2(p,h+A(0,.08,-.02),h+A(x,.26,-.16),.040,.014,'Leaf','body','leaf') for x in(-.10,.02,.13)]
    q=A(*Q[7]);_flat2(p,q+A(0,.05,0),q+A(.08,.22,-.10),.036,.014,'Leaf','s3','leaf')
def goldcarp(p):
    fish(p,.46,.24,.19,.95,mad='Red',iris='White',tail=(.42,.11,.55),side=.28,dors=((.12,.16,.08),(.0,.21,.09),(-.12,.18,.08)),belly=-.09)
    for j in range(4):
        for i in range(6):p.stud((0,Y+.10-j*.055,.16-i*.075-.035*(j%2)),(1,.25-.1*j,0),(.042,.036,.010),'Scale','body' if i<4 else 's1',.35)
    whisk(p,(.5,-.22,1),.18,.12,'Red',.014);p.stud((0,Y+.05,.35),(0,1,.35),(.045,.045,.020),'Red','body')
def piranha(p):
    fish(p,.32,.25,.15,.54,mad='Dark',mouth=0,dors=((.02,.13,.075),),belly=-.02);p.e((0,Y-.09,.30),(.115,.085,.10),'Belly','body',k=.03);smile(p,A(0,Y-.03,.22),.13,-.10,-.05,.012,bone='body')
    for x in(-.075,-.025,.025,.075):q=A(x,Y-.045,.40-x*x*8);p.c(tuple(q),tuple(q+A(0,.055,.012)),.017,.003,'Tooth','body','hard',.002,False)
def leaffish(p):
    fish(p,.42,.24,.055,.70,mad='Vein',side=.12,tail=(.16,.05,.35),dors=((.10,.11,.10),(-.02,.12,.11),(-.15,.09,.10)),belly=None);p.paintf(lambda v:abs(v[:,1]-Y)-.010,'Vein',only=['Main'])
    for z in(.22,.10,-.02,-.14):p.paintf(lambda v,z=z:abs(v[:,2]-z+.6*abs(v[:,1]-Y))-.007,'Vein',only=['Main'])
    p.c((0,Y-.01,.29),(0,Y+.05,.44),.026,.016,'Vein','body','hard',.01,False)
def arapaima(p):
    fish(p,.72,.17,.15,.96,mad='Dark',snout=.06,mouth=.11,curve=.05,tail=(.22,.10,.5),dors=((-.30,.12,.11),(-.44,.10,.10)),belly=None)
    for z,c_ in((-.62,'Red'),(-.48,'Or'),(-.34,'Ye'),(-.20,'Gr'),(-.06,'Bl')):p.paintf(lambda v,z=z:v[:,2]-z-.06*abs(v[:,1]-Y),c_)if 0 else None
    for z,c_ in((-.06,'Bl'),(-.20,'Gr'),(-.34,'Ye'),(-.48,'Or'),(-.60,'Red')):p.paintf(lambda v,z=z:v[:,2]-z-.18*abs(v[:,1]-Y),c_)
def skipper(p):fish(p,.34,.14,.12,.52,side=.30,tail=(.22,.055,.75),dors=((.02,.16,.06),));bandz(p,(.06,-.08,-.22),.022,'Back',slant=.4)
def cpuffer(p):
    p.scale=.66;p.bone('body','root',(0,Y,0));p.bone('s1','body',(0,Y,-.2));p.bone('tail','s1',(0,Y,-.30));p.e((0,Y,0),(.29,.27,.30),'Main');p.paintf(lambda v:-(C(np.arctan2(v[:,0],v[:,1]-Y)*10)*.03-.021),'Back',only=['Main']);p.paintf(lambda v:v[:,1]-Y+.12,'Belly',only=['Main','Back']);K=60
    for i in range(K):
        u=1-1.8*i/(K-1);a=i*2.39996;s=np.sqrt(1-u*u);d=A(C(a)*s,u,S_(a)*s)
        if d[2]>.72:continue
        o=A(0,Y,0)+d*A(.28,.26,.29);p.c(tuple(o),tuple(o+d*.10),.017,.003,'Spine','body','spike',.002,False)
    for t in(.5,-.5):vfin(p,(0,Y,-.27),(0,Y+.18*S_(t),-.27-.18*C(t)),.06,'Fin','tail')
    p.bone('f','body',(.27,Y,.02),True);p.add_flat(A(.26,Y,.03),A(.42,Y-.01,-.05),.07,.02,'Fin','f','fin');p.eye((0,Y+.04,.05),(.66,.22,.72),.056,.066,iris='White',bone='body',lid='Back');p.stud((0,Y-.04,.05),(0,-.08,1),(.045,.038,.026),'Lip','body',.3);leaves(p,(0,Y+.27,.02),5,.10,.040,'Flower',1.2)
def pharaoh(p):
    fish(p,.48,.24,.15,.94,mad='Gold',iris='Gold',tail=(.34,.10,.6),dors=((-.10,.16,.08),(-.20,.12,.07)),belly=None,mouth=.07);bandz(p,(-.02,-.10,-.18,-.26,-.34),.020,'Gold')
    p.add(lambda v:np.maximum(ell(v,A(0,Y+.01,.10),A(.180,.265,.20),None),(v[...,2]-.20)-.35*(v[...,1]-Y)),A(-.2,Y-.28,-.12),A(.2,Y+.3,.32),'Blue','body','cloth',.004,False);p.gh['cloth']=.013;p.paintf(lambda v:S_((v[:,1]-Y)*62+v[:,2]*20)*.02,'Gold',g='cloth');p.t([(0,Y+.21,.26),(0,Y+.30,.33),(0,Y+.35,.29)],[.028,.022,.012],'Gold','body','hard',.004);p.c((0,Y-.14,.27),(0,Y-.32,.33),.030,.020,'Blue','body','hard',.004)
def herring(p):fish(p,.42,.14,.10,.52,side=.13,tail=(.21,.055,.65),dors=((.0,.10,.055),));p.paintf(lambda v:Y+.05-v[:,1]+.012*S_(v[:,2]*40),'Back',only=['Main']);[p.c((0,Y+.12,z),(0,Y+.21,z-.05),.022,.003,'Ice','body','ice',.002) for z in(.16,.10,-.10)]
def salmon(p):
    fish(p,.46,.20,.15,.74,mad='Beard',mouth=0,snout=.05,belly=None);p.paintf(lambda v:Y+.05-v[:,1],'Back',only=['Main']);spots(p,((.10,.12,1,.5,1),(.0,.13,1,.6,1.1),(-.10,.12,1,.5,.9)),'Dark',.018)
    for x,l,z in((0,.26,.33),(.055,.23,.31),(.10,.18,.26)):p.c((x,Y-.09,z),(x*1.2,Y-.09-l,z+.03),.050,.010,'Beard','body','hair',.02)
    p.t([(.0,Y-.035,.385),(.07,Y-.05,.37),(.15,Y-.02,.29)],[.030,.030,.006],'Beard','body','hair',.01)
def pike(p):
    fish(p,.70,.15,.12,.95,mad='Ice',iris='IceE',snout=.20,mouth=.10,curve=-.04,tail=(.28,.075,.7),dors=((-.36,.15,.08),),belly=-.05);bandz(p,(.12,.0,-.12,-.24,-.36,-.48),.016,'Pale',slant=-.5)
    for z,h in((.24,.12),(.14,.17),(.04,.20),(-.07,.17),(-.18,.13)):p.c((0,Y+.11,z),(0,Y+.13+h,z-.07),.034,.004,'Ice','body' if z>-.1 else 's1','ice',.002)
def flounder(p):
    p.scale=.60;p.bone('body','root',(0,Y,0));p.bone('s1','body',(0,Y,-.20));p.bone('tail','s1',(0,Y,-.36));p.e((0,Y,.0),(.30,.065,.36),'Main');p.c((0,Y,-.25),(0,Y,-.40),.075,.050,'Main','s1',k=.08);p.paintf(lambda v:v[:,1]-Y+.02,'Belly')
    for i in range(18):
        a=-2.6+i*5.2/17;o=A(S_(a)*.27,Y,C(a)*.32);p.add_flat(o,o+A(S_(a)*.10,0,C(a)*.10-.03),.042,.016,'Fin','body','fin');p.pr[-1].m=False
    for t in(-.45,0,.45):p.add_flat(A(0,Y,-.36),A(.20*S_(t),Y,-.36-.20*C(t)),.055,.018,'Fin','tail','fin');p.pr[-1].m=False
    for x,z,r in((.10,-.08,.058),(-.12,.02,.050),(.02,-.20,.045),(-.13,-.16,.036),(.18,.08,.034)):p.stud((x,Y,z),(0,1,0),(r,r,.016),'Gold','body',.2,m=False);p.stud((x,Y,z),(0,1,0),(r*.6,r*.6,.020),'Gold2','body',.1,m=False)
    for x in(.075,-.055):p.e((x,Y+.07,.20),(.058,.062,.058),'Main','body','skin',.02,None,False);p.eye((x,Y+.07,.20),(0,.55,.8),.042,.048,iris='White',bone='body');p.late[-1].m=False
    smile(p,A(0,Y,.24),.08,-.02,.12,.009,bone='body')
def parrotf(p):
    fish(p,.40,.24,.15,.74,mad='Pink',mouth=0,side=.22,tail=(.28,.10,.5),belly=-.08);p.paint((0,Y+.06,.36),(.20,.16,.17),'Pink',only=['Main']);p.t([(0,Y-.015,.26),(0,Y-.02,.36),(0,Y-.075,.40)],[.085,.060,.018],'Beak','body','hard',.02)
    for z,y,c_ in((.02,.08,'Yel'),(-.08,-.0,'Pink'),(-.14,.09,'Yel'),(.08,-.02,'Yel'),(-.22,.03,'Pink')):spots(p,((z,y,1,.1,1),),c_,.034)
def sword(p):
    fish(p,.62,.18,.14,.96,mad='Dark',iris='Gold',mouth=.10,curve=.04,tail=(.36,.07,.85),dors=((.06,.30,.085),),side=.24);p.paintf(lambda v:Y+.03-v[:,1],'Back',only=['Main']);p.t([(0,Y+.01,.52),(0,Y+.02,.80),(0,Y+.04,1.14)],[.060,.034,.006],'Blade','body','hard',.02)
    p.add(lambda v:np.maximum(ell(v,A(0,Y+.16,.26),A(.15,.13,.14),None),(Y+.17)-v[...,1]),A(-.16,Y+.16,.1),A(.16,Y+.3,.42),'Hat','body','cloth',.004,False);p.e((0,Y+.165,.26),(.215,.022,.19),'Hat','body','cloth',.01,None,False);p.stud((0,Y+.2,.26),(0,.25,1),(.040,.040,.012),'Bone','body',g='cloth')
def guppy(p):fish(p,.28,.17,.13,.52,tail=(.34,.10,.42),side=.16,dors=((-.02,.17,.07),));vfin(p,(0,Y+.02,-.26),(0,Y+.05,-.56),.07,'Fire','tail')
def magbass(p):
    fish(p,.42,.24,.18,.74,mad='Lava',iris='Fire',curve=-.10,mouth=.13,belly=None,dors=((.10,.15,.07),(.0,.17,.07),(-.10,.14,.07)));R=np.random.RandomState(4);K=[A(x,Y+y,z) for x,y,z in R.uniform((-.2,-.24,-.45),(.2,.24,.42),(34,3))]
    def f(v):q=v.copy();d=np.sort(np.stack([np.linalg.norm(q-k,axis=1) for k in K],1),1);return (d[:,1]-d[:,0])*.5-.010
    p.paintf(f,'Lava',only=['Main'])
def laveel(p):
    Q,R,h=eel(p,1.8,.12,.92);Qs=spline(Q,6)
    p.paintf(lambda v:v[:,1]-Y+.035,'Lava',only=['Main']);eelface(p,h,.12,'Lava','Fire',.050)
    for i in range(10):
        q=A(*Q[i]);bn='body' if i<3 else f's{min(4,(i-1)//2)}';l=.20*(1-i*.06);p.c(tuple(q+A(0,R[i]*.7,0)),tuple(q+A(0,R[i]+l,-.10)),.055,.008,'Fire' if i%2 else 'Lava',bn,'fire',.01,False)
    for s in(1,-1):p.c(tuple(h+A(s*.09,-.02,-.02)),tuple(h+A(s*.24,.05,-.14)),.04,.008,'Lava','body','fire',.01,False)
def minnow(p):
    fish(p,.34,.16,.13,.52,mouth=.06,dors=(),low=False,belly=None,tail=(.18,.07,.6))
    for x,y,z,r in((.0,.14,.08,.085),(.0,.13,-.04,.075),(.08,.08,.02,.075),(.09,.02,-.09,.07),(0,.08,-.17,.07)):p.e((x,Y+y,z),(r,r*.85,r),'Cloud','body','cloud',.03)
def flying(p):
    fish(p,.44,.14,.11,.74,mad='Back',side=0,tail=(.28,.055,.8),dors=((-.12,.10,.06),));p.paintf(lambda v:Y+.03-v[:,1],'Back',only=['Main']);p.bone('w','body',(.09,Y+.02,.10),True);p.bone('w2','w',(.34,Y+.10,.04),True)
    for i in range(5):a=.10+i*.27;l=.62-.07*i;p.add_flat(A(.08,Y+.03,.12-i*.02),A(.08+l*C(a),Y+.05+.10*C(a),.12-l*S_(a)),.055,.016,'Fin' if i%2 else 'Fin2','w','wing')
def moonfish(p):
    p.scale=.96;p.bone('body','root',(0,Y,0));p.bone('s1','body',(0,Y,-.25));p.bone('tail','s1',(0,Y,-.34))
    p.add(lambda v:np.maximum(ell(v,A(0,Y,0),A(.115,.40,.40),None),-ell(v,A(0,Y+.10,-.30),A(.5,.34,.32),None)),A(-.13,Y-.41,-.41),A(.13,Y+.41,.41),'Main','body','skin',.03,False)
    for y,z,r in((-.20,.12,.050),(.05,.28,.030),(-.28,-.06,.040),(.20,.26,.036),(-.10,.02,.028)):p.stud((0,Y+y,z),(1,0,0),(r,r,.008),'Crater','body',.3)
    vfin(p,(0,Y-.30,-.24),(0,Y-.20,-.50),.09,'Fin','tail');vfin(p,(0,Y-.32,-.22),(0,Y-.42,-.44),.075,'Fin','tail');p.bone('f','body',(.10,Y-.10,.12),True);p.add_flat(A(.09,Y-.12,.10),A(.26,Y-.16,-.04),.065,.018,'Fin','f','fin');p.eye((0,Y-.02,.18),(.90,.10,.40),.054,.064,bone='body',lid='Fin');smile(p,A(0,Y-.10,.20),.05,-.10,.22,.009,bone='body')
    for x,y,z,r in((.16,.34,-.20,.050),(-.18,.16,-.34,.038),(.10,.48,.02,.034)):
        c=A(x,Y+y,z)
        for k in range(5):a=k*2*np.pi/5+np.pi/2;p.c(tuple(c),tuple(c+A(C(a),S_(a),0)*r*1.5),r*.55,.006,'Star','body','star',.01,False)
def shrimpy(p):
    p.scale=.50;p.bone('body','root',(0,Y,0));p.bone('s1','body',(0,Y,-.10));p.bone('tail','s1',(0,Y-.14,-.26));P=[(0,Y+.02,.30),(0,Y+.10,.10),(0,Y+.08,-.12),(0,Y-.05,-.26),(0,Y-.20,-.26)];p.t(P[:3],[.115,.145,.135],'Main','body',m=False);p.t(P[2:],[.135,.100,.055],'Main','s1',k=.03,m=False);bandz(p,(.10,.0,-.10,-.19),.014,'Back')
    for a in(-.5,0,.5):vfin(p,(0,Y-.20,-.25),(a*.18,Y-.36,-.14),.05,'Back','tail',.045)
    p.eye((0,Y+.05,.26),(.75,.35,.55),.044,.052,bone='body');smile(p,A(0,Y,.28),.06,-.25,.2,.008,bone='body');p.t([(.05,Y+.08,.38),(.15,Y+.24,.42),(.24,Y+.20,.12),(.27,Y+.08,-.10)],[.010,.009,.007,.004],'Back','body','wh',.002);p.gh['wh']=.008;p.bone('f','body',(.06,Y-.05,.05),True)
    for z in(.18,.09,.0,-.09):p.t([(.055,Y-.02,z),(.085,Y-.14,z+.02),(.07,Y-.21,z-.03)],[.022,.018,.010],'Back','f','legs',.004)
def clown(p):
    fish(p,.36,.22,.15,.72,tail=(.18,.08,.45),dors=((.08,.11,.08),(-.08,.11,.08)),belly=None)
    for z,w in((.16,.036),(-.05,.036),(-.25,.028)):p.paintf(lambda v,z=z,w=w:abs(v[:,2]-z-.03*C((v[:,1]-Y)*12))-w-.010,'Dark');p.paintf(lambda v,z=z,w=w:abs(v[:,2]-z-.03*C((v[:,1]-Y)*12))-w,'White')
def oarfish(p):
    Q,R,h=eel(p,2.1,.105,.95,amp=.13);p.paintf(lambda v:v[:,1]-Y+.03,'Belly',only=['Main'])
    for i in range(11):
        q=A(*Q[i]);bn='body' if i<3 else f's{min(4,(i-1)//2)}'
        for d in(0,.07):_flat2(p,q+A(0,R[i]*.7,-d),q+A(0,R[i]+.12,-d-.07),.012,.045,'Fin',bn,'fin')
        if i>1:p.stud(tuple(q),(1,.2,0),(.030,.030,.010),('Pink','Glow','Yel')[i%3],bn,.2,m=False);p.stud(tuple(q),(-1,.2,0),(.030,.030,.010),('Pink','Glow','Yel')[i%3],bn,.2,m=False)
    for x,l in((-.05,.34),(0,.44),(.05,.36)):p.t([tuple(h+A(x*.4,.10,.0)),tuple(h+A(x,.10+l*.6,-.02)),tuple(h+A(x*2.2,.10+l,-.16))],[.018,.013,.008],'Fin','body','hard',.004,m=False);p.e(tuple(h+A(x*2.2,.11+l,-.17)),(.030,.030,.030),'Fin','body','hard',.004,None,False)
    eelface(p,h,.105,'Fin','Glow',.046)
F=dict(White='#ffffff',Belly='#fff3dc')
PETS=[  # realm, id, name, how it fights, where or when, build, gait, colors
('mushroom','spotcap','Spotcap minnow','Easy. Wiggles a little','Everywhere in the pond',spotcap,'fish',{**F,'Main':'#d8392b','Fin':'#f2c9a0','Dot':'#fff3de'}),
('mushroom','mosscat','Moss catfish','Medium. Pulls slow and heavy','Under lily pads',mosscat,'fish',{**F,'Main':'#7a6a48','Fin':'#5a4a34','Moss':'#6f9a3a','Cap':'#d8392b','Stem':'#f6e8cc','Dot':'#fff3de','Belly':'#d9c79a'}),
('mushroom','glowgill','Glowgill','Tough. Darts away from your line','Only at night',glowgill,'fish',{**F,'Main':'#3a2f5c','Fin':'#5f4a94','Belly':'#6a5a9c','Glow':'#5ff0d4','Glow2':'#b8fff0'}),
('greek','sardine','Silver sardine','Easy. Quick but weak','By the harbor steps. The griffin loves it',sardine,'fish',{**F,'Main':'#dfe8ee','Back':'#5a84a8','Fin':'#9ab4c8'}),
('greek','perch','Olive perch','Medium. Short, sudden pulls','Under the olive trees',perch,'fish',{**F,'Main':'#a8b04a','Back':'#6a7430','Fin':'#d0a83a','Olive':'#4a5a24'}),
('greek','marble','Marble sturgeon','Tough. Heavy as a statue','In deep water, from a ship',marble,'fish',{**F,'Main':'#f4f1ea','Gold':'#e0ae3a','Fin':'#d8d2c4'}),
('china','koi','Lucky koi','Easy. Calm and friendly','In the garden pond',koi,'fish',{**F,'Main':'#fffaf0','Spot':'#f0641f','Dark':'#2c2a30','Fin':'#ffd9b8','Red':'#f0641f'}),
('china','bamboo','Bamboo eel','Medium. Slips left and right','Between the bamboo',bamboo,'fish',{**F,'Main':'#9cc456','Ring':'#5f8a34','Leaf':'#3f8f45'}),
('china','goldcarp','Golden carp','Tough. Leaps out of the water','At sunrise. The dragon loves it',goldcarp,'fish',{**F,'Main':'#f2b22e','Scale':'#ffd25a','Fin':'#ff8a2a','Red':'#d8382c','Belly':'#fff0b8'}),
('jungle','piranha','Grumpy piranha','Easy. Bites your line','In the river',piranha,'fish',{**F,'Main':'#3f86a8','Belly':'#f0583a','Fin':'#2a5f7c','Dark':'#1f4458','Tooth':'#ffffff'}),
('jungle','leaffish','Leaf fish','Medium. Floats still, then bolts','Looks like a leaf. Look twice',leaffish,'fish',{**F,'Main':'#7ab83f','Vein':'#4a7a28','Fin':'#a0d058'}),
('jungle','arapaima','Rainbow arapaima','Tough. Long, strong runs','Below the waterfall',arapaima,'fish',{**F,'Main':'#5a4a9c','Bl':'#2f8ae0','Gr':'#3fb060','Ye':'#ffd23a','Or':'#ff8a2a','Red':'#e0402c','Fin':'#e0402c','Dark':'#33286b'}),
('desert','skipper','Dune skipper','Easy. Hops over the sand','Swims in the sand itself',skipper,'fish',{**F,'Main':'#ecc07a','Back':'#b8783a','Fin':'#f2a04a'}),
('desert','cpuffer','Cactus puffer','Medium. Puffs up and gets stuck','In the oasis, at noon',cpuffer,'fish',{**F,'Main':'#6fae54','Back':'#4a8a3e','Belly':'#f0ecc0','Spine':'#fff3d0','Fin':'#f0a03a','Lip':'#d86a5a','Flower':'#f0508a'}),
('desert','pharaoh','Pharaoh fish','Tough. Never bows, never tires','By the pyramid, at night',pharaoh,'fish',{**F,'Main':'#1f8fa0','Gold':'#f2b830','Blue':'#1f4fa0','Fin':'#f2b830'}),
('viking','herring','Ice herring','Easy. Cold and quick','Everywhere in the fjord',herring,'fish',{**F,'Main':'#e4eef6','Back':'#4f7fb0','Fin':'#a8c4dc','Ice':'#9fe8ff'}),
('viking','salmon','Bearded salmon','Medium. Swims up and up','In the waterfall',salmon,'fish',{**F,'Main':'#f0866a','Back':'#7a8a98','Fin':'#c85a48','Beard':'#c8722e','Dark':'#3a4450'}),
('viking','pike','Frost pike','Tough. Strikes like lightning','Through a hole in the ice',pike,'fish',{**F,'Main':'#4f7a94','Pale':'#8fb8cc','Fin':'#2f5a78','Ice':'#aef0ff','IceE':'#8fe0ff','Belly':'#e4f0f4'}),
('pirate','flounder','Coin flounder','Easy. Lies flat and hopes','On the sand. Worth a few credits',flounder,'fish',{**F,'Main':'#c8a068','Belly':'#fff0d8','Fin':'#a87c48','Gold':'#f2b830','Gold2':'#ffd970'}),
('pirate','parrotf','Parrotfish','Medium. Talks back, zigzags','Around the coral',parrotf,'fish',{**F,'Main':'#22b0a0','Pink':'#f0689a','Yel':'#ffd84a','Fin':'#ff9a3a','Beak':'#fff0c8','Belly':'#8fe8d0'}),
('pirate','sword','Captain Swordfish','Tough. Fights you like a duel','In open sea, from a ship',sword,'fish',{**F,'Main':'#8fa4b8','Back':'#2f4a70','Fin':'#2a3f60','Blade':'#e4e8ec','Hat':'#26222c','Bone':'#ffffff','Gold':'#ffd23a','Dark':'#26222c','Belly':'#f0f4f8'}),
('volcano','guppy','Ember guppy','Easy. Flickers around','In warm springs',guppy,'fish',{**F,'Main':'#e8482a','Fin':'#ff9a2a','Fire':'#ffd23a','Belly':'#ffb86a'}),
('volcano','magbass','Magma bass','Medium. Gets hotter as you pull','In lava. You need an iron rod',magbass,'fish',{**F,'Main':'#453a40','Lava':'#ff6a1f','Fire':'#ffd23a','Fin':'#d8481f'}),
('volcano','laveel','Lava eel','Tough. Twists and burns the line','In lava, at night',laveel,'fish',{**F,'Main':'#33282e','Lava':'#ff5a1f','Fire':'#ffc83a'}),
('sky','minnow','Cloud minnow','Easy. Light as air','In every cloud',minnow,'fish',{**F,'Main':'#a8d0f4','Cloud':'#ffffff','Fin':'#7fb0e4'}),
('sky','flying','Flying fish','Medium. Takes off when hooked','Between the islands',flying,'fish',{**F,'Main':'#e8f4ff','Back':'#3f7fd0','Fin':'#8fc8f8','Fin2':'#c8e6ff'}),
('sky','moonfish','Moonfish','Tough. Rises when you want it down','Only at night',moonfish,'fish',{**F,'Main':'#ffe48a','Crater':'#f0c458','Fin':'#b8a0f0','Star':'#fff6c8'}),
('sea','shrimpy','Sea shrimp','Easy. Flicks backward','On the reef. The seahorse loves it',shrimpy,'fish',{**F,'Main':'#ffa88a','Back':'#e8583f'}),
('sea','clown','Clownfish','Medium. Hides and laughs at you','In the anemones',clown,'fish',{**F,'Main':'#ff7a1f','Dark':'#2a2226','Fin':'#ff9a3a'}),
('sea','oarfish','Opal oarfish','Tough. The longest fish of all','In the deepest trench',oarfish,'fish',{**F,'Main':'#c8d4ec','Belly':'#f4f0ff','Fin':'#f0508a','Pink':'#ff9ad0','Glow':'#5ff0e0','Yel':'#ffe88a'}),
]
