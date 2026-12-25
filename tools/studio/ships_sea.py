"""The five submarines of the Undersea realm. They ride half out of the water."""
from ship import *
from ships_sky import prop,lift
N=dict(Hull='#2f8f9a',Deck='#e0c088',Rail='#e8b04a',Trim='#7a5236',Mast='#8a5f3a',Iron='#4f6672',Brass='#e8ab3a',Dark='#141c24',Glow='#ffe79a',Rope='#e0cfa0',Flag='#ff6f61',Glass='#8fe3f2',White='#ffffff',Coral='#ff6f61',Coral2='#ff9ec0',Weed='#4fae6a',Shell='#fbd0bc',Shell2='#f59fa8',Pearl='#fff8f0',Star='#ffb03a',Barrel='#a8703f')
def port(b,c,n,r=.05):   # a round window with a thick ring and bolts
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);x/=np.linalg.norm(x);y=np.cross(n,x);rod(b,'Brass',[c+(x*C(a)+y*S(a))*r*1.12 for a in np.linspace(0,2*np.pi,21)],r*.27,.0062);b.ball(c+n*r*.05,(r*1.02,r*1.02,r*.30),'Glass',n,m=20);b.ball(c+n*r*.29+(y*.42-x*.38)*r,(r*.20,r*.20,r*.08),'White',n,m=8);[b.ball(c+(x*C(a)+y*S(a))*r*1.14+n*r*.22,(r*.12,)*3,'Iron',n,m=6) for a in np.arange(6)*np.pi/3]
def periscope(b,x,z,y0,h,r=.022):rod(b,'Iron',[V(x,y0,z),V(x,y0+h,z)],r,.0062);rod(b,'Brass',[V(x,y0+h*.45,z),V(x,y0+h*.52,z)],r*1.4,.0058);rod(b,'Iron',[V(x,y0+h-.01,z),V(x+.025,y0+h+.035,z),V(x+.09,y0+h+.040,z)],[r*1.05,r*1.4,r*1.5],.0060);b.ball((x+.095,y0+h+.040,z),(r*1.35,r*1.35,r*.7),'Glass',(1,0,0),m=14)
def screw(b,x,y,r,sl='Brass'):   # the propeller at the back, inside a ring
    prop(b,(x,y,0),(-1,0,0),r*.92,sl,4);rod(b,'Iron',[V(x+.02,y+C(a)*r*1.04,S(a)*r*1.04) for a in np.linspace(0,2*np.pi,27)],r*.11,.0068);[rod(b,'Iron',[V(x+.16,y+C(a)*r*.25,S(a)*r*.25),V(x+.02,y+C(a)*r,S(a)*r)],r*.07,.0058) for a in(.78,2.36,3.93,5.5)]
def coral(b,c,s,sl='Coral',seed=1,n=5,up=(0,1,0)):   # a small branching coral
    q=np.random.RandomState(seed);c=V(*c);up=V(*up);up/=np.linalg.norm(up)
    for i in range(n):a=i*2.4+q.rand();o=c+V(C(a),0,S(a))*.018*s;m=o+(up*.55+V(C(a),0,S(a))*.32)*.10*s;t=m+(up*.7+V(C(a+1),0,S(a+1))*.3)*(.07+.06*q.rand())*s;rod(b,sl,[c,m,t],[.020*s,.017*s,.013*s],.0060);b.ball(t,(.017*s,)*3,sl,m=8)
def star(b,c,n,r,sl='Star'):
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(n,V(.1,1,.2));x/=np.linalg.norm(x);y=np.cross(n,x);b.add(lambda p:(lambda u,w,d:(np.maximum(np.hypot(u,w)-r*(.62+.38*C(np.arctan2(w,u)*5)),abs(d)-r*.22*(1.15-np.hypot(u,w)/r))*.6))((p-c)@x,(p-c)@y,(p-c)@n),c-r*1.15,c+r*1.15,sl,.0060,None,.3)
def railing(b,L,y,h=.10,sl='Brass'):   # posts and a rail around a deck; L holds (x,z)
    P=[V(x,y+h,z) for x,z in L];rod(b,sl,P+[P[0]],.011,.0058);[rod(b,sl,[V(x,y-.01,z),V(x,y+h,z)],.009,.0054) for x,z in L]
