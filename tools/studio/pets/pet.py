"""Sculpts one animal out of soft shapes. Everything faces +z, y is up, the ground is y=0. b=1 is the baby, b=.5 the teen."""
import numpy as np,json,base64
from types import SimpleNamespace as NS
from skimage.measure import marching_cubes
import fast_simplification as fs
A=lambda *a:np.array(a,float)
LIGHT=1.   # how much detail to keep: 1 is everything, .15 is for phones (pack_critters.py sets it). Colors are cut after this, so their edges stay sharp.
def rot(r):
    if r is None:return None
    x,y,z=np.radians(r);cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return A([cy,0,sy],[0,1,0],[-sy,0,cy])@A([1,0,0],[0,cx,-sx],[0,sx,cx])@A([cz,-sz,0],[sz,cz,0],[0,0,1])
def ell(p,c,r,R):
    q=p-c.astype(p.dtype)
    if R is not None:q=q@R.astype(p.dtype)
    r=r.astype(p.dtype);k0=np.sqrt(((q/r)**2).sum(-1));k1=np.sqrt(((q/r**2)**2).sum(-1))+1e-6;return np.where(k0<1e-3,-r.min(),k0*(k0-1)/k1)
def cone(p,a,b,ra,rb):
    a=a.astype(p.dtype);ba=(b-a).astype(p.dtype);pa=p-a;h=np.clip((pa@ba)/(ba@ba+1e-9),0,1);return np.sqrt(((pa-h[...,None]*ba)**2).sum(-1))-(ra+(rb-ra)*h).astype(p.dtype)
def box(p,c,r,R,e):
    q=p-c.astype(p.dtype)
    if R is not None:q=q@R.astype(p.dtype)
    q=abs(q)-(r-e).astype(p.dtype);return np.sqrt((np.maximum(q,0)**2).sum(-1))+np.minimum(q.max(-1),0)-e
