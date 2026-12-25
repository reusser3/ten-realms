"""Volcano forge"""
from wear import *
CR=Cracks(.120,3)
def rockp(p,a=.0042):return a*np.sin(p[...,0]*36+1.2*np.sin(p[...,1]*23))*np.sin(p[...,1]*31+1)*np.sin(p[...,2]*34)
def disc(b,slot,c,n,r,h,g=.0058,wt=None,hole=0,keep=.28):
    c=V(*c);n=V(*n)/np.linalg.norm(n);f=lambda p:(lambda u,q0:np.maximum(both(np.linalg.norm(q0,axis=-1)-r,abs(u)-h,min(h,.010)),hole-np.linalg.norm(q0,axis=-1)))((p-c)@n,(p-c)-((p-c)@n)[...,None]*n);b.add(f,c-r-.015-h,c+r+.015+h,slot,g,wt,keep)
def miner():
    b=Bag();pants(b,'Overalls',.012);shoes(b,'Boots',cuff='Boots',top=.128);shirt(b,'Shirt',sleeve=.045);cuffs(b,'Shirt',1.30,.055,.016);b.add(lambda p:np.maximum(np.maximum(np.minimum(core(ax(p)),torso(ax(p)))-.018,HEM-.03-p[...,1]),np.where(p[...,2]>0,np.maximum(p[...,1]-(NK-.085),np.where(p[...,1]>HEM+.09,abs(p[...,0])-.125,-9)),p[...,1]-HEM-.10)),(-.27,HEM-.05,-.26),(.27,NK-.05,.27),'Overalls',.0064,None,.25)
    for s in(-1,1):
        b.add(lambda p:both(core(p)-.022,np.maximum(np.maximum(abs(p[...,0]-s*(.095+.16*np.clip(p[...,1]-.38,0,.2)))-.018,p[...,1]-(NK-.010-p[...,2]*.10)),HEM+.06-p[...,1]),.006),(min(s*.05,s*.18)-.01,HEM+.05,-.26),(max(s*.05,s*.18)+.01,NK+.03,.27),'Overalls',.0060,None,.3);y=NK-.115;b.ball((s*.097,y,fr(.097,y)+.024),(.018,.018,.012),'Brass',(s*.4,0,1),np.pi*.6,14)
    z=fr(0,TC[1]-.01)+.022;b.add(lambda p:boxy(p,(0,TC[1]-.015,z),(.060,.046,.010),4),(-.08,TC[1]-.08,z-.03),(.08,TC[1]+.05,z+.03),'Patch',.0052,None,.3);b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.028,abs(p[...,1]-HEM-.028)-.018,.010),(-.28,HEM-.0,-.27),(.28,HEM+.06,.27),'Leather',.0060,None,.25);b.ball((0,HEM+.028,fr(0,HEM+.03)+.026),(.030,.026,.016),'Brass',end=np.pi*.6)
    ring(b,'Scarf',NK+.004,.030,.024,.3)
    # goggles worn round the neck
    for s in(-1,1):c=V(s*.052,NK-.035,fr(.052,NK-.035)+.040);n=V(s*.22,.10,1);disc(b,'Brass',c,n,.044,.020);b.ball(c+n*.016,(.031,.031,.014),'Glass',n,np.pi*.6)
    rod(b,'Brass',[V(-.016,NK-.030,fr(0,NK)+.050),V(.016,NK-.030,fr(0,NK)+.050)],.011);b.add(lambda p:both(core(ax(p))-.034,np.maximum(abs(p[...,1]-NK+.030)-.013,.09-abs(p[...,0])+np.where(p[...,2]<0,-9,0)),.006),(-.29,NK-.06,-.28),(.29,NK+.0,.28),'Leather',.0058,None,.3)
    # basket of glowing lava stones, and a pickaxe
    zb=bk(0,.40)-.090;y=.385;b.add(lambda p:cut(boxy(np.stack([p[...,0]/(1+(p[...,1]-y)*1.1),p[...,1],p[...,2]],-1),(0,y-.01,zb),(.140,.120,.088),3)+.0034*np.sin(np.arctan2(p[...,0],p[...,2]-zb)*12)*np.sign(np.sin(p[...,1]*105)),-(p[...,1]-y-.070),.004),(-.19,y-.15,zb-.12),(.19,y+.09,zb+.11),'Basket',.0060,None,.38)
    for i,(x,h,z,r) in enumerate(((-.065,.085,.01,.055),(.055,.090,-.02,.058),(-.005,.105,.035,.046),(-.01,.080,-.050,.046),(.100,.075,.035,.036),(-.105,.070,-.040,.034))):
        c=V(x,y+h,zb+z);cc=Cracks(.050,i+2,900);o=.18*i;f=lambda p,c=c,r=r:boxy(p,c,(r,r*.86,r*.92),3.2)+rockp(p*1.6,.004);k=lambda p,c=c,cc=cc:cc((p-c)*1.+V(0,.55,0));b.add(lambda p:f(p)+.009*np.clip(1-k(p)/.013,0,1),c-r-.012,c+r+.012,'Rock',.0056,None,.3);b.add(lambda p:np.maximum(f(p)+.0005,k(p)-.0070),c-r-.012,c+r+.012,'Lava',.0052,None,.4)
    A=V(.215,.190,zb+.030);B=V(-.215,.715,zb-.100) if 0 else V(.250,.730,zb-.0);rod(b,'Wood',[A,B],.0165);d=(B-A)/np.linalg.norm(B-A);h=B-d*.035;P=[h+V(x,-.55*x*x*4,0) for x in np.linspace(-.165,.165,11)];b.add(lambda p:np.minimum.reduce([cone(p,x,e,r0,r1) for x,e,r0,r1 in zip(P[:-1],P[1:],[.006,.014,.019,.022,.026,.028,.026,.022,.019,.014],[.014,.019,.022,.026,.028,.026,.022,.019,.014,.006])]),*box(P,.035),'Iron',.0056,None,.3);disc(b,'Brass',h,d,.034,.020);return b
