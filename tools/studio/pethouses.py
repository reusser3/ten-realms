"""The pet house of every realm, at three levels: python3 pethouses.py [realm ...] -> beans/build-pet-<realm>.json
Made with the same pieces as the other buildings: the door side points to +z, the ground is y=0, everything fits a circle of .70.
A grown pet is drawn at .1875 of its size, like the people. PETS says where it stands at every level: x, y, z, turn."""
import sys,importlib
from build import *
from wear import disc as plate
from plants import leafy,rock
M=lambda r:importlib.import_module('build_'+r)
HAY=dict(Hay='#dcb95e',Hay2='#c49a42',Paw='#f7ead0',Board='#7a5234',Berry='#c8372f',Bed='#c8412c',Bed2='#f3dfae')
def paw(b,c,n=(0,0,1),s=1,sl='Paw'):   # the mark of every pet house
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);x=x/np.linalg.norm(x) if np.linalg.norm(x)>.1 else V(1,0,0);y=np.cross(n,x);b.ball(c-y*.012*s,(.026*s,.021*s,.007*s),sl,n,m=14);[b.ball(c+x*u*s+y*v*s,(.0105*s,.0125*s,.006*s),sl,n,m=9) for u,v in((-.031,.012),(-.012,.028),(.012,.028),(.031,.012))]
def sign(b,x,z,h=.17,s=1,w='Wood',bd='Board',y=0):post(b,(x,y,z),h,.012*s,w);block(b,(x,y+h-.005,z+.014),(.060*s,.046*s,.010),bd,7);paw(b,(x,y+h-.007,z+.026),(0,0,1),1.05*s)
def bowl(b,c,s=1,sl='Stone',food=('Berry',),n=7):c=V(*c);turn(b,sl,c,[(0,.040*s),(.012*s,.050*s),(.040*s,.062*s),(.046*s,.058*s)],.0064);[b.ball(c+V(C(i*2.4)*.034*np.sqrt(i/n)*1.2*s,.046*s+.006*(i%2),S(i*2.4)*.034*np.sqrt(i/n)*1.2*s),(.018*s,)*3,food[i%len(food)],m=8) for i in range(n)]
def nest(b,c,R,h=.06,sl=('Hay','Hay2'),seed=1,egg=None):   # a ring of straw with a soft middle
    c=V(*c);q=np.random.RandomState(seed);A=np.linspace(0,2*np.pi,25);rod(b,sl[0],[c+V(C(a)*R,h*.45,S(a)*R) for a in A],h*.50,.0088,None,.24);b.ball(c+V(0,h*.10,0),(R*.98,h*.34,R*.98),sl[1],m=22)
    for i in range(44):a=q.rand()*6.28;e=a+.35+.4*q.rand();r0,r1=R*(.86+.32*q.rand()),R*(.86+.32*q.rand());cyl(b,sl[i%2],c+V(C(a)*r0,h*(.25+.8*q.rand()),S(a)*r0),c+V(C(e)*r1,h*(.25+.95*q.rand()),S(e)*r1),.0068,5)
def hay(b,c,r):c=V(*c);b.add(lambda p:ell(p,c,(r,r*.72,r*.9))+.006*S(p[...,0]*95)*S(p[...,1]*70+p[...,2]*80),c-V(r,r*.2,r)-.02,c+V(r,r*.75,r)+.02,'Hay',.0092,None,.24)
def cushion(b,c,rx,rz,h=.05,sl='Bed',s2='Bed2'):c=V(*c);b.add(lambda p:boxy(p,c+V(0,h/2,0),(rx,h/2,rz),4),c-V(rx,.01,rz)-.02,c+V(rx,h,rz)+.02,sl,.0084,None,.24);[b.ball(c+V(a*rx*.86,h*.5,e*rz*.86),(.020,.022,.020),s2,m=9) for a in(-1,1) for e in(-1,1)];b.ball(c+V(0,h*.98,0),(rx*.55,.006,rz*.55),s2,m=20)
def arch2(u,v,w,h):return np.where(v>h-w/2,np.hypot(u,v-(h-w/2)),abs(u))-w/2
def tub(b,slot,c,prof,ow,oh,t=.036,g=.0098,tex=None,frame='Trim',keep=.26,fr=.017):   # a round hollow wall from its outline, with a big round-topped opening at the front
    c=V(*c);H0,R0=np.array(prof,float).T;m=R0.max()+.03;r=lambda y:np.interp(y,H0,R0)
    def f(p):x,y,z=p[...,0]-c[0],p[...,1]-c[1],p[...,2]-c[2];q=np.hypot(x,z);k=r(y);o=np.maximum((q-k-(tex(x,y,z) if tex else 0))*.85,np.maximum(H0[0]-y,y-H0[-1]));i=np.maximum((q-k+t)*.85,y-H0[-1]+t);a=np.maximum(arch2(x,y,ow,oh),-z);return np.maximum(np.maximum(o,-i),-a)
    b.add(f,c+V(-m,H0[0]-.012,-m),c+V(m,H0[-1]+.012,m),slot,g,None,keep)
    if frame:P=[(-ow/2,.0),(-ow/2,oh*.3),(-ow/2,oh-ow/2)]+[(-ow/2*C(a),oh-ow/2+ow/2*S(a)) for a in np.linspace(.2,np.pi-.2,11)]+[(ow/2,oh-ow/2),(ow/2,oh*.3),(ow/2,0)];rod(b,frame,[c+V(x,y,np.sqrt(max(r(y)**2-x*x,0))) for x,y in P],fr,.0068)
def hutch(b,slot,c,w,d,h,ow,oh,t=.034,tex=None,frame='Trim',g=.0100,fr=.018,batter=0):   # the same, but square
    c=V(*c)
    def f(p):x,y,z=p[...,0]-c[0],p[...,1]-c[1],p[...,2]-c[2];k=y*batter+(tex(x,y,z) if tex else 0);o=np.maximum(np.maximum(abs(x)-w+k,abs(z)-d+k),abs(y-h/2)-h/2);i=np.maximum(np.maximum(abs(x)-w+t+k,abs(z)-d+t+k),y-h+t);return np.maximum(np.maximum(o,-i),-np.maximum(arch2(x,y,ow,oh),-z))*.95
    b.add(f,c-V(w,.01,d)-.02,c+V(w,h,d)+.02,slot,g,None,.5)
    if frame:P=[(-ow/2,.0),(-ow/2,oh-ow/2)]+[(-ow/2*C(a),oh-ow/2+ow/2*S(a)) for a in np.linspace(.2,np.pi-.2,11)]+[(ow/2,oh-ow/2),(ow/2,0)];rod(b,frame,[c+V(x,y,d-y*batter+.004) for x,y in P],fr,.0070)
def canopy(b,x,z,w,d,y,c1,c2,front=.06):from build_mushroom import awning;q=Bag();awning(q,x,z,w,d,y,c1,c2,front);q.F.pop(len(q.L)-1,None);q.L.pop();q.F.pop(len(q.L)-1,None);q.L.pop();join(b,q)
def ladder(b,a,c,w=.040,n=6,sl='Wood'):a,c=V(*a),V(*c);x=V(1,0,0) if abs((c-a)[0])<.1 else V(0,0,1);[cyl(b,sl,a+x*s*w,c+x*s*w,.0085,7) for s in(-1,1)];[cyl(b,sl,a+(c-a)*(i+.6)/n-x*w,a+(c-a)*(i+.6)/n+x*w,.0066,6) for i in range(n)]
def fence2(b,P,h=.10,sl='Wood'):
    for a,c in zip(P[:-1],P[1:]):a,c=V(*a),V(*c);n=max(1,int(np.linalg.norm(c-a)/.10));[cyl(b,sl,a+(c-a)*i/n-V(0,.01,0),a+(c-a)*i/n+V(0,h,0),.011,7) for i in range(n+1)];[cyl(b,sl,a+V(0,h*k,0),c+V(0,h*k,0),.0070,6) for k in(.42,.82)]
def arcp(R,a0,a1,n,y=0):return [(C(a)*R,y,S(a)*R) for a in np.linspace(a0,a1,n)]
# ---------- Mushroom forest: a snail in a hollow mushroom, then a garden, then a house with a snail shell on top
def cabbage(b,x,z,s=1):[b.ball((x+C(a)*.026*s,.022*s,z+S(a)*.026*s),(.030*s,.024*s,.030*s),('Leaf','Moss')[i%2],(C(a),.8,S(a)),m=11) for i,a in enumerate(np.arange(5)*1.257)];b.ball((x,.036*s,z),(.026*s,.024*s,.026*s),'Leaf2',m=11)
def spiral(b,c,R,sl='Cap2',s2='Spots',turns=2.35,n=70):   # a big snail shell that faces the front
    c=V(*c);T=np.linspace(0,1,n);A=-.9+T*turns*2*np.pi;Rr=R*(1-T)**.92*.66;w=R*.43*(1-T)**.80+.006;P=[c+V(C(a)*r,S(a)*r,.50*R*t) for a,r,t in zip(A,Rr,T)];rod(b,sl,P,list(w),.0096,None,.22)
    for k in np.linspace(.03,.80,13):
        i=int(k*n);a=A[i];d=V(*P[min(i+1,n-1)])-V(*P[i]);d/=np.linalg.norm(d);u=V(0,0,1);v=np.cross(d,u);cy=V(*P[i]);r=w[i]*1.015;rod(b,s2,[cy+(u*C(q)+v*S(q))*r for q in np.linspace(-1.75,1.75,11)],max(.0045,r*.075),.0066)
