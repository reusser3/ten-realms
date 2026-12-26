"""The five buildings of the Viking realm"""
from build import *
from build_mushroom import awning
N=dict(Wall='#8a5e3a',Wood='#7a5234',Trim='#4f3524',Plank='#b0804e',Drake='#9a4630',Roof='#6f8a4a',Roof2='#5f7a3e',Shingle='#8a4a34',Shingle2='#743c2a',Stone='#a7a9a6',Stone2='#8c908e',Iron='#6a727c',Gold='#e0ab3a',Brass='#e0ab3a',Glow='#ffd873',Sand='#cdbb94',Rope='#d9c08a',Cloth='#b8352c',Cloth2='#f3ead6',Emblem='#f3ead6',Red='#b8352c',Blue='#3f6d94',White='#fffaf0',Straw='#dcb95e',Bark='#5f4430',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f1efec',Fur='#cfc0a4',Fish='#8fa9b8',Bone='#f3ead2',Snow='#f7fcff',Ice='#8fe0f5',Fruit='#c8372f',Leaf='#7fae5a',Dark='#1a1614')
def shield(b,c,n=(0,0,1),r=.060,sl='Red',s2='Cloth2'):
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);x/=np.linalg.norm(x);y=np.cross(n,x);b.ball(c,(r,r,r*.20),sl,n,m=18);[bar2(b,s2,c+n*r*.17,x*C(a)+y*S(a),n,r*.88,r*.13,r*.08) for a in(.785,-.785)];b.ball(c+n*r*.20,(r*.30,r*.30,r*.22),'Iron',n,m=10);A=np.linspace(0,2*np.pi,17);[cyl(b,'Trim',c+(x*C(p)+y*S(p))*r,c+(x*C(q)+y*S(q))*r,r*.12,5) for p,q in zip(A[:-1],A[1:])]
def bar2(b,sl,c,d,n,L,w,t):   # a flat bar along d, facing n
    e=np.cross(n,d);panel3(b,sl,c,d*L,e*w,n*t)
def panel3(b,slot,c,X,Y,Z):   # a box from its middle and three half sides
    P,N,I=[],[],[];ax=[X,Y,Z]
    for i in range(3):
        for s in(-1,1):
            j,k=(i+1)%3,(i+2)%3;m=len(P);n=ax[i]*s;P+=[c+n+ax[j]*a+ax[k]*d for a,d in((-1,-1),(1,-1),(1,1),(-1,1))];N+=[n/np.linalg.norm(n)]*4;t=[[m,m+1,m+2],[m,m+2,m+3]];f=np.cross(P[m+1]-P[m],P[m+2]-P[m]);I+=t if f@n>0 else [q[::-1] for q in t]
    b.put(np.array(P),np.array(N),np.array(I),slot)
def ridge(b,c,w,d,h,sag=.10,roof='Roof',r2='Roof2',over=.05,n=8,th=.028,rows=4):   # a long roof whose top bends up toward both ends, with rows of shingles
    c=V(*c);Z=np.linspace(-d-over,d+over,n+1);top=lambda z:h+sag*(z/(d+over))**2;low=lambda z:-.02+sag*.35*(z/(d+over))**2;out=lambda z:w+over-.045*(z/(d+over))**2
    for s in(-1,1):
        G=lambda z,t:c+V(s*out(z)*t,top(z)*(1-t)**1.15+low(z)*t if t<1 else low(z),z)
        for j in range(rows):
            t0,t1=j/rows,(j+1)/rows
            for i in range(n):
                z0,z1=Z[i],Z[i+1];A,B2,C2,D2=G(z0,t0),G(z1,t0),G(z0,t1),G(z1,t1);u=np.cross(B2-A,C2-A);u/=np.linalg.norm(u);u=u if u[1]>0 else -u;lift_=u*(th*.35);sl=(roof,r2)[(i*3+j*2)%4==0]
                Q=[A,B2,D2+lift_,C2+lift_];lo=[q-u*th for q in(A,B2,D2,C2)];P,N,I=[],[],[]
                def quad(a,b_,c_,d_,nn):
                    m=len(P);P.extend([a,b_,c_,d_]);N.extend([nn]*4);f=np.cross(b_-a,c_-a);o=[[m,m+1,m+2],[m,m+2,m+3]];I.extend(o if f@nn>0 else [q[::-1] for q in o])
                quad(*Q,u);quad(*lo,-u);dn=(C2-A)/np.linalg.norm(C2-A);quad(Q[3],Q[2],lo[2],lo[3],dn)
                if i==0:quad(Q[0],Q[3],lo[3],lo[0],V(0,0,-1.))
                if i==n-1:quad(Q[1],Q[2],lo[2],lo[1],V(0,0,1.))
                b.put(np.array(P),np.array(N),np.array(I),sl)
    R=[c+V(0,top(z)+.012,z) for z in Z];[cyl(b,'Trim',p,q,.022,7) for p,q in zip(R[:-1],R[1:])];return lambda z:c+V(0,top(z),z)