def smith():
    b=Bag();pants(b,'Pants',.008);shoes(b,'Boots',cuff='Iron',top=.128);barearms(b);shirt(b,'Shirt',sleeve=.150)
    # thick leather apron
    ap=lambda p:(lambda k:np.maximum(boxy(np.stack([p[...,0]/(1+.12*k),p[...,1]*0+TC[1],p[...,2]/(1+.16*k)],-1),TC,(TR[0]+.024,.2,TR[2]+.026),2.3),p[...,1]-HEM-.09))(np.clip((HEM+.08-p[...,1])/.16,0,1))
    def fa(p,k=0):x=abs(p[...,0]);return np.maximum(np.maximum(np.minimum(np.maximum(core(ax(p))-.024-k,HEM+.05-p[...,1]),ap(p)-k),np.maximum(p[...,1]-(NK-.060)-k,.105-k-p[...,1])),np.maximum(-p[...,2]+.03,x-(.118+.11*np.clip((HEM+.13-p[...,1])/.05,0,1))-k))
    b.add(fa,(-.27,.09,.0),(.27,NK-.04,.31),'Apron',.0062,None,.28);b.add(lambda p:np.maximum(fa(p,.004),np.minimum(np.minimum(NK-.074-p[...,1]+0*p[...,0],9)*-1-.0,p[...,1]-.122)),(-.28,.08,.0),(.28,NK-.03,.32),'Trim',.0056,None,.3)
    for s in(-1,1):b.add(lambda p:both(core(p)-.026,np.maximum(np.maximum(abs(p[...,0]-s*(.090+.10*np.clip(p[...,1]-.38,0,.2)))-.014,p[...,1]-(NK-.004-p[...,2]*.10)),np.where(p[...,2]>0,NK-.085-p[...,1],HEM+.05-p[...,1])),.006),(min(s*.05,s*.16)-.01,HEM+.05,-.26),(max(s*.05,s*.16)+.01,NK+.03,.27),'Trim',.0060,None,.3);y=NK-.078;b.ball((s*.092,y,fr(.092,y)+.034),(.015,.015,.010),'Brass',(s*.4,0,1),np.pi*.6,12)
    zf=lambda y:fr(0,y,ap);b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.037,abs(p[...,1]-HEM-.055)-.022,.010),(-.29,HEM+.02,-.29),(.29,HEM+.09,.29),'Leather',.0060,None,.25);b.ball((0,HEM+.055,fr(0,HEM+.05)+.034),(.038,.034,.018),'Brass',end=np.pi*.6)
    # flame mark on the apron
    zz=fr(0,TC[1]+.02)+.022;fin(b,'Lava',(0,TC[1]-.030,zz),(0,TC[1]+.075,zz+.002),.034,.009,(0,0,1),.75);fin(b,'Lava',(-.022,TC[1]-.030,zz),(-.042,TC[1]+.040,zz),.018,.009,(0,0,1),.75);fin(b,'Lava',(.022,TC[1]-.030,zz),(.042,TC[1]+.045,zz),.018,.009,(0,0,1),.75);fin(b,'Brass',(0,TC[1]-.022,zz+.006),(0,TC[1]+.030,zz+.006),.016,.008,(0,0,1),.75)
    # big gloves
    b.add(lambda p:handf(p)-.010,(-.52,WY-H*2.6,-.10),(.52,WY+H*1.2,.17),'Gloves',.0064,armw,.28);b.add(lambda p:(lambda z:both(cone(z,(EX2,EY2,-.012),(WX+U[0]*.02,WY+U[1]*.02,.024),A1*1.60,A1*1.28),abs(along(z)+.040)-.042,.012))(ax(p)),(-.45,WY-.05,-.12),(.45,EY2+.05,.15),'Gloves',.0062,armw,.25);b.add(lambda p:(lambda z:both(cone(z,(EX2,EY2,-.012),(WX+U[0]*.02,WY+U[1]*.02,.024),A1*1.68,A1*1.36),abs(along(z)+.072)-.010,.008))(ax(p)),(-.45,WY-.05,-.12),(.45,EY2+.06,.15),'Brass',.0060,armw,.28)
    # tongs on the belt
    x=-.200;zz=fr(.2,HEM+.04)+.050
    for s in(-1,1):rod(b,'Iron',[V(x+s*.012,HEM+.100,zz+.004),V(x-s*.010,HEM+.040,zz),V(x-s*.022,HEM-.060,zz+.012)],[.009,.010,.008],.0052)
    # anvil and a glowing hammer on the back
    z=bk(0,.40)-.090;c=V(-.0,.400,z);b.add(lambda p:sm(.012,boxy(p,c+V(0,.075,0),(.125,.042,.062),5),cone(p*V(1,1.25,1),(c+V(.10,.078,0))*V(1,1.25,1),(c+V(.225,.090,0))*V(1,1.25,1),.048,.012)*.85,boxy(p,c+V(0,.010,0),(.062,.055,.045),3.5),boxy(p,c+V(0,-.060,0),(.105,.034,.060),5)),c-V(.15,.12,.09),c+V(.27,.14,.09),'Iron',.0062,None,.28)
    for s in(-1,1):b.add(lambda p:both(core(p)-.030,np.maximum(abs(p[...,0]-s*(.125+.16*np.clip(p[...,1]-.36,0,.2)))-.014,p[...,1]-NK+.02),.006),(min(s*.08,s*.19)-.01,HEM+.08,-.26),(max(s*.08,s*.19)+.01,NK,-.05),'Leather',.0060,None,.3)
    d=V(-.45,.893,0);n=V(d[1],-d[0],0);z2=z-.092;A=V(.155,.180,z2);B=A+d*.500;rod(b,'Wood',[A,B],.0175);H0=B-d*.02;hm=lambda p,g=0:np.maximum(np.maximum(abs((p-H0)@d)-.050-g,abs(p[...,2]-z2)-.046-g),abs((p-H0)@n)-.105)
    b.add(lambda p:hm(p)+.0*p[...,0],H0-.15,H0+.15,'Iron',.0062,None,.28);b.add(lambda p:np.maximum(hm(p,.006),abs(abs((p-H0)@n)-.082)-.014),H0-.15,H0+.15,'Lava',.0060,None,.3);rod(b,'Leather',[A,A+d*.10],.022);b.ball(A,(.025,)*3,'Brass')
    # headband with goggles
    y=HC[1]+.200;return b
