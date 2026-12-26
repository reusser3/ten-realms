"""The five buildings of the Desert realm"""
from build import *
from ships_desert import dome as dome0,pot
from build_mushroom import awning
N=dict(Wall='#f0d9ac',Wall2='#e0bf88',Dome='#2f9c94',Stone='#dcb87c',Stone2='#c79a5e',Wood='#8a5a34',Trim='#2a4fa0',Iron='#5a5a60',Gold='#e8b53a',Brass='#e8b53a',Glow='#ffe08a',Sand='#e2c388',Rope='#e8cf98',Cloth='#b5302a',Cloth2='#f6e6c0',Emblem='#f2c45a',Rug='#b5302a',Rug2='#2f5f9a',Rug3='#f2c45a',Red='#d8432f',White='#fff6e0',Straw='#dcc06a',Bark='#6b4a36',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f7eee0',Clay='#c8693a',Blue='#2a4fa0',Gem='#3fc0b0',Fruit='#8a4a2a',Leaf='#6f9a4a',Leaf2='#9fbf5a',Water='#3fb8c0',Camel='#c98f52',Dark='#1d1714',Orange='#f0903a')
def dome(b,c,r,h,sl='Dome'):dome0(b,sl,'Brass',c,r,h)
def merlons(b,x,z,w,d,y,s=.030,h=.040,sl='Wall',skip=None):   # the teeth on top of a wall
    for q,(L,o) in enumerate(((w,d),(w,-d),(d,w),(d,-w))):
        n=max(2,int(L*2/(s*2.6)))
        for i in range(n):
            t=(i+.5)/n*2-1;X,Z=(x+t*L,z+o) if q<2 else (x+o,z+t*L)
            if skip and skip(X,Z):continue
            slab(b,sl,(X-s*.62,y-.01,Z-s*.62),(X+s*.62,y+h,Z+s*.62))
def box2(b,x,z,w,d,h,y=0,teeth=True,band=True):   # a house of clay with soft corners
    b.add(lambda p:(lambda k:boxy(p,(x,y+h/2,z),(w,h/2+.004,d),9)+(p[...,1]-y)*.05-.012)(0),(x-w-.04,y-.01,z-d-.04),(x+w+.04,y+h+.02,z+d+.04),'Wall',.0100,None,.22)
    if band:slab(b,'Wall2',(x-w-.004,y+h-.030,z-d-.004),(x+w+.004,y+h-.004,z+d+.004))
    teeth and merlons(b,x,z,w-.02,d-.02,y+h)
def arch(b,c,s=.05,n=(0,0,1)):   # a tall pointed window
    c=V(*c);n=V(*n)/np.linalg.norm(n);x=np.cross(V(0,1,0),n);f=lambda p,k:(lambda u,v:np.maximum(np.where(v>0,np.maximum(np.hypot(u-s*.35,v)-s*1.0,np.hypot(u+s*.35,v)-s*1.0),abs(u)-s*.65)-k,-v-s*1.15-k))((p-c)@x,p[...,1]-c[1])*.9;m=s*1.6+.03
    b.add(lambda p:np.maximum(np.maximum(f(p,s*.28),-f(p,0)),abs((p-c)@n)-.016),c-m,c+m,'Trim',.0060,None,.32);b.add(lambda p:np.maximum(f(p,.002),abs((p-c)@n)-.006),c-m,c+m,'Glow',.0060,None,.3);cyl(b,'Trim',c-V(0,s*1.1,0)+n*.008,c+V(0,s*.9,0)+n*.008,s*.09,6)
def minaret(b,x,z,r,h,y=0,win=True):   # a slim tower with a balcony and a little dome
    turn(b,'Wall',(x,y,z),[(-.01,r*1.25),(h*.06,r*1.12),(h*.70,r*.92),(h*.73,r*1.35),(h*.77,r*1.42)],.0088,0,.24);turn(b,'Wall',(x,y,z),[(h*.76,r*.80),(h,r*.78)],.0084);[turn(b,'Trim',(x,y+h*k,z),[(0,r*1.09),(.020,r*1.07)],.0068) for k in(.20,.62)];[slab(b,'Wall',(x+C(a)*r*1.28-.009,y+h*.76,z+S(a)*r*1.28-.009),(x+C(a)*r*1.28+.009,y+h*.76+.030,z+S(a)*r*1.28+.009)) for a in np.arange(8)*.785];dome(b,(x,y+h,z),r*1.02,r*1.9)
    win and [arch(b,(x+S(a)*r*.98,y+h*.42,z+C(a)*r*.98),r*.36,(S(a),0,C(a))) for a in(0,1.57,-1.57)];[pane(b,(x+S(a)*r*.80,y+h*.88,z+C(a)*r*.80),(S(a),0,C(a)),r*.30) for a in(0,1.57,-1.57)]
def rugb(b,c,w,h,n=(0,0,1),sl=('Rug','Rug3','Rug2')):   # a hanging carpet, or one on the ground when n points up
    c=V(*c);n=V(*n);x=V(1,0,0) if abs(n[0])<.5 else V(0,0,1);y=np.cross(n,x);y=y if y[1]>0 or abs(n[1])>.5 else -y;R=lambda u,v,d:abs(x)*u+abs(y)*v+abs(n)*d
    bar(b,sl[0],c,R(w,h,.006));bar(b,sl[1],c+n*.002,R(w*.84,h*.88,.006));bar(b,sl[2],c+n*.004,R(w*.70,h*.76,.006));b.ball(c+n*.009,tuple(R(w*.40,h*.40,.004)),sl[1],m=8);[bar(b,sl[1],c+y*q*(h+.010)+x*w*(i/3-1)*.9,R(.005,.012,.003)) for q in(-1,1) for i in range(7)]
def camel(b,c,s=1,a=0):   # a small camel with a blanket
    def f(q):
        q.add(lambda p:sm(.030,ell(p,(0,.17,0),(.115,.062,.060)),ell(p,(0,.235,0),(.050,.048,.045)),cone(p,(.10,.17,0),(.165,.20,0),.034,.026),cone(p,(.165,.20,0),(.185,.30,0),.026,.024),ell(p,(.205,.315,0),(.045,.030,.028))),(-.14,.08,-.08),(.27,.36,.08),'Camel',.0070,None,.3)
        [rod(q,'Camel',[(x,.17,z),(x+.005,.08,z),(x,.0,z)],[.026,.015,.018],.0058) for x in(-.075,.080) for z in(-.032,.032)];rod(q,'Camel',[(-.11,.19,0),(-.145,.12,0)],[.009,.007],.0052);[(q.ball((.212,.332,e*.024),(.008,)*3,'Dark',m=7),fin(q,'Camel',(.180,.335,e*.018),(.168,.368,e*.030),.010,.007,(1,0,0),.6,g=.0052)) for e in(-1,1)]
        q.add(lambda p:np.maximum(np.minimum(ell(p,(0,.17,0),(.125,.072,.070)),ell(p,(0,.235,0),(.058,.056,.053)))-.002,np.maximum(abs(p[...,0])-.058,.135-p[...,1])),(-.08,.12,-.09),(.08,.31,.09),'Rug',.0062,None,.3);[q.ball((x,.138,e*.070),(.010,.014,.006),'Rug3',m=7) for x in(-.045,-.015,.015,.045) for e in(-1,1)];b.F
        q.L=[(v*s,*r) for v,*r in q.L]
    q=Bag();spun(q,f,a);join(b,q,V(*c))
def hall(l):   # half size: a palace
    b=Bag();w=[.33,.37,.40][l-1];h=[.30,.34,.38][l-1];d=w*.86;block(b,(0,.022,0),(w+.14,.026,d+.14),'Stone',12);[slab(b,('Stone2','Stone')[i%2],(-.14,0,d+.10),(.14,.048-.016*i,d+.17+.035*i)) for i in range(3)];Y=.045
    box2(b,0,0,w,d,h,Y);t=Y+h;door(b,(0,Y,d+.014),.150,.225);[arch(b,(s*w*.60,Y+h*.52,d+.006),.050) for s in(-1,1)];[arch(b,(s*(w+.004),Y+h*.52,z),.048,(s,0,0)) for s in(-1,1) for z in(-d*.5,0,d*.5)]
    b.add(lambda p:(lambda u,v:np.maximum(np.maximum(np.maximum(abs(u)-.150,v-.33),-np.maximum(np.where(v>.18,np.maximum(np.hypot(u-.035,v-.18),np.hypot(u+.035,v-.18))-.135,abs(u)-.100),-v-9)),abs(p[...,2]-d-.045)-.030))(p[...,0],p[...,1]-Y),(-.17,Y-.01,d),(.17,Y+.35,d+.09),'Wall2',.0088,None,.26);slab(b,'Trim',(-.158,Y+.325,d+.008),(.158,Y+.345,d+.082));[b.ball((s*.120,Y+.285,d+.078),(.016,.016,.008),'Gem',m=10) for s in(-1,1)]
    R=[.235,.215,.225][l-1];y=t
    if l>1:turn(b,'Wall',(0,t-.01,-.02),[(0,R*1.16),(.13,R*1.12),(.135,R*1.2),(.155,R*1.2)],.0096);[arch(b,(S(a)*R*1.13,t+.060,-.02+C(a)*R*1.13),.036,(S(a),0,C(a))) for a in np.arange(8)*.785];y=t+.145
    turn(b,'Wall2',(0,y-.01,-.02),[(0,R*1.04),(.045,R*1.02)],.0086);dome(b,(0,y+.030,-.02),R,R*[1.15,1.25,1.30][l-1])
    for sx in(-1,1):minaret(b,sx*(w+.045),d+.02,.052,[.46,.56,.66][l-1],.02)
    if l>1:[minaret(b,sx*(w+.045),-d-.02,.052,[0,.62,.74][l-1],.02,False) for sx in(-1,1)];[(cyl(b,'Wood',(s*.215,Y,d+.12),(s*.215,Y+.17,d+.12),.010),b.ball((s*.215,Y+.18,d+.12),(.017,)*3,'Gold',m=9)) for s in(-1,1)];rugb(b,(0,.052,d+.115),.075,.055,(0,1,0))
    if l>2:   # small domes on the corners, carpets, and water in front
        for sx in(-1,1):
            for sz in(-1,1):dome(b,(sx*w*.74,t+.0,sz*d*.72),.070,.105,'Dome')
            rugb(b,(sx*w*.60,Y+h*.20,d+.022),.050,.050) if 0 else None
            slab(b,'Stone',(sx*.30-.085,.0,d+.11),(sx*.30+.085,.036,d+.24));slab(b,'Water',(sx*.30-.070,.03,d+.125),(sx*.30+.070,.040,d+.225));[b.ball((sx*.30+q*.03,.044,d+.16+.03*(q>0)),(.016,.004,.016),'Leaf',m=8) for q in(-1,1)]
    for s in(-1,1):pot(b,(s*(w+.09),.05,d+.13),1.0)
    return b
def oven(b,x,z):   # a clay oven for glass
    k=V(x,0,z);b.add(lambda p:np.maximum(np.maximum(ell(p,k,(.150,.21,.150)),-p[...,1]),-ell(p,k+V(0,.065,.145),(.050,.060,.10))),k-V(.17,.01,.17),k+V(.17,.23,.17),'Clay',.0084,None,.26);b.ball(k+V(0,.05,.09),(.046,.034,.03),'Fire',m=12);fire(b,'Core',k+V(0,.045,.115),k+V(.006,.12,.11),.020,(.01,0,0));turn(b,'Clay',k+V(0,.19,0),[(0,.042),(.07,.034),(.078,.044),(.10,.044)],.0064);puffs(b,'Steam',[(x,.33,z,.036),(x-.04,.40,z+.01,.048),(x-.09,.475,z,.058)],.03,.0086)
def beams(b,x,z,w,d,y):[cyl(b,'Wood',(x+q,y,z+d-.01),(x+q,y,z+d+.045),.011,7) for q in np.linspace(-w*.8,w*.8,6)]
def work(l):
    b=Bag();x,z=-.18,-.19;w=[.245,.255,.265][l-1];h=[.32,.34,.35][l-1];box2(b,x,z,w,.20,h,0,l>1);door(b,(x-.03,.0,z+.206),.145,.235);arch(b,(x+.145,.20,z+.200),.038);beams(b,x,z,w,.20,h-.055);[arch(b,(x-w-.002,.19,z),.040,(-1,0,0))];oven(b,.36,-.23)
    if l==1:dome(b,(x,h-.01,z),.115,.13)
    turn(b,'Bark',(.32,0,.29),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.32,.113,.29),[(0,.058),(.007,.056)],.0060);anvil2(b,(.31,.120,.29),.9);hammer2(b,(.43,.02,.39),(.37,.25,.33),1.05);[pot(b,(X,.045*s,Z),s,*q) for X,Z,s,q in((-.52,.13,1.25,('Clay','Rug3')),(-.42,.26,1.0,('Blue','Gold')),(-.55,.29,.85,('Clay','Rug3')))];pebbles(b,[(-.21,.13,.055),(-.13,.26,.05),(-.18,.39,.045)])
    if l>1:   # cloth for shade and a rack with curved blades
        [cyl(b,'Wood',(q,-.02,.17),(q,.30,.17),.012) for q in(.10,.55)];panel(b,'Cloth',(.09,.345,-.06),(.09,.290,.19),V(.47,0,0),.012);[panel(b,'Cloth2',(.09+.47*(i+.5)/5*1.0,.353,-.06),(.09+.47*(i+.5)/5,.298,.19),V(.047,0,0),.010) for i in range(5)];rack(b,(.05,0,.47),4,'sword')
        rugb(b,(x-.17,h+.0,z+.222),.040,.075) if 0 else None
    if l>2:   # an upper room with a dome and a tower that catches the wind
        box2(b,x-.03,z-.02,.165,.135,.175,h-.01,False);arch(b,(x-.03,h+.075,z+.118),.036);dome(b,(x-.03,h+.160,z-.02),.115,.135);box2(b,x+.205,z-.13,.050,.050,.28,h-.02,False,False);[slab(b,'Dark',(x+.205-.030+i*.024-.006,h+.16,z-.082),(x+.205-.030+i*.024+.006,h+.235,z-.074)) for i in range(3)];slab(b,'Trim',(x+.145,h+.255,z-.19),(x+.265,h+.275,z-.07));rugb(b,(x-.17,h-.115,z+.212),.036,.065);[pot(b,(x-w+.05+.0,h+.03,z+.14),.6)]
    return b
