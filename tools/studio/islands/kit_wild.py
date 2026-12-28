"""Pieces shared by the five abandoned resource islands of Ten Realms. Uses the game's own studio (tools/studio)."""
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.dirname(HERE)]   # this folder lives in tools/studio/islands
from plants import *
import bean
TAU=2*np.pi
def un(v):v=V(*v);return v/(np.linalg.norm(v)+1e-9)
def obox(b,slot,c,X,Y,Z):   # a box from its middle and three half sides
    c=V(*c);P,N,I=[],[],[];ax=[V(*X),V(*Y),V(*Z)]
    for i in range(3):
        for s in(-1,1):
            j,k=(i+1)%3,(i+2)%3;m=len(P);n=ax[i]*s;P+=[c+n+ax[j]*a+ax[k]*d for a,d in((-1,-1),(1,-1),(1,1),(-1,1))];N+=[n/np.linalg.norm(n)]*4;t=[[m,m+1,m+2],[m,m+2,m+3]];f=np.cross(P[m+1]-P[m],P[m+2]-P[m]);I+=t if f@n>0 else [q[::-1] for q in t]
    b.put(np.array(P),np.array(N),np.array(I),slot)
def board(b,slot,A,B,w,t,n=(0,0,1)):   # a board from A to B; w wide, t thick, its flat side facing n
    A,B=V(*A),V(*B);d=B-A;z=un(V(*n)-un(d)*(V(*n)@un(d)));x=np.cross(un(d),z);obox(b,slot,(A+B)/2,d/2,x*w/2,z*t/2)
def wall(b,A,B,h,n,slots,miss=(),seed=0,top=None,t=.016,y0=0,short=()):   # old upright boards from A to B, some gone and some broken off
    A,B=V(*A),V(*B);q=np.random.RandomState(seed);d=B-A;L=np.linalg.norm(d);u=d/L;nn=np.cross(u,V(0,1,0));w=L/n
    for i in range(n):
        if i in miss:continue
        k=(i+.5)/n;H=(top(k) if top else h)*(1 if i not in short else .35+.35*q.rand())-.006*q.rand();o=A+d*k+nn*(q.rand()-.5)*.008;l=(q.rand()-.5)*.035
        board(b,slots[int(q.rand()*len(slots))],o+V(0,y0-.01,0),o+V(0,H,0)+u*l,w*.93,t,nn)
def roof(b,A,B,C_,D,rows,cols,slots,miss=(),seed=0,over=.03,beam='Trim',t=.014,sag=0):   # one side of a roof. A-B is the top edge, C-D the low edge. Loose and missing shingles, beams below
    A,B,C2,D=[V(*x) for x in(A,B,C_,D)];q=np.random.RandomState(seed);G=lambda u,v:(A*(1-u)+B*u)*(1-v)+(C2*(1-u)+D*u)*v-V(0,sag*4*u*(1-u),0);n=np.cross(B-A,C2-A);n=un(n if n[1]>0 else -n)
    for i in range(cols+1):
        if i%2==0:u=min(.985,max(.015,i/cols));cyl(b,beam,G(u,0)-n*.018,G(u,1.04)-n*.018,.011,6)
    for j in range(rows):
        for i in range(cols):
            if (j,i) in miss:continue
            u0,u1,v0,v1=i/cols,(i+1)/cols,j/rows,(j+1.12)/rows;c=(G(u0,v0)+G(u1,v0)+G(u0,v1)+G(u1,v1))/4;X=(G(u1,v0)-G(u0,v0))*.485;Y=(G(u0,v1)-G(u0,v0))*.5;lo=q.rand()<.12;tw=(q.rand()-.5)*(.30 if lo else .05);X2=X*C(tw)+Y*S(tw)*.4;Y2=Y*C(tw)-X*S(tw)*.4;obox(b,slots[int(q.rand()**1.5*len(slots))],c+n*(.006+.006*(j%2)+.010*lo),X2,Y2+n*(.013+.02*lo),n*t/2)
def leaves(b,P,sl=('Vine','Vine2'),s=.05,step=.055,seed=1,n=(0,0,1),stem=.008):   # ivy along the points P, with its leaves facing n
    P=[V(*p) for p in P];Q=smooth(P,max(5,int(sum(np.linalg.norm(y-x) for x,y in zip(P,P[1:]))/.05)));q=np.random.RandomState(seed);nn=un(n)
    [cyl(b,'Stem',x,y,stem,5) for x,y in zip(Q[:-1],Q[1:])];L=0
    for x,y in zip(Q[:-1],Q[1:]):
        L+=np.linalg.norm(y-x)
        while L>step:
            L-=step;d=un(y-x);e=np.cross(d,nn)
            for k in(-1,1):
                r=s*(.7+.6*q.rand());o=x+nn*.008;m=un(e*k+d*(q.rand()-.6)*.9-V(0,.45,0));blade(b,sl[int(q.rand()*len(sl))],[o,o+m*r*.55+nn*r*.25,o+m*r*1.25+nn*r*.05],r*.48,nn,.15,.7,0)
