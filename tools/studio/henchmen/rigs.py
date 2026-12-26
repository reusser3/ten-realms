"""Skeletons with a first layer of muscle, one per way of moving. A character starts from one of these and adds everything that makes it itself.
Bones end in L or R. The names are what the moves in js/henchmen use: hips spine chest neck head jaw, aL1-3 arms, fL1-3 front legs, bL1-3 back legs, wL1-3 wings or fins, tail1.. , t0L1-3 tentacles."""
from monster import Monster,V,spline
import numpy as np,math
def biped(id,col,skin2=None,hip=1.35,sh=2.35,wide=.62,chest=.62,waist=.45,head=(0,2.75,.42),neck=.26,arm=(.3,.24,.26),reach=(.55,.75),hand=.26,leg=(.36,.27,.24),stance=.42,fore=.0,hunch=.25,step=.042,pat=None,k=.22,foot=.5,tail=None,claw=True):
    m=Monster(id,step);c2=skin2 or col
    if pat:m.pat=pat
    m.bone('hips','root',(0,hip,0));m.bone('spine','hips',(0,hip+(sh-hip)*.35,hunch*.2));m.bone('chest','spine',(0,hip+(sh-hip)*.7,hunch*.6));m.bone('neck','chest',(0,sh+.08,hunch));m.bone('head','neck',(head[0],head[1]-.1,head[2]-.15));m.bone('jaw','head',(0,head[1]-.12,head[2]-.02))
    s=V(wide,sh-.08,hunch*.75);e=s+V(reach[0]*.55,-reach[0]*.82,-.05);w=e+V(.04,-reach[1]*.93,reach[1]*.35+fore)
    m.bone('aL1','chest',s);m.bone('aL2','aL1',e);m.bone('aL3','aL2',w)
    h=V(stance*.75,hip-.08,0);kn=V(stance*1.12,hip*.52,.2);an=V(stance*1.05,.16,-.06);m.bone('bL1','hips',h);m.bone('bL2','bL1',kn);m.bone('bL3','bL2',an);m.leg('bL1','bL2','bL3')
    m.e('hips',(0,hip,0),(waist*1.02,waist*.75,waist*.85),col,k);m.e('spine',(0,hip+(sh-hip)*.4,hunch*.2),(waist,waist*.85,waist*.82),c2,k);m.e('chest',(0,sh-.28,hunch*.55),(chest*1.12,chest*.86,chest*.82),col,k)
    m.e('chest',(wide*.62,sh-.02,hunch*.4),(chest*.5,chest*.4,chest*.48),col,k);m.e('chest',(chest*.42,sh-.34,hunch*.55+chest*.58),(chest*.46,chest*.36,chest*.26),c2,k*.7)
    m.c('neck',(0,sh-.1,hunch*.7),(head[0],head[1]-.05,head[2]-.12),neck*1.35,neck,col,k)
    m.e('aL1',s,arm[0]*1.18,col,k);m.c('aL1',s,e,arm[0],arm[1],col,k);m.e('aL1',s*.55+e*.45+V(.05,0,.05),(arm[1]*1.1,arm[0]*1.05,arm[1]*1.1),col,k*.6);m.c('aL2',e,w,arm[1]*1.02,arm[2]*.72,col,k*.7);m.e('aL2',e*.68+w*.32,(arm[1]*1.14,arm[1]*1.35,arm[1]*1.14),col,k*.7);m.e('aL3',w+V(0,-hand*.5,.05),(hand*.95,hand,hand*.72),col,k*.6)
    m.c('bL1',h,kn,leg[0],leg[1],col,k);m.e('bL1',h*.6+kn*.4+V(.04,0,.06),(leg[0]*1.02,leg[0]*1.2,leg[0]*1.02),col,k);m.c('bL2',kn,an,leg[1]*1.02,leg[2]*.72,col,k*.7);m.e('bL2',kn*.65+an*.35+V(0,0,-.07),(leg[1]*.95,leg[1]*1.35,leg[1]),col,k*.7)
    m.e('bL3',an+V(0,-.02,foot*.3),(leg[2]*1.05,.17,foot*.62),col,k*.5);
    if claw:m.claws('bL3',an+V(0,-.07,foot*.78),3,.26,.075,.5,fan=leg[2]*.6)
    if tail:tail_(m,tail,col)
    m.S,m.E,m.W,m.F=s,e,w,an;return m
