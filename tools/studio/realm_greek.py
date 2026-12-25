"""Greek and Roman: the starter outfit and four costumes"""
from bean import *
def barearms(b):b.add(lambda p:arm(ax(p),-.003),(-.42,WY-.03,-.10),(.42,SY+.07,.11),'Skin',.0070,armw,.2)
def skirt(b,slot,low,top=HEM+.11,flare=.10,pleat=12,amp=.0045,g=.006,trim=None,gap=None,keep=.18):
    def f(p):
        k=np.clip((top-.02-p[...,1])/(top-.02-low),0,1);r=1+flare*k;d=np.maximum(np.maximum(boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.06],-1),TC,(TR[0]+g,.2,TR[2]+g),2.2),p[...,1]-top),low-p[...,1])+amp*np.sin(np.arctan2(p[...,0],p[...,2])*pleat)*k
        return np.maximum(d,gap(p)) if gap else d
    w=lambda v:legw(v)*.30
    b.add(f,(-.31,low-.02,-.30),(.31,top+.01,.30),slot,.0072,w,keep)
    if trim:b.add(lambda p:both(f(p)-.006,abs(p[...,1]-low-.030)-.013,.007),(-.32,low,-.31),(.32,low+.06,.31),trim,.0064,w,.2)
    return f
def sandals(b,strap,high=.150):
    pants(b,'Skin',-.004,.06);shoes(b,'Skin');X=LX*1.04
    def st(p):
        z=ax(p);d=shoef(p,.007);a=both(d,np.minimum(abs(z[...,1]-.055-(z[...,2]-.02)*.9)-.010,np.minimum(abs(z[...,2]-.085)-.012,abs(z[...,0]-X)-.010)),.004);a=np.maximum(a,.02-z[...,1]);leg=cone(z,(LX,.10,0),(LX,.2,0),LR*1.06,LR*1.06);return np.minimum(a,both(leg,np.minimum(abs(z[...,1]-high)-.009,abs(z[...,1]-high+.038)-.009),.004))
    b.add(st,(-.20,.015,-.12),(.20,high+.02,.18),strap,.0056,legw,.3)
def tube(P,r):
    r=r if hasattr(r,'__len__') else [r]*len(P);return lambda p:np.minimum.reduce([cone(p,a,c,x,y) for a,c,x,y in zip(P[:-1],P[1:],r[:-1],r[1:])])
