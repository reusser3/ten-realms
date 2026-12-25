"""Pirate cove"""
from wear import *
from realm_desert import vest,saber
def stripes(b,s1,s2,sleeve=.02,hem=HEM,n=.040,g=.010):
    shirt(b,s1,g=g,sleeve=sleeve,hem=hem);b.add(lambda p0:(lambda p:np.maximum(np.maximum(np.maximum(su(core(p)-g-.004,arm(p,.0085),.035),hem+.012-p[...,1]),np.maximum(p[...,1]-NK+.004+p[...,2]*.10,np.where(p[...,0]>SX,along(p)+sleeve+.004,-9))),np.where((p[...,0]>SX+.03)&(core(p)>g),abs(((along(p)/n)%1)-.5)-.24,abs(((p[...,1]/n)%1)-.5)-.24)*n))(ax(p0)),(-.42,hem,-.26),(.42,NK+.05,.28),s2,.0060,armw,.26)
def ragged(b,slot,y0=.115):b.add(lambda p0:(lambda p:np.maximum(su(cone(p,(LX,HY+.03,0),(LX,.09,0),LR*1.10,LR*1.24),both(torso(p)-.008,p[...,1]-(HEM+.02),.004),.03),y0+.020*(abs(((np.arctan2(p[...,0]-LX,p[...,2])*7/(2*np.pi))%1)-.5)*4-1)-p[...,1]))(ax(p0)),(-.27,.08,-.24),(.27,HEM+.03,.24),slot,.0062,legw,.25)
def barrel(b,c,wood,band,r=.115,h=.125,ax_=1):
    c=V(*c);f=lambda p,g=0:np.maximum(np.hypot(p[...,0]-c[0],p[...,2]-c[2])-r*(1-.22*((p[...,1]-c[1])/h)**2)-g,abs(p[...,1]-c[1])-h);b.add(lambda p:f(p)+.004*np.clip(1-abs(np.sin(np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*7))*5,0,1),c-V(r+.02,h+.02,r+.02),c+V(r+.02,h+.02,r+.02),wood,.0062,None,.28);b.add(lambda p:np.maximum(f(p,.005),np.minimum(abs(abs(p[...,1]-c[1])-h*.42)-.012,abs(abs(p[...,1]-c[1])-h*.86)-.011)),c-V(r+.03,h+.02,r+.03),c+V(r+.03,h+.02,r+.03),band,.0058,None,.28)
def deckhand():
    b=Bag();pants(b,'Skin');shoes(b,'Skin');ragged(b,'Pants');stripes(b,'Shirt','Stripes');b.add(lambda p:both(np.minimum(core(ax(p)),torso(ax(p)))-.030-.004*np.sin(p[...,1]*420+ang(p)*12),abs(p[...,1]-HEM-.045)-.017,.012),(-.29,HEM+.01,-.28),(.29,HEM+.08,.28),'Rope',.0054,None,.3)
    z=fr(.05,HEM+.045)+.034;b.ball((.055,HEM+.045,z),(.026,.024,.020),'Rope')
    for s in(-1,1):rod(b,'Rope',[V(.055,HEM+.04,z),V(.055+s*.018,HEM-.055-.01*s,z+.022)],[.011,.013])
    # neck scarf
    ring(b,'Scarf',NK+.000,.034,.028,.3);b.ball((0,NK-.012,fr(0,NK)+.038),(.026,.024,.020),'Scarf');fin(b,'Scarf',(0,NK-.012,fr(0,NK)+.038),(-.045,NK-.105,fr(0,NK)+.046),.028,.008,(0,.1,1),.4);fin(b,'Scarf',(0,NK-.012,fr(0,NK)+.038),(.040,NK-.095,fr(0,NK)+.046),.026,.008,(0,.1,1),.4)
    # a barrel on the back with a mop and a wooden bucket
    zb=bk(0,.42)-.125;barrel(b,(0,.415,zb),'Wood','Metal',.128,.140)
    for s in(-1,1):b.add(lambda p:both(core(p)-.028,np.maximum(abs(p[...,0]-s*(.115+.20*np.clip(p[...,1]-.36,0,.2)))-.012,p[...,1]-(NK-.030)),.006),(min(s*.08,s*.19)-.01,HEM+.06,-.24),(max(s*.08,s*.19)+.01,NK,.26),'Rope',.0060,None,.3)
    A=V(.185,.215,zb+.02);B=V(.255,.755,zb+.0);rod(b,'Handle',[A,B],.0145);
    for i in range(16):
        a=i*2.4;r=.016+.030*(i/15)**.6;e=B+V(np.sin(a)*r*2.0,.075-.115*(i/15)-.03*(i%3),np.cos(a)*r*2.0);m=B+V(np.sin(a)*r,.050,np.cos(a)*r);rod(b,'Mop',[B,m,e],[.020,.020,.012],.0060)
    b.ball(B,(.030,.024,.030),'Metal');b.ball((0,.415,zb-.125),(.020,.020,.014),'Metal',(0,0,-1));return b
