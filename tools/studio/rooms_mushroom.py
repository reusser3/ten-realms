"""The insides of the Mushroom forest buildings"""
from rooms_kit import *
import rooms_kit as RK
from build_mushroom import N as N0,shroom,glows,vine,snail
N={**N0,'Shell2':'#f7d071','Wall':'#efdfc0','Floor':'#a8794e','Floor2':'#9a6c44','Gap':'#5a3a28','Water':'#3fa8b8','Gem':'#3fc0b0'}
wv=lambda a:.030*S(a*5+.6)+.020*S(a*9)
CAP=dict(hall='Cap',work='Cap3',market='Cap2',yard='Cap4',mon='Cap4')
SHAPE=dict(hall=dict(kind='bays',R=1.22,r=.42,ph=.88,wave=wv),work=dict(kind='round',R=1.36,wave=wv),market=dict(kind='round',R=1.46,wave=wv),yard=dict(kind='round',R=1.46,h=.50,wave=lambda a:.5*wv(a)),mon=dict(kind='round',R=1.38,wave=wv))
def post(b,h):block(b,(0,h/2-.01,.004),(.032,h/2-.01,.028),'Bark',7)
def shell(b,r,k,l):
    standard(b,r,dict(floor=boards(.15),wall='Wall',edge=(CAP[k],.064),base='Trim',post=post));P=r.line(-TH/2,r.H)
    for i in range(4,len(P)-3,9):
        x,z,a=r.at(0) if 0 else (P[i][0],P[i][2],0);m=np.argmin([abs(q) for q in (0,)]);n=V(-x,0,-z);n/=np.linalg.norm(n);b.ball(P[i]+V(0,.044,0)+n*.030,(.044,.028,.044),'Spots',n*.8+V(0,.75,0),m=12)
    if k!='yard':
        for g in(-1,1):put(b,drawn(lambda b:lamp(b,(0,.52,.10),1.0,.06)),O0,r.at(g*(r.L-.75)));put(b,drawn(lambda b:vine(b,[(0,.74,.05),(.02,.50,.05),(-.02,.28,.06)],6)),O0,r.at(g*(.95 if r.kind=='round' else r.bend)))
def win(b,k):bigpane(b,0,.46,.112,.022)
def plant(b):shroom(b,0,0,.075,.09,'Cap3');glows(b,[(.10,.06,.9,'Teal'),(-.09,.07,.7,'Violet')])
def stool(b,x,z,cap='Cap',s=.95):lathe(b,('Stem',),(x,0,z),[(0,.040*s),(.04*s,.030*s),(.075*s,.032*s)],12);mcap(b,(x,.078*s,z),.072*s,.040*s,cap,'Spots','Gills',5,3,.17)
def table(b,x,z,w,d,h=.135):tabl(b,x,z,w,d,h)
def step(b,i,l):lathe(b,(('Wood','Trim')[i%2],),(0,.036*i,-.72),[(0,.46-.07*i),(.036,.45-.07*i),(.036,0)],30)
def throne(b,y,l):
    turn(b,'Stem',(0,y,-.80),[(0,.135),(.05,.115),(.13,.125)],.0074);turn(b,'Cloth',(0,y+.125,-.80),[(0,.122),(.022,.128),(.040,.100)],.0066)
    b.add(lambda p:np.maximum(np.maximum(abs(np.hypot(p[...,0],p[...,2]+.80)-.135)-.020,np.maximum(p[...,1]-y-.36-.05*C(p[...,0]*9),y-p[...,1])),(p[...,2]+.80)-.030-(y+.24>p[...,1])*.055),(-.18,y-.01,-.98),(.18,y+.44,-.66),'Stem',.0076,None,.28);mcap(b,(0,y+.385,-.84),.225,.150,'Cap2','Spots','Gills',8,4,.16,(0,1,.22));b.ball((0,y+.560,-.80),(.030,)*3,'Gold',m=14)
