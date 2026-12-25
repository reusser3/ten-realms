"""Sky islands"""
from wear import *
def kite():
    b=Bag();pants(b,'Pants',.010,.085);shoes(b,'Skin');X=LX*1.04;b.add(lambda p:(lambda z:both(shoef(p,.007),np.minimum(abs(z[...,2]-.070)-.014,abs(z[...,1]-.080)-.010),.004))(ax(p)),(-.20,.015,-.12),(.20,.13,.18),'Straps',.0056,legw,.3)
    shirt(b,'Shirt',sleeve=.02,puff=.010,hem=HEM-.02);cuffs(b,'Trim',1.30,.028,.013);b.add(lambda p:both(core(ax(p))-.0145,abs(((p[...,1]+.02*np.sin(ang(p)*3))/.085%1)-.5)*.085-.013,.004),(-.27,HEM+.10,-.26),(.27,NK-.03,.27),'Trim',.0058,None,.3);sashbelt(b,'Sash',HEM+.045,.028,.026)
    # a long scarf that flies in the wind
    ring(b,'Scarf',NK+.004,.042,.034,.3);z=bk(.08,NK)-.040
    for k,(x,dx,L) in enumerate(((.08,.15,.24),(.02,.05,.21))):
        P=[V(x+dx*t+.02*np.sin(t*5+k),NK+.0-.05*np.sin(t*np.pi*1.3)+.05*t,z-L*t) for t in np.linspace(0,1,10)];b.add(lambda p,P=P:np.minimum.reduce([cone(p*V(1.0,.36,1.0),a*V(1.0,.36,1.0),c*V(1.0,.36,1.0),.013,.013) for a,c in zip(P[:-1],P[1:])])*.95,*box(P,.065),'Scarf',.0060,None,.3);e=P[-1]
        for i in(-1,0,1):rod(b,'Trim',[e+V(0,i*.024,0),e+V(.012,i*.030,-.045)],[.010,.006],.0052)
    # the kite
    c=V(-.02,.455,bk(0,.42)-.075);H=[(0,.285),(.200,.060),(0,-.255),(-.200,.060)];y=V(-.30,.95,-.06);y/=np.linalg.norm(y);x=np.cross(y,V(0,0,1.));x/=np.linalg.norm(x);at=lambda a,e,d=0:c+x*a+y*e+V(0,0,d)
    for sl,t in(('Kite',[(0,.285),(.200,.060),(0,.060)]),('Kite2',[(0,.285),(0,.060),(-.200,.060)]),('Kite2',[(0,.060),(.200,.060),(0,-.255)]),('Kite',[(0,.060),(0,-.255),(-.200,.060)])):flat(b,sl,c,t,.008,x,y,.0060)
    rod(b,'Wood',[at(0,.295,-.010),at(0,-.265,-.010)],.0095);rod(b,'Wood',[at(.210,.060,-.012),at(-.210,.060,-.012)],.0095);R=[at(a,e) for a,e in H+[H[0]]];rod(b,'Trim',R,.0095);b.ball(at(0,.060,-.018),(.022,.022,.014),'Sash',(0,0,-1))
    T=[at(0,-.26)+V(.035*np.sin(t*7)+.06*t,-.02-.10*t,-.03-.24*t) for t in np.linspace(0,1,14)];rod(b,'Wood',T,.0060,.0050)
    for i,k in enumerate((3,7,11)):
        for s in(-1,1):fin(b,('Scarf','Kite2','Kite')[i],T[k],T[k]+V(s*.055,.022,0),.026,.009,(0,.3,1),.8)
    # spool of string in the hand
    h=V(-HAND[0]+.01,HAND[1]+.005,HAND[2]+.080);rod(b,'Wood',[h-V(0,.075,0),h+V(0,.075,0)],.012,w=1.);rod(b,'Trim',[h-V(0,.030,0),h+V(0,.030,0)],.026,w=1.)
    for s in(-1,1):b.ball(h+V(0,s*.045,0),(.032,.009,.032),'Wood',(0,1,0),w=1.)
    return b
