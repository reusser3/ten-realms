"""Pieces that several realms use"""
from bean import *
from realm_greek import barearms,skirt,sandals,tube,box
ang=lambda p:np.arctan2(p[...,0],p[...,2])
def leaf(p,a,c,w,th=.007,n=(0,0,1),pw=.7,bend=0):   # a flat leaf, feather or fin from a to c
    a=V(*a);c=V(*c);d=c-a;L=np.linalg.norm(d);d/=L;n=V(*n);n=n-(n@d)*d;n/=np.linalg.norm(n);e=np.cross(d,n);q0=p-a;u=q0@d/L;r=w*np.sin(np.clip(u*.93+.05,0,1)*np.pi)**pw;h=q0@n-bend*4*u*(1-u);return np.maximum(np.maximum(abs(q0@e)-r,abs(h)-th),np.maximum(-u,u-1)*L)*.75
def fin(b,slot,a,c,w,th=.007,n=(0,0,1),pw=.7,bend=0,g=.0058,keep=.35,wt=None):b.add(lambda p:leaf(p,a,c,w,th,n,pw,bend),*box([a,c],w+.03+abs(bend)),slot,g,wt,keep)
def rod(b,slot,P,r,g=.0056,w=None,keep=.3):b.add(tube(P,r),*box(P,(max(r) if hasattr(r,'__len__') else r)+.015),slot,g,w,keep)
hoodf=lambda p,g=0:ell(p,(0,HC[1]+.012,-.012),(HR[0]*1.19+g,HR[1]*1.12+g,HR[2]*1.24+g))
opening=lambda p,y=-.030,w=.84,h=.60:ell(p,(0,HC[1]+y,.24),(HR[0]*w,HR[1]*h,.26))
def hood(b,slot,tex=lambda p:0,extra=None,op=opening,neck=.028,rim=None,keep=.22,hi=.42):
    b.add(lambda p:cut(sm(.05,hoodf(p),both(core(ax(p))-neck,abs(p[...,1]-NK)-.07,.02),*([extra(p)] if extra else []))+tex(p),op(p),.014),(-.30,NK-.09,-.30),(.30,TOP+.14,hi),slot,.0070,None,keep)
    if rim:b.add(lambda p:np.sqrt(op(p)**2+hoodf(p)**2)-.017,(-.26,HC[1]-.27,.0),(.26,HC[1]+.26,.32),rim,.0062,None,.25)
def frontband(b,slot,segs,w,g=.022,th=None,keep=.3):   # bands that lie on the front of the body
    def f(p):
        d=9
        for x0,y0,x1,y1 in segs:
            a=V(x0,y0);e=V(x1-x0,y1-y0);L=e@e;k=np.clip(((p[...,0]-x0)*e[0]+(p[...,1]-y0)*e[1])/L,0,1);d=np.minimum(d,np.hypot(p[...,0]-x0-k*e[0],p[...,1]-y0-k*e[1])-w)
        return both(core(ax(p))-g,np.maximum(d,-p[...,2]),.006)
    b.add(f,(-.29,HEM-.06,-.02),(.29,NK+.06,.29),slot,.0060,None,keep)
def crossed(b,slot,g=.024,w=.017):frontband(b,slot,[(-.150,NK+.0,.045,HEM+.075),(.150,NK+.0,.0,NK-.110)],w,g)
def sashbelt(b,slot,y=HEM+.055,bw=.030,g=.026,knot=True):
    b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-g-.0022*np.sin(p[...,1]*210+p[...,0]*18),abs(p[...,1]-y)-bw,.012),(-.28,y-.045,-.26),(.28,y+.045,.26),slot,.0060,None,.25)
    if knot:
        z=fr(.06,y)+g;b.ball((.06,y,z+.004),(.030,.026,.020),slot);fin(b,slot,(.060,y,z+.012),(.085,y-.135,z+.030),.026,.007,(0,.1,1),.35);fin(b,slot,(.055,y,z+.010),(.030,y-.105,z+.028),.022,.007,(0,.1,1),.35)
