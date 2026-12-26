"""The five buildings of the Undersea realm"""
from build import *
from build_mushroom import awning
from build_viking import panel3
from ships_sea import port,coral,star,railing
N=dict(Wall='#f7dcc8',Wall2='#eab8a4',Shell='#f9cdb6',Shell2='#f08a86',Roof='#ef7f78',Roof2='#d9635f',Fan='#c9a0e8',Fan2='#9f74cc',Wood='#8a6a50',Trim='#e8ab3a',Iron='#5f7f8a',Iron2='#4a6672',Stone='#c9d0c0',Stone2='#a4b4ac',Gold='#e8ab3a',Brass='#e8ab3a',Glow='#ffe79a',Sand='#efdcae',Rope='#d9c89a',Cloth='#2f9fae',Cloth2='#fff6e6',Emblem='#fff6e6',Red='#ef5f52',White='#ffffff',Straw='#dcb95e',Bark='#7a5a48',Cut='#d9b27a',Fire='#ff9a4a',Core='#fff0a0',Coral='#ff6f61',Coral2='#ff9ec0',Coral3='#ffb347',Weed='#3fa56a',Weed2='#7fcf7a',Pearl='#fffaf4',Star='#ffb03a',Glass='#8fe3f2',Bubble='#d6f6ff',Water='#4fc0d0',Jelly='#d69aec',Dark='#141c24',Fruit='#ff9ec0',Tooth='#fff6e6',Steam='#d6f6ff')
def shellup(b,x,y,z,r,h,n=4,sl=('Shell','Shell2'),seed=0,tip=True):   # a spiral shell that stands up like a tower roof
    c=V(x,y,z);turns=n;K=int(15+r*60);M=22;W=lambda t,a:(lambda ph:r*(1-t)**.92+.004+.15*r*(1-t)**.8*(np.sin(ph*np.pi)**.8-.55))((t*turns*(1.35-.35*t)+a/(2*np.pi))%1);T=np.linspace(0,1,K);A=np.linspace(0,2*np.pi,M+1);G=[[c+V(C(a)*W(t,a),t*h,S(a)*W(t,a)) for a in A] for t in T];surf(b,sl[0],G,lambda p:(p-c)*V(1,0,1)+V(0,.02,0),True);P=[]
    for i in range(turns*14):t=i/(turns*14)*.93;a=-(t*turns*(1.35-.35*t))*2*np.pi;R=r*(1-t)**.92*.985;P.append(c+V(C(a)*R,t*h+.004,S(a)*R))
    rod(b,sl[1],P,list(np.linspace(.013,.004,len(P))),.0062);tip and b.ball(c+V(0,h,0),(.022,)*3,'Pearl',m=12)
def fan(b,c,R,a0=-.05,a1=np.pi+.05,n=9,th=.030,sl=('Fan','Fan2'),lean=0):   # a big scallop that stands up and faces the front
    c=V(*c);A=np.linspace(a0,a1,n*8+1);Q=np.linspace(0.02,1,8);w=lambda a:np.cos(a*n)*.5+.5;E=lambda a:R*(1+.055*np.cos(a*n));H=lambda k,a:th*(.55+.45*w(a))*np.clip(1.15-k*.5,.3,1)*(1 if k<.97 else .35)
    for sg in(1,-1):G=[[c+V(C(a)*E(a)*k,S(a)*E(a)*k,.10*k*k*R+lean*S(a)*E(a)*k+sg*H(k,a)) for a in A] for k in Q];surf(b,sl[0],G,lambda p,sg=sg:np.tile(V(0,0,sg*1.),(len(p),1)))
    G=[[c+V(C(a)*E(a),S(a)*E(a),.10*R+lean*S(a)*E(a)+sg*H(1,a)) for a in A] for sg in(1,-1)];surf(b,sl[0],G,lambda p:(p-c)*V(1,1,0))
    for i in range(1,n):a=np.pi*(i-.0)/n+.0;P=[c+V(C(a)*r,S(a)*r,.10*(r/R)**2*R+lean*S(a)*r+th*.45) for r in np.linspace(R*.18,R*.97,7)];rod(b,sl[1],P,[.006+.006*t for t in np.linspace(0,1,7)],.0062)