def oval(rx,rz,cx=0,n=14,e=.7):return [(cx+rx*np.sign(C(a))*abs(C(a))**e,rz*np.sign(S(a))*abs(S(a))**e) for a in np.linspace(0,2*np.pi,n+1)[:-1]]
def torpedo(b,c,s=1):c=V(*c);rod(b,'Iron',[c-V(.16*s,0,0),c+V(.14*s,0,0)],.040*s,.0064);b.ball(c+V(.14*s,0,0),(.040*s,.040*s,.075*s),'Coral',(1,0,0),m=14);[fin(b,'Brass',c-V(.10*s,0,0),c-V(.20*s,0,0)+V(0,C(a),S(a))*.055*s,.026*s,.007,(0,-S(a),C(a)),.5) for a in np.arange(4)*1.571+.78]
def gun(b,x,y,z,s,r=.038):cannon(b,x,y,z,s,r,.15,'Iron')
def barrelsub():
    b=Bag();R=lambda x:.265*(1-.40*(x/.56)**2);f=lambda p,g=0:np.maximum(np.hypot(p[...,1]-.06,p[...,2])-R(p[...,0])-g,abs(p[...,0])-.54);hole=lambda p:np.maximum(np.hypot(p[...,0]+.05,p[...,2])-.135,.14-p[...,1])
    b.add(lambda p:cut(f(p)+.0065*np.clip(1-abs(S(np.arctan2(p[...,2],p[...,1]-.06)*8))*4,0,1)*np.clip((.53-abs(p[...,0]))*60,0,1),hole(p),.004),(-.57,-.23,-.29),(.57,.35,.29),'Barrel',.0088,None,.3)
    for x in(-.42,-.23,.23,.42):b.add(lambda p,x=x:np.maximum(np.maximum(f(p,.014),-f(p,-.012)),abs(p[...,0]-x)-.026),(x-.04,-.24,-.30),(x+.04,.36,.30),'Iron',.0078,None,.3)
    rod(b,'Brass',[V(-.05+C(a)*.142,.325,S(a)*.142) for a in np.linspace(0,2*np.pi,25)],.026,.0068);L=V(-.255,.42,0);b.add(lambda p:(lambda q:np.maximum(np.hypot(q[...,1],q[...,2])-.130,abs(q[...,0])-.016))((lambda d:np.stack([d[...,0]*C(.35)+d[...,1]*S(.35),-d[...,0]*S(.35)+d[...,1]*C(.35),d[...,2]],-1))(p-L)),L-.15,L+.15,'Hull',.0070,None,.3);b.ball(L+V(-.02,-.005,0),(.028,)*3,'Brass')
    for s in(-1,1):port(b,(.10,.10,s*.258),(0,.15,s),.056);fin(b,'Hull',(-.02,.0,s*.22),(-.20,-.02,s*.46),.070,.013,(0,1,0),.6)
    port(b,(.548,.075,0),(1,0,0),.082);[b.ball((.545,.08+.03,s*.135),(.022,)*3,'Star',(1,0,0),m=10) for s in(-1,1)]
    fin(b,'Hull',(-.42,.20,0),(-.60,.42,0),.080,.013,(0,0,1),.6);rod(b,'Iron',[V(-.52,.05,0),V(-.62,.05,0)],[.050,.034],.0060);prop(b,(-.64,.05,0),(-1,0,0),.17,'Brass',4);periscope(b,.22,0,.27,.30);flag(b,'Flag',-.44,.66,.13);rod(b,'Mast',[V(-.44,.26,0),V(-.44,.72,0)],.010,.0056);star(b,(.36,.275,.075),(.1,1,.35),.055);return b
