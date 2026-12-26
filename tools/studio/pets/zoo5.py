"""Critters: small, funny animals and walking food that players fight and eat. Sculpted about 1 high, then made smaller."""
from zoo4 import *
C,S_=np.cos,np.sin
def legs(p,x,y,r=.060,foot=(.085,.050,.115),col='Leg',z=0):
    p.bone('b','body',(x,y,z),True);p.c((x*.95,y+.04,z),(x,.07,z),r,r*.9,col,'b','legs',.02);p.e((x,.045,z+.035),foot,col,'b','legs',.03)
def arms(p,x,y,l=.20,r=.050,col='Leg',z=.05,fist=.075):
    p.bone('f','body',(x,y,z),True);p.t([(x-.03,y,z),(x+l*.6,y-.03,z+.05),(x+l*.8,y-.13,z+.14)],[r,r,r*.95],col,'f','arms',.02);p.e((x+l*.82,y-.16,z+.17),(fist,)*3,col,'f','arms',.03)
def face(p,o,w=.05,h=.065,x=.36,y=.12,mad='Brow',mw=.075,dy=-.22,curve=.25,bone='body',**k):
    p.eye(o,(x,y,.92),w,h,bone=bone,lid=mad,**k);smile(p,A(*o),mw,dy,curve,.009,bone=bone)
def root(p,y):p.bone('body','root',(0,y,0))
def leaves(p,o,n,L,w,col='Leaf',tilt=.55,bone='body',g='leaf',r0=.02,a0=0,th=.020):
    o=A(*o)
    for i in range(n):
        a=a0+i/n*2*np.pi;d=A(S_(a)*tilt,1,C(a)*tilt);d/=np.linalg.norm(d);_flat2(p,o+A(S_(a),0,C(a))*r0,o+A(S_(a),0,C(a))*r0+d*L,w,th,col,bone,g)
def _flat2(p,a,b,w,th,col,bone,g):
    a,b=A(*a),A(*b);d=b-a;l=np.linalg.norm(d);z=d/l;out=A(a[0]+b[0],0,a[2]+b[2]);out=out/np.linalg.norm(out) if np.linalg.norm(out)>1e-6 else A(0,0,1);x=np.cross(out,z);x/=np.linalg.norm(x)+1e-9;y=np.cross(z,x);R=np.c_[x,y,z];c=(a+b)/2;r=A(w,th,l*.54);m=np.full(3,max(r));p.add(lambda q:ell(q,c,r,R),c-m,c+m,col,bone,g,.006,False)
def ringp(n,y,f):return [(S_(i/n*2*np.pi),y,C(i/n*2*np.pi)) for i in range(n)]
# ---- Mushroom forest
def hopcap(p):
    p.scale=.50;root(p,.34);p.e((0,.40,0),(.27,.30,.26),'Stem');p.e((0,.36,.03),(.29,.20,.27),'Stem');p.e((0,.80,-.01),(.53,.27,.53),'Cap','body','cap',.01);p.e((0,.68,-.01),(.44,.09,.44),'Gill','body','cap',.004)
    for x,y,z,r in((0,1,.35,.10),(.55,.75,.55,.085),(.6,.8,-.4,.095),(0,.9,-.7,.085),(.95,.35,.05,.07),(.35,.45,.95,.055)):p.stud((0,.80,0),(x,y,z),(r,r,.022),'Dot','body',g='cap')
    face(p,(0,.44,0),.050,.066,.38,.05);p.stud((0,.42,0),(.62,-.16,.8),(.040,.026,.008),'Cheek','body');legs(p,.12,.15);arms(p,.24,.38,.18)
def truffle(p):
    q=quad(p,L=.28,W=.27,D=.25,leg=.17,lr=.070,ur=.09,foot=(.080,.050,.085),neck=(.06,.12),nr=.18,head=(.215,.20,.18),footc='Dark',col='Main');p.scale=.62;h=q.hc
    p.c(tuple(h+A(0,-.03,.12)),tuple(h+A(0,-.03,.24)),.105,.100,'Snout','head',k=.02);p.stud(h+A(0,-.03,.2),(.34,.08,1),(.022,.030,.010),'Dark','head');p.eye(h,(.62,.26,.78),.034,.042,lid='Dark');ear(p,h+A(.135,.165,.0),(.070,.085,.028),(35,0,-28));smile(p,h+A(0,-.10,.10),.07,-.30,.2,.008);R=np.random.RandomState(1)
    for i in range(26):a=R.rand()*3.14;z=R.uniform(-.95,.8);p.stud((0,q.y,z*q.L),(S_(a),C(a)+.35,R.uniform(-.2,.2)),(R.uniform(.022,.042),)*2+(.018,),'Dark','body')
    leaves(p,h+A(0,.18,-.02),3,.17,.055,'Leaf',.8,'head');P=[(0,q.y+.05,q.z0),(.05,q.y+.10,q.z0-.07),(-.03,q.y+.14,q.z0-.10),(.03,q.y+.18,q.z0-.13)];p.t(P,[.026,.022,.020,.012],'Main','tail',k=.02,m=False)
def hedgehog(p):
    p.scale=.52;root(p,.30);p.bone('head','body',(0,.34,.28));p.e((0,.36,-.06),(.36,.32,.42),'Main');p.e((0,.30,.28),(.23,.20,.20),'Face','head',k=.05);p.c((0,.27,.38),(0,.27,.56),.10,.045,'Face','head',k=.04);p.stud((0,.27,.5),(0,.2,1),(.045,.038,.035),'Nose','head',0);p.eye((0,.32,.30),(.55,.30,.72),.040,.050,lid='Main');smile(p,A(0,.25,.34),.06,-.34,.15,.008);ear(p,(.17,.50,.22),(.065,.065,.030),(0,20,-30),'Face','Inner');K=70
    for i in range(K):
        u=1-1.35*i/(K-1);a=i*2.39996;s=np.sqrt(1-u*u);d=A(C(a)*s,u,S_(a)*s)
        if d[2]>.55 or d[1]<-.12:continue
        o=A(0,.36,-.06)+d*A(.34,.30,.40);p.c(tuple(o),tuple(o+(d+A(0,.15,-.45))*.15),.040,.006,'Spike','body','spike',.004,False)
    for x,y,z,c_ in((.0,.76,-.05,'Berry'),(.20,.68,.05,'Berry2'),(-.18,.70,-.20,'Berry'),(.12,.68,-.34,'Berry2'),(-.24,.58,.08,'Berry')):p.e((x,y,z),(.066,.066,.066),c_,'body','berry',.004,None,False)
    legs(p,.17,.12,.052,(.066,.042,.088),'Face',.14);p.bone('f','body',(.18,.12,-.24),True);p.e((.18,.05,-.22),(.066,.046,.088),'Face','f','legs',.02)
