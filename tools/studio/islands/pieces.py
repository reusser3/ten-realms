from kit_wild import *
# ================= Timber island: a dark old forest
def firr(seed,h=1.25,bend=.10):   # the trees you chop: old firs with sagging branches
    def f():
        b=Bag();q=np.random.RandomState(seed);T=smooth([(0,-.03,0),(bend*.4,h*.35,.01),(bend*.2,h*.7,-.01),(bend*1.6,h*1.0,.02)],8);rod(b,'Bark',T,list(np.linspace(.062,.014,8)),.0100,None,.16);P=np.array(T)
        for i in range(5):
            t=.24+.165*i;y=h*t;x,z=[np.interp(y,P[:,1],P[:,k]) for k in(0,2)];r=(.34-.058*i)*(1+.10*q.rand());hh=.30-.022*i;ph=q.rand()*6;m=7-i//2
            def g(p,x=x,y=y,z=z,r=r,hh=hh,ph=ph,m=m):u,w=p[...,0]-x,p[...,2]-z;yy=p[...,1]-y;a=np.arctan2(w,u);d=np.hypot(u,w);k=np.cos(a*m+ph);return np.maximum((d-r*(1-np.clip(yy/hh,-.5,1))**.85*(1+.17*k))*.62,-yy-.075*k-.17*d+.02)
            b.add(g,(x-r*1.5,y-.22,z-r*1.5),(x+r*1.5,y+hh+.01,z+r*1.5),('Fir','Fir2')[i%2],.0165,None,.15)
        for i in range(5):a=i*1.9+seed;y=h*(.26+.13*(i%3));r=.27-.09*(y/h);moss(b,(C(a)*r,y,S(a)*r),.20,1,seed=i)
        return b
    return f
def gnarl(seed,h):   # half size: a giant twisted tree with moss hanging from it
    def f():
        b=Bag();L=grow(seed,h,.14,.105,curl=.62,depth=2,first=.5);bare(b,'Bark',L,.0165,.045,.13,.016);E=sorted(ends(L),key=lambda e:-e[1]);keep=[]
        for e in E:
            if all(np.linalg.norm(e-k)>.21 for k in keep):keep.append(e)
        keep=keep[:7];q=np.random.RandomState(seed)
        for i,e in enumerate(keep):
            r=.17+.07*q.rand();Q=[(*(e+V(C(a)*r*.75,.02*q.randn(),S(a)*r*.75)),r*(.52+.16*q.rand())) for a in np.arange(5)*1.257+q.rand()]+[(*(e+V(0,r*.25,0)),r*.72)];leafy(b,('Leaf','Leaf2')[i%2],Q,.045,.0200,.18,34,.012);[moss(b,e+V(C(a)*r*.95,-r*.25,S(a)*r*.95),.26+.10*q.rand(),1.25,seed=i*7+j) for j,a in enumerate(np.arange(4)*1.57+q.rand())]
        leaves(b,[(.10,0,.09),(.13,h*.2,.08),(.05,h*.36,.13),(.12,h*.52,.04)],s=.06,seed=seed);return b
    return f
def dead(seed,h=.95,sl='Dead',d=3,lean=.16,curl=.72):
    def f():b=Bag();bare(b,sl,grow(seed,h,lean,.068,curl=curl,depth=d),.0125,.024,.16,.017);return b
    return f
def log():   # a hollow fallen trunk with moss
    b=Bag();f=lambda p:np.maximum(cone(p,(-.48,.11,-.05),(.48,.095,.06),.125,.105)+.006*S(np.arctan2(p[...,1]-.1,p[...,2])*8+p[...,0]*3),-cone(p,(-.60,.11,-.05),(-.10,.105,0),.092,.05));cutf=lambda p:np.maximum(np.maximum(f(p),abs(p[...,0]+.02*S(p[...,2]*40))-.46),-9)
    b.add(cutf,(-.55,-.03,-.24),(.55,.27,.24),'Bark',.0115,None,.2);b.add(lambda p:np.maximum(np.maximum(cutf(p)-.012,.145+.03*S(p[...,0]*15)+.02*S(p[...,2]*22)-p[...,1]),.30*S(p[...,0]*4+1)-.24),(-.5,.08,-.24),(.5,.28,.24),'Moss',.0115,None,.2);rod(b,'Bark',[(.18,.15,.04),(.25,.30,.10),(.22,.38,.13)],[.032,.022,.010],.0085)
    for i,(x,y,r) in enumerate(((-.28,.15,.055),(-.17,.10,.042),(-.33,.07,.036),(.05,.12,.040))):b.ball((x,y,.125-.01*i),(r,r*.34,r*.85),'Shelf',(0,1,0),m=12)
    clump(b,(.36,0,.18),.9);return b
def stumpax():
    b=Bag();turn(b,'Bark',(0,0,0),[(-.03,.185),(.04,.140),(.20,.118)],.0090,.010);turn(b,'Cut',(0,.196,0),[(0,.106),(.010,.103)],.0075);b.ball((0,.208,0),(.060,.003,.060),'Bark',m=16);b.ball((0,.2085,0),(.045,.0036,.045),'Cut',m=16);A,B2=V(.03,.215,0),V(.24,.42,.05);cyl(b,'Rail',A,B2,.014,7);b.add(lambda p:np.maximum(np.hypot(p[...,0]-.02,p[...,1]-.252)-.058,abs(p[...,2])-.011),(-.06,.17,-.03),(.10,.32,.03),'Rust',.0062,None,.3);leaves(b,[(-.17,0,.08),(-.12,.10,.11),(-.05,.19,.12),(.02,.215,.06)],s=.05,n=(-.2,.3,1));clump(b,(.17,0,.12),.8);return b
def oldstump():b=Bag();turn(b,'Bark',(0,0,0),[(-.03,.150),(.04,.110),(.13,.098)],.0090,.010);b.ball((0,.128,0),(.088,.010,.088),'Moss',m=14);clump(b,(-.12,0,.08),.8);return b
def fern():
    b=Bag()
    for i in range(9):
        a=i*2.4;d=V(C(a),0,S(a));e=V(-S(a),0,C(a));h=.20-.010*i;L=.13+.016*i;P=smooth([d*.01,d*L*.5+V(0,h,0),d*L*1.25+V(0,h*.85,0),d*L*1.8+V(0,h*.25,0)],7);blade(b,('Vine','Vine2')[i%2],P,.030,d,.2,.6,0)
        for k in range(1,6):
            for s in(-1,1):o=P[k];l=.062*(1-k/8);blade(b,('Vine','Vine2')[i%2],[o,o+e*s*l*.6+d*l*.4+V(0,.004,0),o+e*s*l+d*l*.8-V(0,.012,0)],.013,(0,1,0),.1,.6,0)
    return b
def tuft():b=Bag();deadgrass(b,(0,0,0),1.1,'Dry',8);deadgrass(b,(.09,0,.05),.8,'Grass',6);return b
def pale():   # small pale mushrooms with a faint shine
    b=Bag()
    for x,z,h,r in((0,0,.15,.052),(.075,.03,.10,.038),(-.06,.05,.085,.034),(.01,-.07,.07,.028)):cyl(b,'Shelf',(x*.8,-.01,z*.8),(x,h,z),.010,7);b.ball((x,h,z),(r,r*.72,r),'Pale',(0,1,0),np.pi*.55,12)
    return b