def box(P,m):P=np.array(P);return P.min(0)-m,P.max(0)+m
def sash(p,lo=.0):return p[...,0]*.62+(p[...,1]-.405-lo)*.78      # above 0: from the right hip up to the left shoulder
def starter():
    b=Bag();sandals(b,'Sandals');barearms(b);shirt(b,'Tunic',sleeve=.125,hem=HEM);skirt(b,'Tunic',.150,trim='Trim',pleat=14,amp=.0055)
    b.add(lambda p:(lambda z:both(arm(z,.013),abs(along(z)+.128)-.011,.006))(ax(p)),(-.36,EY2-.03,-.10),(.36,SY+.06,.10),'Trim',.0060,armw,.2)
    b.add(lambda p:both(sm(.03,core(ax(p))-.024-.0030*np.sin(sash(p)*150),both(arm(ax(p),.022),along(ax(p))+.150,.01)),abs(sash(p))-.052,.012),(-.30,HEM+.0,-.27),(.33,NK+.06,.28),'Sash',.0066,None,.25)
    y=HEM+.055;b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.030,abs(p[...,1]-y)-.013,.012)+.0035*np.sin(np.arctan2(p[...,0],p[...,2])*34+p[...,1]*170),(-.28,y-.03,-.26),(.28,y+.03,.26),'Rope',.0056,None,.35)
    zz=fr(.05,y)+.028;T=[(.045,y,zz+.008),(.058,y-.045,zz+.012),(.050,y-.105,zz+.010)];b.add(tube(T,[.012,.009,.013]),*box(T,.03),'Rope',.0050,None,.35);T=[(.045,y,zz+.008),(.082,y-.040,zz+.006),(.092,y-.085,zz+.004)];b.add(tube(T,[.012,.009,.013]),*box(T,.03),'Rope',.0050,None,.35)
    # clay jar on the back, with olive branches
    z=bk(0,TC[1]+.02)-.095;c=TC[1]+.0
    jar=lambda p:cut(sm(.03,ell(p,(0,c,z),(.112,.120,.092)),cone(p,(0,c+.09,z),(0,c+.165,z),.050,.040),cone(p,(0,c-.125,z),(0,c-.10,z),.050,.040),both(cone(p,(0,c+.175,z),(0,c+.186,z),.064,.066),abs(p[...,1]-c-.180)-.013,.008)),cone(p,(0,c+.13,z),(0,c+.22,z),.034,.040),.004)
    b.add(jar,(-.13,c-.19,z-.11),(.13,c+.21,z+.11),'Jar',.0062,None,.25);b.add(lambda p:both(jar(p)-.004,np.minimum(abs(p[...,1]-c-.055)-.010,abs(p[...,1]-c+.050)-.010),.004),(-.14,c-.08,z-.11),(.14,c+.08,z+.11),'JarBand',.0056,None,.25)
    b.add(lambda p:both(jar(p)-.0045,(abs(p[...,1]-c-.002+.018*np.sign(np.sin(p[...,0]*105))*np.clip(abs(np.sin(p[...,0]*105))*3,0,1))-.0075)*.7,.003),(-.14,c-.035,z-.11),(.14,c+.04,z+.02),'JarBand',.0044,None,.4)
    for s in(-1,1):T=[(s*.040,c+.165,z),(s*.100,c+.160,z),(s*.122,c+.115,z),(s*.095,c+.062,z)];b.add(tube(T,.014),*box(T,.03),'Jar',.0056,None,.3)
    b.add(lambda p:both(core(ax(p))-.030,abs(p[...,0]*-.62+(p[...,1]-.40)*.78)-.013,.006),(-.28,HEM+.02,-.27),(.28,NK+.0,.27),'Sandals',.0062,None,.25)
    for j,(dx,dz,h) in enumerate(((-.03,-.01,.10),(.035,.0,.13),(.0,-.03,.08))):
        A=V(dx*.4,c+.17,z);B=V(dx*2.0,c+.19+h,z+dz*2);T=[A,B];b.add(tube(T,.006),*box(T,.02),'Olive',.0042,None,.4)
        for i in range(5):
            t=.25+i*.18;m=A+(B-A)*t;s=(-1)**i;e=m+V(s*.045,.030,.012*(i%3-1));n=(e-m)/np.linalg.norm(e-m);b.ball((m+e)/2+n*.008,(.030,.012,.010),'Olive',(0,1,0),m=10) if False else b.add(lambda p,m=m,e=e:cone(p*V(1,1,1),m,(m+e)/2,.005,.014)*.9 if False else np.minimum(cone(p,m,(m+e)/2,.004,.0135),cone(p,(m+e)/2,e,.0135,.003)),*box([m,e],.02),'Olive',.0046,None,.45)
        b.ball(A+(B-A)*.55+V(.014,.0,-.012),(.012,.015,.012),'Olives',m=10)
    return b
def wreath(b,y,R=1.23,n=9):
    def f(p):
        z=ax(p);d=9;pts=[]
        for i in range(n):
            a=.26+i*(np.pi-.46)/(n-1);c=V(np.sin(a)*HR[0]*R,y+.012*np.cos(a),np.cos(a)*HR[2]*R);pts.append(c);t=V(-np.cos(a),0,np.sin(a))
            for up in(1,-1):e=c+t*.058+V(np.sin(a)*.026,up*.034,np.cos(a)*.026);m=(c+e)/2;d=np.minimum(d,np.minimum(cone(z,c,m,.006,.0165),cone(z,m,e,.0165,.003)))
        return np.minimum(d,tube(pts,.0085)(z))
    b.add(f,(-.31,y-.08,-.30),(.31,y+.08,.31),'Laurel',.0052,None,.35)