def tail_(m,T,col,k=.18,pat=None,col2=None):
    P,R=T;n=min(5,max(3,len(P)));L=spline(P,n+1);pr='hips'
    for i in range(n):m.bone(f'tail{i+1}',pr,L[i]);pr=f'tail{i+1}'
    m.tube([f'tail{i+1}' for i in range(n)],P,R,col,k,pat,n*3,col2)
def quad(id,col,under=None,hip=(1.45,-1.0,.52),chest=(1.55,.55,.68),mid=(1.5,-.25,.52),head=(2.05,1.35),neck=(.42,.3),front=(.42,.75),back=(.4,-1.05),leg=(.34,.22,.19),foot=.24,tail=None,step=.044,pat=None,k=.24,bend=.2,claw=3,hock=.28,jaw=(0,-.14,-.05),fl=None):
    m=Monster(id,step);u=under or col
    if pat:m.pat=pat
    m.bone('hips','root',(0,hip[0],hip[1]));m.bone('spine','hips',(0,mid[0],mid[1]-.25));m.bone('chest','spine',(0,chest[0],chest[1]-.25));m.bone('neck','chest',(0,chest[0]+.18,chest[1]+.3));m.bone('head','neck',(0,head[0]-.05,head[1]-.18));m.bone('jaw','head',(jaw[0],head[0]+jaw[1],head[1]+jaw[2]))
    fh=V(front[0],chest[0]-.12,front[1]-.12);fk=V(front[0]*1.12,chest[0]*.48,front[1]-bend*.9);fa=V(front[0]*1.05,.16,front[1]+.06);bh=V(back[0],hip[0]-.05,back[1]+.05);bk=V(back[0]*1.18,hip[0]*.52,back[1]+hock);ba=V(back[0]*1.1,.16,back[1]-.1)
    for n,q,p in(('f',(fh,fk,fa),'chest'),('b',(bh,bk,ba),'hips')):
        m.bone(n+'L1',p,q[0]);m.bone(n+'L2',n+'L1',q[1]);m.bone(n+'L3',n+'L2',q[2]);m.leg(n+'L1',n+'L2',n+'L3')
    m.e('hips',(0,hip[0],hip[1]),(hip[2]*.95,hip[2]*.95,hip[2]*1.12),col,k);m.e('spine',(0,mid[0],mid[1]),(mid[2]*.92,mid[2]*.92,mid[2]*1.5),col,k);m.e('spine',(0,mid[0]-mid[2]*.35,mid[1]),(mid[2]*.72,mid[2]*.7,mid[2]*1.5),u,k*.8);m.e('chest',(0,chest[0],chest[1]-.05),(chest[2]*.98,chest[2]*1.04,chest[2]*1.05),col,k);m.e('chest',(0,chest[0]-.18,chest[1]+chest[2]*.55),(chest[2]*.62,chest[2]*.7,chest[2]*.5),u,k*.8)
    m.e('chest',(front[0]*.92,chest[0]+.02,front[1]-.2),(chest[2]*.42,chest[2]*.72,chest[2]*.55),col,k);m.e('hips',(back[0]*.9,hip[0]-.05,back[1]+.06),(hip[2]*.5,hip[2]*.82,hip[2]*.7),col,k)
    m.tube(['neck','neck','head'],[(0,chest[0]+.12,chest[1]+.12),(0,(chest[0]+head[0])/2+.16,(chest[1]+head[1])/2),(0,head[0],head[1]-.12)],[neck[0]*1.2,neck[0],neck[1]],col,k,n=7)
    for n,(a,b,c) in(('f',(fh,fk,fa)),('b',(bh,bk,ba))):
        r=leg[0]*(1 if n=='f' else 1.12);m.c(n+'L1',a,b,r,leg[1]*1.02,col,k);m.c(n+'L2',b,c,leg[1]*1.04,leg[2]*.8,col,k*.6);m.e(n+'L2',b*.6+c*.4+V(0,0,-.05 if n=='b' else .03),(leg[1]*.95,leg[1]*1.3,leg[1]*.95),col,k*.6);m.e(n+'L3',c+V(0,-.03,.08),(foot*.95,.16,foot*1.18),col,k*.5)
        if claw:m.claws(n+'L3',c+V(0,-.07,foot*1.05),claw,.24,.07,.5,fan=foot*.55)
    if tail:tail_(m,tail,col)
    m.FF,m.BF=fa,ba;return m
