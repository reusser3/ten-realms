"""Plants and rocks. publish_plants() makes one picture of all of them for the studio, and beans/plants-<realm>.json with each one apart for the game."""
from build import *
def leafy(b,slot,L,k=.035,g=.0115,keep=.20,n=60,a=.007):   # round, slightly rough leaves: a list of (x, y, z, r)
    L=[(V(*q[:3]),q[3]) for q in L];b.add(lambda p:sm(k,*[np.linalg.norm(p-c,axis=-1)-r for c,r in L])+shag(p,n,a),np.min([c-r for c,r in L],0)-.03,np.max([c+r for c,r in L],0)+.03,slot,g,None,keep)
def rock(b,c,r,slot='Rock',seed=1,moss=None):
    c=V(*c);q=np.random.RandomState(seed);D=q.randn(11,3);D/=np.linalg.norm(D,axis=1,keepdims=True);h=.66+.28*q.rand(11);D=np.concatenate([D,np.eye(3),-np.eye(3)]);h=np.concatenate([h,[.95,.80,.95,.95,.95,.95]]);e=r*.075;f=lambda p:e*np.log(np.exp(np.clip(((p-c)@D.T-r*h)/e,-30,30)).sum(-1))   # flat sides with soft edges
    b.add(lambda p:np.maximum(f(p),-.03-p[...,1]),c-r*1.25,c+r*1.25,slot,max(.0075,r*.055),None,.42)
    if moss:o=c+V(0,r*.10,0);b.add(lambda p:np.maximum(f(p)-.014,(o[1]+r*.34-p[...,1]+.05*r*S((p[...,0]-c[0])*9/r)+.05*r*S((p[...,2]-c[2])*8/r))*.8),c-r*1.25,c+r*1.25,moss,max(.0080,r*.055),None,.34)
def dots(b,L,sl,n,r,seed=3,lo=-.2):   # fruit or flowers that sit on round leaves
    q=np.random.RandomState(seed);L=[(V(*x[:3]),x[3]) for x in L];f=lambda p:min(np.linalg.norm(p-c)-k for c,k in L);k=0
    while k<n:
        c,R=L[q.randint(len(L))];d=q.randn(3);d/=np.linalg.norm(d)
        if d[1]<lo:continue
        p=c+d*(R+r*.45)
        if f(p)<r*.3:continue
        b.ball(p,(r,)*3,sl[k%len(sl)],m=8);k+=1
def blade(b,slot,P,w,n=(0,1,0),fold=.25,pw=.6,m=7):   # a light leaf along the points P, seen from both sides
    P=[V(*q) for q in (smooth(P,m) if m else P)];m=len(P);n=V(*n);A,N=[],[]
    for k,q in enumerate(P):
        d=P[min(k+1,m-1)]-P[max(k-1,0)];d/=np.linalg.norm(d)+1e-9;e=np.cross(d,n);e/=np.linalg.norm(e)+1e-9;u=np.cross(e,d);t=k/(m-1);r=w*np.sin(np.clip(t*.94+.06,0,1)*np.pi)**pw if 0<k<m-1 else (w*.25 if k==0 else 0)
        for s in(-1,0,1):A.append(q+e*s*r+u*abs(s)*r*fold);f=u-e*s*fold;N.append(f/np.linalg.norm(f))
    I=[]
    for k in range(m-1):
        for c in(0,1):a=k*3+c;I+=[[a,a+1,a+3],[a+1,a+4,a+3]]
    A,N,I=np.array(A),np.array(N),np.array(I);f=np.cross(A[I[:,1]]-A[I[:,0]],A[I[:,2]]-A[I[:,0]]);I=I if (f*N[I[:,0]]).sum()>0 else I[:,::-1];k=len(A);b.put(np.concatenate([A,A]),np.concatenate([N,-N]),np.concatenate([I,I[:,::-1]+k]),slot)
def grass(b,c,s=1,sl='Leaf',n=7):   # a tuft of broad blades
    c=V(*c)
    for i in range(n):a=i*2.4;d=V(C(a),0,S(a));h=s*(.13+.05*((i*3)%4)/3);blade(b,sl,[c+d*.012*s,c+d*.03*s+V(0,h*.6,0),c+d*.085*s+V(0,h,0)],.022*s,d,.2)
def publish_plants(L,name,C0):   # L: id, make, size, where (a number of free spots, or a list of (x, z, scale)), how wide it blocks the way, smallest and biggest scale, place in the picture
    o=[];D=Bag();T=0
    for i,(n,f,size,where,block_,lo,hi,at) in enumerate(L):
        bean.LIMIT=3200 if size<2 else 6500;b=f();m=b.save();T+=m['t'];o.append(dict(id=n,mesh=m,size=size,where=where,block=block_,lo=lo,hi=hi,colors={k:v for k,v in C0.items() if k in m['slots']}));bad=[s for s in m['slots'] if s not in C0]
        k=at[2] if len(at)>2 else .55*size;q=Bag();join(q,b);q.L=[(v*k,*r) for v,*r in q.L];join(D,q,(at[0],0,at[1]));print(name,'plant',n,m['t'],bad,flush=True)
    json.dump(o,open(f'beans/plants-{name}.json','w'));bean.LIMIT=30000;D.L=[(v*min(1,1.5/max(1e-6,max(abs(w[0]).max() for w in D.L))),*r) for v,*r in D.L];m=D.save();F=f'beans/build-{name}.json';B=[x for x in json.load(open(F)) if x['id']!='plants'];B.append(dict(id='plants',name='Plants and rocks',about='These grow around the buildings.',build=1,size=1,colors={k:v for k,v in C0.items() if k in m['slots']},meshes=[m],crew=B[1]['crew'],crewc=B[1]['crewc']));json.dump(B,open(F,'w'));print(T,os.path.getsize(F)//1024,'KB')