def bandana(b,slot,dots=None):
    cy=HC[1]+HR[1]*.38;f=lambda p,k=0:cut(ell(p,(0,cy-.01,-.008),(HR[0]*1.12+k,TOP-cy+.035+k,HR[2]*1.13+k)),p[...,1]-cy+.12*np.clip(-p[...,2]-.02,0,1),.01);b.add(f,(-.26,cy-.04,-.25),(.26,TOP+.05,.25),slot,.0068,None,.2);b.add(lambda p:both(ell(p,(0,cy-.01,-.008),(HR[0]*1.155,TOP-cy+.05,HR[2]*1.165)),abs(p[...,1]-cy-.020+.12*np.clip(-p[...,2]-.02,0,1))-.022,.012),(-.27,cy-.05,-.26),(.27,cy+.07,.26),slot,.0060,None,.25)
    z=-HR[2]*1.17;b.ball((0,cy-.005,z-.010),(.034,.030,.024),slot);fin(b,slot,(0,cy-.005,z-.012),(-.085,cy-.150,z-.050),.036,.009,(0,.2,-1),.4);fin(b,slot,(0,cy-.005,z-.012),(.060,cy-.170,z-.060),.034,.009,(0,.2,-1),.4)
    if dots:
        for x,y in((0,.10),(-.09,.075),(.09,.075),(-.05,.15),(.055,.155),(-.14,.05),(.14,.05),(0,.19)):Y=cy+y;q0=1-(x/(HR[0]*1.12))**2-((Y-cy+.01)/(TOP-cy+.035))**2;zz=np.sqrt(max(q0,0))*HR[2]*1.13-.008;b.ball((x,Y,zz),(.013,.013,.006),dots,(x*4,y*3,1),np.pi*.6,10)
    return cy