# ---- Greek and Roman
def goat(p):
    q=quad(p,L=.29,W=.20,D=.21,leg=.28,lr=.050,ur=.08,foot=(.055,.050,.062),neck=(.20,.14),nr=.115,head=(.140,.150,.160),footc='Dark');p.scale=.68;h=q.hc;muzzle(p,q,.10,(.080,.074),.05,'Belly',nr=(.030,.022,.018));eyes(p,q,.72,.16,.70,.034,.042,lid='Dark');ear(p,h+A(.155,.05,-.03),(.032,.085,.022),(0,15,-75))
    p.t([tuple(h+A(.055,.12,-.02)),tuple(h+A(.085,.25,-.05)),tuple(h+A(.11,.32,-.15)),tuple(h+A(.13,.31,-.25))],[.042,.036,.026,.010],'Horn','head','hard',.01);tuft(p,h+A(0,-.12,.11),(0,-1,.1),.14,.040,'Belly','head');P=tailt(p,q,[(0,0,0),(0,.08,-.08),(0,.18,-.08)],[.05,.045,.02],n=4);p.t([tuple(h+A(.13,-.17,-.02)),tuple(h+A(.09,-.215,.09)),tuple(h+A(0,-.235,.13))],[.018,.018,.018],'Red','head','hard',.004);p.e(tuple(h+A(0,-.29,.15)),(.045,.052,.045),'Gold','head','hard',.004)
    for z,a,r in((.3,.5,.06),(-.2,.2,.07),(-.7,.8,.055),(.05,1.2,.05)):p.stud((0,q.y,z*q.L),(S_(a),C(a),0),(r,r,.008),'Cream','body')
def artichoke(p):
    p.scale=.52;root(p,.36);p.e((0,.46,0),(.27,.32,.27),'Leaf')
    for k,(y,r,n,L,w,t) in enumerate(((.30,.24,9,.30,.095,.10),(.42,.27,9,.30,.100,-.02),(.55,.25,8,.27,.092,-.18),(.68,.18,6,.23,.080,-.35))):
        for i in range(n):
            a=(i+.5*(k%2))/n*2*np.pi;c=C(a)
            if k<3 and c>.80:continue
            o=A(S_(a)*r,y-.10,c*r);d=A(S_(a)*(.35+t),1,c*(.35+t));d/=np.linalg.norm(d);_flat2(p,o,o+d*L,w,.030,'Leaf2' if k%2 else 'Leaf','body','leaf')
            p.e(tuple(o+d*L*1.0),(.020,.020,.020),'Tip','body','leaf',.02,None,False)
    p.e((0,.44,.12),(.19,.20,.17),'Face','body');face(p,(0,.46,.1),.044,.056,.42,.08,'Leaf',.070,-.24,-.18);legs(p,.12,.17,col='Stem')
def boar(p):
    q=quad(p,L=.36,W=.27,D=.28,leg=.24,lr=.064,ur=.11,foot=(.070,.055,.080),neck=(.04,.18),nr=.21,head=(.200,.200,.210),footc='Dark',chest=1.12,rump=.88);p.scale=.68;h=q.hc;p.c(tuple(h+A(0,-.04,.12)),tuple(h+A(0,-.05,.30)),.120,.092,'Main','head',k=.04);p.c(tuple(h+A(0,-.05,.30)),tuple(h+A(0,-.05,.335)),.092,.088,'Snout','head',k=.01);p.stud(h+A(0,-.05,.3),(.36,.08,1),(.020,.028,.010),'Dark','head');p.eye(h,(.66,.26,.70),.034,.040,lid='Dark',iris='Gold');ear(p,h+A(.13,.18,-.05),(.050,.080,.026),(-10,0,-26));p.t([tuple(h+A(.085,-.12,.22)),tuple(h+A(.145,-.10,.29)),tuple(h+A(.150,.02,.32))],[.028,.024,.008],'Tusk','head','hard',.01)
    for i in range(7):z=.42-i*.15;tuft(p,(0,q.top+.02-.02*abs(i-1),z*.9),(0,1,-.6),.13,.060,'Dark','body','mane',.02)
    for i in range(8):
        a=-1.35+i*.385;o=h+A(S_(a)*.19,.12+.075*C(a),-.03+.0*a);d=A(C(a)*.6,.55,.35) if a<0 else A(-C(a)*.6,.55,.35);_flat2(p,o,o+d/np.linalg.norm(d)*.12,.032,.014,'Laurel','head','leaf')
    P=tailt(p,q,[(0,0,.02),(0,-.05,-.08),(0,-.16,-.10)],[.03,.022,.018],n=4);p.e(tuple(P[-1]),(.030,.045,.030),'Dark','tip','mane',.01)
# ---- Chinese temple
def bao(p):
    p.scale=.50;root(p,.34);p.e((0,.40,0),(.42,.31,.40),'Bun');p.e((0,.62,0),(.16,.13,.16),'Bun',k=.12)
    for i in range(10):a=i/10*2*np.pi;p.t([(S_(a)*.30,.575,C(a)*.29),(S_(a+.35)*.18,.66,C(a+.35)*.17),(S_(a+.9)*.04,.755,C(a+.9)*.04)],[.030,.034,.020],'Bun','body','skin',.03,False,3)
    p.stud((0,.6,0),(0,1,0),(.045,.045,.02),'Red','body');face(p,(0,.40,0),.050,.064,.36,.10,'Brow',.08);p.stud((0,.38,0),(.56,-.12,.85),(.055,.036,.008),'Cheek','body');legs(p,.16,.14);arms(p,.36,.36,.14)
def radish(p):
    p.scale=.50;root(p,.40);p.e((0,.60,0),(.25,.25,.25),'White');p.c((0,.55,0),(0,.30,0),.235,.150,'White');p.paintf(lambda v:.68-v[:,1]+.02*S_(np.arctan2(v[:,0],v[:,2])*7),'Pink');leaves(p,(0,.80,0),6,.40,.085,'Leaf',.55,g='leaf',r0=.03);leaves(p,(0,.80,0),3,.44,.075,'Leaf2',.18,g='leaf',a0=.4)
    for y,a in((.47,1.5),(.40,-1.2),(.36,1.1)):p.stud((0,y,0),(S_(a),0,C(a)),(.07,.010,.006),'Line','body',m=False)
    face(p,(0,.56,0),.046,.060,.38,.05,'Brow',.065);legs(p,.09,.22,.048,col='White');arms(p,.20,.50,.18,.040,'White',fist=.055)
