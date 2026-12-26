"""The five ships of the Greek and Roman realm"""
from ship import *
G=dict(Hull='#b5653a',Deck='#dcb27a',Rail='#f0e4c8',Trim='#7a4630',Mast='#8a5a3a',Iron='#6b5a4a',Brass='#e8b53a',Dark='#1a1614',Glow='#ffe08a',Rope='#e2c48c',Flag='#b5302a',Sail='#fbf5e6',Emblem='#b5402a',Marble='#f4efe4',Red='#b5302a',Clay='#c8693a',Clay2='#2a2220',Olive='#7f9a4a',White='#ffffff',Blue='#2f6fb0')
def amphora(b,c,s=1,lean=0):
    c=V(*c);f=lambda p,g=0:sm(.02*s,ell(p,c,(.050*s+g,.066*s+g,.050*s+g)),cone(p,c+V(0,.05*s,0),c+V(0,.105*s,0),.020*s+g,.022*s+g),cone(p,c-V(0,.085*s,0),c-V(0,.05*s,0),.022*s+g,.030*s+g));b.add(f,c-.11*s,c+.13*s,'Clay',.0062,None,.28);b.add(lambda p:np.maximum(f(p,.003),np.minimum(abs(p[...,1]-c[1]-.018*s)-.007*s,abs(p[...,1]-c[1]+.022*s)-.012*s)),c-.11*s,c+.13*s,'Clay2',.0056,None,.3);b.ball(c+V(0,.112*s,0),(.032*s,.010*s,.032*s),'Clay',(0,1,0))
    for q in(-1,1):rod(b,'Clay',[c+V(0,.095*s,q*.018*s),c+V(0,.092*s,q*.052*s),c+V(0,.040*s,q*.050*s)],.008*s,.0052)
def eye(b,H,x,y,s=.055):
    for q in(-1,1):
        e=1e-3;o=V(x,y,0);lo,hi=0,.6
        for _ in range(20):m=(lo+hi)/2;lo,hi=(m,hi) if H.f(np.array([[x,y,m]]))[0]<0 else (lo,m)
        P=V(x,y,q*lo);n=V(*[H.f((P+V(*d)*e)[None])[0]-H.f((P-V(*d)*e)[None])[0] for d in((1,0,0),(0,1,0),(0,0,1))]);n/=np.linalg.norm(n);b.ball(P,(s*1.35,s*.85,.014),'White',n,np.pi*.6,20);b.ball(P+n*.012,(s*.55,s*.55,.010),'Blue',n,np.pi*.6,16);b.ball(P+n*.020,(s*.26,s*.26,.007),'Dark',n,np.pi*.6,12)
def ram(b,H,y=-.02,L=.20,slot='Brass'):
    x=H.L/2+H.lean*.0-.05;rod(b,slot,[V(x-.10,y+.02,0),V(x+.05,y,0),V(x+L*.8,y+.01,0)],[.075,.066,.040],.0070)
    for q in(-.035,.0,.035):fin(b,slot,(x,y+q,0),(x+L*1.1,y+q*1.6,0),.020,.026,(0,1,0),.8)
def square(b,x,h0,h,w,em,bulge=.15,red=True,top=.86):
    sail(b,'Sail',x+.03,h0,h,w,bulge,top,.012,em,sq=6);yc=h0+h/2
    if red:   # a painted border
        S0=lambda p,k:(lambda v:np.maximum(abs(p[...,2])-(w/2*(1-(1-top)*(v+1)/2))+k,abs(p[...,1]-yc)-h/2+k))((p[...,1]-yc)/h*2);X=lambda p:x+.03+bulge*(1-np.clip(abs(p[...,2]/w)*2,0,1.2)**2)*(1-.62*np.clip(abs(p[...,1]-yc)/h*2,0,1.2)**2);b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]-X(p))-.0185,S0(p,.030)),-S0(p,.058))*.72,(x-.02,h0-.02,-w/2-.03),(x+bulge+.08,h0+h+.03,w/2+.03),'Emblem',.0072,None,.3)
    rod(b,'Mast',[V(x+.015,h0+h+.005,-w*.48),V(x+.015,h0+h+.018,0),V(x+.015,h0+h+.005,w*.48)],.019,.0064);[b.ball((x+.015,h0+h+.005,s*w*.48),(.026,)*3,'Brass') for s in(-1,1)]
