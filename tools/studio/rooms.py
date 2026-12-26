"""The insides of buildings, sculpted at half size: the room is 3 wide (x) and 2.3 deep (z), open at the front (+z) and at the top.
Furniture stands where js/island/rooms.js expects it, so nobody walks through it."""
from build import *
RX,RZ=1.5,1.15
def pack3(v,m,ids,slots,col,I):
    e=lambda a:base64.b64encode(a.tobytes()).decode();n=len(v);assert n<65536;return dict(slots=slots,p=e((v/1.6*32767).astype(np.int16)),m=e(m.astype(np.int8)),s=e(ids.astype(np.uint8)),w=e(np.zeros(n,np.uint8)),b=e(np.zeros(n,np.uint8)),i=e(I.astype(np.uint16)),t=len(I)),col
def tools():
    import sys as y;a=y.argv;y.argv=['x','--'];src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pack.py')).read();e={'__file__':os.path.abspath(__file__)};exec(src[:src.index('class File')],e);y.argv=a;return e
def slim(b,target):   # thins every piece, and keeps the old shape where thinning would tear it
    big=lambda v,i:np.linalg.norm(v[i]-v[np.roll(i,1,1)],axis=-1).max();T=sum(len(x[2]) for x in b.L);K=[k for k in b.F if len(b.L[k][2])>120];t=sum(len(b.L[k][2]) for k in K);q=max(.12,(target-(T-t))/max(t,1))
    if q>=1:return
    for k in K:
        v0,n0,i0,sl,w0,b0=b.L[k];m=len(i0);want=min(.95,q*(t/len(K)/m)**.30);v,i=fs.simplify(v0.astype(np.float32),i0.astype(np.int32),1-want,agg=3);v=v.astype(float)
        if len(i)<8 or big(v,i)>max(big(v0,i0)*2.2,.34):continue
        _,j=cKDTree(v0).query(v,3);n=n0[j[:,0]]*2+n0[j[:,1]]+n0[j[:,2]];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;f=np.cross(v[i[:,1]]-v[i[:,0]],v[i[:,2]]-v[i[:,0]]);i=i[:,::-1] if (f*n[i[:,0]]).sum()<0 else i;b.L[k]=(v,n,i,sl,w0[j].mean(1),b0[j[:,0]])
def with_ships(cm,cc,realm):   # small ship models on the counter of the market
    e=tools();p,m,s,_,_,I=e['read'](cm);V0,M0,S0,I0=[p/32767*1.6],[m],[s.astype(int)],[I];slots=list(cm['slots']);col=dict(cc);n=len(p)
    for k,f in enumerate(json.load(open(f'beans/ship-{realm}.json'))[1:]):
        p,m,s,_,_,I=e['thin'](e['read'](f['mesh']),4200);v=p/32767*1.6;q=min(.37/np.ptp(v[:,0]),.32/v[:,1].max(),.46/np.ptp(v[:,2]));t=-.7;R=lambda a:np.stack([a[:,0]*np.cos(t)+a[:,2]*np.sin(t),a[:,1],-a[:,0]*np.sin(t)+a[:,2]*np.cos(t)],-1);V0.append(R(v)*q+V((k-1.5)*.42,.2275,-.475));M0.append(R(m.astype(float)));ids=[]
        for g in f['mesh']['slots']:slots.append(f's{k}{g}');col[f's{k}{g}']=f['colors'].get(g,'#888888');ids.append(len(slots)-1)
        S0.append(np.array(ids)[s]);I0.append(I+n);n+=len(p)
    return pack3(np.concatenate(V0),np.concatenate(M0),np.concatenate(S0),slots,col,np.concatenate(I0))
