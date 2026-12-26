"""Pieces many henchmen need, and the list they are all put on. No two may have the same face: every face is written by hand."""
from rigs import *
from monster import rgb
import math
ALL={}
def hench(realm,size,**x):
    """size: how tall it is in the game. A player is 0.95 tall"""
    def f(g):ALL[g.__name__]=(realm,size,x,g);return g
    return f
def maw(m,c,r,col,inn='#4a0d14',jh=.16,up=(9,.16),lo=(8,.14),a=95,tr=.034,tooth='#eadfc4',jag=.4,k=.05,tongue=None,b='head',j='jaw',jk=.05,drop=0,jr=None,tt=None,one=True):
    """An open mouth: c center and r size of the hole, jh how heavy the jaw is, up and lo (how many teeth, how long)"""
    x,y,z=c;m.cut(b,c,r,inn,k,one=True);jr=jr or (r[0]*1.06,jh,r[2]*1.02);m.e(j,(x,y-r[1]*.75-jh*.55-drop,z-.02),jr,col,jk,one=True)
    if tongue:m.tube([j],[(x,y-r[1]*.6-drop,z-r[2]*.5),(x,y-r[1]*.42-drop,z+r[2]*.2),(x,y-r[1]*.6-drop,z+r[2]*.95)],[r[0]*.4,r[0]*.36,r[0]*.12],tongue,.04,one=True)
    if up:m.teeth(b,(x,y+r[1]*.62,z),r[0]*.86,r[2]*.9,-a,a,up[0],up[1],-1,tr,tooth,jag,.12,tt)
    if lo:m.teeth(j,(x,y-r[1]*.62-drop,z),r[0]*.84,r[2]*.88,-a*.95,a*.95,lo[0],lo[1],1,tr*.92,tooth,jag,.12,tt)