def bird(id,col,belly=None,body=(1.75,0,.62),chest=(2.0,.25,.62),head=(2.75,.55),neck=(.34,.26),wing=(1.0,1.2,1.1),wy=2.25,sweep=.2,leg=(.24,.11,.1),stance=.32,hipz=-.1,foot=.2,talon=.34,step=.042,pat=None,k=.24,feather=None,ftip=None,rows=2,nf=11,fl=1.15,tail=None,tf=7,tl=1.1,up=.28):
    m=Monster(id,step);b=belly or col
    if pat:m.pat=pat
    m.bone('hips','root',(0,body[0],body[1]-.1));m.bone('spine','hips',(0,body[0]+.1,body[1]+.02));m.bone('chest','spine',(0,chest[0]-.1,chest[1]-.05));m.bone('neck','chest',(0,chest[0]+.3,chest[1]+.1));m.bone('head','neck',(0,head[0]-.1,head[1]-.1));m.bone('jaw','head',(0,head[0]-.12,head[1]+.08))
    m.e('hips',(0,body[0],body[1]),(body[2]*.9,body[2]*.95,body[2]*1.02),col,k);m.e('chest',(0,chest[0],chest[1]),(chest[2]*1.05,chest[2]*1.02,chest[2]*.98),col,k);m.e('chest',(0,chest[0]-.15,chest[1]+chest[2]*.42),(chest[2]*.78,chest[2]*.95,chest[2]*.62),b,k*.8);m.tube(['neck','head'],[(0,chest[0]+.2,chest[1]),(0,(chest[0]+head[0])/2+.1,(chest[1]+head[1])/2-.05),(0,head[0],head[1]-.05)],[neck[0]*1.25,neck[0],neck[1]],col,k,n=6)
    h=V(stance*.85,body[0]-.3,hipz);kn=V(stance*1.15,body[0]*.55,hipz+.3);an=V(stance*1.05,.14,hipz+.02);m.bone('bL1','hips',h);m.bone('bL2','bL1',kn);m.bone('bL3','bL2',an);m.leg('bL1','bL2','bL3');m.c('bL1',h,kn,leg[0]*1.25,leg[1]*1.3,col,k*.8);m.c('bL2',kn,an,leg[1],leg[2],'#6a5130',.06,('ring',.012,9));m.e('bL3',an,(leg[2]*1.5,.1,leg[2]*1.6),'#6a5130',.08)
    if talon:
        for a in(-.55,0,.55):d=V(math.sin(a),0,math.cos(a));m.c('bL3',an,an+d*foot*1.3+V(0,-.03,0),.075,.055,'#6a5130',.05);m.horn('bL3',[an+d*foot*1.2,an+d*(foot*1.2+talon*.6)+V(0,.07,0),an+d*(foot*1.2+talon)+V(0,-.12,0)],.07,'#2b2320','#a89878',n=6,seg=7,gloss=.8)
        m.horn('bL3',[an-V(0,0,.05),an-V(0,-.05,.2),an-V(0,.1,.32)],.06,'#2b2320','#a89878',n=6,seg=6,gloss=.8)
    wings(m,col,V(chest[2]*.72,wy,chest[1]-.12),wing,sweep,feather or col,ftip,rows,nf,fl,k,up)
    if tf:
        m.bone('tail1','hips',(0,body[0]-.1,body[1]-body[2]*.8));m.bone('tail2','tail1',(0,body[0]-.25,body[1]-body[2]*1.5));m.c('tail1',(0,body[0],body[1]-.3),(0,body[0]-.2,body[1]-body[2]*1.2),.3,.16,col,k)
        for i in range(tf):a=(i/(tf-1)-.5)*1.5;q=V(0,body[0]-.15,body[1]-body[2]*.9);d=V(math.sin(a),-.32+.12*abs(a),-math.cos(a));m.horn(['tail1','tail2'],[q+d*.05,q+d*tl*.55,q+d*tl*(1-.18*abs(a))],.15,feather or col,ftip,flat=.16,wide=(math.cos(a),0,math.sin(a)),prof=(.4,.9,1,.8,.1),n=7,seg=6,gloss=.25,one=True)
    return m
