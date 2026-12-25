"""Desert"""
from wear import *
def curl(b,slot,sole='Soles',cuff=None):   # shoes with a curled tip
    shoes(b,slot,sole,cuff,top=.105);X=LX*1.04
    for s in(-1,1):P=[V(s*X,.045,.110),V(s*X,.045,.165),V(s*X,.075,.200),V(s*X,.110,.190),V(s*X,.112,.165)];rod(b,slot,P,[.040,.028,.018,.013,.010],w=legw)
def puffpants(b,slot,cuff):
    b.add(lambda p:(lambda z:cut(su(ell(z,(LX*1.10,.165,.0),(.100,.082,.108)),both(torso(z)-.010,p[...,1]-(HEM+.02),.004),.03),p[...,1]-.088,.01))(ax(p))+.0045*np.sin(ang(p)*26),(-.27,.07,-.24),(.27,HEM+.03,.24),slot,.0070,legw,.22);b.add(lambda p:(lambda z:both(cone(z,(LX*1.04,.07,0),(LX*1.04,.13,0),LR*1.10,LR*1.12),abs(z[...,1]-.100)-.013,.009))(ax(p)),(-.20,.07,-.11),(.20,.13,.11),cuff,.0058,legw,.25)
def vest(b,slot,trim,g=.022,gap=.075,low=HEM+.02,sl=.180):
    op=lambda p:np.maximum(abs(p[...,0])-(gap-.045*np.clip((.42-p[...,1])/.14,0,1)*0+.040*np.clip((p[...,1]-.40)/.1,0,1)),-p[...,2])
    f=lambda p,k=0:np.maximum(np.maximum(su(core(ax(p))-g-k,both(arm(ax(p),g*.7+k),along(ax(p))+sl,.004),.02),low-k-p[...,1]),p[...,1]-(NK-.004+k-p[...,2]*.10));b.add(lambda p:cut(f(p),op(p),.006),(-.33,low-.02,-.28),(.33,NK+.05,.28),slot,.0062,None,.25)
    b.add(lambda p:both(f(p,.004),np.minimum(abs(op(p))-.011,np.maximum(p[...,1]-low-.014,-op(p))),.005),(-.34,low-.02,-.28),(.34,NK+.05,.28),trim,.0058,None,.3)
def turban(b,slot,y=.36,big=1.,tail=None):
    cy=HC[1]+HR[1]*y;c=V(0,cy+.055,-.008)
    def f(p):
        d=ell(p,(0,cy+.06,-.008),(HR[0]*1.16*big,TOP-cy+.03,HR[2]*1.18*big));u=(p[...,1]-cy)*1.0+p[...,0]*.42*np.sign(p[...,2]+.02)*np.clip(abs(p[...,2]+.02)*14,0,1);return cut(d,p[...,1]-cy+.004,.02)-.0125*abs(np.sin(u*46))**.7
    b.add(f,(-.31,cy-.02,-.30),(.31,TOP+.12,.30),slot,.0062,None,.35)
    if tail:fin(b,tail,(.06,cy+.04,bk(.06,.70)-.045),(.10,NK-.10,-.285),.050,.008,(0,.1,1),.35,.02)
    return cy
def saber(b,s=1):
    z=bk(0,.40)-.062;P=[V(s*(-.17+.36*t+.0),.60-.42*t-.10*np.sin(t*np.pi),z) for t in np.linspace(0,1,12)];w=np.linspace(.020,.040,12);w[-1]=.012
    b.add(lambda p:np.minimum.reduce([cone(p*V(1,1,1.7)-V(0,0,z*.7),a,e,x,y) for a,e,x,y in zip(P[:-1],P[1:],w[:-1],w[1:])])*.65,*box(P,.05),'Sheath',.0056,None,.3)
    for i in(0,5,10):b.add(lambda p,i=i:cone(p*V(1,1,1.7)-V(0,0,z*.7),P[i],P[i]*.6+P[i+1]*.4,w[i]+.006,w[i+1]+.006)*.65,*box(P[i:i+2],.06),'Gold',.0056,None,.3)
    d=P[0]-P[1];d/=np.linalg.norm(d);n=V(-d[1],d[0],0);rod(b,'Gold',[P[0]+n*.050,P[0]-n*.050],.013);H=[P[0]+d*.02,P[0]+d*.075,P[0]+d*.115+n*s*.018];rod(b,'Leather',H,.015);b.ball(H[-1],(.022,)*3,'Gold')