def sawmill():   # .75 wide: an open mill, roof half gone, a rusty blade and logs nobody came back for
    b=Bag();W,D,H=.62,.42,.50;W2=('Wall','Wall2','Plank')
    for x,z,l in((-W,-D,0),(W,-D,.0),(-W,D,.0),(W,D,.05),(0,-D,0),(.02,D,-.02)):rod(b,'Trim',[(x,-.03,z),(x+l,H,z)],[.032,.027],.0082,None,.2)
    slab(b,'Stone',(-W-.05,-.04,-D-.05),(W+.05,.022,D+.05));[board(b,W2[i%3],(-W,.030,-D+.05+i*.093),(W-.02*(i%2),.030,-D+.05+i*.093),.086,.016,(0,1,0)) for i in range(10) if i not in(6,)]
    wall(b,(-W,0,-D),(W,0,-D),H,13,W2,(4,),1,short=(9,));wall(b,(-W,0,D),(-W,0,-D),H,9,W2,(1,),2,short=(2,));wall(b,(W,0,-D),(W,0,D*.3),H,6,W2,(3,),3,short=(4,))
    top=.86;A,B2=(-W-.08,top,0),(W+.10,top-.07,.0);roof(b,A,B2,(-W-.08,H-.03,D+.10),(W+.10,H-.10,D+.10),5,11,('Roof','Roof2','Moss'),{(0,6),(1,6),(1,7),(2,6),(2,7),(2,8),(3,7),(3,8),(3,9),(4,8),(4,9),(4,10),(1,2),(4,1),(4,5)},1,sag=.035);roof(b,B2,A,(W+.10,H-.10,-D-.10),(-W-.08,H-.03,-D-.10),5,11,('Roof','Roof2','Moss'),{(2,3),(3,3),(4,7)},2,sag=.035);[cyl(b,'Trim',(x,top-.03-.07*(x+W)/(2*W)-.03*C(x*2.2),0),(x+.23,top-.03-.07*(x+.23+W)/(2*W)-.03*C((x+.23)*2.2),0),.020,7) for x in np.linspace(-W-.09,W-.12,6)]
    for x in(-W,W):wall(b,(x,0,-D),(x,0,D),0,8,W2,(2,) if x>0 else (6,),7,top=lambda k:H+(top-H-.05)*(1-abs(2*k-1))-(.07 if x>0 else 0)-.01,y0=H-.02)
    # saw bench with its round blade and a half sawn log
    board(b,'Plank',(-.36,.22,.10),(.44,.22,.10),.24,.03,(0,1,0));[cyl(b,'Trim',(x,.02,z),(x,.21,z),.017,6) for x in(-.32,.40) for z in(.01,.19)]
    n=22;R=lambda a:.150+.020*(((a*n/TAU)%1)<.5);b.add(lambda p:(lambda u,v:np.maximum(np.maximum(np.hypot(u,v)-.150-.016*(np.arctan2(v,u)*n/TAU%1),abs(p[...,2]-.10)-.007),.016-np.hypot(u,v)))(p[...,0]-.04,p[...,1]-.255),(-.16,.07,.075),(.24,.45,.125),'Rust',.0066,None,.5);b.ball((.04,.255,.10),(.032,.032,.020),'Iron',m=10)
    rod(b,'Bark',[(.13,.29,.10),(.48,.29,.11)],.055,.0082);b.ball((.12,.29,.10),(.010,.050,.050),'Cut',(-1,0,0),m=12);b.ball((.49,.29,.11),(.010,.050,.050),'Cut',(1,0,0),m=12)
    logs(b,(.90,0,-.05),3,.28,.060,(.12,0,1));rod(b,'Bark',[(.80,.055,.42),(.40,.050,.68)],.055,.0085);b.ball((.385,.050,.69),(.050,.050,.012),'Cut',(-.8,0,.52),m=12)
    board(b,'Roof',(.52,.03,.52),(.62,.05,.62),.10,.014,(0,1,.2));board(b,'Wall2',(.10,.02,.60),(.36,.03,.52),.07,.014,(0,1,0));board(b,'Roof2',(-.06,.02,.62),(.02,.04,.70),.10,.014,(0,1,.1))
    leaves(b,[(-W-.02,0,D+.03),(-W-.05,.22,D+.03),(-W+.03,.40,D+.05),(-W+.12,H+.02,D+.13),(-W+.17,.62,D*.72),(-W+.30,.74,D*.42)],s=.07,step=.045,seed=3,n=(-.2,.35,1));leaves(b,[(-W+.05,H-.02,D+.12),(-W+.25,H-.03,D+.13),(-W+.42,H-.09,D+.13),(-W+.50,.30,D+.10)],s=.06,step=.045,seed=4);leaves(b,[(-W-.03,0,-.1),(-W-.03,.25,-.16),(-W-.03,.44,-.05),(-W-.05,.62,0)],s=.07,step=.045,seed=5,n=(-1,0,0));leaves(b,[(W+.03,0,-.30),(W+.03,.30,-.25),(W+.06,.52,-.30)],s=.065,seed=8,n=(1,0,0))
    [clump(b,(x,0,z),1.1,seed=i) for i,(x,z) in enumerate(((-.70,.30),(-.55,.55),(.72,.34),(.70,-.42)))];deadgrass(b,(-.2,0,.58),.9);deadgrass(b,(.66,0,.60),.9);cyl(b,'Trim',(-.30,H+.12,D*.55),(-.30,.42,D*.55),.004,4);oldlamp(b,(-.30,.385,D*.55),.85);return b
# ================= Quarry island: pale stone, cut and left
def cube(b,c,r,a=0,slot='Stone',seed=0,tilt=0,moss_=False,e=7):   # a cut block with worn edges and chisel lines
    c=V(*c);r=V(*r);q=np.random.RandomState(seed);ca,sa=C(a),S(a);ct,st=C(tilt),S(tilt);k=q.randn(4,3);k=k/np.linalg.norm(k,axis=1,keepdims=True);m=max(r)
    def loc(p):x,y,z=[(p-c)[...,i] for i in range(3)];x,z=x*ca+z*sa,-x*sa+z*ca;return np.stack([x*ct+y*st,-x*st+y*ct,z],-1)
    def f(p):u=loc(p);d=boxy(u,(0,0,0),r,e);[d:=np.maximum(d,u@n-m*(1.18+.25*s)) for n,s in zip(k,q.rand(4)*0+.1)];return d+.0035*np.clip(S(u[...,1]*2*np.pi/.055),.3,1)
    R=np.linalg.norm(r)*1.02;g=max(.0100,min(.022,R*.045));b.add(f,c-R,c+R,slot,g,None,.12)
    if moss_:b.add(lambda p:np.maximum(f(p)-.012,(r[1]*.62+.018*S(p[...,0]*19)+.02*S(p[...,2]*17)-loc(p)[...,1])*.8),c-R*1.05,c+R*1.05,'Moss',g*1.1,None,.14)
