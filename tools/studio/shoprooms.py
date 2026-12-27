"""The insides of the six new shops in every realm: python3 shoprooms.py <realm> [shops]. Walls, floors, tables, stools, lamps and plants are the realm's own (rooms_<realm>.py).
Things along the wall look for a free spot by themselves (Fit), so they never stand in each other, in a corner or in front of the counter."""
from rooms_mushroom_shops import *
import rooms_mushroom_shops as MR, importlib, re, realms_shops as RS
from shopkit import KINDS,CAPS,NAMES,dark
from build_viking import panel3
realm=sys.argv[1] if len(sys.argv)>1 else 'greek'
SM=importlib.import_module('rooms_'+realm);R=SM.R;ST=RS.ALL[realm]()
IDS=re.search(r"people\('\w+',N,'[^']*',\(([^)]*)\)",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'rooms_{realm}.py')).read()).group(1);IDS=[q.strip().strip("'") for q in IDS.split(',')]
N={**MR.N,**ST.N,**SM.N};[N.__setitem__(CAPS[k]+e,ST.N[CAPS[k]+e]) for k in KINDS for e in('','2')]
LIKE=dict(fish='market',butcher='work',bakery='work',port='market',garden='market',decor='hall')
TINT=dict(greek=('Roof',),china=('Roof',),jungle=('Straw',),desert=('Dado',),viking=('Roof','Shingle'),pirate=('Hull','Blue'),volcano=('Roof',),sky=('Roof','Pink'),sea=('Roof','Shell2','Coral'),mushroom=('Cap','Cap2','Cap3','Cap4'))[realm]
def shape(k):
    q=dict(R['shape'][LIKE[k]])
    if k=='port':return dict(kind='rect',w=1.12,d=.94,h=.74)   # the port is small, inside too
    if k in('bakery','garden'):
        if q['kind']=='round':q['R']+=.05 if k=='bakery' else -.03
        elif q['kind']=='rect':q['w']+=.06 if k=='bakery' else -.06;q['d']+=-.04 if k=='bakery' else .06
    return q
WOFF=dict(viking=.045,pirate=.012,volcano=.008).get(realm,0)   # how far logs and boards stick out of the wall
class Fit:
    def __init__(s,b,r,k):
        s.b,s.r,s.B=b,r,[];s.P=[(float(p[0]),float(p[1])) for p in r.floor]
        for q in(getattr(r,'posts',None) or RK.spots(r,LIKE[k]).get('post',())):
            for g in((-1,1) if q else (1,)):
                if q<r.L:s.B.append((s.quad(g*q,.035,.05,0),.0,.9,'post'))
    def ins(s,x,z):
        c=False
        for (a,b),(e,f) in zip(s.P,s.P[-1:]+s.P[:-1]):
            if (b>z)!=(f>z) and x<(e-a)*(z-b)/(f-b)+a:c=not c
        return c
    def quad(s,q,hw,d,o0=.0):x,z,a=s.r.at(q);n=V(S(a),C(a));t=V(C(a),-S(a));o=V(x,z);return [o+t*hw+n*o0,o+t*hw+n*d,o-t*hw+n*d,o-t*hw+n*o0]
    def hit(s,A,B2):
        for Q in(A,B2):
            for i in range(4):
                e=Q[(i+1)%4]-Q[i];n=V(-e[1],e[0]);a=[p@n for p in A];c=[p@n for p in B2]
                if max(a)<=min(c)+1e-6 or max(c)<=min(a)+1e-6:return False
        return True
    def rect(s,x,z,w,d,h=.9):s.B.append(([V(x+w,z-d),V(x+w,z+d),V(x-w,z+d),V(x-w,z-d)],0,h,'mid'))
    def ok(s,q,hw,d,y0,y1,wall):
        r=s.r
        if abs(q)+hw>r.L-.02 or min(r.hat(q-hw) if abs(q-hw)<r.L else 0,r.hat(q),r.hat(q+hw) if abs(q+hw)<r.L else 0)<y1+.02:return False
        Q=s.quad(q,hw,d,.055);W=s.quad(q,hw,d,.012)
        if not all(s.ins(*p) for p in Q[1:3]) or not all(s.ins(*p) for p in (Q[0],Q[3])):return False
        for c in np.linspace(q-hw,q+hw,7)[1:-1]:   # the wall behind it may not bend sharply
            x,z,_=r.at(c);o=s.quad(q,hw,d)[0];x0,z0,a=r.at(q);n=V(S(a),C(a))
            if abs((V(x,z)-V(x0,z0))@n)>.05+.05*(not wall):return False
        return not any(y0<e1 and y1>e0 and (tag!='post' or wall or d>.35 and False) and s.hit(W if wall else s.quad(q,hw,d,.0),K) for K,e0,e1,tag in s.B)
    def put(s,f,pref,hw,d,h,y0=0,off=0,must=False,both=False):   # f draws at the wall; pref is the spot it would like best
        wall=y0>.2 or d<.09
        for q in sorted(np.arange(-s.r.L,s.r.L,.035),key=lambda q:min(abs(q-pref),abs(q+pref)+.001 if both else 9)):
            if s.ok(q,hw,d,y0,h,wall):s.B.append((s.quad(q,hw,d),y0,h,'x'));put(s.b,drawn(f),O0,s.r.at(q,off+(WOFF if d<.09 and y0>.2 else WOFF*.6)));return q
        print('   no room for something near %.2f'%pref);return None
    def pair(s,f,q,*a,**k):[s.put(f,g*q,*a,**k) for g in(-1,1)]
