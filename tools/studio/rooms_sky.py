"""The insides of the Sky islands buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_sky import N as N0,puff,isle,spire,balloon,windmill,flatbolt,sphere,ringt,lampsky
from build_viking import panel3
N={**N0,'Wall':'#fbf5e8','Floor':'#dfe9f2','Floor2':'#a9cdea','Gap':'#8fb0cc','Teal':'#7fcf8a','Clay':'#f6a8c4','Dado':'#9fcdee','Tile':'#dbe5f0','Tile2':'#b3cfe8','Plank':'#d9b078','Plank2':'#c79a62','Blue':'#5fb0e8','Gem':'#a98ae0'}
SHAPE=dict(hall=dict(kind='bays',R=1.22,r=.42,ph=.88,h=.82),work=dict(kind='round',R=1.36,h=.76),market=dict(kind='round',R=1.46,h=.76),yard=dict(kind='round',R=1.42,h=.20,low=.7),mon=dict(kind='round',R=1.36,h=.60))
def clouds(b,r,off,dy,s,step=.17,seed=1,sl=('Cloud','Cloud','Cloud2')):   # a row of soft clouds along the wall
    q=np.random.RandomState(seed);n=int(r.L*2/step)
    for i in range(n+1):t=-r.L+i*2*r.L/n;x,z,_=r.at(t,off);k=s*(.85+.35*q.rand());b.ball((x,r.hat(t)+dy+.02*q.rand(),z),(k,k*.86,k),sl[i%3],m=16)
def shell(b,r,k,l):
    fl=boards(.15,('Plank','Plank2')) if k=='work' else tiles2(.25 if k!='mon' else .27,('Floor','Floor2') if k!='mon' else ('Tile','Tile2'))
    if k=='yard':r.ground(b,fl,'Gap','Stone2');r.walls(b,'Cloud2','Cloud2');clouds(b,r,-.03,-.02,.125,.155,3);clouds(b,r,.02,-.13,.075,.19,5,('Cloud2','Cloud','Cloud2'));return
    if k=='mon':
        standard(b,r,dict(floor=fl,side='Stone2',wall='Dado',outer='Wall2',edge=('Cloud',.030),base='Gold'));clouds(b,r,-.035,.0,.088,.13,2)
        for i,sl in enumerate(('Red','Orange','Yellow','Green','Roof','Purple')):
            y0=.10+.034*i;r.strip(b,sl,y0,y0+.034,.006)
        [put(b,drawn(lambda b,i=i:puffs2(b,.0,.30+.05*(i%2),.03,.75)),O0,r.at(g*q)) for i,q in enumerate((.95,1.62)) for g in(-1,1)];return
    standard(b,r,dict(floor=fl,side='Stone2',wall='Wall',outer='Wall2',edge=(dict(hall='Roof',work='Roof',market='Pink')[k],.058),base='Gold',dado=('Dado','Gold',.24)));r.strip(b,'Gold',.650,.672,.012)
    P=[q for q in np.arange(-r.L+.1,r.L-.05,.20)];[(lambda x,z,h:b.ball((x,h+.052,z),(.020,)*3,'Gold',m=8))(*(lambda t:(t[0],t[1],r.hat(q)))(r.at(q,-TH/2))) for q in P]
    for q in((.30,1.05,1.62) if k=='work' else (.32,1.0,1.60) if k=='market' else (2*r.bay-r.bend,r.bend)):
        for g in(-1,1):h=min(.80,r.hat(g*q)-.02);put(b,drawn(column2,h),O0,r.at(g*q))
    for g in(-1,1):put(b,drawn(hanging),O0,r.at(g*(r.L-.60)));put(b,drawn(lambda b:puffs2(b,0,.50,.03,.8)),O0,r.at(g*((r.bay+.02) if k=='hall' else 1.33)))
def puffs2(b,x,y,z,s):[b.ball((x+a*s,y+c*s,z),(r*s,r*s*.85,.030*s),'Cloud',m=14) for a,c,r in((0,.012,.070),(.075,-.010,.050),(-.075,-.008,.054),(.13,-.022,.034),(-.13,-.020,.034))]
def column2(b,h):lathe(b,('Wall',),(0,0,.025),[(0,.052),(.03,.050),(.04,.034),(h-.08,.031),(h-.02,.052),(h,.052)],14);[hoop(b,'Gold',(0,y,.025),.038,.016,.01,14) for y in(.075,h-.11)]
def hanging(b):cyl(b,'Gold',(0,.54,0),(0,.56,.12),.007,5);cyl(b,'Gold',(0,.56,.12),(0,.50,.12),.004,4);b.ball((0,.455,.12),(.044,)*3,'Glow',m=14);lathe(b,('Gold',),(0,.485,.12),[(0,.036),(.014,.022),(.028,.006)],12)
def win(b,k):   # a round window with the blue sky in it
    c=V(0,.44,.010);sweep(b,'Gold',[c+V(.108*C(a),.108*S(a),.012) for a in np.linspace(0,2*np.pi,25)],.018,7);b.ball(c,(.102,.102,.006),'Water',(0,0,1),m=20);[b.ball(c+V(x,y,.010),(r,r*.8,.005),'Cloud',(0,0,1),m=10) for x,y,r in((-.03,-.030,.036),(.012,-.022,.042),(.050,-.036,.028))]
def head(b,w,l):   # a cloud behind the pillow
    [cyl(b,'Gold',(s*w,0,.035),(s*w,.22,.035),.016,9) for s in(-1,1)];q=(1.0 if l>1 else .82);[b.ball((x*w,.17+y*q,.030),(r*q,r*q*.95,.036),'Cloud',m=18) for x,y,r in((0,.085,.125),(.55,.045,.095),(-.55,.045,.095),(.95,-.01,.065),(-.95,-.01,.065))];l>1 and flatbolt(b,(0,.27,.075),.055)
    if l>2:   # held up by two balloons
        for s,sl in((-1,'Cloth'),(1,'Pink')):b.ball((s*w,.66,.60),(.082,.096,.082),sl,m=18);lathe(b,('Gold',),(s*w,.555,.60),[(0,.010),(.014,.022)],10);cyl(b,'Rope',(s*w,.555,.60),(s*w,.13,.645),.005,5)
def plant(b,x=0,z=0,s=1):   # a cloud tree in a golden pot
    lathe(b,('Gold',),(x,0,z),[(0,.044*s),(.03*s,.056*s),(.080*s,.066*s),(.092*s,.074*s),(.092*s,.05*s)],16);cyl(b,'Wood',(x,.08*s,z),(x,.20*s,z),.013*s,7);[b.ball((x+a*s,h*s,z+c*s),(r*s,)*3,('Cloud','Pink','Cloud','Cloud2')[i%4],m=14) for i,(a,h,c,r) in enumerate(((0,.27,0,.068),(.055,.225,.012,.048),(-.055,.228,.0,.050),(.01,.225,.05,.046),(-.01,.33,0,.045)))]
def step(b,i,l):r=.47-.07*i;lathe(b,(('Stone2','Wall')[i%2],),(0,.036*i,-.70),[(0,r),(.036,r),(.036,0)],34);hoop(b,'Gold',(0,.036*i+.012,-.70),r+.003,.010,.01,34)
def throne(b,y,l):   # a seat of clouds with golden wings
    z=-.80;[b.ball((x,y+h,z+c),(r,r*.82,r),'Cloud',m=18) for x,h,c,r in((-.09,.055,.03,.085),(.09,.055,.03,.085),(0,.05,.055,.085),(-.12,.06,-.06,.075),(.12,.06,-.06,.075))];b.ball((0,y+.125,z),(.125,.030,.105),'Cloth',m=18);[b.ball((s*.155,y+.165,z+.01),(.042,.042,.095),'Cloud',m=14) for s in(-1,1)]
    A=np.linspace(0,np.pi,15);P=[V(.135*C(a),y+.30+.135*S(a),z-.12) for a in A];P=[V(.135,y+.09,z-.12)]+P+[V(-.135,y+.09,z-.12)];n=len(P);b.put(np.array([V(0,y+.26,z-.108)]+[p+V(0,0,.006) for p in P]),np.tile(V(0,0,1.),(n+1,1)),np.array([[0,1+i,1+(i+1)%n] for i in range(n)]),'Roof');sweep(b,'Gold',P,.019,8);flatbolt(b,(0,y+.30,z-.095),.075)
    for s in(-1,1):[fin(b,('White','Cloud2')[i%2],(s*.13,y+.40-.05*i,z-.13),(s*(.36-.045*i),y+.50-.085*i,z-.13),.040,.012,(0,0,1),.5,g=.0068) for i in range(4)]
    b.ball((0,y+.475,z-.115),(.030,)*3,'Gold',m=12)
cl=lambda u,v:np.minimum.reduce([np.hypot(u-a,v-e)-q for a,e,q in((-.030,-.008,.024),(0,.010,.032),(.030,-.008,.024))])
def flag(b,x,s):banner2(b,(x,.62,-1.095),.165,.34,('Cloth','Pink')[s>0],cl)
def top(b,x,y,z):[b.ball((x+a,y+h,z+.01),(r,r*.85,r*.9),'Cloud',m=16) for a,h,r in((0,.055,.095),(.12,.035,.075),(-.12,.035,.075),(.22,.02,.052),(-.22,.02,.052))]
def table(b,x,z,w,d,h=.128):slab(b,'White',(x-w,h-.008,z-d),(x+w,h+.014,z+d));slab(b,'Cloth',(x-w-.003,h+.004,z-d*.55),(x+w+.003,h+.0165,z+d*.55));[lathe(b,('Gold',),(x+a*w*.8,0,z+c*d*.84),[(0,.020),(.02,.011),(h-.02,.010),(h,.018)],8) for a in(-1,1) for c in(-1,1)]
def stool(b,x,z):[b.ball((x+a,.036,z+c),(.036,.034,.036),'Cloud',m=11) for a,c in((-.024,0),(.024,.008),(0,-.022),(.0,.026))];b.ball((x,.066,z),(.046,.012,.046),('Cloth','Pink')[z>.1],m=12)
def light(b,x,z):lampsky(b,(x,0,z),1.75)
def pillar(b,x,z):lathe(b,('Wall',),(x,0,z),[(0,.062),(.03,.060),(.04,.040),(.42,.034),(.45,.056),(.47,.056)],14);[hoop(b,'Gold',(x,y,z),.0425,.018,.01,14) for y in(.10,.37)];[b.ball((x+a,.50+h,z+c),(r,r*.85,r),'Cloud',m=12) for a,h,c,r in((0,.02,0,.058),(.05,0,.01,.042),(-.05,0,-.01,.042),(0,0,.045,.040))]
def hall1(b):   # a telescope
    x,z=1.14,-.98;[cyl(b,'Wood',(x+C(a)*.075,0,z+S(a)*.075),(x,.22,z),.009,6) for a in(.5,2.6,4.7)];d=V(-.55,.62,.42);d/=np.linalg.norm(d);o=V(x,.235,z);cyl(b,'Roof',o-d*.10,o+d*.10,.028,14,.034);cyl(b,'Gold',o+d*.10,o+d*.118,.040,14);cyl(b,'Gold',o-d*.15,o-d*.10,.020,12);b.ball(o+d*.119,(.032,.032,.006),'Water',d,m=12)
def hall2(b):pass
def hall3(b):q=Bag();lathe(q,('Wall',),(0,0,0),[(0,.078),(.02,.074),(.05,.040),(.13,.036),(.155,.062),(.17,.062),(.17,0)],14);sphere(q,(0,.275,0),.095);join(b,q)
def forge(b,x,z):   # a forge fed by lightning
    lathe(b,('Stone',),(0,0,0),[(0,.190),(.10,.172),(.135,.185),(.155,.165),(.155,0)],24);hoop(b,'Gold',(0,.108,0),.182,.018,.012,24);b.ball((0,.158,0),(.130,.026,.130),'Fire',m=18);[fire(b,('Fire','Core')[i%2],(-.05+.05*i,.15,.03),(-.045+.055*i,.30-.03*abs(i-1),.03),.034,(.01,0,0)) for i in range(3)];[cyl(b,'Gold',(s*.165,.10,-.08),(s*.120,.46,-.05),.013,7) for s in(-1,1)];spire(b,0,.46,-.04,.155,.24);[b.ball((a*1.2,.86+h,-.04),(r,r*.85,r),'Cloud',m=14) for a,h,r in((0,.03,.072),(.07,0,.052),(-.07,0,.054))];flatbolt(b,(0,.80,.045),.065)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));[cyl(b,sl,(-1.36,.036,-.60+.078*i),(-1.17,.036,-.58+.078*i),.036,12) for i,sl in enumerate(('Cloth','Pink','Yellow'))];[cyl(b,'Cut',(-1.172,.036,-.58+.078*i),(-1.165,.036,-.58+.078*i),.012,8) for i in range(3)]
def work2(b):   # a propeller that is almost ready
    x,z=1.30,.12;[cyl(b,'Wood',(x+.03,0,z+s*.10),(x,.33,z),.012,7) for s in(-1,1)];cyl(b,'Wood',(x+.13,0,z),(x,.33,z),.011,7);b.ball((x-.03,.33,z),(.030,.030,.030),'Gold',m=12)
    for i in range(3):a=.5+i*2.094;d=V(0,S(a),C(a));fin(b,('Cloth','Red','Yellow')[i],V(x-.03,.33,z)+d*.02,V(x-.03,.33,z)+d*.185,.044,.012,(1,0,.25),.35,g=.0062)
def work3(b):   # a kite glider on a stand
    x,z=1.30,.62;cyl(b,'Wall2',(x,0,z),(x,.40,z),.014,8);g=Bag();windmill(g,0,0,0,.17);join(b,turned(g,O0,(x-.02,z,-np.pi/2)),(0,.40,0))
def jar(b,x,z):   # balloons tied to a basket
    block(b,(x,.045,z),(.055,.045,.055),'Wicker',6);[(b.ball((x+C(a)*.055,.29+.05*i,z+S(a)*.05),(.044,.052,.044),('Red','Yellow','Green')[i],m=14),cyl(b,'Rope',(x,.08,z),(x+C(a)*.055,.245+.05*i,z+S(a)*.05),.003,4)) for i,a in enumerate((0,2.1,4.2))]
def sign(b):balloon(b,(0,.545,-1.02),.105,'Cloth','Cloth2')
def mid(b,x,z):   # a little island on a table
    lathe(b,('Wall',),(x,0,z),[(0,.060),(.02,.055),(.04,.028),(.085,.028),(.10,.095),(.112,.095),(.112,0)],18);hoop(b,'Gold',(x,.098,z),.097,.012,.01,18);isle(b,(x,.185,z),.055);g=Bag();lathe(g,('Wall',),(0,0,0),[(0,.022),(.040,.020)],10);lathe(g,('Roof',),(0,.038,0),[(0,.030),(.045,.002)],10);join(b,g,(x,.200,z))
def shieldw(b,z,i):b.ball((1.418,.345,z),(.024,.098,.098),('Roof','Pink')[i],(-1,0,0),m=20);sweep(b,'Gold',[V(1.41,.345+.098*C(a),z+.098*S(a)) for a in np.linspace(0,2*np.pi,21)],.010,6);g=drawn(flatbolt,(0,0,0),.055);join(b,turned(g,O0,(1.390,z,-np.pi/2)),(0,.345,0))
def yard1(b):   # wings with a bolt
    [fin(b,('White','Cloud2')[i%2],(s*.05,.42-.035*i,-1.06),(s*(.34-.055*i),.52-.085*i,-1.06),.042,.012,(0,0,1),.5,g=.0068) for i in range(4) for s in(-1,1)];b.ball((0,.40,-1.05),(.075,.075,.022),'Roof',m=20);flatbolt(b,(0,.40,-1.018),.050);cyl(b,'Gold',(0,0,-1.07),(0,.34,-1.07),.014,8)
def yard2(b):   # rings to jump through
    for z,h in((-.06,.20),(.20,.28)):g=Bag();ringt(g,(0,h,0),.105);join(b,turned(g,O0,(-1.25,z,np.pi/2)))
def yard3(b):puff(b,(-1.20,.055,.50),1.0,'Cloud',4);b.ball((-1.20,.17,.50),(.062,.075,.062),'Yellow',m=14)
def mstep(b,i,y):r=.500-.09*i;plat(b,('Stone2','Wall')[i%2],(0,y,-.375),r,.050,34);hoop(b,'Gold',(0,y+.016,-.375),r+.003,.012,.01,34)
def statue(b,y,l):
    z=-.375
    if l==1:lathe(b,('Wall',),(0,y,z),[(0,.095),(.03,.085),(.05,.055),(.20,.050),(.22,.088),(.245,.094),(.245,0)],20);hoop(b,'Gold',(0,y+.222,z),.092,.014);flatbolt(b,(0,y+.41,z),.165)
    else:s=1 if l==2 else 1.14;lathe(b,('Wall',),(0,y,z),[(0,.15*s),(.03,.14*s),(.06,.08*s),(.14,.07*s),(.165,.115*s),(.185,.12*s),(.185,0)],22);puff(b,(0,y+.22,z),1.1*s,'Cloud',2);sphere(b,(0,y+.22+.23*s,z),.205*s)
    if l>2:[(puff(b,(g*.40,y+.03,z+.05),.75,'Cloud',3+g),isle(b,(g*.40,y+.34+.03*g,z+.02),.055),b.ball((g*.40,y+.39+.03*g,z+.02),(.026,)*3,'Glow',m=12)) for g in(-1,1)]
def ped(b,x,z,k):
    if k:lampsky(b,(x,0,z),1.9)
    else:lathe(b,('Wall',),(x,0,z),[(0,.075),(.02,.070),(.05,.040),(.16,.036),(.185,.066),(.20,.066),(.20,0)],16);hoop(b,'Gold',(x,.188,z),.068,.010,.01,16);spire(b,x,.21,z,.038,.12,'Roof');cyl(b,'Wall2',(x,.20,z),(x,.215,z),.036,14)
def mon1(b,l):[plant(b,s*1.28,-.94,1.6) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('White','Gold'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Pink','Glow','Cloth'),goods=('Pink','Yellow','Cloth','Green','Gold'),cup='Gold',bowl='Gold',sign=sign,mid=mid,fence=('White','Gold','Rope'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('sky',N,'Sky Palace',('pilot','cloud','storm','thunder'),'#f7cfae','#e8c76a'),'sky')
