"""The five ships of the Chinese temple realm"""
from ship import *
Z=dict(Hull='#7a3a24',Deck='#d2a060',Rail='#c8372f',Trim='#4a2a1e',Mast='#6b4028',Iron='#4a4a52',Brass='#e8b53a',Dark='#1a1416',Glow='#ffe08a',Rope='#e2c48c',Flag='#e8b53a',Sail='#c8372f',Emblem='#f2c84a',Batten='#f0d9a8',Roof='#2f7f68',Edge='#e8b53a',Lamp='#e2392e',Bamboo='#b5b04a',Bamboo2='#8f9a3f',Wall='#f3e6cc',Pillar='#b5302a',Red='#c8372f')
def bam(b,a,c,r,sl='Bamboo'):   # a bamboo pole with knots
    a=V(*a);c=V(*c);L=np.linalg.norm(c-a);d=(c-a)/L;b.add(lambda p:(lambda u:cone(p,a,c,r,r)-r*.16*np.exp(-(((u/.16+.5)%1-.5)*.16/.010)**2))((p-a)@d),*box([a,c],r*1.3),sl,.0070,None,.26)
def house(b,x,y,w,d,h,cols=3,wins=True):   # one floor with red pillars
    block(b,(x,y+h/2,0),(w*.80,h/2,d*.80),'Wall',10)
    for s in(-1,1):
        for t in np.linspace(-1,1,cols):rod(b,'Pillar',[V(x+t*w*.90,y,s*d*.90),V(x+t*w*.90,y+h,s*d*.90)],.019,.0066)
        if wins:window(b,(x,y+h*.50,s*d*.80),(0,0,s),h*.24,True)
    for s in(-1,1):window(b,(x+s*w*.80,y+h*.50,0),(s,0,0),h*.26,True)
def fret(b,H,slot='Edge',y=.10):stripe(b,H,slot,y,.011,.013)
moon=lambda sc:ringm(sc,lambda z,y:np.minimum(np.maximum(np.hypot(z,y)-.105,.085-np.hypot(z-.038,y-.022)),np.hypot(z-.040,y-.030)-.030))
def raft():
    b=Bag()
    for i in range(7):z=(i-3)*.074;bam(b,(-.50+.02*(i%2),.03,z),(.46+.05*((i*3)%4)/3,.03,z),.038,('Bamboo','Bamboo2')[i%2]);
    for i in range(7):z=(i-3)*.074;q=.46+.05*((i*3)%4)/3;rod(b,('Bamboo','Bamboo2')[i%2],[V(q-.01,.03,z),V(q+.10,.075,z),V(q+.16,.135,z)],[.037,.034,.030],.0070)
    for x in(-.36,.0,.34):bam(b,(x,.075,-.255),(x,.075,.255),.020,'Bamboo2');[rod(b,'Rope',[V(x-.03,.070,(i-3)*.074+.037),V(x,.098,(i-3)*.074+.037),V(x+.03,.070,(i-3)*.074+.037)],.0075,.0056) for i in range(6)]
    x=.06;bam(b,(x,.05,0),(x,1.0,0),.022,'Mast');battens(b,'Sail','Batten',x+.02,.34,.56,.56,.08,5,.74);rod(b,'Rope',[V(x,.98,0),V(-.44,.10,.20)],.0056,.0054);rod(b,'Rope',[V(x,.98,0),V(-.44,.10,-.20)],.0056,.0054)
    # lantern on a pole, fish basket, long steering oar
    bam(b,(.40,.05,.17),(.42,.46,.18),.014,'Bamboo2');rod(b,'Bamboo2',[V(.42,.45,.18),V(.52,.47,.18)],.009,.0058);paper(b,(.52,.37,.18),1.15);oar(b,(-.24,.36,-.10),(-.60,.08,-.22),'Mast')
    c=V(.30,.14,-.12);b.add(lambda p:cut(boxy(np.stack([p[...,0],p[...,1],p[...,2]],-1),c,(.080,.062,.070),3)+.003*np.sin(np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*12)*np.sign(np.sin(p[...,1]*130)),-(p[...,1]-c[1]-.036),.004),c-.10,c+.10,'Batten',.0062,None,.32);[fin(b,'Iron',c+V(-.03+.03*i,.02,.02*(i-1)),c+V(-.05+.05*i,.125,.02*(i-1)),.022,.010,(0,0,1),.7) for i in range(3)];flag(b,'Flag',x,1.0,.14);return b
