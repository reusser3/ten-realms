"""The five ships of the Vikings"""
from ship import *
N=dict(Hull='#7a5234',Deck='#c9a06a',Rail='#c99a4e',Trim='#4f3524',Mast='#6b4a30',Iron='#6a727c',Brass='#d9a43a',Dark='#1a1614',Glow='#ffd873',Rope='#d9c08a',Flag='#b8352c',Sail='#f3ead6',Emblem='#b8352c',Red='#b8352c',Blue='#3f6d94',Gold='#e0ab3a',White='#fffaf0',Fur='#cfc0a4',Fish='#8fa9b8',Bone='#f3ead2',Snow='#f7fcff',Ice='#a8def5',Ice2='#e2f7ff')
stripes=lambda w,ph=.25:(lambda z,y:(abs(((z/w+ph)%1)-.5)-.25)*w)
def ssail(b,x,h0,h,w,em,bulge=.15,ragged=0,yardr=.020,top=.90):sail(b,'Sail',x+.03,h0,h,w,bulge,top,.012,em,sq=8,ragged=ragged);rod(b,'Mast',[V(x+.015,h0+h+.008,-w*.50),V(x+.015,h0+h+.022,0),V(x+.015,h0+h+.008,w*.50)],yardr,.0064);[b.ball((x+.015,h0+h+.008,s*w*.50),(yardr*1.35,)*3,'Brass') for s in(-1,1)]
def shields(b,H,xs,cs=('Red','Gold','Blue'),r=.062):
    for s in(-1,1):
        for i,x in enumerate(xs):
            w=H.wide(np.array(x));o=V(x,H.top(np.array(x))-.012,s*(w+.016));c=cs[i%len(cs)];b.ball(o,(r,r,.020),c,(0,0,s),np.pi*.6,20);R=[o+V(C(a)*r*.96,S(a)*r*.96,s*.003) for a in np.linspace(0,2*np.pi,19)];rod(b,'Trim',R,.0085,.0058);b.ball(o+V(0,0,s*.018),(.021,.021,.014),'Iron',(0,0,s),np.pi*.6,12)
def neck(b,slot,P,R,scale=0):b.add(lambda p:sm(.03,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],R[:-1],R[1:])])-(.0045*np.cos(p[...,1]*95)*np.cos(p[...,2]*70) if scale else 0),*box(P,max(R)+.02),slot,.0070,None,.28)
def skiff():
    b=Bag();H=hull(b,Hull(L=1.10,W=.44,H=.15,D=.16,bow=.17,stern=.17,lean=.09,e=1.9,tip=.80),planks=.050,rr=.022,wall=.026,deckd=.13)
    for s in(-1,1):   # simple curled ends
        P=[V(s*.60,.28,0),V(s*.68,.38,0),V(s*.68,.47,0),V(s*.62,.48,0),V(s*.61,.43,0)];rod(b,'Rail',P,[.026,.023,.020,.016,.011],.0062)
    for x in(-.24,.22):w=H.wide(np.array(x));block(b,(x,.10,0),(.045,.013,w-.012),'Rail')
    x=.02;rod(b,'Mast',[V(x,.02,0),V(x,.92,0)],[.024,.015],.0064);ssail(b,x,.34,.44,.58,stripes(.165),.11,.018,.015);[rod(b,'Rope',[V(x+.02,.78,s*.27),V(-.42,.24,s*.12)],.0055,.0052) for s in(-1,1)]
    oar(b,(-.14,.25,.10),(-.30,.08,.42),'Rail')
    # a rack with drying fish, a net and a barrel
    for q in(.20,.44):rod(b,'Mast',[V(q,.05,0),V(q,.40,0)],.010,.0056)
    rod(b,'Mast',[V(.17,.39,0),V(.47,.39,0)],.009,.0056)
    for i in range(4):c=V(.235+.057*i,.31,0);rod(b,'Rope',[c+V(0,.075,0),c+V(0,.05,0)],.004,.0046);b.add(lambda p,c=c:spindle(p,c-V(0,.055,0),c+V(0,.055,0),.024,.5,(0,0,1)),c-V(.04,.08,.04),c+V(.04,.08,.04),'Fish',.0056,None,.32);fin(b,'Fish',c-V(0,.045,0),c-V(0,.085,0),.018,.006,(0,0,1),.5,g=.0054)
    keg(b,(-.40,.115,0),.045,.056);flag(b,'Flag',x,.92,.13);return b
