"""Undersea"""
from wear import *
def coral(b,slot,o,d,L,r=.018,seed=0,wt=None,depth=3,out=None,spread=.55):   # a branching coral
    R=np.random.RandomState(seed);S=[]
    def go(a,d,L,r,k):
        e=a+d*L;S.append((a,e,r,r*.80))
        if k<=0:return
        for s in(-1,1):
            x=np.cross(d,V(*(out or (0,0,1))));x/=np.linalg.norm(x);n=d+x*s*(spread+R.uniform(-.12,.12))+V(0,.12,0);go(e,n/np.linalg.norm(n),L*(.74+R.uniform(-.08,.08)),r*.80,k-1)
    d=V(*d);go(V(*o),d/np.linalg.norm(d),L,r,depth);P=[x for q0 in S for x in q0[:2]];b.add(lambda p:sm(.008,*[cone(p,x,y,a,c) for x,y,a,c in S]),*box(P,r+.02),slot,.0058,wt,.26)
def flippers(b,slot,rib):
    X=LX*1.10
    def f(p,k=0):z=ax(p);u=np.clip((z[...,2]-.05)/.17,0,1);w=.052+.034*u;return np.maximum(np.maximum(np.maximum(abs(z[...,0]-X-.030*u)-w-k,abs(z[...,1]-.030+.012*u)-(.024-.012*u)-k),z[...,2]-.225+.6*(z[...,0]-X-.030*u)**2*4-k),-z[...,2]+.02)*.85
    b.add(f,(-.27,-.004,.0),(.27,.07,.245),slot,.0060,legw,.28);b.add(lambda p:np.maximum(f(p,.005),abs(abs(ax(p)[...,0]-X-.030*np.clip((ax(p)[...,2]-.05)/.17,0,1))-.034)-.008),(-.27,.02,.08),(.27,.08,.225),rib,.0056,legw,.3)
def pearl():
    b=Bag();pants(b,'Skin');b.add(lambda p:(lambda z:cut(su(cone(z,(LX,HY+.03,0),(LX,.165,0),LR*1.10,LR*1.14),both(torso(z)-.008,p[...,1]-(HEM+.02),.004),.03),p[...,1]-.160,.010))(ax(p)),(-.27,.14,-.24),(.27,HEM+.03,.24),'Suit',.0068,legw,.22);b.add(lambda p:(lambda z:both(cone(z,(LX,.14,0),(LX,.2,0),LR*1.19,LR*1.17),abs(z[...,1]-.170)-.011,.008))(ax(p)),(-.21,.14,-.12),(.21,.20,.12),'Trim',.0058,legw,.3)
    shoes(b,'Flippers');flippers(b,'Flippers','Flippers');barearms(b);shirt(b,'Suit',sleeve=.140);b.add(lambda p:(lambda z:both(arm(z,.013),abs(along(z)+.146)-.011,.007))(ax(p)),(-.38,EY2-.05,-.10),(.38,SY+.07,.10),'Trim',.0058,armw,.28)
    # wavy band over the chest
    b.add(lambda p:both(core(ax(p))-.0145,np.minimum(abs(p[...,1]-TC[1]-.018-.012*np.sin(ang(p)*10))-.014,abs(p[...,1]-TC[1]+.030-.012*np.sin(ang(p)*10))-.006),.004),(-.27,TC[1]-.06,-.27),(.27,TC[1]+.06,.27),'Trim',.0056,None,.3)
    ring(b,'Rope',HEM+.050,.024,.014,.3,lambda p:np.minimum(core(p),torso(p)));shell(b,'Shell','Shell2',(0,HEM+.050,fr(0,HEM+.05)+.030),.036);beads(b,'Pearl',NK-.026,.026,17,.0165,2.8,.032);shell(b,'Shell','Shell2',(0,NK-.085,fr(0,NK-.08)+.026),.030)
    for s in(-1,1):b.ball((s*.150,HEM+.045,fr(.15,HEM+.045)+.026),(.016,)*3,'Pearl')
    armring(b,'Rope',.070,1.22,.010)
    # knife on the leg, dive goggles round the neck
    ring(b,'Flippers',NK+.002,.028,.016,.3)
    # an open giant clam with a pearl
    c=V(0,.420,bk(0,.42)-.050);shell(b,'Shell','Shell2',c+V(0,.030,-.045),.155,(0,-.35,-1),(0,1,-.25),ribs=9,g=.0058);shell(b,'Shell','Shell2',c+V(0,.125,-.010),.150,(0,.12,1),(0,1,-.05),ribs=9,g=.0058) if 0 else None
    b.ball(c+V(0,.165,-.105),(.054,)*3,'Pearl',m=24);b.ball(c+V(-.085,.140,-.085),(.026,)*3,'Pearl');b.ball(c+V(.082,.145,-.085),(.030,)*3,'Pearl')
    for s in(-1,1):b.add(lambda p:both(core(p)-.022,np.maximum(abs(p[...,0]-s*(.115+.20*np.clip(p[...,1]-.36,0,.2)))-.011,p[...,1]-(NK-.045)),.006),(min(s*.08,s*.19)-.01,HEM+.05,-.25),(max(s*.08,s*.19)+.01,NK,.26),'Rope',.0060,None,.3)
    # net bag with a starfish on the hip
    h=V(.262,HEM-.010,.0);b.add(lambda p:ell(p,h,(.045,.068,.062)),h-.09,h+.09,'Shell2',.0058,None,.28);b.add(lambda p:np.maximum(ell(p,h,(.050,.073,.067)),np.minimum(abs(((p[...,1]+p[...,2])/.036%1)-.5)-.10,abs(((p[...,1]-p[...,2])/.036%1)-.5)-.10)*.036),h-.09,h+.09,'Rope',.0050,None,.4)
    for i in range(5):a=i*2*np.pi/5;o=h+V(.050,.0,.0);fin(b,'Star',o,o+V(-.004,np.cos(a)*.052,np.sin(a)*.052),.016,.012,(1,0,0),.5)
    return b
