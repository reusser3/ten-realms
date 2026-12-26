"""The five buildings of the Pirate cove realm"""
from build import *
from build_mushroom import awning
from build_viking import panel3,tri
N=dict(Hull='#8a5a38',Deck='#d9ab6c',Rail='#e8b53a',Wood='#8a5a38',Plank='#c28a54',Trim='#5f3826',Mast='#7a4e30',Sail='#2c2c38',Emblem='#f7f0de',Iron='#3f444f',Gold='#e8b53a',Brass='#e8b53a',Dark='#15151b',Glow='#ffd873',Rope='#e2c48c',Flag='#d6322a',Red='#c8372f',Bone='#f3ead2',Stone='#b9ab90',Stone2='#9d9078',Sand='#ead2a0',Cloth='#c8372f',Cloth2='#f3e6cf',White='#fffaf0',Straw='#dcb95e',Bark='#6b4a36',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f1efec',Patch='#4a4a5c',Water='#3fb0c0',Leaf='#5fae5a',Fruit='#f0903a',Blue='#2f7f9a',Kraken='#b8456a',Sucker='#f6c9c0',Gem='#3fc08a',Gem2='#d8433f')
def boards(b,c,X,Y,N0,n,sl=('Wood','Plank'),t=.014,seed=1,gap=.004):   # upright boards with uneven tops
    c,X,Y,N0=V(*c),V(*X),V(*Y),V(*N0);q=np.random.RandomState(seed);L=np.linalg.norm(X)
    for i in range(n):k=1+.05*(q.rand()-.5);panel3(b,sl[q.rand()>.72],c+X*((i+.5)/n*2-1)+Y*(k-1)+N0*.004*q.rand(),X*(1/n-gap/L),Y*k,N0*t)
def shack(b,x,z,w,d,h,y=0,seed=1,n=None):   # crooked walls of boards
    n=n or int(w*2/.058);m=int(d*2/.062)
    for s in(-1,1):boards(b,(x,y+h/2,z+s*d),(w,0,0),(0,h/2,0),(0,0,s),n,seed=seed+s);boards(b,(x+s*w,y+h/2,z),(0,0,d),(0,h/2,0),(s,0,0),m,seed=seed+3*s)
    [cyl(b,'Trim',(x+a*w,y-.01,z+c*d),(x+a*w,y+h+.02,z+c*d),.019,8) for a in(-1,1) for c in(-1,1)];slab(b,'Dark',(x-w+.01,y,z-d+.01),(x+w-.01,y+h-.02,z+d-.01))
def broof(b,c,w,L,h,sl='Hull',ax=0):   # a rowboat turned over as a roof. It is long from side to side, or front to back when ax is 1
    c=V(*c);R=(lambda p:p-c) if not ax else (lambda p:(p-c)[...,[2,1,0]]);W=lambda x:w*np.clip(1-abs(x/L)**2.0,.0,1)**.80
    def f(p):q=R(p);x,y,z=q[...,0],q[...,1],q[...,2];ww=W(x)+1e-3;H=h*(1-.12*abs(x/L)**2);o=(np.sqrt((z/ww)**2+(np.maximum(y,0)/H)**2)-1)*np.minimum(ww,.12);return np.maximum(np.maximum(o*.75,abs(x)-L),-y-.018)-.0045*np.clip(1-abs(((y/.045)%1)-.5)*9,0,1)*-1*.0+.004*np.clip(1-abs(((y/.048)%1)-.5)*7,0,1)
    m=V(L,0,w) if not ax else V(w,0,L);b.add(f,c-m-V(.03,.03,.03),c+m+V(.03,h+.04,.03),sl,.0105,None,.20);P=[V(x,h*(1-.12*abs(x/L)**2)+.008,0) for x in np.linspace(-L,L,11)];rod(b,'Trim',[c+(p if not ax else p[[2,1,0]]) for p in P],.017,.0070)
    for s in(-1,1):G=[V(x,-.008,s*(W(x)+.004)) for x in np.linspace(-L*.995,L*.995,15)];rod(b,'Rail' if sl!='Hull' else 'Plank',[c+(p if not ax else p[[2,1,0]]) for p in G],.015,.0068)
def skullb(b,c,s=1,n=(0,0,1),bones=True):   # a friendly skull on a wall
    c=V(*c);n=V(*n);x=np.cross(V(0,1,0),n);X=lambda u,v,d:c+(x*u+V(0,v,0)+n*d)*s
    if bones:[(cyl(b,'Bone',X(-.075*q,-.060,0),X(.075*q,.055,0),.010*s,7),[b.ball(X(e*.080*q,e*.0575-.0025+o*.010,0),(.014*s,)*3,'Bone',m=8) for e in(-1,1) for o in(-1,1)]) for q in(-1,1)]
    b.ball(X(0,.020,.010),(.052*s,.046*s,.026*s) if abs(n[2])>.5 else (.026*s,.046*s,.052*s),'Bone',m=18);panel3(b,'Bone',X(0,-.032,.014),x*.026*s,V(0,.020,0)*s,n*.014*s);[b.ball(X(q*.021,.016,.031),(.0135*s,)*3,'Dark',m=9) for q in(-1,1)];b.ball(X(0,-.006,.034),(.006*s,)*3,'Dark',m=6);[panel3(b,'Dark',X(q*.011,-.040,.029),x*.0018*s,V(0,.010,0)*s,n*.002*s) for q in(-1,0,1)]
def psail(b,x0,z,y0,h,w,em=True,sl='Sail',bulge=.09):   # a square sail that faces the front, on its yard
    def f(q):sail(q,sl,.018,y0,h,w,bulge,.88,.011,skull2(min(h,w)/.36) if em else None,sq=7);[rod(q,'Mast',[(.0,y,-w*.54),(.0,y,w*.54)],.014,.0062) for y in(y0+h,)];[q.ball((0,y0+h,e*w*.55),(.019,)*3,'Gold',m=9) for e in(-1,1)]
    g=Bag();spun(g,f);join(b,g,(x0,0,z))
def gun(b,c,a=0,s=1):g=Bag();spun(g,lambda q:cannon(q,0,0,0,1,.042*s,.17*s),a);join(b,g,V(*c))
def flagb(b,x,z,y,s=.17):flag(b,'Flag',x,y,s) if 0 else (lambda g:(flag(g,'Flag',0,y,s),join(b,g,(x,0,z))))(Bag())
def chest(b,c,s=1,open_=True):   # a treasure chest, full of gold
    c=V(*c);P=lambda x,y,z:c+V(x,y,z)*s;block(b,P(0,.055,0),(.095*s,.055*s,.060*s),'Wood',10);[bar(b,'Gold',P(q,.055,0),V(.010,.058,.063)*s) for q in(-.082,0,.082)]
    if open_:b.ball(P(0,.108,.0),(.082*s,.030*s,.046*s),'Gold',m=16);[b.ball(P(S(i*2.4)*.055,.130+.008*(i%2),C(i*2.4)*.028),(.013*s,)*3,('Gem','Gem2','Gold')[i%3],m=8) for i in range(7)]
    b.add(lambda p:(lambda q:np.maximum(np.maximum(np.hypot(q[...,1],q[...,2])-.060,-np.hypot(q[...,1],q[...,2])+.044 if open_ else -q[...,1]),np.maximum(abs(q[...,0])-.095,-(q[...,1]*(.35 if open_ else 1)-q[...,2]*(.94 if open_ else 0))))*s)((p-P(0,.112 if not open_ else .118,0 if not open_ else -.058))/s),P(-.11,.05,-.14),P(.11,.20,.07),'Wood',.0070,None,.3);[rod(b,'Gold',[P(q,(.112 if not open_ else .118)+.062*S(a),(0 if not open_ else -.058)+.062*C(a)) for a in (np.linspace(0,np.pi,9) if not open_ else np.linspace(.36,3.5,9))],.009*s,.0054) for q in(-.082,.082)];b.ball(P(0,.092,.064),(.016*s,.018*s,.008*s),'Gold',m=10)
def fireb(b,c,s=1):c=V(*c);turn(b,'Iron',c,[(0,.034*s),(.012*s,.013*s),(.11*s,.013*s),(.13*s,.046*s),(.15*s,.050*s)],.0062);[fire(b,('Fire','Core')[i],c+V(0,.14*s,.010*i),c+V(.010*(1-i),.25*s-.05*s*i,.010*i),(.030-.011*i)*s,(.010,0,0)) for i in(0,1)]
def kegs(b,c,n=2):c=V(*c);keg(b,c+V(0,.058,0),.048,.058);n>1 and keg(b,c+V(.090,.050,.03),.042,.050);n>2 and keg(b,c+V(.042,.150,.015),.036,.042)
def gallery(b,y,z,w,n=4,s=.036):   # a row of windows across the back of the ship
    for q in np.linspace(-w,w,n):panel3(b,'Glow',V(q,y,z),V(s*.80,0,0),V(0,s,0),V(0,0,.004));[panel3(b,'Rail',V(q+a*s*.88,y,z+.003),V(s*.10,0,0),V(0,s*1.1,0),V(0,0,.007)) for a in(-1,1)];[panel3(b,'Rail',V(q,y+a*s*1.05,z+.003),V(s*.98,0,0),V(0,s*.12,0),V(0,0,.007)) for a in(-1,1)];panel3(b,'Trim',V(q,y,z+.003),V(s*.06,0,0),V(0,s,0),V(0,0,.004));panel3(b,'Trim',V(q,y,z+.003),V(s*.8,0,0),V(0,s*.07,0),V(0,0,.004))
def rail(b,P,h=.055):   # a railing with little posts
    for a,c in zip(P[:-1],P[1:]):
        a,c=V(*a),V(*c);n=max(1,int(np.linalg.norm(c-a)/.055));[cyl(b,'Plank',a+(c-a)*i/n,a+(c-a)*i/n+V(0,h,0),.0085,6) for i in range(n+1)];cyl(b,'Rail',a+V(0,h,0),c+V(0,h,0),.012,7)
def hall(l):   # half size: the back half of a ship on the beach, with a door in it
    b=Bag();w=[.29,.32,.34][l-1];h=[.27,.29,.30][l-1];zf=.30;zb=-.56;b.ball((0,-.002,-.10),(.60,.022,.62),'Sand',m=36)
    top=lambda z:h+.16*np.clip((-z-.05)/.5,0,1)**2*1.2;W=lambda z,y:w*np.clip(1-np.clip((-z-.02)/.56,0,1)**2.2,0,1)**.6*(.70+.30*np.clip(y/h,0,1.1)**.6)
    f=lambda p:np.maximum(np.maximum((abs(p[...,0])-W(p[...,2],p[...,1]))*.80,p[...,2]-zf),np.maximum(p[...,1]-top(p[...,2]),-.03-p[...,1]));g=lambda p:f(p)+.0050*np.clip(1-abs(((p[...,1]/.052)%1)-.5)*8,0,1)
    b.add(g,(-w-.03,-.04,zb-.04),(w+.03,h+.24,zf+.03),'Hull',.0115,None,.24);[b.add(lambda p,y0=y0,sl=sl:np.maximum(np.maximum(f(p)-.012,abs(p[...,1]-top(p[...,2])*y0)-.013),-(np.maximum((abs(p[...,0])-W(p[...,2],p[...,1]))*.80,p[...,2]-zf)+.022)),(-w-.04,.0,zb-.04),(w+.04,h+.24,zf+.04),sl,.0092,None,.26) for y0,sl in((1.0,'Rail'),(.70,'Trim'))]
    b.add(lambda p:np.maximum(f(p)+.030,p[...,1]-top(p[...,2])-.0+abs(p[...,1]*0)),(-w,h-.05,zb),(w,h+.22,zf),'Deck',.0120,None,.2) if 0 else None
    for i in range(9):   # deck boards
        z0=zf-.03-.075*i;q=W(np.array(z0-.03),h)-.03
        if q>.04:slab(b,('Deck','Plank')[i%3==1],(-q,top(z0)-.004,z0-.072),(q,top(z0)+.012,z0))
    door(b,(0,.0,zf+.008),.150,.225);[gallery(b,.155,zf+.012,0,1,.0) for _ in()];[pane(b,(s*w*.62,.155,zf+.006),(0,0,1),.040) for s in(-1,1)];[pane(b,(s*(w*.965),.170,z),(s,0,0),.036) for s in(-1,1) for z in(.12,-.08)]
    Y=h
    if l>1:   # the captain's cabin on deck
        cw,cd,ch=w*.92,.165,[0,.185,.19][l-1];zc=zf-cd;b.add(lambda p:np.maximum(np.maximum(abs(p[...,0])-cw*(1-.12*(p[...,1]-Y)/ch),abs(p[...,2]-zc)-cd),np.maximum(p[...,1]-Y-ch,Y-.01-p[...,1]))+.0045*np.clip(1-abs(((p[...,1]/.047)%1)-.5)*8,0,1),(-cw-.02,Y-.02,zf-2*cd-.02),(cw+.02,Y+ch+.02,zf+.02),'Hull',.0105,None,.24);gallery(b,Y+ch*.52,zf+.004,cw*.66,4,.044);slab(b,'Rail',(-cw-.012,Y-.006,zf-.02),(cw+.012,Y+.016,zf+.030));slab(b,'Deck',(-cw*.94,Y+ch-.002,zf-2*cd-.02),(cw*.94,Y+ch+.016,zf+.022));[slab(b,'Rail',(s*cw*.97-.012,Y,zf-.01),(s*cw*.97+.012,Y+ch,zf+.018)) for s in(-1,1)];Y+=ch+.014
    if l>2:   # one more floor, smaller
        cw,cd,ch=w*.66,.115,.150;zc=zf-cd-.03;b.add(lambda p:np.maximum(np.maximum(abs(p[...,0])-cw*(1-.10*(p[...,1]-Y)/ch),abs(p[...,2]-zc)-cd),np.maximum(p[...,1]-Y-ch,Y-.01-p[...,1]))+.0045*np.clip(1-abs(((p[...,1]/.047)%1)-.5)*8,0,1),(-cw-.02,Y-.02,zc-cd-.02),(cw+.02,Y+ch+.02,zc+cd+.02),'Hull',.0100,None,.26);gallery(b,Y+ch*.54,zc+cd+.004,cw*.60,3,.040);rail(b,[(-w*.84,Y,zf-.30),(-w*.84,Y,zf+.012),(w*.84,Y,zf+.012),(w*.84,Y,zf-.30)],.045);Y+=ch;slab(b,'Deck',(-cw*.96,Y-.002,zc-cd-.02),(cw*.96,Y+.014,zc+cd+.022));zr=zc;cr=cw*.86;Y+=.012;rail(b,[(-cr,Y,zr-.10),(-cr,Y,zr+.10),(cr,Y,zr+.10),(cr,Y,zr-.10)],.045)
    elif l==2:rail(b,[(-w*.82,Y,zf-.30),(-w*.82,Y,zf+.0),(w*.82,Y,zf+.0),(w*.82,Y,zf-.30)],.05)
    else:rail(b,[(-w*.88,Y+.01,zf-.34),(-w*.90,Y+.01,zf-.02),(w*.90,Y+.01,zf-.02),(w*.88,Y+.01,zf-.34)],.055)
    if l<3:skullb(b,(0,[.0,h+.0,0][l-1]+[.310,.0,0][l-1] if l==1 else h-.020,zf+.022) if l==1 else (0,h-.022,zf+.030),.80,bones=True)
    else:skullb(b,(0,h-.016,zf+.034),.95)
    for s in(-1,1):lantern2(b,(s*(w+.010),h+.075,zf-.01),.95);cyl(b,'Rail',(s*(w-.02),h-.01,zf-.01),(s*(w+.010),h+.03,zf-.01),.012,6)
    zm=-.16;H=[.34,.66,.86][l-1]
    if l==1:cyl(b,'Mast',(0,h-.02,zm),(.04,h+H*.72,zm),.032,10,.026);[fin(b,'Mast',(.04+q*.012,h+H*.70,zm),(.045+q*.022,h+H*.70+.055+.02*(q==0),zm+q*.01),.012,.010,(0,0,1),.5) for q in(-1,0,1)];thatchp(b,(w*.45,h+.07,-.02));flagb(b,.038,zm,h+H*.72,.15)
    else:
        cyl(b,'Mast',(0,h-.02,zm),(0,h+H,zm),.032,10,.018);psail(b,0,zm-.05 if 0 else zm+.012,h+[0,.27,.44][l-1],[0,.30,.34][l-1],[0,.54,.62][l-1]);turn(b,'Plank',(0,h+H-.060,zm),[(0,.040),(.012,.052),(.050,.060)],.0064);flagb(b,0,zm,h+H-.01,.17);cyl(b,'Mast',(0,h+.20,-.44),(0,h+[0,.50,.62][l-1],-.46),.022,8,.013)
        [cyl(b,'Rope',(s*w*.90,h+.03,zm+q),(s*.02,h+H-.06,zm),.0055,4) for s in(-1,1) for q in(-.10,.04)];rod(b,'Mast',[V(0,h+.14,-.52),V(0,h+.28,-.70)],[.020,.010],.0064);[gun(b,(s*(w*.93),.262,z),(0 if s<0 else np.pi) ,.80) for s in() for z in()]
        for s in(-1,1):   # guns that look out of the side
            for z in((.02,) if l<3 else (.20,.02,-.16)):cyl(b,'Iron',(s*w*.86,.080,z),(s*(w+.075),.092,z),.030,10,.024);cyl(b,'Rail',(s*(w+.060),.0895,z),(s*(w+.072),.0915,z),.031,10)
    kegs(b,(-.44,0,.40),[2,2,3][l-1]);chest(b,(.45,0,.40),.85,l>1)
    if l>2:   # tentacles of the sea monster that came along
        for P in([(-.44,-.05,-.05),(-.50,.16,-.02),(-.40,.34,.04),(-.27,.40,.10),(-.20,.33,.16)],[(.47,-.05,-.22),(.55,.20,-.20),(.50,.42,-.16),(.60,.56,-.12),(.70,.50,-.08)]):tentacle(b,P,.052,face=(0,-.4,.6),n=9)
    pebbles(b,[(.02,.44,.045),(-.02,.56,.04)]);return b
def thatchp(b,c):c=V(*c);panel3(b,'Patch',c+V(-.02,-.052,.0),V(.055,0,0),V(0,0,.045),V(0,.006,0))
def work(l):
    b=Bag();x,z=-.17,-.18;w=[.215,.225,.235][l-1];h=[.25,.27,.28][l-1];shack(b,x,z,w,.18,h,0,3);broof(b,(x,h+.01,z),.265,.415,.19);door(b,(x-.02,0,z+.200),.145,.225);pane(b,(x+.135,.155,z+.194),(0,0,1),.036)
    k=V(.36,0,-.22);block(b,k+V(0,.07,0),(.095,.073,.085),'Stone2',8);b.ball(k+V(0,.145,0),(.062,.020,.055),'Fire',m=12);[fire(b,('Fire','Core')[i%2],k+V(-.03+.03*i,.14,.0),k+V(-.03+.03*i,.23-.02*(i%2),.0),.022,(.01,0,0)) for i in range(3)];[cyl(b,'Iron',k+V(q*.10,.0,0),k+V(0,.34,0),.009,6) for q in(-1.2,1.2)];cyl(b,'Iron',k+V(0,.34,0),k+V(0,.27,0),.004,4);turn(b,'Iron',k+V(0,.225,0),[(0,.030),(.02,.048),(.045,.044),(.05,.050)],.0062)
    turn(b,'Bark',(.31,0,.28),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.31,.113,.28),[(0,.058),(.007,.056)],.0060);anvil2(b,(.30,.120,.28),.9);hammer2(b,(.42,.02,.38),(.36,.25,.32),1.05);kegs(b,(-.53,0,.16),2);[b.ball((-.40+.055*q+.0275*(r>0),.028+.045*r,.32+.0*q),(.028,)*3,'Iron',m=12) for r in(0,1) for q in range(3-r)];pebbles(b,[(-.19,.14,.055),(-.12,.27,.05)])
    if l>1:rack(b,(.02,0,.46),4,'sword');gun(b,(.49,.055,.05),-.6,1.1);[cyl(b,'Wood',(q,-.02,zz),(q,.42 if zz<0 else .37,zz),.013) for q in(.20,.52) for zz in(-.37,-.05)];panel(b,'Cloth2',(.17,.425,-.41),(.17,.365,-.01),V(.38,0,0),.012);[panel(b,'Cloth',(.17+.076*(2*i),.431,-.41),(.17+.076*(2*i),.371,-.01),V(.076,0,0),.012) for i in range(3)]
    if l>2:   # a lookout in a barrel on a mast, a crane, and a second small roof
        X,Z=x+.0,z-.0;cyl(b,'Mast',(X,h+.18,Z),(X,.86,Z),.024,9,.018);turn(b,'Plank',(X,.70,Z),[(0,.062),(.03,.078),(.09,.078),(.11,.070)],.0072);[turn(b,'Iron',(X,.70+k2,Z),[(0,.077),(.014,.0785)],.0058) for k2 in(.02,.078)];flagb(b,X,Z,.86,.15);cyl(b,'Wood',(X+.02,h+.16,Z+.03),(X+.30,.66,Z+.30),.013);cyl(b,'Rope',(X+.30,.66,Z+.30),(X+.30,.46,Z+.30),.004,4);b.ball((X+.30,.43,Z+.30),(.034,)*3,'Iron',m=12);[pane(b,(x+s*(w+.016),.15,z),(s,0,0),.034) for s in(-1,)];fireb(b,(-.40,0,.44),.9) if 0 else chest(b,(-.36,0,.44) if 0 else (-.30,0,.42),.62,False)
    return b