def blocks(kind):
    def f():
        b=Bag()
        if kind==0:cube(b,(-.17,.13,0),(.19,.14,.15),.15,seed=1);cube(b,(.22,.12,.05),(.16,.13,.15),-.2,'Stone2',2,moss_=True);cube(b,(-.02,.38,.01),(.17,.12,.14),.35,seed=3,moss_=True);cube(b,(.10,.07,.32),(.10,.08,.09),.8,seed=4)
        if kind==1:cube(b,(0,.16,0),(.24,.17,.17),.3,seed=5,tilt=.10,moss_=True);cube(b,(.31,.08,.14),(.11,.09,.10),1.0,'Stone2',6);cube(b,(-.28,.05,.16),(.08,.06,.07),.5,seed=7)
        if kind==2:[cube(b,(.02*(-1)**i,.10+.185*i,0),(.17-.012*i,.092,.15-.01*i),.25*(-1)**i+.1*i,('Stone','Stone2')[i%2],10+i,.03*(-1)**i,i==4) for i in range(5)];cube(b,(.27,.07,.16),(.11,.08,.09),.7,seed=8,moss_=True)
        leaves(b,[(.12,0,.20),(.08,.14,.20),(-.02,.26,.19)],s=.05,seed=kind);deadgrass(b,(-.22,0,.22),.8);return b
    return f
def spire(seed):   # half size: a tall weathered stone with holes
    def f():
        b=Bag();q=np.random.RandomState(seed);X=np.cumsum(q.randn(7)*.030);Z=np.cumsum(q.randn(7)*.025);Y=np.linspace(0,1.0,7);R=np.array([.27,.21,.17,.15,.17,.14,.06])*(1+.12*q.randn(7));ph=q.rand(5)*6
        def g(p):
            y=p[...,1];x=p[...,0]-np.interp(y,Y,X);z=p[...,2]-np.interp(y,Y,Z);a=np.arctan2(z,x);r=np.interp(y,Y,R);n=np.max([x*np.cos(t)+z*np.sin(t) for t in np.arange(7)*.898+ph[0]],0);d=(n-r-.018*S(y*24+ph[1]+a)-.010*S(y*51+ph[2]))*.7;return np.maximum(np.maximum(d,y-1.0-.03*S(x*20)),-.04-y)
        b.add(g,(-.45,-.04,-.45),(.45,1.08,.45),'Stone',.0180,None,.16);b.add(lambda p:np.maximum(g(p)-.009,(.90+.10*S(p[...,0]*13+ph[3])+.08*S(p[...,2]*17+ph[4])-p[...,1])*.6),(-.35,.6,-.35),(.35,1.1,.35),'Moss',.0170,None,.18);rock(b,(.30,.05,.16),.13,'Stone2',seed+2,'Moss');rock(b,(-.27,.03,.20),.09,'Stone',seed+4);return b
    return f
def rubble(kind):
    def f():
        b=Bag();q=np.random.RandomState(kind+3)
        for i in range(4):a=i*2.4+kind;r=.02+.15*np.sqrt(i/3);s=.115-.02*i;rock(b,(C(a)*r,s*.35,S(a)*r),s,('Stone','Stone2')[i%2],kind*5+i,'Moss' if i==0 else None)
        deadgrass(b,(.18,0,.12),.8);deadgrass(b,(-.17,0,.10),.7,'Grass');return b
    return f
def crane():   # a wooden crane that still holds its last stone
    b=Bag();rod(b,'Trim',[(0,-.05,0),(.02,.55,0),(.05,1.18,0)],[.052,.045,.036],.0100,None,.2);[rod(b,'Trim',[(C(a)*.36,-.03,S(a)*.36),(.02,.48,0)],.026,.0085,None,.2) for a in(.6,2.7,4.7)];rod(b,'Post',[(.02,.62,0),(.46,1.02,.10),(.88,1.36,.20)],[.038,.034,.026],.0095,None,.2);cyl(b,'Rope',(.05,1.17,0),(.86,1.35,.195),.008,5);cyl(b,'Rope',(.05,1.17,0),(-.44,.06,-.20),.008,5);cyl(b,'Rope',(.88,1.33,.20),(.88,.60,.20),.008,5)
    A=np.linspace(0,TAU,15);rod(b,'Iron',[V(.88+C(a)*.055,1.34+S(a)*.055,.20) for a in A],.013,.0070);cube(b,(.88,.40,.20),(.16,.14,.13),.4,seed=21,tilt=.12,moss_=True);[rod(b,'Rope',[(.88,.60,.20),(.88+x,.52,.20+z),(.88+x*1.05,.28,.20+z*1.05)],.008,.0060) for x,z in((.15,.05),(-.15,-.05),(-.05,.14),(.05,-.14))]
    turn(b,'Post',(-.02,.30,.12),[(-.10,.07),(-.09,.045),(.09,.045),(.10,.07)],.0080);leaves(b,[(.05,0,.05),(-.02,.22,.055),(.07,.42,.05),(.0,.62,.05),(.08,.84,.045),(.04,1.0,.045)],s=.065,step=.045,seed=6);leaves(b,[(.10,.70,.05),(.30,.86,.10),(.46,1.0,.14)],s=.055,seed=7);[moss(b,(x,y,z),.26,1.1,('Vine','Vine2'),i) for i,(x,y,z) in enumerate(((.40,.95,.09),(.60,1.12,.13),(.74,1.23,.17)))];clump(b,(.20,0,.18),1);return b
