"""Chinese temple"""
from wear import *
def farmer():
    b=Bag();pants(b,'Pants',.008,.105);b.add(lambda p:(lambda z:both(cone(z,(LX,.08,0),(LX,.17,0),LR*1.22,LR*1.20),abs(z[...,1]-.120)-.020,.014))(ax(p)),(-.21,.08,-.12),(.21,.16,.12),'Cuffs',.0060,legw,.25)
    shoes(b,'Skin');X=LX*1.04;b.add(lambda p:(lambda z:both(shoef(p,.007),np.minimum(abs(z[...,2]-.070)-.013,abs(z[...,0]-X)-.011),.004))(ax(p)),(-.20,.015,-.02),(.20,.13,.18),'Straw',.0056,legw,.3)
    shirt(b,'Jacket',sleeve=.03,hem=HEM-.03,puff=.006);cuffs(b,'Cuffs',1.34,.040,.018);crossed(b,'Collar');sashbelt(b,'Sash')
    # straw hat hanging on the back
    z=bk(0,.44)-.030;c=V(0,.43,z);R=.235
    def hat(p):r=np.hypot(p[...,0],p[...,1]-c[1]);h=-(p[...,2]-z);return np.maximum(abs(h-.135*np.clip(1-r/R,0,1)-.004)-.011,r-R)*.8+.0024*np.sin(r*210)+.0018*np.sin(np.arctan2(p[...,0],p[...,1]-c[1])*36)*np.clip(r/.08-.4,0,1)
    b.add(hat,(-.25,.18,z-.17),(.25,.68,z+.03),'Straw',.0058,None,.35);T=[(R*np.sin(a),c[1]+R*np.cos(a),z) for a in np.linspace(0,2*np.pi,33)];rod(b,'Band',T,.012);b.ball((0,.43,z-.142),(.020,.020,.014),'Band')
    for s in(-1,1):b.add(lambda p:both(core(p)-.028,np.hypot(np.maximum(abs(p[...,0]-s*(.10+.25*np.clip(p[...,1]-.40,0,.2)))-.0,0),0)-.010,.005),(min(s*.07,s*.17),.40,-.24),(max(s*.07,s*.17),NK-.014,.26),'Band',.0056,None,.3)
    # a bundle of rice stalks on the belt
    x,y=-.165,HEM+.03;zz=fr(.165,y)+.028
    for i in range(7):a=(i-3)*.16;fin(b,'Rice',(x,y-.05,zz),(x+np.sin(a)*.12,y+.085-abs(a)*.05,zz+.012*(i%3)),.012,.008,(0,0,1),.5,g=.0050)
    b.ball((x,y-.005,zz+.004),(.026,.016,.024),'Band');return b
def tea():
    b=Bag();shoes(b,'Shoes');shirt(b,'Robe',puff=0);skirt(b,'Robe',.060,flare=.13,pleat=10,trim='Trim');widesleeves(b,'Robe','Trim',1.95);crossed(b,'Trim',.026,.022);sashbelt(b,'Sash',bw=.036)
    z=fr(.0,.12)+.0
    # tea cup in the hand
    h=V(-HAND[0]+.02,HAND[1]+.045,HAND[2]+.085);b.add(lambda p:cut(cone(p,h,h+V(0,.055,0),.030,.046),cone(p,h+V(0,.030,0),h+V(0,.10,0),.026,.050),.003),h-V(.07,.05,.07),h+V(.07,.12,.07),'Porcelain',.0050,1.,.35);b.add(lambda p:np.maximum(np.hypot(p[...,0]-h[0],p[...,2]-h[2])-.038,abs(p[...,1]-h[1]-.052)-.004),h-V(.06,.0,.06),h+V(.06,.09,.06),'Tea',.0044,1.,.5)
    # a big teapot on the back
    c=V(0,TC[1]+.03,bk(0,TC[1]+.03)-.105);b.add(lambda p:ell(p,c,(.150,.120,.115)),c-V(.17,.14,.13),c+V(.17,.14,.13),'Porcelain',.0068,None,.2);b.add(lambda p:both(ell(p,c,(.153,.123,.118)),np.minimum(abs(p[...,1]-c[1]-.072)-.008,abs(p[...,1]-c[1]+.066)-.008),.003),c-V(.17,.14,.13),c+V(.17,.14,.13),'Paint',.0056,None,.3)
    b.add(lambda p:ell(p,c+V(0,.105,0),(.075,.030,.062)),c+V(-.09,.06,-.08),c+V(.09,.15,.08),'Porcelain',.0058,None,.3);b.ball(c+V(0,.143,0),(.020,)*3,'Paint');rod(b,'Porcelain',[c+V(.12,-.03,0),c+V(.185,.03,0),c+V(.215,.095,0)],[.036,.024,.017]);rod(b,'Paint',[c+V(-.115,.062,0),c+V(-.195,.070,0),c+V(-.215,.0,0),c+V(-.180,-.055,0),c+V(-.125,-.050,0)],.014)
    for i in range(5):a=i*2*np.pi/5;b.ball(c+V(np.sin(a)*.030,np.cos(a)*.030,-.110),(.018,.018,.010),'Paint',(0,0,-1),m=12)
    b.ball(c+V(0,0,-.113),(.014,.014,.010),'Sash',(0,0,-1),m=10);strap(b,'Sash',1,.036);return b