def duck(p):
    q=bird(p,dict(headc='Green',neck='Green'));p.scale=.60;h=q.hc;n=A(0,h[1]-.03,h[2]+.12);p.e(tuple(n+A(0,0,.10)),(.105,.034,.125),'Beak','head','hard',.02);p.e(tuple(n+A(0,-.045,.07)),(.085,.024,.09),'Beak2','head','hard',.01);p.stud(n+A(0,.0,.08),(.3,1,.1),(.012,.018,.006),'Eye','head',g='hard');p.eye(h,(.78,.20,.62),.036,.044,lid='Green');p.t([(.14,q.y+.17,.20),(.10,q.y+.17,.27),(0,q.y+.17,.30)],[.035,.035,.035],'White','body','ring',.02);wing(p,(q.f*.19,q.y+.10,.0),.42,('Wing','Blue','Main'));tailfeathers(p,q,.30,['Main','Wing','Main'],n=3,spread=.35,drop=-.35)
    for x,z,l,c in((0,.0,.17,'Fire'),(.04,-.05,.13,'Lava'),(0,-.10,.14,'Lava')):tuft(p,h+A(x,.12,z),(x*4,1,-.8),l,.042,c,'head','crest',.01)
# ---- Jungle
def pineapple(p):
    p.scale=.50;root(p,.38);p.e((0,.48,0),(.29,.36,.29),'Main');N=0
    for j in range(7):
        y=.20+j*.092;r=.29*np.sqrt(max(.05,1-((y-.48)/.36)**2))
        for i in range(12):
            a=(i+.5*(j%2))/12*2*np.pi;d=A(S_(a),(y-.48)*.9,C(a))
            if C(a)>.72 and .34<y<.66:continue
            p.stud((0,y,0),(S_(a),.12,C(a)),(.062,.050,.022),'Main2','body',.45,m=False);p.stud((0,y,0),(S_(a),.12,C(a)),(.016,.016,.030),'Tip','body',.1,m=False)
    p.e((0,.48,.12),(.21,.20,.185),'Face');face(p,(0,.48,.1),.046,.060,.42,.08,'Tip',.075,-.24,-.16);leaves(p,(0,.80,0),7,.32,.060,'Leaf',.75);leaves(p,(0,.82,0),5,.40,.055,'Leaf2',.30,a0=.3);legs(p,.13,.16,col='Leg');arms(p,.26,.42,.16)
def coconut(p):
    p.scale=.46;root(p,.42);p.e((0,.46,0),(.36,.36,.36),'Main');R=np.random.RandomState(7)
    for i in range(46):
        u=R.uniform(-.9,1);a=R.rand()*6.28;s=np.sqrt(1-u*u);d=A(C(a)*s,u,S_(a)*s)
        if d[2]>.62:continue
        o=A(0,.46,0)+d*.365;p.c(tuple(o),tuple(o+d*.02+A(R.uniform(-.06,.06),-.10,R.uniform(-.05,.05))),.024,.006,'Hair','body','hair',.01,False)
    p.eye((0,.46,0),(.40,.26,.86),.062,.070,iris='White',bone='body',lid='Hair');p.stud((0,.46,0),(0,-.12,1),(.055,.060,.012),'Eye','body')
    for i,(z,a) in enumerate(((.16,.45),(0,0),(-.16,-.45))):
        n=f'l{i+1}';p.bone(n,'body',(.28,.34,z),True);D=A(C(a),0,S_(a));o=A(.27,.34,z);p.t([tuple(o),tuple(o+D*.18+A(0,.08,0)),tuple(o+D*.30+A(0,-.12,0)),tuple(A(o[0],.02,o[2])+D*.34)],[.052,.046,.038,.016],'Leg',n,'legs',.01)
    p.bone('f','body',(.24,.34,.24),True);p.t([(.22,.32,.26),(.32,.28,.40)],[.05,.05],'Leg','f','claw',.02);p.e((.32,.29,.47),(.085,.075,.09),'Leg','f','claw',.03);p.t([(.36,.32,.52),(.34,.34,.62)],[.04,.012],'Leg','f','claw',.02);p.t([(.28,.29,.53),(.29,.31,.61)],[.032,.010],'Leg','f','claw',.02)
def banana(p):
    p.scale=.56;root(p,.14);N=22;P=[]
    for i in range(N):a=i/(N-1)*2*np.pi*1.35;r=.34-.10*i/(N-1);P.append((S_(a+2.4)*r,.11+.09*i/(N-1)*1.6,C(a+2.4)*r-.06))
    e=A(*P[-1]);P+= [tuple(e+A(.03,.14,.05)),(0,.52,.06),(0,.70,.12)];p.bone('head','body',(0,.45,.05));p.t(P[:N],[.03,.10,.125,.125,.12],'Main','body','skin',.02,False,2);p.t(P[N-1:],[.12,.115,.105],'Main','head',k=.05,m=False);h=A(0,.78,.18);p.e(tuple(h),(.155,.125,.185),'Main','head',k=.05);q=NS(hc=h,hr=A(.15,.12,.18));p.eye(h,(.72,.42,.52),.040,.050,lid='Tip');smile(p,h,.10,-.18,.14,.009);p.c(P[0],tuple(A(*P[0])+A(-.04,.03,.05)),.040,.030,'Tip','body','hard',.01,False);p.t([tuple(h+A(0,-.05,.17)),tuple(h+A(0,-.065,.27))],[.016,.014],'Red','head','hard',.004);p.c(tuple(h+A(0,-.065,.265)),tuple(h+A(.035,-.055,.32)),.013,.006,'Red','head','hard',.004)
    for i in range(5):a=i/5*2*np.pi+.6;_flat2(p,A(S_(a)*.08,.55,.07+C(a)*.08),A(S_(a)*.30,.40-.02*C(a),.07+C(a)*.30),.075,.022,'Peel','head','leaf')
