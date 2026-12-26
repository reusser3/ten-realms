"""The five buildings and the plants of the Greek and Roman realm"""
from build import *
N=dict(Marble='#f6efe2',Marble2='#dfd2ba',Wall='#f0e4cd',Roof='#c9603a',Roof2='#b04f2e',Wood='#7a4e30',Trim='#2f6fb0',Stone='#cfc4ae',Stone2='#b8ab94',Iron='#59606b',Gold='#e8b53a',Brass='#e8b53a',Glow='#ffd873',Sand='#e6cf98',Rope='#d9c08a',Cloth='#b5402a',Cloth2='#f7f1e3',Emblem='#f7f1e3',Red='#c8432f',White='#fffaf0',Straw='#dcb95e',Bark='#6b4a36',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f4ece6',Clay='#c8693a',Clay2='#2a2a35',Fruit='#7a4fa0',Leaf='#7f9a4a',Leaf2='#9fb45e',Olive='#6f8a45',Water='#4fb8c8',Dark='#1a1613',Laurel='#5f9a4a')
def steps(b,c,w,d,n,h=.035,out=.045,sl=('Marble2','Marble')):c=V(*c);[block(b,c+V(0,h*(i+.5),0),(w+out*(n-1-i),h*.5+.002,d+out*(n-1-i)),sl[i%2],12) for i in range(n)];return c[1]+n*h
def gable(b,c,w,d,h,roof='Roof',trim='Marble',tiles=.055):   # a tiled roof that shows a triangle at the front
    c=V(*c);k=h/w;q=1/np.sqrt(1+k*k);f=lambda p:np.maximum((abs(p[...,0]-c[0])*k+p[...,1]-c[1]-h)*q,np.maximum(c[1]-p[...,1],abs(p[...,2]-c[2])-d))
    b.add(lambda p:np.maximum(f(p)+.020,abs(p[...,2]-c[2])-d+.028),c-V(w,.01,d)-.01,c+V(w,h,d)+.01,trim,.0095,None,.22)
    [panel(b,roof,c+V(0,h+.004,-d-.030),c+V(s*(w+.034),-k*.034+.004,-d-.030),V(0,0,2*d+.060),.024) for s in(-1,1)]
    [ribs(b,'Roof2',c+V(s*.004,h+.014,-d-.028),c+V(s*(w+.030),-k*.030+.014,-d-.028),V(0,0,2*d+.056),max(5,int(2*d/tiles)),.0125) for s in(-1,1)]
    for s in(-1,1):b.ball(c+V(0,h+.020,s*(d+.016)),(.030,.034,.022),'Gold',m=12);[b.ball(c+V(q2*(w+.010),.012,s*(d+.016)),(.022,.024,.018),'Gold',m=10) for q2 in(-1,1)]
    rod(b,roof,[c+V(0,h+.018,-d-.02),c+V(0,h+.018,d+.02)],.018,.0068)
def cols(b,xs,z,y0,y1,r=.028):[column(b,'Marble',x,y0,y1,z,r,'Marble') for x in xs]
def beam(b,c,w,d,h=.03):block(b,c,(w,h,d),'Marble',12);n=int(w/.045);[block(b,(c[0]+(i-(n-1)/2)*2*w/n,c[1],c[2]+d),(.012,h*.62,.006),'Trim',9) for i in range(n)]
def amph(b,c,s=1,sl='Clay',band='Clay2'):
    c=V(*c);turn(b,sl,c,[(0,.030*s),(.012*s,.022*s),(.07*s,.055*s),(.12*s,.056*s),(.155*s,.024*s),(.19*s,.024*s),(.20*s,.034*s)],.0062);turn(b,band,c+V(0,.092*s,0),[(0,.0575*s),(.022*s,.0585*s)],.0056);[rod(b,sl,[c+V(q*.022*s,.18*s,0),c+V(q*.062*s,.165*s,0),c+V(q*.050*s,.115*s,0)],.008*s,.0052) for q in(-1,1)]
def brazier(b,x,z,h=.24,y=0):turn(b,'Marble2',(x,y,z),[(0,.045),(.02,.040),(.03,.022),(h*.8,.020),(h*.86,.034)],.0062);turn(b,'Gold',(x,y+h*.86,z),[(0,.024),(.03,.054),(.04,.056)],.0056);[fire(b,('Fire','Core')[i],(x+.012*i,y+h+.02,z),(x+.01-.02*i,y+h+.125-.04*i,z),.028-.008*i,(.01,0,0)) for i in(0,1)]
def owl(b,c,s=1,sl='Gold'):   # a golden owl
    c=V(*c);b.add(lambda p:sm(.03*s,ell(p,c+V(0,.13*s,0),(.085*s,.125*s,.075*s)),ell(p,c+V(0,.27*s,.008*s),(.080*s,.066*s,.068*s)),cone(p,c+V(.052*s,.30*s,0),c+V(.072*s,.365*s,0),.024*s,.005*s),cone(p,c+V(-.052*s,.30*s,0),c+V(-.072*s,.365*s,0),.024*s,.005*s))-.0022*S(p[...,1]*90/s)*S(p[...,0]*70/s)*(p[...,1]<c[1]+.2*s),c-V(.12,.01,.11)*s,c+V(.12,.39,.11)*s,sl,.0078,None,.28)
    for q in(-1,1):fin(b,'Brass',c+V(q*.070*s,.21*s,-.005*s),c+V(q*.110*s,.02*s,-.02*s),.055*s,.014*s,(q,.1,.3),.5,g=.0062);b.ball(c+V(q*.036*s,.282*s,.060*s),(.028*s,.028*s,.012*s),'White',(q*.2,0,1),m=14);b.ball(c+V(q*.036*s,.282*s,.071*s),(.014*s,.014*s,.007*s),'Dark',(q*.2,0,1),m=10);b.ball(c+V(q*.034*s,.006*s,.055*s),(.028*s,.014*s,.034*s),'Brass',m=10)
    rod(b,'Brass',[c+V(0,.268*s,.066*s),c+V(0,.240*s,.090*s)],[.014*s,.003*s],.0054)
def window2(b,c,s=.05,n=(0,0,1)):c=V(*c);pane(b,c,n,s)
def hall(l):   # half size: a temple
    b=Bag();w=[.42,.50,.56][l-1];d=[.36,.42,.45][l-1];h=[.33,.37,.42][l-1];y=steps(b,(0,0,0),w+.02,d+.02,l+1,.036,.045);n=[4,5,6][l-1];zf=d-.04;xs=np.linspace(-w+.05,w-.05,n)
    cols(b,xs,zf,y,y+h,.031);cols(b,xs[[0,-1]],-zf,y,y+h,.031);[cols(b,(s*(w-.05),),z,y,y+h,.031) for s in(-1,1) for z in np.linspace(-zf,zf,4)[1:-1]]
    block(b,(0,y+h/2,-.06),(w*.68,h/2,d*.62),'Wall',10);door(b,(0,y,-.06+d*.62),.150,.235);[pane(b,(s*w*.46,y+h*.56,-.06+d*.62),(0,0,1),.040) for s in(-1,1)];[pane(b,(s*w*.68,y+h*.56,z),(s,0,0),.040) for s in(-1,1) for z in(-.16,.06)]
    beam(b,(0,y+h+.030,0),w,d);gable(b,(0,y+h+.060,0),w+.035,d+.02,[.17,.20,.22][l-1]);t=y+h+.06;b.ball((0,t+.075,d-.006),(.050,.050,.012),'Gold',m=20);b.ball((0,t+.075,d+.003),(.026,.026,.010),'Trim',m=14)
    for s in(-1,1):brazier(b,s*(.17 if l<3 else .20),d+.13+.02*l,.22);pebbles(b,[(s*.05,d+.17+.045*l,.040)])
    if l==1:amph(b,(-.42,0,.50),.75);amph(b,(.46,0,.47),.6)
    if l>1:
        for s in(-1,1):o=V(s*(w+.055 if l<3 else .50),0,d+.02 if l<3 else .50);turn(b,'Marble2',o,[(0,.075),(.03,.066),(.10,.060),(.125,.072)],.0068);owl(b,o+V(0,.125,0),.52);banner2(b,(s*w*.40,y+h-.01,zf+.040),.10,.20,'Cloth',lambda u,v:np.hypot(u,v)-.024)
    if l>2:   # a round dome behind the front, with a gold top
        Y=t+.10;turn(b,'Marble',(0,Y,-.10),[(-.05,.27),(.06,.27),(.065,.285),(.12,.285)],.0100);[pane(b,(S(a)*.272,Y+.035,-.10+C(a)*.272),(S(a),0,C(a)),.026) for a in np.arange(8)*.785+.39];b.ball((0,Y+.115,-.10),(.265,.225,.265),'Roof',m=34);[rod(b,'Roof2',[V(S(a)*C(t)*.267,Y+.115+S(t)*.227,-.10+C(a)*C(t)*.267) for t in np.linspace(0,1.35,6)],.008,.0068) for a in np.arange(12)*.5236];[b.ball((0,Y+q,-.10),(r,r*.9,r),'Gold',m=14) for q,r in((.345,.050),(.395,.028),(.430,.014))]
    return b
def villa(b,x,z,w,d,h,rh,l=1):   # a plain house with a tiled roof
    block(b,(x,h/2,z),(w,h/2,d),'Wall',10);block(b,(x,.022,z),(w+.012,.022,d+.012),'Marble2',10);gable(b,(x,h,z),w+.045,d+.035,rh);door(b,(x-.0,.005,z+d+.004),.150,.245);[pane(b,(x+s*w*.62,h*.58,z+d+.002),(0,0,1),.040) for s in(-1,1)]
def work(l):
    b=Bag();w=[.25,.27,.29][l-1];h=[.32,.36,.40][l-1];x,z=-.20,-.20;villa(b,x,z,w,.20,h,.15)
    # a pottery oven with a fire, and a potter's shelf
    k=V(.33,0,-.20);b.add(lambda p:np.maximum(np.maximum(ell(p,k,(.165,.24,.165)),-p[...,1]),-ell(p,k+V(0,.06,.16),(.055,.075,.10)))+.0035*np.clip(1-abs(S(p[...,1]*np.pi/.045))*4,0,1),k-V(.18,.01,.18),k+V(.18,.26,.18),'Clay',.0082,None,.28);b.ball(k+V(0,.045,.10),(.050,.036,.03),'Fire',m=12);fire(b,'Core',k+V(0,.04,.13),k+V(.006,.13,.125),.022,(.01,0,0));turn(b,'Clay',k+V(0,.215,0),[(0,.050),(.08,.040),(.085,.052),(.11,.052)],.0066);puffs(b,'Steam',[(.33,.37,-.20,.040),(.29,.44,-.19,.052),(.23,.52,-.20,.062)],.03,.0086)
    turn(b,'Bark',(.30,0,.30),[(-.01,.075),(.02,.066),(.115,.062)],.0066,.003);turn(b,'Cut',(.30,.113,.30),[(0,.058),(.007,.056)],.0060);anvil2(b,(.29,.120,.30),.9);hammer2(b,(.41,.02,.40),(.35,.25,.34),1.05);[amph(b,q,s) for q,s in(((-.50,0,.20),.95),((-.38,0,.31),.72),((-.53,0,.35),.62))];pebbles(b,[(-.19,.13,.055),(-.12,.26,.05),(-.17,.39,.045)])
    if l>1:   # a covered yard with a statue that is not finished
        for s in(-1,1):column(b,'Marble',.02+s*.0+(.13 if s<0 else .57)-.02,0,.34,-.02,.024,'Marble')
        X,Z=.02,.47;block(b,(X,.045,Z),(.085,.045,.075),'Marble2',9);b.add(lambda p:sm(.02,boxy(p,(X,.14,Z),(.060,.060,.050),5),ell(p,(X,.235,Z),(.048,.055,.046)),cone(p,(X-.05,.185,Z),(X-.095,.24,Z),.022,.016)),(X-.13,.07,Z-.08),(X+.09,.31,Z+.08),'White',.0068,None,.3);hammer2(b,(X+.10,.10,Z+.07),(X+.145,.115,Z+.02),.8);block(b,(.34,.355,-.03),(.27,.018,.035),'Marble',9)
        block(b,(.555,.14,.10),(.014,.14,.085),'Wood',9);[(block(b,(.525,y,.10),(.034,.008,.085),'Wood',9),[amph(b,(.522,y+.008,.055+.045*i*1.6),.36,('Clay','Trim')[(i+j)%2]) for i in range(2)]) for j,y in enumerate((.09,.20))]
    if l>2:   # a wooden crane lifts a marble block, and an upper floor
        A=V(-.51,0,.02);[rod(b,'Wood',[A+V(q*.05,0,.0),A+V(0,.56,.0)],[.018,.014],.0062) for q in(-1,1)];rod(b,'Wood',[A+V(0,.50,0),A+V(0,.62,.30)],.014,.0060);rod(b,'Rope',[A+V(0,.61,.28),A+V(0,.40,.28)],.005,.0048);block(b,A+V(0,.365,.28),(.050,.038,.046),'Marble',8);block(b,(x,h+.235,z-.02),(.150,.085,.12),'Wall',9);gable(b,(x,h+.32,z-.02),.185,.15,.11);[pane(b,(x+s*.07,h+.245,z+.102),(0,0,1),.030) for s in(-1,1)];brazier(b,.56,.44,.20)
    return b
def stoa(b,x,z,w,h,l):   # a long hall of columns with a tiled roof that slopes to the front
    n=int(w/.10)+1;block(b,(x,.016,z),(w+.03,.016,.17),'Marble2',12);[column(b,'Marble',q,.03,h,z+.135,.023,'Marble') for q in np.linspace(x-w+.02,x+w-.02,n)];block(b,(x,h/2,z-.11),(w,h/2,.030),'Wall',10);panel(b,'Roof',(x-w-.045,h+.055+.070,z-.200),(x-w-.045,h+.055-.070,z+.200),V(2*w+.09,0,0),.030);ribs(b,'Roof2',(x-w-.04,h+.055+.070+.012,z-.200),(x-w-.04,h+.055-.070+.012,z+.200),V(2*w+.08,0,0),int((2*w+.08)/.055),.0125);block(b,(x,h-.022,z+.135),(w+.02,.016,.026),'Marble',10)
def market(l):
    b=Bag();w=[.34,.46,.56][l-1];stoa(b,0,-.30,w,.34 if l<3 else .37,l);from build_mushroom import awning
    L=[(0,.10,.46,.24,'Cloth','Cloth2')] if l==1 else [(-.33,.14,.40,.24,'Cloth','Cloth2'),(.33,.14,.40,.24,'Trim','Cloth2')]
    for sx,sz,ww,d,c1,c2 in L:awning(b,sx,sz,ww,d,.27,c1,c2);[crate2(b,(sx+(i-1)*ww*.30,.166,sz+d*.27),.040,(('Fruit','Red'),('Olive',),('Gold','Red'))[(i+(sx>0))%3]) for i in range(3)]
    [amph(b,q,s) for q,s in(((.40,0,.20),1.0),((.50,0,.10),.75))] if l==1 else [amph(b,q,s) for q,s in(((-.60,0,.02),.8),((.60,0,.0),.9))]
    pebbles(b,[(.10,.34,.05),(-.02,.46,.045)] if l==1 else [(0,.10,.05),(.02,.24,.05)]);b.ball((0,.40 if l<3 else .43,-.085),(.062,.062,.014),'Gold',m=20);b.ball((0,.40 if l<3 else .43,-.071),(.036,.036,.008),'Brass',m=14)
    if l==2:turn(b,'Marble2',(0,0,.44),[(0,.075),(.03,.064),(.12,.055),(.14,.068)],.0068);owl(b,(0,.14,.44),.48)
    if l>2:   # a fountain and lanterns
        turn(b,'Marble',(0,0,.44),[(0,.165),(.045,.160),(.055,.172),(.07,.172)],.0080);turn(b,'Water',(0,.050,.44),[(0,.150),(.012,.150)],.0070);turn(b,'Marble',(0,.05,.44),[(0,.035),(.12,.026),(.135,.085),(.150,.090)],.0066);turn(b,'Water',(0,.188,.44),[(0,.078),(.010,.078)],.0062);turn(b,'Marble',(0,.19,.44),[(0,.018),(.05,.016)],.0058);b.ball((0,.262,.44),(.026,.032,.026),'Gold',m=12);[rod(b,'Water',smooth([V(C(a)*.082,.196,.44+S(a)*.082),V(C(a)*.115,.16,.44+S(a)*.115),V(C(a)*.128,.07,.44+S(a)*.128)],6),.009,.0054) for a in np.arange(6)*1.047]
        for s in(-1,1):post(b,(s*.60,0,.36),.33,.014,'Marble','Gold');A,B2=V(s*.60,.32,.36),V(s*.13,.30,.27);Q=[A*(1-t)+B2*t-V(0,.07*4*t*(1-t),0) for t in np.linspace(0,1,9)];rod(b,'Rope',Q,.0045,.0048);[b.ball(Q[i]-V(0,.02,0),(.018,.022,.018),('Glow','Trim')[i%4==1],m=9) for i in(1,3,5,7)];block(b,(s*.40,.47,-.32),(.13,.055,.11),'Wall',9);gable(b,(s*.40,.525,-.32),.16,.135,.085);pane(b,(s*.40,.475,-.208),(0,0,1),.030)
    return b
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.60
    if l<3:   # a low marble wall with columns
        for i in range(9):
            a=np.pi/2+.55+i*(2*np.pi-1.10)/8;column(b,'Marble',C(a)*R,0,[.22,.30][l-1],S(a)*R,.026,'Marble')
        A=np.linspace(np.pi/2+.55,np.pi/2+2*np.pi-.55,33);rod(b,'Marble2',[V(C(a)*R,.035,S(a)*R) for a in A],.032,.0074)
        if l>1:rod(b,'Marble',[V(C(a)*R,.315,S(a)*R) for a in A],.024,.0070)
    else:   # a little colosseum, open at the front
        for fl,(y,h) in enumerate(((0,.27),(.27,.22))):
            f=lambda p:(lambda r,a,yy:np.maximum(np.maximum(abs(r-R)-.055,np.maximum(y-p[...,1],p[...,1]-y-h)),-np.minimum(np.maximum(abs(a)*R-.052,np.maximum(yy-h*.52,-yy)),np.hypot(a*R,yy-h*.52)-.052)))(np.hypot(p[...,0],p[...,2]),((np.arctan2(p[...,0],-p[...,2])/(2*np.pi/18)+.5)%1-.5)*2*np.pi/18,p[...,1]-y-.03)
            b.add(lambda p:np.maximum(f(p),p[...,2]-(.33 if fl==0 else .10)-.10*abs(p[...,0])),(-R-.08,y-.01,-R-.08),(R+.08,y+h+.01,R+.08),('Wall','Marble')[fl],.0105,None,.22);q=.33+.06 if fl==0 else .10+.06
            m=np.arcsin(min(1,q/R));A=np.linspace(np.pi-m*-1,2*np.pi+m,41) if 0 else np.linspace(np.pi-m,2*np.pi+m,41);rod(b,'Marble',[V(C(a)*R,y+h,S(a)*R) for a in A],.026 if fl else .060*.55,.0080)
        [banner2(b,(C(a)*.53,.46,S(a)*.53),.10,.15,('Cloth','Trim')[i%2],None,(-C(a),0,-S(a))) for i,a in enumerate((3.75,4.71,5.67))]
    target(b,(.26,.17,-.30) if l<3 else (.24,.17,-.34),.115,(-.4,0,1));dummy(b,(-.26,0,.04),1.05,.3);sword(b,(.34,.02,.08),(.30,.27,.11),1.1);b.ball((.42,.06,.18),(.080,.080,.018),'Red',(.3,.8,.5),m=20);b.ball((.426,.075,.19),(.028,.028,.018),'Gold',(.3,.8,.5),m=12)
    if l>1:
        dummy(b,(.06,0,-.10),.95,-.4);X0=-.12
        for q in(-1,1):post(b,(X0+q*.12,0,-.42),.22,.014)
        for y in(.09,.19):rod(b,'Wood',[V(X0-.135,y,-.42),V(X0+.135,y,-.42)],.010,.0056)
        [(rod(b,'Wood',[V(X0-.09+.06*i,0,-.39),V(X0-.09+.06*i,.32,-.41)],.007,.0050),fin(b,'Iron',(X0-.09+.06*i,.31,-.41),(X0-.09+.06*i,.385,-.415),.017,.007,(0,0,1),.6,g=.0050)) for i in range(4)]
        for s in(-1,1):brazier(b,s*.33,.50,.26)
    if l>2:
        for s in(-1,1):column(b,'Marble',s*.27,0,.40,.545,.030,'Marble')
        block(b,(0,.418,.545),(.33,.024,.045),'Marble',10);gable(b,(0,.440,.545),.34,.045,.115);b.ball((0,.485,.592),(.030,.030,.010),'Gold',m=14);turn(b,'Gold',(.0,.0,.0),[(0,.001),(.002,.001)],.01) if 0 else None
    return b
def mon(l):
    b=Bag();y=0
    for i in range(l+1):r=.56-.105*i;turn(b,('Marble2','Marble')[i%2],(0,y,0),[(0,r),(.060,r-.004),(.070,r-.020)],.0092);y+=.070
    if l==1:column(b,'Marble',0,y,y+.36,0,.055,'Marble');block(b,(.24,y+.045,.10),(.075,.042,.042),'Marble',2.6);amph(b,(0,y+.37,0),1.0,'Gold','Trim')
    else:block(b,(0,y+.085,0),(.150,.085,.140),'Marble',9);block(b,(0,y+.176,0),(.175,.014,.165),'Marble2',9);b.ball((0,y+.085,.141),(.050,.050,.010),'Gold',m=18);y+=.188;owl(b,(0,y,0),1.35 if l==2 else 1.55)
    n=4 if l<3 else 6
    for i in range(n):
        a=i*2*np.pi/n+(np.pi/4 if n==4 else np.pi/6);x,z=C(a)*.485,S(a)*.485
        if l==3:column(b,'Marble',x,.06,.50,z,.028,'Marble');b.ball((x,.54,z),(.034,.034,.034),'Gold',m=12)
        else:brazier(b,x,z,.22,.055) if l==2 else None
    if l>2:rod(b,'Marble',[V(C(a)*.485,.515,S(a)*.485) for a in np.linspace(np.pi/2+.55,np.pi/2+2*np.pi-.55,41)],.022,.0072);[brazier(b,s*.17,.50,.20) for s in(-1,1)]
    if l>1:   # a wreath of laurel leaves around the stone
        A=np.linspace(-.4,np.pi+.4,15);[fin(b,'Laurel',(C(a)*.105,y-.105+S(a)*.085,.152),(C(a+.30)*.135,y-.105+S(a+.30)*.110,.158),.020,.006,(0,0,1),.6,g=.0056) for a in A] if 0 else None
    pebbles(b,[(.03,.61,.045)]);return b
BUILDS=[('hall','Great Temple',hall,N,('senator',.07,.60)),('work','Workshop',work,N,('starter',.12,.32)),('market','Market',market,N,('starter',.24,.40)),('yard','Training yard',yard,N,('legion',.05,.28)),('mon','Monument',mon,N,('starter',.33,.56))]
if __name__=='__main__':publish_builds(BUILDS,'greek')