def pilot():
    b=Bag();pants(b,'Pants',.010);shoes(b,'Boots',cuff='Fur',top=.135);shirt(b,'Jacket',g=.014);cuffs(b,'Fur',1.42,.012,.024);furring(b,'Fur',NK-.004,.046,.042,.007);frontband(b,'Zip',[(0,HEM+.085,0,NK-.06)],.009,.020)
    for s in(-1,1):frontband(b,'Trim',[(s*.075,NK-.075,s*.060,HEM+.10)],.006,.019);z=fr(.11,HEM+.115)+.014;b.add(lambda p:boxy(p,(s*.118,HEM+.125,z-.012),(.040,.034,.022),3),(s*.118-.06,HEM+.07,z-.06),(s*.118+.06,HEM+.18,z+.03),'Jacket',.0056,None,.3);b.ball((s*.118,HEM+.135,z+.008),(.010,.010,.007),'Brass',m=10)
    belt(b,HEM+.040,'Leather','Brass',.022,.026);fin(b,'Scarf',(-.05,NK+.035,fr(.05,NK)+.060),(-.095,NK-.150,fr(.09,NK-.1)+.075),.034,.009,(-.2,.1,1),.4);ring(b,'Scarf',NK+.034,.030,.020,.3)
    # flying cap with goggles
    cy=HC[1]+HR[1]*.36;f=lambda p,k=0:ell(p,(0,cy-.02,-.008),(HR[0]*1.12+k,TOP-cy+.050+k,HR[2]*1.13+k));fl=lambda p:(lambda z:both(both(core(z)-.020-.006,ell(z,(HR[0]*1.0,EY-.040,.0),(.12,.175,.082)),.008),p[...,1]-cy-.02,.006))(ax(p))
    b.add(lambda p:sm(.015,cut(f(p),p[...,1]-cy,.01),fl(p),both(both(ell(p,(0,HC[1]+.01,-.02),(HR[0]*1.13,HR[1]*1.0,HR[2]*1.16)),p[...,2]+.05,.01),np.maximum(p[...,1]-cy-.02,HC[1]-.09-p[...,1]),.01)),(-.28,NK+.0,-.27),(.28,TOP+.06,.26),'Cap',.0066,None,.25)
    b.add(lambda p:both(f(p,.005),np.minimum(abs(p[...,0])-.007,abs(p[...,1]-cy-.012)-.013),.004),(-.28,cy-.02,-.27),(.28,TOP+.08,.27),'Trim',.0056,None,.3);y=cy+.070;b.add(lambda p:both(f(p,.012),abs(p[...,1]-y)-.016,.007),(-.28,y-.04,-.27),(.28,y+.04,.27),'Leather',.0058,None,.28)
    for s in(-1,1):c=V(s*.066,y+.006,.205);n=V(s*.30,.28,1);disc(b,'Brass',c,n,.056,.024);b.ball(c+V(*n)*.021,(.041,.041,.014),'Glass',n,np.pi*.6,18);b.ball(c+V(*n)*.033+V(-.012,.013,0),(.009,.009,.004),'Fur',n,m=8);b.ball((s*.232,EY-.03,.02),(.012,.022,.022),'Brass',(s,0,0))
    rod(b,'Brass',[V(-.022,y+.006,.226),V(.022,y+.006,.226)],.010)
    # backpack with a little hot-air balloon
    zb=bk(0,.40)-.065;c=V(0,.395,zb);b.add(lambda p:boxy(p,c,(.120,.115,.075),3.2),c-.15,c+.15,'Leather',.0066,None,.22);b.add(lambda p:np.maximum(boxy(p,c+V(0,.010,0),(.125,.112,.081),3.2),-(p[...,1]-c[1]-.030+abs(p[...,0])*.10)),c-.16,c+.16,'Trim',.0062,None,.25);b.ball(c+V(0,.018,-.082),(.016,.016,.010),'Brass',(0,0,-1),m=12)
    for s in(-1,1):b.add(lambda p:both(core(p)-.028,np.maximum(abs(p[...,0]-s*(.115+.20*np.clip(p[...,1]-.36,0,.2)))-.014,p[...,1]-(NK-.040)),.006),(min(s*.08,s*.19)-.01,HEM+.06,-.25),(max(s*.08,s*.19)+.01,NK,.26),'Leather',.0060,None,.3)
    o=V(.215,1.065,-.275);R=.148;be=lambda p,k=0:sm(.05,ell(p,o,(R+k,R*1.02+k,R+k)),cone(p,o-V(0,R*.6,0),o-V(0,R*1.42,0),R*.60+k,.040+k));go=lambda p:np.arctan2(p[...,0]-o[0],p[...,2]-o[2]);rib=lambda p:.006*abs(np.cos(go(p)*4))**.6
    b.add(lambda p:be(p)-rib(p)*.4,o-V(.18,.27,.18),o+V(.18,.18,.18),'Balloon',.0066,None,.25);b.add(lambda p:np.maximum(be(p,.0075)-rib(p)*.4,-np.sin(go(p)*4)*.05),o-V(.18,.27,.18),o+V(.18,.18,.18),'Balloon2',.0060,None,.28);b.add(lambda p:both(be(p,.015),abs(p[...,1]-o[1]+.030)-.016,.005),o-V(.19,.06,.19),o+V(.19,.02,.19),'Brass',.0058,None,.28)
    k=o-V(0,R*1.42+.105,0);b.add(lambda p:cut(boxy(p,k,(.044,.038,.044),4)+.002*np.sin(p[...,0]*200)*np.sin(p[...,1]*200),-(p[...,1]-k[1]-.026),.004),k-.06,k+.06,'Leather',.0054,None,.3)
    for a in range(4):v=V((1,1,-1,-1)[a],0,(1,-1,-1,1)[a]);rod(b,'Brass',[k+v*.034+V(0,.02,0),o-V(0,R*1.45,0)+v*.030],.0050,.0046)
    rod(b,'Brass',[k-V(0,.035,0),V(.12,.62,-.295),V(.055,.50,zb-.02)],.0075,.0050);return b