def junk():
    b=Bag();H=hull(b,Hull(L=1.18,W=.74,H=.29,D=.22,bow=.13,stern=.20,lean=.06,e=2.9,tip=.45),planks=.075,rr=.040,wall=.046,deckd=.11);stripe(b,H,'Edge',.115,.024,.013)
    house(b,-.36,.24,.20,.24,.30,3);roof(b,'Roof','Edge',(-.36,.54,0),.29,.35,.19);b.ball((-.36,.76,0),(.032,)*3,'Edge')
    for s in(-1,1):paper(b,(-.13,.44,s*.30),1.15);paper(b,(-.60,.46,s*.30),1.0)
    x=.14;rod(b,'Mast',[V(x,.12,0),V(x,1.40,0)],[.044,.028],.0074);battens(b,'Sail','Batten',x+.035,.56,.72,.86,.12,6,.70,moon(1.35));flag(b,'Flag',x,1.41,.24);b.ball((x,1.45,0),(.030,)*3,'Brass')
    for s in(-1,1):   # painted round eyes
        w=H.wide(np.array(.46));o=V(.44,.20,s*w*.97);b.ball(o,(.060,.052,.020),'Wall',(.35,0,s),np.pi*.6,18);b.ball(o+V(.012,0,s*.014),(.030,.030,.014),'Dark',(.35,0,s),np.pi*.6,14)
        cannon(b,.02,H.top(np.array(.02))+.02,s*(H.wide(np.array(.02))-.02),s,.052,.19)
    crate(b,(.34,.29,-.13),.058,r=.2);keg(b,(.36,.30,.12),.052,.062);return b
def lanterns():
    b=Bag();H=hull(b,Hull(L=1.44,W=.58,H=.26,D=.20,bow=.22,stern=.34,lean=.10,e=2.6,tip=.66),planks=.055,rr=.028);stripe(b,H,'Edge',.080,.012,.012);stripe(b,H,'Roof',.150,.026,.010)
    house(b,-.50,.36,.17,.20,.24,3);roof(b,'Roof','Edge',(-.50,.60,0),.25,.29,.10,.05);house(b,-.50,.69,.095,.115,.15,2);roof(b,'Roof','Edge',(-.50,.84,0),.165,.19,.15,.045);b.ball((-.50,1.015,0),(.026,)*3,'Edge');rod(b,'Edge',[V(-.50,1.0,0),V(-.50,1.09,0)],[.012,.004],.0056)
    for x,h0,h,w,e in((-.06,.52,.72,.80,moon(1.25)),(.44,.54,.50,.56,moon(.85))):
        rod(b,'Mast',[V(x,.10,0),V(x+(.05 if x>0 else 0),h0+h+.16,0)],[.034,.020],.0068);battens(b,'Sail','Batten',x+.03+(.03 if x>0 else 0),h0,h,w,.12,6,.70,e);flag(b,'Flag',x+(.05 if x>0 else 0),h0+h+.17,.19)
    # strings of lanterns
    for s in(-1,1):
        A=V(-.06,1.28,0);B=V(-.66,.72,s*.24);C1=V(.70,.52,s*.10)
        for E1,n in((B,4),(C1,5)):
            Q=[A*(1-t)+E1*t-V(0,.16*4*t*(1-t),0)+V(0,0,s*.26*np.sin(t*np.pi)) for t in np.linspace(0,1,16)];rod(b,'Rope',Q,.0050,.0052)
            for i in range(1,n):q=Q[int(i*15/n)];paper(b,q-V(0,.060,0),.72,('Lamp','Edge')[i%2],'Brass')
        paper(b,(-.74,.62,s*.17),1.1)
        for q0 in(-.18,.04,.24):cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.025),s,.034,.13)
    k=V(.80,.46,0);rod(b,'Edge',[V(.66,.36,0),V(.80,.44,0),V(.90,.56,0),V(.86,.66,0),V(.78,.62,0),V(.81,.56,0)],[.046,.040,.032,.024,.016,.010],.0066);wheel(b,(-.25,.38,0),.050);crate(b,(.20,.26,-.08),.046,r=.3);keg(b,(.24,.27,.08),.042,.052);return b
