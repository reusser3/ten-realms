"""The monument in the style of each realm: base (the statue stands on it), stand (for a trophy), cup, light, story, gift.
Every base is flat at y=.635 and every stand at y=.305, so statues and trophies fit all of them."""
from zoo8 import *
from zoo5 import _flat2
D=np.radians;P2=2*np.pi
def E(p,c,r,col,g='a',k=.008,rt=None):p.e(c,r,col,'body',g,k,rt,False)
def K(p,a,b,ra,rb,col,g='a',k=.008):p.c(a,b,ra,rb,col,'body',g,k,False)
def T(p,P,R,col,g='a',k=.006,n=5):p.t(P,R if isinstance(R,list) else [R]*2,col,'body',g,k,False,n)
def X(p,c,r,col,g='x',k=.004,rt=None,e=.012):p.x(c,r,col,'body',g,k,rt,e,False)
def F(p,a,b,w,th,col,g='f'):_flat2(p,a,b,w,th,col,'body',g)
def Y(p,y,R,h,n,col,g='s',R2=None,x=0,z=0,e=.012,k=.004):prism(p,(x,y,z),R,h,n,col,'y',g,'body',k,e,R2)
def pol(a,r,y=0):return(S_(a)*r,y,C(a)*r)
def ring(p,y,R,r,col,g='ring',n=20,x=0,z=0,a0=0,a1=P2):p.t([(x+S_(a)*R,y,z+C(a)*R) for a in np.linspace(a0,a1,n)],[r]*2,col,'body',g,.004,False,2)
def ringz(p,c,R,r,col,g='ring',n=20):p.t([(c[0]+S_(a)*R,c[1]+C(a)*R,c[2]) for a in np.linspace(0,P2,n)],[r]*2,col,'body',g,.004,False,2)
def half(p,c,r,col,g='cap',up=True,cut=0):c,r=A(*c),A(*r);p.add(lambda v:np.maximum(ell(v,c,r,None),(c[1]+cut-v[...,1])*(1 if up else -1)).astype(np.float32),c-r,c+r,col,'body',g,.006,False)
def shell_(p,c,r,t,col,g='bowl'):
    """An open bowl"""
    c,r=A(*c),A(*r);p.add(lambda v:np.maximum(np.maximum(ell(v,c,r,None),-ell(v,c,r-t,None)),v[...,1]-c[1]).astype(np.float32),c-r,A(c[0]+r[0],c[1]+.01,c[2]+r[2]),col,'body',g,.006,False)
def flame(p,x,y,z,s=1,c1='Lava',c2='Fire'):
    for dx,dz,l,r in((0,0,.42,.10),(.08,.03,.27,.07),(-.075,.04,.31,.07),(0,-.08,.27,.07)):K(p,(x+dx*s,y,z+dz*s),(x+dx*1.6*s,y+l*s,z+dz*1.4*s),r*s,.010,c1,'fire',.03)
    for dx,dz,l in((.02,.075,.24),(-.05,.085,.15),(.07,.065,.14)):K(p,(x+dx*s,y,z+dz*s),(x+dx*1.2*s,y+l*s,z+dz*s),.052*s,.008,c2,'fire2',.02)
def marks(p,x,y,z,s=1,col='Mark',c2='Mark2'):
    """What a story stone tells: a fish, a house and two lines"""
    q=lambda a,b:(x+a*s,y+b*s,z)
    E(p,q(-.02,.17),(.070*s,.034*s,.014),col,'mk');[K(p,q(.035,.17),q(.095,.17+j*.040),.010*s,.017*s,col,'mk',.004) for j in(1,-1)];E(p,(x-.055*s,y+.178*s,z+.013),(.010*s,.010*s,.006),'White','mk2')
    E(p,q(0,.075),(.030*s,.030*s,.016),c2,'mk3')
    for a,b in(((-.08,-.05),(0,.022)),((0,.022),(.08,-.05)),((-.06,-.045),(-.06,-.115)),((.06,-.045),(.06,-.115)),((-.06,-.115),(.06,-.115))):K(p,q(*a),q(*b),.012*s,.012*s,col,'mk4')
    for b,w in((-.17,.09),(-.215,.06)):K(p,q(-.09,b),q(w,b),.010*s,.010*s,col,'mk5')
def bloom(p,x,y,z,r,col,cen='Gold',n=5,tilt=0,g='pet',th=.4):
    for i in range(n):a=i*P2/n;E(p,(x+S_(a)*r*.62,y+tilt*r,z+C(a)*r*.62),(r*.46,r*th*.46,r*.46),col,g+str(i%2),.003)
    E(p,(x,y+r*.18,z),(r*.30,r*.26,r*.30),cen,'cen')
# ---- Mushroom forest: a tree stump, toadstools and glowing caps
def mush(p,x,y,z,h,R,cap='Cap',dot=True,lean=0):
    K(p,(x,y,z),(x+lean,y+h,z),R*.30,R*.22,'Stem','st',.01);half(p,(x+lean,y+h-R*.10,z),(R,R*.72,R),cap,'cap');half(p,(x+lean,y+h-R*.08,z),(R*.9,R*.16,R*.9),'Stem','gill',False)
    if dot:
        for a,q in((.4,.55),(2.3,.6),(4.2,.5),(0,0)):E(p,(x+lean+S_(a)*R*q,y+h-R*.10+R*.72*np.sqrt(1-q*q),z+C(a)*R*q),(R*.17,R*.08,R*.17),'Dot','dot')
def mu_base(p):
    ro(p);Y(p,.30,.70,.30,0,'Bark','wood',.54,e=.03);p.gh['wood']=.018
    for i in range(9):a=i*P2/9+.2;K(p,pol(a,.52,.34),pol(a+.12,.86+.05*(i%2),.03),.13,.05,'Bark','wood',.10)
    Y(p,.612,.525,.023,0,'Cut','cut');[ring(p,.632,r,.007,'Ring2','rg%d'%i) for i,r in enumerate((.17,.32,.44))]
    for a,r,w in((.9,.60,.17),(2.6,.62,.15),(4.0,.60,.18),(5.6,.62,.14)):E(p,pol(a,r-.04,.50),(w,.09,w),'Moss','moss',.03)
    mush(p,.62,.02,.62,.26,.15);mush(p,.82,.02,.40,.16,.10,'Cap2');mush(p,-.80,.02,.44,.22,.13,'Cap2');mush(p,-.62,.33,.22,.10,.08);mush(p,.10,.02,.92,.12,.08)
def mu_stand(p):ro(p);K(p,(0,.0,0),(0,.22,0),.095,.075,'Stem','st');half(p,(0,.17,0),(.215,.150,.215),'Cap','cap');Y(p,.285,.150,.020,0,'Dot','top');[E(p,(S_(a)*.18,.235,C(a)*.18),(.036,.024,.036),'Stem','dot') for a in np.arange(6)*P2/6+.3]
def mu_cup(p):
    ro(p);Y(p,.325,.085,.022,0,'Gold2');K(p,(0,.34,0),(0,.42,0),.028,.028,'Gold');E(p,(0,.55,0),(.135,.155,.135),'Gold','nut');K(p,(0,.42,0),(0,.40,0),.05,.02,'Gold','nut',.05);half(p,(0,.60,0),(.170,.115,.170),'Gold2','cap');K(p,(0,.70,0),(.03,.79,0),.018,.014,'Gold2','tw');F(p,(.03,.75,0),(.17,.82,.02),.055,.014,'Leaf')
    for r,y in((.155,.635),(.12,.675)):ring(p,y,r,.010,'Gold','rg%d'%int(r*100))
def mu_light(p):
    ro(p);E(p,(0,.02,0),(.22,.07,.22),'Moss','moss')
    for x,z,h,R,l in((0,-.02,.90,.24,.05),(.17,.08,.56,.15,.07),(-.16,.09,.40,.13,-.06)):T(p,[(x,0,z),(x+l*1.6,h*.5,z),(x+l*.6,h,z)],[.052,.036,.030],'Stem','st');half(p,(x+l*.6,h-.03,z),(R,R*.85,R),'Glow','cap');half(p,(x+l*.6,h-.02,z),(R*.88,R*.18,R*.88),'Glow2','gill',False);[E(p,(x+l*.6+S_(a)*R*.55,h-.03+R*.72,z+C(a)*R*.55),(R*.14,R*.09,R*.14),'Glow2','dot') for a in(.3,2.2,4.4)]