def trader():
    b=Bag();puffpants(b,'Pants','Belt');sh=shoes(b,'Skin');X=LX*1.04;b.add(lambda p:(lambda z:both(shoef(p,.007),np.minimum(abs(z[...,2]-.070)-.016,abs(z[...,1]-.075)-.011),.004))(ax(p)),(-.20,.015,-.12),(.20,.13,.18),'Belt',.0056,legw,.3)
    barearms(b);shirt(b,'Shirt',sleeve=.040,puff=.008,wave=lambda p:-.03);cuffs(b,'Shirt',1.24,.045,.012);vest(b,'Vest','Trim');sashbelt(b,'Sash',HEM+.045,.030,.032)
    ring(b,'Scarf',NK+.006,.036,.034,.3);z=fr(.03,NK)+.040;b.ball((.045,NK-.006,z),(.034,.030,.024),'Scarf');fin(b,'Scarf',(.045,NK-.01,z),(.095,NK-.125,z+.010),.036,.009,(.2,.1,1),.35);fin(b,'Scarf',(.040,NK-.01,z+.004),(.020,NK-.105,z+.018),.030,.009,(0,.1,1),.35)
    # rolled rugs on the back
    zb=bk(0,.42);G=((V(0,.505,zb-.075),.24,.060,'Rug','Pattern'),(V(0,.392,zb-.092),.255,.066,'Rug2','Trim'),(V(0,.448,zb-.185),.215,.052,'Rug3','Pattern'))
    for c,L,r,s1,s2 in G:
        T=[c-V(L,0,0),c+V(L,0,0)];roll=lambda p,g=0,c=c,L=L,r=r:np.maximum(np.hypot(p[...,1]-c[1],p[...,2]-c[2])-r-g,abs(p[...,0])-L)
        b.add(roll,*box(T,r+.02),s1,.0066,None,.2);b.add(lambda p,c=c,L=L:np.maximum(roll(p,.0045),np.minimum(abs(abs(p[...,0])-L*.80)-.012,np.minimum(abs(abs(p[...,0])-L*.62)-.006,np.maximum(abs(abs(((p[...,0]/.060)%1)-.5)*.060-.015+(abs(np.sin(np.arctan2(p[...,1]-c[1],p[...,2]-c[2])*2.5))-.5)*.022)-.0055,abs(p[...,0])-L*.52)))),*box(T,r+.02),s2,.0054,None,.35)
        for s in(-1,1):
            for i in range(7):a=i*2*np.pi/7;e=c+V(s*L,np.cos(a)*r*.75,np.sin(a)*r*.75);rod(b,'Trim',[e,e+V(s*.028,-.006,0)],.0075,.0050)
            R=[c+V(s*(L+.002),np.cos(a)*r*(1-a/19),np.sin(a)*r*(1-a/19)) for a in np.linspace(0,15,34)];rod(b,s2,R,.0055,.0050)
    for s in(-1,1):b.add(lambda p:both(sm(.03,*[ell(p,(p[...,0]*0+0 if 0 else 0,0,0),(1,1,1))*0+np.hypot(p[...,1]-c[1],p[...,2]-c[2])-r for c,L,r,_,_ in G])-.008,abs(p[...,0]-s*.105)-.013,.005),(min(s*.08,s*.13)-.01,.30,zb-.27),(max(s*.08,s*.13)+.01,.60,zb+.02),'Belt',.0060,None,.25);b.add(lambda p:both(core(p)-.031,np.maximum(abs(p[...,0]-s*(.105+.20*np.clip(p[...,1]-.36,0,.2)))-.013,p[...,1]-(NK-.03)),.006),(min(s*.07,s*.18)-.01,HEM+.07,-.24),(max(s*.07,s*.18)+.01,NK+.0,.26),'Belt',.0060,None,.3)
    return b