def tri(b,c,w,h,t=.012,sl='Wall'):   # a wooden gable end
    c=V(*c);n=9
    for i in range(n):
        x0,x1=-w+2*w*i/n,-w+2*w*(i+1)/n;y=h*(1-max(abs(x0),abs(x1))/w) if i!=n//2 else h*(1-abs(x0)/w);slab(b,(sl,'Plank')[i%2==0] if 0 else sl,c+V(x0+.002,-.01,-t),c+V(x1-.002,max(.01,y),t+.003*(i%2)))
def drake(b,o,s=1,a=0,sl='Drake'):   # a carved dragon head that looks along the ridge. It is made looking to +z
    def f(q):
        P=smooth([(0,-.05,-.08),(0,.03,-.01),(0,.09,.045),(0,.135,.075)],9);rod(q,sl,P,list(np.linspace(.044,.034,9)),.0066);k=V(0,.160,.100);q.add(lambda p:sm(.018,ell(p,k,(.044,.040,.056)),boxy(p,k+V(0,-.004,.065),(.026,.020,.045),3)),k-V(.06,.06,.07),k+V(.06,.06,.13),sl,.0064,None,.3);rod(q,sl,[k+V(0,-.030,.01),k+V(0,-.045,.085)],[.022,.013],.0058)
        for e in(-1,1):q.ball(k+V(e*.036,.014,.028),(.013,)*3,'Glow',m=9);q.ball(k+V(e*.044,.014,.036),(.006,)*3,'Dark',m=6);rod(q,'Bone',[k+V(e*.024,.032,-.02),k+V(e*.040,.075,-.05),k+V(e*.030,.105,-.045)],[.012,.009,.003],.0052);fin(q,'White',k+V(e*.016,-.018,.092),k+V(e*.016,-.044,.094),.007,.006,(0,0,1),.6,g=.0046)
        [fin(q,'Gold',V(*P[i])-V(0,0,.02),V(*P[i])+V(0,.05,-.065),.022,.007,(1,0,0),.6,g=.0056) for i in(3,5,7)];q.L=[(v*s,*r) for v,*r in q.L]
    q=Bag();spun(q,f,a);join(b,q,V(*o))