def mu_story(p):
    ro(p);[K(p,(s*.17,.02,.10),(s*.17,.06,-.12),.07,.07,'Bark','log') for s in(1,-1)];prism(p,(0,.44,0),.345,.055,0,'Bark','z','wood');prism(p,(0,.44,.03),.295,.040,0,'Cut','z','cut');ringz(p,(0,.44,.068),.262,.007,'Ring2');marks(p,0,.47,.072,1.05);F(p,(.10,.74,.02),(.27,.90,.02),.075,.016,'Leaf');F(p,(.10,.74,.02),(-.05,.90,.02),.060,.016,'Leaf');mush(p,-.27,.02,.10,.13,.085)
def mu_gift(p):
    ro(p)
    for i in range(7):a=i*P2/7;mush(p,S_(a)*.15,0,C(a)*.15,.085+.03*(i%3),.055,('Cap','Cap2','Cap3')[i%3],False)
    [F(p,(0,.02,0),pol(a,.10,.13),.045,.012,'Leaf') for a in(0,2.1,4.2)]
# ---- Greek and Roman: marble, columns and laurel
def col(p,x,z,y0,y1,r,c='Mar',g='col'):Y(p,(y0+y1)/2,r,(y1-y0)/2,10,c,g,r*.86,x,z,.004);Y(p,y0+.012,r*1.35,.014,0,c,g+'b',None,x,z,.006);Y(p,y1-.012,r*1.35,.014,0,c,g+'b',None,x,z,.006)
def gr_base(p):
    ro(p);[Y(p,y,R,.040,0,c,'st%d'%i) for i,(y,R,c) in enumerate(((.04,.92,'Mar'),(.12,.80,'Mar2'),(.20,.69,'Mar')))];Y(p,.40,.36,.18,0,'Mar2','core');[col(p,S_(a)*.50,C(a)*.50,.24,.54,.058) for a in np.arange(9)*P2/9];Y(p,.565,.60,.028,0,'Mar','top');Y(p,.613,.54,.022,0,'Mar','top2');ring(p,.565,.605,.012,'Gold')
    [E(p,pol(a,.60,.565),(.03,.03,.03),'Gold','dot') for a in np.arange(9)*P2/9+P2/18]
def gr_stand(p):ro(p);Y(p,.022,.19,.022,4,'Mar');Y(p,.055,.155,.016,0,'Mar2');col(p,0,0,.065,.255,.115);[E(p,(s*.125,.245,z),(.040,.040,.028),'Gold','vol') for s in(1,-1) for z in(.09,-.09)];Y(p,.283,.18,.022,4,'Mar','top')
def gr_cup(p):
    ro(p);Y(p,.325,.080,.020,0,'Gold2');K(p,(0,.34,0),(0,.42,0),.030,.045,'Gold','am',.03);E(p,(0,.56,0),(.145,.165,.145),'Gold','am',.04);K(p,(0,.66,0),(0,.80,0),.060,.050,'Gold','am',.04);Y(p,.815,.080,.016,0,'Gold2','lip');ring(p,.56,.146,.012,'Blue');ring(p,.62,.136,.008,'White','rg2')
    for s in(1,-1):T(p,[(s*.05,.77,0),(s*.17,.80,0),(s*.19,.70,0),(s*.12,.63,0)],[.018,.018],'Gold2','hd%d'%s)
def gr_light(p):
    ro(p);Y(p,.02,.24,.02,3,'Mar',R2=.22)
    for i in range(3):a=i*P2/3;T(p,[pol(a,.22,.03),pol(a,.13,.30),pol(a,.10,.52),pol(a,.20,.72)],[.026,.020,.020,.024],'Brz','leg');E(p,pol(a,.225,.035),(.042,.032,.042),'Brz','leg')
    ring(p,.36,.115,.014,'Gold');shell_(p,(0,.74,0),(.235,.165,.235),.03,'Brz');ring(p,.74,.225,.018,'Gold','rim');flame(p,0,.70,0,.92)
def tri(p,y,w,h,z,t,c,g):p.add(lambda v:np.maximum(np.maximum((v[...,1]-y)*w+abs(v[...,0])*h-w*h,0)/np.hypot(w,h)+np.minimum((v[...,1]-y)*w+abs(v[...,0])*h-w*h,0)/np.hypot(w,h),np.maximum(y-v[...,1],abs(v[...,2]-z)-t)).astype(np.float32),A(-w,y-.01,z-t),A(w,y+h,z+t),c,'body',g,.004,False)
def gr_story(p):ro(p);X(p,(0,.035,0),(.30,.035,.13),'Mar2');X(p,(0,.40,0),(.215,.34,.050),'Mar','sl');[col(p,s*.215,.02,.07,.735,.040) for s in(1,-1)];X(p,(0,.755,0),(.285,.024,.085),'Mar2','ar');tri(p,.78,.285,.125,0,.070,'Mar','pd');E(p,(0,.825,.070),(.034,.034,.016),'Gold','dt');[E(p,(x,y,0),(.032,.036,.032),'Gold','ac') for x,y in((0,.925),(.275,.805),(-.275,.805))];marks(p,0,.46,.052,1.)
def gr_gift(p):
    ro(p);ring(p,.035,.155,.016,'Bark')
    for i in range(16):a=i*P2/16;F(p,pol(a,.150,.035),pol(a+.34,.150+(.075 if i%2 else -.05),.085),.034,.012,'Leaf' if i%2 else 'Leaf2')
    [E(p,pol(a,.16,.075),(.026,.030,.026),c,'ol') for a,c in((.3,'Olive'),(1.7,'Gold'),(2.9,'Olive'),(4.1,'Gold'),(5.3,'Olive'))];bloom(p,0,.06,0,.07,'White')
# ---- Chinese temple: red and gold steps, lanterns and a scroll
def ch_base(p):
    ro(p);[Y(p,y,R,h,4,c,'t%d'%i) for i,(y,R,h,c) in enumerate(((.045,.80,.045,'Stone'),(.115,.70,.030,'Gold'),(.24,.62,.105,'Red'),(.365,.70,.024,'Gold'),(.47,.50,.085,'Red'),(.585,.56,.020,'Gold'),(.615,.52,.020,'Jade')))]
    for sx in(1,-1):
        for sz in(1,-1):T(p,[(sx*.60,.375,sz*.60),(sx*.74,.385,sz*.74),(sx*.80,.47,sz*.80)],[.040,.030,.012],'Gold','horn',.01);K(p,(sx*.74,.09,sz*.74),(sx*.74,.22,sz*.74),.035,.035,'Red','post');E(p,(sx*.74,.27,sz*.74),(.052,.052,.052),'Gold','ball')
    for a in range(4):
        c,s=C(a*np.pi/2),S_(a*np.pi/2)
        for u in(-.40,-.20,0,.20,.40):E(p,(u*c+.62*s,.24,-u*s+.62*c),(.045,.045,.045),'Gold','std')
        for u in(-.25,0,.25):E(p,(u*c+.50*s,.47,-u*s+.50*c),(.055,.055,.035) if a%2==0 else (.035,.055,.055),'Jade','jd')
def ch_stand(p):
    ro(p);Y(p,.282,.185,.023,4,'Red','top');Y(p,.245,.160,.018,4,'Gold','ap')
    for sx in(1,-1):
        for sz in(1,-1):T(p,[(sx*.13,.25,sz*.13),(sx*.165,.15,sz*.165),(sx*.145,.06,sz*.145),(sx*.185,.02,sz*.185)],[.032,.026,.022,.030],'Red','leg')
    Y(p,.075,.13,.012,4,'Gold','sh')
def ch_cup(p):
    ro(p)
    for i in range(3):a=i*P2/3+np.pi/3;K(p,pol(a,.10,.32),pol(a,.095,.50),.026,.032,'Gold','dg',.02)
    p.add(lambda v:np.maximum(ell(v,A(0,.60,0),A(.165,.150,.165),None),v[...,1]-.665),A(-.17,.44,-.17),A(.17,.67,.17),'Gold','body','dg',.02,False);ring(p,.60,.163,.020,'Jade');Y(p,.672,.160,.016,0,'Gold2','lip')
    for s in(1,-1):T(p,[(s*.12,.67,0),(s*.13,.79,0),(s*.19,.79,0),(s*.17,.68,0)],[.018]*2,'Gold2','ear%d'%s,n=3)
    E(p,(0,.60,.165),(.036,.036,.020),'Red','gem');half(p,(0,.68,0),(.13,.07,.13),'Gold','lid');E(p,(0,.765,0),(.030,.034,.030),'Red','gem')