def senator():
    b=Bag();sandals(b,'Sandals');barearms(b);shirt(b,'Tunic',sleeve=.115);skirt(b,'Tunic',.070,pleat=16,amp=.0055,flare=.13);wreath(b,HC[1]+.165)
    fold=lambda p:.0055*np.sin(sash(p,0)*120+p[...,0]*14)
    def toga(p):
        z=ax(p);k=np.clip((HEM+.09-p[...,1])/.24,0,1);r=1+.15*k;low=boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.08],-1),TC,(TR[0]+.022,.2,TR[2]+.022),2.2);body=np.where(p[...,1]>TC[1],core(z)-.034,np.minimum(core(z)-.034,low));left=both(arm(z,.026),np.maximum(along(z)+.090,-p[...,0]),.02);d=su(body,left,.03);d=np.maximum(d,p[...,1]-(NK+.010-p[...,2]*.10))
        return d+fold(p)
    edge=lambda p:sash(p,-.045)
    b.add(lambda p:cut(cut(toga(p),edge(p),.008),p[...,1]-.105-.12*np.clip(-p[...,0]+.02,0,.3),.008),(-.31,.09,-.31),(.36,NK+.07,.31),'Toga',.0060,None,.3)
    b.add(lambda p:both(toga(p)-.006,np.maximum(abs(edge(p)-.014)-.016,.11-p[...,1]),.007),(-.31,.10,-.31),(.36,NK+.08,.31),'Stripe',.0062,None,.22)
    # gold clasp and a scroll in the hand
    z=fr(.145,NK-.045)+.030;b.ball((.150,NK-.050,z),(.034,.034,.018),'Laurel',(.45,.1,1),np.pi*.6);b.ball((.153,NK-.049,z+.013),(.018,.018,.012),'Stripe',(.45,.1,1),np.pi*.6)
    x,y,zh=HAND;x=-x;T=[(x+.02,y-.045,zh+.075),(x+.02,y+.135,zh+.075)];b.add(lambda p:both(cone(p,T[0],T[1],.034,.034),abs(p[...,1]-y-.045)-.085,.004),*box(T,.05),'Paper',.0056,1.,.25);b.add(tube([(T[0][0],y-.066,T[0][2]),(T[0][0],y+.156,T[0][2])],.014),(x-.02,y-.09,zh+.04),(x+.06,y+.18,zh+.11),'Laurel',.0052,1.,.3);b.add(lambda p:both(cone(p,T[0],T[1],.037,.037),abs(p[...,1]-y-.045)-.012,.004),*box(T,.05),'Stripe',.0052,1.,.3)
    return b