def hut():   # the stone cutter's house: thick walls, half a roof
    b=Bag();W,D=.48,.38;q=np.random.RandomState(4)
    def course(A,B2,H,seed):
        A,B2=V(*A),V(*B2);n=max(3,int(np.linalg.norm(B2-A)/.17));u=(B2-A)/n;a=-np.arctan2(u[2],u[0])
        for j in range(5):
            for i in range(n+(j%2)):
                k=(i+(.5 if j%2==0 else 0))/n;y=.055+j*.108
                if y>H(k):continue
                hw=.092 if j%2==0 or 0<i<n else .052;cc=A+(B2-A)*np.clip(k,.02 if hw>.06 else .04,.98 if hw>.06 else .96)+V(0,y,0);r0=q.rand();obox(b,('Stone','Stone2','Stone3')[int(r0*3)],cc,un(u)*hw,V(0,.050,0),np.cross(un(u),V(0,1,0))*(.055+.008*q.rand()))
    course((-W,0,-D),(W,0,-D),lambda k:.55 if k<.7 else .40,1);course((-W,0,D),(-W,0,-D),lambda k:.55,2);course((W,0,-D),(W,0,D),lambda k:.42 if k<.4 else .24,3);course((-W,0,D),(-.13,0,D),lambda k:.55,4);course((.15,0,D),(W,0,D),lambda k:.40 if k<.6 else .22,5)
    [rod(b,'Trim',[(x,-.02,D+.02),(x,.40,D+.02)],.022,.0075,None,.2) for x in(-.115,.135)];rod(b,'Trim',[(-.17,.41,D+.02),(.19,.39,D+.02)],.026,.0078,None,.2);b.add(lambda p:np.max(abs(p-V(.0,.19,D-.03))-V(.115,.19,.008),-1),(-.13,-.01,D-.06),(.13,.40,D),'Dark',.012,None,.3)
    wall(b,(-.10,0,D+.055),(.07,0,D+.12),.37,4,('Wall','Plank','Wall2'),(2,),3)
    t=.92;roof(b,(-W-.07,t,0),(W-.10,t-.08,0),(-W-.07,.50,D+.09),(W-.10,.46,D+.09),4,8,('Roof','Roof2','Moss'),{(0,5),(1,5),(1,6),(0,7),(1,7),(2,6),(2,7),(3,6),(3,7),(3,5),(2,2)},5);roof(b,(W-.10,t-.08,0),(-W-.07,t,0),(W-.10,.46,-D-.09),(-W-.07,.50,-D-.09),4,8,('Roof','Roof2','Moss'),{(0,0),(1,0),(2,0),(1,1),(2,3)},6);wall(b,(-W,0,-D),(-W,0,D),0,8,('Wall','Wall2'),(5,),3,top=lambda k:.50+(t-.56)*(1-abs(2*k-1)),y0=.48);rod(b,'Trim',[(-W-.07,t-.02,0),(W+.02,t-.12,0)],.024,.0080,None,.2);rod(b,'Trim',[(W-.05,t-.10,0),(W+.02,.36,D-.04)],.016,.0070)
    rock(b,(.46,.05,.52),.11,'Stone',9,'Moss');cube(b,(.64,.07,.30),(.10,.08,.08),.6,seed=31);cube(b,(-.68,.09,.18),(.12,.10,.09),.2,'Stone2',32,moss_=True)
    leaves(b,[(-W-.06,0,D-.05),(-W-.07,.25,D-.12),(-W-.06,.45,.10),(-W-.08,.66,0),(-W-.05,.85,.05)],s=.075,step=.042,seed=3,n=(-1,0,.1));leaves(b,[(-.36,0,D+.07),(-.40,.20,D+.07),(-.30,.38,D+.07),(-.35,.50,D+.13),(-.26,.64,D*.7),(-.14,.76,D*.40)],s=.07,step=.042,seed=5,n=(0,.3,1));leaves(b,[(.40,0,D+.07),(.33,.20,D+.07),(.26,.36,D+.07)],s=.06,seed=6);clump(b,(-.25,0,.50),1.1);clump(b,(.30,0,.47),1);deadgrass(b,(-.62,0,.42),.9);rod(b,'Iron',[(-.17,.38,D+.03),(-.21,.385,D+.13)],.007,.0055);oldlamp(b,(-.21,.31,D+.13),.8);return b
# ================= Farm island: nothing but wheat, gone wild
def ear(b,c,u,L,r,slot):   # one light ear of wheat, with bumps
    c,u=V(*c),un(u);x=un(np.cross(u,V(.2,.1,1)));y=np.cross(u,x);H=[0,.18,.36,.54,.74,1];R=[.25,1,.72,1,.7,0];P=[];N=[];m=5
    for i,(h,k) in enumerate(zip(H,R)):
        for j in range(m):a=(j+.5*(i%2))/m*TAU;e=x*C(a)+y*S(a);P.append(c+u*h*L+e*r*k);N.append(un(e+u*(.35*(h-.4))))
    I=[]
    for i in range(5):
        for j in range(m):p=i*m+j;q=i*m+(j+1)%m;I+=[[p,q,p+m],[q,q+m,p+m]]
    P,N,I=np.array(P),np.array(N),np.array(I);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);t=(f*N[I[:,0]]).sum(1)<0;I[t]=I[t][:,::-1];b.put(P,N,I,slot)
def wheat(seed,n=13,h=.52,wild=0.,sp=.13):
    def f():
        b=Bag();q=np.random.RandomState(seed)
        for i in range(n):
            a=i*2.4;r=sp*np.sqrt(i/n);d=V(C(a),0,S(a));e=un(d+V(*q.randn(3))*V(1,0,1)*.8+V(.7,0,.1)*wild);H=h*(.78+.35*q.rand());k=.05+.10*q.rand()+wild*.28;p0=d*r;p1=p0+V(0,H*.62,0)+e*k*.35;p2=p0+V(0,H*(1-.35*wild),0)+e*k;s='Wheat' if q.rand()>.32 else 'Wheat2';cyl(b,'Stalk',p0-V(0,.02,0),p1,.0062,4);cyl(b,'Stalk',p1,p2,.0052,4);u=un((p2-p1)*.7+e*k*1.4-V(0,.02+.05*wild,0))
            ear(b,p2-u*.005,u,.125,.021,s)
            blade(b,s,[p2+u*.09,p2+u*.13+V(0,.008,0),p2+u*.175],.006,(0,1,0),.1,.6,0)
            if i%2:o=p0+V(0,H*.30,0);blade(b,'Stalk',[o,o+e*.06+V(0,.07,0),o+e*.15+V(0,.02,0)],.013,e,.1,.6,0)
        return b
    return f
def flatwheat():   # wheat that has fallen over
    b=Bag();q=np.random.RandomState(5)
    for i in range(12):
        a=.4+q.randn()*.35;d=V(C(a),0,S(a));p=V((q.rand()-.5)*.3,.012+.02*q.rand(),(q.rand()-.5)*.35);e=p+d*(.28+.10*q.rand())+V(0,.025,0);cyl(b,'Stalk',p,e,.006,4);ear(b,e,d,.11,.020,('Wheat','Wheat2')[i%2])
    return b
def sheaf():   # an old bundle that was never brought in
    b=Bag();q=np.random.RandomState(8);turn(b,'Stalk',(0,0,0),[(-.02,.13),(.12,.085),(.22,.062),(.34,.10),(.40,.12)],.0100,.008,k=17);A=np.linspace(0,TAU,17);rod(b,'Rope',[V(C(a)*.070,.22+.004*S(a*3),S(a)*.070) for a in A],.012,.0070)
    for i in range(20):a=i*2.4;r=.13*np.sqrt(i/20);d=V(C(a),0,S(a));p=d*r+V(0,.38,0);u=un(V(0,1,0)+d*(.3+r*5));ear(b,p,u,.12,.021,('Wheat','Wheat2')[i%2])
    return b
