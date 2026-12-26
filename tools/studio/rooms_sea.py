"""The insides of the Undersea buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_sea import N as N0,shellup,fan as fan2,half,bubbles,kelp,jelly,pearl,lampsea,seahorse,trident
from build_viking import panel3
from ships_sea import port,coral,star
from plants import rock
N={**N0,'Leaf':'#3fa56a','Wall':'#f7dcc8','Floor':'#efe0c0','Floor2':'#b9dcd2','Gap':'#8fb3a8','Teal':'#3fa56a','Clay':'#ef7f78','Dado':'#7fc6c4','Tile':'#efdcae','Tile2':'#e2cb98','Plank':'#b08a68','Blue':'#2f9fae','Gem':'#d69aec','Brass2':'#d2952e'}
sc=lambda n,h:(lambda a:h*abs(C(a*n))-h*.5)
SHAPE=dict(hall=dict(kind='bays',R=1.22,r=.42,ph=.88,h=.82,wave=sc(9,.075)),work=dict(kind='round',R=1.36,h=.74),market=dict(kind='round',R=1.46,h=.74,wave=sc(7,.050)),yard=dict(kind='round',R=1.42,h=.16,low=.8),mon=dict(kind='round',R=1.36,h=.66,wave=sc(8,.110)))
def ribs2(b,r,sl,step,rr,n=None):   # raised lines up the wall, like on a shell
    n=n or int(r.L*2/step)
    for i in range(n+1):
        q=-r.L+.03+i*(2*r.L-.06)/n
        if min([abs(abs(q)-c) for c in r.corners]+[9])>.05:x,z,_=r.at(q,.0);cyl(b,sl,(x,0,z),(x,r.hat(q)-.02,z),rr*.7,6,rr)
def shell(b,r,k,l):
    if k=='yard':   # a ring of coral, kelp and rocks on the sand
        r.ground(b,tiles2(.27,('Tile','Tile2')),'Gap','Stone2');r.walls(b,'Stone2','Stone2');n=int(r.L*2/.21)
        for i in range(n+1):
            q=-r.L+i*2*r.L/n;x,z,_=r.at(q,.02);j=i%4
            if j==0:coral(b,(x,.10,z),1.75,('Coral','Coral3','Coral2')[i//4%3],i+1,5);rock(b,V(x,.07,z),.10,'Stone2',i+2)
            elif j==2:rock(b,V(x,.07,z),.105,'Stone',i+2);kelp(b,(x,.06,z),.40+.08*(i%3),1.2,6,ph=i)
            else:rock(b,V(x,.08,z),.125+.014*(i%3),('Stone2','Stone')[j==1],i+2)
        return
    if k=='work':   # inside a diver's helmet
        standard(b,r,dict(floor=boards(.15,('Plank','Wood')),side='Iron2',wall='Brass',outer='Brass',edge=('Brass2',.060),base='Iron2'));[r.strip(b,'Iron2',y,y+.045,.012) for y in(.27,.615)];n=int(r.L*2/.15)
        for i in range(n+1):
            q=-r.L+i*2*r.L/n
            for y in(.292,.637):
                if y<r.hat(q)-.05:x,z,_=r.at(q,.014);b.ball((x,y,z),(.013,)*3,'Gold',m=7)
        [put(b,drawn(lambda b:(cyl(b,'Iron2',(0,0,.03),(0,r.hat(g*q)-.02,.03),.026,9),lathe(b,('Brass2',),(0,.44,.03),[(0,.034),(.03,.034)],10))),O0,r.at(g*q)) for q in(.32,1.62) for g in(-1,1)]
    elif k=='mon':   # inside a giant scallop
        standard(b,r,dict(floor=tiles2(.27,('Tile','Tile2')),side='Stone2',wall='Fan',outer='Fan2',edge=('Fan2',.048),base='Gold'));ribs2(b,r,'Fan2',.21,.024)
    else:
        standard(b,r,dict(floor=tiles2(.25),side='Stone2',wall='Wall',outer='Wall2',edge=('Shell2',.058),base='Gold',**(dict(dado=('Dado','Gold',.24)) if k=='hall' else {})));r.strip(b,'Shell2' if k=='market' else 'Gold',.590,.612,.012);ribs2(b,r,'Shell' if k=='hall' else 'Wall2',.24,.020)
    if k!='work':
        for q in((r.bay-.24,r.bay+.24) if k=='hall' else (r.L-1.0,)):
            for g in(-1,1):put(b,drawn(lambda b:star(b,(0,.46,.030),(0,0,1),.040,('Star','Coral')[g>0])),O0,r.at(g*q))
    for g in(-1,1):put(b,drawn(hang),O0,r.at(g*(r.L-.60)))
def hang(b):cyl(b,'Gold',(0,.56,0),(0,.58,.12),.008,5);cyl(b,'Gold',(0,.58,.12),(0,.54,.12),.004,4);jelly(b,(0,.50,.12),.95)
def win(b,k):port(b,(0,.44,.022),(0,0,1),.095 if k!='work' else .110)
def head(b,w,l):   # a clam opens behind the pillow
    [cyl(b,'Gold',(s*w,0,.035),(s*w,.20,.035),.016,9) for s in(-1,1)];fan2(b,(0,.11,.045),(.20,.255,.275)[l-1],n=7,th=.020,sl=('Shell','Shell2') if l<3 else ('Fan','Fan2'));pearl(b,(0,.145,.085),.034)
    if l>2:[(cyl(b,'Gold',(s*w,.12,.645),(s*w,.36,.645),.010,7),pearl(b,(s*w,.385,.645),.032)) for s in(-1,1)]
def plant(b,x=0,z=0,s=1):   # coral in a shell pot
    lathe(b,('Shell','Shell2'),(x,0,z),[(0,.044*s),(.03*s,.056*s),(.075*s,.070*s),(.09*s,.076*s),(.09*s,.05*s)],16,1);coral(b,(x,.075*s,z),1.75*s,('Coral','Coral2')[x>0],3,6);kelp(b,(x-.02*s,.07*s,z-.02*s),.30*s,.8*s,5)
def step(b,i,l):r=.47-.07*i;lathe(b,(('Stone2','Wall')[i%2],),(0,.036*i,-.70),[(0,r),(.036,r),(.036,0)],34);hoop(b,'Gold',(0,.036*i+.012,-.70),r+.003,.010,.01,34)
def throne(b,y,l):   # an open shell with a pearl on top
    z=-.80;lathe(b,('Shell','Shell2'),(0,y,z),[(0,.105),(.05,.125),(.10,.150),(.108,.150),(.108,0)],24,2);b.ball((0,y+.120,z),(.128,.028,.112),'Cloth',m=18);fan2(b,(0,y+.09,z-.115),.34,n=9,th=.026,sl=('Fan','Fan2'),lean=.02)
    for s in(-1,1):shellup(b,s*.165,y+.10,z+.05,.042,.12,3,('Shell2','Shell'));lathe(b,('Wall',),(s*.165,y,z+.05),[(0,.040),(.10,.034),(.105,.046),(.112,.046)],14)
    pearl(b,(0,y+.47,z-.07),.042);star(b,(0,y+.29,z-.050),(0,0,1),.050)
tri=lambda u,v:np.minimum.reduce([np.maximum(abs(u)-.007,abs(v)-.050),np.maximum(abs(u)-.036,abs(v-.006)-.007),*[np.maximum(abs(u-s*.030)-.007,abs(v-.027)-.024) for s in(-1,1)]])
def flag(b,x,s):banner2(b,(x,.60,-1.090),.165,.33,('Cloth','Coral')[s>0],tri)
def top(b,x,y,z):fan2(b,(x,y,z+.02),.20,n=7,th=.020,sl=('Shell','Shell2'));[pearl(b,(x+s*.24,y+.028,z+.06),.030) for s in(-1,1)]
def table(b,x,z,w,d,h=.128):slab(b,'White',(x-w,h-.008,z-d),(x+w,h+.014,z+d));slab(b,'Cloth',(x-w-.003,h+.004,z-d*.55),(x+w+.003,h+.0165,z+d*.55));[coral_leg(b,x,z+c*d*.62,w,h) for c in(-1,1)]
def coral_leg(b,x,z,w,h):cyl(b,'Coral',(x,0,z),(x,h*.55,z),.022,8,.018);[cyl(b,'Coral',(x,h*.45,z),(x+s*w*.6,h-.005,z),.014,7,.011) for s in(-1,1)]
def stool(b,x,z):lathe(b,('Shell','Shell2'),(x,0,z),[(0,.030),(.03,.036),(.058,.052),(.062,.052),(.062,0)],16,1);b.ball((x,.066,z),(.047,.012,.047),'Cloth',m=12)
def light(b,x,z):lampsea(b,(x,0,z),1.75)
def pillar(b,x,z):lathe(b,('Wall',),(x,0,z),[(0,.062),(.03,.060),(.04,.040),(.40,.034),(.43,.056),(.45,.056)],14);[hoop(b,'Gold',(x,y,z),.0425,.018,.01,14) for y in(.10,.36)];shellup(b,x,.45,z,.062,.17,4,('Shell2','Shell'))
def hall1(b):   # a chest that was found on the sea floor
    chest2(b,1.14,-.98,1.05);star(b,(1.02,.02,-.86),(0,1,.2),.036,'Coral')
def hall2(b):pass
def hall3(b):q=Bag();lathe(q,('Stone',),(0,0,0),[(0,.085),(.02,.080),(.05,.050),(.10,.050),(.125,.075),(.135,.075),(.135,0)],16);seahorse(q,(0,.12,0),.62,'Gold',1);join(b,q)
def forge(b,x,z):   # a hot spring in the rocks, under a diving bell
    block(b,(0,.085,0),(.180,.088,.150),'Stone2',8);b.ball((0,.175,.01),(.125,.028,.100),'Fire',m=16);[b.ball((-.055+.055*i,.21,.02),(.034,.055-.008*abs(i-1),.034),('Fire','Core')[i%2],m=12) for i in range(3)];[cyl(b,'Iron2',(s*.155,.15,-.08),(s*.140,.42,-.06),.014,7) for s in(-1,1)];lathe(b,('Brass',),(0,.40,-.03),[(0,.200),(.03,.205),(.05,.185),(.16,.155),(.24,.085),(.26,.040)],22);hoop(b,'Iron2',(0,.405,-.03),.207,.022,.012,22);port(b,(0,.505,.143),(0,.25,1),.042);cyl(b,'Iron2',(0,.65,-.03),(0,.74,-.03),.030,10);bubbles(b,(0,.78,-.03),5,1.0,3)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));keg(b,(-1.32,.062,-.52),.055,.062);star(b,(-1.32,.130,-.52),(0,1,.2),.042);crate2(b,(-1.26,0,-.36),.058,('Pearl','Coral2'),.2)
def work2(b):   # a small submarine that is being built
    x,z=1.24,.14;[cyl(b,'Wood',(x-.075,.020,z+q),(x+.075,.020,z+q),.020,7) for q in(-.09,.09)];b.ball((x,.115,z),(.082,.082,.180),'Coral3',m=24);port(b,(x-.076,.125,z+.02),(-1,.1,0),.034);port(b,(x-.058,.12,z+.112),(-.9,.1,.4),.024);lathe(b,('Coral3',),(x,.178,z-.01),[(0,.044),(.045,.038),(.048,.048),(.060,.048),(.060,0)],16);[fin(b,'Brass2',(x,.115,z-.16),(x,.115+.062*q,z-.225),.024,.009,(1,0,0),.5) for q in(-1,1)]
def work3(b):   # a diving suit helmet on a stand
    x,z=1.31,.64;cyl(b,'Iron2',(x,0,z),(x,.22,z),.016,8);lathe(b,('Iron2',),(x,0,z),[(0,.080),(.018,.076),(.018,0)],14);lathe(b,('Brass',),(x,.21,z),[(0,.085),(.022,.088),(.035,.070)],18);b.ball((x,.315,z),(.082,.084,.082),'Brass',m=22);port(b,(x-.072,.320,z),(-1,.05,0),.040)
def jar(b,x,z):lathe(b,('Fan','Fan2'),(x,0,z),[(0,.040),(.05,.068),(.11,.062),(.145,.036),(.17,.048),(.17,.03)],18,1);[pearl(b,(x+C(a)*.018,.180,z+S(a)*.018),.020) for a in(0,2.1,4.2)]
def sign(b):fan2(b,(0,.42,-1.07),.165,n=7,th=.018,sl=('Fan','Fan2'));pearl(b,(0,.455,-1.03),.042)
def mid(b,x,z):   # pearls in a clam
    lathe(b,('Stone',),(x,0,z),[(0,.070),(.02,.064),(.05,.040),(.07,.040)],16);half(b,(x,.150,z+.01),.110,.080,True,'Fan');[pearl(b,(x+a,.150,z+c),r) for a,c,r in((0,.02,.036),(-.052,0,.024),(.052,.01,.026),(.02,.062,.020))]
def shieldw(b,z,i):b.ball((1.418,.33,z),(.024,.098,.098),('Cloth','Coral')[i],(-1,0,0),m=20);sweep(b,'Gold',[V(1.41,.33+.098*C(a),z+.098*S(a)) for a in np.linspace(0,2*np.pi,21)],.010,6);star(b,(1.392,.33,z),(-1,0,0),.050)
def yard1(b):   # the open jaw of a sea monster
    for s in(-1,1):
        P=smooth([V(s*.28,-.02,-1.06),V(s*.32,.20,-1.06),V(s*.24,.42,-1.06),V(0,.50,-1.06)],14);rod(b,'Tooth',P,list(np.linspace(.036,.026,14)),.0078)
        for i in range(3,13,2):o=V(*P[i]);d=V(-s*.9,-.35 if i>7 else -.05,0);d/=np.linalg.norm(d);fin(b,'White',o+d*.018,o+d*.082,.021,.014,(0,0,1),.45,g=.0060)
    g=drawn(trident,(0,0,0),.24,.75);join(b,g,(0,0,-1.05))
def yard2(b):   # a giant clam with a pearl to lift
    half(b,(-1.24,.10,.02),.135,.090,True,'Fan');half(b,(-1.24,.180,-.080),.135,.085,False,'Fan',tilt=1.12);pearl(b,(-1.24,.125,.035),.062)
def yard3(b):coral(b,(-1.20,0,.50),2.0,'Coral3',4,7);star(b,(-1.10,.02,.58),(0,1,.2),.045)
def mstep(b,i,y):r=.500-.09*i;plat(b,('Stone2','Stone')[i%2],(0,y,-.375),r,.050,34);hoop(b,'Gold',(0,y+.016,-.375),r+.003,.012,.01,34)
def statue(b,y,l):
    z=-.375
    if l==1:rock(b,(0,y+.045,z),.15,'Stone2',5);trident(b,(0,y+.05,z),.38,1.0);star(b,(.11,y+.115,z+.10),(.4,.8,.5),.045);coral(b,(-.24,y,z+.12),1.5,'Coral',2,6)
    elif l==2:half(b,(0,y+.150,z+.03),.270,.150,True,'Shell');half(b,(0,y+.285,z-.18),.270,.140,False,'Shell',tilt=1.10);pearl(b,(0,y+.215,z+.05),.125)
    else:
        lathe(b,('Wall',),(0,y,z),[(0,.15),(.03,.14),(.06,.075),(.16,.065),(.18,.10)],24);half(b,(0,y+.285,z),.200,.120,True,'Shell');pearl(b,(0,y+.335,z+.01),.118);[seahorse(b,(s*.275,y-.01,z+.05),.92,'Gold',-s) for s in(-1,1)]
def ped(b,x,z,k):
    if k:lampsea(b,(x,0,z),1.9)
    else:lathe(b,('Wall',),(x,0,z),[(0,.075),(.02,.070),(.05,.040),(.15,.036),(.175,.066),(.19,.066),(.19,0)],16);shellup(b,x,.19,z,.062,.17,4,('Coral3','Shell') if x<0 else ('Shell2','Shell'))
def mon1(b,l):[(coral(b,(s*1.27,0,-.93),2.3,('Coral','Coral3')[s>0],3+s,7),kelp(b,(s*1.36,0,-.80),.42,1.1,6,ph=s)) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Cloth','Gold'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Coral2','Glow','Glass'),goods=('Pearl','Coral','Coral2','Star','Fan'),cup='Gold',bowl='Shell2',sign=sign,mid=mid,fence=('Coral','Pearl','Rope'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('sea',N,'Shell Palace',('diver','coral','king','shark'),'#c98a5a','#4a2a1c'),'sea')
