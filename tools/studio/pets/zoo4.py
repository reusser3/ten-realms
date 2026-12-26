from zoo3 import *
def puffs(p,L,bone='body',col='Cloud'):
    for x,y,z,r in L:p.e((x,y,z),(r,r*.86,r),col,bone,'cloud',.03)
def whale(p):
    b=p.b;p.scale=.52 if b else 1;f=p.m(1,.86);Y=.62;p.bone('body','root',(0,Y,0));p.bone('head','body',(0,Y,.3));p.bone('tail','body',(0,Y+.02,-.42*f));p.bone('tip','tail',(0,Y+.10,-.80*f))
    p.e((0,Y,.10),(.40*f,.35*f,.56*f),'Main');p.e((0,Y-.01,.32*f),(.375*f,.33*f,.38*f),'Main','head',k=.10);p.t([(0,Y+.01,-.30*f),(0,Y+.05,-.62*f),(0,Y+.14,-.88*f)],[.25*f,.135*f,.070],'Main','tail',k=.10);p.add_flat(A(.02,Y+.14,-.84*f),A(.34*f,Y+.22,-1.08*f),.115*f,.034,'Main','tip','skin');p.pr[-1].k=.05
    fr=.02
    def bel(v):return v[:,1]-(Y-.10*f+.10*np.clip(v[:,2]/.6,-1,1)*f)
    p.paintf(bel,'Belly',on=BD)
    h=A(0,Y+.02,.36*f);p.eye(h,(.92,-.10,.45),p.m(.040,.052),p.m(.050,.064));smile(p,A(0,Y+.02,.34*f),.13,-.20,.14,.009);p.stud(h,(.86,-.26,.62),(.046,.028,.008),'Cheek','head')
    p.bone('f','body',(.32*f,Y-.12,.12),True);p.add_flat(A(.28*f,Y-.12,.14),A(.68*f,Y-.26,-.08),.115*f,.034,'Main','f','skin');p.pr[-1].k=.04
    R=[(.0,.30,-.18,.13),(.13,.27,-.12,.10),(-.12,.27,-.20,.105),(.05,.28,-.33,.09),(-.06,.30,-.05,.085)] if not b else [(0,.28,-.14,.09),(.08,.26,-.10,.065),(-.07,.26,-.18,.06)]
    p.kk=1;puffs(p,[(x*f,p.surf(A(x*f,Y,z*f),A(0,1,0))[1]+.01,z*f,r) for x,y,z,r in R])
    for x,y,z,r in((.30,-.36,.25,.075),(.38,-.33,.16,.055),(.22,-.40,.17,.06),(.12,-.37,-.32,.065),(.20,-.34,-.38,.05)):puffs(p,[(x*f,Y+y*f,z*f,r*f)])
    for x,y,z in((0,.0,0),(.06,.05,0)):pass
    for x,z in((.18,.42),(.25,.30),(.12,.52)):p.stud((0,Y,z*f*.6),(x*2.6,.8,z*.8),(.018,.018,.006),'Belly','head')
    p.seat=(.16*f,0)
