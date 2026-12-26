"""The five ships of the Volcano forge"""
from ship import *
N=dict(Hull='#4a4248',Deck='#8a6a54',Rail='#6b7078',Trim='#3a3034',Mast='#5a463e',Iron='#59606b',Brass='#d9973a',Dark='#171316',Glow='#ffd060',Rope='#c9a878',Flag='#e8542a',Sail='#f0dcc0',Emblem='#e8542a',Rock='#3b353d',Rock2='#544b54',Lava='#ff5414',Fire='#ffb52e',Core='#fff0a0',Coal='#26222a',Steam='#f4ece6',Tire='#2b2830',Paint='#c8432f',Horn='#ecd6b0')
def cells(seed,n,lo,hi):r=np.random.RandomState(seed);tr=cKDTree(V(*lo)+(V(*hi)-V(*lo))*r.rand(n,3));return lambda p:(lambda d:d[:,1]-d[:,0])(tr.query(p.reshape(-1,3),2)[0]).reshape(p.shape[:-1])
def rocky(b,f,e,lo,hi,slot='Rock',w=.030,g=.0100,keep=.27):   # rock with glowing lava in the cracks
    b.add(lambda p:f(p)+.020*np.clip(1-e(p)/w,0,1),lo,hi,slot,g,None,keep);b.add(lambda p:np.maximum(f(p)+.008,e(p)-w*1.1),lo,hi,'Lava',g*.95,None,.30)
def steam(b,x,y,z,s=1,n=4):puffs(b,'Steam',[(x-.055*i*s-.02*i*i*s,y+(.075*i)*s,z+.018*(-1)**i*s,(.045+.017*i)*s) for i in range(n)],.022,.0076)
def stack(b,x,y0,h,r,z=0,sl='Iron',s=1,n=4):
    rod(b,sl,[V(x,y0,z),V(x,y0+h,z)],[r,r*.86],.0074);rod(b,'Brass',[V(x,y0+h*.80,z),V(x,y0+h*.87,z)],r*1.10,.0066);rod(b,sl,[V(x,y0+h-.01,z),V(x,y0+h+.035,z)],[r*1.05,r*1.30],.0070);b.ball((x,y0+h+.035+r*1.1,z),(r*.95,r*.30,r*.95),'Lava');steam(b,x,y0+h+r*2.2+.05,z,s,n)
def gear(b,c,r,sgn=1,slot='Brass',n=9,th=.014):
    c=V(*c);b.add(lambda p:np.maximum(np.maximum(np.hypot(p[...,0]-c[0],p[...,1]-c[1])-r*(1+.10*np.clip(np.cos(np.arctan2(p[...,1]-c[1],p[...,0]-c[0])*n)*3,-1,1)),r*.42-np.hypot(p[...,0]-c[0],p[...,1]-c[1])),abs(p[...,2]-c[2])-th),c-r*1.25,c+r*1.25,slot,.0062,None,.32);[rod(b,slot,[c-V(C(a),S(a),0)*r*.5,c+V(C(a),S(a),0)*r*.5],r*.075,.0056) for a in(0,np.pi/3,2*np.pi/3)];b.ball(c+V(0,0,sgn*th),(r*.18,r*.18,r*.12),'Iron',(0,0,sgn),m=12)
def anvil(b,c,s=1,sl='Iron'):   # the horn points forward
    c=V(*c);b.add(lambda p:(lambda q:sm(.012,boxy(q,(0,-.075,0),(.085,.022,.070),7),cone(q,(0,-.06,0),(0,.01,0),.042,.042),boxy(q,(-.02,.050,0),(.110,.036,.062),7),cone(q*V(1,1,1.0),(.07,.055,0),(.215,.075,0),.044,.010)))((p-c)/s)*s,c-V(.15,.11,.09)*s,c+V(.25,.11,.09)*s,sl,.0066,None,.30)