def pagoda():
    b=Bag();H=hull(b,Hull(L=1.42,W=.68,H=.32,D=.20,bow=.22,stern=.24,lean=.09,e=2.8,tip=.55),planks=.065,rr=.034);stripe(b,H,'Edge',.090,.014,.014);stripe(b,H,'Red',.165,.028,.011)
    # four floors of pagoda
    y=.28;x=-.24
    for i,(w,d,h) in enumerate(((.27,.245,.23),(.205,.185,.19),(.145,.130,.165),(.090,.080,.14))):
        house(b,x,y,w,d,h,4 if i<2 else 3 if i<3 else 2);y+=h;roof(b,'Roof','Edge',(x,y,0),w*1.38,d*1.45,.105 if i<3 else .16,.055-.008*i)
        for s in(-1,1):
            for q in(-1,1):b.ball((x+q*w*1.38,y+.018-.008*i,s*d*1.45),(.018,.022,.018),'Edge');i<2 and paper(b,(x+q*w*1.32,y-.055,s*d*1.36),.72-.08*i)
        y+=.052
        if i<3:b.add(lambda p,w=w,d=d,y=y:np.maximum(boxy(p,(x,y+.022,0),(w*.86,.024,d*.88),12),-boxy(p,(x,y+.03,0),(w*.80,.05,d*.82),12)),(x-w,y-.01,-d),(x+w,y+.06,d),'Pillar',.0068,None,.3)
    rod(b,'Edge',[V(x,y+.08,0),V(x,y+.27,0)],[.018,.004],.0060);[b.ball((x,y+.11+.045*i,0),(.034-.008*i,.014,.034-.008*i),'Edge',(0,1,0)) for i in range(3)]
    for q,h0,h,w,e in((.36,.62,.58,.74,sun(1.35,10)),):rod(b,'Mast',[V(q,.14,0),V(q+.02,h0+h+.16,0)],[.038,.022],.0070);battens(b,'Sail','Batten',q+.045,h0,h,w,.13,6,.70,e);flag(b,'Flag',q+.02,h0+h+.17,.21)
    # guardian lions at the bow
    for s in(-1,1):
        o=V(.62,.47,s*.10);b.add(lambda p:sm(.022,ell(p,o,(.045,.060,.042)),ell(p,o+V(.022,.080,0),(.046,.044,.044)),ell(p,o+V(.062,.070,0),(.024,.022,.026)),cone(p,o+V(.03,-.02,.0),o+V(.045,-.075,0),.024,.022)),o-V(.08,.12,.08),o+V(.12,.15,.08),'Edge',.0062,None,.28);[b.ball(o+V(-.005+.03*C(a)*.4,.085+.048*S(a),.046*C(a)),(.017,)*3,'Brass',m=10) for a in np.linspace(-.6,3.7,8)];[b.ball(o+V(.060,.092,q*.018),(.008,)*3,'Dark',m=8) for q in(-1,1)]
        for q0 in(-.40,-.16,.10):cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.025),s,.036,.14)
        paper(b,(.74,.72,s*.13),1.0);rod(b,'Iron',[V(.70,.46,s*.10),V(.72,.80,s*.12),V(.74,.80,s*.13)],.009,.0056)
    wheel(b,(-.60,.62,0),.052);return b
