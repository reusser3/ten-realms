"""Ships, sculpted the same way as the characters. The bow points to +x. One unit is about two units in the game."""
from bean import *
from wear import leaf,fin,rod,flat,fire,puffs,spindle,shag,BOLT
from realm_greek import tube,box
import bean
bean.LIMIT=60000   # ships are bigger than characters, so they may have more detail
S=np.sin;C=np.cos
class Hull:
    """A boat shape: length, width, side height, and how much the ends rise and lean out"""
    def __init__(s,L=1.4,W=.60,H=.26,D=.20,bow=.16,stern=.16,lean=.06,e=2.4,fat=.72,tip=.75):s.L,s.W,s.H,s.D,s.bow,s.stern,s.lean,s.e,s.fat,s.tip=L,W,H,D,bow,stern,lean,e,fat,tip
    def u(s,x):return np.clip(x/s.L+.5,0,1)
    def top(s,x):t=x/s.L*2;return s.H+s.bow*np.clip(t,0,1.4)**2.2+s.stern*np.clip(-t,0,1.4)**2.2
    def low(s,x):t=x/s.L*2;return -s.D+(s.bow+s.D)*.75*np.clip(t-.25,0,2)**2.0+(s.stern+s.D)*.40*np.clip(-t-.45,0,2)**2.0
    def wide(s,x):u=s.u(x);f=np.clip((1-u)/(1-.50),0,1)**s.tip;b=.70+.30*np.clip(u/.45,0,1)**.8;return s.W/2*np.where(u>.50,f**.80*1.0,1)*b+.004
    def f(s,p,g=0):
        y=p[...,1];x=p[...,0]-s.lean*np.clip(y,0,1)*np.sign(p[...,0])*(abs(p[...,0])/s.L*2);T=s.top(x);B=s.low(x);w=s.wide(x);h=np.maximum(T-B,.02);v=np.clip((T-y)/h,0,1.6);r=((abs(p[...,2])/w)**s.e+v**(s.e*1.15)+1e-9)**(1/s.e);d=(r-1)*np.minimum(w,h)*s.fat;return np.maximum(np.maximum(d-g,(y-T)-g*0),abs(x)-s.L/2-g)
def hull(b,H,wood='Hull',deck='Deck',rail='Rail',planks=.052,rr=.026,deckd=.085,wall=.030,g=.0088):
    gv=lambda p:.0060*np.clip(1-abs(S(p[...,1]*np.pi/planks+S(p[...,0]*2)*.4))*4.2,0,1)
    lo,hi=V(-H.L/2-H.lean-.06,-H.D-.02,-H.W/2-.05),V(H.L/2+H.lean+.10,H.H+max(H.bow,H.stern)*1.4+.05,H.W/2+.05)
    b.add(lambda p:cut(H.f(p)+gv(p),np.maximum(H.f(p,-wall),H.top(p[...,0])-deckd-p[...,1]),.004),lo,hi,wood,g,None,.30)
    b.add(lambda p:np.maximum(H.f(p,-wall+.006),abs(p[...,1]-H.top(p[...,0])+deckd+.004)-.008)+.0045*np.clip(1-abs(S(p[...,2]*np.pi/.055))*5,0,1),lo,hi,deck,g,None,.25)
    rim=lambda p:np.sqrt(H.f(p,.004-wall*.5)**2*1.0+(p[...,1]-H.top(p[...,0]))**2)
    def rl(p):x=p[...,0]-H.lean*np.clip(p[...,1],0,1)*np.sign(p[...,0])*(abs(p[...,0])/H.L*2);w=H.wide(x)-wall*.5;q0=np.where(abs(x)<H.L/2-.012,abs(abs(p[...,2])-w),np.hypot(np.maximum(abs(x)-H.L/2+.012,0),np.maximum(abs(p[...,2])-w,0)));return (np.hypot(q0*.92,p[...,1]-H.top(np.clip(x,-H.L/2,H.L/2)))-rr)*.8
    b.add(rl,lo-.02,hi+.03,rail,g*.9,None,.28)
    return H
def stripe(b,H,slot,y,h,g=.010):   # a band around the hull, y below the rail
    b.add(lambda p:both(np.maximum(H.f(p,g),-H.f(p,-.02)),abs(H.top(p[...,0])-p[...,1]-y)-h,.006),(-H.L/2-.12,-H.D-.02,-H.W/2-.05),(H.L/2+.16,H.H+max(H.bow,H.stern)*1.4,H.W/2+.05),slot,.0088,None,.28)
