"""The five ships of the Sky islands. They float a little above the water."""
from ship import *
from wear import BOLT
N=dict(Hull='#c98f5a',Deck='#e8cfa0',Rail='#f7f3ea',Trim='#7a5638',Mast='#a87a4a',Iron='#5f7590',Brass='#f0b43a',Dark='#1a1c26',Glow='#fff0a8',Rope='#e8d8b0',Flag='#e2503f',Sail='#fbf7ec',Emblem='#4f9fd8',Cloud='#ffffff',Blue='#5fb0e8',Red='#e2503f',Gold='#ffc84a',Wicker='#d9a860',Storm='#5a6684',Bolt='#ffd83a')
def lift(b,h,k=1):   # up in the air, and k times as big so it fits the size limit
    n=Bag();join(n,b,(0,h,0));n.L=[(v*k,*q) for v,*q in n.L];return n
fit=lambda k,L:[(*a[:6],a[6]*k,a[7]*k,a[8]*k,a[9],a[10]*k) for a in L]
def cloud(b,c,rx,rz,sl='Cloud',n=11,r=.15,ry=.07,seed=1,g=.0110):   # an oval ring of round puffs around a flat middle
    c=V(*c);q=np.random.RandomState(seed);L=[(c[0]+C(a)*rx,c[1]+ry*(q.rand()-.5),c[2]+S(a)*rz,r*(.80+.42*q.rand())) for a in np.linspace(0,2*np.pi,n+1)[:-1]];L+=[(c[0]+x*rx,c[1]-.035,c[2],r*1.15) for x in(-.55,0,.55)];puffs(b,sl,L,.045,g)
