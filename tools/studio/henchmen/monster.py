"""Sculpts a henchman as one closed skin over a skeleton. Needs numpy and numba.
Forms (ellipsoids and tapered limbs) melt into each other, so there are no separate balls stuck together. Color blends the same way.
Scales, fur, bark or cracks are carved into the skin. Teeth, horns, claws, feathers and eyes are separate pieces set into it.
y is up, it faces +z, and its left is +x. A form that is off the middle, or on a bone that ends in L, is mirrored to the other side."""
import numpy as np, struct, json, math
from numba import njit, prange
V=lambda *a:np.array(a,float)
def rgb(h):h=h.lstrip('#');h=''.join(c*2 for c in h) if len(h)==3 else h;return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])**2.2
PAT=dict(none=0,scale=1,fur=2,bark=3,rock=4,wrinkle=5,feather=6,wart=7,ring=8,plank=9,plate=10)
def rot(r):
    a,b,c=np.radians(r);X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Z@Y@X
def spline(P,n):
    P=np.array(P,float);m=len(P)
    if m==2:t=np.linspace(0,1,n)[:,None];return P[0]*(1-t)+P[1]*t
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);out=[]
    for t in np.linspace(0,m-1-1e-9,n):
        i=int(t);u=t-i;a,b,c,d=Q[i:i+4];out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(out)

@njit(cache=True)
def h3(x,y,z,s):
    n=math.sin(x*127.1+y*311.7+z*74.7+s*53.3)*43758.5453;return n-math.floor(n)
@njit(cache=True)
def noise(x,y,z):
    i,j,k=math.floor(x),math.floor(y),math.floor(z);u,v,w=x-i,y-j,z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);r=0.
    for a in range(2):
        for b in range(2):
            for c in range(2):r+=h3(i+a,j+b,k+c,0)*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return r
@njit(cache=True)
def cell(x,y,z):
    i,j,k=math.floor(x),math.floor(y),math.floor(z);f=9.;g=9.
    for a in range(-1,2):
        for b in range(-1,2):
            for c in range(-1,2):
                q=(i+a,j+b,k+c);dx=q[0]+.15+.7*h3(q[0],q[1],q[2],1)-x;dy=q[1]+.15+.7*h3(q[0],q[1],q[2],2)-y;dz=q[2]+.15+.7*h3(q[0],q[1],q[2],3)-z;d=math.sqrt(dx*dx+dy*dy+dz*dz)
                if d<f:g=f;f=d
                elif d<g:g=d
    return f,g
@njit(cache=True)
def pattern(t,x,y,z,f):
    if t==1:a,b=cell(x*f,y*f*1.25,z*f);return min(1.,(b-a)*2.2)*(1-.35*a)
    if t==2:n=noise(x*f*1.3+2*noise(x*2,y*2,z*2),y*f*.42,z*f*1.3);m=noise(x*f*2.7,y*f*.9,z*f*2.7);return .65*(1-abs(2*n-1))+.35*m
    if t==3:n=noise(x*f+1.5*noise(x*3,y*1.5,z*3),y*f*.22,z*f);return min(1.,abs(2*n-1)*2.1)
    if t==4:a,b=cell(x*f*.7,y*f*.7,z*f*.7);return .75*min(1.,(b-a)*4.5)+.25*noise(x*f*2,y*f*2,z*f*2)
    if t==5:return .5+.5*math.sin(y*f*5+4*noise(x*2.2,y*2.2,z*2.2)+z*f)
    if t==6:
        v=y*f*.9-z*f*.45;r=math.floor(v);u=(math.atan2(x,z+.001)*1.6+x*.8)*f*.55+.5*(r%2);c=u-math.floor(u)-.5;w=v-r;return max(0.,min(1.,1.25-w*.55-abs(c)*1.5*(1.15-w)))
    if t==7:a,b=cell(x*f*.6,y*f*.6,z*f*.6);return max(0.,1-a*2.6)
    if t==8:v=(y*.6-z)*f*.8;w=v-math.floor(v);return min(1.,w*1.3)*(1. if w<.86 else (1-w)/.14)
    if t==9:u=math.atan2(x,z)*f*.9;c=abs(u-math.floor(u)-.5);return min(1.,(.5-c)*9)*(.8+.2*noise(u*3,y*2,1.))
    if t==10:a,b=cell(x*f*.45,y*f*.45,z*f*.45);return min(1.,(b-a)*7)
    return 1.