def nomad():
    b=Bag();shoes(b,'Boots');shirt(b,'Robe');skirt(b,'Robe',.065,flare=.15,pleat=11,amp=.007,trim='Trim');widesleeves(b,'Robe','Trim',1.75);sashbelt(b,'Sash',HEM+.055,.036,.028);cy=turban(b,'Wrap',.34,1.06,'Wrap')
    # face scarf worn loose around the neck, and a cloak
    b.add(lambda p:both(sm(.03,core(ax(p))-.040-.007*np.sin(p[...,1]*95+np.sin(ang(p))*1.2),cone(ax(p),(0,SY+.02,0),(SX*.9,SY+.005,0),A0*1.35,A0*1.2)),abs(p[...,1]-NK-.006+.05*p[...,2])-.062,.025),(-.32,NK-.10,-.30),(.32,NK+.09,.32),'Wrap',.0064,None,.3)
    def ck(p):k=np.clip((NK-p[...,1])/.40,0,1);r=1+.20*k;d=boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.06],-1),TC,(TR[0]+.034,.2,TR[2]+.034),2.2);return np.maximum(np.maximum(np.maximum(abs(d)-.009,p[...,1]-NK+.02),.105-p[...,1]),p[...,2]+.02-.0)+.0065*np.sin(ang(p)*15)*k*0
    b.add(ck,(-.36,.09,-.36),(.36,NK,.0),'Cloak',.0066,None,.22);b.add(lambda p:both(ck(p)-.006,abs(p[...,1]-.135)-.012,.005),(-.37,.10,-.37),(.37,.17,.0),'Trim',.0062,None,.25)
    for i in range(9):a=np.pi+(i-4)*.30;s,c=np.sin(a),np.cos(a);r=(abs(s/.322)**2.2+abs(c/.300)**2.2)**(-1/2.2);b.ball((s*r,.215,c*r),(.017,.017,.010),'Gold',(s,0,c),m=10)
    z=fr(0,HEM+.05)+.045;H=[V(-.075,HEM+.105,z-.006),V(-.045,HEM+.06,z+.010)];rod(b,'Gold',H,.014);D=[V(-.045,HEM+.06,z+.010),V(-.008,HEM+.004,z+.012),V(.050,HEM-.030,z+.014),V(.100,HEM-.012,z+.012)];rod(b,'Leather',D,[.024,.023,.018,.007]);rod(b,'Gold',[V(-.075,HEM+.045,z+.010),V(-.018,HEM+.082,z+.010)],.010);b.ball(H[0],(.021,)*3,'Gold');b.ball(D[-1],(.013,)*3,'Gold')
    zt=np.sqrt(max(0,1-.12))*HR[2]*1.25;b.ball((0,cy+.085,zt+.010),(.026,.030,.016),'Gem',end=np.pi*.6)
    # water skin on the hip
    c=V(.255,HEM+.015,-.01);b.add(lambda p:sm(.02,ell(p,c,(.040,.075,.058)),cone(p,c+V(0,.06,0),c+V(0,.095,0),.020,.017)),c-.11,c+.13,'Leather',.0058,None,.28);b.ball(c+V(0,.104,0),(.018,.016,.018),'Gold');return b
