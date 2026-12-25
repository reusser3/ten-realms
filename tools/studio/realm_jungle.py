"""Jungle"""
from wear import *
def leafskirt(b,slot,slot2,y=HEM+.055,L=.150,n=15,w=.046):
    for k,(sl,yy,l,ph,g) in enumerate(((slot2,y-.004,L,.5,.020),(slot,y+.004,L*.78,0,.032))):
        def f(p,sl=sl,yy=yy,l=l,ph=ph,g=g):
            d=9
            for i in range(n):
                a=(i+ph)*2*np.pi/n;s,c=np.sin(a),np.cos(a);r=(abs(s/(TR[0]+g))**2.35+abs(c/(TR[2]+g))**2.35)**(-1/2.35);d=np.minimum(d,leaf(p,(s*r,yy,c*r),(s*r*1.22,yy-l,c*r*1.24),w,.007,(s,.35,c),.6))
            return d
        b.add(f,(-.33,yy-l-.02,-.31),(.33,yy+.03,.31),sl,.0060,lambda v:legw(v)*.30,.25)
def gatherer():
    b=Bag();pants(b,'Skin');shoes(b,'Skin');barearms(b);shirt(b,'Vest',sleeve=.165);leafskirt(b,'Leaves','Leaves2')
    b.add(lambda p:both(np.minimum(core(ax(p)),torso(ax(p)))-.034,abs(p[...,1]-HEM-.062)-.015,.012)+.003*np.sin(ang(p)*30+p[...,1]*160),(-.29,HEM+.03,-.28),(.29,HEM+.10,.28),'Rope',.0056,None,.35)
    beads(b,('Beads','Beads2'),NK-.028,.030,17,.0195,2.9,.030)
    for s in(-1,1):fin(b,'Tooth',(s*.020,NK-.066,fr(.02,NK-.07)+.034),(s*.028,NK-.118,fr(.02,NK-.10)+.044),.013,.010,(0,0,1),.8)
    armring(b,'Rope',.075,1.25);b.add(lambda p:(lambda z:both(cone(z,(LX*1.04,.09,0),(LX*1.04,.16,0),LR*1.12,LR*1.10),abs(z[...,1]-.120)-.012,.009))(ax(p)),(-.20,.09,-.12),(.20,.15,.12),'Rope',.0056,legw,.3)
    # basket of fruit on the back
    z=bk(0,TC[1]+.02)-.075;y=TC[1]-.01;wv=lambda p:.0032*np.sin(np.arctan2(p[...,0],p[...,2]-z)*11)*np.sign(np.sin(p[...,1]*115))
    b.add(lambda p:cut(boxy(np.stack([p[...,0]/(1+(p[...,1]-y)*1.3),p[...,1],p[...,2]],-1),(0,y-.01,z),(.132,.105,.085),2.6)+wv(p),-(p[...,1]-y-.062),.004),(-.17,y-.13,z-.11),(.17,y+.08,z+.10),'Basket',.0060,None,.4)
    c=V(-.045,y+.115,z-.005);b.add(lambda p:ell(p,c,(.055,.075,.055))-.004*np.cos((np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*3+p[...,1]*60))*np.cos((np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*3-p[...,1]*60)),c-.09,c+.09,'Pineapple',.0052,None,.4)
    for i in range(7):a=i*2*np.pi/7;fin(b,'Leaves',c+V(0,.060,0),c+V(np.sin(a)*.055,.150-.02*(i%2),np.cos(a)*.055),.017,.006,(np.sin(a),.2,np.cos(a)+.01),.6,.008)
    for i in range(4):a=-.5+i*.36;P=[V(.075,y+.150,z-.01)+V(np.sin(a)*r1*.6+.01*i,-h1,-.015*i+.02) for r1,h1 in((.02,.0),(.075,.035),(.095,.085),(.07,.13))];b.add(lambda p,P=P:sm(.01,*[cone(p,x,e,r0,r2) for x,e,r0,r2 in zip(P[:-1],P[1:],(.013,.025,.024),(.025,.024,.009))]),*box(P,.04),'Bananas',.0056,None,.3)
    b.ball((.075,y+.155,z+.01),(.018,.018,.018),'Basket');b.ball((.02,y+.075,z-.055),(.038,)*3,'Fruit');b.ball((-.02,y+.070,z+.045),(.036,)*3,'Fruit')
    for s in(-1,1):b.add(lambda p:both(core(p)-.026,np.maximum(abs(p[...,0]-s*(.115+.20*np.clip(p[...,1]-.36,0,.2)))-.012,p[...,1]-(NK-.008-p[...,2]*.10)),.006),(min(s*.08,s*.18)-.01,HEM+.07,-.24),(max(s*.08,s*.18)+.01,NK+.03,.25),'Rope',.0060,None,.3)
    return b
