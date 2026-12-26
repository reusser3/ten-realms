from kit import *
BD=('body','head')
def tailt(p,q,P,R,col='Main',n=5,k=.05,g='skin'):
    t=A(0,q.y+q.D*.35,q.z0+.06);l=p.m(1,.70);P=[tuple(t+A(*x)*l) for x in P];R=[r*p.m(1,.82) for r in R];m=max(2,len(P)//2+1);p.t(P[:m],R[:m],col,'tail',g,k,n=n);p.t(P[m-1:],R[m-1:],col,'tip',g,k,n=n);return [A(*x) for x in P]
def bands(p,P,cols,w,only,off=0):
    """Rings around a tail that runs through the points P"""
    Q=spline([tuple(x) for x in P],8)
    def f(v):
        d=np.linalg.norm(v[:,None]-Q[None],axis=2);i=d.argmin(1);i=np.clip(i,0,len(Q)-2);T=Q[i+1]-Q[i];L=np.linalg.norm(T,axis=1);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))][i]+((v-Q[i])*T).sum(1)/(L+1e-9);return np.sin((s+off)/w*np.pi)*.03
    p.paintf(f,cols,on=('tail','tip'),only=only)
def redpanda(p):
    q=quad(p,L=.44,W=.25,D=.25,leg=.30,lr=.088,ur=.13,foot=(.105,.066,.12),neck=(.19,.20),nr=.17,head=(.225,.185,.185),low='Dark',seat=-.05,baby=dict(head=1.08));h=q.hc
    muzzle(p,q,.075,(.085,.062),.055,'White',nr=(.036,.026,.02));eyes(p,q,.50,.10,.86,.036,.045);ear(p,h+A(.175,.165,-.02),(.072,.082,.036),(0,0,-32),'White','Dark')
    for x,y in((.118,-.045),(.075,.095)):p.paint((x,h[1]+y,h[2]+.17),(.062 if y<0 else .042,.055 if y<0 else .026,.10),'White',(0,0,-25 if y>0 else 20),only=['Main'])
    p.paint((.105,h[1]-.13,h[2]+.12),(.030,.10,.12),'Rust',(0,0,25),only=['Main']);p.paint((0,q.y-q.D*.9,0),(q.W*1.0,q.D*.75,q.L*1.35),'Dark',on=BD)
    P=tailt(p,q,[(0,0,0),(0,-.10,-.20),(0,-.12,-.44),(0,.02,-.66),(0,.16,-.74)],[.070,.115,.135,.120,.050]);bands(p,P,'Ring',.085,['Main'],.02)
def tiger(p):
    q=quad(p,L=.47,W=.24,D=.245,leg=.38,lr=.082,ur=.13,foot=(.105,.066,.12),neck=(.18,.21),nr=.16,head=(.200,.180,.175),chest=1.08,rump=.96,seat=-.05);h=q.hc
    muzzle(p,q,.085,(.105,.072),.055,'White',nr=(.036,.026,.02));eyes(p,q,.54,.14,.84,.040,.044,iris='Ice',lid='Stripe');ear(p,h+A(.140,.160,-.02),(.062,.062,.034),(0,0,-28))
    for z,w,l in((.75,.028,.9),(.38,.032,1),(.02,.034,1.05),(-.34,.034,1.05),(-.70,.030,1)):p.paintf(lambda v,z=z,w=w,l=l:abs(v[:,2]-z*q.L-.05*np.cos(v[:,0]*14))-w*np.clip((v[:,1]-(q.y-q.D*.45*l))/(q.D*1.2),-.4,1)*1.25,'Stripe',on=BD[:1],only=['Main'])
    for y,r in((.150,.05),(.105,.034)):p.paint((0,h[1]+y,h[2]+.12),(r,.013,.12),'Stripe',only=['Main'])
    for y in(-.02,-.075):p.paint((.195,h[1]+y,h[2]+.02),(.06,.013,.10),'Stripe',(0,0,-14),only=['Main'])
    P=tailt(p,q,[(0,0,0),(0,-.10,-.18),(0,-.05,-.36),(0,.14,-.44),(0,.32,-.40)],[.050,.048,.046,.046,.044]);bands(p,P,'Stripe',.075,['Main']);S=np.random.RandomState(2)
    for n,z in(('f',q.L*.72),('b',-q.L*.74)):
        for a in range(7):t=a/7*2*np.pi;p.e((q.X+np.cos(t)*.078,.075+.018*(a%2),z+.03+np.sin(t)*.105),(.058,.056,.060),'Cloud',n,'cloud',.03)
    e=P[-1]
    for d,r in(((0,.05,0),.085),((.055,.0,.0),.060),((0,.02,-.06),.062),((0,.10,.03),.060)):p.e(tuple(e+A(*d)*p.m(1,.8)),(r*p.m(1,.8),)*3,'Cloud','tip','cloud',.03)
    for i,(x,y,z) in enumerate(((.10,.30,.60),(.17,.10,.55),(0,.38,.50),(.10,.36,.30))):p.e((x*q.W*3.2,q.y+y*q.D*2.4-.05,z*q.L*1.4),(.070,.060,.070),'Cloud','body','cloud',.03)