def parrot(b,q,s=1,sl='Red'):q=V(*q);b.add(lambda p:sm(.012*s,ell(p,q+V(0,.045,0)*s,(.030*s,.045*s,.028*s)),ell(p,q+V(0,.095,.008)*s,(.027*s,.026*s,.027*s)),cone(p,q+V(0,.02,-.015)*s,q+V(0,-.075,-.040)*s,.018*s,.006*s)),q-V(.05,.10,.07)*s,q+V(.05,.14,.06)*s,sl,.0060,None,.3);fin(b,'Gold',q+V(0,.098,.030)*s,q+V(0,.080,.052)*s,.012*s,.010,(1,0,0),.6,g=.0052);[(b.ball(q+V(e*.018,.103,.022)*s,(.007*s,)*3,'White',m=7),b.ball(q+V(e*.021,.104,.026)*s,(.0036*s,)*3,'Dark',m=6),fin(b,'Blue',q+V(e*.028,.070,.0)*s,q+V(e*.034,-.005,-.022)*s,.018*s,.007,(1,0,0),.6,g=.0054)) for e in(-1,1)]
def market(l):
    b=Bag();w=[.22,.235,.245][l-1];h=[.25,.27,.28][l-1];z=-.28;shack(b,0,z,w,.17,h,0,5);broof(b,(0,h+.01,z),.258,.415,.18,'Blue');door(b,(0,0,z+.190),.140,.215);[pane(b,(s*w*.66,h*.60,z+.184),(0,0,1),.032) for s in(-1,1)]
    L=[(-.12,.18,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.36,.17,.42,.25,'Cloth','Cloth2'),(.36,.17,.42,.25,'Sail','Cloth2')]
    for i,(sx,sz,ww,d,c1,c2) in enumerate(L):awning(b,sx,sz,ww,d,.28,c1,c2);[crate2(b,(sx+(j-1)*ww*.30,.166,sz+d*.27),.040,(('Fruit','Gem'),('Gold','Gem2'),('White','Bone'))[(j+i)%3]) for j in range(3)]
    if l==1:chest(b,(.35,0,.30),1.15);cyl(b,'Wood',(.46,-.02,.06),(.46,.32,.06),.012);cyl(b,'Wood',(.405,.32,.06),(.515,.32,.06),.009);parrot(b,(.46,.333,.06),1.1);pebbles(b,[(.10,.40,.05)])
    else:chest(b,(0,0,.46),1.0);kegs(b,(-.60,0,-.06),2);cyl(b,'Wood',(.60,-.02,-.04),(.60,.32,-.04),.012);cyl(b,'Wood',(.545,.32,-.04),(.655,.32,-.04),.009);parrot(b,(.60,.333,-.04),1.1);pebbles(b,[(0,.0,.05),(.02,.14,.05),(-.02,.29,.045)])
    if l>2:   # a mast with a sail above the roof, and lights
        cyl(b,'Mast',(0,h+.17,z),(0,.93,z),.024,9,.016);psail(b,0,z+.01,.52,.27,.46);flagb(b,0,z,.92,.15);turn(b,'Plank',(0,.835,z),[(0,.036),(.010,.046),(.040,.052)],.0062);[cyl(b,'Rope',(s*.30,h+.03,z),(0,.84,z),.005,4) for s in(-1,1)]
        for s in(-1,1):post(b,(s*.145,0,.42),.33,.012,'Wood','Gold');post(b,(s*.61,0,.37),.31,.012,'Wood','Gold');lights(b,(s*.145,.32,.42),(s*.61,.30,.37),('Glow','Red','Glow','Blue'));wheel_(b,(s*.145,.17,.445),.055)
    return b