def lhouse(b,x,z,w,d,h,rh,sag=.08,roof='Roof',r2='Roof2',heads=True,s=1,dr=True,wall='Wall',y=0,over=.05):   # a long house with its door at the front
    slab(b,'Stone2',(x-w-.012,y-.01,z-d-.012),(x+w+.012,y+.035,z+d+.012)) if y==0 else None;n=max(4,int(w*2/.055))
    for zz in(-1,1):[cyl(b,(wall,'Plank')[i%3==1],(x-w+w*2*(i+.5)/n,y+.01,z+zz*d),(x-w+w*2*(i+.5)/n,y+h+(1-abs((i+.5)/n*2-1))*rh*.86,z+zz*d),w/n*1.02,8) for i in range(n)]
    m=max(4,int(d*2/.060));[cyl(b,(wall,'Plank')[i%3==1],(x+s2*w,y+.01,z-d+d*2*(i+.5)/m),(x+s2*w,y+h,z-d+d*2*(i+.5)/m),d/m*1.02,8) for s2 in(-1,1) for i in range(m)]
    T=ridge(b,(x,y+h,z),w,d,rh,sag,roof,r2,over)
    for zz in(-1,1):   # crossed beams, or dragon heads
        e=T(zz*(d+over))
        for q in(-1,1):A=V(x+q*(w+over-.045)*1.04,y+h-.03+sag*.35,z+zz*(d+over+.012));B2=e+V(-q*.045*s,.055*s,zz*.012);cyl(b,'Trim',A,B2,.017,7)
        if heads and (zz>0 or heads>1):drake(b,e+V(0,.02,zz*.02),s,0 if zz>0 else np.pi)
    if dr:door(b,(x,y+.0,z+d+w/n+.004),.150*min(1,s+.1),.235*min(1,s+.1))
def fires(b,c,s=1,bowl='Iron'):c=V(*c);turn(b,bowl,c,[(0,.034*s),(.012*s,.013*s),(.11*s,.013*s),(.13*s,.046*s),(.15*s,.050*s)],.0062);[fire(b,('Fire','Core')[i],c+V(0,.14*s,.010*i),c+V(.010*(1-i),.25*s-.05*s*i,.010*i),(.030-.011*i)*s,(.010,0,0)) for i in(0,1)]
def fishline(b,A,B2,n=4):   # fish hung up to dry
    A,B2=V(*A),V(*B2);cyl(b,'Wood',A,B2,.008,6)
    for i in range(n):o=A+(B2-A)*(i+.5)/n;b.ball(o-V(0,.055,0),(.013,.036,.009),'Fish',m=10);fin(b,'Fish',o-V(0,.085,0),o-V(0,.112,0),.020,.005,(0,0,1),.4,g=.0050);cyl(b,'Rope',o,o-V(0,.022,0),.003,4)
def hall(l):   # half size: a long house
    b=Bag();w=[.235,.250,.255][l-1];d=[.40,.45,.47][l-1];h=[.20,.23,.25][l-1];rh=[.27,.31,.33][l-1];z=-.06;Y=0
    if l>1:block(b,(0,.025,z),(w+.12+.04*(l>2),.030,d+.09),'Stone2',12);Y=.050;[slab(b,('Stone','Stone2')[i%2],(-.13,0,z+d+.07),(.13,.050-.017*i,z+d+.12+.035*i)) for i in range(3)]
    lhouse(b,0,z,w,d,h,rh,.10,'Roof','Roof2',1 if l<3 else 2,1.05,True,'Wall',Y,.06);[pane(b,(s*w*.62,Y+h*.62,z+d+.034),(0,0,1),.034) for s in(-1,1)];[pane(b,(s*(w+.030),Y+h*.55,z+q),(s,0,0),.036) for s in(-1,1) for q in((-.2,.2) if l<2 else (0,))]
    for s in(-1,1):   # posts that lean against the walls
        [cyl(b,'Trim',(s*(w+.115),Y-.01,z+q),(s*(w+.030),Y+h-.03,z+q),.013,7) for q in np.linspace(-d*.8,d*.8,4)]
    if l==1:[moss(b,(s*.13,h+.17,z+q),(.05,.02,.07)) for s,q in((1,.1),(-1,-.2))];barrels(b,(.33,0,.36));logs(b,(-.38,0,.25),3,.09,.028,(0,0,1))
    if l>1:
        cs=('Red','Gold','Blue');[shield(b,(s*(w+.052),Y+h*.52,z+q),(s,0,0),.056,cs[i%3],'Cloth2' if cs[i%3]!='Gold' else 'Trim') for s in(-1,1) for i,q in enumerate(np.array((-.34,-.225,-.11,.11,.225,.34))*(d/.45))]
        [fires(b,(s*.21,0,z+d+.20),1.05) for s in(-1,1)];[banner2(b,(s*w*.62,Y+h*.40+.235,z+d+.085),.0001,.0001) for s in()];shield(b,(0,Y+h+.125,z+d+.040),(0,0,1),.058,'Red')
    if l>2:   # a second roof on top, side rooms, horns and banners
        T=Y+h+rh*.62;lhouse(b,0,z,.105,.235,.17,.165,.06,'Shingle','Shingle2',2,.72,False,'Wall',T-.02,.045);[pane(b,(s*.112,T+.105,z+q),(s,0,0),.024) for s in(-1,1) for q in(-.11,.11)];pane(b,(0,T+.12,z+.262),(0,0,1),.032)
        for s in(-1,1):
            q=Bag();lhouse(q,0,0,.105,.135,.15,.14,.05,'Roof','Roof2',1,.62,False,'Wall',Y,.04);pane(q,(0,Y+.10,.165),(0,0,1),.032);g=Bag();spun(g,lambda t:join(t,q),s*np.pi/2);join(b,g,(s*(w+.10),0,z-.06));post(b,(s*.30,0,z+d+.05),.40,.012,'Wood','Gold');banner2(b,(s*.30,.385,z+d+.072),.085,.19,'Cloth',lambda u,v:np.minimum(abs(np.hypot(u,v)-.022)-.006,np.maximum(abs(u)-.004,abs(v)-.030)))
    pebbles(b,[(0,z+d+.26,.036)],'Stone') if l<3 else None;return b