def swan(b,H,k=1,slot='Rail'):   # the curved goose-neck stern
    x=-H.L/2-H.lean*.5;y=H.top(np.array(-H.L/2));rod(b,slot,[V(x+.05,y-.06,0),V(x-.05*k,y+.10*k,0),V(x-.02*k,y+.27*k,0),V(x+.11*k,y+.33*k,0),V(x+.18*k,y+.25*k,0)],[.045,.042,.034,.026,.017],.0070)
    rod(b,slot,[V(x+.17*k,y+.26*k,0),V(x+.13*k,y+.20*k,0),V(x+.075*k,y+.215*k,0),V(x+.075*k,y+.265*k,0),V(x+.115*k,y+.275*k,0)],[.016,.015,.013,.012,.010],.0062)
def skiff():
    b=Bag();H=hull(b,Hull(L=1.08,W=.48,H=.15,D=.17,bow=.13,stern=.12,lean=.08,e=2.2,tip=.78),planks=.055,rr=.022,wall=.028,deckd=.13);stripe(b,H,'Rail',.060,.014,.009);eye(b,H,.36,.10,.036)
    for x in(-.25,):w=H.wide(np.array(x));block(b,(x,.11,0),(.050,.014,w-.012),'Rail')
    x=.04;rod(b,'Mast',[V(x,.02,0),V(x,.96,0)],[.026,.016],.0066);square(b,x,.34,.46,.62,sun(.95,8),.12);flag(b,'Flag',x,1.0,.14)
    for s in(-1,1):rod(b,'Rope',[V(x+.02,.81,s*.28),V(-.44,.22,s*.12)],.0056,.0054);oar(b,(-.12,.23,s*.10),(-.27,.10,s*.42),'Mast')
    amphora(b,(.24,.115,-.07),.95);amphora(b,(.30,.115,.065),.95);amphora(b,(-.42,.12,0),.8)
    for i in range(9):a=i*2.4;b.ball((.16+C(a)*.022*np.sqrt(i),.065+.012*(i%2),.095+S(a)*.022*np.sqrt(i)),(.017,.020,.017),'Olive',m=10)
    return b
def galley():
    b=Bag();H=hull(b,Hull(L=1.24,W=.70,H=.28,D=.22,bow=.16,stern=.18,lean=.06,e=2.6,tip=.64),planks=.075,rr=.038,wall=.044,deckd=.11);stripe(b,H,'Rail',.110,.028,.012);eye(b,H,.45,.155,.075);ram(b,H,-.02,.22);swan(b,H,.85)
    oars(b,H,(-.26,-.08,.10,.28),.30,'Mast');x=.08;rod(b,'Mast',[V(x,.12,0),V(x,1.36,0)],[.044,.030],.0074);square(b,x,.56,.58,.90,sun(1.35),.19);flag(b,'Flag',x,1.38,.22);b.ball((x,1.45,0),(.030,)*3,'Brass')
    # striped tent at the back with a bench
    for s in(-1,1):
        for q in(-.50,-.28):rod(b,'Mast',[V(q,.24,s*.20),V(q,.66,s*.20)],.014,.0062)
    for i in range(6):b.add(lambda p:np.maximum(np.maximum(abs(p[...,1]-.70+.55*p[...,2]**2)-.013,abs(p[...,0]+.39)-.155),abs(p[...,2]+.225-i*.09)-.0455),(-.57,.62,-.29),(-.21,.73,.29),('Red','Sail')[i%2],.0070,None,.3)
    block(b,(-.42,.29,0),(.060,.040,.130),'Rail');amphora(b,(.32,.30,-.13),1.0);amphora(b,(.40,.31,.02),1.0);amphora(b,(.32,.30,.14),1.0);return b