def start(k):
    b=Bag();q=shape(k);kind=q.pop('kind');r=Room(kind,**q);L=LIKE[k]
    r.bend,r.bay=r.w,r.w-.3
    if kind=='bays':t=[i for i,a in enumerate(r.turns) if a>.3 and i>=len(r.half)-1];r.bend=r.S[t[1]-len(r.half)+1];r.bay=(r.S[t[0]-len(r.half)+1]+r.bend)/2
    g=Bag();R['shell'](g,r,L,1);g.L=[(v,n,I,CAPS[k] if sl in TINT else sl,*x) for v,n,I,sl,*x in g.L];move(b,g,(0,0,0));REC.clear();REC.update(outline=[[round(float(p[0]),3),round(float(p[1]),3)] for p in r.floor],cut=r.cut);F=Fit(b,r,k)
    [put(b,drawn(R['plant']),O0,r.at(s*(r.L-.13),.13)) for s in(-1,1)];[F.B.append((F.quad(s*(r.L-.13),.12,.26),0,.5,'x')) for s in(-1,1)]
    mx=lambda z:max([x for x in np.arange(0,1.7,.02) if F.ins(x,z)]+[0]);zc=max(-.50,r.back+(.60 if k!='port' else .52));W=min(.72,mx(zc)-(.46 if k in('fish','garden','decor') else .64));tz=.40 if r.front>1.1 else .34;tx=min(.86,mx(tz)-.34);F.rect(0,zc,W+.06,.30);F.rect(0,tz,.36,.2,.1);k!='port' and [F.rect(g*tx,tz,.25 if k!='garden' else .20,.24) for g in(-1,1)]
    rug(b,0,tz,.36,.24,c=(CAPS[k],'Cloth2',CAPS[k]));return b,r,F,zc,W,tx,tz
def eat2(b,F,x,z,food):
    F.rect(x,z,.34,.17);R['table'](b,x,z,.135,.105);h=.140;[(cyl(b,'White',(x+q,h,z+w),(x+q,h+.008,z+w),.047,16),food(b,(x+q,h+.009,z+w))) for q,w in((-.062,.02),(.065,-.02))];R['stool'](b,x-.215,z+.04);R['stool'](b,x+.215,z-.03)
def wins(F,k,n=1,pref=(9,)):[F.pair(lambda b:R['win'](b,LIKE[k]),q,.15,.05,.62,.28) for q in pref]
def far(r):return r.L*.66
def rfish(l):
    b,r,F,zc,W,tx,tz=start('fish');desk(b,0,zc,W,.125,cl='CapF');x0,x1=-W+.08,W*.42;slab(b,'Ice',(x0,.193,zc-.11),(x1,.212,zc+.10));[slab(b,'Trim',a,c) for a,c in(((x0-.015,.19,zc+.10),(x1+.015,.224,zc+.112)),((x0-.015,.19,zc-.122),(x1+.015,.224,zc-.11)),((x0-.015,.19,zc-.12),(x0,.224,zc+.11)),((x1,.19,zc-.12),(x1+.015,.224,zc+.11)))]
    m=int((x1-x0)/.145);[fish(b,(x0+.07+(x1-x0-.14)*i/max(1,m-1),.234,zc),(.35,0,1),.078,('Fish','Fish2','Fish3')[i%3],up=(1,.5,-.2)) for i in range(m)];till(b,(W-.09,.195,zc));crab(b,(W*.42+.10,.195,zc+.01),.034,'Red',.2);F.put(orders('Fish'),0,.13,.05,.58,.29)
    if l>2:F.put(lambda b:(egg(b,'Bark',(0,.655,.014),(.16,0,0),(0,.058,0),(0,0,.012),18,5),fish(b,(0,.658,.045),(1,0,0),.098,'Gold','White')),0,.17,.05,.71,.60) if r.hat(0)>.75 else F.put(lambda b:(egg(b,'Bark',(0,.46,.014),(.16,0,0),(0,.070,0),(0,0,.012),18,5),fish(b,(0,.465,.045),(1,0,0),.098,'Gold','White')),.4,.17,.05,.55,.37)
    F.put(lambda b:(hoodstove(b,True,l),pan(b,(-.10,.196,.17),lambda b,c:fish(b,c,(1,0,.2),.060,'Fish2',up=(0,.25,1))),potc(b,(.12,.196,.15),.062,'Fruit')),-far(r)*.62,.25,.32,.62)
    F.put(lambda b:(tabl(b,0,.17,.22,.11),boards2(b,(-.05,.150,.17),.11,.075),fish(b,(-.05,.170,.17),(1,0,0),.075,'Fish',up=(0,.3,1)),knife(b,(.09,.156,.13),.09,.9)),far(r)*.62,.24,.30,.22)
    F.put(lambda b:(keg(b,(0,.075,.13),.075,.075),[fish(b,(C(a)*.028,.185,.13+S(a)*.028),(C(a)*.3,1,S(a)*.3),.060,('Fish','Fish3','Fish2')[i],up=(S(a),0,-C(a))) for i,a in enumerate((0,2.1,4.2))]),-far(r)*1.12,.10,.24,.28);F.put(lambda b:icebox(b,(0,0,.12),.13,.085,.08,('Fish3','Fish','Fish2'),4,.062),far(r)*1.12,.14,.22,.14)
    F.put(lambda b:hangfish(b,(-.19,.60,.05),(.19,.60,.05),4,.054),.5,.20,.08,.62,.42)
    if l>1:F.put(lambda b:shelfw(b,3,lambda b,c,i:(lathe(b,(('CapD','CapF','CapB')[i%3],),c,[(0,.030),(.05,.034),(.062,.024),(.062,0)],12),cyl(b,'Cut',V(*c)+V(0,.06,0),V(*c)+V(0,.075,0),.022,8)) if i%2 else lathe(b,('White',),c,[(0,.018),(.006,.036),(.05,.042),(.05,.036),(.012,.03)],12),.18,.46),far(r),.20,.13,.48);eat2(b,F,tx,tz+.03,lambda b,c:fish(b,V(*c)+V(0,.012,0),(1,0,.4),.034,'Fish2',up=(0,.3,1)));F.put(lambda b:hangfish(b,(-.19,.62,.05),(.19,.62,.05),4,.054,('Fish2','Fish3','Fish')),-.5,.20,.08,.64,.44)
    wins(F,'fish',1,(far(r)*1.05,))
    if l>2:RS.pal_tank(b,-tx,tz,.09,.36,.155,'Brass','Teal' if realm in('mushroom',) else 'Water',7);F.rect(-tx,tz,.2,.2);garland(b,r,min(.95,[*r.corners,9][0]-.12),('Glow','CapF','Glow','CapB'),.2)
    return b,[(.02,zc-.30,0,IDS[0],'Smirk')]
