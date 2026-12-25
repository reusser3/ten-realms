"""Viking"""
from wear import *
def fisher():
    b=Bag();pants(b,'Pants',.006);shoes(b,'Boots',cuff='Wool');kn=lambda p:.0022*np.sin(ang(p)*60)*abs(np.sin(p[...,1]*120+np.sin(ang(p)*30)*.9))
    b.add(lambda p0:(lambda p:np.maximum(np.maximum(su(core(p)-.014,arm(p,.012),.035)-kn(p0),HEM-.015-p[...,1]),np.maximum(p[...,1]-NK+p[...,2]*.10,np.where(p[...,0]>SX,along(p)+.010,-9))))(ax(p0)),(-.42,HEM-.03,-.26),(.42,NK+.05,.28),'Sweater',.0062,armw,.26)
    zz=lambda p,y,h,n:abs(p[...,1]-y-h*(abs(((ang(p)*n/np.pi)%1)-.5)*4-1))
    b.add(lambda p:both(core(ax(p))-.0185,zz(p,TC[1]+.055,.017,9)-.0085,.004),(-.27,TC[1]+.02,-.27),(.27,TC[1]+.09,.27),'Pattern',.0056,None,.35);b.add(lambda p:both(core(ax(p))-.0185,np.minimum(abs(p[...,1]-TC[1]-.005)-.006,abs(p[...,1]-TC[1]-.105)-.006),.003),(-.27,TC[1]-.02,-.27),(.27,TC[1]+.13,.27),'Pattern',.0054,None,.35)
    b.add(lambda p:both(core(ax(p))-.024-.004*np.cos(ang(p)*34),abs(p[...,1]-HEM-.004)-.022,.012),(-.28,HEM-.04,-.27),(.28,HEM+.04,.27),'Wool',.0058,None,.3);ring(b,'Wool',NK+.004,.036,.030,.28);cuffs(b,'Wool',1.32,.020,.022);strap(b,'Rope',-1,.034,.012,HEM+.01)
    # a huge salmon on the back
    z=bk(0,.42)-.080;A=V(-.200,.235,z);C=V(.215,.610,z);d=(C-A)/np.linalg.norm(C-A);n=V(-d[1],d[0],0);f=lambda p,g=0:spindle(p,A-d*g,C+d*g,.092+g,.66,pw=.62)
    b.add(lambda p:f(p)+.0022*np.sin((p@d)*150)*np.sin((p@n)*150),*box([A,C],.10),'Fish',.0064,None,.25);b.add(lambda p:np.maximum(f(p,.0035),(p-A)@n+.018),*box([A,C],.10),'Belly',.0062,None,.25)
    for s in(-1,1):fin(b,'Fin',A+d*.045,A-d*.085+n*s*.085,.034,.010,(0,0,1),.5)
    fin(b,'Fin',(A+C)/2-d*.075+n*.075,(A+C)/2-d*.055+n*.135+d*-.05,.045,.010,(0,0,1),.5);fin(b,'Fin',(A+C)/2+d*.07-n*.02+V(0,0,-.055),(A+C)/2-d*.045-n*.045+V(0,0,-.075),.028,.007,(0,.2,1),.5)
    e=C-d*.085+n*.016;b.ball(e+V(0,0,-.040),(.022,.022,.014),'Eyewhite',(0,0,-1),m=14);b.ball(e+V(0,0,-.050),(.012,.012,.008),'Eyes',(0,0,-1),m=10);G=[C-d*.125+n*.050+V(0,0,-.040),C-d*.150+V(0,0,-.062),C-d*.125-n*.045+V(0,0,-.040)];rod(b,'Fin',G,.007,.0050)
    for k in(-.055,.065):b.add(lambda p,k=k:both(f(p,.009),abs((p-(A+C)/2)@d-k)-.011,.005),*box([A,C],.11),'Rope',.0058,None,.3)
    # coil of rope and a hook on the hip
    c=V(-.245,HEM+.035,.03)
    for k in(0,1,2):R=[c+V(-.016*k+.006,.050*np.cos(a)*(1+.07*k),.050*np.sin(a)) for a in np.linspace(0,2*np.pi,17)];rod(b,'Rope',R,.0105,.0056)
    return b