def moss(b,c,r):b.add(lambda p:ell(p,c,r)+shag(p,60,.007),V(*c)-V(*r)-.02,V(*c)+V(*r)+.02,'Leaf',.0085,None,.22)
def barrels(b,c,n=2):c=V(*c);keg(b,c+V(0,.058,0),.048,.058);n>1 and keg(b,c+V(.075,.045,.05),.038,.045)
def forge(b,x,z):   # a stone hearth with a chimney
    block(b,(x,.075,z),(.105,.078,.095),'Stone2',8);b.ball((x,.155,z+.01),(.070,.022,.060),'Fire',m=12);[fire(b,('Fire','Core')[i%2],(x-.03+.03*i,.15,z+.02),(x-.03+.03*i,.235-.02*(i%2),z+.02),.022,(.01,0,0)) for i in range(3)];turn(b,'Stone',(x,.15,z-.055),[(0,.055),(.25,.040),(.255,.050),(.285,.050)],.0080,.004);puffs(b,'Steam',[(x,.48,z-.055,.036),(x-.04,.545,z-.05,.046),(x-.09,.615,z-.055,.056)],.03,.0086)
def work(l):
    b=Bag();x,z=-.18,-.17;w=[.185,.195,.200][l-1];h=[.21,.23,.24][l-1];lhouse(b,x,z,w,.215,h,.21,.055,'Shingle','Shingle2',l>1,.75);[pane(b,(x+s*w*.64,h*.66,z+.243),(0,0,1),.026) for s in(-1,1)];forge(b,.33,-.21);logs(b,(-.50,0,.12),3,.09,.030,(0,0,1))
    turn(b,'Bark',(.32,0,.22),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.32,.113,.22),[(0,.058),(.007,.056)],.0060);anvil2(b,(.31,.120,.22),.9);hammer2(b,(.43,.02,.32),(.37,.25,.26),1.05);pebbles(b,[(x,.17,.055),(x+.05,.30,.05),(x,.43,.045)])
    if l>1:   # a roof over the hearth, axes, and a shield that is being painted
        [cyl(b,'Wood',(q,-.02,zz),(q,.33 if zz>0 else .37,zz),.013) for q in(.17,.52) for zz in(-.38,-.02)];panel(b,'Shingle',(.14,.385,-.42),(.14,.335,.03),V(.41,0,0),.018);[bar(b,'Shingle2',(.345,.392-.111*(q+.42),q),(.205,.006,.006)) for q in np.arange(-.40,.02,.075)];turn(b,'Stone',(.33,.36,-.265),[(0,.043),(.09,.042),(.10,.050),(.125,.050)],.0076) if 0 else None;rack(b,(.02,0,.44),4,'axe');shield(b,(-.38,.085,.36),(.2,.55,1),.080,'Blue');keg(b,(-.52,.045,.36),.038,.045)
    if l>2:   # a boat that is still being built
        o=V(.40,.0,.47);[rod(b,'Plank',[o+V(q,.13+.06*abs(q)/.18,-.075*(1-(q/.22)**2)**.5),o+V(q,.035,0),o+V(q,.13+.06*abs(q)/.18,.075*(1-(q/.22)**2)**.5)],.0085,.0056) for q in np.linspace(-.17,.17,6)];rod(b,'Wood',smooth([o+V(-.235,.22,0),o+V(-.18,.05,0),o+V(0,.028,0),o+V(.18,.05,0),o+V(.235,.22,0)],12),.012,.0060);[rod(b,'Wood',smooth([o+V(-.22,.17,0),o+V(-.10,.115+.0,s*.070),o+V(.10,.115,s*.070),o+V(.22,.17,0)],10),.009,.0056) for s in(-1,1)];[cyl(b,'Bark',o+V(q,.012,-.08),o+V(q,.012,.08),.016,7) for q in(-.10,.10)]
        q=Bag();lhouse(q,0,0,.105,.115,.13,.13,.04,'Shingle','Shingle2',1,.6,False,'Wall',h+.055,.04);pane(q,(0,h+.055+.10,.143),(0,0,1),.030);join(b,q,(x,.0,z-.02));fires(b,(-.42,0,.24),.95) if 0 else None
    return b