def gunner():
    b=Bag();pants(b,'Pants',.010);shoes(b,'Boots',cuff='Boots',top=.150,g=.004);barearms(b);shirt(b,'Shirt',sleeve=.140);vest(b,'Vest','Brass',low=HEM+.06,gap=.065);sashbelt(b,'Sash',HEM+.045,.034,.030);bandana(b,'Bandana','Dots')
    for s in(1,):b.ball((s*.217,EY-.080,.02),(.006,.022,.022),'Brass',(s,0,0))
    # belt of little bombs over the chest
    L=lambda x:.40+x*.62/.78;strap(b,'Leather',-1,.034,.020,HEM+.09)
    for x in(-.075,-.012,.052,.112):y=L(x);zz=fr(abs(x),y)+.052;b.ball((x,y,zz),(.029,)*3,'Iron');b.ball((x+.004,y+.028,zz+.006),(.010,.010,.010),'Brass',m=8);rod(b,'Rope',[V(x+.004,y+.034,zz+.006),V(x+.014,y+.050,zz+.010)],.0045,.0044)
    cuffs(b,'Leather',1.38,.030,.034);cuffs(b,'Brass',1.45,.050,.007);armring(b,'Leather',.150,1.25,.012)
    # a cannon on the back
    z=bk(0,.42)-.125;d=V(.50,.866,0);A=V(-.115,.250,z);C=A+d*.440;rod(b,'Iron',[A,A+d*.08,A+d*.30,C],[.090,.094,.074,.066],.0066);n=V(-d[1],d[0],0)
    for t,r in((.045,.102),(.170,.094),(.300,.083)):b.add(lambda p,t=t,r=r:both(np.linalg.norm((p-A)-((p-A)@d)[...,None]*d,axis=-1)-r,abs((p-A)@d-t)-.014,.010),A+d*t-.12,A+d*t+.12,'Brass',.0062,None,.28)
    b.add(lambda p:cut(cone(p,C-d*.012,C+d*.022,.080,.080),cone(p,C,C+d*.12,.048,.048),.006),*box([C],.12),'Brass',.0058,None,.28);b.ball(C+d*.034,(.048,.048,.048),'Eyes');b.ball(A-d*.110,(.032,.032,.032),'Brass');rod(b,'Rope',[A+n*.0+V(0,0,-.085)+d*.03,A+V(.0,.02,-.130)+d*.05,A+V(-.03,.045,-.150)+d*.06],.009);b.ball(A+V(-.03,.055,-.152)+d*.06,(.018,.024,.018),'Spark')
    for k in(-1,1):
        w=A+d*.16+n*k*.0+V(0,0,-.0);
    for s in(-1,1):b.add(lambda p:both(core(p)-.026,np.maximum(abs(p[...,0]-s*(.125+.20*np.clip(p[...,1]-.36,0,.2)))-.014,p[...,1]-(NK-.030)),.006),(min(s*.08,s*.20)-.01,HEM+.07,-.26),(max(s*.08,s*.20)+.01,NK,.0),'Leather',.0060,None,.3)
    return b