def half(b,c,R,h,up=True,sl='Shell',n=9,s2='Shell2',tilt=0):   # one half of a clam: a wide bowl with ribs
    c=V(*c);T=lambda p:(lambda q:np.stack([q[...,0],q[...,1]*C(tilt)-q[...,2]*S(tilt),q[...,1]*S(tilt)+q[...,2]*C(tilt)],-1))(p-c);sg=1 if up else -1
    def f(p):q=T(p);a=np.arctan2(q[...,2]+R*.9,q[...,0]);w=.045*R*np.cos(a*n*2);r=np.hypot(q[...,0],q[...,2]);o=(np.sqrt((r/(R+w))**2+(q[...,1]/h)**2+1e-9)-1)*min(R,h)*.8;i=(np.sqrt((r/(R*.90))**2+(q[...,1]/(h*.80))**2+1e-9)-1)*min(R,h)*.8;return np.maximum(np.maximum(o,-i),q[...,1]*sg)
    m=max(R,h)*1.12;b.add(f,c-m,c+m,sl,.0102,None,.24)
def bubbles(b,c,n=5,s=1,seed=1):
    q=np.random.RandomState(seed);c=V(*c);[b.ball(c+V((q.rand()-.5)*.08,i*.062+.02*q.rand(),(q.rand()-.5)*.08)*s,((.020+.012*q.rand())*s,)*3,'Bubble',m=9) for i in range(n)]
def kelp(b,c,h,s=1,n=6,sl=('Weed','Weed2'),ph=0):
    from plants import blade
    c=V(*c);P=smooth([c+V(.035*S(i*1.5+ph)*s,h*i/4,.025*C(i*1.9+ph)*s) for i in range(5)],12);rod(b,sl[0],P,list(np.linspace(.010,.004,12)*s),.0056)
    for i in range(n):k=int(1+i*10/n);o=V(*P[k]);a=i*2.4+ph;d=V(C(a),0,S(a));blade(b,sl[i%2],[o,o+d*.045*s+V(0,.030*s,0),o+d*.085*s+V(0,.075*s,0)],.017*s,(C(a+1.57),0,S(a+1.57)),m=5)
def jelly(b,c,s=1,sl='Jelly'):   # a glowing jellyfish lamp
    c=V(*c);b.ball(c,(.052*s,.046*s,.052*s),sl,m=16);b.ball(c+V(0,-.010,0)*s,(.054*s,.014*s,.054*s),'Glow',m=14);[rod(b,sl,smooth([c+V(C(a)*.030,-.015,S(a)*.030)*s,c+V(C(a)*.036,-.055,S(a)*.036)*s,c+V(C(a+.5)*.026,-.095,S(a+.5)*.026)*s,c+V(C(a)*.034,-.135,S(a)*.034)*s],7),list(np.linspace(.008,.003,7)*s),.0054) for a in np.arange(5)*1.257]
def pearl(b,c,r):b.ball(c,(r,)*3,'Pearl',m=20);b.ball(V(*c)+V(-.35,.55,.62)*r,(r*.20,r*.20,r*.12),'White',(-.35,.55,.62),m=8)
def lampsea(b,c,s=1):c=V(*c);cyl(b,'Gold',c-V(0,.02,0),c+V(0,.17*s,0),.010*s,7);half(b,c+V(0,.215*s,0),.048*s,.050*s,False,'Shell') if 0 else lathe(b,('Shell','Shell2'),c+V(0,.165*s,0),[(0,.012*s),(.012*s,.036*s),(.032*s,.050*s),(.034*s,.044*s),(.016*s,.010*s)],16,1);pearl(b,c+V(0,.212*s,0),.034*s)
def gdoor(b,c,w,h):door(b,c,w,h,wood='Cloth',frame='Gold')
def dome2(b,x,y,z,r,h,sl='Shell',n=12):   # a round house shaped like a sea urchin shell
    b.add(lambda p:(lambda q:np.maximum((np.sqrt((np.hypot(q[...,0],q[...,2])/r)**2+(np.maximum(q[...,1],0)/h)**2+1e-9)-1)*min(r,h)*.8+.0065*np.clip(1-abs(np.sin(np.arctan2(q[...,2],q[...,0])*n/2))*3.5,0,1),-q[...,1]))(p-V(x,y,z)),(x-r*1.05,y-.01,z-r*1.05),(x+r*1.05,y+h*1.05,z+r*1.05),sl,.0100,None,.24)