def diver():
    b=Bag();S='Suit';fold=lambda p:.004*np.sin(p[...,1]*85+np.sin(ang(p)*3)*1.5);pants(b,S,.020);b.add(lambda p0:(lambda p:np.maximum(np.maximum(su(core(p)-.018,arm(p,.014),.035)-fold(p0),HEM-.01-p[...,1]),np.maximum(p[...,1]-NK+p[...,2]*.10,np.where(p[...,0]>SX,along(p)-.0,-9))))(ax(p0)),(-.42,HEM-.03,-.27),(.42,NK+.05,.29),S,.0064,armw,.24)
    shoes(b,'Leather',g=.008,top=.130,cuff='Brass');b.add(lambda p:np.maximum(shoef(p,.014),.128-ax(p)[...,2]),(-.21,.0,.11),(.21,.14,.20),'Brass',.0058,legw,.28);hands(b,'Gloves',.006);cuffs(b,'Gloves',1.50,.020,.028);cuffs(b,'Brass',1.54,.050,.008)
    # breastplate and helmet of brass
    b.add(lambda p:both(sm(.03,core(ax(p))-.040,cone(ax(p),(0,SY+.012,0),(SX*.92,SY+.004,0),A0*1.38,A0*1.24)),np.maximum(p[...,1]-NK-.010+p[...,2]*.05,NK-.095-.030*np.cos(ang(p)*2)-p[...,1]),.012),(-.31,NK-.15,-.29),(.31,NK+.04,.31),'Brass',.0064,None,.25);beads(b,'Copper',NK-.075,.044,14,.015,6.29);ring(b,'Copper',NK+.016,.050,.018,.28)
    hf=lambda p,k=0:sm(.02,ell(p,(0,HC[1]+.030,-.012),(HR[0]*1.36+k,HR[1]*1.16+k,HR[2]*1.42+k)));op=lambda p:ell(p,(0,HC[1]-.010,.24),(HR[0]*.86,HR[1]*.70,.27));b.add(lambda p:cut(both(hf(p),NK+.012-p[...,1],.012),op(p),.010),(-.31,NK-.0,-.31),(.31,TOP+.11,.30),'Brass',.0068,None,.24);b.add(lambda p:np.sqrt(op(p)**2+hf(p)**2)-.026,(-.26,HC[1]-.29,.05),(.26,HC[1]+.28,.36),'Copper',.0062,None,.28)
    for i in range(12):
        a=i*np.pi/6+.26;x,y=np.sin(a)*HR[0]*.90,HC[1]-.010+np.cos(a)*HR[1]*.73;zz=fr(abs(x),y,lambda p:hf(p))+.018;b.ball((x,y,zz),(.013,.013,.010),'Brass',m=10)
    b.add(lambda p:both(hf(p,.006),abs(p[...,0])-.012,.005),(-.03,HC[1]+.19,-.32),(.03,TOP+.12,.28),'Copper',.0058,None,.3)
    for s in(-1,1):
        c=V(s*.272,HC[1]+.030,.0);disc(b,'Copper',c,(s,0,.12),.082,.020);b.ball(c+V(s*.014,0,0),(.020,.058,.058),'Glass',(s,0,.12),np.pi*.6,18)
        for k in(-1,0,1):rod(b,'Brass',[c+V(s*.030,-.058,k*.030),c+V(s*.036,0,k*.032),c+V(s*.030,.058,k*.030)],.0065,.0052)
    c=V(0,TOP+.045,.115);disc(b,'Copper',c,(0,.85,.75),.066,.020);b.ball(c+V(0,.013,.012),(.045,.045,.018),'Glass',(0,.85,.75),np.pi*.6,18);b.ball((0,TOP+.085,-.075),(.030,.024,.030),'Copper');rod(b,'Copper',[V(-.045,TOP+.108,-.075),V(.045,TOP+.108,-.075)],.013)
    # weights, belt, gauge
    b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.034,abs(p[...,1]-HEM-.040)-.022,.010),(-.29,HEM+.0,-.29),(.29,HEM+.08,.29),'Leather',.0060,None,.25)
    for x in(-.160,-.085,.085,.160):zz=fr(abs(x),HEM+.035)+.040;b.add(lambda p:boxy(p,(x,HEM+.035,zz-.008),(.030,.036,.020),4),(x-.05,HEM-.02,zz-.05),(x+.05,HEM+.09,zz+.03),'Lead',.0056,None,.3)
    zz=fr(0,HEM+.040)+.030;b.ball((0,HEM+.040,zz),(.034,.030,.018),'Brass',end=np.pi*.6);zz=fr(.0,TC[1]-.0)+.030;disc(b,'Brass',(0,TC[1]+.000,zz),(0,0,1),.036,.014);b.ball((0,TC[1],zz+.008),(.026,.026,.010),'Dial',end=np.pi*.6);rod(b,'Leather',[V(0,TC[1]-.004,zz+.018),V(.012,TC[1]+.014,zz+.018)],.0045,.0044)
    # two air tanks and hoses
    zb=bk(0,.40)-.085
    for s in(-1,1):
        x=s*.072;b.add(lambda p:cone(p,(x,.290,zb),(x,.520,zb),.066,.066),(x-.09,.20,zb-.09),(x+.09,.61,zb+.09),'Tank',.0066,None,.22);[disc(b,'Brass',(x,yy,zb),(0,1,0),.072,.012) for yy in(.335,.475)];rod(b,'Copper',[V(x,.575,zb),V(x,.615,zb)],[.024,.018]);b.ball((x,.622,zb),(.032,.012,.032),'Brass',(0,1,0))
        P=[V(x,.605,zb-.01),V(s*.135,.655,zb-.065),V(s*.265,.690,-.290),V(s*.355,.685,-.130),V(s*.310,HC[1]+.030,.0)];rod(b,'Hose',P,.0165,.0056);[b.ball(P[k]*(1-t)+P[k+1]*t,(.0205,)*3,'Hose',m=10) for k in range(4) for t in(.0,.5)]
    b.add(lambda p:np.maximum(abs(abs(p[...,1]-.405)-.0)-.018,np.maximum(np.hypot(np.maximum(abs(p[...,0])-.072,0),p[...,2]-zb)-.071,-9)),(-.16,.37,zb-.09),(.16,.44,zb+.09),'Leather',.0060,None,.28);return b