def captain():
    b=Bag();pants(b,'Pants',.006);shoes(b,'Boots',cuff='Boots',top=.150,g=.005);shirt(b,'Shirt',g=.010);cuffs(b,'Shirt',1.42,-.004,.012);coat(b,'Coat','Gold');cuffs(b,'Coat',1.62,.040,.030);cuffs(b,'Gold',1.70,.014,.008)
    # ruffled scarf
    for i,(y,w) in enumerate(((NK-.030,.030),(NK-.075,.040),(NK-.120,.046))):zz=fr(0,y)+.022;b.add(lambda p,y=y,w=w,zz=zz:ell(p,(0,y,zz),(w,.030,.020))+.005*np.sin(p[...,0]*170),V(-w-.02,y-.05,zz-.04),V(w+.02,y+.05,zz+.04),'Lace',.0054,None,.35)
    ring(b,'Lace',NK+.004,.030,.024,.28);b.ball((0,NK-.004,fr(0,NK)+.034),(.022,.022,.014),'Gem');b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.020,np.maximum(abs(p[...,1]-HEM-.050)-.026,-p[...,2]),.010),(-.27,HEM+.01,.0),(.27,HEM+.09,.26),'Sash',.0060,None,.28);b.ball((0,HEM+.050,fr(0,HEM+.05)+.018),(.040,.036,.020),'Gold',end=np.pi*.6);b.ball((0,HEM+.050,fr(0,HEM+.05)+.031),(.022,.020,.012),'Sash',end=np.pi*.6)
    for s in(-1,1):
        for y in(NK-.085,NK-.145,NK-.205):b.ball((s*.105,y,fr(.105,y)+.028),(.015,.015,.010),'Gold',(s*.5,0,1),np.pi*.6,12)
        c=V(s*(SX+.035),SY+.050,0);b.add(lambda p:ell(p,c,(.074,.026,.078)),c-.09,c+.09,'Gold',.0058,None,.28)
        for i in range(9):a=(i-4)*.36;e=c+V(s*np.cos(a)*.064,-.008,np.sin(a)*.070);rod(b,'Gold',[e,e+V(s*np.cos(a)*.022,-.048,np.sin(a)*.016)],[.013,.010],.0056)
    cy,cr=tricorn(b,'Hat','Gold');b.add(lambda p:both(cr(p,.008),abs(p[...,1]-cy-.115)-.017,.007),(-.28,cy+.08,-.27),(.28,cy+.15,.27),'Sash',.0060,None,.28)
    z0=.265;zc=lambda y:z0
    # feather
    plume(b,'Feather',[(-.205,cy+.12,-.05),(-.290,cy+.24,-.09),(-.330,cy+.34,-.15),(-.300,cy+.41,-.21),(-.215,cy+.42,-.25)],.050)
    # crossed bones of gold and a compass star on the front of the hat
    y=cy+.128;z=.262;tl=(0,-.36,1);b.ball((0,y,z),(.036,.036,.014),'Gold',tl,np.pi*.6)
    for i in range(8):a=i*np.pi/4;fin(b,'Gold',(np.sin(a)*.02,y+np.cos(a)*.02,z+np.cos(a)*.007),(np.sin(a)*(.068 if i%2==0 else .048),y+np.cos(a)*(.068 if i%2==0 else .048),z+.022*np.cos(a)),.013,.007,tl,.6)
    b.ball((0,y-.003,z+.012),(.017,.017,.009),'Gem',tl,np.pi*.6)
    saber(b);strap(b,'Leather',-1,.036,.015,HEM+.09)
    # parrot on the shoulder
    c=V(.262,SY+.150,.010);b.add(lambda p:sm(.03,ell(p,c,(.050,.075,.054)),ell(p,c+V(-.004,.085,.018),(.043,.043,.045))),c-.12,c+V(.10,.16,.10),'Parrot',.0056,None,.3);b.ball(c+V(-.004,.078,.064),(.017,.024,.022),'Beak');b.ball(c+V(0,-.005,.034),(.036,.052,.030),'Beak2')
    for s in(-1,1):b.ball(c+V(-.004+s*.027,.096,.046),(.013,)*3,'Lace',m=12);b.ball(c+V(-.004+s*.030,.096,.056),(.008,)*3,'Eyes',m=10);fin(b,'Wing',c+V(s*.044,.050,-.0),c+V(s*.052,-.085,-.050),.036,.012,(s,0,.1),.55);fin(b,'Beak',c+V(s*.018,-.060,.028),c+V(s*.018,-.095,.040),.012,.010,(0,0,1),.6)
    for i,sl in enumerate(('Wing','Parrot','Beak2')):fin(b,sl,c+V((i-1)*.012,-.045,-.040),c+V((i-1)*.030,-.200+.02*abs(i-1),-.095),.019,.007,(0,.4,1),.45)
    fin(b,'Beak2',c+V(-.004,.115,.010),c+V(-.004,.170,-.040),.016,.009,(1,0,0),.5);return b