def ram(p):
    q=quad(p,L=.40,W=.245,D=.250,leg=.40,lr=.062,ur=.095,foot=(.076,.062,.086),neck=(.20,.24),nr=.150,head=(.150,.150,.180),low='Face',footc='Hoof',seat=-.05);h=q.hc
    p.e(tuple(h+A(0,-.02,.05)),(.135*p.m(1,1.1),.140*p.m(1,1.1),.165*p.m(1,1.1)),'Face','head',k=.02);muzzle(p,q,.120,(.085,.074),.055,'Face',nr=(.034,.024,.018));p.paint(tuple(h+A(0,0,.10)),(.24,.24,.22),'Face',only=['Main']);eyes(p,q,.80,.10,.72,.036,.042,iris='Gold',lid='Main')
    R=np.random.RandomState(4);N=p.m(74,54)
    for i in range(N):
        u=1-1.55*i/(N-1);a=i*2.39996;s=np.sqrt(1-u*u);c=A(np.cos(a)*s*q.W*1.02,q.y+.02+u*q.D*1.0,np.sin(a)*s*q.L*1.42);r=p.m(.092,.080)*(1+.15*R.rand());p.e(tuple(c),(r,r,r),'Main' if R.rand()<.72 else 'Wool2','body','wool',.012,None,False)
    p.e((0,q.y,0),(q.W*1.05,q.D*.98,q.L*1.42),'Main','body','wool',.03);p.gh['wool']=.0165
    for x,y,z,r in((0,.145,-.02,.075),(.075,.125,-.04,.066),(0,.12,-.12,.085),(.10,.05,-.13,.075),(.0,.18,.05,.052)):p.e(tuple(h+A(x,y,z)*p.m(1,1.06)),(r,r,r),'Main','head','wool',.012)
    if p.b:p.t([tuple(h+A(.105,.12,-.02)),tuple(h+A(.165,.17,-.05))],[.036,.018],'Horn','head','hard',.01)
    else:
        P=[];c=h+A(.17,.02,-.05)
        for i in range(15):a=i/14*2*np.pi*1.22+.35;r=.155*(1-i/14*.58);P.append(tuple(c+A(.018+i*.0085,np.cos(a-.6)*r,-np.sin(a-.6)*r)))
        p.t(P,[.060,.056,.046,.034,.012],'Horn','head','hard',.006,n=3);p.paintf(lambda v:abs(np.sin(np.arctan2(v[:,1]-c[1],v[:,2]-c[2])*9))*.02-.0045,'Horn2',g='hard',only=['Horn'],on=('head',))
    ear(p,h+A(.165,-.01,-.03),(.060,.030,.022),(0,0,-22),'Face',None)
    if not p.b:
        for s,z,y in((1,.16,.04),(1,-.24,.0)):
            x=q.W*1.36;o=A(x,q.y+y,z);P=[(0,.13,.02),(0,.03,-.05),(0,.03,.03),(0,-.13,-.03)]
            for a0,a1 in zip(P[:-1],P[1:]):p.c(tuple(o+A(*a0)),tuple(o+A(*a1)),.022,.018 if a1[1]>-.1 else .005,'Bolt','body','hard',.002)
    p.e((0,q.y+q.D*.35,q.z0-p.m(.14,.10)),(.060,.080,.060),'Main','tail','wool',.02)
def manta(p):
    b=p.b;p.scale=.54 if b else 1;f=p.m(1,.84);Y=.56;p.bone('body','root',(0,Y,0));p.bone('head','body',(0,Y,.35));p.bone('tail','body',(0,Y,-.40));p.bone('tip','tail',(0,Y+.02,-.80));W=p.m(.98,.66);p.bone('w','body',(.20,Y,0),True);p.bone('w2','wl' if 0 else 'w',(W*.60,Y+.02,-.05),True)
    p.e((0,Y,.02),(.27*f,.155*f,.46*f),'Main');p.e((0,Y+.0,.28*f),(.255*f,.135*f,.20*f),'Main','head',k=.06)
    N=11
    for i in range(N):
        t=i/(N-1);x=.10+t*(W-.10);c=.43*f*(1-t)**.75+.035;z0=-.02-.17*t*t+.10*t*(1-t);p.e((x,Y+.035*t*t,z0),(W/N*1.25,.085*(1-t)**1.1*f+.024,c),'Main','w' if t<.55 else 'w2','skin',.03)
    p.t([(0,Y,-.36*f),(0,Y+.01,-.70*f),(0,Y+.04,-1.02*f),(0,Y+.12,-1.30*f)],[.075,.036,.024,.012],'Main','tail',k=.06);e=A(0,Y+.12,-1.30*f);p.e(tuple(e),(.030,.060,.090),'Tip','tail',k=.02)
    p.t([(.150*f,Y-.0,.42*f),(.190*f,Y-.015,.55*f),(.150*f,Y-.03,.66*f)],[.062*f,.052*f,.028],'Main','head',k=.03);p.paintf(lambda v:v[:,1]-(Y-.030)-.035*np.clip(abs(v[:,0])/W,0,1)**2,'Belly');p.eye((.10*f,Y,.30*f),(.95,.12,.42),p.m(.038,.050),p.m(.046,.060));smile(p,A(0,Y-.01,.30*f),.17,-.14,.10,.009)
    p.paintf(lambda v:-(abs(v[:,0])-W*.80),'Tip',only=['Main'])
    for (cx,cz,r,w) in((.36,-.02,.115,.016),(.36,-.02,.060,.015),(.60,-.10,.070,.014)):p.paintf(lambda v,cx=cx*W/.98,cz=cz,r=r*f,w=w:np.maximum(abs(np.hypot(abs(v[:,0])-cx,v[:,2]-cz)-r)-w,-(np.arctan2(v[:,2]-cz,abs(v[:,0])-cx)+2.2)),'Swirl',only=['Main'])
    puffs(p,[(.10,Y+.0,-.50*f,.055*f),(.05,Y+.045,-.47*f,.050*f),(W*.90,Y+.05,-.22,.045),(W*.82,Y+.05,-.25,.055)],'body') if 0 else None
    p.seat=(-.04,0)