def market(l):
    b=Bag();w=[.20,.215,.225][l-1];h=[.21,.23,.24][l-1];z=-.27;lhouse(b,0,z,w,.20,h,.22,.06,'Roof','Roof2',l>1,.8);[pane(b,(s*w*.64,h*.66,z+.230),(0,0,1),.026) for s in(-1,1)]
    L=[(-.10,.20,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.36,.17,.42,.25,'Cloth','Cloth2'),(.36,.17,.42,.25,'Blue','Cloth2')]
    for i,(sx,sz,ww,d,c1,c2) in enumerate(L):
        awning(b,sx,sz,ww,d,.28,c1,c2);fishbox(b,(sx-ww*.30,.166,sz+d*.27));crate2(b,(sx,.166,sz+d*.27),.040,('Fruit','Gold'));[b.ball((sx+ww*.30+.02*q,.180+.018*(q==0),sz+d*.27),(.045,.016,.040),'Fur',m=12) for q in(-1,0,1)]
    if l==1:[cyl(b,'Wood',(q,-.02,.24),(q,.30,.24),.012) for q in(.25,.50)];fishline(b,(.23,.29,.24),(.52,.29,.24));barrels(b,(.33,0,.38));pebbles(b,[(.06,.45,.05)],'Stone')
    else:[barrels(b,(s*.55,0,-.03),1) for s in(-1,1)];pebbles(b,[(0,.02,.05),(.02,.16,.05),(-.02,.30,.045)],'Stone')
    if l==2:[cyl(b,'Wood',(q,-.02,.46),(q,.27,.46),.012) for q in(-.13,.13)];fishline(b,(-.15,.26,.46),(.15,.26,.46))
    if l>2:   # a carved gate, a second roof and lights
        for s in(-1,1):post(b,(s*.145,0,.50),.42,.020,'Wood');shield(b,(s*.145,.24,.525),(0,0,1),.045,('Red','Blue')[s>0]);post(b,(s*.60,0,.37),.30,.013,'Wood','Gold');lights(b,(s*.145,.34,.49),(s*.60,.29,.37),('Glow','Red','Glow','Blue'));drake(b,(s*.17,.40,.50),.62,s*np.pi/2)
        cyl(b,'Trim',(-.20,.400,.50),(.20,.400,.50),.018);panel3(b,'Plank',V(0,.335,.50),V(.10,0,0),V(0,.036,0),V(0,0,.009));b.ball((0,.335,.511),(.020,.020,.006),'Gold',m=12);[cyl(b,'Rope',(q,.37,.50),(q,.40,.50),.004,4) for q in(-.07,.07)]
        q=Bag();lhouse(q,0,0,.110,.11,.14,.14,.04,'Shingle','Shingle2',1,.6,False,'Wall',h+.055,.04);pane(q,(0,h+.055+.105,.138),(0,0,1),.030);join(b,q,(0,0,z-.02));[fires(b,(s*.30,0,.42),.95) for s in()]
    return b