def hammer(b,a,c,s=1):a,c=V(*a),V(*c);d=(c-a)/np.linalg.norm(c-a);rod(b,'Mast',[a,c],.013*s,.0058);n=np.cross(d,V(0,0,1));n/=np.linalg.norm(n);rod(b,'Iron',[c-n*.065*s,c+n*.065*s],.034*s,.0062);[rod(b,'Brass',[c+n*q*s-n*.007*s,c+n*q*s+n*.007*s],.038*s,.0058) for q in(-.045,.045)]
def coal(b,c,R,h,n=11,seed=2):
    r=np.random.RandomState(seed);c=V(*c)
    for i in range(n):a=i*2.4;q=R*np.sqrt(i/n)*.9;o=c+V(C(a)*q,h*(1-(q/R)**2)*.9,S(a)*q);k=.030+.014*r.rand();hot=i%4==1;gem(b,'Lava' if hot else 'Coal',o-V(k*.7,k*.4,0),o+V(k*1.1,k*1.0*r.rand(),k*(r.rand()-.5)*2),k)
flame=lambda sc=1:(lambda z,y:np.minimum(np.maximum(np.hypot(z/sc,(y/sc+.06)*.92)-.135*np.clip(1.15-(y/sc+.06)*1.2,0,1.2),-9),np.maximum(abs(z/sc+.045*S(y/sc*14))-.085*np.clip(1-(y/sc-.0)/.23,0,1)**.8,-y/sc-.02))*sc)
def raft():
    b=Bag()
    for i,z in enumerate((-.225,-.112,0,.112,.225)):   # burnt logs
        L=.50+.05*((i*3)%4)/3;o=V(0,.0,z);b.add(lambda p,o=o,L=L:np.maximum(np.hypot(p[...,1]-o[1],p[...,2]-o[2])-.066-.005*S(p[...,0]*9+i)+.004*np.clip(1-abs(S(np.arctan2(p[...,1],p[...,2]-o[2])*4+p[...,0]*3))*3,0,1),abs(p[...,0])-L),(-L-.02,-.09,z-.09),(L+.02,.09,z+.09),'Hull',.0082,None,.3);[b.ball((s*(L+.001),0,z),(.050,.050,.010),'Lava' if (i+s)%3==0 else 'Deck',(s,0,0),m=14) for s in(-1,1)]
    for x in(-.36,.36):b.add(lambda p,x=x:np.maximum(boxy(p,(x,0,0),(.030,.088,.315),6),-boxy(p,(x,0,0),(.06,.070,.296),6)),(x-.05,-.11,-.34),(x+.05,.11,.34),'Iron',.0070,None,.3);[b.ball((x,.090,z),(.012,.008,.012),'Brass',(0,1,0),m=8) for z in(-.24,-.08,.08,.24)]
    # a glowing pot of coal
    c=V(.33,.17,0);b.add(lambda p:np.maximum(ell(p,c,(.125,.115,.125)),np.maximum(p[...,1]-c[1]-.045,-ell(p,c+V(0,.03,0),(.100,.10,.100)))),c-.15,c+.15,'Iron',.0074,None,.3);rod(b,'Brass',[c+V(C(a)*.112,.045,S(a)*.112) for a in np.linspace(0,2*np.pi,23)],.012,.0060);b.ball(c+V(0,.030,0),(.100,.020,.100),'Lava',(0,0,1));coal(b,c+V(0,.040,0),.085,.040,8);[fire(b,('Lava','Fire','Core')[i],c+V(.0,.05,(i-1)*.03),c+V(-.02+.02*i,.19-.03*i,(i-1)*.045),.036-.006*i,(.02,0,.02)) for i in range(3)]
    x=-.02;rod(b,'Mast',[V(x,.05,0),V(x,.96,0)],[.026,.016],.0064);sail(b,'Sail',x+.028,.36,.44,.54,.11,.84,.011,flame(1.0),sq=7,ragged=.022,patch=[(-.17,-.13,.05,'Brass')]);rod(b,'Mast',[V(x+.015,.800,-.29),V(x+.015,.800,.29)],.014,.006);flag(b,'Flag',x,.97,.13);oar(b,(-.30,.24,.12),(-.46,.03,.44),'Mast');coal(b,(-.40,.085,-.14),.09,.05,7,4);return b