def clump(b,c,s=1,sl=('Vine','Vine2'),n=9,seed=2):   # a wild bush of ivy leaves on the ground
    q=np.random.RandomState(seed);c=V(*c)
    for i in range(n):a=i*2.4;d=V(C(a),0,S(a));r=s*(.05+.09*np.sqrt(i/n));h=s*(.05+.07*q.rand());blade(b,sl[i%len(sl)],[c+d*r*.2,c+d*r+V(0,h,0),c+d*(r*1.9)+V(0,h*.45,0)],.038*s,d,.25,.7,0)
def deadgrass(b,c,s=1,sl='Dry',n=7):grass(b,c,s,sl,n)
def crack_rock(b,c,r,slot,seed,moss=None):rock(b,c,r,slot,seed,moss)
def grow(seed,h=.9,lean=.12,r=.075,forks=3,curl=.5,depth=3,droop=.0,first=.42):   # the bones of a bare, twisted tree: a list of (from, to, radius, radius)
    q=np.random.RandomState(seed);out=[]
    def limb(p,d,L,r0,k):
        n=6 if k==0 else 5;r1=r0*(.58 if k<depth else .22);ax=un(q.randn(3))
        for i in range(n):
            nd=un(d+np.cross(ax,d)*curl*(.55 if k==0 else 1.0)*(1 if (i+k)%3 else -.7)+q.randn(3)*.10*(1+k)+V(0,(.30 if k==0 else .10-droop*k),0));e=p+nd*L/n;a,c=r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n;out.append((p,e,a,c));p,d=e,nd
            if k<depth and i>=(int(n*first) if k==0 else 1) and (k==0 or i%2==1) and i<n-1:side=un(np.cross(d,un(q.randn(3))));side=side*V(1,.35,1);limb(p,un(d*.35+un(side)*1.0+V(0,.22,0)),L*(.50+.18*q.rand()),c*.66,k+1)
        if k<depth:
            for j in range(2):side=un(np.cross(d,un(q.randn(3))));limb(p,un(d*.9+side*.75*(-1)**j),L*(.42+.14*q.rand()),r1*.80,k+1)
    limb(V(0,-.02,0),un(V(lean,1,lean*.4)),h,r,0);a0=q.rand()*TAU
    for i in range(5):a=a0+i*1.257+.3*q.rand();d=V(C(a),0,S(a));l=1+.5*q.rand();out+=[(d*r*.2+V(0,r*1.5,0),d*r*1.3*l+V(0,r*.35,0),r*.62,r*.40),(d*r*1.3*l+V(0,r*.35,0),d*r*2.7*l-V(0,r*.35,0),r*.40,r*.13)]
    return out
def treef(L,k):
    A=np.array([x[0] for x in L]);B=np.array([x[1] for x in L]);R=np.array([[x[2],x[3]] for x in L])
    def f(p):
        s=p.shape[:-1];P=p.reshape(-1,3);d=np.full(len(P),9.)
        for a,c,(r0,r1) in zip(A,B,R):
            m=np.where((np.abs(P-(a+c)/2)<np.abs(c-a)/2+r0+k+.05).all(1))[0]
            if len(m):d[m]=np.where(d[m]>8,cone(P[m],a,c,r0,r1),su(d[m],cone(P[m],a,c,r0,r1),k))
        return d.reshape(s)
    return f
def bare(b,slot,L,g=.0125,k=.022,keep=.16,thin=.020):   # thick limbs are sculpted, thin twigs are light sticks
    T=[x for x in L if x[2]>=thin];f=treef(T,k);P=np.array([y for x in T for y in x[:2]]);r=max(x[2] for x in T)+.03
    b.add(lambda p:f(p)-.004*S(np.arctan2(p[...,2],p[...,0])*5+p[...,1]*26),P.min(0)-r,P.max(0)+r,slot,g,None,keep);[cyl(b,slot,x[0],x[1],x[2]*1.05,5,max(.0035,x[3])) for x in L if x[2]<thin]
