"""Weapons, sculpted the same way as everything else. The hand holds a weapon at (0,0,0).
Close up weapons point up (+y) with the sharp side to +x. Far away weapons shoot to +x. The picture side is +z."""
from build import *
from plants import blade as frond,grass,leafy
import bean
FAT={}   # how much thicker a weapon gets, when it is not the usual 1.25
TIERS=['Starter','Common','Rare','Epic','Legendary']
def sd(u,v,Q):   # how far a point is from the outline Q; below 0 is inside
    d=np.full(u.shape,1e9);sg=np.ones(u.shape)
    for i in range(len(Q)):
        a,c=Q[i],Q[i-1];e=c-a;wx,wy=u-a[0],v-a[1];t=np.clip((wx*e[0]+wy*e[1])/(e@e+1e-12),0,1);d=np.minimum(d,np.hypot(wx-e[0]*t,wy-e[1]*t));k=(v>=a[1]);l=(v<c[1]);m=(e[0]*wy>e[1]*wx);sg=np.where((k&l&m)|(~k&~l&~m),-sg,sg)
    return d*sg
class Flat2:   # an outline measured once on a fine grid, so that thick and thin parts can share it
    def __init__(s,Q,m=.05,g=.0028):
        from scipy.ndimage import map_coordinates as mc
        Q=np.array(Q,float);s.lo=Q.min(0)-m;s.hi=Q.max(0)+m;s.g=g;x,y=[np.arange(a,b+g,g) for a,b in zip(s.lo,s.hi)];s.D=sd(*np.meshgrid(x,y,indexing='ij'),Q);s.mc=mc
    def __call__(s,u,v):return s.mc(s.D,[(u-s.lo[0])/s.g,(v-s.lo[1])/s.g],order=1,mode='nearest')
def steel(b,Q,slot='Steel',edge='Edge',th=.016,w=.026,z=0,g=.0056,keep=.34,groove=None):   # a blade cut to the outline Q: a thick middle and a bright sharp edge of width w
    F=Flat2(Q);lo,hi=V(*F.lo,z-th-.02)+V(.035,.035,0),V(*F.hi,z+th+.02)-V(.035,.035,0)
    b.add(lambda p:np.maximum(F(p[...,0],p[...,1])*.9,abs(p[...,2]-z)-.0040-np.clip(-F(p[...,0],p[...,1])/w,0,1)*(th*.80-.0040))*.9,lo,hi,edge,g,None,keep)
    def mid(p):
        s=F(p[...,0],p[...,1])+w;d=both(s,abs(p[...,2]-z)-th,.007)
        return d if groove is None else np.maximum(d,-np.maximum(groove(p),th*.55-abs(p[...,2]-z)))
    b.add(mid,lo,hi,slot,g,None,keep)
def plate2(b,Q,slot,th=.012,z=0,rnd=.006,g=.0056,keep=.34):F=Flat2(Q);b.add(lambda p:both(F(p[...,0],p[...,1]),abs(p[...,2]-z)-th,rnd),V(*F.lo,z-th-.02)+V(.035,.035,0),V(*F.hi,z+th+.02)-V(.035,.035,0),slot,g,None,keep)
def curve(P,n=24):return [V(*(list(q)+[0]*(3-len(q)))) for q in smooth([list(q)+[0]*(3-len(q)) for q in P],n)]
def out(*P,n=40):return [q[:2] for q in curve(P,n)]   # part of an outline through these points
def wrap(b,slot,y0,y1,r,t=7,w=.0085,x=0,z=0):   # a band wound around a handle
    n=t*9;rod(b,slot,[V(x+r*C(a),y0+(y1-y0)*k,z+r*S(a)) for k,a in zip(np.linspace(0,1,n),np.linspace(0,2*np.pi*t,n))],w,.0056,None,.3)