def tug():
    b=Bag();H=hull(b,Hull(L=1.18,W=.70,H=.27,D=.22,bow=.16,stern=.06,lean=.06,e=2.8,tip=.60),planks=.9,rr=.042,wall=.044,deckd=.11);stripe(b,H,'Paint',.17,.050,.012);stripe(b,H,'Brass',.095,.012,.014)
    [b.ball(hugging(H,x,s*.98,s*.981,2,.004)[0],(.013,.013,.010),'Brass',(0,0,s),m=8) for s in(-1,1) for x in np.linspace(-.50,.42,11)]
    anvil(b,(.44,.41,0),1.45);[rod(b,'Rope',[V(.44+q*.10,.29,-.13),V(.44+q*.10,.325,0),V(.44+q*.10,.29,.13)],.012,.0058) for q in(-1,1)]
    for s in(-1,1):   # old tires as bumpers
        for x in(-.36,-.06,.24):o=V(x,.10,s*(H.wide(np.array(x))+.030));rod(b,'Tire',[o+V(C(a)*.070,S(a)*.070,0) for a in np.linspace(0,2*np.pi,19)],.030,.0072);rod(b,'Rope',[o+V(0,.07,0),V(x,H.top(np.array(x)),s*H.wide(np.array(x)))],.008,.0054)
        cannon(b,.10,H.top(np.array(.10))+.015,s*(H.wide(np.array(.10))-.03),s,.050,.18)
    block(b,(-.26,.38,0),(.185,.180,.180),'Paint',8);block(b,(-.26,.575,0),(.225,.022,.215),'Iron',9);window(b,(-.068,.45,.085),(1,0,0),.052);window(b,(-.068,.45,-.085),(1,0,0),.052);[window(b,(-.26,.45,s*.184),(0,0,s),.052,True) for s in(-1,1)];b.add(lambda p:boxy(p,(-.450,.34,0),(.012,.130,.060),4),(-.48,.19,-.08),(-.42,.49,.08),'Trim',.0064,None,.3)
    stack(b,-.30,.58,.34,.075);lantern2(b,(-.08,.66,0),.95);wheel(b,(.02,.36,0),.052);gear(b,(-.26,.29,.19),.070,1);gear(b,(-.26,.29,-.19),.070,-1);x=.16;rod(b,'Mast',[V(x,.16,0),V(x,1.14,0)],[.034,.020],.0068);sail(b,'Sail',x+.03,.60,.42,.62,.13,.84,.012,flame(1.0),sq=7);rod(b,'Mast',[V(x+.015,1.025,-.34),V(x+.015,1.025,.34)],.018,.0062);flag(b,'Flag',x,1.15,.18);return b
def paddle(b,x,y,z,R,w,s):
    for q in(-1,1):o=V(x,y,z+q*w);rod(b,'Paint',[o+V(C(a)*R,S(a)*R,0) for a in np.linspace(0,2*np.pi,29)],.015,.0066);[rod(b,'Paint',[o,o+V(C(a)*R,S(a)*R,0)],.0085,.0058) for a in np.arange(8)*np.pi/4]
    for a in np.arange(8)*np.pi/4:
        d=V(C(a),S(a),0);n=V(-S(a),C(a),0);o=V(x,y,z)+d*R*.94;b.add(lambda p,o=o,d=d,n=n:np.maximum(np.maximum(abs((p-o)@d)-.050,abs((p-o)@n)-.010),abs(p[...,2]-z)-w*1.12),o-V(.07,.07,w*1.3),o+V(.07,.07,w*1.3),'Mast',.0068,None,.3)
    b.ball((x,y,z+s*w*1.05),(.050,.050,.030),'Brass',(0,0,s));rod(b,'Iron',[V(x,y,0),V(x,y,z)],.022,.0062)