# One form: 0 kind(0 ellipsoid 1 limb) 1 op(0 add 1 cut) 2 k  3-5 center/a  6-8 radii / (ra rb flat)  9-17 rotation  18-20 b  21-23 color  24 pattern 25 depth 26 freq 27 bone
@njit(cache=True)
def dist(q,x,y,z):
    if q[0]==0:
        dx,dy,dz=x-q[3],y-q[4],z-q[5];a=q[9]*dx+q[12]*dy+q[15]*dz;b=q[10]*dx+q[13]*dy+q[16]*dz;c=q[11]*dx+q[14]*dy+q[17]*dz
        a/=q[6];b/=q[7];c/=q[8];k0=math.sqrt(a*a+b*b+c*c);a/=q[6];b/=q[7];c/=q[8];k1=math.sqrt(a*a+b*b+c*c)
        return k0*(k0-1)/k1 if k1>1e-9 else -min(q[6],q[7],q[8])
    bx,by,bz=q[18]-q[3],q[19]-q[4],q[20]-q[5];dx,dy,dz=x-q[3],y-q[4],z-q[5];L=bx*bx+by*by+bz*bz+1e-12;t=max(0.,min(1.,(dx*bx+dy*by+dz*bz)/L));ex,ey,ez=dx-bx*t,dy-by*t,dz-bz*t
    return math.sqrt(ex*ex+ey*ey+ez*ez)-(q[6]+(q[7]-q[6])*t)
@njit(cache=True)
def full(Q,x,y,z,C,detail):
    d=1e3;r=g=b=0.;pt=0;am=0.;fr=1.;
    for i in range(len(Q)):
        q=Q[i];e=dist(q,x,y,z);k=q[2]
        if q[1]==0:
            if e>d+k:continue
            t=max(0.,min(1.,.5+.5*(d-e)/k));h=max(k-abs(d-e),0.)/k;d=min(d,e)-h*h*k*.25;t=t*t*(3-2*t);r+=(q[21]-r)*t;g+=(q[22]-g)*t;b+=(q[23]-b)*t;am+=(q[25]-am)*t
            if t>.5:pt=int(q[24]);fr=q[26]
        else:
            e=-e
            if e<d-k:continue
            t=max(0.,min(1.,.5+.5*(e-d)/k));h=max(k-abs(d-e),0.)/k;d=max(d,e)+h*h*k*.25;r+=(q[21]-r)*t;g+=(q[22]-g)*t;b+=(q[23]-b)*t;am*=(1-t)
    s=1.
    if detail and am>0 and abs(d)<.25:p=pattern(pt,x,y,z,fr);d-=am*(p-.6);s=1. if am<=.004 else (.82+.34*p if pt==7 else .5+.62*p)
    C[0]=r*s;C[1]=g*s;C[2]=b*s;return d
@njit(cache=True,parallel=True)
def grid(Q,lo,n,h):
    F=np.full((n[0],n[1],n[2]),1e3,np.float32)
    for i in prange(n[0]):
        C=np.zeros(3)
        for j in range(n[1]):
            for k in range(n[2]):
                x,y,z=lo[0]+i*h,lo[1]+j*h,lo[2]+k*h;d=1e3
                for a in range(len(Q)):
                    q=Q[a];e=dist(q,x,y,z);K=q[2]
                    if q[1]==0:w=max(K-abs(d-e),0.)/K;d=min(d,e)-w*w*K*.25
                    else:e=-e;w=max(K-abs(d-e),0.)/K;d=max(d,e)+w*w*K*.25
                F[i,j,k]=full(Q,x,y,z,C,True) if abs(d)<3*h else d
    return F