def fishbox(b,c):c=V(*c);crate2(b,c,.040);[b.ball(c+V(-.018+.018*i,.045+.004*(i%2),0),(.010,.010,.028),'Fish',m=9) for i in range(3)]
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.60;hs=[.13,.17,.20][l-1];k=int(26)
    for i in range(k):   # pointed logs
        a=np.pi/2+.50+i*(2*np.pi-1.0)/(k-1);o=V(C(a)*R,0,S(a)*R)
        if l<2 and i%2:continue
        H=hs+.022*((i*7)%3);cyl(b,('Bark','Wood')[i%2],o-V(0,.02,0),o+V(0,H,0),.034,8);cyl(b,'Cut',o+V(0,H,0),o+V(0,H+.050,0),.034,8,.002)
    rod(b,'Rope',[V(C(a)*(R-.004),hs*.62,S(a)*(R-.004)) for a in np.linspace(np.pi/2+.50,np.pi/2+2*np.pi-.50,41)],.012 if l<2 else .040,.0066) if l<2 else [rod(b,'Trim',[V(C(a)*q,hs*.62,S(a)*q) for a in np.linspace(np.pi/2+.50,np.pi/2+2*np.pi-.50,41)],.010,.0066) for q in(R-.036,)]
    n=V(-.4,0,1)/np.hypot(.4,1);o=V(.26,.18,-.28);cyl(b,'Bark',o-n*.05,o+n*.02,.115,16);b.ball(o+n*.022,(.108,.108,.004),'Cut',n,m=20);[b.ball(o+n*(.025+.001*i),(r,r,.004),s2,n,m=18) for i,(r,s2) in enumerate(((.074,'Red'),(.050,'Cut'),(.025,'Red')))];[cyl(b,'Wood',(o[0]+q,-.02,o[2]-.05),(o[0]+q*.8,.20,o[2]-.04),.014) for q in(-.10,.10)]   # a log to throw axes at
    t=o+n*.055+V(.02,.035,0);cyl(b,'Wood',t+n*.005,t+n*.10-V(0,.075,0),.008,6);b.add(lambda p:np.maximum(np.hypot((p-t)@n,p[...,1]-t[1]-.012)-.036,abs((p-t)@V(n[2],0,-n[0]))-.007),t-.06,t+.06,'Iron',.0054,None,.35)
    dummy(b,(-.27,0,.04),1.05,.3);shield(b,(-.27,.17,.105),(.1,.1,1),.055,'Blue');logs(b,(.42,0,.05),2,.08,.028,(.3,0,1))
    if l>1:
        dummy(b,(.05,0,-.08),.95,-.4);rack(b,(-.10,0,-.44),4,'axe');cs=('Red','Gold','Blue');[shield(b,(C(a)*(R+.045),hs*.62,S(a)*(R+.045)),(C(a),0,S(a)),.060,cs[i%3],'Cloth2' if i%3!=1 else 'Trim') for i,a in enumerate(np.linspace(np.pi/2+.75,np.pi/2+2*np.pi-.75,9))];[fires(b,(s*.35,0,.53),1.1) for s in(-1,1)]
    if l>2:   # a tall gate with horns, and a watchtower
        for s in(-1,1):post(b,(s*.285,0,.53),.42,.026,'Wood');rod(b,'Bone',smooth([V(s*.10,.47,.53),V(s*.20,.50,.53),V(s*.27,.57,.53),V(s*.26,.67,.53)],9),list(np.linspace(.030,.005,9)),.0066);banner2(b,(s*.215,.375,.545),.075,.14,'Cloth',lambda u,v:np.hypot(u,v)-.018)
        cyl(b,'Trim',(-.35,.40,.53),(.35,.40,.53),.024);b.add(lambda p:sm(.02,ell(p,(0,.485,.545),(.065,.060,.050)),ell(p,(0,.425,.575),(.040,.045,.045))),(-.09,.36,.47),(.09,.57,.64),'Bone',.0072,None,.3);[b.ball((s*.028,.480,.588),(.016,.018,.010),'Dark',m=9) for s in(-1,1)];[b.ball((s*.012,.420,.618),(.006,.010,.005),'Dark',m=6) for s in(-1,1)]
        X,Z=-.33,-.30;[cyl(b,'Wood',(X+q*.105,-.02,Z+r*.105),(X+q*.08,.40,Z+r*.08),.015) for q in(-1,1) for r in(-1,1)];slab(b,'Plank',(X-.12,.385,Z-.12),(X+.12,.408,Z+.12));q=Bag();lhouse(q,0,0,.085,.085,.11,.11,.03,'Shingle','Shingle2',1,.55,False,'Wall',.405,.035);pane(q,(0,.475,.105),(0,0,1),.026);join(b,q,(X,0,Z));[cyl(b,'Rope',(X+.02+q*.03,0,Z+.17),(X+.02+q*.03,.40,Z+.115),.0065,5) for q in(-1,1)];[cyl(b,'Wood',(X-.012,.06*i+.04,Z+.165-.0082*i),(X+.052,.06*i+.04,Z+.165-.0082*i),.006,5) for i in range(6)]
    return b