def hall(l):   # half size: a palace of shells
    b=Bag();r=[.27,.285,.30][l-1];h=[.33,.36,.38][l-1];plat(b,'Sand',(0,0,0),.52,.030,36,.02);plat(b,'Stone',(0,.02,0),.455,.035);Y=.050
    if l>1:fan(b,(0,Y,-.24),[0,.56,.66][l-1],n=11,th=.034,lean=.06)
    dome2(b,0,Y,-.02,r,h);zf=-.02+r*.93;b.add(lambda p:np.maximum(np.maximum(abs(p[...,0])-.110,abs(p[...,2]-zf+.035)-.070),np.maximum(np.where(p[...,1]>Y+.14,np.hypot(p[...,0],p[...,1]-Y-.14)-.110,-9),Y-.01-p[...,1])),(-.13,Y-.02,zf-.12),(.13,Y+.27,zf+.05),'Wall',.0088,None,.26);gdoor(b,(0,Y,zf+.040),.140,.215);hoop(b,'Gold',(0,Y,-.02),r*1.015,.024,.02);[port(b,(S(a)*r*.86,Y+h*.50,-.02+C(a)*r*.86),(S(a),.35,C(a)),.044) for a in(-.82,.82,1.75,-1.75)]
    pearl(b,(0,Y+.275,zf+.028),.030);[slab(b,('Stone','Stone2')[i%2],(-.10,0,zf+.02),(.10,.058-.017*i,zf+.10+.045*i)) for i in range(3)]
    if l==1:shellup(b,0,Y+h*.90,-.02,.105,.20,3)
    else:lathe(b,('Wall',),(0,Y+h*.86,-.02),[(0,.150),(.13,.135),(.135,.160),(.155,.160)],24);[port(b,(S(a)*.142,Y+h*.86+.070,-.02+C(a)*.142),(S(a),0,C(a)),.030) for a in(-.75,0,.75,1.6,-1.6)];shellup(b,0,Y+h*.86+.150,-.02,.165,[0,.30,.34][l-1],4)
    for s in(-1,1):   # shell towers
        x,z,H=s*(r+.095),.03,[.17,.26,.32][l-1];lathe(b,('Wall',),(x,.02,z),[(0,.082),(.03,.078),(H,.066),(H+.004,.084),(H+.022,.084)],22);hoop(b,'Gold',(x,.05,z),.081,.014);shellup(b,x,H+.040,z,.092,.21,4,('Shell2','Shell'));port(b,(x,H*.62+.02,z+.072),(0,0,1),.026)
        if l>2:x,z,H=s*(r+.055),-.20,.46;lathe(b,('Wall',),(x,.02,z),[(0,.070),(H,.056),(H+.004,.072),(H+.022,.072)],20);shellup(b,x,H+.040,z,.078,.19,4,('Shell2','Shell'));port(b,(x+s*.060,H*.70,z),(s,0,0),.024)
    q=1+.12*l;coral(b,(-.42,.02,.27),1.35*q,'Coral',2,6);coral(b,(.43,.02,.25),1.25*q,'Coral2',4,6);kelp(b,(-.47,.02,-.05),.30,1.0,6);kelp(b,(.48,.02,-.08),.34,1.0,6,ph=2);star(b,(.20,.045,.47),(0,1,.1),.040);[lampsea(b,(s*.150,.02,zf+.17),1.0) for s in(-1,1)];bubbles(b,(.30,.40+.05*l,.12),4,1.0)
    if l>2:[(jelly(b,(s*.545,.52,.20),1.0,('Jelly','Coral2')[s>0])) for s in(-1,1)];coral(b,(-.30,.02,.40),1.1,'Coral3',7,6);coral(b,(.32,.02,.39),1.0,'Coral',9,5)
    return b