def warrior():
    b=Bag();pants(b,'Clay2',.004);shoes(b,'Clay2');shirt(b,'Clay2',sleeve=.0);skirt(b,'Clay2',.140,pleat=16,amp=.005);cuffs(b,'Clay',1.36,.020,.022)
    def plates(p,f,y0,sx=.050,sy=.046):t=ang(p)*.205/sx;h=(p[...,1]-y0)/sy;return f-.0065*np.clip(np.minimum(abs(np.sin(t*np.pi)),abs(np.sin(h*np.pi)))*3.2,0,1)
    low=HEM-.045;b.add(lambda p:np.maximum(np.maximum(plates(p,np.minimum(core(ax(p)),torso(ax(p)))-.026,low),low-p[...,1]),p[...,1]-(NK-.012-p[...,2]*.10)),(-.29,low-.01,-.28),(.29,NK+.04,.29),'Clay',.0056,None,.42)
    beads(b,'Rivets',HEM+.022,.037,14,.0095,6.29,f=torso);beads(b,'Rivets',HEM+.114,.037,14,.0095,6.29)
    b.add(lambda p:(lambda z:np.maximum(ell(z,(SX+.030,SY-.030,0),(.100,.108,.098))-.008*np.clip(np.minimum(abs(np.sin((z[...,1]-SY)*68)),abs(np.sin(z[...,2]*60+1.57)))*3,0,1),-((z[...,1]-SY)+.8*(z[...,0]-SX-.02)+.070)))(ax(p)),(-.35,SY-.14,-.12),(.35,SY+.10,.12),'Clay',.0058,.45,.35)
    ring(b,'Scarf',NK-.004,.038,.030);sashbelt(b,'Scarf',HEM+.070,.017,.040,False);b.ball((0,HEM+.070,fr(0,HEM+.07)+.040),(.028,.026,.016),'Rivets')
    cy=HC[1]+HR[1]*.36;b.add(lambda p:cut(ell(p,(0,cy-.01,-.008),(HR[0]*1.13,TOP-cy+.035,HR[2]*1.14)),p[...,1]-cy+.10*np.clip(-p[...,2],0,1),.01)+.0026*np.sin(ang(p)*34),(-.27,cy-.04,-.26),(.27,TOP+.05,.26),'Clay2',.0060,None,.3);b.add(lambda p:both(ell(p,(0,cy-.01,-.008),(HR[0]*1.17,TOP-cy+.05,HR[2]*1.18)),abs(p[...,1]-cy-.012)-.016,.009),(-.27,cy-.03,-.26),(.27,cy+.05,.26),'Clay',.0060,None,.25)
    k=V(.045,TOP+.045,-.03);b.add(lambda p:sm(.02,ell(p,k,(.062,.056,.060)),cone(p,k-V(0,.06,0),k,.045,.04))+.0025*np.sin(p[...,0]*150),k-.09,k+.09,'Clay2',.0058,None,.3);rod(b,'Scarf',[k+V(-.055,-.030,0),k+V(.055,-.030,0)],.020);rod(b,'Rivets',[k+V(-.12,.0,.0),k+V(.12,.03,0)],.009)
    scabbard(b,'Clay2','Rivets',1,.52,0,.026);strap(b,'Scarf',-1,.040);return b