def rbutcher(l):
    b,r,F,zc,W,tx,tz=start('butcher');desk(b,0,zc,W,.125,cl='CapM');x0,x1=-W+.08,W*.40;slab(b,'White',(x0,.193,zc-.11),(x1,.202,zc+.10));m=int((x1-x0)/.12);[steak(b,(x0+.06+(x1-x0-.2)*i/max(1,m-1),.203,zc-.055),.045,.4*i) for i in range(m)];links(b,[(x0+.04+(x1-x0-.18)*i/7,.215,zc+.050+.012*(i%2)) for i in range(8)],.016);ham(b,(x1-.06,.235,zc),.050,(1,0,.3));till(b,(W-.09,.195,zc));F.put(orders('Meat'),0,.13,.05,.58,.29)
    if l>2:F.put(lambda b:[cleaver(b,(q,.48,.030),.12,(0,0,1),t) for q,t in((-.03,.45),(.03,PI-.45))],.45,.17,.05,.58,.36)
    F.put(lambda b:R['forge'](b,0,.0),-far(r)*.66,.27,.52,.66,0,.25);F.put(lambda b:(stump(b,(0,0,.17),.10,.15),cleaver(b,(.02,.228,.17),.095,(.1,.1,1),-1.15),steak(b,(-.045,.155,.21),.045,.6)),far(r)*.62,.13,.29,.36)
    F.pair(lambda b:hangmeat(b,(-.15,.62,.06),(.15,.62,.06),3,.054,.03),.50,.17,.10,.64,.40);F.put(lambda b:(keg(b,(0,.075,.12),.070,.075)),far(r)*1.1,.09,.20,.17);F.put(lambda b:logs(b,(0,0,.12),3,.10,.034,(1,0,0)),-far(r)*1.15,.14,.22,.20)
    F.put(lambda b:(slab(b,'Bark',(-.19,.36,.012),(.19,.58,.030)),[cleaver(b,(-.10+.11*i,.47,.045),.060-.006*i,(0,0,1),1.5708) for i in range(3)]),far(r)*.62,.20,.05,.59,.35)
    if l>1:g=.0;F.put(lambda b:grill(b,(0,0,.12),1.0),-far(r)*.25,.13,.21,.22,both=True);eat2(b,F,tx,tz+.03,lambda b,c:steak(b,c,.036,.5) if c[0]<tx else [links(b,[V(*c)+V(-.032,.010,q),V(*c)+V(.032,.010,q+.008)],.010) for q in(-.018,.004,.026)]);F.pair(lambda b:shelfw(b,2,lambda b,c,i:(lathe(b,(('Red','Gold','Leaf')[i%3],),c,[(0,.028),(.045,.031),(.058,.02),(.07,.02),(.07,0)],12) if i%2 else ham(b,V(*c)+V(0,.034,0),.034,(.2,-1,0),'Roast')),.16,.27),.50,.18,.13,.36)
    wins(F,'butcher',1,(far(r)*1.05,))
    if l>2:x,z=-tx,tz;plat(b,'Stone2',(x,0,z),.24,.020,28);[egg(b,'Stone',(x+C(a)*.215,.030,z+S(a)*.215),(.042,0,0),(0,.028,0),(0,0,.038),8,5) for a in np.arange(12)*PI/6];spit(b,(x,.015,z),1.12);F.rect(x,z,.25,.25);garland(b,r,min(.8,[*r.corners,9][0]-.12),('Glow','Red','Gold'),.18)
    return b,[(.02,zc-.30,0,IDS[1],'Moustache')]