def knight():
    b=Bag();R='Armor';pants(b,'Mail',.004);rp=rockp;f0=lambda p:np.maximum(np.maximum(core(ax(p))-.028,HEM+.045-p[...,1]),p[...,1]-(NK-.004-p[...,2]*.10))+rp(p);cracked(b,f0,(-.29,HEM+.03,-.28),(.29,NK+.05,.29),R,'Lava',CR,.0050,.009,.0062,None,.30);shirt(b,'Mail',g=.008)
    shoes(b,R,g=.007);b.add(lambda p:(lambda z:both(cone(z,(LX,.08,0),(LX,.18,0),LR*1.30,LR*1.24),abs(z[...,1]-.140)-.036,.014))(ax(p))+rp(p),(-.22,.08,-.13),(.22,.20,.13),R,.0060,legw,.28);b.add(lambda p:(lambda z:both(cone(z,(LX,.08,0),(LX,.18,0),LR*1.36,LR*1.30),abs(z[...,1]-.170)-.008,.006))(ax(p)),(-.22,.15,-.13),(.22,.19,.13),'Brass',.0058,legw,.3)
    # layered shoulder plates with spikes
    for k in(0,1):
        sh=lambda p,k=k:(lambda z:np.maximum(ell(z,(SX+.040+.018*k,SY-.004-.040*k,0),(.108-.008*k,.088,.112-.006*k)),-((z[...,1]-SY)+.62*(z[...,0]-SX-.02)+.030+.055*k)))(ax(p))+rp(p);lo,hi=(-.38,SY-.16,-.13),(.38,SY+.10,.13);b.add(sh,lo,hi,R,.0060,.42,.3);b.add(lambda p,k=k:np.maximum(sh(p)-.005,((ax(p)[...,1]-SY)+.62*(ax(p)[...,0]-SX-.02)+.030+.055*k)-.020),lo,hi,'Brass',.0058,.42,.3)
    for s in(-1,1):
        for (x,y,z,L) in((.225,SY+.070,.0,.135),(.215,SY+.055,.060,.095),(.215,SY+.055,-.060,.095)):fire(b,'Horns',(s*x,y,z),(s*(x+L*.55),y+L,z*1.5),.028,(s*L*.14,0,0),wt=.42)
    # chest core
    z=fr(0,TC[1]+.045)+.026;disc(b,'Brass',(0,TC[1]+.045,z),(0,0,1),.060,.016);b.ball((0,TC[1]+.045,z+.010),(.044,.044,.020),'Lava',end=np.pi*.6,m=22);b.ball((0,TC[1]+.045,z+.022),(.024,.024,.012),'Core',end=np.pi*.6,m=16)
    n=11;sk=skirt(b,R,.140,HEM+.075,.18,0,0,.024,gap=lambda p:.020-abs(((ang(p)*n/(2*np.pi))%1)-.5)*2*np.pi/n*.24,keep=.28);b.add(lambda p:np.maximum(sk(p)-.005,p[...,1]-.168),(-.33,.13,-.32),(.33,.19,.32),'Lava',.0060,lambda v:legw(v)*.30,.3);belt(b,HEM+.060,'Leather','Brass',.024,.042,gem='Lava')
    b.add(lambda p:handf(p)-.012+rp(p),(-.52,WY-H*2.6,-.10),(.52,WY+H*1.2,.17),R,.0064,armw,.28);cuffs(b,R,1.60,.040,.034);cuffs(b,'Brass',1.68,.010,.008);cuffs(b,'Lava',1.64,.050,.006)
    # helmet: open face, cheek guards, horns and a crest of fire
    cy=HC[1]+HR[1]*.38;op=lambda p:sm(.02,boxy(p,(0,HC[1]-.02,.24),(HR[0]*.80,HR[1]*.52,.27),3.4),boxy(p,(0,HC[1]-.17,.26),(.055,.14,.24),3));hf=lambda p:cut(both(hoodf(p,.006),NK+.012-p[...,1],.012)+rp(p),op(p),.010)
    cracked(b,hf,(-.29,NK-.01,-.29),(.29,TOP+.07,.29),R,'Lava',Cracks(.120,11),.0046,.008,.0064,None,.28);b.add(lambda p:np.maximum(hf(p)-.008,op(p)-.024),(-.29,NK-.01,-.03),(.29,TOP+.07,.30),'Brass',.0058,None,.3)
    b.add(lambda p:cone(p*V(1.2,1,1),(0,cy+.07,.243),(0,EY-.010,fr(0,EY)+.040),.030,.014)*.8,(-.05,EY-.05,.15),(.05,cy+.12,.29),'Brass',.0056,None,.3)
    for s in(-1,1):H0=[V(s*.200,HC[1]+.150,.0),V(s*.290,HC[1]+.180,.015),V(s*.345,HC[1]+.260,.03),V(s*.335,HC[1]+.365,.035),V(s*.285,HC[1]+.440,.030)];b.add(lambda p,H0=H0:sm(.015,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(H0[:-1],H0[1:],(.052,.046,.036,.022),(.046,.036,.022,.005))])-.003*np.sin(p[...,1]*110+abs(p[...,0])*60),*box(H0,.06),'Horns',.0058,None,.28);disc(b,'Brass',(s*.215,HC[1]+.152,.0),(s,.25,0),.058,.018)
    for i,(a,L,w) in enumerate(((-.62,.12,.036),(-.25,.20,.044),(.15,.25,.050),(.58,.24,.050),(1.0,.21,.046),(1.42,.17,.040),(1.85,.12,.034))):
        n0=V(0,np.cos(a),-np.sin(a));o=V(0,HC[1]+.012,-.012)+n0*V(0,HR[1]*1.13,HR[2]*1.25)-n0*.02;t=V(0,.35,-.9);fire(b,'Lava' if i%2 else 'Flame',o,o+n0*L+t*L*.45,w,n0*L*.10,.0062)
    # a sword of cooled lava on the back
    z=bk(0,.42)-.080;d=V(.60,.80,0);n=V(-.80,.60,0);c=V(0,.42,z);A=c-d*.300;B=c+d*.150;bl=lambda p,g=0:(lambda u,v:np.maximum(np.maximum(abs(v)-.046*np.clip((u+.04)/.10,.0,1)-g,abs(p[...,2]-z)-.018*(1-.6*np.clip(abs(v)/.046,0,1))-g*.5),np.maximum(-u-0,u-.45)))((p-A)@d,(p-A)@n)*.85
    b.add(bl,*box([A,B],.07),R,.0056,None,.28);b.add(lambda p:np.maximum(bl(p,.004),abs((p-A)@n+.012*np.sin((p@d)*55))-.009),*box([A,B],.07),'Lava',.0052,None,.35);rod(b,'Brass',[B-n*.080,B+n*.080],[.017,.017]);rod(b,'Leather',[B,B+d*.105],.018);b.ball(B+d*.125,(.028,)*3,'Lava');return b