def smin(a,b,k):h=np.maximum(k-abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def spline(P,n=5):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        for t in np.arange(n)/n:a,b,c,d=Q[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
class Pet:
    soft=.022   # how far a joint blends into the next one. Jointed legs need more
    def __init__(s,b):s.age=b;s.b=b==1;s.pr=[];s.pt=[];s.late=[];s.bones=[('root',None,A(0,0,0))];s.pal=[];s.gh={};s.seat=(0,0);s.scale=1
    def m(s,a,b):
        """The value for this age: a full grown, b baby, and halfway between for a teen"""
        if s.age!=.5:return b if s.b else a
        if isinstance(a,(tuple,list)):return type(a)(s.m(x,y) for x,y in zip(a,b))
        return round((a+b)/2) if isinstance(a,int) and isinstance(b,int) and a>1 else (a+b)/2
    def bone(s,n,par,piv,mirror=False):
        if mirror:
            for e,g in(('l',1),('r',-1)):q=par+e if any(x[0]==par+e for x in s.bones) else par;s.bones.append((n+e,q,A(*piv)*A(g,1,1)))
        else:s.bones.append((n,par,A(*piv)))
    def add(s,f,lo,hi,col,bone,g,k,m):s.pr.append(NS(f=f,lo=lo,hi=hi,col=col,bone=bone,g=g,k=k,m=m))
    def e(s,c,r,col,bone='body',g='skin',k=.07,rt=None,m=None):
        c,r,R=A(*c),A(*r),rot(rt);w=np.full(3,r.max()) if R is not None else r;s.add(lambda p:ell(p,c,r,R),c-w,c+w,col,bone,g,k,abs(c[0])>1e-6 if m is None else m)
    def x(s,c,r,col,bone='body',g='hard',k=.004,rt=None,e=.02,m=None):
        c,r,R=A(*c),A(*r),rot(rt);w=np.full(3,np.linalg.norm(r)) if R is not None else r;s.add(lambda p:box(p,c,r,R,e),c-w,c+w,col,bone,g,k,abs(c[0])>1e-6 if m is None else m)
    def c(s,a,b,ra,rb,col,bone='body',g='skin',k=.06,m=None):
        a,b=A(*a),A(*b);r=max(ra,rb);s.add(lambda p:cone(p,a,b,ra,rb),np.minimum(a,b)-r,np.maximum(a,b)+r,col,bone,g,k,(abs(a[0])>1e-6 or abs(b[0])>1e-6) if m is None else m)
    def t(s,P,R,col,bone='body',g='skin',k=.05,m=None,n=5):
        Q=spline(P,n);r=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(R)),R);w=r.max()
        s.add(lambda p:np.minimum.reduce([cone(p,Q[i],Q[i+1],r[i],r[i+1]) for i in range(len(Q)-1)]),Q.min(0)-w,Q.max(0)+w,col,bone,g,k,any(abs(q[0])>1e-6 for q in P) if m is None else m)
    def paint(s,c,r,col,rt=None,m=None,g='skin',only=None,on=None):c,r,R=A(*c),A(*r),rot(rt);s.pt.append(NS(f=lambda p:ell(p,c,r,R),col=col,m=abs(c[0])>1e-6 if m is None else m,g=g,only=only,on=on))
    def paintf(s,f,col,g='skin',only=None,on=None):s.pt.append(NS(f=f,col=col,m=False,g=g,only=only,on=on))
    # pieces that sit on the finished surface: found from a point inside, looking along d
    def stud(s,o,d,r,col,bone='body',sink=.35,m=None,g='skin',up=None,also=None):s.late.append(NS(o=A(*o),d=A(*d)/np.linalg.norm(d),r=A(*r),col=col,bone=bone,sink=sink,m=abs(o[0])+abs(d[0])>1e-6 if m is None else m,g=g,also=also))
    def eye(s,o,d,w=.045,h=.06,iris=None,bone='head',col='Eye',lid=None):
        def also(P,put,n,u,x):
            z=.55*w
            if iris:put(P+n*z*.62,(w*.62,h*.70,w*.34),'Eye',n)
            f=z*.90 if not iris else z*1.10
            put(P+n*f+u*h*.36+x*w*.26,(w*.27,h*.23,w*.12),'Shine',n)
            if s.b:put(P+n*f*.98-u*h*.38-x*w*.28,(w*.15,h*.12,w*.09),'Shine',n)
            if lid:
                a=P+u*h*1.05-x*0;I=A(-1,0,0) if P[0]>0 else A(1,0,0)
                put(a+I*w*.15+n*w*.10,(w*1.05,h*.20,w*.34),lid,n,tilt=16 if P[0]>0 else -16)
        s.stud(o,d,(w,h,w*.55),iris or col,bone,.45,also=also)
    def field(s,p,g,m=1e9):
        d=None;q=p.copy();q[...,0]=abs(q[...,0])
        for z in s.pr:
            if z.g!=g:continue
            e=z.f(q if z.m else p);d=e if d is None else smin(d,e,z.k*s.kk)
        return d
    def surf(s,o,d,g='skin',out=0):
        t=np.linspace(0,1.6,1600);v=s.field(o+t[:,None]*d,g);i=np.argmax(v<0 if out else v>0);return o+t[i]*d
    def norm(s,v,g):
        e=.002;n=np.stack([s.field(v+o,g)-s.field(v-o,g) for o in np.eye(3)*e],-1);return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
    def ci(s,c):
        if c not in s.pal:s.pal.append(c)
        return s.pal.index(c)
    def build(s,h=.0175,keep=.62):
        s.kk=1;O=[];names=[b[0] for b in s.bones]
        def bones(v,L):
            D=np.full((len(v),len(names)),9.);q=v.copy();q[:,0]=abs(q[:,0])
            for z in L:
                d=z.f(q if z.m else v)
                if z.m and z.bone+'l' in names:
                    for e,ok in(('l',v[:,0]>=0),('r',v[:,0]<0)):j=names.index(z.bone+e);D[ok,j]=np.minimum(D[ok,j],d[ok])
                else:j=names.index(z.bone);D[:,j]=np.minimum(D[:,j],d)
            o=np.argsort(D,1)[:,:2];a=np.take_along_axis(D,o,1);w=1/(1+np.exp(-(a[:,1]-a[:,0])/s.soft));return o,w
        for g in dict.fromkeys(z.g for z in s.pr):
            L=[z for z in s.pr if z.g==g];hh=s.gh.get(g,h if g=='skin' else h*.72);lo=np.min([np.minimum(z.lo,z.lo*A(-1,1,1)-0) if z.m else z.lo for z in L],0);hi=np.max([z.hi for z in L],0)
            for z in L:
                if z.m:lo[0]=min(lo[0],-z.hi[0]);hi[0]=max(hi[0],z.hi[0])
            lo-=hh*2.5;hi+=hh*2.5;ax=[np.arange(a,b+hh,hh,dtype=np.float32) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);F=np.concatenate([s.field(G[i:i+24],g) for i in range(0,len(G),24)])
            v,f,_,_=marching_cubes(F,0,spacing=(hh,)*3);v=v+lo;v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),1-keep*LIGHT if g=='skin' else 1-.5*min(1,LIGHT*1.25),agg=2 if LIGHT==1 else 5);v=v.astype(float)
            t=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n=s.norm(v,g)
            if (t*n[f[:,0]]).sum()<0:f=f[:,::-1]
            cols=list(dict.fromkeys(z.col for z in L));lab=np.zeros(len(f),int)
            def dc(p,c,no=False):
                q=p.copy();q[:,0]=abs(q[:,0]);return np.minimum.reduce([z.f(q if z.m else p) for z in L if (z.col==c)!=no])
            jobs=[(lambda p,c=c:dc(p,c)-dc(p,c,True),c,None) for c in cols[1:]] if len(cols)>1 else []
            def db(p,bs,no):
                q=p.copy();q[:,0]=abs(q[:,0]);return np.minimum.reduce([z.f(q if z.m else p) for z in L if (z.bone in bs)!=no])
            def pf(z):
                f=pf0(z);return f if not z.on else (lambda p:np.maximum(f(p),db(p,z.on,False)-db(p,z.on,True)))
            def pf0(z):return (lambda p:z.f(np.c_[abs(p[:,0]),p[:,1:]])) if z.m else z.f
            jobs+=[(pf(z),z.col,z.only) for z in s.pt if z.g==g];lab[:]=s.ci(cols[0])
            for fn,c,only in jobs:
                q=fn(v);q=np.where(abs(q)<1e-4,1e-4,q);sg=q>0;k=sg[f].sum(1);mix=(k==1)|(k==2)
                if mix.any():
                    M=f[mix];S=sg[M];one=np.where(k[mix]==1,S.argmax(1),(~S).argmax(1));r=np.arange(len(M));a,b,d=M[r,one],M[r,(one+1)%3],M[r,(one+2)%3]
                    E=np.sort(np.concatenate([np.c_[a,b],np.c_[a,d]]),1);U,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();x0,x1=v[U[:,0]].copy(),v[U[:,1]].copy();q0,q1=q[U[:,0]],q[U[:,1]]
                    for _ in range(3):
                        t=np.clip(q0/(q0-q1),.04,.96);y=x0+(x1-x0)*t[:,None];qy=fn(y);sm=(qy>0)==(q0>0);x0=np.where(sm[:,None],y,x0);q0=np.where(sm,qy,q0);x1=np.where(sm[:,None],x1,y);q1=np.where(sm,q1,qy)
                        if (abs(q0-q1)<1e-7).any():break
                    B=len(v);v=np.vstack([v,y]);q=np.r_[q,qy*0];ab,ad=B+inv[:len(M)],B+inv[len(M):];lm=lab[mix];f=np.vstack([f[~mix],np.c_[a,ab,ad],np.c_[ab,b,d],np.c_[ab,d,ad]]);sa=sg[a];side=np.r_[sg[f[:(~mix).sum(),0]],sa,~sa,~sa];lab=np.r_[lab[~mix],lm,lm,lm]
                else:side=sg[f[:,0]]
                hit=~side
                if only:hit&=np.isin(lab,[s.ci(o) for o in only])
                lab=np.where(hit,s.ci(c),lab)
            n=s.norm(v,g);key=f.ravel()*64+np.repeat(lab,3);u,inv=np.unique(key,return_inverse=True);vi=u//64;bo,bw=bones(v[vi],L);O.append((v[vi],n[vi],u%64,bo,bw,inv.reshape(-1,3)))
        def put(bone):
            def f(c,r,col,n,tilt=0):
                n=n/np.linalg.norm(n);x=np.cross(A(0,1,0),n);x=x/np.linalg.norm(x) if np.linalg.norm(x)>.05 else A(1,0,0);u=np.cross(n,x)
                if tilt:a=np.radians(tilt);x,u=x*np.cos(a)+u*np.sin(a),u*np.cos(a)-x*np.sin(a)
                a=max(r[:2]);q=min(1,LIGHT**.42);M=max(7 if a>.03 else 5,round((22 if a>.03 else 14)*q));K=max(4 if a>.03 else 3,round((8 if a>.03 else 6)*q));T=np.linspace(0,np.pi*.72,K);ph=np.arange(M)*2*np.pi/M;S=np.array([[np.sin(t)*np.cos(q),np.sin(t)*np.sin(q),np.cos(t)] for t in T for q in ph]);B=np.c_[x,u,n].T
                N=S/A(*r);N/=np.linalg.norm(N,axis=1,keepdims=True);I=[]
                for i in range(K-1):
                    for j in range(M):z,w=i*M+j,i*M+(j+1)%M;I+=[[z,z+M,w],[w,z+M,w+M]]
                nm=len(S);bi=names.index(bone if bone in names else bone+('l' if c[0]>=0 else 'r'));O.append((S*A(*r)@B+c,N@B,np.full(nm,s.ci(col)),np.full((nm,2),bi),np.ones(nm),np.array(I)))
            return f
        for z in s.late:
            for sg in((1,-1) if z.m else (1,)):
                M=A(sg,1,1);P=s.surf(z.o*M,z.d*M,z.g);n=s.norm(P[None],z.g)[0];pf=put(z.bone);pf(P+n*z.r[2]*(-z.sink),z.r,z.col,n)
                if z.also:x=np.cross(A(0,1,0),n);x/=np.linalg.norm(x);z.also(P+n*z.r[2]*(-z.sink),pf,n,np.cross(n,x),x)
        V=np.concatenate([o[0] for o in O]);N=np.concatenate([o[1] for o in O]);C=np.concatenate([o[2] for o in O]);BI=np.concatenate([o[3] for o in O]);BW=np.concatenate([o[4] for o in O]);k=np.cumsum([0]+[len(o[0]) for o in O]);I=np.concatenate([o[5]+q for o,q in zip(O,k)])
        x=A(0,2.6,s.seat[0]);T=np.linspace(getattr(s,'smax',2.6),0,2600);hit=np.zeros(len(T),bool)
        for g in dict.fromkeys(z.g for z in s.pr):hit|=s.field(np.c_[T*0,T,T*0+s.seat[0]],g)<0
        sy=T[hit.argmax()];S=s.scale;V=V*S;m=abs(V).max()*1.0001;e=lambda a:base64.b64encode(a.tobytes()).decode();assert len(V)<65536,len(V)
        return dict(q=round(float(m),5),p=e((V/m*32767).astype('<i2')),n=e((np.clip(N,-1,1)*127).astype('i1')),c=e(C.astype('u1')),b=e(BI.astype('u1')),w=e((BW*255).astype('u1')),i=e(I.astype('<u2')),pal=s.pal,bones=[[n,names.index(p) if p else -1]+[round(float(z)*S,4) for z in q] for n,p,q in s.bones],seat=[round(float(sy*S),4),round(s.seat[0]*S,4)],tris=len(I),size=[round(float(z),3) for z in np.r_[V.min(0),V.max(0)]])
