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
def strap(b,slot,s=1,g=.030,w=.014):b.add(lambda p:both(core(ax(p))-g,abs(s*p[...,0]*.62+(p[...,1]-.40)*.78)-w,.006),(-.29,HEM+.04,-.28),(.29,NK,.28),slot,.0062,None,.25)
def publish(FIT,name):
    import sys;o=[]
    for f in FIT:
        if len(sys.argv)>1 and f['id'] not in sys.argv[1:]:continue
        d=f['make']().save();o.append({**{k:v for k,v in f.items() if k!='make'},'mesh':d});print(name,f['id'],d['t'],[s for s in d['slots'] if s not in f['colors'] and s not in('Skin','Eyes')],flush=True)
    json.dump(o,open(f'beans/{name}.json','w'));print(os.path.getsize(f'beans/{name}.json')//1024,'KB')
def fits(*L):T=['Starter','Common','Rare','Epic','Legendary'];return [dict(id=i,name=n,tier=T[k],cost=k,hat=h,hands=a,make=f,colors=c) for k,(i,n,h,a,f,c) in enumerate(L)]