def cloudknight():
    b=Bag();S='Armor';pants(b,'Mail');shoes(b,S,g=.006);shirt(b,'Mail',g=.008);b.add(lambda p:(lambda z:both(cone(z,(LX,.08,0),(LX,.18,0),LR*1.26,LR*1.20),abs(z[...,1]-.140)-.034,.014))(ax(p)),(-.22,.08,-.13),(.22,.20,.13),S,.0060,legw,.25);b.add(lambda p:(lambda z:both(cone(z,(LX,.08,0),(LX,.18,0),LR*1.33,LR*1.27),abs(z[...,1]-.168)-.008,.006))(ax(p)),(-.22,.15,-.13),(.22,.19,.13),'Gold',.0058,legw,.3)
    b.add(lambda p:np.maximum(np.maximum(core(ax(p))-.026-.012*np.exp(-(p[...,0]/.05)**2)*(p[...,2]>0),HEM+.05-p[...,1]),p[...,1]-(NK-.006-p[...,2]*.10)),(-.29,HEM+.03,-.28),(.29,NK+.05,.29),S,.0064,None,.22);ring(b,'Gold',NK-.004,.034,.016)
    # sun on the chest
    y=TC[1]+.055;z=fr(0,y)+.046
    for i in range(12):a=i*np.pi/6;fin(b,'Gold',(np.sin(a)*.030,y+np.cos(a)*.030,z-.006),(np.sin(a)*(.082 if i%2==0 else .062),y+np.cos(a)*(.082 if i%2==0 else .062),z-.018),.014,.008,(0,0,1),.6)
    b.ball((0,y,z-.004),(.042,.042,.018),'Gold',end=np.pi*.6,m=20);b.ball((0,y,z+.008),(.026,.026,.012),'Gem',end=np.pi*.6)
    skirt(b,'Cloth',.140,HEM+.08,.15,12,.007,.014,trim='Gold');n=9;skirt(b,S,.175,HEM+.075,.16,0,0,.028,gap=lambda p:.022-abs(((ang(p)*n/(2*np.pi))%1)-.5)*2*np.pi/n*.24,keep=.28);belt(b,HEM+.060,'Gold','Gold',.022,.040,gem='Gem')
    b.add(lambda p:handf(p)-.010,(-.52,WY-H*2.6,-.10),(.52,WY+H*1.2,.17),S,.0064,armw,.25);cuffs(b,S,1.58,.036,.034);cuffs(b,'Gold',1.66,.008,.008);cuffs(b,'Gold',1.62,.066,.007)
    # cloud shoulders, cloud collar and cloud cape
    for s in(-1,1):x=s*(SX+.045);puffs(b,'Cloud',[(x,SY+.020,0,.066),(x+s*.052,SY-.005,.030,.050),(x+s*.045,SY-.010,-.040,.052),(x-s*.030,SY+.030,.052,.048),(x-s*.025,SY+.030,-.056,.050),(x+s*.015,SY+.055,.010,.046)],.018,wt=.35)
    zb=-.265;r=np.random.RandomState(6);L=[]
    for row,(yy,w,n0) in enumerate(((NK-.030,.150,6),(NK-.095,.175,6),(NK-.160,.195,7),(NK-.225,.212,8),(NK-.290,.226,8),(NK-.350,.238,9))):
        for i in range(n0):x=-w+2*w*i/(n0-1);L.append((x+(row%2)*.012,yy+r.uniform(-.012,.012),zb-.016*row+1.35*x*x+.0,.050+.006*r.uniform(-1,1)))
    puffs(b,'Cloud',L,.016,.0068,None,.25)
    # helmet with a crest of cloud
    cy=HC[1]+HR[1]*.36;op=lambda p:sm(.02,boxy(p,(0,HC[1]-.02,.24),(HR[0]*.82,HR[1]*.54,.27),3.2),boxy(p,(0,HC[1]-.18,.26),(.060,.15,.24),3));hf=lambda p,k=0:cut(both(hoodf(p,k),NK+.014-p[...,1],.012),op(p),.010);b.add(hf,(-.28,NK-.0,-.28),(.28,TOP+.06,.28),S,.0066,None,.25);b.add(lambda p:np.maximum(hf(p,.007),np.minimum(op(p)-.022,both(abs(p[...,0])-.018,-(p[...,1]-cy),.004))),(-.29,NK,-.29),(.29,TOP+.07,.30),'Gold',.0058,None,.3)
    fin(b,'Gold',(0,cy+.03,.245),(0,cy+.165,.215),.036,.012,(0,.2,1),.6);b.ball((0,cy+.055,.250),(.022,.028,.014),'Gem',(0,.1,1))
    puffs(b,'Cloud',[(0,HC[1]+.012+np.cos(a)*(HR[1]*1.12+.050+.02*np.sin(a*1.6)),-.012-np.sin(a)*(HR[2]*1.24+.050),q0) for a,q0 in((-.28,.046),(.02,.062),(.34,.070),(.66,.070),(.98,.066),(1.30,.062),(1.62,.056),(1.94,.048))]+[(s*.045,HC[1]+np.cos(a)*(HR[1]*1.12+.02),-np.sin(a)*(HR[2]*1.24+.02),.046) for s in(-1,1) for a in(.18,.52,.86,1.2,1.5,1.8)],.016)
    for s in(-1,1):disc(b,'Gold',(s*.242,HC[1]+.030,-.01),(s,0,0),.046,.016);b.ball((s*.258,HC[1]+.030,-.01),(.014,.026,.026),'Gem',(s,0,0))
    # lance
    t=held(b,'Cloth',.03,.62,.016);rod(b,S,[t,t+V(0,.36,0)],[.040,.006],.0058,1.);b.ball(t,(.062,.016,.062),'Gold',(0,1,0),w=1.)
    A=[t+V(.044*(1-u*.85)*np.cos(u*16),.36*u,.044*(1-u*.85)*np.sin(u*16)) for u in np.linspace(.04,.85,34)];rod(b,'Gold',A,.0060,.0050,1.);flat(b,'Cloth',t+V(-.012,-.085,0),[(0,.045),(-.150,.020),(-.110,-.010),(-.155,-.050),(0,-.040)],.007,wt=1.);return b