def market(l):
    b=Bag();w=[.22,.25,.27][l-1];h=[.29,.31,.33][l-1];z=-.29;box2(b,0,z,w,.17,h);door(b,(0,0,z+.176),.140,.225);[arch(b,(s*w*.66,h*.55,z+.170),.036) for s in(-1,1)];dome(b,(0,h-.005,z),.125 if l<3 else .1,.15) if l<3 else None
    L=[(-.10,.16,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.36,.17,.42,.25,'Cloth','Cloth2'),(.36,.17,.42,.25,'Rug2','Cloth2')]
    for sx,sz,ww,d,c1,c2 in L:awning(b,sx,sz,ww,d,.28,c1,c2);[crate2(b,(sx+(i-1)*ww*.30,.166,sz+d*.27),.040,(('Orange','Red'),('Rug3',),('Fruit','Leaf2'))[(i+(sx>0))%3]) for i in range(3)]
    if l==1:camel(b,(.40,0,.20),1.05,-1.2);pot(b,(.22,.045,.36),1.0)
    else:camel(b,(.02,0,.46),1.0,-.6)
    pebbles(b,[(.06,.42,.05),(.12,.53,.045)] if l==1 else [(0,.00,.05),(.02,.14,.05)]);[pot(b,(s*(w+.07),.045,z+.13),1.1,*(('Clay','Rug3') if s<0 else ('Blue','Gold'))) for s in(-1,1)]
    if l>1:rugb(b,(-w-.0,h*.0+.0,0),.01,.01) if 0 else [cyl(b,'Wood',(s*.13,-.02,.33),(s*.13,.0,.33),.01) for s in()]
    if l>2:   # an upper floor, two towers and lights
        turn(b,'Wall',(0,h-.01,z),[(0,.150),(.11,.145),(.115,.160),(.135,.160)],.0088);[arch(b,(S(a)*.148,h+.050,z+C(a)*.148),.030,(S(a),0,C(a))) for a in(-.9,0,.9)];dome(b,(0,h+.12,z),.140,.18);[minaret(b,s*(w+.045),z-.02,.040,.52) for s in(-1,1)]
        for s in(-1,1):post(b,(s*.13,0,.32),.33,.012,'Wood','Gold');post(b,(s*.61,0,.38),.31,.012,'Wood','Gold');lights(b,(s*.13,.32,.32),(s*.61,.30,.38),('Glow','Red','Glow','Gem'))
        rugb(b,(0,.006,.20),.075,.115,(0,1,0))
    return b
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.58;hh=[.10,.14,.17][l-1];g=.62
    f=lambda p:np.maximum(np.maximum(abs(np.hypot(p[...,0],p[...,2])-R)-.040+.10*(p[...,1]-.05)*.4,abs(p[...,1]-hh/2)-hh/2-.004),p[...,2]-abs(p[...,0])*1.35)*.9;b.add(f,(-R-.07,-.01,-R-.07),(R+.07,hh+.02,R+.07),'Wall',.0100,None,.22);[slab(b,'Wall2',(C(a)*R-.026,hh-.01,S(a)*R-.026),(C(a)*R+.026,hh+.032,S(a)*R+.026)) for a in np.linspace(np.pi/2+.72,np.pi/2+2*np.pi-.72,24)]
    for s in(-1,1):a=np.pi/2+s*.66;x,z=C(a)*R,S(a)*R;turn(b,'Wall',(x,0,z),[(-.01,.066),(.02,.060),(hh+.07,.052),(hh+.075,.062),(hh+.10,.062)],.0080);(dome(b,(x,hh+.095,z),.052,.080) if l>1 else b.ball((x,hh+.125,z),(.030,)*3,'Gold',m=12))
    target(b,(.26,.17,-.30),.115,(-.4,0,1));dummy(b,(-.27,0,.02),1.05,.3);sword(b,(.34,.02,.10),(.30,.27,.13),1.1);[pot(b,(X,.045,Z),.95,*q) for X,Z,q in((.42,-.10,('Clay','Rug3')),(.44,.02,('Blue','Gold')))]
    if l>1:   # shade for a break, a rack and a second dummy
        dummy(b,(.06,0,-.08),.95,-.4);rack(b,(-.03,0,-.43),4);[cyl(b,'Wood',(x,-.02,z),(x,h,z),.011) for x,z,h in((-.47,-.10,.30),(-.24,-.10,.27),(-.40,-.36,.33),(-.20,-.36,.30))];panel(b,'Cloth',(-.49,.335,-.38),(-.49,.285,-.08),V(.31,0,0),.010);rugb(b,(-.34,.024,-.23),.075,.095,(0,1,0));[b.ball((-.34+q*.03,.045,-.25+q*.06),(.034,.020,.034),('Rug2','Rug3')[q>0],m=10) for q in(-1,1)]
    if l>2:   # a gate, a tower to look out from and fire bowls
        xg=S(.66)*R;zg=C(.66)*R
        b.add(lambda p:np.maximum(np.maximum(abs(p[...,0])-xg,abs(p[...,1]-.36)-.050),abs(p[...,2]-zg)-.030),(-xg-.02,.29,zg-.05),(xg+.02,.43,zg+.05),'Wall2',.0088,None,.26);merlons(b,0,zg,xg-.06,.012,.41,.028,.036,'Wall');[turn(b,'Wall',(s*xg,hh+.06,zg),[(0,.050),(.17,.046)],.0080) for s in(-1,1)];b.ball((0,.36,zg+.034),(.034,.034,.010),'Gold',m=16);b.ball((0,.36,zg+.043),(.018,.018,.008),'Gem',m=12)
        for s in(-1,1):dome(b,(s*xg,hh+.225,zg),.058,.090);turn(b,'Wall2',(s*xg,hh+.205,zg),[(0,.058),(.03,.058)],.0070)
        minaret(b,-.36,-.42,.060,.52) if 0 else None;[(turn(b,'Gold',(s*.27,0,.56),[(0,.034),(.015,.012),(.13,.012),(.15,.046),(.17,.048)],.0062),fire(b,'Fire',(s*.27,.165,.56),(s*.27+.01,.27,.56),.028,(.01,0,0)),fire(b,'Core',(s*.27,.165,.572),(s*.27,.225,.572),.016)) for s in(-1,1)]
    return b