def round_(b,slot,y,L,x=0,z=0,n=22):lathe(b,(slot,),(x,y,z),L,n)
def knob(b,c,r,slot='Gold',m=14):b.ball(c,(r,)*3 if np.isscalar(r) else r,slot,m=m)
def mul(q,ax=(0,1,0),front=(0,0,1),t=(0,0,0),s=1):   # stands what is in the bag q along ax, makes it s times as big and moves it to t
    y=V(*ax)/np.linalg.norm(ax);z=V(*front);z=z-(z@y)*y;z/=np.linalg.norm(z);M=np.stack([np.cross(y,z),y,z]);o=Bag()
    o.L=[((v@M)*s+V(*t),n@M,i,sl,w,bb) for v,n,i,sl,w,bb in q.L];o.F=dict(q.F);return o
def into(b,q):
    for k,x in enumerate(q.L):
        b.L.append(x)
        if k in q.F:b.F[len(b.L)-1]=q.F[k]
def along(b,f,ax,t=(0,0,0),s=1,front=(0,0,1)):q=Bag();f(q);into(b,mul(q,ax,front,t,s))   # f draws upright, then it is laid along ax
def bow(b,P,r,slot,string='String',sr=.0045,n=26,g=.0060):   # P: from the lower tip to the upper tip
    P=curve(P,n);rod(b,slot,P,r if hasattr(r,'__len__') and len(r)==n else list(np.interp(np.linspace(-1,1,n),np.linspace(-1,1,len(r)),r)),g,None,.36);cyl(b,string,P[0],P[-1],sr,6);return P
def arrow(b,x0,x1,y=0,z=0,shaft='Wood',head='Edge',feather='Feather',r=.0085,s=1,loose=False):   # a loose arrow can fly off the bow: its colors start with ~
    if loose:shaft,head,feather='~'+shaft,'~'+head,'~'+feather
    cyl(b,shaft,(x0,y,z),(x1,y,z),r,8);h=x1;H=[(h-.012,y-.030*s),(h+.085*s,y),(h-.012,y+.030*s),(h+.012*s,y)];plate2(b,H,head,.0075,z,.004,.0048)
    for a in(0,2.09,4.19):
        d=V(0,C(a),S(a));q=[V(x0+.010,y,z)+d*r*.5,V(x0-.012,y,z)+d*.032*s,V(x0+.052*s,y,z)+d*.030*s,V(x0+.090*s,y,z)+d*r*.5];n=np.cross(q[1]-q[0],q[2]-q[0]);n/=np.linalg.norm(n);b.put(np.array(q*2),np.array([n]*4+[-n]*4),np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),feather)
def tassel(b,c,s=1,sl='Tassel',top='Gold',sway=(.02,0,.01)):
    c=V(*c);e=c+V(*sway)*s-V(0,.05,0)*s;cyl(b,top,c,e,.0045*s,6);knob(b,e,.016*s,top,10);[rod(b,sl,[e-V(0,.006,0),e+V(C(a)*.012,-.05,S(a)*.012)*s,e+V(C(a)*.020+.012,-.125,S(a)*.020)*s],[.011*s,.012*s,.006*s],.0054,None,.3) for a in np.arange(5)*1.257]