def storm():
    b=Bag();shoes(b,'Boots');shirt(b,'Robe');longskirt(b,'Robe','Trim',flare=.15,pleat=10);widesleeves(b,'Robe','Trim',2.0);sashbelt(b,'Sash',HEM+.055,.030,.028,False);z=fr(0,HEM+.055)+.032;b.ball((0,HEM+.055,z),(.040,.040,.018),'Trim',end=np.pi*.6);flat(b,'Bolt',(0,HEM+.055,z+.018),bolt(.075),.007)
    # rain and bolts on the robe
    lg=lambda p:(lambda k:boxy(np.stack([p[...,0]/(1+.15*k),p[...,1]*0+TC[1],p[...,2]/(1+.15*k)/1.06],-1),TC,(TR[0]+.007,.2,TR[2]+.007),2.2))(np.clip((HEM+.09-p[...,1])/.27,0,1))
    for i in range(12):
        a=i*np.pi/6+.26;yy=.155+.045*(i%2);s0,c0=np.sin(a),np.cos(a);lo,hi=0.,.6
        for _ in range(20):m=(lo+hi)/2;lo,hi=(m,hi) if lg(np.array([[s0*m,yy,c0*m]]))[0]<.008 else (lo,m)
        o=V(s0*lo,yy,c0*lo)
        if i%2:flat(b,'Bolt',o,bolt(.115),.006,(c0,0,-s0),(s0*.12,1,c0*.12))
        else:b.add(lambda p,o=o,n=V(s0,0,c0):cone(p-n*((p-o)@n)[...,None]*.0,o-V(0,.012,0),o+V(0,.026,0),.014,.003),o-.04,o+.05,'Rain',.0050,None,.35)
    # storm cloud over the shoulders
    puffs(b,'Cloud',[(np.sin(a)*(.262 if i%2 else .245),NK-.020+.014*(i%3),np.cos(a)*(.245 if i%2 else .232),.050+.007*(i%3)) for i,a in enumerate(np.linspace(0,2*np.pi,17)[:-1])],.018)
    for a in(-.62,.62,2.4,-2.4):o=V(np.sin(a)*.285,NK-.110,np.cos(a)*.270);flat(b,'Bolt',o,bolt(.130,1 if a>0 else -1),.008,(np.cos(a),0,-np.sin(a)))
    # hood that turns into a thundercloud
    hood(b,'Robe',rim='Trim',op=lambda p:opening(p,-.045,.84,.60));r=np.random.RandomState(3);L=[]
    for i in range(30):
        u=1-.62*i/29;a=i*2.39996;q0=np.sqrt(max(0,1-u*u));L.append((np.cos(a)*q0*HR[0]*1.24,HC[1]+.045+u*HR[1]*1.10,np.sin(a)*q0*HR[2]*1.26-.012,.058+.018*r.rand()))
    L+=[(-.05,TOP+.105,-.02,.080),(.06,TOP+.090,.02,.070),(.01,TOP+.160,-.05,.062),(.11,TOP+.045,-.06,.066)];puffs(b,'Cloud',L,.018,.0068,None,.24)
    for s,x,y,zz,q0,l in((1,.175,TOP+.105,.060,.26,.5),(-1,-.180,TOP+.095,.050,.24,-.5),(1,.02,TOP+.235,.0,.24,.0)):flat(b,'Bolt',(x,y,zz),bolt(q0,s),.012,(1,l*.0,0),(l*.9,-1 if 0 else 1,0),.0056)
    for s in(-1,1):b.ball((s*.060,TOP+.020,.222),(.021,.013,.012),'Bolt',(s*.2,0,1),m=14)
    # staff with a bolt in a ring
    t=held(b,'Staff',.03,.80,[.015,.018]);c=t+V(0,.085,0);R=[c+V(.080*np.sin(a),-.080*np.cos(a)+.0,0) for a in np.linspace(0,2*np.pi*.86,22)];rod(b,'Staff',R,list(np.linspace(.018,.006,22)),.0056,1.);flat(b,'Bolt',c,bolt(.215),.014,wt=1.);[rod(b,'Trim',[V(t[0],yy-.010,t[2]),V(t[0],yy+.010,t[2])],.0225,w=1.) for yy in(.72,.64)]
    # small cloud with rain in the other hand
    h=V(HAND[0]+.01,HAND[1]+.110,HAND[2]+.075);puffs(b,'Cloud',[(*(h+V(0,0,0)),.040),(*(h+V(.040,-.006,0)),.030),(*(h+V(-.040,-.006,0)),.030),(*(h+V(.012,.026,0)),.032)],.012,.0056,1.);flat(b,'Bolt',h+V(0,-.055,.005),bolt(.075),.007,wt=1.)
    # cape with a big bolt
    def ck(p):k=np.clip((NK-p[...,1])/.42,0,1);r=1+.22*k;d=boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.06],-1),TC,(TR[0]+.030,.2,TR[2]+.030),2.2);return np.maximum(np.maximum(np.maximum(abs(d)-.009,p[...,1]-NK+.01),.085-p[...,1]),p[...,2]+.03)
    b.add(ck,(-.37,.07,-.37),(.37,NK,.0),'Cape',.0066,None,.25);zc=-.285;flat(b,'Bolt',(0,.275,-.306),bolt(.285),.010,(1,0,0),(0,1,.20));return b
