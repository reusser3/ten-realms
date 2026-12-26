"""The insides of the Volcano forge buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_volcano import N as N0,torchv,egg,dragon,cart,bigforge,glowin,flow,fumes
from build_viking import panel3
from ships_volcano import gear,coal
from plants import rock
N={**N0,'Wall':'#86706c','Wall2':'#765f5d','Fruit':'#ff8a3a','Floor':'#756669','Floor2':'#67595d','Gap':'#41363a','Teal':'#3fc0b0','Clay':'#a85a3a','Brick':'#a56a55','Brick2':'#8d5646','Plank':'#8a6248','Tile':'#6c5f64','Tile2':'#5e5257','Blue':'#4a78a8'}
SHAPE=dict(hall=dict(kind='bays',w=1.10,d=1.08,r=.41,h=.82),work=dict(kind='rect',w=1.26,d=1.14,gable=.36,h=.70),market=dict(kind='rect',w=1.38,d=1.16,gable=.34,h=.70),yard=dict(kind='round',R=1.42,h=.34),mon=dict(kind='round',R=1.36,h=.62))
def merl(b,h):slab(b,'Rock2',(-.048,h-.01,-TH),(.048,h+.060,0))
def stones(b,r,sl,dx=.20,dy=.105,top=9,seed=1,pick=3):   # some stones stand out of the wall a little
    q=np.random.RandomState(seed);n=int(r.L*2/dx)
    for j in range(8):
        for i in range(n):
            s=-r.L+(i+.5+.5*(j%2))*dx;y=.05+j*dy
            if abs(s)<r.L-.12 and y+dy<min(top,r.hat(s))-.03 and q.randint(pick)==0 and min([abs(abs(s)-c) for c in r.corners]+[9])>dx*.6:put(b,drawn(lambda b:slab(b,sl[q.randint(len(sl))],(-dx/2+.008,y+.006,0),(dx/2-.008,y+dy-.006,.010))),O0,r.at(s))
def shell(b,r,k,l):
    if k=='yard':   # black rocks around a ring of lava
        r.ground(b,tiles2(.27,('Tile','Tile2')),'Gap','Rock');r.walls(b,'Rock2','Rock');P=r.line(.045,lambda p:.012);sweep(b,'Lava',P,.040,7);[b.ball(P[i]+V(0,.034,0),(.030,.010,.030),('Fire','Core')[i%2],m=8) for i in range(2,len(P)-2,5)];n=int(r.L*2/.17)
        for i in range(n+1):q=-r.L+i*2*r.L/n;x,z,_=r.at(q,-.035);h=r.hat(q)+.10+.10*(i%3==0)+.05*(i%2);t=np.arctan2(z,x);gem(b,('Rock2','Rock','Coal')[i%3],(x,-.05,z),(x+.03*C(t+i),h,z+.03*S(t+i)),.088)
        return
    if k=='mon':   # a cave
        standard(b,r,dict(floor=tiles2(.27,('Tile','Tile2')),side='Rock',wall='Wall2',outer='Rock',edge=('Rock2',.050),base='Rock'));stones(b,r,('Wall','Rock2'),.24,.125,pick=2);n=int(r.L*2/.29)
        for i in range(n+1):q=-r.L+i*2*r.L/n;x,z,_=r.at(q,-.04);gem(b,('Rock2','Rock')[i%2],(x,.0,z),(x,r.hat(q)+.10+.07*(i%3),z),.070)
        return
    if k=='hall':
        standard(b,r,dict(floor=tiles2(.25),side='Iron2',wall='Wall',outer='Rock2',edge=('Rock2',.030),base='Lava'));stones(b,r,('Wall2','Rock2'));n=int(r.L/.165);r.strip(b,'Iron2',.655,.690,.012)
        for i in range(-n,n+1):q=i*.165;put(b,drawn(merl,r.hat(q)),O0,r.at(q))
        for q in(2*r.bay-r.bend,r.bend):
            for g in(-1,1):put(b,drawn(lambda b,h=min(.76,r.hat(g*q)-.01):(lathe(b,('Rock2',),(0,0,.03),[(0,.060),(.03,.058),(.04,.042),(h-.09,.036),(h-.02,.058),(h,.058)],12),[hoop(b,'Gold',(0,y,.03),.044,.018,.01,12) for y in(.12,h-.13)])),O0,r.at(g*q))
    else:   # a brick house with iron beams
        standard(b,r,dict(floor=tiles2(.25),side='Iron2',wall='Brick',outer='Brick2',edge=('Roof' if k=='market' else 'Iron2',.054),base='Iron2'));stones(b,r,('Brick2',),.16,.078,pick=3,seed=4)
        zb=r.back+.05;w=r.w;H0=r.h;G=r.h+r.gable;cyl(b,'Iron2',(-w,H0-.02,zb),(w,H0-.02,zb),.024,8);[cyl(b,'Iron2',(s*w,H0-.02,zb),(s*.02,G-.03,zb),.024,8) for s in(-1,1)];cyl(b,'Iron2',(0,H0,zb),(0,G-.05,zb),.018,8);gear(b,(0,H0+.12,zb+.030),.075,1,'Brass',10,.016)
        for q in(r.w,r.w+.72):
            for g in(-1,1):put(b,drawn(lambda b,h=r.hat(g*q)-.01:(cyl(b,'Iron2',(0,0,.025),(0,h,.025),.028,9),[b.ball((0,y,.055),(.011,)*3,'Gold',m=7) for y in np.arange(.08,h-.03,.13)])),O0,r.at(g*q))
    for g in(-1,1):put(b,drawn(lampv),O0,r.at(g*(r.L-.62)))
def lampv(b):cyl(b,'Iron2',(0,.56,0),(0,.58,.12),.009,5);cyl(b,'Iron2',(0,.58,.12),(0,.53,.12),.004,4);lantern2(b,(0,.48,.12),1.2)
def win(b,k):
    c=V(0,.42,.014);A=np.linspace(0,np.pi,9)
    for w,h,z,sl in((.095,.26,0,'Iron2'),(.070,.215,.006,'Glow')):P=[V(w,-h/2,z),*[V(w*C(a),h/2-w+w*S(a),z) for a in A],V(-w,-h/2,z)];n=len(P);b.put(np.array([c+V(0,0,z)]+[c+p for p in P]),np.tile(V(0,0,1.),(n+1,1)),np.array([[0,1+i,1+(i+1)%n] for i in range(n)]),sl)
    [cyl(b,'Iron2',c+V(*p),c+V(*q),.007,5) for p,q in(((0,-.11,.012),(0,.11,.012)),((-.07,0,.012),(.07,0,.012)))];slab(b,'Rock2',(-.115,.265,0),(.115,.290,.045))
def head(b,w,l):   # an iron bed with flames of gold
    [cyl(b,'Iron2',(s*w,0,.035),(s*w,.30,.035),.018,9) for s in(-1,1)];slab(b,'Red',(-w,.06,.022),(w,.24,.045));[b.ball((s*w,.315,.035),(.024,)*3,'Gold',m=9) for s in(-1,1)];cyl(b,'Iron2',(-w,.245,.035),(w,.245,.035),.014,8);[fin(b,('Lava','Gold')[i%2],(x,.24,.035),(x*1.05,.24+.075+.05*(1-abs(x)/w)*(l>1)+.02*(i%2),.035),.034,.011,(0,0,1),.5,g=.0062) for i,x in enumerate(np.linspace(-w*.72,w*.72,5))]
    if l>2:[cyl(b,'Iron2',(s*w,0,.645),(s*w,.50,.645),.013,8) for s in(-1,1)];[cyl(b,'Iron2',(s*w,.29,.035),(s*w,.50,.035),.013,8) for s in(-1,1)];panel(b,'Cloth',(-w-.02,.50,.12),(-w-.02,.50,.67),V(2*w+.04,0,0),.012);[slab(b,'Gold',(-w-.024,.488,z-.010),(w+.024,.512,z+.010)) for z in(.13,.66)]
def plant(b,x=0,z=0,s=1):   # glowing crystals in a stone pot
    lathe(b,('Rock2',),(x,0,z),[(0,.058*s),(.04*s,.066*s),(.085*s,.074*s),(.085*s,.055*s)],12);[gem(b,('Gem','Gem2','Gem','Gem3','Gem')[i],(x+C(a)*.022*s,.06*s,z+S(a)*.022*s),(x+C(a)*.075*s*k,h*s,z+S(a)*.075*s*k),.026*s) for i,(a,k,h) in enumerate(((0,.2,.29),(1.2,1,.21),(2.5,1,.24),(3.8,1.1,.19),(5,.9,.22)))]
def step(b,i,l):w=.46-.07*i;slab(b,('Rock2','Stone')[i%2],(-w,.036*i,-1.09),(w,.036*(i+1),-.42-.06*i));slab(b,'Lava',(-w-.002,.036*i+.012,-.424-.06*i),(w+.002,.036*i+.024,-.418-.06*i))
def throne(b,y,l):   # iron and stone, with blades and a gear behind the head
    z=-.80;slab(b,'Rock2',(-.155,y,z-.12),(.155,y+.095,z+.12));b.ball((0,y+.115,z),(.128,.030,.105),'Red',m=18)
    for s in(-1,1):slab(b,'Iron2',(s*.165-.022,y,z-.125),(s*.165+.022,y+.21,z+.115));b.ball((s*.165,y+.225,z+.085),(.030,)*3,'Gold',m=10);slab(b,'Lava',(s*.165-.010,y+.04,z+.114),(s*.165+.010,y+.17,z+.119))
    slab(b,'Iron2',(-.15,y+.09,z-.145),(.15,y+.44,z-.115));slab(b,'Red',(-.105,y+.14,z-.116),(.105,y+.40,z-.105));[fin(b,('Iron','Gold')[i%2],(x,y+.42,z-.13),(x*1.45,y+.60-.55*abs(x),z-.13),.032,.012,(0,0,1),.5,g=.0062) for i,x in enumerate(np.linspace(-.13,.13,5))];gear(b,(0,y+.32,z-.098),.070,1,'Brass',10,.014);b.ball((0,y+.32,z-.083),(.032,.032,.016),'Lava',m=14)
flam=lambda u,v:np.minimum(np.hypot(u,v+.016)-.030,np.maximum(abs(u)*1.9+v-.046,-v-.010))
def flag(b,x,s):banner2(b,(x,.62,-1.095),.165,.34,('Cloth','Iron2')[s>0],flam)
def top(b,x,y,z):slab(b,'Iron2',(x-.27,y,z-.10),(x+.27,y+.030,z+.115));[fin(b,('Lava','Gold')[i%2],(x+q,y+.02,z+.02),(x+q*1.05,y+.15-.22*abs(q)+.03*(i%2),z+.02),.042,.016,(0,0,1),.5,g=.0068) for i,q in enumerate(np.linspace(-.22,.22,7))]
def table(b,x,z,w,d,h=.128):slab(b,'Plank',(x-w,h-.010,z-d),(x+w,h+.014,z+d));[slab(b,'Iron2',(x-w-.003,h-.014,z+c*d*.80-.014),(x+w+.003,h+.0165,z+c*d*.80+.014)) for c in(-1,1)];[cyl(b,'Iron2',(x+a*w*.85,0,z+c*d*.80),(x+a*w*.62,h,z+c*d*.80),.013,7) for a in(-1,1) for c in(-1,1)]
def stool(b,x,z):cyl(b,'Iron2',(x,0,z),(x,.058,z),.034,10,.040);b.ball((x,.066,z),(.052,.015,.052),'Red',m=12)
def light(b,x,z):torchv(b,(x,0,z),1.55)
def pillar(b,x,z):lathe(b,('Rock2',),(x,0,z),[(0,.070),(.035,.068),(.045,.044),(.44,.038),(.47,.062),(.50,.066)],12);[hoop(b,'Gold',(x,y,z),.046,.018,.01,12) for y in(.12,.38)];b.ball((x,.50,z),(.055,.014,.055),'Lava',m=12);[fire(b,('Fire','Core')[i],(x,.50,z+.010*i),(x+.012*(1-i),.64-.045*i,z+.010*i),.036-.013*i,(.010,0,0)) for i in(0,1)]
def hall1(b):coal(b,(1.20,0,-.98),.085,.08,10);keg(b,(1.03,.058,-.99),.048,.058)
def hall2(b):pass
def hall3(b):egg(b,(0,.135,.02),.80);[gem(b,('Rock2','Coal')[i%2],(C(a)*.05,0,.02+S(a)*.05),(C(a)*.115,.10+.02*(i%2),.02+S(a)*.115),.024) for i,a in enumerate(np.arange(7)*.898)]
def forge(b,x,z):   # the big forge: a bowl of lava under a hood
    g=Bag();block(g,(0,.075,0),(.125,.078,.100),'Brick2',9);[slab(g,'Iron2',(-.128,y,-.103),(.128,y+.016,.104)) for y in(.02,.128)];b.ball((0,.225,.02),(.140,.030,.105),'Lava',m=18);g.L=[(v*1.45,*q) for v,*q in g.L];join(b,g);[fire(b,('Fire','Core')[i%2],(-.06+.06*i,.22,.03),(-.055+.062*i,.37-.03*abs(i-1),.03),.036,(.01,0,0)) for i in range(3)];[cyl(b,'Iron2',(s*.15,.21,-.10),(s*.135,.46,-.09),.014,7) for s in(-1,1)];lathe(b,('Iron',),(0,.44,-.04),[(0,.200),(.025,.195),(.15,.080),(.38,.062),(.385,.082),(.42,.082)],18);[hoop(b,'Gold',(0,y,-.04),r,.016,.01,18) for y,r in((.442,.202),(.60,.082))];fumes(b,0,.88,-.04,1.0)
def work1(b):join(b,drawn(coal,(1.27,0,-.60),.095,.09,12));keg(b,(-1.32,.062,-.52),.055,.062);b.ball((-1.32,.122,-.52),(.044,.008,.044),'Water',m=12);crate2(b,(-1.26,0,-.36),.058,('Iron','Gold'),.2)
def work2(b):   # a steam hammer
    x,z=1.27,.12;block(b,(x,.040,z),(.085,.042,.11),'Iron2',8);b.ball((x,.088,z),(.030,.010,.034),'Lava',m=12);[cyl(b,'Iron',(x,.05,z+q*.082),(x,.44,z+q*.070),.015,8) for q in(-1,1)];block(b,(x,.44,z),(.050,.032,.105),'Iron2',8);cyl(b,'Brass',(x,.44,z),(x,.27,z),.016,9);block(b,(x,.225,z),(.044,.046,.048),'Iron',8);lathe(b,('Brass',),(x,.465,z),[(0,.036),(.075,.036),(.085,.043),(.10,.043)],12);fumes(b,x,.57,z,.8)
def work3(b):   # armor that is ready
    x,z=1.33,.62;cyl(b,'Wood',(x,0,z),(x,.20,z),.014,7);lathe(b,('Bark',),(x,0,z),[(0,.075),(.02,.070),(.02,0)],14);b.ball((x,.245,z),(.060,.085,.082),'Iron',m=20);b.ball((x-.030,.265,z),(.038,.045,.050),'Gold',m=14);[b.ball((x,.305,z+s*.082),(.038,.030,.038),'Iron2',m=12) for s in(-1,1)];b.ball((x,.385,z),(.052,.056,.052),'Iron',m=16);slab(b,'Dark',(x-.056,.378,z-.034),(x-.040,.392,z+.034));fin(b,'Red',(x+.01,.42,z),(x+.03,.52,z),.030,.012,(0,0,1),.5,g=.0062)
def jar(b,x,z):keg(b,(x,.070,z),.062,.070);[gem(b,('Gem','Gem2','Gem3')[i],(x+C(a)*.02,.12,z+S(a)*.02),(x+C(a)*.040,.215-.01*i,z+S(a)*.040),.020) for i,a in enumerate((0,2.1,4.2))]
def sign(b):   # crossed hammers
    for s in(-1,1):cyl(b,'Wood',(-s*.12,.37,-1.07),(s*.10,.58,-1.07),.012,7);panel3(b,'Iron',V(s*.105,.585,-1.07),V(.044,-s*.042,0) if s>0 else V(.044,.042,0),V(.026,.028*s,0) if s>0 else V(-.026,.028,0),V(0,0,.026))
def mid(b,x,z):   # an open box with crystals
    cyl(b,'Rock2',(x,0,z),(x,.095,z),.11,12,.098);cyl(b,'Iron2',(x,.090,z),(x,.108,z),.112,12);[gem(b,('Gem','Gem2','Gem3')[i%3],(x+C(a)*.045,.10,z+S(a)*.045),(x+C(a)*.070,.175+.02*(i%2),z+S(a)*.070),.020) for i,a in enumerate(np.arange(5)*1.257)]
def shieldw(b,z,i):b.ball((1.418,.34,z),(.024,.100,.100),('Red','Iron2')[i],(-1,0,0),m=20);sweep(b,'Gold',[V(1.41,.34+.100*C(a),z+.100*S(a)) for a in np.linspace(0,2*np.pi,21)],.010,6);b.ball((1.394,.34,z),(.012,.034,.034),'Gold',(-1,0,0),m=12)
def yard1(b):   # crossed axes under a flame
    for s in(-1,1):cyl(b,'Wood',(-s*.15,.16,-1.05),(s*.13,.46,-1.05),.012,7);fin(b,'Iron',(s*.10,.42,-1.045),(s*.20,.36,-1.045),.055,.012,(0,0,1),.4,g=.0062)
    fire(b,'Fire',(0,.42,-1.05),(.012,.62,-1.05),.048,(.014,0,0));fire(b,'Core',(0,.42,-1.03),(.004,.54,-1.03),.028)
def yard2(b):   # weights to lift
    x=-1.27
    for z,r in((-.05,.070),(.15,.052)):cyl(b,'Iron',(x,r,z-.13),(x,r,z+.13),.011,7) if 0 else cyl(b,'Iron',(x-.13,r,z),(x+.13,r,z),.011,7);[cyl(b,('Iron2','Red')[k],(x+s*(.082+.030*k),r,z),(x+s*(.108+.030*k),r,z),r-.012*k,16) for s in(-1,1) for k in(0,1)]
def yard3(b):x,z=-1.20,.46;cyl(b,'Bark',(x,0,z),(x,.13,z),.085,14,.078);cyl(b,'Cut',(x,.126,z),(x,.138,z),.074,14);cyl(b,'Wood',(x-.02,.13,z),(x+.10,.36,z+.02),.012,7);fin(b,'Iron',(x+.03,.17,z),(x-.03,.205,z),.045,.012,(0,0,1),.4,g=.0062)
def mstep(b,i,y):r=.500-.09*i;plat(b,('Rock2','Stone')[i%2],(0,y,-.375),r,.050,12);hoop(b,'Lava',(0,y+.016,-.375),r+.003,.010,.01,12)
def moved(b,q,o):join(b,q,V(*o))
def statue(b,y,l):
    if l==1:anvil2(b,(0,y,-.375),2.1);hammer2(b,(.26,y+.015,-.20),(.13,y+.36,-.28),2.0)
    elif l==2:[gem(b,('Rock2','Coal')[i%2],(C(a)*.13,y-.02,-.375+S(a)*.13),(C(a)*.25,y+.16+.04*(i%3),-.375+S(a)*.25),.038) for i,a in enumerate(np.arange(10)*.628)];egg(b,(0,y+.20,-.375),1.45);b.ball((0,y,-.375),(.19,.024,.19),'Lava',m=20)
    else:b.ball((0,y,-.375),(.34,.026,.33),'Lava',m=26);egg(b,(0,y+.19,-.375),1.05);dragon(b,(0,y+.01,-.375),1.0)
def ped(b,x,z,k):
    if k:torchv(b,(x,0,z),1.65)
    else:lathe(b,('Rock2',),(x,0,z),[(0,.085),(.02,.080),(.05,.052),(.15,.048),(.175,.078),(.19,.078),(.19,0)],10);gem(b,('Gem2','Gem3')[x>0],(x,.18,z),(x,.40,z),.046)
def mon1(b,l):
    for s in(-1,1):g=Bag();plant(g,0,0,2.0);join(b,g,(s*1.28,0,-.94))
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Wood','Iron2'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Red','Glow','Gem2'),goods=('Gem','Gem2','Gem3','Gold','Red'),cup='Gold',bowl='Iron',sign=sign,mid=mid,fence=('Iron2','Gold','Iron'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('volcano',N,'Great Forge',('smith','knight','mage','magma'),'#c98a5a','#3a241a'),'volcano')
