"""The shape of a room. Every building has its own: the room inside has the same outline as the house outside.
A Room knows its outline, so walls, windows and furniture follow it. s is the way along the wall: 0 is the middle of the back, + goes to the right."""
from rooms import *
TH=.075
def subdiv(P,m=.11):
    O=[V(*P[0])]
    for a,c in zip(P[:-1],P[1:]):a,c=V(*a),V(*c);n=max(1,int(np.ceil(np.linalg.norm(c-a)/m)));O+=[a+(c-a)*i/n for i in range(1,n+1)]
    return O
def outline(kind,**k):   # the right half of the floor, from the middle of the back to the middle of the front
    if kind=='round':R=k.get('R',1.42);return [V(R*S(a),-R*C(a)) for a in np.linspace(0,np.pi,49)]
    if kind=='rect':w,d=k['w'],k['d'];return subdiv([(0,-d),(w,-d),(w,d),(0,d)])
    if kind=='boat':w,d,f=k.get('w',1.26),k.get('d',1.50),k.get('f',1.22);u=1-np.linspace(0,1,26)**1.5;return subdiv([V(w*max(0,1-q**2.2)**.72,-.08-(d-.08)*q) for q in u]+[V(w*.93,f),V(0,f)],.11)
    if kind=='bays':   # a round or square house with a round tower at each back corner
        r=k.get('r',.41)
        if 'R' in k:R,ph=k['R'],k.get('ph',.90);al=2*np.arcsin(r/2/R);c=V(R*S(ph),-R*C(ph));p0=V(R*S(ph-al),-R*C(ph-al));a0=np.arctan2(*(p0-c)[::-1]);p1=V(R*S(ph+al),-R*C(ph+al));a1=np.arctan2(*(p1-c)[::-1]);a1=a1+2*np.pi if a1<a0 else a1;A=[V(R*S(a),-R*C(a)) for a in np.linspace(0,ph-al,14)];B2=[c+r*V(C(a),S(a)) for a in np.linspace(a0,a1,26)[1:-1]];return A+B2+[V(R*S(a),-R*C(a)) for a in np.linspace(ph+al,np.pi,28)]
        w,d=k['w'],k['d'];c=V(w,-d);return subdiv([(0,-d),(w-r,-d)])+[c+r*V(C(a),S(a)) for a in np.linspace(-np.pi,np.pi/2,28)[1:-1]]+subdiv([(w,-d+r),(w,d),(0,d)])
def clip(P,a,c,ax,s):   # cuts a polygon: keeps the side where s*p[ax] >= s*a
    O=[]
    for p,q in zip(P,P[1:]+P[:1]):
        i,j=s*p[ax]>=s*a-1e-9,s*q[ax]>=s*a-1e-9
        if i:O.append(p)
        if i!=j:O.append(p+(q-p)*(a-p[ax])/(q[ax]-p[ax]))
    return O