# ---- Desert
def bug(p,W,Hh,L,y=.26,legc='Leg',zs=((.20,.5),(.0,0),(-.22,-.5)),x=.8):
    for i,(z,a) in enumerate(zs):
        n=f'l{i+1}';p.bone(n,'body',(W*x,y,z),True);D=A(C(a),0,S_(a));o=A(W*x*.95,y,z);p.t([tuple(o),tuple(o+D*.16+A(0,.08,0)),tuple(o+D*.27+A(0,-.07,0)),tuple(A(o[0],.02,o[2])+D*.32)],[.046,.042,.034,.014],legc,n,'legs',.01)
def beetle(p):
    p.scale=.50;root(p,.30);p.e((0,.34,-.10),(.36,.29,.42),'Shell');p.paintf(lambda v:np.maximum(abs(v[:,0])-.012,v[:,2]-.12),'Dark',only=['Shell']);p.paintf(lambda v:abs(v[:,2]-.13)-.018,'Gold',only=['Shell']);p.bone('head','body',(0,.32,.30));p.e((0,.32,.34),(.23,.19,.18),'Head','head','skin',.03);p.eye((0,.33,.34),(.62,.28,.72),.046,.056,lid='Gold');smile(p,A(0,.30,.34),.075,-.26,.16,.009);p.t([(0,.46,.40),(0,.60,.50),(0,.80,.46)],[.055,.045,.012],'Gold','head','hard',.02)
    for z,a in((-.05,.6),(-.30,.5),(-.18,1.05)):p.stud((0,.34,z),(S_(a),C(a),0),(.055,.055,.010),'Gold','body')
    bug(p,.36,.3,.4)
def lizard(p):
    q=quad(p,L=.34,W=.18,D=.155,leg=.14,lr=.050,ur=.07,foot=(.075,.036,.085),neck=(.08,.18),nr=.12,head=(.165,.120,.180),st=.98);p.scale=.62;h=q.hc;p.eye(h,(.72,.45,.45),.048,.056,iris='Gold',lid='Main2');smile(p,h,.15,-.16,.10,.009);p.paint((0,q.y-q.D*.8,.05),(q.W*.9,q.D*.6,q.L*1.6),'Belly',on=BD)
    P=tailt(p,q,[(0,-.03,.04),(0,-.09,-.20),(0,-.10,-.46),(0,.0,-.68)],[.105,.080,.050,.018]);bands(p,P,'Main2',.10,['Main'])
    for z in(.7,.25,-.2,-.65):p.paintf(lambda v,z=z:np.maximum(abs(v[:,2]-z*q.L)-.028,q.y+.02-v[:,1]),'Main2',only=['Main'],on=BD[:1])
    for i in range(7):a=-1.35+i*.45;o=h+A(S_(a)*.13,-.01+C(a)*.10,-.10);_flat2(p,o,o+A(S_(a)*.20,C(a)*.20+.02,-.07),.055,.016,'Frill' if i%2 else 'Frill2','head','leaf')
def cactus(p):
    p.scale=.52;root(p,.36);p.t([(0,.28,0),(0,.55,0),(0,.82,0)],[.21,.225,.19],'Main','body',m=False);p.paintf(lambda v:-(C(np.arctan2(v[:,0],v[:,2])*9)*.03-.021),'Main2',only=['Main'],on=BD[:1]);p.e((0,.60,.10),(.16,.15,.135),'Main');p.bone('f','body',(.20,.50,0),True);p.t([(.17,.48,0),(.36,.50,.01),(.38,.70,.02)],[.085,.085,.075],'Main','f',k=.04);face(p,(0,.60,.06),.044,.056,.42,.08,'Main2',.065,-.24,-.18);R=np.random.RandomState(2)
    for i in range(34):
        a=i*2.4;y=.24+i*.0195
        if C(a)>.6 and .42<y<.80:continue
        o=A(S_(a)*.215,y,C(a)*.215);p.c(tuple(o),tuple(o+A(S_(a),.1,C(a))*.075),.013,.003,'Spine','body','spike',.002,False)
    leaves(p,(.05,.98,0),6,.13,.050,'Flower',1.3,g='leaf');p.e((.05,1.0,0),(.038,.034,.038),'Gold','body','berry',.004,None,False);legs(p,.11,.14,.066,col='Main')
# ---- Viking
def turnip(p):
    p.scale=.56;root(p,.40);p.e((0,.50,0),(.38,.33,.37),'White');p.c((0,.34,0),(0,.16,0),.17,.05,'White',k=.10);p.paintf(lambda v:.56-v[:,1]+.018*S_(np.arctan2(v[:,0],v[:,2])*8),'Purple');leaves(p,(0,.79,0),5,.36,.080,'Leaf',.75);leaves(p,(0,.80,0),3,.42,.070,'Leaf2',.22,a0=.5);face(p,(0,.50,0),.052,.060,.38,.12,'Brow',.10,-.20,-.16,iris='Gold');p.c((.06,.37,.31),(.06,.43,.345),.022,.010,'Tooth','body','hard',.004);legs(p,.15,.22,.066,(.10,.055,.13),'White');arms(p,.34,.48,.24,.060,'White',fist=.115)
def grouse(p):
    q=bird(p,dict());p.scale=.58;h=q.hc;p.e((0,q.y-.02,.02),(.30,.29,.33),'Main','body',k=.1);p.c(tuple(h+A(0,-.02,.13)),tuple(h+A(0,-.05,.25)),.052,.010,'Beak','head','hard',.02);p.eye(h,(.74,.16,.68),.036,.044,lid='Red');R=np.random.RandomState(3)
    for i in range(20):a=R.uniform(.5,2.9);p.stud((0,q.y,0),(S_(a),R.uniform(.0,.9),C(a)),(.038,.026,.008),'Brown','body')
    wing(p,(q.f*.23,q.y+.10,.0),.40,('Main','Brown','Main'));tailfeathers(p,q,.32,['Main','Brown','Main','Brown','Main'],n=5,spread=.8,drop=-.55,w=.060)