def thunderbird():
    b=Bag();S='Suit';F=HR[2];shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.005);shoes(b,'Talons',g=.004)
    for s in(-1,1):
        for i in(-1,0,1):fin(b,'Claws',(s*(LX*1.04+i*.040),.034,.120),(s*(LX*1.04+i*.052),.012,.185),.016,.014,(0,1,0),.6,wt=lambda v:legw(v))
    # layered feathers on the body
    def coatf(y,L,n,g0,sl,w=.040,span=2*np.pi,mid=0,o=1.12):
        def f(p):
            d=9
            for i in range(n):a=mid+((i+.5)/n-.5)*span;s,c=np.sin(a),np.cos(a);r=(abs(s/(TR[0]+g0))**2.35+abs(c/(TR[2]+g0))**2.35)**(-1/2.35);d=np.minimum(d,leaf(p,(s*r,y+.02,c*r),(s*r*o,y-L,c*r*o),w,.008,(s,.3,c),.5))
            return d
        b.add(f,(-.34,y-L-.02,-.33),(.34,y+.04,.33),sl,.0062,None,.26)
    coatf(HEM+.030,.120,16,.012,'Feathers2');coatf(NK-.015,.115,15,.030,'Feathers2');coatf(NK+.004,.075,15,.042,'Gold',.032)
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.0195,ell(p,(0,TC[1]-.030,z0),(TR[0]*.56,TR[1]*.52,.10)),.008),(-.2,.2,.03),(.2,NK,.28),'Belly',.0062,None,.22);flat(b,'Bolt',(0,TC[1]-.035,z0+.026),bolt(.170),.012)
    # eagle head
    ex=lambda p:sm(.05,ell(p,(0,TOP-.030,F*.70),(.145,.085,.150)));hood(b,'Head',extra=ex,rim='Gold',op=lambda p:opening(p,-.050,.84,.58),hi=.40)
    K=[V(0,TOP-.030,F*1.35),V(0,TOP-.030,F*1.85),V(0,TOP-.070,F*2.20),V(0,TOP-.150,F*2.28)];b.add(lambda p:sm(.02,*[cone(p*V(.85,1,1),x,y,r0,r1) for x,y,r0,r1 in zip(K[:-1],K[1:],(.066,.054,.036),(.054,.036,.006))]),*box(K,.09),'Beak',.0058,None,.28);b.add(lambda p:sm(.02,cone(p*V(.8,1,1),(0,TOP-.080,F*1.30),(0,TOP-.100,F*1.80),.042,.018)),(-.07,TOP-.15,F*1.1),(.07,TOP-.03,F*2.0),'Beak',.0056,None,.28)
    for s in(-1,1):
        b.ball((s*.034,TOP-.014,F*1.80),(.008,.007,.014),'Eyes',(s,.3,0),m=8);c=V(s*.112,TOP+.0,.190);b.ball(c,(.036,.030,.028),'Glow',(s*.6,.15,1),np.pi*.62,18);b.ball(c+V(s*.010,-.002,.020),(.014,.016,.010),'Eyes',(s*.5,.1,1),np.pi*.6,12);T=[c+V(-s*.056,-.002,.046),c+V(-s*.004,.030,.030),c+V(s*.056,.050,-.012),c+V(s*.090,.080,-.05)];rod(b,'Head',T,[.014,.020,.018,.005])
        flat(b,'Bolt',(s*.236,HC[1]+.020,.045),bolt(.150,s),.008,(.35*s*0+.0,0,-1),(s*-.18,1,0))
        for i in range(4):a=.30+i*.36;o=V(s*np.sin(a)*HR[0]*1.0,HC[1]+np.cos(a)*HR[1]*1.02,-.06);fin(b,('Suit','Gold','Feathers2','Gold')[i],o,o+V(s*np.sin(a)*.18,np.cos(a)*.21+.03,-.15),.038,.011,(s*.4,.2,1),.55)
    for i in range(5):a=-.15+i*.36;n0=V(0,np.cos(a),-np.sin(a));o=V(0,HC[1]+.012,-.012)+n0*V(0,HR[1]*1.12,HR[2]*1.24)-n0*.02;fin(b,('Gold','Suit')[i%2],o,o+n0*(.21-.02*i)+V(0,.03,-.10),.044,.013,(1,0,0),.6)
    # great wings
    for s in(-1,1):
        R0=V(s*.080,NK-.045,bk(.08,NK)-.0);W=V(s*.275,NK+.130,-.325);rod(b,S,[R0,(R0+W)/2+V(0,.03,-.02),W],[.048,.046,.034])
        for k,(sl,n,a0,a1,L0,L1,w,dz) in enumerate((('Suit',8,.72,2.55,.385,.270,.042,0),('Feathers2',7,.80,2.55,.270,.205,.038,-.020),('Gold',6,.88,2.50,.165,.130,.034,-.038))):
            def f(p):
                d=9
                for i in range(n):t=i/(n-1);a=a0+(a1-a0)*t;q0=W*(1-t*.62)+R0*t*.62+V(0,0,dz);L=L0+(L1-L0)*t;d=np.minimum(d,leaf(p,q0,q0+V(s*np.sin(a)*L,np.cos(a)*L,-.045-.03*t),w,.009,(0,.15,1),.45))
                return d
            b.add(f,V(min(0,s*.70),NK-.36,-.48),V(max(0,s*.70),NK+.46,-.20),sl,.0070,None,.24)
        for i,t in enumerate((.05,.40)):a=.72+1.83*t;q0=W*(1-t*.62)+R0*t*.62
        for i in range(4):
            t=.10+.22*i;q0=V(s*(SX+(WX-SX)*t+.030),SY+(WY-SY)*t-.035,-.02);fin(b,('Suit','Feathers2')[i%2],q0,q0+V(s*.050,-.135,-.030),.030,.008,(0,0,1),.45,wt=armw)
    cuffs(b,'Gold',1.48,.020,.026)
    for i in range(7):a=(i-3)*.24;L=.27-.018*abs(i-3);o=V(np.sin(a)*.05,HEM+.070,bk(0,HEM)-.01);fin(b,('Suit','Gold')[i%2],o,o+V(np.sin(a)*L*1.1,-np.cos(a)*L*.62,-L*.75),.042,.009,(0,1,-.6),.5)
    return b