def wheel_(b,c,r):c=V(*c);A=np.linspace(0,2*np.pi,17);rod(b,'Plank',[c+V(C(a),S(a),0)*r for a in A],r*.14,.0056);[cyl(b,'Trim',c-V(C(a),S(a),0)*r*1.35,c+V(C(a),S(a),0)*r*1.35,r*.075,6) for a in np.arange(4)*np.pi/4];b.ball(c,(r*.24,r*.24,r*.16),'Gold',m=10)
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.60;A=np.linspace(np.pi/2+.50,np.pi/2+2*np.pi-.50,13)
    for i,a in enumerate(A):cyl(b,('Wood','Bark')[i%2],(C(a)*R,-.02,S(a)*R),(C(a)*R*1.01,.17+.03*(i%3),S(a)*R*1.01),.024,8);cyl(b,'Rope',(C(a)*R,.125,S(a)*R),(C(a)*R,.155,S(a)*R),.029,8)
    for a,c in zip(A[:-1],A[1:]):P,Q=V(C(a)*R,.14,S(a)*R),V(C(c)*R,.14,S(c)*R);rod(b,'Rope',[P*(1-t)+Q*t-V(0,.05*4*t*(1-t),0) for t in np.linspace(0,1,7)],.009,.0058)
    target(b,(.28,.17,-.30),.115,(-.4,0,1));dummy(b,(-.28,0,.04),1.05,.3);gun(b,(.33,.055,.10),2.05,1.25);[b.ball((.44+.05*q,.024,.20+.03*(q%2)),(.024,)*3,'Iron',m=10) for q in(-1,0,1)];b.ball((-.28,.375,.045),(.056,.022,.040),'Sail',m=12);b.ball((-.28,.365,.045),(.075,.006,.052),'Sail',m=14)
    if l>1:   # a plank to walk over a pool, a rack and torches
        b.ball((-.20,.016,-.33),(.17,.008,.135),'Water',m=26);[cyl(b,'Wood',(-.42,-.02,-.33+q*.03),(-.42,.17,-.33+q*.03),.012) for q in(-1,1)];slab(b,'Plank',(-.48,.165,-.37),(-.17,.182,-.29));fin(b,'Patch',(-.17,.01,-.30),(-.15,.085,-.30),.030,.010,(0,0,1),.5);dummy(b,(.05,0,-.08),.95,-.4);rack(b,(.10,0,-.45),4,'sword');[fireb(b,(s*.35,0,.54),1.1) for s in(-1,1)]
    if l>2:   # a gate made of whale bones, and a lookout
        for s in(-1,1):rod(b,'Bone',smooth([V(s*.30,-.02,.53),V(s*.345,.20,.53),V(s*.27,.42,.53),V(s*.05,.54,.53)],12),list(np.linspace(.040,.016,12)),.0078);banner2(b,(s*.185,.435,.535),.075,.14,'Cloth',lambda u,v:np.hypot(u,v)-.018)
        cyl(b,'Rope',(-.29,.41,.53),(.29,.41,.53),.010,6);skullb(b,(0,.52,.55),1.35);X,Z=-.40,-.06;cyl(b,'Mast',(X,-.02,Z),(X,.62,Z),.024,9,.02);turn(b,'Plank',(X,.44,Z),[(0,.066),(.03,.084),(.09,.084),(.11,.076)],.0072);[turn(b,'Iron',(X,.44+k2,Z),[(0,.083),(.014,.0845)],.0058) for k2 in(.02,.078)];flagb(b,X,Z,.63,.15);[cyl(b,'Rope',(X+.04+q*.025,0,Z+.12),(X+.03+q*.025,.45,Z+.075),.006,5) for q in(-1,1)];[cyl(b,'Wood',(X+.008,.06*i+.04,Z+.115-.0055*i),(X+.066,.06*i+.04,Z+.115-.0055*i),.006,5) for i in range(7)]
    return b