def helm(b,shell,metal,cy=None,g=0,nose=True):
    cy=cy or HC[1]+HR[1]*.36;d=lambda p,k=0:ell(p,(0,cy-.01,-.008),(HR[0]*1.16+k,TOP-cy+.055+k,HR[2]*1.17+k));b.add(lambda p:cut(d(p),p[...,1]-cy,.01),(-.27,cy-.02,-.26),(.27,TOP+.07,.26),shell,.0070,None,.2)
    b.add(lambda p:both(d(p,.011),np.minimum(abs(p[...,1]-cy-.022)-.024,np.maximum(np.minimum(abs(p[...,0]),abs(p[...,2]))-.020,cy-p[...,1])),.008),(-.28,cy-.02,-.27),(.28,TOP+.10,.27),metal,.0060,None,.25)
    for i in range(12):a=i*np.pi/6+.26;b.ball((np.sin(a)*HR[0]*1.215,cy+.022,np.cos(a)*HR[2]*1.225-.008),(.010,.010,.010),shell,m=8)
    if nose:z=HR[2]*1.20;b.add(lambda p:cone(p*V(1,1,1.4),(0,cy+.02,z*1.4),(0,EY-.012,(fr(0,EY-.02)+.030)*1.4),.021,.015)*.75,(-.04,EY-.05,.12),(.04,cy+.06,.28),metal,.0056,None,.3)
    return cy
def maiden():
    b=Bag();pants(b,'Pants',.004);shoes(b,'Boots',cuff='Fur');legwraps(b,'Leather',.125,.185,2,1.12);barearms(b);shirt(b,'Tunic',sleeve=.150);skirt(b,'Tunic',.150,pleat=12,amp=.006,trim='Gold')
    # scale vest
    def sc(p):t=ang(p)*13;h=p[...,1]/.036;return .0062*np.cos(t+np.pi*np.floor(h))*np.sin((h%1)*np.pi)
    b.add(lambda p:np.maximum(np.maximum(core(ax(p))-.024-sc(p),HEM+.05-p[...,1]),p[...,1]-(NK-.03-p[...,2]*.10)),(-.28,HEM+.03,-.27),(.28,NK+.03,.28),'Scales',.0056,None,.32);belt(b,HEM+.055,'Leather','Gold',.024,.034,gem='Gem');furring(b,'Fur');cuffs(b,'Leather',1.36,.030,.034);cuffs(b,'Gold',1.44,.056,.008);cuffs(b,'Gold',1.44,.006,.008);armring(b,'Gold',.140,1.30,.012)
    z=fr(0,NK-.05)+.062;b.ball((0,NK-.045,z-.01),(.034,.034,.020),'Gold',end=np.pi*.6);b.ball((0,NK-.045,z+.006),(.019,.019,.012),'Gem',end=np.pi*.6)
    cy=helm(b,'Helmet','Gold')
    for s in(-1,1):
        A=V(s*HR[0]*1.19,cy+.045,.015);b.ball(A,(.022,.042,.042),'Gold',(s,0,0))
        for i in range(6):a=.10+i*.23;L=.285-.030*i;fin(b,'Wings' if i%2==0 else 'Wings2',A+V(s*.005,.010-.010*i,-.004*i),A+V(s*(.055+np.sin(a)*L*.55),np.cos(a)*L*.98,-.045-np.sin(a)*L*.60),.030,.009,(s*1,0,.55),.45,.006)
    shield(b,'Shield','Paint','Gold');rod(b,'Leather',[V(.02,HEM+.10,bk(0,.4)),V(.02,HEM+.10,bk(0,.4)-.04)],.02);return b