def windmill():   # returns the tower; the sails are a piece of their own, so they can creak in the wind
    b=Bag();W=('Wall','Wall2','Plank');n=12;H=1.12;r0,r1=.36,.215;pt=lambda a,y,k=0:V(C(a)*(r0+(r1-r0)*y/H+k),y,S(a)*(r0+(r1-r0)*y/H+k));q=np.random.RandomState(3)
    turn(b,'Stone',(0,0,0),[(-.04,.44),(.10,.405),(.13,.40)],.0120,.008,k=9);b.add(lambda p:np.maximum(np.hypot(p[...,0],p[...,2])-(r0+(r1-r0)*p[...,1]/H-.030),np.maximum(.05-p[...,1],p[...,1]-H)),(-.36,.02,-.36),(.36,H+.02,.36),'Dark',.018,None,.14)
    for i in range(24):
        a=i/24*TAU
        for y0,y1 in((.10,.46),(.45,.80),(.79,H)):
            if (i,y0) in((3,.45),(4,.45),(9,.79),(15,.10),(16,.10),(20,.79),(8,.45)) or (y0==.10 and abs(np.arctan2(S(a-1.571),C(a-1.571)))<.30):continue
            A,B2=pt(a,y0),pt(a+(q.rand()-.5)*.03,y1-.012*q.rand());w=2*np.pi*(r0+(r1-r0)*y1/H)/24;board(b,W[int(q.rand()*3)],A,B2,w*1.05+.012,.016,(C(a),0,S(a)))
    for y in(.455,.795):rod(b,'Trim',[pt(a,y,.012) for a in np.linspace(0,TAU,25)],.013,.0085,None,.2)
    c=V(0,H,0);f=lambda p:np.maximum((np.hypot(p[...,0],p[...,2])-.275*(1-np.clip((p[...,1]-H)/.30,0,1))**.75)*.7,H-p[...,1]);b.add(f,(-.30,H-.01,-.30),(.30,H+.31,.30),'Roof',.0120,None,.2);b.add(lambda p:np.maximum(f(p)-.010,(H+.03+.05*S(p[...,0]*13+1)+.05*S(p[...,2]*15)-p[...,1])*.7),(-.3,H,-.3),(.3,H+.33,.3),'Roof2',.0125,None,.2);b.add(lambda p:np.maximum(ell(p,(.10,H+.17,.10),(.085,.07,.085)),-9),(0,H+.05,0),(.2,H+.26,.2),'Dark',.0085,None,.3);[board(b,'Trim',(.03+.05*i,H+.10,.19-.05*i),(.03+.04*i,H+.25,.11-.05*i),.016,.012,(1,0,1)) for i in range(3)]
    door(b,(0,.10,r0-.045),.19,.31,(0,0,1),'Plank','Trim',False);board(b,'Wall2',(-.13,.20,r0+.035),(.13,.33,r0+.035),.045,.014);board(b,'Plank',(-.12,.35,r0+.03),(.13,.22,r0+.045),.045,.014);[board(b,'Stone',(-.13,.02+.045*k,r0+.12-.05*k),(.13,.02+.045*k,r0+.12-.05*k),.08,.045,(0,1,0)) for k in(0,1)]
    P=pt(1.571,.64,.014);obox(b,'Dark',P,V(.055,0,0),V(0,.07,0),V(0,0,.006));[board(b,'Trim',P+V(x0,y0,.010),P+V(x1,y1,.010),.018,.014) for x0,y0,x1,y1 in((-.06,-.08,-.06,.08),(.06,-.08,.06,.08),(-.07,.08,.07,.08),(-.07,-.08,.07,-.08),(0,-.07,.0,.02))]
    rod(b,'Trim',[(0,H-.06,.10),(0,H-.05,.40)],.034,.0085,None,.2)
    leaves(b,[(-.30,0,.30),(-.26,.25,.27),(-.22,.44,.24),(-.25,.62,.18),(-.15,.80,.23),(-.18,.98,.17)],s=.075,step=.042,seed=3,n=(-.6,.1,.8));leaves(b,[(.32,0,.24),(.27,.24,.24),(.29,.42,.14),(.22,.58,.20)],s=.07,step=.045,seed=5,n=(.8,.1,.6));leaves(b,[(-.38,0,-.05),(-.33,.25,-.04),(-.32,.5,.03),(-.27,.75,-.06)],s=.07,step=.045,seed=9,n=(-1,.1,0));clump(b,(-.36,0,.34),1.1);clump(b,(.42,0,.20),1.1);oldlamp(b,(.165,.42,r0+.02),.75);return b
def sails():   # torn sails, around 0, facing +z
    b=Bag();b.ball((0,0,.02),(.055,.055,.05),'Trim',m=14)
    for i in range(4):
        a=i*np.pi/2+.35;d=V(C(a),S(a),0);e=V(-S(a),C(a),0);L=.80 if i!=2 else .42;cyl(b,'Trim',d*.02,d*L,.018,7,.012)
        if i==2:board(b,'Trim',d*L*.98,d*L*1.12+e*.02,.014,.010);
        for k in range(8):
            u=.17+.085*k
            if u>L-.03:break
            cyl(b,'Rail',d*u+V(0,0,.004),d*u+e*(.155 if (i*3+k)%7 else .08)+V(0,0,.004),.007,5)
        if i!=2:cyl(b,'Rail',d*.17+e*.15+V(0,0,.004),d*(L-.06)+e*.15+V(0,0,.004),.007,5)
        for k,(u0,u1,w) in enumerate({0:((.18,.40,.13),(.44,.56,.09)),1:((.30,.62,.13),),2:((.17,.28,.10),),3:((.18,.30,.12),(.52,.74,.12))}[i]):
            R=lambda p,u0=u0,u1=u1,w=w,d=d,e=e,k=k:(lambda x,y:np.maximum(np.maximum(np.maximum(u0-x,x-u1-.025*S(y*70+k)),np.maximum(.012-y,y-w-.018*S(x*60))),abs(p[...,2]+.012-.012*S(x*22))-.006)*.8)(p@d,p@e);M=[d*u+e*v for u in(u0,u1) for v in(0,w)];b.add(R,np.min(M,0)-.05,np.max(M,0)+.05,'Cloth',.0080,None,.22)
    return b
def barn():   # a leaning barn with a hole in its roof
    b=Bag();W,D,H=.40,.50,.40;W2=('Barn','Barn2','Barn','Plank');t=.84
    slab(b,'Stone',(-W-.02,-.04,-D-.02),(W+.02,.03,D+.02));slab(b,'Dark',(-W+.03,.02,-D+.03),(W-.03,.30,D-.05))
    tp=lambda k:H+(t-H-.05)*min(1,1.7*(1-abs(2*k-1))) if abs(2*k-1)>.42 else t-.05-.10*abs(2*k-1)
    wall(b,(-W,0,D),(W,0,D),0,13,W2,(5,6,7),4,top=tp,short=());[wall(b,(-W+2*W*5/13,0,D),(-W+2*W*8/13,0,D),0,3,W2,(1,),5,top=lambda k:t-.08,y0=.42)];wall(b,(W,0,-D),(-W,0,-D),0,13,W2,(3,),6,top=tp);wall(b,(-W,0,-D),(-W,0,D),H,14,W2,(9,10),7,short=(8,));wall(b,(W,0,D),(W,0,-D),H,14,W2,(4,),8,short=(3,5))
    ky=.66;kx=.27
    for s,ms in((-1,{(0,7),(1,6),(1,7),(0,6),(0,8)}),(1,{(0,3),(0,4),(1,4),(1,1)})):
        a=[(0,t,-D-.06),(0,t-.02,D+.08),(s*kx,ky+.03,-D-.06),(s*kx,ky+.01,D+.08),(s*(W+.07),H-.03,-D-.06),(s*(W+.07),H-.05,D+.08)]
        roof(b,a[0],a[1],a[2],a[3],2,10,('Roof','Roof2','Moss'),ms,10+s,sag=.03);roof(b,a[2],a[3],a[4],a[5],3,10,('Roof','Roof2','Moss'),{(0,6),(0,7),(1,7),(2,2)} if s<0 else {(1,3),(2,3),(2,8)},12+s,sag=.03)
    for s,l,o in((-1,.0,.0),(1,.16,.03)):   # one door shut, one hanging from its hinge
        c=V(s*.13+.03*o,.0,D+.03+o);u=V(C(l*2.6)*s,0,S(l*2.6)*1.0);A=V(s*.245,.02 if s<0 else -.01,D+.025);[board(b,W2[i%3],A-u*(.03+.055*i)*1+V(0,0,.0),A-u*(.03+.055*i)+V(s*l*.2,.40,0),.052,.014,(S(l*2.6)*s,0,C(l*2.6))) for i in range(4)];board(b,'Rail',A-u*.01+V(0,.05,.016),A-u*.22+V(s*l*.2,.36,.016+.0),.035,.012)
    board(b,'Rail',(-.27,.425,D+.02),(.27,.425,D+.02),.045,.02);obox(b,'Dark',(0,.62,D+.012),V(.055,0,0),V(0,.06,0),V(0,0,.006));[board(b,'Rail',(x,.55,D+.022),(x,.69,D+.022),.018,.012) for x in(-.06,.06)];leaves(b,[(-W-.02,0,D+.03),(-W+.05,.22,D+.03),(-W,.40,D+.05),(-W+.08,.55,D+.05),(-.18,.70,D+.05)],s=.07,step=.042,seed=2);leaves(b,[(W+.03,0,.20),(W+.03,.22,.12),(W+.10,.38,.18),(W-.02,.52,.12),(.24,.68,.18)],s=.075,step=.042,seed=4,n=(1,.4,0));leaves(b,[(-W-.03,0,-.2),(-W-.03,.25,-.1),(-W-.09,.38,-.15),(-W+.05,.52,-.2)],s=.07,seed=6,n=(-1,.3,0));clump(b,(W+.05,0,D+.05),1.1);clump(b,(-W-.08,0,.25),1.1);board(b,'Barn2',(.42,.02,.60),(.62,.03,.42),.055,.014,(0,1,0));return b