def steamer():
    b=Bag();H=hull(b,Hull(L=1.50,W=.52,H=.23,D=.20,bow=.22,stern=.12,lean=.10,e=2.4,tip=.74),planks=.055,rr=.028);stripe(b,H,'Brass',.075,.011,.012)
    for s in(-1,1):paddle(b,-.08,.13,s*.385,.265,.070,s);b.add(lambda p,s=s:np.maximum(np.maximum(abs(np.hypot(p[...,0]+.08,p[...,1]-.13)-.320)-.014,abs(p[...,2]-s*.385)-.105),.20-p[...,1]),(-.43,.18,s*.385-.12),(.27,.48,s*.385+.12),'Iron',.0076,None,.3);rod(b,'Brass',[V(-.08+C(a)*.322,.13+S(a)*.322,s*.488) for a in np.linspace(.24,np.pi-.24,17)],.014,.0062)
    # two decks, two smokestacks and a pilot house
    block(b,(-.24,.30,0),(.285,.120,.170),'Sail',9);block(b,(-.24,.435,0),(.325,.016,.205),'Paint',9);block(b,(-.30,.525,0),(.165,.085,.130),'Sail',9);block(b,(-.30,.625,0),(.200,.016,.165),'Paint',9)
    for s in(-1,1):[window(b,(x,.32,s*.172),(0,0,s),.034) for x in(-.42,.00)];[window(b,(x,.53,s*.132),(0,0,s),.032) for x in(-.37,-.23)];[rod(b,'Brass',[V(x,.45,s*.19),V(x,.50,s*.19)],.006,.0052) for x in np.linspace(-.52,.04,7)];rod(b,'Brass',[V(-.53,.50,s*.19),V(.05,.50,s*.19)],.008,.0054);stack(b,-.02,.44,.50,.044,s*.085,s=.78,n=4);cannon(b,.36,H.top(np.array(.36))+.02,s*(H.wide(np.array(.36))-.03),s,.040,.15);cannon(b,.24,H.top(np.array(.24))+.02,s*(H.wide(np.array(.24))-.03),s,.040,.15)
    window(b,(-.133,.53,0),(1,0,0),.042,True);window(b,(.047,.32,.07),(1,0,0),.036);window(b,(-.527,.32,0),(-1,0,0),.050,True);gear(b,(-.30,.735,0),.085,1);wheel(b,(.14,.33,0),.050)
    x=.30;rod(b,'Mast',[V(x,.10,0),V(x,1.26,0)],[.034,.020],.0068);sail(b,'Sail',x+.03,.52,.58,.78,.16,.88,.012,flame(1.35),sq=7);rod(b,'Mast',[V(x+.015,1.105,-.43),V(x+.015,1.105,.43)],.019,.0062);flag(b,'Flag',x,1.27,.19)
    # hammer figurehead
    hammer(b,(.72,.40,0),(.95,.60,0),1.5);lantern2(b,(-.70,.52,0),.95);crate(b,(.46,.205,.05),.040,r=.3);return b