def anchor(b,c,s=1,sl='Iron',tilt=0):   # a big anchor that stands on its point
    def f(q):
        P=lambda x,y,z=0:V(x*C(tilt)-y*S(tilt),x*S(tilt)+y*C(tilt),z)*s
        rod(q,sl,[P(0,.05),P(0,.44)],[.030*s,.024*s],.0072);rod(q,sl,smooth([P(-.20,.19),P(-.155,.09),P(0,.03),P(.155,.09),P(.20,.19)],15),list(np.interp(np.linspace(0,1,15),[0,.5,1],[.014,.036,.014])*s),.0072);[fin(q,sl,P(e*.165,.135),P(e*.245,.225),.045*s,.020*s,(0,0,1),.55,g=.0066) for e in(-1,1)];rod(q,'Trim' if sl=='Iron' else 'Wood',[P(-.13,.385),P(.13,.385)],.022*s,.0066);[q.ball(P(e*.135,.385),(.026*s,)*3,'Gold',m=10) for e in(-1,1)];rod(q,sl,[P(.048*C(a),.49+.048*S(a)) for a in np.linspace(0,2*np.pi,19)],.013*s,.0060)
        W=[P(.03*C(a)*1.25,.12+.018*a,.034*S(a)) for a in np.linspace(0,14,50)];rod(q,'Rope',W,.0095*s,.0056)
    q=Bag();f(q);join(b,q,V(*c))