def sail(b,slot,x,y0,h,w,bulge=.13,top=.86,th=.011,emblem=None,eslot='Emblem',patch=None,g=.0088,ragged=0,sq=5):
    yc=y0+h/2;X=lambda p:x+bulge*(1-np.clip(abs(p[...,2]/w)*2,0,1.2)**2)*(1-.62*np.clip(abs(p[...,1]-yc)/h*2,0,1.2)**2)
    def out(p,k=0):v=(p[...,1]-yc)/h*2;ww=w/2*(1-(1-top)*(v+1)/2);e=((abs(p[...,2])/ww)**sq+abs(v)**sq+1e-9)**(1/sq);d=(e-1)*min(w,h)/2;sc=.030*(1-np.clip(abs(p[...,2]/w)*2,0,1)**2);d=np.maximum(d,(y0+sc-p[...,1])*.9);return d+(ragged*abs(S(p[...,2]*42+1))*np.clip(-v,0,1) if ragged else 0)+k
    f=lambda p,k=0:np.maximum(abs(p[...,0]-X(p))-th-k+.0035*np.clip(1-abs(S((p[...,1]-y0)*np.pi/(h/3)))*7,0,1),out(p))*.72
    lo,hi=(x-.05,y0-.03,-w/2-.04),(x+bulge+.05,y0+h+.03,w/2+.04);b.add(f,lo,hi,slot,g,None,.25)
    if emblem:b.add(lambda p:np.maximum(f(p,.0065),emblem(p[...,2],p[...,1]-yc)),lo,hi,eslot,g*.72,None,.3)
    if patch:
        for z,y,s,sl in patch:b.add(lambda p:np.maximum(f(p,.0055),np.maximum(abs(p[...,2]-z+.1*(p[...,1]-yc-y)),abs(p[...,1]-yc-y))-s),lo,hi,sl,g*.8,None,.3)
def skull2(s=1):
    def f(z,y):
        z=z/s;y=y/s;a=abs(z);head=np.hypot(z*.95,y-.030)-.075;jaw=np.maximum(a-.040,abs(y+.052)-.030);d=np.minimum(head,jaw);d=np.maximum(d,.024-np.hypot(a-.032,y-.022));d=np.maximum(d,.010-np.hypot(z,y+.012)*1.0)
        for sg in(-1,1):e=V(.86,.50);t=np.clip((z*sg*e[0]+(y+.030)*e[1]),-.135,.135);c=np.hypot(z*sg-t*e[0],y+.030-t*e[1])-.0155;k=np.minimum.reduce([np.hypot(z*sg-q*.137*e[0]+o*.012,y+.030-q*.137*e[1]-o*.016)-.021 for q in(-1,1) for o in(-1,1)]);d=np.minimum(d,np.maximum(np.minimum(c,k),-(np.minimum(head,jaw)-.012)))
        return d*s
    return f
def cannon(b,x,y,z,sgn,r=.042,L=.17,wood='Trim'):
    a=V(x,y,z);d=V(0,.10,sgn);d/=np.linalg.norm(d);rod(b,'Iron',[a-d*L*.45,a-d*L*.1,a+d*L*.62],[r*1.12,r*1.05,r*.80],.0066);c=a+d*L*.66;b.add(lambda p:(lambda u,q0:np.maximum(np.maximum(abs(u)-.020,np.linalg.norm(q0,axis=-1)-r*1.15),r*.62-np.linalg.norm(q0,axis=-1)))((p-c)@d,(p-c)-((p-c)@d)[...,None]*d),c-r*1.6,c+r*1.6,'Brass',.0062,None,.3);b.ball(c-d*.004,(r*.68,)*3,'Dark');b.ball(a-d*(L*.45+r*1.15),(r*.42,)*3,'Brass')
    rod(b,'Brass',[a-d*L*.02,a+d*L*.02],r*1.16,.0062);b.add(lambda p:boxy(p,a-V(0,r*1.25,0)-d*.03,(r*1.05,r*.65,L*.42),4),a-V(r*2,r*3,L),a+V(r*2,r,L),wood,.0068,None,.25)
def lantern2(b,c,s=1):
    c=V(*c);b.add(lambda p:ell(p,c,(.034*s,.044*s,.034*s)),c-.06*s,c+.06*s,'Glow',.0062,None,.3)
    for y in(-.048,.050):b.ball(c+V(0,y*s,0),(.044*s,.013*s,.044*s),'Brass',(0,1,0))
    for i in range(4):a=i*np.pi/2+.78;q0=V(S(a),0,C(a))*.040*s;rod(b,'Brass',[c+q0-V(0,.048*s,0),c+q0+V(0,.048*s,0)],.0065*s,.0056)
    b.ball(c+V(0,.070*s,0),(.018*s,)*3,'Brass')