def forge():
    b=Bag();H=hull(b,Hull(L=1.44,W=.64,H=.29,D=.19,bow=.30,stern=.22,lean=.12,e=2.3,tip=.72),wood='Rock',planks=.9,rr=.036,rail='Iron');e=cells(5,120,(-.85,-.25,-.4),(.85,.7,.4));b.add(lambda p:np.maximum(np.maximum(H.f(p,.007),-H.f(p,-.02)),np.maximum(e(p)-.022,p[...,1]-H.top(p[...,0])+.05)),(-.86,-.22,-.37),(.90,.62,.37),'Lava',.0088,None,.32);stripe(b,H,'Brass',.055,.012,.014)
    # rocks along the waterline
    r=np.random.RandomState(3)
    for s in(-1,1):
        for x in np.linspace(-.60,.52,9):w=H.wide(np.array(x));k=.045+.025*r.rand();gem(b,('Rock','Rock2')[r.rand()>.5],(x,-.03,s*(w-.01)),(x+.08*(r.rand()-.5),.05+.07*r.rand(),s*(w+.065)),k)
    # the furnace: a stone tower with a fire inside
    f=lambda p:(lambda k:boxy(np.stack([(p[...,0]+.42)/k,p[...,1]-.56,p[...,2]/k],-1),(0,0,0),(.215,.240,.230),6))(1+(.56-p[...,1])*.6);e2=cells(8,60,(-.72,.28,-.3),(-.12,.85,.3));mouth=lambda p,k=0:np.maximum(np.minimum(np.hypot(p[...,1]-.53,p[...,2])-.115,np.maximum(abs(p[...,2])-.115,abs(p[...,1]-.45)-.085))-k,-.32-p[...,0])
    b.add(lambda p:np.maximum(f(p)+.012*np.clip(1-e2(p)/.022,0,1),-np.maximum(mouth(p),-.30-p[...,0])),(-.70,.30,-.30),(-.12,.83,.30),'Rock2',.0092,None,.28);block(b,(-.31,.50,0),(.020,.130,.110),'Lava',6);[fire(b,('Fire','Core','Fire')[i],(-.26,.385,(i-1)*.055),(-.24,.56-.03*abs(i-1),(i-1)*.060),.040,(.0,0,.02*(i-1))) for i in range(3)];rod(b,'Brass',[V(-.165,.37,.140),V(-.170,.53,.140)]+[V(-.175,.53+S(a)*.14,C(a)*.14) for a in np.linspace(.2,np.pi-.2,9)]+[V(-.170,.53,-.140),V(-.165,.37,-.140)],.018,.0066)
    block(b,(-.42,.810,0),(.225,.024,.240),'Iron',8);[stack(b,-.48,.82,h,r1,z,s=.8,n=k) for z,h,r1,k in((.10,.22,.060,4),(-.10,.14,.050,3))]
    for s in(-1,1):window(b,(-.42,.58,s*.238),(0,0,s),.050,True);cannon(b,-.02,H.top(np.array(-.02))+.02,s*(H.wide(np.array(-.02))-.04),s,.040,.16);cannon(b,.16,H.top(np.array(.16))+.02,s*(H.wide(np.array(.16))-.04),s,.040,.16)
    # lava pours out of the back
    rod(b,'Iron',[V(-.62,.46,0),V(-.80,.44,0)],[.075,.080],.0070);rod(b,'Lava',[V(-.72,.45,0),V(-.86,.42,0),V(-.93,.26,0),V(-.94,.0,0)],[.052,.060,.056,.070],.0072);[b.ball((-.94+.09*C(a),-.0,.10*S(a)),(.055,.030,.055),('Lava','Fire')[i%2],(0,0,1)) for i,a in enumerate(np.arange(6)*1.047)]
    anvil(b,(.42,.355,0),.95);hammer(b,(.40,.42,.10),(.46,.50,-.02),.8)
    # a ram head of iron at the front
    k=V(.88,.60,0);b.add(lambda p:sm(.03,cone(p,(.68,.42,0),(.82,.56,0),.105,.090),ell(p,k,(.100,.095,.088)),boxy(p,k+V(.105,-.035,0),(.070,.050,.055),3)),(.56,.30,-.13),(1.08,.72,.13),'Iron',.0072,None,.28)
    for s in(-1,1):rod(b,'Horn',smooth([k+V(-.01,.06,s*.07),k+V(-.10,.14,s*.13),k+V(-.17,.03,s*.18),k+V(-.09,-.09,s*.19),k+V(.03,-.05,s*.20),k+V(.02,.03,s*.21)],20),list(np.linspace(.048,.010,20)),.0070);b.ball(k+V(.070,.030,s*.068),(.020,)*3,'Lava',(1,0,s),m=14);rod(b,'Iron',[k+V(.100,.050,s*.045),k+V(.050,.068,s*.082)],[.013,.011],.0056);b.ball(k+V(.172,-.025,s*.024),(.010,.010,.010),'Lava',(1,0,0),m=8)
    x=.16;rod(b,'Mast',[V(x,.10,0),V(x,1.42,0)],[.038,.022],.0070);sail(b,'Sail',x+.035,.62,.60,.86,.18,.88,.013,flame(1.5),sq=7,ragged=.028);rod(b,'Iron',[V(x+.015,1.225,-.47),V(x+.015,1.225,.47)],.022,.0064);[fire(b,'Fire',(x+.015,1.23,s*.46),(x-.01,1.40,s*.49),.036,(.0,0,.02*s)) for s in(-1,1)];flag(b,'Flag',x,1.42,.21);wheel(b,(-.06,.40,0),.050);return b
