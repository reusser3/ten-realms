"""Buildings, sculpted the same way as the characters and ships. The door points to +z, the ground is at y=0.
A small building fits in a circle of .66 around the middle. The great hall is sculpted at half size, so it fits the same circle."""
from ship import *
PRICE={'hall':['6 timber','14 timber, 12 stone, 8 food, 4 iron','26 timber, 24 stone, 16 food, 8 crystal, 12 iron, 3 scales'],'work':['6 timber, 4 stone','12 timber, 10 stone, 4 food, 4 iron','22 timber, 18 stone, 8 food, 6 crystal, 10 iron'],'market':['6 timber, 2 stone, 6 food','12 timber, 6 stone, 14 food, 3 iron','20 timber, 12 stone, 26 food, 6 crystal, 6 iron'],'yard':['5 timber, 6 stone, 4 food','10 timber, 14 stone, 8 food, 6 iron','18 timber, 24 stone, 14 food, 6 crystal, 12 iron, 2 scales'],'mon':['6 timber, 10 stone, 4 food','12 timber, 20 stone, 8 food, 6 crystal, 6 iron','20 timber, 34 stone, 14 food, 14 crystal, 12 iron, 4 scales']}
WHAT={'hall':'Earns credits while you are away and opens more building spots.','work':'Gives more resources every time you gather.','market':'Sells ships and costumes, and makes gathering cheaper.','yard':'Gives more credits from every mini game.','mon':'Counts triple toward your rank.'}
def publish_builds(L,name):   # L: kind, name, make(level), colors, person (realm costume, x, z)
    o=[]
    for kind,n,f,C0,(fit,px,pz) in L:
        M=[];hall=kind=='hall'
        for l in(1,2,3):bean.LIMIT=[20000,26000,34000][l-1] if not hall else [26000,32000,40000][l-1];b=f(l);r=max(np.hypot(v[:,0],v[:,2]).max() for v,*_ in b.L);k=min(1,.70/r);b.L=[(v*k,*q) for v,*q in b.L];r*=k;M.append(b.save());top=max(v[:,1].max() for v,*_ in b.L);print(name,kind,l,M[-1]['t'],'top %.2f radius %.2f'%(top,r),[s for s in M[-1]['slots'] if s not in C0],flush=True)
        w=.094 if hall else .1875;cm,cc=crew([(name,fit,'Quiff','Happy','#f0b58c','#5a2f1a',px,0,pz,.35,w)]);S0={s for m in M for s in m['slots']};o.append(dict(id=kind,name=n,about=WHAT[kind],prices=PRICE[kind],build=1,size=2 if hall else 1,colors={a:v for a,v in C0.items() if a in S0},meshes=M,crew=cm,crewc=cc))
    json.dump(o,open(f'beans/build-{name}.json','w'));print(os.path.getsize(f'beans/build-{name}.json')//1024,'KB')
# ---------- pieces that several realms use
def turn(b,slot,c,prof,g=.0088,wob=0,keep=.28,k=7):   # a round shape from its outline: a list of (height, radius)
    c=V(*c);H0,R0=np.array(prof,float).T;m=R0.max()+wob+.02
    def f(p):y=p[...,1]-c[1];x,z=p[...,0]-c[0],p[...,2]-c[2];r=np.interp(y,H0,R0);w=wob*np.sin(np.arctan2(z,x)*k+y*6) if wob else 0;return np.maximum((np.hypot(x,z)-r-w)*.85,np.maximum(H0[0]-y,y-H0[-1]))
    b.add(f,c+V(-m,H0[0]-.012,-m),c+V(m,H0[-1]+.012,m),slot,g,None,keep)
def door(b,c,w=.15,h=.24,n=(0,0,1),wood='Wood',frame='Trim',sill=True):   # a round-topped door that opens to n; c is the middle of its foot
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);Q=lambda p:((p-c)@x,p[...,1]-c[1],(p-c)@n);r=w/2
    sh=lambda u,v,k:np.maximum(np.where(v>h-r,np.hypot(u,v-(h-r)),abs(u))-r-k,-v);m=max(w,h)*1.35+.03;lo,hi=c-V(m,.02,m),c+V(m,m,m)
    b.add(lambda p:(lambda u,v,d:np.maximum(np.maximum(sh(u,v,w*.17),-sh(u,v,0)),abs(d)-.030))(*Q(p)),lo,hi,frame,.0066,None,.32)
    b.add(lambda p:(lambda u,v,d:np.maximum(sh(u,v,.004),abs(d)-.016+.0045*np.clip(1-abs(np.sin(u*np.pi/(w/4)))*5,0,1)))(*Q(p)),lo,hi,wood,.0062,None,.32)
    for y in(.24,.66):rod(b,'Iron',[c+x*(-r*.92)+n*.018+V(0,h*y,0),c+x*(r*.30)+n*.020+V(0,h*y,0)],w*.045,.0052)
    b.ball(c+x*r*.62+n*.024+V(0,h*.46,0),(w*.085,)*3,'Gold',n,m=10)
    if sill:b.add(lambda p:(lambda u,v,d:np.maximum(np.maximum(abs(u)-w*.80,abs(v-.008)-.012),abs(d-.035)-.050))(*Q(p)),lo-V(.05,.02,.05),hi+V(.05,0,.05),'Stone',.0066,None,.3)