def clam():
    b=Bag();c=V(0,.10,0);an=lambda p:np.arctan2(p[...,2],p[...,0]+.60);rb=lambda p:.018*C(an(p)*17)
    sh=lambda p,up:(np.sqrt(((p[...,0])/.62)**2+(p[...,2]/.52)**2+((p[...,1]-.10)/(.36 if up else .30))**2+1e-9)-1)*.34+rb(p)*np.clip((p[...,0]+.62)*2.2,0,1)
    zg=lambda p:.028*C(an(p)*17)*np.clip((p[...,0]+.5)*2,0,1)
    b.add(lambda p:cut(np.maximum(sh(p,0),p[...,1]-.17-zg(p)),np.maximum(sh(p,0)+.075-rb(p)*.5,.02-p[...,1]),.006),(-.67,-.26,-.57),(.67,.25,.57),'Shell2',.0104,None,.26)
    b.add(lambda p:np.maximum(abs(p[...,1]-.045)-.018,(np.sqrt((p[...,0]/.53)**2+(p[...,2]/.43)**2+1e-9)-1)*.4),(-.56,.01,-.46),(.56,.08,.46),'Deck',.0086,None,.26);b.add(lambda p:(np.sqrt((np.sqrt((p[...,0]/.585)**2+(p[...,2]/.485)**2+1e-9)-1)**2*.27+((p[...,1]-.155-zg(p)*.9)**2))-.026)*.85,(-.65,.08,-.55),(.65,.24,.55),'Shell',.0088,None,.28)
    # the top shell is open like a hood
    A=.92;hx=V(-.55,.14,0);inv=lambda p:(lambda d:np.stack([d[...,0]*C(A)+d[...,1]*S(A)+hx[0],-d[...,0]*S(A)+d[...,1]*C(A)+hx[1],d[...,2]],-1))(p-hx);b.add(lambda p:(lambda q:cut(np.maximum(sh(q,1),.10+zg(q)-q[...,1]),sh(q,1)+.055-rb(q)*.4,.005))(inv(p)),(-1.00,.06,-.57),(.42,1.22,.57),'Shell2',.0112,None,.24);b.add(lambda p:(lambda q:np.maximum(np.maximum(sh(q,1)+.050-rb(q)*.4,-sh(q,1)-.068+rb(q)*.4),.115+zg(q)-q[...,1]))(inv(p)),(-1.00,.06,-.57),(.42,1.22,.57),'Shell',.0104,None,.26)
    for z in(-.16,0,.16):rod(b,'Brass',[V(-.62,.10,z-.045),V(-.62,.10,z+.045)],.050,.0066)
    b.ball((-.27,.265,0),(.200,)*3,'Pearl',m=32);b.ball((-.18,.352,.120),(.036,.036,.014),'White',(.45,.5,.75),m=12);puffs(b,'Coral2',[(-.27+.20*C(a),.085,.20*S(a),.062) for a in np.arange(8)*.785],.02,.0082)
    for s in(-1,1):
        for x in(.28,-.02,-.30):zz=.52*np.sqrt(max(0,1-(x/.62)**2-.10));port(b,(x,.0,s*(zz-.0)),(x*.6,-.12,s),.050)
        gun(b,.05,.215,s*.44,s,.044);fin(b,'Hull',(-.30,-.02,s*.42),(-.62,-.04,s*.74),.105,.015,(0,1,0),.6);[b.ball(o,(.040,.052,.040),'White',m=16) or b.ball(o+V(.026,.008,s*.012),(.018,.028,.018),'Dark',(1,.1,s*.3),m=10) for o in(V(.545,.285,s*.14),)];rod(b,'Shell2',[V(.50,.16,s*.13),V(.535,.25,s*.14)],[.028,.020],.0060)
    screw(b,-.84,.02,.17);rod(b,'Iron',[V(-.58,.02,0),V(-.80,.02,0)],[.060,.036],.0064);periscope(b,.12,-.24,.05,.52,.024);wheel(b,(.20,.18,.0),.050);coral(b,(.34,.06,-.20),.9,'Coral',3);coral(b,(-.02,.06,-.32),.8,'Star',5);return b