def mage():
    b=Bag();shoes(b,'Boots');shirt(b,'Robe');fl=lambda p:.022*abs(np.sin(ang(p)*5))**.7;f=longskirt(b,'Robe',None,low=.048,flare=.16,pleat=10)
    # flames climb up from the hem
    fk=lambda p:.105+.060*abs(((ang(p)*13/(2*np.pi)+.25*np.sin(p[...,1]*26))%1)-.5)*2+.045*np.cos(np.floor(ang(p)*13/(2*np.pi))*2.4);w=lambda v:legw(v)*.25
    b.add(lambda p:np.maximum(f(p)-.005,(p[...,1]-fk(p))*.5),(-.33,.03,-.32),(.33,.25,.32),'Lava',.0060,w,.32);b.add(lambda p:np.maximum(f(p)-.009,(p[...,1]-fk(p)+.055)*.5),(-.33,.03,-.32),(.33,.20,.32),'Flame',.0060,w,.32)
    widesleeves(b,'Robe','Lava',2.0);sashbelt(b,'Sash',HEM+.055,.032,.028,False);z=fr(0,HEM+.055)+.030;b.ball((0,HEM+.055,z),(.042,.040,.020),'Gold',end=np.pi*.6);b.ball((0,HEM+.055,z+.015),(.026,.025,.014),'Lava',end=np.pi*.6);frontband(b,'Gold',[(-.045,HEM+.085,-.060,NK-.03),(.045,HEM+.085,.060,NK-.03)],.009,.018)
    # collar of flames
    for k,(sl,L,g0,n,y) in enumerate((('Lava',.120,.038,13,NK-.020),('Flame',.080,.050,13,NK-.010))):
        def cf(p,L=L,g0=g0,n=n,y=y,k=k):
            d=9
            for i in range(n):a=(i+.5*k)*2*np.pi/n;s,c=np.sin(a),np.cos(a);r=(abs(s/(HR[0]+g0))**2.2+abs(c/(HR[2]+g0+.02))**2.2)**(-1/2.2);d=np.minimum(d,leaf(p,(s*r*.96,y+.018,c*r*.96),(s*(r+.085),y-L,c*(r+.055)),.040,.010,(s,.5,c),.6))
            return d
        b.add(cf,(-.37,y-L-.02,-.34),(.37,y+.05,.36),sl,.0060,None,.3)
    # hood with a crown of fire
    hood(b,'Robe',extra=lambda p:cone(p,(0,TOP-.08,-.10),(0,TOP+.075,-.215),.120,.030),rim='Gold',op=lambda p:opening(p,-.035,.84,.60));y=HC[1]+.185;b.add(lambda p:both(hoodf(p,.008),abs(p[...,1]-y-.06*np.clip(p[...,2],0,1))-.020,.010),(-.28,y-.05,-.29),(.28,y+.07,.31),'Gold',.0060,None,.28)
    for i in range(9):
        a=(i-4)*.36;s,c=np.sin(a),np.cos(a);r=1/np.hypot(s/(HR[0]*1.0),c/(HR[2]*1.04));L=.235-.026*abs(i-4);o=V(s*r,y+.028,c*r-.01);fire(b,'Lava' if i%2==0 else 'Flame',o,o+V(s*.050,L,c*.020-.02),.038,(.020*(1 if i%2 else -1),0,.012))
    b.ball((0,y+.008,.222),(.030,.036,.018),'Lava',end=np.pi*.6);b.ball((0,y+.010,.236),(.016,.020,.012),'Core',end=np.pi*.6)
    # staff with a ball of fire, and a small flame in the other hand
    t=held(b,'Staff',.03,.80,[.015,.018]);c=t+V(0,.120,0)
    for i in range(4):a=i*np.pi/2+.4;v=V(np.sin(a),0,np.cos(a));rod(b,'Staff',[t-V(0,.03,0),t+v*.060+V(0,.030,0),t+v*.080+V(0,.095,0),t+v*.050+V(0,.150,0)],[.016,.014,.012,.006],.0056,1.)
    b.ball(c,(.056,)*3,'Flame',w=1.,m=20)
    for i in range(6):a=i*np.pi/3;v=V(np.sin(a),0,np.cos(a));fire(b,'Lava',c+v*.030+V(0,-.02,0),c+v*.026+V(.0,.165-.035*(i%2),0),.026,v*.022,wt=1.,g=.0056)
    for yy in(.70,.60):rod(b,'Gold',[V(t[0],yy-.012,t[2]),V(t[0],yy+.012,t[2])],.0225,w=1.)
    h=V(HAND[0]-.0,HAND[1]+.045,HAND[2]+.085)
    for dx,dz,L,sl in((0,0,.150,'Lava'),(-.024,.012,.095,'Flame'),(.026,.0,.105,'Lava'),(.004,.026,.085,'Flame')):fire(b,sl,h+V(dx,0,dz),h+V(dx*1.3,L,dz),.026,(dx*.6+.006,0,.0),wt=1.,g=.0054)
    # burning phoenix feather cape on the back
    zb=bk(0,.42)-.032
    for i in range(7):
        a=(i-3)*.27;L=.40-.028*abs(i-3);fin(b,('Lava','Sash')[i%2],(np.sin(a)*.05,NK-.045,zb-.004*(i%2)),(np.sin(a)*L*.95,NK-.045-np.cos(a)*L,zb-.105-.012*(i%2)),.050,.010,(0,.3,1),.5);e=V(np.sin(a)*L*.80,NK-.045-np.cos(a)*L*.84,zb-.110-.010*(i%2));b.ball(e,(.024,.030,.010),'Flame',(0,.2,-1),np.pi*.6,14);b.ball(e+V(0,0,-.007),(.012,.016,.008),'Gold',(0,.2,-1),np.pi*.6,12)
    return b