def legion():
    b=Bag();sandals(b,'Leather');barearms(b);shirt(b,'Tunic',sleeve=.105);skirt(b,'Tunic',.165,pleat=10,g=.0,flare=.08)
    a=lambda p:np.arctan2(p[...,0],p[...,2]);n=13
    skirt(b,'Leather',.150,HEM+.075,.13,0,0,.020,gap=lambda p:(.028-abs(((a(p)*n/(2*np.pi))%1)-.5)*2*np.pi/n*.24)*1.0,keep=.25)
    for i in range(n):
        t=(i+.5-n/2)*2*np.pi/n;t=i*2*np.pi/n+np.pi/n*0;rx,rz=(TR[0]+.020)*1.105,(TR[2]+.020)*1.17;s,c=np.sin(t),np.cos(t);k=(abs(s)**2.2/rx**2.2+abs(c)**2.2/rz**2.2)**(-1/2.2);b.ball((s*k,.180,c*k),(.0135,)*3,'Gold',(s,0,c),np.pi*.55,10,.25)
    # steel bands
    H0=(NK-HEM-.045)/5
    plate=lambda p:core(ax(p))-.022-.015*abs(np.sin((p[...,1]-HEM-.045)/H0*np.pi))**.6
    b.add(lambda p:np.maximum(np.maximum(plate(p),HEM+.045-p[...,1]),p[...,1]-(NK-.002-p[...,2]*.10)),(-.28,HEM+.03,-.27),(.28,NK+.05,.28),'Armor',.0056,None,.38)
    def sh(p):z=ax(p);d=ell(z,(SX+.022,SY-.020,0),(.100,.098,.096));return np.maximum(d-.011*abs(np.sin(((z[...,1]-SY)*.75-(z[...,0]-SX)*.66)/.040*np.pi))**.6,-((z[...,1]-SY)+.75*(z[...,0]-SX-.02)+.050))
    b.add(sh,(-.34,SY-.10,-.12),(.34,SY+.10,.12),'Armor',.0052,.4,.5);belt(b,HEM+.040,'Leather','Gold',.022,.038);z=fr(0,NK-.05)+.036
    for s in(-1,1):
        for y in(NK-.055,NK-.125):b.ball((s*.028,y,fr(.028,y)+.034),(.015,.015,.010),'Gold',m=10,end=np.pi*.6)
    b.add(lambda p:both(sm(.02,core(ax(p))-.030,p[...,1]*0+1),abs(p[...,1]-NK+.006+p[...,2]*.10)-.026,.018),(-.29,NK-.06,-.27),(.29,NK+.05,.29),'Scarf',.0066,None,.22)
    # helmet
    cy=HC[1]+HR[1]*.34;dome=lambda p,g=0:ell(p,(0,cy-.02,-.008),(HR[0]*1.17+g,TOP-cy+.055+g,HR[2]*1.18+g))
    b.add(lambda p:cut(dome(p),p[...,1]-cy,.01),(-.27,cy-.02,-.26),(.27,TOP+.06,.26),'Helmet',.0070,None,.2);b.add(lambda p:both(dome(p,.010),np.maximum(abs(p[...,1]-cy-.022)-.022,-9),.008),(-.28,cy-.02,-.27),(.28,cy+.06,.27),'Gold',.0062,None,.22)
    b.add(lambda p:both(ell(p,(0,cy+.040,.05),(HR[0]*1.32,.026,HR[2]*1.40)),.06-p[...,2],.008),(-.29,cy,.04),(.29,cy+.08,.33),'Gold',.0060,None,.25)
    b.add(lambda p:both(ell(p,(0,HC[1]+.01,-.03),(HR[0]*1.25,HR[1]*.95,HR[2]*1.35)),np.maximum(p[...,2]+.07,np.maximum(p[...,1]-cy-.01,HC[1]-.075-p[...,1])),.01),(-.27,HC[1]-.09,-.30),(.27,cy+.03,-.05),'Helmet',.0070,None,.2)
    def ck(p):z=ax(p);return both(both(core(z)-.022,ell(z,(HR[0]*1.02,EY-.045,.085),(.10,.135,.070)),.008),-(z[...,2]-.012),.006)
    b.add(ck,(-.26,EY-.19,.0),(.26,cy+.02,.19),'Helmet',.0058,None,.28)
    def cr(p):r=np.hypot(p[...,1]-cy+.01,p[...,2]*1.12+.01);t=np.arctan2(p[...,2]+.01,p[...,1]-cy+.01);R=TOP-cy+.050;return np.maximum(np.maximum(np.maximum(R-r,r-R-.120-.008*np.sin(t*44)),abs(p[...,0])-.034+.05*np.clip(r-R-.08,0,1)),np.maximum(t-1.05,-1.75-t)*.25)*.8
    b.add(cr,(-.05,cy-.12,-.40),(.05,TOP+.21,.33),'Crest',.0060,None,.35);b.add(lambda p:both(dome(p,.024),abs(p[...,0])-.020,.006),(-.03,cy+.05,-.29),(.03,TOP+.10,.29),'Gold',.0058,None,.25)
    # big curved shield on the back
    c=TC[1]+.005;z=bk(0,c)-.050;sf=lambda p,g=0:np.maximum(np.maximum(abs(p[...,2]-z-1.5*p[...,0]**2+.022)-.013-g,(abs(p[...,0]/(.172+g))**7+abs((p[...,1]-c)/(.205+g))**7+1e-12)**(1/7)*.17-.17),-9)
    b.add(sf,(-.20,c-.23,z-.06),(.20,c+.23,z+.07),'Shield',.0066,None,.22);b.add(lambda p:cut(sf(p,.010),(abs(p[...,0]/.158)**7+abs((p[...,1]-c)/.190)**7+1e-12)**(1/7)*.16-.16,.003),(-.21,c-.24,z-.08),(.21,c+.24,z+.08),'Gold',.0058,None,.25);b.ball((0,c,z-.036),(.050,.050,.034),'Gold',(0,0,-1),np.pi*.55)
    for s in(-1,1):
        for k in(-1,1):
            for i in range(3):T=[(s*.045,c+k*(.030+i*.022),z-.036),(s*(.085+.018*(2-i)),c+k*(.055+i*.034),z-.034+.010*(2-i)*.6),(s*(.118-.012*i),c+k*(.095+i*.034),z-.026)];b.add(tube(T,[.009,.011,.004]),*box(T,.02),'Gold',.0052,None,.3)
    return b