# ================= Crystal island
def gem(b,A,B,r,slot='Crys',n=6,seed=0,tip=.22,cutoff=0):   # one crystal with flat sides from A to B
    A,B=V(*A),V(*B);q=np.random.RandomState(seed);d=B-A;L=np.linalg.norm(d);d/=L;u=un(np.cross(d,V(.3,.2,1)));w=np.cross(d,u);a=np.arange(n)/n*TAU+q.rand();R=r*(.82+.3*q.rand(n));E=[u*np.cos(t)*x+w*np.sin(t)*x for t,x in zip(a,R)];tt=B+(u*q.randn()+w*q.randn())*r*.22;P,N,I=[],[],[]
    lo=[A+e*.78 for e in E];hi=[A+d*(L*(1-tip)-r*.35*q.rand()*(1 if not cutoff else 2.2))+e for e in E]
    def tri(*T):f=np.cross(T[1]-T[0],T[2]-T[0]);f=f/(np.linalg.norm(f)+1e-9);c=sum(T)/3-(A+B)/2;c=c-d*(c@d)*.98;s=f@(c if np.linalg.norm(c)>1e-4 else d);T=T if s>0 else T[::-1];f=f if s>0 else -f;k=len(P);P.extend(T);N.extend([f]*3);I.append([k,k+1,k+2])
    m=sum(hi)/n
    for i in range(n):j=(i+1)%n;tri(lo[i],lo[j],hi[i]);tri(lo[j],hi[j],hi[i]);tri(hi[i],hi[j],tt if not cutoff else m)
    b.put(np.array(P),np.array(N),np.array(I),slot)
def cluster(kind):
    def f():
        b=Bag();q=np.random.RandomState(kind+40);n=7;Z=('Crys','Crys2','Crys3');lean=V(.12*(kind-1),0,.05)
        for i in range(n):a=i*2.4+kind;r=.15*np.sqrt(i/n);d=V(C(a),0,S(a));h=(.62-.062*i)*(1+.25*q.rand()-.1);gem(b,d*r-V(0,.05,0),d*r+(d*(.18+r*1.4)+lean+V(0,1,0))*h,.075-.006*i,Z[(i+kind)%3],6,kind*9+i,cutoff=(i==3))
        rock(b,(.17,.01,.12),.085,'Rock',kind+3);rock(b,(-.16,.01,.08),.070,'Rock',kind+6)
        [gem(b,(C(a)*.27,-.02,S(a)*.27),(C(a)*.33,.09+.05*q.rand(),S(a)*.33),.022,Z[int(q.rand()*3)],5,i) for i,a in enumerate((.3,2.2,4.1,5.2))];return b
    return f
def heart():   # half size: the great crystals in the middle, breaking out of the rock
    b=Bag();q=np.random.RandomState(5);Z=('Crys','Crys2','Crys3')
    [rock(b,(C(a)*r,.03,S(a)*r),s,('Rock','Rock2')[i%2],i+4) for i,(a,r,s) in enumerate(((.3,.42,.21),(1.4,.40,.17),(2.4,.44,.22),(3.5,.42,.19),(4.5,.44,.22),(5.5,.42,.18),(1.95,.56,.10),(.85,.57,.11)))]
    for i,(x,z,tx,ty,tz,r) in enumerate(((0,-.03,.10,1.42,-.06,.150),(-.17,.05,-.50,1.05,.05,.115),(.19,.02,.60,.90,.10,.110),(.04,.18,.14,.72,.46,.095),(-.08,-.20,-.22,.95,-.50,.100),(.18,-.20,.46,.72,-.52,.085),(-.24,-.12,-.62,.55,-.30,.075),(-.13,.24,-.30,.50,.52,.070),(.28,.14,.62,.38,.38,.060))):gem(b,(x,-.05,z),(tx,ty,tz),r,Z[i%3],6,i,cutoff=(i in(2,)))
    gem(b,(.42,.06,.62),(.74,.11,.50),.070,'Crys2',6,31);[gem(b,(C(a)*.60,-.02,S(a)*.60),(C(a)*.68,.12+.10*q.rand(),S(a)*.68),.028,Z[i%3],5,i+50) for i,a in enumerate(np.arange(9)*.70)];return b
def stonetree(seed,h=.95):   # a tree turned to stone, with crystals growing out of it
    def f():
        b=Bag();L=grow(seed,h,.16,.075,curl=.75,depth=2);bare(b,'Petri',L,.0125,.026,.16,.018);q=np.random.RandomState(seed);Z=('Crys','Crys2','Crys3')
        for i in range(9):x=L[int(q.rand()*len(L)*.75)];p=(x[0]+x[1])/2;d=un(un(q.randn(3))*V(1,.5,1)+V(0,.55,0));gem(b,p,p+d*(.10+.09*q.rand()+x[2]),.020+.010*q.rand(),Z[i%3],5,i)
        [gem(b,(C(a)*.13,-.02,S(a)*.13),(C(a)*.21,.13+.06*q.rand(),S(a)*.21),.030,Z[i%3],5,i+20) for i,a in enumerate((.6,2.4,4.6))];return b
    return f
