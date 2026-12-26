"""Pieces for the monument, the rank badges and the crown. They do not move."""
from zoo7 import *
from zoo5 import _flat2
def ngon(u,v,n,R):
    a=np.arctan2(u,v);s=2*np.pi/n;return np.hypot(u,v)*np.cos((a+s/2)%s-s/2)-R
def prism(p,c,R,h,n,col,axis='y',g='stone',bone='body',k=.004,e=.012,R2=None):
    """A flat piece with n sides. n=0 is round"""
    c=A(*c);i=dict(y=(0,2,1),z=(0,1,2))[axis];R2=R if R2 is None else R2
    def f(v):
        q=[v[...,j]-c[j] for j in i];r=(R+(R2-R)*np.clip(q[2]/(2*h)+.5,0,1));d=(ngon(q[0],q[1],n,0) if n else np.hypot(q[0],q[1]))-(r-e);z=abs(q[2])-(h-e);return (np.hypot(np.maximum(d,0),np.maximum(z,0))+np.minimum(np.maximum(d,z),0)-e).astype(np.float32)
    m=max(R,R2)*1.45;b=A(m,m,m);b[i[2]]=h;p.add(f,c-b,c+b,col,bone,g,k,False)
def ro(p,y=0):p.bone('body','root',(0,y,0))
def plinth(p):
    ro(p)
    for y,R,h,c in((.05,.92,.05,'Stone'),(.14,.74,.045,'Stone2'),(.23,.58,.05,'Stone'),(.42,.44,.16,'Stone2'),(.60,.52,.035,'Stone')):prism(p,(0,y,0),R,h,8,c)
    p.gh['stone']=.016;p.paintf(lambda v:np.maximum(abs(v[:,1]-.42)-.020,-9),'Trim',g='stone',only=['Stone2'])
    for a in np.arange(8)*np.pi/4+np.pi/8*0:p.stud((0,.42,0),(np.sin(a),.12,np.cos(a)),(.050,.050,.016),'Trim','body',.2,m=False,g='stone')
def stand(p):
    prism(p,(0,.05,0),.21,.05,8,'Stone');prism(p,(0,.17,0),.14,.09,8,'Stone2');prism(p,(0,.28,0),.18,.025,8,'Stone')
def t_empty(p):ro(p);stand(p)
def t_cup(p):
    ro(p);stand(p);prism(p,(0,.33,0),.085,.025,0,'Gold',g='gold');p.c((0,.35,0),(0,.44,0),.026,.030,'Gold','body','gold',.02);p.add(lambda v:np.maximum(ell(v,A(0,.66,0),A(.165,.23,.165),None),v[...,1]-.70),A(-.17,.42,-.17),A(.17,.71,.17),'Gold','body','gold',.02,False);prism(p,(0,.70,0),.170,.016,0,'Gold2',g='gold');p.t([(.13,.66,0),(.25,.65,0),(.24,.53,0),(.10,.50,0)],[.020,.022,.022,.018],'Gold2','body','gold',.01)
    for i in range(5):a=i*2*np.pi/5+np.pi/2;p.c((0,.58,.145),(C(a)*.075,.58+S_(a)*.075,.150),.026,.006,'White','body','star',.006,False)
def t_fish(p):
    ro(p);stand(p);p.c((0,.30,0),(0,.46,0),.020,.016,'Stone2','body','gold',.01);c=A(0,.60,0)
    p.e((0,.60,0),(.24,.13,.085),'Gold','body','gold',.03,None,False);p.t([(-.16,.60,0),(-.27,.61,0),(-.32,.62,0)],[.075,.040,.03],'Gold','body','gold',.03,False);_=[_flat2(p,A(-.29,.62,0),A(-.29-.17*C(a),.62+.17*S_(a),0),.055,.018,'Gold2','body','fin') for a in(.75,-.75)];_flat2(p,A(.02,.70,0),A(-.10,.86,0),.075,.018,'Gold2','body','fin');_flat2(p,A(0,.50,0),A(-.10,.41,0),.05,.016,'Gold2','body','fin')
    for s in(1,-1):p.stud((.15,.63,0),(.2,.05,s),(.028,.032,.012),'Eye','body',m=False,g='gold')