def coralmage():
    b=Bag();shoes(b,'Boots');shirt(b,'Robe');wv=lambda p:.018*np.sin(ang(p)*8);f=longskirt(b,'Robe',None,low=.060,flare=.17,pleat=8,amp=.009,hemf=wv);w=lambda v:legw(v)*.25
    b.add(lambda p:np.maximum(f(p)-.006,abs(p[...,1]-.082-wv(p))-.018),(-.33,.03,-.32),(.33,.14,.32),'Foam',.0060,w,.28);b.add(lambda p:np.maximum(f(p)-.0045,abs(p[...,1]-.138-wv(p)*1.1)-.009),(-.33,.08,-.32),(.33,.19,.32),'Trim',.0058,w,.3)
    widesleeves(b,'Robe','Foam',2.0);sashbelt(b,'Trim',HEM+.055,.030,.028,False);shell(b,'Shell','Shell2',(0,HEM+.058,fr(0,HEM+.05)+.040),.044);beads(b,'Pearl',HEM+.022,.040,18,.011,6.29,f=lambda p:np.minimum(core(p),torso(p)))
    # collar of shells
    for i in range(12):a=(i+.5)*np.pi/6;s,c=np.sin(a),np.cos(a);r=(abs(s/(HR[0]+.062))**2.2+abs(c/(HR[2]+.066))**2.2)**(-1/2.2);shell(b,('Shell','Shell2')[i%2],'Foam',(s*r,NK-.045,c*r),.043,(s,.45,c),(-s*.3,-1,-c*.3) if 0 else (s*.5,-1,c*.5),g=.0056)
    ring(b,'Pearl',NK+.004,.044,.016,.28)
    # hood with a reef on top
    hood(b,'Robe',rim='Foam',op=lambda p:opening(p,-.040,.84,.60));y=HC[1]+.190;b.add(lambda p:both(hoodf(p,.008),abs(p[...,1]-y-.06*np.clip(p[...,2],0,1))-.018,.010),(-.28,y-.05,-.29),(.28,y+.07,.31),'Trim',.0060,None,.28)
    for i,(a,L,r,sl) in enumerate(((0,.100,.024,'Coral'),(.62,.088,.022,'Coral2'),(-.62,.088,.022,'Coral2'),(1.25,.092,.022,'Coral'),(-1.25,.092,.022,'Coral'),(2.1,.080,.020,'Coral2'),(-2.1,.080,.020,'Coral2'),(3.14,.085,.021,'Coral'))):
        s,c=np.sin(a),np.cos(a);r0=1/np.hypot(s/(HR[0]*.98),c/(HR[2]*1.0));coral(b,sl,(s*r0,y+.020,c*r0-.012),(s*.50,1,c*.45),L,r,i,None,2,(s,.0,c+.01))
    b.ball((0,y+.010,.226),(.034,.034,.026),'Pearl',m=20)
    for s in(-1,1):o=V(s*.165,y+.03,.140);[fin(b,'Star',o,o+V(np.sin(a)*.040*.8,np.cos(a)*.040,.004-s*np.sin(a)*.026),.014,.012,(s*.8,.2,1),.5) for a in np.arange(5)*2*np.pi/5]
    # staff: coral that holds a big pearl
    t=held(b,'Coral',.03,.78,[.016,.021]);c=t+V(0,.085,0)
    for i in range(3):a=i*2*np.pi/3+.5;v=V(np.sin(a),0,np.cos(a));rod(b,'Coral',[t-V(0,.02,0),t+v*.060+V(0,.045,0),t+v*.068+V(0,.105,0),t+v*.045+V(0,.165,0)],[.019,.017,.014,.008],.0056,1.);rod(b,'Coral',[t+v*.064+V(0,.075,0),t+v*.110+V(0,.120,0)],[.013,.007],.0054,1.)
    b.ball(c,(.054,)*3,'Pearl',w=1.,m=22);rod(b,'Coral',[V(t[0],.52,t[2]),V(t[0]-.050,.58,t[2])],[.014,.008],w=1.);rod(b,'Coral',[V(t[0],.40,t[2]),V(t[0]+.040,.46,t[2]+.02)],[.013,.007],w=1.)
    # bubbles over the other hand
    for x,yy,zz,r in((.0,.075,.085,.036),(.040,.130,.075,.022),(-.020,.150,.095,.016),(.022,.185,.085,.013)):b.ball((HAND[0]+x,HAND[1]+yy,zz),(r,)*3,'Bubble',w=1.,m=16)
    # fan coral on the back
    z=bk(0,.42)-.045
    for a,L,sl,s in((0,.130,'Coral',11),(.62,.115,'Coral2',12),(-.62,.115,'Coral2',13),(1.22,.105,'Coral',14),(-1.22,.105,'Coral',15)):coral(b,sl,(np.sin(a)*.03,.300+np.cos(a)*.03,z-.006*abs(a)),(np.sin(a),np.cos(a),-.20),L,.022,s,None,3,spread=.42)
    b.ball((0,.300,z-.02),(.060,.056,.036),'Shell',(0,0,-1));return b
