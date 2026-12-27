"""The six new shops for every realm. A realm gives a style S: how its houses, upper floors, stalls and lamps look, its colors, and its own centerpieces.
The layouts and the goods are shared. The port is a small stand: it stands on the last bit of the dock and never gets wider than PORT."""
from shop_goods import *
import sys,colorsys
from build_mushroom_shops import awn,signpost,fence,bed,minis,lifebuoy,coil,ringdeck2,ang,N as NM
import build_mushroom_shops as MS
from build_mushroom import glows
KINDS=('fish','butcher','bakery','port','garden','decor');CAPS=dict(fish='CapF',butcher='CapM',bakery='CapB',port='CapP',garden='CapG',decor='CapD')
PORT=(.40,.26)   # half width and half depth of the port. The dock is .85 wide in this scale
def dark(c,k=.82):r,g,b=[int(c[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(int(q*k) for q in(r,g,b))
class Style:
    """colors N, shop colors pal, which slots of the realm's roofs take the shop color (re), and functions; see realms_shops.py"""
    def __init__(s,name,N,pal,re=('Roof','Roof2'),**k):
        s.name=name;s.re=re;s.N={**NM,'Stem':'#efe3c8','Spots':'#fff6e8','Moss':'#7fae4a',**N};s.k=0;s.__dict__.update(dict(win=lambda b,c,n,q:pane(b,c,n,q),post=lambda b,x,z,h:post(b,(x,0,z),h,.013),lampp=lambda b,x,z:(post(b,(x,0,z),.20,.011),lamp(b,(x,.13,z+.028),.5,.02)),roofd=None,ground=lambda b,k,l:None,wonder={},leaf='Leaf',step='Stone'));s.__dict__.update(k)
        for q,c in zip(KINDS,pal):s.N[CAPS[q]]=c;s.N[CAPS[q]+'2']=dark(c)
    def tint(s,b,f,k):   # draws f and gives its roofs the color of shop k
        q=Bag();r=f(q);m={a:CAPS[k]+('' if i==0 else '2') for i,a in enumerate(s.re)};q.L=[(v,n,I,m.get(sl,sl),*x) for v,n,I,sl,*x in q.L];move(b,q,(0,0,0));return r
    def House(s,b,k,x,z,w,h,dr=True):return s.tint(b,lambda q:s.house(q,x,z,w,h,k,dr),k)   # returns the front of the wall (z) and the top of the roof (y)
    def Upper(s,b,k,x,z,y,w,h=.13):return s.tint(b,lambda q:s.upper(q,x,z,y,w,h,k),k)
    def Wing(s,b,k,x,z,w=.12,h=.26):return s.tint(b,lambda q:s.wing(q,x,z,w,h,k),k)
    def Stall(s,b,k,c,w,d,r=0,y=.35,c2='Cloth2',n=7):
        q=Bag();[s.post(q,a*w*.46,e*d*.42,y-.012 if e<0 else y-.075) for a in(-1,1) for e in(-1,1)]
        if s.roofd:s.tint(q,lambda g:s.roofd(g,w*1.10,d*1.12,y+.010,k),k)
        else:awn(q,w*1.10,d*1.12,y+.012,y-.070,CAPS[k],c2,n)
        block(q,(0,.072,d*.20),(w*.46,.072,d*.16),'Wood',8);block(q,(0,.150,d*.20),(w*.50,.011,d*.22),'Trim',8);move(b,q,c,r)
    def Path(s,b,P):pebbles(b,P,s.step)
    def Wonder(s,b,k,i):s.tint(b,lambda q:s.wonder[k](q,i),k) if k in s.wonder else None
def chim(b,c,h=.17,r=.040,sl='Stone2',smoke=True):c=V(*c);lathe(b,(sl,),c,[(0,r*1.1),(h*.85,r*.9),(h*.86,r*1.25),(h,r*1.25),(h,r*.8)],12);smoke and puffs(b,'Steam',[tuple(c+V(0,h+.045,0))+(r*.9,),tuple(c+V(-.03,h+.115,.01))+(r*1.2,),tuple(c+V(.015,h+.19,0))+(r*1.4,)],.02,.0082)
def fish_(st,l):
    b=Bag();k='fish';w=[.185,.205,.22][l-1];h=[.27,.30,.33][l-1];x,z=-.12,-.22;f,top=st.House(b,k,x,z,w,h);st.ground(b,k,l)
    fish(b,(x+.02,top+.085,z),(1,.12,.45),.105+.012*l,'Fish2');cyl(b,'Gold',(x,top-.05,z),(x,top+.055,z),.010,8)
    st.Stall(b,k,(.31,0,.22),.42,.26);icebox(b,(.215,.161,.282),.078,.055,.045,s=.046);icebox(b,(.405,.161,.282),.078,.055,.045,('Fish2','Fish3'),s=.046);st.Path(b,[(x,f+.10,.050),(x+.05,f+.22,.047),(x,f+.34,.044)])
    kx,kz=(-.44,.12) if l<3 else (-.30,.44);keg(b,(kx,.062,kz),.052,.062);[fish(b,(kx+C(a)*.018,.155,kz+S(a)*.018),(C(a)*.3,1,S(a)*.3),.040,('Fish','Fish3','Fish2')[i],up=(S(a),0,-C(a))) for i,a in enumerate((0,2.1,4.2))];crab(b,(-.32,0,.32) if l<3 else (-.16,0,.54),.042,'Red',.5)
    if l<3:[st.post(b,q,w2,.28) for q,w2 in((-.60,.16),(-.40,.50))];hangfish(b,(-.60,.265,.16),(-.40,.265,.50),4 if l==1 else 5,.040)
    if l>1:t=st.Wing(b,k,.37,-.24,.135,.25);chim(b,(.40,t-.10,-.27),.18);board(b,(-.02,.115,.44),.070,(.15,.18,1),'Fish',True);st.lampp(b,-.56,-.10) if l<3 else None
    if l>2:st.Wonder(b,k,dict(x=-.45,z=.04,top=top,hx=x,hz=z,f=f));st.post(b,.565,.40,.33);lights(b,(x+w*.9,h*.95,f+.02),(.565,.325,.40),('Glow','Teal','Violet'),.04,5)
    return b
def butcher_(st,l):
    b=Bag();k='butcher';w=[.20,.215,.23][l-1];h=[.28,.31,.34][l-1];x,z=.06,-.22;f,top=st.House(b,k,x,z,w,h);st.ground(b,k,l);X0,X1,Z=-.55,-.24,.17
    [st.post(b,q,Z,.30) for q in(X0,X1)];hangmeat(b,(X0-.02,.285,Z),(X1+.02,.285,Z),5,.038);stump(b,(.44,0,.30),.068,.10);cleaver(b,(.445,.150,.305),.062,(.2,.1,1),-1.15);steak(b,(.415,.104,.345),.036,.5);st.Path(b,[(x,f+.10,.05),(x-.05,f+.22,.047),(x,f+.34,.044)])
    if l==1:p=signpost(b,(.52,0,.04),.36,.17,-1);ham(b,p-V(0,.055,0),.048,(1,-.12,.001));logs(b,(-.42,0,-.14),2,.075,.026,(1,0,.3))
    if l>1:t=st.Wing(b,k,-.38,-.22,.125,.26);chim(b,(-.41,t-.10,-.25),.19);grill(b,(.46,0,.06),.9);board(b,(-.12,.115,.44),.070,(-.1,.18,1),'Meat',True);keg(b,(-.58,.055,-.03),.042,.055)
    if l>2:t=st.Upper(b,k,x-.02,z,top-.045 if not hasattr(st,'uy') else st.uy(top,'butcher'),.115,.14);dx,dy,dz=getattr(st,'cl',(w+.02,.03,.12));cleaver(b,(x+dx,top+dy,z+dz),.165,(-.45,.1,1),-1.05);spit(b,(-.38,0,.46),1.0);st.lampp(b,.26,.44);st.Wonder(b,k,dict(x=x,z=z,top=t,f=f,w=w,h=h))
    return b
def sails(b,o,L=.27,c1='Sail',c2=None,n=4,a0=.5,tail=.15):   # the wheel of a windmill, looking to +z
    o=V(*o);cyl(b,'Wood',o-V(0,0,tail),o+V(0,0,.02),.016,9);egg(b,'Gold',o+V(0,0,.025),(0,0,.016),(.024,0,0),(0,.024,0),12,6)
    for i in range(n):a=a0+i*2*PI/n;d=V(C(a),S(a),0);s=V(-S(a),C(a),0);cyl(b,'Wood',o+d*.015,o+d*L,.008,6);panel(b,(c1,c2 or c1)[i%2],o+d*L*.27+s*.006+V(0,0,.004),o+d*L*.97+s*.006+V(0,0,.004),s*L*.27+V(0,0,-.018),.007);[cyl(b,'Wood',o+d*L*q+V(0,0,.010),o+d*L*q+s*L*.30+V(0,0,-.010),.0045,5) for q in(.28,.51,.74,.97)]
def bakery_(st,l):
    b=Bag();k='bakery';w=[.195,.21,.225][l-1];h=[.27,.30,.32][l-1];x,z=-.12,-.20;f,top=st.House(b,k,x,z,w,h);st.ground(b,k,l);oven(b,(.37,0,-.14),.98,.25,.30);puffs(b,'Steam',[(.37,.59,-.17,.036),(.34,.66,-.16,.048),(.39,.735,-.17,.056)],.02,.0080)
    sack(b,(-.46,0,.06),.060);sack(b,(-.54,0,.17),.052,top='White');wheat(b,(.17,0,.06),.16);st.Path(b,[(x,f+.10,.05),(x+.05,f+.22,.046),(x,f+.34,.042)])
    if l==1:p=signpost(b,(-.40,0,.40),.36,.18,1);pretzel(b,p-V(0,.060,0),.070);tabl(b,.30,.34,.15,.075,.115);loaf(b,(.21,.129,.34),.042,1.1);loaf(b,(.31,.129,.34),.042,1.1);basket(b,(.405,.129,.34),.038,.035)
    if l>1:st.Stall(b,k,(.32,0,.26),.44,.26);loaf(b,(.19,.161,.335),.038,1.1);loaf(b,(.26,.161,.335),.038,1.1);cake(b,(.345,.161,.33),.036,2);basket(b,(.44,.161,.335),.036,.034);basket(b,(.03,0,.42),.045,.055,'long');pretzel(b,(x,h+.05,f+getattr(st,'pz',.055)),.080,(0,.15,1));board(b,(-.42,.115,.38),.070,(-.2,.18,1),'Crust',True)
    if l==2:st.Upper(b,k,x,z,top-.045 if not hasattr(st,'uy') else st.uy(top,k),.105,.13)
    if l>2:st.Wonder(b,k,dict(x=x,z=z,top=top,f=f,w=w,h=h));st.lampp(b,-.27,.30)
    return b
def garden_(st,l):
    b=Bag();k='garden';w=[.175,.19,.215][l-1];h=[.27,.30,.32][l-1];x,z=(-.14,-.22) if l<3 else (-.10,-.20)
    if l<3:f,top=st.House(b,k,x,z,w,h)
    else:f,top=st.tint(b,lambda q:st.house(q,x,z,w,h,'flat',True),k);r=w*1.30;glass(b,(x,top,z),r,r*1.0,14,rib='Trim' if not hasattr(st,'rib') else st.rib,t=.0085,seed=4);st.seeds[st.crown](b,(x,top+r*.985,z),1.9)
    st.ground(b,k,l);A=st.seeds;bed(b,-.46,.22,.12,.055,(A[0],A[1],A[4]));bed(b,-.46,.37,.12,.055,(A[3],A[2],A[0]));st.Path(b,[(x,f+.09,.05),(x+.05,f+.21,.046),(x,f+.33,.044)]);tx,tz=(.27,.26) if l==1 else (.20,.38);tabl(b,tx,tz,.17,.075,.105)
    for i in range(3):c=(tx-.11+.11*i,.119,tz);potp(b,c,.036,.045,('Pot','CapF','CapD')[i]);A[(0,1,4)[i]](b,(c[0],.156,c[2]),.95)
    can(b,(.05,0,.32) if l==1 else (.0,0,.50),.052,'Tin',.5);sack(b,(.47,0,.16) if l==1 else (-.60,0,.08),.046,top='Soil');[potp(b,q,.032,.044) for q in(((.45,0,.36),(.52,0,.32),(.485,.044,.34)) if l==1 else ((.45,0,.48),(.52,0,.44),(.485,.044,.46)))];st.fence(b,[(-.62,0,.10),(-.64,0,.30),(-.58,0,.47),(-.32,0,.53)])
    if l>1:gx,gz=.37,-.10;q=.225;lathe(b,('Stone2',),(gx,0,gz),[(-.02,q*1.05),(.06,q*1.05),(.06,q*.9)],30);glass(b,(gx,.06,gz),q,.29,12,rib='Trim' if not hasattr(st,'rib') else st.rib,t=.008,seed=2);egg(b,'CapG',(gx,.355,gz),(0,.030,0),(.055,0,0),(0,0,.055),14,7);egg(b,'Gold',(gx,.390,gz),(0,.016,0),(.016,0,0),(0,0,.016),8,5);door(b,(gx+.07,.01,gz+q*.965),.095,.165,(.28,0,1),sill=False)
    if l>2:   # a flower arch over the path
        cx=x;P=[V(cx+.19*C(a),.18+.20*S(a),.44) for a in np.linspace(0,PI,13)];P=[V(cx+.19,0,.44)]+P+[V(cx-.19,0,.44)]
        for q in(-.03,.03):[cyl(b,'Wood',p+V(0,0,q),r+V(0,0,q),.0085,6) for p,r in zip(P[:-1],P[1:])]
        [cyl(b,'Wood',p-V(0,0,.03),p+V(0,0,.03),.006,5) for p in P[1:-1:2]];[MS.leafs(b,p,5,.050,.015,.4,('Leaf','Moss')[i%2],i) for i,p in enumerate(P[1:-1])];[egg(b,st.bloom[i%len(st.bloom)],p+V(0,.012,.035*(-1)**i),(.017,0,0),(0,.017,0),(0,0,.012),8,5) for i,p in enumerate(P[1:-1])];st.Wonder(b,k,dict(x=x,z=z,top=top,f=f,w=w))
    return b
def showw(b,c,s,pic,n=(0,0,1)):   # a big round show window in a flat wall, with something in it
    c=V(*c);d=V(*n);a=np.arctan2(d[0],d[2]);e=np.cross(V(0,1,0),d);egg(b,'Glow',c,d*.012,e*s,V(0,s,0),26,5);Q=[c+e*C(t)*s*1.03+V(0,S(t)*s*1.03,0)+d*.008 for t in np.linspace(0,2*PI,29)];[cyl(b,'Trim',p,q,s*.115,7) for p,q in zip(Q[:-1],Q[1:])];q=Bag();pic(q);move(b,q,c-V(0,s*.80,0)+d*.040,a);q=Bag();lathe(q,('Trim',),(0,0,0),[(-.020,s*.55),(0,s*.78),(.012,s*.78),(.012,0)],20);move(b,q,c-V(0,s*.90,0)+d*.042,a)
def rugset(b,x,z,cs=('Cloth','Cloth2','CapF'),ch='CapB',sh='CapM'):   # a round rug with a chair and a lamp
    for i,(sl,r) in enumerate(zip(cs,(.165,.140,.116))):lathe(b,(sl,),(x,.0085*(i>0)+.002*(i>1),z),[(0,r),(.008 if i==0 else .002,r),(.008 if i==0 else .002,0)],30)
    armchair(b,(x,.012,z-.02),.100,ch,.35);flamp(b,(x+.135,.010,z-.06),.25,sh)
def decor_(st,l):
    b=Bag();k='decor';w=[.215,.225,.235][l-1];h=[.28,.29,.30][l-1];x,z=-.08,-.22;f,top=st.House(b,k,x,z,w,h,False);st.ground(b,k,l);rd=getattr(st,'round',False)
    if not st.isround(k):door(b,(x-w*.48,.005,f+.004),.125,.205);showw(b,(x+w*.42,h*.56,f+.012),.080,lambda q:armchair(q,(0,0,0),.055,'CapF',0))
    else:R=f-z;a=-.48;door(b,(x+S(a)*R,.005,z+C(a)*R),.125,.205,(S(a),0,C(a)));a=.42;showw(b,(x+S(a)*(R+.004),h*.54,z+C(a)*(R+.004)),.080,lambda q:armchair(q,(0,0,0),.055,'CapF',0),(S(a),0,C(a)))
    rugset(b,.34,.34);st.Path(b,[(-.24,.14,.05),(-.21,.27,.046),(-.26,.39,.042)]);vase(b,(-.44,0,.14),.060,'CapF');vase(b,(-.52,0,.06),.045,'CapB','Violet')
    if l==1:p=signpost(b,(-.50,0,.34),.36,.17,1);q=Bag();armchair(q,(0,0,0),.055,'CapD');move(b,q,p-V(0,.085,0))
    if l>1:y=top-.045 if not hasattr(st,'uy') else st.uy(top,k);t=st.Upper(b,k,x,z,y,.15,.15);st.Wing(b,k,.37,-.22,.125,.26);clock(b,(-.57,0,.26),.27,.55);mirror(b,(-.42,.125,.42),.115,(.35,.18,1));[cyl(b,'Wood',(-.42+g*.05,.05,.405),(-.42+g*.06,0,.38),.008,6) for g in(-1,1)]
    if l>2:
        t=st.Upper(b,k,x,z,t-.045 if not hasattr(st,'uy') else st.uy(t,k),.105,.12);armchair(b,(x,t-.012,z+.005),.095,'CapF',0);sofa(b,(.03,0,.52),.075,'CapD',0);st.post(b,.565,.14,.33);lights(b,(x+w,top-.02,z+.06),(.565,.325,.14),('Glow','Pink','Teal'),.05,5);st.Wonder(b,k,dict(x=x,z=z,top=t,f=f,w=w))
    return b
def port_(st,l):   # x runs across the dock, z along it. The front (+z) looks at the land; here the dock ends
    b=Bag();k='port';W,D=PORT;cx=0 if l==1 else .165;w=.56 if l==1 else .40;y=.385;n=5
    st.Stall(b,k,(cx,0,.02),w,.30,y=y,n=n);m=(4 if l==1 else 3);[minis(b,(cx-w*.36+w*.72*i/(m-1),.161,.085),i,.044,('Sail','CapF','Cloth','CapD')[i],r=.4) for i in range(m)]
    if l==1:
        st.mark(b,(.0,y+.075 if not st.roofd else y+st.rh+.02,-.04),.8) if hasattr(st,'mark') else None
        coil(b,(-.335,0,.17),.036);keg(b,(.345,.045,-.12),.036,.045);MS.anchor(b,(-.345,.085,-.08),.078,(.3,.12,1));crate2(b,(.34,0,.14),.030,('Red','Fruit'),.3)
    if l>1:   # a small cabin beside the counter
        f,top=st.House(b,k,-.225,-.06,.115,[0,.25,.27][l-1],True);lifebuoy(b,(-.345,.055,.14),.036,(-.35,.35,1));coil(b,(-.10,0,.20),.034);keg(b,(.355,.045,-.18),.034,.045);crate2(b,(.345,0,.205),.028,('Red','Fruit'),.2);st.lampp(b,.375,.10) if 0 else None
        if l==2:cyl(b,'Gold',(-.225,top-.04,-.06),(-.225,top+.03,-.06),.006,6);minis(b,(-.225,top+.028,-.06),3,.055,'Sail','Gold',r=.3)
        if l>2:   # a small lookout with a light on the roof, and flags
            y2=top-.04;lathe(b,('White',),(-.225,y2,-.06),[(-.05,.068),(.04,.058),(.10,.052)],20);lathe(b,('Stripe',),(-.225,y2+.10,-.06),[(0,.052),(.045,.049)],20);q=Bag();ring(q,'Trim',(0,.185,0),.074,.0055,k=16);lathe(q,('Wood',),(0,0,0),[(.140,.04),(.140,.080),(.152,.080),(.152,.04)],20);[cyl(q,'Trim',(C(a)*.074,.15,S(a)*.074),(C(a)*.074,.187,S(a)*.074),.005,5) for a in np.arange(10)*PI/5];move(b,q,(-.225,y2,-.06));cyl(b,'Glow',(-.225,y2+.152,-.06),(-.225,y2+.225,-.06),.040,14);[cyl(b,'Trim',(-.225+C(a)*.042,y2+.152,-.06+S(a)*.042),(-.225+C(a)*.042,y2+.228,-.06+S(a)*.042),.005,5) for a in np.arange(6)*PI/3]
            st.tint(b,lambda q:st.lid(q,(-.225,y2+.228,-.06),.075,.065),k) if hasattr(st,'lid') else (lathe(b,(CAPS[k],),(-.225,y2+.228,-.06),[(0,.062),(.050,.022),(.065,0)],16),egg(b,'Gold',(-.225,y2+.300,-.06),(0,.012,0),(.012,0,0),(0,0,.012),8,5))
            A=V(-.17,y2+.17,-.04);B2=V(.375,y+.02,-.12);cyl(b,'Trim',(.375,0,-.12),(.375,y+.03,-.12),.008,6);Q=[A*(1-t)+B2*t-V(0,.05*4*t*(1-t),0) for t in np.linspace(0,1,9)];[cyl(b,'Rope',a,c,.0035,5) for a,c in zip(Q[:-1],Q[1:])];[panel(b,('Stripe','White','Navy',CAPS[k])[i%4],Q[i]-V(0,.002,0),Q[i]-V(0,.045,0),(Q[i+1]-Q[i])*.72,.005) for i in range(1,8)]
    v=np.concatenate([q[0] for q in b.L]);kx=min(1,W/abs(v[:,0]).max(),D/abs(v[:,2]).max());b.L=[(q*kx,*r) for q,*r in b.L];return b   # never bigger than the end of the dock
MAKE=dict(fish=fish_,butcher=butcher_,bakery=bakery_,port=port_,garden=garden_,decor=decor_);NAMES=dict(fish='Fish market',butcher='Butcher shop',bakery='Bakery',port='The port',garden='Garden',decor='Decor shop')
def publish(st,only=None):
    f0=f'beans/shops-{st.name}.json';old={q['id']:q for q in json.load(open(f0))} if os.path.exists(f0) else {};o=[]
    for k in KINDS:
        if only and k not in only and k in old:o.append(old[k]);continue
        if st.name=='mushroom' and k!='port':o.append(old[k]);continue
        M=[]
        for l in(1,2,3):
            bean.LIMIT=60000;b=MAKE[k](st,l);r=max(np.hypot(v[:,0],v[:,2]).max() for v,*_ in b.L);q=min(1,.74/r);b.L=[(v*q,*x) for v,*x in b.L];M.append(b.save());v=np.concatenate([x[0] for x in b.L]);print(st.name,k,l,M[-1]['t'],'top %.2f x %.2f z %.2f..%.2f k %.2f'%(v[:,1].max(),abs(v[:,0]).max(),v[:,2].min(),v[:,2].max(),q),[s for s in M[-1]['slots'] if s not in st.N],flush=True)
        S0={s for m in M for s in m['slots']};o.append(dict(id=k,name=NAMES[k],about=MS.ABOUT[k],build=1,size=1,colors={a:v for a,v in st.N.items() if a in S0},meshes=M));json.dump(o+[old[q] for q in KINDS[KINDS.index(k)+1:] if q in old],open(f0,'w'))
    json.dump(o,open(f0,'w'))
# ---------- small plants, for the five seeds of a realm: each gives f(bag, spot, size)
def P_flower(sl,h=.075,s=.021,mid='Gold',n=1,leaf='Leaf'):
    def f(b,c,k=1):
        c=V(*c);[(lambda o,hh:(bloom(b,o,hh*k,sl,s*k,mid)))(c+V(C(i*2.4),0,S(i*2.4))*.018*k*(i>0),h*(1-.18*i)) for i in range(n)];MS.leafs(b,c,4,.038*k,.011*k,.6,leaf)
    return f
def P_bell(sl,n=3,h=.09,leaf='Leaf'):   # hanging flowers
    def f(b,c,k=1):
        c=V(*c)
        for i in range(n):a=i*2*PI/n+.4;t=c+V(C(a)*.026,h*(.8+.12*(i%2)),S(a)*.026)*k;m=c+V(C(a)*.010,h*.95,S(a)*.010)*k;cyl(b,leaf,c,m,.004*k,5);cyl(b,leaf,m,t,.0035*k,5);lathe(b,(sl,),t,[(-.026*k,.014*k),(-.018*k,.011*k),(0,0)],9)
        MS.leafs(b,c,4,.045*k,.010*k,.8,leaf)
    return f
def P_tree(leaf,fruit=None,h=.055,r=.032,trunk='Bark',n=7):   # a small round tree, with fruit
    def f(b,c,k=1):
        c=V(*c);cyl(b,trunk,c,c+V(0,h,0)*k,.007*k,6,.005*k);o=c+V(0,h+r*.7,0)*k;[egg(b,leaf,o+V(x,y,z)*r*k,(q*r*k,0,0),(0,q*r*k*.9,0),(0,0,q*r*k),9,6) for x,y,z,q in((0,.1,0,.95),(.6,-.15,.2,.62),(-.6,-.1,.1,.64),(0,-.1,-.6,.6))]
        if fruit:[egg(b,fruit,o+V(C(a)*.95,.1+.5*S(a*1.7),S(a)*.9)*r*k,(.008*k,0,0),(0,.008*k,0),(0,0,.008*k),7,5) for a in np.arange(n)*2*PI/n]
    return f
def P_fern(sl,tip=None,n=7,l=.075,w=.013,up=.8):   # long leaves
    def f(b,c,k=1):
        c=V(*c);MS.leafs(b,c,n,l*k,w*k,up,sl)
        if tip:[egg(b,tip,c+V(C(a)*.030,.055+.008*(i%2),S(a)*.030)*k,(.010*k,0,0),(0,.010*k,0),(0,0,.010*k),8,5) for i,a in enumerate(np.arange(4)*1.571+.3)]
    return f
def P_vine(leaf,berry,frame_='Wood'):   # a vine on a small frame
    def f(b,c,k=1):
        c=V(*c);[cyl(b,frame_,c+V(q*.030,0,0)*k,c+V(q*.030,.095,0)*k,.004*k,5) for q in(-1,1)];[cyl(b,frame_,c+V(-.030,y,0)*k,c+V(.030,y,0)*k,.0035*k,5) for y in(.045,.092)];[egg(b,leaf,c+V(.034*S(i*2.1),.022+.012*i,.008*(-1)**i)*k,(.014*k,0,0),(0,.010*k,0),(0,0,.006*k),7,5) for i in range(7)];[egg(b,berry,c+V(x,y-.007*j,.012)*k,(.0065*k,0,0),(0,.0065*k,0),(0,0,.0065*k),6,4) for x,y in((-.015,.062),(.017,.080)) for j in range(3)]
    return f
def P_cactus(sl='Cactus',top='White',n=1,h=.075,r=.018):
    def f(b,c,k=1):
        c=V(*c);egg(b,sl,c+V(0,h*.48,0)*k,(0,h*.52*k,0),(r*k,0,0),(0,0,r*k),10,8);[(egg(b,sl,c+V(q*r*1.7,h*.52,0)*k,(0,h*.20*k,0),(r*.5*k,0,0),(0,0,r*.5*k),8,6),cyl(b,sl,c+V(0,h*.40,0)*k,c+V(q*r*1.6,h*.42,0)*k,r*.4*k,6)) for q in((-1,1) if n else ())];[egg(b,top,c+V(C(a)*.007,h*1.01,S(a)*.007)*k,(.008*k,0,0),(0,.005*k,0),(0,0,.008*k),7,4) for a in(0,2.1,4.2)]
    return f
def P_orb(sl,s2=None,n=4,h=.07,r=.014,stem='Leaf'):   # balls on stems, such as lanterns, clouds or bubbles
    def f(b,c,k=1):
        c=V(*c)
        for i in range(n):a=i*2.4;t=c+V(C(a)*.022*(i>0),h*(1-.14*i),S(a)*.022*(i>0))*k;cyl(b,stem,c,t,.0035*k,5);egg(b,(sl,s2 or sl)[i%2],t,(0,r*k,0),(r*k,0,0),(0,0,r*k),9,6)
        MS.leafs(b,c,3,.035*k,.010*k,.5,stem)
    return f