def ch_light(p):
    ro(p);Y(p,.03,.17,.03,8,'Stone');Y(p,.075,.10,.018,0,'Gold');T(p,[(-.03,.07,0),(-.05,.60,0),(-.02,1.08,0),(.14,1.16,0),(.22,1.08,0)],[.034,.030,.028,.022,.016],'Red','post');K(p,(.22,1.08,0),(.22,.98,0),.008,.008,'Gold','cord')
    x=.22;E(p,(x,.76,0),(.205,.185,.205),'Glow','lan');[p.t([(x+S_(a)*.200*S_(t),.76+C(t)*.186,C(a)*.200*S_(t)) for t in np.linspace(.35,2.8,7)],[.010]*2,'Red','body','rib%d'%i,.004,False,3) for i,a in enumerate(np.arange(8)*P2/8)]
    for y in(.935,.585):Y(p,y,.095,.022,0,'Gold','cp',None,x)
    K(p,(x,.56,0),(x,.40,0),.018,.030,'Red','tas');E(p,(x,.52,0),(.030,.030,.030),'Gold','kn')
def ch_story(p):
    ro(p)
    for s in(1,-1):K(p,(s*.29,0,0),(s*.29,.92,0),.032,.030,'Bam','bam');[Y(p,y,.040,.010,0,'Bam2','nd%d'%s,None,s*.29) for y in(.18,.42,.66)]
    K(p,(-.37,.90,0),(.37,.90,0),.028,.028,'Bam','bar');X(p,(0,.50,0),(.185,.30,.012),'Paper','pap');[K(p,(-.225,y,0),(.225,y,0),.030,.030,'Red','rol%d'%i) for i,y in enumerate((.80,.19))];[E(p,(s*.24,y,0),(.026,.036,.036),'Gold','kn') for s in(1,-1) for y in(.80,.19)];[K(p,(s*.12,.82,0),(0,.90,0),.007,.007,'Gold','cd') for s in(1,-1)];marks(p,0,.54,.014,1.);X(p,(.12,.27,.014),(.030,.030,.008),'Red','seal')
def ch_gift(p):
    ro(p);Y(p,.014,.20,.012,0,'Leaf','pad');Y(p,.014,.12,.010,0,'Leaf2','pad2',None,.20,.12)
    for n,r,h,l,c in((8,.055,.05,.135,'Pink'),(7,.040,.065,.115,'Pink2')):
        for i in range(n):a=i*P2/n+n*.1;F(p,pol(a,.03,.04),pol(a,r+.075,h+l*.75),.050,.016,c,'pt%d%d'%(n,i%2))
    E(p,(0,.085,0),(.038,.034,.038),'Gold','cen')
# ---- Jungle: a mossy step temple, carved wood and vines
def face(p,y,z,s=1,c='Wood2',e='Eye2',m='Red'):
    for q in(1,-1):E(p,(q*.065*s,y+.045*s,z),(.042*s,.040*s,.020),'White','ey');E(p,(q*.060*s,y+.045*s,z+.014),(.020*s,.022*s,.014),e,'pu');K(p,(q*.025*s,y+.090*s,z+.004),(q*.11*s,y+.115*s,z-.006),.016*s,.013*s,c,'br')
    K(p,(0,y+.045*s,z+.004),(0,y-.010*s,z+.022),.018*s,.030*s,c,'ns');X(p,(0,y-.070*s,z+.002),(.085*s,.026*s,.014),m,'mo');[X(p,(q*.034*s,y-.066*s,z+.014),(.014*s,.018*s,.008),'White','th',e=.004) for q in(-1.6,-.5,.5,1.6)]
def ju_base(p):
    ro(p);[Y(p,y,R,.092,4,c,'t%d'%i,R-.03) for i,(y,R,c) in enumerate(((.092,.84,'Stone'),(.277,.68,'Stone2'),(.462,.54,'Stone')))];Y(p,.595,.47,.040,4,'Stone2','top')
    [X(p,(0,.05+i*.085,.90-i*.075),(.20,.052,.09),'Stone3','step') for i in range(6)];[X(p,(s*.25,.22+.02,.74),(.045,.24,.16),'Stone2','rail',rt=(-40,0,0)) for s in(1,-1)]
    for P in(((-.48,.63,-.2),(-.56,.45,-.1),(-.72,.36,.05),(-.80,.16,.0),(-.92,.03,.12)),((.46,.63,.30),(.58,.44,.34),(.72,.30,.44),(.88,.05,.60)),((.30,.63,-.47),(.36,.40,-.6),(.2,.2,-.78))):T(p,P,[.026,.022,.018],'Leaf','vine%d'%int(P[0][0]*100));[F(p,q,(q[0]*1.08+d,q[1]+.10,q[2]+.09),.055,.012,'Leaf2','lf') for q,d in zip(P,(.03,-.05,.04,-.03,.05))]
    for x,y,z,r in((-.74,.18,.70,.14),(.72,.37,-.40,.12),(-.52,.37,.55,.11)):E(p,(x,y,z),(r,.030,r),'Leaf','moss')
    bloom(p,.70,.40,.52,.10,'Red');bloom(p,-.80,.22,.52,.09,'Pink')
def ju_stand(p):ro(p);Y(p,.125,.150,.125,0,'Wood','lg',.140);Y(p,.030,.165,.026,0,'Wood2','bd');face(p,.155,.143,.92);Y(p,.277,.185,.028,0,'Wood2','top');[F(p,pol(a,.13,.262),pol(a,.215,.215),.040,.012,'Leaf') for a in np.arange(7)*P2/7+.45]
def ju_cup(p):
    ro(p);Y(p,.325,.090,.020,0,'Gold2');K(p,(0,.33,0),(0,.42,0),.035,.035,'Gold');E(p,(0,.575,0),(.150,.185,.075),'Gold','msk');[E(p,(s*.060,.615,.066),(.036,.026,.020),'Eye2','ey') for s in(1,-1)];K(p,(0,.61,.075),(0,.545,.092),.018,.030,'Gold2','ns');E(p,(0,.475,.060),(.065,.030,.020),'Eye2','ey');[E(p,(s*.155,.57,0),(.030,.045,.020),'Jade','er') for s in(1,-1)]
    for i,a in enumerate(np.linspace(-1.05,1.05,7)):F(p,(S_(a)*.09,.70,0),(S_(a)*.25,.72+C(a)*.20,0),.045,.014,('Red','Jade','Gold2')[i%3],'fe%d'%(i%2))
def ju_light(p):
    ro(p)
    for i in range(3):a=i*P2/3;K(p,pol(a,.13,.0),pol(a+.5,.035,.80),.036,.034,'Bam','bam%d'%i);[E(p,tuple(A(*pol(a,.13,0))*(1-t)+A(*pol(a+.5,.035,.80))*t),(.043,.014,.043),'Bam2','nd') for t in(.25,.5,.75)]
    ring(p,.36,.085,.018,'Rope');ring(p,.40,.080,.018,'Rope','rg2');K(p,(0,.72,0),(0,.86,0),.055,.105,'Wood2','hd');ring(p,.86,.105,.016,'Rope','rg3');flame(p,0,.84,0,.85)
def ju_story(p):
    ro(p);Y(p,.03,.22,.03,0,'Stone2');Y(p,.25,.155,.19,0,'Wood','lo',.150);Y(p,.60,.145,.155,0,'Wood3','hi',.140);[ring(p,y,.158,.018,c,'rg%d'%i) for i,(y,c) in enumerate(((.06,'Jade'),(.44,'Red'),(.755,'Jade')))];marks(p,0,.275,.158,.82);face(p,.60,.142,1.05,'Wood2');[F(p,(s*.12,.60,-.02),(s*.40,.76,-.02),.10,.022,c,'wg%d'%s) for s,c in((1,'Red'),(-1,'Red'))];[F(p,(s*.12,.54,-.01),(s*.36,.60,-.01),.075,.020,'Gold','wg2%d'%s) for s in(1,-1)]
    for i,a in enumerate((-.8,-.4,0,.4,.8)):F(p,(S_(a)*.08,.77,0),(S_(a)*.20,.80+C(a)*.20,0),.050,.014,('Leaf','Gold','Red','Gold','Leaf')[i])