def ghost():
    b=Bag();tn=lambda p:.024*(abs(((ang(p)*9/(2*np.pi))%1)-.5)*4-1)+.012*np.sin(ang(p)*5+1)
    shoes(b,'Boots');pants(b,'Pants',.004);shirt(b,'Pants',g=.006,sleeve=.0);hands(b,'Bone')
    # glowing ribs
    frontband(b,'Glow',[(0,HEM+.055,0,NK-.045)],.013,.018)
    for i,y in enumerate((NK-.075,NK-.118,NK-.161)):frontband(b,'Glow',[(-.092+.008*i,y-.012,-.02,y+.006),(.02,y+.006,.092-.008*i,y-.012)],.011,.018)
    coat(b,'Coat','Trim',gap=.085,hem=tn,tail=.090,flare=.16);cuffs(b,'Coat',1.60,.036,.028);cuffs(b,'Trim',1.68,.012,.009);ring(b,'Scarf',NK+.002,.038,.032,.3);fin(b,'Scarf',(.04,NK-.01,fr(.04,NK)+.034),(.085,NK-.170,fr(.04,NK)+.044),.034,.008,(.2,.1,1),.35);b.ball((.04,NK-.008,fr(.04,NK)+.036),(.028,.026,.020),'Scarf')
    for s in(-1,1):c=V(s*(SX+.035),SY+.046,0);b.add(lambda p:ell(p,c,(.074,.028,.078))+shag(p,60,.004),c-.09,c+.09,'Trim',.0058,None,.28);[fin(b,'Weed',c+V(s*.05*np.cos(a),-.0,.065*np.sin(a)),c+V(s*(.05*np.cos(a)+.030),-.085-.03*(k%2),.075*np.sin(a)),.014,.007,(np.cos(a)*s,.2,np.sin(a)),.5) for k,a in enumerate((-1.2,-.4,.4,1.2))]
    b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.038,abs(p[...,1]-HEM-.045)-.020,.010),(-.29,HEM+.01,-.29),(.29,HEM+.08,.29),'Leather',.0060,None,.25);z=fr(0,HEM+.045)+.036;b.ball((0,HEM+.047,z),(.036,.036,.022),'Bone')
    for s in(-1,1):b.ball((s*.013,HEM+.050,z+.018),(.009,.010,.008),'Glow',m=8)
    cy,cr=tricorn(b,'Hat','Trim',torn=lambda a:.13*np.maximum(0,np.sin(a*11+1.2))**4+.10*np.maximum(0,np.sin(a*7))**6);y=cy+.130;z=.268
    b.add(lambda p:sm(.012,ell(p,(0,y+.012,z),(.056,.050,.030)),boxy(p,(0,y-.034,z+.002),(.032,.024,.022),3)),(-.08,y-.08,z-.05),(.08,y+.08,z+.05),'Bone',.0052,None,.35)
    for s in(-1,1):b.ball((s*.022,y+.010,z+.024),(.014,.016,.010),'Glow',m=12);rod(b,'Bone',[V(s*.045,y-.030,z-.010),V(s*.098,y-.056,z-.026)],.011,.0052);b.ball((s*.102,y-.048,z-.026),(.013,)*3,'Bone',m=8);b.ball((s*.096,y-.068,z-.030),(.013,)*3,'Bone',m=8)
    # seaweed and barnacles on the hat, ghost fire on the back
    for x,zz,L in((-.225,.06,.15),(-.235,-.02,.21),(-.215,-.09,.16),(.225,-.05,.18),(.235,.03,.12)):fin(b,'Weed',(x,cy+.055,zz),(x*1.10,cy+.055-L,zz-.01),.020,.008,(x*4,0,.2),.45,.012)
    for x,y1,z1 in((.150,cy+.16,.110),(.185,cy+.125,.085),(-.16,cy+.15,-.12),(-.12,cy+.21,-.11)):b.ball((x,y1,z1),(.020,.020,.020),'Trim',m=10);b.ball((x*1.07,y1+.008,z1*1.10),(.010,.010,.010),'Eyes',m=8)
    zb=bk(0,.42)-.030
    for x,y1,L,w,bx,sl in((0,.38,.47,.050,-.05,'Fire'),(-.085,.36,.38,.044,.05,'Glow'),(.085,.35,.40,.044,-.045,'Glow'),(-.150,.32,.27,.038,-.05,'Fire'),(.150,.31,.28,.038,.05,'Fire'),(-.045,.24,.27,.036,.045,'Glow'),(.05,.23,.28,.036,-.04,'Fire')):fire(b,sl,(x,y1,zb),(x*1.35,y1+L,zb-.120),w,(bx,0,-.030))
    # chain over the chest, lantern in the hand
    for i in range(9):
        t=i/8;x=-.185+.36*t;y=HEM+.095+.155*t;zz=fr(abs(x),y)+.047;c=V(x,y,zz);R=[c+(V(.026*np.cos(a)*.92,.026*np.cos(a)*.40+.0,.0)+(V(-.006,.015,0) if i%2==0 else V(0,0,.013))*np.sin(a)) for a in np.linspace(0,2*np.pi,11)];rod(b,'Iron',R,.0062,.0052)
    h=V(-(HAND[0]-.02),HAND[1],HAND[2]+.080);P=[h+V(0,-.010,0),h+V(0,.030,.01),h+V(0,.035,.075)];rod(b,'Iron',P,.010,w=1.);lantern(b,h+V(0,-.095,.078),'Iron','Fire',1.25,1.);return b