def seahorse(p):
    b=p.b;p.scale=.52 if b else 1;Y=.80 if not b else .66;p.bone('body','root',(0,Y,0));g=p.m(1,1.12);hc=A(0,Y+p.m(.56,.44),.17);p.bone('head','body',(0,Y+.36,.04));P=[(0,Y+p.m(.42,.32),-.0),(0,Y+.20,-.05),(0,Y,.02),(0,Y-.20,.03)];p.t(P,[.145,.190,.240,.185],'Main','body',k=.06)
    T=[(0,Y-.20,.03),(0,Y-.40,-.08),(0,Y-.58,-.16),(0,Y-.68,-.04),(0,Y-.62,.10),(0,Y-.51,.08),(0,Y-.53,-.01)] if not b else [(0,Y-.20,.03),(0,Y-.36,-.06),(0,Y-.50,-.12),(0,Y-.58,-.02),(0,Y-.52,.08),(0,Y-.44,.05)];p.bone('s1','body',T[0]);p.bone('s2','s1',T[2]);p.t(T[:3],[.185,.125,.090],'Main','s1',k=.05);p.t(T[2:],[.090,.076,.062,.044,.022],'Main','s2',k=.02)
    p.t([P[0],tuple(hc-A(0,.02,.06))],[.140,.125],'Main','head',k=.06,m=False);p.e(tuple(hc),(.160*g,.150*g,.165*g),'Main','head');q=NS(hc=hc,hr=A(.16,.15,.165)*g);l=p.m(1,.62);s0=hc+A(0,-.035,.10*g);p.t([tuple(s0),tuple(s0+A(0,-.03,.15)*l),tuple(s0+A(0,-.045,.27)*l)],[.085,.056,.062],'Main','head',k=.04);p.stud(tuple(s0+A(0,-.045,.25)*l),(0,-.1,1),(.030,.034,.012),'Dark','head',.4);eyes(p,q,.80,.18,.62,.044,.054);p.stud(hc,(.80,-.30,.52),(.036,.024,.008),'Cheek','head')
    Q=spline([(0,Y+.36,0)]+P[1:]+T[1:4],8)
    def rib(v):
        d=np.linalg.norm(v[:,None]-Q[None],axis=2);i=d.argmin(1);return np.where(v[:,2]-Q[i][:,2]>-.02,abs(np.sin(i*np.pi/5+ (v[:,1]-Q[i][:,1])*3))*.03-.0055,9)
    p.paintf(lambda v:np.maximum(abs(v[:,0])-.125*np.interp(v[:,1],[Y-.55,Y-.2,Y,Y+.35],[.3,.75,1.05,.7]),np.interp(v[:,1],[x[1] for x in Q[::-1]] if 0 else np.linspace(Y-.6,Y+.4,8),np.interp(np.linspace(Y-.6,Y+.4,8),[z[1] for z in Q[::-1]],[z[2] for z in Q[::-1]]))-v[:,2]+.02),'Belly',on=('body','s1'))
    for y in np.arange(Y-.42,Y+.34,.085):p.paintf(lambda v,y=y:np.maximum(abs(v[:,1]-y-(v[:,0]**2)*.6)-.0095,abs(v[:,0])-.13),'Line',only=['Belly'],on=('body','s1'))
    for i in range(2,30,3):
        if i<len(Q):t=Q[i];r=np.interp(i,[0,8,16,24,32],[.15,.19,.24,.185,.125]);n=A(0,.0,-1);bn='body' if i<24 else 's1';p.c(tuple(t+n*r*.86),tuple(t+n*(r+.055)+A(0,.03,0)),.038,.012,'Fin',bn,'fin',.01)
    for i,(y,z) in enumerate(((.13,.06),(.165,-.02),(.14,-.10),(.07,-.155))):p.c(tuple(hc+A(0,y*g*.9,z)),tuple(hc+A(0,y*1.0+p.m(.12,.07),z*1.7)),.046,.014,'Fin','head','fin',.015)
    p.bone('f','body',(.17,Y+.16,-.06),True)
    for a in(-.45,0,.45):p.add_flat(A(.13,Y+.15,-.05),A(.13+.24*np.cos(a),Y+.17+.24*np.sin(a),-.16)*A(1,1,1),.055,.018,'Fin','f','fin2')
    for a in(-.4,.05,.5):p.add_flat(A(0,Y+.02,-.17),A(0,Y+.02+.22*np.sin(a),-.17-.22*np.cos(a)),.018,.050,'Fin','body','fin2');p.pr[-1].m=False
    for y,x,r in((.10,.9,.026),(-.02,1.0,.030),(.24,.95,.022),(-.14,.9,.024)):p.stud((0,Y+y,0),(x,.05,-.2),(r,r,.008),'Belly','body')
    p.seat=(-.10,0);p.smax=Y+.30
