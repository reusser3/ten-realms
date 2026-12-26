"""The insides of the Viking buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_viking import N as N0,shield,drake,fires,barrels,rstone,helm,fishline,runes
from plants import rock
N={**N0,'Floor':'#9a7048','Floor2':'#875f3a','Gap':'#46301e','Teal':'#8fe0f5','Gem':'#8fe0f5','Clay':'#8f6248','Wall3':'#9a6c44','Tile':'#8f938f','Tile2':'#7d827e','Mead':'#e8a23a','Water':'#4f9fb8'}
SHAPE=dict(hall=dict(kind='rect',w=1.14,d=1.48,gable=.50,h=.68,cut=.95),work=dict(kind='rect',w=1.20,d=1.20,gable=.42,h=.68),market=dict(kind='rect',w=1.34,d=1.18,gable=.40,h=.68),yard=dict(kind='round',R=1.46,h=.50),mon=dict(kind='round',R=1.38,h=.70))
def shell(b,r,k,l):
    if k=='yard':   # a ring of pointed logs
        r.ground(b,boards(.16),'Gap','Trim');n=int(r.L*2/.088)
        for i in range(n+1):
            q=-r.L+i*2*r.L/n;x,z,a=r.at(q,-.035);h=r.hat(q)+.05*S(i*2.4);cyl(b,('Bark','Wood')[i%3==0],(x,-.06,z),(x,h,z),.046,9);cyl(b,'Cut',(x,h,z),(x,h+.07,z),.046,9,.003)
        [r.tube(b,'Trim',.015,.02,y,6) for y in(.14,.32)];[put(b,drawn(lambda b,i=i:shield(b,(0,.27,.03),(0,0,1),.070,('Red','Gold','Blue')[i%3],'Cloth2' if i%3!=1 else 'Trim')),O0,r.at(g*q)) for i,q in enumerate((1.10,2.55)) for g in(-1,1)];return
    if k=='mon':   # stones in a ring
        standard(b,r,dict(floor=tiles2(.27,('Tile','Tile2')),side='Stone2',wall='Stone2',edge=('Stone',.050),base='Stone2'));m=int(r.L*2/.26)
        for i in range(m):q=-r.L+(i+.5)*2*r.L/m;h=r.hat(q);put(b,drawn(lambda b:block(b,(0,h*.5-.01,.0),(.112,h*.5-.025,.028),('Stone','Stone2')[0] if i%3 else 'Stone',6) if i%4!=1 else None),O0,r.at(q))
        [put(b,drawn(lambda b:runes(b,(0,.40,.036),.95,(0,0,1),2)),O0,r.at(g*q)) for q in(1.55,2.45) for g in(-1,1)];return
    standard(b,r,dict(floor=boards(.16),wall='Trim',outer='Wall',edge=('Roof' if k!='work' else 'Shingle',.056),base='Trim'));C1=[g*c for c in r.corners for g in(-1,1)];n=int(r.L*2/.105)   # upright logs
    for i in range(n):
        q=-r.L+(i+.5)*2*r.L/n
        if min([abs(q-c) for c in C1]+[9])>.03:x,z,a=r.at(q,.0);cyl(b,('Wall','Wall3','Wall')[(i*5)%3],(x,0,z),(x,r.hat(q)-.02,z),.050,8)
    zb=r.back+.055;w=r.w;H0=r.h;G=r.h+r.gable;cyl(b,'Trim',(-w,H0-.02,zb),(w,H0-.02,zb),.026,8);[cyl(b,'Trim',(s*w,H0-.02,zb-.0),(s*.02,G-.03,zb),.026,8) for s in(-1,1)];cyl(b,'Trim',(0,H0,zb),(0,G-.05,zb),.020,8)
    [cyl(b,'Trim',(s*w*1.02,H0-.03,r.back-.03),(-s*.07,G+.09,r.back-.03),.028,8) for s in(-1,1)];put(b,drawn(lambda b:drake(b,(0,0,0),.62,0)),O0,(0,r.back+.0,0)) if 0 else join(b,drawn(lambda b:drake(b,(0,G-.02,r.back+.02),.80,0)))
    for g in(-1,1):
        [put(b,drawn(lambda b,i=i:shield(b,(0,.40,.055),(0,0,1),.078,('Red','Blue','Gold')[i%3],'Cloth2' if i%3<2 else 'Trim')),O0,r.at(g*q)) for i,q in enumerate((r.w+.42,r.w+.80) if k!='hall' else (r.w+1.62,)) if r.hat(q)>.5]
        x,z,_=r.at(g*(r.w+.02),.04);cyl(b,'Trim',(x,0,z),(x,H0,z),.034,9)
def win(b,k):bigpane(b,0,.43,.095,.060)
def beast(b,s,h,w):drake(b,(s*w,h,.035),.62,0)
def head(b,w,l):
    [cyl(b,'Trim',(s*w,0,.035),(s*w,.27,.035),.021,9) for s in(-1,1)];slab(b,'Wood',(-w,.06,.022),(w,.25,.048));[beast(b,s,.27,w) for s in(-1,1)] if l>1 else None;shield(b,(0,.235,.055),(0,0,1),.070,'Red');b.ball((0,.140,.50),(w*.95,.030,.15),'Fur',m=18)
def plant(b):keg(b,(0,.062,0),.055,.062);keg(b,(.0,.155,.0),.038,.036) if 0 else b.ball((0,.128,0),(.045,.006,.045),'Mead',m=12)
def step(b,i,l):w=.46-.07*i;slab(b,('Wood','Trim')[i%2],(-w,.036*i,-1.09),(w,.036*(i+1),-.42-.06*i));[slab(b,'Gap',(-w,.036*(i+1)-.001,-.55-.13*j-.002),(w,.036*(i+1)+.0008,-.55-.13*j+.002)) for j in range(4)]
def throne(b,y,l):
    z=-.80;block(b,(0,y+.065,z),(.145,.065,.115),'Wood',8);b.ball((0,y+.138,z),(.140,.026,.110),'Fur',m=18);[b.ball((-.09+.06*i,y+.125,z+.112),(.036,.034,.020),'Fur',m=9) for i in range(4)]
    for s in(-1,1):slab(b,'Trim',(s*.158-.020,y,z-.115),(s*.158+.020,y+.21,z+.11));cyl(b,'Trim',(s*.150,y,z-.13),(s*.150,y+.43,z-.13),.024,9);drake(b,(s*.150,y+.43,z-.13),.85,0);b.ball((s*.158,y+.225,z+.09),(.028,)*3,'Gold',m=10)
    slab(b,'Wood',(-.135,y+.10,z-.150),(.135,y+.43,z-.115));shield(b,(0,y+.31,z-.105),(0,0,1),.095,'Red')
kn=lambda u,v:np.minimum.reduce([abs(np.hypot(u,v)-.040)-.007,*[np.maximum(abs(u*C(a)+v*S(a))-.006,abs(-u*S(a)+v*C(a))-.036) for a in(0,1.571)]])
def flag(b,x,s):banner2(b,(x,.60,-1.050),.165,.32,('Red','Blue')[s>0],kn)
def top(b,x,y,z):[panel(b,'Roof',(x,y+.13,z-.11),(x+s*.31,y-.005,z-.11),V(0,0,.25),.020) for s in(-1,1)];tri2(b,x,y,z+.10,.27,.115);[cyl(b,'Trim',(x+s*.31,y-.01,z+.145),(x-s*.035,y+.165,z+.145),.014,7) for s in(-1,1)]
def tri2(b,x,y,z,w,h):b.put(np.array([V(x-w,y,z),V(x+w,y,z),V(x,y+h,z)]),np.tile(V(0,0,1.),(3,1)),np.array([[0,1,2]]),'Wood')
def table(b,x,z,w,d,h=.130):slab(b,'Wood',(x-w,h-.010,z-d),(x-.004,h+.014,z+d));slab(b,'Plank',(x+.004,h-.010,z-d),(x+w,h+.014,z+d));[cyl(b,'Trim',(x+a*w*.85,0,z+c*d*.80),(x+a*w*.35,h,z+c*d*.80),.015,7) for a in(-1,1) for c in(-1,1)]
def stool(b,x,z):cyl(b,'Bark',(x,0,z),(x,.064,z),.050,12,.046);b.ball((x,.066,z),(.052,.014,.052),'Fur',m=12)
def light(b,x,z):fires(b,(x,0,z),2.0)
def pillar(b,x,z):cyl(b,'Trim',(x,0,z),(x,.50,z),.040,10,.034);[cyl(b,'Gold',(x,q,z),(x,q+.016,z),.043,10) for q in(.08,.40)];drake(b,(x,.50,z),1.05,0)
def hall1(b):barrels(b,(1.20,0,-1.00));keg(b,(1.05,.052,-.98),.045,.052)
def hall2(b):   # antlers over the throne
    for s in(-1,1):P=[V(s*.03,.82,-1.04),V(s*.12,.84,-1.03),V(s*.22,.92,-1.03),V(s*.25,1.02,-1.04)];rod(b,'Bone',smooth(P,8),list(np.linspace(.020,.006,8)),.0062);[cyl(b,'Bone',V(s*q,h,-1.03),V(s*(q+.02),h+.075,-1.02),.009,6,.002) for q,h in((.12,.845),(.18,.885))]
    b.ball((0,.82,-1.05),(.055,.055,.022),'Trim',m=14)
def hall3(b):rstone(b,(0,0,.02),.085,.38,4,3,.9)
def forge(b,x,z):
    block(b,(x,.085,z),(.185,.088,.150),'Stone2',8);b.ball((x,.175,z+.02),(.130,.030,.100),'Fire',m=16);[fire(b,('Fire','Core')[i%2],(x-.05+.05*i,.17,z+.04),(x-.05+.055*i,.31-.03*abs(i-1),z+.04),.034,(.01,0,0)) for i in range(3)];[cyl(b,'Stone',(x+s*.155,.15,z-.09),(x+s*.13,.40,z-.09),.030,9) for s in(-1,1)];lathe(b,('Stone2',),(x,.38,z-.05),[(0,.205),(.03,.200),(.16,.085),(.40,.065),(.402,.085),(.44,.085)],18);puffs(b,'Steam',[(x,.89,z-.05,.046),(x-.05,.97,z-.05,.060)],.03,.0100)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));keg(b,(-1.32,.062,-.52),.055,.062);crate2(b,(-1.26,0,-.36),.058,('Iron','Gold'),.2)
def work2(b):   # a shield that is being painted
    x,z=1.22,.12;[cyl(b,'Wood',(x+.05,0,z+s*.11),(x+.03,.40,z+s*.02),.012,7) for s in(-1,1)];cyl(b,'Wood',(x+.14,0,z),(x+.03,.40,z),.012,7);cyl(b,'Wood',(x+.02,.12,z-.12),(x+.02,.12,z+.12),.010,6);shield(b,(x+.0,.245,z),(-1,.18,0),.115,'Blue');[lathe(b,('Clay',),(x-.08,0,z+q),[(0,.022),(.04,.028),(.04,.02)],10) for q in(-.10,-.02)];[cyl(b,c,(x-.08,.03,z+q),(x-.08,.036,z+q),.022,10) for q,c in((-.10,'Blue'),(-.02,'Red'))]
def work3(b):rack(b,(1.36,0,.62),3,'axe',ax=(0,0,-1.),w='Wood');keg(b,(1.24,.058,.86),.048,.058)
def jar(b,x,z):keg(b,(x,.075,z),.065,.075)
def sign(b):shield(b,(0,.50,-1.075),(0,0,1),.110,'Gold','Trim');[cyl(b,'Wood',(-s*.15,.36,-1.07),(s*.15,.64,-1.07),.009,6) for s in(-1,1)]
def mid(b,x,z):cyl(b,'Bark',(x,0,z),(x,.10,z),.105,16,.098);cyl(b,'Cut',(x,.096,z),(x,.110,z),.094,16);[(lathe(b,('Plank',),(x+C(a)*.05,.110,z+S(a)*.05),[(0,.018),(.045,.021),(.045,.016)],10),b.ball((x+C(a)*.05,.158,z+S(a)*.05),(.018,.010,.018),'White',m=8)) for a in(.3,2.4,4.5)]
def shieldw(b,z,i):shield(b,(1.400,.40,z),(-1,0,0),.100,('Red','Blue')[i])
def yard1(b):   # a horned skull
    for s in(-1,1):rod(b,'Bone',smooth([V(s*.06,.36,-1.05),V(s*.15,.37,-1.04),V(s*.21,.43,-1.04),V(s*.20,.52,-1.04)],8),list(np.linspace(.024,.005,8)),.0064)
    b.add(lambda p:sm(.02,ell(p,(0,.37,-1.045),(.060,.055,.045)),ell(p,(0,.31,-1.025),(.036,.042,.040))),(-.09,.25,-1.11),(.09,.45,-.96),'Bone',.0072,None,.3);[b.ball((s*.026,.366,-1.006),(.015,.017,.010),'Dark',m=9) for s in(-1,1)]
def yard2(b):   # a log to throw axes at
    x,z=-1.34,.0;cyl(b,'Bark',(x,.20,z),(x+.10,.21,z),.130,16);b.ball((x+.102,.21,z),(.004,.122,.122),'Cut',(1,0,0),m=20);[b.ball((x+.104+.001*i,.21,z),(.004,q,q),c,(1,0,0),m=16) for i,(q,c) in enumerate(((.084,'Red'),(.056,'Cut'),(.028,'Red')))];[cyl(b,'Wood',(x+.05,0,z+s*.12),(x+.05,.18,z+s*.08),.016,8) for s in(-1,1)]
def yard3(b):helm(b,(-1.18,.16,.50),.62);cyl(b,'Bark',(-1.18,0,.50),(-1.18,.15,.50),.10,14,.092);cyl(b,'Cut',(-1.18,.146,.50),(-1.18,.158,.50),.088,14)
def mstep(b,i,y):r=.500-.09*i;plat(b,('Stone','Stone2')[i%2],(0,y,-.375),r,.050,22);hoop(b,'Trim',(0,y+.016,-.375),r+.003,.008,.01,22)
def statue(b,y,l):
    if l==1:rstone(b,(0,y-.01,-.375),.15,.58,1,3,1.45)
    else:s=.98 if l==2 else 1.15;lathe(b,('Stone',),(0,y,-.375),[(0,.22*s),(.03,.21*s),(.12,.18*s),(.14,.20*s),(.14,0)],14);[runes(b,(S(a)*.196*s,y+.072,-.375+C(a)*.196*s),.62,(S(a),0,C(a)),1) for a in np.arange(8)*.785];helm(b,(0,y+.15,-.375),s)
def ped(b,x,z,k):(rstone(b,(x,0,z),.088,.38,3,3,.85) if k else fires(b,(x,0,z),1.9))
def mon1(b,l):[(cyl(b,'Wood',(s*1.30,0,-.92),(s*1.30,.50,-.92),.015,8),shield(b,(s*1.30,.36,-.885),(0,0,1),.090,('Red','Blue')[s>0])) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Wood','Trim'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Red','Glow','Blue'),goods=('Fur','Fish','Gold','Fruit','Blue'),bowl='Plank',cup='Bone',sign=sign,mid=mid,fence=('Wood','Red','Rope'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('viking',N,'Longhouse',('maiden','berserker','shaman','giant'),'#f7cfae','#c8722e'),'viking')