def cod(p):
    p.scale=.60;root(p,.42);p.e((0,.56,.08),(.20,.25,.40),'Main');p.t([(0,.56,-.18),(0,.60,-.42),(0,.64,-.56)],[.17,.085,.055],'Main','body',k=.08);p.paintf(lambda v:v[:,1]-.50-.05*v[:,2],'Belly');p.bone('tail','body',(0,.62,-.50))
    for a in(.75,-.55):_flat2(p,A(0,.64,-.52),A(0,.64+.26*S_(a),-.52-.26*C(a)),.018,.075,'Fin','tail','fin')
    for z,l in((.12,.20),(-.10,.17),(-.28,.13)):_flat2(p,A(0,.74+.08*(z+.2),z),A(0,.76+l+.0,z-.14),.016,.085,'Fin','body','fin')
    p.eye((0,.60,.22),(.86,.30,.42),.056,.062,iris='White',bone='body');smile(p,A(0,.53,.30),.11,-.10,-.22,.012,bone='body');p.bone('f','body',(.18,.48,.12),True);p.add_flat(A(.17,.48,.12),A(.38,.38,.02),.075,.020,'Fin','f','fin')
    for z,y,r in((-.05,.66,.030),(.02,.72,.024),(-.16,.68,.026),(-.28,.64,.022)):p.stud((0,y,z),(1,.2,0),(r,r,.006),'Spot','body')
    legs(p,.10,.34,.046,(.080,.036,.125),'Leg')
# ---- Pirate cove
def shrimp(p):
    p.scale=.58;root(p,.36);P=[(0,.74,.16),(0,.62,-.02),(0,.40,-.08),(0,.20,.02),(0,.12,.20)];p.t(P,[.185,.195,.165,.115,.060],'Main','body',m=False)
    for y,z in((.60,-.0),(.48,-.0),(.36,-.0),(.25,.0)):p.paintf(lambda v,y=y:abs(v[:,1]-y-v[:,2]*.35)-.017,'Main2',only=['Main'])
    for x in(-.8,0,.8):_flat2(p,A(0,.12,.20),A(x*.18,.07,.40),.060,.018,'Main2','body','fin')
    h=A(0,.78,.20);p.t([tuple(h+A(0,.10,.08)),tuple(h+A(0,.15,.34)),tuple(h+A(0,.22,.62))],[.055,.032,.006],'Blade','body','hard',.02);p.eye(h,(.72,.22,.62),.052,.062,bone='body',lid='Main2');smile(p,h,.09,-.26,.16,.009,bone='body');p.t([tuple(h+A(.07,.02,.16)),tuple(h+A(.22,.22,.24)),tuple(h+A(.30,.10,-.05)),tuple(h+A(.32,-.12,-.20))],[.012,.010,.008,.005],'Main2','body','wh',.002);p.gh['wh']=.009;arms(p,.13,.56,.18,.034,'Main2',.12,.05);legs(p,.10,.22,.040,(.060,.036,.08),'Main2',.02)
def gull(p):
    q=bird(p,dict());p.scale=.60;h=q.hc;p.t([tuple(h+A(0,-.02,.10)),tuple(h+A(0,-.02,.24)),tuple(h+A(0,-.07,.30))],[.060,.046,.012],'Beak','head','hard',.02);p.eye(h,(.74,.18,.66),.038,.046,iris='Gold',lid='Grey');wing(p,(q.f*.19,q.y+.12,.0),.58,('Grey','Main','Dark'));tailfeathers(p,q,.28,['Main','Grey','Main'],n=3,spread=.3)
    p.add(lambda v:np.maximum(ell(v,h+A(0,.015,-.005),A(.182,.178,.182),None),(h[1]+.055)-v[...,1]+.25*v[...,2]*0),h-A(.2,.0,.2),h+A(.2,.21,.2),'Red','head','cloth',.004,False);p.e(tuple(h+A(.09,.06,-.17)),(.05,.045,.05),'Red','head','cloth',.02,None,False);_flat2(p,h+A(.10,.05,-.18),h+A(.18,-.10,-.26),.04,.014,'Red','head','cloth')
    for a in(0,1.3,2.6,3.9,5.2):p.stud(tuple(h),(S_(a)*.8,.62,C(a)*.8),(.024,.024,.008),'Main','head',m=False,g='cloth')
def clam(p):
    p.scale=.52;root(p,.20);p.bone('head','body',(0,.28,-.34));f=lambda c,r,sg:(lambda v:np.maximum(ell(v,c,r,None)+.010*C(np.arctan2(v[...,0],v[...,2]+.42)*16).astype(np.float32),sg*(v[...,1]-c[1])))
    c=A(0,.24,0);r=A(.46,.24,.42);p.add(f(c,r,1),c-r*1.05,A(.5,.26,.46),'Shell','body','shell',.01,False)
    p.e((0,.56,-.27),(.47,.40,.115),'Shell2','head','shell',.004,(-24,0,0));p.paintf(lambda v:np.where(v[:,1]>.27,C(np.arctan2(v[:,0],v[:,1]-.12)*13)*.03-.017,9),'Shell',g='shell',only=['Shell2'])
    p.e((0,.27,-.02),(.34,.12,.30),'Flesh','body','skin',.03);p.e((0,.36,.02),(.20,.14,.17),'Flesh','body','skin',.05);p.eye((0,.36,.02),(.50,.30,.80),.050,.062,bone='body');smile(p,A(0,.33,.05),.09,-.14,.18,.009);p.e((.24,.31,.12),(.075,.075,.075),'Pearl','body','pearl',.004,None,False)
# ---- Volcano forge
def chili(p):
    p.scale=.52;root(p,.40);p.t([(0,.76,-.02),(0,.52,.0),(0,.30,.03),(0,.14,.13),(0,.10,.24)],[.215,.225,.170,.085,.018],'Main','body',m=False);p.e((0,.92,-.03),(.17,.075,.17),'Leaf','body','hard',.03);p.t([(0,.94,-.03),(0,1.06,-.05),(.05,1.15,-.10)],[.045,.034,.030],'Leaf','body','hard',.02,m=False);face(p,(0,.64,.02),.048,.060,.40,.10,'Brow',.085,-.24,-.18,iris='Gold');legs(p,.12,.24,.050);arms(p,.20,.56,.20)
    for x,z,l,c in((.10,-.06,.24,'Lava'),(.15,.02,.18,'Fire'),(.05,-.13,.20,'Fire')):tuft(p,(x,.90,z),(x*2.4,1,-.3),l,.045,c,'body','fire',.01)
