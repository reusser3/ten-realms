"""The insides of the Desert buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_desert import N as N0,arch,dome,rugb,cat,oven,camel,pyramid,pot
from plants import blade
N={**N0,'Wall':'#f0d9ac','Floor':'#e6bf82','Floor2':'#d6a460','Gap':'#a87c45','Teal':'#3fc0b0','Dado':'#2f7f8a','Pink':'#f27a9a','Cactus':'#5f9a56'}
SHAPE=dict(hall=dict(kind='bays',w=1.10,d=1.08,r=.41,h=.82),work=dict(kind='rect',w=1.24,d=1.18),market=dict(kind='rect',w=1.40,d=1.22),yard=dict(kind='round',R=1.46,h=.50),mon=dict(kind='rect',w=1.34,d=1.32))
def merl(b,h):slab(b,'Wall2',(-.045,h-.01,-TH),(.045,h+.055,0))
def shell(b,r,k,l):
    standard(b,r,dict(floor=tiles2(.25),side='Wall2',wall='Wall',edge=('Wall2',.030),base='Wall2',**({} if k=='yard' else dict(dado=('Dado','Rug3',.24)))));n=int(r.L/.165)
    for i in range(-n,n+1):q=i*.165;put(b,drawn(merl,r.hat(q)),O0,r.at(q))
    if k=='yard':return
    r.strip(b,'Trim',.655,.690,.010)
    if r.kind!='bays':[put(b,drawn(col,0,.03,r.hat(q)-.01,.036),O0,r.at(g*q)) for q in(.30,r.w,r.w+.75) for g in(-1,1)]
    else:[put(b,drawn(col,0,.03,min(.76,r.hat(q)-.01),.036),O0,r.at(g*q)) for q in(2*r.bay-r.bend,r.bend) for g in(-1,1)]
    for g in(-1,1):put(b,drawn(lampd),O0,r.at(g*(r.L-.62)))
def lampd(b):cyl(b,'Gold',(0,.56,0),(0,.58,.13),.008,5);cyl(b,'Gold',(0,.58,.13),(0,.53,.13),.004,4);b.ball((0,.47,.13),(.046,.052,.046),'Glow',m=14);lathe(b,('Gold',),(0,.505,.13),[(0,.040),(.015,.022),(.030,.006)],12);b.ball((0,.415,.13),(.014,.020,.014),'Gold',m=8)
def col(b,x,z,h,r=.036):lathe(b,('Wall2',),(x,0,z),[(0,r*1.5),(.030,r*1.45),(.040,r),(h-.09,r*.86),(h-.02,r*1.6),(h,r*1.6)],14);hoop(b,'Trim',(x,.10,z),r*1.08,.030,.01,14);hoop(b,'Gold',(x,h-.115,z),r*1.02,.016,.01,14)
def win(b,k):arch(b,(0,.44,.012),.115)
def head(b,w,l):
    A=np.linspace(0,np.pi,13);P=[V(w*.98*C(a),.12+(.22 if l>1 else .15)*S(a)**.8+(.06*max(0,1-abs(C(a))*3)),.03) for a in A];n=len(P);b.put(np.array([V(0,.10,.034)]+[p+V(0,0,.004) for p in P]),np.tile(V(0,0,1.),(n+1,1)),np.array([[0,1+i,2+i] for i in range(n-1)]),'Trim');sweep(b,'Gold',[V(w*.98,0,.03)]+P+[V(-w*.98,0,.03)],.017,7);b.ball((0,.22,.038),(.040,.040,.008),'Gem',m=14)
    if l>2:[cyl(b,'Gold',(s*w,0,z),(s*w,.50,z),.011,7) for s in(-1,1) for z in(.03,.645)];[panel(b,'Cloth',(0,.60,.01),(s*(w+.03),.49,.01),V(0,0,.655),.010) for s in(-1,1)];b.ball((0,.615,.335),(.024,)*3,'Gold',m=10)
def plant(b,x=0,z=0,s=1):   # a cactus in a pot
    lathe(b,('Clay',),(x,0,z),[(0,.048*s),(.03*s,.062*s),(.075*s,.070*s),(.09*s,.078*s),(.09*s,.06*s)],16);[(b.ball((x+q*s,h*s,z),(r*s,k*s,r*s),'Cactus',m=12)) for q,h,r,k in((0,.19,.045,.115),(.068,.20,.026,.055),(-.062,.17,.024,.050))];[cyl(b,'Cactus',(x,h*s,z),(x+q*s,h*s,z),.018*s,7) for q,h in((.066,.16),(-.060,.135))];b.ball((x,.31*s,z),(.022*s,.016*s,.022*s),'Pink',m=8)
def step(b,i,l):w=.46-.07*i;slab(b,('Wall2','Stone')[i%2],(-w,.036*i,-1.09),(w,.036*(i+1),-.42-.06*i));slab(b,'Trim',(-w-.002,.036*i+.010,-.424-.06*i),(w+.002,.036*i+.024,-.418-.06*i))
def throne(b,y,l):
    z=-.80;slab(b,'Gold',(-.15,y,z-.12),(.15,y+.085,z+.12));b.ball((0,y+.115,z),(.150,.045,.120),'Cloth',m=20);[b.ball((s*.155,y+.150,z-.02),(.045,.060,.095),'Rug2',m=14) for s in(-1,1)];[b.ball((s*.155,y+.150,z+.075),(.016,)*3,'Gold',m=8) for s in(-1,1)]
    A=np.linspace(0,np.pi,17);P=[V(.165*C(a),y+.22+.24*S(a)**.85+.09*max(0,1-abs(C(a))*3.2),z-.13) for a in A];n=len(P);b.put(np.array([V(0,y+.2,z-.122)]+[p+V(0,0,.006) for p in P]+[]),np.tile(V(0,0,1.),(n+1,1)),np.array([[0,1+i,2+i] for i in range(n-1)]),'Rug');sweep(b,'Gold',[V(.165,y+.05,z-.13)]+P+[V(-.165,y+.05,z-.13)],.022,8);b.ball((0,y+.33,z-.115),(.045,.045,.012),'Gem',m=16);[b.ball((.085*C(a),y+.33+.085*S(a),z-.118),(.013,)*3,'Gold',m=7) for a in np.arange(8)*.785];b.ball((0,y+.575,z-.13),(.024,.032,.024),'Gold',m=10)
moon=lambda u,v:np.maximum(np.hypot(u,v)-.042,-(np.hypot(u-.018,v-.006)-.034))
def flag(b,x,s):banner2(b,(x,.62,-1.095),.165,.34,('Cloth','Rug2')[s>0],moon)
def top(b,x,y,z):lathe(b,('Wall2',),(x,y,z+.01),[(0,.12),(.03,.115)],20);dome(b,(x,y+.028,z+.01),.115,.15);[b.ball((x+s*.24,y+.02,z+.08),(.022,.030,.022),'Gold',m=9) for s in(-1,1)]
def table(b,x,z,w,d,h=.105):slab(b,'Wood',(x-w,h,z-d),(x+w,h+.018,z+d));slab(b,'Rug',(x-w-.004,h+.012,z-d*.5),(x+w+.004,h+.021,z+d*.5));slab(b,'Rug3',(x-w-.005,h+.014,z-d*.40),(x+w+.005,h+.0225,z+d*.40));[lathe(b,('Gold',),(x+a*w*.8,0,z+c*d*.88),[(0,.012),(.03,.020),(.06,.012),(h,.018)],8) for a in(-1,1) for c in(-1,1)]
def stool(b,x,z):b.ball((x,.036,z),(.066,.036,.066),('Rug2','Cloth')[z>.1],m=16);b.ball((x,.070,z),(.012,.006,.012),'Gold',m=7)
def flame(b,x,y,z,s=1):[fire(b,('Fire','Core')[i],(x,y,z+.010*i),(x+.012*(1-i),y+(.115-.035*i)*s,z+.010*i),(.032-.012*i)*s,(.010,0,0)) for i in(0,1)]
def light(b,x,z,h=.32):lathe(b,('Gold',),(x,0,z),[(0,.042),(.014,.038),(.028,.012),(h,.011),(h+.012,.030),(h+.035,.052),(h+.040,.046)],14);flame(b,x,h+.028,z)
def pillar(b,x,z):   # a pillar that opens like a palm
    lathe(b,('Wall',),(x,0,z),[(0,.062),(.03,.060),(.04,.040),(.42,.036)],14);[hoop(b,s,(x,y,z),.0415,.022,.01,14) for y,s in((.12,'Trim'),(.155,'Gold'),(.36,'Trim'))];[blade(b,('Leaf','Leaf2')[i%2],[(x,.41,z),(x+C(a)*.045,.50,z+S(a)*.045),(x+C(a)*.105,.52,z+S(a)*.105)],.024,m=5) for i,a in enumerate(np.arange(8)*.785)];b.ball((x,.535,z),(.034,)*3,'Glow',m=12)
def hall1(b):pot(b,(1.24,.09,-.96),1.9);pot(b,(1.07,.065,-.98),1.35,'Blue','Gold')
def hall2(b):pass
def hall3(b):plant(b,0,0,1.45)
def forge(b,x,z):g=Bag();oven(g,0,0);g.L=[(v*1.32,*q) for v,*q in g.L];join(b,g,(x,0,z))
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));pot(b,(-1.32,.075,-.52),1.6);pot(b,(-1.20,.055,-.38),1.15,'Blue','Gold')
def work2(b):   # a loom with a half-made carpet
    x,z=1.30,.12;[cyl(b,'Wood',(x,0,z+s*.17),(x,.48,z+s*.17),.014,8) for s in(-1,1)];[cyl(b,'Wood',(x,y,z-.20),(x,y,z+.20),.013,8) for y in(.07,.46)];rugb(b,(x-.012,.19,z),.145,.115,(-1,0,0));[cyl(b,'White',(x,.30,z+q),(x,.46,z+q),.0025,4) for q in np.linspace(-.13,.13,10)]
def work3(b):   # glass that just came out of the oven
    x,z=1.24,.62;slab(b,'Wood',(x-.08,.10,z-.17),(x+.08,.118,z+.17));[slab(b,'Wood',(x-.07,0,z+s*.15-.01),(x+.07,.10,z+s*.15+.01)) for s in(-1,1)];[lathe(b,(c,),(x,.118,z+q),[(0,.024),(.03,.036*s),(.07*s,.026),(.10*s,.012),(.13*s,.020)],12) for q,c,s in((-.11,'Gem',1),(0,'Orange',1.2),(.11,'Rug2',.95))]
def jar(b,x,z):pot(b,(x,.085,z),1.8)
def sign(b):rugb(b,(0,.48,-1.10),.16,.15)
def mid(b,x,z):   # sweet tea on a round tray
    cyl(b,'Wood',(x,0,z),(x,.09,z),.055,8);lathe(b,('Gold',),(x,.09,z),[(0,.12),(.010,.135),(.018,.135),(.010,.12),(.010,0)],24);lathe(b,('Gem',),(x-.03,.102,z),[(0,.026),(.02,.036),(.045,.030),(.07,.012),(.085,.016)],14);rod(b,'Gem',[V(x+.0,.125,z),V(x+.030,.14,z),V(x+.045,.165,z)],[.009,.007,.005],.0052);[lathe(b,(c,),(x+.065,.100,z+q),[(0,.010),(.022,.016),(.022,.012)],10) for q,c in((-.045,'Orange'),(.045,'Orange'),(0,'Gold'))]
def shieldw(b,z,i):b.ball((1.425,.40,z),(.020,.105,.105),('Rug2','Red')[i],(-1,0,0),m=22);b.ball((1.402,.40,z),(.012,.074,.074),'Gold',(-1,0,0),m=18);b.ball((1.392,.40,z),(.012,.050,.050),('Red','Rug2')[i],(-1,0,0),m=16);b.ball((1.382,.40,z),(.014,.022,.022),'Gem',(-1,0,0),m=12)
def yard1(b):   # crossed curved blades
    for s in(-1,1):rod(b,'Iron',smooth([V(-s*.11,.22,-1.10),V(s*.03,.32,-1.095),V(s*.11,.47,-1.10)],9),[.010,.012,.014,.016,.018,.018,.016,.010,.003],.0060);b.ball((-s*.115,.215,-1.09),(.020,)*3,'Gold',m=9)
def yard2(b):cyl(b,'Iron',(-1.38,.055,-.10),(-1.12,.055,-.10),.011,7);[b.ball((x,.055,-.10),(.020,.055,.055),'Iron',(1,0,0),m=14) for x in(-1.36,-1.14)];pot(b,(-1.26,.075,.14),1.6)
def yard3(b):camel(b,(-1.16,0,.52),1.45,-.35)
def mstep(b,i,y):r=.46-.075*i;slab(b,('Stone2','Stone')[i%2],(-r-.03,y,-.375-r),(r+.03,y+.050,-.375+r*.98));slab(b,'Trim',(-r-.033,y+.014,-.375-r-.003),(r+.033,y+.032,-.375+r*.98+.003))
def obel(b,x,z,h,y=0):
    w=.052*h/.4;P=[];b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]-x),abs(p[...,2]-z))-w+.06*(p[...,1]-y)*w/.05*.4,abs(p[...,1]-y-h*.45)-h*.45),(x-w-.01,y-.01,z-w-.01),(x+w+.01,y+h*.92,z+w+.01),'Wall2',.0080,None,.24);pyramid(b,(x,y+h*.90,z),w*.60,h*.13,.999);[slab(b,'Trim',(x-w*.45,y+h*(.2+.15*i),z+w*(.93-.13*i)-.004),(x+w*.45*(.4 if i%2 else 1),y+h*(.2+.15*i)+.018,z+w*(.97-.13*i)+.004)) for i in range(4)]
def statue(b,y,l):
    if l==1:obel(b,0,-.375,.72,y)
    else:slab(b,'Wall2',(-.16,y,-.62),(.16,y+.10,-.10));slab(b,'Gold',(-.163,y+.07,-.623),(.163,y+.082,-.097));cat(b,(0,y+.10,-.36),1.10 if l==2 else 1.28)
def ped(b,x,z,k):lathe(b,('Wall2',),(x,0,z),[(0,.095),(.03,.090),(.04,.062),(.20,.058),(.22,.085),(.245,.085),(.245,0)],16);hoop(b,'Trim',(x,.10,z),.064,.030,.01,16);(gem(b,'Gem',(x,.24,z),(x+.01,.42,z),.048) if k else (lathe(b,('Gold',),(x,.245,z),[(0,.030),(.008,.062),(.024,.070),(.024,.055)],14),flame(b,x,.262,z,1.4)))
def mon1(b,l):[obel(b,s*1.30,-.92,.55) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Wood','Gold'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Gem','Glow','Red'),goods=('Clay','Blue','Gold','Orange','Gem'),bowl='Gold',cup='Gold',sign=sign,mid=mid,fence=('Wood','Gold','Cloth'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('desert',N,'Desert Palace',('nomad','guard','pharaoh','jackal'),'#a96b42','#1f1712'),'desert')