def berserk():
    b=Bag();F='Fur';tx=lambda p:shag(p,66,.0065);pants(b,'Pants',.010);shoes(b,'Boots',cuff=F);legwraps(b,'Leather',.125,.180,2,1.12);barearms(b);b.add(lambda p:both(core(ax(p))-.004,np.maximum(p[...,1]-NK,HEM+.04-p[...,1]),.004),(-.26,HEM+.03,-.24),(.26,NK+.02,.26),'Skin',.0070,None,.2)
    # bear skin hood
    muz=lambda p:sm(.03,ell(p,(0,TOP-.040,HR[2]*1.02),(.135,.074,.140)),ell(p,(0,TOP-.055,HR[2]*1.55),(.078,.052,.075)));hood(b,F,tx,muz,hi=.48,op=lambda p:opening(p,-.035,.86,.60));nz=HR[2]*1.55
    b.add(lambda p:ell(p,(0,TOP-.060,nz+.020),(.072,.046,.066)),(-.09,TOP-.12,nz-.06),(.09,TOP+.01,nz+.10),'Snout',.0056,None,.3);b.ball((0,TOP-.030,nz+.078),(.032,.022,.020),'Nose')
    for s in(-1,1):
        fin(b,'Tooth',(s*.050,TOP-.085,nz+.035),(s*.048,TOP-.175,nz+.030),.018,.013,(0,0,1),.5);fin(b,'Tooth',(s*.020,TOP-.092,nz+.055),(s*.020,TOP-.128,nz+.054),.010,.008,(0,0,1),.5)
        c=V(s*.095,TOP+.022,.205);b.ball(c,(.024,.024,.020),'Eyes',(s*.4,.1,1),m=14);b.ball(c+V(-.007,.009,.017),(.007,)*3,'Tooth',m=8);T=[c+V(-s*.040,.020,.020),c+V(s*.034,.046,.0)];rod(b,'Nose',T,[.015,.011]);e=V(s*.158,TOP+.040,-.01);b.ball(e,(.064,.064,.036),F,m=20);b.ball(e+V(0,-.004,.020),(.040,.040,.022),'Snout',m=16)
    # fur cloak, with paws over the shoulders
    def ck(p):k=np.clip((NK-p[...,1])/.36,0,1);r=1+.16*k;d=boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.06],-1),TC,(TR[0]+.036,.2,TR[2]+.036),2.2);return np.maximum(np.maximum(np.maximum(abs(d)-.016,p[...,1]-NK),.135+.020*abs(np.sin(ang(p)*7))-p[...,1]),p[...,2]+.01)*.9+tx(p)*.8
    b.add(ck,(-.35,.11,-.36),(.35,NK+.01,.03),F,.0070,None,.25);furring(b,F,g=.050,h=.052)
    for s in(-1,1):
        P=[V(s*.150,NK-.015,.165),V(s*.125,NK-.080,.225),V(s*.110,NK-.135,.238)];b.add(lambda p:sm(.02,*[cone(p,x,y,r,q0) for x,y,r,q0 in zip(P[:-1],P[1:],(.046,.040),(.040,.044))])+tx(p)*.7,*box(P,.06),F,.0060,None,.28)
        for i in(-1,0,1):fin(b,'Tooth',P[-1]+V(i*.022,-.026,.020),P[-1]+V(i*.024,-.066,.026),.010,.009,(0,0,1),.6)
    # blue war paint, belt, wrist guards
    b.add(lambda p:both(core(p)-.0075,np.minimum(abs(p[...,0]*.8+p[...,1]-TC[1]-.030)-.011,abs(p[...,0]*.8+p[...,1]-TC[1]+.010)-.011),.003),(-.13,HEM+.10,.12),(.13,NK-.05,.26),'Paint',.0054,None,.35);b.add(lambda p:both(arm(ax(p),.002),np.minimum(abs(along(ax(p))+.105)-.009,abs(along(ax(p))+.075)-.009),.003),(-.40,WY,-.10),(.40,SY,.10),'Paint',.0054,armw,.35)
    belt(b,HEM+.045,'Leather','Metal',.034,.024,gem='Gem');furr=skirt(b,F,.165,HEM+.06,.12,22,.010,.016,keep=.28);cuffs(b,'Leather',1.40,.034,.036);cuffs(b,'Metal',1.48,.056,.008);cuffs(b,'Metal',1.48,.012,.008)
    z=bk(0,.42)-.100
    for s in(-1,1):axe(b,'Wood','Metal','Edge',(0,.405,z-.018+s*.016),(s*.62,.78,0),.285,.140,flip=s*-1)
    return b