def dragon():
    b=Bag();H=hull(b,Hull(L=1.32,W=.60,H=.33,D=.19,bow=.22,stern=.26,lean=.08,e=2.5,tip=.72),planks=.4,rr=.032,deckd=.09)
    def sc(p,k=.052):t=(p[...,0]*1.0)/k*np.pi;q0=(p[...,1]-.0)/k*1.15;return -.0085*np.cos(t+np.pi*np.floor(q0))*np.sin((q0%1)*np.pi)
    b.add(lambda p:np.maximum(np.maximum(H.f(p,.014)+sc(p),-H.f(p,-.018)),p[...,1]-H.top(p[...,0])+.055),(-.82,-.22,-.36),(.84,.62,.36),'Scale',.0092,None,.34);stripe(b,H,'Edge',.062,.014,.020)
    # neck and head
    N=[V(.52,.18,0),V(.74,.30,0),V(.86,.54,0),V(.86,.78,0),V(.94,.98,0)];R=[.225,.205,.150,.125,.120];b.add(lambda p:sm(.05,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(N[:-1],N[1:],R[:-1],R[1:])])+sc(p),(.26,-.08,-.27),(1.10,1.14,.27),'Scale',.0092,None,.32)
    b.add(lambda p:both(sm(.05,*[cone(p,x,y,r0+.006,r1+.006) for x,y,r0,r1 in zip(N[:-1],N[1:],R[:-1],R[1:])])-.004*abs(np.sin(p[...,1]*62))**.5,np.maximum(abs(p[...,2])-.085,-(p[...,0]-np.interp(p[...,1],[.0,.30,.54,.78,.98],[.70,.80,.87,.88,.98]))),.008),(.60,-.06,-.12),(1.10,1.0,.12),'Belly',.0078,None,.32)
    k=V(1.02,1.02,0);b.add(lambda p:sm(.04,ell(p,k,(.150,.115,.125)),boxy(p,k+V(.170,-.010,0),(.120,.058,.088),2.8),ell(p,k+V(.265,.018,0),(.050,.044,.070))),k-V(.18,.14,.16),k+V(.36,.15,.16),'Scale',.0080,None,.28)
    b.add(lambda p:sm(.03,boxy(p,k+V(.140,-.125,0),(.120,.028,.070),2.8),cone(p,k+V(.0,-.07,0),k+V(.06,-.115,0),.07,.045)),k-V(.10,.18,.10),k+V(.29,-.0,.10),'Scale',.0076,None,.28);fin(b,'Lamp',k+V(.05,-.090,0),k+V(.30,-.085,0),.030,.010,(0,1,0),.4,.02)
    for s in(-1,1):
        c=k+V(.070,.075,s*.092);d=V(.75,.15,s*.7);d/=np.linalg.norm(d);b.ball(c,(.046,)*3,'White',m=20);b.ball(c+d*.028,(.027,.031,.027),'Dark',d,m=16);b.ball(c+d*.048+V(0,.012,0),(.008,)*3,'White',m=8);fire(b,'Mane',c+V(.045,.030,-s*.010),c+V(-.10,.090,s*.060),.026,(0,.03,0),.0062)
        Hn=[k+V(-.03,.09,s*.055),k+V(-.09,.22,s*.10),k+V(-.18,.30,s*.14),k+V(-.20,.42,s*.15)];rod(b,'Horn',Hn,[.034,.030,.022,.007],.0066);rod(b,'Horn',[Hn[1],Hn[1]+V(.05,.09,s*.05)],[.022,.007],.0060)
        rod(b,'Edge',[k+V(.27,.03,s*.05),k+V(.33,.0,s*.13),k+V(.28,-.10,s*.21),k+V(.34,-.20,s*.25),k+V(.30,-.27,s*.25)],[.015,.013,.011,.008,.004],.0058);b.ball(k+V(.300,.045,s*.030),(.013,)*3,'Dark',m=8)
        for i in range(4):fin(b,'White',k+V(.265-.052*i,-.050,s*(.050+.010*i)),k+V(.268-.052*i,-.105,s*(.052+.010*i)),.015,.012,(0,0,1),.6);
        for i in range(5):a=.2+i*.42;o=k+V(-.08,.02,0)+V(-.02,C(a)*.10,s*S(a)*.11);fire(b,('Mane','Mane2')[i%2],o,o+V(-.19,C(a)*.10+.02,s*S(a)*.12),.040,(0,.02,0),.0068)
        # clawed legs along the hull
        for x0 in(.34,-.30):
            w=H.wide(np.array(x0));Q=[V(x0,.12,s*(w-.02)),V(x0+.06,.04,s*(w+.12)),V(x0+.18,-.02,s*(w+.10)),V(x0+.24,-.04,s*(w+.11))];rod(b,'Scale',Q,[.085,.060,.044,.046],.0074);[rod(b,'Horn',[Q[-1],Q[-1]+V(.055,.02,s*.030*t),Q[-1]+V(.095,-.02,s*.042*t)],[.017,.013,.004],.0058) for t in(-1,0,1)];fire(b,'Mane',Q[1],Q[1]+V(-.12,.10,s*.05),.026,(0,.02,0),.0064)
        for q0 in(-.12,.08):cannon(b,q0,H.top(np.array(q0))-.02,s*(H.wide(np.array(q0))-.02),s,.040,.15)
    fire(b,'Mane2',k+V(.10,-.14,0),k+V(.09,-.30,0),.030,(.03,0,0))
    for i in range(7):t=i/6;o=V(np.interp(t,[0,.35,.7,1],[.50,.66,.72,.80]),np.interp(t,[0,.35,.7,1],[.44,.60,.80,1.0]),0);fire(b,('Mane','Mane2')[i%2],o,o+V(-.13,.11,0),.040,(0,.02,0),.0068)
    # tail
    P=[V(-.58,.34,0),V(-.84,.42,0),V(-.98,.62,0),V(-.90,.84,0),V(-.98,1.04,0)];b.add(lambda p:sm(.04,*[cone(p,x,y,r0,r1) for x,y,r0,r1 in zip(P[:-1],P[1:],(.150,.110,.080,.056),(.110,.080,.056,.028))])+sc(p)*.8,*box(P,.17),'Scale',.0088,None,.30)
    for i in range(1,5):o=P[i];d=o-V(-.70,.80,0);d/=np.linalg.norm(d);fire(b,('Mane','Mane2')[i%2],o,o+d*.14+V(-.02,.04,0),.034,(0,.02,0),.0066)
    for x0,h in((-.08,.18),(.0,.22),(.08,.17)):fire(b,'Mane2' if x0 else 'Mane',P[-1],P[-1]+V(x0*1.4,h,0),.034,(x0*.3,0,0),.0066)
    # golden palace and a dragon sail; the dragon holds a glowing pearl
    house(b,-.42,.36,.17,.20,.22,3);roof(b,'Roof','Edge',(-.42,.58,0),.25,.29,.10,.05);house(b,-.42,.67,.10,.12,.16,2);roof(b,'Roof','Edge',(-.42,.83,0),.17,.20,.16,.045);b.ball((-.42,1.01,0),(.030,)*3,'Glow')
    x=.08;rod(b,'Mast',[V(x,.16,0),V(x,1.46,0)],[.038,.022],.0070);battens(b,'Sail','Batten',x+.03,.62,.68,.78,.13,6,.68,sun(1.45,14));flag(b,'Flag',x,1.48,.22)
    b.ball((1.33,.62,0),(.085,)*3,'Glow',m=24);[fire(b,'Mane2',(1.33+.07*C(a),.62+.07*S(a),0),(1.33+.17*C(a),.62+.17*S(a)+.03,0),.022,(0,0,.02),.0060) for a in(2.4,3.3,4.2,5.2)];rod(b,'Edge',[V(1.05,.50,.08),V(1.20,.50,.06),V(1.28,.54,.05)],[.034,.026,.018],.0064);rod(b,'Edge',[V(1.05,.50,-.08),V(1.20,.50,-.06),V(1.28,.54,-.05)],[.034,.026,.018],.0064)
    for s in(-1,1):paper(b,(-.20,.52,s*.25),1.0)
    return b
