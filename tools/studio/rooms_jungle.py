"""The insides of the Jungle buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_jungle import N as N0,idol,thatchr,vine2,leafs,moss2
from plants import blade
N={**N0,'Wall':'#b3b096','Floor':'#a8794a','Floor2':'#966a3e','Gap':'#54391f','Teal':'#3fc08a','Gem':'#3fc08a','Clay':'#b8653a'}
wv=lambda a:.022*S(a*7+.6)+.014*S(a*13)
def torch(b,x,z,h=.36,y=0):cyl(b,'Trim',(x,y,z),(x,y+h,z),.012,8,.017);lathe(b,('Gold',),(x,y+h,z),[(0,.018),(.02,.034),(.032,.036),(.030,.026)],12);fire(b,'Fire',(x,y+h+.018,z),(x+.012,y+h+.135,z),.030,(.012,0,0),.0062);fire(b,'Core',(x+.004,y+h+.018,z+.010),(x+.010,y+h+.085,z+.012),.017,g=.0056)
light=torch
def shell(b,k,l):
    room(b,.80,9,wv,edge='Straw',base='Trim');q=np.random.RandomState(4)
    for j in range(5):   # stone blocks in the back wall
        for i in range(9):
            w=.32;x0=-1.40+w*i-(.16 if j%2 else 0);x1=min(1.40,x0+w-.012);x0=max(-1.40,x0)
            if x1-x0>.05 and (i*3+j*5)%4!=1:slab(b,('Stone','Stone2')[(i*2+j)%3==0],(x0,.035+.135*j,-1.135),(x1,.158+.135*j,-1.116-.006*((i+j)%3)))
    for x in(-1.40,-.98,-.30,.30,.98,1.40):cyl(b,'Bamboo',(x,0,-1.085),(x,.76,-1.085),.028,10);[cyl(b,'Rope',(x,y,-1.085),(x,y+.022,-1.085),.033,10) for y in(.10,.62)]
    for s in(-1,1):[(cyl(b,'Bamboo',(s*1.42,0,z),(s*1.42,h,z),.028,10),cyl(b,'Rope',(s*1.42,.10,z),(s*1.42,.122,z),.033,10)) for z,h in((-.42,.70),(.40,.46))];vine2(b,[(s*1.20,.76,-1.06),(s*1.18,.58,-1.06),(s*1.22,.38,-1.05)],6);vine2(b,[(s*.16 if k in('hall','mon') else s*.44,.76,-1.06),(s*.18 if k in('hall','mon') else s*.46,.62,-1.06),(s*.15 if k in('hall','mon') else s*.43,.50,-1.05)],5);torch(b,s*1.37,.02,.34);pot(b,s*1.33,.93)
    cyl(b,'Bamboo2',(-1.40,.69,-1.075),(1.40,.69,-1.075),.018,9)
    if k!='yard':[bigpane(b,x,.45,.105,-1.105) for x in((-.76,.76) if k in('hall','mon') else (-.64,.64) if k=='market' else (.05,))]
def pot(b,x,z,s=1):   # big leaves in a clay pot
    lathe(b,('Clay',),(x,0,z),[(0,.048*s),(.03*s,.066*s),(.075*s,.072*s),(.09*s,.080*s),(.09*s,.064*s)],16)
    for i in range(7):a=i*2.4;d=V(C(a),0,S(a));o=V(x,.08*s,z);blade(b,('Leaf','Leaf2')[i%2],[o,o+d*.035*s+V(0,.13*s,0),o+d*.10*s+V(0,.20*s-.012*i,0),o+d*.17*s+V(0,.15*s-.012*i,0)],.034*s,d,.25,.8)
def step(b,i,l):w=.46-.07*i;slab(b,('Stone','Stone2')[i%2],(-w,.036*i,-1.09),(w,.036*(i+1),-.42-.06*i));[moss2(b,(s*w*.86,.036*(i+1),-.46-.06*i),(.050,.012,.040)) for s in((-1,1)[i%2],)]
def throne(b,y,l):
    z=-.80;block(b,(0,y+.065,z),(.145,.065,.115),'Stone',6);b.ball((0,y+.135,z+.01),(.118,.022,.092),'Pine',m=16)
    for i in range(5):b.ball((-.06+.03*i,y+.153,z+.02+.02*(i%2)),(.008,.004,.012),'Dark',m=6)   # a spotted fur
    [(block(b,(s*.160,y+.105,z),(.030,.105,.115),'Stone2',6),b.ball((s*.160,y+.215,z+.085),(.026,)*3,'Jade',m=10)) for s in(-1,1)];idol(b,(0,y+.335,z-.125),1.22);[torch(b,s*.255,z-.09,.30,y) for s in(-1,1)] if l>2 else None
sunm=lambda u,v:np.minimum(np.hypot(u,v)-.022,np.maximum(abs(np.hypot(u,v)-.043)-.010,.35-abs(np.cos(np.arctan2(v,u)*4)))*1.0)
def flag(b,x,s):banner2(b,(x,.63,-1.065),.165,.34,('Red','Blue')[s>0],sunm)
def top(b,x,y,z):thatchr(b,(x,y-.03,z+.01),.36,.20,.17,1)
def table(b,x,z,w,d,h=.115):slab(b,'Wood',(x-w,h,z-d),(x+w,h+.022,z+d));[cyl(b,'Bamboo',(x+a*w*.8,0,z+c*d*.85),(x+a*w*.8,h,z+c*d*.85),.016,8) for a in(-1,1) for c in(-1,1)];b.ball((x,h+.022,z-.02),(w*.8,.004,.10),'Leaf',m=14)
def stool(b,x,z):cyl(b,'Bark',(x,0,z),(x,.066,z),.050,12,.046);cyl(b,'Cut',(x,.06,z),(x,.074,z),.043,12)
def pillar(b,x,z):block(b,(x,.10,z),(.062,.10,.055),'Stone2',6);[b.ball((x+s*.026,.125,z+.054),(.013,.016,.007),'Glow',m=8) for s in(-1,1)];slab(b,'Dark',(x-.034,.055,z+.050),(x+.034,.078,z+.060));idol(b,(x,.345,z),1.05)
def hall1(b):pot(b,1.22,-.95,1.45);drumj(b,1.03,-1.0)
def drumj(b,x,z,s=1,h=.16):lathe(b,('Wood',),(x,0,z),[(0,.050*s),(h*.35,.042*s),(h,.066*s)],16);cyl(b,'Cut',(x,h-.004,z),(x,h+.006,z),.066*s,16);[cyl(b,'Rope',(x+C(a)*.047*s,.02,z+S(a)*.047*s),(x+C(a+.35)*.066*s,h-.01,z+S(a+.35)*.066*s),.004,4) for a in np.arange(8)*.785]
def hall2(b):b.ball((0,.655,-1.06),(.0001,)*3,'Gold',m=6) if 0 else None;[b.ball((s*.62,.03,.62),(.075,.022,.065),('Red','Blue')[s>0],m=14) for s in(-1,1)]
def hall3(b):[pot(b,s*1.30,-.62,1.15) for s in(-1,1)]
def forge(b,x,z):
    k=V(x,0,z);lathe(b,('Stone2',),(x,0,z),[(0,.215),(.05,.205),(.06,.19),(.12,.185),(.135,.20),(.155,.20),(.155,.165),(.12,.15),(.12,0)],22);[b.ball(k+V(C(a)*.195,.05,S(a)*.195),(.052,.050,.042),('Stone','Stone2')[i%2],m=10) for i,a in enumerate(np.arange(10)*.628)];b.ball(k+V(0,.12,0),(.150,.035,.150),'Fire',m=18);[fire(b,('Fire','Core')[i%2],k+V(C(a)*.055*(i>0),.12,S(a)*.055*(i>0)),k+V(C(a)*.07*(i>0),.30-.035*(i%3),S(a)*.07*(i>0)),.040-.006*(i%2),(.012,0,0)) for i,a in enumerate((0,.6,2.2,3.8,5.2))]
    [cyl(b,'Bamboo',k+V(s*.225,0,-.10),k+V(s*.215,.60,-.10),.016,8) for s in(-1,1)];thatchr(b,(x,.55,z-.05),.32,.27,.22,2);puffs(b,'Steam',[(x+.02,.46,z+.02,.036),(x-.02,.52,z+.10,.044)],.02,.0090)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));lathe(b,('Clay',),(-1.33,0,-.50),[(0,.045),(.05,.078),(.11,.070),(.15,.040),(.17,.050),(.165,.036)],16);lathe(b,('Clay',),(-1.21,0,-.38),[(0,.035),(.035,.056),(.075,.050),(.10,.030),(.115,.036),(.11,.026)],14)
def work2(b):   # a hide that dries on a frame
    x,z=1.22,.10;[cyl(b,'Bamboo',(x,0,z+s*.15),(x,.42,z+s*.13),.013,8) for s in(-1,1)];[cyl(b,'Bamboo',(x,y,z-.17),(x,y,z+.17),.011,8) for y in(.07,.38)];b.add(lambda p:np.maximum(sm(.03,ell(p,(x,.225,z),(.02,.115,.085)),ell(p,(x,.305,z-.075),(.02,.035,.05)),ell(p,(x,.305,z+.075),(.02,.035,.05)),ell(p,(x,.140,z-.070),(.02,.035,.045)),ell(p,(x,.140,z+.070),(.02,.035,.045))),abs(p[...,0]-x)-.008),(x-.03,.08,z-.14),(x+.03,.36,z+.14),'Pine',.0070,None,.3);[b.ball((x-.009,.225+.075*S(a*1.7),z+.055*C(a)),(.004,.012,.010),'Dark',m=6) for a in range(7)]
def work3(b):drumj(b,1.18,.62,1.3,.20);[(cyl(b,'Wood',(1.32+.0*i,0,.72+.05*i),(1.38,.44,.70+.05*i),.0085,6),fin(b,('Red','Pine','Blue')[i],(1.375,.42,.70+.05*i),(1.385,.53,.70+.05*i),.020,.006,(1,0,0),.6,g=.0056)) for i in range(3)]
def jar(b,x,z):lathe(b,('Clay',),(x,0,z),[(0,.05),(.05,.088),(.12,.080),(.17,.044),(.19,.058),(.185,.040)],18);lathe(b,('Pine',),(x,.075,z),[(0,.0885),(.018,.0865)],18)
def sign(b):
    b.ball((0,.50,-1.06),(.100,.100,.018),'Gold',(0,0,1),m=24);b.ball((0,.50,-1.044),(.052,.052,.012),'Core',(0,0,1),m=16);[fin(b,'Gold',V(0,.50,-1.06)+V(C(a),S(a),0)*.090,V(0,.50,-1.06)+V(C(a),S(a),0)*.140,.022,.010,(0,0,1),.7,g=.0060) for a in np.arange(10)*.628]
def mid(b,x,z):   # a stone with a jade bowl
    cyl(b,'Bark',(x,0,z),(x,.10,z),.085,14,.075);cyl(b,'Cut',(x,.096,z),(x,.112,z),.072,14);fruitb(b,(x,.112,z),('Fruit','Red','Pine'),'Jade')
def shieldw(b,z,i):   # a painted mask
    c=V(1.405,.42,z);block(b,c,(.018,.115,.080),('Red','Blue')[i],3.4);[b.ball(c+V(-.018,.030,s*.034),(.008,.018,.020),'White',(-1,0,0),m=10) for s in(-1,1)];[b.ball(c+V(-.024,.030,s*.034),(.006,.008,.009),'Dark',(-1,0,0),m=8) for s in(-1,1)];slab(b,'White',c+V(-.024,-.060,-.040),c+V(-.010,-.035,.040));[fin(b,('Pine','Leaf','Petal')[k],c+V(0,.10,(k-1)*.035),c+V(0,.19-.01*abs(k-1),(k-1)*.060),.020,.007,(1,0,0),.6,g=.0056) for k in range(3)]
def yard1(b):idol(b,(0,.42,-1.075),1.25)
def yard2(b):   # a log to lift
    cyl(b,'Bark',(-1.40,.052,.10),(-1.08,.052,.02),.052,12);[b.ball(p,(.012,.050,.050),'Cut',(1,0,-.25),m=14) for p in((-1.40,.052,.10),(-1.08,.052,.02))];[b.ball((-1.30+.12*i,.050,-.18),(.045,.043,.043),'Stone2',m=10) for i in(0,1)]
def yard3(b):drumj(b,-1.20,.50,1.75,.24);drumj(b,-1.03,.66,1.2,.17)
def mstep(b,i,y):
    r=.46-.075*i;slab(b,('Stone2','Stone')[i%2],(-r-.03,y,-.375-r),(r+.03,y+.050,-.375+r*.98));n=int((2*r+.06)/.15);[slab(b,'Stone2' if i%2 else 'Stone',(-r-.02+(2*r+.05)*(j+.08)/n,y+.008,-.375+r*.98),(-r-.02+(2*r+.05)*(j+.92)/n,y+.044,-.375+r*.98+.008)) for j in range(n)];moss2(b,((-1)**i*r*.8,y+.052,-.375+r*.8),(.070,.013,.055))
def statue(b,y,l):
    s=[1.35,1.75,2.15][l-1]*1.02;idol(b,(0,y+.150*s,-.43),s)
    if l>1:[b.ball((q*.028*s*1.8,y+.195*s,-.43+.078*s),(.014*s,.018*s,.007*s),'Jade',m=12) for q in(-1,1)];[b.ball((C(a)*.105*s,y+.040*s-S(a)*.022*s,-.43+.066*s),(.014*s,)*3,('Jade','Gold')[i%2],m=9) for i,a in enumerate(np.linspace(.25,np.pi-.25,7))]
def ped(b,x,z,k):
    block(b,(x,.105,z),(.078,.105,.078),'Stone2',6);slab(b,'Stone',(x-.092,.205,z-.092),(x+.092,.232,z+.092))
    if k:gem(b,'Jade',(x,.225,z),(x+.01,.43,z),.050)
    else:lathe(b,('Gold',),(x,.232,z),[(0,.03),(.008,.062),(.024,.072),(.024,.055)],14);fire(b,'Fire',(x,.245,z),(x+.012,.41,z),.040,(.014,0,0));fire(b,'Core',(x,.245,z+.012),(x+.004,.345,z+.014),.023)
def mon1(b,l):
    if l>2:[pot(b,s*1.28,-.92,1.3) for s in(-1,1)]
R=dict(shell=shell,step=step,throne=throne,flag=flag,closet=('Wood','Bamboo'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Petal','Glow','Jade'),goods=('Fruit','Jade','Pine','Red','Leaf'),bowl='Clay',cup='Bamboo',sign=sign,mid=mid,fence=('Bamboo','Red','Rope'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('jungle',N,'Jungle Pyramid',('explorer','dancer','jaguar','golem'),'#a96b42','#5a2f1a'),'jungle')