def turtle(p):
    b=p.b;p.scale=.54 if b else 1;f=p.m(1,.86);Y=.40;p.bone('body','root',(0,Y,0));p.e((0,Y-.04,0),(.36*f,.13*f,.44*f),'Belly','body');hc=A(0,Y+p.m(.13,.13),p.m(.66,.52));g=p.m(1,1.15);p.bone('head','body',(0,Y,.40));p.c((0,Y-.02,.34*f),tuple(hc-A(0,.05,.06)),.115,.110,'Main','head',k=.05);p.e(tuple(hc),(.155*g,.140*g,.165*g),'Main','head');q=NS(hc=hc,hr=A(.155,.14,.165)*g);eyes(p,q,.74,.20,.66,.042,.050);smile(p,hc-A(0,.02,0),.12,-.26,.22,.009);p.stud(hc,(.80,-.22,.62),(.034,.022,.008),'Cheek','head')
    c=A(0,Y+.0,-.02);S=A(.44*f,.32*f,.52*f);p.add(lambda v:np.maximum(ell(v,c,S,None),(c[1]-.02)-v[...,1]),A(-S[0],c[1]-.03,c[2]-S[2]),c+S,'Shell','body','shell',.02,False);p.add(lambda v:(np.sqrt((np.hypot(v[...,0]/S[0],(v[...,2]-c[2])/S[2])*S[0]*1.0-S[0])**2+(v[...,1]-c[1]-.005)**2)-.052).astype(np.float32),c-A(S[0]+.07,.07,S[2]+.09),c+A(S[0]+.07,.07,S[2]+.09),'Rim','body','shell',.02,False)
    H=[(0,0)]+[(np.sin(a)*.235,np.cos(a)*.285) for a in np.arange(6)*np.pi/3+np.pi/6*0]+[(np.sin(a)*.45,np.cos(a)*.53) for a in np.arange(12)*np.pi/6]
    def seams(v):d=np.sort(np.stack([np.hypot(v[:,0]/f-x,(v[:,2]-c[2])/f-z) for x,z in H],1),1);return (d[:,1]-d[:,0])*.5-.012
    p.paintf(seams,'Seam',g='shell',only=['Shell']);p.gh['shell']=.0145
    K=[((.20,-.18),'Coral',1.),((-.22,-.02),'Coral2',.8),((-.12,-.33),'Coral3',.9),((.27,.12),'Coral3',.7)] if not b else [((.14,-.20),'Coral',.62),((-.17,-.12),'Coral3',.5)]
    p.kk=1
    for (x,z),col,s in K:
        P=p.surf(A(x*f,Y+.05,z*f),A(0,1,0),'shell');n=A(x*1.2,1,z*.9);n/=np.linalg.norm(n);bs=P-n*.03
        if col=='Coral3':
            for a in range(3):o=bs+A(np.cos(a*2.1),0,np.sin(a*2.1))*.045*s;p.c(tuple(o),tuple(o+n*(.12+.05*a)*s),.036*s,.044*s,col,'body','coral',.01,False);p.stud(tuple(o+n*(.12+.05*a)*s),tuple(n),(.026*s,.026*s,.008),'Dark','body',.2,m=False,g='coral')
        else:
            t=bs+n*.13*s;p.c(tuple(bs),tuple(t),.040*s,.034*s,col,'body','coral',.02,False)
            for a in range(4):d=A(np.cos(a*1.57+.5)*.75,1,np.sin(a*1.57+.5)*.75);d/=np.linalg.norm(d);u=t+d*.13*s;p.c(tuple(t),tuple(u),.030*s,.026*s,col,'body','coral',.02,False);p.c(tuple(u),tuple(u+A(d[0]*.3,1,d[2]*.3)*.07*s),.026*s,.022*s,col,'body','coral',.02,False)
    p.bone('f','body',(.32*f,Y-.05,.28*f),True);p.t([(.28*f,Y-.05,.27*f),(.45*f,Y-.07,.34*f)],[.085,.075],'Main','f',k=.04);p.add_flat(A(.38*f,Y-.07,.36*f),A(.86*f,Y-.16,.10*f),.120*f,.036,'Main','f','skin');p.pr[-1].k=.05;p.bone('b','body',(.24*f,Y-.06,-.36*f),True);p.add_flat(A(.20*f,Y-.06,-.36*f),A(.46*f,Y-.13,-.64*f),.095*f,.034,'Main','b','skin');p.bone('tail','body',(0,Y-.05,-.44*f));p.c((0,Y-.05,-.42*f),(0,Y-.09,-.62*f),.050,.012,'Main','tail',k=.03)
    for n,L in(('f',((.52,-.075,.31),(.63,-.095,.25),(.73,-.12,.19))),('b',((.30,-.075,-.47),(.37,-.09,-.55)))):
        for x,y,z in L:p.stud((x*f,Y+y,z*f),(0,1,0),(.036*f,.030*f,.007),'Spot',n)
    for x,y in((0,1),(.45,.9)):p.stud(hc,(x,y,-.1),(.032,.032,.008),'Spot','head')
    p.seat=(-.0,0)