def widesleeves(b,slot,trim,open_=1.75):
    f=lambda p,g=0:(lambda z:both(cone(z,(EX2,EY2,-.012),(WX+U[0]*.03,WY+U[1]*.03,.024),A1*.95+g,A1*open_+g),along(z)-.016,.008))(ax(p));b.add(f,(-.46,WY-.11,-.13),(.46,EY2+.06,.17),slot,.0064,armw,.22);b.add(lambda p:both(f(p,.006),abs(along(ax(p))-.004)-.015,.006),(-.47,WY-.12,-.14),(.47,WY+.10,.18),trim,.0060,armw,.22)
def held(b,slot,y0,y1,r,side=-1,g=.0056,keep=.3,z=.075):rod(b,slot,[(side*(HAND[0]-.02),y0,HAND[2]+z),(side*(HAND[0]-.02),y1,HAND[2]+z)],r,g,1.,keep);return V(side*(HAND[0]-.02),y1,HAND[2]+z)
def ring(b,slot,y,g,h=.012,keep=.25,f=None):b.add(lambda p:both((f or core)(ax(p))-g,abs(p[...,1]-y)-h,h*.8),(-.30,y-h-.02,-.29),(.30,y+h+.02,.30),slot,.0060,None,keep)
def beads(b,slot,y,g,n,r,span=np.pi,drop=0,f=None):
    for i in range(n):
        a=(i/(n-1)-.5)*span if span<6.28 else i*2*np.pi/n;yy=y-drop*np.cos(a);s,c=np.sin(a),np.cos(a);lo,hi=0,.6
        for _ in range(22):m=(lo+hi)/2;lo,hi=(m,hi) if (f or core)(np.array([[abs(s*m),yy,c*m]]))[0]<g else (lo,m)
        b.ball((s*lo,yy,c*lo),(r,)*3,slot if isinstance(slot,str) else slot[i%len(slot)],m=10)
def armring(b,slot,at=.075,r=1.25,h=.014):b.add(lambda p:(lambda z:both(arm(z,A1*(r-1)),abs(along(z)+at)-h,h*.7))(ax(p)),(-.44,WY-.03,-.11),(.44,SY+.04,.13),slot,.0058,armw,.25)
def topknot(b,slot,y=TOP):b.ball((0,y+.03,-.03),(.055,.055,.055),slot)
def scabbard(b,sheath,metal,tilt=1,L=.50,curve=.0,w=.026,y0=.40):
    z=bk(0,.40)-.062;d=V(.62*tilt,.78,0);c=V(0,y0,z);n=V(-.78*tilt,.62,0);P=[c+d*t*L+n*curve*(1-4*(t+.05)**2) for t in np.linspace(-.5,.26,9)];b.add(lambda p:np.minimum.reduce([cone(p*V(1,1,1.6)-V(0,0,z*.6),a,e,x,y) for a,e,x,y in zip(P[:-1],P[1:],np.linspace(w*.8,w*1.15,9),np.linspace(w*.8,w*1.15,9)[1:])])*.7,*box(P,.05),sheath,.0056,None,.3)
    e=P[-1];b.add(lambda p:cone(p*V(1,1,1),e-n*.055,e+n*.055,.015,.015),*box([e-n*.055,e+n*.055],.03),metal,.0052,None,.35);rod(b,sheath,[e+d*.01,e+d*.12],.0145);b.ball(e+d*.135,(.022,)*3,metal);b.ball(P[0],(w*.95,w*.95,w*.7),metal)
def strap(b,slot,s=1,g=.030,w=.014,low=HEM+.04):b.add(lambda p:both(core(ax(p))-g,abs(s*p[...,0]*.62+(p[...,1]-.40)*.78)-w,.006),(-.29,low,-.28),(.29,NK,.28),slot,.0062,None,.25)
def spindle(p,a,c,w,flat=1.,n=(0,0,1),pw=.6):   # a pointed roll, used for fish and flames
    a=V(*a);c=V(*c);d=c-a;L=np.linalg.norm(d);d/=L;n=V(*n);n=n-(n@d)*d;n/=np.linalg.norm(n);e=np.cross(d,n);q0=p-a;u=q0@d/L;r=w*np.sin(np.clip(u,.01,.99)*np.pi)**pw;return np.maximum(np.hypot(q0@e,(q0@n)/flat)-r,np.maximum(-u,u-1)*L)*.6*min(1,flat+.2)
