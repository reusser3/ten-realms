"""The five ships of Pirate cove, from the leaky starter boat to the ship that a kraken carries"""
from ship import *
PC=dict(Hull='#8a5a38',Deck='#d9ab6c',Rail='#e8b53a',Trim='#6b3f28',Sail='#2c2c38',Emblem='#f7f0de',Mast='#7a4e30',Iron='#3f444f',Brass='#e8b53a',Dark='#15151b',Glow='#ffd873',Rope='#e2c48c',Flag='#d6322a',Red='#c8372f',Patch='#4a4a5c',Bone='#f3ead2')
def dinghy():
    b=Bag();H=hull(b,Hull(L=1.04,W=.50,H=.15,D=.17,bow=.10,stern=.05,lean=.05,e=2.3,tip=.72),planks=.058,rr=.022,wall=.028,deckd=.13)
    # benches, a patched hole, a leak that is being bailed out
    for x in(-.26,.17):w=H.wide(np.array(x));b.add(lambda p:boxy(p,(x,.105,0),(.050,.014,w-.012),6),(x-.08,.07,-w-.02),(x+.08,.14,w+.02),'Rail',.0068,None,.28)
    for s,x,y,a in((1,.10,.035,.25),(1,.13,-.03,-.12),(-1,-.18,.02,.2)):
        z=s*(H.wide(np.array(x))-.004);c=V(x,y,z);b.add(lambda p:(lambda q0:boxy(q0,(0,0,0),(.095,.024,.022),6))((lambda d:np.stack([d[...,0]*C(a)+d[...,1]*S(a),-d[...,0]*S(a)+d[...,1]*C(a),d[...,2]],-1))(p-c)),c-.13,c+.13,'Patch2',.0060,None,.3)
        for q0 in(-.070,.070):b.ball(c+V(q0*C(a),q0*S(a),s*.022),(.009,)*3,'Iron',m=8)
    # crooked stick mast with a bedsheet for a sail
    x=.02;rod(b,'Mast',[V(x,.02,0),V(x+.03,.45,.015),V(x-.02,.82,-.01),V(x+.01,1.02,0)],[.027,.023,.020,.014],.0066);b.ball((x+.03,.45,.015),(.034,.026,.034),'Mast')
    sail(b,'Sail',x+.030,.36,.50,.62,.13,.80,.011,skull2(1.05),patch=((-.20,-.13,.055,'Patch'),(.19,.15,.046,'Red'),(.22,-.15,.036,'Rope')),ragged=.035,sq=5);rod(b,'Mast',[V(x+.015,.865,-.31),V(x+.015,.885,0),V(x+.015,.855,.31)],.015,.0062)
    for s in(-1,1):rod(b,'Rope',[V(x+.02,.86,s*.29),V(-.42,.21,s*.13)],.0058,.0054);oar(b,(-.02,.23,s*.10),(-.17,.10,s*.42))
    for a in(.44,.45,.46):rod(b,'Rope',[V(x+.028+.034*C(q0),a+.03,.012+.034*S(q0)) for q0 in np.linspace(0,2*np.pi,11)],.0070,.0054)
    # a towel as flag, a bucket, a barrel, a lonely fishbone and a rubber-ring style float
    flag(b,'Flag',x+.01,.985,.15);keg(b,(.33,.115,0),.050,.062);c=V(-.09,.075,.09);b.add(lambda p:cut(cone(p,c,c+V(0,.075,0),.030,.042),np.maximum(cone(p,c+V(0,.02,0),c+V(0,.12,0),.022,.040),-9),.004),c-.06,c+V(.06,.13,.06),'Iron',.0056,None,.3);rod(b,'Iron',[c+V(-.042,.075,0),c+V(-.030,.125,0),c+V(.030,.125,0),c+V(.042,.075,0)],.0050,.0050)
    R=[V(-.555,.10+.075*C(a),.075*S(a)) for a in np.linspace(0,2*np.pi,25)];rod(b,'Sail',R,.026,.0066)
    for a in(.6,2.2,3.7,5.3):rod(b,'Red',[V(-.555,.10+.075*C(a+t),.075*S(a+t)) for t in(-.16,0,.16)],.0285,.0062)
    lantern2(b,(.60,.33,0),.85);rod(b,'Mast',[V(.50,.22,0),V(.555,.40,0),V(.60,.405,0)],.011,.0058);return b