FIT=fits(('starter','Kite Flyer',0,1,kite,dict(Shirt='#f7f3ea',Trim='#5fa8d8',Pants='#8fa6bf',Sash='#f0a83a',Scarf='#f0a83a',Straps='#8a6a4a',Kite='#e2503f',Kite2='#ffd052',Wood='#a87a4a',Soles='#7a5a3a')),
 ('pilot','Balloon Pilot',1,1,pilot,dict(Jacket='#8a5a34',Trim='#5a3820',Fur='#f0e4cc',Zip='#e0ab3a',Brass='#e0ab3a',Leather='#6b4228',Pants='#c9b48a',Boots='#4a3022',Scarf='#d6432f',Cap='#6f4527',Glass='#9fe0f0',Balloon='#f5efe0',Balloon2='#e2503f',Soles='#2a1a10')),
 ('cloud','Cloud Knight',2,0,cloudknight,dict(Armor='#b9cbe0',Mail='#6f8cb0',Gold='#f0bd45',Gem='#4fb8f0',Cloth='#4f8fd8',Cloud='#ffffff',Soles='#6f86a0')),
 ('storm','Storm Caller',2,1,storm,dict(Robe='#2f3a66',Trim='#8f9fd0',Sash='#1c2342',Cloud='#6f7a94',Bolt='#ffe04a',Rain='#7fd0ff',Cape='#222a4f',Staff='#4a4058',Boots='#1f2238',Soles='#12141f')),
 ('thunder','Thunderbird',2,0,thunderbird,dict(Suit='#1f5fb0',Feathers2='#3fa0e8',Gold='#ffc23a',Belly='#eaf4ff',Head='#f7fbff',Beak='#ffb02e',Bolt='#ffe04a',Glow='#ffe04a',Talons='#e89a2a',Claws='#2a2a3a',Soles='#9a6214')))
if __name__=='__main__':publish(FIT,'sky')