def dragon(p):
    b=p.b;p.scale=.52 if b else 1;p.bone('body','root',(0,.46,.30));Z=p.m([(0,.50,.42),(0,.40,.10),(0,.47,-.26),(0,.38,-.60),(0,.46,-.92),(0,.62,-1.20)],[(0,.44,.32),(0,.38,.08),(0,.42,-.20),(0,.36,-.46),(0,.40,-.68),(0,.52,-.86)]);R=[.185,.195,.185,.150,.105,.050] if not b else [.19,.20,.18,.14,.10,.05]
    Q=spline(Z,6);par='body';r=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,6),R)
    for i in range(5):
        bn='body' if i==0 else f's{i}'
        if i:p.bone(bn,par,Z[i]);par=bn
        a,c=i*6,min(len(Q)-1,i*6+6);p.t([tuple(x) for x in Q[a:c+1:3]],[r[a],r[(a+c)//2],r[c]],'Main',bn,k=.05,m=False)
    hc=A(0,p.m(.98,.80),p.m(.66,.46));p.bone('head','body',(0,.62,.44));p.t([Z[0],(0,.66,p.m(.56,.40)),tuple(hc-A(0,.05,.06))],[.185,.155,.135],'Main','head',k=.08);f=p.m(1,1.08);p.e(tuple(hc),(.180*f,.160*f,.180*f),'Main','head');q=NS(hc=hc,hr=A(.18,.16,.18)*f)
    muzzle(p,q,p.m(.17,.13),(.110,.075),.045,'Belly',None);p.stud(q.m+A(0,0,.05),(.42,.55,.8),(.022,.018,.010),'Gold','head',.2);eyes(p,q,.62,.28,.72,.042,.052,lid='Gold')
    for i in range(4 if b else 1,4):pass
    p.paintf(lambda v:np.where(v[:,2]>Z[0][2]-.05,9,9),'Belly')
    def bel(v):
        z=v[:,2];yc=np.interp(-z,-np.array([q_[2] for q_ in Q]),[q_[1] for q_ in Q]);rr=np.interp(-z,-np.array([q_[2] for q_ in Q]),r);return np.maximum((v[:,1]-(yc-rr*.52)),abs(v[:,0])-.13)
    p.paintf(bel,'Belly',only=['Main'],on=('body','s1','s2','s3','s4'));p.paint((0,.66,p.m(.74,.56)),(.095,.22,.13),'Belly',only=['Main'])
    for i in range(3,len(Q)-1,2):
        t=Q[i];s=r[i];bn='body' if i<6 else f's{min(4,i//6)}';p.e((0,t[1]+s+.015,t[2]),(.030,.065*(s/.18)**.5,.055),'Mane',bn,'hair',.02,(-28,0,0))
    for x,y,z,l in((0,.13,-.08,.17),(.08,.10,-.10,.17),(.13,.0,-.12,.17),(.12,-.10,-.10,.15),(0,.05,-.16,.16),(.05,-.05,-.17,.15)):tuft(p,hc+A(x,y,z),(x*4,.45,-1),l*p.m(1,.7),.060,'Mane','head','hair',.03)
    h=p.m(1,.45);p.t([tuple(hc+A(.075,.12,-.03)),tuple(hc+A(.11,.12+.13*h,-.10*h-.02)),tuple(hc+A(.15,.12+.26*h,-.12*h-.02))],[.028,.022,.013],'Gold','head','hard',.01)
    if not b:p.t([tuple(hc+A(.108,.24,-.11)),tuple(hc+A(.065,.33,-.05))],[.019,.011],'Gold','head','hard',.01)
    m=q.m;p.t([tuple(m+A(.085,.01,.05)),tuple(m+A(.17,-.01,.12)),tuple(m+A(.24,.08,.10)),tuple(m+A(.29,.05,.02))],[.013,.012,.010,.006],'Gold','head','hard',.004)
    for n,z,y in(('f',.34,.40),('b',p.m(-.52,-.40),.34)):
        p.bone(n,'body' if n=='f' else 's2',(.13,y,z),True);p.t([(.12,y,z),(.21,y-.12,z+.02),(.20,.075,z-.01)],[.085,.066,.050],'Main',n,k=.05);p.e((.20,.05,z+.03),(.070,.045,.085),'Main',n,k=.03)
        for a in(-.5,0,.5):p.c((.20+np.sin(a)*.045,.035,z+.09),(.20+np.sin(a)*.085,.018,z+.155),.024,.010,'Gold',n,'hard',.006)
        tuft(p,(.235,y-.12,z-.03),(.4,.5,-1),.13,.045,'Mane',n,'hair')
    e=A(*Z[-1])
    for x,y in((0,.16),(.07,.09),(.09,0),(0,-.02)):tuft(p,e+A(x*.3,0,.02),(x,y,-.13),p.m(.24,.17),.060,'Mane','s4','hair',.02)
    p.seat=(p.m(.08,.04),0)
def panther(p):
    q=quad(p,L=.48,W=.215,D=.225,leg=.41,lr=.072,ur=.125,foot=(.090,.058,.110),neck=(.17,.23),nr=.145,head=(.182,.165,.175),chest=1.08,rump=.98,seat=-.04);h=q.hc
    muzzle(p,q,.090,(.090,.066),.052,'Belly',nr=(.034,.024,.02));eyes(p,q,.56,.16,.82,.040,.044,iris='Glow',lid='Belly');ear(p,h+A(.125,.150,-.02),(.058,.064,.032),(0,0,-24));R=np.random.RandomState(8)
    for z,a in((.72,.35),(.62,1.05),(.38,.10),(.30,.75),(.22,1.35),(-.02,.38),(-.10,1.0),(-.36,.12),(-.42,.72),(-.46,1.30),(-.70,.40),(-.78,.98)):
        s=p.m(1,.85);p.stud((0,q.y,z*q.L),(np.sin(a),np.cos(a),0),(.046*s,.046*s,.010),'Glow','body',.35);p.stud((0,q.y,z*q.L),(np.sin(a),np.cos(a),0),(.024*s,.024*s,.012),'Main','body',.05)
    for n,z in(('f',.72),('b',-.74)):
        for y in(.62,.40):p.stud((q.X,q.leg*y+.04,z*q.L),(1,0,.15),(.026,.030,.009),'Glow',n,.3)
    P=tailt(p,q,[(0,0,0),(0,-.12,-.18),(0,-.12,-.38),(0,.06,-.52),(0,.26,-.50)],[.048,.044,.042,.042,.036]);p.stud(P[-1],(0,.6,-1),(.034,.034,.012),'Glow','tip')
def gorilla(p):
    b=p.b;p.scale=.56 if b else 1;p.bone('body','root',(0,.50,-.18));f=p.m(1,.88);p.e((0,.66,.14),(.33*f,.27*f,.27*f),'Main');p.e((0,.52,-.18),(.26*f,.25*f,.29*f),'Main',k=.14);p.bone('head','body',(0,.84,.28));hc=A(0,p.m(.96,.92),p.m(.40,.34));g=p.m(1,1.14);p.e(tuple(hc),(.165*g,.175*g,.170*g),'Main','head',k=.08);p.e(tuple(hc+A(0,.085*g,-.06)),(.110*g,p.m(.115,.085),.135*g),'Main','head',k=.06)
    q=NS(hc=hc,hr=A(.165,.175,.17)*g);p.e(tuple(hc+A(0,-.005,.085*g)),(.125*g,.105*g,.095*g),'Face','head',k=.02);p.e(tuple(hc+A(0,-.085*g,.105*g)),(.130*g,.080*g,.105*g),'Face','head',k=.03);q.m=hc+A(0,-.075*g,.13*g);p.stud(q.m,(.30,.60,1),(.022,.017,.008),'Eye','head');smile(p,q.m-A(0,.02,0),.085,-.30,.22,.008)
    if not b:p.e(tuple(hc+A(.062*g,.072*g,.135*g)),(.062*g,.024*g*p.m(1,.55),.040*g*p.m(1,.6)),'Main','head',k=.02,rt=(0,0,8))
    eyes(p,q,.36,p.m(.13,.08),.92,.033,.040);ear(p,hc+A(.165*g,.01,.0),(.034,.045,.028),(0,20,0),'Face',None)
    p.bone('f','body',(.30*f,.74,.18),True);p.t([(.27*f,.76,.14),(.40*f,.60,.20),(.42*f,.34,.24),(.38*f,.12,.30)],[.155*f,.130*f,.125*f,.105*f],'Main','f',k=.07);p.e((.38*f,.065,.34),(.095,.066,.105),'Face','f',k=.03)
    for x in(-.045,0,.045):p.c((.38*f+x,.045,.42),(.38*f+x,.035,.455),.030,.027,'Face','f',k=.012)
    p.bone('b','body',(.19*f,.40,-.26),True);p.t([(.17*f,.42,-.26),(.27*f,.26,-.18),(.24*f,.09,-.22)],[.150*f,.120*f,.088*f],'Main','b',k=.06);p.e((.24*f,.052,-.15),(.080,.052,.130),'Face','b',k=.03)
    if not b:p.paint((0,.80,-.24),(.29,.30,.31),'Silver',on=('body',),only=['Main'])
    p.paint((0,.62,.40),(.19*f,.15*f,.13),'Face',on=('body',),only=['Main'])
    p.seat=(-.12,0)
def bird(p,o):
    """A big two legged bird. o holds its sizes"""
    b=p.b;p.scale=.54 if b else 1;f=p.m(1,.88);y=p.m(.60,.46);p.bone('body','root',(0,y,0));p.e((0,y,0),(.235*f,.27*f,.33*f),'Main',rt=(-22,0,0));p.e((0,y+.05,.12),(.215*f,.24*f,.20*f),o.get('chest','Main'),k=.08)
    hc=A(0,y+p.m(.42,.36),p.m(.25,.19));g=p.m(1,1.14);p.bone('head','body',(0,y+.20,.18));p.c((0,y+.14,.13),tuple(hc-A(0,.04,.02)),.185*f,.155*f,o.get('neck','Main'),'head',k=.08);p.e(tuple(hc),(.170*g,.165*g,.170*g),o.get('headc','Main'),'head')
    p.bone('b','body',(.115*f,y-.18,-.02),True);p.e((.115*f,y-.20*f,-.02),(.100*f,.12*f,.115*f),o.get('thigh','Main'),'b',k=.05);p.c((.12*f,y-.26*f,-.01),(.12*f,.05,.0),.036,.034,'Leg','b','hard',.02)
    for a in(-.55,0,.55):p.t([(.12*f,.042,.0),(.12*f+np.sin(a)*.10,.036,np.cos(a)*.11),(.12*f+np.sin(a)*.155,.022,np.cos(a)*.175)],[.036,.031,.016],'Leg','b','hard',.02)
    p.c((.12*f,.040,.0),(.12*f,.024,-.10),.032,.016,'Leg','b','hard',.02);p.seat=(p.m(-.10,-.06),0);p.bone('tail','body',(0,y-.02,-.26*f));p.bone('tip','tail',(0,y-.08,-.50*f));return NS(hc=hc,hr=A(.17,.165,.17)*g,y=y,f=f,g=g)
def tailfeathers(p,q,L,cols,w=.055,drop=.35,g='tailf',n=5,spread=.5,bone='tail'):
    for i in range(n):
        a=(i-(n-1)/2)/((n-1)/2)*spread if n>1 else 0;o=A(0,q.y-.02,-.24*q.f)
        if a<0:continue
        d=A(np.sin(a),-drop,-np.cos(a));d/=np.linalg.norm(d);l=L*p.m(1,.55)*(1-.28*abs(a)/max(spread,.01));p.add_flat(o+A(0,.012*(1-abs(a)*2),0),o+d*l,w,.020,cols[i%len(cols)],bone,g)
        if a==0:p.pr[-1].m=False
def toucan(p):
    q=bird(p,dict(headc='Main'));h=q.hc;g=q.g;p.paint((0,h[1]-.10,h[2]+.13),(.150*g,.20*g,.17),'Bib',only=['Main']);p.paint((0,h[1]-.27,h[2]+.09),(.16,.055,.22),'Red',only=['Main','Bib'])
    n=A(0,h[1]+.0,h[2]+.12*g);l=p.m(1,.62);P=[n,n+A(0,.045,.16)*l,n+A(0,.020,.34)*l,n+A(0,-.075,.46)*l];p.t([tuple(x) for x in P],[.098,.100,.076,.030],'Beak','head','hard',.02);t=n[2]+.30*l;p.paintf(lambda v:t-v[:,2],'Tip',g='hard',only=['Beak']);p.paintf(lambda v:np.maximum(abs(v[:,1]-(n[1]+.075*l-.18*np.maximum(0,v[:,2]-n[2]-.17*l)))-.020,v[:,2]-t+.02),'Beak2',g='hard',only=['Beak'])
    p.stud(h,(.80,.22,.62),(.064,.070,.014),'Ring','head',.3);eyes(p,q,.80,.22,.62,.034,.042);wing(p,(q.f*.19,q.y+.13,.03),p.m(.70,.32),('Main','Wing','Main'));tailfeathers(p,q,.42,['Main','Red','Main'],n=5,spread=.45)
def fox(p):
    q=quad(p,L=.42,W=.19,D=.20,leg=.42,lr=.056,ur=.105,foot=(.070,.050,.092),neck=(.22,.20),nr=.125,head=(.178,.155,.160),low='Main',footc='White',seat=-.04,baby=dict(head=1.16));h=q.hc
    muzzle(p,q,.135,(.068,.054),.050,'White',nr=(.030,.024,.02));eyes(p,q,.60,.10,.78,.036,.050);e=p.m(1,.92);ear(p,h+A(.185,.215*e,-.03),(.118*e,.235*e,.038),(-6,0,-34),k=.02);p.paint((.10,h[1]-.075,h[2]+.12),(.085,.062,.13),'White',only=['Main'])
    p.paint((0,q.y-q.D*.9,.05),(q.W*.72,q.D*.60,q.L*1.0),'White',on=BD);p.paint((0,q.y+.05,q.L*1.10),(q.W*.60,q.D*1.0,.17),'White',on=BD,only=['Main'])
    P=tailt(p,q,[(0,0,0),(0,-.06,-.18),(0,.0,-.42),(0,.18,-.60),(0,.38,-.62)],[.050,.105,.150,.125,.030]);z=P[3];p.paintf(lambda v:-(v[:,1]*.75-v[:,2]*.6-(z[1]*.75-z[2]*.6)),'White',on=('tail','tip'));p.e((0,q.y+q.D*.80,-.0),(.001,.001,.001),'Main')
def scorpion(p):
    b=p.b;p.scale=.56 if b else 1;f=p.m(1,.92);p.bone('body','root',(0,.34,0));p.e((0,.36,.10),(.31*f,.17*f,.29*f),'Main','body','skin',.03);
    for i,(z,w,h) in enumerate(((-.12,.285,.165),(-.28,.245,.150),(-.42,.195,.130))):p.e((0,.36,z*f),(w*f,h*f,.125*f),'Main' if i%2 else 'Plate','body','skin',.02)
    q=NS(hc=A(0,.38,.18),hr=A(.3*f,.17,.25));p.bone('head','body',(0,.38,.2));w=p.m(.048,.052);p.eye((0,.37,.12),(.42,.34,.85),w*1.2,w*1.5,bone='head');smile(p,A(0,.36,.14),.10,-.16,.20,.009);p.stud((0,.36,.14),(.72,-.06,.7),(.038,.024,.008),'Cheek','head');p.paint((0,.53,.12),(.14*f,.10,.12),'Gold',only=['Main'])
    par='body';T=p.m([(0,.40,-.48),(0,.50,-.72),(0,.76,-.86),(0,1.05,-.80),(0,1.25,-.60),(0,1.27,-.38)],[(0,.38,-.42),(0,.46,-.58),(0,.62,-.66),(0,.79,-.62),(0,.90,-.48),(0,.91,-.34)])
    for i,t in enumerate(T):
        bn=f's{i}' if i else 'body'
        if i:p.bone(bn,par,T[i-1]);par=bn
        r=p.m(.125,.105)-.009*i;p.e(t,(r,r,r*1.12),'Plate' if i%2 else 'Main',bn,'skin',.015)
        if i:p.c(T[i-1],t,r*.72,r*.72,'Main',bn,'skin',.02,False)
    e=A(*T[-1]);p.e(tuple(e+A(0,-.01,.10)),(.105*f,.100*f,.115*f),'Gold','s5','hard',.02);p.t([tuple(e+A(0,.0,.18)),tuple(e+A(0,-.03,.28)*p.m(1,.85)),tuple(e+A(0,-.15,.31)*p.m(1,.85))],[.055,.036,.008],'Sting','s5','hard',.02)
    for i,(z,a) in enumerate(((.18,.5),(.04,.1),(-.12,-.25),(-.28,-.6))):
        n=f'l{i+1}';p.bone(n,'body',(.24*f,.33,z),True);d=A(np.cos(a),0,np.sin(a));o=A(.22*f,.33,z*f);p.t([tuple(o),tuple(o+d*.19*f+A(0,.10,0)),tuple(o+d*.33*f+A(0,-.09,0)),tuple(A(o[0],0.025,o[2])+d*.38*f)],[.050,.044,.036,.016],'Leg',n,'legs',.01)
    p.bone('f','body',(.22*f,.36,.30),True);p.t([(.20*f,.35,.28),(.38*f,.38,.40),(.36*f,.37,.58)],[.060,.056,.055],'Leg','f','legs',.02);p.e((.34*f,.38,.68),(.125*f,.105*f,.135*f),'Main','f','claw',.03);p.t([(.41*f,.39,.74),(.40*f,.39,.89),(.29*f,.38,.96)],[.062,.048,.012],'Main','f','claw',.03);p.t([(.27*f,.38,.76),(.24*f,.38,.86),(.265*f,.38,.93)],[.046,.036,.010],'Gold','f','claw',.02);p.seat=(-.14,0);p.smax=.6
def camel(p):
    q=quad(p,L=.42,W=.215,D=.23,leg=.56,lr=.056,ur=.115,foot=(.088,.052,.105),neck=(.42,.34),nr=.095,head=(.128,.130,.165),seat=-.02,baby=dict(head=1.32,leg=.72,neck=.60),bs=.60);h=q.hc;H=p.m(.24,.14)
    p.e((0,q.y+q.D*.75,-.03),(.155*p.m(1,.8),H,.20*p.m(1,.8)),'Main','body',k=.14);p.t([(0,q.y,q.L*1.1),(0,q.y-.02+p.m(0,.03),q.L*1.35+.06),tuple(h-A(0,.18,.10))],[.12,.105,.090],'Main','head',k=.10);muzzle(p,q,.145,(.090,.074),.045,'Belly',None);p.stud(q.m,(.36,.42,1),(.013,.018,.007),'Eye','head');eyes(p,q,.84,.26,.60,.034,.044,lid='Fur');ear(p,h+A(.110,.105,-.085),(.032,.055,.024),(0,0,-52))
    for x,y,z in((0,.13,-.02),(.045,.125,-.04),(0,.12,-.09),(.05,.10,-.10)):p.e((x,h[1]+y,h[2]+z),(.050,.050,.052),'Fur','head','hair',.02)
    p.e((0,q.y+q.D*.75+H*.80,-.03),(.075,.060,.095),'Fur','body','hair',.03);P=tailt(p,q,[(0,0,0),(0,-.12,-.08),(0,-.28,-.10),(0,-.38,-.09)],[.030,.024,.022,.020]);p.e(tuple(P[-1]-A(0,.02,0)),(.040,.070,.040),'Fur','tip','hair',.02)
    y0=q.y+q.D*.75
    def cloth(v):return np.maximum(abs(v[:,2]+.03)-p.m(.23,.16),(q.y-q.D*.10)-v[:,1])
    p.paintf(cloth,'Rug',on=BD[:1]);p.paintf(lambda v:np.maximum(cloth(v),.030-(v[:,1]-(q.y-q.D*.10)) if 0 else -(.0+np.minimum(p.m(.23,.16)-abs(v[:,2]+.03)-.030,(v[:,1]-(q.y-q.D*.10))-.030))*-1),'Gold',only=['Rug'],on=BD[:1])
PETS=[
('china','redpanda','Red panda','A giant ball of fluff','Climbs anything',redpanda,'walk',dict(Main='#c9502a',Dark='#3a2320',White='#fff4e2',Rust='#a33c1e',Ring='#f0a868',Nose='#2a1816',Inner='#3a2320')),
('china','tiger','Cloud tiger','Walks on little clouds','Silent, leaves mist behind',tiger,'walk',dict(Main='#eaf2fb',White='#ffffff',Stripe='#3f5a86',Cloud='#ffffff',Ice='#58c4f0',Inner='#f0b8c0',Nose='#e88a9a')),
('china','dragon','River dragon','Long, wavy and lucky','Runs on water',dragon,'low',dict(Main='#1f9c86',Belly='#fbe6a8',Mane='#e8452c',Gold='#f2b632')),
('jungle','panther','Black panther','Its spots glow in the dark','Fastest at night',panther,'walk',dict(Main='#26242f',Belly='#454257',Glow='#4ff0c0',Inner='#5a4a6a',Nose='#0f0e14')),
('jungle','gorilla','Silverback gorilla','Strong, calm and loyal','Swings on vines',gorilla,'walk',dict(Main='#38363f',Face='#6d6570',Silver='#b9bfca')),
('jungle','toucan','Giant toucan','A beak like a rainbow','Flaps over gaps',toucan,'bird',dict(Main='#22242e',Bib='#fff2c4',Red='#e0402c',Beak='#ff9a1f',Beak2='#6fc24a',Tip='#d8322b',Ring='#3fb0e0',Wing='#2f6fb0',Leg='#5a7fa8')),
('desert','fox','Sand fox','Hears everything','Finds buried treasure',fox,'walk',dict(Main='#ecb871',White='#fff5e2',Inner='#f0a08a',Nose='#33211a')),
('desert','scorpion','Armored scorpion','Plates of blue and gold','Walks up cliffs',scorpion,'crab',dict(Main='#2c63a0',Plate='#3f86c4',Gold='#f0b530',Leg='#234b7c',Sting='#e0402c',Cheek='#f08a7a')),
('desert','camel','Racing camel','Born to run on dunes','Never slows down on sand',camel,'walk',dict(Main='#d9a05c',Belly='#f3d3a0',Fur='#8f5a2c',Rug='#c8332e',Gold='#f2bd3a',Inner='#e8a98a')),
]