def king():
    b=Bag();S='Scales';sc=lambda p,k=.034,n=15:-.0062*np.cos(ang(p)*n+np.pi*np.floor(p[...,1]/k))*np.sin(((p[...,1]/k)%1)*np.pi)
    b.add(lambda p:(lambda z:cut(su(cone(z,(LX,HY+.03,0),(LX,.085,0),LR*1.06,LR*1.04),both(torso(z)-.006,p[...,1]-(HEM+.02),.004),.03),p[...,1]-.075,.01))(ax(p))+.0035*np.cos(p[...,0]*150+np.pi*np.floor(p[...,1]/.030))*np.sin(((p[...,1]/.030)%1)*np.pi),(-.26,.06,-.23),(.26,HEM+.03,.23),S,.0062,legw,.3);shoes(b,S);b.add(lambda p:(lambda z:both(cone(z,(LX,.10,0),(LX,.16,0),LR*1.22,LR*1.18),abs(z[...,1]-.128)-.017,.012))(ax(p)),(-.22,.09,-.13),(.22,.17,.13),'Gold',.0058,legw,.28)
    for s in(-1,1):fin(b,'Fins',(s*(LX+.07),.140,-.02),(s*(LX+.165),.215,-.075),.034,.008,(0,.3,1),.6,wt=lambda v:legw(v))
    barearms(b);b.add(lambda p:both(core(ax(p))-.004,np.maximum(p[...,1]-NK,HEM+.04-p[...,1]),.004),(-.26,HEM+.03,-.24),(.26,NK+.02,.26),'Skin',.0070,None,.2)
    b.add(lambda p:np.maximum(np.maximum(core(ax(p))-.018+sc(p),HEM+.05-p[...,1]),np.maximum(p[...,1]-(NK-.070-.04*abs(np.sin(ang(p)))),-9)),(-.28,HEM+.03,-.27),(.28,NK,.28),'Gold2',.0058,None,.32)
    f=skirt(b,S,.140,HEM+.075,.16,9,.008,.012);b.add(lambda p:np.maximum(f(p)-.005,.030-abs(((ang(p)*9/(2*np.pi)+.25)%1)-.5)*.2-.0) if 0 else both(f(p)-.006,abs(p[...,1]-.165)-.014,.006),(-.32,.13,-.31),(.32,.20,.31),'Gold',.0060,lambda v:legw(v)*.30,.25);belt(b,HEM+.060,'Gold','Gold',.028,.030);shell(b,'Shell','Gold',(0,HEM+.066,fr(0,HEM+.06)+.050),.050);fin(b,'Fins',(0,HEM+.030,fr(0,HEM)+.055),(0,.090,fr(0,HEM)+.115),.055,.009,(0,.4,1),.45)
    # shell shoulders, collar, arm rings with fins
    for s in(-1,1):shell(b,'Shell','Gold',(s*(SX+.055),SY+.030,.0),.082,(s*.85,.75,0),(s*.6,-.8,0));fin(b,'Fins',(s*(EX2+.052),EY2+.0,-.03),(s*(EX2+.135),EY2+.070,-.10),.040,.008,(0,.2,1),.6,wt=armw)
    ring(b,'Gold',NK-.006,.030,.020);beads(b,('Pearl','Gem'),NK-.050,.024,11,.018,2.3,.030);cuffs(b,'Gold',1.42,.022,.034);cuffs(b,'Gem',1.48,.022,.007);armring(b,'Gold',.140,1.30,.014)
    # crown of gold spikes and coral
    y=HC[1]+.118;el=lambda p,k=0:np.hypot(p[...,0]/(HR[0]*1.13+k),(p[...,2]+.008)/(HR[2]*1.15+k));b.add(lambda p:(lambda t:np.maximum(abs(el(p)*(1+0*t)-1-.16*np.clip((p[...,1]-y)/.17,0,1)*1.2+.0)*.2-.010,np.maximum(y-p[...,1],p[...,1]-y-.050-.105*(1-abs(((t*7/(2*np.pi)+.5)%1)-.5)*2)**1.3*(1+.35*np.cos(t)))))(ang(p)),(-.32,y-.02,-.31),(.32,y+.25,.31),'Gold',.0060,None,.3)
    b.add(lambda p:both(abs(el(p,.004)-1.01)*.2-.016,abs(p[...,1]-y-.014)-.016,.008),(-.28,y-.03,-.27),(.28,y+.06,.27),'Gold',.0060,None,.28)
    for i in range(7):a=i*2*np.pi/7;k=1.0+.0;H0=.155*(1+.35*np.cos(a)*.6);r=1/np.hypot(np.sin(a)/(HR[0]*1.13*1.17),np.cos(a)/(HR[2]*1.15*1.17));b.ball((np.sin(a)*r,y+.062+.100*(1+.35*np.cos(a)),np.cos(a)*r-.008),(.019,)*3,'Pearl',m=14);r2=r*.93;b.ball((np.sin(a)*r2*.99,y+.040,np.cos(a)*r2*.99-.008),(.021,.026,.014),'Gem',(np.sin(a),0,np.cos(a)),np.pi*.6,14)
    b.add(lambda p:cut(ell(p,(0,y-.02,-.008),(HR[0]*1.10,TOP-y+.055,HR[2]*1.12)),p[...,1]-y-.004,.01)-.004*abs(np.sin(ang(p)*7)),(-.26,y-.02,-.25),(.26,TOP+.05,.25),'Cape',.0066,None,.22)
    # cape of waves
    def ck(p):k=np.clip((NK-p[...,1])/.42,0,1);r=1+.26*k;d=boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.06],-1),TC,(TR[0]+.030,.2,TR[2]+.030),2.2);return np.maximum(np.maximum(np.maximum(abs(d+.010*np.sin(ang(p)*13)*k)-.010,p[...,1]-NK+.01),.060+.022*np.sin(ang(p)*11)-p[...,1]),p[...,2]+.02)
    b.add(ck,(-.39,.03,-.39),(.39,NK,.01),'Cape',.0066,None,.25);b.add(lambda p:np.maximum(ck(p)-.006,abs(p[...,1]-.085-.022*np.sin(ang(p)*11))-.020),(-.40,.03,-.40),(.40,.15,.01),'Foam',.0062,None,.25)
    b.add(lambda p:np.maximum(ck(p)-.005,(lambda h:np.minimum(abs(h-.18)-.007,abs(h-.25)-.007))(p[...,1]-.022*np.sin(ang(p)*11))),(-.40,.12,-.40),(.40,.31,.01),'Foam',.0058,None,.28)
    # trident
    t=held(b,'Gold',.03,.72,.0165);b.ball(t,(.030,.024,.030),'Gem',w=1.,m=14);rod(b,'Gold',[t,t+V(0,.20,0)],[.018,.014],w=1.)
    for s in(-1,1):rod(b,'Gold',[t+V(0,.035,0),t+V(s*.055,.050,0),t+V(s*.078,.095,0),t+V(s*.075,.185,0)],[.018,.017,.015,.012],w=1.)
    for x,h in((0,.265),(-.075,.235),(.075,.235)):fin(b,'Gold',t+V(x,h-.090,0),t+V(x,h+.035,0),.027,.014,(0,0,1),.8,wt=1.)
    rod(b,S,[V(t[0],.36,t[2]),V(t[0],.52,t[2])],.0205,w=1.);return b
