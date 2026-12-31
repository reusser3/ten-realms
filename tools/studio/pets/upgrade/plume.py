"""What the upgraded pets have more than the first ones: real feathers, claws and fur made of small thin shapes, and soft shading in the folds.
They are laid on the body that pet.py sculpts. Everything still ends up in one mesh with two bones per corner, in the same file layout, plus one byte per corner for the shading."""
import sys,os,base64,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kit import *
import pet
def slab(a0,a1,b0=None,r=.05,ax=2,up=1):
    """A zone between a0 and a1 along one axis and above b0 (a number or f(p)), with round corners"""
    def z(p):
        x,y=p[...,ax],p[...,up];u=abs(x-(a0+a1)/2)-abs(a1-a0)/2+r
        if b0 is None:return u-r
        v=(b0(p) if callable(b0) else b0)-y+r;return np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(np.maximum(u,v),0)-r
    return z
U=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-9)
class Plume(Pet):
    soft=.034
    AGE=0       # 0 full grown, .5 teen, 1 baby. Horns, thorns and claws are smaller on a young one, its eyes bigger and its brow soft. young() does the proportions
    def __init__(s,b=0):super().__init__(b);s.extra=[]
    def mesh(s,V,F,cols,bone,shade,mirror=True,bw=None):
        """Loose shape: corners, triangles, a color per triangle. bone can also be (one, other, how much of the first)"""
        V=np.asarray(V,float);F=np.asarray(F,int);n=np.zeros_like(V);t=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
        for j in range(3):np.add.at(n,F[:,j],t)
        n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
        for sg in((1,-1) if mirror else (1,)):
            M=A(sg,1,1);b=bone if isinstance(bone,tuple) or bone in [x[0] for x in s.bones] else bone+('l' if sg>0 else 'r');s.extra.append((V*M,n*M,F if sg>0 else F[:,::-1],cols,b,np.asarray(shade,float)))
    def leaf(s,a,d,up,L,W,col,bone,tip=None,bend=0,th=.16,mirror=True,point=.0,cut=.72,base=.72,seg=4,mid=None,cup=0):
        """A feather: thin, wide in the middle, curved by bend. point=1 makes it sharp like a tuft of fur. mid: color of the middle part. cup bends the sides down, to wrap a body of radius 1/cup"""
        a,z=A(*a),U(d);x=U(np.cross(up,z));y=np.cross(z,x);T=[0,.28,.58,cut if cut>.6 else .8,.93,1] if seg>3 else [0,.4,.78,1]
        w=lambda t:(np.interp(t,[0,.28,.58,.8,.93,1],[.42,.86,1,.86,.52,.02]) if not point else np.interp(t,[0,.3,.6,.85,1],[.75,1,.72,.32,.01]));V,Sh=[],[]
        for t in T:
            c=a+z*L*t+y*bend*L*t*t;q=W*w(t);h=W*th*(1-.75*t)+.0015
            dn=y*q*q*cup*.5;V+=[c+x*q-dn,c+y*h,c-x*q-dn,c-y*h*.8];k=base+(1.06-base)*min(1,t*1.35);Sh+=[k*.95,k*1.04,k*.95,k*.88]
        F,C=[],[]
        for i in range(len(T)-1):
            c=tip if tip and T[i]>=cut-.001 else (mid if mid and T[i]>=.27 else col)
            for j in range(4):p,q=i*4+j,i*4+(j+1)%4;F+=[(p,q,p+4),(q,q+4,p+4)];C+=[c,c]
        F+=[(0,2,1),(0,3,2)];C+=[col,col];s.mesh(V,F,C,bone,Sh,mirror)
    def spike(s,P,R,col,bone,n=6,mirror=True,tip=None,flat=1.,base=.8,org=None,young=.50,keep=False):
        """A claw, horn or thorn along the points P. On a young pet it is smaller, towards org (or its own root). keep: always the same size"""
        P=[A(*p) for p in P]
        if s.AGE and not keep:o=P[0] if org is None else A(*org);q=1-young*s.AGE;P=[o+(p-o)*q for p in P];R=[x*(1-young*.7*s.AGE) for x in R]
        V,F,C,Sh=[],[],[],[];x=None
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
    def armor(s,name,over,zone,thick,col,bone,rim=None,rimw=.022,gh=.0165,lo=None,hi=None):
        """A plate of armor that follows the body: everything within thick(p) of the parts on the bones `over`, where zone(p) is below 0. rim: color of its edge"""
        L=[z for z in s.pr if z.g=='skin' and z.bone in over]
        def f(p):
            q=p.copy();q[...,0]=abs(q[...,0]);d=None
            for z in L:e=z.f(q if z.m else p);d=e if d is None else smin(d,e,z.k)
            u,w=d-thick(q),zone(q);k=.020;h=np.maximum(k-abs(u-w),0)/k;return (np.maximum(u,w)+h*h*k*.25).astype(p.dtype)
        lo=np.min([z.lo for z in L],0)-.08 if lo is None else A(*lo);hi=np.max([z.hi for z in L],0)+.08 if hi is None else A(*hi);lo[0]=-max(hi[0],-lo[0]);hi[0]=-lo[0];s.add(f,lo,hi,col,bone,name,.004,True);s.gh[name]=gh
        if rim:s.paintf(lambda v:-(zone(np.c_[abs(v[:,0]),v[:,1:]])+rimw),rim,g=name)
    def lock(s,o,d,L,r,col,bone,g='fur',droop=.6,k=.012,m=None,flat=1.):
        """A thick lock of wool: starts at o, goes along d and hangs down towards its tip"""
        o,d=A(*o),U(d);b=o+d*L*.5+A(0,-droop*L*.10,0);c=o+d*L+A(0,-droop*L*.38,0);s.t([tuple(o),tuple(b),tuple(c)],[r,r*.80,r*.10],col,bone,g,k,abs(o[0])>1e-6 if m is None else m,3)
    def ribbon(s,R,w,col,bone,mirror=True,h=.006):
        """A thin line that lies on the skin through the spots R, each (place, which way it faces). Thin at both ends"""
        N=len(R);V,F=[],[]
        for i,(P0,n0) in enumerate(R):
            z=U(R[min(i+1,N-1)][0]-R[max(i-1,0)][0]);y=np.cross(n0,z);k=w*(1-abs(2*i/(N-1)-1)**3*.85);V+=[P0+y*k+n0*.0015,P0+n0*h,P0-y*k+n0*.0015]
        for i in range(N-1):
            for j in(0,1):a=i*3+j;F+=[(a,a+3,a+1),(a+1,a+3,a+4)]
        t=np.cross(A(*V[3])-A(*V[0]),A(*V[1])-A(*V[0]));s.mesh(V,F if t@R[0][1]>0 else [f[::-1] for f in F],[col]*len(F),bone,np.ones(len(V)),mirror)
    def trace(s,o,dirs,n=4,g='skin'):
        """Spots on the skin seen from o along a row of directions, n steps between two of them"""
        D=[A(*d) for d in dirs];return [s.on(o,D[i]*(1-t)+D[i+1]*t,g) for i in range(len(D)-1) for t in np.arange(n)/n]+[s.on(o,D[-1],g)]
    def eyelid(s,hc,ed,ew,eh,iris='Gold',lid='Lid',brow=None,h=1.,fierce=1.):
        """An eye with a lid that can close (bones lidl and lidr) and a stern brow"""
        q=1+.24*s.AGE;ew*=q;eh*=q;fierce*=1-.85*s.AGE;h*=1-.35*s.AGE;s.eye(tuple(hc),ed,ew,eh,iris=iris,lid=None);P,nn=s.on(hc,ed);x=U(np.cross((0,1,0),nn));u=np.cross(nn,x);c=P+u*eh*.98;s.bone('lid','head',tuple(c),True);V,F=[],[];K,M=5,10
        for i in range(K):
            for j in range(M+1):a,t=i/(K-1)*2-1,j/M*2-1;V.append(P-nn*ew*.24+u*eh*1.10*a+x*ew*1.16*t*np.sqrt(max(0,1-a*a*.92))+nn*ew*(.86*np.sqrt(max(0,1-a*a*.95))*np.sqrt(max(0,1-t*t*.9))))
        for i in range(K-1):
            for j in range(M):a=i*(M+1)+j;F+=[(a,a+1,a+M+1),(a+1,a+M+2,a+M+1)]
        s.mesh(V,F,[lid]*len(F),'lid',np.full(len(V),.97));br=P+u*eh*1.05
        if brow:s.spike([br+nn*.002-x*ew*1.10-u*.008*fierce,br+nn*.012+u*.004*h,br-nn*.004+x*ew*1.15+u*(.012+.008*fierce)*h],[.004,.0135*h,.003],brow,'head',n=6,base=1.)
        return P,nn,x,u
    def bigwing(s,o,S,wl,far,cover,lesser,arm,under,skin,par='chest',tip='Tip'):
        """A wing of three parts (bones w, w2, w3) with long, middle and small feathers on both sides, spread out sideways"""
        o=A(*o);j=o+A(.26,.03,-.11)*S;w=o+A(.52,.05,.02)*S;e=o+A(.74,.05,-.07)*S;s.bone('w',par,tuple(o),True);s.bone('w2','w',tuple(j),True);s.bone('w3','w2',tuple(w),True);s.gh['arm']=.0165;pick=lambda c,i:c[i%len(c)] if isinstance(c,tuple) else c
        for a,b,r0,r1,bn in((o+A(-.03,-.03,0),j,.078,.052,'w'),(j,w,.052,.042,'w2'),(w,e,.042,.020,'w3')):s.c(tuple(a),tuple(b),r0*S,r1*S,skin,bn,'arm',.02)
        def fan(a,b,n,p0,p1,l0,l1,wd,bn,c,tp,y,row):
            for i in range(n):t=(i+.5)/n;ph=np.radians(p0+(p1-p0)*t);d=A(np.sin(ph),.02*t-(.03 if y<0 else 0),-np.cos(ph));s.leaf(a+(b-a)*t+A(0,(y+.0022*i*(1 if row<2 else .6))*S,-.008*S),d,(0,1 if y>=0 else -1,0),(l0+(l1-l0)*t)*S*wl,wd*S,pick(c,i),bn,tip=tp,bend=.05 if y>=0 else -.03,th=.10,cut=.78,base=.70)
        fan(w,e,7,26,80,.56,.60,.047,'w3',far,tip,.004,0);fan(j,w,6,6,24,.44,.54,.050,'w2',far,tip,.010,0);fan(o,j,4,-6,6,.36,.44,.052,'w',far,tip,.016,0)
        fan(w,e,6,30,78,.33,.30,.042,'w3',cover,None,.020,1);fan(j,w,6,8,30,.29,.32,.043,'w2',cover,None,.026,1);fan(o,j,4,-6,8,.25,.29,.046,'w',cover,None,.032,1)
        fan(w,e,5,34,76,.17,.13,.034,'w3',lesser,None,.038,2);fan(j,w,6,10,34,.16,.17,.036,'w2',lesser,None,.044,2);fan(o,j,4,-4,10,.15,.16,.040,'w',lesser,None,.050,2)
        fan(w,e,5,32,78,.30,.26,.042,'w3',under,None,-.016,1);fan(j,w,5,8,30,.27,.30,.046,'w2',under,None,-.018,1);fan(o,j,3,-4,8,.24,.27,.050,'w',under,None,-.020,1)
        for (a,b),n,bn,R in(((o,j),4,'w',(.078,.052)),((j,w),5,'w2',(.052,.042)),((w,e),4,'w3',(.042,.020))):
            for row,(y,z,l) in enumerate(((-.80,-.60,.20),(-.98,-.05,.17),(-.70,.70,.135),(.30,.95,.12),(.90,.40,.12))):
                for i in range(n):q=a+(b-a)*((i+.5*(row%2)+.25)/n);rr=np.interp((i+.5)/n,[0,1],R)*S;m=U(A(0,y,z));d=A(.38,0,-1);d=U(d-m*(d@m)*.92);s.leaf(q+m*rr*.86,U(d+m*.10),m,l*S,.044*S,pick(arm,row+i),bn,th=.16,seg=3,bend=-.08)
    # how much of its full grown size every part of a baby has, by the beginning of the name of its bone: sideways, up, forward
    BABY=dict(root=(1,1,1),body=(.98,.92,.84),chest=(.98,.92,.86),neck=(1.04,.70,.88),head=(1.36,1.34,1.26),jaw=(1.36,1.34,1.26),ear=(1.25,1.2,1.2),lid=(1.36,1.34,1.26),wh=(.8,.8,.8),f=(1.06,.78,1.04),b=(1.06,.78,1.04),w=(.62,.7,.66),tail=(.85,.75,.70),t=(.85,.75,.70),tip=(1.,.85,.8),s=(.95,.85,.74))
    def young(s,V,N,BI,w,bones,seat):
        """Baby and teen: every part gets its own size, and the joints move along, so nothing comes apart"""
        T=s.BABY;ks=[]
        for n,_,_ in bones:
            q=max((k for k in T if n.startswith(k)),key=len,default='body');ks.append(1+(A(*T[q])-1)*s.AGE)
        new=[]
        for (n,p,c),k in zip(bones,ks):new.append(c.copy() if p<0 else new[p]+(c-bones[p][2])*ks[p])
        old=np.array([b[2] for b in bones]);new=np.array(new);K=np.array(ks);X=0;Y=0
        for j,ww in((0,w),(1,1-w)):b=BI[:,j];X=X+((V-old[b])*K[b]+new[b])*ww[:,None];Y=Y+N/K[b]*ww[:,None]
        ground=V[:,1].min()-X[:,1].min();up=A(0,ground,0);names=[b[0] for b in bones];s.moved=lambda v,b:(A(*v)-old[names.index(b)])*K[names.index(b)]+new[names.index(b)]+up
        for q in('f','b'):
            if q+'3l' in names:s.foot[q]=K[names.index(q+'3l')][2]
        return X+up,Y/(np.linalg.norm(Y,axis=1,keepdims=True)+1e-9),[[n,p,c+up] for (n,p,_),c in zip(bones,new)],s.moved(seat,'body')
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
            ci=np.array([s.ci(c) for c in cols]);key=f.ravel()*256+np.repeat(ci,3);u,inv=np.unique(key,return_inverse=True);vi=u//256;m=len(vi);b1,b2,bw=b if isinstance(b,tuple) else (b,b,1);O.append((v[vi],n[vi],u%256,np.tile([names.index(b1),names.index(b2)],(m,1)),np.full(m,round(bw*255)),sh[vi]));F.append(inv.reshape(-1,3)+n0);n0+=m
        V,N,C,BI,BW,Sh=[np.concatenate([o[i] for o in O]) for i in range(6)];I=np.concatenate(F);assert len(V)<65536;bones=[[n,p,A(x,y,z)] for n,p,x,y,z in d['bones']];seat=A(0,d['seat'][0],d['seat'][1]);s.moved=lambda v,b:A(*v);s.foot={}
        if s.AGE:V,N,bones,seat=s.young(V,N,BI,BW/255.,bones,seat)
        m=abs(V).max()*1.0001
        raw=I.astype('<u2').tobytes()+(V/m*32767).round().astype('<i2').tobytes()+(np.clip(N,-1,1)*127).astype('i1').tobytes()+C.astype('u1').tobytes()+BI.astype('u1').tobytes()+BW.astype('u1').tobytes()+(np.clip(Sh,0,1.2)/1.2*255).astype('u1').tobytes();raw+=b'\0'*(-len(raw)%4)
        pal={'Eye':'#17120f','Shine':'#ffffff',**colors};miss=[c for c in s.pal if c not in pal];assert not miss,miss
        return raw,dict(q=round(float(m),5),at=[0,len(V),len(I)],pal=[pal[c] for c in s.pal],slots=s.pal,bones=[[n,p]+[round(float(q),4) for q in c] for n,p,c in bones],size=[round(float(z),3) for z in np.r_[V.min(0),V.max(0)]],seat=[round(float(seat[1]),4),round(float(seat[2]),4)])
AGES=dict(grown=0,teen=.5,baby=1)
def pack(make,colors,out,name,h=.0165,feet=None,mouth=None,**extra):
    """Writes one pet in its three ages: <name>.bin, <name>-teen.bin and <name>-baby.bin, and adds them to pets.json"""
    import json;f=out+'/pets.json'
    for a,v in AGES.items():
        Plume.AGE=v;p=make();raw,d=p.finish(colors,h=h);id=name if a=='grown' else name+'-'+a;open(f'{out}/{id}.bin','wb').write(raw);d.update(id=id,**extra)
        if feet:d['feet']={k:round(x*p.foot.get(k,1),4) for k,x in feet.items()}
        if mouth:d['mouth']=[round(float(x),4) for x in p.moved(mouth,'head')]
        J=json.load(open(f)) if os.path.exists(f) else {};J[id]=d;json.dump(J,open(f,'w'),separators=(',',':'));print(id,d['at'][1:],'corners, triangles',len(raw)//1024,'KB',d['size'],flush=True)
    Plume.AGE=0