def gorgon():
    b=Bag();shoes(b,'Boots');barearms(b);shirt(b,'Dress',sleeve=.150)
    def scale(p):t=np.arctan2(p[...,0],p[...,2])*13;h=p[...,1]/.036;return .0052*np.cos(t+np.pi*np.floor(h))*np.sin((h%1)*np.pi)
    f=lambda p:0
    def rb(p):k=np.clip((HEM+.09-p[...,1])/.25,0,1);r=1+.13*k;return np.maximum(np.maximum(boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.06],-1),TC,(TR[0]+.007,.2,TR[2]+.007),2.2),p[...,1]-HEM-.11),.050-p[...,1])-scale(p)
    b.add(rb,(-.29,.04,-.28),(.29,HEM+.12,.28),'Scales',.0062,lambda v:legw(v)*.2,.4);b.add(lambda p:both(rb(p)-.009,abs(p[...,1]-.066)-.018,.008),(-.30,.03,-.29),(.30,.10,.29),'Gold',.0066,None,.2);belt(b,HEM+.075,'Gold','Gold',.018,.026,gem='Gem')
    # gold collar with drops
    b.add(lambda p:both(core(ax(p))-.024,np.maximum(p[...,1]-NK-.006+p[...,2]*.10,NK-.060-.022*np.cos(np.arctan2(p[...,0],p[...,2])*12)-p[...,1]),.008),(-.29,NK-.11,-.27),(.29,NK+.05,.29),'Gold',.0060,None,.28);z=fr(0,NK-.05)+.024;b.ball((0,NK-.055,z),(.026,.030,.016),'Gem',end=np.pi*.6)
    # snake bracelets
    for s in(-1,1):
        P=[];D0=V(WX-EX2,WY-EY2,.034);D0/=np.linalg.norm(D0);u=np.cross(D0,V(0,0,1));u/=np.linalg.norm(u);v=np.cross(D0,u);A=V(EX2,EY2,-.012)
        for i in range(26):t=i/25;a=t*2*np.pi*2.2;r=.057+.004*(1-t);q0=A+D0*(.012+.085*t)+(u*np.cos(a)+v*np.sin(a))*r;P.append(V(s*q0[0],q0[1],q0[2]))
        b.add(tube(P,[.011]*24+[.012,.016]),*box(P,.03),'Gold',.0054,1.,.3)
    # snakes for hair
    b.add(lambda p:capcut(p,.56,.42,.004)-scale(p*V(1,1,1))*.8,(-.27,NK-.05,-.26),(.27,TOP+.06,.26),'Snakes',.0066,None,.3)
    S=[]
    for i in range(5):t=(i-2)/2;S.append((V(t*.115,TOP-.045-.03*t*t,.075),V(t*.75+.12*(-1)**i,1.0,.55),i))
    for i in range(6):t=(i-2.5)/2.5;S.append((V(t*.165,TOP-.065-.05*t*t,-.055),V(t*1.1,1.0,-.45+.25*(-1)**i),i+7))
    for s in(-1,1):S+=[(V(s*.190,HC[1]+.080,-.01),V(s*1.2,.10,.35),3),(V(s*.198,HC[1]-.010,-.03),V(s*1.2,-.55,.25),6),(V(s*.120,HC[1]+.02,-.185),V(s*.7,-.1,-1.1),9),(V(s*.13,HC[1]-.115,-.175),V(s*.8,-.7,-.8),12)]
    S+=[(V(0,HC[1]+.09,-.195),V(.1,.35,-1.1),4),(V(0,HC[1]-.07,-.205),V(-.1,-.45,-1.1),5)]
    for c,n,k in S:
        n=n/np.linalg.norm(n);u=np.cross(n,V(.2,.3,1));u/=np.linalg.norm(u);L=.150+.022*(k%3);P=[]
        for i in range(9):t=i/8;P.append(c-n*.02+n*(L*t)+u*.026*np.sin(t*5.2+k*1.7)*(.3+t)+V(0,.050*t*t,0)+V(0,0,.030*t*t))
        h=P[-1]-P[-2];h=h*.5+V(0,0,.030);h/=np.linalg.norm(h);e=P[-1]+h*.022;b.add(lambda p,P=P,e=e,h=h:su(tube(P,[.031-.010*i/8 for i in range(9)])(p),cone(p,P[-1],P[-1]+h*.040,.031,.021),.018),*box(P+[e+h*.03],.045),'Snakes',.0072,None,.18)
        r=np.cross(h,V(0,1,0));r/=np.linalg.norm(r);up=np.cross(r,h)
        for s in(-1,1):q0=P[-1]+h*.018+r*s*.021+up*.018;b.ball(q0,(.0105,)*3,'SnakeEyes',m=10);b.ball(q0+h*.006+r*s*.004+up*.003,(.0055,.0075,.0055),'Eyes',m=8)
        T=[P[-1]+h*.055,P[-1]+h*.085];b.add(tube(T,[.0045,.003]),*box(T,.012),'Tongue',.0040,None,.5)
    return b