def shark():
    b=Bag();S='Suit';F=HR[2];shirt(b,S,g=.012);pants(b,S,.008,.05);hands(b,S,.006);shoes(b,S,g=.005)
    op=lambda p:opening(p,-.055,.86,.66);ex=lambda p:sm(.04,ell(p,(0,TOP-.020,F*1.00),(.165,.085,.190)),cone(p,(0,TOP-.010,F*1.35),(0,TOP+.000,F*1.95),.078,.034));b.add(lambda p:cut(sm(.05,hoodf(p,.004),both(core(ax(p))-.030,abs(p[...,1]-NK)-.07,.02),ex(p)),op(p),.014),(-.31,NK-.09,-.31),(.31,TOP+.09,.47),S,.0070,None,.24)
    ub=lambda p:both(sm(.05,hoodf(p,.004),ex(p))-.0035,np.maximum(p[...,1]-TOP+.055,-p[...,2]+.03),.004);b.add(lambda p:cut(ub(p),op(p)+.004,.006),(-.30,HC[1]-.28,.02),(.30,TOP-.03,.47),'Belly',.0062,None,.25)
    # rows of teeth around the open mouth
    def tooth(a,L,w,k=0,row=0):x=np.sin(a)*HR[0]*(.80-.05*row);y=HC[1]-.055+np.cos(a)*HR[1]*(.62-.04*row);zz=fr(min(abs(x),.19),y,lambda p:sm(.05,hoodf(p,.004),ex(p)))-.016-.030*row;fin(b,'Tooth',(x,y,zz),(x*.90 if 1 else x,y-np.sign(np.cos(a))*L*abs(np.cos(a))**.4,zz+.006),w,.011,(np.sin(a)*.6,0,1),.62,g=.0054)
    for a in np.linspace(-1.20,1.20,9):tooth(a,.078-.012*abs(a),.022)
    for a in np.linspace(-1.05,1.05,8):tooth(a,.050,.017,row=1)
    for a in np.linspace(np.pi-1.0,np.pi+1.0,8):tooth(a,.060,.020)
    for s in(-1,1):
        c=V(s*.150,TOP+.012,.190);b.ball(c,(.032,.030,.024),'Eyes',(s*.8,.15,.8),m=18);b.ball(c+V(s*.010,.012,.020),(.008,)*3,'Tooth',m=8);T=[c+V(-s*.040,.014,.045),c+V(s*.010,.040,.016),c+V(s*.042,.036,-.040)];rod(b,S,T,[.016,.020,.012]);b.ball((s*.032,TOP-.004,F*2.02),(.008,.006,.008),'Eyes',(s*.5,0,1),m=8)
        for i in range(4):z1=.02-i*.034;P=[V(s*np.sqrt(max(0,1-(z1/(HR[2]*1.27))**2))*(HR[0]*1.22),HC[1]-.075+k*.062,z1-.010*abs(k)) for k in(-1,0,1)];rod(b,'Dark',P,[.004,.0085,.004],.0048)
    # fins: head, back, arms and legs
    for (o,w,hh,back,th,sl) in((V(0,TOP+.010,-.080),.110,.225,.150,.017,S),(V(0,.440,bk(0,.42)-.0),.095,.150,.220,.016,S)):
        P=[(0,.0),(-w*.9,.0),(-w*.62-back*.35,hh*.55),(-back-.02,hh),(-back+.030,hh*.62),(-back*.35+w*.15,hh*.16),(w*.55,-.02)] if 0 else None
    def bf(p,o,L,H,sw,th):z=o[2]-p[...,2];y=p[...,1]-o[1];u=np.clip(y/H,0,1);f0=-L*.50+sw*u**1.25;b0=L*.50+(sw-L+.020)*u**1.5-.030*np.sin(u*np.pi);return np.maximum(np.maximum(np.maximum(f0-z,z-b0),np.maximum(y-H,-y-.05)),abs(p[...,0]-o[0])-th*(1.15-u*.75))*.7
    o=V(0,TOP-.015,-.075);b.add(lambda p:bf(p,o,.210,.250,.250,.022),(-.05,TOP-.08,-.46),(.05,TOP+.26,.08),S,.0060,None,.25);b.add(lambda p:np.maximum(bf(p,o,.210,.250,.250,.027),.165-(p[...,1]-o[1])),(-.05,TOP+.13,-.46),(.05,TOP+.26,.0),'Dark',.0058,None,.28)
    # tail
    P=[V(0,HEM+.02,-.17),V(0,HEM-.030,-.31),V(0,HEM+.005,-.44)];b.add(lambda p:sm(.025,cone(p,P[0],P[1],.100,.062),cone(p,P[1],P[2],.062,.032)),*box(P,.115),S,.0066,None,.25);e=P[-1]+V(0,0,.03);fin(b,S,e,e+V(0,.235,-.130),.052,.014,(1,0,0),.62,.0,.0060);fin(b,S,e,e+V(0,-.135,-.100),.042,.014,(1,0,0),.62)
    for s in(-1,1):fin(b,S,(s*.05,HEM+.015,-.26),(s*.150,HEM-.040,-.340),.034,.010,(0,1,-.3),.6);fin(b,S,(s*(EX2+.030),EY2-.02,-.02),(s*(EX2+.150),EY2+.045,-.130),.050,.013,(0,.5,1),.62,wt=armw)
    z0=fr(0,TC[1]);b.add(lambda p:both(core(ax(p))-.0190,ell(p,(0,TC[1]-.020,z0),(TR[0]*.68,TR[1]*.66,.10)),.008),(-.2,.17,.03),(.2,NK,.28),'Belly',.0062,None,.22)
    # scars, a necklace of teeth, a gold tooth and a harpoon stuck in the back
    for k in(-1,0,1):y=TC[1]-.045+k*.030;zz=lambda x:fr(abs(x),y)+.020;rod(b,'Dark',[V(-.085+k*.01,y-.010,zz(.08)),V(-.040+k*.01,y+.010,zz(.04)+.001)],[.0055,.0055],.0044)
    ring(b,'Rope',NK-.030,.036,.010,.3)
    for i in range(7):a=(i-3)*.27;s,c=np.sin(a),np.cos(a);y=NK-.050-.012*np.cos(a);zz=fr(abs(s)*.21,y)+.044;L=.060 if i!=3 else .095;fin(b,'Tooth' if i!=3 else 'Gold',(s*.21,y+.015,zz),(s*.215,y-L,zz+.012),.019 if i!=3 else .028,.012,(s,0,1),.75)
    A=V(-.055,.400,bk(.05,.40)+.03);d=V(-.42,.52,-.74);d/=np.linalg.norm(d);rod(b,'Wood',[A,A+d*.33],.014);b.ball(A+d*.075,(.020,)*3,'Rope');Q=[A+d*(.30-.02*i)+V(.020*np.cos(i*1.6),.020*np.sin(i*1.6),0) for i in range(5)];rod(b,'Rope',Q+[A+d*.17+V(.05,-.07,0),A+d*.13+V(.09,-.15,-.01)],.0085,.0050);rod(b,'Iron',[A-d*.02,A+d*.07],.017)
    cuffs(b,'Rope',1.42,.030,.009);cuffs(b,'Rope',1.42,.052,.009);return b