def barrel():
    b=Bag();LX2=.60;R=lambda x:.335*(1-.26*(x/LX2)**2);f=lambda p,g=0:np.maximum(np.hypot(p[...,1]-.10,p[...,2])-R(p[...,0])-g,abs(p[...,0])-LX2)
    gv=lambda p:.0065*np.clip(1-abs(np.sin(np.arctan2(p[...,2],-(p[...,1]-.10))*7))*4,0,1)*np.clip((LX2-.012-abs(p[...,0]))*60,0,1)
    b.add(lambda p:np.maximum(cut(f(p)+gv(p),np.maximum(np.maximum(np.hypot(p[...,1]-.10,p[...,2])-R(p[...,0])+.045,abs(p[...,0])-LX2+.050),.115-p[...,1]),.004),p[...,1]-.215),(-.64,-.26,-.37),(.64,.24,.37),'Hull',.0092,None,.32);block(b,(0,.118,0),(LX2-.052,.010,.275),'Deck',9)
    for x0 in(-.50,-.22,.22,.50):b.add(lambda p:np.maximum(np.maximum(f(p,.017),-f(p,-.012)),np.maximum(abs(p[...,0]-x0)-.030,p[...,1]-.222)),(x0-.05,-.27,-.38),(x0+.05,.25,.38),'Iron',.0082,None,.3);[b.ball((x0,.17,s*(R(x0)+.006)),(.014,.014,.010),'Brass',(0,0,s),m=10) for s in(-1,1)]
    P=[V(x,.222,s*(R(x)-.022)) for s,xs in((1,np.linspace(-.575,.575,12)),(-1,np.linspace(.575,-.575,12))) for x in xs];rod(b,'Rail',P+[P[0]],.036,.0080)
    for s in(-1,1):b.ball((s*(LX2+.004),.02,0),(.022,.052,.052),'Trim',(s,0,0));b.ball((s*(LX2+.018),.02,0),(.022,.030,.030),'Rail',(s,0,0))   # corks
    x=.06;rod(b,'Mast',[V(x,.11,0),V(x,1.32,0)],[.044,.028],.0074);ssail(b,x,.52,.60,.90,stripes(.225),.19,0,.026);flag(b,'Flag',x,1.34,.22);b.ball((x,1.40,0),(.028,)*3,'Brass')
    # drinking horn figurehead, barrels, axe and shields
    Hn=[V(.58,.30,0),V(.72,.36,0),V(.82,.48,0),V(.83,.62,0)];rod(b,'Bone',Hn,[.018,.042,.062,.078],.0072);rod(b,'Brass',[Hn[-1]+V(.080*C(a),.004,.080*S(a)) for a in np.linspace(0,2*np.pi,21)],.013,.0060);b.ball(Hn[-1]+V(0,.010,0),(.066,.020,.066),'White',(0,1,0));rod(b,'Brass',[(Hn[1]+Hn[2])/2-V(.008,.010,0),(Hn[1]+Hn[2])/2+V(.008,.010,0)],.059,.0060)
    for c in((-.40,.215,.10),(-.40,.215,-.10)):keg(b,c,.070,.085)
    c=V(-.40,.365,0);b.add(lambda p:np.maximum(np.hypot(p[...,1]-c[1],p[...,0]-c[0])-.066*(1-.22*((p[...,2])/.09)**2),abs(p[...,2])-.090),c-.10,c+.10,'Trim',.0068,None,.26);b.add(lambda p:np.maximum(np.hypot(p[...,1]-c[1],p[...,0]-c[0])-.070*(1-.22*((p[...,2])/.09)**2),abs(abs(p[...,2])-.05)-.010),c-.10,c+.10,'Iron',.0060,None,.28);b.ball(c+V(0,-.0,.096),(.012,.012,.010),'Brass',(0,0,1))
    class Q:top=staticmethod(lambda x:.225+x*0);wide=staticmethod(lambda x:R(x)-.01)
    shields(b,Q,(-.36,.0,.36),r=.086);[cannon(b,q0,.27,s*(R(q0)-.05),s,.050,.18) for s in(-1,1) for q0 in(.18,)];crate(b,(.36,.18,-.10),.055,r=.3);return b