def guard():
    b=Bag();puffpants(b,'Pants','Gold');curl(b,'Shoes');barearms(b);b.add(lambda p:both(core(ax(p))-.004,np.maximum(p[...,1]-NK-.0,HEM+.04-p[...,1]),.004),(-.26,HEM+.03,-.24),(.26,NK+.02,.26),'Skin',.0070,None,.2)
    vest(b,'Vest','Gold',gap=.062,low=HEM+.07);sashbelt(b,'Sash',HEM+.045,.040,.026);z=fr(0,HEM+.045)+.030;b.ball((0,HEM+.045,z),(.046,.040,.020),'Gold',end=np.pi*.6);b.ball((0,HEM+.045,z+.016),(.024,.022,.014),'Gem',end=np.pi*.6)
    cy=turban(b,'Turban',.34,1.10);zt=HR[2]*1.30;b.ball((0,cy+.085,zt),(.036,.040,.020),'Gold',end=np.pi*.6);b.ball((0,cy+.085,zt+.013),(.022,.026,.014),'Gem',end=np.pi*.6)
    P=[V(0,cy+.12,zt),V(0,cy+.22,zt+.012),V(.02,cy+.315,zt+.005),V(.055,cy+.375,zt-.025)];b.add(lambda p:np.minimum.reduce([cone(p*V(1,1,1.8),x*V(1,1,1.8),y*V(1,1,1.8),r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],(.010,.036,.034),(.036,.034,.010))])*.7+.002*np.sin(p[...,1]*170),*box(P,.05),'Feather',.0056,None,.35)
    ring(b,'Gold',NK-.006,.024,.018);beads(b,('Gem','Gold'),NK-.045,.016,9,.014,1.35,.03);armring(b,'Gold',.145,1.35,.016);cuffs(b,'Gold',1.42,.020,.026)
    for s in(-1,1):b.ball((s*.215,EY-.085,.01),(.012,.020,.012),'Gold')
    saber(b);strap(b,'Leather',-1,.034);return b