def runes(b,c,s=1,n=(0,0,1),k=3):   # glowing made-up marks on a stone
    c=V(*c);n=V(*n);x=np.cross(V(0,1,0),n);G=[[((-.5,-1),(-.5,1)),((-.5,1),(.5,.4)),((-.5,.3),(.5,-.3))],[((0,-1),(.6,0)),((.6,0),(0,1)),((0,1),(-.6,0)),((-.6,0),(0,-1))],[((-.5,-1),(-.5,1)),((.5,-1),(.5,1)),((-.5,.4),(.5,-.4))],[((0,-1),(0,1)),((0,.6),(.6,0)),((.6,0),(0,-.5))]]
    for i in range(k):[cyl(b,'Ice',c+(x*a[0]*.026+V(0,a[1]*.036-(i-(k-1)/2)*.098,0))*s,c+(x*q[0]*.026+V(0,q[1]*.036-(i-(k-1)/2)*.098,0))*s,.0072*s,6) for a,q in G[i%4]]
def rstone(b,c,w,h,seed=1,k=3,s=1,n=(0,0,1)):   # a standing stone
    c=V(*c);n=V(*n);x=np.cross(V(0,1,0),n);q=np.random.RandomState(seed);tilt=.10*(q.rand()-.5);b.add(lambda p:(lambda u,v,d:np.maximum(boxy(np.stack([u-tilt*v,v-h*.5,d],-1),(0,0,0),(w*(1),h*.5,w*.40),5),(v+abs(u-w*.25)*.55-h*1.0)*.85)+.004*S(v*38+u*20)*S(u*45))((p-c)@x,p[...,1]-c[1],(p-c)@n),c-V(w*1.4,.02,w*1.4),c+V(w*1.4,h*1.08,w*1.4),'Stone',.0092,None,.26);runes(b,c+V(0,h*.46,0)+n*(w*.40+.002)+x*tilt*h*.46,s,n,k)