def krakenship():
    b=Bag();H=hull(b,Hull(L=1.36,W=.60,H=.36,D=.18,bow=.16,stern=.24,lean=.08,e=2.5,tip=.70),planks=.060,rr=.030);stripe(b,H,'Rail',.085,.014,.013);stripe(b,H,'Trim',.165,.030,.011)
    # the kraken that carries the ship: its head at the bow, looking ahead
    k=V(.70,.20,0);hd=lambda p:sm(.09,ell(p,k+V(.03,.10,0),(.215,.200,.205)),ell(p,k+V(-.12,.02,0),(.22,.18,.25)),ell(p,k+V(-.02,.30,0),(.150,.150,.130)),ell(p,k+V(-.10,.42,0),(.075,.080,.065)))+.0035*S(p[...,0]*40+1)*S(p[...,1]*38)*S(p[...,2]*40);b.add(hd,k-V(.36,.18,.27),k+V(.26,.53,.27),'Kraken',.0086,None,.26)
    b.add(lambda p:both((abs(p[...,2])/.265+abs(p[...,1]-k[1]-.365+.25*abs(p[...,2]))/.125-1)*.10,abs(p[...,0]-k[0]+.075+.35*abs(p[...,2]))-.015,.02),k+V(-.24,.18,-.30),k+V(.0,.52,.30),'Fins',.0072,None,.28)
    for s in(-1,1):
        c=k+V(.150,.125,s*.128);d=V(1,.05,s*.62);d/=np.linalg.norm(d);b.ball(c,(.066,)*3,'Eye',d,m=24);b.ball(c+d*.044,(.026,.044,.030),'Dark',d,m=16);b.ball(c+d*.066+V(0,.018,0),(.011,)*3,'Sucker',m=8);P=[c+V(.055,.058,-s*.070),c+V(.055,.078,-s*.005),c+V(.0,.075,s*.062)];b.add(lambda p,P=P:sm(.012,cone(p,P[0],P[1],.024,.030),cone(p,P[1],P[2],.030,.016)),*box(P,.045),'Kraken',.0066,None,.3)
    for x,y,z,r in((.10,.33,.05,.030),(.085,.36,-.055,.022),(.18,.235,.0,.024),(.03,.47,.02,.018)):
        o=k+V(x,y,z);X0=np.linspace(-.1,.4,250);q0=hd(np.stack([k[0]+X0,np.full(250,o[1]),np.full(250,z)],-1));xs=X0[q0<0]
        if len(xs):b.ball((k[0]+xs.max()-.003,o[1],z),(r,r,.010),'Sucker',(1,.4,z*5),np.pi*.6,14)
    # arms: they hold the hull, reach over the rails and wrap the masts
    for s in(-1,1):
        w=lambda x:H.wide(np.array(x))
        tentacle(b,[(.66,.06,s*.17),(.52,.02,s*.36),(.34,.12,s*.42),(.22,.34,s*.375),(.17,.52,s*.28),(.20,.60,s*.17),(.26,.57,s*.12)],.066,face=(0,-.2,-s))
        tentacle(b,[(.62,-.03,s*.16),(.36,-.08,s*.40),(.06,.02,s*.46),(-.10,.26,s*.41),(-.17,.48,s*.32),(-.13,.58,s*.20)],.062,face=(0,-.2,-s))
        tentacle(b,[(.50,-.08,s*.20),(.10,-.10,s*.44),(-.30,.0,s*.47),(-.50,.20,s*.44),(-.62,.42,s*.40),(-.70,.60,s*.46),(-.66,.72,s*.52),(-.58,.70,s*.52)],.060,face=(0,-.1,-s))
        tentacle(b,[(.72,.0,s*.14),(.84,-.08,s*.34),(.90,-.02,s*.52),(.88,.17,s*.62),(.80,.34,s*.61),(.72,.36,s*.55),(.73,.28,s*.51)],.056,face=(0,.3,-s))
    # stern castle with glowing windows and a dome of glass
    def bx(c,r,slot,e=6):c=V(*c);b.add(lambda p:boxy(p,c,r,e),c-V(*r)*1.2-.01,c+V(*r)*1.2+.01,slot,.0084,None,.25)
    bx((-.46,.66,0),(.150,.140,.215),'Hull');bx((-.46,.805,0),(.180,.024,.250),'Rail',4);bx((-.50,.885,0),(.105,.075,.150),'Hull');bx((-.50,.965,0),(.128,.018,.176),'Rail',4)
    for s in(-1,1):[window(b,(-.46+q0,.665,s*.212),(0,0,s),.040) for q0 in(-.068,.068)];window(b,(-.50,.885,s*.148),(0,0,s),.030,True);lantern2(b,(-.63,.905,s*.215),1.05);window(b,(-.310,.665,s*.095),(1,0,0),.040)
    window(b,(-.612,.68,0),(-1,0,0),.082,True);window(b,(-.606,.885,0),(-1,0,0),.036,True);wheel(b,(-.33,.945,0),.052)
    c=V(-.50,1.045,0);b.ball(c,(.070,.075,.070),'Glow');rod(b,'Rail',[c-V(0,.075,0),c-V(0,.055,0)],.055,.0066)
    for i in range(4):a=i*np.pi/2+.78;rod(b,'Brass',[c+V(S(a)*.074*S(t),-.075*C(t),C(a)*.074*S(t)) for t in np.linspace(.5,3.1,9)],.0085,.0056)
    b.ball(c+V(0,.085,0),(.018,)*3,'Brass')
    # two masts with huge torn sails that carry the sign of the kraken
    def mark(sc):
        def f(z,y):
            z=z/sc;y=y/sc;a=abs(z);d=np.minimum(np.hypot(z,(y-.055)*.80)-.060,np.maximum(a+abs(y-.115)*.8-.060,-9));d=np.maximum(d,.0155-np.hypot(a-.026,y-.035))
            for x0,x1,x2,y2 in((.018,.030,.045,-.115),(.036,.080,.118,-.075),(.050,.105,.145,.000)):
                P=[(x0,.005),(x1,-.040 if y2<-.05 else -.015),(x2,y2),(x2+.012,y2+.035)]
                for (ax0,ay),(bx0,by) in zip(P[:-1],P[1:]):e=V(bx0-ax0,by-ay);t=np.clip(((a-ax0)*e[0]+(y-ay)*e[1])/(e@e),0,1);d=np.minimum(d,np.hypot(a-ax0-e[0]*t,y-ay-e[1]*t)-.0125)
            return d*sc
        return f
    for x,h0,ht,w,bg,e,tp in((-.10,.70,.52,.96,.17,mark(1.65),1.50),(.36,.72,.40,.70,.13,mark(1.15),1.30)):
        rod(b,'Mast',[V(x,.20,0),V(x,h0+ht,0),V(x,tp,0)],[.036,.030,.016],.0070);sail(b,'Sail',x+.032,h0,ht,w,bg,.82,.013,e,'Emblem',ragged=.040,sq=5);rod(b,'Mast',[V(x+.018,h0+ht+.008,-w*.48),V(x+.018,h0+ht+.030,0),V(x+.018,h0+ht+.008,w*.48)],.019,.0064);[b.ball((x+.018,h0+ht+.008,s*w*.48),(.027,)*3,'Brass') for s in(-1,1)];flag(b,'Flag',x,tp-.02,.21 if x<0 else .16)
        tentacle(b,[(x+.055*C(t*2.4*np.pi),.36+t*(h0+.05-.36),.055*S(t*2.4*np.pi)) for t in np.linspace(0,1,15)]+[(x-.09,h0+.12,.03)],.026,face=(1,0,0),n=1,m=44)
    ropes(b,-.10,1.20,H,(-.24,-.14,-.04),.0056)
    for s in(-1,1):
        for q0 in(-.235,-.02,.09):cannon(b,q0,H.top(np.array(q0))-.100,s*(H.wide(np.array(q0))-.030),s,.040,.15)
    # treasure on deck
    c=V(.10,.345,0);b.add(lambda p:boxy(p,c,(.060,.045,.085),6),c-.12,c+.12,'Trim',.0066,None,.28);b.add(lambda p:cut(np.maximum(np.hypot(p[...,0]-c[0]+.035,p[...,1]-c[1]-.075)-.062,abs(p[...,2])-.088),p[...,1]-c[1]-.060,.004),c-.13,c+V(.13,.17,.13),'Trim',.0066,None,.28)
    for i in range(16):a=i*2.4;r=.012+.010*np.sqrt(i)*1.5;b.ball(c+V(.02+S(a)*r*.8,.055+.010*(i%3),C(a)*r*1.5),(.016,.010,.016),'Brass',(0,1,0),m=10)
    return b
