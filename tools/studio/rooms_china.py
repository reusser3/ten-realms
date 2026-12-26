"""The insides of the Chinese temple buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_china import N as N0,lattice,plaque,vase,lion,koi,drum,finial,eaves
from plants import blade
N={**N0,'Floor':'#a8643e','Floor2':'#96542f','Gap':'#5a2f1c','Bar':'#24604f','Teal':'#4fb8c8','Gem':'#4fb8a0','Dado':'#8c2018','Screen':'#f0c65a','Tile':'#a9a08e','Tile2':'#928977'}
def pil(b,x,z,h,r=.036,y=0):lathe(b,('Red',),(x,y,z),[(.03,r),(h-.03,r*.94)],14);lathe(b,('Gold',),(x,y,z),[(0,r*1.5),(.026,r*1.45),(.034,r*1.05)],14);lathe(b,('Gold',),(x,y+h-.045,z),[(0,r*1.05),(.012,r*1.35),(.045,r*1.4)],14)
def light(b,x,z,h=.42):cyl(b,'Wood',(x,0,z),(x,h,z),.012,8);lathe(b,('Gold',),(x,0,z),[(0,.045),(.014,.040),(.024,.014)],14);cyl(b,'Wood',(x-.0,h,z),(x+.0,h+.01,z+.07),.008,6);paper(b,(x,h-.055,z+.065),.95)
SHAPE=dict(hall=dict(kind='rect',w=1.36,d=1.32,corner=.17),work=dict(kind='rect',w=1.20,d=1.20,corner=.14),market=dict(kind='rect',w=1.36,d=1.26,corner=.17),yard=dict(kind='rect',w=1.42,d=1.18,h=.62),mon=dict(kind='rect',w=1.32,d=1.32,corner=.17))
def post(b,h):pil(b,0,.036,h-.02)
def lantp(b):cyl(b,'Wood',(0,.58,0),(0,.60,.14),.010,6);paper(b,(0,.50,.14),1.35)
def shell(b,r,k,l):
    st=dict(floor=boards(.15) if k!='yard' and k!='mon' else tiles2(.26,('Tile','Tile2')),gap='Gap' if k!='yard' and k!='mon' else 'Stone2',side='Red2',wall='Wall',edge=('Roof',.058),base='Red2',dado=('Dado','Gold',.25),post=post);standard(b,r,st)
    if k!='yard':r.strip(b,'Red',.655,.710,.020);[put(b,drawn(lantp),O0,r.at(g*(r.w+.38))) for g in(-1,1)]
    P=r.line(-TH/2,r.H);[b.ball(p+V(0,.075,0),(.030,.036,.030),'Gold',m=10) for p,t in zip(P,r.turns) if t>.6]
    n=int(r.L/.12)   # round tile ends along the roof edge
    for i in range(-n,n+1):x,z,a=r.at(i*.12,.022);h=r.hat(i*.12);b.ball((x,h+.004,z),(.017,.017,.017),'Edge',m=7)
def win(b,k):lattice(b,(0,.45,.016),.115,.135,(0,0,1))
def head(b,w,l):
    [cyl(b,'Red',(s*w,0,.035),(s*w,.36,.035),.017,9) for s in(-1,1)];slab(b,'Red2',(-w,.06,.022),(w,.32,.045));b.ball((0,.225,.048),(.062,.062,.010),'Gold',m=18);b.ball((0,.225,.056),(.040,.040,.008),'Red',m=14);rod(b,'Gold',smooth([V(-w-.05,.375,.035),V(-w*.5,.36,.035),V(0,.40,.035),V(w*.5,.36,.035),V(w+.05,.375,.035)],11),.016,.0062)
    if l>2:[cyl(b,'Red',(s*w,0,.645),(s*w,.50,.645),.014,8) for s in(-1,1)];[cyl(b,'Red',(s*w,.36,.035),(s*w,.50,.035),.014,8) for s in(-1,1)];eaves(b,(0,.50,.34),w+.07,.37,.10,.035)
def bambu(b,x=0,z=0):   # bamboo in a pot
    lathe(b,('Porc',),(x,0,z),[(0,.050),(.02,.062),(.08,.078),(.10,.080),(.10,.066)],18);lathe(b,('Paint',),(x,.035,z),[(0,.0695),(.022,.0755)],18)
    for i in range(4):
        a=i*1.7;o=V(x+C(a)*.032,.08,z+S(a)*.032);t=o+V(C(a)*.03,.24+.05*(i%3),S(a)*.03);cyl(b,('Bamboo','Bamboo2')[i%2],o,t,.0085,7)
        for j in range(4):p=o+(t-o)*(.45+.17*j);e=V(C(j*2.1+i),0,S(j*2.1+i));blade(b,'Leaf',[p,p+e*.045+V(0,.022,0),p+e*.095],.014,m=4)
def step(b,i,l):w=.46-.07*i;slab(b,('Red2','Wood')[i%2],(-w,.036*i,-1.09),(w,.036*(i+1),-.42-.06*i));slab(b,'Gold',(-w-.002,.036*i+.024,-.424-.06*i),(w+.002,.036*i+.033,-.417-.06*i))
def throne(b,y,l):
    z=-.80;slab(b,'Red',(-.145,y+.09,z-.12),(.145,y+.12,z+.11));b.ball((0,y+.128,z),(.118,.022,.095),'Screen',m=16);[cyl(b,'Red',(s*.13,y,z+q),(s*.13,y+.10,z+q),.014,8) for s in(-1,1) for q in(-.10,.09)]
    for s in(-1,1):cyl(b,'Red',(s*.15,y+.10,z-.125),(s*.15,y+.47,z-.125),.018,9);b.ball((s*.15,y+.48,z-.125),(.026,)*3,'Gold',m=10);cyl(b,'Red',(s*.15,y+.12,z+.10),(s*.15,y+.21,z+.10),.013,8);rod(b,'Gold',smooth([V(s*.15,y+.23,z-.12),V(s*.15,y+.22,z),V(s*.15,y+.215,z+.10),V(s*.155,y+.245,z+.14),V(s*.15,y+.265,z+.115)],10),.017,.0058)
    slab(b,'Red2',(-.135,y+.12,z-.140),(.135,y+.43,z-.115));b.ball((0,y+.30,z-.112),(.085,.085,.012),'Gold',m=24);b.ball((0,y+.30,z-.104),(.062,.062,.010),'Red',m=20);rod(b,'Gold',[V(C(a)*(.012+.0065*a),y+.30+S(a)*(.012+.0065*a),z-.094) for a in np.linspace(0,6.5,22)],.0075,.0054);rod(b,'Gold',smooth([V(-.19,y+.46,z-.125),V(-.08,y+.455,z-.125),V(0,y+.495,z-.125),V(.08,y+.455,z-.125),V(.19,y+.46,z-.125)],13),.018,.0060)
    if l>1:   # a folding screen behind the seat
        for i in range(4):
            x0=-.36+.18*i;d=.025*(-1)**i;P=[V(x0,0,-1.03+d),V(x0+.18,0,-1.03-d)];x=(P[1]-P[0]);m=(P[0]+P[1])/2+V(0,y*0+.30,0);from_=None;b.put(np.array([P[0]+V(0,.02,0),P[1]+V(0,.02,0),P[1]+V(0,.60,0),P[0]+V(0,.60,0)]),np.tile(np.cross(x,V(0,1,0))/np.linalg.norm(x),(4,1)),np.array([[0,1,2],[0,2,3]]),'Screen');[cyl(b,'Red2',p,p+V(0,.63,0),.010,6) for p in P];[cyl(b,'Red2',P[0]+V(0,q,0),P[1]+V(0,q,0),.009,6) for q in(.02,.60)]
cloudm=lambda u,v:np.minimum.reduce([abs(np.hypot(u,v)-.040)-.008,np.maximum(abs(u)-.006,abs(v)-.036),np.maximum(abs(v)-.006,abs(u)-.036)])
def flag(b,x,s):banner2(b,(x,.63,-1.090),.165,.34,('Cloth','Bar')[s>0],cloudm)
def top(b,x,y,z):eaves(b,(x,y-.004,z+.01),.33,.175,.10,.040);finial(b,(x,y+.092,z+.01),.55)
def table(b,x,z,w,d,h=.115):slab(b,'Red',(x-w,h,z-d),(x+w,h+.020,z+d));slab(b,'Gold',(x-w-.003,h+.004,z-d-.003),(x+w+.003,h+.010,z+d+.003));[slab(b,'Red2',(x+a*w*.84-.013,0,z+c*d*.88-.013),(x+a*w*.84+.013,h,z+c*d*.88+.013)) for a in(-1,1) for c in(-1,1)]
def stool(b,x,z):lathe(b,('Porc',),(x,0,z),[(0,.038),(.02,.050),(.040,.054),(.062,.048),(.074,.040)],16);lathe(b,('Paint',),(x,.030,z),[(0,.0530),(.018,.0550)],16);b.ball((x,.076,z),(.046,.012,.046),'Cloth',m=12)
def pillar(b,x,z):pil(b,x,z,.50,.034);lathe(b,('Gold',),(x,.50,z),[(0,.03),(.01,.06),(.02,.062),(.022,.05)],14);paper(b,(x,.565,z),1.15)
def hall1(b):vase(b,(1.26,0,-.97),1.75);vase(b,(1.09,0,-1.0),1.2,'Red','Gold')
def hall2(b):lathe(b,('Bronze',),(0,.0,.70),[(0,.030),(.01,.045),(.03,.018),(.05,.045),(.085,.055),(.095,.060),(.09,.050)],16) if 0 else None;plaque(b,(0,.72,-1.09),1.05)
def guard(b):lion(b,(0,0,0),1.25)
def hall3(b):vase(b,(0,0,0),1.9)
def forge(b,x,z):
    k=V(x,0,z);slab(b,'Stone',(x-.24,0,z-.17),(x+.24,.045,z+.20));b.add(lambda p:np.maximum(np.maximum(boxy(p,k+V(0,.20,0),(.195,.175,.150),5),.03-p[...,1]),-ell(p,k+V(0,.135,.16),(.095,.095,.13)))+.004*np.clip(1-abs(((p[...,1]/.050)%1)-.5)*9,0,1)+.0035*np.clip(1-abs(((p[...,0]/.10+np.floor(p[...,1]/.050)*.5)%1)-.5)*14,0,1),k-V(.22,.0,.18),k+V(.22,.40,.18),'Stone2',.0088,None,.28);b.ball(k+V(0,.095,.07),(.085,.045,.07),'Fire',m=16);[fire(b,('Fire','Core')[i%2],k+V((i-1)*.05,.09,.11),k+V((i-1)*.055,.210-.03*abs(i-1),.115),.031,(.01,0,0)) for i in range(3)];eaves(b,(x,.385,z),.27,.22,.10,.035);cyl(b,'Stone',(x,.44,z),(x,.70,z),.050,14,.044);lathe(b,('Stone2',),(x,.69,z),[(0,.044),(.006,.062),(.03,.062),(.03,.045)],14);puffs(b,'Steam',[(x,.79,z,.050),(x-.05,.88,z,.064),(x-.11,.98,z,.076)],.03,.0100)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));vase(b,(-1.33,0,-.50),1.4);vase(b,(-1.20,0,-.40),1.0,'Red','Gold')
def work2(b):   # a grindstone that is turned by foot
    x,z=1.18,.12;[cyl(b,'Wood',(x+a*.055,0,z+c*.09),(x+a*.055,.17,z+c*.02),.011,7) for a in(-1,1) for c in(-1,1)];g=Bag();lathe(g,('Stone',),(0,0,0),[(-.022,0),(-.022,.105),(.022,.105),(.022,0)],22);g.L=[(np.stack([v[:,1],v[:,0],v[:,2]],-1),np.stack([n[:,1],n[:,0],n[:,2]],-1),i[:,::-1],*r) for v,n,i,*r in g.L];join(b,g,(x,.175,z));cyl(b,'Iron',(x-.08,.175,z),(x+.08,.175,z),.010,7)
def work3(b):drumb(b,1.24,.60);[cyl(b,('Bamboo','Bamboo2')[i%2],(1.10+.028*i,0,.80-.01*i),(1.13+.026*i,.42+.04*(i%2),.74),.012,8) for i in range(4)]
def drumb(b,x,z):keg(b,(x,.075,z),.085,.075);b.ball((x,.150,z),(.072,.008,.072),'Water',m=16)
def jar(b,x,z):vase(b,(x,0,z),1.6)
def sign(b):plaque(b,(0,.50,-1.085),1.5)
def mid(b,x,z):   # tea is ready
    table(b,x,z,.15,.12,.085);lathe(b,('Porc',),(x-.03,.105,z),[(0,.024),(.012,.038),(.035,.044),(.058,.030),(.062,.014)],16);b.ball((x-.03,.170,z),(.010,)*3,'Paint',m=8);rod(b,'Porc',[V(x+.008,.13,z),V(x+.035,.145,z),V(x+.050,.168,z)],[.011,.009,.007],.0052);rod(b,'Wood',[V(x-.065,.155,z),V(x-.088,.145,z),V(x-.070,.115,z)],.006,.0050);[lathe(b,('Porc','Paint'),(x+.07+.0*i,.105,z-.055+.11*i),[(0,.010),(.004,.012),(.022,.020),(.020,.014)],12,3) for i in(0,1)]
def shieldw(b,z,i):b.ball((1.425,.42,z),(.020,.108,.108),('Red','Bar')[i],(-1,0,0),m=22);b.ball((1.402,.42,z),(.012,.074,.074),'Gold',(-1,0,0),m=20);b.ball((1.392,.42,z),(.012,.056,.056),('Red','Bar')[i],(-1,0,0),m=16);[b.ball((1.388,.42+.034*S(a),z+.034*C(a)),(.008,.012,.012),'Gold',(-1,0,0),m=7) for a in np.arange(4)*1.571]
def yard1(b):plaque(b,(0,.48,-1.085),1.5)
def yard2(b):   # wooden poles to balance on
    for i,(x,z,h) in enumerate(((-1.30,.02,.20),(-1.16,.12,.14),(-1.33,.24,.26))):cyl(b,'Wood',(x,0,z),(x,h,z),.038,12);cyl(b,'Red',(x,h-.004,z),(x,h+.010,z),.040,12)
def yard3(b):
    g=Bag();drum(g,(0,.20,0),1.35);t=.9;g.L=[(np.stack([v[:,0]*C(t)+v[:,2]*S(t),v[:,1],-v[:,0]*S(t)+v[:,2]*C(t)],-1),np.stack([n[:,0]*C(t)+n[:,2]*S(t),n[:,1],-n[:,0]*S(t)+n[:,2]*C(t)],-1),*r) for v,n,*r in g.L];join(b,g,(-1.20,.0,.58))
def mstep(b,i,y):r=.46-.075*i;slab(b,('Stone2','Stone')[i%2],(-r-.03,y,-.375-r),(r+.03,y+.050,-.375+r*.98));slab(b,'Red',(-r-.034,y+.020,-.375-r-.004),(r+.034,y+.030,-.375+r*.98+.004))
def statue(b,y,l):
    z=-.40
    if l==1:   # a bronze bell in a red frame
        for s in(-1,1):pil(b,s*.27,z,.52,.026,y)
        slab(b,'Red',(-.33,y+.50,z-.022),(.33,y+.535,z+.022));slab(b,'Red',(-.27,y+.42,z-.014),(.27,y+.445,z+.014));lathe(b,('Bronze',),(0,y+.07,z),[(0,.125),(0,.145),(.02,.142),(.10,.118),(.20,.104),(.25,.070),(.27,.0)],24);[hoop(b,'Gold',(0,y+.07+q,z),r,.010,.01,24) for q,r in((.030,.140),(.150,.114))];cyl(b,'Gold',(0,y+.33,z),(0,y+.43,z),.012,7)
    else:
        s=1.0 if l==2 else 1.15;lathe(b,('Stone2',),(0,y,z),[(0,.235),(.05,.225),(.07,.24),(.09,.24),(.09,.21)],26);cyl(b,'Water',(0,y+.05,z),(0,y+.082,z),.212,24);[(rod(b,'Water',smooth([V(C(a)*.18,y+.085,z+S(a)*.18),V(C(a)*.22,y+.17,z+S(a)*.22),V(C(a+.25)*.18,y+.215,z+S(a+.25)*.18),V(C(a+.32)*.145,y+.180,z+S(a+.32)*.145)],8),list(np.linspace(.040,.014,8)),.0080),b.ball((C(a+.32)*.143,y+.178,z+S(a+.32)*.143),(.022,)*3,'White',m=8)) for a in np.arange(6)*1.047];koi(b,(.02,y+.10,z-.02),s)
def ped(b,x,z,k):slab(b,'Stone2',(x-.075,0,z-.075),(x+.075,.035,z+.075));(lion(b,(x,.03,z),1.9) if k else (slab(b,'Stone',(x-.05,.035,z-.05),(x+.05,.24,z+.05)),slab(b,'Stone2',(x-.07,.24,z-.07),(x+.07,.262,z+.07)),slab(b,'Glow',(x-.045,.262,z-.045),(x+.045,.345,z+.045)),[slab(b,'Red',(x+a*.045-.007,.262,z+c*.045-.007),(x+a*.045+.007,.350,z+c*.045+.007)) for a in(-1,1) for c in(-1,1)],eaves(b,(x,.345,z),.095,.095,.060,.020)))
def mon1(b,l):
    if l>2:[(lathe(b,('Bronze',),(s*1.30,0,-.92),[(0,.045),(.014,.040),(.03,.018),(.08,.018),(.10,.060),(.13,.072),(.15,.075),(.145,.062)],16),puffs(b,'Steam',[(s*1.30,.20,-.92,.024),(s*1.30+.02,.25,-.92,.032),(s*1.30-.01,.31,-.92,.038)],.015,.0085)) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=bambu,guard=guard,step=step,throne=throne,flag=flag,closet=('Wood','Red'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Lamp','Glow'),goods=('Porc','Red','Gold','Paint','Leaf'),bowl='Porc',cup='Porc',sign=sign,mid=mid,fence=('Red','Gold','Red'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('china',N,'Pagoda',('tea','warrior','monkey','dragon'),'#f0b58c','#1f1712'),'china')