def minotaur():
    b=Bag();S='Fur';fur=lambda p:.0050*np.sin(p[...,0]*70+p[...,1]*30)*np.sin(p[...,1]*62)*np.sin(p[...,2]*70+1);op=lambda p:ell(p,(0,HC[1]-.030,.24),(HR[0]*.84,HR[1]*.60,.26));hd=lambda p:ell(p,(0,HC[1]+.012,-.012),(HR[0]*1.19,HR[1]*1.12,HR[2]*1.24))
    shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.005);shoes(b,'Hooves',g=.004)
    b.add(lambda p:cut(sm(.05,hd(p),both(core(ax(p))-.028,abs(p[...,1]-NK)-.07,.02),ell(p,(0,TOP-.055,HR[2]*.92),(.125,.078,.125)),ell(p,(0,TOP-.075,HR[2]*1.35),(.100,.062,.070)))+fur(p),op(p),.014),(-.29,NK-.09,-.29),(.29,TOP+.06,.42),S,.0072,None,.22)
    b.add(lambda p:ell(p,(0,TOP-.075,HR[2]*1.46),(.098,.060,.062)),(-.11,TOP-.15,.20),(.11,TOP,.36),'Snout',.0062,None,.25);nz=HR[2]*1.46+.055
    for s in(-1,1):b.ball((s*.042,TOP-.062,nz-.008),(.016,.021,.012),'Hooves',(s*.35,.15,1),np.pi*.6,12)
    R=[(.034*np.sin(a),TOP-.128+.036*np.cos(a),nz-.004) for a in np.linspace(.35,2*np.pi-.35,18)];b.add(tube(R,.0095),*box(R,.02),'Gold',.0046,None,.35)
    # angry eyes with heavy brows
    for s in(-1,1):
        c=V(s*.105,TOP+.000,HR[2]*.93);b.ball(c,(.034,.034,.030),'Glow',(s*.4,.2,1),np.pi*.62,18);b.ball(c+V(s*.006,-.004,.026),(.012,.017,.008),'Eyes',(s*.2,0,1),np.pi*.6,12);T=[c+V(-s*.050,.012,.030),c+V(s*.036,.044,.012)];b.add(tube(T,[.017,.013]),*box(T,.03),'Mane',.0052,None,.3)
        E0=[V(s*.225,TOP-.085,-.02),V(s*.300,TOP-.115,.0),V(s*.345,TOP-.150,.01)];b.add(tube(E0,[.030,.036,.008]),*box(E0,.05),S,.0062,None,.25);E1=[e+V(0,.0,.018) for e in E0];b.add(tube(E1,[.014,.022,.004]),*box(E1,.04),'Snout',.0056,None,.3)
        H0=[V(s*.165,TOP-.015,-.01),V(s*.265,TOP+.020,.0),V(s*.345,TOP+.085,.015),V(s*.365,TOP+.175,.035),V(s*.335,TOP+.250,.055)];b.add(lambda p,H0=H0:sm(.02,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(H0[:-1],H0[1:],(.052,.047,.038,.024),(.047,.038,.024,.005))]),*box(H0,.06),'Horns',.0060,None,.22);b.add(tube([H0[0]*.75+H0[1]*.25,H0[0]*.35+H0[1]*.65],[.060,.057]),*box(H0[:2],.07),'Gold',.0060,None,.25)
    b.add(lambda p:sm(.03,ell(p,(0,TOP+.025,.06),(.070,.050,.085)),ell(p,(0,TOP+.0,-.10),(.075,.060,.12)),ell(p,(0,HC[1]+.06,-.215),(.090,.20,.060)),both(core(ax(p))-.052,abs(p[...,1]-NK+.005)-.045,.03))+.010*np.sin(p[...,0]*58+p[...,1]*22)*np.sin(p[...,1]*48)*np.sin(p[...,2]*52+.6),(-.33,NK-.10,-.33),(.33,TOP+.10,.31),'Mane',.0072,None,.28)
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.0175,ell(ax(p),(.068,TC[1]+.030,z0),(.092,.075,.10)),.006),(-.2,.25,.03),(.2,NK,.27),'Snout',.0060,None,.25)
    a=lambda p:np.arctan2(p[...,0],p[...,2]);n=11;skirt(b,'Leather',.145,HEM+.070,.15,0,0,.022,gap=lambda p:(.024-abs(((a(p)*n/(2*np.pi))%1)-.5)*2*np.pi/n*.24),keep=.25);belt(b,HEM+.055,'Gold','Gold',.026,.036,gem='Gem');cuffs(b,'Gold',1.45,.030,.030)
    # double axe on the back
    c=V(.0,TC[1]+.055,bk(0,TC[1])-.085);d=V(.50,.866,0);e=V(-.866,.50,0);T=[c-d*.29,c+d*.27];b.add(tube(T,.016),*box(T,.03),'Leather',.0058,None,.3)
    hc=c+d*.150
    def blade(p):x=(p-hc)@d;y=(p-hc)@e;r=abs(y);return np.maximum(np.maximum(np.maximum(abs(x)-(.030+.105*np.clip((r-.02)/.13,0,1)**1.5),np.hypot(x,np.maximum(r-.0,0)*1.0)-.170),.0-r),abs(p[...,2]-c[2])-.018*np.clip(1.25-r/.165,.12,1))*.8
    b.add(blade,hc-.19*V(1,1,.18),hc+.19*V(1,1,.18),'Gold',.0052,None,.3);b.ball(hc,(.034,.034,.034),'Gem');b.ball(T[0],(.024,)*3,'Gold')
    b.add(lambda p:both(core(ax(p))-.030,abs(p[...,0]*.62+(p[...,1]-.40)*.78)-.014,.006),(-.29,HEM+.05,-.27),(.29,NK-.0,.27),'Leather',.0062,None,.25);return b