def monkey():
    b=Bag();F='Fur';tx=lambda p:.0045*np.sin(p[...,0]*75+p[...,1]*30)*np.sin(p[...,1]*66)*np.sin(p[...,2]*72+1);shirt(b,F,g=.010);pants(b,'Pants',.012);shoes(b,'Boots',cuff='Gold');hands(b,F,.004)
    op=lambda p:sm(.03,ell(ax(p),(.062,HC[1]+.055,.24),(.120,.120,.26)),ell(p,(0,HC[1]-.070,.24),(.150,.110,.26)));hood(b,F,tx,op=op)
    for s in(-1,1):b.ball((s*.262,HC[1]+.045,.0),(.062,.074,.026),F,(0,0,1),m=20);b.ball((s*.264,HC[1]+.043,.016),(.042,.052,.018),'Ears',(0,0,1),m=16)
    # golden headband with two long feathers
    y=HC[1]+.195;b.add(lambda p:both(hoodf(p,.004),abs(p[...,1]-y-.05*np.clip(p[...,2],0,1)+.0)-.017,.010),(-.27,y-.05,-.28),(.27,y+.06,.30),'Gold',.0060,None,.25);z=np.sqrt(max(0,1-((y-HC[1])/(HR[1]*1.12))**2))*HR[2]*1.24;b.ball((0,y+.024,z+.0),(.036,.044,.022),'Gold');b.ball((0,y+.024,z+.018),(.018,.024,.014),'Gem')
    for s in(-1,1):
        P=[V(s*(.085+.05*t+.18*t*t),y+.07+.40*t-.13*t*t*t,.09-.16*t-.22*t*t) for t in np.linspace(0,1,12)];rod(b,'Feathers',P,list(np.linspace(.013,.005,12)))
        def fe(p,P=P):
            d=9
            for i in range(1,11):k=.034*np.sin(np.pi*min(1,.12+i/11.5))**.6;A,B=P[i],P[i+1];d=np.minimum(d,cone(p*V(1,1,2.6),A*V(1,1,2.6),B*V(1,1,2.6),k,k))
            return d*.6+.002*np.sin(p[...,1]*190)
        b.add(fe,*box(P,.05),'Feathers',.0058,None,.3)
        for i in(3,6,9):b.add(lambda p,A=P[i],B=P[i]*.6+P[i+1]*.4:cone(p*V(1,1,2.2),A*V(1,1,2.2),B*V(1,1,2.2),.036,.036)*.7,*box(P[i:i+2],.05),'Gold',.0058,None,.3)
        b.ball(P[0],(.018,)*3,'Gold')
    # gold armor, scarf, tiger skirt
    def sc(p):t=ang(p)*13;h=p[...,1]/.034;return .0050*np.cos(t+np.pi*np.floor(h))*np.sin((h%1)*np.pi)
    b.add(lambda p:np.maximum(np.maximum(core(ax(p))-.026-sc(p),HEM+.055-p[...,1]),p[...,1]-(NK-.03-p[...,2]*.10)),(-.28,HEM+.04,-.27),(.28,NK+.03,.28),'Gold',.0060,None,.28);ring(b,'Scarf',NK+.004,.046,.036)
    z=bk(0,NK)-.05;fin(b,'Scarf',(.05,NK,z),(.16,NK-.30,z-.16),.055,.008,(0,.4,1),.4,.03);fin(b,'Scarf',(.0,NK,z),(-.06,NK-.34,z-.14),.050,.008,(0,.4,1),.4,.02)
    sk=skirt(b,'Tiger',.135,HEM+.07,.15,8,.006,.020);b.add(lambda p:np.maximum(sk(p)-.0035,.012-abs(np.sin(ang(p)*7+np.sin(p[...,1]*45)*.8))*.02-.0) if False else np.maximum(sk(p)-.0035,(abs(((ang(p)*7/np.pi+.18*np.sin(p[...,1]*50))%1)-.5)-.13-.5*np.clip(p[...,1]-.17,0,.1))*.11),(-.31,.13,-.30),(.31,HEM+.06,.30),'Stripes',.0056,lambda v:legw(v)*.30,.25);sashbelt(b,'Scarf',HEM+.058,.024,.034)
    P=[V(.02,HEM-.02,-.19),V(.10,HEM-.09,-.30),V(.22,HEM-.03,-.36),V(.25,HEM+.11,-.34),V(.19,HEM+.17,-.31)];b.add(lambda p:sm(.03,*[cone(p,x,y,.030,.030) for x,y in zip(P[:-1],P[1:])])+tx(p),*box(P,.05),F,.0062,None,.25)
    t=held(b,'Staff',.03,.98,.017);b.ball(t,(.026,.012,.026),'Gold',w=1.);rod(b,'Gold',[t-V(0,.10,0),t],.024,w=1.);rod(b,'Gold',[V(t[0],.03,t[2]),V(t[0],.13,t[2])],.024,w=1.);return b