@njit(cache=True)
def nets(F,lo,h):
    X,Y,Z=F.shape;I=np.full((X,Y,Z),-1,np.int32);P=[];T=[]
    for i in range(X-1):
        for j in range(Y-1):
            for k in range(Z-1):
                m=0;s=np.zeros(3)
                for a in range(8):
                    p=(a&1,(a>>1)&1,(a>>2)&1);f=F[i+p[0],j+p[1],k+p[2]]
                    for ax in range(3):
                        if p[ax]:continue
                        q=(p[0]+(ax==0),p[1]+(ax==1),p[2]+(ax==2));g=F[i+q[0],j+q[1],k+q[2]]
                        if (f<0)!=(g<0):t=f/(f-g);m+=1;s[0]+=p[0]+(t if ax==0 else 0);s[1]+=p[1]+(t if ax==1 else 0);s[2]+=p[2]+(t if ax==2 else 0)
                if m:I[i,j,k]=len(P);P.append((lo[0]+(i+s[0]/m)*h,lo[1]+(j+s[1]/m)*h,lo[2]+(k+s[2]/m)*h))
    for i in range(1,X-1):
        for j in range(1,Y-1):
            for k in range(1,Z-1):
                f=F[i,j,k]<0
                for ax in range(3):
                    g=F[i+(ax==0),j+(ax==1),k+(ax==2)]<0
                    if f==g:continue
                    if ax==0:a,b,c,d=I[i,j-1,k-1],I[i,j,k-1],I[i,j,k],I[i,j-1,k]
                    elif ax==1:a,b,c,d=I[i-1,j,k-1],I[i-1,j,k],I[i,j,k],I[i,j,k-1]
                    else:a,b,c,d=I[i-1,j-1,k],I[i,j-1,k],I[i,j,k],I[i-1,j,k]
                    if f:T.append((a,b,c));T.append((a,c,d))
                    else:T.append((a,c,b));T.append((a,d,c))
    return P,T
@njit(cache=True,parallel=True)
def finish(Q,P,h,nb,band):
    n=len(P);N=np.zeros((n,3));C=np.zeros((n,3));W=np.zeros((n,nb));A=np.zeros(n);U=np.zeros(n)
    for i in prange(n):
        x,y,z=P[i];c=np.zeros(3);t=np.zeros(3);full(Q,x,y,z,c,True);C[i]=c;e=h*.45
        N[i,0]=full(Q,x+e,y,z,t,True)-full(Q,x-e,y,z,t,True);N[i,1]=full(Q,x,y+e,z,t,True)-full(Q,x,y-e,z,t,True);N[i,2]=full(Q,x,y,z+e,t,True)-full(Q,x,y,z-e,t,True)
        l=math.sqrt(N[i,0]**2+N[i,1]**2+N[i,2]**2)+1e-9;N[i]/=l;o=0.
        for s in range(1,6):
            r=s*s*.028+.02;o+=max(0.,r-full(Q,x+N[i,0]*r,y+N[i,1]*r,z+N[i,2]*r,t,False))/r*(.5**(s*.45))
        A[i]=o;r=.09;U[i]=(full(Q,x-N[i,0]*r,y-N[i,1]*r,z-N[i,2]*r,t,False)+full(Q,x+N[i,0]*r,y+N[i,1]*r,z+N[i,2]*r,t,False))/r
        m=1e3
        for a in range(len(Q)):
            if Q[a,1]==0:m=min(m,dist(Q[a],x,y,z))
        for a in range(len(Q)):
            if Q[a,1]==0:
                w=1-(dist(Q[a],x,y,z)-m)/band
                if w>0:b=int(Q[a,27]);W[i,b]=max(W[i,b],w*w)
    return N,C,W,A,U