def cruiser():
    b=Bag();f=lambda p:sm(.05,ell(p,(.02,.05,0),(.78,.235,.265)),cone(p,(-.45,.06,0),(-.92,.10,0),.200,.060));b.add(lambda p:f(p)+.006*np.clip(1-abs(S(p[...,0]*np.pi/.19))*6,0,1),(-.99,-.20,-.29),(.82,.31,.29),'Hull',.0106,None,.26)
    b.add(lambda p:np.maximum(f(p)-.009,abs(p[...,1]-.07-.012*S(p[...,0]*14))-.026),(-1.0,.02,-.30),(.83,.13,.30),'Coral',.0088,None,.28);b.add(lambda p:np.maximum(f(p)-.011,.0+abs(p[...,1]-.108-.012*S(p[...,0]*14))-.008),(-1.0,.07,-.30),(.83,.15,.30),'Brass',.0084,None,.3)
    b.add(lambda p:np.maximum(abs(p[...,1]-.275)-.016,(np.sqrt((abs((p[...,0]-.04)/.56)**3+(abs(p[...,2])/.200)**3+1e-9)**(2/3))-1)*.2),(-.55,.24,-.23),(.63,.31,.23),'Deck',.0082,None,.28);railing(b,oval(.55,.195,.04,18),.285,.085)
    # the tower
    t=lambda p,g=0:(np.sqrt(((p[...,0]+.16-.10*(p[...,1]-.3))/.200)**2+(p[...,2]/.125)**2+1e-9)-1)*.125-g;b.add(lambda p:np.maximum(t(p),abs(p[...,1]-.43)-.155),(-.40,.26,-.15),(.12,.60,.15),'Hull',.0084,None,.27);b.add(lambda p:np.maximum(t(p,.018),abs(p[...,1]-.590)-.016),(-.42,.56,-.17),(.14,.62,.17),'Brass',.0072,None,.3);[port(b,(-.15+x,.46,s*.122),(0,0,s),.040) for s in(-1,1) for x in(-.085,.065)];port(b,(.055,.46,0),(1,0,0),.045)
    periscope(b,-.10,.04,.60,.30);periscope(b,-.22,-.04,.60,.20,.018);rod(b,'Mast',[V(-.32,.59,0),V(-.32,.95,0)],.011,.0056);flag(b,'Flag',-.32,.91,.17)
    fin(b,'Coral',(-.62,.18,0),(-.98,.50,0),.120,.014,(0,0,1),.6);fin(b,'Coral',(-.62,-.02,0),(-.92,-.20,0),.080,.014,(0,0,1),.6);screw(b,-1.02,.09,.165)
    for s in(-1,1):
        [port(b,(x,.155,s*(.265*np.sqrt(1-((x-.02)/.78)**2-((.155-.05)/.235)**2)+.004)),(0,.50,s),.042) for x in(-.30,-.06,.18,.42)];fin(b,'Coral',(.34,.0,s*.22),(.16,-.03,s*.50),.085,.014,(0,1,0),.6);fin(b,'Coral',(-.60,.06,s*.12),(-.94,.05,s*.38),.090,.014,(0,1,0),.6);torpedo(b,(.10,-.04,s*.335),1.05);[gun(b,q,.335,s*.165,s,.034) for q in(.16,.34)]
        b.ball((.655,.150,s*.120),(.052,)*3,'Glow',(1,.2,s*.6),m=18);rod(b,'Brass',[V(.665,.155,s*.125)+V(-.35*S(a)*.0+.0,C(a)*.055,0)+V(-s*0-.032*S(a)*.8,0,s*.045*S(a)) for a in np.linspace(0,2*np.pi,19)],.012,.0058)
    # a branch of coral as the figurehead, and more on the hull
    [coral(b,(.74,.12,0),1.5,'Coral',7,7,(1,.55,0))];coral(b,(.50,.27,.10),1.0,'Coral2',2);coral(b,(-.46,.24,-.10),1.2,'Star',4);coral(b,(-.50,.23,.09),1.0,'Coral2',9);star(b,(.44,.262,-.115),(.1,1,-.4),.060);wheel(b,(.10,.41,0),.044);return b