def ju_gift(p):
    ro(p);[F(p,(0,.02,0),pol(a,.24,.07+.04*(i%2)),.070,.012,'Leaf' if i%2 else 'Leaf2','lf%d'%(i%2)) for i,a in enumerate(np.arange(7)*P2/7)];bloom(p,.07,.10,.06,.11,'Red','Gold',5,.1);bloom(p,-.09,.08,.03,.095,'Pink','Gold',5,.1);bloom(p,.01,.08,-.10,.09,'Gold','Red',5,.1)
# ---- Desert: sandstone, gold and the sun
def de_base(p):
    ro(p);Y(p,.03,.90,.03,4,'Sand3');Y(p,.32,.82,.26,4,'Sand','pyr',.52,e=.006);Y(p,.607,.50,.028,4,'Gold','top');[Y(p,y,R,.014,4,'Gold' if i==1 else 'Sand2','bd%d'%i,None,e=.004) for i,(y,R) in enumerate(((.17,.758),(.32,.685),(.46,.615)))]
    [X(p,(0,.045+i*.075,.89-i*.052),(.17,.045,.07),'Sand2','step') for i in range(7)]
    for s in(1,-1):X(p,(s*.30,.09,.90),(.075,.09,.14),'Sand2','lion');E(p,(s*.30,.24,.90),(.078,.085,.075),'Sand','lh');X(p,(s*.30,.235,.875),(.105,.090,.045),'Blue','hd');[X(p,(s*.30,.255-j*.05,.890),(.108,.010,.046),'Gold','hs',e=.004) for j in range(3)];[E(p,(s*.30+q*.030,.25,.968),(.012,.015,.010),'Eye2','ey') for q in(1,-1)];K(p,(s*.30-.045,.03,.98),(s*.30-.045,.03,1.05),.030,.030,'Sand','pw');K(p,(s*.30+.045,.03,.98),(s*.30+.045,.03,1.05),.030,.030,'Sand','pw')
def de_stand(p):ro(p);Y(p,.03,.20,.03,4,'Sand2');Y(p,.15,.165,.10,4,'Sand','m',.125,e=.006);[E(p,(x,y,.151-.17*(y-.10)),(.018,.018,.010),c,'gl') for x,y,c in((-.06,.12,'Blue'),(0,.12,'Red'),(.06,.12,'Blue'))];K(p,(-.07,.19,.140),(.07,.19,.140),.009,.009,'Gold','ln');Y(p,.255,.150,.018,4,'Gold','g',.17);Y(p,.288,.175,.017,4,'Sand2','top')
def de_cup(p):
    ro(p);Y(p,.325,.095,.020,0,'Gold2');E(p,(0,.47,0),(.120,.150,.120),'Gold','jar',.05);K(p,(0,.36,0),(0,.44,0),.075,.11,'Gold','jar',.05);ring(p,.50,.120,.014,'Blue');ring(p,.44,.118,.010,'Red','rg2');E(p,(0,.665,.0),(.085,.085,.085),'Gold','hd',.04);K(p,(0,.655,.05),(0,.635,.155),.045,.026,'Gold','hd',.03);E(p,(0,.640,.180),(.018,.015,.012),'Eye2','ey');[E(p,(s*.045,.685,.070),(.014,.018,.012),'Eye2','ey') for s in(1,-1)];[K(p,(s*.045,.72,-.01),(s*.07,.86,-.01),.036,.010,'Gold2','ear%d'%s) for s in(1,-1)];ring(p,.595,.085,.020,'Blue','col')
def de_light(p):
    ro(p);Y(p,.03,.20,.03,4,'Sand2');Y(p,.30,.085,.24,4,'Sand','pl',.062,e=.006);Y(p,.545,.10,.018,4,'Gold');[Y(p,y,.092,.012,4,'Blue','bl%d'%i,None,e=.004) for i,y in enumerate((.16,.42))]
    for s in(1,-1):T(p,[(s*.03,.56,0),(s*.17,.62,0),(s*.24,.80,0),(s*.18,1.02,0)],[.036,.034,.026,.010],'Gold','hr%d'%s)
    E(p,(0,.83,0),(.155,.155,.155),'Fire','sun');[K(p,(S_(a)*.15,.83+C(a)*.15,.0),(S_(a)*.215,.83+C(a)*.215,0),.022,.006,'Lava','ray') for a in(-.7,-.35,0,.35,.7)]
def de_story(p):
    ro(p);Y(p,.035,.22,.035,4,'Sand2');Y(p,.52,.155,.45,4,'Sand','ob',.105,e=.006);Y(p,1.02,.105,.055,4,'Gold','tip',.012,e=.003);Y(p,.085,.175,.018,4,'Gold','bd')
    marks(p,0,.42,.148,.80);E(p,(0,.76,.127),(.040,.024,.010),'Mark','gl');E(p,(0,.76,.135),(.014,.014,.008),'Mark2','gl2');[K(p,(-.05,y,.120),(.05,y,.120),.008,.008,'Mark','gl3') for y in(.84,.88)]
def de_gift(p):
    ro(p)
    for x,z,h,c in((-.08,.04,.20,'Red'),(.10,.02,.15,'Pink'),(.0,-.11,.17,'Gold')):Y(p,.045,.055,.045,0,'Clay','pot',.075,x,z);K(p,(x,.09,z),(x,.09+h*.55,z),.050,.048,'Leaf','cac',.02);T(p,[(x+.04,.12,z),(x+.085,.13,z),(x+.085,.18,z)],[.022]*2,'Leaf','cac',.02);bloom(p,x,.09+h*.55+.050,z,.048,c)
# ---- Viking: shields, runes and a big fire
def vi_base(p):
    ro(p);Y(p,.045,.90,.045,0,'Snow',e=.04);Y(p,.13,.74,.060,0,'Wood2');Y(p,.37,.56,.20,0,'Wood','dr');[K(p,pol(a,.565,.18),pol(a,.565,.56),.030,.030,'Wood2','pl') for a in np.arange(16)*P2/16];Y(p,.595,.62,.040,0,'Wood2','top');ring(p,.59,.625,.016,'Iron')
    for i in range(8):
        a=i*P2/8;c=('Red','White','Blue','Gold')[i%4];q=pol(a,.655,.36);E(p,q,(.165,.165,.030),c,'sh%d'%(i%2),.004,(0,np.degrees(a),0));R=np.array(rot((0,np.degrees(a),0)));p.t([tuple(A(*q)+R@A(S_(t)*.160,C(t)*.160,.006)) for t in np.linspace(0,P2,14)],[.017]*2,'Iron','body','rm%d'%(i%2),.004,False,2);E(p,pol(a,.690,.36),(.045,.045,.045),'Iron','boss');[E(p,tuple(A(*q)+R@A(S_(t)*.09,C(t)*.09,.026)),(.016,.016,.012),'Gold','riv') for t in np.arange(4)*P2/4+.78]
    for a,w in((.35,.16),(1.5,.13),(2.9,.17),(4.2,.14),(5.4,.16)):E(p,pol(a,.72,.19),(w,.035,w*.7),'Snow','sn')
def vi_stand(p):ro(p);p.add(lambda v:np.maximum(np.hypot(v[...,0],v[...,2])-(.170-.9*(v[...,1]-.145)**2),abs(v[...,1]-.145)-.140).astype(np.float32),A(-.18,0,-.18),A(.18,.29,.18),'Wood','body','bar',.004,False);[ring(p,y,r,.014,'Iron','rg%d'%i) for i,(y,r) in enumerate(((.055,.165),(.145,.172),(.235,.165)))];[K(p,pol(a,.166,.02),pol(a,.166,.27),.006,.006,'Wood2','sl') for a in np.arange(9)*P2/9];Y(p,.290,.155,.015,0,'Snow','top')
def vi_cup(p):
    ro(p);X(p,(0,.330,0),(.13,.022,.07),'Wood2');[K(p,(x,.34,0),(x*1.02,.47,0),.018,.022,'Gold2','leg') for x in(-.08,.07)];T(p,[(-.20,.66,0),(-.19,.50,0),(-.05,.45,0),(.10,.52,0),(.17,.70,0)],[.012,.040,.062,.082,.105],'Gold','horn',n=6);Y(p,.715,.112,.018,0,'Gold2','lip',None,.172);[p.t([tuple(A(x,y,0)+A(S_(t)*nx,S_(t)*ny,C(t))*r) for t in np.linspace(0,P2,12)],[.012]*2,c,'body','bn%d'%i,.004,False,2) for i,(x,y,nx,ny,r,c) in enumerate(((.02,.475,-.35,.93,.075,'Red'),(-.12,.468,.3,.95,.052,'Blue')))];E(p,(-.20,.675,0),(.026,.026,.026),'Red','tip');E(p,(.172,.72,0),(.092,.022,.092),'Snow','foam')