def kraken():
    b=Bag();S='Suit';sp=lambda p:.0030*np.sin(p[...,0]*44+1)*np.sin(p[...,1]*40)*np.sin(p[...,2]*44+.5);shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.005);shoes(b,S,g=.004)
    # tall head that leans back, with two fins
    ex=lambda p:sm(.09,ell(p,(0,TOP+.060,-.055),(.190,.170,.185)),ell(p,(0,TOP+.200,-.150),(.120,.120,.115)),ell(p,(0,TOP+.275,-.235),(.055,.060,.055)));op=lambda p:opening(p,-.055,.84,.56)
    b.add(lambda p:cut(sm(.07,hoodf(p,.004),both(core(ax(p))-.030,abs(p[...,1]-NK)-.07,.02),ex(p))+sp(p),op(p),.014),(-.31,NK-.09,-.33),(.31,TOP+.36,.30),S,.0072,None,.22);b.add(lambda p:np.sqrt(op(p)**2+hoodf(p)**2)-.018,(-.27,HC[1]-.27,.0),(.27,HC[1]+.24,.33),'Belly',.0060,None,.25)
    for s in(-1,1):
        c=V(s*.150,TOP-.010,.140);b.ball(c,(.060,.060,.050),'Glow',(s*.55,.1,1),m=24);d=V(s*.45,.02,1);d/=np.linalg.norm(d);b.ball(c+d*.033,(.036,.014,.026),'Eyes',d,m=16);b.ball(c+d*.056+V(-.012,.012,0),(.008,)*3,'Belly',m=8);P=[c+V(-s*.062,.024,.036),c+V(-s*.012,.060,.036),c+V(s*.052,.052,.004)];b.add(lambda p,P=P:sm(.01,cone(p,P[0],P[1],.019,.024),cone(p,P[1],P[2],.024,.014)),*box(P,.04),S,.0056,None,.3)
    b.add(lambda p:both((abs(p[...,0])/.315+abs(p[...,1]-TOP-.205+.10*abs(p[...,0]))/.155-1)*.125,abs(p[...,2]+.165+.25*abs(p[...,0])*.6)-.014+.0035*np.cos(p[...,1]*120),.022),(-.34,TOP+.0,-.24),(.34,TOP+.39,-.13),'Fins',.0060,None,.28)
    for x,y,z,r in((0,TOP+.17,.075,.024),(-.075,TOP+.13,.105,.018),(.07,TOP+.20,.045,.017),(.03,TOP+.105,.142,.014),(-.04,TOP+.235,.0,.016)):n=V(x*3,.5,1);n/=np.linalg.norm(n);zz=max(np.linspace(-.1,.3,200)[ex(np.stack([np.full(200,x),np.full(200,y),np.linspace(-.1,.3,200)],-1))<0],default=z);b.ball((x,y,zz),(r,r,.007),'Spots',n,np.pi*.6,14)
    # tentacles
    def tent(P,r0,wt=None,face=(0,0,1),n=8,sl=S):
        P=np.array(P,float);T=np.linspace(0,len(P)-1,26);C=[]   # smooth line through the points
        for t in T:
            i=min(int(t),len(P)-2);u=t-i;p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)];C.append(.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3))
        R=r0*np.linspace(1,.22,26);b.add(lambda p:np.minimum.reduce([cone(p,x,y,a,c) for x,y,a,c in zip(C[:-1],C[1:],R[:-1],R[1:])]),*box(C,r0+.01),sl,.0062,wt,.24);f=V(*face)
        for k in np.linspace(3,24,n).astype(int):d=C[k]-C[k-1];d/=np.linalg.norm(d);m=f-(f@d)*d;m/=np.linalg.norm(m)+1e-9;b.ball(C[k]+m*R[k]*.86,(R[k]*.46,)*3,'Belly',m,m=10,w=wt)
    zf=fr(0,HEM+.1)
    for s in(-1,1):
        tent([(s*.060,NK-.015,.235),(s*.085,NK-.090,.272),(s*.080,NK-.175,.285),(s*.110,NK-.235,.305),(s*.165,NK-.235,.300),(s*.175,NK-.190,.285),(s*.145,NK-.180,.290)],.034)
        tent([(s*.165,NK-.010,.175),(s*.215,NK-.080,.200),(s*.235,NK-.165,.205),(s*.285,NK-.225,.200),(s*.335,NK-.205,.190),(s*.330,NK-.160,.190)],.032)
        tent([(s*.120,NK-.02,-.215),(s*.190,NK-.105,-.290),(s*.250,NK-.080,-.370),(s*.330,NK+.010,-.385),(s*.365,NK+.110,-.350),(s*.330,NK+.165,-.330),(s*.290,NK+.130,-.330)],.046,face=(0,.6,1) if 0 else (0,1,.2))
        tent([(s*.070,HEM+.09,-.215),(s*.120,HEM+.0,-.310),(s*.200,HEM-.085,-.360),(s*.300,HEM-.100,-.350),(s*.345,HEM-.040,-.330),(s*.310,HEM-.0,-.325)],.044,face=(0,1,-.3))
    tent([(0,NK-.10,-.215),(0,NK-.20,-.330),(.03,NK-.27,-.440),(.02,NK-.19,-.540),(-.03,NK-.07,-.545),(-.03,NK-.02,-.490),(-.02,NK-.06,-.455)],.050,face=(0,1,.4))
    # belly, gold from a sunken ship
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.019-.004*np.cos(p[...,1]*150),ell(p,(0,TC[1]-.030,z0),(TR[0]*.60,TR[1]*.56,.10)),.008),(-.2,.17,.03),(.2,NK,.28),'Belly',.0058,None,.3);belt(b,HEM+.040,'Gold','Gold',.022,.030,gem='Gem');cuffs(b,'Gold',1.45,.024,.022)
    for i in(0,1,2):cuffs(b,'Gem',1.52,.024,.006) if i==0 else None
    b.add(lambda p:(lambda z:both(cone(z,(LX,.10,0),(LX,.16,0),LR*1.26,LR*1.20),abs(z[...,1]-.128)-.014,.010))(ax(p)),(-.22,.09,-.13),(.22,.17,.13),'Gold',.0058,legw,.28);return b
