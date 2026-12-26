"""The five ships of the Mushroom forest"""
from ship import *
B=dict(Hull='#8a5e3c',Deck='#d2a56c',Rail='#c99a5b',Trim='#6b4a30',Mast='#7a5a3c',Iron='#4a4640',Brass='#d9a441',Dark='#1f1814',Glow='#ffe08a',Rope='#d9c08a',Flag='#8a4fc0',Leaf='#6f9f45',Vein='#4a7a34',Cap='#d63a2c',Spots='#fff5e4',Gills='#f3e2c4',Stem='#f1e4cc',Moss='#6d8f3f',Cap2='#e2933a')
def small(b,x,y,z,r,cap='Cap',spots='Spots',lean=(0,1,0),h=1.5):
    o=V(x,y,z);a=V(*lean)/np.linalg.norm(lean);rod(b,'Stem',[o,o+a*r*h],[r*.42,r*.34],.0064);mcap(b,o+a*r*h,r,r*.72,cap,spots,'Gills',5,int(abs(x*90+z*70))%50,.20,lean)
def moss(b,L):
    for c,r in L:b.add(lambda p:ell(p,c,r)+shag(p,70,.006),V(*c)-V(*r)-.02,V(*c)+V(*r)+.02,'Moss',.0076,None,.28)
def acorn():
    b=Bag();H=hull(b,Hull(L=.88,W=.72,H=.17,D=.20,bow=.02,stern=.02,lean=.0,e=2.1,tip=.55,fat=.8),planks=.3,rr=.034,wall=.040,deckd=.12)
    b.add(lambda p:np.maximum(np.maximum(H.f(p,.012)+.010*np.clip(np.cos(p[...,0]*48+np.pi*np.floor(p[...,1]/.055))*np.sin(((p[...,1]/.055)%1)*np.pi),-1,1),p[...,1]-.09),-H.f(p,-.02)),(-.48,-.24,-.42),(.48,.12,.42),'Trim',.0088,None,.32);rod(b,'Trim',[V(-.42,.0,0),V(-.53,.03,0),V(-.58,.12,0)],[.040,.030,.022],.0066)
    x=.04;rod(b,'Mast',[V(x,.03,0),V(x+.02,.50,.02),V(x-.01,1.0,0)],[.026,.022,.013],.0066);rod(b,'Mast',[V(x+.02,.55,.02),V(x+.0,.66,.12)],[.013,.007],.0058);fin(b,'Leaf',(x,.66,.12),(x+.02,.76,.22),.032,.008,(1,0,0),.7);leafsail(b,'Leaf','Vein',x+.025,.33,.64,.62,.13)
    for s in(-1,1):rod(b,'Rope',[V(x+.06,.62,s*.30),V(-.36,.20,s*.18)],.0056,.0054)
    oar(b,(-.06,.24,-.12),(-.20,.09,-.50),'Mast');small(b,.28,.05,-.10,.085);small(b,.30,.05,.10,.060,'Cap2');b.ball((-.02,.09,.14),(.045,.040,.045),'Cap');return b
def toadstool():
    b=Bag();H=hull(b,Hull(L=1.16,W=.74,H=.28,D=.22,bow=.13,stern=.13,lean=.05,e=2.6,tip=.62),planks=.075,rr=.040,wall=.046,deckd=.11);stripe(b,H,'Moss',.110,.030,.013)
    # one huge mushroom is mast, sail and roof
    x=-.02;rod(b,'Stem',[V(x,.10,0),V(x+.02,.55,0),V(x,.98,0)],[.115,.085,.090],.0080);b.add(lambda p:np.maximum(np.hypot(p[...,0]-x-.01,p[...,2])-.150+.02*np.sin(ang8(p,x)*9),abs(p[...,1]-.80+.35*(np.hypot(p[...,0]-x-.01,p[...,2])-.09))-.013),(x-.19,.72,-.18),(x+.20,.84,.18),'Gills',.0072,None,.3);mcap(b,(x,1.0,0),.56,.38,'Cap','Spots','Gills',13,4,.15)
    window(b,(x+.098,.40,0),(1,0,0),.042,True)
    for a in(.5,-.5,2.5,-2.5):q=V(x+C(a)*.45,.90,S(a)*.45);rod(b,'Rope',[q+V(0,.06,0),q-V(0,.03,0)],.0052,.0052);lantern2(b,q-V(0,.10,0),.80)
    for s in(-1,1):
        for q0 in(-.30,.02,.32):w=H.wide(np.array(q0));small(b,q0,.10,s*(w-.01),.062,'Cap2' if q0 else 'Cap','Spots',(0,.7,s))
    small(b,.50,.36,0,.105,'Cap2','Spots',(.6,1,0));wheel(b,(-.32,.35,0),.055);crate(b,(.24,.29,-.14),.055,r=.3);keg(b,(.25,.30,.14),.050,.060);return b