def fire(b,slot,a,c,w,bend=(0,0,0),g=.0058,wt=None,keep=.28):   # a flame or curved spike that bends on the way
    a=V(*a);c=V(*c);B=V(*bend);P=[a+(c-a)*t+B*4*t*(1-t) for t in np.linspace(0,1,8)];R=[w*x for x in(.72,.95,1.,.92,.74,.52,.30,.08)];b.add(lambda p:sm(.012,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],R[:-1],R[1:])]),*box(P,w+.012),slot,g,wt,keep)
class Cracks:   # distance to the lines between random cells: used for lava and ice
    def __init__(s,size=.085,seed=1,n=None):r=np.random.RandomState(seed);v=V(1.1,1.35,1.1);n=n or int(v.prod()/size**3*1.1);s.t=cKDTree(r.rand(n,3)*v-V(.55,.05,.55))
    def __call__(s,p):d,_=s.t.query(p.reshape(-1,3),2);return ((d[:,1]-d[:,0])*.5).reshape(p.shape[:-1])
def cracked(b,f,lo,hi,rock,glow,cr,w=.0055,deep=.008,g=.0062,wt=None,keep=.28):   # rock with glowing cracks
    b.add(lambda p:f(p)+deep*1.3*np.clip(1-cr(p)/(w*1.9),0,1),lo,hi,rock,g,wt,keep);b.add(lambda p:np.maximum(f(p)+deep*.35,cr(p)-w),lo,hi,glow,.0058,wt,.35)
shag=lambda p,k=58,a=.008:a*np.sin(p[...,0]*k+np.sin(p[...,1]*31))*np.sin(p[...,1]*k*.82+1)*np.sin(p[...,2]*k+.6)
def furring(b,slot,y=NK-.008,g=.046,h=.046,a=.009):b.add(lambda p:both(sm(.03,core(ax(p))-g,cone(ax(p),(0,SY+.012,0),(SX,SY+.010,0),A0*1.35,A0*1.35)),abs(p[...,1]-y+p[...,2]*.08)-h,.03)+shag(p,62,a),(-.35,y-h-.05,-.31),(.35,y+h+.05,.32),slot,.0068,None,.28)
def shield(b,wood,paint,metal,R=.205,c=.415,dz=.050,n=4,twist=2.2):
    z=bk(0,c)-dz;sf=lambda p,g=0:(lambda r:np.maximum(abs(z-p[...,2]-.034*(1-(r/R)**2))-.011-g,r-R))(np.hypot(p[...,0],p[...,1]-c));lo,hi=V(-R-.02,c-R-.02,z-.07),V(R+.02,c+R+.02,z+.03);T=[(R*np.sin(a),c+R*np.cos(a),z) for a in np.linspace(0,2*np.pi,33)]
    b.add(sf,lo,hi,wood,.0066,None,.22);b.add(lambda p:np.maximum(sf(p,.0045),-np.sin(np.arctan2(p[...,0],p[...,1]-c)*n+np.hypot(p[...,0],p[...,1]-c)/R*twist)*.02),lo,hi,paint,.0056,None,.3);rod(b,metal,T,.016,.0060);b.ball((0,c,z-.036),(.050,.050,.034),metal,(0,0,-1),np.pi*.55)
    for i in range(8):a=i*np.pi/4+.39;b.ball((R*np.sin(a),c+R*np.cos(a),z-.014),(.010,.010,.008),paint,(0,0,-1),m=8)
    return z