def lavacrab(p):
    p.scale=.56;root(p,.28);p.e((0,.33,0),(.42,.21,.33),'Lava');R=np.random.RandomState(5);H=[(0,1,.1),(.55,.8,.3),(.55,.8,-.4),(0,.9,-.75),(0,.75,.85),(.95,.4,0),(.9,.3,.6),(.9,.3,-.6)]
    for x,y,z in H:
        d=A(x,y,z)/np.linalg.norm(A(x,y,z));o=A(0,.33,0)+d*A(.40,.20,.31);p.e(tuple(o),(.155,.085,.125),'Rock','body','plate',.004,(np.degrees(np.arctan2(d[2]*1.4,d[1]+.4)),0,-np.degrees(np.arctan2(d[0]*1.4,d[1]+.5))))
    p.bone('head','body',(0,.3,.3));eyestalk(p,.12,.40,.20,.24,.066);smile(p,A(0,.31,.1),.11,-.12,.18,.010);bug(p,.42,.2,.3,.26,'Rock',((.12,.4),(-.03,0),(-.18,-.45)),.86);p.bone('f','body',(.32,.30,.22),True);p.t([(.31,.30,.20),(.48,.33,.30)],[.055,.055],'Rock','f','claw',.02);p.e((.50,.36,.42),(.115,.105,.125),'Rock','f','claw',.03);p.t([(.57,.40,.48),(.55,.44,.62),(.47,.45,.68)],[.055,.044,.012],'Rock','f','claw',.03);p.t([(.44,.37,.52),(.42,.40,.62)],[.040,.012],'Lava','f','claw',.02)
def chicken(p):
    q=bird(p,dict(chest='Ash'));p.scale=.58;h=q.hc;p.e((0,q.y-.02,.02),(.29,.29,.32),'Main','body',k=.1);p.c(tuple(h+A(0,-.01,.13)),tuple(h+A(0,-.04,.27)),.056,.010,'Beak','head','hard',.02);p.e(tuple(h+A(0,-.135,.15)),(.036,.060,.034),'Lava','head','hard',.01);p.eye(h,(.74,.18,.66),.038,.046,iris='Gold',lid='Lava')
    for z,l,c in((.06,.15,'Lava'),(-.02,.20,'Fire'),(-.10,.16,'Lava')):tuft(p,h+A(0,.12,z),(0,1,-.4),l,.055,c,'head','crest',.01)
    wing(p,(q.f*.22,q.y+.09,.0),.40,('Main','Lava','Fire'));tailfeathers(p,q,.38,['Lava','Main','Fire','Main','Lava'],n=5,spread=.45,drop=-.95,w=.052)
# ---- Sky islands
def moth(p):
    p.scale=.60;Y=.52;root(p,Y);p.bone('head','body',(0,Y,.2));p.e((0,Y,-.10),(.13,.125,.27),'Body');p.e((0,Y+.02,.12),(.175,.165,.16),'Fluff','body',k=.03);p.e((0,Y+.05,.29),(.145,.135,.125),'Body','head',k=.03);p.eye((0,Y+.05,.29),(.66,.16,.72),.056,.068);smile(p,A(0,Y+.03,.29),.06,-.28,.2,.008);p.t([(.05,Y+.16,.32),(.11,Y+.30,.38),(.20,Y+.36,.44)],[.016,.022,.008],'Gold','head','hard',.004)
    for z in(-.12,-.24):p.paintf(lambda v,z=z:abs(v[:,2]-z)-.022,'Gold',only=['Body'],on=BD[:1])
    p.bone('w','body',(.12,Y+.05,.08),True);p.bone('w2','w',(.34,Y+.12,.0),True)
    for a,b,w,c_,bn in((A(.10,Y+.06,.10),A(.68,Y+.24,.16),.20,'Wing','w'),(A(.10,Y+.05,-.02),A(.50,Y+.14,-.30),.16,'Wing2','w')):p.add_flat(a,b,w,.026,c_,bn,'wing')
    for x,y,z,r in((.46,.20,.12,.075),(.60,.235,.15,.045),(.36,.115,-.19,.060)):p.stud((x,Y+y-.02,z),(0,1,0),(r,r,.012),'Gold','w',g='wing');p.stud((x,Y+y-.02,z),(0,1,0),(r*.5,r*.5,.016),'Eye','w',.1,g='wing')
def puff(p):
    p.scale=.50;root(p,.36)
    for x,y,z,r in((0,.46,0,.30),(.24,.42,.0,.20),(.14,.64,-.02,.20),(-.12,.66,.0,.17),(0,.40,-.20,.22),(.17,.34,.13,.17),(.0,.72,-.06,.16)):p.e((x,y,z),(r,r*.92,r),'Main','body','skin',.05)
    p.e((0,.48,.12),(.23,.20,.19),'Main');face(p,(0,.48,.1),.048,.062,.40,.08,'Brow',.075);p.stud((0,.46,.1),(.66,-.14,.75),(.045,.030,.008),'Cheek','body');legs(p,.13,.18);arms(p,.32,.40,.14)
def chick(p):
    p.scale=.52;root(p,.46);p.e((0,.52,0),(.44,.41,.42),'Main');p.e((0,.42,.10),(.34,.28,.33),'Belly',k=.01);p.c((0,.52,.36),(0,.50,.54),.060,.010,'Beak','body','hard',.02);p.eye((0,.54,0),(.42,.18,.88),.048,.060,bone='body',lid='Brow');p.stud((0,.5,0),(.62,-.02,.80),(.045,.030,.008),'Cheek','body');[tuft(p,(x,.90,-.02),(x*5,1,-.3),.15,.036,'Main','body') for x in(0,.05)];p.bone('w','body',(.40,.56,0),True);p.bone('w2','w',(.5,.56,0),True)
    for k,(y,l) in enumerate(((.60,.26),(.52,.23),(.45,.18))):p.add_flat(A(.39,y,.02),A(.39+l,y-.02,-.08),.060,.022,'Wing','w','wing')
    legs(p,.13,.14,.030,(.075,.026,.095),'Beak')
# ---- Undersea
def squid(p):
    p.scale=.56;Y=.62;root(p,Y);p.e((0,Y,0),(.27,.23,.25),'Main');p.t([(0,Y+.05,-.02),(0,Y+.30,-.08),(0,Y+.54,-.12)],[.235,.185,.035],'Main','body',k=.06,m=False);p.bone('f','body',(.10,Y+.36,-.1),True);p.add_flat(A(.08,Y+.34,-.09),A(.34,Y+.44,-.14),.105,.024,'Main2','f','fin');p.eye((0,Y,0),(.56,.08,.80),.072,.082,iris='White',bone='body',lid='Main2');smile(p,A(0,Y-.02,0),.06,-.30,.2,.009,bone='body')
    for k in range(3):
        n=f's{k+1}';p.bone(n,'body',(0,Y-.14,0))
    for i in range(8):
        a=(i+.5)/8*2*np.pi
        if S_(a)<0:continue
        o=A(S_(a)*.15,Y-.14,C(a)*.14);d=A(S_(a),0,C(a));p.t([tuple(o),tuple(o+d*.12+A(0,-.17,0)),tuple(o+d*.16+A(0,-.32,0)),tuple(o+d*.30+A(0,-.38,0)),tuple(o+d*.36+A(0,-.30,0))],[.060,.050,.040,.032,.018],'Main2',f's{i%3+1}','arms',.02)
    for x,y,z in((.5,.5,.5),(.7,.6,-.2),(0,.7,.55),(.4,.8,-.6)):p.stud((0,Y+.18,-.05),(x,y,z),(.036,.036,.008),'Dot','body')