def raider():
    b=Bag();H=hull(b,Hull(L=1.54,W=.50,H=.22,D=.18,bow=.34,stern=.34,lean=.13,e=2.0,tip=.86),planks=.048,rr=.026);stripe(b,H,'Gold',.070,.010,.012)
    # carved dragon bow and curled tail
    P=[V(.80,.46,0),V(.92,.60,0),V(.94,.78,0),V(.86,.92,0),V(.90,1.04,0)];neck(b,'Trim',P,[.062,.058,.050,.046,.052],1);k=V(.95,1.07,0);b.add(lambda p:sm(.025,ell(p,k,(.080,.056,.052)),boxy(p,k+V(.095,-.004,0),(.070,.028,.036),2.6),boxy(p,k+V(.080,-.060,0),(.065,.014,.030),2.6)),k-V(.11,.10,.08),k+V(.19,.08,.08),'Trim',.0064,None,.28)
    for s in(-1,1):b.ball(k+V(.018,.026,s*.042),(.018,)*3,'Glow',m=14);b.ball(k+V(.026,.028,s*.054),(.009,)*3,'Dark',m=8);fire(b,'Gold',k+V(-.03,.04,s*.030),k+V(-.13,.12,s*.055),.018,(0,.02,0),.0060);[fin(b,'White',k+V(.145-.035*i,-.024,s*.026),k+V(.147-.035*i,-.052,s*.026),.009,.007,(0,0,1),.6,g=.0050) for i in range(3)]
    fin(b,'Red',k+V(.05,-.045,0),k+V(.20,-.040,0),.014,.005,(0,1,0),.4,.02,.0052);[fin(b,'Gold',P[i]*(1-t)+P[i+1]*t-V(.035,0,0),P[i]*(1-t)+P[i+1]*t+V(-.095,.030,0),.022,.010,(0,0,1),.6) for i in range(4) for t in(.2,.7)]
    T=[V(-.80,.46,0),V(-.94,.62,0),V(-.94,.82,0),V(-.80,.90,0),V(-.70,.80,0),V(-.76,.70,0),V(-.83,.74,0)];neck(b,'Trim',T,[.060,.050,.042,.034,.026,.020,.014],0);[rod(b,'Gold',[T[i]*.52+T[i+1]*.48,T[i]*.48+T[i+1]*.52],.052-.008*i,.0060) for i in range(4)]
    shields(b,H,np.linspace(-.44,.40,9));oars(b,H,np.linspace(-.40,.36,7),.32,'Rail',.02,.10)
    x=.0;rod(b,'Mast',[V(x,.06,0),V(x,1.44,0)],[.038,.022],.0070);ssail(b,x,.56,.66,1.0,stripes(.20),.19,0,.022);flag(b,'Flag',x,1.44,.22);ropes(b,0,1.26,H,(-.24,-.14,-.04),.0055);b.ball((x,1.49,0),(.028,)*3,'Brass')
    # fur tent, treasure chest, stern shelter
    b.add(lambda p:np.maximum(np.maximum(abs(abs(p[...,2])*.80+(p[...,1]-.60)*.62)-.016,abs(p[...,0]+.46)-.165),.345-p[...,1])*.9+shag(p,60,.005),(-.65,.18,-.30),(-.27,.66,.30),'Fur',.0082,None,.28);[rod(b,'Mast',[V(-.46+q*.17,.34,-.20),V(-.46+q*.17,.66,.03)],.012,.006) or rod(b,'Mast',[V(-.46+q*.17,.34,.20),V(-.46+q*.17,.66,-.03)],.012,.006) for q in(-1,1)]
    c=V(.26,.19,0);block(b,c,(.050,.040,.070),'Trim',6);block(b,c+V(0,.050,0),(.054,.020,.074),'Gold',4);[lantern2(b,(-.62,.70,s*.10),.7) for s in(-1,)];axe2(b,(.44,.27,.0));return b