def vi_light(p):
    ro(p)
    for i in range(10):a=i*P2/10;E(p,pol(a,.27,.04),(.075,.055,.065),'Rock' if i%2 else 'Rock2','st')
    for i in range(6):a=i*P2/6+.2;K(p,pol(a,.22,.05),pol(a+.3,.045,.40),.046,.036,'Wood','lg%d'%(i%2));E(p,pol(a,.225,.052),(.046,.046,.046),'Wood2','end')
    flame(p,0,.16,0,1.55)
def vi_story(p):
    ro(p);p.add(lambda v:(np.maximum(np.maximum(abs(v[...,0]+.06*(v[...,1]-.4)+.02*np.sin(v[...,1]*9))-(.25-.10*np.clip(v[...,1]-.45,0,1)**1.),v[...,1]-(.90+.25*v[...,0])),abs(v[...,2])-(.105-.05*v[...,1]))+.0).astype(np.float32),A(-.32,0,-.12),A(.30,1.0,.12),'Rock','body','rk',.03,False);E(p,(-.02,.02,0),(.34,.06,.20),'Snow','sn');E(p,(-.05,.89,0),(.17,.045,.075),'Snow','sn2',.01,(0,0,14))
    Z=lambda y:.110-.05*y;R=((-.12,.68,((0,0,0,.14),(0,.13,.05,.09),(0,.08,.05,.04))),(-.02,.68,((0,0,0,.14),(0,.07,.06,.14),(0,.07,.06,0))),(.09,.67,((0,0,.03,.13),(.03,.13,.06,0),(.01,.05,.05,.05))))
    for x,y,L in R:[K(p,(x+a,y+b,Z(y+b)),(x+c,y+d,Z(y+d)),.011,.011,'Mark2','ru') for a,b,c,d in L]
    marks(p,-.01,.36,.098,1.);T(p,[(-.21,.20,Z(.2)),(-.215,.45,Z(.45)),(-.19,.64,Z(.6))],[.011]*2,'Mark','kn')
def vi_gift(p):
    ro(p);ring(p,.045,.145,.035,'Leaf','wr');[F(p,pol(a,.145,.05),pol(a+.3,.145+(.075 if i%2 else -.065),.095),.030,.014,'Leaf' if i%3 else 'Leaf2','nd%d'%(i%2)) for i,a in enumerate(np.arange(18)*P2/18)];[E(p,pol(a,.15,.088),(.024,.024,.024),'Red','be') for a in np.arange(7)*P2/7];K(p,(0,0,0),(0,.13,0),.038,.036,'White','can');K(p,(0,.145,0),(0,.215,0),.022,.004,'Fire','fl');E(p,(.13,.10,.08),(.04,.02,.03),'Snow','sn')
# ---- Pirate cove: a deck, crates, a ship lantern and a treasure map
def pi_base(p):
    ro(p);Y(p,.04,.88,.04,0,'Sand',e=.035);Y(p,.31,.60,.24,12,'Wood','hull',.56);[ring(p,y,r,.022,'Rope','rp%d'%i) for i,(y,r) in enumerate(((.15,.625),(.19,.622),(.49,.60)))];[K(p,pol(a,.622,.09),pol(a,.590,.54),.016,.016,'Wood2','pl') for a in np.arange(12)*P2/12+P2/24];Y(p,.585,.64,.030,12,'Wood2','dk');[X(p,(x,.622,0),(.063,.013,np.sqrt(.60**2-x*x)-.03),'Deck' if i%2 else 'Deck2','pk%d'%(i%2),e=.006) for i,x in enumerate(np.arange(-.525,.54,.131))]
    c=(0,.335,.66);ringz(p,c,.155,.024,'Wood2');[K(p,c,(S_(a)*.225,.335+C(a)*.225,.66),.014,.013,'Wood2','sp') for a in np.arange(8)*P2/8];E(p,c,(.045,.045,.035),'Gold','hub');[E(p,(S_(a)*.225,.335+C(a)*.225,.66),(.020,.020,.020),'Deck','kn') for a in np.arange(8)*P2/8]
    R=np.random.RandomState(4)
    for i in range(26):a=R.uniform(0,P2);r=.17*np.sqrt(R.rand());E(p,(.66+S_(a)*r,.09+.13*(1-r/.17)*R.rand(),.42+C(a)*r),(.042,.014,.042),'Gold' if i%3 else 'Gold2','co',.002,(R.uniform(-30,30),0,R.uniform(-30,30)))
    E(p,(.66,.08,.42),(.17,.10,.16),'Gold','heap');E(p,(.70,.20,.46),(.034,.034,.034),'Red','gm');E(p,(.60,.17,.52),(.028,.028,.028),'Jade','gm');[E(p,q,(.075,.075,.075),'Iron','cb') for q in((-.66,.12,.40),(-.52,.12,.52),(-.72,.12,.55),(-.63,.235,.49))]
def pi_stand(p):
    ro(p);X(p,(0,.145,0),(.150,.135,.150),'Wood','bx')
    for s in(1,-1):
        for t in(1,-1):X(p,(s*.150,.145,t*.150),(.022,.142,.022),'Wood2','ed');X(p,(0,.145+t*.122,s*.158),(.16,.022,.012),'Wood2','ed');X(p,(s*.158,.145+t*.122,0),(.012,.022,.16),'Wood2','ed')
        K(p,(-.12,.04,s*.158),(.12,.25,s*.158),.017,.017,'Wood2','cr');K(p,(s*.158,.04,-.12),(s*.158,.25,.12),.017,.017,'Wood2','cr')
    Y(p,.293,.165,.012,4,'Deck','top')
def pi_cup(p):
    ro(p);Y(p,.325,.095,.020,0,'Gold2');K(p,(0,.33,0),(0,.50,0),.030,.026,'Gold','st',.03);E(p,(0,.425,0),(.048,.030,.048),'Gold2','kn');p.add(lambda v:np.maximum(ell(v,A(0,.66,0),A(.165,.185,.165),None),v[...,1]-.70),A(-.17,.47,-.17),A(.17,.71,.17),'Gold','body','st',.03,False);Y(p,.700,.168,.016,0,'Gold2','lip');[E(p,pol(a,.158,.61),(.034,.034,.034),c,'gem') for a,c in zip(np.arange(6)*P2/6,('Red','Jade','Blue')*2)]
    for i in range(7):a=i*2.4;E(p,(S_(a)*.09,.725+.02*(i%2),C(a)*.09),(.050,.016,.050),'Gold2','co',.002,(18*(i%3-1),0,20*(i%2)))
def pi_light(p):
    ro(p);E(p,(0,.03,0),(.20,.06,.20),'Sand','sd');T(p,[(-.06,0,0),(-.08,.55,0),(-.05,1.02,0)],[.050,.042,.038],'Wood','ps');K(p,(-.10,.94,0),(.24,1.02,0),.030,.024,'Wood2','ar');[ring(p,y,.058,.014,'Rope','rp%d'%i,x=-.08) for i,y in enumerate((.60,.63,.66))];ring(p,.965,.022,.007,'Iron','hk',x=.20)
    x=.20;K(p,(x,.95,0),(x,.88,0),.010,.010,'Iron','ch');half(p,(x,.80,0),(.115,.095,.115),'Gold','cap');Y(p,.795,.125,.012,0,'Gold2','cr',None,x);Y(p,.67,.090,.115,0,'Glow','gl',None,x);Y(p,.545,.120,.022,0,'Gold','bt',None,x);[K(p,(x+S_(a)*.108,.55,C(a)*.108),(x+S_(a)*.108,.80,C(a)*.108),.011,.011,'Gold2','cg') for a in np.arange(6)*P2/6];K(p,(x,.60,0),(x,.74,0),.045,.008,'Lava','fl')