def mushroom(l):
    m=M('mushroom');b=Bag();r=[.265,.290,.300][l-1];h=[.36,.40,.40][l-1]
    tub(b,'Stem',(0,0,-.10),[(-.02,r*1.16),(h*.12,r*1.10),(h*.45,r),(h*.85,r*.94),(h,r*.97)],.30,.30,.034,tex=lambda x,y,z:.0035*S(np.arctan2(z,x)*9));plat(b,'Moss',(0,0,-.10),r*.98,.018);b.ball((0,.018,-.08),(.19,.030,.17),'Leaf',m=20)
    mcap(b,(0,h+.01,-.10),[.42,.46,.50][l-1],[.25,.27,.24][l-1],['Cap3','Cap4','Cap'][l-1],'Spots','Gills',11,[4,9,6][l-1],.16);m.roots(b,r*.98,8,.9,.75);sign(b,-.40,.30,.17);bowl(b,(.36,0,.26),1.,'Wood',('Leaf','Cap2','Leaf2'));m.glows(b,[(-.44,-.02,1.,'Teal'),(-.50,.07,.7,'Violet'),(.46,.02,.8,'Teal')]);pebbles(b,[(.02,.30,.05),(-.04,.41,.045),(.03,.52,.04)])
    if l==1:[cabbage(b,x,z,s) for x,z,s in((-.27,.42,1.1),(.22,.47,.9))]
    if l>1:   # a vegetable garden, a pond and a side mushroom
        turn(b,'Stem',(-.44,0,-.20),[(-.02,.125),(.05,.112),(.20,.092),(.27,.10)],.0076,.003);mcap(b,(-.44,.28,-.20),.20,.14,'Cap2','Spots','Gills',7,6,.16);pane(b,(-.44,.155,-.10),(0,0,1),.034);[cabbage(b,.30+.11*(i%2),.40+.10*(i//2)-.02*(i%2),1.) for i in range(4)];fence2(b,[(.22,0,.58),(.50,0,.42),(.53,0,.26)],.075);b.ball((-.30,.004,.50),(.13,.010,.10),'Pond',m=20);[b.ball((x,.014,z),(.032,.005,.032),'Leaf',m=11) for x,z in((-.34,.52),(-.25,.47))];m.lamp(b,(.215,.29,.155),.75,.03)
    if l>2:   # the shell on top is a second floor
        y=h+.42;spiral(b,(.0,y,-.10),.36);[pane(b,(x,yy,zz),(0,.05,1),s) for x,yy,zz,s in((.235,y-.03,.058,.044),(-.03,y+.235,.045,.034),(-.215,y+.055,.050,.030))];turn(b,'Stem',(.17,y+.17,-.14),[(0,.052),(.13,.040),(.15,.046)],.0070);mcap(b,(.17,y+.325,-.14),.095,.070,'Cap3','Spots','Gills',5,3,.2);turn(b,'Stem',(.46,0,-.24),[(-.02,.110),(.05,.10),(.26,.08),(.33,.09)],.0076,.003);mcap(b,(.46,.34,-.24),.18,.13,'Cap3','Spots','Gills',7,2,.16);pane(b,(.46,.20,-.155),(0,0,1),.030);[gem(b,sl,(x,-.01,z),(x+dx,hh,z+.01),.026) for sl,x,z,dx,hh in(('Violet',-.56,.20,-.03,.13),('Teal',-.52,.25,.02,.09))];lights(b,(-.42,.36,-.05),(-.17,.36,.17),('Teal','Glow','Violet'),.05,4);lights(b,(.44,.40,-.08),(.17,.36,.17),('Teal','Glow','Violet'),.05,4)
    return b
# ---------- Greek and Roman: a griffin nest between columns, a small temple, a round temple with golden wings
def wings(b,c,s=1,sl='Gold'):   # two golden wings spread to the sides
    c=V(*c)
    for e in(-1,1):[fin(b,(sl,'Laurel2')[0],c+V(e*(.02+.012*i),.012*i,0)*s,c+V(e*(.30-.028*i),.215-.052*i,-.02)*s,.036*s,.011*s,(0,.0,1),.62,g=.0064) for i in range(6)];b.ball(c+V(e*.035,.03,0)*s,(.045*s,.050*s,.022*s),sl,m=14)
def greek(l):
    g=M('greek');b=Bag()
    if l==1:
        lathe(b,('Marble2',),(0,0,0),[(-.02,.50),(.034,.50),(.034,0)],40);lathe(b,('Marble',),(0,.034,0),[(0,.44),(.036,.44),(.036,0)],40);nest(b,(0,.070,.02),.21,.075);[column(b,'Marble',x,.07,y,-.27,.030,'Marble') for x,y in((-.30,.44),(-.10,.44),(.10,.44),(.30,.30))];block(b,(-.10,.468,-.27),(.245,.028,.045),'Marble',12);[b.ball((-.30+.10*i,.468,-.222),(.018,.018,.006),'Trim',m=10) for i in range(5)];block(b,(.42,.035,-.36),(.05,.032,.06),'Marble2',7);sign(b,-.42,.30,.18,1,'Marble2','Trim',.03);bowl(b,(.38,.034,.24),1.,'Clay',('Fish','Fish2'),6);g.amph(b,(-.55,0,.05),.8);pebbles(b,[(0,.57,.05)])
    elif l==2:
        y=g.steps(b,(0,0,-.06),.40,.34,3,.034,.045);[column(b,'Marble',s*.34,y,y+.40,z,.032,'Marble') for s in(-1,1) for z in(-.36,-.06,.22)];[column(b,'Marble',s*.12,y,y+.40,-.36,.030,'Marble') for s in(-1,1)];g.beam(b,(0,y+.43,-.07),.40,.35);g.gable(b,(0,y+.46,-.07),.44,.37,.18);nest(b,(0,y,-.08),.22,.080);paw(b,(0,y+.525,.305),(0,0,1),1.7,'Gold');[g.brazier(b,s*.47,.36,.20) for s in(-1,1)];bowl(b,(.24,y,.17),.9,'Clay',('Fish','Fish2'),6);sign(b,-.30,.48,.17,1,'Marble2','Trim');g.amph(b,(.56,0,.12),.9);g.amph(b,(.60,0,.24),.65);pebbles(b,[(.02,.53,.05),(-.02,.63,.04)])
    else:
        [lathe(b,(('Marble2','Marble')[i%2],),(0,.034*i,-.08),[(-.02,.58-.05*i),(.036,.58-.05*i),(.036,0)],44) for i in range(4)];y=.138;R=.375
        for i in range(11):a=np.pi/2+.62+i*(2*np.pi-1.24)/10;column(b,'Marble',C(a)*R,y,y+.42,-.08+S(a)*R,.030,'Marble')
        turn(b,'Marble',(0,y+.42,-.08),[(0,.40),(.035,.40),(.040,.425),(.075,.425)],.0104);[b.ball((C(a)*.418,y+.475,-.08+S(a)*.418),(.018,.018,.018),'Trim',m=8) for a in np.arange(20)*.314+.1]
        b.add(lambda p:np.maximum(np.maximum(ell(p,(0,y+.49,-.08),(.40,.30,.40)),-ell(p,(0,y+.49,-.08),(.36,.26,.36))),y+.49-p[...,1]),(-.42,y+.47,-.50),(.42,y+.82,.34),'Roof',.0118,None,.22);[rod(b,'Roof2',[V(S(a)*C(t)*.402,y+.49+S(t)*.302,-.08+C(a)*C(t)*.402) for t in np.linspace(0,1.38,7)],.009,.0072) for a in np.arange(14)*.4488];[b.ball((0,y+.79+q,-.08),(r,r*.9,r),'Gold',m=14) for q,r in((0,.052),(.052,.030),(.088,.015))]
        wings(b,(0,y+.50,.315),1.15);plate(b,'Gold',(0,y+.545,.345),(0,.0,1),.060,.012);paw(b,(0,y+.545,.360),(0,0,1),1.15,'Trim');nest(b,(0,y,-.10),.23,.085);[g.brazier(b,s*.40,.42,.22,.03) for s in(-1,1)];[banner2(b,(s*.262,y+.40,.215),.085,.19,'Cloth',lambda u,v:np.hypot(u,v)-.018,(s*.5,0,1)) for s in(-1,1)]
        turn(b,'Marble2',(.56,0,-.36),[(0,.075),(.03,.062),(.34,.052),(.37,.085),(.40,.085)],.0076);nest(b,(.56,.40,-.36),.075,.036,seed=4);bowl(b,(.27,.034*4,.19),.9,'Gold',('Fish','Fish2'),6);sign(b,-.36,.56,.17,1,'Marble2','Trim');pebbles(b,[(0,.58,.05)])
    return b
# ---------- Chinese temple: a moon gate by a pond, a pavilion, a pagoda for a dragon
def lotus(b,c,s=1):c=V(*c);b.ball(c,(.040*s,.005,.040*s),'Leaf',m=12);[fin(b,('Pink','Pink2')[i%2],c+V(0,.004,0),c+V(C(a)*.026,.030,S(a)*.026)*s,.011*s,.005,(C(a),-.6,S(a)),.55,g=.0050) for i,a in enumerate(np.arange(7)*.8976)]
def moongate(b,z,R=.225,y=0,w=.34):   # a white wall with a round opening and a little roof
    H=R*2+.075;b.add(lambda p:np.maximum(np.maximum(np.maximum(abs(p[...,0])-w,abs(p[...,2]-z)-.026),abs(p[...,1]-y-H/2)-H/2),R-np.hypot(p[...,0],p[...,1]-y-R-.012)),(-w-.02,y-.01,z-.05),(w+.02,y+H+.02,z+.05),'Wall',.0088,None,.26);[rod(b,'Red',[V(C(a)*R,y+R+.012+S(a)*R,z+s*.024) for a in np.linspace(0,2*np.pi,33)],.014,.0066) for s in(1,)];M('china').eaves(b,(0,y+H-.004,z),w+.07,.115,.085,.045)
def china(l):
    c=M('china');b=Bag();lam=lambda q,s:paper(b,q,s)
    if l==1:
        block(b,(0,.014,-.04),(.44,.016,.36),'Stone2',14);moongate(b,-.30,.215,.028);cushion(b,(0,.028,-.02),.20,.165,.05);b.ball((.40,.006,.38),(.17,.010,.12),'Pond',m=22);lotus(b,(.36,.018,.40),1.1);lotus(b,(.47,.018,.34),.8);[b.ball((.40+C(a)*.17,.012,.38+S(a)*.125),(.030,.020,.026),'Stone',m=9) for a in np.arange(11)*.571];sign(b,-.42,.36,.17,1,'Red','Red2');bowl(b,(-.24,.028,.24),.95,'Porc',('Fish','Gold'),6);[lam((s*.33,.40,-.205),.62) for s in(-1,1)]
    elif l==2:
        y=c.base2(b,.42,.36,1,.055);[c.pil(b,s*.35,y,.45,z,.022) for s in(-1,1) for z in(-.30,.28)];[c.pil(b,s*.13,y,.45,-.30,.018) for s in(-1,1)];block(b,(0,y+.435,-.01),(.375,.018,.315),'Red',12);c.eaves(b,(0,y+.445,-.01),.49,.43,.24,.085);c.finial(b,(0,y+.665,-.01),1.0);c.fence(b,[(-.35,y,.26),(-.35,y,-.28),(.35,y,-.28),(.35,y,.26)],.085);cushion(b,(0,y,-.02),.22,.19,.055);[lam((s*.33,y+.38,.34),.72) for s in(-1,1)];c.plaque(b,(0,y+.425,.325),1.1);paw(b,(0,y+.425,.342),(0,0,1),.85,'Gold')
        turn(b,'Gold',(-.52,0,.38),[(0,.045),(.03,.030),(.09,.028),(.12,.046)],.0062);b.ball((-.52,.162,.38),(.050,)*3,'Pearl',m=18);b.ball((.50,.006,.42),(.15,.010,.11),'Pond',m=20);lotus(b,(.47,.018,.44),1.0);lotus(b,(.56,.018,.39),.7);[b.ball((.50+C(a)*.155,.012,.42+S(a)*.115),(.028,.020,.024),'Stone',m=9) for a in np.arange(10)*.628];bowl(b,(.22,y,.23),.85,'Porc',('Fish','Gold'),6);sign(b,-.36,.52,.16,1,'Red','Red2')
    else:
        y=c.base2(b,.44,.40,2,.045);[c.pil(b,s*.37,y,.45,z,.023) for s in(-1,1) for z in(-.34,-.02,.30)];[c.pil(b,s*.14,y,.45,-.34,.018) for s in(-1,1)];block(b,(0,y+.435,-.02),(.395,.018,.345),'Red',12);c.eaves(b,(0,y+.445,-.02),.52,.47,.17,.090);c.floor1(b,0,y+.56,-.02,.23,.21,.17,False,4);c.eaves(b,(0,y+.72,-.02),.37,.35,.15,.070);c.floor1(b,0,y+.825,-.02,.13,.12,.11,False,3);c.eaves(b,(0,y+.93,-.02),.24,.23,.17,.060);c.finial(b,(0,y+1.09,-.02),1.2)
        cushion(b,(0,y,-.03),.24,.20,.06);[rod(b,'Gold',[V(C(a)*.20,y+.215+S(a)*.20,.310) for a in np.linspace(-.95,np.pi+.95,27)],.013,.0064)];[lam((s*.47,y+.38,.38),.72) for s in(-1,1)];[lam((s*.30,y+.69,.27),.5) for s in(-1,1)];paw(b,(0,y+.435,.335),(0,0,1),.9,'Gold')
        for s in(-1,1):turn(b,'Stone2',(s*.52,0,.46),[(0,.062),(.03,.050),(.10,.048),(.13,.062)],.0066);b.ball((s*.52,.175,.46),(.052,)*3,'Pearl',m=18);rod(b,'Gold',smooth([V(s*.52+C(a)*.062,.135+.028*a,.46+S(a)*.062) for a in np.linspace(0,3.2,9)],18),list(np.linspace(.006,.016,18)),.0062)
        bowl(b,(.24,y,.24),.85,'Porc',('Fish','Gold'),6);sign(b,-.30,.60,.16,1,'Red','Red2')
    return b
# ---------- Jungle: a toucan in a hollow stump, a hut on poles, a great tree with two huts
def bough(b,P,r,sl='Bark'):rod(b,sl,smooth(P,13),list(np.linspace(r,r*.55,13)),.0088)
def openhut(b,c,r,h=.24,rh=.18):   # four bamboo poles with a straw roof
    c=V(*c);[cyl(b,'Bamboo',c+V(C(a)*r,0,S(a)*r),c+V(C(a)*r,h+.03,S(a)*r),.012,7) for a in np.arange(5)*1.2566+.94*1+.0 if abs(C(a))>.25 or S(a)<0];M('jungle').thatchr(b,tuple(c+V(0,h,0)),r*1.42,r*1.42,rh,2)
def deckr(b,c,r,sl='Bamboo'):c=V(*c);b.add(lambda p:np.maximum(np.hypot(p[...,0]-c[0],p[...,2]-c[2])-r,abs(p[...,1]-c[1])-.014)+.003*np.clip(1-abs(S((p[...,0])*np.pi/.042))*5,0,1),c-V(r,.02,r)-.02,c+V(r,.02,r)+.02,sl,.0086,None,.26);rod(b,'Bamboo2',[c+V(C(a)*r,0,S(a)*r) for a in np.linspace(0,2*np.pi,27)],.014,.0064)
def perch(b,x,z,h,y=0):cyl(b,'Bamboo2',(x,y-.02,z),(x,y+h,z),.012,7);cyl(b,'Bamboo2',(x-.085,y+h,z),(x+.085,y+h,z),.011,7);[b.ball((x+s*.088,y+h,z),(.015,)*3,'Pine',m=8) for s in(-1,1)]
def fruits(b,c,s=1):c=V(*c);bowl(b,c,s,'Trim',('Fruit','Pine','Red','Petal'),8)
def jungle(l):
    j=M('jungle');b=Bag()
    if l==1:
        tub(b,'Bark',(0,0,-.10),[(-.02,.30),(.05,.255),(.24,.225),(.48,.24)],.30,.40,.040,tex=lambda x,y,z:.007*S(np.arctan2(z,x)*13+y*5));[rod(b,'Bark',smooth([V(C(a)*.22,.09,-.10+S(a)*.22),V(C(a)*.33,.04,-.10+S(a)*.33),V(C(a)*.42,.0,-.10+S(a)*.42)],6),list(np.linspace(.050,.014,6)),.0076) for a in(-.3,-1.2,-2.0,-2.9,3.6)];nest(b,(0,.005,-.06),.165,.055)
        from plants import blade
        [blade(b,('Leaf','Leaf2')[i%2],[V(0,.52,-.10),V(C(a)*.18,.59,-.10+S(a)*.18),V(C(a)*.35,.54,-.10+S(a)*.35),V(C(a)*.45,.45,-.10+S(a)*.45)],.115,(0,1,0),.18,.85) for i,a in enumerate(np.arange(9)*.698+.35)];b.ball((0,.54,-.10),(.045,.03,.045),'Petal',m=12)
        perch(b,.40,.22,.22);fruits(b,(.32,0,.40),1.);sign(b,-.36,.34,.17,1,'Bamboo2','Trim');j.leafs(b,(-.44,0,.0),1.1);j.leafs(b,(.42,0,-.25),1.);pebbles(b,[(0,.36,.05),(-.03,.48,.045)])
    elif l==2:
        [cyl(b,'Bamboo',(C(a)*.27,-.02,-.08+S(a)*.27),(C(a)*.27,.24,-.08+S(a)*.27),.020,8) for a in np.arange(6)*1.047+.52];[cyl(b,'Bamboo2',(C(a)*.27,.03,-.08+S(a)*.27),(C(a+1.047)*.27,.21,-.08+S(a+1.047)*.27),.009,6) for a in np.arange(6)*1.047+.52];deckr(b,(0,.245,-.08),.35);openhut(b,(0,.26,-.10),.285,.385,.25);nest(b,(0,.262,-.08),.175,.055);ladder(b,(-.10,0,.42),(-.10,.245,.27),.045,6,'Bamboo2');perch(b,.42,.20,.40);fruits(b,(.20,.26,.13),.8);sign(b,-.40,.36,.17,1,'Bamboo2','Trim');[j.leafs(b,q,s) for q,s in(((-.46,0,-.05),1.1),((.46,0,-.22),1.1),((.0,0,-.48),1.))];j.vine2(b,[(.27,.60,.02),(.32,.42,.05),(.30,.22,.08)]);[b.ball((x,.05,z),(.040,.045,.040),('Fruit','Pine')[i%2],m=11) for i,(x,z) in enumerate(((.42,.38),(.34,.45),(.47,.47)))];lights(b,(-.30,.625,.12),(.30,.625,.12),('Petal','Glow','Pine'),.05,5)
    else:
        turn(b,'Bark',(0,0,-.16),[(-.02,.21),(.06,.165),(.25,.125),(.60,.115),(.80,.13)],.0100,.008,.24,9);[rod(b,'Bark',smooth([V(C(a)*.13,.12,-.16+S(a)*.13),V(C(a)*.27,.05,-.16+S(a)*.27),V(C(a)*.40,.0,-.16+S(a)*.40)],6),list(np.linspace(.058,.015,6)),.0080) for a in np.arange(7)*.8976+.2];bough(b,[(0,.70,-.16),(-.18,.84,-.18),(-.30,.92,-.16)],.070);bough(b,[(0,.72,-.16),(.16,.86,-.20),(.30,.98,-.16)],.070);leafy(b,'Leaf',[(0,1.02,-.18,.21),(-.27,.96,-.18,.17),(.28,1.02,-.16,.17),(.05,1.06,-.36,.16),(-.12,1.13,-.12,.15),(.14,1.14,-.10,.13)],.04,.0140,.16);leafy(b,'Leaf2',[(-.36,1.03,-.10,.09),(.20,1.17,-.05,.09),(.38,1.08,-.08,.08),(-.02,1.21,-.16,.08)],.03,.0120,.18)
        [b.ball((x,y,z),(.030,.034,.030),('Fruit','Petal','Pine')[i%3],m=10) for i,(x,y,z) in enumerate(((-.30,.90,.0),(-.14,1.02,.05),(.08,1.00,.05),(.28,.94,.02),(.38,1.06,.02),(-.40,.95,-.06)))]
        deckr(b,(-.22,.26,.13),.30);[cyl(b,'Bamboo',(-.22+C(a)*.24,-.02,.13+S(a)*.24),(-.22+C(a)*.24,.26,.13+S(a)*.24),.017,8) for a in(.6,1.57,2.55,3.6)];openhut(b,(-.22,.275,.12),.245,.365,.20);nest(b,(-.22,.277,.13),.16,.052);deckr(b,(.33,.50,-.02),.185);[bough(b,[(.06,.30,-.12),(.20,.38,-.08),(.33,.49,-.02)],.040)];openhut(b,(.33,.515,-.02),.15,.20,.155);nest(b,(.33,.515,-.02),.095,.040,seed=5)
        M('sky').bridge(b,(-.01,.275,.03),(.20,.505,-.02),.036,.02);ladder(b,(-.22,0,.56),(-.22,.26,.42),.045,6,'Bamboo2');perch(b,.36,.36,.24);fruits(b,(.20,0,.44),1.05);sign(b,-.50,.42,.16,1,'Bamboo2','Trim');[cyl(b,'Rope',(.40+q*.045,.49,.10),(.40+q*.045,.29,.12),.004,5) for q in(-1,1)];cyl(b,'Bamboo2',(.34,.29,.12),(.46,.29,.12),.010,7);j.leafs(b,(.46,0,-.30),1.2);j.leafs(b,(-.50,0,-.20),1.1);j.vine2(b,[(.10,.72,-.06),(.13,.56,-.03),(.11,.38,-.02)],7)
    return b
# ---------- Desert: warm sand under a cloth, a clay dome, a palace with a sand bath
def sandpit(b,c,r,rim='Stone'):c=V(*c);b.ball(c+V(0,.010,0),(r,.026,r),'Sand2',m=26);n=int(r*44);[b.ball(c+V(C(a)*r*1.02,.016,S(a)*r*1.02),(.034,.026,.030),(rim,'Stone2')[i%2] if rim=='Stone' else rim,(C(a),0,S(a)),m=9) for i,a in enumerate(np.arange(n)*2*np.pi/n)]
def desert(l):
    d=M('desert');from ships_desert import pot;b=Bag()
    if l==1:
        sandpit(b,(0,0,-.04),.34);canopy(b,0,-.08,.62,.50,.40,'Cloth','Cloth2',.05);d.rugb(b,(0,.034,-.05),.20,.17,(0,1,0));[rock(b,q,r,'Stone2',i+2) for i,(q,r) in enumerate((((-.46,.03,-.30),.10),((.47,.03,-.24),.08)))];[b.add(lambda p:sm(.012,cone(p,(x,0,z),(x,.17*s,z),.036*s,.032*s),cone(p,(x+.03*s,.08*s,z),(x+.075*s,.10*s,z),.018*s,.018*s),cone(p,(x+.075*s,.10*s,z),(x+.075*s,.15*s,z),.018*s,.015*s)),(x-.06,-.01,z-.05),(x+.12,.22,z+.05),'Cactus',.0070,None,.28) for x,z,s in((.48,.14,1.1),(-.54,.06,.8))];sign(b,-.40,.34,.17,1,'Wood','Trim');bowl(b,(.36,0,.36),1.,'Clay',('Beetle','Gem'),6);pebbles(b,[(0,.44,.05),(.03,.55,.04)])
    elif l==2:
        tub(b,'Wall',(0,0,-.10),[(-.02,.36),(.05,.345),(.24,.32),(.34,.315),(.36,.335),(.40,.335)],.31,.32,.040,frame='Trim',fr=.022);[slab(b,'Wall',(C(a)*.312-.022,.385,-.10+S(a)*.312-.022),(C(a)*.312+.022,.435,-.10+S(a)*.312+.022)) for a in np.arange(14)*.4488];d.dome(b,(0,.39,-.10),.265,.33);sandpit(b,(0,0,-.08),.27) if 0 else b.ball((0,.004,-.09),(.30,.022,.30),'Sand2',m=24);d.rugb(b,(0,.028,-.03),.13,.15,(0,1,0));[d.arch(b,(S(a)*.322,.215,-.10+C(a)*.322),.044,(S(a),0,C(a))) for a in(-1.05,1.05)];paw(b,(0,.365,.238),(0,.0,1),1.25,'Trim')
        canopy(b,.42,.20,.30,.30,.27,'Rug2','Cloth2',.045);bowl(b,(.42,0,.22),1.1,'Clay',('Beetle','Gem'),7);sandpit(b,(-.42,0,.32),.15);sign(b,-.30,.52,.17,1,'Wood','Trim');[pot(b,q,s,sl) if 0 else turn(b,sl,q,[(0,.030*s),(.05*s,.060*s),(.10*s,.055*s),(.14*s,.026*s),(.16*s,.036*s)],.0064) for q,s,sl in(((-.46,0,-.06),1.1,'Clay'),((-.54,0,.04),.8,'Trim'))];pebbles(b,[(.03,.34,.05),(-.02,.46,.045)])
    else:
        tub(b,'Wall',(0,0,-.12),[(-.02,.38),(.05,.365),(.26,.345),(.38,.34),(.40,.365),(.45,.365)],.33,.35,.042,frame='Gold',fr=.024);[slab(b,'Wall',(C(a)*.340-.023,.435,-.12+S(a)*.340-.023),(C(a)*.340+.023,.490,-.12+S(a)*.340+.023)) for a in np.arange(16)*.3927];turn(b,'Wall',(0,.44,-.12),[(0,.27),(.10,.262),(.12,.28)],.0092);[d.arch(b,(S(a)*.266,.505,-.12+C(a)*.266),.030,(S(a),0,C(a))) for a in(-1.1,-.55,0,.55,1.1)];d.dome(b,(0,.55,-.12),.275,.36);b.ball((0,.004,-.10),(.33,.022,.33),'Sand2',m=24);d.rugb(b,(0,.028,-.03),.15,.17,(0,1,0));[d.minaret(b,s*.44,-.14,.066,.62) for s in(-1,1)]
        plate(b,'Trim',(0,.42,.246),(0,0,1),.055,.012);paw(b,(0,.42,.262),(0,0,1),1.05,'Gold');[d.arch(b,(S(a)*.350,.215,-.12+C(a)*.350),.044,(S(a),0,C(a))) for a in(-.95,.95)];sandpit(b,(.40,0,.34),.185,'Gold');b.ball((.40,.045,.34),(.055,.030,.055),'Sand2',m=12)   # a sand bath with a golden rim
        canopy(b,-.42,.30,.32,.28,.28,'Cloth','Cloth2',.045);bowl(b,(-.42,0,.32),1.15,'Gold',('Beetle','Gem'),7);sign(b,-.17,.56,.17,1,'Wood','Trim');[turn(b,sl,q,[(0,.030*s),(.05*s,.060*s),(.10*s,.055*s),(.14*s,.026*s),(.16*s,.036*s)],.0064) for q,s,sl in(((-.60,0,.08),1.,'Clay'),((.60,0,.10),.9,'Trim'))];pebbles(b,[(.03,.34,.05),(-.0,.46,.045)])
    return b
# ---------- Viking: a shelter with hay, a barn, a great hall with tusks for a mammoth
def logwall(b,x0,x1,z,h,ax=0,seed=0,rh=0):
    n=max(3,int(abs(x1-x0)/.055))
    for i in range(n):q=x0+(x1-x0)*(i+.5)/n;t=h+rh*(1-abs((i+.5)/n*2-1));cyl(b,('Wall','Plank')[(i+seed)%3==1],(q,-.01,z) if not ax else (z,-.01,q),(q,t,z) if not ax else (z,t,q),abs(x1-x0)/n*.52,8)
def barn(b,z0,w,d,h,rh,sag,roof,r2,heads,s=1,over=.06):   # open at the front, so a mammoth can walk in
    v=M('viking');logwall(b,-w,w,z0-d,h,0,0,rh*.86);[logwall(b,z0-d,z0+d,e*w,h,1,2) for e in(-1,1)];t=v.ridge(b,(0,h,z0),w,d,rh,sag,roof,r2,over)
    for zz in(-1,1):
        e=t(zz*(d+over))
        for q in(-1,1):cyl(b,'Trim',V(q*(w+over-.045)*1.04,h-.03+sag*.35,z0+zz*(d+over+.012)),e+V(-q*.045*s,.055*s,zz*.012),.019,7)
        if heads and zz>0:v.drake(b,e+V(0,.02,.02),s,0)
    [cyl(b,'Trim',(q*w,-.01,z0+d+.01),(q*w,h+.02,z0+d+.01),.028,8) for q in(-1,1)];cyl(b,'Trim',(-w-.05,h-.005,z0+d+.02),(w+.05,h-.005,z0+d+.02),.022,8);v.tri(b,(0,h+.01,z0+d-.01),w*.80,rh*.72)
def snowcap(b,L):[b.ball((x,y,z),(rx,.022,rz),'Snow',m=14) for x,y,z,rx,rz in L]
def snowon(b,L,w,h,rh,sag,z0,d,over=.06):   # snow that lies flat on a bent roof: side, how far down, z, size
    for e,t,z,k in L:
        zz=z/(d+over);T=rh+sag*zz**2;f=lambda t,z:V(e*(w+over-.045*(z/(d+over))**2)*t,h+(rh+sag*(z/(d+over))**2)*(1-t)**1.15+(-.02+sag*.35*(z/(d+over))**2)*t,z0+z)
        A,B2=f(t+.12,z)-f(t-.12,z),f(t,z+.05)-f(t,z-.05);n=np.cross(A,B2);n/=np.linalg.norm(n);n=n if n[1]>0 else -n;b.ball(f(t,z)+n*.012,(.080*k,.115*k,.040),'Snow',n,m=18);b.ball(f(t+.20,z+.07)+n*.010,(.050*k,.055*k,.034),'Snow',n,m=13)
def tusks(b,z,w=.25,h=.42,s=1):
    for e in(-1,1):P=smooth([V(e*w,-.01,z),V(e*w*1.22,h*.38,z+.05),V(e*w*.98,h*.80,z+.04),V(e*w*.36,h*1.02,z+.02)],14);rod(b,'Bone',P,list(np.linspace(.040,.009,14)*s),.0074);[rod(b,'Gold',[V(*P[i])+V(C(a),0,S(a))*.040*s*(1-.05*i) for a in np.linspace(0,2*np.pi,11)],.008,.0056) for i in(1,2)]
def viking(l):
    v=M('viking');b=Bag();food=('Berry','Berry','Leaf')
    if l==1:
        [cyl(b,'Trim',(x,-.01,z),(x,h,z),.024,8) for x in(-.34,.34) for z,h in((-.34,.36),(.12,.46))];logwall(b,-.32,.32,-.34,.34);[cyl(b,('Wall','Plank')[i%3==1],(-.40+.80*(i+.5)/11,.355,-.44),(-.40+.80*(i+.5)/11,.485,.20),.037,8) for i in range(11)];snowcap(b,[(-.22,.425,-.24,.14,.10),(.12,.445,-.14,.16,.09),(.28,.47,.02,.10,.08),(-.28,.475,.08,.09,.07)]);hay(b,(0,.0,-.12),.25);hay(b,(-.47,0,-.10),.12);[cyl(b,'Hay2',(x,.10,z),(x+dx,.19,z+.03),.006,5) for x,z,dx in((-.10,-.10,.03),(.08,-.04,-.03),(.12,-.16,.04))];fence2(b,[(-.34,0,.14),(-.44,0,.34)],.13,'Trim');sign(b,.40,.32,.18,1,'Trim','Board');bowl(b,(-.26,0,.36),1.15,'Stone',food,8);v.barrels(b,(.48,0,-.10),1);pebbles(b,[(.02,.30,.05),(-.03,.43,.045)])
    elif l==2:
        barn(b,-.12,.29,.32,.36,.27,.07,'Shingle','Shingle2',False);hay(b,(0,0,-.20),.22);hay(b,(.46,0,-.12),.13);[v.shield(b,(s*.29,.33,.225),(0,0,1),.055,('Red','Blue')[s>0]) for s in(-1,1)];paw(b,(0,.455,.222),(0,0,1),1.5);bowl(b,(-.40,0,.28),1.25,'Stone',food,9);fence2(b,[(.31,0,.24),(.52,0,.32),(.54,0,.12)],.12,'Trim');v.fires(b,(.36,0,.44),1.);snowon(b,[(1,.45,.10,1.),(1,.35,-.24,.9),(-1,.45,-.05,1.)],.29,.36,.27,.07,-.12,.32);sign(b,-.30,.50,.17,1,'Trim','Board');logs(b,(-.48,0,-.06),3,.11,.032,(0,0,1));v.barrels(b,(.50,0,-.34),2);pebbles(b,[(.02,.30,.05),(-.02,.42,.045),(.03,.54,.04)])
    else:
        slab(b,'Stone2',(-.36,-.01,-.52),(.36,.030,.30));barn(b,-.12,.31,.36,.42,.33,.10,'Roof','Roof2',True,.80);hay(b,(0,.02,-.22),.25);tusks(b,.36,.255,.46,1.15);[v.shield(b,(s*.31,.38,.268),(0,0,1),.060,('Red','Blue')[s>0]) for s in(-1,1)];paw(b,(0,.555,.262),(0,0,1),1.9,'Gold')
        v.ridge(b,(-.44,.20,-.16),.13,.20,.15,.04,'Shingle','Shingle2',.035,5);logwall(b,-.56,-.32,.04,.20,0,1,.12);logwall(b,-.36,.04,-.57,.20,1,1);pane(b,(-.44,.20,.075),(0,0,1),.034);[v.fires(b,(s*.45,0,.44),1.15) for s in(-1,1)];hay(b,(.48,0,-.02),.13);hay(b,(.46,0,-.22),.15);bowl(b,(-.28,.0,.46),1.25,'Iron',food,9);snowon(b,[(1,.45,.12,1.1),(1,.35,-.24,1.),(-1,.45,.0,1.)],.31,.42,.33,.10,-.12,.36);banner2(b,(.368,.36,-.06),.11,.17,'Cloth',None,(1,0,0));v.rstone(b,(.58,0,.18),.060,.26,3,2,.8);sign(b,.24,.56,.17,1,'Trim','Board');pebbles(b,[(0,.48,.05),(.03,.60,.04)])
    return b
# ---------- Pirate cove: a parrot in a barrel, in a crow's nest, on its own ship
def basket(b,c,r,h=.095):   # a crow's nest
    c=V(*c);b.add(lambda p:(lambda q,y:np.maximum(np.maximum(q-r*(1+.10*y/h),np.maximum(-y,y-h)),-np.maximum(q-r*(1+.10*y/h)+.024,.022-y))+.003*np.clip(1-abs(S(np.arctan2(p[...,2]-c[2],p[...,0]-c[0])*r*np.pi/.045))*5,0,1))(np.hypot(p[...,0]-c[0],p[...,2]-c[2]),p[...,1]-c[1]),c-V(r*1.15,.01,r*1.15)-.01,c+V(r*1.15,h,r*1.15)+.01,'Plank',.0086,None,.26);[rod(b,'Rail',[c+V(C(a)*r*(1+.10*k),h*k,S(a)*r*(1+.10*k)) for a in np.linspace(0,2*np.pi,25)],.012,.0060) for k in(.08,1)]
def pirate(l):
    p=M('pirate');b=Bag();food=('Coco','Fruit','Coco')
    if l==1:
        disc(b,'Sand',.50,.014);tub(b,'Wood',(0,0,-.10),[(-.01,.235),(.12,.275),(.22,.285),(.36,.275),(.50,.235)],.31,.40,.034,tex=lambda x,y,z:-.004*np.clip(1-abs(S(np.arctan2(z,x)*11))*6,0,1),frame='Rail',fr=.015);[hoop(b,'Iron',(0,y,-.10),r,.030,.012) for y,r in((.05,.262),(.425,.262))];plate(b,'Plank',(0,.495,-.10),(0,1,0),.225,.012);nest(b,(0,.012,-.08),.175,.055);cyl(b,'Mast',(.12,.48,-.18),(.12,.86,-.18),.016,8);p.flagb(b,.12,-.18,.795,.15);p.kegs(b,(-.42,0,-.02),2);perch_(b,.42,.12,.26);bowl(b,(.32,0,.34),1.05,'Trim',food,6);sign(b,-.34,.32,.17,1,'Mast','Trim');pebbles(b,[(0,.32,.05),(.03,.44,.045)])
    elif l==2:
        disc(b,'Sand',.52,.014);turn(b,'Mast',(0,0,-.10),[(-.02,.065),(.10,.048),(1.13,.028)],.0084,.002);basket(b,(0,.34,-.10),.27,.080);[cyl(b,'Trim',(0,.18,-.10),(C(a)*.22,.345,-.10+S(a)*.22),.014,7) for a in np.arange(6)*1.047];nest(b,(0,.36,-.10),.20,.050);[cyl(b,'Mast',(s*.24,.40,z),(s*.24,.72,z),.014,7) for s in(-1,1) for z in(-.24,.04)];p.broof(b,(0,.71,-.10),.235,.40,.23);p.flagb(b,0,-.10,1.09,.16);basket(b,(0,.885,-.10),.001,.001) if 0 else None;ladder(b,(-.02,0,.36),(-.02,.36,.17),.045,8,'Rope');p.kegs(b,(-.44,0,.0),3);p.chest(b,(.42,0,.12),.9,False);perch_(b,.44,-.20,.30);bowl(b,(.26,0,.40),1.1,'Trim',food,6);sign(b,-.32,.40,.17,1,'Mast','Trim');lights(b,(-.25,.70,.05),(.25,.70,.05),('Glow','Red','Gem'),.055,5)
    else:
        disc(b,'Sand',.60,.014);H=Hull(1.05,.50,.27,.02,.18,.14,.04,2.4,.80,.70)if 0 else None
        p.shack(b,0,-.16,.36,.20,.30,0,3);door(b,(-.13,.0,.052),.14,.225);p.gallery(b,.175,.050,.10,2,.040) if 0 else pane(b,(.15,.17,.052),(0,0,1),.046);slab(b,'Deck',(-.43,.295,-.40),(.43,.325,.16));p.rail(b,[(-.42,.325,-.38),(-.42,.325,.15),(-.13,.325,.15)],.060);p.rail(b,[(.13,.325,.15),(.42,.325,.15),(.42,.325,-.38),(-.42,.325,-.38)],.060);[cyl(b,'Trim',(s*.40,-.01,.13),(s*.40,.30,.13),.018,8) for s in(-1,1)]
        turn(b,'Mast',(0,.32,-.30),[(-.02,.034),(1.0,.022)],.0080);nest(b,(0,.327,-.10),.20,.055);[cyl(b,'Mast',(s*.26,.32,z),(s*.26,.72,z),.014,7) for s in(-1,1) for z in(-.24,.05)];p.broof(b,(0,.705,-.10),.25,.44,.23,'Cloth');basket(b,(0,1.08,-.30),.105,.070);p.flagb(b,0,-.30,1.30,.17);p.psail(b,0,-.36,.86,.001,.001,False) if 0 else None;ladder(b,(-.0,0,.42),(-.0,.32,.18),.055,8,'Rope');p.wheel_(b,(.30,.43,.165),.070);paw(b,(0,.795,.150),(0,.25,1),1.6)
        p.skullb(b,(0,.255,.06),.001,(0,0,1),False) if 0 else None;p.chest(b,(.46,0,.34),1.05);p.kegs(b,(-.52,0,.12),3);perch_(b,-.40,.40,.26);bowl(b,(.22,0,.44),1.1,'Gold',food,6);sign(b,-.22,.52,.17,1,'Mast','Trim');lights(b,(-.27,.71,.07),(.27,.71,.07),('Glow','Red','Gem'),.06,6);[rod(b,'Rope',[V(s*.02,1.03,-.30),V(s*.40,.36,-.34)],.0052,.0050) for s in(-1,1)]
    return b
def perch_(b,x,z,h):cyl(b,'Mast',(x,-.02,z),(x,h,z),.013,7);cyl(b,'Mast',(x-.085,h,z),(x+.085,h,z),.012,7);[b.ball((x+s*.090,h,z),(.016,)*3,'Gold',m=8) for s in(-1,1)]
# ---------- Volcano forge: hot stones, a brick stable, a fortress with a horn for a rhino
def embers(b,c,r,seed=2):
    c=V(*c);q=np.random.RandomState(seed);b.ball(c,(r,.020,r*.9),'Lava',m=24)
    for i in range(24):a=i*2.4;k=r*np.sqrt(i/24)*.98;b.ball(c+V(C(a)*k,.012,S(a)*k*.9),(.040+.016*q.rand(),.020,.036),('Coal','Rock')[i%2],m=9)
def rnd(r,h,k):   # brick lines
    return lambda x,y,z:0
def horn(b,c,s=1):c=V(*c);rod(b,'Bone',smooth([c,c+V(0,.06,.085)*s,c+V(0,.15,.13)*s,c+V(0,.25,.125)*s],13),list(np.linspace(.052,.007,13)*s),.0078);rod(b,'Gold',[c+V(C(a)*.054,.012+S(a)*.040,.018)*s for a in np.linspace(0,2*np.pi,17)],.010*s,.0058)
brick=lambda x,y,z:.0045*np.clip(1-abs((y/.050%1)-.5)*8,0,1)+.0038*np.clip(1-abs(((x+z)/.11+np.floor(y/.050)*.5)%1-.5)*12,0,1)
def volcano(l):
    v=M('volcano');b=Bag();food=('Pepper','Pepper','Pepper2')
    if l==1:
        embers(b,(0,.004,-.06),.30);[rock(b,q,r,('Rock','Rock2')[i%2],i+3) for i,(q,r) in enumerate((((-.33,.06,-.24),.15),((.34,.05,-.22),.14),((0,.05,-.40),.17),((-.40,.03,.02),.10),((.41,.03,.04),.10)))];[cyl(b,'Iron2',(x,-.01,z),(x,h,z),.022,8) for x in(-.31,.31) for z,h in((-.30,.36),(.12,.45))];panel(b,'Roof',(-.40,.50,.22),(-.40,.375,-.42),V(.80,0,0),.026);ribs(b,'Roof2',(-.39,.512,.21),(-.39,.387,-.41),V(.78,0,0),9,.013);v.torchv(b,(.46,0,.28),1.);sign(b,-.42,.34,.17,1,'Iron2','Rock2');bowl(b,(.24,0,.36),1.1,'Iron',food,8);v.fumes(b,-.34,.16,-.26,.8);pebbles(b,[(0,.32,.05),(-.03,.45,.045)])
    elif l==2:
        hutch(b,'Brick',(0,0,-.12),.30,.30,.36,.34,.34,.036,brick,'Iron2',fr=.022);embers(b,(0,.004,-.12),.255);h,rh,w=.36,.18,.30
        for i in range(7):t0,t1=i/7,(i+1)/7;[slab(b,'Brick2',(-w*(1-t1),h+rh*t0-.002,-.12+s*.285-.012),(w*(1-t1),h+rh*t1-.002,-.12+s*.285+.012)) for s in(-1,1)]
        for s in(-1,1):e=V(s*(w+.05),h-.045*rh/w,-.47);a=V(0,h+rh+.004,-.47);panel(b,'Roof',a,e,V(0,0,.70),.024);ribs(b,'Roof2',a+V(0,.011,0),e+V(0,.011,0),V(0,0,.70),9,.012)
        cyl(b,'Iron2',(0,h+rh+.012,-.48),(0,h+rh+.012,.24),.018,8);paw(b,(0,.445,.190),(0,0,1),1.7,'Gold');v.chimney(b,-.20,-.26,.40,.34,.046);[v.torchv(b,(s*.40,0,.30),1.05) for s in(-1,1)];block(b,(.42,.040,-.02),(.060,.042,.16),'Iron2',7);[b.ball((.42+.02*(-1)**i,.092,-.15+.045*i),(.028,.024,.026),food[i%3],m=9) for i in range(7)];v.flow(b,[(-.62,.015,-.02),(-.50,.018,.10),(-.52,.016,.26),(-.40,.014,.44)],.034,12);sign(b,-.22,.46,.17,1,'Iron2','Rock2');pebbles(b,[(0,.31,.05),(.03,.44,.045)])
    else:
        hutch(b,'Rock',(0,0,-.10),.33,.30,.48,.36,.37,.042,lambda x,y,z:.0045*np.clip(1-abs((y/.066%1)-.5)*10,0,1)+.0035*np.clip(1-abs(((x+z)/.14+np.floor(y/.066)*.5)%1-.5)*14,0,1),'Iron2',fr=.026,batter=.06);embers(b,(0,.004,-.10),.27);M('desert').merlons(b,0,-.10,.295,.265,.475,.034,.046,'Rock2');[v.tower(b,s*.40,.10,.092,.50,fr=(0,s*1.3)) for s in(-1,1)];[v.tower(b,s*.36,-.38,.078,.42,fr=(s*1.57,)) for s in(-1,1)];horn(b,(0,.415,.175),1.15);turn(b,'Brick2',(0,.47,-.16),[(0,.17),(.10,.13),(.20,.115),(.21,.135),(.25,.135)],.0092,.003);turn(b,'Lava',(0,.70,-.16),[(0,.112),(.018,.112)],.0072);v.fumes(b,0,.74,-.16,1.5);[v.flow(b,[(s*.10,.72,-.06),(s*.17,.62,.0),(s*.20,.50,.10)],.024,9) for s in(-1,1)]
        A=np.linspace(np.pi/2+.50,np.pi/2+2.2,13);[v.flow(b,[(C(a)*.60,.014,S(a)*.60-.04) for a in (A if s>0 else np.pi-A)],.034,14) for s in(-1,1)];[v.torchv(b,(s*.27,0,.38),1.15) for s in(-1,1)];bowl(b,(.40,0,.40),1.15,'Gold',food,8);sign(b,-.40,.40,.17,1,'Iron2','Rock2');pebbles(b,[(0,.32,.05),(.03,.45,.045),(-.02,.57,.04)])
        paw(b,(0,.40,.200),(0,0,1),.001,'Gold') if 0 else None
    return b
# ---------- Sky islands: a cloud bed with a golden ring, a round pavilion, a floating harbor for a manta
def pavilion(b,c,r,h,rh,n=6):
    s=M('sky');c=V(*c)
    for i in range(n):a=np.pi/2+np.pi/n+i*2*np.pi/n;turn(b,'Wall',c+V(C(a)*r,0,S(a)*r),[(0,.030),(.02,.021),(h*.92,.019),(h,.032)],.0066);hoop(b,'Gold',c+V(C(a)*r,h*.86,S(a)*r),.026,.012,.010,12)
    turn(b,'Wall',c+V(0,h-.005,0),[(0,r*1.10),(.045,r*1.12)],.0096);hoop(b,'Gold',c+V(0,h+.012,0),r*1.135,.014);s.spire(b,c[0],c[1]+h+.045,c[2],r*.98,rh)
def moths(b,c,s=1):bowl(b,c,s,'Gold',('Pink','Purple','Yellow'),7)
def sky(l):
    s=M('sky');b=Bag()
    if l==1:
        s.base(b,.36,.32,3,.03,13,.115);b.ball((0,.055,0),(.31,.060,.27),'Cloud',m=26);b.ball((0,.095,0),(.21,.024,.18),'Cloth',m=22);c=V(0,.34,-.17);rod(b,'Gold',[c+V(C(a),S(a),0)*.255 for a in np.linspace(0,2*np.pi,37)],.022,.0076);[b.ball(c+V(C(a),S(a),0)*.255,(.034,)*3,'Roof',m=11) for a in(.78,1.57,2.36)];s.lampsky(b,(-.40,.05,.12),1.2);sign(b,.38,.20,.17,1,'Wall2','Roof2',.05);moths(b,(-.16,.085,.27),.95);s.puff(b,(.40,.42,-.16),.7);s.puff(b,(-.42,.55,-.10),.55,'Cloud',4)
    elif l==2:
        s.base(b,.44,.42,5,.03,15,.115);plat(b,'Stone',(0,.02,-.02),.42,.055);pavilion(b,(0,.075,-.04),.315,.36,.46,6);b.ball((0,.085,-.04),(.23,.030,.23),'Cloth',m=24);b.ball((0,.105,-.04),(.15,.020,.15),'Cloth2',m=20);[slab(b,('Stone','Stone2')[i%2],(-.12,0,.36+.045*i),(.12,.060-.018*i,.41+.045*i)) for i in range(3)];[s.lampsky(b,(q*.22,.02,.46),1.05) for q in(-1,1)];plate(b,'Gold',(0,.475,.320),(0,0,1),.050,.010);paw(b,(0,.475,.333),(0,0,1),1.,'Roof2');s.ringt(b,(.50,.30,.18),.095,(-.4,0,1));moths(b,(-.27,.075,.24),.9);sign(b,-.40,.36,.17,1,'Wall2','Roof2',.04);s.puff(b,(-.46,.52,-.16),.8);s.puff(b,(.46,.62,-.20),.6,'Cloud',4)
    else:
        s.base(b,.47,.44,7,.03,16,.12);plat(b,'Stone',(0,.02,-.04),.45,.060);pavilion(b,(0,.080,-.06),.345,.38,.24,7);r=.20;turn(b,'Wall',(0,.60,-.06),[(-.02,r),(.13,r*.97),(.15,r*1.1)],.0088,0,.26);s.ports(b,(0,.675,-.06),r*.985,(-1.6,-.8,0,.8,1.6),.032);s.spire(b,0,.745,-.06,r*.98,.42);b.ball((0,.092,-.06),(.26,.030,.26),'Cloth',m=24);b.ball((0,.112,-.06),(.17,.020,.17),'Cloth2',m=20)
        [slab(b,('Stone','Stone2')[i%2],(-.13,0,.37+.045*i),(.13,.062-.018*i,.42+.045*i)) for i in range(3)]
        for q in(-1,1):x,y,z=q*.56,.46 if q<0 else .36,-.14 if q<0 else -.02;s.isle(b,(x,y,z),.115);s.tower(b,x,z,.054,.19,y+.012,None,(0,q*1.3),.55);s.puff(b,(x,y-.14,z+.03),.62,'Cloud',3);s.bridge(b,(q*.34,y+.06,-.06),(x-q*.085,y+.026,z),.034,.02)
        plate(b,'Gold',(0,.490,.330),(0,0,1),.056,.011);paw(b,(0,.490,.344),(0,0,1),1.1,'Roof2');[s.lampsky(b,(q*.24,.02,.48),1.1) for q in(-1,1)];s.ringt(b,(.47,.24,.34),.085,(-.5,0,1));s.ringt(b,(-.50,.20,.28),.070,(.5,0,1));moths(b,(-.28,.08,.23),.9);sign(b,-.36,.44,.17,1,'Wall2','Roof2',.04);s.balloon(b,(.44,.93,-.34),.13,'Red','Cloth2')
    return b
# ---------- Undersea: coral poles, a shell stable, a shell palace for a seahorse
def shrimp(b,c,s=1):bowl(b,c,s,'Shell',('Coral2','Coral'),7)
def seapole(b,x,z,h,sl='Coral3'):turn(b,sl,(x,0,z),[(-.01,.032),(.03,.022),(h*.9,.018),(h,.026)],.0066,.002);b.ball((x,h+.018,z),(.026,)*3,'Pearl',m=12)
def sea(l):
    s=M('sea');b=Bag();disc(b,'Sand',[.50,.54,.60][l-1],.014)
    if l==1:
        s.half(b,(0,.10,-.06),.29,.115,True);b.ball((0,.055,-.06),(.23,.040,.23),'Jelly',m=22);s.fan(b,(0,.06,-.30),.36,lean=-.18,n=9);[s.coral(b,(x,0,z),k,sl,i+1,7) for i,(x,z,k,sl) in enumerate(((-.40,-.10,1.35,'Coral'),(.41,-.14,1.2,'Coral3')))];seapole(b,.36,.18,.26);s.kelp(b,(-.44,0,.14),.38,1.1);s.kelp(b,(.50,0,.02),.30,1.,6,('Weed','Weed2'),2);shrimp(b,(-.20,0,.34),1.);sign(b,.24,.36,.16,1,'Trim','Cloth');s.bubbles(b,(-.30,.36,.05),5,.9);s.star(b,(.10,.02,.46),(0,1,.1),.045);b.ball((-.36,.03,.28),(.030,)*3,'Pearl',m=12)
    elif l==2:
        tub(b,'Shell',(0,0,-.10),[(-.02,.315),(.10,.33),(.24,.315),(.36,.265),(.42,.225)],.30,.38,.036,tex=lambda x,y,z:-.007*np.clip(1-abs(S(np.arctan2(z,x)*7))*3.5,0,1),frame='Gold',fr=.019);s.shellup(b,0,.40,-.10,.235,.40,4);b.ball((0,.010,-.09),(.27,.030,.27),'Jelly',m=22);s.fan(b,(0,.02,-.42),.52,lean=-.10,n=11);[port(b,(S(a)*.325,.23,-.10+C(a)*.325),(S(a),.05,C(a)),.040) for port in(s.port,) for a in(-1.0,1.0)];paw(b,(0,.43,.150),(0,.35,1),1.25,'Gold');[s.coral(b,(x,0,z),k,sl,i+1,7) for i,(x,z,k,sl) in enumerate(((-.45,.0,1.3,'Coral'),(.46,-.04,1.4,'Coral2')))];seapole(b,.36,.28,.30);seapole(b,.47,.20,.20,'Coral');s.kelp(b,(-.50,0,.20),.42,1.1);s.jelly(b,(-.36,.46,.12),1.);shrimp(b,(-.24,0,.34),1.05);sign(b,.17,.44,.16,1,'Trim','Cloth');s.bubbles(b,(.34,.50,.08),6,1.)
    else:
        tub(b,'Shell',(0,0,-.10),[(-.02,.335),(.10,.355),(.28,.335),(.42,.285),(.50,.235)],.32,.41,.038,tex=lambda x,y,z:-.008*np.clip(1-abs(S(np.arctan2(z,x)*8))*3.5,0,1),frame='Gold',fr=.021);s.shellup(b,0,.48,-.10,.245,.50,5);b.ball((0,.010,-.09),(.29,.032,.29),'Jelly',m=22);s.fan(b,(0,.02,-.42),.62,lean=-.08,n=13)
        for q in(-1,1):turn(b,'Wall',(q*.42,0,-.10),[(-.01,.098),(.05,.086),(.30,.074),(.34,.090)],.0084);s.shellup(b,q*.42,.335,-.10,.098,.24,4);s.port(b,(q*.42,.20,-.016),(0,0,1),.034);s.jelly(b,(q*.30,.62,.16),1.05)
        s.lampsea(b,(-.24,0,.42),1.05);s.lampsea(b,(.24,0,.42),1.05);[s.port(b,(S(a)*.348,.24,-.10+C(a)*.348),(S(a),.05,C(a)),.036) for a in(-.92,.92)];s.seahorse(b,(-.02,.0,.0),.001) if 0 else None;plate(b,'Gold',(0,.475,.190),(0,.35,1),.054,.012);paw(b,(0,.482,.206),(0,.35,1),1.1,'Cloth');[s.coral(b,(x,0,z),k,sl,i+1,8) for i,(x,z,k,sl) in enumerate(((-.54,.14,1.5,'Coral'),(.55,.10,1.45,'Coral2'),(.50,-.34,1.3,'Coral3')))];seapole(b,.42,.32,.32);seapole(b,.51,.26,.22,'Coral');s.half(b,(-.44,.06,.34),.105,.062,True);s.pearl(b,(-.44,.085,.34),.055);s.kelp(b,(-.58,0,-.12),.46,1.2);s.kelp(b,(.60,0,-.14),.40,1.1,6,('Weed','Weed2'),2);shrimp(b,(.10,0,.50),1.05);sign(b,-.14,.54,.15,1,'Trim','Cloth');s.bubbles(b,(-.36,.60,.02),7,1.);s.star(b,(.32,.02,.50),(0,1,.1),.042)
    return b
MORE=dict(mushroom=dict(Pond='#6fd0d8',Leaf2='#a8d86a'),greek=dict(Fish='#7fa8c8',Fish2='#b8d0dc'),china=dict(Pond='#5fc0c8',Pearl='#fdf6ff',Brass='#e8b53a'),jungle=dict(),desert=dict(Sand2='#f2dca6',Cactus='#5f9a5a',Beetle='#2f7f8a'),viking=dict(),pirate=dict(Coco='#7a4e30',Fruit='#f0903a'),volcano=dict(Pepper='#ff4a1a',Pepper2='#ffb52a',Hay='#c9a060'),sky=dict(),sea=dict())
NAME=dict(mushroom=('snail','Snail garden'),greek=('griffin','Griffin temple'),china=('dragon','Dragon pavilion'),jungle=('toucan','Toucan treehouse'),desert=('scorpion','Scorpion den'),viking=('mammoth','Mammoth barn'),pirate=('parrot','Parrot perch'),volcano=('rhino','Rhino stable'),sky=('manta','Manta harbor'),sea=('seahorse','Seahorse palace'))
PETS=dict(mushroom=((0,.03,.02,0),)*3,greek=((0,.10,.03,0),(0,.135,-.05,0),(0,.17,-.06,0)),china=((0,.078,.0,0),(0,.11,.0,0),(0,.15,.0,0)),jungle=((0,.06,.02,0),(0,.315,-.04,0),(-.22,.325,.16,0)),desert=((0,.035,.0,0),(0,.03,.02,0),(0,.03,.02,0)),viking=((0,.10,.0,0),(0,.05,.03,0),(0,.05,.06,0)),pirate=((0,.06,.02,0),(0,.41,.0,0),(0,.38,-.03,0)),volcano=((0,.02,.02,0),(0,.02,.03,0),(0,.02,.04,0)),sky=((0,.10,.02,0),(0,.13,-.0,0),(0,.13,-.0,0)),sea=((0,.09,.0,0),(0,.03,.03,0),(0,.03,.03,0)))
LIMITS=(26000,34000,44000)
def one(r):
    import time;o=[];t=time.time();spots=[]
    for l in(1,2,3):
        bean.LIMIT=LIMITS[l-1];b=globals()[r](l);R=max(np.hypot(v[:,0],v[:,2]).max() for v,*_ in b.L);k=min(1,.70/R);b.L=[(v*k,*q) for v,*q in b.L];o.append(b.save());top=max(v[:,1].max() for v,*_ in b.L);x,y,z,a=PETS[r][l-1];spots.append([round(x*k,4),round(y*k,4),round(z*k,4),a]);print(r,l,o[-1]['t'],'top %.2f'%top,'scaled %.2f'%k,flush=True)
    C0={**HAY,**M(r).N,**MORE[r]};S0={s for m in o for s in m['slots']};miss=[s for s in S0 if s not in C0];miss and print('NO COLOR',r,miss)
    json.dump(dict(id='pet',name=NAME[r][1],pet=NAME[r][0],spots=spots,colors={a:C0.get(a,'#ff00ff') for a in S0},meshes=o),open(f'beans/build-pet-{r}.json','w'),separators=(',',':'));return time.time()-t
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as P:P.map(one,sys.argv[1:] or list(NAME),1)