def toy():
    b=Bag();H=hull(b,Hull(L=1.22,W=.74,H=.30,D=.22,bow=.15,stern=.17,lean=.05,e=2.7,tip=.62),planks=.075,rr=.040,wall=.046,deckd=.11);stripe(b,H,'Red',.115,.034,.013)
    # little cabin at the back
    c=V(-.40,.50,0);b.add(lambda p:boxy(p,c,(.155,.155,.235),6),c-.27,c+.27,'Hull',.0085,None,.25);b.add(lambda p:boxy(p,c+V(0,.165,0),(.195,.040,.280),4),c-.32,c+.32,'Rail',.0080,None,.25);window(b,c+V(.152,.02,-.105),(1,0,0),.050,True);window(b,c+V(.152,.02,.105),(1,0,0),.050,True)
    for s in(-1,1):window(b,c+V(-.01,.02,s*.232),(0,0,s),.050,True)
    window(b,c+V(-.150,.01,0),(-1,0,0),.075,True);lantern2(b,c+V(-.12,.285,0),1.25);wheel(b,c+V(.10,.315,0),.062)
    # one fat mast, one puffy sail, a crow's nest
    x=.10;rod(b,'Mast',[V(x,.12,0),V(x,1.40,0)],[.046,.036],.0075);sail(b,'Sail',x+.045,.56,.62,.92,.20,.84,.018,skull2(1.85),sq=4)
    for y,w in((1.185,.40),(.555,.47)):rod(b,'Mast',[V(x+.02,y,-w),V(x+.02,y,w)],.026,.0070);[b.ball((x+.02,y,s*w),(.038,)*3,'Brass') for s in(-1,1)]
    b.add(lambda p:cut(np.maximum(np.hypot(p[...,0]-x,p[...,2])-.105-.25*(p[...,1]-1.30),abs(p[...,1]-1.30)-.050),np.maximum(np.hypot(p[...,0]-x,p[...,2])-.080-.25*(p[...,1]-1.30),1.275-p[...,1]),.004),(x-.15,1.23,-.15),(x+.15,1.37,.15),'Trim',.0072,None,.28);flag(b,'Flag',x,1.46,.26);rod(b,'Mast',[V(x,1.35,0),V(x,1.54,0)],.015,.0065);b.ball((x,1.55,0),(.026,)*3,'Brass')
    # chunky cannons, bowsprit, a round skull at the front, anchor
    for s in(-1,1):
        for q0 in(-.12,.20):cannon(b,q0,H.top(np.array(q0))+.030,s*(H.wide(np.array(q0))-.02),s,.062,.22)
    rod(b,'Mast',[V(.52,.42,0),V(.86,.60,0)],[.040,.026],.0072);b.ball((.87,.605,0),(.040,)*3,'Brass')
    k=V(.655,.375,0);b.add(lambda p:sm(.03,ell(p,k,(.085,.090,.088)),boxy(p,k+V(.022,-.085,0),(.055,.045,.056),3)),k-.16,k+.14,'Bone',.0066,None,.3)
    for s in(-1,1):b.ball(k+V(.062,.008,s*.036),(.024,.026,.024),'Dark',(1,0,s*.4));rod(b,'Bone',[k+V(-.02,-.10,s*.05),k+V(-.02,-.17,s*.155)],.018,.0062);b.ball(k+V(-.02,-.185,s*.150),(.024,)*3,'Bone');b.ball(k+V(-.02,-.160,s*.172),(.024,)*3,'Bone')
    A=V(.36,.20,.385);rod(b,'Iron',[A+V(0,.11,0),A-V(0,.075,0)],.018,.0062);rod(b,'Iron',[A+V(S(a)*.080,-.01-C(a)*.080,0) for a in np.linspace(-1.35,1.35,9)],.017,.0062);rod(b,'Iron',[A+V(-.05,.085,0),A+V(.05,.085,0)],.013,.006)
    crate(b,(.36,.30,-.10),.062,r=.3);keg(b,(.34,.31,.10),.058,.070);return b