def otter(p):
    q=quad(p,L=.50,W=.205,D=.200,leg=.23,lr=.072,ur=.105,foot=(.090,.048,.105),neck=(.22,.22),nr=.150,head=(.180,.150,.165),seat=-.04,baby=dict(leg=.72));h=q.hc
    muzzle(p,q,.070,(.100,.066),.045,'Belly',nr=(.042,.030,.022));eyes(p,q,.62,.16,.78,.036,.044);ear(p,h+A(.150,.090,-.045),(.036,.036,.026),(0,20,-50),inn=None);p.paint((0,h[1]-.13,h[2]+.09),(.165,.115,.17),'Belly',only=['Main']);p.paint((0,q.y-q.D*.8,.05),(q.W*.85,q.D*.75,q.L*1.3),'Belly',on=BD);p.paint((0,q.y+.08,q.L*1.10),(q.W*.66,q.D*1.3,.20),'Belly',on=BD,only=['Main'])
    m=q.m;[p.t([tuple(m+A(.070,y,.03)),tuple(m+A(.15,y+.01+dy,.03)),tuple(m+A(.22,y-.02+dy*2,.0))],[.006,.005,.003],'White','head','wh',.002) for y,dy in((.010,.018),(-.014,0),(-.036,-.016))];p.gh['wh']=.006
    P=tailt(p,q,[(0,-.03,.04),(0,-.12,-.22),(0,-.16,-.46),(0,-.10,-.68),(0,.0,-.84)],[.130,.110,.090,.066,.030])
    for z,a in((.62,.55),(.34,.62),(.05,.66),(-.25,.64),(-.55,.58)):p.stud((0,q.y,z*q.L),(np.sin(a*1.35),np.cos(a*1.35),0),(.030,.062*p.m(1,.85),.012),'Glow','body',.2)
    for z in(.55,.22,-.12,-.46,-.80):p.stud((0,q.y,z*q.L),(0,1,0),(.030,.040,.012),'Glow2','body',.2)
    for i in(1,2,3):p.stud(P[i],(0,1,0),(.030-.003*i,.042-.004*i,.012),'Glow','tail' if i<3 else 'tip',.2)
    p.stud(h,(.95,-.10,.10),(.028,.040,.010),'Glow','head',.2);p.stud(h,(0,1,.25),(.026,.040,.010),'Glow2','head',.2)
    for n,z in(('f',.72),('b',-.74)):
        for x in(-.045,0,.045):p.c((q.X+x*p.m(1,.9),.032,z*q.L+.09*p.m(1,.9)),(q.X+x*1.35*p.m(1,.9),.024,z*q.L+.165*p.m(1,.9)),.032,.026,'Main',n,'skin',.02)