def rbakery(l):
    b,r,F,zc,W,tx,tz=start('bakery');desk(b,0,zc,W,.125,cl='CapB');q=-W+.10
    for i in range(3):loaf(b,(q+.12*i,.195,zc),.056,1.2)
    [bun(b,(q+.40+.060*i,.195,zc-.045+.060*j),.028) for i in range(2 if W<.62 else 3) for j in range(2)];cake(b,(W-.25,.195,zc),.056,2 if l<3 else 3);till(b,(W-.09,.195,zc));F.put(orders('Crust'),0,.13,.05,.58,.29)
    F.put(lambda b:oven(b,(0,0,.24),1.45,0,.27),-far(r)*.64,.26,.50,.66);F.put(lambda b:(tabl(b,0,.18,.25,.13),egg(b,'Crumb',(-.09,.172,.18),(.075,0,0),(0,.035,0),(0,0,.06),14,8),cyl(b,'Cut',(.03,.168,.12),(.13,.168,.24),.017,8),cyl(b,'Wood',(.01,.168,.096),(.15,.168,.264),.007,6),lathe(b,('CapF',),(.19,.149,.12),[(0,.03),(.05,.052),(.05,.044),(.012,.03)],14),egg(b,'White',(.19,.19,.12),(.042,0,0),(0,.018,0),(0,0,.042),10,5)),far(r)*.62,.27,.33,.24)
    F.put(lambda b:(sack(b,(-.09,0,.12),.085),sack(b,(.09,0,.12),.080,top='White'),sack(b,(0,0,.25),.068)),-far(r)*1.12,.18,.33,.18);F.put(lambda b:wheat(b,(0,0,.12),.26),far(r)*1.15,.10,.22,.36)
    if l>1:F.put(lambda b:shelfw(b,3,lambda b,c,i:(loaf(b,c,.038,1.2) if i%3==0 else bun(b,c,.025) if i%3==1 else basket(b,c,.034,.030)),.19,.46),.55,.21,.13,.50,both=True);F.put(lambda b:pretzel(b,(0,.50,.03),.115),-.42,.13,.05,.60,.40,both=True);eat2(b,F,tx,tz+.03,lambda b,c:(bun(b,V(*c)+V(-.012,0,0),.018),bun(b,V(*c)+V(.020,0,.012),.014)));basket(b,(-W-.14,0,zc+.05),.070,.090,'long');F.rect(-W-.14,zc+.05,.08,.08)
    wins(F,'bakery',1,(far(r)*1.05,))
    if l>2:   # the millstone
        x,z=-tx,tz;plat(b,'Wood',(x,0,z),.23,.045,28);lathe(b,('Stone2',),(x,.045,z),[(0,.190),(.055,.190),(.055,0)],26);lathe(b,('Stone',),(x,.106,z),[(0,.172),(.060,.172),(.066,.165),(.066,0)],26);slab(b,'Stone2',(x-.16,.171,z-.004),(x+.16,.176,z+.004));slab(b,'Stone2',(x-.004,.171,z-.16),(x+.004,.176,z+.16));cyl(b,'Wood',(x,.16,z),(x,.70,z),.024,10);lathe(b,('Wood',),(x,.20,z),[(0,.028),(.09,.085),(.09,.070)],14);ring(b,'Brass',(x,.56,z),.110,.013,k=20);[cyl(b,'Brass',(x,.56,z),(x+C(a)*.110,.56,z+S(a)*.110),.008,5) for a in np.arange(6)*1.047];[cyl(b,'Brass',(x+C(a)*.115,.56,z+S(a)*.115),(x+C(a)*.143,.56,z+S(a)*.143),.012,5) for a in np.arange(12)*PI/6];F.rect(x,z,.24,.24)
        garland(b,r,min(.95,[*r.corners,9][0]-.12),('Glow','CapB','CapD'),.18);F.put(lambda b:(cyl(b,'Wood',(0,0,.12),(0,.11,.12),.03,10),cyl(b,'White',(0,.11,.12),(0,.12,.12),.11,20),cake(b,(0,.12,.12),.088,3)),far(r)*.9,.12,.24,.30)
    return b,[(.0,zc-.30,0,IDS[2],'Happy')]