def pane(b,c,n,s=.045):   # a round glowing window with a wooden ring
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);x/=np.linalg.norm(x);y=np.cross(n,x);rod(b,'Trim',[c+(x*C(a)+y*S(a))*s*1.10 for a in np.linspace(0,2*np.pi,19)],s*.24,.0060);b.ball(c,(s*1.02,s*1.02,s*.22),'Glow',n,m=18);[rod(b,'Trim',[c+d*s+n*s*.18,c-d*s+n*s*.18],max(s*.10,.0046),.0052) for d in(x,y)]
def lamp(b,c,s=1,hang=.05):c=V(*c);lantern2(b,c,s*.62);rod(b,'Iron',[c+V(0,.045*s,0),c+V(0,.045*s+hang,0)],.0045,.0046)
def post(b,a,h,r=.016,slot='Wood',cap=None):a=V(*a);rod(b,slot,[a-V(0,.02,0),a+V(0,h,0)],[r*1.12,r*.92],.0060);cap and b.ball(a+V(0,h+r*.5,0),(r*1.35,)*3,cap,m=10)
def pebbles(b,L,slot='Stone'):   # flat stepping stones: (x, z, size)
    for x,z,r in L:b.add(lambda p:ell(p,(x,.004,z),(r,.020,r*.82))+.002*S(p[...,0]*60+x*9),(x-r-.01,-.02,z-r-.01),(x+r+.01,.035,z+r+.01),slot,.0070,None,.3)
def logs(b,c,n=3,L=.15,r=.030,ax=(1,0,0)):   # a small pile of logs
    c=V(*c);ax=V(*ax)/np.linalg.norm(ax);s=np.cross(V(0,1,0),ax)
    for row in range(n):
        for i in range(n-row):o=c+s*(i-(n-row-1)/2)*r*2.04+V(0,r+row*r*1.76,0);rod(b,'Bark',[o-ax*L,o+ax*L],r,.0062);[b.ball(o+ax*q*(L+r*.72),(r*.80,r*.80,r*.36),'Cut',ax*q,m=12) for q in(-1,1)]