FIT=[dict(id='starter',name='Olive Picker',tier='Starter',cost=0,hat=0,hands=1,make=starter,colors=dict(Tunic='#f3ead6',Sash='#c4613a',Trim='#3f6fb0',Rope='#d9b77a',Sandals='#8a5a34',Soles='#5a3a22',Jar='#c8743a',JarBand='#3a2a24',Olive='#7f9a4a',Olives='#4a3a5a')),
 dict(id='senator',name='Senator',tier='Common',cost=1,hat=0,hands=1,make=senator,colors=dict(Toga='#fbf7ee',Tunic='#e6dcc8',Stripe='#7a2f8a',Laurel='#e3b341',Paper='#f0dfb8',Sandals='#a87a3a',Soles='#5a3a22')),
 dict(id='legion',name='Legionary',tier='Rare',cost=2,hat=1,hands=1,make=legion,colors=dict(Armor='#a9b2bc',Helmet='#a9b2bc',Crest='#c8372f',Gold='#e0ab3a',Tunic='#b5302a',Scarf='#c8372f',Leather='#7a4a2a',Shield='#b5302a',Soles='#3f2a1c')),
 dict(id='gorgon',name='Gorgon',tier='Epic',cost=3,hat=2,hands=1,make=gorgon,colors=dict(Snakes='#5fa84a',SnakeEyes='#ffd23a',Tongue='#d8374a',Dress='#1f6f62',Scales='#2f9a7a',Gold='#e3b341',Gem='#b03fc0',Boots='#e3b341',Soles='#8a6420')),
 dict(id='minotaur',name='Minotaur Suit',tier='Legendary',cost=4,hat=2,hands=0,make=minotaur,colors=dict(Fur='#8a5230',Mane='#3a2218',Snout='#d9a878',Horns='#f3e6cb',Gold='#e3b341',Glow='#ffcf3a',Gem='#d63a2c',Leather='#5a3220',Hooves='#2f2320',Soles='#1c1412'))]
if __name__=='__main__':
    import sys;o=[]
    for f in FIT:
        if len(sys.argv)>1 and f['id'] not in sys.argv[1:]:continue
        d=f['make']().save();o.append({**{k:v for k,v in f.items() if k!='make'},'mesh':d});print(f['id'],d['t'],[s for s in d['slots'] if s not in f['colors']],flush=True)
    json.dump(o,open('beans/greek.json','w'));print(os.path.getsize('beans/greek.json')//1024,'KB')