mush=lambda u,v:np.minimum(np.maximum(np.hypot(u,v*1.3-.016)-.042,-v-.004),np.maximum(abs(u)-.014,abs(v+.026)-.030))
def flag(b,x,s):banner2(b,(x,.66,-1.095),.17,.34,'Cloth',mush)
def top(b,x,y,z):mcap(b,(x,y+.01,z+.02),.32,.165,'Cap3','Spots','Gills',10,6,.15,(0,1,.12))
def head(b,w,l):[cyl(b,'Stem',(s*w*.75,0,.035),(s*w*.75,.30,.035),.026,10) for s in(-1,1)];slab(b,'Bark',(-w,.06,.022),(w,.24,.045));mcap(b,(0,.29,.05),w+.07,.15 if l>1 else .11,'Cap2','Spots','Gills',8,4,.16,(0,1,.25))
def light(b,x,z):lampstand(b,x,z)
def pillar(b,x,z):lathe(b,('Stem',),(x,0,z),[(0,.070),(.04,.055),(.40,.042),(.46,.052)],16);mcap(b,(x,.465,z),.125,.085,'Cap' if x>0 else 'Cap4','Spots','Gills',7,5,.17);[b.ball((x+C(a)*.092,.425,z+S(a)*.092),(.016,.019,.016),'Glow',m=8) for a in np.arange(5)*1.257]
def hall1(b):keg(b,(1.22,.062,-.98),.055,.062);crate2(b,(1.06,.0,-.98),.060,('Red','Fruit','Leaf'),.2)
def hall2(b):pass
def gems(b):gem(b,'Teal',(0,-.01,.02),(.02,.24,.04),.045);gem(b,'Violet',(.08,-.01,.05),(.14,.15,.08),.034);gem(b,'Teal',(-.07,-.01,.06),(-.12,.12,.09),.030)
def hall3(b):gems(b)
def forge(b,x,z):
    b.add(lambda p:np.maximum(boxy(p,(x,.16,z),(.215,.175,.160),6)+.005*S(p[...,0]*46+2)*S(p[...,1]*60)*S(p[...,2]*46),-boxy(p,(x,.150,z+.10),(.130,.100,.14),4)),(x-.24,-.02,z-.18),(x+.24,.36,z+.18),'Stone',.0088,None,.28);b.ball((x,.075,z+.04),(.115,.050,.080),'Fire',m=16);[fire(b,('Fire','Core','Fire')[i],(x+(i-1)*.055,.075,z+.07),(x+(i-1)*.065,.235-.04*abs(i-1),z+.08),.036,(.01,0,0)) for i in range(3)];turn(b,'Stone2',(x,.33,z-.02),[(0,.115),(.10,.080),(.34,.070),(.342,.092),(.39,.092)],.0080,.004);puffs(b,'Steam',[(x,.80,z,.050),(x-.05,.89,z,.064),(x-.11,.98,z+.01,.074)],.03,.0100)