def magma():
    b=Bag();S='Rock';F=HR[2];ck=Cracks(.125,21)
    cracked(b,lambda p0:(lambda p:np.maximum(np.maximum(su(core(p)-.016,arm(p,.012),.035),HEM-p[...,1]),np.maximum(p[...,1]-NK+p[...,2]*.10,np.where(p[...,0]>SX,along(p),-9))))(ax(p0))+rockp(p0),(-.42,HEM-.02,-.27),(.42,NK+.05,.28),S,'Lava',ck,.0050,.009,.0066,armw,.26)
    cracked(b,lambda p:(lambda z:cut(su(cone(z,(LX,HY+.03,0),(LX,.085,0),LR*1.12,LR*1.10),both(torso(z)-.012,p[...,1]-(HEM+.02),.004),.03),p[...,1]-.05,.01))(ax(p))+rockp(p),(-.27,.04,-.24),(.27,HEM+.03,.24),S,'Lava',ck,.0046,.008,.0070,legw,.26);shoes(b,S,sole='Lava',g=.006);b.add(lambda p:handf(p)-.010+rockp(p),(-.52,WY-H*2.6,-.10),(.52,WY+H*1.2,.17),S,.0064,armw,.28)
    for s in(-1,1):
        for i in(-1,0,1):fin(b,'Horns',(s*(LX*1.04+i*.040),.034,F*.0+.118),(s*(LX*1.04+i*.046),.018,.172),.016,.014,(0,1,0),.6,wt=lambda v:legw(v));fin(b,'Horns',(s*(HAND[0]+.008+.0),HAND[1]-.045,HAND[2]+i*.034),(s*(HAND[0]+.020),HAND[1]-.115,HAND[2]+i*.040),.015,.012,(1,0,0),.6,wt=1.)
    # head: wide jaw above the face, horns that sweep back
    ex=lambda p:sm(.035,boxy(p,(0,TOP-.045,F*.95),(.128,.070,.150),2.6),boxy(p,(0,TOP-.058,F*1.62),(.090,.050,.095),2.8),(lambda z:cone(z,(.095,TOP+.010,.060),(.080,TOP+.030,.190),.036,.030))(ax(p)));op=lambda p:opening(p,-.050,.84,.58)
    cracked(b,lambda p:cut(sm(.045,hoodf(p),both(core(ax(p))-.030,abs(p[...,1]-NK)-.07,.02),ex(p))+rockp(p),op(p),.014),(-.30,NK-.09,-.30),(.30,TOP+.10,.46),S,'Lava',ck,.0046,.009,.0066,None,.26);b.add(lambda p:np.sqrt(op(p)**2+hoodf(p)**2)-.017,(-.27,HC[1]-.27,.0),(.27,HC[1]+.25,.33),'Belly',.0060,None,.25);nz=F*2.05
    for s in(-1,1):
        b.ball((s*.040,TOP-.030,nz+.004),(.017,.013,.013),'Lava',(s*.3,.3,1),m=12);c=V(s*.110,TOP+.010,.205);b.ball(c,(.036,.026,.026),'Flame',(s*.6,.25,1),np.pi*.62,18);b.ball(c+V(s*.010,.002,.019),(.008,.021,.009),'Eyes',(s*.4,.1,1),np.pi*.6,10);T=[c+V(-s*.048,.008,.034),c+V(-s*.004,.034,.026),c+V(s*.050,.046,-.012),c+V(s*.080,.075,-.05)];rod(b,S,T,[.014,.021,.019,.006])
        H0=[V(s*.120,TOP+.015,.0),V(s*.185,TOP+.105,-.060),V(s*.250,TOP+.165,-.150),V(s*.285,TOP+.245,-.215),V(s*.275,TOP+.330,-.240)];b.add(lambda p,H0=H0:sm(.015,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(H0[:-1],H0[1:],(.050,.043,.034,.021),(.043,.034,.021,.004))])-.003*np.sin(p[...,1]*105),*box(H0,.06),'Horns',.0058,None,.28);fire(b,'Horns',(s*.215,HC[1]+.110,-.015),(s*.350,HC[1]+.190,-.080),.032,(s*.01,-.02,0));fire(b,'Horns',(s*.225,HC[1]+.010,-.015),(s*.325,HC[1]+.040,-.060),.026,(s*.01,-.015,0))
        for i,(x,z1,L) in enumerate(((.026,nz-.010,.036),(.058,nz-.028,.058),(.088,nz-.085,.040),(.108,nz-.145,.034))):fin(b,'Tooth',(s*x,TOP-.092,z1),(s*x,TOP-.100-L,z1+.004),.014,.012,(0,0,1),.55)
    for i in range(6):a=-.10+i*.42;n0=V(0,np.cos(a),-np.sin(a));o=V(0,HC[1]+.012,-.012)+n0*V(0,HR[1]*1.12,HR[2]*1.24)-n0*.02;fin(b,'Lava' if i%2 else 'Flame',o,o+n0*.125+V(0,.02,-.045),.050,.014,(1,0,0),.65)
    # glowing belly plates
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.022-.007*abs(np.sin(p[...,1]*70))**.5,ell(p,(0,TC[1]-.020,z0),(TR[0]*.64,TR[1]*.66,.10)),.008),(-.2,.17,.03),(.2,NK,.29),'Belly',.0056,None,.35)
    # wings
    for s in(-1,1):
        R0=V(s*.085,NK-.055,bk(.08,NK)-.0);W1=V(s*.235,NK+.115,-.330);TP=[V(s*.500,NK+.250,-.420),V(s*.560,NK+.045,-.410),V(s*.480,NK-.130,-.370),V(s*.300,NK-.215,-.310)];rod(b,S,[R0,W1],[.036,.028]);b.ball(W1,(.032,)*3,S);fire(b,'Horns',W1+V(0,.01,0),W1+V(-s*.015,.090,.01),.020)
        for t in TP:rod(b,S,[W1,W1*.5+t*.5+V(0,.020,0),t],[.024,.017,.007],.0056)
        tri=[(W1,TP[0],TP[1]),(W1,TP[1],TP[2]),(W1,TP[2],TP[3]),(W1,TP[3],R0+V(0,-.10,-.02))]
        def mem(p):
            d=9
            for A,B,C0 in tri:
                e1,e2=B-A,C0-A;n=np.cross(e1,e2);n/=np.linalg.norm(n);q0=p-A;h=q0@n;M=np.linalg.pinv(np.stack([e1,e2],1));uv=(q0-h[...,None]*n)@M.T;u,v=uv[...,0],uv[...,1];t=u+v;sc=1-.55*u*v*4/np.maximum(t,.3)**2*.55;L=min(np.linalg.norm(e1),np.linalg.norm(e2));d=np.minimum(d,np.maximum(np.maximum(-u,-v)*L*.8,np.maximum((t-sc)*L*.7,abs(h)-.0065)))
            return d*.8
        b.add(mem,*box([W1,R0+V(0,-.12,0),*TP],.02),'Wing',.0066,None,.22)
    # tail with a burning tip
    P=[V(0,HEM+.01,-.17),V(.0,HEM-.07,-.30),V(-.07,HEM-.085,-.43),V(-.17,HEM-.01,-.47),V(-.18,HEM+.11,-.43)];tl=lambda p:sm(.03,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],(.085,.066,.046,.032),(.066,.046,.032,.018))])+rockp(p);cracked(b,tl,*box(P,.10),S,'Lava',ck,.0045,.008,.0066,None,.26)
    for x,L,sl in((0,.17,'Lava'),(-.04,.11,'Flame'),(.04,.12,'Flame')):fire(b,sl,P[-1]+V(x*.5,-.02,0),P[-1]+V(x*1.6,L,-.01),.032,(x*.3,0,0))
    for i in(1,2,3):fin(b,'Horns',P[i]+V(0,.025,0),P[i]+V(0,.115,-.03),.028,.011,(1,0,0),.65)
    return b
