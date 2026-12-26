"""Plants of the Undersea realm"""
from plants import *
from build_sea import N as N0,coral,kelp,star,bubbles,half,pearl,shellup,lathe
N={**N0,'Rock':'#8fa8a0','Moss':'#5fae7a','Brain':'#f2a24a','Tube':'#b07ae0','Tube2':'#8a55c0','Anem':'#ff8fb0','Anem2':'#ffd0dc','Fish':'#ff8a3a'}
def big(sl,seed):   # a tall coral tree
    def f():
        b=Bag();q=np.random.RandomState(seed)
        def br(o,d,L,r,k):
            t=o+d*L;rod(b,sl,smooth([o,o+d*L*.5+V(q.randn()*.012,0,q.randn()*.012),t],4),list(np.linspace(r,r*.78,4)),.0085,None,.18)
            if k==0:b.ball(t,(r*1.25,)*3,sl,m=8);return
            for i in range(2 if k<2 else 3):a=i*2*np.pi/(2 if k<2 else 3)+q.rand()*2;e=d*.85+V(C(a),.25,S(a))*.62;e/=np.linalg.norm(e);br(t-d*r*.3,e,L*(.72+.12*q.rand()),r*.74,k-1)
        br(V(0,-.02,0),V(0,1.,0),.20,.046,3);return b
    return f
def tallk():b=Bag();kelp(b,(0,-.01,0),.95,1.7,11);kelp(b,(.09,-.01,.04),.72,1.5,9,ph=2);kelp(b,(-.08,-.01,.05),.58,1.4,8,ph=4);return b
def brain():
    b=Bag()
    for x,z,r in((0,0,.155),(.17,.07,.085)):b.add(lambda p:(lambda q:np.maximum(ell(q,(0,0,0),(r,r*.88,r))*1.0-.0085*np.sin(q[...,0]*75+2.2*np.sin(q[...,1]*42+q[...,2]*30))*np.clip(1.2,0,1),-q[...,1]-r*.30-.03))(p-V(x,r*.30,z)),(x-r*1.1,-.045,z-r*1.1),(x+r*1.1,r*1.32,z+r*1.1),'Brain',.0090,None,.30)
    return b
def tubes():b=Bag();[lathe(b,(('Tube','Tube2')[i%2],),(x,0,z),[(-.02,r*.8),(h*.6,r*.95),(h*.92,r*1.25),(h,r*1.18),(h*.96,r*.80),(h*.70,r*.70)],14) for i,(x,z,r,h) in enumerate(((0,0,.050,.34),(.095,.03,.040,.24),(-.085,.035,.042,.27),(.03,.095,.034,.18),(-.02,-.085,.036,.21)))];return b
def anem():   # an anemone with small fish
    b=Bag();lathe(b,('Coral2',),(0,0,0),[(-.02,.080),(.06,.070),(.085,.088),(.095,.06),(.095,0)],18)
    for i in range(22):a=i*2.4;r=.080*np.sqrt((i+.5)/22);o=V(C(a)*r,.088,S(a)*r);t=o+V(C(a)*r*.75,.105-.25*r,S(a)*r*.75);cyl(b,'Anem',o,t,.0095,6,.008);b.ball(t,(.0125,)*3,'Anem2',m=6)
    for x,y,z,a in((.15,.18,.05,.6),(-.13,.24,.02,2.6)):
        q=Bag();q.ball((0,0,0),(.040,.028,.018),'Fish',m=12);fin(q,'Fish',(-.032,0,0),(-.070,0,0),.024,.007,(0,0,1),.45,g=.0056);fin(q,'White',(0,.02,0),(-.012,.045,0),.018,.006,(0,0,1),.5,g=.0052);[(q.ball((.022,.006,e*.013),(.007,)*3,'White',m=7),q.ball((.026,.006,e*.017),(.0036,)*3,'Dark',m=5)) for e in(-1,1)];from build import spun;g=Bag();spun(g,lambda w:join(w,q),a);join(b,g,(x,y,z))
    return b
def clamp():b=Bag();half(b,(0,.095,.02),.145,.090,True,'Fan');half(b,(0,.180,-.085),.145,.085,False,'Fan',tilt=1.12);pearl(b,(0,.120,.035),.055);return b
def conch():b=Bag();q=Bag();shellup(q,0,0,0,.105,.26,4,tip=False);t=1.25;q.L=[(np.stack([v[:,0]*C(t)+v[:,1]*S(t),-v[:,0]*S(t)+v[:,1]*C(t),v[:,2]],-1)+V(-.10,.095,0),np.stack([n[:,0]*C(t)+n[:,1]*S(t),-n[:,0]*S(t)+n[:,1]*C(t),n[:,2]],-1),*r) for v,n,*r in q.L];join(b,q);star(b,(.12,.018,.12),(0,1,.1),.050);star(b,(-.12,.014,.10),(0,1,0),.036,'Coral');return b
def stone():b=Bag();rock(b,(0,.07,0),.18,'Rock',8,'Moss');rock(b,(.18,.03,.07),.10,'Rock',3);coral(b,(-.16,0,.08),1.0,'Coral3',4,5);star(b,(.10,.145,.09),(.5,.6,.6),.036);return b
R0=(.8,1.25)
PLANTS=[('coralr',big('Coral',3),1,8,.12,.9,1.4,(-.78,-.40,.95)),('coralp',big('Coral2',5),1,7,.12,.9,1.4,(.36,-.45,.95)),('tallk',tallk,1,12,.08,.9,1.35,(-.22,-.42,.90)),('tubes',tubes,1,6,.12,*R0,(.90,-.25,.95)),('brain',brain,1,7,.17,*R0,(-.92,.32,.80)),('anem',anem,1,8,.09,*R0,(-.40,.36,.95)),('clamp',clamp,1,3,.14,.85,1.1,(.10,.42,.80)),('conch',conch,1,5,.12,*R0,(.52,.36,.85)),('stone',stone,1,6,.18,*R0,(.98,.30,.75))]
if __name__=='__main__':publish_plants(PLANTS,'sea',N)