ang8=lambda p,x:np.arctan2(p[...,0]-x,p[...,2])
def stump():
    b=Bag();H=hull(b,Hull(L=1.42,W=.58,H=.25,D=.20,bow=.24,stern=.26,lean=.11,e=2.2,tip=.82),planks=.055,rr=.030);bark=0
    # roots that curl at the front, vines and moss
    for z,y,k in((0,.42,1),(.10,.34,-1),(-.10,.34,-1)):
        o=V(.72,y,z);rod(b,'Trim',[o-V(.16,.12,0),o,o+V(.13,.06,z*.5),o+V(.19,.17,z*.9),o+V(.12,.24,z),o+V(.05,.19,z),o+V(.08,.14,z)],[.050,.046,.038,.030,.022,.015,.008],.0070)
    moss(b,[((-.30,.36,.27),(.12,.05,.05)),((.25,.33,-.27),(.14,.05,.05)),((.05,.31,.28),(.09,.04,.04)),((-.58,.52,-.20),(.08,.05,.06))])
    # crooked tree house with a mushroom roof
    b.add(lambda p:sm(.04,cone(p,(-.47,.40,0),(-.50,.86,0),.205,.165))+.008*S(np.arctan2(p[...,0]+.48,p[...,2])*13+p[...,1]*6),(-.72,.22,-.24),(-.24,1.04,.24),'Trim',.0084,None,.28);mcap(b,(-.50,.93,0),.36,.27,'Cap','Spots','Gills',10,7,.16)
    for s in(-1,1):window(b,(-.49,.66,s*.185),(0,0,s),.048,True)
    window(b,(-.300,.70,.075),(1,0,.2),.038,True);b.add(lambda p:boxy(p,(-.275,.50,-.045),(.014,.090,.048),3),(-.32,.38,-.12),(-.24,.61,.02),'Hull',.0062,None,.3);b.ball((-.258,.50,-.016),(.010,)*3,'Brass');window(b,(-.680,.68,0),(-1,0,0),.055,True)
    rod(b,'Trim',[V(-.58,.98,.10),V(-.62,1.24,.13)],[.034,.030],.0066);small(b,-.30,.84,-.14,.055,'Cap2');small(b,-.42,.42,.20,.045,'Cap2',lean=(0,.6,1));lantern2(b,(-.80,.86,0),1.0);rod(b,'Iron',[V(-.66,.94,0),V(-.80,.945,0)],.009,.0056)
    for x,h0,h,w in((-.02,.52,.72,.80),(.42,.54,.52,.60)):
        rod(b,'Mast',[V(x,.10,0),V(x+.02,h0+h*.5,.01),V(x,h0+h+.12,0)],[.034,.026,.014],.0068);leafsail(b,'Leaf','Vein',x+.03,h0,h,w,.15);fin(b,'Leaf',(x,h0+h+.10,0),(x-.12,h0+h+.17,.02),.034,.008,(0,.2,1),.7);[fire(b,'Mast',(x+.01,h0-.05,0),(x+.02,h0+.02,s*w*.30),.013) for s in(-1,1)]
    small(b,.20,.17,-.10,.075);small(b,.27,.17,.08,.055,'Cap2');wheel(b,(-.20,.36,0),.050)
    for s in(-1,1):
        for q0 in(-.12,.10,.32):w=H.wide(np.array(q0));small(b,q0,.02,s*(w-.005),.046,'Cap2' if q0>0 else 'Cap','Spots',(0,.6,s))
    return b