def dragon():
    b=Bag();S='Suit'
    def sc(p,k=.040):t=ang(p)*.2/k*np.pi;h=p[...,1]/k;return -.0060*np.cos(t+np.pi*np.floor(h))*np.sin((h%1)*np.pi)
    shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.005);shoes(b,S,g=.004)
    for s in(-1,1):
        for i in range(3):b.ball((s*(LX*1.04+(i-1)*.040),.026,F[2]*1.30),(.014,.014,.022),'Gold',m=10,w=lambda v:legw(v))
    ex=lambda p:sm(.04,ell(p,(0,TOP-.050,HR[2]*1.05),(.150,.066,.150)),ell(p,(0,TOP-.020,HR[2]*1.62),(.095,.050,.060)))
    hood(b,S,lambda p:sc(p)*np.clip(1-(p[...,2]-.10)*8,0,1),ex,rim='Gold',hi=.48)
    nz=HR[2]*1.62
    for s in(-1,1):
        b.ball((s*.048,TOP+.004,nz+.040),(.026,.024,.022),S);b.ball((s*.048,TOP+.004,nz+.058),(.012,.013,.010),'Eyes',m=10)
        c=V(s*.118,TOP+.042,.150);b.ball(c,(.056,)*3,'EyeWhite',m=22);d=V(s*.25,.05,1);d/=np.linalg.norm(d);b.ball(c+d*.034,(.030,.034,.030),'Eyes',d,np.pi*.62,18);b.ball(c+d*.060+V(-.008,.014,0),(.009,.010,.006),'EyeWhite',m=8)
        P=[c+V(-s*.060,.020,.030),c+V(-s*.01,.066,.030),c+V(s*.062,.050,.010),c+V(s*.095,.075,-.01)];b.add(lambda p,P=P:sm(.015,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],(.020,.027,.022),(.027,.022,.006))])+.003*np.sin(p[...,0]*170),*box(P,.05),'Mane',.0056,None,.3)
        H0=[V(s*.085,TOP+.040,.02),V(s*.120,TOP+.150,-.01),V(s*.185,TOP+.215,-.05),V(s*.175,TOP+.300,-.08)];rod(b,'Horns',H0,[.030,.026,.020,.007]);rod(b,'Horns',[H0[1],H0[1]+V(s*.075,.050,.035)],[.020,.007])
        W=[V(s*.075,TOP-.030,nz+.030),V(s*.160,TOP-.045,nz+.075),V(s*.240,TOP+.010,nz+.055),V(s*.290,TOP+.075,nz+.075)];rod(b,'Gold',W,[.012,.010,.008,.004])
        for i in range(5):a=1.15-i*.52;fin(b,'Mane' if i%2 else 'Flame',(s*np.cos(a)*.205,HC[1]+np.sin(a)*.25,-.03),(s*np.cos(a)*.345,HC[1]+np.sin(a)*.385+.02,-.10),.050,.012,(0,0,1),.6)
        for i in range(3):b.ball((s*(.030+i*.036),TOP-.095+.004*i,nz+.030-.018*i),(.012,.030,.012),'Teeth',(0,1,0),m=10)
    for i in range(6):a=.15+i*.42;y,z=HC[1]+np.cos(a)*HR[1]*1.10,-np.sin(a)*HR[2]*1.22-.012;d=V(0,np.cos(a),-np.sin(a));fin(b,'Flame' if i%2 else 'Mane',V(0,y,z)-d*.02,V(0,y,z)+d*.13+V(0,.03,0),.052,.013,(1,0,0),.6)
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.019-.005*abs(np.sin(p[...,1]*82))**.5,ell(p,(0,TC[1]-.015,z0),(TR[0]*.66,TR[1]*.68,.10)),.008),(-.2,.17,.03),(.2,NK,.28),'Belly',.0056,None,.35)
    b.add(lambda p:both(core(ax(p))-.040-.010*np.sin(ang(p)*16),abs(p[...,1]-NK+.004+.014*np.cos(ang(p)*16))-.030,.018),(-.32,NK-.07,-.30),(.32,NK+.05,.32),'Flame',.0066,None,.3);cuffs(b,'Flame',1.55,.022,.022);b.add(lambda p:(lambda z:both(cone(z,(LX,.10,0),(LX,.16,0),LR*1.36,LR*1.22),abs(z[...,1]-.128)-.020,.014)+.005*np.sin(np.arctan2(z[...,0]-LX,z[...,2])*9))(ax(p)),(-.23,.09,-.13),(.23,.17,.13),'Flame',.0060,legw,.3)
    P=[V(0,HEM+.01,-.17),V(.01,HEM-.07,-.30),V(.07,HEM-.06,-.42),V(.14,HEM+.05,-.46),V(.13,HEM+.17,-.42)];b.add(lambda p:sm(.03,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],(.085,.066,.046,.032),(.066,.046,.032,.018))]),*box(P,.10),S,.0066,None,.25)
    for i,t in enumerate((.0,.35,.7)):fin(b,'Flame',P[-1]-V(0,.02,0),P[-1]+V((-.06,.02,.09)[i],(.11,.15,.10)[i],0),.030,.011,(0,0,1),.6)
    for i in(1,2,3):fin(b,'Mane',P[i]+V(0,.02,0),P[i]+V(0,.12,-.03),.034,.010,(1,0,0),.6)
    return b