def pi_story(p):
    ro(p);E(p,(0,.02,0),(.33,.05,.17),'Sand','sd');[K(p,(s*.25,0,-.03),(s*.24,.90+.05*s,-.03),.036,.032,'Wood','ps') for s in(1,-1)];[X(p,(0,y,-.005),(.30-.02*i,.055,.020),'Wood2' if i%2 else 'Deck2','bd%d'%(i%2),rt=(0,0,(-2,1.5,-1,2,-1.5)[i])) for i,y in enumerate((.26,.38,.50,.62,.74))]
    p.add(lambda v:np.maximum(np.maximum(abs(v[...,0])-.215-.012*np.sin(v[...,1]*41),abs(v[...,1]-.50)-.255-.012*np.sin(v[...,0]*37)),abs(v[...,2]-.030-.05*v[...,0]**2)-.012).astype(np.float32),A(-.24,.22,.0),A(.24,.78,.06),'Paper','body','map',.004,False);marks(p,-.035,.56,.044,.92)
    for i,(x,y) in enumerate(((.13,.70),(.155,.63),(.15,.56),(.13,.49),(.14,.42))):E(p,(x,y,.045),(.012,.016,.008),'Mark','dash')
    [K(p,(.14-.035*s,.33-.035,.046),(.14+.035*s,.33+.035,.046),.012,.012,'Red','x') for s in(1,-1)];[E(p,(s*.19,.735,.046),(.020,.020,.014),'Iron','nl') for s in(1,-1)]
def pi_gift(p):
    ro(p);E(p,(0,.0,0),(.21,.035,.19),'Sand','sd')
    for x,z,a,c in((-.08,.06,20,'Pink'),(.09,-.04,-30,'White')):
        b=D(a);[F(p,(x,.035,z),(x+S_(b+t)*.13,.075,z+C(b+t)*.13),.032,.016,c,'sc%d'%(i%2)) for i,t in enumerate((-.8,-.4,0,.4,.8))]
    for i in range(5):t=i/5;ring(p,.045+.035*i,.050*(1-t)+.008,.026*(1-t*.6),'Clay','cn%d'%(i%2),12,.07,.10)
    for i,(x,z) in enumerate(((-.02,-.08),(-.10,-.06),(.0,.14),(.15,.03))):E(p,(x,.045,z),(.042,.014,.042),'Gold','co',.003,(15*(i%2),0,20))
# ---- Volcano forge: black rock columns, lava, an anvil
def vo_base(p):
    ro(p);Y(p,.03,.84,.03,0,'Lava','lv',e=.028);Y(p,.045,.60,.045,0,'Fire','lv2',e=.03);Y(p,.317,.50,.317,6,'Rock','c',e=.014);[X(p,(S_(a)*.434,.40,C(a)*.434),(.012,.17-.05*(i%2),.012),'Lava','cr',rt=(0,np.degrees(a),8*(1 if i%2 else -1))) for i,a in enumerate(np.arange(6)*P2/6)]
    for i in range(14):a=i*P2/14;r=.66+.09*(i%2);h=(.20,.12,.25,.08,.17,.11,.22)[i%7];Y(p,h,.105,h,6,'Rock2' if i%2 else 'Rock','cl%d'%(i%2),None,S_(a)*r,C(a)*r,.010)
    ring(p,.612,.46,.012,'Lava','rl')
def vo_stand(p):ro(p);X(p,(0,.035,0),(.17,.035,.12),'Iron');X(p,(0,.12,0),(.085,.06,.065),'Iron2','ws');X(p,(0,.235,0),(.165,.068,.115),'Iron','tp');K(p,(.14,.262,0),(.29,.278,0),.040,.010,'Iron','hn',.03);X(p,(-.18,.268,0),(.05,.034,.085),'Iron','tp');K(p,(-.10,.21,.116),(.10,.21,.116),.009,.009,'Lava','gl')
def vo_cup(p):
    ro(p);X(p,(0,.325,0),(.12,.020,.07),'Iron2');K(p,(0,.33,0),(0,.42,0),.036,.036,'Gold2','ft');prism(p,(0,.59,0),.125,.040,0,'Gold','z','gr')
    for i in range(8):a=i*P2/8;X(p,(S_(a)*.145,.59+C(a)*.145,0),(.032,.034,.036),'Gold','gr',rt=(0,0,-np.degrees(a)))
    prism(p,(0,.59,.012),.088,.040,0,'Iron2','z','in');K(p,(0,.555,.048),(0,.655,.048),.042,.006,'Lava','fl');K(p,(0,.550,.070),(0,.605,.070),.022,.005,'Fire','fl2')
def vo_light(p):
    ro(p);p.add(lambda v:(np.hypot(v[...,0],v[...,2])*(1+.10*np.sin(5*np.arctan2(v[...,0],v[...,2])))-(.29-.36*np.clip(v[...,1],0,.55))).astype(np.float32),A(-.34,0,-.34),A(.34,.54,.34),'Rock','body','cone',.02,False);ring(p,.545,.085,.030,'Rock2')
    for a,l in((.2,.10),(2.2,.22),(4.1,.15)):T(p,[pol(a,.06,.565),pol(a,.115,.51),pol(a+.1,.19,.32),pol(a,.27-l*.3,l)],[.035,.034,.028,.034],'Lava','dr')
    E(p,(0,.55,0),(.085,.03,.085),'Fire','pool');T(p,[(0,.55,0),(.0,.80,0),(.02,.92,0)],[.055,.040,.030],'Lava','jet')
    for x,y,z,r in((.13,.86,.03,.040),(-.12,.82,.06,.045),(.05,1.02,-.03,.040),(-.06,.97,.05,.028),(.18,.72,-.04,.026),(-.17,.70,-.03,.028)):E(p,(x,y,z),(r,r*1.25,r),'Fire' if r<.03 else 'Lava','bl')
def vo_story(p):
    ro(p);[Y(p,h,.09,h,6,'Rock2','bs%d'%i,None,x,z,.010) for i,(x,z,h) in enumerate(((-.23,.02,.08),(.24,-.02,.11),(.10,-.12,.06),(-.08,.13,.04)))];X(p,(0,.42,0),(.215,.42,.060),'Obs','sl',e=.010);p.add(lambda v:np.maximum(np.maximum((v[...,1]-1.0)*.8+abs(v[...,0]+.05)*.62,abs(v[...,0])-.215),np.maximum(.80-v[...,1],abs(v[...,2])-.060)).astype(np.float32),A(-.22,.8,-.06),A(.22,1.0,.06),'Obs','body','sl',.004,False)
    for P in(((-.205,.12),(-.16,.24),(-.19,.34)),((.20,.88),(.13,.80),(.175,.70),(.14,.62)),((-.20,.86),(-.14,.79),(-.16,.72))):T(p,[(x,y,.060) for x,y in P],[.009]*2,'Mark','cr%d'%int(P[0][1]*100),n=1)
    marks(p,0,.49,.062,1.05)
def cry(p,a,b,r,c,g):
    a,b=A(*a),A(*b);d=b-a;l=np.linalg.norm(d);d/=l;u=np.cross(d,A(0,0,1.));u/=np.linalg.norm(u);w=np.cross(d,u);p.add(lambda v:(lambda q:np.maximum(ngon(q@u,q@w,6,0)-np.minimum(r,(l-q@d)*.55),-(q@d)))(v-a).astype(np.float32),np.minimum(a,b)-r,np.maximum(a,b)+r,c,'body',g,.002,False)