def shaman():
    b=Bag();shoes(b,'Boots');shirt(b,'Robe');f=longskirt(b,'Robe','Trim');widesleeves(b,'Robe','Trim',1.75);sashbelt(b,'Leather',HEM+.055,.026,.028,False)
    for i,x in enumerate((-.12,-.06,.0,.06,.12)):
        z=fr(abs(x),HEM+.02)+.040;rod(b,'Leather',[V(x,HEM+.05,z),V(x,HEM-.005-.02*(i%2),z+.012)],.007,.0050);c=V(x,HEM-.030-.02*(i%2),z+.016);b.add(lambda p,c=c:boxy(p,c,(.022,.028,.012),3),c-.04,c+.04,'Stone',.0052,None,.35);rod(b,'Glow',[c+V(-.007,-.014,.012),c+V(-.007,.015,.012)],.0045,.0042);rod(b,'Glow',[c+V(-.007,.012,.012),c+V(.010,.002,.012)],.0045,.0042)
    # hood with a deer skull and antlers
    hood(b,'Hood',rim='Trim',op=lambda p:opening(p,-.055,.84,.60));sk=lambda p:sm(.03,ell(p,(0,TOP-.005,.130),(.110,.072,.110)),ell(p,(0,TOP-.045,.235),(.064,.044,.100)),ell(p,(0,TOP-.062,.310),(.052,.034,.046)))
    so=lambda p:(lambda z:np.minimum(ell(z,(.070,TOP+.010,.205),(.030,.028,.040)),ell(z,(.018,TOP-.050,.350),(.013,.018,.030))))(ax(p));b.add(lambda p:cut(sk(p),so(p),.008),(-.14,TOP-.12,.0),(.14,TOP+.09,.38),'Bone',.0054,None,.32)
    for s in(-1,1):
        b.ball((s*.070,TOP+.008,.196),(.021,)*3,'Glow',(s*.5,0,1),m=14)
        H=[V(s*.080,TOP+.045,.080),V(s*.130,TOP+.115,.030),V(s*.215,TOP+.165,.0),V(s*.275,TOP+.250,-.005),V(s*.280,TOP+.345,.015)];b.add(lambda p,H=H:sm(.012,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(H[:-1],H[1:],(.026,.024,.021,.016),(.024,.021,.016,.006))],cone(p,H[1],H[1]+V(s*.005,.110,.035),.018,.006),cone(p,H[2],H[2]+V(-s*.020,.115,.020),.017,.006),cone(p,H[3],H[3]+V(s*.080,.055,.0),.015,.006)),*box(H,.13),'Antler',.0058,None,.28)
        rod(b,'Trim',[H[2]+V(0,-.01,0),H[2]+V(s*.004,-.075,.0)],.005,.0046);fin(b,'Feathers',H[2]+V(s*.004,-.070,0),H[2]+V(s*.010,-.175,.005),.020,.007,(0,0,1),.6)
    # feather cloak
    for k,(y,L,g0,n,sl) in enumerate(((HEM+.075,.155,.034,15,'Feathers'),(HEM+.145,.145,.044,14,'Feathers2'),(NK-.015,.130,.052,13,'Feathers'))):
        def ff(p,y=y,L=L,g0=g0,n=n):
            d=9
            for i in range(n):a=np.pi+(i-(n-1)/2)*(3.3/(n-1));s,c=np.sin(a),np.cos(a);r=(abs(s/(TR[0]+g0))**2.35+abs(c/(TR[2]+g0))**2.35)**(-1/2.35);d=np.minimum(d,leaf(p,(s*r,y+.02,c*r),(s*r*1.20,y-L,c*r*1.22),.040,.008,(s,.35,c),.5))
            return d
        b.add(ff,(-.37,y-L-.02,-.37),(.37,y+.04,.12),sl,.0062,None,.26)
    furring(b,'Fur');z=fr(0,NK-.03)+.075;beads(b,('Bone','Glow','Bone'),NK-.060,.066,11,.0155,2.3,.030)
    t=held(b,'Wood',.03,.84,[.016,.019]);c=t+V(0,.085,0);b.add(lambda p:boxy(p,c,(.052,.088,.034),3)+.004*np.sin(p[...,0]*60)*np.sin(p[...,1]*50),c-.11,c+.11,'Stone',.0058,1.,.3)
    for s in(-1,1):
        zf=s*.035;rod(b,'Glow',[c+V(-.004,-.055,zf),c+V(-.004,.060,zf)],.0075,.0046,1.);rod(b,'Glow',[c+V(-.004,.055,zf),c+V(.026,.030,zf)],.0075,.0046,1.);rod(b,'Glow',[c+V(-.004,.018,zf),c+V(.026,-.008,zf)],.0075,.0046,1.)
        P=[t+V(s*.012,-.060,0),t+V(s*.060,-.010,0),t+V(s*.070,.045,0),t+V(s*.045,.090,0)];rod(b,'Wood',P,[.016,.016,.013,.008],w=1.)
    fin(b,'Feathers',t+V(-.02,-.08,.012),t+V(-.045,-.20,.018),.022,.007,(0,0,1),.6,wt=1.);fin(b,'Feathers2',t+V(.01,-.08,.014),t+V(.020,-.22,.022),.022,.007,(0,0,1),.6,wt=1.);return b