def pharaoh():
    b=Bag();sandals(b,'Gold',.150);barearms(b);b.add(lambda p:both(core(ax(p))-.004,np.maximum(p[...,1]-NK-.0,HEM+.04-p[...,1]),.004),(-.26,HEM+.03,-.24),(.26,NK+.02,.26),'Skin',.0070,None,.2)
    sk=skirt(b,'Kilt',.135,HEM+.08,.16,26,.0052,.012,keep=.3);belt(b,HEM+.060,'Gold','Gold',.026,.030,gem='Gem')
    A=V(0,HEM+.050,fr(0,HEM+.05)+.034);b.add(lambda p:np.maximum(np.maximum(abs(p[...,2]-(A[2]+(A[1]-p[...,1])*.42))-.009,abs(p[...,0])-.030-.22*(A[1]-p[...,1])),np.maximum(p[...,1]-A[1],.110-p[...,1])),(-.10,.10,.18),(.10,HEM+.07,.36),'Gold',.0056,None,.3)
    for i,y in enumerate((.225,.190,.155)):z=A[2]+(A[1]-y)*.42+.008;b.add(lambda p,y=y,z=z:np.maximum(np.maximum(abs(p[...,2]-(A[2]+(A[1]-p[...,1])*.42)-.006)-.008,abs(p[...,0])-.022-.22*(A[1]-p[...,1])),abs(p[...,1]-y)-.009),(-.09,y-.02,z-.04),(.09,y+.02,z+.04),'Blue' if i%2==0 else 'Gem',.0050,None,.35)
    # striped royal headdress
    op=lambda p:cut(ell(p,(0,HC[1]-.070,.24),(HR[0]*.90,HR[1]*.92,.27)),-(p[...,1]-(HC[1]+.160)),.01)
    def nem(p):
        z=ax(p);d=ell(p,(0,HC[1]+.012,-.012),(HR[0]*1.17,HR[1]*1.12,HR[2]*1.20));k=np.clip((HC[1]+.19-p[...,1])/.24,0,1);wing=np.maximum(np.maximum(boxy(np.stack([z[...,0]/(1+.42*k**.8),p[...,1]*0,p[...,2]/(1+.10*k)],-1),(0,0,-.015),(HR[0]*1.08,.2,HR[2]*1.12),2.6),p[...,1]-HC[1]-.18),HC[1]-.085-p[...,1]);d=su(d,wing,.03);lap=np.maximum(np.maximum(boxy(z,(.172,NK-.005,fr(.17,NK-.03)+.005),(.050,.115,.030),4),-9),-9);return su(d,lap,.012)
    st=lambda p:np.sin(np.where(ax(p)[...,0]>.0,(p[...,1]+ax(p)[...,0]*.55)*112,0))
    b.add(lambda p:cut(nem(p),op(p),.010),(-.36,NK-.14,-.28),(.36,TOP+.05,.30),'Gold',.0064,None,.3);b.add(lambda p:np.maximum(cut(nem(p)-.0045,op(p)-.006,.006),-(st(p)-.15)*.008),(-.36,NK-.14,-.28),(.36,TOP+.05,.30),'Blue',.0054,None,.35)
    b.add(lambda p:both(nem(p)-.012,np.maximum(abs(p[...,1]-HC[1]-.172)-.018,-(p[...,2]+.02)),.008),(-.30,HC[1]+.14,-.04),(.30,HC[1]+.21,.30),'Gold',.0060,None,.28)
    y=HC[1]+.175;zc=HR[2]*1.20*.72+.040;C=[V(0,y-.02,zc-.02),V(0,y+.03,zc+.030),V(0,y+.075,zc+.010),V(0,y+.120,zc+.030)];rod(b,'Gold',C,[.016,.020,.016,.015]);b.ball((0,y+.085,zc+.022),(.034,.042,.012),'Gold');b.ball((0,y+.085,zc+.030),(.020,.028,.010),'Blue');b.ball((0,y+.130,zc+.045),(.017,.014,.022),'Gold')
    for s in(-1,1):b.ball((s*.010,y+.136,zc+.058),(.005,)*3,'Gem',m=8)
    # wide collar
    for g,y0,y1,sl in((.020,NK-.120,NK-.004,'Gold'),(.0245,NK-.108,NK-.088,'Blue'),(.0245,NK-.072,NK-.054,'Gem'),(.0245,NK-.038,NK-.020,'Blue')):b.add(lambda p:both(sm(.03,core(ax(p))-g,cone(ax(p),(0,SY+.012,0),(SX*1.0,SY+.002,0),A0*1.30+g-.02,A0*1.16+g-.02)),np.maximum(p[...,1]+p[...,2]*.10-y1,y0-.0-p[...,1]-p[...,2]*.10),.006),(-.32,NK-.17,-.27),(.32,NK+.06,.28),sl,.0056,None,.3)
    armring(b,'Gold',.120,1.36,.016);cuffs(b,'Blue',1.40,.016,.030);cuffs(b,'Gold',1.48,.040,.008)
    # crook in one hand, flail in the other
    x=-(HAND[0]-.02);z=HAND[2]+.075;P=[V(x,.16,z),V(x,.52,z)]+[V(x+.045-.045*np.cos(a),.52+.055*np.sin(a),z) for a in np.linspace(.3,np.pi+.5,9)];rod(b,'Gold',P,.014,w=1.)
    for yy in(.22,.28,.40,.46):rod(b,'Blue',[V(x,yy-.013,z),V(x,yy+.013,z)],.0175,w=1.)
    x=-x;P=[V(x,.18,z),V(x,.47,z)];rod(b,'Gold',P,.014,w=1.)
    for k in(-1,0,1):Q=[V(x,.47,z),V(x+.045,.475+.0,z+k*.022),V(x+.070,.40,z+k*.030),V(x+.075,.33,z+k*.032)];rod(b,('Blue','Gem','Blue')[k+1],Q,[.008,.010,.012,.015],w=1.)
    # golden wings on the back
    c=V(0,.43,bk(0,.42)-.035);b.ball(c,(.050,.050,.022),'Gem');R=[c+V(.058*np.sin(a),.058*np.cos(a),0) for a in np.linspace(0,2*np.pi,25)];rod(b,'Gold',R,.013)
    for s in(-1,1):
        for r0,r1,n,sl,dz in((.050,.330,8,'Gold',.0),(.050,.215,7,'Blue',-.016)):
            def f(p,r0=r0,r1=r1,n=n,dz=dz):
                d=9
                for i in range(n):a=.55+i*(1.45/(n-1));u=V(s*np.sin(a),np.cos(a),0);L=r1*(1-.055*abs(i-2));d=np.minimum(d,leaf(p,c+u*r0+V(0,0,dz),c+u*L+V(0,0,dz-.03),.024,.008,(0,0,1),.45))
                return d
            b.add(f,c+V(-.37,-.22,-.07),c+V(.37,.33,.03),sl,.0060,None,.28)
    return b