def anvil2(b,c,s=1):c=V(*c);b.add(lambda p:(lambda q:sm(.012,boxy(q,(0,.02,0),(.075,.022,.060),7),cone(q,(0,.03,0),(0,.10,0),.038,.038),boxy(q,(-.02,.130,0),(.095,.030,.050),7),cone(q,(.06,.135,0),(.170,.150,0),.036,.010)))((p-c)/s)*s,c-V(.14,.01,.08)*s,c+V(.20,.18,.08)*s,'Iron',.0062,None,.32)
def hammer2(b,a,c,s=1):a,c=V(*a),V(*c);d=(c-a)/np.linalg.norm(c-a);rod(b,'Wood',[a,c],.011*s,.0054);n=np.cross(d,V(.2,.1,1));n/=np.linalg.norm(n);rod(b,'Iron',[c-n*.042*s,c+n*.042*s],.024*s,.0058)
def target(b,c,r=.10,n=(0,0,1),stand=True):   # an archery target on legs
    c=V(*c);n=V(*n)/np.linalg.norm(n)
    for i,(k,sl) in enumerate(((1,'Straw'),(.86,'White'),(.60,'Red'),(.30,'Gold'))):b.ball(c+n*(.012*i),(r*k,r*k,.016+.002*i),sl,n,m=22)
    x=np.cross(V(0,1,0),n)
    if stand:[rod(b,'Wood',[c+V(0,r*.9,0)-n*.02,V((c+x*s*r*.9-n*.06*(s!=0))[0],-.01,(c+x*s*r*.9-n*(.06 if s else .16))[2])],.012,.0056) for s in(-1,0,1)]
def dummy(b,c,s=1,r=0):   # a training dummy with a mushroom hat
    c=V(*c);x=V(C(r),0,S(r));rod(b,'Wood',[c,c+V(0,.30*s,0)],.017*s,.0060);b.add(lambda p:ell(p,c+V(0,.175*s,0),(.055*s,.075*s,.050*s))-.0025*S(p[...,1]*150),c+V(-.07,.08,-.07)*s,c+V(.07,.27,.07)*s,'Straw',.0060,None,.32);rod(b,'Wood',[c+V(0,.205*s,0)-x*.125*s,c+V(0,.205*s,0)+x*.125*s],.013*s,.0056);b.ball(c+V(0,.285*s,0),(.045*s,.046*s,.045*s),'Straw',m=16);[b.ball(c+V(0,.205*s,0)+x*q*.125*s,(.024*s,)*3,'Red',m=10) for q in(-1,1)];rod(b,'Rope',[c+V(C(a)*.056*s,.155*s,S(a)*.052*s) for a in np.linspace(0,2*np.pi,15)],.006*s,.0050)
def sword(b,a,c,s=1):   # stands with its point at a
    a,c=V(*a),V(*c);d=(c-a)/np.linalg.norm(c-a);x=np.cross(d,V(0,0,1));x/=np.linalg.norm(x);L=np.linalg.norm(c-a);fin(b,'Iron',a+d*L*.80,a,.017*s,.006,(0,0,1),.25,g=.0052);rod(b,'Gold',[a+d*L*.76-x*.035*s,a+d*L*.76+x*.035*s],.008*s,.0052);rod(b,'Red',[a+d*L*.78,c],.009*s,.0052);b.ball(c,(.013*s,)*3,'Gold',m=8)
def banner2(b,c,w,h,sl='Cloth',em=None,n=(0,0,1)):   # a hanging cloth with a point, c is the middle of its top
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);sh=lambda p,k=0:(lambda u,v,d:np.maximum(np.maximum(abs(u)-w/2,np.maximum(v,-v-h+abs(u)*.8)),abs(d-.006*S(v*30))-.007-k))((p-c)@x,p[...,1]-c[1],(p-c)@n)*.8;m=V(w*.6,0,w*.6)+.03;b.add(lambda p:sh(p),c-m-V(0,h,0),c+m,sl,.0062,None,.3);rod(b,'Wood',[c-x*w*.62+V(0,.004,0),c+x*w*.62+V(0,.004,0)],.009,.0054);[b.ball(c+x*q*w*.64+V(0,.004,0),(.014,)*3,'Gold',m=8) for q in(-1,1)]
    if em:b.add(lambda p:np.maximum(sh(p,.004),em((p-c)@x,p[...,1]-c[1]+h*.45)),c-m-V(0,h,0),c+m,'Emblem',.0054,None,.34)