def axe2(b,o):o=V(*o);rod(b,'Mast',[o-V(.10,.06,-.06),o+V(.08,.10,-.05)],.011,.0056);b.add(lambda p:np.maximum(np.maximum(np.hypot(p[...,0]-o[0]-.085,p[...,1]-o[1]-.14)-.060,-(np.hypot(p[...,0]-o[0]-.075,p[...,1]-o[1]-.20)-.055)),abs(p[...,2]-o[2]+.05)-.010),o+V(.0,.06,-.08),o+V(.17,.22,.0),'Iron',.0056,None,.32)
def frost():
    b=Bag();H=hull(b,Hull(L=1.46,W=.60,H=.28,D=.19,bow=.32,stern=.32,lean=.12,e=2.2,tip=.76),planks=.058,rr=.034);stripe(b,H,'Ice',.085,.013,.013)
    fr2=lambda p:.006*S(p[...,0]*40+2*S(p[...,1]*31))*S(p[...,2]*33);b.add(lambda p:np.maximum(np.maximum(H.f(p,.012)+fr2(p),-H.f(p,-.02)),np.maximum(p[...,1]-.055-.035*abs(S(p[...,0]*17))-.02*S(p[...,0]*41),-9)),(-.82,-.22,-.36),(.84,.16,.36),'Ice',.0092,None,.30)
    # icicles under the rail and crystals growing on the hull
    for s in(-1,1):
        for i,x in enumerate(np.linspace(-.60,.56,17)):w=H.wide(np.array(x));y=H.top(np.array(x));L=.055+.055*((i*5)%4)/3;b.add(lambda p:cone(p,(x,y-.012,s*(w+.012)),(x,y-.02-L,s*(w+.014)),.017,.003),*box([(x,y,s*(w+.012)),(x,y-.03-L,s*(w+.014))],.022),'Ice2',.0056,None,.3)
        for x,y,X,Y,Z0,w0 in((-.50,.10,-.62,.26,.18,.044),(-.46,.06,-.42,.20,.20,.034),(.30,.08,.42,.24,.17,.042),(.24,.04,.20,.18,.18,.032)):w=H.wide(np.array(x));gem(b,'Ice',(x,y,s*(w-.02)),(X,Y,s*(w+Z0)),w0)
    # wolf of ice at the bow
    k=V(.90,.84,0);neck(b,'Ice',[V(.74,.44,0),V(.84,.58,0),V(.88,.78,0)],[.110,.100,.092]);b.add(lambda p:sm(.03,ell(p,k,(.105,.092,.092)),boxy(p,k+V(.115,-.020,0),(.075,.036,.044),2.7),boxy(p,k+V(.090,-.080,0),(.070,.016,.036),2.6)),k-V(.13,.12,.11),k+V(.21,.12,.11),'Ice2',.0070,None,.28);b.ball(k+V(.190,.002,0),(.018,.015,.020),'Dark')
    for s in(-1,1):fin(b,'Ice2',k+V(-.02,.060,s*.052),k+V(-.035,.195,s*.075),.034,.018,(1,0,s*.4),.75);b.ball(k+V(.062,.030,s*.066),(.020,)*3,'Glow',(1,0,s),m=14);rod(b,'Ice',[k+V(.090,.050,s*.045),k+V(.030,.072,s*.080)],[.012,.010],.0056);[fin(b,'White',k+V(.170-.040*i,-.045,s*.032),k+V(.172-.040*i,-.080,s*.032),.011,.009,(0,0,1),.6,g=.0050) for i in range(3)];[gem(b,('Ice','Ice2')[i%2],k+V(-.05-.02*i,.03-.09*i,s*.060),k+V(-.17-.03*i,.09-.10*i,s*(.115+.01*i)),.028) for i in range(4)]
    b.add(lambda p:both(ell(p,(.80,.60,0),(.150,.110,.150)),abs(p[...,1]-.585+(p[...,0]-.8)*-.4)-.045,.02)+shag(p,62,.008),(.62,.46,-.18),(.98,.74,.18),'Snow',.0078,None,.28)
    # ice throne room at the stern with crystal towers
    b.add(lambda p:boxy(p,(-.48,.54,0),(.175,.170,.210),6)+fr2(p),(-.68,.35,-.24),(-.28,.74,.24),'Ice',.0086,None,.26);b.add(lambda p:ell(p,(-.48,.71,0),(.215,.055,.250))+shag(p,50,.007),(-.72,.64,-.28),(-.24,.79,.28),'Snow',.0082,None,.28)
    for x,z,h,w in((-.48,0,.50,.080),(-.60,.12,.33,.055),(-.60,-.12,.35,.055),(-.37,.14,.26,.046),(-.37,-.14,.24,.046),(-.68,0,.30,.050)):gem(b,'Ice' if z else 'Ice2',(x,.70,z),(x-.04,.72+h,z*1.35),w)
    for s in(-1,1):window(b,(-.48,.55,s*.212),(0,0,s),.050);lantern2(b,(-.76,.76,s*.16),.95)
    window(b,(-.302,.55,.08),(1,0,0),.042);window(b,(-.660,.56,0),(-1,0,0),.060,True);wheel(b,(-.20,.42,0),.052)
    x=.10;rod(b,'Mast',[V(x,.10,0),V(x,1.46,0)],[.038,.022],.0070);ssail(b,x,.62,.60,.92,flake(1.55),.18,.045,.022);[gem(b,'Ice2',(x+.02,1.24,z),(x+.0,1.24+.10+.05*((i*3)%2),z*1.08),.020) for i,z in enumerate((-.34,-.20,.20,.34))];flag(b,'Flag',x,1.46,.21)
    b.add(lambda p:np.maximum(abs(p[...,1]-1.245-.018*S(p[...,2]*20))-.020,np.hypot(np.maximum(abs(p[...,2])-.42,0),p[...,0]-x-.015)-.034)+shag(p,70,.004),(x-.05,1.20,-.48),(x+.08,1.30,.48),'Snow',.0072,None,.28)
    shields(b,H,(-.24,-.08,.08,.24,.40),('Blue','Ice2','Blue'),.060);[cannon(b,q0,H.top(np.array(q0))+.035,s*(H.wide(np.array(q0))-.04),s,.036,.15) for s in(-1,1) for q0 in(-.16,.16)];return b