def mon(l):
    b=Bag();y=0
    for i in range(l if l<3 else 2):r=.54-.115*i;turn(b,('Stone2','Stone')[i%2],(0,y,0),[(0,r),(.060,r-.004),(.070,r-.020)],.0094,.007,.28,9);y+=.070
    if l==1:anchor(b,(0,y-.02,0),1.0);chest(b,(.27,y,.14),.95,False);kegs(b,(-.32,y,.05),1)
    elif l==2:
        b.ball((0,y,-.02),(.33,.105,.24),'Gold',m=34);chest(b,(0,y+.055,.03),1.9);q=np.random.RandomState(4);[b.ball((C(a)*.31*k,y+.105*(1-k*k)**.5+.008,-.02+S(a)*.225*k),(.016,.016,.016),('Gem','Gem2','Gold','Gold')[i%4],m=8) for i,(a,k) in enumerate(zip(q.rand(26)*6.28,.55+.42*q.rand(26)))];anchor(b,(-.24,y+.03,-.16),.88,'Iron',.22);[fireb(b,(s*.40,.07,.25),1.15) for s in(-1,1)]
    else:   # a golden octopus on a treasure hill
        turn(b,'Water',(0,.066,0),[(0,.415),(.012,.410)],.0100) if 0 else None;b.ball((0,y,0),(.30,.13,.27),'Gold',m=34);c=V(0,y+.31,0);b.add(lambda p:sm(.05,ell(p,c+V(0,.11,-.02),(.150,.170,.150)),ell(p,c+V(0,-.03,.02),(.115,.095,.110))),c-V(.18,.14,.19),c+V(.18,.31,.17),'Kraken',.0092,None,.26)
        for e in(-1,1):b.ball(c+V(e*.066,.035,.115),(.040,.044,.030),'White',(e*.3,0,1),m=16);b.ball(c+V(e*.070,.032,.140),(.018,.022,.012),'Dark',(e*.3,0,1),m=10);b.ball(c+V(e*.076,.044,.150),(.006,)*3,'White',m=6)
        rod(b,'Dark',[c+V(-.030,-.030,.128),c+V(0,-.043,.134),c+V(.030,-.030,.128)],.006,.0050);[b.ball(c+V(x,yy,zz),(r,r,r*.35),'Sucker',(x,yy-.1,zz),m=10) for x,yy,zz,r in((.07,.22,.075,.018),(-.05,.245,.075,.014),(-.09,.18,.09,.016))]
        # a captain's hat
        h0=c+V(0,.235,-.02);b.add(lambda p:sm(.02,ell(p,h0+V(0,.030,0),(.105,.075,.085)),np.maximum(ell(p,h0+V(0,.0,.0),(.205,.024+.0,.115)),-9)),h0-V(.23,.04,.14),h0+V(.23,.13,.14),'Sail',.0080,None,.28);[rod(b,'Gold',smooth([h0+V(-.20,.012,q*.02),h0+V(0,.012,q*.118),h0+V(.20,.012,q*.02)],11),.008,.0056) for q in(-1,1)];skullb(b,h0+V(0,.040,.092),.55)
        T=[(-1,.55),(1,.55),(-1,-.2),(1,-.2)]
        for i,(sx,sz) in enumerate(T):up=i<2;P=[(sx*.05,y+.22,.04*sz),(sx*.19,y+.13,.13*sz/.55 if up else sz*.7),(sx*.30,y+.10 if up else y+.02,.20 if up else -.24),(sx*.40,y+.22 if up else -.0+.02+.09,.24 if up else -.30),(sx*.37,y+.35 if up else .13,.25 if up else -.38),(sx*.29,y+.37 if up else .20,.25 if up else -.36)];tentacle(b,P,.060,face=(-sx,-.2,.4) if up else (0,.2,-1),n=10)
        chest(b,(0,y+.055,.245),1.15);sword(b,(-.365,y+.30,.27),(-.31,y+.62,.27) if 0 else (-.33,y+.58,.27),1.5) if 0 else None;b.ball((.28,y+.385,.255),(.040,)*3,'Gem',m=14);q=np.random.RandomState(4);[b.ball((C(a)*.285*k,y+.130*(1-k*k)**.5+.006,S(a)*.255*k),(.015,)*3,('Gem','Gem2','Gold')[i%3],m=8) for i,(a,k) in enumerate(zip(q.rand(18)*6.28,.70+.27*q.rand(18)))];[fireb(b,(s*.42,.07,.02),1.2) for s in(-1,1)];anchor(b,(-.20,y-.02,-.20),.80,'Iron',.35)
    pebbles(b,[(.03,.61,.045)]);return b
BUILDS=[('hall','Shipwreck Hall',hall,N,('gunner',.12,.50)),('work','Workshop',work,N,('starter',.14,.30)),('market','Market',market,N,('starter',.17,.46)),('yard','Training yard',yard,N,('captain',.03,.24)),('mon','Monument',mon,N,('starter',.26,.58))]
if __name__=='__main__':publish_builds(BUILDS,'pirate')
