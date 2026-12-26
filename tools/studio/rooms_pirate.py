"""The insides of the Pirate cove buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_pirate import N as N0,skullb,chest,anchor,gun,kegs,wheel_,parrot,mon as MON
from build_viking import panel3
from plants import blade
N={**N0,'Floor':'#c99a62','Floor2':'#b5854f','Gap':'#5a3a24','Teal':'#3fc08a','Clay':'#b8653a','Wall':'#a86c40','Wall3':'#96603a','Tile':'#c9b98e','Tile2':'#b8a67a','Paper':'#f0dfb4'}
SHAPE=dict(hall=dict(kind='boat',h=.80,corner=0),work=dict(kind='rect',w=1.28,d=1.08,h=.74),market=dict(kind='rect',w=1.40,d=1.14,h=.74),yard=dict(kind='round',R=1.46,h=.46),mon=dict(kind='round',R=1.38,h=.66))
def shell(b,r,k,l):
    if k=='yard':   # posts and ropes on the beach
        r.ground(b,boards(.16),'Gap','Trim');n=int(r.L*2/.30);Q=[]
        for i in range(n+1):
            q=-r.L+i*2*r.L/n;x,z,a=r.at(q);h=max(.20,r.hat(q));cyl(b,('Wood','Bark')[i%2],(x,-.06,z),(x,h,z),.036,9);cyl(b,'Rope',(x,h*.80,z),(x,h*.80+.035,z),.042,9);Q.append(V(x,h*.82,z))
        for p,q in zip(Q[:-1],Q[1:]):
            for d in(0,.13):P=[p*(1-t)+q*t-V(0,.05*4*t*(1-t)+d,0) for t in np.linspace(0,1,6)];sweep(b,'Rope',P,.011,5)
        return
    if k=='mon':
        standard(b,r,dict(floor=tiles2(.27,('Tile','Tile2')),side='Stone2',wall='Stone2',edge=('Stone',.052),base='Stone2'));m=int(r.L*2/.26)
        for i in range(m):q=-r.L+(i+.5)*2*r.L/m;h=r.hat(q);i%4!=1 and put(b,drawn(lambda b:block(b,(0,h*.5-.01,.0),(.112,h*.5-.025,.028),'Stone',6)),O0,r.at(q))
        return
    boat=r.kind=='boat';standard(b,r,dict(floor=boards(.13),wall='Trim',outer='Wood',edge=('Rail',.052) if boat else ('Hull' if k=='work' else 'Blue',.064),base='Trim'))
    if boat:   # planks that run around the hull, with ribs
        N_=7;dy=.80/N_
        for j in range(N_):r.strip(b,('Wall','Wall3')[j%2],dy*j+.006,lambda p,j=j:min(dy*(j+1)-.006,r.H(p)-.012),.012+.004*(j%2))
        for q in(.44,.95,1.75,2.45):
            for g in(-1,1):h=r.hat(g*q);put(b,drawn(lambda b:block(b,(0,h/2-.01,.012),(.030,h/2-.01,.030),'Trim',7)),O0,r.at(g*q))
        cyl(b,'Trim',(0,0,r.back+.03),(0,.88,r.back-.02),.045,9);rod(b,'Mast',[V(0,.72,r.back-.0),V(0,.95,r.back-.09)],[.035,.022],.0076)
    else:
        n=int(r.L*2/.12);C1=[g*c for c in r.corners for g in(-1,1)]
        for i in range(n):
            q=-r.L+(i+.5)*2*r.L/n
            if min([abs(q-c) for c in C1]+[9])>.035:h=r.hat(q);put(b,drawn(lambda b:slab(b,('Wall','Wall3','Plank')[(i*7)%5%3],(-.055,.0,.0),(.055,h-.02-.02*(i%2),.014+.004*(i%3)))),O0,r.at(q))
        [put(b,drawn(lambda b:cyl(b,'Trim',(0,0,.03),(0,r.hat(q)-.01,.03),.028,9)),O0,r.at(g*q)) for q in(.30,r.w,r.w+.72) for g in(-1,1)];r.strip(b,'Trim',.62,.655,.022)
    for g in(-1,1):put(b,drawn(lambda b:(cyl(b,'Iron',(0,.60,0),(0,.60,.12),.008,5),lantern2(b,(0,.50,.12),1.15),cyl(b,'Iron',(0,.56,.12),(0,.60,.12),.004,4))),O0,r.at(g*(r.L-.78)))
def win(b,k):bigpane(b,0,.42,.100,.045)
def head(b,w,l):
    [cyl(b,'Trim',(s*w,0,.035),(s*w,.29,.035),.020,9) for s in(-1,1)];slab(b,'Plank',(-w,.06,.022),(w,.25,.045));[b.ball((s*w,.305,.035),(.026,)*3,'Gold',m=9) for s in(-1,1)];wheel_(b,(0,.27,.055),.095) if l>1 else skullb(b,(0,.20,.050),.55)
    if l>2:[cyl(b,'Mast',(s*w,0,.645),(s*w,.50,.645),.013,8) for s in(-1,1)];[cyl(b,'Mast',(s*w,.29,.035),(s*w,.50,.035),.013,8) for s in(-1,1)];panel(b,'Sail',(-w-.02,.50,.01),(-w-.02,.50,.67),V(2*w+.04,0,0),.012);[cyl(b,'Rope',(s*w,.50,.01),(s*w,.50,.67),.010,6) for s in(-1,1)];skullb(b,(0,.42,.055),.6)
def plant(b,x=0,z=0,s=1):   # a little palm in a barrel
    keg(b,(x,.058*s,z),.055*s,.058*s);cyl(b,'Wood',(x,.10*s,z),(x+.015*s,.27*s,z),.014*s,7,.011*s);o=V(x+.015*s,.27*s,z);[blade(b,('Leaf','Leaf')[0],[o,o+V(C(a)*.05,.040,S(a)*.05)*s,o+V(C(a)*.115,.022,S(a)*.115)*s,o+V(C(a)*.155,-.035,S(a)*.155)*s],.028*s,(0,1,0),.3) for a in np.arange(7)*.898]
def step(b,i,l):w=.44-.07*i;slab(b,('Plank','Wood')[i%2],(-w,.036*i,-1.02),(w,.036*(i+1),-.42-.06*i));slab(b,'Rail',(-w-.003,.036*i+.024,-.423-.06*i),(w+.003,.036*i+.034,-.416-.06*i))
def throne(b,y,l):
    z=-.80;[cyl(b,'Trim',(s*.12,y,z+q),(s*.12,y+.10,z+q),.018,8) for s in(-1,1) for q in(-.09,.09)];slab(b,'Wood',(-.15,y+.09,z-.12),(.15,y+.12,z+.115));b.ball((0,y+.130,z),(.125,.026,.100),'Red',m=16)
    for s in(-1,1):slab(b,'Wood',(s*.158-.016,y+.20,z-.12),(s*.158+.016,y+.225,z+.12));cyl(b,'Trim',(s*.158,y+.10,z+.095),(s*.158,y+.20,z+.095),.012,7);skullb(b,(s*.158,y+.222,z+.125),.42,bones=False);cyl(b,'Rail',(s*.150,y+.10,z-.125),(s*.150,y+.45,z-.125),.018,9);b.ball((s*.150,y+.465,z-.125),(.028,)*3,'Gold',m=10)
    slab(b,'Wood',(-.135,y+.12,z-.140),(.135,y+.43,z-.115));slab(b,'Red',(-.105,y+.15,z-.116),(.105,y+.40,z-.106));wheel_(b,(0,y+.47,z-.135),.155);skullb(b,(0,y+.30,z-.100),.80)
jr=lambda u,v:np.minimum(np.maximum(np.hypot(u,v-.010)-.040,.012-np.hypot(abs(u)-.016,v-.012)),np.maximum(abs(u)-.020,abs(v+.034)-.012))
def flag(b,x,s):banner2(b,(x,.64,-1.080),.165,.34,('Sail','Red')[s>0],jr)
def top(b,x,y,z):   # a pirate hat on the wardrobe
    b.add(lambda p:sm(.02,ell(p,(x,y+.045,z+.02),(.150,.105,.080)),ell(p,(x,y+.012,z+.02),(.285,.028,.118))),(x-.31,y-.03,z-.12),(x+.31,y+.17,z+.16),'Sail',.0090,None,.28);rod(b,'Gold',smooth([V(x-.28,y+.022,z+.05),V(x,y+.020,z+.142),V(x+.28,y+.022,z+.05)],11),.010,.0060);skullb(b,(x,y+.085,z+.100),.62)
def table(b,x,z,w,d,h=.125):[keg(b,(x,.055,z+s*d*.62),.055,.055) for s in(-1,1)];slab(b,'Plank',(x-w,h-.012,z-d),(x-.003,h+.012,z+d));slab(b,'Wood',(x+.003,h-.012,z-d),(x+w,h+.012,z+d))
def stool(b,x,z):keg(b,(x,.034,z),.044,.034);b.ball((x,.070,z),(.046,.012,.046),'Red',m=12)
def light(b,x,z):keg(b,(x,.062,z),.048,.062);lantern2(b,(x,.185,z),1.25)
def pillar(b,x,z):cyl(b,'Mast',(x,0,z),(x,.56,z),.034,10,.028);[cyl(b,'Rope',(x,q,z),(x,q+.020,z),.040,10) for q in(.10,.13,.16,.40)];lantern2(b,(x,.61,z),1.2)
def hall1(b):kegs(b,(1.12,0,-.99),3)
def hall2(b):pass
def hall3(b):g=drawn(gun,(0,.055,.10),np.pi/2*3 if 0 else -np.pi/2,1.25);join(b,g);[b.ball((.13+.05*i,.026,.06),(.026,)*3,'Iron',m=9) for i in(0,1)]
def forge(b,x,z):
    block(b,(x,.090,z),(.185,.092,.150),'Stone2',8);b.ball((x,.185,z+.01),(.130,.030,.100),'Fire',m=16);[fire(b,('Fire','Core')[i%2],(x-.05+.05*i,.18,z+.03),(x-.05+.055*i,.32-.03*abs(i-1),z+.03),.034,(.01,0,0)) for i in range(3)];[cyl(b,'Iron',(x+s*.20,0,z),(x+s*.20,.50,z),.012,7) for s in(-1,1)];cyl(b,'Iron',(x-.22,.50,z),(x+.22,.50,z),.012,7);cyl(b,'Iron',(x,.50,z),(x,.44,z),.005,5);lathe(b,('Iron',),(x,.33,z),[(0,.045),(.03,.080),(.075,.085),(.10,.072),(.105,.080),(.105,.062)],16);cyl(b,'Teal',(x,.41,z),(x,.425,z),.066,14);puffs(b,'Steam',[(x,.50,z,.036),(x-.03,.57,z,.050),(x-.08,.65,z,.062)],.03,.0100)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));kegs(b,(-1.33,0,-.52),1);[b.ball((-1.22+.052*(i%2),.026+.045*(i//2),-.36+.026*(i//2)),(.026,)*3,'Iron',m=10) for i in range(3)]
def work2(b):join(b,drawn(gun,(1.24,.060,.12),np.pi*1.0,1.35));kegs(b,(1.32,0,-.06),1)
def work3(b):   # an anchor that is almost done, on a chain
    A=V(1.36,0,.62);cyl(b,'Wood',A,A+V(0,.66,0),.026,9);cyl(b,'Wood',A+V(.02,.63,0),A+V(-.30,.66,0),.018,8);cyl(b,'Iron',A+V(-.24,.65,0),A+V(-.24,.50,0),.006,5);g=drawn(anchor,(0,0,0),.72);join(b,turned(g,O0,(0,0,-np.pi/2+.4)),(A[0]-.24,.13,A[2]))
def jar(b,x,z):kegs(b,(x,0,z),1);keg(b,(x,.16,z),.040,.042)
def sign(b):skullb(b,(0,.48,-1.075),1.35)
def mid(b,x,z):   # a treasure map
    keg(b,(x,.055,z),.075,.055);slab(b,'Plank',(x-.15,.110,z-.12),(x+.15,.126,z+.12));slab(b,'Paper',(x-.12,.126,z-.085),(x+.12,.131,z+.085));[slab(b,'Wood',(x-.08+.035*i,.131,z-.04+.022*(i%3)),(x-.06+.035*i,.133,z-.033+.022*(i%3))) for i in range(4)];[panel3(b,'Red',V(x+.075,.133,z+.025),V(.022,0,s*.022),V(-.005,0,s*.005),V(0,.0015,0)) for s in(-1,1)];b.ball((x-.075,.136,z+.045),(.022,.010,.022),'Gold',m=10)
def shieldw(b,z,i):wheel_2(b,z) if i else (b.ball((1.42,.36,z),(.020,.095,.095),'Red',(-1,0,0),m=20),skull_side(b,z))
def skull_side(b,z):g=drawn(skullb,(0,0,0),.95);put(b,g,O0,(0,0,-np.pi/2)) if 0 else join(b,turned(g,O0,(1.395,z,-np.pi/2)),(0,.36,0))
def wheel_2(b,z):g=drawn(wheel_,(0,0,0),.085);join(b,turned(g,O0,(1.41,z,-np.pi/2)),(0,.36,0))
def yard1(b):   # an arch of whale bones with a skull
    for s in(-1,1):rod(b,'Bone',smooth([V(s*.24,0,-1.09),V(s*.27,.18,-1.08),V(s*.20,.36,-1.08),V(s*.03,.46,-1.08)],10),list(np.linspace(.030,.014,10)),.0072)
    skullb(b,(0,.44,-1.05),1.15)
def yard2(b):kegs(b,(-1.34,0,-.02),3)
def yard3(b):join(b,drawn(gun,(-1.20,.062,.44),0,1.45));[b.ball((-1.30+.055*(i%2),.028+.047*(i//2),.68+.028*(i//2)),(.028,)*3,'Iron',m=10) for i in range(3)]
def mstep(b,i,y):r=.500-.09*i;plat(b,('Stone','Stone2')[i%2],(0,y,-.375),r,.050,20);hoop(b,'Rope',(0,y+.018,-.375),r+.006,.018,.012,20)
def statue(b,y,l):
    if l==1:anchor(b,(0,y-.02,-.375),1.15);chest(b,(.25,y,-.22),.95,False)
    elif l==2:b.ball((0,y,-.38),(.32,.10,.24),'Gold',m=30);chest(b,(0,y+.05,-.34),2.05);q=np.random.RandomState(4);[b.ball((C(a)*.30*k,y+.10*(1-k*k)**.5+.008,-.38+S(a)*.225*k),(.018,)*3,('Gem','Gem2','Gold')[i%3],m=8) for i,(a,k) in enumerate(zip(q.rand(18)*6.28,.60+.36*q.rand(18)))]
    else:   # the octopus captain
        m=MON(3);g=Bag();s=1.12
        for k,(v,n,i,sl,*q) in enumerate(m.L):
            if sl in('Stone','Stone2','Fire','Core') or (sl=='Iron' and abs(v[:,0]).max()>.36):continue
            g.L.append(((v-V(0,.14,0))*s,n,i,sl,*q));k in m.F and g.F.__setitem__(len(g.L)-1,m.F[k])
        join(b,g,(0,y,-.40))
def ped(b,x,z,k):
    if k:kegs(b,(x,0,z),1);chest(b,(x,.118,z),.85)
    else:lathe(b,('Iron',),(x,0,z),[(0,.060),(.02,.055),(.035,.018),(.22,.018),(.25,.070),(.275,.080),(.275,.06)],16);fire(b,'Fire',(x,.255,z),(x+.012,.43,z),.042,(.014,0,0));fire(b,'Core',(x,.255,z+.012),(x+.004,.36,z+.014),.024)
def mon1(b,l):[plant(b,s*1.30,-.92,1.5) for s in(-1,1)]
R=dict(shape=SHAPE,deep=dict(hall=.26),shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Wood','Rail'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Red','Glow','Blue'),goods=('Gold','Gem','Red','Blue','Bone'),bowl='Plank',cup='Gold',sign=sign,mid=mid,fence=('Wood','Gold','Rope'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('pirate',N,'Shipwreck Hall',('gunner','captain','ghost','kraken'),'#d99a6c','#1f1712'),'pirate')