def spikes(m,b,A,B,n,h,r,col,tip=None,back=.4,seg=7,jag=.35,flat=1,wide=(0,0,0),gloss=.4,up=(0,1,0)):
    """A row of spikes from A to B. b: one bone or several along the row"""
    b=[b] if isinstance(b,str) else b;L=spline([A,B] if len(np.shape(A))==1 else A,n);u=np.array(up,float)
    for i,p in enumerate(L):q=h*(1-jag*abs(math.sin(i*2.1)))*(1-.35*i/n);m.horn(b[min(len(b)-1,i*len(b)//n)],[p-u*.08,p+u*q*.55-V(0,0,q*back*.3),p+u*q-V(0,0,q*back)],r,col,tip,seg=seg,n=6,flat=flat,wide=wide,gloss=gloss)
def crown(m,b,c,r,n,h,w,col,tip=None,out=.3,a0=0,a1=360,flat=.3,prof=(.7,1,.8,.05),gloss=.4,tilt=0,seg=6,glow=0,jag=.2):
    """Spikes, petals or feathers standing in a ring"""
    for i in range(n):
        a=math.radians(a0+(a1-a0)*(i+.5)/n);d=V(math.sin(a),0,math.cos(a));p=V(*c)+d*V(r[0],0,r[-1]);q=h*(1-jag*(i%2));m.horn(b,[p,p+V(0,q*.55,0)+d*out*q*.35,p+V(0,q,0)+d*out*q+V(0,0,tilt*q)],w,col,tip,flat=flat,wide=(d[2],0,-d[0]),prof=prof,n=7,seg=seg,gloss=gloss,glow=glow,one=True)
def shards(m,b,pts,col,tip,r=.13,seg=5,glow=0,gloss=.8):
    for x,y,z,dx,dy,dz in pts:m.horn(b,[(x-dx*.15,y-dy*.15,z-dz*.15),(x+dx*.6,y+dy*.6,z+dz*.6),(x+dx,y+dy,z+dz)],r,col,tip,seg=seg,n=4,gloss=gloss,glow=glow)
def band(m,b,c,r,h,col,k=.03,n=0,stud=None,pat=('none',0,1)):
    """A flat ring around a body part, as a belt or a collar"""
    x,y,z=c;m.e(b,c,(r[0],h,r[1]),col,k,pat=pat)
    if n:
        for i in range(n):a=2*math.pi*(i+.5)/n;p=V(x+math.sin(a)*r[0]*.97,y,z+math.cos(a)*r[1]*.97);d=V(math.sin(a),0,math.cos(a));m.horn(b,[p-d*.04,p+d*.05,p+d*.13],h*.75,stud or '#e0b04a',None,n=4,seg=7,gloss=.8,one=True)
def fingers(m,b,p,n,l,r,col,claw='#2a2420',tip='#8a7a66',cl=.24,fan=.14,down=.7,fwd=.5):
    """Bent fingers that end in claws, blended into the hand"""
    for i in range(n):
        a=i-(n-1)/2;q=V(p[0]+a*fan,p[1],p[2]);o=V(a*.05,-l*down*.55,l*fwd);w=q+o;e=w+V(a*.02,-l*down,-l*.05);m.c(b,q,w,r,r*.92,col,.05);m.c(b,w,e,r*.92,r*.7,col,.04);m.horn(b,[e+V(0,.05,0),e+V(0,-cl*.5,.04),e+V(0,-cl,-.06)],r*.72,claw,tip,n=5,seg=7,gloss=.8)
def stripes(f,dark,amt=.8,lo=0,hi=99):
    d=rgb(dark)
    def p(P,N,C):
        w=np.clip((f(P[:,0],P[:,1],P[:,2])-.1)*5,0,1)*amt*((P[:,1]>lo)&(P[:,1]<hi));return C*(1-w[:,None])+d*w[:,None]*(C.mean(1,keepdims=True)*2.2+.25)
    return p
def spots(dark,f,seed=0,size=.3,amt=.85,ring=None,lo=0,hi=99):
    """Spots, or rosettes when ring has a color"""
    d=rgb(dark);R=rgb(ring) if ring else None;g=np.random.default_rng(seed)
    def p(P,N,C):
        L=P.min(0);H=P.max(0);n=int(np.prod(H-L)*f);S=L+g.random((n,3))*(H-L);from scipy.spatial import cKDTree
        q,_=cKDTree(S).query(P);q=q/size;m=(P[:,1]>lo)&(P[:,1]<hi);w=np.clip((1-q)*4,0,1)*amt*m;sh=C.mean(1,keepdims=True)*2.2+.2
        if ring:i=np.clip((.55-q)*6,0,1)*m;C=C*(1-w[:,None])+d*sh*w[:,None];return C*(1-i[:,None])+R*sh*i[:,None]
        return C*(1-w[:,None])+d*sh*w[:,None]
    return p
def veins(col,f=3.2,w=.07,glow=1,lo=0,hi=99,only=None,seed=0):
    """Glowing cracks in the skin"""
    from monster import cell
    c=rgb(col)
    def p(P,N,C):
        a=np.array([cell(x*f+seed,y*f,z*f) for x,y,z in P]);d=a[:,1]-a[:,0];q=np.clip(1-d/w,0,1)*((P[:,1]>lo)&(P[:,1]<hi))
        if only is not None:q=q*only(P)
        return C*(1-q[:,None])+c*q[:,None],q*glow
    return p
def chain(*fs):
    def p(P,N,C):
        G=np.zeros(len(P))
        for f in fs:
            r=f(P,N,C)
            if isinstance(r,tuple):C=r[0];G=np.maximum(G,r[1])
            else:C=r
        return C,G
    return p
def bug(id,col,under,body=(1.25,-.4,.75,.6,1.0),chest=(1.3,.45,.62),head=(1.3,1.05),legs=3,reach=1.35,lr=(.16,.12,.06),arm=None,step=.044,pat=None,k=.18,knee=.75,lz=(.55,-1.0),foot='#2a2420'):
    """Many legs and two claws or arms"""
    m=Monster(id,step)
    if pat:m.pat=pat
    y,z,a,b,c=body;m.bone('hips','root',(0,y,z));m.bone('spine','hips',(0,y,z+.3));m.bone('chest','spine',(0,chest[0],chest[1]));m.bone('neck','chest',(0,head[0],head[1]-.3));m.bone('head','neck',(0,head[0],head[1]-.15));m.bone('jaw','head',(0,head[0]-.1,head[1]))
    m.e('hips',(0,y,z),(a,b,c),col,k);m.e('hips',(0,y-b*.35,z+.1),(a*.8,b*.7,c*.85),under,k*.7);m.e('chest',(0,chest[0],chest[1]),(chest[2]*1.1,chest[2]*.85,chest[2]*.9),col,k)
    for i in range(legs):
        u=i/max(1,legs-1);q=lz[0]+(lz[1]-lz[0])*u;s=V(a*.72,y-.1,q*.6+z*.3);o=(u-.5)*-1.5;kn=s+V(reach*.5,knee,o*.35);f=V(s[0]+reach*(1-.12*abs(o)),.03,s[2]+o*.95);mid=kn*.45+f*.55+V(.12,.18,0);N=f'l{i}L'
        m.bone(N+'1','hips' if u>.4 else 'chest',s);m.bone(N+'2',N+'1',kn);m.bone(N+'3',N+'2',f+V(0,.12,0));m.leg(N+'1',N+'2',N+'3');m.c(N+'1',s,kn,lr[0],lr[1],col,k*.7);m.tube([N+'2'],[kn,mid,f+V(0,.1,0)],[lr[1]*1.15,lr[1],lr[2]],col,.06);m.horn(N+'3',[f+V(0,.2,0),f+V(.02,.08,0),f+V(.05,-.03,0)],lr[2]*1.1,foot,n=5,gloss=.7)
    if arm:
        s,e,w=[V(*x) for x in arm];m.bone('aL1','chest',s);m.bone('aL2','aL1',e);m.bone('aL3','aL2',w);m.S,m.E,m.W=s,e,w
    return m
def pincer(m,w,l,r,col,tip,teeth='#f3e9cf',yaw=0,open=.35,big=1):
    """A crab claw with one finger that can move (bone aL4)"""
    c,s=math.cos(yaw),math.sin(yaw);D=lambda x,y,z:V(*w)+V(x*c+z*s,y,z*c-x*s);m.bone('aL4','aL3',D(-.02,.05,l*.42));m.e('aL3',D(0,0,l*.3),(r*.72,r,l*.42),col,.1,rt=(0,math.degrees(yaw),0))
    m.tube(['aL3'],[D(0,-r*.45,l*.45),D(0,-r*.75,l*.85),D(0,-r*.5,l*1.2),D(0,-.02,l*1.42)],[r*.5,r*.42,r*.3,.03],col,.08,col2=tip);m.tube(['aL4'],[D(0,r*.4,l*.5),D(0,r*(.95+open),l*.8),D(0,r*(.85+open),l*1.15),D(0,r*.2+open*.3,l*1.42)],[r*.42,r*.38,r*.26,.03],col,.05,col2=tip)
    for i in range(4):
        u=.62+.18*i;m.horn('aL3',[D(0,-r*.42,l*u),D(0,-r*.05,l*(u+.02))],.05,teeth,n=4,seg=6,gloss=.7);m.horn('aL4',[D(0,r*(.6+open*.7),l*u),D(0,r*(.25+open*.6),l*(u+.02))],.05,teeth,n=4,seg=6,gloss=.7)