def vo_gift(p):ro(p);E(p,(0,.0,0),(.20,.05,.19),'Rock','rk');[cry(p,(x*.4,.0,z*.4),(x,h,z),r,c,'c%d'%i) for i,(x,z,h,r,c) in enumerate(((0,0,.30,.052,'Red'),(.12,.04,.21,.042,'Lava'),(-.12,.03,.23,.042,'Fire'),(.04,.13,.17,.036,'Lava'),(-.05,-.11,.20,.040,'Red'),(.10,-.09,.15,.032,'Fire')))]
# ---- Sky islands: clouds, a star and a kite
def sk_base(p):
    ro(p);R=np.random.RandomState(2)
    for i in range(15):a=i*P2/15;r=.66+.05*(i%2);s=.19+.05*(i%3==0);E(p,pol(a,r,.18+.03*(i%2)),(s,s*.85,s),'Cloud','cl',.05)
    for i in range(9):a=i*P2/9+.2;E(p,pol(a,.46,.36+.02*(i%2)),(.18,.16,.18),'Cloud2','cl',.05)
    Y(p,.30,.50,.22,0,'Cloud','cr');Y(p,.545,.46,.045,0,'Gold','gd',.54);Y(p,.612,.56,.023,0,'Mar','top');p.gh['cl']=.022
    [K(p,pol(a,.545,.612),pol(a,.66,.625),.030,.008,'Gold','ray') for a in np.arange(12)*P2/12];[F(p,(s*.62,.40,-.1),(s*(1.02-.06*i),.62-.13*i,-.18),.085,.022,'White' if i%2 else 'Sky','wg%d'%i) for s in(1,-1) for i in range(3)]
def sk_stand(p):ro(p);[E(p,pol(a,.12,.10),(.105,.090,.105),'Cloud','cl',.05) for a in np.arange(6)*P2/6];E(p,(0,.15,0),(.14,.09,.14),'Cloud','cl',.05);Y(p,.235,.10,.030,0,'Gold','gd',.16);Y(p,.285,.17,.020,0,'Mar','top')
def sk_cup(p):
    ro(p);Y(p,.325,.085,.020,0,'Gold2');K(p,(0,.33,0),(0,.48,0),.028,.030,'Gold','st',.03);p.add(lambda v:np.maximum(ell(v,A(0,.64,0),A(.135,.195,.135),None),v[...,1]-.70),A(-.14,.44,-.14),A(.14,.71,.14),'Gold','body','st',.03,False);Y(p,.700,.140,.014,0,'Gold2','lip')
    for s in(1,-1):[F(p,(s*.10,.62-.03*i,0),(s*(.36-.06*i),.80-.10*i,-.02),.060,.018,'White' if i%2==0 else 'Sky','w%d'%i) for i in range(3)]
    star(p,0,.61,.125,.060,'White','bt',.030)
def star(p,x,y,z,r,c,g,t=.05):
    q=[(S_(i*np.pi/5)*(r if i%2==0 else r*.48),C(i*np.pi/5)*(r if i%2==0 else r*.48)) for i in range(10)]
    def f(v):
        X_,Y_=v[...,0]-x,v[...,1]-y;a=np.arctan2(X_,Y_);s=P2/5;a=abs((a+s/2)%s-s/2);R=np.hypot(X_,Y_);u,w=R*np.cos(a),R*np.sin(a);bx,by=r*.48*np.cos(np.pi/5),r*.48*np.sin(np.pi/5);dx,dy=bx-r,by;L=np.hypot(dx,dy);return np.maximum(((u-r)*dy-w*dx)/L,abs(v[...,2]-z)-t*np.clip(1-R/r*.7,.2,1)).astype(np.float32)
    p.add(f,A(x-r,y-r,z-t),A(x+r,y+r,z+t),c,'body',g,.004,False);p.gh[g]=.011
def sk_light(p):
    ro(p);[E(p,pol(a,.14,.08),(.12,.085,.12),'Cloud','cl',.05) for a in np.arange(6)*P2/6];T(p,[(0,.08,0),(.05,.30,0),(-.04,.50,0),(0,.62,0)],[.026,.022,.020,.018],'Gold','pt');star(p,0,.85,0,.25,'Fire','star',.085);[star(p,x,y,z,.065,'Gold2','s%d'%i,.03) for i,(x,y,z) in enumerate(((.27,1.02,.02),(-.27,.66,.03)))];T(p,[(-.30,.80,0),(0,.72,.17),(.30,.88,0)],[.010]*2,'Sky','orb');
def sk_story(p):
    ro(p);[E(p,(x,.09,z),(r,r*.75,r),'Cloud','cl',.05) for x,z,r in((0,0,.15),(.16,.02,.11),(-.16,.0,.12),(.05,.10,.10),(-.07,-.09,.10))]
    kite=lambda s,z,t:(lambda v:np.maximum(np.where(v[...,1]>.62,abs(v[...,0])*.36*1.+(v[...,1]-.62)*.30-.108*s,abs(v[...,0])*.42-(v[...,1]-.62)*.30-.126*s)/.50,abs(v[...,2]-z)-t).astype(np.float32));p.add(kite(1.,0,.022),A(-.31,.18,-.03),A(.31,1.0,.03),'Sky','body','kt',.004,False);p.add(kite(.80,.012,.022),A(-.25,.2,-.02),A(.25,.98,.04),'White','body','kt2',.004,False);marks(p,0,.625,.036,.86)
    T(p,[(0,.21,0),(.10,.16,.05),(.18,.24,.08),(.28,.18,.10),(.34,.27,.10)],[.010]*2,'Gold','tl')
    for x,y,z,c in((.14,.20,.07,'Red'),(.25,.20,.095,'Fire'),(.335,.27,.10,'Red')):[F(p,(x,y,z),(x+s*.065,y+.03,z),.028,.012,c,'bw') for s in(1,-1)]
def sk_gift(p):
    ro(p)
    for x,z,h,c,d in((-.09,.03,.24,'Red','White'),(.10,.0,.19,'Sky','White'),(.0,-.08,.31,'Fire','White')):
        K(p,(x,0,z),(x,h,z),.010,.009,'Gold2','sk')
        for i in range(4):a=i*P2/4+.4;F(p,(x,h,z+.022),(x+S_(a)*.095,h+C(a)*.095,z+.022),.040,.012,c if i%2 else d,'pw%d'%(i%2))
        E(p,(x,h,z+.034),(.018,.018,.014),'Gold','cn')
    [E(p,(q*.10,.02,.02),(.07,.045,.06),'Cloud','cl',.03) for q in(-1,0,1)]
# ---- Undersea: coral, shells and a jellyfish light
def coral(p,x,z,h,c,g,s=1):
    T(p,[(x,0,z),(x+.02*s,h*.5,z),(x-.02*s,h,z)],[.045*s,.036*s,.032*s],c,g,.03)
    for t,dx,dz,l in((.35,.11,.03,.42),(.5,-.11,.02,.40),(.65,.07,-.05,.30)):T(p,[(x,h*t,z),(x+dx*s,h*t+.05*s,z+dz*s),(x+dx*1.25*s,h*(t+l),z+dz*1.4*s)],[.034*s,.030*s,.030*s],c,g,.03)
def se_base(p):
    ro(p);Y(p,.03,.90,.03,0,'Sand',e=.028);R=np.random.RandomState(5)
    for i in range(12):a=i*P2/12;E(p,pol(a,.52+.05*(i%2),.16+.03*(i%3)),(.21,.20,.21),'Reef' if i%3 else 'Reef2','rf',.07)
    Y(p,.33,.48,.26,0,'Reef','rf',.44,k=.06);p.gh['rf']=.021
    p.add(lambda v:(lambda a,r:np.maximum(np.maximum(r-(.585+.022*np.cos(a*18)),abs(v[...,1]-.600-.012*np.cos(a*18)*np.clip(r*2.2-.55,0,1))-.030),v[...,1]-.6345))(np.arctan2(v[...,0],v[...,2]),np.hypot(v[...,0],v[...,2])).astype(np.float32),A(-.62,.55,-.62),A(.62,.65,.62),'Shell','body','sh',.004,False);Y(p,.618,.44,.016,0,'Pearl','in')
    coral(p,.74,.36,.44,'Cor','c1',1.05);coral(p,-.76,.30,.36,'Cor2','c2',.95);coral(p,.55,-.62,.50,'Cor3','c3',1.1);coral(p,-.50,-.66,.40,'Cor','c4')
    for a,r,c in((.25,.80,'Cor2'),(-.35,.78,'Star')):
        for i in range(5):b=i*P2/5;K(p,pol(a,r,.07),tuple(A(*pol(a,r,.06))+A(S_(b)*.10,0,C(b)*.10)),.034,.014,c,'sf%d'%int(r*100))
    [E(p,q,(r,r,r),'Pearl','pl') for q,r in(((.12,.10,.80),.050),((-.05,.09,.86),.035))]