FIT=fits(('starter','Pearl Diver',0,1,pearl,dict(Suit='#2f7f9a',Trim='#f7c86a',Flippers='#2a4f9a',Rope='#d9c08a',Shell='#f7b8a8',Shell2='#fbe0d0',Pearl='#fbf7f2',Star='#f0603f',Soles='#1c356b')),
 ('diver','Deep Sea Diver',2,0,diver,dict(Suit='#c9b88a',Brass='#e0a83a',Copper='#b5663a',Leather='#5a3a28',Gloves='#7a4a30',Lead='#7a8590',Tank='#d6652f',Hose='#3f4650',Glass='#8fd8e8',Dial='#fbf7ea',Soles='#3a4048')),
 ('coral','Coral Mage',2,1,coralmage,dict(Robe='#1f7f8f',Trim='#f7c86a',Foam='#d8fbf4',Coral='#ff6f61',Coral2='#ff9ec0',Shell='#ffd8c0',Shell2='#f7a8b8',Pearl='#fdf8f4',Star='#ffb03a',Bubble='#bff0ff',Boots='#14505f',Soles='#0c323c')),
 ('king','Sea King',1,1,king,dict(Scales='#1f9f8f',Gold='#f0b83a',Gold2='#e0a02f',Fins='#4fd8c0',Shell='#fbe4d0',Pearl='#fdf8f4',Gem='#3f8ff0',Cape='#1a4f9a',Foam='#e4fbff',Soles='#0f5f58')),
 ('shark','Shark Suit',2,0,shark,dict(Suit='#4f7390',Belly='#eef4f7',Tooth='#ffffff',Dark='#2a4054',Rope='#d9b77a',Gold='#f0b83a',Wood='#9a6a3f',Iron='#8a96a2',Soles='#2a4054')))
if __name__=='__main__':publish(FIT,'sea')