def axe(b,wood,metal,edge,c,d,L=.27,size=.13,two=False,g=.0054,flip=1):
    c=V(*c);d=V(*d)/np.linalg.norm(d);e=V(-d[1],d[0],0)*flip;T=[c-d*L,c+d*L];rod(b,wood,T,.0155);h=c+d*(L-.065)
    def bl(p,r0=0):x=(p-h)@d;y=(p-h)@e;r=abs(y) if two else y;return np.maximum(np.maximum(np.maximum(abs(x)-(.024+.078*np.clip((r-.02)/(size*.8),0,1)**1.6),np.hypot(x*1.0,r)-size),np.maximum(r0-np.hypot(x,r) if r0 else -9,-.022-r)),abs(p[...,2]-c[2])-.016*np.clip(1.2-r/size,.14,1))*.8
    m=size+.02;b.add(bl,h-V(m,m,.03),h+V(m,m,.03),metal,g,None,.3);b.add(lambda p:bl(p,size*.84)-.003,h-V(m,m,.03),h+V(m,m,.03),edge,g,None,.35);b.ball(T[0],(.021,)*3,metal);b.ball(T[1],(.020,)*3,metal);return h
def legwraps(b,slot,y0=.10,y1=.185,n=4,r=1.10):b.add(lambda p:(lambda z:both(cone(z,(LX*1.02,y0-.03,0),(LX*1.02,y1+.03,0),LR*r,LR*r)+.0045*np.cos((z[...,1]-y0)/(y1-y0)*n*2*np.pi+z[...,0]*18),abs(z[...,1]-(y0+y1)/2)-(y1-y0)/2,.010))(ax(p)),(-.21,y0-.01,-.12),(.21,y1+.01,.12),slot,.0058,legw,.3)
def longskirt(b,slot,trim=None,low=.055,flare=.12,pleat=11,amp=.007,hemf=None,g=.007):
    f=lambda p:(lambda k:np.maximum(np.maximum(boxy(np.stack([p[...,0]/(1+flare*k),p[...,1]*0+TC[1],p[...,2]/(1+flare*k)/1.06],-1),TC,(TR[0]+g,.2,TR[2]+g),2.2),p[...,1]-HEM-.11),low+(hemf(p) if hemf else 0)-p[...,1])+amp*np.sin(ang(p)*pleat)*k)(np.clip((HEM+.09-p[...,1])/.27,0,1))
    b.add(f,(-.31,low-.03,-.30),(.31,HEM+.12,.30),slot,.0072,lambda v:legw(v)*.25,.2)
    if trim:b.add(lambda p:both(f(p)-.006,abs(p[...,1]-low-.026)-.016,.007),(-.32,low-.02,-.31),(.32,low+.06,.31),trim,.0064,lambda v:legw(v)*.25,.22)
    return f
def tricorn(b,slot,trim,cy=None,torn=lambda a:0,rise=.30,bw=1.52):
    cy=cy or HC[1]+HR[1]*.36;x,z=HR[0],HR[2];tri=lambda a:bw+.20*np.cos(3*a+np.pi)-torn(a);up=lambda a,r:cy+.055+np.clip(r-1.02,0,1)*(rise-.16*np.cos(3*a+np.pi));crown=lambda p,k=0:ell(p,(0,cy+.03,-.005),(x*1.12+k,TOP-cy+.075+k,z*1.13+k))
    def hat(p):a=ang(p);r=np.hypot(p[...,0]/x,p[...,2]/z);return su(np.maximum(abs(p[...,1]-up(a,r))-.017,np.maximum(r-tri(a),.85-r)*x)*.62,both(crown(p),-(p[...,1]-cy-.015),.01),.03)
    b.add(hat,(-.42,cy-.0,-.40),(.42,cy+.42,.40),slot,.0074,None,.2);b.add(lambda p:(lambda a:np.sqrt(((np.hypot(p[...,0]/x,p[...,2]/z)-tri(a))*x)**2+(p[...,1]-up(a,tri(a)))**2)*.7-.0115)(ang(p)),(-.43,cy,-.41),(.43,cy+.43,.41),trim,.0060,None,.28)
    return cy,crown