def story():
    b=Bag();H=hull(b,Hull(L=1.44,W=.56,H=.24,D=.20,bow=.27,stern=.30,lean=.13,e=2.2,tip=.85),planks=.055,rr=.026);stripe(b,H,'Trim',.075,.022,.010);stripe(b,H,'Rail',.150,.012,.012)
    # tall crooked cabin with a roof
    tilt=lambda p:np.stack([p[...,0]+.16*(p[...,1]-.45),p[...,1],p[...,2]],-1)
    def bx(c,r,slot,e=6):c=V(*c);b.add(lambda p:boxy(tilt(p),c,r,e),c-V(*r)*1.25-V(.10,.02,.02),c+V(*r)*1.25+V(.05,.02,.02),slot,.0080,None,.25)
    bx((-.50,.56,0),(.150,.145,.190),'Hull');bx((-.50,.705,0),(.180,.022,.222),'Rail',4);bx((-.50,.80,0),(.118,.100,.150),'Hull')
    b.add(lambda p:(lambda q0:np.maximum(np.maximum(abs(q0[...,0]+.50)-.165,abs(q0[...,2])*.62+(q0[...,1]-1.045)*.78),.885-q0[...,1])*.9+.005*S(q0[...,1]*105))(tilt(p)),(-.82,.86,-.30),(-.30,1.12,.30),'Red',.0080,None,.28)
    X=lambda x,y:x-.16*(y-.45)
    for s in(-1,1):window(b,(X(-.50,.80),.80,s*.150),(0,0,s),.036);[window(b,(X(-.50+q0,.575),.575,s*.190),(0,0,s),.036) for q0 in(-.066,.066)]
    window(b,(X(-.350,.575),.575,.085),(1,-.0,0),.034);b.add(lambda p:boxy(p,(X(-.348,.52),.525,-.055),(.012,.085,.045),4),(-.45,.42,-.12),(-.30,.63,.01),'Trim',.0062,None,.3);b.ball((X(-.330,.52),.52,-.030),(.010,)*3,'Brass')
    for y,r in((.56,.058),(.80,.050)):window(b,(X(-.652 if y<.7 else -.620,y),y,0),(-1,-.1,0),r,True)
    lantern2(b,(-.80,.80,0),1.15);rod(b,'Iron',[V(-.66,.90,0),V(-.76,.92,0),V(-.80,.885,0)],.010,.0056);wheel(b,(-.24,.36,0),.050)
    # two masts with patched, torn sails
    for x,h0,ht,w,bg,e,lean in((-.02,.50,.50,.78,.16,skull2(1.45),-.06),(.44,.52,.36,.56,.12,None,.02)):
        t=h0+ht+.42 if x<0 else h0+ht+.16;rod(b,'Mast',[V(x,.08,0),V(x+lean*.4,h0+ht*.6,0),V(x+lean,t,0)],[.034,.030,.018],.0066);sail(b,'Sail',x+.03,h0,ht,w,bg,.80,.012,e,patch=((-.24,-.10,.050,'Patch'),(.25,.13,.042,'Red')) if e else ((.13,-.06,.045,'Patch'),),ragged=.030,sq=5)
        rod(b,'Mast',[V(x+.015,h0+ht+.005,-w*.47),V(x+.015,h0+ht+.030,0),V(x+.015,h0+ht+.005,w*.47)],.017,.0062)
        if x<0:sail(b,'Sail',x+lean+.02,h0+ht+.075,.235,.44,.085,.78,.010,sq=5,ragged=.02);rod(b,'Mast',[V(x+lean+.01,h0+ht+.315,-.20),V(x+lean+.01,h0+ht+.315,.20)],.013,.006)
        flag(b,'Flag',x+lean,t-.02,.20 if x<0 else .15)
    ropes(b,-.05,1.12,H,(-.16,-.06,.04),.0055)
    # long bowsprit with a front sail
    rod(b,'Mast',[V(.62,.44,0),V(.92,.62,0),V(1.08,.76,0)],[.028,.020,.011],.0062);tri=[(.50,.62),(1.02,.735),(.47,1.05)];b.add(lambda p:(lambda d:np.maximum(d,abs(p[...,2]-.045*np.clip(-d*9,0,1))-.009)*.8)(np.maximum.reduce([((p[...,0]-a[0])*(c[1]-a[1])-(p[...,1]-a[1])*(c[0]-a[0]))/np.hypot(c[0]-a[0],c[1]-a[1]) for a,c in zip(tri,tri[1:]+tri[:1])])),(.42,.58,-.05),(1.06,1.08,.09),'Sail',.0080,None,.3);rod(b,'Rope',[V(1.05,.745,0),V(.46,1.07,0)],.0060,.0056)
    # carved mermaid-like bird figurehead kept simple: a gold raven
    k=V(.90,.40,0);b.add(lambda p:sm(.03,ell(p,k,(.050,.080,.045)),ell(p,k+V(.030,.095,0),(.045,.042,.038)),cone(p,k+V(.06,.095,0),k+V(.130,.078,0),.022,.004),cone(p,k-V(.01,.04,0),V(.74,.22,0),.044,.020)),k-V(.22,.24,.08),k+V(.16,.16,.08),'Brass',.0062,None,.3)
    for s in(-1,1):fin(b,'Brass',k+V(-.01,.045,s*.040),k+V(-.170,.120,s*.110),.045,.010,(0,.4,s),.6);b.ball(k+V(.052,.105,s*.030),(.009,)*3,'Dark',m=8)
    for s in(-1,1):
        for q0 in(-.18,.02,.22):cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.030),s,.034,.13)
    crate(b,(.24,.25,-.08),.046,r=.4);keg(b,(.23,.26,.08),.042,.052);keg(b,(.33,.27,.02),.040,.050);return b