def wings(m,col,s,wing,sweep,feather,ftip,rows,nf,fl,k=.2,up=.28,arm=(.2,.13,.08),par='chest'):
    e=s+V(wing[0]*.92,wing[0]*up*1.6,-sweep);w=e+V(wing[1]*.95,wing[1]*up*.5,-sweep*.3);t=w+V(wing[2]*.8,-wing[2]*.12,-sweep*1.6)
    m.bone('wL1',par,s);m.bone('wL2','wL1',e);m.bone('wL3','wL2',w);m.c('wL1',s-V(.15,.05,0),e,arm[0]*1.2,arm[1]*1.1,col,k);m.c('wL2',e,w,arm[1]*1.1,arm[2]*1.2,col,.1);m.c('wL3',w,t,arm[2]*1.15,.035,col,.08)
    A=spline([s,e,w,t],nf)
    for r in range(rows):
        L=fl*(1-.38*r)
        for i in range(nf):
            u=i/(nf-1);p=A[i]+V(0,.05*r,.04*r);out=.25+1.25*u**2.2;d=V(math.sin(min(1.35,out))*.9,-math.cos(min(1.45,out))*1.0,-.28);d/=np.linalg.norm(d);l=L*(.62+.75*math.sin(min(1,u*1.05)*2.2));b='wL1' if u<.36 else 'wL2' if u<.7 else 'wL3';m.horn(b,[p-d*.05,p+d*l*.5+V(0,0,.05),p+d*l],.17*(1-.15*r),feather if r==0 else col,ftip if r==0 else feather,flat=.13,wide=(d[1],-d[0],0),prof=(.45,.95,1,.85,.12),n=6,seg=6,gloss=.25)
    m.WS,m.WE,m.WW,m.WT=s,e,w,t
def membrane(m,cols,pts,bones,thick=.03,n=7,edge=.25):
    """Skin stretched between two spines, sagging at the free edge. pts: two lists of points from root to tip"""
    A,B=spline(pts[0],n),spline(pts[1],n);from monster import rgb
    a,b=rgb(cols[0]),rgb(cols[1]);P=[];I=[];C=[];S=[];w=6
    for side in(1,-1):
        o=len(P)
        for i in range(n):
            for j in range(w+1):
                u=j/w;v=i/(n-1);q=A[i]*(1-u)+B[i]*u;root=(A[0]+B[0])/2;q=q+(root-q)*edge*math.sin(math.pi*u)*v**2;P.append(q+V(0,0,side*thick*.5*math.sin(math.pi*min(1,max(.08,u)))));C.append((a*(1-v)+b*v)*(1-.25*math.sin(math.pi*u)*v));S.append(bones[0] if u<.5 else bones[-1])
        for i in range(n-1):
            for j in range(w):
                p=o+i*(w+1)+j;f=[(p,p+1,p+w+1),(p+1,p+w+2,p+w+1)];I+=f if side>0 else [(x,z,y) for x,y,z in f]
    P=np.array(P);t=I[0];g=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]])
    if g[2]<0:I=[(x,z,y) for x,y,z in I]
    m._part(P,I,C,S,.15,0,any('L' in x for x in bones))
LONG=[]   # while something is in here, snakes are sculpted stretched out instead of in a coil (r_long.py)
def way(P):
    """The points of a long body, from the tip of the tail to the head. Stretched out it keeps its neck and its length, and the rest lies straight behind it"""
    if not LONG:return P
    P=[V(*p) for p in P];D=[np.linalg.norm(b-a)*1.06 for a,b in zip(P,P[1:])];q=P[-2]*V(0,1,1);out=[P[-1]*V(0,1,1),q]
    for d in D[-2::-1]:dy=-min((q[1]-.42)*.6,d*.8);q=q+V(0,dy,-math.sqrt(d*d-dy*dy));out.append(q)
    return [tuple(p) for p in out[::-1]]