def cat(b,c,s=1,sl='Gold'):   # a resting stone lion with a striped cloth on its head
    c=V(*c);P=lambda p:(p-c)/s
    b.add(lambda p:(lambda q:sm(.030,ell(q,(0,.085,-.09),(.085,.085,.165)),ell(q,(0,.110,.050),(.080,.105,.075)),cone(q,(.062,.030,.03),(.062,.030,.215),.034,.032),cone(q,(-.062,.030,.03),(-.062,.030,.215),.034,.032),ell(q,(.085,.050,-.17),(.045,.055,.070)),ell(q,(-.085,.050,-.17),(.045,.055,.070)),ell(q,(0,.245,.075),(.062,.072,.062)))*s)(P(p)),c+V(-.16,-.01,-.29)*s,c+V(.16,.34,.27)*s,sl,.0086,None,.26)
    hd=lambda p:(lambda q:np.maximum(sm(.02,ell(q,(0,.262,.050),(.100,.085,.070)),cone(q,(.080,.25,.055),(.108,.125,.080),.034,.024),cone(q,(-.080,.25,.055),(-.108,.125,.080),.034,.024)),-ell(q,(0,.232,.115),(.060,.068,.060)))*s)(P(p));lo,hi=c+V(-.16,.08,-.04)*s,c+V(.16,.37,.16)*s;b.add(hd,lo,hi,'Trim',.0072,None,.28);b.add(lambda p:np.maximum(hd(p)-.0035,.0068*s-abs(((p[...,1]-c[1])/s%.040)*s-.020*s)*0-(abs(((p[...,1]-c[1])/s%.040)-.020)-.0105)*-s if 0 else (abs(((p[...,1]-c[1])/s%.040)-.020)-.0085)*s),lo,hi,'Rug3',.0060,None,.32)
    [rod(b,sl,[c+V(-.02,.10,-.24)*s,c+V(.10,.12,-.26)*s,c+V(.14,.05,-.16)*s],[.014*s,.012*s,.016*s],.0060)];[(b.ball(c+V(e*.026,.255,.131)*s,(.013*s,.010*s,.007*s),'White',m=9),b.ball(c+V(e*.026,.255,.137)*s,(.006*s,.008*s,.004*s),'Dark',m=7)) for e in(-1,1)];b.ball(c+V(0,.232,.140)*s,(.011*s,.009*s,.009*s),sl,m=8);rod(b,'Dark',[c+V(-.022,.212,.132)*s,c+V(0,.207,.137)*s,c+V(.022,.212,.132)*s],.0045*s,.0046);b.ball(c+V(0,.335,.098)*s,(.014*s,.018*s,.014*s),'Red',m=9)