def turtle():
    b=Bag();H=hull(b,Hull(L=1.06,W=.58,H=.42,D=-.06,bow=.10,stern=.10,lean=.05,e=2.7,tip=.56),planks=.060,rr=.032,deckd=.09,rail='Brass');stripe(b,H,'Lava',.085,.011,.013)
    e=cells(11,46,(-.95,-.1,-.75),(.95,.6,.75));rocky(b,lambda p:np.maximum(ell(p,(-.04,.03,0),(.84,.36,.66)),-.02-p[...,1]),e,(-.92,-.05,-.70),(.84,.42,.70),w=.034,g=.0112);b.add(lambda p:np.sqrt((np.sqrt(((p[...,0]+.04)/.87)**2+(p[...,2]/.69)**2+1e-9)-1)**2*.52+((p[...,1]-.005)**2)*1.3)-.050,(-1.0,-.08,-.80),(.94,.09,.80),'Rock2',.0100,None,.26);b.add(lambda p:ell(p,(-.02,-.07,0),(.78,.13,.60)),(-.84,-.21,-.64),(.80,.08,.64),'Belly',.0110,None,.24)
    # head
    k=V(1.10,.40,0);b.add(lambda p:sm(.06,cone(p,(.72,.06,0),(.96,.26,0),.185,.150),ell(p,k,(.190,.155,.170)),boxy(p,k+V(.165,-.045,0),(.105,.070,.120),2.6)),(.56,-.14,-.22),(1.42,.58,.22),'Skin2',.0092,None,.26);rod(b,'Dark',[k+V(.17,-.075,.128),k+V(.268,-.070,.060),k+V(.280,-.068,0),k+V(.268,-.070,-.060),k+V(.17,-.075,-.128)],.007,.0056)
    b.add(lambda p:np.maximum(sm(.03,ell(p,k+V(-.02,.04,0),(.195,.140,.175)))+.012*np.clip(1-cells(4,40,(.85,.3,-.25),(1.4,.7,.25))(p)/.022,0,1),k[1]+.075-p[...,1]+(p[...,0]-k[0])*.10),k-V(.24,.02,.20),k+V(.20,.21,.20),'Rock',.0086,None,.28)
    for s in(-1,1):
        d=V(.72,.10,s*.70);o=k+V(.090,.035,s*.128);b.ball(o,(.055,)*3,'Eye',d,m=20);b.ball(o+d*.036,(.017,.034,.022),'Dark',d,m=14);b.ball(o+d*.052+V(0,.016,0),(.009,)*3,'Core',m=8);rod(b,'Rock',[o+V(.055,.030,-s*.045),o+V(.030,.060,s*.012),o+V(-.045,.052,s*.045)],[.018,.026,.016],.0062);b.ball(k+V(.268,-.010,s*.036),(.010,)*3,'Lava',(1,0,0),m=8)
        fire(b,'Horn',k+V(-.05,.12,s*.10),k+V(-.17,.30,s*.17),.045,(.05,0,.02*s),.0066);fire(b,'Horn',k+V(-.14,.07,s*.13),k+V(-.27,.17,s*.22),.034,(.03,0,.02*s),.0062)
        # flippers
        for x0,x1,z1,w in((.46,.62,1.02,.130),(-.52,-.80,.90,.105)):A=V(x0,.0,s*.50);T=V(x1-.12,-.03,s*z1);M=(A+T)/2+V(.10,.09,0);b.add(lambda p,A=A,M=M,T=T,w=w:sm(.05,cone(p*V(1,1,1),A,M,w*.95,w*.92),cone(p,M,T,w*.92,w*.45)),*box([A,M,T],w+.02),'Skin2',.0092,None,.26);[gem(b,'Rock',M+V(.05*(i-1),w*.62,s*.07*(i-1)),M+V(.05*(i-1)-.03,w*1.35,s*.08*(i-1)),.048) for i in range(3)];[b.ball(T+V(.055*(i-1)+.01,.0,s*.045),(.026,.020,.034),'Horn',(0,0,s),m=10) for i in range(3)]
        for q0 in(-.02,.20):cannon(b,q0,H.top(np.array(q0))+.02,s*(H.wide(np.array(q0))-.03),s,.042,.16)
    fire(b,'Skin2',(-.80,.02,0),(-1.16,.14,0),.085,(0,-.04,0),.0078)
    # a volcano on its back
    e3=cells(21,40,(-.72,.3,-.4),(.0,1.15,.4));cn=lambda p:(lambda h,r:np.maximum(np.maximum((r-np.interp(h,[0,.25,.55,.70],[.300,.215,.130,.120]))*.75,-h),h-.70))(p[...,1]-.36,np.hypot(p[...,0]+.36,p[...,2])*(1+.03*S(np.arctan2(p[...,2],p[...,0]+.36)*6)));b.add(lambda p:np.maximum(cn(p)+.014*np.clip(1-e3(p)/.024,0,1),-(np.hypot(p[...,0]+.36,p[...,2])-.085-(p[...,1]-1.0)*.30)*1.0-np.where(p[...,1]>.96,0,9)),(-.70,.34,-.34),(-.02,1.08,.34),'Rock',.0098,None,.27)
    b.ball((-.36,1.025,0),(.098,.022,.098),'Lava',(0,0,1));
    for a,L in((.35,.62),(1.9,.42),(3.3,.60),(4.6,.46),(5.6,.30)):
        rr2=lambda h:float(np.interp(.70-h,[0,.25,.55,.70],[.300,.215,.130,.120]));P=[V(-.36+C(a+.12*S(h*9))*(rr2(h)+.004),1.06-h,S(a+.12*S(h*9))*(rr2(h)+.004)) for h in np.linspace(-.01,L,8)];rod(b,'Lava',P,[.030,.032,.030,.040],.0068)
    [fire(b,('Fire','Lava','Core','Fire','Lava')[i],(-.36+.045*C(i*1.26),1.03,.045*S(i*1.26)),(-.36+.10*C(i*1.26)-.03,1.24+.05*(i%2),.10*S(i*1.26)),.040,(.02,0,.02)) for i in range(5)];steam(b,-.42,1.36,0,.85,3)
    x=.22;rod(b,'Mast',[V(x,.30,0),V(x,1.40,0)],[.038,.022],.0070);sail(b,'Sail',x+.035,.76,.50,.74,.16,.88,.013,flame(1.3),sq=7,ragged=.025);rod(b,'Iron',[V(x+.015,1.265,-.41),V(x+.015,1.265,.41)],.020,.0064);flag(b,'Flag',x,1.40,.19);wheel(b,(.10,.52,0),.050);return b