class Room:
    def __init__(s,kind='round',h=.80,gable=0,lean=0,corner=0,cut=None,wave=None,low=.38,**k):
        s.kind,s.h,s.gable,s.lean,s.corner,s.k,s.wave,s.low=kind,h,gable,lean,corner,k,wave,low;H=[V(*p) for p in outline(kind,**k)];s.back=H[0][1];s.front=max(p[1] for p in H);s.w=max(p[0] for p in H);s.floor=[V(-p[0],p[1]) for p in H[1:-1]][::-1]+H   # around, clockwise from above
        s.cut=cut if cut is not None else min(s.front-.03,.86);W=[]
        for a,c in zip(H[:-1],H[1:]):
            W.append(a)
            if a[1]<=s.cut<c[1]:W.append(a+(c-a)*(s.cut-a[1])/(c[1]-a[1]));break
        s.half=W;s.S=np.concatenate([[0],np.cumsum([np.linalg.norm(c-a) for a,c in zip(W[:-1],W[1:])])]);s.L=s.S[-1];s.P=[V(-p[0],p[1]) for p in W[1:]][::-1]+W;n=[]
        for a,c in zip(s.P[:-1],s.P[1:]):d=(c-a)/np.linalg.norm(c-a);n.append(V(-d[1],d[0]))
        s.N=n;s.turns=[0]+[np.arccos(np.clip(a@c,-1,1)) for a,c in zip(n[:-1],n[1:])]+[0]
        s.mit=[n[0]]+[(a+c)/max(.3,1+a@c) for a,c in zip(n[:-1],n[1:])]+[n[-1]];s.corners=[abs(s.S[i-len(W)+1]) for i,t in enumerate(s.turns) if t>.6 and i>=len(W)]
    def H(s,p):
        z0=.05 if s.front>1 else -.2;y=s.h*(1-(1-s.low)*np.clip((p[1]-z0)/(s.cut-z0),0,1)**1.4)
        if s.gable and p[1]<s.back+.02:y+=s.gable*max(0,1-abs(p[0])/s.w)
        if s.corner:y+=s.corner*max(0,1-min(np.hypot(abs(p[0])-s.w,p[1]-s.back),.5)/.5)**2
        if s.wave:y+=s.wave(np.arctan2(p[1],p[0]))
        return y
    def at(s,q,off=0):   # a spot on the wall: x, z and which way it faces
        a=abs(q);i=int(np.clip(np.searchsorted(s.S,a)-1,0,len(s.half)-2));t=np.clip((a-s.S[i])/(s.S[i+1]-s.S[i]),0,1);p=s.half[i]+(s.half[i+1]-s.half[i])*t;m=len(s.half)-1+i;n=s.N[m]
        if a<1e-6:n=V(0,1.);
        elif 0<i<len(s.half)-2:
            j=m+(1 if t>.5 else -1)
            if s.N[j]@n>.8:n=n+(s.N[j]-n)*abs(t-.5);n/=np.linalg.norm(n)
        if q<0:p=V(-p[0],p[1]);n=V(-n[0],n[1])
        p=p+n*off;return p[0],p[1],np.arctan2(n[0],n[1])
    def hat(s,q):x,z,_=s.at(q);return s.H(V(x,z))
    # ---- drawing
    def quads(s,b,slot,A,B2,n0,n1):   # a strip between two lines of points
        P,N,I=[],[],[]
        for i in range(len(A)-1):
            k=len(P);P+=[A[i],A[i+1],B2[i+1],B2[i]];N+=[n0[i],n1[i],n1[i],n0[i]]
            for t in([k,k+1,k+2],[k,k+2,k+3]):
                f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]])
                if np.linalg.norm(f)>1e-9:I.append(t if f@N[k]>0 else t[::-1])
        b.put(np.array(P),np.array(N),np.array(I),slot)
    def norms(s,sg=1):
        a,c=[],[]
        for i,n in enumerate(s.N):
            l=s.N[i-1] if i and s.turns[i]<.5 else n;r=s.N[i+1] if i+1<len(s.N) and s.turns[i+1]<.5 else n;u=lambda q:V(q[0],0,q[1])*sg/np.linalg.norm(q);a.append(u(l+n));c.append(u(r+n))
        return a,c
    def line(s,off,y,cap=9):return [V(p[0]+m[0]*(off+s.lean*min(1,Y/s.h)),Y,p[1]+m[1]*(off+s.lean*min(1,Y/s.h))) for p,m in zip(s.P,s.mit) for Y in [min(y(p) if callable(y) else y,s.H(p)-(0 if callable(y) else .02))]]
    def strip(s,b,slot,y0,y1,off=.010,top=None):   # a band of color on the wall
        a,c=s.norms();A,B2=s.line(off,y0),s.line(off,y1);s.quads(b,slot,A,B2,a,c);up=[V(0,1.,0)]*len(a);s.quads(b,top or slot,B2,s.line(0,y1),up,up)
    def walls(s,b,slot,outer=None):
        a,c=s.norms();a2,c2=s.norms(-1);t=s.H;s.quads(b,slot,s.line(0,-.02),s.line(0,t),a,c);s.quads(b,outer or slot,s.line(-TH,-.07),s.line(-TH,t),a2,c2);up=[V(0,1.,0)]*len(a);s.quads(b,slot,s.line(0,t),s.line(-TH,t),up,up)
        for i,sg in((0,-1),(-1,1)):   # the two ends at the front
            p=[s.line(0,-.02)[i],s.line(-TH,-.07)[i],s.line(-TH,t)[i],s.line(0,t)[i]];n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);n=n if n[2]>0 else -n;f=np.cross(p[1]-p[0],p[2]-p[0])@n>0;b.put(np.array(p),np.tile(n,(4,1)),np.array([[0,1,2],[0,2,3]] if f else [[2,1,0],[3,2,0]]),slot)
    def tube(s,b,slot,r,off=-TH/2,y=None,k=8,dy=0):   # a round rim along the wall
        P=s.line(off,y if y is not None else s.H);P=[p+V(0,dy,0) for p in P];sweep(b,slot,P,r,k)
    def ground(s,b,cells,base='Gap',side='Trim'):   # the floor: a list of (color, x0, x1, z0, z1)
        F=s.floor;n=len(F);E=[]
        for i in range(n):a,p,c=F[i-1],F[i],F[(i+1)%n];u,w=(p-a)/(np.linalg.norm(p-a)+1e-9),(c-p)/(np.linalg.norm(c-p)+1e-9);m=(V(-u[1],u[0])+V(-w[1],w[0]))/max(.35,1+V(-u[1],u[0])@V(-w[1],w[0]));E.append(p-m*TH)
        fan(b,base,E,-.012);P,N,I=[],[],[]
        for i in range(n):
            a,c=E[i],E[(i+1)%n];d=c-a;m=V(d[1],0,-d[0]);m/=np.linalg.norm(m)+1e-9;k=len(P);P+=[V(a[0],-.075,a[1]),V(c[0],-.075,c[1]),V(c[0],-.012,c[1]),V(a[0],-.012,a[1])];N+=[m]*4
            for t in([k,k+1,k+2],[k,k+2,k+3]):f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);I.append(t if f@m>0 else t[::-1])
        b.put(np.array(P),np.array(N),np.array(I),side)
        for sl,x0,x1,z0,z1 in cells:
            q=list(F)
            for a,ax,sg in((x0,0,1),(x1,0,-1),(z0,1,1),(z1,1,-1)):
                q=clip(q,a,0,ax,sg)
                if len(q)<3:break
            if len(q)>2:fan(b,sl,q,0)