def scale2(v):
    x=abs(v[...,0]);y=v[...,1]-.66;return np.where(y>0,np.hypot(x,y)-.25,np.hypot(x+.165,y)-.415)
def scale(p):ro(p);t_scale(p,False)
def t_scale(p,st=True):
    ro(p)if st else 0;stand(p)if st else 0;bow=lambda v:v[...,2]+.9*v[...,0]**2+.35*(v[...,1]-.62)**2-.03
    p.add(lambda v:(np.maximum(scale2(v),abs(bow(v))-.030)+np.maximum(0,scale2(v)+.03)*.25).astype(np.float32),A(-.27,.27,-.16),A(.27,.93,.09),'Scale','body','scale',.03,False)
    f=lambda x,y:(x,y,.061-.9*x*x-.35*(y-.62)**2)
    for n,a in enumerate((-58,-30,0,30,58)):
        d=np.radians(a*.62);L=(.36,.45,.48,.45,.36)[n];p.t([f(np.sin(d)*L*t*(1+.12*t),.37+np.cos(d)*L*t) for t in(.12,.4,.7,1.)],[.004,.010,.014,.007],'Glow','body','ridge%d'%n,.004,False,1)
def t_crown(p):
    ro(p);stand(p);p.e((0,.37,0),(.17,.075,.17),'Red','body','cloth',.01);ring_crown(p,.45,.135)
def ring_crown(p,y,R,s=1.):
    p.add(lambda v:np.maximum(abs(np.hypot(v[...,0],v[...,2])-R)-.016*s,abs(v[...,1]-y)-.045*s).astype(np.float32),A(-R*1.2,y-.06*s,-R*1.2),A(R*1.2,y+.06*s,R*1.2),'Gold','body','gold',.012,False);p.gh['gold']=.011
    for i in range(7):a=i*2*np.pi/7;q=A(S_(a)*R,y+.02*s,C(a)*R);p.c(tuple(q),tuple(q*A(1.10,1,1.10)+A(0,.13*s,0)),.032*s,.010*s,'Gold','body','gold',.012,False);p.e(tuple(q*A(1.11,1,1.11)+A(0,.145*s,0)),(.022*s,)*3,'Gold2','body','ball',.002,None,False);p.stud(tuple(q*A(.8,1,.8)-A(0,.02*s,0)),(S_(a),0,C(a)),(.022*s,.026*s,.014*s),('Red','Glow','Blue')[i%3],'body',.2,m=False,g='gold')
def crown(p):ro(p);ring_crown(p,.06,.17,1.25)
def bowl(p):
    ro(p);prism(p,(0,.05,0),.20,.05,8,'Stone');p.c((0,.08,0),(0,.42,0),.075,.055,'Stone2','body','stone',.02);p.add(lambda v:np.maximum(ell(v,A(0,.60,0),A(.24,.20,.24),None),v[...,1]-.60),A(-.25,.4,-.25),A(.25,.61,.25),'Stone','body','stone',.03,False);prism(p,(0,.60,0),.245,.022,0,'Trim')
    for x,z,l,r,c in((0,0,.46,.11,'Lava'),(.09,.03,.30,.075,'Lava'),(-.08,.05,.33,.075,'Lava'),(.0,-.09,.30,.075,'Lava')):p.c((x,.62,z),(x*1.6,.62+l,z*1.4),r,.010,c,'body','fire',.03,False)
    for x,z,l in((.02,.075,.25),(-.05,.09,.16),(.07,.07,.15)):p.c((x,.63,z),(x*1.2,.63+l,z),.055,.008,'Fire','body','fire2',.02,False)