one=lambda x,y,z,w,t=1.3:('volcano','starter','Quiff','Happy','#e8b088','#5a2f1a',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='smith':('volcano',k,'Side sweep','Smirk','#c98a5e','#2a1c18',x,y,z,t,w)
SHIPS=[('starter','Coal Raft','Burnt logs held by iron bands, with a glowing pot of coal.',(1,1,1,1),.74,raft,N,[one(-.21,.055,.0,.30)]),
 ('tug','Anvil Tug','A stubby iron tugboat with old tires for bumpers and an anvil up front.',(4,2,4,3),.92,tug,N,[two(.08,.17,.15,.23),one(.25,.17,-.14,.23)]),
 ('steamer','Steam Paddler','Two big paddle wheels, two smokestacks and a hammer at the front.',(4,6,6,5),1.0,steamer,{**N,'Hull':'#5a3a34'},[two(.17,.155,.09,.20,k='knight'),one(.40,.17,-.06,.20)]),
 ('forge','Lava Forge','A ship of black rock that carries a burning furnace. Lava pours out behind it.',(7,7,6,8),1.1,forge,N,[two(.05,.215,.12,.20,k='mage'),one(.27,.215,-.08,.20)]),
 ('turtle','Magma Turtle','A giant turtle with a live volcano on its back.',(10,9,10,10),1.12,turtle,{**N,'Skin2':'#8a5a48','Belly':'#c98a5a','Eye':'#ffd24a','Hull':'#5a3a34'},[two(.09,.345,.13,.19,k='magma'),one(.36,.345,.0,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'volcano')