def lobster(p):
    p.scale=.60;root(p,.24);p.e((0,.27,.10),(.21,.17,.30),'Main');p.paintf(lambda v:abs(abs(v[:,0])-.10)-.012,'Main2',only=['Main'],on=BD[:1]);par='body'
    for i,(z,r) in enumerate(((-.17,.185),(-.31,.165),(-.44,.145),(-.55,.120))):
        n=f's{i+1}';p.bone(n,par,(0,.25,z+.08));par=n;p.e((0,.25-.012*i,z),(r,r*.80,.095),'Main' if i%2 else 'Main2',n,'skin',.01)
    for a in(-.75,-.25,.25,.75):_flat2(p,A(S_(a)*.05,.20,-.60),A(S_(a)*.27,.17,-.60-C(a)*.26),.075,.020,'Main','s4','fin')
    p.bone('head','body',(0,.3,.35));p.eye((0,.29,.22),(.44,.46,.70),.060,.072,lid='Main2');smile(p,A(0,.26,.24),.08,-.14,.18,.009);p.t([(.07,.34,.38),(.16,.52,.46),(.30,.60,.28),(.36,.58,.0)],[.014,.013,.010,.005],'Main2','head','wh',.002);p.gh['wh']=.009;bug(p,.21,.17,.3,.22,'Leg',((.16,.35),(.03,0),(-.10,-.35)),.85)
    p.bone('f','body',(.18,.27,.30),True);p.t([(.17,.27,.28),(.34,.30,.40),(.34,.32,.54)],[.050,.048,.048],'Main','f','claw',.02);p.e((.35,.34,.66),(.115,.085,.150),'Main','f','claw',.03);p.t([(.41,.35,.76),(.40,.35,.92),(.33,.35,.98)],[.058,.046,.012],'Main','f','claw',.03);p.t([(.29,.34,.78),(.28,.34,.90)],[.042,.012],'Main2','f','claw',.02)
    for x,y,z in((0,.45,.16),(.0,.44,.02)):p.c((x,y-.03,z),(x,y+.06,z-.03),.030,.006,'Gold','body','hard',.004,False)
def urchin(p):
    p.scale=.48;root(p,.40);p.e((0,.44,0),(.30,.28,.30),'Main');K=78
    for i in range(K):
        u=1-1.70*i/(K-1);a=i*2.39996;s=np.sqrt(1-u*u);d=A(C(a)*s,u,S_(a)*s)
        if d[2]>.70 and abs(d[1])<.55:continue
        o=A(0,.44,0)+d*A(.27,.25,.27);l=.20+.07*S_(i*1.7);p.c(tuple(o),tuple(o+d*l),.036,.006,'Spike','body','spike',.002,False);p.e(tuple(o+d*l),(.012,.012,.012),'Tip','body','spike',.012,None,False)
    p.e((0,.44,.10),(.20,.17,.22),'Main');face(p,(0,.44,.1),.054,.066,.42,.08,'Spike',.07);p.stud((0,.42,.1),(.66,-.18,.72),(.036,.024,.008),'Cheek','body');legs(p,.11,.18,.046,(.07,.038,.09),'Leg')