def story2(v):x=abs(v[...,0]);y=v[...,1];return np.where(y>.70,np.hypot(x,y-.70)-.21,np.maximum(x-.21,.05-y))
def story(p):
    ro(p);prism(p,(0,.04,0),.26,.04,8,'Stone2');p.add(lambda v:np.maximum(story2(v),abs(v[...,2])-.055).astype(np.float32),A(-.22,.04,-.07),A(.22,.92,.07),'Stone','body','stone',.02,False)
    p.t([(-.165,.13,.056),(-.165,.42,.056),(-.165,.70,.056)]+[(-.165*np.cos(t),.70+.165*np.sin(t),.056) for t in np.radians(range(20,161,20))]+[(.165,.70,.056),(.165,.42,.056),(.165,.13,.056)],[.010]*13,'Trim','body','rimline',.004,False,1)
    q=lambda x,y,r,c='Trim',w=1.:p.stud((x,y,0),(0,0,1),(r*w,r,.014),c,'body',.3,m=False,g='stone')
    q(-.04,.70,.045,w=1.5);q(.055,.70,.030,w=.8);q(0,.54,.050,'Glow');[p.c((x,.40,.055),(x*.2,.46,.055),.014,.010,'Trim','body','mark',.004,False) for x in(-.08,.08)];p.c((-.08,.40,.055),(.08,.40,.055),.014,.014,'Trim','body','mark',.004,False);[p.c((-.10,y,.055),(.10*w,y,.055),.010,.010,'Trim','body','mark',.004,False) for y,w in((.31,1),(.26,.6),(.21,.9))]
def flowers(p):
    ro(p);R=np.random.RandomState(3)
    for i in range(13):
        a=i*2.4;r=.045*np.sqrt(i)*1.25;x,z=S_(a)*r,C(a)*r;h=.20-.55*r+.02*(i%3);p.c((x*.3,.02,z*.3),(x,h,z),.012,.010,'Leaf','body','stem',.004,False);c=('Red','Pink','White','Yel')[i%4];d=A(x*1.2,1,z*1.2);d/=np.linalg.norm(d)
        for k in range(5):b=k*2*np.pi/5;p.e((x+S_(b)*.030,h+.012,z+C(b)*.030),(.026,.014,.026),c,'body','petal',.004,None,False)
        p.e((x,h+.022,z),(.017,.014,.017),'Gold','body','ball',.002,None,False)
    p.t([(.10,.05,0),(0,.055,.10),(-.10,.05,0),(0,.055,-.10),(.10,.05,.0)],[.018]*5,'Trim','body','stem',.004,False)
# ---- badges, one for every ten ranks
def stars(p,n,y,r,col,z=.075,sp=.13):
    for j in range(n):
        x=(j-(n-1)/2)*sp
        for i in range(5):a=i*2*np.pi/5+np.pi/2;p.c((x,y,z),(x+C(a)*r,y+S_(a)*r,z+.004),r*.42,r*.10,col,'body','star',.006,False)
def b_wood(p):ro(p,.5);prism(p,(0,.5,0),.36,.055,0,'Main','z');[p.paintf(lambda v,r=r:abs(np.hypot(v[:,0]*1.04,v[:,1]-.5)-r)-.008,'Dark',g='stone') for r in(.10,.19,.27)];p.add(lambda v:np.maximum(abs(np.hypot(v[...,0],v[...,1]-.5)-.36)-.035,abs(v[...,2])-.07).astype(np.float32),A(-.41,.09,-.08),A(.41,.91,.08),'Dark','body','rim',.01,False);_flat2(p,A(-.02,.40,.07),A(.10,.62,.075),.075,.018,'Leaf','body','leaf');_flat2(p,A(.02,.40,.07),A(-.12,.56,.075),.060,.018,'Leaf','body','leaf')
def b_stone(p):ro(p,.5);prism(p,(0,.5,0),.36,.06,6,'Main','z');prism(p,(0,.5,.03),.28,.05,6,'Dark','z',g='in');[p.t([(-.14,y,.085),(0,y+.10,.085),(.14,y,.085)],[.026]*3,'Main','body','star',.004,False,1) for y in(.36,.50)]
def shield(p,col,col2):
    f=lambda s,z:(lambda v:(np.maximum(np.maximum(np.maximum(abs(v[...,0])-.30*s,v[...,1]-(.5+.32*s)),np.hypot(np.maximum(abs(v[...,0])+.18*s,0),np.maximum(-(v[...,1]-.52),0)*.86)-.48*s),abs(v[...,2]-z)-.055)).astype(np.float32));p.add(f(1.12,0),A(-.36,.05,-.06),A(.36,.88,.06),col2,'body','stone',.02,False);p.add(f(.90,.03),A(-.30,.1,-.03),A(.30,.82,.09),col,'body','in',.02,False)