def explorer():
    b=Bag();pants(b,'Skin');b.add(lambda p:(lambda z:cut(su(cone(z,(LX,HY+.03,0),(LX,.150,0),LR*1.12,LR*1.22),both(torso(z)-.008,p[...,1]-(HEM+.02),.004),.03),p[...,1]-.150,.012))(ax(p)),(-.27,.13,-.24),(.27,HEM+.03,.24),'Shorts',.0070,legw,.2)
    shoes(b,'Boots',cuff='Socks',top=.120);barearms(b);shirt(b,'Shirt',sleeve=.105,hem=HEM);b.add(lambda p:(lambda z:both(arm(z,.012),abs(along(z)+.112)-.014,.008))(ax(p)),(-.38,EY2-.05,-.10),(.38,SY+.05,.10),'Shorts',.0058,armw,.25);belt(b,HEM+.045,'Leather','Metal')
    frontband(b,'Shorts',[(0,HEM+.08,0,NK-.02)],.012,.018);z0=lambda x,y,g=.018:fr(abs(x),y)+g
    for y in(NK-.05,NK-.105,NK-.16):b.ball((0,y,z0(0,y,.022)),(.0095,.0095,.006),'Metal',m=10)
    for s in(-1,1):
        c=V(s*.105,NK-.105,z0(.105,NK-.105,.006));b.add(lambda p:boxy(p,c,(.046,.040,.018),3),c-.06,c+.06,'Shirt',.0056,None,.3);b.add(lambda p:np.maximum(boxy(p,c,(.049,.043,.023),3),-(p[...,1]-c[1]-.012+abs(p[...,0]-c[0])*.2)),c-.065,c+.065,'Shorts',.0056,None,.3)
        fin(b,'Shirt',(s*.030,NK-.004,z0(.03,NK-.02,.030)),(s*.125,NK-.040,z0(.12,NK-.04,.028)),.032,.010,(s*.3,.5,1),.5)
    ring(b,'Scarf',NK+.000,.028,.024);fin(b,'Scarf',(0,NK-.01,z0(0,NK-.01,.030)),(-.035,NK-.085,z0(.03,NK-.08,.040)),.024,.008,(0,.1,1),.4);fin(b,'Scarf',(0,NK-.01,z0(0,NK-.01,.030)),(.035,NK-.075,z0(.03,NK-.08,.040)),.022,.008,(0,.1,1),.4);b.ball((0,NK-.010,z0(0,NK-.01,.034)),(.018,.016,.014),'Scarf')
    # hat
    cy=HC[1]+HR[1]*.40;b.add(lambda p:sm(.03,cut(ell(p,(0,cy,-.008),(HR[0]*1.16,TOP-cy+.075,HR[2]*1.17)),p[...,1]-cy,.01),both(ell(p,(0,cy+.012,.0),(HR[0]*1.62,.030,HR[2]*1.68)),-(p[...,1]-cy+.02),.01)+.5*np.clip(abs(p[...,0])-.2,0,1)*0),(-.36,cy-.04,-.35),(.36,TOP+.10,.35),'Hat',.0070,None,.18);b.add(lambda p:both(ell(p,(0,cy,-.008),(HR[0]*1.19,TOP-cy+.095,HR[2]*1.20)),abs(p[...,1]-cy-.052)-.021,.008),(-.27,cy+.01,-.26),(.27,cy+.10,.26),'Leather',.0060,None,.25);b.ball((0,TOP+.075,-.008),(.018,.012,.018),'Hat');fin(b,'Feather',(HR[0]*1.10,cy+.05,.05),(HR[0]*1.42,cy+.215,-.05),.030,.007,(0,.2,1),.6,.02)
    # backpack with a rolled blanket and a rope
    z=bk(0,TC[1])-.070;c=V(0,TC[1]+.01,z);b.add(lambda p:boxy(p,c,(.135,.125,.080),3),c-.16,c+.16,'Leather',.0066,None,.2);b.add(lambda p:np.maximum(boxy(p,c+V(0,.012,0),(.140,.122,.086),3),-(p[...,1]-c[1]-.028+abs(p[...,0])*.12)),c-.17,c+.17,'Pack',.0062,None,.22);b.add(lambda p:boxy(p,c+V(0,-.050,-.075),(.072,.044,.026),3),c+V(-.09,-.11,-.12),c+V(.09,.01,-.03),'Pack',.0056,None,.3)
    for s in(-1,1):b.ball(c+V(s*.060,.018,-.084),(.013,.013,.009),'Metal',m=10)
    b.ball(c+V(0,-.030,-.102),(.011,.011,.008),'Metal',m=10);T=[c+V(-.175,.155,.005),c+V(.175,.155,.005)];rod(b,'Blanket',T,.050,.0064)
    for s in(-1,1):b.add(lambda p:both(tube(T,.055)(p),abs(p[...,0]-s*.085)-.013,.005),*box(T,.07),'Leather',.0056,None,.3);b.ball(c+V(s*.200,.155,.005),(.030,.030,.030),'Scarf',(s,0,0))
    R=[c+V(.150+.020*np.sin(a),-.02+.062*np.cos(a),.0+.05*np.sin(a)) for a in np.linspace(0,2*np.pi,21)];rod(b,'Rope',R,.0135)
    for s in(-1,1):b.add(lambda p:both(core(p)-.026,np.maximum(abs(p[...,0]-s*(.115+.20*np.clip(p[...,1]-.36,0,.2)))-.015,p[...,1]-(NK-.030)),.006),(min(s*.08,s*.19)-.01,HEM+.06,-.24),(max(s*.08,s*.19)+.01,NK+.0,.25),'Leather',.0060,None,.3)
    return b