def tails():return 16 if LONG else 10
def serpent(id,col,belly=None,P=None,R=None,n=8,head=None,step=.044,pat=None,k=.16,col2=None):
    """A long body along points, from the tip of the tail to the head. The bones run from the middle outward: hips, spine, chest, neck, head and tail1.."""
    m=Monster(id,step,.42 if LONG else .2)
    if pat:m.pat=pat
    L=spline(P,n+5);T=L[:n][::-1];m.bone('hips','root',L[n]);m.bone('spine','hips',L[n+1]);m.bone('chest','spine',L[n+2]);m.bone('neck','chest',L[n+3]);m.bone('head','neck',L[n+4]);m.bone('jaw','head',L[n+4]+V(0,-.1,.1));pr='hips'
    for i,p in enumerate(T):m.bone(f'tail{i+1}',pr,p);pr=f'tail{i+1}'
    names=[f'tail{i+1}' for i in range(n)][::-1]+['hips','spine','chest','neck'];m.tube(names,P,R,col,k,pat,(n+4)*3,col2);m.H=L[-1];m.L=L;return m
def fish(id,col,belly,c=(0,2.0,0),r=(.8,.85,1.25),tail=1.3,step=.044,pat=None,k=.22,jaw=(0,1.75,.35)):
    m=Monster(id,step)
    if pat:m.pat=pat
    x,y,z=c;m.bone('hips','root',(x,y,z-r[2]*.3));m.bone('spine','hips',(x,y,z));m.bone('chest','spine',(x,y,z+.1));m.bone('neck','chest',(x,y,z+r[2]*.25));m.bone('head','neck',(x,y+.05,z+r[2]*.4));m.bone('jaw','head',jaw)
    m.e('chest',(x,y,z+r[2]*.12),(r[0],r[1],r[2]*.86),col,k);m.e('chest',(x,y-r[1]*.35,z+r[2]*.1),(r[0]*.82,r[1]*.66,r[2]*.78),belly,k*.8)
    T=[V(x,y+.02,z-r[2]*.45),V(x,y+.08,z-r[2]*.45-tail*.45),V(x,y+.18,z-r[2]*.45-tail)];pr='hips'
    for i,p in enumerate(T):m.bone(f'tail{i+1}',pr,p);pr=f'tail{i+1}'
    m.tube(['hips','tail1','tail2'],[c,T[0],T[1],T[2]],[r[1]*.85,r[1]*.7,r[1]*.4,r[1]*.18],col,k,None,10);m.T=T;return m
def tentacles(m,col,n,base,L,r,reach,drop,par='hips',tip=None,col2=None,k=.12,start=0,suck=None,bones=3,curl=.3,pat=None,arc=360,off=0):
    """n tentacles around base. Even ones go to the left side and are mirrored, so n must be even"""
    x,y,z=base
    for i in range(n//2):
        a=math.radians(off+arc/2*(i+.5)/(n/2));d=V(math.sin(a),0,math.cos(a));P=[V(x,y,z)+d*r[0]*1.2,V(x,y-drop*.35,z)+d*reach*.42,V(x,y-drop*.82,z)+d*reach*.7,V(x,y-drop+.02,z)+d*reach*(1),V(x,y-drop+curl*.55,z)+d*reach*1.22];Q=spline(P,bones+1);pr=par
        for b in range(bones):m.bone(f't{start+i}L{b+1}',pr,Q[b]);pr=f't{start+i}L{b+1}'
        N=[f't{start+i}L{b+1}' for b in range(bones)];m.tube(N,P,r,col,k,pat,bones*4+2,col2)
        if suck:
            S=spline(P,15);Tn=np.gradient(S,axis=0)
            for j in range(3,14):
                t=Tn[j]/np.linalg.norm(Tn[j]);sd=np.cross(t,V(0,1,0));sd/=np.linalg.norm(sd)+1e-9;dn=np.cross(sd,t);dn=dn if dn[1]*0+dn@d>0 else -dn;rad=np.interp(j/14,np.linspace(0,1,len(r)),r)
                for q in(-1,1):o=dn*.72+sd*q*.6;o/=np.linalg.norm(o);c=S[j]+o*rad*.93;b=N[min(bones-1,int(j/14*bones))];m.horn(b,[c-o*.03,c+o*rad*.13],rad*.36,suck,None,end=.8,n=3,seg=8,gloss=.4)
        if tip:tip(m,N[-1],P[-1],P[-1]-P[-2])
        yield i,N,P