def b_bronze(p):ro(p,.5);shield(p,'Main','Dark');stars(p,1,.52,.15,'Lite',.095)
def b_silver(p):
    ro(p,.5);[_flat2(p,A(s*.16,.44-i*.02,-.01),A(s*(.58-i*.07),.72-i*.17,-.01),.085,.022,'Lite' if i%2 else 'Main','body','wing') for s in(1,-1) for i in range(4)];shield(p,'Main','Dark');stars(p,1,.56,.13,'Lite',.095);stars(p,2,.36,.07,'Lite',.095)
def b_gold(p):
    ro(p,.5);[p.c((S_(a)*.30,.5+C(a)*.30,0),(S_(a)*(.50 if i%2 else .43),.5+C(a)*(.50 if i%2 else .43),0),.055,.010,'Lite','body','ray',.01,False) for i,a in enumerate(np.arange(16)*np.pi/8)];prism(p,(0,.5,0),.36,.06,0,'Dark','z');prism(p,(0,.5,.03),.30,.05,0,'Main','z',g='in');stars(p,3,.42,.075,'Lite',.085);[p.c((x,.55,.09),(x*1.2,.69-.03*(x==0)*-1,.09),.030,.012,'Lite','body','star',.01,False) for x in(-.12,0,.12)];p.c((-.12,.55,.09),(.12,.55,.09),.028,.028,'Lite','body','star',.01,False)
def b_levi(p):
    ro(p,.5)
    for i in range(8):a=i*np.pi/4+.2;q=[(S_(a+j*.16)*(.30+j*.10),.5+C(a+j*.16)*(.30+j*.10),.02*(j%2)) for j in range(4)];p.t(q,[.070,.055,.036,.010],'Main','body','arm',.02,False)
    prism(p,(0,.5,0),.35,.065,0,'Dark','z');p.e((0,.5,.05),(.25,.155,.075),'Glow','body','eye',.004,None,False);p.e((0,.5,.10),(.040,.130,.045),'Eye','body','slit',.004,None,False);[p.c((x,.5+s*.17*C(x*4.5),.075),(x*1.02,.5+s*.075*C(x*4.5),.105),.030,.004,'Lite','body','tooth',.004,False) for s in(1,-1) for x in(-.20,-.10,0,.10,.20)]
Q=dict(Stone='#d9d2c4',Stone2='#aca496',Trim='#e8b53a',Gold='#f2b830',Gold2='#ffd970',White='#ffffff',Red='#d8382c',Glow='#4ff0d4',Blue='#3f7fe0',Leaf='#4f9a3f',Pink='#f58ab4',Yel='#ffd84a',Lava='#ff6a1f',Fire='#ffd23a',Scale='#1f2a3a')
def bd(m,d,l):return dict(Q,Main=m,Dark=d,Lite=l)
PETS=[('greek',i,n,'','',f,'still',c) for i,n,f,c in(
('plinth','Base',plinth,Q),('t_empty','Empty stand',t_empty,Q),('t_cup','Mini game cup',t_cup,Q),('t_fish','Golden fish',t_fish,Q),('t_scale','Leviathan scale',t_scale,Q),('scale','Leviathan scale',scale,Q),('t_crown','Critter crown',t_crown,Q),('crown','Crown',crown,Q),('bowl','Fire bowl',bowl,Q),('story','Story stone',story,Q),('flowers','Flowers',flowers,Q),
('b_wood','Wood badge',b_wood,bd('#c98f54','#7a4a26','#e8c08a')),('b_stone','Stone badge',b_stone,bd('#c4c2bc','#7f7d7a','#ffffff')),('b_bronze','Bronze badge',b_bronze,bd('#d08a4a','#8a4f26','#ffd9a0')),('b_silver','Silver badge',b_silver,bd('#c4d2e0','#6f8298','#ffffff')),('b_gold','Gold badge',b_gold,bd('#f2b830','#b87a1a','#fff0a8')),('b_levi','Leviathan badge',b_levi,bd('#2f3a52','#141b2a','#eef6ff')))]