def dancer():
    b=Bag();pants(b,'Skin');shoes(b,'Skin');barearms(b);shirt(b,'Cloth',sleeve=.165);skirt(b,'Cloth',.140,pleat=9,amp=.007,trim='Gold');belt(b,HEM+.060,'Gold','Gold',.022,.030,gem='Gem')
    fin(b,'Feathers2',(0,HEM+.055,fr(0,HEM+.05)+.036),(0,.095,fr(0,.2)+.125),.060,.008,(0,.4,1),.35);fin(b,'Gold',(0,HEM+.050,fr(0,HEM+.05)+.044),(0,.150,fr(0,.2)+.110),.030,.009,(0,.4,1),.35)
    C=('Feathers','Feathers2','Feathers3')
    def fan(slot,n,a0,a1,o,r0,r1,w,z,lean=0,ph=0,th=.009):
        def f(p):
            d=9
            for i in range(n):a=a0+(a1-a0)*(i+ph)/(n-1);u=V(np.sin(a),np.cos(a),0);d=np.minimum(d,leaf(p,V(*o)+u*r0+V(0,0,z),V(*o)+u*r1+V(0,0,z+lean),w,th,(0,0,1),.5))
            return d
        m=r1+.03;b.add(f,(o[0]-m,o[1]-m*.75,o[2]+z+min(0,lean)-.03),(o[0]+m,o[1]+m,o[2]+z+max(0,lean)+.03),slot,.0064,None,.25)
    H=(0,HC[1]+.06,0);fan('Feathers',13,-1.75,1.75,H,.17,.455,.043,-.050,-.06);fan('Feathers2',12,-1.62,1.62,H,.17,.375,.041,-.022,-.03);fan('Feathers3',13,-1.70,1.70,H,.17,.300,.035,.006,-.01)
    cy=HC[1]+HR[1]*.42;b.add(lambda p:both(ell(p,(0,cy-.02,-.008),(HR[0]*1.17,TOP-cy+.06,HR[2]*1.18)),np.maximum(abs(p[...,1]-cy-.035)-.040,-9),.012),(-.27,cy-.02,-.26),(.27,cy+.10,.26),'Gold',.0060,None,.25);zz=lambda x:np.sqrt(max(0,1-(x/(HR[0]*1.17))**2))*HR[2]*1.16
    for i,x in enumerate((-.13,-.068,0,.068,.13)):b.ball((x,cy+.038+(.012 if i==2 else 0),zz(x)-.004),(.024,.026,.016) if i!=2 else (.034,.038,.022),'Gem' if i%2==0 else 'Feathers3',(x*3,0,1),np.pi*.6)
    b.add(lambda p:cut(ell(p,(0,cy-.02,-.008),(HR[0]*1.12,TOP-cy+.045,HR[2]*1.13)),p[...,1]-cy-.03,.01),(-.27,cy,-.26),(.27,TOP+.06,.26),'Cloth',.0068,None,.18)
    b.add(lambda p:both(core(ax(p))-.028,np.maximum(p[...,1]-NK-.002+p[...,2]*.10,NK-.090-.016*np.cos(ang(p)*13)-p[...,1]),.008),(-.29,NK-.13,-.27),(.29,NK+.05,.29),'Gold',.0060,None,.28);beads(b,('Gem','Feathers3'),NK-.045,.033,16,.013,6.29)
    # wings of feathers on the arms and a tail on the back
    for s in(-1,1):
        for i in range(6):
            t=.12+i*.15;A=V(SX+(WX-SX)*t+.02,SY+(WY-SY)*t-.035,-.02);fin(b,C[i%3],V(s*A[0],A[1],A[2]),V(s*(A[0]+.030),A[1]-.150-.012*(i%2),-.045),.028,.007,(0,0,1),.45,wt=armw)
    armring(b,'Gold',.070,1.32,.018);fan('Feathers',7,2.35,3.93,(0,HEM+.09,bk(0,HEM)-.03),.02,.255,.043,-.010,-.10);fan('Feathers3',6,2.45,3.83,(0,HEM+.09,bk(0,HEM)-.05),.02,.190,.038,-.012,-.06)
    b.add(lambda p:(lambda z:both(cone(z,(LX*1.04,.09,0),(LX*1.04,.16,0),LR*1.16,LR*1.14),abs(z[...,1]-.120)-.018,.010))(ax(p)),(-.20,.08,-.12),(.20,.16,.12),'Gold',.0056,legw,.3);return b