def palace():
    b=Bag();f=lambda p:sm(.06,ell(p,(0,.02,0),(.80,.25,.40)),cone(p,(-.50,.04,0),(-.90,.08,0),.21,.075));b.add(lambda p:f(p)-.004*C(p[...,0]*60)*C(np.arctan2(p[...,2],p[...,1]-.02)*14),(-.98,-.24,-.43),(.84,.30,.43),'Hull',.0112,None,.25)
    for x in(-.56,-.28,.28,.56):b.add(lambda p,x=x:np.maximum(f(p)-.014,abs(p[...,0]-x)-.018),(x-.03,-.25,-.44),(x+.03,.31,.44),'Brass',.0084,None,.3)
    b.add(lambda p:np.maximum(abs(p[...,1]-.245)-.022,(np.sqrt((abs((p[...,0]-.0)/.60)**3+(abs(p[...,2])/.375)**3+1e-9)**(2/3))-1)*.36),(-.63,.21,-.40),(.63,.28,.40),'Deck',.0088,None,.26);railing(b,oval(.585,.360,0,22),.26,.080)
    # a palace of shell and pearl inside a dome of golden ribs
    c=V(-.16,.26,0);R=.345
    for a in np.arange(4)*np.pi/4+.39:rod(b,'Brass',[c+V(C(a)*C(t)*R,S(t)*R*1.72,S(a)*C(t)*R) for t in np.linspace(0,np.pi,25)],.0125,.0066)
    for t in(.02,.78):rod(b,'Brass',[c+V(C(a)*C(t)*R,S(t)*R*1.72,S(a)*C(t)*R) for a in np.linspace(0,2*np.pi,29)],.013,.0066)
    b.ball(c+V(0,R*1.72+.045,0),(.055,)*3,'Pearl',m=20);[fin(b,'Brass',c+V(0,R*1.72+.02,0),c+V(.10*C(a),R*1.72+.085,.10*S(a)),.030,.009,(-C(a)*.5,1,-S(a)*.5),.6) for a in np.arange(6)*1.047]
    def tw(x,z,h,r,roof2):
        o=c+V(x,0,z);b.add(lambda p:np.maximum(np.hypot(p[...,0]-o[0],p[...,2]-o[2])-r*(1.05-.15*(p[...,1]-o[1])/h),abs(p[...,1]-o[1]-h/2)-h/2),o-V(r*1.2,.01,r*1.2),o+V(r*1.2,h+.01,r*1.2),'Shell',.0070,None,.28);rod(b,'Brass',[o+V(C(a)*r*1.1,h,S(a)*r*1.1) for a in np.linspace(0,2*np.pi,17)],.012,.0058)
        f2=lambda p:(lambda y,q:np.maximum((q-r*1.18*np.clip(1-y/(r*2.4),0,1)**.75-.006*S(y*110+np.arctan2(p[...,2]-o[2],p[...,0]-o[0])))*.7,-y))(p[...,1]-o[1]-h,np.hypot(p[...,0]-o[0],p[...,2]-o[2]));b.add(f2,o+V(-r*1.3,h-.01,-r*1.3),o+V(r*1.3,h+r*2.5,r*1.3),roof2,.0066,None,.3);b.ball(o+V(0,h+r*2.42,0),(r*.22,)*3,'Pearl',m=10)
        for a in(0,1.571,3.1416,4.712):b.ball(o+V(C(a)*r*.98,h*.66,S(a)*r*.98),(r*.28,r*.42,r*.12),'Glow',(C(a),0,S(a)),m=12)
    tw(0,0,.27,.120,'Coral');[tw(x,z,h,.062,('Coral2','Star')[i%2]) for i,(x,z,h) in enumerate(((.200,.0,.19),(-.200,.0,.21),(0,.200,.19),(0,-.200,.21)))]
    # a seahorse at the bow
    P=smooth([(.66,.10,0),(.86,.20,0),(.93,.42,0),(.86,.62,0),(.95,.80,0)],30);rr=np.interp(np.linspace(0,1,30),[0,.45,.75,1],[.105,.105,.075,.080]);tr=cKDTree(np.array(P));b.add(lambda p:(lambda d,j:(d-rr[j]).reshape(p.shape[:-1]))(*tr.query(p.reshape(-1,3)))+.006*C(p[...,1]*85+p[...,0]*30),*box(P,.13),'Horse',.0082,None,.26);k=V(.98,.84,0);b.add(lambda p:sm(.025,ell(p,k,(.098,.082,.075)),cone(p,k+V(.05,-.02,0),k+V(.205,-.07,0),.044,.030),ell(p,k+V(.215,-.072,0),(.026,.038,.036))),k-V(.12,.13,.10),k+V(.26,.11,.10),'Horse',.0072,None,.28)
    for s in(-1,1):b.ball(k+V(.030,.018,s*.066),(.026,)*3,'White',(0,0,s),m=16);b.ball(k+V(.038,.020,s*.084),(.014,.018,.010),'Dark',(.3,0,s),m=10);fin(b,'Coral',(.82,.42,s*.06),(.66,.52,s*.22),.070,.011,(.3,.4,s),.6)
    [fin(b,'Coral',V(*P[i])+V(-.06,.01,0),V(*P[i])+V(-.175,.055,0),.034,.011,(0,0,1),.6) for i in range(9,28,4)];[fire(b,'Brass',k+V(-.03+.03*i,.06,0),k+V(-.07+.045*i,.17-.01*abs(i-1),0),.022,g=.0058) for i in range(3)]
    fin(b,'Coral',(-.62,.18,0),(-1.02,.56,0),.140,.015,(0,0,1),.6);screw(b,-1.02,.07,.185)
    for s in(-1,1):
        [port(b,(x,.10,s*(.40*np.sqrt(1-(x/.80)**2-.105)+.006)),(0,.22,s),.050) for x in(-.42,-.14,.14,.42)];fin(b,'Coral',(-.48,.0,s*.30),(-.88,-.02,s*.66),.130,.015,(0,1,0),.6);fin(b,'Coral',(.42,.0,s*.30),(.22,-.03,s*.62),.100,.015,(0,1,0),.6);[gun(b,q,.315,s*.335,s,.038) for q in(.20,.40)]
        coral(b,(-.52,.25,s*.20),1.3,('Coral','Star')[s>0],3+s);coral(b,(.50,.25,s*.17),1.0,'Coral2',6+s);lantern2(b,(.27,.42,s*.30),.9)
    periscope(b,.50,0,.25,.42);wheel(b,(.36,.38,0),.048);return b