def helm(b,c,s=1):   # a giant golden helmet with horns
    c=V(*c);b.add(lambda p:np.maximum(ell(p,c+V(0,.02,0)*s,(.200*s,.235*s,.200*s)),c[1]-p[...,1]),c-V(.22,.01,.22)*s,c+V(.22,.28,.22)*s,'Iron',.0094,None,.26);A=np.linspace(0,2*np.pi,33);rod(b,'Gold',[c+V(C(a)*.203,.028,S(a)*.203)*s for a in A],.028*s,.0076);[rod(b,'Gold',[c+V(C(t)*.202*C(q),.02+S(t)*.238,C(t)*.202*S(q))*s for t in np.linspace(0,np.pi,17)],.017*s,.0068) for q in(0,np.pi/2)];b.ball(c+V(0,.265,0)*s,(.030*s,)*3,'Gold',m=14);[b.ball(c+V(C(a)*.228,.028,S(a)*.228)*s,(.012*s,)*3,'Iron',m=8) for a in np.arange(16)*.3927]
    b.add(lambda p:boxy(p,c+V(0,-.045,.205)*s,(.022*s,.080*s,.014*s),4),c+V(-.04,-.14,.17)*s,c+V(.04,.05,.24)*s,'Gold',.0062,None,.3)
    for q in(-1,1):b.ball(c+V(q*.190,.115,0)*s,(.045*s,.050*s,.050*s),'Gold',m=14);rod(b,'Bone',smooth([c+V(q*.185,.115,0)*s,c+V(q*.29,.135,0)*s,c+V(q*.355,.225,.0)*s,c+V(q*.345,.345,.02)*s],11),list(np.linspace(.044,.005,11)*s),.0072);[rod(b,'Trim',[c+V(q*.23,.118+.034*C(a),.034*S(a))*s for a in np.linspace(0,2*np.pi,13)],.007*s,.0050) for _ in(0,)]
def mon(l):
    b=Bag();y=0
    for i in range(l):r=.54-.115*i;turn(b,('Stone2','Stone')[i%2],(0,y,0),[(0,r),(.060,r-.004),(.070,r-.020)],.0094,.006);y+=.070
    if l==1:rstone(b,(0,y-.01,0),.125,.50,1,3,1.25);[rock2(b,(q,.06,z2),r) for q,z2,r in((-.30,.20,.08),(.32,-.16,.09))]
    else:
        s=[0,1.0,1.18][l-1];turn(b,'Stone',(0,y,0),[(0,.20*s),(.03,.19*s),(.13,.17*s),(.15,.185*s)],.0084);[runes(b,(S(a)*.180*s,y+.078,C(a)*.180*s),.62,(S(a),0,C(a)),1) for a in np.arange(8)*.785];helm(b,(0,y+.235 if 0 else y+.150+.110*s*0+.02,0),s)
        k=3 if l==2 else 5
        for i in range(k):a=-np.pi/2+(i-(k-1)/2)*(.95 if l==2 else .72);n=(-C(a),0,-S(a));rstone(b,(C(a)*.46,.05,S(a)*.46),.070,.27+.05*(i%2)+.05*(l>2),i+3,3,.62,n)
        [fires(b,(q*.40,.06,.28),1.15) for q in(-1,1)]
    if l>2:   # crossed axes in front
        for q in(-1,1):
            A=V(-q*.17,.145,.375);B2=V(q*.17,.47,.30) if 0 else V(q*.20,.42,.33);cyl(b,'Wood',A,B2,.013,8);d=(B2-A)/np.linalg.norm(B2-A);m=np.cross(d,V(0,0,1));t=B2-d*.045;b.add(lambda p:np.maximum(np.maximum(np.hypot((p-t)@d,(p-t)@m*q+.055)-.072,-(np.hypot((p-t)@d-.095,(p-t)@m*q+.055)-.062)),abs((p-t)[...,2])-.011),t-.15,t+.15,'Iron',.0062,None,.32)
        shield(b,(0,.285,.375),(0,.12,1),.090,'Red')
    pebbles(b,[(.03,.59,.045)],'Stone');return b
def rock2(b,c,r):
    from plants import rock
    rock(b,c,r,'Stone2',3,'Leaf')
BUILDS=[('hall','Longhouse',hall,N,('berserker',.09,.58)),('work','Workshop',work,N,('starter',.15,.27)),('market','Market',market,N,('starter',.20,.42)),('yard','Training yard',yard,N,('maiden',.05,.26)),('mon','Monument',mon,N,('starter',.26,.57))]
if __name__=='__main__':publish_builds(BUILDS,'viking')
