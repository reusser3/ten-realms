"""What the new shops sell and use: fish, meat, bread, seeds, pots and furniture. Shared by every realm.
Used outside (build_*_shops.py) and inside (rooms_*_shops.py). Sizes are for the outside; inside, use s of about 1.5."""
from build import *
from rooms import tabl,shelf2,chest2
PI=np.pi
def egg(b,slot,c,A,B2,C2,m=12,k=7):   # an egg with its own three half-axes, so it can lie in any direction
    c,A,B2,C2=V(*c),V(*A),V(*B2),V(*C2);P,N=[],[];na,nb,nc=A/(A@A),B2/(B2@B2),C2/(C2@C2)
    for a in np.linspace(0,PI,k):
        for t in np.linspace(0,2*PI,m+1):u=C(a),S(a)*C(t),S(a)*S(t);P.append(c+A*u[0]+B2*u[1]+C2*u[2]);N.append(na*u[0]+nb*u[1]+nc*u[2])
    P,N=np.array(P),np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);I=[]
    for i in range(k-1):
        for j in range(m):z=i*(m+1)+j;I+=([[z,z+m+1,z+1]] if i else [])+([[z+1,z+m+1,z+m+2]] if i<k-2 else [])
    I=np.array([t if len(set(t))==3 else t for t in I]);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);k2=np.linalg.norm(f,axis=1)>1e-12;I,f=I[k2],f[k2];t=(f*N[I].sum(1)).sum(1)<0;I[t]=I[t][:,::-1];b.put(P,N,I,slot)
def frame(d,up=(0,1,0)):d=V(*d)/np.linalg.norm(d);up=V(*up);s=np.cross(up,d);s/=np.linalg.norm(s);return d,np.cross(d,s),s   # forward, up, side
def ring(b,slot,c,r,t,n=(0,1,0),k=18):c=V(*c);d,u,s=frame(n,(0,0,1) if abs(V(*n)[1])>.9 else (0,1,0));Q=[c+(u*C(a)+s*S(a))*r for a in np.linspace(0,2*PI,k+1)];[cyl(b,slot,p,q,t,5) for p,q in zip(Q[:-1],Q[1:])]
# ---------- fish market
def fish(b,c,d,s=.06,slot='Fish',belly='Belly',up=(0,1,0),eye=True):   # c is the middle, d where it looks, s half its length
    c=V(*c);d,u,w=frame(d,up);egg(b,slot,c,d*s,u*s*.44,w*s*.26,12,8);egg(b,belly,c+d*s*.08-u*s*.10,d*s*.80,u*s*.36,w*s*.23,10,7)
    for q in(-1,1):egg(b,slot,c-d*s*1.20+u*s*.24*q,(d*.55+u*-.62*q)*s*.52,(u*.55+d*.62*q)*s*.20,w*s*.07,8,5)
    egg(b,slot,c-d*s*.05+u*s*.42,(d-u*.35)*s*.36,(u+d*.35)*s*.20,w*s*.06,8,5)
    for q in(-1,1):
        egg(b,slot,c+d*s*.15-u*s*.10+w*s*.27*q,(-d*.8+w*.5*q-u*.3)*s*.26,u*s*.11,np.cross(-d*.8+w*.5*q-u*.3,u)*s*.05,8,5)
        if eye:e=c+d*s*.66+u*s*.10+w*s*.17*q;egg(b,'White',e,w*s*.05,d*s*.105,u*s*.105,9,5);egg(b,'Dark',e+w*s*.035*q,w*s*.04,d*s*.058,u*s*.058,8,5)
def icebox(b,c,w=.09,d=.06,h=.055,L=('Fish','Fish2'),n=3,s=.042,r=0):   # a crate of ice with fish on it
    q=Bag();[slab(q,'Wood',(x0,0,z0),(x1,h,z1)) for x0,x1,z0,z1 in((-w,w,-d,-d+.010),(-w,w,d-.010,d),(-w,-w+.010,-d,d),(w-.010,w,-d,d))];slab(q,'Ice',(-w+.01,.004,-d+.01),(w-.01,h*.80,d-.01));[egg(q,'Ice',(-w*.75+w*1.5*i/5,h*.80,d*.55*(-1)**i),(w*.20,0,0),(0,h*.18,0),(0,0,w*.20),7,5) for i in range(6)]
    for i in range(n):fish(q,(-w*.62+w*1.24*i/max(1,n-1),h*.96,0),(.25,0,1),s,L[i%len(L)],up=(1,.45,0))
    move(b,q,c,r)