def helmet(b,x,y,z,r):   # a house made of a diver's helmet
    b.ball((x,y+r*.90,z),(r,r*.98,r),'Brass',m=34);lathe(b,('Brass',),(x,y,z),[(-.01,r*1.04),(.03,r*1.06),(.045,r*.98),(.10,r*.86)],30);[b.ball((x+C(a)*r*1.045,y+.018,z+S(a)*r*1.045),(.012,)*3,'Iron2',m=7) for a in np.arange(14)*.4488];[port(b,(x+S(a)*r*.93,y+r*1.05,z+C(a)*r*.93),(S(a),.10,C(a)),r*.27) for a in(-1.25,1.25)];port(b,(x,y+r*1.62,z+r*.66),(0,.75,.66),r*.24);lathe(b,('Iron2',),(x,y+r*1.82,z),[(0,r*.30),(.05,r*.24),(.055,r*.32),(.075,r*.32)],16)
def work(l):
    b=Bag();x,z=-.17,-.18;r=[.215,.225,.235][l-1];helmet(b,x,0,z,r);b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]-x)-.105,abs(p[...,2]-z-r*.86)-.070),np.maximum(np.where(p[...,1]>.14,np.hypot(p[...,0]-x,p[...,1]-.14)-.105,-9),-.01-p[...,1])),(x-.13,-.02,z+r*.86-.09),(x+.13,.27,z+r*.86+.09),'Iron',.0088,None,.26);gdoor(b,(x,0,z+r*.86+.074),.140,.212)
    k=V(.36,0,-.22);block(b,k+V(0,.07,0),(.095,.073,.085),'Stone2',8);b.ball(k+V(0,.145,0),(.062,.020,.055),'Fire',m=12);[b.ball(k+V(-.03+.03*i,.170,.0),(.020,.034,.020),('Fire','Core')[i%2],m=10) for i in range(3)];bubbles(b,k+V(0,.22,0),6,1.15,3)
    turn(b,'Bark',(.31,0,.28),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.31,.113,.28),[(0,.058),(.007,.056)],.0060);anvil2(b,(.30,.120,.28),.9);hammer2(b,(.42,.02,.38),(.36,.25,.32),1.05);keg(b,(-.52,.058,.14),.048,.058);star(b,(-.52,.122,.14),(0,1,.2),.040);coral(b,(-.42,0,.30),1.2,'Coral',2,6);kelp(b,(.10,0,-.42),.32,1.0,6);pebbles(b,[(x,.17,.05),(x+.05,.30,.05),(x,.42,.045)],'Stone')
    if l>1:
        rack(b,(.02,0,.47),4,'spear',w='Iron2');rod(b,'Iron2',smooth([V(x+r*.7,.30,z-.10),V(x+r*1.15,.42,z-.12),V(k[0]-.05,.42,z-.10),V(k[0],.36,k[2])],12),.018,.0064);lathe(b,('Iron2',),k+V(0,.27,0),[(0,.095),(.05,.045),(.10,.030)],16);cyl(b,'Iron2',(x,r*1.85,z),(x,.60,z),.018,8);rod(b,'Iron2',[V(x,.58,z),V(x,.625,z+.02),V(x,.63,z+.075)],[.018,.024,.026],.0060);b.ball((x,.63,z+.082),(.027,.027,.010),'Glass',(0,0,1),m=12)
    if l>2:   # a small submarine that is being built, and a glass dome
        o=V(-.36,.0,.45);[cyl(b,'Wood',o+V(q,.018,-.07),o+V(q,.018,.07),.018,7) for q in(-.09,.09)];b.ball(o+V(0,.105,0),(.165,.075,.075),'Coral3',m=24);port(b,o+V(.02,.115,.070),(0,.1,1),.030);port(b,o+V(.105,.11,.055),(.35,.1,1),.022);lathe(b,('Coral3',),o+V(-.01,.160,0),[(0,.040),(.045,.036),(.048,.044),(.058,.044)],16);[fin(b,'Brass',o+V(-.15,.105,0),o+V(-.205,.105+.055*q,0),.022,.008,(0,0,1),.5) for q in(-1,1)]
        lathe(b,('Wall',),(x+r+.03,0,z-.14),[(0,.068),(.34,.056),(.344,.072),(.362,.072)],20);shellup(b,x+r+.03,.36,z-.14,.078,.19,4,('Shell2','Shell'));port(b,(x+r+.03,.24,z-.078),(0,0,1),.024);jelly(b,(.54,.44,.02),.9)
    return b