def rport(l):
    b,r,F,zc,W,tx,tz=start('port');F.B=[q for q in F.B if q[3]!='mid'];F.rect(0,-.475,.90,.28);block(b,(0,.085,-.475),(.825,.085,.125),'Wood',9) if 0 else slab(b,'Wood',(-.825,0,-.60),(.825,.17,-.35));slab(b,'Trim',(-.86,.17,-.63),(.86,.195,-.32));[(turn(b,'Cloth2',(x,.194,-.475),[(0,.172),(.018,.162)],.0066),turn(b,'Water',(x,.205,-.475),[(0,.152),(.013,.150)],.0064)) for x in(-.63,-.21,.21,.63)]
    def chart(b):
        P=lambda sl,u,v0,v1,d:panel(b,sl,(-u,v1,d),(-u,v0,d),(2*u,0,0),.008);P('Trim',.27,.36,.70,.014);P('Map',.247,.38,.68,.021);egg(b,'Dark',(0,.53,.028),(.024,0,0),(0,.024,0),(0,0,.004),12,4);ring(b,'Navy',(0,.53,.026),.042,.004,(0,0,1),16);[egg(b,('Leaf','Gold','Red','Violet','CapF','Moss')[i%6],(C(a)*(.12+.05*(i%2)*1.5),.53+S(a)*(.08+.035*(i%2)),.027),(.018,0,0),(0,.013,0),(0,0,.004),9,4) for i,a in enumerate(np.arange(10)*PI/5)]
    F.put(chart,0,.28,.04,.71,.35);F.put(lambda b:lifebuoy(b,(0,.50,.03),.080),-.62,.10,.06,.60,.40);F.put(lambda b:lifebuoy(b,(0,.50,.03),.080) if l<2 else (ring(b,'Wood',(0,.50,.045),.100,.014,(0,0,1),20),[cyl(b,'Wood',(0,.50,.045),(C(a)*.143,.50+S(a)*.143,.045),.010,6) for a in np.arange(8)*PI/4],egg(b,'Gold',(0,.50,.055),(.030,0,0),(0,.030,0),(0,0,.016),12,5)),.62,.15,.07,.65,.35)
    F.put(lambda b:(coil(b,(0,0,.12),.080,5)),-(r.w+.72),.10,.21,.10);F.put(lambda b:(crate2(b,(0,0,.12),.080,('Red','Fruit','Leaf'))),r.w+.75,.11,.22,.18);wins(F,'port',1,(r.w+.72,))
    if l>1:   # a globe and a telescope on a small table
        x,z=tx+.12,tz+.05;tabl(b,x,z,.13,.13,.135);F.rect(x,z,.16,.16);egg(b,'Water',(x-.03,.235,z-.02),(.060,0,0),(0,.060,0),(0,0,.060),18,11);[egg(b,'Leaf',V(x-.03,.235,z-.02)+V(*d)/np.linalg.norm(d)*.054,V(*d)/np.linalg.norm(d)*.010,frame(d)[1]*.028,frame(d)[2]*.035,9,5) for d in((1,.4,1),(-1,.2,.8),(.2,-.5,1),(0,1,.3))];ring(b,'Brass',(x-.03,.235,z-.02),.073,.006,(.9,0,.45),20);lathe(b,('Brass',),(x-.03,.149,z-.02),[(0,.040),(.01,.035),(.018,.008),(.03,.008)],12);cyl(b,'Brass',(x+.02,.163,z+.09),(x+.10,.175,z+.02),.015,9,.020)
    if l>2:c=min(1.3,r.w+.0);bunting(b,r,-1.0,1.0,('Stripe','White','Navy','CapP'),10,.72);F.put(lambda b:chest2(b,0,0,.95),-(r.w+1.15),.11,.22,.20,0,.16);F.put(lambda b:(lathe(b,('Brass',),(0,.0,.12),[(0,.07),(.02,.07),(.03,.03),(.10,.03),(.11,.075),(.12,.075)],16),cyl(b,'Glow',(0,.12,.12),(0,.23,.12),.055,14),[cyl(b,'Brass',(C(a)*.06,.12,.12+S(a)*.06),(C(a)*.06,.23,.12+S(a)*.06),.006,5) for a in np.arange(6)*1.047],lathe(b,('Stripe',),(0,.23,.12),[(0,.078),(.05,.03),(.06,0)],14)),r.w-.12,.09,.21,.30)
    return b,[(.985,-.42,-.35,'starter','Big beard')]