def jaguar():
    b=Bag();S='Fur';shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.005);shoes(b,S,g=.004)
    muz=lambda p:sm(.025,ell(p,(0,TOP-.060,HR[2]*1.02),(.120,.066,.140)),ell(ax(p),(.040,TOP-.078,HR[2]*1.42),(.052,.044,.058)));hood(b,S,extra=muz,hi=.46);nz=HR[2]*1.42
    b.add(lambda p:ell(ax(p),(.040,TOP-.080,nz+.016),(.047,.037,.050)),(-.10,TOP-.13,nz-.04),(.10,TOP-.03,nz+.08),'Belly',.0056,None,.3);b.ball((0,TOP-.040,nz+.040),(.030,.020,.022),'Dark')
    for s in(-1,1):
        fin(b,'Tooth',(s*.055,TOP-.100,nz+.030),(s*.052,TOP-.185,nz+.022),.017,.013,(0,0,1),.5);fin(b,'Tooth',(s*.022,TOP-.108,nz+.048),(s*.022,TOP-.140,nz+.046),.009,.008,(0,0,1),.5)
        c=V(s*.110,TOP+.002,.165);b.ball(c,(.034,.028,.026),'Glow',(s*.4,.2,1),np.pi*.62,18);b.ball(c+V(s*.006,0,.022),(.008,.021,.008),'Eyes',(s*.2,0,1),np.pi*.6,10);T=[c+V(-s*.050,.008,.026),c+V(s*.040,.036,.010)];rod(b,'Dark',T,[.013,.009])
        e=V(s*.165,TOP+.035,-.02);b.ball(e,(.058,.062,.032),S,(0,0,1),m=20);b.ball(e+V(0,-.002,.018),(.036,.040,.020),'Belly',(0,0,1),m=16)
        for k in range(3):rod(b,'Tooth',[V(s*.070,TOP-.075-.010*k,nz+.035),V(s*.175,TOP-.055-.030*k,nz+.040)],[.0045,.0025],.0044)
    # spots: rings of dark on the fur
    r=np.random.RandomState(4);full=lambda p:np.minimum(np.minimum(hoodf(p),core(ax(p))-.013),np.minimum(arm(ax(p),.005),9));pts=[]
    for _ in range(900):
        a=r.uniform(-np.pi,np.pi);y=r.uniform(HEM+.02,TOP+.04);d=V(np.sin(a),0,np.cos(a));lo,hi=0.,.6
        for _ in range(18):m=(lo+hi)/2;lo,hi=(m,hi) if full(np.array([[d[0]*m,y,d[2]*m]]))[0]<0 else (lo,m)
        c=V(d[0]*lo,y,d[2]*lo)
        if c[2]>.02 and (opening(c[None])[0]<.045 or y<NK+.05 and abs(c[0])<.18) or abs(y-NK)<.045 or c[2]>.1 and y>TOP-.12 or any(np.linalg.norm(c-o)<.068 for o in pts):continue
        pts.append(c)
    pts=pts[:52]
    for c in pts:
        e=.004;n=np.array([full((c+V(*o))[None])[0]-full((c-V(*o))[None])[0] for o in((e,0,0),(0,e,0),(0,0,e))]);n/=np.linalg.norm(n)+1e-9;R=.024;sp=lambda p,c=c,n=n:(lambda h,q0:np.maximum(abs(np.linalg.norm(q0,axis=-1)-R*.68)-R*.36,abs(h)-.0065))((p-c)@n,(p-c)-((p-c)@n)[...,None]*n);b.add(sp,c-.036,c+.036,'Dark',.0050,.0,.28)
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.0185,ell(p,(0,TC[1]+.005,z0),(TR[0]*.60,TR[1]*.58,.10)),.008),(-.2,.2,.03),(.2,NK,.27),'Belly',.0064,None,.22)
    leafskirt(b,'Feathers','Feathers2',HEM+.045,.120,15,.040);belt(b,HEM+.055,'Gold','Gold',.022,.038,gem='Gem');ring(b,'Gold',NK-.004,.040,.022);beads(b,('Gem','Tooth'),NK-.050,.036,13,.017,2.5,.03);cuffs(b,'Gold',1.50,.030,.022)
    # wooden club with stone teeth, and a feathered shield, on the back
    z=bk(0,.42)-.062;d=V(.60,.80,0);n=V(.80,-.60,0);c=V(.02,.43,z);T=[c-d*.10,c+d*.255];b.add(lambda p:np.minimum(np.maximum(np.maximum(abs((p-c-d*.08)@n)-.042,abs((p-c-d*.08)@d)-.165),abs(p[...,2]-z)-.018)*.9,cone(p,c-d*.24,c-d*.05,.018,.020)),c-V(.24,.27,.05),c+V(.27,.27,.05),'Wood',.0058,None,.3)
    for k in(-1,1):
        for i in range(5):e=c+d*(-.045+i*.064)+n*k*.040;fin(b,'Stone',e,e+n*k*.040,.028,.010,(0,0,1),.5)
    P=[V(0,HEM-.01,-.17),V(-.03,HEM-.09,-.28),V(-.13,HEM-.10,-.35),V(-.20,HEM+.0,-.36),V(-.19,HEM+.10,-.34)];b.add(lambda p:sm(.03,*[cone(p,x,y,.032,.030) for x,y in zip(P[:-1],P[1:])]),*box(P,.05),S,.0062,None,.25);b.ball(P[-1],(.036,.045,.036),'Dark');return b