def move(b,q,c,r=0,k=1):   # puts a bag at c, turned by r and k times as big
    a,s=C(r),S(r);T=lambda v:np.stack([v[:,0]*a+v[:,2]*s,v[:,1],-v[:,0]*s+v[:,2]*a],-1);m=len(b.L)
    for i,(v,n,I,sl,w,bo) in enumerate(q.L):b.L.append((T(v)*k+V(*c),T(n),I,sl,w,bo))
    for i in q.F:b.F[m+i]=q.F[i]
def hangfish(b,A,B2,n=4,s=.045,L=('Fish','Fish2','Fish3'),dip=.02):   # fish hanging from a line
    A,B2=V(*A),V(*B2);Q=[A*(1-t)+B2*t-V(0,dip*4*t*(1-t),0) for t in np.linspace(0,1,9)];[cyl(b,'Rope',a,c,.0045,5) for a,c in zip(Q[:-1],Q[1:])];x=(B2-A)/np.linalg.norm(B2-A)
    for i in range(n):t=(i+.5)/n;p=A*(1-t)+B2*t-V(0,dip*4*t*(1-t),0);cyl(b,'Rope',p,p-V(0,.018,0),.003,5);fish(b,p-V(0,.018+s*1.42,0),(0,-1,0.001),s,L[i%len(L)],up=x)
def crab(b,c,s=.04,slot='Red',r=0):
    q=Bag();egg(q,slot,(0,.55*s,0),(s,0,0),(0,.48*s,0),(0,0,.72*s),12,7)
    for g in(-1,1):
        [cyl(q,slot,(g*s*.7,.5*s,s*(.35-.35*i)),(g*s*1.45,0,s*(.55-.55*i)),s*.10,5,s*.05) for i in range(3)];cyl(q,slot,(g*s*.7,.6*s,s*.45),(g*s*1.1,.75*s,s*1.0),s*.13,6);[egg(q,slot,(g*s*(1.02+.16*k),.85*s,s*(1.32)),(0,0,s*.34),(s*.13,0,0),(0,s*.17,0),8,5) for k in(0,1.2)];cyl(q,slot,(g*s*.25,.9*s,s*.5),(g*s*.28,1.3*s,s*.6),s*.07,5);egg(q,'Dark',(g*s*.28,1.36*s,s*.62),(s*.13,0,0),(0,s*.13,0),(0,0,s*.13),7,5)
    move(b,q,c,r)
# ---------- butcher shop
def ham(b,c,s=.05,d=(0,-1,0.001),slot='Meat'):   # a leg of meat; the bone points against d
    c=V(*c);d,u,w=frame(d,(1,0,0));egg(b,slot,c+d*s*.2,d*s*1.0,u*s*.68,w*s*.60,12,8);cyl(b,'Bone',c-d*s*.55,c-d*s*1.45,s*.15,7);[egg(b,'Bone',c-d*s*1.5+u*s*.13*q,d*s*.15,u*s*.17,w*s*.15,7,5) for q in(-1,1)];egg(b,'Fat',c+d*s*.95,d*s*.28,u*s*.38,w*s*.34,10,5)
def links(b,P,r=.013,slot='Sausage'):   # a chain of sausages along the points
    for a,c in zip(P[:-1],P[1:]):a,c=V(*a),V(*c);d,u,w=frame(c-a,(.3,.2,1));egg(b,slot,(a+c)/2,(c-a)*.50,u*r,w*r,8,6)
def hangmeat(b,A,B2,n=5,s=.042,drop=.02):   # hams and sausages on a rail
    A,B2=V(*A),V(*B2);cyl(b,'Iron',A,B2,.006,6);x=(B2-A)/np.linalg.norm(B2-A)
    for i in range(n):
        p=A+(B2-A)*(i+.5)/n;cyl(b,'Iron',p,p-V(0,drop,0),.0035,5)
        if i%2==0:ham(b,p-V(0,drop+s*1.45,0),s)
        else:links(b,[p-V(0,drop,0)+x*s*.42*S(t*PI)-V(0,s*2.6*S(t*PI/2)*1,0) if t<=1 else p-V(0,drop,0)-x*s*.42*S((t-1)*PI)-V(0,s*2.6*S((2-t)*PI/2),0) for t in np.linspace(0,2,9)],s*.24)