def bolt(b,o,s,x=(1,0,0),y=(0,1,0),sl='Bolt',th=.016):flat(b,sl,o,[(a*s,c*s) for a,c in BOLT],th,x,y,.0060)
def bmark(sc=1):   # the same bolt painted on a sail
    P=[V(a,c)*sc for a,c in BOLT]
    def f(z,y):
        z=-np.asarray(z);ins=np.zeros(np.shape(z),bool);d=np.full(np.shape(z),9.)
        for a,c in zip(P,P[1:]+P[:1]):
            e=c-a;t=np.clip(((z-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1);d=np.minimum(d,np.hypot(z-a[0]-e[0]*t,y-a[1]-e[1]*t));k=(a[1]>y)!=(c[1]>y);ins^=k&(z<(c[0]-a[0])*(y-a[1])/np.where(abs(c[1]-a[1])<1e-9,1e-9,c[1]-a[1])+a[0])
        return np.where(ins,-d,d)
    return f
def cmark(sc=1):return lambda z,y:np.minimum.reduce([np.hypot(z/sc-a,y/sc-e)-r for a,e,r in((-.085,-.02,.055),(0,.02,.078),(.085,-.02,.055),(0,-.035,.05))])*sc
def prop(b,o,d,r=.17,sl='Mast',n=3,a0=.3):   # a spinning propeller on an axis d
    o=V(*o);d=V(*d)/np.linalg.norm(d);x=np.cross(d,V(0,1,0) if abs(d[1])<.8 else V(1,0,0));x/=np.linalg.norm(x);y=np.cross(d,x)
    for i in range(n):a=a0+i*2*np.pi/n;e=x*C(a)+y*S(a);t=-x*S(a)+y*C(a);fin(b,sl,o+e*.01,o+e*r,r*.25,.010,d+t*.45,.42,g=.0062)
    b.ball(o,(r*.20,r*.20,r*.28),'Brass',d)
def envelope(b,c,r,s1,s2,n=8,ax=1):   # a balloon with stripes; ax is the axis the stripes run along
    c=V(*c);r=V(*r);o=[i for i in range(3) if i!=ax];ang=lambda p:np.arctan2((p[...,o[1]]-c[o[1]])/r[o[1]],(p[...,o[0]]-c[o[0]])/r[o[0]])*n/2
    base=(lambda p:sm(.06,ell(p,c,r),cone(p,c-V(0,r[1]*.75,0),c-V(0,r[1]*1.15,0),r[0]*.52,r[0]*.26))) if ax==1 else (lambda p:ell(p,c,r));f=lambda p:base(p)+.010*np.clip(1-abs(C(ang(p)))*5,0,1);lo,hi=c-r*V(1,1.28 if ax==1 else 1,1)-.02,c+r+.02
    b.add(f,lo,hi,s1,.0120,None,.24);b.add(lambda p:np.maximum(f(p)-.004,.030-C(ang(p))*.25),lo,hi,s2,.0120,None,.24)
def raft():
    b=Bag();cloud(b,(0,.0,0),.40,.24,n=10,r=.145,seed=4)
    b.add(lambda p:np.maximum(np.maximum(abs(p[...,1]-.105)-.020,((abs(p[...,0])/.40)**5+(abs(p[...,2])/.25)**5+1e-9)**.2*.25-.25)+.006*np.clip(1-abs(S(p[...,2]*np.pi/.085))*5,0,1),-9),(-.43,.07,-.28),(.43,.14,.28),'Hull',.0076,None,.28)
    for s in(-1,1):
        for x in(-.36,.36):rod(b,'Mast',[V(x,.10,s*.21),V(x,.24,s*.21)],.013,.0058);b.ball((x,.25,s*.21),(.018,)*3,'Red')
        rod(b,'Rope',[V(-.36,.22,s*.21),V(0,.185,s*.225),V(.36,.22,s*.21)],.008,.0054)
    x=.03;rod(b,'Mast',[V(x,.10,0),V(x,.98,0)],[.024,.015],.0064);sail(b,'Sail',x+.028,.38,.44,.56,.12,.84,.011,cmark(1.1),sq=6);rod(b,'Mast',[V(x+.015,.825,-.30),V(x+.015,.825,.30)],.014,.006)
    o=V(x+.03,1.00,0)   # a toy windmill on top
    for i in range(4):a=i*np.pi/2+.4;e=V(0,S(a),C(a));t=V(0,C(a),-S(a));fin(b,('Red','Blue')[i%2],o,o+e*.115+t*.020,.036,.009,(1,.0,0),.55)
    b.ball(o+V(.010,0,0),(.020,)*3,'Gold');crate(b,(.27,.155,-.08),.035,r=.4)
    for s in(-1,1):P=smooth([(-.38,.10,s*.10),(-.50,.02,s*.14),(-.54,-.10,s*.12)],8);rod(b,'Rope',P,.008,.0054)
    return lift(b,.24)
def balloon():
    b=Bag();H=hull(b,Hull(L=.96,W=.58,H=.24,D=.14,bow=.14,stern=.10,lean=.06,e=2.8,tip=.58),wood='Wicker',planks=.042,rr=.036,wall=.042,deckd=.11);b.add(lambda p:np.maximum(np.maximum(H.f(p,.006),-H.f(p,-.02)),np.maximum(abs(((p[...,0]*1.0+.03*np.sign(S(p[...,1]*np.pi/.042)))/.075%1)-.5)*.075-.010,p[...,1]-H.top(p[...,0])+.03)),(-.56,-.17,-.33),(.58,.42,.33),'Trim',.0080,None,.32);stripe(b,H,'Blue',.095,.020,.014)
    c=V(-.02,.98,0);envelope(b,c,(.375,.345,.375),'Sail','Red',10);rod(b,'Brass',[c+V(C(a)*.112,-.405,S(a)*.112) for a in np.linspace(0,2*np.pi,21)],.014,.0062);b.ball(c+V(0,.355,0),(.050,.026,.050),'Gold',(0,0,1))
    rod(b,'Rope',[c+V(C(a)*.382,-.02,S(a)*.382) for a in np.linspace(0,2*np.pi,33)],.013,.0066)
    for a in(.6,2.54,3.74,5.68):x=C(a)*.42;z=np.sign(S(a))*(H.wide(np.array(x))-.02);rod(b,'Rope',[V(x,H.top(np.array(x)),z),c+V(C(a)*.378,-.03,S(a)*.378)],.009,.0056)
    rod(b,'Iron',[V(-.02,.12,0),V(-.02,.36,0)],[.048,.040],.0064);rod(b,'Brass',[V(-.02,.34,0),V(-.02,.385,0)],.056,.0062);fire(b,'Gold',(-.02,.38,0),(-.02,.56,0),.042,(.02,0,.01));fire(b,'Flame',(-.0,.38,.015),(.005,.49,.02),.030,(.0,0,.01))
    for s in(-1,1):
        for i,x in enumerate((-.26,.24)):w=H.wide(np.array(x));y=H.top(np.array(x));o=V(x,y-.16,s*(w+.055));b.add(lambda p,o=o:ell(p,o,(.058,.074,.050))-.004*C(np.arctan2(p[...,2]-o[2],p[...,0]-o[0])*8),o-.09,o+.09,('Blue','Deck')[i],.0068,None,.28);rod(b,'Rope',[o+V(0,.07,0),V(x,y+.01,s*(w-.02))],.012,.0056)   # sand bags
        cannon(b,-.02,H.top(np.array(-.02))+.02,s*(H.wide(np.array(-.02))-.03),s,.048,.17)
    prop(b,(-.60,.20,0),(-1,0,0),.20,'Red',4);rod(b,'Iron',[V(-.46,.20,0),V(-.60,.20,0)],.022,.0060);flag(b,'Flag',-.42,.60,.14);rod(b,'Mast',[V(-.42,.28,0),V(-.42,.66,0)],.012,.0058);wheel(b,(.22,.32,0),.046);cloud(b,(.0,-.19,0),.27,.12,n=7,r=.105,seed=2);return lift(b,.25)
def wing(b,s,A,T,back,n,sl,rib,bul=.05,g=.0088):   # a kite wing: a front beam from A to T, cloth behind it, ribs
    A,T=V(*A),V(*T);T=V(T[0],T[1],s*T[2]);A=V(A[0],A[1],s*A[2]);rod(b,'Mast',[A,(A+T)/2+V(.03,.03,0),T],[.026,.022,.013],.0068);ax=T-A
    def f(p,k=0):
        t=np.clip((p[...,2]*s-abs(A[2]))/(abs(T[2])-abs(A[2])),0,1);x0=A[0]+ax[0]*t+.03*4*t*(1-t);y0=A[1]+ax[1]*t+.03*4*t*(1-t);ch=back*(1-.55*t**1.4)*(1-.16*abs(S(t*np.pi*n)));u=(x0-p[...,0])/ch;return np.maximum(np.maximum(abs(p[...,1]-y0-bul*4*np.clip(u,0,1)*(1-np.clip(u,0,1))*.8+.04*u)-.010-k,np.maximum(-u,u-1)*ch),np.maximum(abs(A[2])-p[...,2]*s,p[...,2]*s-abs(T[2])))*.72,t,u
    lo=V(min(A[0],T[0])-back-.04,min(A[1],T[1])-.09,min(A[2],T[2])-.02);hi=V(max(A[0],T[0])+.06,max(A[1],T[1])+bul+.08,max(A[2],T[2])+.02);b.add(lambda p:f(p)[0],lo,hi,sl,g,None,.25);b.add(lambda p:(lambda q:np.maximum(q[0],np.minimum(abs(((q[1]*n)%1)-.0)*abs(ax[2])/n-.010,np.where((q[1]*n).astype(int)%2==1,abs(q[2]-.66)*back-.040,9))))(f(p,.006)),lo,hi,rib,g*.86,None,.3)
def glider():
    b=Bag();H=hull(b,Hull(L=1.40,W=.42,H=.20,D=.15,bow=.20,stern=.20,lean=.12,e=2.1,tip=.82),planks=.048,rr=.026);stripe(b,H,'Blue',.085,.022,.011);stripe(b,H,'Brass',.050,.008,.013)
    for s in(-1,1):
        wing(b,s,(.26,.50,.10),(.10,.74,1.16),.56,5,'Sail','Emblem');[rod(b,'Rope',[V(x,H.top(np.array(x)),s*(H.wide(np.array(x))-.01)),V(.16,.68,s*.72)],.0065,.0054) for x in(.10,-.10)];wing(b,s,(-.56,.46,.04),(-.70,.58,.48),.28,3,'Sail','Emblem',.03,.0084)
        cannon(b,.06,H.top(np.array(.06))+.02,s*(H.wide(np.array(.06))-.03),s,.036,.14);cannon(b,-.12,H.top(np.array(-.12))+.02,s*(H.wide(np.array(-.12))-.03),s,.036,.14)
    # mast, small sail, and a tail with a rudder
    x=.16;rod(b,'Mast',[V(x,.08,0),V(x-.02,1.16,0)],[.032,.018],.0068);sail(b,'Sail',x+.02,.64,.42,.54,.13,.84,.011,cmark(1.0),sq=7);rod(b,'Mast',[V(x+.008,1.065,-.30),V(x+.008,1.065,.30)],.016,.006);flag(b,'Flag',x-.02,1.18,.18)
    rod(b,'Mast',[V(-.60,.36,0),V(-.88,.52,0)],[.030,.020],.0062);fin(b,'Red',(-.78,.44,0),(-.96,.86,0),.105,.012,(0,0,1),.6);[rod(b,'Mast',[V(-.78,.46,0),V(-.93,.80,0)],[.010,.006],.0054)]
    for s in(-1,1):   # a kite tail with bows
        P=smooth([(-.88,.52,s*.02),(-1.02,.44,s*.10),(-1.12,.50,s*.12),(-1.24,.42,s*.18)],14);rod(b,'Rope',P,.007,.0054);[(fin(b,('Red','Blue','Gold')[i],P[k],P[k]+V(.0,.055,.030),.020,.008,(1,0,0),.7),fin(b,('Red','Blue','Gold')[i],P[k],P[k]+V(.0,-.055,-.030),.020,.008,(1,0,0),.7)) for i,k in enumerate((4,8,12))]
    # a heron's head with a propeller nose
    prop(b,(.92,.42,0),(1,.12,0),.19,'Brass',3);rod(b,'Brass',[V(.70,.40,0),V(.90,.42,0)],[.050,.032],.0064);[b.ball((.72,.42,s*.048),(.020,)*3,'Dark',(0,0,s),m=12) for s in(-1,1)]
    block(b,(-.36,.31,0),(.140,.090,.120),'Rail',7);block(b,(-.36,.410,0),(.170,.016,.150),'Blue',7);[window(b,(-.36,.32,s*.122),(0,0,s),.036,True) for s in(-1,1)];window(b,(-.218,.32,0),(1,0,0),.036,True);wheel(b,(-.13,.30,0),.044);cloud(b,(-.02,-.19,0),.42,.10,n=8,r=.105,seed=6);return lift(b,.27)
def airship():
    b=Bag();H=hull(b,Hull(L=1.18,W=.46,H=.20,D=.16,bow=.20,stern=.18,lean=.10,e=2.3,tip=.74),planks=.052,rr=.028);stripe(b,H,'Bolt',.085,.011,.013)
    c=V(-.02,.97,0);r=V(.98,.325,.365);f=lambda p:ell(p,c,r)+.010*np.clip(1-abs(C(np.arctan2(p[...,1]-c[1],p[...,2])*5))*5,0,1);b.add(f,c-r-.02,c+r+.02,'Env',.0125,None,.24)
    for x,w in((-.62,.028),(-.30,.022),(.26,.022),(.58,.028)):b.add(lambda p,x=x,w=w:np.maximum(ell(p,c,r+.012),abs(p[...,0]-c[0]-x)-w),(c[0]+x-w-.02,c[1]-.36,-.40),(c[0]+x+w+.02,c[1]+.36,.40),'Brass',.0088,None,.28)
    b.ball(c+V(.965,0,0),(.090,.090,.070),'Brass',(1,0,0));fire(b,'Brass',c+V(.98,0,0),c+V(1.22,0,0),.035,g=.0062)
    for s in(-1,1):
        bolt(b,c+V(-.02,.01,s*.372),.46,(1,0,0),(0,1,-s*.02),th=.020);fin(b,'Storm',c+V(-.66,.02,s*.20),c+V(-1.12,.10,s*.52),.150,.014,(0,1,0),.55);fin(b,'Bolt',c+V(-.72,.035,s*.24),c+V(-1.02,.105,s*.45),.050,.018,(0,1,0),.6)
        prop(b,(-.30,.45,s*.52),(-1,0,0),.150,'Brass',3,.3+s);rod(b,'Iron',[V(-.34,.46,s*.52),V(-.10,.46,s*.52)],[.058,.046],.0066);rod(b,'Iron',[V(-.20,.46,s*.50),V(-.20,.30,s*.20)],.020,.0060)
        [rod(b,'Rope',[V(x,H.top(np.array(x)),s*(H.wide(np.array(x))-.015)),V(x*1.25-.02,.78,s*.27)],.0085,.0056) for x in(-.46,-.16,.16,.42)];[cannon(b,q0,H.top(np.array(q0))+.02,s*(H.wide(np.array(q0))-.03),s,.040,.15) for q0 in(.0,.20)]
    fin(b,'Storm',c+V(-.66,.14,0),c+V(-1.10,.56,0),.150,.014,(0,0,1),.55);fin(b,'Bolt',c+V(-.74,.22,0),c+V(-1.02,.485,0),.050,.018,(0,0,1),.6);fin(b,'Storm',c+V(-.66,-.14,0),c+V(-1.02,-.36,0),.110,.014,(0,0,1),.55)
    block(b,(-.36,.35,0),(.155,.120,.150),'Env',7);block(b,(-.36,.480,0),(.180,.018,.175),'Brass',8);[window(b,(-.36,.36,s*.152),(0,0,s),.044,True) for s in(-1,1)];window(b,(-.203,.36,0),(1,0,0),.040,True);wheel(b,(-.10,.31,0),.046);lantern2(b,(.74,.46,0),.95)
    # its own thunder cloud, with bolts
    cloud(b,(-.02,-.21,0),.50,.20,'Storm',n=11,r=.135,seed=3);[bolt(b,(x,-.40,z),.40,(1,0,0),th=.018) for x,z in((-.36,.20),(.12,.26),(.40,-.14),(-.10,-.24))];return lift(b,.40,.82)
def bird():
    b=Bag();H=hull(b,Hull(L=.98,W=.52,H=.36,D=.02,bow=.10,stern=.10,lean=.05,e=2.6,tip=.58),planks=.058,rr=.030,deckd=.09);stripe(b,H,'Bolt',.080,.011,.013)
    fe=lambda p:.0065*np.cos(p[...,0]*44+np.cos(p[...,2]*44)*1.2)*np.clip((p[...,1]+.05)*8,.15,1);b.add(lambda p:sm(.09,ell(p,(-.04,.05,0),(.66,.215,.36)),ell(p,(.46,.12,0),(.26,.215,.25)),cone(p,(.58,.20,0),(.80,.50,0),.175,.130))+fe(p),(-.74,-.20,-.40),(.98,.66,.40),'Feather',.0108,None,.25)
    b.add(lambda p:sm(.06,ell(p,(.02,-.03,0),(.62,.165,.30)),ell(p,(.52,.06,0),(.24,.20,.21))),(-.62,-.22,-.33),(.80,.28,.33),'Belly',.0106,None,.24)
    k=V(.88,.62,0);b.add(lambda p:sm(.04,ell(p,k,(.170,.150,.150)),cone(p,k-V(.04,.05,0),(.78,.42,0),.130,.150)),k-V(.24,.32,.18),k+V(.19,.17,.18),'Head',.0086,None,.27);b.add(lambda p:sm(.02,cone(p,k+V(.12,-.005,0),k+V(.25,-.015,0),.072,.050),cone(p,k+V(.25,-.015,0),k+V(.310,-.095,0),.048,.012)),k+V(.03,-.13,-.09),k+V(.36,.09,.09),'Beak',.0070,None,.28);b.add(lambda p:cone(p*V(1,1,1),k+V(.11,-.070,0),k+V(.215,-.095,0),.045,.020),k+V(.05,-.13,-.06),k+V(.25,-.02,.06),'Beak',.0066,None,.28)
    [fire(b,('Bolt','Feather2','Bolt','Feather')[i],k+V(-.02-.05*i,.12-.02*i,0),k+V(-.17-.075*i,.34-.085*i,0),.045,(.05,0,0),.0066) for i in range(4)]
    for s in(-1,1):
        d=V(.70,.05,s*.72);o=k+V(.075,.030,s*.112);b.ball(o,(.050,)*3,'Glow',d,m=20);b.ball(o+d*.034,(.022,.030,.020),'Dark',d,m=14);b.ball(o+d*.052+V(0,.013,0),(.009,)*3,'White',m=8);rod(b,'Feather',[o+V(.060,.018,-s*.035),o+V(.025,.054,s*.014),o+V(-.055,.062,s*.030)],[.014,.024,.014],.0062)
        # wings: an arm, three rows of long feathers and lightning along the edge
        P=[V(.22,.20,s*.26),V(.32,.52,s*.62),V(.10,.74,s*1.02),V(-.02,.98,s*1.26)];Q=smooth(P,30);rod(b,'Feather',Q[::3]+[Q[-1]],list(np.linspace(.105,.035,11)),.0086)
        for L0,n,w0,sl,off,yo in((.74,10,.088,'Feather2',0,-.02),(.50,9,.078,'Feather',.045,.012),(.27,8,.066,'White',.075,.045)):
            for i in range(n):
                t=(i+.6)/n;j=int(t*29);A=V(*Q[j]);out=V(-1.0+.62*t**2,-.16+.70*t**2.2,s*(.10+.62*t**1.6));out/=np.linalg.norm(out);nn=V(.12,.9-.25*t,-s*(.30+.45*t));fin(b,sl,A+V(.02,yo,0),A+V(off,yo,0)+out*L0*(.72+.40*S(t*np.pi*.80)),w0,.012,nn,.42,-.03,.0080,.26)
        bolt(b,V(*Q[17])+V(-.17,.045,s*.03),.36,(.35,.1,s*.9),(-.95,.25,s*.15),th=.028);b.ball(Q[-1],(.050,)*3,'Bolt')
        for i in range(3):fin(b,('Feather2','Bolt','Feather2')[i],(-.56,.08,s*.06*(i>0)),(-1.18+.05*i,.24+.03*i,s*(.10+.17*i)),.090,.013,(0,1,-s*.25),.45,.03,.0080)
        L=[V(.08,-.10,s*.15),V(.04,-.25,s*.17),V(.10,-.31,s*.17)];rod(b,'Beak',L,[.045,.032,.034],.0066);[fire(b,'Dark',L[-1]+V(.01,0,s*.028*q),L[-1]+V(.095,-.045,s*.050*q),.017,(.0,.02,0)) for q in(-1,0,1)]
        [cannon(b,q0,H.top(np.array(q0))+.02,s*(H.wide(np.array(q0))-.03),s,.038,.15) for q0 in(-.02,.17)]
    # a cloud castle and a lightning sail
    block(b,(-.32,.44,0),(.125,.110,.140),'White',9);[column(b,'White',-.32+x,.30,.70,z,.045,'Bolt') for x in(-.12,.12) for z in(-.13,.13)];[b.add(lambda p,x=x,z=z:cone(p,(-.32+x,.70,z),(-.32+x,.86,z),.062,.004),(-.32+x-.08,.62,z-.08),(-.32+x+.08,.88,z+.08),'Feather2',.0070,None,.26) for x in(-.12,.12) for z in(-.13,.13)];b.add(lambda p:cone(p,(-.32,.56,0),(-.32,.98,0),.120,.006),(-.46,.52,-.14),(-.18,1.0,.14),'Feather',.0080,None,.25);[window(b,(-.32,.45,s*.142),(0,0,s),.036,True) for s in(-1,1)]
    x=.12;rod(b,'Mast',[V(x,.25,0),V(x,1.20,0)],[.034,.020],.0068);sail(b,'Sail',x+.03,.60,.46,.62,.14,.88,.012,bmark(.36),sq=7);rod(b,'Mast',[V(x+.012,1.070,-.34),V(x+.012,1.070,.34)],.018,.0062);flag(b,'Flag',x,1.20,.17);wheel(b,(-.04,.46,0),.046);return lift(b,.42,.87)
one=lambda x,y,z,w,t=1.3:('sky','starter','Quiff','Happy','#f5cfb0','#e0b060',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='pilot':('sky',k,'Side sweep','Big smile','#c98a5e','#2a1c18',x,y,z,t,w)
SHIPS=[('starter','Cloud Raft','A few boards tied to a soft cloud, with a toy windmill on the mast.',(1,1,1,1),.74,raft,N,[one(-.20,.365,.02,.29)]),
 ('balloon','Balloon Boat','A woven basket boat that hangs under a striped balloon.',(4,2,4,3),.92,balloon,{**N,'Flame':'#ff7a2f'},[two(.20,.385,.12,.23),one(-.24,.375,.10,.23)]),
 ('glider','Glider Ship','A light ship with wide cloth wings, a propeller nose and a kite tail.',(4,6,6,5),1.0,glider,N,[two(-.02,.375,.06,.20,k='cloud'),one(.34,.40,.0,.20)]),
 ('airship','Storm Airship','A dark airship that rides on its own thunder cloud.',(7,7,6,8),1.30,airship,{**N,'Env':'#34406e','Hull':'#4a4a63','Rail':'#8f9fd0','Mast':'#4a4058','Deck':'#a8a4b8','Trim':'#2c2a40'},fit(.82,[two(.05,.525,.08,.20,k='storm'),one(.32,.55,.0,.20)])),
 ('bird','Thunderbird','A giant bird with lightning in its feathers carries the ship through the sky.',(10,9,10,10),1.26,bird,{**N,'Feather':'#1f5fb0','Feather2':'#3fa0e8','Belly':'#eaf4ff','Head':'#f7fbff','Beak':'#ffb02e','White':'#ffffff','Hull':'#a8703c','Rail':'#f0b43a','Emblem':'#ffc21a'},fit(.87,[two(.0,.69,.12,.19,k='thunder'),one(.28,.69,.0,.19)]))]
if __name__=='__main__':publish_ships(SHIPS,'sky')