def trireme():
    b=Bag();H=hull(b,Hull(L=1.48,W=.54,H=.27,D=.19,bow=.24,stern=.30,lean=.12,e=2.3,tip=.82),planks=.055,rr=.028);stripe(b,H,'Brass',.075,.011,.012);stripe(b,H,'Rail',.145,.024,.010);eye(b,H,.50,.19,.055);ram(b,H,-.03,.26);swan(b,H,1.05,'Brass')
    oars(b,H,np.linspace(-.38,.34,7),.33,'Mast',.02,.09)
    # painted round shields on the rail
    for s in(-1,1):
        for i,x in enumerate(np.linspace(-.42,.30,7)):w=H.wide(np.array(x));o=V(x,H.top(np.array(x))+.012,s*(w+.012));b.ball(o,(.058,.058,.020),('Red','Blue')[i%2],(0,0,s),np.pi*.6,18);b.ball(o+V(0,0,s*.016),(.022,.022,.012),'Brass',(0,0,s),np.pi*.6,12)
    # a small open temple on the back
    for s in(-1,1):
        for x in(-.62,-.40):column(b,'Marble',x,.36,.70,s*.155,.024,'Brass')
    block(b,(-.51,.36,0),(.170,.022,.205),'Marble');block(b,(-.51,.715,0),(.165,.020,.205),'Marble');b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]+.51)-.175,(p[...,1]-.905)*.86+abs(p[...,2])*.50*1.5),.733-p[...,1])*.9+.0035*S(p[...,0]*160),(-.70,.72,-.25),(-.32,.92,.25),'Red',.0076,None,.28);[b.ball((-.51+s*.178,.785,0),(.030,.030,.010),'Brass',(s,0,0)) for s in(-1,1)];wheel(b,(-.24,.36,0),.050)
    for x,h0,h,w,e in((-.04,.56,.54,.86,sun(1.35)),(.46,.56,.34,.52,sun(.75,8))):rod(b,'Mast',[V(x,.10,0),V(x+(.04 if x>0 else 0),h0+h+.14,0)],[.034,.020],.0068);square(b,x+(.03 if x>0 else 0),h0,h,w,e,.16);flag(b,'Flag',x+(.04 if x>0 else 0),h0+h+.16,.18)
    ropes(b,-.04,1.14,H,(-.16,-.07,.02),.0055);amphora(b,(.18,.20,-.08),.85);amphora(b,(.24,.20,.06),.85)
    for s in(-1,1):rod(b,'Olive',[V(.62,.44,s*.07),V(.74,.52,s*.10),V(.84,.64,s*.09)],.010,.0058);[fin(b,'Olive',(.66+i*.045,.47+i*.045,s*.09),(.70+i*.045,.53+i*.050,s*(.13 if i%2 else .05)),.017,.007,(1,0,0),.7) for i in range(4)]
    return b
def temple():
    b=Bag();H=hull(b,Hull(L=1.44,W=.64,H=.32,D=.20,bow=.20,stern=.18,lean=.08,e=2.6,tip=.70),planks=.075,rr=.034);stripe(b,H,'Brass',.090,.014,.014);stripe(b,H,'Blue',.170,.028,.012);ram(b,H,-.02,.24);oars(b,H,np.linspace(-.40,.30,6),.32,'Rail',.02,.13)
    # a marble temple stands on deck
    for i in range(2):block(b,(-.26,.30+i*.035,0),(.40-i*.03,.020,.235-i*.02),'Marble',8)
    for s in(-1,1):
        for x in np.linspace(-.58,.06,5):column(b,'Marble',x,.35,.82,s*.180,.029,'Brass')
    block(b,(-.26,.565,0),(.24,.205,.110),'Marble',8);b.add(lambda p:boxy(p,(-.010,.52,0),(.020,.125,.060),4),(-.05,.37,-.08),(.03,.66,.08),'Glow',.0062,None,.3);block(b,(-.26,.845,0),(.385,.026,.232),'Marble',8);block(b,(-.26,.885,0),(.400,.014,.247),'Brass',8)
    b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]+.26)-.400,(p[...,1]-1.095)*.78+abs(p[...,2])*.62),.895-p[...,1])+.0042*np.clip(1-abs(S(p[...,0]*np.pi/.05))*3,-1,1),(-.68,.88,-.29),(.16,1.11,.29),'Red',.0084,None,.28)
    for s in(-1,1):
        b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]+.26-s*.404)-.012,(p[...,1]-1.070)*.78+abs(p[...,2])*.62),.905-p[...,1]),(-.26+s*.404-.03,.89,-.27),(-.26+s*.404+.03,1.09,.27),'Marble',.0066,None,.28);sf=sun(.42,10);b.add(lambda p:np.maximum(sf(p[...,2],p[...,1]-.965),abs(p[...,0]+.26-s*.414)-.012),(-.26+s*.414-.03,.88,-.09),(-.26+s*.414+.03,1.05,.09),'Brass',.0056,None,.3)
        for x in(-.64,.12):rod(b,'Brass',[V(x,.92,s*.235),V(x+(.02 if x>0 else -.02),.99,s*.262),V(x,1.02,s*.262)],[.018,.013,.006],.0060)
    rod(b,'Brass',[V(-.64,1.10,0),V(.12,1.10,0)],.012,.0064);b.ball((.12,1.13,0),(.030,)*3,'Brass');b.ball((-.64,1.13,0),(.030,)*3,'Brass')
    # fire bowls, a golden owl at the bow and one tall sail in front
    x=.38;rod(b,'Mast',[V(x,.14,0),V(x,1.44,0)],[.038,.022],.0070);square(b,x,.66,.54,.80,sun(1.3),.17);flag(b,'Flag',x,1.46,.21)
    for s in(-1,1):o=V(-.66,.56,s*.20);rod(b,'Brass',[o-V(0,.12,0),o],[.012,.014],.0060);b.add(lambda p:cut(ell(p,o+V(0,.030,0),(.050,.040,.050)),-(p[...,1]-o[1]-.035),.004),o-.07,o+.09,'Brass',.0062,None,.3);fire(b,'Glow',o+V(0,.03,0),o+V(.01,.16,0),.030);fire(b,'Emblem',o+V(.015,.03,.012),o+V(.02,.11,.02),.020)
    k=V(.80,.52,0);b.add(lambda p:sm(.02,ell(p,k,(.060,.085,.062)),ell(p,k+V(.008,.105,0),(.056,.050,.060)),cone(p,k-V(0,.07,0),k-V(.05,.20,0),.045,.035)),k-V(.14,.26,.10),k+V(.10,.18,.10),'Brass',.0062,None,.28)
    for s in(-1,1):b.ball(k+V(.050,.112,s*.026),(.020,)*3,'White',(1,0,s*.3));b.ball(k+V(.066,.112,s*.030),(.010,)*3,'Dark',m=8);fin(b,'Brass',k+V(.0,.140,s*.040),k+V(.01,.200,s*.062),.016,.010,(1,0,0),.7);fin(b,'Brass',k+V(-.01,.05,s*.060),k+V(-.05,-.11,s*.085),.045,.012,(0,0,1),.6)
    fin(b,'Emblem',k+V(.060,.098,0),k+V(.085,.070,0),.012,.010,(0,0,1),.6);amphora(b,(.20,.29,-.15),.85);amphora(b,(.20,.29,.15),.85);return b