G=dict(Brow='#4a2f22',Leg='#8a5a3a')
PETS=[   # realm, id, name, how it fights, food, build, gait, colors
('mushroom','hopcap','Hopcap','Easy. Jumps on your head','Mushroom stew',hopcap,'bird',{**G,'Stem':'#f6e8cc','Cap':'#d8392b','Gill':'#f2c9a0','Dot':'#fff3de','Cheek':'#f0917e','Leg':'#a8744a'}),
('mushroom','hedgehog','Berry hedgehog','Medium. Rolls at you in a ball','Berry pie',hedgehog,'bird',{**G,'Main':'#7a5236','Face':'#e8c398','Spike':'#5a3a26','Nose':'#2a1a14','Inner':'#e0957e','Berry':'#c8263c','Berry2':'#4a3fb0'}),
('mushroom','truffle','Truffle hog','Tough. Charges with its snout down','Truffle roast',truffle,'walk',{**G,'Main':'#6a4c3c','Dark':'#33231c','Snout':'#d9928a','Inner':'#d9928a','Leaf':'#6f9a3a'}),
('greek','artichoke','Angry artichoke','Easy. Closes its leaves to block','Grilled artichoke',artichoke,'bird',{**G,'Leaf':'#6f9450','Leaf2':'#8fb068','Tip':'#8a4f8a','Face':'#cfdc9a','Stem':'#a8bf74'}),
('greek','goat','Cheese goat','Medium. Two quick headbutts','Fresh cheese',goat,'walk',{**G,'Main':'#f8f3e6','Belly':'#fffdf4','Cream':'#f2d68a','Horn':'#c9a878','Dark':'#5a4636','Inner':'#e8b0a0','Red':'#c8332e','Gold':'#f2bd3a','Nose':'#6a4a44'}),
('greek','boar','Laurel boar','Tough. Long charge, dodge at the last second','Roast boar',boar,'walk',{**G,'Main':'#84583a','Dark':'#3f2a1e','Snout':'#c98a78','Inner':'#c98a78','Tusk':'#fff3d9','Gold':'#ffc83d','Laurel':'#9dbb3f'}),
('china','bao','Bao bun','Easy. Bounces around, hard to catch','Steamed buns',bao,'bird',{**G,'Bun':'#fff6e4','Red':'#d8382c','Cheek':'#f5a08a','Leg':'#e8c9a0'}),
('china','radish','Radish runner','Medium. Runs away, then trips you','Radish soup',radish,'bird',{**G,'White':'#fbf7f0','Pink':'#e8508a','Leaf':'#4f9a3f','Leaf2':'#7fc058','Line':'#e0d2c4'}),
('china','duck','Fire duck','Tough. Quacks little flames','Crispy duck',duck,'bird',{**G,'Main':'#c98a4a','Green':'#1f7a56','White':'#ffffff','Wing':'#8a5a34','Blue':'#2f6fc0','Beak':'#ffb52e','Beak2':'#e08a1a','Leg':'#f0902a','Fire':'#ffd23a','Lava':'#ff6a1f'}),
('jungle','pineapple','Prickly pineapple','Easy. Spins with its spikes out','Pineapple skewers',pineapple,'bird',{**G,'Main':'#e8a42a','Main2':'#f5c04a','Tip':'#8a5a1f','Face':'#ffe08a','Leaf':'#3f8f45','Leaf2':'#6fb84f','Leg':'#b87a2a'}),
('jungle','coconut','Coconut crawler','Medium. Hides in its shell when hit','Coconut curry',coconut,'crab',{**G,'Main':'#8a5a36','Hair':'#5f3c22','White':'#fff6e4','Leg':'#e07a3a'}),
('jungle','banana','Banana snake','Tough. Strikes fast from its coil','Banana bread',banana,'snail',{**G,'Main':'#ffd640','Tip':'#6a4a22','Peel':'#fff0a8','Red':'#e0403a'}),
('desert','beetle','Crunchy beetle','Easy. Rolls onto its back when you win','Crunchy beetles. The scorpion loves them',beetle,'crab',{**G,'Shell':'#1f8fa0','Head':'#17606e','Dark':'#0f3f4a','Gold':'#f2b830','Leg':'#17505c'}),
('desert','lizard','Sand lizard','Medium. Dives into the sand and pops up','Lizard kebab',lizard,'low',{**G,'Main':'#e8b468','Main2':'#b8743a','Belly':'#fff0cc','Frill':'#e0583a','Frill2':'#ffb03a','Gold':'#ffd23a'}),
('desert','cactus','Cactus brawler','Tough. Hugs hurt. Hit it from far away','Cactus juice',cactus,'bird',{**G,'Main':'#5fa04a','Main2':'#3f7a38','Spine':'#fff3d0','Flower':'#f0508a','Gold':'#ffd23a'}),
('viking','cod','Walking cod','Easy. Slaps you with its tail','Dried cod',cod,'bird',{**G,'Main':'#7f9aa8','Belly':'#f2f0e0','Fin':'#5a7888','White':'#ffffff','Mouth':'#7a3038','Spot':'#5a7888','Leg':'#e8a04a'}),
('viking','grouse','Snow grouse','Medium. Kicks snow in your face','Roast grouse',grouse,'bird',{**G,'Main':'#fbfaf6','Brown':'#a87a52','Beak':'#4a4440','Red':'#d8382c','Leg':'#e8dccb'}),
('viking','turnip','Turnip troll','Tough. Big slow punches','Turnip stew',turnip,'bird',{**G,'White':'#f8f0e6','Purple':'#9a4a9c','Leaf':'#4f8f45','Leaf2':'#80b85a','Tooth':'#ffffff','Gold':'#ffd23a','Brow':'#5a2a5e'}),
('pirate','clam','Snappy clam','Easy. Snaps shut, hit it when it opens','Clam chowder',clam,'hop',{**G,'Shell':'#e8b89a','Shell2':'#f2cdb0','Flesh':'#f08a8a','Pearl':'#fffaf4'}),
('pirate','shrimp','Sword shrimp','Medium. Fences with its nose','Grilled shrimp',shrimp,'bird',{**G,'Main':'#ff8a5e','Main2':'#d8482f','Blade':'#f4f0ea'}),
('pirate','gull','Thieving gull','Tough. Steals a credit and flies off','Roast gull, and your credit back',gull,'bird',{**G,'Main':'#ffffff','Grey':'#9aa8b4','Dark':'#3a4048','Beak':'#ffb52e','Red':'#d8382c','Gold':'#ffd23a','Leg':'#f0902a'}),
('volcano','chili','Chili imp','Easy. Hot-headed, runs in circles','Spicy chili',chili,'bird',{**G,'Main':'#d8261f','Leaf':'#3f8f3f','Lava':'#ff6a1f','Fire':'#ffd23a','Gold':'#ffd23a','Brow':'#6a120f','Leg':'#8a1f1a'}),
('volcano','chicken','Smoke chicken','Medium. Lays eggs that go bang','Hot wings',chicken,'bird',{**G,'Main':'#4a4048','Ash':'#6a5a60','Lava':'#ff5a1f','Fire':'#ffc83a','Beak':'#f0a83a','Gold':'#ffd23a','Leg':'#d98a2a'}),
('volcano','lavacrab','Lava crab','Tough. Rock shell, hit the glowing cracks','Lava crab legs',lavacrab,'crab',{**G,'Lava':'#ff6a1f','Rock':'#453a40','Main':'#5a4a50','White':'#ffffff'}),
('sky','moth','Sky moth','Easy. Flutters out of reach','Sky moths. The manta loves them',moth,'float',{**G,'Body':'#8a78c8','Fluff':'#fffaf0','Wing':'#c4b0f0','Wing2':'#9ad0f8','Gold':'#ffd23a'}),
('sky','puff','Cloud puff','Medium. Splits into two small ones','Marshmallows',puff,'bird',{**G,'Main':'#fbfdff','Cheek':'#f8b0b8','Brow':'#7f93b8','Leg':'#a9bfe0'}),
('sky','chick','Balloon chick','Tough. Puffs up and drops on you','Fluffy omelet',chick,'bird',{**G,'Main':'#ffd84a','Belly':'#fff2b8','Beak':'#f59a2a','Wing':'#f5b92e','Cheek':'#f8957a','Brow':'#b87a1a'}),
('sea','urchin','Kelp urchin','Easy. Shoots a few spikes','Urchin rolls',urchin,'bird',{**G,'Main':'#6a3fa0','Spike':'#3f2470','Tip':'#c48af0','Cheek':'#f08ac0','Leg':'#8a5ac0'}),
('sea','squid','Squish squid','Medium. Squirts ink on your screen','Calamari',squid,'swim',{**G,'Main':'#f0708a','Main2':'#d04a70','White':'#fff8f0','Dot':'#ffd0d8'}),
('sea','lobster','Lobster knight','Tough. Blocks with one claw, hits with the other','Lobster feast',lobster,'crab',{**G,'Main':'#d8392b','Main2':'#a82420','Leg':'#b82e24','Gold':'#f2bd3a'}),
]