def crate2(b,c,s,goods=None,r=0):   # an open box, filled with round goods
    c=V(*c);R=lambda p:(lambda q:np.stack([q[...,0]*C(r)+q[...,2]*S(r),q[...,1],-q[...,0]*S(r)+q[...,2]*C(r)],-1))(p-c);b.add(lambda p:(lambda q:np.maximum(boxy(q,(0,s*.5,0),(s,s*.52,s*.8),9),-boxy(q,(0,s*.62,0),(s*.80,s*.52,s*.62),9)))(R(p)),c-V(s*1.4,.01,s*1.4),c+V(s*1.4,s*1.1,s*1.4),'Wood',.0060,None,.3)
    if goods:
        for i in range(7):a=i*2.4;q=s*.50*np.sqrt(i/7);b.ball(c+V(C(a)*q,s*(.92+.10*(i%2)),S(a)*q*.8),(s*.27,)*3,goods[i%len(goods)],m=9)
def disc(b,slot,r,h=.02,e=.0,g=.0100,n=11):   # flat ground with an uneven edge
    b.add(lambda p:np.maximum((np.hypot(p[...,0],p[...,2])-r-.018*S(np.arctan2(p[...,2],p[...,0])*n)-.012*S(np.arctan2(p[...,2],p[...,0])*5+1))*.9,abs(p[...,1]+.012*(np.hypot(p[...,0],p[...,2])/r)**2-.006)-h),(-r-.05,-h-.03,-r-.05),(r+.05,h+.02,r+.05),slot,g,None,.95)
def ribs(b,slot,A,B2,W,n,r=.012,k=5):   # rows of light half-round roof tiles: from A down to B2, repeated n times along W
    A,B2,W=V(*A),V(*B2),V(*W);d=(B2-A)/np.linalg.norm(B2-A);w=W/np.linalg.norm(W);u=np.cross(d,w);u=u if u[1]>0 else -u;P,N,I=[],[],[]
    for i in range(n):
        o=W*(i+.5)/n;m=len(P)
        for q in(A,B2):
            for a in np.linspace(0,np.pi,k):e=w*np.cos(a)+u*np.sin(a);P.append(q+o+e*r);N.append(e)
        for j in range(k-1):I+=[[m+j,m+j+1,m+k+j],[m+j+1,m+k+j+1,m+k+j]]
        c=len(P);P+=[B2+o+(w*np.cos(a)+u*np.sin(a))*r for a in np.linspace(0,np.pi,k)];N+=[d]*k;I+=[[c,c+j,c+j+1] for j in range(1,k-1)]
    P,N,I=np.array(P),np.array(N),np.array(I);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);t=(f*N[I[:,0]]).sum(1)<0;I[t]=I[t][:,::-1];b.put(P,N,I,slot)
def slab(b,slot,lo,hi):   # a plain box with sharp edges, only 12 triangles
    lo,hi=V(*lo),V(*hi);P,M,I=[],[],[]
    for ax in range(3):
        for s in(-1,1):
            u,w=[k for k in range(3) if k!=ax];n=V(0,0,0);n[ax]=s;k=len(P)
            for a,c in((0,0),(1,0),(1,1),(0,1)):q=V(0,0,0);q[ax]=(lo,hi)[s>0][ax];q[u]=(lo,hi)[a][u];q[w]=(lo,hi)[c][w];P.append(q);M.append(n)
            t=[[k,k+1,k+2],[k,k+2,k+3]];f=np.cross(P[k+1]-P[k],P[k+2]-P[k])@n;I+=t if f>0 else [[a,d,c] for a,c,d in t]
    b.put(np.array(P),np.array(M),np.array(I),slot)