def coat(b,slot,trim,g=.026,low=HEM-.028,gap=.058,cuff=None,flare=.10,hem=lambda p:0,tail=.110):   # an open coat with long tails at the back
    op=lambda p:np.maximum(abs(p[...,0])-(gap+.05*np.clip((p[...,1]-TC[1])/.15,0,1)+.35*np.clip(HEM+.05-p[...,1],0,1)),-p[...,2])
    def f(p0,k=0):
        p=ax(p0);t=np.clip((HEM+.08-p[...,1])/.20,0,1);sk=np.maximum(boxy(np.stack([p[...,0]/(1+flare*t),p[...,1]*0+TC[1],p[...,2]/(1+flare*t)/1.05],-1),TC,(TR[0]+g+k,.2,TR[2]+g+k),2.25),p[...,1]-HEM-.10)+.006*np.sin(ang(p0)*9)*t;d=su(core(p)-g-k,arm(p,.016+k),.035);d=np.where(p[...,1]<HEM+.04,sk,np.minimum(d,sk));return np.maximum(np.maximum(d,np.maximum(p[...,1]-(NK-.010+k-p[...,2]*.10),tail+hem(p0)-k-p[...,1])),np.where((p[...,0]>SX)&(p[...,1]>HEM-.05)&(along(p)>-.4),np.where(arm(p,.05)<0,along(p)+.026,-9),-9))
    b.add(lambda p:cut(f(p),op(p),.008),(-.42,tail-.03,-.31),(.42,NK+.05,.31),slot,.0064,lambda v:np.where(v[:,1]<HEM-.02,0,armw(v)),.25)
    if trim:b.add(lambda p:both(f(p,.004),np.minimum(abs(op(p))-.012,np.maximum(p[...,1]-tail-hem(p)-.018,-op(p))),.005),(-.33,tail-.03,-.32),(.33,NK+.05,.32),trim,.0058,None,.3)
    return f
def plume(b,slot,P,w=.040,g=.0058):P=[V(*x) for x in P];n=len(P);W=[w*x for x in([.3,.95,1.,.75,.25] if n==5 else np.interp(np.linspace(0,1,n),(0,.3,.6,1),(.3,1,.9,.2)))];b.add(lambda p:np.minimum.reduce([cone(p*V(1,1,2),x*V(1,1,2),y*V(1,1,2),r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],W[:-1],W[1:])])*.6+.0022*np.sin((p[...,0]+p[...,1])*150),*box(P,w+.012),slot,g,None,.32)
def lantern(b,c,frame,glow,s=1.,wt=None):
    c=V(*c);b.add(lambda p:ell(p,c,(.036*s,.046*s,.036*s)),c-.06*s,c+.06*s,glow,.0056,wt,.3)
    for y in(-.050,.050):b.ball(c+V(0,y*s,0),(.045*s,.012*s,.045*s),frame,(0,1,0),w=wt)
    for i in range(4):a=i*np.pi/2+.78;x=V(np.sin(a),0,np.cos(a))*.040*s;rod(b,frame,[c+x+V(0,-.05*s,0),c+x+V(0,.05*s,0)],.0065,.0050,wt)
    b.ball(c+V(0,.066*s,0),(.022*s,.018*s,.022*s),frame,(0,1,0),w=wt);rod(b,frame,[c+V(.026*np.cos(a),.085+.026*np.sin(a),0)*s for a in np.linspace(0,2*np.pi,13)],.0055,.0048,wt)
def studs(b,slot,L,g,r=.014,f=None):
    for x,y in L:
        z=(fr if y>-9 else fr)(abs(x),y,f or core)+g;b.ball((x,y,z),(r,r,r*.7),slot,(x*2.5,0,1),np.pi*.6,12)
def disc(b,slot,c,n,r,h,g=.0058,wt=None,hole=0,keep=.28):   # a round plate or ring facing n
    c=V(*c);n=V(*n)/np.linalg.norm(n);f=lambda p:(lambda u,q0:np.maximum(both(np.linalg.norm(q0,axis=-1)-r,abs(u)-h,min(h,.010)),hole-np.linalg.norm(q0,axis=-1)))((p-c)@n,(p-c)-((p-c)@n)[...,None]*n);b.add(f,c-r-.015-h,c+r+.015+h,slot,g,wt,keep)