def rgarden(l):
    b,r,F,zc,W,tx,tz=start('garden');A=ST.seeds;W=min(W,.62);desk(b,0,zc,W,.125,cl='CapG');till(b,(W-.09,.195,zc));[(potp(b,(x,.195,zc),.045,.055,s),f(b,(x,.242,zc),1.35)) for x,s,f in((-W+.10,'Pot',A[0]),(-W+.25,'CapF',A[1]),(-W+.40,'CapD',A[4]))];can(b,(W-.27,.195,zc),.056,'Tin',.4);cs=('CapF','CapP','CapM','CapB','CapD')
    def rack5(b):   # the realm's five seeds: a packet, and above it how the plant looks
        slab(b,'Wood',(-.29,.335,.004),(.29,.640,.020));[slab(b,'Trim',(-.285,y,.018),(.285,y+.012,.060)) for y in(.345,.485)]
        for i in range(5):packet(b,(-.224+.112*i,.410,.044),.050,cs[i],ST.pics[i]);A[i](b,(-.224+.112*i,.497,.045),1.05)
    if F.put(rack5,0,.31,.08,.65,.33) is None:
        def small(b):q=Bag();rack5(q);move(b,q,(0,.10,0),0,.80)
        F.put(small,0,.245,.075,.62,.36)
    def steps(b):
        [slab(b,'Wood',(-.23,.085*(2-i)+.033,.02+.10*i),(.23,.085*(2-i)+.045,.12+.10*i)) for i in range(3)];[cyl(b,'Trim',(g*.23,.205,.04),(g*.23,.03,.32),.011,6) for g in(-1,1)]
        for i in range(3):
            for j in range(3):x=-.155+.155*j;y=.085*(2-i)+.045;potp(b,(x,y,.07+.10*i),.036,.044,('Pot','CapF','CapD','CapP')[(i*2+j)%4]);A[(i*3+j)%5](b,(x,y+.038,.07+.10*i),1.2)
    F.put(steps,-far(r)*.66,.25,.34,.36);F.put(lambda b:(tabl(b,0,.17,.24,.12),[(potp(b,(-.17+.115*i,.149,.17),.042,.052),MS2(b,(-.17+.115*i,.195,.17),i)) for i in range(3)],egg(b,'Soil',(.17,.155,.17),(.050,0,0),(0,.022,0),(0,0,.05),10,5)),far(r)*.66,.26,.31,.28)
    F.put(lambda b:(sack(b,(-.10,0,.12),.080,top='Soil'),sack(b,(.09,0,.12),.075),[potp(b,(q,e,w),.045,.06) for q,e,w in((-.02,0,.26),(.10,0,.27),(.04,.06,.265))]),far(r)*1.15,.19,.33,.18);F.put(lambda b:(can(b,(-.02,0,.14),.080,'Tin',.6),cyl(b,'Wood',(.12,0,.08),(.11,.36,.03),.009,6),panel(b,'Iron',(.09,.09,.085),(.09,.0,.10),(.06,0,0),.008)),-far(r)*1.15,.15,.22,.37)
    wins(F,'garden',1,(far(r)*.66,) if l<2 else (far(r)*.66,far(r)*1.1))
    if l>1:
        F.pair(lambda b:([cyl(b,'Rope',(C(a)*.06,.48,.11+S(a)*.06),(0,.66,.09),.004,5) for a in(0,2.1,4.2)],egg(b,'Straw',(0,.465,.11),(.070,0,0),(0,.045,0),(0,0,.070),14,7),MR_leafs(b,(0,.49,.11),9,.11,.017,.1,'Leaf',1),MR_leafs(b,(0,.48,.11),7,.10,.015,-.6,'Moss',.4),[egg(b,ST.bloom[i%len(ST.bloom)],(C(a)*.08,.48+.02*S(a*3),.11+S(a)*.08),(.018,0,0),(0,.018,0),(0,0,.018),8,5) for i,a in enumerate(np.arange(5)*1.257)]),.50,.10,.22,.68,.40)
        for g in(-1,1):
            q=Bag();h=.075;[slab(q,'Wood',(x0,0,z0),(x1,h,z1)) for x0,x1,z0,z1 in((-.12,.12,-.25,-.23),(-.12,.12,.23,.25),(-.12,-.10,-.25,.25),(.10,.12,-.25,.25))];slab(q,'Soil',(-.105,0,-.235),(.105,h*.8,.235));[A[(i+2*(g>0))%5](q,(.040*(-1)**i,h*.78,-.165+.11*i),1.5) for i in range(4)];move(b,q,(g*(tx+.08),0,tz-.02));F.rect(g*(tx+.08),tz-.02,.13,.26)
    if l>2:
        x,z=0,tz;lathe(b,('Stone2',),(x,.008,z),[(0,.205),(.07,.195),(.08,.177),(.08,.163),(.03,.158)],30);cyl(b,'Water',(x,.03,z),(x,.066,z),.165,30);TOPS[realm](b,V(x,.060,z));[egg(b,'Leaf',(x+C(a)*.125,.070,z+S(a)*.125),(.030,0,0),(0,.004,0),(0,0,.027),10,4) for a in(.4,2.4,4.4)];[egg(b,ST.bloom[0],(x+C(a)*.125,.079,z+S(a)*.125),(.014,0,0),(0,.012,0),(0,0,.014),8,5) for a in(.4,4.4)];garland(b,r,min(.95,[*r.corners,9][0]-.12),('Glow','CapG','Glow','CapD'),.34)
    return b,[(0,zc-.30,0,IDS[3 if len(IDS)>3 else 0],'Happy')]