def dragon(b,sl='Gold',mane='Red',horn='Bone',eye='Glow'):   # a dragon head that looks to +x with its mouth open
    b.add(lambda p:(lambda q:np.minimum(cut(sm(.030,ell(q,(-.03,.035,0),(.105,.085,.082)),cone(q,(.02,.045,0),(.165,.040,0),.056,.040),ell(q,(.180,.066,.024),(.024,.022,.020)),ell(q,(.055,.095,.050),(.036,.022,.022))),cone(q,(.0,-.022,0),(.24,-.030,0),.020,.034),.010),sm(.03,cone(q,(-.05,-.035,0),(.135,-.088,0),.046,.026),ell(q,(-.07,.0,0),(.075,.075,.07)))))(ax(p)),(-.17,-.14,-.12),(.23,.14,.12),sl,.0062,None,.36)
    b.ball((.02,-.022,0),(.115,.022,.036),'Mouth',(0,1,0),m=14)
    for s in(-1,1):
        b.ball((.062,.082,s*.060),(.022,.022,.018),eye,m=12);b.ball((.072,.084,s*.074),(.009,.012,.008),'Dark',m=8);[cyl(b,'White',(x,y,s*zz),(x+.004,y-h,s*zz),.0085,6,.0005) for x,y,zz,h in((.165,.020,.028,.040),(.125,.018,.034,.026),(.085,.016,.038,.022))];[cyl(b,'White',(x,y,s*zz),(x,y+h,s*zz),.0075,6,.0005) for x,y,zz,h in((.135,-.066,.018,.032),(.095,-.056,.026,.022))]
        rod(b,horn,curve([(-.045,.100,s*.040),(-.13,.155,s*.060),(-.225,.165,s*.075),(-.265,.215,s*.080)],12),list(np.linspace(.021,.006,12)),.0056);rod(b,mane,curve([(.175,.045,s*.036),(.20,.075,s*.090),(.12,.085,s*.130),(.05,.040,s*.150)],12),list(np.linspace(.010,.004,12)),.0052)
        [fin(b,mane,V(-.055,y,s*.066),V(-.055,y,s*.066)+V(-.145,dy,s*.050),.030,.012,(0,.3,s)) for y,dy in((.060,.060),(.01,.01),(-.040,-.050))]
    [fin(b,mane,V(x,.095-.1*max(0,-x-.05),0),V(x-.085,.175-.1*max(0,-x-.05),0),.026,.010) for x in(.02,-.035,-.09)]
def snake(b,P,r,sl='Snake',belly='SnakeB',head=(1,0,0),s=1):   # a snake through the points P, ending in a head
    n=max(20,len(P)*5);P=curve(P,n);R=np.interp(np.linspace(0,1,n),(0,.25,.8,1),(.15*r,.85*r,r,.85*r));f=tube(P,list(R));lo,hi=box(P,r+.02);b.add(lambda p:f(p)+.0018*S(p[...,0]*150)*S(p[...,1]*150+p[...,2]*90),lo,hi,sl,.0056,None,.36);h=V(*head)/np.linalg.norm(head);c=P[-1]
    def hd(q):q.add(lambda p:sm(.012,ell(p,(0,.012,0),(.036,.044,.024)),ell(p,(0,.048,.002),(.026,.034,.018))),(-.05,-.05,-.04),(.05,.10,.04),sl,.0050,None,.4);[q.ball((g*.022,.034,.020),(.0095,)*3,'Glow',m=9) for g in(-1,1)];[rod(q,'Red',[V(0,.075,.008),V(0,.100,.010),V(g*.012,.118,.011)],.0035,.0044) for g in(-1,1)]
    along(b,hd,h,c,s)
def publish_weapons(L,name):   # L: id, name, about, make, (power, speed, reach) out of 10, how it is held, size in the hand, color of the shot, colors. First five close up, then five far away
    o=[]
    for k,(i,n,about,f,stats,hold,size,shot,C0) in enumerate(L):
        bean.LIMIT=9000+1500*(k%5);b=f();fat=V(*FAT.get(i,(1.25,1,1.25) if hold=='up' else (1,1,1)));b.L=[(v*fat,(n0/fat)/np.linalg.norm(n0/fat,axis=1,keepdims=True),*r) for v,n0,*r in b.L];P=np.concatenate([x[0] for x in b.L]);lo,hi=P.min(0),P.max(0);d=b.save();print(name,i,d['t'],'size',(hi-lo).round(2),[s for s in d['slots'] if s.lstrip('~') not in C0],flush=True)
        o.append(dict(id=i,name=n,about=about,tier=TIERS[k%5],cost=k%5,weapon='far' if k>4 else 'near',stats=stats,hold=hold,size=size,shot=shot,mid=[round(float(q),3) for q in (lo+hi)/2],big=round(float(max(hi[0]-lo[0],(hi[1]-lo[1])*.92,.95)),3),colors={**{a:v for a,v in C0.items() if a in d['slots']},**{s:C0[s[1:]] for s in d['slots'] if s[0]=='~'}},mesh=d))
    json.dump(o,open(f'beans/weapon-{name}.json','w'));print(os.path.getsize(f'beans/weapon-{name}.json')//1024,'KB')