def steak(b,c,s=.035,r=0):c=V(*c);x,z=V(C(r),0,S(r)),V(-S(r),0,C(r));egg(b,'Fat',c+V(0,s*.18,0),x*s,z*s*.70,V(0,s*.22,0),12,6);egg(b,'Meat',c+V(0,s*.24,0),x*s*.84,z*s*.56,V(0,s*.22,0),12,6);egg(b,'Bone',c+x*s*.35+V(0,s*.40,0),x*s*.17,z*s*.17,V(0,s*.10,0),8,5)
def cleaver(b,c,s=.1,n=(0,0,1),tilt=0):   # a big cleaver; c is the middle of the blade
    c=V(*c);z,y,x=frame(n);u=x*C(tilt)+y*S(tilt);v=-x*S(tilt)+y*C(tilt);b.add(lambda p:np.maximum(np.maximum(np.maximum(abs((p-c)@u)-s*.62,abs((p-c)@v)-s*.36),abs((p-c)@z)-s*.05),-(np.hypot((p-c)@u-s*.46,(p-c)@v-s*.20)-s*.07)),c-V(s,s,s)*.8,c+V(s,s,s)*.8,'Iron',max(.0045,s*.045),None,.3);cyl(b,'Wood',c-u*s*.60+v*s*.18,c-u*s*1.25+v*s*.18,s*.10,8);egg(b,'Gold',c-u*s*1.27+v*s*.18,u*s*.10,v*s*.12,z*s*.12,8,5)
def stump(b,c,r=.06,h=.09):c=V(*c);lathe(b,('Bark',),c,[(-.01,r*1.15),(.02,r*1.02),(h,r)],14);cyl(b,'Cut',c+V(0,h-.004,0),c+V(0,h+.004,0),r*.95,16)
def grill(b,c,s=1,goods=True):   # a small grill on legs with fire below
    c=V(*c);[cyl(b,'Iron',c+V(x*.10,0,z*.05)*s,c+V(x*.09,.11,z*.045)*s,.008*s,6) for x in(-1,1) for z in(-1,1)];q=Bag();[slab(q,'Iron',(x0,.09,z0),(x1,.135,z1)) for x0,x1,z0,z1 in((-.12,.12,-.07,-.058),(-.12,.12,.058,.07),(-.12,-.108,-.07,.07),(.108,.12,-.07,.07))];slab(q,'Iron',(-.115,.088,-.065),(.115,.096,.065));slab(q,'Fire',(-.106,.096,-.056),(.106,.118,.056));[cyl(q,'Dark',(-.108+.027*i,.138,-.066),(-.108+.027*i,.138,.066),.0038,5) for i in range(1,8)]
    if goods:steak(q,(-.055,.140,0),.040,.4);links(q,[(.01,.150,-.03),(.05,.150,-.03),(.09,.150,-.03)],.012);links(q,[(.01,.150,.005),(.05,.150,.005),(.09,.150,.005)],.012);links(q,[(.01,.150,.04),(.05,.150,.04),(.09,.150,.04)],.012)
    move(b,q,c,0,s)
def spit(b,c,s=1):   # a roast over a fire
    c=V(*c)
    for q in(-1,1):cyl(b,'Wood',c+V(q*.15,0,0)*s,c+V(q*.15,.17,0)*s,.011*s,7);[cyl(b,'Wood',c+V(q*.15,.165,0)*s,c+V(q*.15,.20,.025*g)*s,.008*s,6) for g in(-1,1)]
    cyl(b,'Iron',c+V(-.19,.18,0)*s,c+V(.19,.18,0)*s,.006*s,6);cyl(b,'Iron',c+V(.19,.18,0)*s,c+V(.19,.14,0)*s,.006*s,6);egg(b,'Roast',c+V(0,.18,0)*s,V(.095,0,0)*s,V(0,.055,0)*s,V(0,0,.055)*s,14,9);[ham(b,c+V(q*.055,.145,.035*g)*s,.022*s,(q*-.5,.6,-.5*g),'Roast') for q in(-1,1) for g in(-1,1)]
    [cyl(b,'Bark',c+V(C(a)*.075,.010,S(a)*.055)*s,c+V(-C(a)*.075,.016,-S(a)*.055)*s,.012*s,6) for a in(.3,1.35,2.4)];[fire(b,('Fire','Core','Fire')[i],c+V((i-1)*.04,.01,0)*s,c+V((i-1)*.045,.105-.025*abs(i-1),0)*s,.022*s,(.01,0,0)) for i in range(3)]