import build_mushroom_shops as _M
MR_leafs=lambda *a:__import__('shop_goods').leafs(*a)
MS2=lambda b,c,i:MR_leafs(b,c,5,.05,.012,.9,('Leaf','Moss')[i%2],i)
def spray(b,c,h,n=7,r=.10):[(lambda P:[cyl(b,'Water',p,q,.0055,5) for p,q in zip(P[:-1],P[1:])])([V(*c)+V(C(a)*r*t,h+.05*S(t*PI)-h*t*t,S(a)*r*t) for t in np.linspace(.1,1,7)]) for a in np.arange(n)*2*PI/n]
def _top(name):
    B=importlib.import_module('build_'+realm)
    return dict(greek=lambda b,c:(lathe(b,('Marble',),c,[(0,.040),(.10,.028),(.115,.075),(.13,.080),(.13,0)],18),B.owl(b,c+V(0,.13,0),.40),spray(b,c,.12)),china=lambda b,c:B.koi(b,c+V(0,.0,-.02),.62),jungle=lambda b,c:(B.idol(b,c+V(0,.12,0),.62),spray(b,c,.10,6,.12)),desert=lambda b,c:(RS.palm(b,c,.36,.75,'Leaf','Clay'),egg(b,'Sand',c,(.06,0,0),(0,.02,0),(0,0,.06),10,5)),viking=lambda b,c:(B.rstone(b,c-V(0,.02,0),.050,.26,5,2,.85),spray(b,c,.14,6,.12)),pirate=lambda b,c:(lathe(b,('Stone2',),c,[(-.02,.06),(.03,.045),(.03,0)],12),B.anchor(b,c+V(0,.02,0),.50,'Gold')),volcano=lambda b,c:([gem(b,('Gem','Gem2','Gem3')[i%3],c+V(C(a)*.02,-.02,S(a)*.02),c+V(C(a)*.055*(i>0),.22-.03*(i%3),S(a)*.055*(i>0)),.022) for i,a in enumerate(np.arange(6)*1.257)]),sky=lambda b,c:(cyl(b,'Gold',c,c+V(0,.11,0),.016,10),B.puff(b,c+V(0,.16,0),1.0,'Cloud',3),[cyl(b,'Water',c+V(q,.12,w),c+V(q*1.05,.01,w),.004,4) for q,w in((-.09,0),(-.045,.03),(0,-.02),(.045,.03),(.09,0))]),sea=lambda b,c:(lathe(b,('Fan','Fan2'),c,[(0,.03),(.05,.075),(.085,.105),(.085,.09),(.05,.05)],18,1),B.pearl(b,c+V(0,.125,0),.052),B.bubbles(b,c+V(.02,.20,0),4,.9,2)))[name]
class _T(dict):
    def __missing__(s,k):return _top(k)