def glowcap():
    b=Bag();H=hull(b,Hull(L=1.40,W=.60,H=.30,D=.20,bow=.26,stern=.30,lean=.11,e=2.4,tip=.75),planks=.060,rr=.030);stripe(b,H,'Glow',.085,.010,.013);stripe(b,H,'Trim',.155,.028,.010)
    for x,z,h,R,hh,sl in((-.10,0,1.06,.44,.30,'Cap'),(.40,0,.84,.31,.22,'Cap2'),(-.56,.0,.98,.30,.22,'Cap2')):
        rod(b,'Stem',[V(x,.12,z),V(x+.035,h*.55,z+.015),V(x,h,z)],[.052,.036,.042],.0072);mcap(b,(x,h,z),R,hh,sl,'Glow','Gills',11,int(h*30),.13)
        for i in range(9):a=i*2*np.pi/9;o=V(x+C(a)*R*.86,h-.05,z+S(a)*R*.86);L=.10+.05*(i%3);rod(b,'Rope',[o,o-V(0,L,0)],.0040,.0046);b.ball(o-V(0,L+.012,0),(.017,)*3,'Glow',m=10)
    b.add(lambda p:cut(ell(p,(-.56,.56,0),(.165,.180,.190)),p[...,1]-.44,.02),(-.75,.42,-.22),(-.37,.76,.22),'Stem',.0080,None,.28)
    for s in(-1,1):window(b,(-.56,.60,s*.186),(0,0,s),.046,True)
    window(b,(-.396,.60,0),(1,0,0),.046,True);window(b,(-.724,.60,0),(-1,0,0),.050,True);wheel(b,(-.28,.43,0),.052)
    # glowing crystals and curled ferns
    for x,y,z,L in((.64,.40,.05,.24),(.70,.40,-.03,.31),(.62,.40,-.10,.19)):flat(b,'Glow',(x+.03,y+L*.42,z),[(0,L*.5),(.032,L*.22),(.026,-L*.5),(-.026,-L*.5),(-.032,L*.22)],.022,(1,.3,.2),(.35,1,z*3))
    for s in(-1,1):
        P=[V(.60,.36,s*.09),V(.80,.44,s*.12),V(.94,.60,s*.13),V(.92,.76,s*.13),V(.82,.78,s*.13),V(.80,.69,s*.13),V(.86,.67,s*.13)];rod(b,'Leaf',P,[.032,.029,.026,.022,.018,.014,.008],.0066)
        for i in range(1,5):q0=P[i];fin(b,'Leaf',q0,q0+V(.10,.02,s*.02) if i<3 else q0+V(.03,.11,s*.02),.022,.007,(0,0,1),.6)
        for q0 in(-.32,-.08,.18):w=H.wide(np.array(q0));small(b,q0,.06,s*(w-.005),.055,'Cap2','Glow',(0,.6,s))
        for q0 in(-.20,.05):cannon(b,q0,H.top(np.array(q0))-.02,s*(H.wide(np.array(q0))-.02),s,.036,.14)
    for x,z in((.17,.09),(.10,-.10),(.24,-.02)):small(b,x,.20,z,.05,'Cap','Glow')
    return b