def serpent():
    b=Bag();H=hull(b,Hull(L=1.36,W=.54,H=.29,D=.17,bow=.24,stern=.26,lean=.09,e=2.1,tip=.80),planks=.050,rr=.030);stripe(b,H,'Gold',.078,.012,.012);shields(b,H,np.linspace(-.40,.28,7),r=.058)
    # the sea serpent winds around and under the ship
    P=[(-1.14,.98,0),(-1.02,.78,.0),(-1.10,.52,.0),(-1.04,.18,.06),(-.84,-.07,.24),(-.62,.10,.46),(-.40,.30,.53),(-.18,.10,.50),(-.02,-.20,.22),(.10,-.22,-.20),(.22,.06,-.49),(.42,.31,-.53),(.62,.08,-.44),(.76,-.10,-.16),(.88,.10,.02),(1.02,.44,0),(.94,.78,0),(.86,1.06,0),(.98,1.24,0)];Q=smooth(P,110);R=np.interp(np.linspace(0,1,110),[0,.06,.2,.45,.75,.92,1],[.024,.050,.090,.125,.140,.120,.115]);Qa=np.array(Q);tr=cKDTree(Qa)
    def body(p):
        d0,j=tr.query(p.reshape(-1,3),3);d=np.min(d0-R[j],-1).reshape(p.shape[:-1]);ph=(j[:,0]/109).reshape(p.shape[:-1]);return d-.0075*np.cos(ph*330)*np.cos(np.arctan2(p[...,2],p[...,1]-.1)*9)
    b.add(body,Qa.min(0)-.16,Qa.max(0)+.16,'Serpent',.0112,None,.24)
    for i in range(4,106,4):   # sail-like fins along the back
        t=Qa[min(i+1,109)]-Qa[i-1];t/=np.linalg.norm(t);up=V(0,1,0) if i<88 and i>14 else V(-1,.25,0);up=up-(up@t)*t;n=np.linalg.norm(up)
        if n<.25 or (Qa[i][1]<-.02):continue
        up/=n;o=Qa[i]+up*R[i]*.86;fin(b,'Fins',o,o+up*(.055+R[i]*.75)-t*.05,.034+R[i]*.12,.010,np.cross(up,t),.6,g=.0066)
    k=V(1.04,1.24,0);b.add(lambda p:sm(.045,ell(p,k,(.150,.110,.125)),boxy(p,k+V(.170,-.005,0),(.115,.050,.085),2.7),ell(p,k+V(.265,.015,0),(.045,.040,.068)))-.004*np.cos(p[...,0]*60)*np.cos(p[...,2]*60),k-V(.18,.14,.16),k+V(.34,.14,.16),'Serpent',.0080,None,.28)
    b.add(lambda p:sm(.03,boxy(p,k+V(.140,-.125,0),(.120,.026,.068),2.7),cone(p,k+V(-.01,-.07,0),k+V(.05,-.11,0),.075,.045)),k-V(.10,.18,.10),k+V(.29,-.0,.10),'Serpent',.0076,None,.28);rod(b,'Belly',[V(.985,.06,0),V(1.056,.26,0),V(1.062,.45,0),V(1.034,.62,0),V(.984,.79,0),V(.900,1.06,0)],[.090,.104,.108,.107,.104,.092],.0078)
    rod(b,'Red',[k+V(.06,-.090,0),k+V(.24,-.088,0),k+V(.33,-.070,0)],[.020,.016,.010],.0058);[rod(b,'Red',[k+V(.33,-.070,0),k+V(.385,-.045,s*.030)],[.010,.004],.0052) for s in(-1,1)]
    for s in(-1,1):
        c=k+V(.075,.062,s*.094);d=V(.78,.12,s*.7);d/=np.linalg.norm(d);b.ball(c,(.044,)*3,'Glow',m=20);b.ball(c+d*.030,(.014,.034,.018),'Dark',d,m=14);T=[c+V(.045,.030,-s*.022),c+V(.010,.052,s*.012),c+V(-.055,.060,s*.030)];rod(b,'Serpent',T,[.018,.024,.012],.0062)
        for i in range(4):fin(b,'White',k+V(.255-.052*i,-.022,s*(.048+.010*i)),k+V(.266-.052*i,-(.100 if i==0 else .084),s*(.050+.010*i)),.015,.012,(0,0,1),.6)
        for i,a in enumerate((.75,1.30,1.85)):o=k+V(-.07,.0,s*.10);fin(b,'Fins',o,o+V(-.13,C(a)*.23,s*S(a)*.22),.058,.010,(1,0,s*.3),.55);rod(b,'Serpent',[o,o+V(-.13,C(a)*.23,s*S(a)*.22)],[.018,.007],.0060)
        Hn=[k+V(-.04,.09,s*.055),k+V(-.13,.21,s*.10),k+V(-.27,.26,s*.12)];rod(b,'Bone',Hn,[.032,.024,.006],.0064);b.ball(k+V(.300,.038,s*.026),(.012,)*3,'Dark',m=8)
        [cannon(b,q0,H.top(np.array(q0))+.032,s*(H.wide(np.array(q0))-.04),s,.036,.15) for q0 in(-.02,.18)]
    fin(b,'Fins',(-1.10,.92,0),(-1.30,1.20,0),.070,.012,(0,0,1),.5);fin(b,'Fins',(-1.10,.92,0),(-1.00,1.22,0),.060,.012,(0,0,1),.5)
    # great hall with crossed dragon beams and a rune sail
    block(b,(-.42,.50,0),(.165,.130,.185),'Trim',8);b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]+.42)-.215,(p[...,1]-.900)*.62+abs(p[...,2])*.80),.600-p[...,1])*.95+.005*abs(S(p[...,1]*62)),(-.66,.58,-.27),(-.18,.92,.27),'Red',.0084,None,.28)
    for q in(-1,1):[rod(b,'Gold',[V(-.42+q*.220,.62,s*.245),V(-.42+q*.220,.90,0),V(-.42+q*.235,1.02,-s*.085)],[.018,.017,.008],.0062) for s in(-1,1)]
    for s in(-1,1):window(b,(-.42,.51,s*.186),(0,0,s),.042,True);lantern2(b,(-.17,.56,s*.15),.8)
    b.add(lambda p:boxy(p,(-.252,.48,0),(.012,.095,.055),3),(-.28,.36,-.08),(-.22,.60,.08),'Gold',.0062,None,.3);window(b,(-.588,.51,0),(-1,0,0),.055,True)
    def rune(z,y):
        d=np.full(np.shape(z),9.)
        for (a0,b0),(a1,b1) in(((0,-.19),(0,.19)),((0,.19),(.10,.10)),((0,.09),(.10,.0)),((0,-.02),(-.10,.07)),((0,-.10),(-.10,-.01))):e=V(a1-a0,b1-b0);t=np.clip(((z-a0)*e[0]+(y-b0)*e[1])/(e@e),0,1);d=np.minimum(d,np.hypot(z-a0-e[0]*t,y-b0-e[1]*t)-.021)
        return np.minimum(d,abs(np.hypot(z,y)-.245)-.016)
    x=.14;rod(b,'Mast',[V(x,.12,0),V(x,1.44,0)],[.038,.022],.0070);ssail(b,x,.62,.60,.88,rune,.17,.02,.022);flag(b,'Flag',x,1.44,.21);wheel(b,(-.10,.36,0),.050);return b