FIT=fits(('starter','Miner',0,1,miner,dict(Shirt='#e6b04a',Overalls='#6a4a3c',Patch='#543a30',Boots='#4a3226',Leather='#5a3a26',Brass='#d9a03a',Scarf='#c8432f',Glass='#ffb84a',Basket='#a87444',Rock='#3f3a42',Lava='#ff6a1f',Wood='#9a6a3f',Iron='#8a929c',Soles='#241812')),
 ('smith','Blacksmith',0,1,smith,dict(Shirt='#e6d9c0',Apron='#7a4628',Trim='#5a3018',Pants='#3f4350',Boots='#2f2526',Leather='#3a241a',Brass='#e0a53a',Lava='#ff6a1f',Gloves='#a85a2f',Iron='#5a606b',Wood='#8a5a34',Soles='#191214')),
 ('knight','Lava Knight',2,0,knight,dict(Armor='#2e2b33',Mail='#4a444f',Lava='#ff5a14',Flame='#ffb52e',Core='#fff0a0',Brass='#c98a35',Horns='#e8d3b0',Leather='#4a2a1c',Soles='#141216')),
 ('mage','Fire Mage',2,1,mage,dict(Robe='#7a1f2a',Lava='#ff6a1a',Flame='#ffc83a',Core='#fff4b0',Gold='#e8b040',Sash='#b5322a',Staff='#3a2620',Boots='#2a1418',Soles='#150a0c')),
 ('magma','Magma Dragon',2,0,magma,dict(Rock='#35303a',Lava='#ff5a14',Flame='#ffc02e',Belly='#ff9a35',Horns='#e6cfa8',Tooth='#fff8e6',Wing='#c8341c')))
if __name__=='__main__':publish(FIT,'volcano')