def snail():
    b=Bag();H=hull(b,Hull(L=1.20,W=.60,H=.36,D=.06,bow=.10,stern=.10,lean=.05,e=2.6,tip=.62),planks=.060,rr=.032,deckd=.09);stripe(b,H,'Rail',.085,.013,.013)
    # the giant snail underneath
    sk=lambda p:.0055*S(p[...,0]*46+1)*S(p[...,1]*44)*S(p[...,2]*46+.5);z=lambda p:np.concatenate([p[...,:2],p[...,2:]*.80],-1);b.add(lambda p:sm(.09,cone(z(p),(-1.02,-.10,0),(-.45,.02,0),.045,.20),cone(z(p),(-.45,.02,0),(.45,.04,0),.23,.25),cone(z(p),(.45,.04,0),(.86,.20,0),.24,.175),cone(z(p),(.86,.20,0),(.98,.52,0),.175,.150),ell(p,(1.03,.56,0),(.165,.150,.160)))+sk(p),(-1.12,-.24,-.36),(1.25,.76,.36),'Skin2',.0100,None,.26)
    b.add(lambda p:np.maximum(boxy(np.stack([p[...,0]+.02,p[...,1]*0,p[...,2]],-1),(0,0,0),(.92,.2,.36+0*0),2.4)-.020*S(p[...,0]*24),abs(p[...,1]+.045+.012*S(p[...,0]*24))-.030)*.8,(-1.0,-.12,-.42),(.98,.03,.42),'Belly2',.0092,None,.28)
    for s in(-1,1):
        P=[V(1.02,.64,s*.075),V(1.05,.82,s*.12),V(1.10,.95,s*.15)];rod(b,'Skin2',P,[.040,.030,.030],.0068);b.ball((1.115,.99,s*.155),(.062,)*3,'White',m=22);d=V(1,-.05,s*.25);d/=np.linalg.norm(d);b.ball(V(1.115,.99,s*.155)+d*.036,(.036,.040,.034),'Dark',d,m=16);b.ball(V(1.115,.99,s*.155)+d*.062+V(0,.016,0),(.010,)*3,'White',m=8);b.ball((1.05,.53,s*.150),(.030,.020,.010),'Cheek',(.3,0,s))
    rod(b,'Dark',[V(1.185,.545-.022*C(t*1.4),t*.055) for t in np.linspace(-1,1,7)],.0075,.0050)
    # spiral shell as the castle
    c=V(-.32,.80,0);Q=[];R=[]
    for t in np.linspace(0,1,64):a=-1.9-t*4.6*np.pi;r=.315*np.exp(-2.05*t);Q.append(c+V(-C(a)*r,S(a)*r*-1,0));R.append(.170*np.exp(-1.75*t))
    sf=lambda p:sm(.004,*[cone(p*V(1,1,.78),x,y,r0,r1) for x,y,r0,r1 in zip(Q[:-1],Q[1:],R[:-1],R[1:])]);b.add(sf,c-V(.52,.48,.30),c+V(.52,.52,.30),'Shell',.0100,None,.28)
    for s in(-1,1):rod(b,'Swirl',[q0+V(0,0,s*r/.78*.94)*V(1,1,1) for q0,r in zip(Q,R)],[r*.20+.004 for r in R],.0070)
    window(b,(.115,.70,0),(1,.1,0),.060,True);b.add(lambda p:boxy(p,(.060,.50,0),(.030,.110,.085),4),(.0,.36,-.12),(.12,.64,.12),'Rail',.0070,None,.3)
    for s in(-1,1):window(b,(-.05,.66,s*.200),(.35,0,s),.045,True);lantern2(b,(.10,.62,s*.17),.85);None
    small(b,-.40,1.24,0,.105,'Cap','Spots',(-.2,1,0));small(b,-.22,1.23,.05,.065,'Cap2','Spots',(.4,1,.2))
    # a mushroom cap for a sail
    x=.40;rod(b,'Stem',[V(x,.25,0),V(x+.02,.75,0),V(x,1.16,0)],[.050,.036,.044],.0072);mcap(b,(x,1.18,0),.36,.25,'Cap','Spots','Gills',11,9,.15);flag(b,'Flag',x,1.50,.20);rod(b,'Mast',[V(x,1.40,0),V(x,1.55,0)],.012,.006)
    for i in range(8):a=i*2*np.pi/8;o=V(x+C(a)*.30,1.13,S(a)*.30);rod(b,'Rope',[o,o-V(0,.09,0)],.0045,.0046);b.ball(o-V(0,.105,0),(.018,)*3,'Glow',m=10)
    moss(b,[((-.05,.40,.29),(.12,.04,.04)),((.30,.40,-.28),(.12,.04,.04))])
    for s in(-1,1):
        for q0 in(-.22,.03,.28):cannon(b,q0,H.top(np.array(q0))-.085,s*(H.wide(np.array(q0))-.02),s,.040,.15)
    wheel(b,(.20,.48,0),.052);return b
one=lambda x,y,z,w,t=1.3:('mushroom','starter','Quiff','Happy','#f0b58c','#5a2f1a',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='redcap':('mushroom',k,'Side sweep','Big smile','#d99a6c','#c8722e',x,y,z,t,w)
SHIPS=[('starter','Acorn Bobber','Half an acorn shell with a leaf for a sail.',(1,1,1,1),.74,acorn,{**B,'Hull':'#c08a4e','Rail':'#d9ad6c','Trim':'#7a5230'},[one(-.20,.075,.02,.31)]),
 ('tub','Toadstool Tub','A round tub under one huge red mushroom. The mushroom catches the wind.',(4,2,4,3),.92,toadstool,B,[one(.30,.21,.0,.25),two(-.36,.21,.10,.25)]),
 ('stump','Rootwood','Grown from an old tree, with curling roots, leaf sails and a mushroom house.',(4,6,6,5),1.0,stump,{**B,'Hull':'#7a5638','Trim':'#5f4430'},[two(-.27,.195,.06,.21),one(.12,.175,.02,.21)]),
 ('glow','Glowcap Drifter','Three giant glowing mushrooms, crystals and curled ferns. It lights up the sea.',(7,7,6,8),1.1,glowcap,{**B,'Hull':'#4d3f63','Rail':'#8f7ab8','Deck':'#b59a86','Trim':'#3a2f52','Cap':'#7a3fc0','Cap2':'#2f9c94','Glow':'#8dffe0','Gills':'#d8c8f0','Leaf':'#4f9f7a','Stem':'#e4d8ee','Mast':'#5a4a6a'},[two(-.24,.235,.08,.21,k='wizard'),one(.06,.215,.0,.21)]),
 ('snail','Elder Snail','A giant old snail carries the whole ship, with its shell as the castle.',(10,9,10,10),1.2,snail,{**B,'Skin2':'#dcb982','Belly2':'#b57f52','Shell':'#8a4fc0','Swirl':'#e8c04a','White':'#ffffff','Cheek':'#f0917e','Rail':'#d9a441'},[two(.13,.30,.10,.19,k='snail'),one(.32,.285,-.10,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'mushroom')