def pegasus():
    b=Bag();H=hull(b,Hull(L=1.34,W=.60,H=.33,D=.19,bow=.20,stern=.24,lean=.08,e=2.5,tip=.72),planks=.070,rr=.030);stripe(b,H,'Brass',.085,.014,.013);stripe(b,H,'Blue',.165,.028,.011)
    # the winged horse
    sk='Horse';b.add(lambda p:sm(.05,cone(p,(.50,.14,0),(.74,.34,0),.225,.205),cone(p,(.74,.34,0),(.90,.72,0),.200,.125),cone(p,(.90,.72,0),(.97,.90,0),.125,.110),cone(p,(.97,.90,0),(1.17,.77,0),.108,.066),ell(p,(1.20,.745,0),(.066,.058,.062))),(.24,-.12,-.27),(1.31,1.05,.27),sk,.0092,None,.27)
    for s in(-1,1):
        e=V(1.045,.895,s*.092);b.ball(e,(.034,.040,.018),'Dark',(.5,0,s),m=18);b.ball(e+V(.012,.014,s*.014),(.010,.011,.006),'White',m=8);b.ball((1.255,.755,s*.030),(.010,.013,.008),'Dark',(1,0,s*.6),m=8);fin(b,sk,(.955,.98,s*.055),(.950,1.115,s*.085),.032,.014,(1,0,s*.4),.65)
        # front legs galloping over the waves
        for P in([V(.70,.16,s*.16),V(.92,.12,s*.22),V(1.02,-.04,s*.23),V(.95,-.14,s*.23)],[V(.66,.10,s*.16),V(.84,.26,s*.27),V(1.02,.24,s*.29),V(1.08,.12,s*.29)])[:1 if s<0 else 2][-1:]:rod(b,sk,P,[.080,.058,.042,.040],.0070);rod(b,'Brass',[P[-1],P[-1]+(P[-1]-P[-2])*.35],[.047,.052],.0064)
    rod(b,'Brass',[V(1.075,.825+.088*C(t),.088*S(t)) for t in np.linspace(0,2*np.pi,21)],.011,.0060);rod(b,'Brass',[V(.965+.03*abs(C(t)),.905+.115*C(t),.114*S(t)) for t in np.linspace(0,2*np.pi,21)],.011,.0060)
    for i in range(9):t=i/8;o=V(.985-.30*t**1.2,1.005-.62*t,0);fire(b,'Mane',o,o+V(-.17-.04*(i%2),.045-.05*t,.05*(-1)**i),.050,(-.02,.045,0),.0068)
    fire(b,'Mane',(1.02,.985,0),(1.13,.935,.02),.032,(0,.03,0));fire(b,'Mane',(1.00,.99,.02),(1.10,1.00,-.04),.028,(0,.04,0))
    # great wings instead of side sails
    for s in(-1,1):
        R0=V(.26,.42,s*.24);W=V(.06,.98,s*.50);rod(b,'Horse',[R0,V(.22,.72,s*.36),W],[.060,.052,.036],.0070)
        for sl,n,a0,a1,L0,L1,w,dz in((sk,9,-.15,2.0,.62,.36,.062,0),('Mane',8,.02,2.0,.40,.26,.056,.022),('Brass',7,.15,1.9,.24,.16,.046,.042)):
            def f(p):
                d=np.full(p.shape[:-1],9.)
                for i in range(n):t=i/(n-1);a=a0+(a1-a0)*t;q0=W*(1-t*.80)+R0*t*.80+V(0,0,s*dz);L=L0+(L1-L0)*t;d=np.minimum(d,leaf(p,q0,q0+V(-S(a)*L,C(a)*L,s*(.10-.05*t)),w,.012,(.0,-.12,1),.42))
                return d
            b.add(f,V(-.62,.25,min(.20*s,.75*s)),V(.42,1.60,max(.20*s,.75*s)),sl,.0092,None,.24)
    # small temple house, golden mast with a sun sail
    for s in(-1,1):
        for x in(-.62,-.38):column(b,'Marble',x,.42,.74,s*.165,.024,'Brass')
    block(b,(-.50,.42,0),(.175,.022,.215),'Marble');block(b,(-.50,.58,0),(.085,.15,.105),'Marble');window(b,(-.412,.60,0),(1,0,0),.045,True);block(b,(-.50,.755,0),(.175,.020,.215),'Marble');b.add(lambda p:cut(ell(p,(-.50,.765,0),(.160,.170,.185)),p[...,1]-.768,.004)-.0035*abs(S(np.arctan2(p[...,0]+.50,p[...,2])*8)),(-.68,.76,-.20),(-.32,.95,.20),'Blue',.0078,None,.28);b.ball((-.50,.955,0),(.030,)*3,'Brass');window(b,(-.592,.60,0),(-1,0,0),.045,True)
    x=-.10;rod(b,'Mast',[V(x,.16,0),V(x,1.46,0)],[.038,.022],.0070);square(b,x,.80,.44,.60,sun(1.05),.14);flag(b,'Flag',x,1.49,.22);wheel(b,(-.24,.44,0),.052)
    P=[V(-.70,.44,0),V(-.86,.56,.02),V(-.98,.48,-.02),V(-1.02,.28,.02),V(-1.10,.16,0)]
    for k in range(5):rod(b,'Mane',[q0+V(-.02*k*(i>0),(.02*(k-2))*(i>0),.035*(k-2)*(i>0)) for i,q0 in enumerate(P)],[.040,.046,.040,.028,.008],.0070)
    for s in(-1,1):
        for q0 in(-.28,-.08):cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.02),s,.040,.15)
    amphora(b,(.12,.33,-.10),.85);return b