def cyl(b,slot,a,c,r,k=9,r2=None):   # a plain round pole from a to c, about 40 triangles
    a,c=V(*a),V(*c);r2=r if r2 is None else r2;d=(c-a)/np.linalg.norm(c-a);u=np.cross(d,V(0,0,1) if abs(d[2])<.9 else V(1,0,0));u/=np.linalg.norm(u);w=np.cross(d,u);A=np.linspace(0,2*np.pi,k+1);E=[u*np.cos(t)+w*np.sin(t) for t in A];P=[a+e*r for e in E]+[c+e*r2 for e in E]+[c]+[c+e*r2 for e in E];N=E+E+[d]*(k+2);m=2*(k+1);I=[]
    for j in range(k):I+=[[j,j+1,j+k+1],[j+1,j+k+2,j+k+1],[m,m+1+j,m+2+j]]
    P,N,I=np.array(P),np.array(N),np.array(I);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);t=(f*N[I[:,0]]).sum(1)<0;I[t]=I[t][:,::-1];b.put(P,N,I,slot)
def bar(b,slot,c,r):c,r=V(*c),V(*r);slab(b,slot,c-r,c+r)
def panel(b,slot,A,B2,W,th=.016):   # a flat board from A down to B2, as wide as W, with exact edges
    A,B2,W=V(*A),V(*B2),V(*W);d=B2-A;u=np.cross(d,W);u/=np.linalg.norm(u);u=u if u[1]>0 else -u;o=A+d/2+W/2;ax=[d/2,W/2,u*th/2];P,N,I=[],[],[]
    for i in range(3):
        for s in(-1,1):
            j,k=(i+1)%3,(i+2)%3;m=len(P);n=ax[i]*s;P+=[o+n+ax[j]*a+ax[k]*c for a,c in((-1,-1),(1,-1),(1,1),(-1,1))];N+=[n/np.linalg.norm(n)]*4;t=[[m,m+1,m+2],[m,m+2,m+3]];f=np.cross(P[m+1]-P[m],P[m+2]-P[m]);I+=t if f@n>0 else [q[::-1] for q in t]
    b.put(np.array(P),np.array(N),np.array(I),slot)
def spun(b,f,a=-np.pi/2):   # adds what f(bag) makes, turned by a around the middle. -90 degrees turns +x to +z
    q=Bag();f(q);n=len(b.L);join(b,q);c,s=C(a),S(a);T=lambda v:np.stack([v[:,0]*c+v[:,2]*s,v[:,1],-v[:,0]*s+v[:,2]*c],-1)
    for i in range(n,len(b.L)):v,m,I,sl,w,bo=b.L[i];b.L[i]=(T(v),T(m),I,sl,w,bo)
def lights(b,A,B2,cs,dip=.07,n=4,s=1):   # little lights on a rope between two points
    A,B2=V(*A),V(*B2);Q=[A*(1-t)+B2*t-V(0,dip*4*t*(1-t),0) for t in np.linspace(0,1,9)];[cyl(b,'Rope',a,c,.0045,5) for a,c in zip(Q[:-1],Q[1:])];[b.ball(A*(1-t)+B2*t-V(0,dip*4*t*(1-t)+.020*s,0),(.018*s,.022*s,.018*s),cs[i%len(cs)],m=9) for i,t in enumerate((np.arange(n)+.5)/n)]
def rack(b,c,n=4,kind='spear',ax=(1,0,0),w='Wood'):   # a wooden rack with spears, axes or swords that leans back a little
    c=V(*c);x=V(*ax);z=np.cross(x,V(0,1,0));W=.055*n/2+.02;[cyl(b,w,c+x*q*W-V(0,.02,0),c+x*q*W+V(0,.23,0),.012) for q in(-1,1)];[cyl(b,w,c-x*(W+.02)+V(0,y,0),c+x*(W+.02)+V(0,y,0),.009,7) for y in(.09,.19)]
    for i in range(n):
        o=c+x*(i-(n-1)/2)*.055+z*.022
        if kind=='sword':sword(b,o+V(0,.02,0),o+V(0,.25,0)-z*.01,.9)
        else:
            t=o+V(0,.31,0)-z*.012;cyl(b,w,o,t,.0068,6)
            if kind=='axe':b.add(lambda p:np.maximum(np.maximum(np.linalg.norm((p-t)[...,:]@np.stack([x,V(0,1,0)],1)-V(.022,-.025),axis=-1)-.034,-(np.linalg.norm((p-t)@np.stack([x,V(0,1,0)],1)-V(.026,.030),axis=-1)-.030)),abs((p-t)@z)-.007),t-.07,t+.07,'Iron',.0054,None,.35)
            else:fin(b,'Iron',t-V(0,.01,0),t+V(0,.065,0),.016,.007,tuple(z),.6,g=.0050)