# ---------- bakery
def loaf(b,c,s=.04,r=0,slot='Crust'):   # a round-topped loaf with cuts
    c=V(*c);x,z=V(C(r),0,S(r)),V(-S(r),0,C(r));egg(b,slot,c+V(0,s*.42,0),x*s,z*s*.56,V(0,s*.46,0),12,8);[egg(b,'Crumb',c+x*s*q+V(0,s*(.86-.18*abs(q)),0),(z*.8+x*.35)*s*.30,(x*.8-z*.35)*s*.07,V(0,s*.05,0),7,5) for q in(-.45,0,.45)]
def bun(b,c,s=.022,top='Crust'):c=V(*c);egg(b,top,c+V(0,s*.6,0),(0,s*.7,0),(s,0,0),(0,0,s),11,7);egg(b,'Crumb',c+V(0,s*1.22,0),(0,s*.10,0),(s*.42,0,0),(0,0,s*.42),8,5)
def baguette(b,a,c,r=.014):a,c=V(*a),V(*c);d,u,w=frame(c-a,(.2,.3,1));egg(b,'Crust',(a+c)/2,(c-a)/2,u*r,w*r,9,8)
def pretzel(b,c,s=.09,n=(0,0,1),t=.16):   # a big pretzel facing n
    c=V(*c);z,y,x=frame(n);P=[(-.42,-.62),(-.18,-.20),(.22,.22),(.72,.30),(.86,-.18),(.50,-.62),(0,-.72),(-.50,-.62),(-.86,-.18),(-.72,.30),(-.22,.22),(.18,-.20),(.42,-.62)];P=[(p[0],p[1]+.15) for p in P];Q=smooth([c+x*u*s+y*v*s+z*s*.05*S(i*1.6) for i,(u,v) in enumerate(P)],40);rod(b,'Crust',Q,s*t,max(.0052,s*.05));[egg(b,'White',Q[i]+z*s*t*.95,z*s*.03,x*s*.045,y*s*.045,6,4) for i in range(3,38,4)]
def cake(b,c,s=.05,tiers=2,cs=('Crumb','Pink','White')):
    c=V(*c);y=0
    for i in range(tiers):r=s*(1-.32*i);lathe(b,(cs[i%3],),c+V(0,y,0),[(0,r),(s*.42,r),(s*.46,r*.94),(s*.46,0)],18);[egg(b,cs[(i+1)%3],c+V(C(a)*r*.93,y+s*.46,S(a)*r*.93),(0,s*.08,0),(s*.12,0,0),(0,0,s*.12),7,4) for a in np.arange(9)*2*PI/9];y+=s*.46
    egg(b,'Red',c+V(0,y+s*.14,0),(0,s*.15,0),(s*.15,0,0),(0,0,s*.15),8,6)
def basket(b,c,r=.05,h=.05,goods='bun'):
    c=V(*c);lathe(b,('Straw',),c,[(0,r*.78),(h,r),(h,r*.88),(h*.55,r*.80),(h*.55,0)],14);ring(b,'Rope',c+V(0,h,0),r*.96,r*.09,k=14);ring(b,'Rope',c+V(0,h*.45,0),r*.90,r*.06,k=14)
    if goods=='bun':[bun(b,c+V(C(a)*q*r,h*(.70 if q else 1.0),S(a)*q*r),r*.42) for a,q in((0,.5),(2.1,.5),(4.2,.5),(0,0))]
    if goods=='long':[baguette(b,c+V(C(a)*r*.3,h*.3,S(a)*r*.3),c+V(C(a)*r*.75,h*2.7+.012*(i%2),S(a)*r*.75),r*.24) for i,a in enumerate(np.arange(5)*1.257)]