def work1(b):logs(b,(1.27,0,-.62),3,.12,.038,(.25,0,1));keg(b,(-1.32,.062,-.52),.055,.062);crate2(b,(-1.28,0,-.34),.058,('Iron','Gold'),.2)
def work2(b):x,z=1.22,.12;lathe(b,('Iron',),(x,.05,z),[(0,.04),(.03,.09),(.09,.115),(.15,.105),(.17,.12),(.17,.095)],20);cyl(b,'Teal',(x,.15,z),(x,.205,z),.098,18);[b.ball((x+C(a)*.045,.212,z+S(a)*.045),(q,)*3,'Glow',m=8) for a,q in((0,.018),(2,.024),(4,.014))];[cyl(b,'Iron',(x+C(a)*.08,0,z+S(a)*.08),(x+C(a)*.07,.09,z+S(a)*.07),.012,6) for a in(0,2.1,4.2)];cyl(b,'Wood',(x+.02,.16,z),(x-.06,.34,z+.05),.010,6)   # a pot with glowing brew
def work3(b):A=V(1.33,0,.62);cyl(b,'Wood',A,A+V(0,.60,0),.028,9,.020);cyl(b,'Wood',A+V(.03,.57,0),A+V(-.36,.62,.02),.018,8);cyl(b,'Wood',A+V(0,.36,0),A+V(-.18,.59,.01),.013,7);cyl(b,'Rope',A+V(-.33,.61,.02),A+V(-.33,.40,.02),.006,5);block(b,A+V(-.33,.36,.02),(.052,.040,.043),'Iron',5)
def jar(b,x,z):keg(b,(x,.075,z),.065,.075)
def sign(b):b.ball((0,.50,-1.09),(.110,.110,.018),'Gold',(0,0,1),m=26);b.ball((0,.50,-1.073),(.075,.075,.012),'Brass',(0,0,1),m=20)
def mid(b,x,z):tabl(b,x,z,.13,.13,.115);[shroom(b,x+q,z+w,.034*s,.05,c,.127) for q,w,s,c in((0,0,1.1,'Teal'),(.06,.03,.8,'Violet'),(-.055,.035,.8,'Cap'))]
def shieldw(b,z,i):b.ball((1.425,.40,z),(.020,.105,.105),('Red','Cloth')[i],(-1,0,0),m=22);b.ball((1.403,.40,z),(.018,.036,.036),'Gold',(-1,0,0),m=14);[b.ball((1.408,.40+.068*S(a),z+.068*C(a)),(.008,.018,.018),'Spots',(-1,0,0),m=8) for a in np.arange(5)*1.257]
def yard1(b):cyl(b,'Stem',(0,.20,-1.10),(0,.33,-1.05),.034,10);mcap(b,(0,.33,-1.02),.135,.095,'Cap2','Spots','Gills',7,4,.17,(0,.75,.7))
def yard2(b):keg(b,(-1.32,.075,.0),.065,.075);keg(b,(-1.20,.060,.12),.052,.060)
def yard3(b):x,z=-1.20,.50;turn(b,'Cap',(x,0,z),[(0,.100),(.07,.112),(.14,.112),(.20,.100)],.0076);b.ball((x,.202,z),(.095,.095,.010),'White',(0,1,0),m=22);[cyl(b,'Gold',(x+C(a)*.113,.02,z+S(a)*.113),(x+C(a+.4)*.113,.185,z+S(a+.4)*.113),.006,5) for a in np.arange(8)*.785]
def mstep(b,i,y):r=.500-.09*i;plat(b,('Stone','Stone2')[i%2],(0,y,-.375),r,.050,36);hoop(b,('Moss','Gold')[i%2],(0,y+.032,-.375),r+.004,.010,.01,36)
def statue(b,y,l):
    if l==1:turn(b,'Stem',(0,y,-.375),[(-.01,.080),(.05,.066),(.20,.048),(.30,.058)],.0074);mcap(b,(0,y+.31,-.375),.205,.150,'Teal','White','Gills',8,4,.15);[shroom(b,x,-.375+z,.080,.08,c,y) for x,z,c in((.17,.10,'Violet'),(-.16,.13,'Teal'))]
    else:snail(b,(0,y,-.40),1.25 if l==2 else 1.4)
def ped(b,x,z,k):turn(b,'Stem',(x,0,z),[(0,.095),(.03,.080),(.20,.066),(.24,.085)],.0072,.003);gem(b,('Teal','Violet')[k],(x,.235,z),(x+.01,.43,z),.050)
def mon1(b,l):[shroom(b,s*1.30,-.92,.095,.16,('Cap','Cap3')[s>0]) for s in(-1,1)]
R=dict(shape=SHAPE,shell=shell,win=win,head=head,plant=plant,step=step,throne=throne,flag=flag,closet=('Bark','Stem'),top=top,table=table,stool=stool,light=light,pillar=pillar,hall1=hall1,hall2=hall2,hall3=hall3,forge=forge,work1=work1,work2=work2,work3=work3,jar=jar,bulbs=('Glow','Teal','Violet'),sign=sign,mid=mid,fence=('Stem','Cap','Rope'),shield=shieldw,yard1=yard1,yard2=yard2,yard3=yard3,mstep=mstep,statue=statue,ped=ped,mon1=mon1)
RK.people.f=make(R)
if __name__=='__main__':publish_rooms(people('mushroom',N,'Elder Mushroom',('redcap','knight','wizard','snail'),'#f0b58c','#5a2f1a'),'mushroom')