def se_stand(p):
    ro(p);E(p,(0,.02,0),(.19,.05,.19),'Sand','sd');[E(p,pol(i*1.9,.075,.06+i*.032),(.080,.055,.080),'Cor' if i%2==0 else 'Cor2','st',.04) for i in range(6)];K(p,(0,.03,0),(0,.24,0),.080,.070,'Cor','st',.05)
    p.add(lambda v:(lambda a,r:np.maximum(r-(.180+.012*np.cos(a*12)),abs(v[...,1]-.282)-.022))(np.arctan2(v[...,0],v[...,2]),np.hypot(v[...,0],v[...,2])).astype(np.float32),A(-.2,.25,-.2),A(.2,.31,.2),'Shell','body','sh',.004,False);E(p,(.13,.05,.12),(.032,.032,.032),'Pearl','pl')
def se_cup(p):
    ro(p);Y(p,.325,.090,.020,0,'Gold2');K(p,(0,.33,0),(0,.66,0),.024,.022,'Gold','tr');T(p,[(-.13,.83,0),(-.135,.68,0),(-.07,.61,0),(0,.60,0),(.07,.61,0),(.135,.68,0),(.13,.83,0)],[.020]*2,'Gold','tr');K(p,(0,.60,0),(0,.86,0),.022,.020,'Gold','tr')
    for x,y in((-.13,.83),(0,.87),(.13,.83)):K(p,(x,y,0),(x,y+.10,0),.045,.004,'Gold2','tip')
    E(p,(0,.60,.030),(.050,.050,.040),'Pearl','pl');T(p,[(.02,.35,.03),(.05,.42,.0),(-.02,.47,-.035),(-.05,.52,.01),(.02,.56,.035)],[.014]*2,'Jade','kelp')
def se_light(p):
    ro(p);E(p,(0,.02,0),(.21,.08,.20),'Reef','rf');half(p,(0,.80,0),(.235,.235,.235),'Glow','bell');ring(p,.80,.215,.030,'Glow2','rm');[E(p,pol(a,.13,.955),(.030,.026,.030),'Glow2','dt') for a in(.4,1.7,3.1,4.6,5.6)]
    for i in range(6):a=i*P2/6;r=.15;T(p,[pol(a,r,.79),pol(a+.35,r*1.15,.60),pol(a-.1,r*.8,.42),pol(a+.4,r*.9,.22 if i%2 else .05)],[.024,.020,.016,.010],'Pink' if i%2 else 'Glow2','tn%d'%i)
    T(p,[(0,.80,0),(.03,.50,0),(-.02,.25,0),(0,.03,0)],[.055,.036,.030,.026],'Pearl','core')
def se_story(p):
    ro(p);E(p,(0,.02,0),(.33,.07,.18),'Sand','sd')
    p.add(lambda v:(lambda x,y:(lambda a,r:np.maximum(np.maximum(r-(.70+.022*np.cos(a*16)),abs(a)-.62-.10*np.clip(.3-r,0,1)),abs(v[...,2]-.05*r*r)-(.030+.016*np.cos(a*16)*np.clip(r*2,0,1)))*.9)(np.arctan2(x,y),np.hypot(x,y)))(v[...,0],v[...,1]-.10).astype(np.float32),A(-.44,.1,-.07),A(.44,.83,.12),'Shell','body','sh',.004,False);p.gh['sh']=.014;X(p,(0,.10,0),(.12,.045,.05),'Shell','hg',e=.03)
    E(p,(0,.50,.050),(.185,.225,.030),'Pearl','pn');marks(p,0,.535,.078,.84);coral(p,-.28,.08,.20,'Cor','c1',.55);[E(p,(x,y,.10),(r,r,r),'Pearl','pl') for x,y,r in((.25,.08,.042),(.18,.07,.030))]
def se_gift(p):
    ro(p);E(p,(0,.0,0),(.20,.04,.19),'Sand','sd')
    for x,z,r,c in((.10,.07,.10,'Star'),(-.10,-.02,.085,'Cor2')):[K(p,(x,.05,z),(x+S_(b)*r,.035,z+C(b)*r),r*.36,r*.14,c,'sf'+c) for b in np.arange(5)*P2/5+.3]
    for i in range(9):a=i*2.4;r=.022*np.sqrt(i);T(p,[(.02+S_(a)*r,.02,-.11+C(a)*r),(.02+S_(a)*r*1.8,.11,-.11+C(a)*r*1.8),(.02+S_(a)*r*2.2+.01,.17,-.11+C(a)*r*2.2)],[.018,.016,.020],'Pink','an')
    E(p,(-.07,.06,.12),(.036,.036,.036),'Pearl','pl')
B0=dict(Gold='#f2b830',Gold2='#ffd970',White='#ffffff',Red='#d8382c',Blue='#2f6fc8',Jade='#2fa888',Leaf='#4f9a3f',Leaf2='#86bf55',Pink='#f58ab4',Lava='#ff6a1f',Fire='#ffd23a',Eye2='#1c1614',Iron='#5a626c',Iron2='#3c424a',Stone='#c9c3b6',Bark='#7a5236')
COL=dict(mushroom=dict(Cut='#e6c793',Ring2='#c09a62',Moss='#6fa03c',Cap='#d8392b',Cap2='#e8953a',Cap3='#8a5ac8',Stem='#f6e8cc',Dot='#fff6e6',Glow='#4fe0c8',Glow2='#d4fff2',Mark='#7a4a26',Mark2='#d8392b'),
greek=dict(Mar='#f6f2ea',Mar2='#ddd6c8',Brz='#b8763c',Olive='#5a6a2c',Mark='#c8902a',Mark2='#2f6fc8'),
china=dict(Stone='#d8d2c6',Glow='#ff7a3a',Bam='#a8c85a',Bam2='#7aa03c',Paper='#fbf1d8',Pink2='#ffd0e0',Mark='#2a2422',Mark2='#d8382c'),
jungle=dict(Stone='#a9a88e',Stone2='#8f9078',Stone3='#c0bda0',Wood='#a8703c',Wood2='#7a4c28',Wood3='#c08a4a',Bam='#c8b45a',Bam2='#8f8038',Rope='#d9bd84',Mark='#ffe08a',Mark2='#2fa888'),
desert=dict(Sand='#eccb8c',Sand2='#d9ae68',Sand3='#c4954f',Clay='#c8703c',Mark='#9a5a24',Mark2='#2f6fc8'),
viking=dict(Snow='#f8fbff',Wood='#96653a',Wood2='#64412a',Rock='#8f98a4',Rock2='#6f7884',Leaf='#2f6f4a',Leaf2='#4f8f5f',Mark='#e8f0f8',Mark2='#5fd8ff',White='#f4f0e6'),
pirate=dict(Sand='#f0dba8',Wood='#8a5a34',Wood2='#5f3c24',Deck='#c8955a',Deck2='#b07f48',Rope='#e0c890',Glow='#ffe08a',Paper='#f2dfae',Clay='#e0966a',Iron='#383c46',Mark='#6a4022',Mark2='#2f8f8a'),
volcano=dict(Rock='#4a4048',Rock2='#62565c',Obs='#2a2430',Mark='#ff7a2a',Mark2='#ffd23a'),
sky=dict(Cloud='#ffffff',Cloud2='#dcecfb',Mar='#f4f7fc',Sky='#6fb4f0',Mark='#3f6fb8',Mark2='#f2b830'),
sea=dict(Sand='#f0dfb4',Reef='#7a6a9c',Reef2='#5f8aa8',Shell='#ffc9b4',Pearl='#fdf6ff',Cor='#ff6f61',Cor2='#ffa23a',Cor3='#c868d8',Star='#ffcf4a',Glow='#6fc8ff',Glow2='#d0f2ff',Mark='#c85a78',Mark2='#2fa8b8'))
PRE=dict(mushroom='mu',greek='gr',china='ch',jungle='ju',desert='de',viking='vi',pirate='pi',volcano='vo',sky='sk',sea='se')
PETS=[(r,f'{a}_{k}',f'{r} {k}','','',globals()[f'{a}_{k}'],'still',{**B0,**COL[r]}) for r,a in PRE.items() for k in('base','stand','cup','light','story','gift')]