def flat(b,slot,o,pts,th=.010,x=(1,0,0),y=(0,1,0),g=.0056,wt=None,keep=.3,rnd=.003):   # a flat plate cut to the outline pts
    o=V(*o);x=V(*x)/np.linalg.norm(x);y=V(*y);y=y-(y@x)*x;y/=np.linalg.norm(y);n=np.cross(x,y);Q=np.array(pts,float)
    def f(p):
        u,v,h=(p-o)@x,(p-o)@y,(p-o)@n;d=np.full(u.shape,1e9);sg=np.ones(u.shape)
        for i in range(len(Q)):
            a,c=Q[i],Q[i-1];e=c-a;wx,wy=u-a[0],v-a[1];t=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1);d=np.minimum(d,np.hypot(wx-e[0]*t,wy-e[1]*t));k=(v>=a[1]);l=(v<c[1]);m=(e[0]*wy>e[1]*wx);sg=np.where((k&l&m)|(~k&~l&~m),-sg,sg)
        return both(d*sg-rnd,abs(h)-th,.006)
    b.add(f,*box([o+x*a+y*c for a,c in Q],th+.02),slot,g,wt,keep)
BOLT=[(.02,.5),(.20,.5),(.08,.12),(.22,.12),(-.12,-.5),(-.02,-.06),(-.18,-.06)]   # a lightning bolt, 1 high
bolt=lambda s,m=1:[(a*s*m,c*s) for a,c in BOLT]
def puffs(b,slot,L,k=.025,g=.0064,wt=None,keep=.22):   # a cloud made of round puffs: (x,y,z,r)
    L=[(V(*q0[:3]),q0[3]) for q0 in L];b.add(lambda p:sm(k,*[np.linalg.norm(p-c,axis=-1)-r for c,r in L]),np.min([c-r for c,r in L],0)-.02,np.max([c+r for c,r in L],0)+.02,slot,g,wt,keep)
def shell(b,slot,rim,c,r,n=(0,0,1),up=(0,1,0),wt=None,ribs=9,g=.0054):   # a scallop shell with its hinge at the bottom
    if r<.07:g=.0046;ribs=7
    c=V(*c);n=V(*n)/np.linalg.norm(n);up=V(*up);up=up-(up@n)*n;up/=np.linalg.norm(up);x=np.cross(up,n)
    def f(p,k=0):
        u,v,h=(p-c)@x,(p-c)@up+r*.75,(p-c)@n;R=np.hypot(u,v);t=np.arctan2(u,v);e=1.62*r*(1-.10*t*t)+.030*r*np.cos(t*ribs);return np.maximum(np.maximum(abs(h-.42*r*np.sin(np.clip(R/e,0,1)*np.pi*.80)-.05*r*np.cos(t*ribs)*np.clip(R/r,0,1))-max(.085*r,.0062)-k,R-e-k),(abs(t)-1.12)*np.maximum(R,.02))*.8
    lo,hi=c-r*1.35,c+r*1.35;b.add(f,lo,hi,slot,g,wt,.32);b.add(lambda p:np.maximum(f(p,.0045),-(np.hypot((p-c)@x,(p-c)@up+r*.75)-1.30*r*(1-.10*np.arctan2((p-c)@x,(p-c)@up+r*.75)**2))),lo,hi,rim,g,wt,.32)
    h=c-up*r*.80;b.add(lambda p:boxy((p-h)@np.stack([x,up,n],1),(0,0,0),(r*.42,r*.15,r*.13),3),h-r*.5,h+r*.5,slot,.0052,wt,.35)
def publish(FIT,name):
    import sys;o=[]
    for f in FIT:
        if len(sys.argv)>1 and f['id'] not in sys.argv[1:]:continue
        d=f['make']().save();o.append({**{k:v for k,v in f.items() if k!='make'},'mesh':d});print(name,f['id'],d['t'],[s for s in d['slots'] if s not in f['colors'] and s not in('Skin','Eyes')],flush=True)
    json.dump(o,open(f'beans/{name}.json','w'));print(os.path.getsize(f'beans/{name}.json')//1024,'KB')
def fits(*L):T=['Starter','Common','Rare','Epic','Legendary'];return [dict(id=i,name=n,tier=T[k],cost=k,hat=h,hands=a,make=f,colors=c) for k,(i,n,h,a,f,c) in enumerate(L)]