one=lambda x,y,z,w,t=1.3:('greek','starter','Quiff','Happy','#f0b58c','#5a2f1a',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='legion':('greek',k,'Side sweep','Smirk','#d99a6c','#3b2a22',x,y,z,t,w)
SHIPS=[('starter','Olive Skiff','A small fishing boat that carries olives and clay jars.',(1,1,1,1),.74,skiff,G,[one(-.24,.13,.0,.30)]),
 ('galley','Round Galley','A plump rowing ship with a painted eye, a striped tent and a bronze ram.',(4,2,4,3),.92,galley,G,[one(.24,.20,.0,.25),two(-.34,.33,0,.23,k='senator')]),
 ('trireme','Sun Trireme','Long and fast, with rows of oars, shields on the rail and a small temple.',(4,6,6,5),1.0,trireme,{**G,'Hull':'#96432a'},[two(-.48,.38,0,.20),one(.10,.185,.03,.20)]),
 ('temple','Floating Temple','A whole marble temple at sea, with fire bowls and a golden owl at the front.',(7,7,6,8),1.1,temple,{**G,'Hull':'#efe8da','Rail':'#e8b53a','Deck':'#d8c4a0','Emblem':'#d8762a','Mast':'#c9a05a'},[two(.12,.375,.0,.20,k='gorgon'),one(.60,.30,.03,.20)]),
 ('pegasus','Pegasus','A giant winged horse pulls and carries this ship. Its wings help it fly over the waves.',(10,9,10,10),1.18,pegasus,{**G,'Hull':'#eef2fa','Rail':'#e8b53a','Deck':'#d8c4a0','Horse':'#ffffff','Mane':'#ffd45a','Blue':'#3f7fd0','Mast':'#d9a441','Emblem':'#e8a52a','Flag':'#3f7fd0'},[two(-.30,.30,.09,.19,k='minotaur'),one(.30,.30,.0,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'greek')