def flag(b,slot,x,y,s=.16,wave=.018):
    f=lambda p:np.maximum(np.maximum(abs(p[...,2]-wave*S((p[...,0]-x)*34))-.0075,abs(p[...,1]-y)-s*.30*(1+.0*p[...,0])),np.maximum(p[...,0]-x,x-s*1.15-p[...,0]+.40*(s*.30-abs(p[...,1]-y))*-1+0*p[...,0]))*.8;b.add(f,(x-s*1.4,y-s*.4,-.05),(x+.02,y+s*.4,.05),slot,.0070,None,.3)
def window(b,c,n,s=.045,round_=False):
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);x/=np.linalg.norm(x);y=np.cross(n,x);q=lambda p:np.stack([(p-c)@x,(p-c)@y,(p-c)@n],-1);e=2 if round_ else 4;sh=lambda p,k:(lambda a:np.maximum(((abs(a[...,0]))**e+(abs(a[...,1])*(1 if round_ else .84))**e+1e-12)**(1/e)-k,abs(a[...,2])-.013))(q(p));b.add(lambda p:np.maximum(sh(p,s*1.32),s*.98-np.maximum(sh(p,0),-9)*1.0) if 0 else sh(p,s*1.34),c-s*2,c+s*2,'Rail',.0062,None,.28);c2=c+n*.007;b.add(lambda p:(lambda a:np.maximum(((abs(a[...,0]))**e+(abs(a[...,1])*(1 if round_ else .84))**e+1e-12)**(1/e)-s,abs(a[...,2]-.008)-.012))(q(p)),c-s*2,c+s*2,'Glow',.0060,None,.28);rod(b,'Rail',[c+y*s*1.05+n*.020,c-y*s*1.05+n*.020],.0065,.0054);rod(b,'Rail',[c+x*s+n*.020,c-x*s+n*.020],.0065,.0054)
def wheel(b,c,r=.060):
    c=V(*c);R=[c+V(0,C(a)*r,S(a)*r) for a in np.linspace(0,2*np.pi,21)];rod(b,'Rail',R,.0095,.0056)
    for i in range(4):a=i*np.pi/4;d=V(0,C(a),S(a));rod(b,'Rail',[c-d*r*1.38,c+d*r*1.38],.0065,.0054)
    b.ball(c,(.016,)*3,'Brass');rod(b,'Trim',[c-V(0,.13,0),c-V(0,.01,0)],[.026,.018],.0062)
def crate(b,c,s,slot='Trim',r=0):
    c=V(*c);R=lambda p:(lambda q0:np.stack([q0[...,0]*C(r)+q0[...,2]*S(r),q0[...,1],-q0[...,0]*S(r)+q0[...,2]*C(r)],-1))(p-c);b.add(lambda p:boxy(R(p),(0,0,0),(s*.90,s*.90,s*.90),8),c-s*1.6,c+s*1.6,'Deck',.0066,None,.25);b.add(lambda p:(lambda q0:np.maximum(boxy(q0,(0,0,0),(s,s,s),9),-(np.sort(abs(q0),-1)[...,1]-s*.70)))(R(p)),c-s*1.6,c+s*1.6,slot,.0062,None,.28)
def keg(b,c,r=.050,h=.060):c=V(*c);f=lambda p,g=0:np.maximum(np.hypot(p[...,0]-c[0],p[...,2]-c[2])-r*(1-.22*((p[...,1]-c[1])/h)**2)-g,abs(p[...,1]-c[1])-h);b.add(f,c-h*1.3,c+h*1.3,'Trim',.0066,None,.25);b.add(lambda p:np.maximum(f(p,.005),abs(abs(p[...,1]-c[1])-h*.6)-.009),c-h*1.3,c+h*1.3,'Iron',.0060,None,.28)
def ropes(b,x,top,H,xs,r=.0065):
    for s in(-1,1):
        P=[V(q0,H.top(np.array(q0))+.01,s*(H.wide(np.array(q0))-.012)) for q0 in xs]
        for q0 in P:rod(b,'Rope',[q0,V(x,top,s*.012)],r,.0056)
        for t in(.14,.28,.42,.56):rod(b,'Rope',[q0*(1-t)+V(x,top,s*.012)*t for q0 in(P[0],P[-1])],r*.9,.0056)