FIT=fits(('starter','Deckhand',0,1,deckhand,dict(Shirt='#f7f3e8',Stripes='#2f5f9a',Pants='#7a5c40',Rope='#d9b77a',Scarf='#c8372f',Wood='#a86a3a',Metal='#5a5f6a',Handle='#c9a06a',Mop='#efe6d2',Soles='#8a6a4a')),
 ('gunner','Gunner',1,1,gunner,dict(Shirt='#f0e4cc',Vest='#4a3a2f',Pants='#8a3a2f',Boots='#33262a',Sash='#e0a83a',Bandana='#2f6f86',Dots='#f2d9a0',Leather='#7a4a2a',Iron='#3a3f4a',Brass='#e0ab3a',Rope='#d9c08a',Spark='#ff9a2a',Soles='#1c1416')),
 ('captain','Captain',1,1,captain,dict(Coat='#22407a',Gold='#e8b53a',Shirt='#f5efe0',Lace='#ffffff',Pants='#e6dcc4',Boots='#2f2226',Sash='#b5302a',Hat='#1c2f5a',Feather='#ffffff',Gem='#d62f3a',Leather='#6b3f26',Sheath='#3a2520',Parrot='#d8302a',Wing='#2f8fd0',Beak='#3a3540',Beak2='#ffc83a',Soles='#171013')),
 ('ghost','Ghost Pirate',1,0,ghost,dict(Coat='#2f5f66',Trim='#8fbfae',Pants='#1c3a42',Boots='#1a2e36',Hat='#24484f',Bone='#d8f7e6',Glow='#5fffc0',Fire='#a4ffe0',Scarf='#5a8a7a',Weed='#3f7a4a',Leather='#1f3338',Iron='#6a7f86',Soles='#10202a')),
 ('kraken','Kraken Suit',2,0,kraken,dict(Suit='#7a2f9a',Belly='#f5b8d8',Fins='#a84ac0',Spots='#b56ad8',Glow='#ffd23a',Gold='#e8b53a',Gem='#2fc0b0',Soles='#4a1a62')))
if __name__=='__main__':publish(FIT,'pirate')