class Monster:
    """step: size of the finest detail. band: how softly the skin bends at a joint."""
    def __init__(s,id,step=.042,band=.2):s.id=id;s.step=step;s.band=band;s.B=[];s.Q=[];s.parts=[];s.eyes=[];s.legs=[];s.paint=None;s.lit=[];s.bone('root',None,(0,0,0));s.pat=('none',0,6);s.arms=s.thighs=None
    def bone(s,n,p,pos):
        s.B.append((n,p,np.array(pos,float)))
        if n.endswith('L') or 'L' in n and n[-1].isdigit():s.B.append((n.replace('L','R'),p.replace('L','R') if p else p,np.array(pos,float)*V(-1,1,1)))
    def at(s,n):return next(b[2] for b in s.B if b[0]==n)
    def idx(s,n):return next(i for i,b in enumerate(s.B) if b[0]==n)
    def _q(s,b,kind,op,k,a,r,R,e,col,pat):
        t,am,f=pat or s.pat;q=np.zeros(28);q[0]=kind;q[1]=op;q[2]=max(k,1e-3);q[3:6]=a;q[6:9]=r;q[9:18]=R.reshape(-1);q[18:21]=e;q[21:24]=rgb(col);q[24]=PAT[t];q[25]=am;q[26]=f;q[27]=s.idx(b);s.Q.append(q)
    def _two(s,b,x):return 'L' in b and b not in('Lure',) or abs(x)>1e-3
    def e(s,b,c,r,col,k=.16,rt=(0,0,0),pat=None,op=0,one=False):
        """An ellipsoid: bone, center, radii, color"""
        r=(r,)*3 if np.isscalar(r) else r;R=rot(rt);s._q(b,0,op,k,c,r,R,c,col,pat)
        if s._two(b,c[0]) and not one:F=np.diag([-1,1,1.]);s._q(b.replace('L','R'),0,op,k,np.array(c)*V(-1,1,1),r,F@R@F,c,col,pat)
        return s
    def cut(s,b,c,r,col,k=.05,rt=(0,0,0),one=False):return s.e(b,c,r,col,k,rt,('none',0,1),1,one)
    def c(s,b,p,q,r1,r2,col,k=.14,pat=None,one=False):
        """A tapered limb from p to q"""
        s._q(b,1,0,k,p,(r1,r2,0),np.eye(3),q,col,pat)
        if s._two(b,p[0]+q[0]) and not one:m=V(-1,1,1);s._q(b.replace('L','R'),1,0,k,np.array(p)*m,(r1,r2,0),np.eye(3),np.array(q)*m,col,pat)
        return s
    def tube(s,bs,P,R,col,k=.12,pat=None,n=None,col2=None,one=False):
        """A bent limb through points, with one bone after another along it"""
        n=n or max(6,len(P)*3);L=spline(P,n);rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R)),R)
        for i in range(n-1):
            c=col if col2 is None else '#%02x%02x%02x'%tuple(int(255*((rgb(col)*(1-i/(n-2))+rgb(col2)*(i/(n-2)))**(1/2.2))[j]) for j in range(3));s.c(bs[min(len(bs)-1,int(i/(n-1)*len(bs)))],L[i],L[i+1],rr[i],rr[i+1],c,k,pat,one)
        return s
    # ---- separate pieces
    def _part(s,P,I,C,b,gloss=0,glow=0,mirror=False):
        P=np.array(P,float);I=np.array(I,int);C=np.broadcast_to(np.array(C,float),P.shape).copy();b=np.full(len(P),s.idx(b)) if isinstance(b,str) else np.array([s.idx(x) for x in b]);s.parts.append([P,I,C,b,np.broadcast_to(gloss,len(P)).copy(),np.broadcast_to(glow,len(P)).copy()])
        if mirror:nm=[x[0] for x in s.B];b2=np.array([nm.index(nm[i].replace('L','R')) for i in b]);s.parts.append([P*V(-1,1,1),I[:,::-1],C.copy(),b2,s.parts[-1][4],s.parts[-1][5]])
    def horn(s,b,P,r,col,tip=None,ridge=0,flat=1,wide=(0,0,0),n=9,seg=8,end=0,gloss=.5,glow=0,prof=None,one=False):
        """A horn, tooth, claw, spike, feather or leaf that follows points. flat below 1 makes a blade, wide says which way the blade is broad. prof: widths along it"""
        P=np.array(P,float);L=spline(P,n);T=np.gradient(L,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;w=np.array(wide,float) if np.any(wide) else (V(0,0,1) if abs(T[0][2])<.8 else V(0,1,0));u=np.linspace(0,1,n)
        R=r*((1-u)**.8+end*u) if prof is None else r*np.interp(u,np.linspace(0,1,len(prof)),prof)
        if ridge:R=R*(1+.13*np.cos(u*ridge*2*np.pi)*(1-u))
        A=np.array(col if False else rgb(col));Z=rgb(tip) if tip else A*.55;pts=[];cl=[];bs=[];bl=[b] if isinstance(b,str) else b
        for i in range(n):
            a=np.cross(T[i],w);
            if np.linalg.norm(a)<1e-3:a=np.cross(T[i],V(1,.3,.2))
            a/=np.linalg.norm(a);c=np.cross(a,T[i])
            for j in range(seg):t=j/seg*2*np.pi;pts.append(L[i]+(c*math.cos(t)+a*math.sin(t)*flat)*max(R[i],1e-4));cl.append((A*(1-u[i])+Z*u[i])*(.72+.28*min(1,u[i]*4))*(1+.12*math.cos(u[i]*ridge*2*np.pi) if ridge else 1));bs.append(bl[min(len(bl)-1,int(u[i]*len(bl)*.999))])
        I=[]
        for i in range(n-1):
            for j in range(seg):p=i*seg+j;q=i*seg+(j+1)%seg;I+=[(p,q,p+seg),(q,q+seg,p+seg)]
        # which way is out
        pts=np.array(pts);t=I[len(I)//3];g=np.cross(pts[t[1]]-pts[t[0]],pts[t[2]]-pts[t[0]]);o=pts[t[0]]-L[t[0]//seg]
        if g@o<0:I=[(a,c,b) for a,b,c in I]
        s._part(pts,I,cl,bs,gloss,glow,(any('L' in x for x in bl) or abs(P[:,0]).max()>1e-3) and not one);return s
    def teeth(s,b,c,rx,rz,a0,a1,n,l,up,r=.03,col='#f3e9cf',jag=.35,lean=.25,tip=None,skip=()):
        """A row of teeth on a curve around c. up is 1 or -1"""
        for i in range(n):
            if i in skip:continue
            a=math.radians(a0+(a1-a0)*(i/(n-1) if n>1 else .5));q=1-jag*(.5+.5*math.sin(i*2.4+1));p=V(c[0]+math.sin(a)*rx,c[1],c[2]+math.cos(a)*rz);o=V(math.sin(a)*lean,0,math.cos(a)*lean)*l*q
            s.horn(b,[p-V(0,up*l*.35,0),p+V(0,up*l*q*.55,0)+o,p+V(0,up*l*q,0)+o*.8],r*(.75+.25*q),col,tip or '#b9a47c',n=5,seg=6,gloss=.8,one=True)
        return s
    def claws(s,b,p,n,l,r,spread=.5,col='#2a2420',tip='#8a7a66',down=.5,fan=.09,up=.05):
        """Claws at the front of a foot or hand, pointing forward (+z)"""
        for i in range(n):a=(i-(n-1)/2);x=p[0]+a*fan;d=V(math.sin(a*spread),0,math.cos(a*spread));q=V(x,p[1],p[2]);s.horn(b,[q-d*l*.3,q+d*l*.45+V(0,up,0),q+d*l-V(0,l*down,0)],r,col,tip,n=6,seg=7,gloss=.8)
        return s
    def eye(s,b,p,r,style='slit',iris='#ffb020',ball='#120a08',yaw=20,pitch=0,glow=.8,one=False,sx=1,sy=1,roll=0,lid=None,tilt=26,cover=.4):
        """lid: color of a heavy angry brow that covers part of the eye. styles: slit goat round ring void cross crescent compound swirl star"""
        n=15;R=rot((-pitch,yaw,0))@rot((0,0,roll));I=[];P=[];C=[];G=[];ir,ba=rgb(iris),rgb(ball)
        for i in range(n):
            a=i/(n-1)*np.pi*.62
            for j in range(20):
                t=j/20*2*np.pi;q=V(math.sin(a)*math.cos(t)*sx,math.sin(a)*math.sin(t)*sy,math.cos(a));P.append(np.array(p)+R@q*r);x,y=math.sin(a)*math.cos(t),math.sin(a)*math.sin(t);m=math.hypot(x,y);on=m<.78;pu=False
                if style=='slit':pu=abs(x)<.17*(1-min(1,abs(y)/.72)**2)
                elif style=='goat':pu=abs(y)<.17 and abs(x)<.55
                elif style=='round':pu=m<.3
                elif style=='ring':pu=m<.42 and m>.2;on=m<.7
                elif style=='void':on=m<.26
                elif style=='cross':pu=(abs(x)<.12 or abs(y)<.12) and m<.6
                elif style=='crescent':on=m<.75 and math.hypot(x,y-.32)>.55
                elif style=='compound':on=True;pu=(math.sin(x*26)*math.sin(y*26+(x*13))>.35)
                elif style=='swirl':pu=math.sin(m*17+t*2)>.35
                elif style=='star':pu=m<.24+.2*math.cos(t*4)**2
                elif style=='full':on=True
                elif style=='double':pu=min(math.hypot(x-.3,y),math.hypot(x+.3,y))<.2
                k=ba if not on or pu else ir*(1.05-.45*m);C.append(k);G.append(0 if (not on or pu) else glow)
        for i in range(n-1):
            for j in range(20):p0=i*20+j;q0=i*20+(j+1)%20;I+=[(p0,p0+20,q0),(q0,p0+20,q0+20)]
        if lid:
            f=R@V(0,0,1);s.e(b,V(*p)+V(0,r*sy*(1.3-cover),0)+f*r*.42,(r*sx*1.75,r*sy*.62,r*.95),lid,r*.7,rt=(0,yaw,tilt if p[0]>0 else -tilt),pat=('none',0,1),one=one)
        two=abs(p[0])>1e-3 and not one;s._part(P,I,C,b,1.,G,two);s.eyes.append([b,*[float(v) for v in np.array(p)+R@V(0,0,r)],float(r),iris])
        if two:s.eyes.append([b.replace('L','R') if 'L' in b else b,-s.eyes[-1][1],*s.eyes[-1][2:]])
        return s
    def leg(s,a,b,c):
        """Tells the game which three bones make a leg, so that its foot can stand still"""
        s.legs.append([a,b,c])
        if 'L' in a:s.legs.append([x.replace('L','R') for x in(a,b,c)])
    # ---- making it
    def spread(s):
        """Limbs are sculpted held away from the body and folded back afterwards. Otherwise an arm that hangs against the body grows onto it, and lifting it would pull the skin along."""
        nm=[b[0] for b in s.B];legs=[l[0] for l in s.legs];two=legs==['bL1','bR1'];ang={};bug='l0L1' in nm
        if 'aL1' in nm and not bug:h=s.at('aL3')-s.at('aL1');ang['aL1']=s.arms if s.arms is not None else 1.05 if h[1]<-abs(h[0]) else .5
        if not bug:
            for l in legs:
                if 'L' in l and l[0] in 'fb':ang[l]=s.thighs if s.thighs is not None else .3 if two else .16
        M=[(np.eye(3),np.zeros(3)) for _ in nm]
        for i,(n,p,q) in enumerate(s.B):
            m=n.replace('R','L');sg=1 if 'L' in n else -1
            if m in ang and ang[m]:R=rot((0,0,math.degrees(ang[m])*sg));M[i]=(R,q-R@q)
            elif p:M[i]=M[nm.index(p)]
        return M
    def build(s):
        Q=np.array(s.Q);M=s.spread()
        for q in Q:
            R,o=M[int(q[27])];q[3:6]=R@q[3:6]+o;q[18:21]=R@q[18:21]+o;q[9:18]=(R@q[9:18].reshape(3,3)).reshape(-1)
        add=Q[Q[:,1]==0];ext=np.where(add[:,0:1]==0,add[:,6:9].max(1,keepdims=True),add[:,6:8].max(1,keepdims=True));lo=np.minimum((add[:,3:6]-ext).min(0),np.where(add[:,0:1]==1,add[:,18:21]-ext,1e3).min(0))-.12;hi=np.maximum((add[:,3:6]+ext).max(0),np.where(add[:,0:1]==1,add[:,18:21]+ext,-1e3).max(0))+.12
        h=s.step;n=np.ceil((hi-lo)/h).astype(int)+1;F=grid(Q,lo,n,h);P,T=nets(F,lo,h);P=np.array(P);T=np.array(T);N,C,W,A,U=finish(Q,P,h,len(s.B),s.band)
        C=C*np.clip(1.12-.52*A,.16,1.15)[:,None]*np.clip(1+.55*U,.7,1.35)[:,None]*(.86+.14*N[:,1:2])
        W/=W.sum(1,keepdims=True);o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True)
        MR=np.array([m[0] for m in M]);MO=np.array([m[1] for m in M]);J=np.einsum('nk,nkij->nij',w,MR[o]);P=np.linalg.solve(J,(P-np.einsum('nk,nki->ni',w,MO[o]))[...,None])[...,0];N=np.einsum('nji,nj->ni',J,N);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        G=np.zeros(len(P));S=np.zeros(len(P))
        if s.paint:
            r=s.paint(P,N,C)
            if isinstance(r,tuple):C,G=r
            else:C=r
        out=[P,N,C,o,w,S,G];t=[T];k=len(P)
        for p,i,c,b,gl,gw in s.parts:
            nn=np.zeros_like(p);f=np.cross(p[i[:,1]]-p[i[:,0]],p[i[:,2]]-p[i[:,0]])
            for a in range(3):np.add.at(nn,i[:,a],f)
            nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;bb=np.zeros((len(p),4),int);bb[:,0]=b;ww=np.zeros((len(p),4));ww[:,0]=1
            for x,y in zip(range(7),(p,nn,c,bb,ww,gl,gw)):out[x]=np.concatenate([out[x],y])
            t.append(i+k);k+=len(p)
        s.mesh=[*out,np.concatenate(t)];return s
    def save(s,folder,**extra):
        P,N,C,B,W,S,G,T=s.mesh;assert len(P)<65536,(s.id,len(P));lo,hi=P.min(0),P.max(0);sc=float(max(abs(lo).max(),abs(hi).max()));w=np.round(W*255).astype(int);w[:,0]+=255-w.sum(1)
        c=np.clip(np.clip(C,0,1)**(1/2.2)*255,0,255).astype(np.uint8);d=[T.astype(np.uint16).tobytes(),np.round(P/sc*32767).astype(np.int16).tobytes(),np.round(N*127).astype(np.int8).tobytes(),c.tobytes(),B.astype(np.uint8).tobytes(),w.astype(np.uint8).tobytes(),(np.clip(S,0,1)*255).astype(np.uint8).tobytes(),(np.clip(G,0,1)*255).astype(np.uint8).tobytes()]
        open(f'{folder}/{s.id}.bin','wb').write(b''.join(d));nm=[b[0] for b in s.B]
        return dict(v=len(P),t=len(T),s=round(sc,5),b=[[n,nm.index(p) if p else -1,*[round(float(x),4) for x in q]] for n,p,q in s.B],legs=s.legs,eyes=[[e[0],*[round(x,3) for x in e[1:5]],e[5]] for e in s.eyes],h=round(float(hi[1]),3),lo=[round(float(x),2) for x in lo],hi=[round(float(x),2) for x in hi],**extra)