def sack(b,c,s=.05,slot='Sack',top=None):   # a full sack, tied or open
    c=V(*c);lathe(b,(slot,),c,[(0,s*.70),(s*.12,s*.86),(s*.6,s*.92),(s*1.15,s*.72),(s*1.42,s*.34),(s*1.50,s*.24),(s*1.72,s*.44)] if not top else [(0,s*.70),(s*.12,s*.86),(s*.6,s*.92),(s*1.15,s*.78),(s*1.28,s*.82),(s*1.24,s*.66),(s*1.12,s*.62)],14)
    if top:egg(b,top,c+V(0,s*1.10,0),(0,s*.24,0),(s*.66,0,0),(0,0,s*.66),12,6)
    else:ring(b,'Rope',c+V(0,s*1.48,0),s*.28,s*.05,k=10)
def wheat(b,c,s=.12,n=9):   # a tied sheaf
    c=V(*c)
    for i in range(n):a=i*2.4;q=np.sqrt(i/n);d=V(C(a)*q,0,S(a)*q);t=c+V(0,s,0)+d*s*.34;cyl(b,'Straw',c+d*s*.24,c+V(0,s*.45,0)+d*s*.07,s*.022,5);cyl(b,'Straw',c+V(0,s*.45,0)+d*s*.07,t,s*.022,5);egg(b,'Gold',t+V(0,s*.10,0)+d*s*.05,V(0,s*.17,0)+d*s*.08,V(s*.055,0,0),V(0,0,s*.055),7,6)
    ring(b,'Red',c+V(0,s*.45,0),s*.10,s*.028,k=10)
def oven(b,c,s=1,r=0,chim=.3):   # a round brick oven with a fire inside
    q=Bag();q.add(lambda p:np.maximum(np.maximum(sm(.03,ell(p,(0,.10,0),(.17,.17,.16)),boxy(p,(0,.05,.0),(.165,.06,.155),6)),-(np.maximum(np.where(p[...,1]>.11,np.hypot(p[...,0],p[...,1]-.11),abs(p[...,0]))-.070,.055-p[...,1]+0*p[...,0])+np.maximum(0,.02-p[...,2])*9)),-p[...,1]-.005),(-.19,-.02,-.18),(.19,.29,.19),'Brick',.0078,None,.28)
    A=np.linspace(0,PI,9);P=[V(.080,.055,.150)]+[V(.080*C(a),.11+.080*S(a),.150-.02*S(a)) for a in A]+[V(-.080,.055,.150)];[cyl(q,'Stone2',x,y,.016,7) for x,y in zip(P[:-1],P[1:])];slab(q,'Stone2',(-.115,.040,.10),(.115,.056,.195));egg(q,'Fire',(0,.075,.06),(.062,0,0),(0,.028,0),(0,0,.05),12,7);[fire(q,('Fire','Core','Fire')[i],((i-1)*.030,.07,.08),((i-1)*.036,.145-.025*abs(i-1),.085),.019,(.01,0,0)) for i in range(3)]
    if chim:lathe(q,('Brick',),(0,.22,-.03),[(0,.060),(chim*.75,.048),(chim*.76,.062),(chim,.062),(chim,.040)],12)
    move(b,q,c,r,s)
# ---------- garden
def potp(b,c,r=.035,h=.05,slot='Pot',trim='Spots'):c=V(*c);lathe(b,(slot,),c,[(0,r*.66),(h*.84,r*.92),(h*.84,r*1.08),(h,r*1.08),(h,r*.90),(h*.86,r*.86)],14);cyl(b,'Soil',c+V(0,h*.80,0),c+V(0,h*.90,0),r*.88,12);ring(b,trim,c+V(0,h*.45,0),r*.82,r*.055,k=14)
def leafs(b,c,n=6,l=.06,w=.016,up=.9,slot='Leaf',ph=0):   # a tuft of leaves
    c=V(*c)
    for i in range(n):a=ph+i*2*PI/n+(i%2)*.3;d=V(C(a),up*(1+.35*(i%2)),S(a));d/=np.linalg.norm(d);_,u,s=frame(d);egg(b,slot,c+d*l*.5,d*l*.52,s*w,u*w*.28,7,6)