def jackal():
    b=Bag();S='Suit';shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.005);shoes(b,S,g=.004);F=HR[2]
    ex=lambda p:sm(.045,ell(p,(0,TOP-.045,F*.95),(.115,.070,.130)),cone(p,(0,TOP-.060,F*1.1),(0,TOP-.090,F*1.95),.066,.036));hood(b,S,extra=ex,rim='Gold',hi=.48,op=lambda p:opening(p,-.035,.84,.58))
    b.ball((0,TOP-.076,F*2.10),(.028,.022,.020),'Nose');M=lambda s:[V(s*.012,TOP-.118,F*2.06),V(s*.046,TOP-.112,F*1.60),V(s*.080,TOP-.095,F*1.22)]
    for s in(-1,1):
        rod(b,'Gold',M(s),[.006,.007,.004],.0046);c=V(s*.088,TOP-.004,.200);b.ball(c,(.036,.025,.024),'Glow',(s*.5,.2,1),np.pi*.62,18);b.ball(c+V(s*.010,0,.018),(.010,.016,.008),'Eyes',(s*.3,0,1),np.pi*.6,10)
        L=[c+V(-s*.045,-.010,.020),c+V(-s*.010,.026,.020),c+V(s*.038,.016,.002),c+V(s*.085,-.004,-.045)];rod(b,'Gold',L,[.007,.009,.009,.005],.0048)
        A=V(s*.110,TOP-.02,-.02);B=V(s*.165,TOP+.270,-.045);b.add(lambda p,A=A,B=B:sm(.02,np.maximum(leaf(p,A-V(0,.05,0),B,.070,.024,(s*.25,0,1),.62),-9)),*box([A,B],.10),S,.0060,None,.28);fin(b,'Gold',A+V(s*.006,.045,.026),B+V(-s*.004,-.045,.014),.040,.012,(s*.25,0,1),.62);R=(A*.35+B*.65)+V(s*.052,0,.0);Q=[R+V(.022*np.sin(a),.022*np.cos(a),.01) for a in np.linspace(0,2*np.pi,17)];rod(b,'Gold',Q,.007,.0048)
    # royal hair flaps with gold bands
    for s in(-1,1):
        f=lambda p,g=0:boxy(ax(p),(.198,NK+.015,fr(.17,NK)+.012),(.048+g,.150+g,.040+g),3.2)
    b.add(f,(-.27,NK-.16,.05),(.27,NK+.19,.30),'Hair2',.0062,None,.28)
    for y in(-.115,-.065,-.015,.035,.085):b.add(lambda p,y=y:both(f(p,.005),abs(p[...,1]-NK-.015-y)-.011,.005),(-.28,NK-.16,.04),(.28,NK+.16,.31),'Gold' if y in(-.115,-.015,.085) else 'Blue',.0056,None,.3)
    for g,y0,y1,sl in((.026,NK-.125,NK+.012,'Gold'),(.0305,NK-.112,NK-.090,'Blue'),(.0305,NK-.070,NK-.050,'Gem'),(.0305,NK-.030,NK-.010,'Blue')):b.add(lambda p:both(sm(.03,core(ax(p))-g,cone(ax(p),(0,SY+.012,0),(SX*1.05,SY+.004,0),A0*1.36+g-.026,A0*1.24+g-.026)),np.maximum(p[...,1]+p[...,2]*.10-y1,y0-p[...,1]-p[...,2]*.10),.006),(-.33,NK-.17,-.28),(.33,NK+.07,.30),sl,.0056,None,.28)
    skirt(b,'Kilt',.140,HEM+.08,.15,24,.0052,.020,trim='Gold',keep=.28);belt(b,HEM+.062,'Gold','Gold',.026,.038,gem='Gem');z=fr(0,HEM+.05)+.046;fin(b,'Blue',(0,HEM+.06,z),(0,.110,z+.055),.052,.009,(0,.35,1),.35);fin(b,'Gold',(0,HEM+.055,z+.006),(0,.155,z+.045),.028,.010,(0,.35,1),.35)
    cuffs(b,'Gold',1.52,.026,.034);armring(b,'Gold',.135,1.50,.018);b.add(lambda p:(lambda q0:both(cone(q0,(LX,.09,0),(LX,.16,0),LR*1.24,LR*1.18),abs(q0[...,1]-.118)-.020,.012))(ax(p)),(-.21,.08,-.12),(.21,.16,.12),'Gold',.0058,legw,.28)
    # tail, and a long staff
    P=[V(0,HEM-.0,-.18),V(.04,HEM-.10,-.27),V(.12,HEM-.13,-.31),V(.20,HEM-.06,-.32)];rod(b,S,P,[.030,.034,.038,.010],.0062)
    t=held(b,'Staff',.03,.92,.015);A=t;b.add(tube([A,A+V(.0,.055,.0),A+V(-.030,.095,.0),A+V(-.085,.085,.0)],[.018,.026,.024,.010]),*box([A,A+V(-.09,.10,0)],.04),'Gold',.0054,1.,.3);fin(b,'Gold',A+V(.0,.085,0),A+V(.040,.165,0),.014,.010,(0,0,1),.6,wt=1.);fin(b,'Gold',A+V(-.018,.090,0),A+V(.0,.180,0),.014,.010,(0,0,1),.6,wt=1.)
    for y in(.62,.70,.86):rod(b,'Gold',[V(t[0],y-.012,t[2]),V(t[0],y+.012,t[2])],.020,w=1.)
    rod(b,'Gold',[V(t[0],.03,t[2]),V(t[0]-.030,.012,t[2])],.012,w=1.);rod(b,'Gold',[V(t[0],.03,t[2]),V(t[0]+.030,.012,t[2])],.012,w=1.);return b