FIT=fits(('starter','Rice Farmer',0,1,farmer,dict(Jacket='#3f6f9a',Collar='#e9dfc8',Cuffs='#e9dfc8',Sash='#c8372f',Pants='#5a5f6a',Straw='#e2bf6a',Band='#c8372f',Rice='#d9c04a',Soles='#8a6a3a')),
 ('tea','Tea Master',0,1,tea,dict(Robe='#6f9f7f',Trim='#f3ecd8',Sash='#8a3f2f',Shoes='#3a3230',Soles='#1f1a18',Porcelain='#f7f7f2',Paint='#2f5fa8',Tea='#a8762f')),
 ('warrior','Terracotta Warrior',1,1,warrior,dict(Clay='#c27a50',Clay2='#9a5a3a',Scarf='#4f8a86',Rivets='#f0d0a0',Soles='#6a3c26')),
 ('monkey','Monkey Hero',2,0,monkey,dict(Fur='#b8763a',Ears='#f0c09a',Gold='#e8b53a',Gem='#d62f3a',Scarf='#d6322a',Pants='#c83a2a',Boots='#2f2a35',Tiger='#f0a23a',Stripes='#2f2420',Feathers='#c8322f',Staff='#7a2420',Soles='#15131a')),
 ('dragon','Dragon Dancer',2,0,dragon,dict(Suit='#d8302a',Gold='#f2c040',Belly='#f7dc8a',Mane='#fff3d8',Flame='#ff9a2a',Horns='#f7dc8a',EyeWhite='#ffffff',Teeth='#ffffff',Soles='#8a1c18')))
if __name__=='__main__':publish(FIT,'china')