def bloom(b,c,h=.08,slot='Pink',s=.02,mid='Gold'):   # a flower on a stem
    c=V(*c);t=c+V(.008,h,.004);cyl(b,'Leaf',c,t,.0042,5);[egg(b,slot,t+V(C(a)*s*.75,0,S(a)*s*.75),V(C(a),.25,S(a))*s*.62,V(-S(a),0,C(a))*s*.42,V(0,s*.16,0),7,5) for a in np.arange(5)*1.257];egg(b,mid,t+V(0,s*.12,0),(0,s*.24,0),(s*.36,0,0),(0,0,s*.36),7,5)
def can(b,c,s=.05,slot='Tin',r=0):   # a watering can
    q=Bag();lathe(q,(slot,),(0,0,0),[(0,s*.60),(s*.95,s*.52),(s*.95,s*.42),(s*.8,s*.42)],14);cyl(q,slot,(s*.5,s*.25,0),(s*1.35,s*1.05,0),s*.10,7,s*.07);cyl(q,slot,(s*1.30,s*1.0,0),(s*1.42,s*1.12,0),s*.10,10,s*.22);H=[V(-s*.5+C(a)*-s*.42*1,s*.55+S(a)*s*.45,0) for a in np.linspace(-1.35,1.35,8)];[cyl(q,slot,x,y,s*.055,6) for x,y in zip(H[:-1],H[1:])];move(b,q,c,r)
def packet(b,c,s=.03,slot='Cap',pic='Teal',n=(0,0,1)):   # a seed packet with a picture on it
    c=V(*c);z,y,x=frame(n);q=[c-x*s*.66-y*s,c+x*s*.66-y*s];panel(b,slot,c+y*s-x*s*.66,c-y*s-x*s*.66,x*s*1.32,s*.16);egg(b,'White',c+z*s*.09-y*s*.08,z*s*.05,x*s*.48,y*s*.48,12,5);egg(b,pic,c+z*s*.13+y*s*.02,z*s*.06,x*s*.32,y*s*.24,10,5);cyl(b,pic,c+z*s*.12-y*s*.06,c+z*s*.12-y*s*.38,s*.07,6)