def golem():
    b=Bag();S='Stone'
    def cr(p,k=30):q0=p*k;return .0048*np.sin(q0[...,0]+1.3*np.sin(q0[...,1]*.7))*np.sin(q0[...,1]+1.1*np.sin(q0[...,2]*.8))*np.sin(q0[...,2]+.5)
    bl=lambda p,c,r,e=4.5:boxy(p,c,r,e)
    shoes(b,S,g=.006);b.add(lambda p:(lambda z:bl(z,(LX*1.02,.165,0),(LR*1.18,.088,LR*1.16)))(ax(p))+cr(p),(-.21,.07,-.12),(.21,.27,.12),'Stone2',.0062,legw,.3)
    b.add(lambda p:bl(p,(0,HEM+.015,0),(TR[0]*1.02,.060,TR[2]*1.04),3.4)+cr(p),(-.26,HEM-.06,-.24),(.26,HEM+.09,.24),'Stone2',.0066,None,.3)
    b.add(lambda p:both(core(ax(p))-.026,np.maximum(p[...,1]-NK-.01,HEM+.062-p[...,1]),.010)+cr(p),(-.29,HEM+.04,-.28),(.29,NK+.04,.30),S,.0064,None,.3)
    b.add(lambda p:(lambda z:bl(z,(SX+.055,SY-.012,0),(.105,.088,.108),3.6))(ax(p))+cr(p),(-.38,SY-.12,-.13),(.38,SY+.10,.13),'Stone2',.0064,.35,.3);b.add(lambda p:(lambda z:bl(z,(EX2+.030,EY2-.020,-.0),(.066,.062,.070),3.6))(ax(p))+cr(p),(-.40,EY2-.10,-.09),(.40,EY2+.06,.09),S,.0060,armw,.3)
    b.add(lambda p:handf(p)-.016+cr(p),(-.53,WY-H*2.7,-.11),(.53,WY+H*1.3,.18),'Stone2',.0064,armw,.28)
    # carved stone head with an open face
    op=lambda p:boxy(p,(0,HC[1]-.030,.24),(HR[0]*.82,HR[1]*.60,.26),4);hs=lambda p:boxy(p,(0,HC[1]+.030,-.014),(HR[0]*1.20,HR[1]*1.02,HR[2]*1.22),3.6)
    b.add(lambda p:cut(hs(p)+cr(p),op(p),.012),(-.28,NK-.02,-.28),(.28,TOP+.06,.28),S,.0066,None,.3);b.add(lambda p:both(hs(p)-.012,np.maximum(abs(op(p)-.020)-.018,.06-p[...,2]),.006),(-.28,HC[1]-.24,.04),(.28,HC[1]+.21,.30),'Stone2',.0060,None,.3)
    # crown: steps, sun and carved eyes
    for i,(w,h) in enumerate(((.250,.050),(.190,.050),(.125,.050))):y=TOP+.045+i*.052;b.add(lambda p,y=y,w=w,h=h:bl(p,(0,y,-.014),(w,h*.62,w*.86),5)+cr(p)*.6,(-w-.02,y-h,-w-.03),(w+.02,y+h,w+.02),S if i%2 else 'Stone2',.0064,None,.28)
    zf=HR[2]*1.22-.016
    for s in(-1,1):
        c=V(s*.110,TOP-.028,zf);b.add(lambda p,c=c:both(boxy(p,c,(.044,.024,.024),4),p[...,0]*0-1,.004),c-.06,c+.06,'Glow',.0050,None,.3);T=[c+V(-s*.056,.018,.012),c+V(s*.056,.044,.006)];rod(b,'Stone2',T,.016)
    b.ball((0,TOP+.050,zf-.020),(.034,.034,.026),'Glow');R=[V(.052*np.sin(a),TOP+.050+.052*np.cos(a),zf-.012) for a in np.linspace(0,2*np.pi,25)];rod(b,'Gold',R,.011)
    # glowing cracks and a heart
    G=[]
    f2=lambda x,y,g=.028:V(x,y,fr(abs(x),y)+g);hc=f2(0,TC[1]+.055,.024);b.ball(hc,(.050,.050,.022),'Glow',end=np.pi*.6);R=[hc+V(.062*np.sin(a),.062*np.cos(a),.004) for a in np.linspace(0,2*np.pi,25)];rod(b,'Gold',R,.013)
    for L in([(.06,.44),(.105,.470),(.135,.450),(.165,.485)],[(-.06,.425),(-.10,.440),(-.125,.405),(-.170,.410)],[(.045,.385),(.080,.360),(.075,.335),(.115,.325)],[(-.045,.390),(-.070,.360),(-.110,.350),(-.120,.325)]):rod(b,'Glow',[f2(x,y,.025) for x,y in L],[.0095,.008,.0075,.004],.0050)
    k2=lambda x,y:V(x,y,bk(abs(x),y)-.025)
    for L in([(0,.49),(.03,.455),(-.01,.425),(.035,.385),(.01,.345)],[(.03,.455),(.09,.465),(.13,.44)],[(-.01,.425),(-.07,.415),(-.10,.375),(-.16,.37)],[(.035,.385),(.10,.375),(.12,.34)]):rod(b,'Glow',[k2(x,y) for x,y in L],.0085,.0050)
    hk=lambda x,y:V(x,y,-(HR[2]*1.22+.014)*(max(0,1-abs(x/(HR[0]*1.2))**3.6-abs((y-HC[1]-.03)/(HR[1]*1.02))**3.6))**(1/3.6)-.012)
    for L in([(-.02,.86),(.02,.80),(-.03,.74),(.01,.68),(-.02,.60)],[(.02,.80),(.08,.785),(.11,.74)],[(-.03,.74),(-.09,.72),(-.12,.66)]):rod(b,'Glow',[hk(x,y) for x,y in L],.0085,.0050)
    # moss, vines and a flower
    tuft=lambda p:.010*np.sin(p[...,0]*58)*np.sin(p[...,1]*58+1)*np.sin(p[...,2]*58)
    for c,r in(((.27,SY+.062,.0),(.090,.030,.090)),((-.30,SY+.052,.02),(.060,.028,.070)),((-.17,TOP+.055,-.06),(.095,.032,.12)),((.16,TOP+.060,.06),(.060,.026,.070)),((.10,TOP+.165,-.06),(.070,.024,.055)),((0,NK+.004,.0),(.0,.0,.0))):
        if r[0]:b.add(lambda p,c=c,r=r:ell(p,c,r)+tuft(p),V(*c)-V(*r)-.02,V(*c)+V(*r)+.02,'Moss',.0060,.35 if abs(c[0])>.25 else None,.3)
    ring(b,'Moss',NK+.010,.036,.020);V0=[V(-.20,TOP+.03,.10),V(-.255,TOP-.08,.12),V(-.262,TOP-.20,.09),V(-.27,TOP-.31,.11)];rod(b,'Moss',V0,[.011,.010,.009,.006])
    for i,c in enumerate(V0[1:]):fin(b,'Leaves',c,c+V(-.05,-.02+.03*(i%2),.03),.018,.006,(0,.4,1),.6)
    c=V(.175,TOP+.095,.10)
    for i in range(5):a=i*2*np.pi/5;b.ball(c+V(np.sin(a)*.028,np.cos(a)*.028,0),(.022,.022,.012),'Flower',m=12)
    b.ball(c+V(0,0,.010),(.015,.015,.012),'Gold',m=10);return b