def shark():
    b=Bag();mx=lambda p:np.maximum(.60-p[...,0],p[...,1]-.135-.10*(p[...,0]-.60))   # the open mouth
    body=lambda p:sm(.09,ell(p,(.10,.14,0),(.80,.30,.36)),ell(p,(.72,.20,0),(.42,.225,.285)),cone(p,(-.45,.14,0),(-1.02,.20,0),.225,.075))
    seam=lambda p:.0065*np.clip(1-np.minimum(abs(S((p[...,0]+.05)*np.pi/.27))*7,abs(p[...,1]-.27)*70),0,1)
    b.add(lambda p:np.maximum(cut(body(p)+seam(p),mx(p),.012),.0+(.07+.03*S(p[...,0]*7))-p[...,1]),(-1.10,-.20,-.40),(1.18,.48,.40),'Skin2',.0114,None,.24)
    b.add(lambda p:np.maximum(cut(body(p)-.007,mx(p),.012),p[...,1]-.085-.03*S(p[...,0]*7)),(-1.10,-.20,-.41),(1.18,.16,.41),'Belly',.0108,None,.25);b.add(lambda p:np.maximum(body(p)+.022,abs(p[...,1]-.150-.10*(p[...,0]-.60))-.024),(.56,.08,-.34),(1.14,.26,.34),'Mouth',.0088,None,.28)
    h=V(.60,.045,0);u=V(C(.24),-S(.24),0);w=V(S(.24),C(.24),0);jw=lambda p,g=0:(lambda q:np.maximum(ell(q,(.09,0,0),(.385-g,.115,.255-g)),q[...,1]))(np.stack([(p-h)@u,(p-h)@w,p[...,2]],-1));b.add(jw,(.22,-.24,-.28),(1.10,.16,.28),'Belly',.0092,None,.27);b.add(lambda p:jw(p-w*.012,.045),(.22,-.24,-.28),(1.10,.16,.28),'Mouth',.0088,None,.28)
    for a in np.linspace(-1.25,1.25,12):
        o=V(.72+.385*C(a),0,.262*S(a));o[1]=.150+.10*(o[0]-.60);b.add(lambda p:cone(p,o,o-V(0,.090 if abs(a)<.9 else .066,0),.029,.004),o-V(.04,.12,.04),o+V(.04,.04,.04),'White',.0064,None,.3)
    for a in np.linspace(-1.05,1.05,9):o=h+u*(.09+.345*C(a))+V(0,0,.225*S(a));b.add(lambda p:cone(p,o-w*.01,o+w*.072,.025,.004),o-V(.05,.04,.04),o+V(.06,.10,.04),'White',.0064,None,.3)
    for s in(-1,1):
        o=V(.72,.315,s*.232);d=V(.50,.15,s*.85);d/=np.linalg.norm(d);b.ball(o,(.060,)*3,'Brass',d,m=18);b.ball(o+d*.022,(.050,)*3,'Glow',d,m=18);b.ball(o+d*.060,(.017,.034,.018),'Dark',d,m=14);rod(b,'Skin2',[o+V(.070,.035,-s*.015),o+V(.020,.068,s*.018),o+V(-.070,.058,s*.022)],[.022,.030,.018],.0064);b.ball((1.075,.265,s*.085),(.016,.012,.016),'Dark',(1,.3,s*.5),m=8)
        for i in range(3):x=.44-.055*i;rod(b,'Dark',[V(x+.012,.27,s*(.338-.004*i)),V(x-.006,.20,s*(.352-.002*i)),V(x+.008,.13,s*(.352-.002*i))],.0095,.0056)
        [port(b,(x,.215,s*(.36*np.sqrt(1-((x-.10)/.80)**2-.0625)+.004)),(0,.24,s),.052) for x in(.18,-.05,-.28)];fin(b,'Skin2',(.34,.06,s*.28),(-.06,-.08,s*.78),.150,.022,(0,1,s*.25),.7,g=.0076);fin(b,'Skin2',(-.52,.10,s*.14),(-.76,.05,s*.40),.080,.016,(0,1,s*.2),.65)
        [gun(b,q,.465,s*.200,s,.042) for q in(.22,.02)];torpedo(b,(.02,-.02,s*.44),1.2);rod(b,'Iron',[V(.02,-.0,s*.32),V(.02,-.02,s*.42)],.018,.0058)
    # deck, and a tower shaped like a back fin
    b.add(lambda p:np.maximum(abs(p[...,1]-.425)-.018,(np.sqrt((abs((p[...,0]-.08)/.46)**3+(abs(p[...,2])/.225)**3+1e-9)**(2/3))-1)*.2),(-.42,.39,-.25),(.58,.46,.25),'Deck',.0084,None,.27);railing(b,oval(.45,.215,.08,18),.44,.085)
    tf=lambda p,g=0:(lambda h:np.maximum(np.maximum((np.sqrt(((p[...,0]+.18+.30*h**1.6)/(.215*(1-.80*h)+.01))**2+(p[...,2]/(.125*(1-.72*h)+.004))**2+1e-9)-1)*.085,.40-p[...,1]),p[...,1]-1.06)-g)(np.clip((p[...,1]-.42)/.66,0,1.05));b.add(tf,(-.64,.38,-.15),(.08,1.09,.15),'Skin2',.0094,None,.26);b.add(lambda p:np.maximum(tf(p,.010),abs(p[...,1]-.70)-.014),(-.66,.67,-.16),(.10,.73,.16),'Brass',.0078,None,.3)
    [port(b,(-.215,.575,s*.108),(0,.1,s),.046) for s in(-1,1)];port(b,(.018,.565,0),(1,.2,0),.045);periscope(b,-.24,.0,.80,.32,.022);rod(b,'Mast',[V(-.38,.90,0),V(-.38,1.26,0)],.011,.0056);flag(b,'Flag',-.38,1.21,.19)
    fin(b,'Skin2',(-.86,.24,0),(-1.30,.80,0),.155,.024,(0,0,1),.65,g=.0078);fin(b,'Skin2',(-.90,.14,0),(-1.20,-.16,0),.115,.022,(0,0,1),.65,g=.0076);screw(b,-1.17,.20,.180);wheel(b,(.12,.56,0),.048);return lift(b,.07)
