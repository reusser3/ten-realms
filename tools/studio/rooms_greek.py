"""The insides of the Greek and Roman buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_greek import N as N0,amph,owl
from plants import leafy
N={**N0,'Wall':'#f0e4cd','Floor':'#efe0c2','Floor2':'#cfae80','Gap':'#a08a68','Dado':'#b8503a','Sky':'#bfe4f2','Water':'#4fb8c8','Teal':'#4fb8c8','Bar':'#2f6fb0','Gem':'#4fb8c8'}
def col(b,x,z,h,r=.036,y=0,sl='Marble'):   # a column, about 300 triangles
    lathe(b,(sl,),(x,y,z),[(0,r*1.55),(.022,r*1.55),(.030,r*1.15),(.045,r*1.02),(h*.6,r*.96),(h-.050,r*.84),(h-.030,r*1.35),(h-.022,r*1.45)],14);slab(b,sl,(x-r*1.5,y+h-.024,z-r*1.5),(x+r*1.5,y+h,z+r*1.5))
def flame(b,x,y,z,s=1):[fire(b,('Fire','Core')[i],(x,y,z+.010*i),(x+.012*(1-i),y+(.115-.035*i)*s,z+.010*i),(.032-.012*i)*s,(.010,0,0)) for i in(0,1)]
def light(b,x,z,h=.34):lathe(b,('Gold',),(x,0,z),[(0,.042),(.014,.038),(.028,.012),(h,.011),(h+.012,.030),(h+.035,.052),(h+.040,.046)],14);flame(b,x,h+.028,z)
def post(b,h):col(b,0,.036,h-.02,.034)
def keyp(b):n=2;[(slab(b,'Gold',(x-.024,.695,.012),(x+.024,.703,.018)),slab(b,'Gold',(x-.024,.667,.012),(x-.016,.703,.018)),slab(b,'Gold',(x-.008,.667,.012),(x+.024,.675,.018))) for x in(0,)]   # a stepped pattern
SHAPE=dict(hall=dict(kind='rect',w=1.16,d=1.46,gable=.36,cut=.95),work=dict(kind='rect',w=1.22,d=1.18,gable=.28),market=dict(kind='rect',w=1.50,d=1.02),yard=dict(kind='round',R=1.44,h=.70),mon=dict(kind='round',R=1.36))
def shell(b,r,k,l):
    st=dict(floor=tiles2(.25),side='Marble2',wall='Wall',edge=('Roof',.050) if k!='yard' and k!='mon' else ('Marble',.050),base='Marble2',post=post)
    if k=='yard':
        st.update(post=None);standard(b,r,st);n=int(r.L*2/.40)
        for i in range(n):
            q=-r.L+(i+.5)*2*r.L/n;h=r.hat(q);put(b,drawn(niche,.110,min(.46,h-.14),'Sky',.05,.010,'Marble',.017),O0,r.at(q));put(b,drawn(lambda b:col(b,0,.02,h-.03,.024)),O0,r.at(q+r.L/n)) if i<n-1 else None
        return
    standard(b,r,{**st,'dado':('Dado','Gold',.27),'band':('Bar',.655,.715)});n=int(r.L/.085)
    for i in range(-n,n+1):
        if r.hat(i*.085)>.74:put(b,drawn(keyp),O0,r.at(i*.085))
    if r.gable:h=r.h+r.gable;b.ball((0,h-.20,r.back+.012),(.085,.085,.014),'Gold',m=24);b.ball((0,h-.20,r.back+.024),(.056,.056,.010),'Bar',m=20);b.ball((0,h-.20,r.back+.032),(.022,.022,.010),'Gold',m=12)
def win(b,k):bigpane(b,0,.46,.105,.020)
def head(b,w,l):[cyl(b,'Marble',(s*w,0,.035),(s*w,.31,.035),.018,9) for s in(-1,1)];slab(b,'Marble2',(-w,.06,.02),(w,.27,.045));slab(b,'Marble',(-w-.035,.30,.01),(w+.035,.325,.06));l>1 and prism(b,'Marble',[(-w-.035,.325),(0,.325+.10),(w+.035,.325)],.015,.055);b.ball((0,.19,.048),(.050,.050,.010),'Gold',m=16)
def plant(b,x=0,z=0,s=1):amph(b,(x,0,z),.85*s,'Clay','Clay2');leafy(b,'Olive',[(x,.215*s,z,.075*s),(x+.05*s,.20*s,z+.02,.050*s),(x-.05*s,.20*s,z,.050*s)],.02,.0105)
def step(b,i,l):w=.46-.07*i;slab(b,('Marble','Marble2')[i%2],(-w,.036*i,-1.09),(w,.036*(i+1),-.42-.0+.0-.06*i));slab(b,'Gold',(-w-.002,.036*i+.028,-.424-.06*i),(w+.002,.036*i+.034,-.418-.06*i))
def throne(b,y,l):
    z=-.80;slab(b,'Marble',(-.135,y,z-.12),(.135,y+.125,z+.11));b.ball((0,y+.135,z),(.115,.026,.100),'Cloth',m=16)
    for s in(-1,1):slab(b,'Marble',(s*.150-.024,y,z-.12),(s*.150+.024,y+.205,z+.11));cyl(b,'Gold',(s*.150,y+.212,z-.12),(s*.150,y+.212,z+.12),.022,9);b.ball((s*.150,y+.212,z+.125),(.030,)*3,'Gold',m=11);col(b,s*.150,z-.13,.42,.020,y)
    slab(b,'Marble2',(-.135,y,z-.150),(.135,y+.40,z-.115));slab(b,'Cloth',(-.105,y+.15,z-.116),(.105,y+.36,z-.108));slab(b,'Marble',(-.19,y+.42,z-.155),(.19,y+.445,z-.10))
    P=[(-.20,y+.445),(0,y+.545),(.20,y+.445)];prism(b,'Marble',P,z-.155,z-.105);b.ball((0,y+.482,z-.100),(.026,.026,.010),'Gold',m=14)
def prism(b,sl,P,z0,z1):   # a flat triangle with thickness
    P=[V(*p) for p in P];F=[[V(p[0],p[1],z) for p in P] for z in(z0,z1)];v=[*F[0],*F[1]];n=[V(0,0,-1.)]*3+[V(0,0,1.)]*3;I=[[0,2,1],[3,4,5]] if (P[1]-P[0])[0]*(P[2]-P[0])[1]-(P[1]-P[0])[1]*(P[2]-P[0])[0]>0 else [[0,1,2],[3,5,4]]
    for i in range(3):
        a,c=P[i],P[(i+1)%3];m=V(c[1]-a[1],a[0]-c[0]);m/=np.linalg.norm(m);m=m if m@((a+c)/2-sum(P)/3)>0 else -m;k=len(v);v+=[F[0][i],F[0][(i+1)%3],F[1][(i+1)%3],F[1][i]];n+=[V(m[0],m[1],0)]*4
        for t in([k,k+1,k+2],[k,k+2,k+3]):f=np.cross(v[t[1]]-v[t[0]],v[t[2]]-v[t[0]]);I.append(t if f@n[k]>0 else t[::-1])
    b.put(np.array(v),np.array(n,float),np.array(I),sl)
laurel=lambda u,v:np.minimum(abs(np.hypot(u,v)-.040)-.009,np.hypot(u,v)-.014)
def flag(b,x,s):banner2(b,(x,.62,-1.095),.165,.32,('Cloth','Bar')[s>0],laurel)
def top(b,x,y,z):prism(b,'Marble',[(x-.285,y),(x,y+.115),(x+.285,y)],z-.10,z+.115);b.ball((x,y+.042,z+.118),(.024,.024,.010),'Gold',m=12)
def table(b,x,z,w,d,h=.135):slab(b,'Marble',(x-w,h-.012,z-d),(x+w,h+.014,z+d));[col(b,x+a*w*.62,z+c*d*.72,h-.010,.018,0,'Marble2') for a in(-1,1) for c in(-1,1)]
def stool(b,x,z):lathe(b,('Marble2',),(x,0,z),[(0,.050),(.012,.050),(.022,.034),(.050,.034),(.062,.054),(.072,.054)],16);b.ball((x,.076,z),(.052,.014,.052),'Cloth',m=12)
def pillar(b,x,z):col(b,x,z,.50,.040);amph(b,(x,.50,z),.62,'Gold','Bar')
def hall1(b):amph(b,(1.26,0,-.97),1.45);amph(b,(1.09,0,-1.0),1.05,'Clay2','Clay')
def hall2(b):laurelw(b,V(0,.86,-1.10),.09) if 0 else None
def bust(b,x,z,s=1,y=0):   # a marble head on a post
    lathe(b,('Marble2',),(x,y,z),[(0,.060*s),(.02*s,.055*s),(.03*s,.040*s),(.20*s,.036*s),(.215*s,.055*s),(.23*s,.055*s)],14);c=V(x,y+.23*s,z);b.add(lambda p:sm(.014*s,ell(p,c+V(0,.030,0)*s,(.055*s,.036*s,.036*s)),cone(p,c+V(0,.03,0)*s,c+V(0,.08,0)*s,.022*s,.020*s),ell(p,c+V(0,.115,.004)*s,(.036*s,.045*s,.040*s))),c-V(.07,.01,.05)*s,c+V(.07,.17,.05)*s,'White',.0064,None,.3);[b.ball(c+V(.038*C(a),.143+.012*S(a*2),.038*S(a))*s,(.013*s,)*3,'Gold',m=6) for a in np.arange(9)*.698]
def hall3(b):bust(b,0,0)
def forge(b,x,z):
    k=V(x,0,z);slab(b,'Marble2',(x-.235,0,z-.17),(x+.235,.045,z+.20));b.add(lambda p:np.maximum(np.maximum(ell(p,k+V(0,.04,0),(.200,.36,.170)),.04-p[...,1]),-ell(p,k+V(0,.13,.17),(.100,.105,.13)))+.004*np.clip(1-abs(S(p[...,1]*np.pi/.055))*4,0,1),k-V(.22,.0,.19),k+V(.22,.41,.19),'Clay',.0088,None,.28);b.ball(k+V(0,.095,.07),(.090,.045,.07),'Fire',m=16);[fire(b,('Fire','Core')[i%2],k+V((i-1)*.05,.09,.11),k+V((i-1)*.055,.215-.03*abs(i-1),.115),.032,(.01,0,0)) for i in range(3)];lathe(b,('Clay','Clay'),k+V(0,.37,0),[(0,.075),(.22,.055),(.225,.075),(.255,.075)],18);puffs(b,'Steam',[(x,.70,z,.050),(x-.05,.79,z,.064),(x-.11,.89,z,.076)],.03,.0100)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));[amph(b,q,s,*c) for q,s,c in(((-1.33,0,-.52),1.1,('Clay','Clay2')),((-1.20,0,-.42),.8,('Clay2','Clay')))]
def work2(b):   # a potter's wheel
    x,z=1.18,.12;lathe(b,('Wood',),(x,0,z),[(0,.10),(.02,.10),(.025,.02),(.115,.02),(.118,.085),(.135,.085)],18);lathe(b,('Clay',),(x,.135,z),[(0,.032),(.02,.040),(.055,.050),(.085,.036),(.10,.042),(.095,.034)],16)
def work3(b):bust(b,1.24,.60,1.2);hammer2(b,(1.08,.01,.66),(1.13,.20,.62),1.0);block(b,(1.05,.05,.76),(.065,.05,.05),'White',3)
def jar(b,x,z):amph(b,(x,0,z),1.35)
def sign(b):b.ball((0,.50,-1.09),(.105,.105,.018),'Gold',(0,0,1),m=24);b.ball((0,.50,-1.074),(.070,.070,.012),'Bar',(0,0,1),m=20);b.ball((0,.50,-1.066),(.030,.030,.012),'Gold',(0,0,1),m=14)
def mid(b,x,z):   # a little fountain
    lathe(b,('Marble',),(x,.01,z),[(0,.150),(.05,.145),(.058,.160),(.072,.160),(.072,.135),(.045,.135)],24);cyl(b,'Water',(x,.02,z),(x,.066,z),.138,24);lathe(b,('Marble',),(x,.05,z),[(0,.026),(.10,.020),(.115,.066),(.125,.070),(.118,.050)],16);b.ball((x,.185,z),(.024,.030,.024),'Gold',m=12);[rod(b,'Water',smooth([V(x+C(a)*.064,.172,z+S(a)*.064),V(x+C(a)*.092,.14,z+S(a)*.092),V(x+C(a)*.102,.07,z+S(a)*.102)],5),.007,.0054) for a in np.arange(6)*1.047]
def shieldw(b,z,i):b.ball((1.425,.42,z),(.020,.108,.108),('Red','Bar')[i],(-1,0,0),m=22);b.ball((1.402,.42,z),(.012,.082,.082),'Gold',(-1,0,0),m=20);b.ball((1.392,.42,z),(.012,.068,.068),('Red','Bar')[i],(-1,0,0),m=18);b.ball((1.380,.42,z),(.014,.026,.026),'Gold',(-1,0,0),m=12)
def yard1(b):key(b,.50,-.20,.20,-1.128) if 0 else None;laurelw(b,V(0,.44,-1.10),.105)
def laurelw(b,c,r):[fin(b,'Laurel',c+V(C(a)*r,S(a)*r,0),c+V(C(a+q*.32)*(r+.03*k),S(a+q*.32)*(r+.03*k),.010),.017,.006,(0,0,1),.6,g=.0056) for q in(-1,1) for a in (np.linspace(-1.35,1.25,8) if q>0 else np.pi-np.linspace(-1.35,1.25,8)) for k in(1,-1)];b.ball(c+V(0,-r-.01,.01),(.022,.014,.012),'Red',m=9)
def yard2(b):b.ball((-1.30,.052,.05),(.052,)*3,'Iron',m=14);b.ball((-1.24,.040,.14),(.040,)*3,'Iron',m=12);cyl(b,'Iron',(-1.36,.05,-.20),(-1.12,.05,-.20),.010,7);[b.ball((x,.05,-.20),(.018,.050,.050),'Iron',(1,0,0),m=14) for x in(-1.34,-1.14)]
def yard3(b):x,z=-1.20,.45;lathe(b,('Marble',),(x,0,z),[(0,.115),(.02,.115),(.03,.085),(.13,.080),(.145,.11),(.165,.11)],18);amph(b,(x,.165,z),1.0,'Gold','Red')
def mstep(b,i,y):r=.500-.09*i;plat(b,('Marble2','Marble')[i%2],(0,y,-.375),r,.050,40);hoop(b,'Gold',(0,y+.030,-.375),r+.003,.010,.01,40)
def statue(b,y,l):
    if l==1:col(b,0,-.375,.30,.060,y);amph(b,(0,y+.30,-.375),1.35,'Gold','Bar')
    else:slab(b,'Marble',(-.15,y,-.515),(.15,y+.13,-.235));slab(b,'Marble2',(-.17,y+.13,-.535),(.17,y+.155,-.215));b.ball((0,y+.065,-.232),(.040,.040,.010),'Gold',m=16);owl(b,(0,y+.155,-.375),1.10 if l==2 else 1.28)
def ped(b,x,z,k):col(b,x,z,.24,.060);(flame(b,x,.245,z,1.5),lathe(b,('Gold',),(x,.24,z),[(0,.030),(.008,.070),(.022,.078),(.024,.066)],16)) if k else amph(b,(x,.24,z),1.0)
def mon1(b,l):
    if l>2:[bust(b,s*1.32,-.92,1.1) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Marble2','Marble'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Bar','Glow','Red'),goods=('Clay','Bar','Gold','Olive','Red'),sign=sign,mid=mid,fence=('Marble','Gold','Cloth'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('greek',N,'Great Temple',('senator','legion','gorgon','minotaur'),'#d99a6c','#1f1712'),'greek')