def giant():
    b=Bag();S='Ice';cr=Cracks(.165,8);rk=lambda p:.0050*np.sin(p[...,0]*34+1.2*np.sin(p[...,1]*21))*np.sin(p[...,1]*30+1)*np.sin(p[...,2]*32)
    shoes(b,S,g=.006);pants(b,S,.012,.05);hands(b,S,.010);z3=lambda f:(lambda p:f(p)+rk(p))
    cracked(b,lambda p0:(lambda p:np.maximum(np.maximum(su(core(p)-.018,arm(p,.012),.035),HEM-p[...,1]),np.maximum(p[...,1]-NK+p[...,2]*.10,np.where(p[...,0]>SX,along(p)-.0,-9))))(ax(p0))+rk(p0),(-.42,HEM-.02,-.27),(.42,NK+.05,.28),S,'Glow',cr,.0032,.007,.0066,armw,.24)
    op=lambda p:opening(p,-.030,.84,.60);cracked(b,lambda p:cut(sm(.05,hoodf(p,.004),both(core(ax(p))-.030,abs(p[...,1]-NK)-.07,.02))+rk(p),op(p),.014),(-.30,NK-.09,-.30),(.30,TOP+.08,.30),S,'Glow',cr,.0032,.007,.0068,None,.24)
    # frosty brows and beard of icicles round the face
    b.add(lambda p:np.sqrt(op(p)**2+hoodf(p)**2)-.024+shag(p,70,.006),(-.27,HC[1]-.27,-.0),(.27,HC[1]+.26,.33),'Snow',.0062,None,.28)
    for i in range(11):
        a=(i-5)*.235;x=np.sin(a)*.185;y=HC[1]-.030-np.cos(a)*.170;zz=fr(abs(x),max(y,NK-.02))+.045;L=.150*np.cos(a*.85)+.035*(i%2);fin(b,'Shard' if i%2 else 'Snow',(x,y+.020,zz-.008),(x*1.12,y-L,zz+.030),.032,.017,(x*2,0,1),.75)
    # crown of ice crystals
    def crystal(a,c,w,slot='Shard',wt=None):
        a=V(*a);c=V(*c);d=c-a;L=np.linalg.norm(d);d/=L;n=np.cross(d,V(.3,.1,1));n/=np.linalg.norm(n);e=np.cross(d,n)
        def f(p):
            q0=p-a;u=q0@d;h=np.stack([q0@n,q0@e],-1);r=np.maximum.reduce([abs(h@V(np.cos(k*np.pi/3),np.sin(k*np.pi/3))) for k in range(3)]);t=np.clip((u-L*.62)/(L*.38),0,1);return np.maximum(np.maximum(r-w*(.80+.2*np.clip(u/L/.62,0,1))*(1-t),-u),u-L)*.8
        b.add(f,*box([a,c],w+.015),slot,.0058,wt,.22)
    for i in range(9):a=i*2*np.pi/9;s,c=np.sin(a),np.cos(a);H=(.205,.125,.165,.120)[min(i,9-i)%4] if i else .245;y=HC[1]+.205;R=.80;crystal((s*HR[0]*R,y,c*HR[2]*R-.01),(s*HR[0]*1.32,y+H,c*HR[2]*1.38-.01),.042 if i else .050,'Shard' if i%2==0 else 'Snow')
    # crystals on shoulders, back and fists
    for s in(-1,1):
        for (x,y,z),(X,Y,Z),w in(((.205,SY,.0),(.330,SY+.150,-.02),.046),((.225,SY-.01,.045),(.350,SY+.075,.085),.034),((.215,SY-.01,-.05),(.355,SY+.080,-.110),.036),((.165,SY+.01,-.09),(.215,SY+.165,-.190),.036)):crystal((s*x,y,z),(s*X,Y,Z),w)
        crystal((s*(HAND[0]+.025),HAND[1]+.025,.03),(s*(HAND[0]+.105),HAND[1]+.085,.03),.026,wt=1.)
    for i,(y,L,w) in enumerate(((NK-.02,.20,.048),(NK-.115,.170,.046),(NK-.205,.125,.040))):crystal((0,y-.02,bk(0,y)+.03),(0,y+L*.62,bk(0,y)-L*.72),w);crystal((.085,y-.045,bk(.085,y)+.03),(.150,y+L*.35,bk(.085,y)-L*.55),w*.75,'Snow');crystal((-.085,y-.045,bk(.085,y)+.03),(-.150,y+L*.35,bk(.085,y)-L*.55),w*.75,'Snow')
    b.add(lambda p:both(core(ax(p))-.052,abs(p[...,1]-NK+.030)-.036,.03)+shag(p,62,.009),(-.33,NK-.10,-.32),(.33,NK+.05,.33),'Snow',.0068,None,.28)
    zc=fr(0,TC[1]+.01)+.014;b.add(lambda p:np.maximum(boxy(p,(0,TC[1]+.005,zc),(.050,.058,.030),1.35),-9),(-.07,TC[1]-.07,zc-.05),(.07,TC[1]+.08,zc+.05),'Glow',.0052,None,.35)
    skirt(b,'Hide',.150,HEM+.075,.15,15,.008,.020,keep=.25);belt(b,HEM+.060,'Leather','Shard',.026,.038);b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.052,abs(p[...,1]-HEM-.098)-.018,.016)+shag(p,62,.007),(-.33,HEM+.05,-.31),(.33,HEM+.15,.31),'Snow',.0064,None,.28);cuffs(b,'Snow',1.62,.030,.026);b.add(lambda p:(lambda z:both(cone(z,(LX,.10,0),(LX,.17,0),LR*1.42,LR*1.34),abs(z[...,1]-.130)-.024,.016))(ax(p))+shag(p,62,.007),(-.23,.08,-.13),(.23,.18,.13),'Snow',.0062,legw,.28)
    return b