def lathe(b,slots,c,prof,n=24,per=1):   # an exact round shape from (height, radius) points. More than one color gives stripes from top to bottom
    c=V(*c);p=[V(r,h) for h,r in prof];m=len(p);A=np.linspace(0,2*np.pi,n+1)
    for si,sl in enumerate(slots):
        P,N,I=[],[],[]
        for i in range(n):
            if (i//per)%len(slots)!=si:continue
            for j in range(m-1):
                q0,q1=p[j],p[j+1];d=q1-q0
                if np.linalg.norm(d)<1e-6:continue
                def nm(k):
                    t=p[min(k+1,m-1)]-p[max(k-1,0)]
                    a,e=p[min(k+1,m-1)]-p[k],p[k]-p[max(k-1,0)];la,le=np.linalg.norm(a),np.linalg.norm(e)
                    if 0<k<m-1 and la>1e-6 and le>1e-6 and (a@e)/(la*le)<.75:t=d   # a sharp edge stays sharp
                    u=V(t[1],-t[0]);return u/(np.linalg.norm(u)+1e-9)
                k=len(P);n0,n1=nm(j),nm(j+1)
                for a in(A[i],A[i+1]):
                    for q,u in((q0,n0),(q1,n1)):P.append(c+V(C(a)*q[0],q[1],S(a)*q[0]));N.append(V(C(a)*u[0],u[1],S(a)*u[0]))
                for t in((k,k+1,k+2),(k+1,k+3,k+2)):
                    f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]])
                    if np.linalg.norm(f)<1e-10:continue
                    I.append(t if f@(N[t[0]]+N[t[1]]+N[t[2]])>0 else t[::-1])
        b.put(np.array(P),np.array(N),np.array(I),sl)
def hoop(b,slot,c,r,h,t=.014,n=30):c=V(*c);lathe(b,(slot,),c,[(0,r-t),(0,r),(h,r),(h,r-t)],n)   # a flat ring
def plat(b,slot,c,r,h,n=34,e=.012):lathe(b,(slot,),c,[(-.02,r),(h-e,r),(h-e*.3,r-e*.3),(h,r-e),(h,0)],n)   # a round flat stone
def surf(b,slot,P,out,wrap=False):   # a smooth skin over a grid of points; out(p) says which way is outside
    P=np.asarray(P,float);n,m=P.shape[:2];du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1)
    if wrap:dv[:,0]=dv[:,-1]=(P[:,1]-P[:,-2])/2
    N=np.cross(du,dv);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12;p=P.reshape(-1,3);q=N.reshape(-1,3);o=out(p);bad=np.linalg.norm(q,axis=1)<.5;q[bad]=o[bad];s=(q*o).sum(1)<0;q[s]*=-1;I=[]
    for i in range(n-1):
        for j in range(m-1):a=i*m+j;I+=[[a,a+1,a+m],[a+1,a+m+1,a+m]]
    I=np.array(I);f=np.cross(p[I[:,1]]-p[I[:,0]],p[I[:,2]]-p[I[:,0]]);I=I[np.linalg.norm(f,axis=1)>1e-10];f=np.cross(p[I[:,1]]-p[I[:,0]],p[I[:,2]]-p[I[:,0]]);t=(f*q[I].sum(1)).sum(1)<0;I[t]=I[t][:,::-1];b.put(p,q,I,slot)