def glass(b,c,r,h,n=12,a0=0,a1=2*PI,y0=0,rib='Trim',t=.009,rings=(.0,.42,.75),plants=True,seed=1):   # a glass dome (or a part of one) with ribs; the plants behind it show as leaves on the glass
    c=V(*c);k=9;A=np.linspace(a0,a1,n*3+1);E=np.linspace(0,PI/2,k);at=lambda a,e,q=1:c+V(C(a)*C(e)*r*q,y0+h*S(e)*q,S(a)*C(e)*r*q);P=np.array([[at(a,e) for a in A] for e in E]);surf(b,'Glass',P,lambda p:(p-c-V(0,y0,0))/V(r*r,h*h,r*r),abs(a1-a0-2*PI)<.01)
    for a in np.linspace(a0,a1,n+1)[:-1 if abs(a1-a0-2*PI)<.01 else None]:Q=[at(a,e,1.006) for e in E];[cyl(b,rib,x,y,t,5) for x,y in zip(Q[:-1],Q[1:])]
    for q in rings:Q=[at(a,q*PI/2,1.006) for a in A];[cyl(b,rib,x,y,t*(1.5 if q==0 else 1),5) for x,y in zip(Q[:-1],Q[1:])]
    if plants:
        R=np.random.RandomState(seed);w=(a1-a0)/n
        for i in range(n):
            a=a0+(i+.5)*w
            for j in range(4):
                e=.10+.10*j;s=(-1)**j;p=at(a+s*w*.13,e,1.004);d=at(a+s*w*.34,e+.17,1.004)-p;o=(p-c-V(0,y0,0));o/=np.linalg.norm(o);u=np.cross(o,d);u/=np.linalg.norm(u);egg(b,('Leaf','Moss')[j%2],p+d*.5,d*.55,u*np.linalg.norm(d)*.24,o*.004,7,5)
            if i%2:p=at(a,.52,1.006);o=(p-c)/np.linalg.norm(p-c);u=np.cross(o,V(0,1,0));u/=np.linalg.norm(u);egg(b,('Pink','Violet','Gold')[(i//2)%3],p,o*.006,u*.026,np.cross(o,u)*.026,8,5)
# ---------- furniture for the decor shop
def armchair(b,c,s=.1,slot='Pink',r=0,leg='Wood',trim='Gold'):   # soft and round
    q=Bag();q.add(lambda p:sm(.10,boxy(p,(0,.42,.05),(.52,.17,.48),5),boxy(p,(0,.85,-.42),(.55,.55,.17),4),*[boxy(p,(g*.52,.55,.02),(.15,.32,.46),4) for g in(-1,1)]),(-.8,.15,-.75),(.8,1.5,.7),slot,.060,None,.30);egg(q,'Cloth2',(0,.62,.10),(.40,0,0),(0,.12,0),(0,0,.40),14,8);[cyl(q,leg,(x*.45,0,z*.38),(x*.42,.28,z*.36),.06,7) for x in(-1,1) for z in(-1,1)];[egg(q,trim,(x*.52,.58,.49),(.06,0,0),(0,.06,0),(0,0,.03),8,5) for x in(-1,1)];[egg(q,trim,(x*.22,.98+.18*((x+1)%2),-.255),(.035,0,0),(0,.035,0),(0,0,.02),7,4) for x in(-1,0,1)];move(b,q,c,r,s)
def sofa(b,c,s=.1,slot='Cloth',r=0):
    q=Bag();q.add(lambda p:sm(.10,boxy(p,(0,.40,.05),(1.05,.16,.46),6),boxy(p,(0,.80,-.42),(1.05,.46,.17),5),*[boxy(p,(g*1.08,.52,.02),(.15,.30,.46),4) for g in(-1,1)]),(-1.35,.15,-.75),(1.35,1.4,.7),slot,.066,None,.30);[egg(q,'Cloth2',(g*.50,.58,.10),(.46,0,0),(0,.11,0),(0,0,.38),14,8) for g in(-1,1)];[egg(q,('Gold','Pink')[g>0],(g*.80,.82,-.10),(.20,.05*g,0),(-.05*g,.20,0),(0,0,.09),9,6) for g in(-1,1)];[cyl(q,'Wood',(x*.95,0,z*.38),(x*.92,.28,z*.36),.06,7) for x in(-1,1) for z in(-1,1)];move(b,q,c,r,s)
def flamp(b,c,h=.2,shade='Cap2',glow='Glow'):c=V(*c);lathe(b,('Gold',),c,[(0,h*.17),(h*.03,h*.16),(h*.06,h*.03),(h*.75,h*.022)],12);cyl(b,glow,c+V(0,h*.76,0),c+V(0,h*.80,0),h*.17,12);lathe(b,(shade,),c,[(h*.72,h*.24),(h*.86,h*.20),(h*.99,h*.10),(h*1.0,0)],14);ring(b,'Gold',c+V(0,h*.72,0),h*.24,h*.018,k=14)
def clock(b,c,h=.26,r=0,slot='Wood'):   # a tall clock
    q=Bag();slab(q,slot,(-.24,0,-.17),(.24,.16,.17));slab(q,slot,(-.17,.14,-.12),(.17,.70,.12));slab(q,'Trim',(-.105,.20,.12),(.105,.64,.13));cyl(q,'Gold',(0,.62,.137),(0,.34,.137),.012,5);egg(q,'Gold',(0,.32,.14),(.065,0,0),(0,.065,0),(0,0,.015),12,5);slab(q,slot,(-.22,.68,-.15),(.22,.98,.15));cyl(q,'White',(0,.83,.145),(0,.83,.165),.125,18);ring(q,'Gold',(0,.83,.16),.13,.018,(0,0,1));cyl(q,'Dark',(0,.83,.172),(.0,.92,.172),.010,5);cyl(q,'Dark',(0,.83,.172),(.06,.80,.172),.010,5);egg(q,'Gold',(0,1.04,0),(0,.07,0),(.07,0,0),(0,0,.07),9,6);slab(q,'Trim',(-.25,.965,-.17),(.25,1.0,.17));move(b,q,c,r,h)
def vase(b,c,s=.05,slot='Cap4',fl='Pink'):c=V(*c);lathe(b,(slot,),c,[(0,s*.34),(s*.25,s*.60),(s*.62,s*.66),(s*1.05,s*.28),(s*1.22,s*.24),(s*1.36,s*.38),(s*1.34,s*.28)],14);ring(b,'Gold',c+V(0,s*1.08,0),s*.29,s*.05,k=12);fl and [bloom(b,c+V(C(a)*s*.12,s*1.25,S(a)*s*.12),s*(.7+.3*(i%2)),fl,s*.36) for i,a in enumerate((0,2.1,4.2))]
def mirror(b,c,s=.1,n=(0,0,1)):c=V(*c);z,y,x=frame(n);egg(b,'Ice',c,z*s*.05,x*s*.56,y*s*.86,22,5);Q=[c+x*C(a)*s*.60+y*S(a)*s*.90 for a in np.linspace(0,2*PI,25)];[cyl(b,'Gold',p,q,s*.085,6) for p,q in zip(Q[:-1],Q[1:])];egg(b,'Gold',c+y*s*1.0,z*s*.08,x*s*.17,y*s*.15,9,5)
def picture(b,c,w=.1,h=.075,n=(0,0,1),k=0):   # a painting of our own: hills, a moon or a mushroom
    c=V(*c);z,y,x=frame(n);P=lambda sl,a,e,u,v,d:panel(b,sl,c+y*v+x*(a)-x*u+z*d,c+y*e+x*a-x*u+z*d,x*2*u,.006);P('Gold',0,-h,w,h,0);P(('Ice','Night','Cloth2')[k],0,-h*.82,w*.86,h*.82,.004)
    if k==0:egg(b,'Leaf',c-y*h*.62-x*w*.25+z*.008,z*.004,x*w*.52,y*h*.36,12,4);egg(b,'Moss',c-y*h*.66+x*w*.35+z*.010,z*.004,x*w*.46,y*h*.28,12,4);egg(b,'Gold',c+y*h*.35+x*w*.35+z*.009,z*.003,x*h*.20,y*h*.20,10,4)
    elif k==1:egg(b,'Glow',c+y*h*.20+z*.009,z*.003,x*h*.32,y*h*.32,14,4);[egg(b,'White',c+x*w*u+y*h*v+z*.009,z*.002,x*h*.05,y*h*.05,6,4) for u,v in((-.6,.5),(.55,.55),(-.5,-.2),(.6,-.1),(-.15,-.55))]
    else:cyl(b,'Stem',c-y*h*.62+z*.008,c-y*h*.05+z*.008,h*.13,7);egg(b,'Pink',c+y*h*.12+z*.012,z*.006,x*w*.42,y*h*.36,14,5)
def board(b,c,s=.08,n=(0,0,1),k='Fish',legs=False):   # the board with today's order: a paper with a picture and a coin
    c=V(*c);z,y,x=frame(n);w,h=s*.78,s;P=lambda sl,u0,u1,v0,v1,d,t=.007:panel(b,sl,c+x*u0+y*v1+z*d,c+x*u0+y*v0+z*d,x*(u1-u0),t);P('Trim',-w,w,-h,h,0,.014);P('Cut',-w*.88,w*.88,-h*.90,h*.90,.006);P('White',-w*.62,w*.62,-h*.72,h*.62,.011);egg(b,'Red',c+y*h*.66+z*.016,z*.006,x*s*.07,y*s*.07,8,5)
    if k=='Fish':fish(b,c+y*h*.12+z*.020,x,s*.34,'Fish',up=y)
    elif k=='Meat':ham(b,c+y*h*.10+z*.020,s*.24,-x+y*.4)
    elif k=='Crust':egg(b,'Crust',c+y*h*.10+z*.018,z*.012,x*s*.34,y*s*.20,12,6);[egg(b,'Crumb',c+y*h*.13+x*s*.15*q+z*.029,z*.003,(y+x*.4)*s*.10,(x-y*.4)*s*.03,6,4) for q in(-1,0,1)]
    egg(b,'Gold',c-y*h*.45+z*.016,z*.005,x*s*.13,y*s*.13,12,5)
    if legs:[cyl(b,'Wood',c+x*w*.8*q-z*.004-y*h*.6,V(*(c+x*w*.95*q-z*.02)*V(1,0,1)),s*.07,6) for q in(-1,1)]