FIT=fits(('starter','Fruit Gatherer',0,1,gatherer,dict(Vest='#a5713d',Leaves='#5fae4a',Leaves2='#3f8038',Rope='#d9b77a',Beads='#e8633a',Beads2='#f2c84a',Tooth='#fbf4e0',Basket='#b98a4a',Pineapple='#e8a53a',Bananas='#f7d64a',Fruit='#d8374a',Soles='#a5764a')),
 ('explorer','Explorer',1,1,explorer,dict(Shirt='#d9c79a',Shorts='#a58a5a',Hat='#e6d6ae',Leather='#7a4a2a',Pack='#6f8a4a',Metal='#d9a441',Scarf='#c8432f',Blanket='#4f7fa0',Rope='#e2c68a',Feather='#3fa08a',Socks='#f0e6cc',Boots='#6b4226',Soles='#33211a')),
 ('dancer','Feather Dancer',1,1,dancer,dict(Cloth='#f3ead6',Feathers='#2f9a7a',Feathers2='#e8433a',Feathers3='#f7b52f',Gold='#e8b53a',Gem='#2f7fd0',Soles='#a5764a')),
 ('jaguar','Jaguar Warrior',2,0,jaguar,dict(Fur='#e8a53a',Dark='#33231a',Belly='#fbeccb',Tooth='#fffaf0',Glow='#8ff05a',Gold='#e8b53a',Gem='#2fa08a',Feathers='#2f9a7a',Feathers2='#d8432f',Wood='#7a4a2a',Stone='#2f3038',Soles='#a5702a')),
 ('golem','Temple Golem',2,0,golem,dict(Stone='#a9a894',Stone2='#86876f',Glow='#4af0d0',Gold='#e0ab3a',Moss='#6f9a3a',Leaves='#5fae4a',Flower='#ff8ab0',Soles='#5f5f50')))
if __name__=='__main__':publish(FIT,'jungle')