one=lambda x,y,z,w,t=1.3:('viking','starter','Quiff','Happy','#f7cfae','#c8722e',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='maiden':('viking',k,'Side sweep','Big smile','#f0b58c','#5a2f1a',x,y,z,t,w)
SHIPS=[('starter','Fishing Skiff','A slim rowboat with a striped sail and fish hung up to dry.',(1,1,1,1),.74,skiff,N,[one(-.26,.115,.0,.29)]),
 ('barrel','Barrel Boat','Half of a giant barrel, with shields on the sides and a drinking horn in front.',(4,2,4,3),.92,barrel,N,[two(-.16,.125,.06,.25),one(.26,.125,.08,.25)]),
 ('raider','Raider Longship','Long and quick, with a carved dragon, a row of shields and many oars.',(4,6,6,5),1.0,raider,{**N,'Hull':'#5f4029'},[two(-.18,.14,.05,.20,k='berserker'),one(.12,.14,.02,.20)]),
 ('frost','Frost Longship','Frozen all over, with an ice wolf in front and a crystal tower behind.',(7,7,6,8),1.1,frost,{**N,'Hull':'#3f6484','Rail':'#cfe6f5','Deck':'#9fc3d8','Ice':'#6fc0ea','Ice2':'#a5dcf7','Snow':'#eef8ff','Trim':'#2f4a66','Sail':'#d6ecfa','Emblem':'#2f7fc0','Flag':'#4aa0d8','Glow':'#8df0ff','Blue':'#4a86b8','Mast':'#5a7088','Brass':'#cfe4f0'},[two(-.08,.215,.08,.20,k='giant'),one(.32,.215,.0,.20)]),
 ('serpent','Sea Serpent','A sea serpent winds around and under the ship and carries it into battle.',(10,9,10,10),1.12,serpent,{**N,'Serpent':'#2f7f8f','Fins':'#e2683a','Belly':'#e8dca8','Emblem':'#2f7f8f','Hull':'#5a3c28'},[two(-.0,.215,.10,.19,k='shaman'),one(.34,.215,.0,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'viking')