def market(l):
    b=Bag();z=-.27;r=[.215,.225,.235][l-1];h=[.24,.26,.27][l-1];dome2(b,0,0,z,r,h,'Wall');shellup(b,0,h*.80,z,r*.72,[.26,.29,.31][l-1],4);zf=z+r*.92;b.add(lambda p:np.maximum(np.maximum(abs(p[...,0])-.100,abs(p[...,2]-zf+.02)-.060),np.maximum(np.where(p[...,1]>.13,np.hypot(p[...,0],p[...,1]-.13)-.100,-9),-.01-p[...,1])),(-.12,-.02,zf-.10),(.12,.25,zf+.06),'Shell2',.0086,None,.26);gdoor(b,(0,0,zf+.044),.135,.200);[port(b,(S(a)*r*.90,h*.42,z+C(a)*r*.90),(S(a),.25,C(a)),.034) for a in(-.85,.85)]
    L=[(-.12,.21,.46,.24,'Coral','Cloth2')] if l==1 else [(-.36,.17,.42,.25,'Coral','Cloth2'),(.36,.17,.42,.25,'Cloth','Cloth2')]
    for i,(sx,sz,ww,d,c1,c2) in enumerate(L):
        awning(b,sx,sz,ww,d,.28,c1,c2);crate2(b,(sx-ww*.30,.166,sz+d*.27),.040,('Pearl','Coral2'));star(b,(sx-.03,.176,sz+d*.27),(0,1,.35),.036);star(b,(sx+.035,.176,sz+d*.27+.01),(0,1,.35),.030,'Coral');crate2(b,(sx+ww*.30,.166,sz+d*.27),.040,('Coral3','Weed2'))
    def clamc(c,s):half(b,V(*c)+V(0,.075,0)*s,.115*s,.075*s,True,'Fan');half(b,V(*c)+V(0,.090,-.050)*s,.115*s,.075*s,False,'Fan',tilt=-1.0) if 0 else half(b,V(*c)+V(0,.135,-.075)*s,.115*s,.070*s,False,'Fan',tilt=1.15);[pearl(b,V(*c)+V(x,.080,zz)*s,rr*s) for x,zz,rr in((0,.02,.040),(-.055,.0,.026),(.055,.01,.028),(.02,.065,.022))]
    if l==1:clamc((.38,0,.26),1.1);kelp(b,(.36,0,-.10),.34,1.0,6);coral(b,(-.40,0,-.22),1.2,'Coral2',3,6);pebbles(b,[(.10,.44,.05)],'Stone')
    else:clamc((0,0,.45),1.0);[kelp(b,(s*.58,0,-.10),.36,1.0,6,ph=s) for s in(-1,1)];coral(b,(-.42,0,-.28),1.3,'Coral2',3,6);coral(b,(.42,0,-.28),1.3,'Coral3',5,6);pebbles(b,[(0,.06,.05),(.02,.20,.05)],'Stone')
    bubbles(b,(.20,.38,z+.05),5,1.1,4)
    if l>2:   # two shell towers and lamps
        for s in(-1,1):
            lathe(b,('Wall',),(s*(r+.045),0,z),[(0,.060),(.33,.050),(.334,.066),(.35,.066)],20);shellup(b,s*(r+.045),.348,z,.072,.17,4,('Shell2','Shell'));port(b,(s*(r+.045),.22,z+.054),(0,0,1),.022);post(b,(s*.145,0,.37),.32,.012,'Iron2','Gold');post(b,(s*.61,0,.38),.30,.012,'Iron2','Gold');lights(b,(s*.145,.31,.37),(s*.61,.29,.38),('Glow','Coral2','Glow','Glass'));jelly(b,(s*.60,.56,-.02),.95,('Jelly','Coral2')[s>0])
    return b
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.60;A=np.linspace(np.pi/2+.55,np.pi/2+2*np.pi-.55,13)
    from plants import rock
    for i,a in enumerate(A):
        c=(C(a)*R,0,S(a)*R);k=i%4
        if k==0:coral(b,c,1.15+.12*l,('Coral','Coral3','Coral2')[i//4%3],i+1,5)
        elif k==2:kelp(b,c,.20+.05*l,.95,5,ph=i)
        else:rock(b,V(*c)+V(0,.035,0),.075+.012*(i%3),'Stone2' if k==1 else 'Stone',i+2)
    target(b,(.26,.18,-.28),.115,(-.4,0,1));dummy(b,(-.27,0,.04),1.05,.3);star(b,(-.27,.235,.100),(0,.1,1),.045)
    t=V(.36,0,.08);cyl(b,'Gold',t,t+V(-.03,.32,.02),.011,8);[cyl(b,'Gold',t+V(-.03,.32,.02)+V(q*.045,0,0),t+V(-.03,.32,.02)+V(q*.045,.085-.015*abs(q),.006),.009,7,.003) for q in(-1,0,1)];cyl(b,'Gold',t+V(-.08,.32,.02),t+V(.02,.32,.02),.009,7)   # a trident
    if l>1:dummy(b,(.05,0,-.08),.95,-.4);rack(b,(-.09,0,-.42),4,'spear',w='Iron2');[lampsea(b,(s*.33,0,.55),1.45) for s in(-1,1)];bubbles(b,(-.40,.05,-.18),6,1.1,2)
    if l>2:   # a gate made of a giant jaw, and a treasure clam
        for s in(-1,1):
            P=smooth([V(s*.30,-.02,.53),V(s*.345,.20,.53),V(s*.26,.42,.53),V(0,.50,.53)],14);rod(b,'Tooth',P,list(np.linspace(.036,.026,14)),.0078)
            for i in range(3,13,2):o=V(*P[i]);d=V(-s*.9,-.35 if i>7 else -.05,.0);d/=np.linalg.norm(d);fin(b,'White',o+d*.018,o+d*.082,.021,.014,(0,0,1),.45,g=.0060)
        half(b,(-.36,.10,-.27),.125,.085,True,'Fan');half(b,(-.36,.175,-.365),.125,.080,False,'Fan',tilt=1.15);pearl(b,(-.36,.115,-.25),.058);jelly(b,(.45,.45,-.28),1.1);jelly(b,(-.49,.40,.08),.85,'Coral2')
    return b
def seahorse(b,c,s=1,sl='Gold',sg=1):   # a golden seahorse that looks to one side and a little to the front
    def f(q):
        P=smooth([(-.02,.075,0),(.035,.035,0),(.085,.075,0),(.06,.145,0),(-.02,.205,0),(-.045,.31,0),(.0,.41,0),(-.01,.50,0)],40);R=np.interp(np.linspace(0,1,40),[0,.2,.45,.68,.86,1],[.010,.020,.036,.068,.044,.042]);Qa=np.array(P);tr=cKDTree(Qa)
        def g(p):d,j=tr.query(p.reshape(-1,3),3);return np.min(d-R[j],-1).reshape(p.shape[:-1])-.0032*np.cos((j[:,0]/39*95)).reshape(p.shape[:-1])
        q.add(g,Qa.min(0)-.09,Qa.max(0)+.09,sl,.0086,None,.26);k=V(.015,.535,0);q.add(lambda p:sm(.022,ell(p,k,(.062,.056,.050)),cone(p,k+V(.03,-.010,0),k+V(.135,-.035,0),.028,.019),ell(p,k+V(.140,-.036,0),(.020,.026,.024))),k-V(.08,.08,.07),k+V(.18,.08,.07),sl,.0072,None,.3)
        for i in range(12,38,3):t=Qa[i+1]-Qa[i-1];t/=np.linalg.norm(t);u=V(-t[1],t[0],0);u=u if u[0]<0 else -u;o=Qa[i]+u*R[i]*.85;fin(q,'Coral',o,o+u*.045+V(0,.012,0),.018,.008,(0,0,1),.6,g=.0060)
        [fin(q,'Coral',k+V(-.02+.025*i,.045,0),k+V(-.035+.035*i,.115-.012*i,0),.018,.009,(0,0,1),.6,g=.0060) for i in(0,1,2)]
        for e in(-1,1):q.ball(k+V(.028,.012,e*.044),(.017,)*3,'White',(.3,0,e),m=11);q.ball(k+V(.033,.012,e*.056),(.009,.010,.006),'Dark',(.3,0,e),m=8);fin(q,'Coral',V(-.03,.33,e*.055),V(-.11,.375,e*.10),.040,.009,(.3,.5,e),.5,g=.0062)
        q.L=[(v*s,*r) for v,*r in q.L]
    q=Bag();spun(q,f,-.45 if sg>0 else np.pi+.45);join(b,q,V(*c))
def trident(b,c,h,s=1):
    c=V(*c);cyl(b,'Gold',c,c+V(0,h,0),.018*s,10);t=c+V(0,h,0);rod(b,'Gold',smooth([t+V(-.115,.15,0)*s,t+V(-.110,.05,0)*s,t+V(-.05,.0,0)*s,t,t+V(.05,.0,0)*s,t+V(.110,.05,0)*s,t+V(.115,.15,0)*s],17),.016*s,.0068);[fin(b,'Gold',t+V(q*.115,.10 if q else 0,0)*s,t+V(q*.115,.245 if q else .29,0)*s,.036*s,.014*s,(0,0,1),.5,g=.0064) for q in(-1,0,1)];b.ball(t,(.036*s,)*3,'Coral',m=14)
def mon(l):
    b=Bag();y=0
    for i in range(l if l<3 else 2):r=.54-.115*i;plat(b,('Stone2','Stone')[i%2],(0,y,0),r,.070,36,.018);y+=.070
    from plants import rock
    if l==1:rock(b,(0,y+.05,0),.16,'Stone2',5);trident(b,(0,y+.05,0),.42,1.0);star(b,(.12,y+.125,.10),(.4,.8,.5),.045);coral(b,(-.27,y,.12),1.3,'Coral',2,6)
    elif l==2:half(b,(0,y+.155,.02),.285,.160,True,'Fan');half(b,(0,y+.30,-.20),.285,.150,False,'Fan',tilt=1.10);pearl(b,(0,y+.225,.05),.130);[lampsea(b,(s*.40,.06,.26),1.5) for s in(-1,1)];coral(b,(-.40,.06,-.12),1.4,'Coral',2,6);coral(b,(.40,.06,-.12),1.4,'Coral3',5,6)
    else:   # two seahorses around a pearl in a shell, with a trident behind
        fan(b,(0,y,-.24),.50,n=11,th=.030,lean=.04,sl=('Shell','Shell2'));lathe(b,('Wall',),(0,y,.0),[(0,.15),(.03,.14),(.06,.075),(.16,.065),(.18,.10)],24);half(b,(0,y+.285,.0),.200,.120,True,'Fan');pearl(b,(0,y+.335,.01),.118);[seahorse(b,(s*.295,y-.01,.12),.98,'Gold',-s) for s in(-1,1)];[lampsea(b,(s*.44,.06,.22),1.4) for s in(-1,1)];coral(b,(-.45,.05,-.10),1.5,'Coral',2,6);coral(b,(.45,.05,-.10),1.5,'Coral3',5,6);[jelly(b,(s*.50,.62,-.12),1.0,('Jelly','Coral2')[s>0]) for s in(-1,1)]
    kelp(b,(-.47,.0,-.27),.34,1.0,6);kelp(b,(.48,.0,-.26),.30,1.0,6,ph=2);bubbles(b,(.20,y+.32,.12),5,1.1,5) if l<3 else None;pebbles(b,[(.03,.61,.045)],'Stone');return b
BUILDS=[('hall','Shell Palace',hall,N,('king',.03,.44)),('work','Workshop',work,N,('diver',.14,.31)),('market','Market',market,N,('starter',.20,.46)),('yard','Training yard',yard,N,('shark',.05,.26)),('mon','Monument',mon,N,('starter',.24,.58))]
if __name__=='__main__':publish_builds(BUILDS,'sea')