def slate(kind):
    def f():
        b=Bag();q=np.random.RandomState(kind+60)
        for i in range(4):a=i*1.7+kind;r=.13*np.sqrt(i/3);h=.30-.05*i;t=(q.rand(2)-.5)*.5;cube(b,(C(a)*r,h*.32,S(a)*r),(.10-.01*i,h*.62,.035+.02*q.rand()),a,('Rock','Rock2')[i%2],kind*4+i,.30*(q.rand()-.5),e=5)
        gem(b,(.16,-.02,.14),(.21,.14,.18),.026,'Crys2',5,kind);deadgrass(b,(-.18,0,.12),.8);return b
    return f
def cutter():   # the crystal cutter's hut; crystals have come up through its floor
    b=Bag();W,D,H=.44,.36,.42;W2=('Wall','Wall2','Plank');t=.82
    slab(b,'Stone',(-W-.04,-.04,-D-.04),(W+.04,.035,D+.04));[rod(b,'Trim',[(x,-.02,z),(x+.0,H+.02,z)],.030,.0080,None,.2) for x in(-W,W) for z in(-D,D)]
    wall(b,(-W,0,-D),(W,0,-D),H,10,W2,(6,7),1,short=(5,8));wall(b,(-W,0,D),(-W,0,-D),H,8,W2,(5,),2);wall(b,(W,0,-D),(W,0,D),H,8,W2,(2,),3,short=(1,3));wall(b,(-W,0,D),(-.12,0,D),H,4,W2,(),4);wall(b,(.14,0,D),(W,0,D),H,4,W2,(2,),5,short=(1,))
    b.add(lambda p:np.max(abs(p-V(0,.17,D-.05))-V(.12,.16,.01),-1),(-.14,0,D-.08),(.14,.36,D-.02),'Dark',.012,None,.3);[board(b,'Trim',(x,0,D+.012),(x,.36,D+.012),.035,.03) for x in(-.125,.145)];board(b,'Trim',(-.16,.375,D+.012),(.18,.36,D+.012),.04,.034);board(b,'Plank',(-.10,.01,D+.10),(-.12,.33,D+.03),.20,.016,(0,.2,1))
    roof(b,(-W-.07,t,0),(W+.07,t-.05,0),(-W-.07,H-.02,D+.10),(W+.07,H-.07,D+.10),4,9,('Roof','Roof2','Roof3'),{(0,5),(0,6),(1,5),(1,6),(1,7),(2,5),(2,6),(2,7),(3,6),(3,1),(0,2)},4,sag=.03);roof(b,(W+.07,t-.05,0),(-W-.07,t,0),(W+.07,H-.07,-D-.10),(-W-.07,H-.02,-D-.10),4,9,('Roof','Roof2','Roof3'),{(0,2),(0,3),(1,2),(1,3),(2,2),(2,3),(3,3)},5,sag=.03)
    for x in(-W,W):wall(b,(x,0,-D),(x,0,D),0,7,W2,(1,) if x>0 else (4,),7,top=lambda k:H+(t-H-.06)*(1-abs(2*k-1))-(.06 if x>0 else .01),y0=H-.02)
    Z=('Crys','Crys2','Crys3');[gem(b,A,B,r,Z[i%3],6,i+3) for i,(A,B,r) in enumerate((((.14,0,-.02),(.30,1.20,.10),.095),((.24,.0,.08),(.62,.88,.30),.070),((.10,0,-.10),(-.02,.98,-.24),.065),((.26,0,-.12),(.50,.95,-.36),.060),((.36,0,.40),(.50,.30,.56),.050),((.46,0,.44),(.66,.19,.54),.036),((.56,0,-.30),(.76,.34,-.42),.046)))]
    [gem(b,(-.62+.09*i,.01,.34+.05*i),(-.60+.12*i,.10,.42+.04*i),.030,Z[i%3],5,i+70) for i in range(3)];crate2(b,(-.66,0,.12),.11,None,.3);[gem(b,(-.70+.05*i,.08,.10+.04*(i%2)),(-.71+.06*i,.22,.11+.03*i),.028,Z[i],5,i+80) for i in range(3)]
    leaves(b,[(-W-.03,0,D+.02),(-W+.03,.22,D+.03),(-W,.38,D+.06),(-W+.08,.45,D+.12),(-W+.14,.60,D*.6)],s=.07,step=.044,seed=2,n=(0,.3,1));leaves(b,[(-W-.03,0,-.1),(-W-.03,.24,-.02),(-W-.05,.44,-.08),(-W-.08,.64,0)],s=.07,step=.044,seed=4,n=(-1,.1,0));clump(b,(-.30,0,.46),1);rod(b,'Iron',[(-.18,.40,D+.02),(-.24,.40,D+.13)],.007,.0055);oldlamp(b,(-.24,.33,D+.13),.8);return b
# ================= Iron island
def mount():   # half size: a red mountain with a mine that was boarded up
    b=Bag();q=np.random.RandomState(12);T=[(0,-.12,1.02,.60),(.40,-.10,.68,.42),(-.42,-.06,.60,.42),(.12,-.42,.62,.40),(-.22,.14,.42,.34),(.30,.20,.36,.30)];A=[(q.rand(8)*.5+np.arange(8)*.785,q.rand(8)) for _ in T];m=(0,.0,.42)
    def g(p):
        o=9.
        for (x,z,H,r),(a,K) in zip(T,A):u,w=p[...,0]-x,p[...,2]-z;yy=np.clip(p[...,1]/H,0,1.6);st=np.floor(yy*5+.35*S(u*7+w*5))/5;s=np.max([u*np.cos(t)+w*np.sin(t)-r*(.74+.26*k) for t,k in zip(a,K)],0);o=np.minimum(o,(s+r*(.62*yy+.38*st)*.96)*.62)
        o=su(o,boxy(p,(0,.17,.34),(.27,.26,.16),5),.06);tun=np.maximum(np.where(p[...,1]>.21,np.hypot(p[...,0],p[...,1]-.21),abs(p[...,0]))-.135,.10-p[...,2]);return np.maximum(np.maximum(o,-tun),-.04-p[...,1])
    b.add(g,(-.95,-.05,-.95),(.95,1.06,.70),'Rock',.0220,None,.17);b.add(lambda p:np.maximum(g(p)-.010,(np.minimum(abs(S(p[...,0]*4.2+p[...,1]*6.5+.8*S(p[...,1]*9+p[...,2]*5)+.6)),abs(S(p[...,1]*5.5-p[...,0]*5.0+.7*S(p[...,0]*8)+2.1)))-.11-.05*S(p[...,0]*17+p[...,1]*11))*.09),(-.95,.08,-.95),(.95,1.06,.70),'Ore',.0190,None,.22)
    slab(b,'Dark',(-.15,-.02,.10),(.15,.36,.13));[rod(b,'Trim',[(x,-.03,z),(x*.94,.33,z)],.024,.0085,None,.2) for x in(-.135,.135) for z in(.53,.36)];[rod(b,'Trim',[(-.18,.345,z),(.18,.335,z)],.027,.0088,None,.2) for z in(.53,.36)];board(b,'Wall2',(-.17,.14,.565),(.16,.24,.565),.050,.016);board(b,'Plank',(-.16,.27,.570),(.17,.12,.575),.050,.016);board(b,'Wall',(-.15,.05,.56),(.05,.075,.57),.045,.016);leaves(b,[(-.17,0,.58),(-.19,.18,.57),(-.16,.35,.56),(-.02,.38,.56),(.10,.37,.565),(.12,.24,.59)],s=.050,step=.036,seed=3);[moss(b,(x,.35,.57),.13,.8,('Vine','Vine2'),i) for i,x in enumerate((-.09,.03,.14))];rod(b,'Iron',[(.17,.33,.55),(.21,.33,.60)],.006,.0055);oldlamp(b,(.215,.285,.605),.55);rock(b,(.42,.03,.60),.12,'Rock',3);rock(b,(-.40,.03,.55),.10,'Rock2',6);rock(b,(-.55,.02,.42),.07,'Ore',7);return b