TOPS=_T()
ST.pics=dict(greek=('Leaf','Violet','Red','White','Gold'),china=('Pink','Pink','Gold','Violet','Lamp'),jungle=('Petal','Red','Pine','Fruit','Leaf2'),desert=('Leaf','Pink','Red','Bark','White'),viking=('Ice','White','Red','Ice','Violet'),pirate=('Red','Gold','Violet','Bone','Gold'),volcano=('Fire','Lava','Steam','Coal','Red'),sky=('Cloud2','Glow','Red','Gold','Cloth'),sea=('Pearl','Fan','Bubble','Jelly','Star'),mushroom=())[realm]
N.setdefault('Pearl','#fffaf4')
def rdecor(l):
    b,r,F,zc,W,tx,tz=start('decor');W=min(W,.44);lean=getattr(r,'lean',0)*.8;desk(b,0,zc,W,.115,cl='CapD');till(b,(W-.09,.195,zc));vase(b,(-W+.09,.195,zc),.062,'CapF');slab(b,'Cloth',(-.12,.195,zc-.05),(.08,.203,zc+.06));[slab(b,sl,(-.10+.045*i,.203,zc-.03),(-.065+.045*i,.209,zc+.04)) for i,sl in enumerate(('CapD','CapF','CapP','CapM'))]
    F.put(lambda b:picture(b,(0,.50,.02+lean),.14,.10,k=1),0,.16,.05,.62,.38);F.pair(lambda b:picture(b,(0,.50,.02+lean),.10,.075,k=0),.48,.12,.05,.60,.40)
    sit=lambda b:(lathe(b,('CapF',),(0,0,.24),[(0,.22),(.008,.215),(.008,0)],28),armchair(b,(-.05,.008,.20),.170,'CapD',.25),flamp(b,(.15,.008,.13),.42,'CapB'));dine=lambda b:(lathe(b,('CapP',),(0,0,.24),[(0,.22),(.008,.215),(.008,0)],28),R['table'](b,0,.20,.115,.095),vase(b,(0,.143,.20),.046,'CapM','Gold'),R['stool'](b,-.17,.30),R['stool'](b,.17,.30))
    if r.kind=='bays':   # they stand in the two corner towers
        for g,f in((-1,sit),(1,dine)):put(b,drawn(f),O0,r.at(g*r.bay,.05));F.B.append((F.quad(g*r.bay,.24,.50),0,.8,'x'))
    else:F.put(sit,-far(r)*.62,.23,.46,.45);F.put(dine,far(r)*.62,.23,.46,.26)
    F.put(lambda b:clock(b,(0,0,.10+lean*.6),.50,0),far(r)*.95,.13,.20,.52);F.put(lambda b:(tabl(b,0,.11,.16,.085,.13),vase(b,(-.08,.144,.11),.065,'CapB','Violet'),vase(b,(.06,.144,.11),.080,'CapF','Pink')),-far(r)*1.05,.17,.20,.29)
    if l>1:F.pair(lambda b:shelfw(b,2,lambda b,c,i:(vase(b,c,.036,('CapF','CapM','CapP','CapD')[i%4],None) if i%3==0 else flamp(b,c,.105,('Red','CapD')[i%2]) if i%3==1 else (egg(b,('Cloth','CapD','CapP')[i%3],V(*c)+V(0,.022,0),(.036,0,0),(0,.020,0),(0,0,.030),10,6),egg(b,'Gold',V(*c)+V(0,.040,0),(.008,0,0),(0,.005,0),(0,0,.008),6,4))),.15,.28),.48,.17,.13,.36);sofa(b,(tx+.02,0,tz+.02),.155,'CapM',-1.25);F.rect(tx+.02,tz+.02,.14,.22);lathe(b,('Wood',),(tx-.26,0,tz+.06),[(0,.05),(.015,.045),(.02,.015),(.09,.015),(.095,.070),(.11,.070),(.11,0)],16);fruitb(b,(tx-.26,.11,tz+.06));F.rect(tx-.26,tz+.06,.08,.08);F.put(lambda b:([cyl(b,'Wood',(g*.05,0,.06),(g*.05,.12,.10),.010,6) for g in(-1,1)],mirror(b,(0,.27,.13),.205,(0,.14,1))),-far(r)*1.2,.14,.20,.48,both=True)
    wins(F,'decor',1,(far(r),))
    if l>2:   # a small garden with things for outside
        x,z=-tx,tz;lathe(b,('Moss',),(x,0,z),[(0,.235),(.012,.228),(.012,0)],30);R['light'](b,x-.10,z-.08);TOPS2(b,V(x+.05,.012,z+.02));[ST.seeds[i](b,(x+C(a)*.185,.010,z+S(a)*.185),1.2) for i,a in enumerate((.1,1.1,2.1,3.4,5.2))];F.rect(x,z,.22,.22);garland(b,r,min(.75,([*r.corners,9][0] if r.kind!='bays' else 2*r.bay-r.bend)-.10),('Glow','CapD','Glow','CapF'),.18);F.put(lambda b:chest2(b,0,0,.95),far(r)*1.2,.11,.22,.20,0,.16,both=True)
    return b,[(0,zc-.32,0,IDS[0],'Lashes')]
def TOPS2(b,c):   # a statue for the garden
    B=importlib.import_module('build_'+realm);dict(greek=lambda:B.owl(b,c,.62),china=lambda:B.lion(b,c,1.5),jungle=lambda:B.idol(b,c+V(0,.11,0),.72),desert=lambda:B.cat(b,c,.50),viking=lambda:B.helm(b,c+V(0,.02,0),.42),pirate=lambda:B.chest(b,c,.95),volcano=lambda:B.cart(b,c,.70,a=.3),sky=lambda:(B.isle(b,c+V(0,.13,0),.085),B.windmill(b,c[0],c[1]+.23,c[2]+.02,.10),cyl(b,'Wood',c+V(0,.13,0),c+V(0,.23,0),.012,8)),sea=lambda:B.seahorse(b,c,.42))[realm]()
MAKE=dict(fish=rfish,butcher=rbutcher,bakery=rbakery,port=rport,garden=rgarden,decor=rdecor)
SK=re.search(r"people\([^#]*?'(#\w+)','(#\w+)'",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'rooms_{realm}.py')).read()).groups()
def publish(only=None):
    f0=f'beans/shoprooms-{realm}.json';old={q['id']:q for q in json.load(open(f0))} if os.path.exists(f0) else {};o=[]
    for k in KINDS:
        if only and k not in only and k in old:o.append(old[k]);continue
        M=[]
        for l in(1,2,3):bean.LIMIT=10**6;b,who=MAKE[k](l);slim(b,60000);M.append(b.save());print(realm,'room',k,l,M[-1]['t'],[s for s in M[-1]['slots'] if s not in N],flush=True)
        cm,cc=crew([(realm,f,'Bald' if f!='starter' else 'Quiff',face,SK[0],SK[1],x,0,z,t,.31) for x,z,t,f,face in who])
        if k=='port':cm,cc=with_ships(cm,cc,realm)
        S0={s for m in M for s in m['slots']};o.append(dict(id=k,name=NAMES[k],build=1,room=1,size=2,colors={a:v for a,v in N.items() if a in S0},meshes=M,crew=[cm]*3,crewc=[cc]*3,plan=dict(REC)))
    json.dump(o,open(f0,'w'))
if __name__=='__main__':publish(sys.argv[2:])