FIT=fits(('starter','Rug Trader',0,1,trader,dict(Shirt='#f5ecd8',Vest='#2f8f8a',Trim='#f2c45a',Pants='#c8743a',Sash='#8a2f4a',Scarf='#e8a23a',Belt='#7a4a2a',Rug='#b5302a',Rug2='#2f5f9a',Rug3='#7a3f8a',Pattern='#f5dfa8',Soles='#6b4a2a')),
 ('nomad','Sand Nomad',1,1,nomad,dict(Robe='#3a4f8a',Wrap='#e9dcc0',Trim='#e0ab3a',Sash='#b5432f',Cloak='#2a3560',Gold='#e0ab3a',Gem='#3fc0b0',Leather='#7a4a2a',Boots='#5a3a26',Soles='#2f1f16')),
 ('guard','Palace Guard',1,1,guard,dict(Vest='#8a2f6a',Pants='#f3e6cc',Turban='#f7f0e0',Sash='#2f8f8a',Gold='#e8b53a',Gem='#d62f3a',Feather='#2fa0c0',Leather='#6b3f26',Sheath='#4a2f5a',Shoes='#8a2f6a',Soles='#3a1a2f')),
 ('pharaoh','Pharaoh',2,1,pharaoh,dict(Gold='#f0b83a',Blue='#2a4fa0',Kilt='#fbf5e6',Gem='#d8432f',Soles='#8a6420')),
 ('jackal','Jackal Guardian',2,0,jackal,dict(Suit='#26242e',Gold='#f0b83a',Blue='#2fa0b0',Gem='#d8432f',Glow='#ffd84a',Nose='#0f0e14',Hair2='#1a4a7a',Kilt='#f7efdc',Staff='#3a2a4a',Soles='#121118')))
if __name__=='__main__':publish(FIT,'desert')