def pyramid(b,c,w,h,tip=.28):   # sand-colored blocks with a golden top
    c=V(*c);n=7
    for i in range(n):k=1-i/n;slab(b,('Stone','Wall2')[i%2],c+V(-w*k,h*(1-tip)*i/n,-w*k) if 0 else c+V(-w*(1-(1-tip)*i/n),h*(1-tip)*i/n,-w*(1-(1-tip)*i/n)),c+V(w*(1-(1-tip)*i/n),h*(1-tip)*(i+1)/n,w*(1-(1-tip)*i/n)))
    t=c+V(0,h*(1-tip),0);q=w*tip;P,N,I=[],[],[]
    for a in range(4):
        d=V(C(a*np.pi/2),0,S(a*np.pi/2));e=V(-d[2],0,d[0]);A=[t+d*q+e*q,t+d*q-e*q,t+V(0,h*tip,0)];m=np.cross(A[1]-A[0],A[2]-A[0]);m/=np.linalg.norm(m);o=[0,1,2]
        if m@d<0:m=-m;o=[0,2,1]
        k=len(P);P+=A;N+=[m]*3;I.append([k+j for j in o])
    b.put(np.array(P),np.array(N),np.array(I),'Gold')
def mon(l):
    b=Bag();y=0
    for i in range(l+(l<3)):r=.50-.10*i;block(b,(0,y+.034,0),(r,.036,r),('Stone2','Stone')[i%2],14);y+=.070
    if l==1:b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]),abs(p[...,2]))-.075+.055*(p[...,1]-y),abs(p[...,1]-y-.24)-.24),(-.10,y-.01,-.10),(.10,y+.50,.10),'Wall2',.0084,None,.26);pyramid(b,(0,y+.475,0),.052,.075,.999);[bar(b,'Trim',(q2,y+.10+.075*i,.072-.0040*i),(.018 if i%2 else .030,.010,.005)) for i in range(5) for q2 in((-.018,.022) if i%2 else (0,))];[pot(b,(s*.33,.115,.33),1.2,*(('Clay','Rug3') if s<0 else ('Blue','Gold'))) for s in(-1,1)]
    elif l==2:cat(b,(0,y,-.02),1.25)
    else:   # a big golden lion in front of a pyramid
        pyramid(b,(0,y,-.20),.285,.62);cat(b,(0,y+.0,.245) if 0 else (0,y,.215),1.15)
    if l>1:
        for s in(-1,1):
            z=.40 if l==2 else .42;turn(b,'Gold',(s*.40,.07,z),[(0,.040),(.02,.014),(.13,.014),(.155,.056),(.175,.058)],.0066);[fire(b,('Fire','Core')[i],(s*.40,.235,z+.012*i),(s*.40+.012*(1-i),.36-.06*i,z+.012*i),.034-.012*i,(.012,0,0)) for i in(0,1)]
    if l>2:
        for s in(-1,1):o=V(s*.40,.07,-.05);b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]-o[0]),abs(p[...,2]-o[2]))-.042+.050*(p[...,1]-y),abs(p[...,1]-o[1]-.21)-.21),o-V(.06,.01,.06),o+V(.06,.44,.06),'Wall2',.0080,None,.26);pyramid(b,o+V(0,.415,0),.028,.050,.999)
    rugb(b,(0,.074,.42),.10,.055,(0,1,0)) if l<3 else pebbles(b,[(0,.55,.05)]);return b
BUILDS=[('hall','Desert Palace',hall,N,('guard',.21,.60)),('work','Workshop',work,N,('starter',.14,.32)),('market','Market',market,N,('starter',.20,.46)),('yard','Training yard',yard,N,('guard',.05,.26)),('mon','Monument',mon,N,('starter',.24,.58))]
if __name__=='__main__':publish_builds(BUILDS,'desert')