def fan(b,slot,P,y):
    P=[p for i,p in enumerate(P) if np.linalg.norm(p-P[i-1])>1e-6]
    if len(P)<3:return
    A=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)))/2
    if abs(A)<2e-4:return
    c=sum((P[i-1]+P[i])*(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1]) for i in range(len(P)))/(6*A);v=[V(c[0],y,c[1])]+[V(p[0],y,p[1]) for p in P];n=len(P);I=[[0,1+(i+1)%n,1+i] if A>0 else [0,1+i,1+(i+1)%n] for i in range(n)];b.put(np.array(v),np.tile(V(0,1.,0),(n+1,1)),np.array(I),slot)
def boards(w=.15,c=('Floor','Floor2')):
    O=[];n=int(3.3/w)
    for i in range(n):
        x=-1.65+i*w;cuts=sorted({-1.7,1.7,*[-1.1+.9*k+.37*((i*5)%4)-.5 for k in range(4)]});O+=[(c[(i*3+k*2)%5<2],x+.004,x+w-.004,a+.003,q-.003) for k,(a,q) in enumerate(zip(cuts[:-1],cuts[1:]))]
    return O
def tiles2(w=.25,c=('Floor','Floor2')):n=int(np.ceil(1.65/w));return [(c[(i+j)%2],i*w+.004,(i+1)*w-.004,j*w+.004,(j+1)*w-.004) for i in range(-n,n) for j in range(-n,n)]
def sweep(b,slot,P,r,k=8,flat2=1):   # a tube through points; sharp corners stay sharp
    P=[V(*p) for p in P];n=len(P);R,N=[],[];T=[(P[i+1]-P[i])/(np.linalg.norm(P[i+1]-P[i])+1e-9) for i in range(n-1)]
    ref=V(0,0,1.) if max(abs(t[1]) for t in T)>.93 else V(0,1.,0)
    for i in range(n):
        a=T[max(i-1,0)];c=T[min(i,n-2)];t=a+c;t/=np.linalg.norm(t)+1e-9;x=np.cross(t,ref);x/=np.linalg.norm(x)+1e-9;y=np.cross(x,t);m=1/max(.5,np.sqrt(max(.05,(1+a@c)/2)))
        for j in range(k+1):q=j*2*np.pi/k;R.append(P[i]+(x*C(q)*m+y*S(q)*flat2)*r);N.append(x*C(q)+y*S(q))
    I=[]
    for i in range(n-1):
        for j in range(k):a=i*(k+1)+j;I+=[[a,a+1,a+k+1],[a+1,a+k+2,a+k+1]]
    for e,i in((-1,0),(1,n-1)):c=len(R);t=T[0] if i==0 else T[-1];R.append(P[i]);N.append(t*e);R+=R[i*(k+1):(i+1)*(k+1)];N+=[t*e]*(k+1);I+=[[c,c+1+j,c+2+j] for j in range(k)]
    R,N,I=np.array(R),np.array(N),np.array(I);f=np.cross(R[I[:,1]]-R[I[:,0]],R[I[:,2]]-R[I[:,0]]);t=(f*N[I].sum(1)).sum(1)<0;I[t]=I[t][:,::-1];b.put(R,N,I,slot)
def niche(b,w,h,slot,y=0,z=.012,frame=None,t=.018):   # an arched opening painted on the wall
    A=np.linspace(0,np.pi,11);P=[V(w,y),*[V(w*C(a),y+h-w+w*S(a)) for a in A],V(-w,y)];v=[V(p[0],p[1],z) for p in P];c=V(0,y+h*.5,z);n=len(v);b.put(np.array([c]+v),np.tile(V(0,0,1.),(n+1,1)),np.array([[0,1+i,1+(i+1)%n] for i in range(n)]),slot);frame and sweep(b,frame,v,t,6)
# ---- moving things that were drawn somewhere else
def turned(q,A,B2):   # what stood at the pose A now stands at the pose B2: x, z and the way it faces
    a=B2[2]-A[2];c,s=C(a),S(a);g=Bag();g.F=dict(q.F);O=V(A[0],0,A[1]);T=V(B2[0],0,B2[1]);R=lambda v:np.stack([v[:,0]*c+v[:,2]*s,v[:,1],-v[:,0]*s+v[:,2]*c],-1);g.L=[(R(v-O)+T,R(n),*r) for v,n,*r in q.L];return g
def sides(q):   # the pieces on the left and on the right
    O=[]
    for sg in(-1,1):g=Bag();[(g.L.append(p),k in q.F and g.F.__setitem__(len(g.L)-1,q.F[k])) for k,p in enumerate(q.L) if np.sign(p[0][:,0].mean())==sg];O.append(g)
    return O
def drawn(f,*a):q=Bag();f(q,*a);return q
def put(b,q,A,B2):join(b,turned(q,A,B2))