one=lambda x,y,z,w,t=1.3:('china','starter','Quiff','Happy','#f0b58c','#5a2f1a',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='tea':('china',k,'Side sweep','Smirk','#d99a6c','#3b2a22',x,y,z,t,w)
SHIPS=[('starter','Bamboo Raft','Bamboo poles tied together, with a paper lantern and a basket of fish.',(1,1,1,1),.74,raft,{**Z,'Sail':'#e0c07a','Batten':'#8a5a34'},[one(-.22,.07,.02,.30)]),
 ('junk','River Junk','Short and wide, with one ribbed red sail and a little green roof.',(4,2,4,3),.92,junk,Z,[two(.0,.20,.12,.24),one(.30,.20,-.02,.24)]),
 ('lantern','Lantern Junk','Two tall sails, a small tower and strings of glowing lanterns.',(4,6,6,5),1.0,lanterns,{**Z,'Hull':'#6b2f22'},[two(-.24,.215,.09,.20,k='warrior'),one(.12,.18,.02,.20)]),
 ('pagoda','Sailing Pagoda','A four floor pagoda at sea, with golden roofs and lion guards at the front.',(7,7,6,8),1.1,pagoda,{**Z,'Hull':'#8c2018','Rail':'#e8b53a','Roof':'#2a6f8a','Red':'#2a6f8a'},[two(.16,.25,.10,.20,k='monkey'),one(.52,.29,.0,.20)]),
 ('dragon','Dragon Emperor','A giant dragon that swims with a golden palace on its back and guards a glowing pearl.',(10,9,10,10),1.12,dragon,{**Z,'Hull':'#1f6f5a','Rail':'#e8b53a','Scale':'#2f9f7a','Belly':'#f2dc9a','Mane':'#e2392e','Mane2':'#ff9a2a','Horn':'#f3e6c4','White':'#ffffff','Roof':'#c8372f','Pillar':'#c8372f'},[two(-.18,.30,.10,.19,k='dragon'),one(.24,.28,.0,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'china')