one=lambda x,y,z,w,t=1.3:('sea','starter','Quiff','Happy','#e8b088','#3a2a4a',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='diver':('sea',k,'Side sweep','Big smile','#a9704a','#1f1a1c',x,y,z,t,w)
SHIPS=[('starter','Barrel Sub','A wooden barrel with a window, a propeller and room for one.',(1,1,1,1),.80,barrelsub,N,[one(-.05,.16,.0,.27)]),
 ('clam','Clam Sub','A giant clam that carries a pearl. The top shell closes when it dives.',(4,2,4,3),.92,clam,N,[two(.10,.065,.20,.24),one(.37,.065,.03,.24)]),
 ('cruiser','Coral Cruiser','Long and quick, with torpedoes on the sides and coral growing on top.',(4,6,6,5),1.0,cruiser,N,[two(.18,.29,.06,.20,k='coral'),one(.40,.29,-.03,.20)]),
 ('palace','Palace Sub','A palace of shells rides inside a golden dome, with a seahorse in front.',(7,7,6,8),1.1,palace,{**N,'Hull':'#1f6f8f','Horse':'#ffb84a','Shell':'#fff0e4'},[two(.27,.265,.12,.20,k='king'),one(.42,.265,-.12,.20)]),
 ('shark','Giant Shark','A huge metal shark with a mouth full of teeth. Its back fin is the tower.',(10,9,10,10),1.12,shark,{**N,'Skin2':'#4f7390','Belly':'#eaf1f5','Mouth':'#b8324a'},[two(.24,.51,.09,.20,k='shark'),one(.42,.51,-.03,.20)])]
if __name__=='__main__':publish_ships(SHIPS,'sea')