def beast():
    b=Bag();H=hull(b,Hull(L=1.30,W=.64,H=.26,D=.22,bow=.20,stern=.26,lean=.09,e=2.4,tip=.70),wood='Hull',rail='Bone',planks=.060,rr=.032);
    # ribs of bone around the hull
    for x in(-.44,-.29,-.14,.01,.16):
        P=[]
        for a in np.linspace(-1.75,1.75,15):
            y0=H.top(np.array(x));lo,hi=0,.7;o=V(x,y0-.02,0);d=V(0,-C(a),S(a))
            if abs(a)>1.5:P.append(V(x,y0+.055,np.sign(a)*(H.wide(np.array(x))+.020)));continue
            for _ in range(18):m=(lo+hi)/2;lo,hi=(m,hi) if H.f((o+d*m)[None])[0]<.006 else (lo,m)
            P.append(o+d*lo)
        rod(b,'Bone',P,[.012]+[.021]*13+[.012],.0066)
    # the front is a giant skull that bites the water
    k=V(.62,.36,0);sk=lambda p:sm(.06,ell(p,k+V(-.02,.09,0),(.225,.190,.205)),ell(p,k+V(.170,.010,0),(.150,.090,.130)));eye=lambda p:(lambda z:ell(z,k+V(.120,.110,.118),(.068,.060,.060)))(np.concatenate([p[...,:2],abs(p[...,2:])],-1));no=lambda p:(lambda z:ell(z,k+V(.300,.050,.030),(.040,.030,.018)))(np.concatenate([p[...,:2],abs(p[...,2:])],-1))
    b.add(lambda p:cut(cut(cut(sk(p),eye(p),.02),no(p),.01),p[...,1]-k[1]+.055,.02),k-V(.28,.12,.24),k+V(.36,.32,.24),'Bone',.0078,None,.28)
    b.add(lambda p:cut(sm(.04,ell(p,k+V(.08,-.170,0),(.215,.070,.150)),ell(p,k+V(-.10,-.13,0),(.12,.12,.185))),ell(p,k+V(.09,-.110,0),(.170,.060,.105)),.02),k-V(.26,.28,.22),k+V(.34,.02,.22),'Bone',.0078,None,.28)
    for s in(-1,1):
        b.ball(k+V(.118,.108,s*.118),(.038,)*3,'Eye',(1,.1,s*.6));b.ball(k+V(.148,.112,s*.138),(.016,.022,.012),'Dark',(1,.1,s*.6),m=10)
        for i in range(5):
            t=i/4;x=.300-.225*t;z=s*(.030+.105*t**.7);fin(b,'Tooth',k+V(x,-.040,z),k+V(x+.006,-.040-(.075 if i%2==0 else .055),z*1.02),.020,.016,(1-t,0,s*t),.55)
            if i<4:fin(b,'Tooth',k+V(x-.040,-.135,z*.98),k+V(x-.034,-.080,z),.016,.014,(1-t,0,s*t),.55)
        H0=[k+V(-.02,.20,s*.13),k+V(-.05,.33,s*.24),k+V(-.01,.46,s*.29),k+V(.09,.54,s*.27)];rod(b,'Horn',H0,[.050,.042,.028,.006],.0068)
    # bat wing sails on a crooked mast
    x=-.06;rod(b,'Mast',[V(x,.10,0),V(x-.02,.75,0),V(x+.01,1.36,0)],[.042,.034,.020],.0070)
    for s in(-1,1):
        J=V(x+.02,1.16,s*.030);W0=V(x+.02,1.27,s*.335);T=[V(x-.02,1.02,s*.66),V(x+.02,.70,s*.60),V(x+.02,.52,s*.36),V(x+.01,.50,s*.045)];rod(b,'Mast',[J,W0],[.022,.018],.0062)
        for t in T:rod(b,'Mast',[W0,(W0+t)/2+V(.05,.02,0),t],[.018,.014,.008],.0060)
        fire(b,'Bone',W0,W0+V(0,.095,s*.020),.018)
        def mem(p):
            d=np.full(p.shape[:-1],9.)
            for A,B in((T[0],T[1]),(T[1],T[2]),(T[2],T[3]),(T[3],J)):
                a=W0[1:];q0=p[...,1:]-a;M=np.linalg.inv(np.stack([(A-W0)[1:],(B-W0)[1:]],1));uv=q0@M.T;u,v=uv[...,0],uv[...,1];t=u+v;w=np.clip(v/np.maximum(t,.05),0,1);sc=1-.62*w*(1-w);L=.42;xs=x+.02+.10*np.clip(t,0,1)*(1-np.clip(t,0,1))*4*.9+.07*w*(1-w)*4*np.clip(t,0,1);d=np.minimum(d,np.maximum(np.maximum(-u,-v)*L*.75,np.maximum((t-sc)*L*.7,abs(p[...,0]-xs)-.010)))
            return d*.75
        b.add(mem,(x-.06,.46,min(s*.70,0)-.01),(x+.22,1.30,max(s*.70,0)+.01),'Sail',.0085,None,.25)
        # red eye mark on each wing
        b.ball((0,0,-9),(.001,)*3,'Dark',m=4) if 0 else None
    b.add(lambda p:cut(np.maximum(np.hypot(p[...,0]-x,p[...,2])-.080-.3*(p[...,1]-1.30),abs(p[...,1]-1.32)-.038),np.maximum(np.hypot(p[...,0]-x,p[...,2])-.060-.3*(p[...,1]-1.30),1.300-p[...,1]),.004),(x-.13,1.26,-.13),(x+.13,1.38,.13),'Bone',.0070,None,.28);flag(b,'Flag',x+.01,1.44,.22);rod(b,'Mast',[V(x+.01,1.34,0),V(x+.01,1.50,0)],.012,.006)
    # cabin with glowing eyes, spine tail
    c=V(-.45,.50,0);b.add(lambda p:boxy(p,c,(.130,.130,.195),4),c-.23,c+.23,'Hull',.0082,None,.25);b.add(lambda p:boxy(p,c+V(0,.140,0),(.165,.028,.230),4),c-.27,c+.27,'Bone',.0078,None,.25)
    for s in(-1,1):window(b,c+V(.127,.015,s*.085),(1,0,0),.038,True);window(b,c+V(0,.01,s*.190),(0,0,s),.042,True);lantern2(b,c+V(-.10,.235,s*.17),.95)
    wheel(b,c+V(.06,.270,0),.055);P=[V(-.66,.46,0),V(-.80,.56,0),V(-.88,.72,0),V(-.84,.88,0),V(-.74,.94,0)];rod(b,'Bone',P,[.045,.040,.034,.026,.012],.0068)
    for i in range(4):q0=(P[i]+P[i+1])/2;d=q0-V(-.70,.80,0);d/=np.linalg.norm(d);fin(b,'Horn',q0,q0+d*.105,.024,.014,(0,0,1),.6)
    for s in(-1,1):
        for q0 in(-.215,-.065,.085):cannon(b,q0,H.top(np.array(q0))-.085,s*(H.wide(np.array(q0))-.020),s,.040,.15)
    crate(b,(.20,.27,-.09),.050,r=.3);keg(b,(.22,.28,.09),.045,.055);return b