def ends(L,n=99):   # where limbs end, thinnest first
    S0={tuple(np.round(x[0],4)) for x in L};return [x[1] for x in sorted(L,key=lambda x:x[3]) if tuple(np.round(x[1],4)) not in S0 and x[1][1]>.2][:n]
def moss(b,p,h,s=1,sl=('Hang','Hang2'),seed=0):   # moss that hangs down
    q=np.random.RandomState(seed);p=V(*p)
    for i in range(3):o=p+V((q.rand()-.5)*.07,0,(q.rand()-.5)*.07)*s;a=q.rand()*3.1;l=h*(.6+.6*q.rand());blade(b,sl[i%2],[o,o+V(.008,-l*.5,0),o+V(0,-l,.006)],.020*s,(C(a),0,S(a)),.1,.5,0)
def fence(kind=0):   # a broken piece of fence, one unit long
    def f():
        b=Bag();q=np.random.RandomState(20+kind);T=lambda x,l,h,z=0:rod(b,'Post',[(x,-.05,z),(x+l*.4,h*.5,z+.01),(x+l,h,z)],[.030,.027,.024],.0078,None,.2)
        T(-.46,-.03,.36);T(.02,.05 if kind!=1 else .12,.33 if kind!=2 else .17);T(.47,.04,.35 if kind!=1 else .15)
        R=lambda A,B:board(b,'Rail',A,B,.050,.018)
        if kind==0:R((-.54,.27,.03),(.10,.245,.03));R((-.50,.13,.03),(.56,.15,.035));R((.10,.02,.09),(.52,.27,.03))
        if kind==1:R((-.55,.28,.03),(-.12,.22,.03));R((-.52,.13,.03),(.14,.12,.03));R((.16,.012,.16),(.62,.016,.05));
        if kind==2:R((-.52,.27,.03),(-.20,.29,.03));R((-.44,.17,.03),(-.02,.012,.10));R((.06,.13,.03),(.55,.13,.03));R((.24,.26,.03),(.55,.27,.03))
        leaves(b,[(-.46,0,.03),(-.49,.15,.04),(-.44,.28,.04),(-.30,.29,.045)] if kind!=1 else [(.02,0,.03),(.06,.15,.05),(-.08,.21,.05),(-.22,.15,.05)],s=.055,seed=kind);deadgrass(b,(-.20,0,.05),.7);deadgrass(b,(.42,0,.04),.8);return b
    return f
def flag_(kind):   # a cracked paving stone of the old path
    def f():
        b=Bag();q=np.random.RandomState(kind);n=5+kind%2;A=np.sort((np.arange(n)+q.rand(n)*.6)/n)*TAU;R=.40+.12*q.rand(n);D=[(V(C(a),S(a)),r) for a,r in zip(A,R)];tl=(q.rand(2)-.5)*.10;cr=q.rand()*3.1;nv=V(C(cr),S(cr));t=V(-nv[1],nv[0])
        def g(p):
            x=p[...,[0,2]];d=np.max([x@e-r for e,r in D],0);y=p[...,1]-x@tl;w=x@t;u=x@nv-.04*S(w*14)-.03*S(w*31);d=np.maximum(d,-(abs(u)-.012) if kind%3!=2 else -9);d=np.maximum(d,abs(y-.02)-.045);return d+.004*S(p[...,0]*31+p[...,2]*23)
        b.add(g,(-.62,-.09,-.62),(.62,.13,.62),'Path',.0165,None,.16);deadgrass(b,(.34*C(cr*2),0,.34*S(cr*2)),.55,'Grass',5) if kind%2 else None;return b
    return f
def posts():   # what is left of a landing place
    b=Bag()
    for i,(x,z,h,l) in enumerate(((-.28,-.50,.42,.02),(.28,-.46,.30,-.05),(-.30,.05,.34,-.06),(.27,.10,.44,.05),(-.24,.62,.22,.08),(.32,.70,.30,.02))):rod(b,'Post',[(x,-.55,z),(x+l,h-.25,z)],[.042,.036],.0100,None,.2)
    for z,s in((-.62,0),(-.48,.04),(-.33,-.03),(-.06,.05)):board(b,'Rail',(-.36,.05,z),(.36,.05-abs(s),z+s),.115,.024,(0,1,0))
    board(b,'Rail',(-.34,.03,.22),(.12,-.22,.30),.11,.024,(0,1,0));board(b,'Rail2',(.36,.02,.36),(.05,-.25,.50),.11,.024,(0,1,0));return b
def oldlamp(b,c,s=1):c=V(*c);lantern2(b,c,s)