def ore(kind):
    def f():
        b=Bag();q=np.random.RandomState(kind+90)
        for i in range(3):a=i*2.3+kind;r=.13*(i>0);s=.20-.05*i;c=V(C(a)*r*1.4,s*.35,S(a)*r*1.4);rock(b,c,s,('Rock','Rock2')[i%2],kind*3+i);[b.ball(c+d*s*.80,(s*.24,s*.20,s*.24),('Ore','Ore2')[j%2],d,m=7) for j,d in enumerate(un(q.randn(3)*V(1,.6,1)+V(0,.45,0)) for _ in range(5))]
        [cyl(b,'Ore',(C(a)*.12,.02,S(a)*.12),(C(a)*.22,.20+.12*q.rand(),S(a)*.22),.030,4,.004) for a in(1.2+kind,3.6+kind)];return b
    return f
def spikes(kind):   # jagged iron rock
    def f():
        b=Bag();q=np.random.RandomState(kind+70)
        for i in range(5):a=i*2.4+kind;r=.13*np.sqrt(i/4);d=V(C(a),0,S(a));h=.55-.07*i;gem(b,d*r-V(0,.05,0),d*r+(d*.35+V(.15,1,0))*h,.085-.009*i,('Rock','Rock2','Ore')[i%3],5,kind*7+i,.5)
        rock(b,(.2,.01,.1),.07,'Rock2',kind+4);deadgrass(b,(-.19,0,.10),.8);return b
    return f
def smelter():   # a cold furnace with a broken chimney
    b=Bag();n=0;q=np.random.RandomState(6);R=lambda y:.40-.13*np.clip(y/.62,0,1)
    b.add(lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-R(p[...,1])+.025,abs(p[...,1]-.30)-.33),-np.maximum(np.maximum(np.hypot(p[...,0],p[...,1]-.13)-.125,-p[...,2]),-9)),(-.44,-.04,-.44),(.44,.66,.44),'Dark',.0150,None,.16)
    for j in range(7):
        y=.045+.088*j;r=R(y);m=14-j//2
        for i in range(m):
            a=(i+.5*(j%2))/m*TAU
            if abs(np.arctan2(S(a-1.571),C(a-1.571)))<.40-.05*max(0,j-1) and j<3:continue
            if (j,i) in((4,2),(5,2),(5,1),(3,9),(6,3)):continue
            e=V(C(a),0,S(a));obox(b,('Brick','Brick2','Stone')[int(q.rand()*2.4)],e*(r-.005)+V(0,y,0),V(-S(a),0,C(a))*np.pi*r/m*.95,V(0,.041,0)-e*.007,e*(.040+.008*q.rand()))
    for j in range(8):
        y=.67+.075*j;m=8
        for i in range(m):
            a=(i+.5*(j%2))/m*TAU
            if y>1.16-.30*(.5+.5*np.cos(a-.6))-.05*q.rand():continue
            e=V(C(a),0,S(a));obox(b,('Brick','Brick2')[int(q.rand()*2)],e*.155+V(-.05,y,-.06),V(-S(a),0,C(a))*.060,V(0,.035,0),e*.030)
    b.add(lambda p:np.maximum(np.hypot(p[...,0]+.05,p[...,2]+.06)-.135,abs(p[...,1]-.75)-.12),(-.22,.60,-.22),(.12,.90,.12),'Dark',.0130,None,.2);[rod(b,'Rust',[V(C(a)*(R(y)+.045),y,S(a)*(R(y)+.045)) for a in np.linspace(0,TAU,27)],.015,.0085,None,.2) for y in(.31,.575)]
    A=np.linspace(0,np.pi,9);rod(b,'Stone',[V(C(a)*.155,.13+S(a)*.155,.40-.03*S(a)) for a in A],.032,.0085,None,.2);b.ball((0,.03,.33),(.10,.045,.08),'Ash',(0,1,0),m=12);b.ball((.02,.055,.34),(.022,.015,.02),'Glow',(0,1,0),m=8)
    [obox(b,('Brick','Brick2')[i%2],V(*c),V(C(a),0,S(a))*.055,V(0,.034,0),V(-S(a),0,C(a))*.032) for i,(c,a) in enumerate((((.46,.03,.32),.4),((.55,.03,.18),1.2),((.36,.03,.48),2.2),((.44,.095,.27),.9),((-.42,.03,.42),.2)))];obox(b,'Iron',(.18,.03,.60),(.085,0,.03),(0,.025,0),(-.012,0,.035));obox(b,'Rust',(.24,.075,.60),(.07,0,-.045),(0,.022,0),(.02,0,.030));obox(b,'Iron',(.32,.028,.68),(.02,0,.085),(0,.025,0),(.035,0,-.01))
    leaves(b,[(-.38,0,.20),(-.36,.20,.17),(-.30,.38,.20),(-.30,.55,.10),(-.22,.68,.05),(-.21,.86,.02)],s=.070,step=.042,seed=4,n=(-.8,.1,.5));leaves(b,[(.36,0,-.20),(.36,.25,-.12),(.30,.45,-.05),(.27,.60,0)],s=.07,step=.045,seed=6,n=(1,.1,0));clump(b,(-.46,0,.10),1.1);deadgrass(b,(-.25,0,.48),.9);return b
def rail(kind):   # one unit of old track along z; no carts
    def f():
        b=Bag();q=np.random.RandomState(kind)
        for i in range(5):
            if (kind,i) in((1,2),(2,3),(2,4)):continue
            z=-.40+.2*i;board(b,('Rail','Rail2')[i%2],(-.21+.03*q.rand(),.012,z+.05*(q.rand()-.5)),(.21,.012+.02*q.rand(),z+.07*(q.rand()-.5)),.075,.034,(0,1,0))
        for s in(-1,1):
            P={0:[(s*.13,.05,-.52),(s*.13,.05,.52)],1:[(s*.13,.05,-.52),(s*.13,.055,-.05),(s*.13+(.10 if s>0 else 0),.055 if s<0 else .16,.42)],2:[(s*.13,.05,-.52),(s*.13+.02,.05,-.05 if s>0 else .20)]}[kind];Q=smooth(P,8) if len(P)>2 else P;[board(b,'Rust',x,y+(y-x)*.02,.026,.040,(0,1,0)) for x,y in zip([V(*p) for p in Q[:-1]],[V(*p) for p in Q[1:]])]
        deadgrass(b,(.06,0,.1*kind),.7);return b
    return f