cap=lambda x,y,z,w,t=1.4:('pirate','captain','Short','Smirk','#d99a6c','#3b2a22',x,y,z,t,w)
hand=lambda x,y,z,w,t=1.2:('pirate','starter','Quiff','Happy','#f0b58c','#c8722e',x,y,z,t,w)
SHIPS=[('starter','Leaky Dinghy','A tiny rowboat with a bedsheet for a sail and planks nailed over the holes.',(1,1,1,1),.72,dinghy,{**PC,'Hull':'#9a6c44','Deck':'#c99a62','Rail':'#b5834f','Sail':'#efe3c8','Emblem':'#3a3438','Patch':'#5f8fb0','Patch2':'#d9ab6c','Flag':'#c8372f'},[hand(-.30,.115,0,.31)]),
 ('tub','Plunder Tub','Short, round and bouncy, with one big sail and four fat cannons.',(4,2,4,3),.92,toy,PC,[cap(-.40,.71,0,.25),hand(.24,.215,0,.25)]),
 ('galleon','Crooked Galleon','Tall and a little crooked, with a house on the back, ladders and patched sails.',(4,6,6,5),1.0,story,{**PC,'Hull':'#7a4a2e','Sail':'#34303f','Rail':'#d9a441','Red':'#a8302c'},[cap(-.30,.215,.05,.21),hand(.12,.175,0,.21)]),
 ('bonejaw','Bonejaw','A living ship of bone, with a horned skull that bites, and bat wing sails.',(7,7,6,8),1.1,beast,{**PC,'Hull':'#4a3630','Sail':'#8a2026','Rail':'#e8d8b0','Eye':'#ffb52e','Tooth':'#fffaf0','Horn':'#c9a981','Mast':'#5a3f33'},[cap(-.44,.67,0,.21),hand(.10,.195,0,.21)]),
 ('kraken','Kraken Throne','A giant kraken carries this ship. Its arms hold the hull and climb the masts.',(10,9,10,10),1.22,krakenship,{**PC,'Hull':'#33293a','Deck':'#a87a52','Trim':'#4f3a5a','Sail':'#1f5f6a','Emblem':'#7dffe0','Kraken':'#8a35a8','Fins':'#b452cc','Sucker':'#f7bcd8','Eye':'#ffd23a','Flag':'#8a35a8','Glow':'#9dffe6','Mast':'#4a3444'},[cap(-.36,.835,.0,.19),('pirate','kraken','Short','Smirk','#d99a6c','#3b2a22',.22,.275,.08,1.2,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'pirate')