FIT=fits(('starter','Fisherman',0,1,fisher,dict(Sweater='#3a5f86',Pattern='#f3ecd8',Wool='#e9dfc8',Pants='#6b5844',Boots='#4a3426',Rope='#c9a56a',Fish='#7f9fb0',Belly='#f5b8a0',Fin='#d9705a',Eyewhite='#ffffff',Soles='#2c2019')),
 ('maiden','Shield Maiden',1,1,maiden,dict(Tunic='#a8352f',Scales='#a9b2bc',Gold='#e0ab3a',Fur='#e9ddc4',Leather='#6b4428',Pants='#5a4a3a',Boots='#4a3022',Helmet='#aab4be',Wings='#ffffff',Wings2='#d8e2ea',Gem='#3f8fd0',Shield='#f3e6c8',Paint='#a8352f',Soles='#2a1c14')),
 ('berserker','Berserker',2,1,berserk,dict(Fur='#6b452c',Snout='#c89a6c',Nose='#241a16',Tooth='#fbf3df',Paint='#2f7fc0',Leather='#4a2f20',Pants='#4a4a55',Boots='#3a281e',Metal='#9aa5b0',Edge='#e6edf2',Wood='#8a5a34',Gem='#c8372f',Soles='#1c1412')),
 ('shaman','Rune Shaman',2,1,shaman,dict(Robe='#2f3f52',Hood='#2f3f52',Trim='#c9a56a',Fur='#cfc4b2',Feathers='#1f2a3a',Feathers2='#4a6a86',Leather='#5a3c28',Bone='#f3ead2',Antler='#c9a981',Stone='#7a8490',Glow='#4ff0e0',Wood='#6b4a30',Boots='#3a2c24',Soles='#1c1612')),
 ('giant','Frost Giant',2,0,giant,dict(Ice='#4a94cc',Glow='#a8f4ff',Shard='#a8e4f7',Snow='#f7fcff',Hide='#4a5f7a',Leather='#38465c',Soles='#2f5f86')))
if __name__=='__main__':publish(FIT,'viking')