PETS=[
('sky','whale','Cloud whale','Small, soft and floaty','Drifts between islands',whale,'float',dict(Main='#6fa9e0',Belly='#eef7ff',Line='#b9d6ee',Cloud='#ffffff',Cheek='#f5a8b0')),
('sky','ram','Storm ram','Thunder clouds for wool','Jumps from rock to rock',ram,'walk',dict(Main='#7f8fb8',Wool2='#a3b2d6',Face='#3a4060',Hoof='#e8b53a',Horn='#f0c04a',Horn2='#b8801f',Bolt='#ffe04a',Gold='#ffd23a',Nose='#1c2034')),
('sky','manta','Wind manta','Swirls of wind on its wings','Glides on the breeze',manta,'float',dict(Main='#3f7fc4',Belly='#eaf6ff',Tip='#2a4f94',Swirl='#bfe8ff')),
('sea','seahorse','Giant seahorse','Holds on with its curly tail','Bouncy and quick',seahorse,'swim',dict(Main='#ff9a4a',Belly='#ffe3a8',Line='#f0b060',Fin='#e8487a',Dark='#7a3a2a',Cheek='#f0605a')),
('sea','turtle','Reef turtle','Coral grows on its shell','Calm, dives very deep',turtle,'swim',dict(Main='#6cc08a',Belly='#f3e6b0',Shell='#2f8f86',Seam='#1c5f64',Rim='#e0c070',Coral='#ff6a7a',Coral2='#ff9f43',Coral3='#a868d8',Spot='#3f9a74',Dark='#5a2f80',Cheek='#f5a08a')),
('sea','otter','Glow otter','Stripes that shine in deep water','Spins through water, runs on land',otter,'walk',dict(Main='#2f5470',Belly='#d6ecec',Glow='#4ff0e0',Glow2='#a8fff0',White='#eefcff',Nose='#13202c')),
]