def tentacle(b,P,r0,slot='Kraken',sl2='Sucker',face=(0,1,0),n=9,end=.18,m=34):   # a tapering arm through the points P with suckers on the side `face`
    P=np.array(P,float);C1=[]
    for t in np.linspace(0,len(P)-1,m):
        i=min(int(t),len(P)-2);u=t-i;p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)];C1.append(.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3))
    R=r0*np.linspace(1,end,m);b.add(lambda p:np.minimum.reduce([cone(p,x,y,a,c) for x,y,a,c in zip(C1[:-1],C1[1:],R[:-1],R[1:])]),*box(C1,r0+.012),slot,.0076,None,.24);f=V(*face)
    for q in np.linspace(3,m-2,n).astype(int):d=C1[q]-C1[q-1];d/=np.linalg.norm(d);o=f-(f@d)*d;o/=np.linalg.norm(o)+1e-9;b.ball(C1[q]+o*R[q]*.84,(R[q]*.44,)*3,sl2,o,m=10)
    return C1
def oar(b,a,c,wood='Rail'):a=V(*a);c=V(*c);d=(c-a)/np.linalg.norm(c-a);rod(b,wood,[a,c],.013,.0060);fin(b,wood,c-d*.02,c+d*.17,.040,.009,(0,1,.2),.35)
def crew(L):   # light characters standing on deck, joined into one mesh with their own colors
    import importlib.util,sys as y;from scipy.sparse import coo_matrix
    a=y.argv;y.argv=['x','--'];src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pack.py')).read();e={'__file__':os.path.abspath(__file__)};exec(src[:src.index('class File')],e);y.argv=a
    P=[[] for _ in range(6)];slots=[];col={};n=0;sh=json.load(open('beans/shared.json'))
    for k,(realm,fit,hair,face,skin,hc,x,yy,z,t,w) in enumerate(L):
        q=[f for f in json.load(open(f'beans/{realm}.json')) if f['id']==fit][0];C0={'Eyes':'#17120f','Shine':'#ffffff','Shine2':'#8f7a70','Mouth':'#7a2f28','Teeth':'#ffffff','Cheeks':'#f0917e','Skin':skin,'Hair':hc,**q['colors']}
        for d,lim in[(sh['head'],900),(sh['face'][face],700),(q['mesh'],7000)]+([(sh['hands'],700)] if q['hands'] else [])+([(sh['under' if q['hat'] else 'hair'][hair],1200)] if q['hat']<2 else []):
            p,m,s0,w0,b0,I=e['thin'](e['read'](d),lim);v=p/32767*1.6;v=np.stack([v[:,0]*np.cos(t)+v[:,2]*np.sin(t),v[:,1],-v[:,0]*np.sin(t)+v[:,2]*np.cos(t)],-1)*w+V(x,yy,z);mm=m/127;mm=np.stack([mm[:,0]*np.cos(t)+mm[:,2]*np.sin(t),mm[:,1],-mm[:,0]*np.sin(t)+mm[:,2]*np.cos(t)],-1);ids=[]
            for g in d['slots']:
                key=f'{k}{g}'
                if key not in slots:slots.append(key);col[key]=C0.get(g,'#888888')
                ids.append(slots.index(key))
            for A,B in zip(P,(v,mm,np.array(ids)[s0],I+n)):A.append(B)
            n+=len(v)
    v,m,s0,I=[np.concatenate(P[i]) for i in range(4)];e2=lambda a:base64.b64encode(a.tobytes()).decode();assert n<65536
    return dict(slots=slots,p=e2((v/1.6*32767).astype(np.int16)),m=e2((m*127).astype(np.int8)),s=e2(s0.astype(np.uint8)),w=e2(np.zeros(n,np.uint8)),b=e2(np.zeros(n,np.uint8)),i=e2(I.astype(np.uint16)),t=len(I)),col
def publish_ships(L,name):   # L: id, name, about, (toughness, speed, cargo, weapons) out of 10, size, make, colors, crew
    T=['Starter','Common','Rare','Epic','Legendary'];o=[]
    for k,(i,n,about,stats,size,f,C0,cr) in enumerate(L):
        d=f().save();cm,cc=crew(cr);o.append(dict(id=i,name=n,about=about,tier=T[k],cost=k,ship=1,stats=stats,size=size,colors={a:v for a,v in C0.items() if a in d['slots']},mesh=d,crew=cm,crewc=cc));print(name,i,d['t'],[s for s in d['slots'] if s not in C0],flush=True)
    json.dump(o,open(f'beans/ship-{name}.json','w'));print(os.path.getsize(f'beans/ship-{name}.json')//1024,'KB')
