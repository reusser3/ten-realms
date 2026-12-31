"""What the upgraded pets have more than the first ones: real feathers, claws and fur made of small thin shapes, and soft shading in the folds.
They are laid on the body that pet.py sculpts. Everything still ends up in one mesh with two bones per corner, in the same file layout, plus one byte per corner for the shading."""
import sys,os,base64,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kit import *
import pet
U=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-9)
class Plume(Pet):
    soft=.034
    def __init__(s,b=0):super().__init__(b);s.extra=[]
    def mesh(s,V,F,cols,bone,shade,mirror=True,bw=None):
        """Loose shape: corners, triangles, a color per triangle"""
        V=np.asarray(V,float);F=np.asarray(F,int);n=np.zeros_like(V);t=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
        for j in range(3):np.add.at(n,F[:,j],t)
        n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
        for sg in((1,-1) if mirror else (1,)):
            M=A(sg,1,1);b=bone+('l' if sg>0 else 'r') if bone not in [x[0] for x in s.bones] else bone;s.extra.append((V*M,n*M,F if sg>0 else F[:,::-1],cols,b,np.asarray(shade,float)))
    def leaf(s,a,d,up,L,W,col,bone,tip=None,bend=0,th=.16,mirror=True,point=.0,cut=.72,base=.72,seg=4,flip=0,mid=None):
        """A feather: thin, wide in the middle, curved by bend. point=1 makes it sharp like a tuft of fur. mid: color of the middle part"""
        a,z=A(*a),U(d);x=U(np.cross(up,z));y=np.cross(z,x);T=[0,.28,.58,cut if cut>.6 else .8,.93,1] if seg>3 else [0,.4,.78,1]
        w=lambda t:(np.interp(t,[0,.28,.58,.8,.93,1],[.42,.86,1,.86,.52,.02]) if not point else np.interp(t,[0,.3,.6,.85,1],[.75,1,.72,.32,.01]));V,Sh=[],[]
        for t in T:
            c=a+z*L*t+y*bend*L*t*t;q=W*w(t);h=W*th*(1-.75*t)+.0015
            V+=[c+x*q,c+y*h,c-x*q,c-y*h*.8];k=base+(1.06-base)*min(1,t*1.35);Sh+=[k*.95,k*1.04,k*.95,k*.88]
        F,C=[],[]
        for i in range(len(T)-1):
            c=tip if tip and T[i]>=cut-.001 else (mid if mid and T[i]>=.27 else col)
            for j in range(4):p,q=i*4+j,i*4+(j+1)%4;F+=[(p,q,p+4),(q,q+4,p+4)];C+=[c,c]
        F+=[(0,2,1),(0,3,2)];C+=[col,col];s.mesh(V,F,C,bone,Sh,mirror)
    def spike(s,P,R,col,bone,n=6,mirror=True,tip=None,flat=1.,base=.8):
        """A claw, horn or thorn along the points P"""
        P=[A(*p) for p in P];V,F,C,Sh=[],[],[],[];x=None
        for i,p in enumerate(P):
            z=U(P[min(i+1,len(P)-1)]-P[max(i-1,0)]);x=U(np.cross((0,0,1) if abs(z[2])<.8 else (0,1,0),z)) if x is None else U(x-z*(x@z));y=np.cross(z,x)
            for j in range(n):a=2*np.pi*j/n;V.append(p+(x*np.cos(a)+y*np.sin(a)*flat)*R[i]);Sh.append(base+(1.05-base)*i/(len(P)-1))
        for i in range(len(P)-1):
            for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[(a,b,a+n),(b,b+n,a+n)];C+=[tip if tip and i>=len(P)-2 else col]*2
        s.mesh(V,F,C,bone,Sh,mirror)
    def orb(s,c,r,col,bone,mirror=True,n=8,shade=1.,rt=None):
        """A small ball or lens"""
        K=max(4,n//2+1);T=np.linspace(0,np.pi,K);V=np.array([[np.sin(t)*np.cos(q),np.cos(t),np.sin(t)*np.sin(q)] for t in T for q in np.arange(n)*2*np.pi/n])*A(*r);V=(V@rot(rt).T if rt else V)+A(*c);F=[]
        for i in range(K-1):
            for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[(a,b,a+n),(b,b+n,a+n)]
        s.mesh(V,F,[col]*len(F),bone,np.full(len(V),shade),mirror)
    def on(s,o,d,g='skin'):
        """The spot on the finished skin seen from o along d, and which way it faces"""
        o,d=A(*o),U(d);s.kk=1;P=s.surf(o,d,g);return P,s.norm(P[None],g)[0]
    def coat(s,o,d,L,W,col,bone,flow=(0,-1,0),lift=.22,**k):
        """A feather or tuft that lies on the skin and flows along `flow`"""
        P,n=s.on(o,d);f=A(*flow);f=U(f-n*(f@n));s.leaf(P-n*W*.10,f+n*lift,n,L,W,col,bone,**k)
    def finish(s,colors,**k):
        d=s.build(**k);B=lambda c,t:np.frombuffer(base64.b64decode(d[c]),t);V=B('p','<i2').reshape(-1,3)/32767*d['q'];N=B('n','i1').reshape(-1,3)/127.;C=B('c','u1');BI=B('b','u1').reshape(-1,2);BW=B('w','u1').reshape(-1,2)[:,0] if len(B('w','u1'))==2*len(C) else B('w','u1');I=B('i','<u2').reshape(-1,3).astype(int);names=[b[0] for b in s.bones]
        # soft shade: how much room there is above the skin
        ao=np.ones(len(V))
        for r,w in((.035,.30),(.08,.34),(.16,.36)):
            q=V+N*r;f=np.full(len(V),9.)
            for g in dict.fromkeys(z.g for z in s.pr):f=np.minimum(f,s.field(q,g))
            ao-=w*np.clip(1-f/r,0,1)
        ao=np.clip(.62+.42*ao,.5,1.04);O=[(V,N,C,BI,BW,ao)];n0=len(V);F=[I]
        for v,n,f,cols,b,sh in s.extra:
            ci=np.array([s.ci(c) for c in cols]);key=f.ravel()*256+np.repeat(ci,3);u,inv=np.unique(key,return_inverse=True);vi=u//256;m=len(vi);O.append((v[vi],n[vi],u%256,np.full((m,2),names.index(b)),np.full(m,255),sh[vi]));F.append(inv.reshape(-1,3)+n0);n0+=m
        V,N,C,BI,BW,Sh=[np.concatenate([o[i] for o in O]) for i in range(6)];I=np.concatenate(F);assert len(V)<65536;m=abs(V).max()*1.0001
        raw=I.astype('<u2').tobytes()+(V/m*32767).round().astype('<i2').tobytes()+(np.clip(N,-1,1)*127).astype('i1').tobytes()+C.astype('u1').tobytes()+BI.astype('u1').tobytes()+BW.astype('u1').tobytes()+(np.clip(Sh,0,1.2)/1.2*255).astype('u1').tobytes();raw+=b'\0'*(-len(raw)%4)
        pal={'Eye':'#17120f','Shine':'#ffffff',**colors};miss=[c for c in s.pal if c not in pal];assert not miss,miss
        return raw,dict(q=round(float(m),5),at=[0,len(V),len(I)],pal=[pal[c] for c in s.pal],slots=s.pal,bones=d['bones'],size=[round(float(z),3) for z in np.r_[V.min(0),V.max(0)]],seat=d['seat'])