def publish_rooms(L,name):   # L: kind, name, make(level), colors, people for each level
    o=[]
    for kind,n,f,C0,P in L:
        M=[]
        for l in(1,2,3):bean.LIMIT=10**6;b=f(l);slim(b,21000);M.append(b.save());print(name,'room',kind,l,M[-1]['t'],[s for s in M[-1]['slots'] if s not in C0],flush=True)
        cm,cc=crew(P() if callable(P) else P)
        if kind=='market':cm,cc=with_ships(cm,cc,name)
        S0={s for m in M for s in m['slots']};o.append(dict(id=kind,name=n,about='',build=1,room=1,size=2,colors={a:v for a,v in C0.items() if a in S0},meshes=M,crew=cm,crewc=cc,plan=dict(__import__('rooms_kit').REC)))
    json.dump(o,open(f'beans/room-{name}.json','w'));print(os.path.getsize(f'beans/room-{name}.json')//1024,'KB')
# ---------- pieces of a room
def sup(p,rx,rz,e):return (((abs(p[...,0])/rx)**e+(abs(p[...,2])/rz)**e+1e-12)**(1/e)-1)*min(rx,rz)
def planks(b,e,w=.15,slot='Floor'):   # wooden floor boards, or tiles
    n=int(round(2*RX/w));slab(b,'Gap',(-RX,-.075,-RZ*.98),(RX,-.012,RZ))
    for i in range(n):
        x=-RX+(i+.5)*2*RX/n;m=RZ*max(0,1-(abs(x)/(RX+.05))**e)**(1/e)-.005;cuts=sorted({-m,RZ,*[q for q in(-.75+.37*((i*5)%4),.25+.31*((i*3)%3)) if -m<q<RZ]})
        for k,(a,c) in enumerate(zip(cuts[:-1],cuts[1:])):slab(b,(slot,slot+'2')[(i*3+k*2)%5<2],(x-RX/n+.0035,-.06,a+.003),(x+RX/n-.0035,0,c-.003))
def room(b,h=.80,e=9,wave=None,wall='Wall',floor='Floor',edge='Trim',boards=.15,base='Trim',floorf=None):   # floor and three walls
    dip=lambda z:1-.62*np.clip((z-.05)/1.05,0,1)**1.4   # the side walls get lower toward the front
    H=lambda p:(h+(wave(np.arctan2(p[...,2],p[...,0])) if wave else 0))*dip(p[...,2]);lo,hi=V(-RX-.14,-.10,-RZ-.14),V(RX+.14,h+.16,RZ+.10)
    b.add(lambda p:np.maximum(np.maximum(abs(sup(p,RX+.045,RZ+.045,e))-.040,np.maximum(p[...,1]-H(p),-.06-p[...,1])),p[...,2]-RZ*.985),lo,hi,wall,.0200,None,.10)
    floorf(b,e) if floorf else planks(b,e,boards,floor)
    A=np.linspace(np.pi*.5+.02,np.pi*2.5-.02,160);P=[]
    for a in A:
        r=1/((abs(C(a))/(RX+.045))**e+(abs(S(a))/(RZ+.045))**e)**(1/e);q=V(C(a)*r,0,S(a)*r)
        if q[2]<RZ*.97:P.append(q)
    Q=P;top=[q+V(0,H(q),0) for q in Q]
    T2=(top[::2]+[top[-1]])[:len(top)//2+1];[rod(b,edge,T2[i:i+7],.062,.0105,None,.4) for i in range(0,len(T2)-1,6)];B3=[q*V(.975,1,.968)+V(0,.022,0) for q in (Q[::2]+[Q[-1]])[:len(Q)//2+1]];[rod(b,base,B3[i:i+7],.026,.0084) for i in range(0,len(B3)-1,6)];return top
def tiles(nx=12,nz=9,c=('Floor','Floor2'),gap=.004):   # a checkered stone floor
    def f(b,e):
        slab(b,'Gap',(-RX,-.075,-RZ*.98),(RX,-.012,RZ))
        for i in range(nx):
            x0,x1=-RX+2*RX*i/nx,-RX+2*RX*(i+1)/nx;m=RZ*max(0,1-(max(abs(x0),abs(x1))/(RX+.05))**e)**(1/e)-.005
            for j in range(nz):
                z0,z1=max(-m,-RZ+2*RZ*j/nz),-RZ+2*RZ*(j+1)/nz
                if z1-z0>.02:slab(b,c[(i+j)%2],(x0+gap,-.06,z0+gap),(x1-gap,0,z1-gap))
    return f
def beams(b,h=.78,slot='Wood',xs=(-1.12,-.38,.38,1.12)):   # wooden posts along the back wall and the sides
    for x in xs:block(b,(x,h/2,-RZ+.012),(.034,h/2,.030),slot,8)
    for s in(-1,1):block(b,(s*(RX-.012),h/2,-.45),(.030,h/2,.034),slot,8);block(b,(s*(RX-.012),h*.42,.35),(.030,h*.42,.034),slot,8)
def bigpane(b,x,y,r=.11,z=-RZ+.03,n=(0,0,1)):pane(b,(x,y,z),n,r);rod(b,'Trim',[V(x-r*1.1,y-r*1.32,z+.02),V(x+r*1.1,y-r*1.32,z+.02)] if n==(0,0,1) else [V(z*0+x,y-r*1.32,z-r*1.1),V(x,y-r*1.32,z+r*1.1)],.018,.0062)
def plate(b,slot,x,z,rx,rz,e=2,y=.004,n=40):   # a flat round or square cloth, sand and such
    A=np.linspace(0,2*np.pi,n+1);P=[V(x,y,z)]+[V(x+np.sign(C(a))*abs(C(a))**(2/e)*rx,y,z+np.sign(S(a))*abs(S(a))**(2/e)*rz) for a in A];b.put(np.array(P),np.tile(V(0,1,0),(len(P),1)),np.array([[0,k+1,k] for k in range(1,n+1)]),slot)
def rug(b,x,z,rx,rz,e=2.2,c=('Cloth','Cloth2','Cloth'),y=0,k=.15):
    for i,sl in enumerate(c):plate(b,sl,x,z,rx-k*rz*i,rz*(1-k*i),e,y+.005+.004*i)
def tabl(b,x,z,w,d,h=.135,slot='Wood',top='Trim'):block(b,(x,h,z),(w,.014,d),top,9);[rod(b,slot,[V(x+a*w*.84,0,z+c*d*.78),V(x+a*w*.84,h,z+c*d*.78)],[.018,.014],.0060) for a in(-1,1) for c in(-1,1)]
def shelf2(b,x,z,w=.21,n=3,goods=None,slot='Wood',h=.52,seed=1):   # a shelf against the back wall
    q=np.random.RandomState(seed);[block(b,(x+s*w,h/2,z),(.012,h/2,.052),slot,9) for s in(-1,1)]
    for i in range(n):
        y=.055+i*h/n;block(b,(x,y,z),(w,.010,.055),slot,9)
        for j in range(4):
            c=V(x-w*.72+j*w*.48,y+.010,z+.008);k=q.randint(4);sl=(goods or ('Red','Gold','Leaf','Teal','Cloth'))[q.randint(len(goods or 'abcde'))]
            if k==0:turn(b,sl,c,[(0,.026),(.035,.032),(.055,.018),(.075,.018)],.0062)
            elif k==1:b.ball(c+V(0,.028,0),(.028,)*3,sl,m=10)
            elif k==2:block(b,c+V(0,.028,0),(.026,.028,.026),sl,7)
            else:rod(b,sl,[c+V(-.02,.022,0),c+V(.02,.022,0)],.020,.0060)
def lampstand(b,x,z,h=.34):turn(b,'Wood',(x,0,z),[(0,.040),(.015,.036),(.03,.013),(h,.011)],.0060);lamp(b,(x,h+.035,z),1.0,.02)
def chest2(b,x,z,s=1,open_=True):
    c=V(x,0,z);block(b,c+V(0,.045,0)*s,(.095*s,.045*s,.060*s),'Wood',7);[block(b,c+V(q*.060,.045,0)*s,(.012*s,.048*s,.063*s),'Gold',8) for q in(-1,1)]
    for i in range(11):a=i*2.4;q=.055*s*np.sqrt(i/11);b.ball(c+V(C(a)*q*1.3,(.092+.022*(1-i/11))*s,S(a)*q*.8),(.018*s,)*3,'Gold' if i%4 else 'Teal',m=8)
    b.add(lambda p:np.maximum(abs(np.hypot(p[...,1]-c[1]-.090*s,p[...,2]-c[2]+.072*s)-.058*s)-.009*s,np.maximum(abs(p[...,0]-c[0])-.097*s,p[...,2]-c[2]+.050*s)),c+V(-.11,.02,-.15)*s,c+V(.11,.18,-.03)*s,'Wood',.0064,None,.3)
def candles(b,L):
    for x,z,h in L:rod(b,'White',[V(x,0,z),V(x,h,z)],.014,.0054);fire(b,'Fire',(x,h+.004,z),(x,h+.050,z),.010,g=.0048)
def stand2(b,x,z,cl='Cloth'):turn(b,'Wood',(x,0,z),[(0,.200),(.045,.190)],.0074);turn(b,'Trim',(x,.045,z),[(0,.178),(.028,.170)],.0070);turn(b,cl,(x,.070,z),[(0,.150),(.012,.146)],.0066)
STANDS=[(-1.125,.475),(-1.125,-.175),(1.125,-.175),(1.125,.475)]
def counter(b,water='Water'):block(b,(0,.085,-.475),(.825,.085,.125),'Wood',9);block(b,(0,.182,-.475),(.860,.013,.155),'Trim',9);[turn(b,'Cloth2',(x,.194,-.475),[(0,.172),(.018,.162)],.0066) or turn(b,water,(x,.205,-.475),[(0,.152),(.013,.150)],.0064) for x in(-.63,-.21,.21,.63)]
def sellers(realm,ids):return [(realm,i,'Bald','Smirk','#c9a77c','#1f1712',x,.083,z,.45 if x<0 else -.45,.29) for i,(x,z) in zip(ids,STANDS)]
