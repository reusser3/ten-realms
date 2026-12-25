"""The five ships of the Jungle"""
from ship import *
J=dict(Hull='#8a5e34',Deck='#c99a5a',Rail='#b5834a',Trim='#6b4526',Mast='#8a6238',Iron='#4a4640',Brass='#e8b53a',Dark='#1a1613',Glow='#ffc84a',Rope='#d9b77a',Flag='#e2553a',Leaf='#5fae4a',Vein='#3a7a30',Leaf2='#8fc84a',Straw='#d9b45c',Stone='#9a9a86',Stone2='#7f806e',Moss='#6f9a3f',Fruit='#f0803a',Pine='#e0a52f',Red='#d6452f',Blue='#2fa0a8',White='#fffaf0',Emblem='#d6452f',Sail='#f2e3b8',Bamboo='#c9a850',Bamboo2='#a88a3c')
from ships_china import bam
def pine(b,c,s=1):
    c=V(*c);b.add(lambda p:ell(p,c,(.040*s,.055*s,.040*s))-.0035*np.cos(np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*4+p[...,1]*70)*np.cos(np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*4-p[...,1]*70),c-.065*s,c+.065*s,'Pine',.0056,None,.32)
    for i in range(6):a=i*2*np.pi/6;fin(b,'Leaf',c+V(0,.045*s,0),c+V(S(a)*.045*s,.115*s-.015*(i%2),C(a)*.045*s),.014*s,.006,(S(a),.2,C(a)+.01),.6,.006)
def fruit(b,c,n=8,r=.026,sl=('Fruit','Red','Pine')):[b.ball((c[0]+C(i*2.4)*.030*np.sqrt(i),c[1]+.013*(i%3),c[2]+S(i*2.4)*.030*np.sqrt(i)),(r,)*3,sl[i%len(sl)],m=12) for i in range(n)]
def vines(b,H,xs):
    for s in(-1,1):
        for i,x in enumerate(xs):
            w=H.wide(np.array(x));y=H.top(np.array(x));L=.12+.06*(i%3);rod(b,'Vein',[V(x,y+.02,s*(w-.01)),V(x+.01,y-L*.5,s*(w+.012)),V(x,y-L,s*(w+.006))],.0075,.0056)
            for t in(.35,.7,1.):fin(b,('Leaf','Leaf2')[i%2],(x,y-L*t+.012,s*(w+.016)),(x+.035*(-1)**int(t*10),y-L*t-.028,s*(w+.030)),.016,.006,(0,.2,s),.7)
def idol(b,c,s,n=1):   # a carved face looking to +x (or -x)
    c=V(*c);b.add(lambda p:boxy(p,c,(.060*s,.150*s,.115*s),5),c-.18*s,c+.18*s,'Stone',.0076,None,.28)
    for q in(-1,1):o=c+V(n*.062*s,.045*s,q*.050*s);block(b,o,(.014*s,.026*s,.034*s),'Dark',5);b.ball(o+V(n*.012*s,0,0),(.010,.017*s,.017*s),'Glow');block(b,c+V(n*.066*s,.085*s,q*.050*s),(.018*s,.012*s,.045*s),'Stone2',5);b.ball(c+V(0,-.02*s,q*.122*s),(.040*s,.040*s,.016*s),'Brass',(0,0,q))
    block(b,c+V(n*.072*s,.0,0),(.022*s,.045*s,.022*s),'Stone2',4);block(b,c+V(n*.062*s,-.085*s,0),(.014*s,.026*s,.070*s),'Dark',5);[block(b,c+V(n*.070*s,-.076*s,(i-1.5)*.032*s),(.010*s,.014*s,.012*s),'White',5) for i in range(4)]
    for i in range(5):a=(i-2)*.42;fin(b,('Red','Pine','Blue')[i%3],c+V(0,.130*s,S(a)*.09*s),c+V(-n*.03*s,.130*s+C(a)*.17*s,S(a)*.21*s),.032*s,.010,(1,0,0),.55)
def torch(b,o,s=1):o=V(*o);rod(b,'Trim',[o-V(0,.16*s,0),o],[.012,.018],.0062);b.ball(o,(.030*s,.018*s,.030*s),'Brass',(0,1,0));fire(b,'Fruit',o,o+V(.012,.125*s,0),.030*s,(.012,0,0),.0060);fire(b,'Glow',o+V(.012,0,.008),o+V(.015,.080*s,.012),.020*s,g=.0058)
def canoe():
    b=Bag();H=hull(b,Hull(L=1.16,W=.40,H=.16,D=.15,bow=.11,stern=.09,lean=.09,e=2.0,tip=.62),planks=.4,rr=.024,wall=.034,deckd=.14,wood='Trim',rail='Deck')
    bk=lambda p:.0075*S(p[...,1]*62+2.2*S(p[...,0]*9)+p[...,2]*20)*S(p[...,0]*15+p[...,1]*30);b.add(lambda p:np.maximum(np.maximum(H.f(p,.009)+bk(p),p[...,1]-H.top(p[...,0])+.034),-H.f(p,-.02)),(-.72,-.18,-.24),(.74,.30,.24),'Hull',.0084,None,.32)
    x=.10;rod(b,'Mast',[V(x,.02,0),V(x+.02,.45,.01),V(x-.01,.92,0)],[.022,.018,.012],.0064);leafsail(b,'Leaf','Vein',x+.022,.30,.64,.44,.11);rod(b,'Rope',[V(x+.05,.60,.21),V(-.40,.20,.12)],.0055,.0052);rod(b,'Rope',[V(x+.05,.60,-.21),V(-.40,.20,-.12)],.0055,.0052)
    oar(b,(-.10,.27,.07),(-.30,.07,.36),'Deck');fruit(b,(.34,.075,0),9);pine(b,(.44,.10,.02),.9)
    for i in range(3):fin(b,'Leaf',(-.50,.24,0),(-.62-.03*i,.34+.05*i,(i-1)*.09),.030,.007,(0,1,.2),.6)
    for s in(-1,1):b.ball((.42,.13,s*(H.wide(np.array(.42))+.012)),(.030,.026,.012),'White',(0,0,s));b.ball((.425,.13,s*(H.wide(np.array(.42))+.022)),(.014,.014,.010),'Dark',(0,0,s))
    return b
def banana():
    b=Bag();H=hull(b,Hull(L=1.24,W=.62,H=.22,D=.22,bow=.30,stern=.30,lean=.17,e=1.9,tip=.62),planks=.9,rr=.030,wall=.042,deckd=.10,rail='White')
    for a in(.52,1.05,-.52,-1.05,0):   # the ridges of the peel
        P=[]
        for x in np.linspace(-.58,.58,25):
            Q=hugging(H,x,a,a+.001,2,.004)[0];P.append(Q+V(H.lean*np.clip(Q[1],0,1)*np.sign(x)*(abs(x)/H.L*2),0,0))
        rod(b,'Ridge',P,.0105,.0070)
    for s in(-1,1):   # brown ends and stalk
        o=V(s*.735,.50,0);b.add(lambda p:sm(.03,ell(p,o,(.075,.085,.110)),cone(p,o+V(0,.05,0),o+V(s*.06,.16 if s<0 else .09,0),.050,.034)),o-.17,o+.24,'Trim',.0072,None,.28)
    # a palm tree is the mast, its leaves catch the wind
    P=[V(-.04,.10,0),V(.0,.45,.02),V(-.02,.80,.0),V(.04,1.10,0)];rod(b,'Mast',P,[.058,.048,.042,.038],.0072);[rod(b,'Trim',[q0-V(0,.006,0),q0+V(0,.006,0)],.056-.014*t,.0060) for t in np.linspace(.08,.95,9) for q0 in [smooth(P,40)[int(t*39)]]]
    for i in range(9):
        a=i*2*np.pi/9+.2;d=V(C(a),0,S(a));o=V(.04,1.10,0);fin(b,('Leaf','Leaf2')[i%2],o-d*.02,o+d*.56+V(0,-.10-.05*(i%2),0),.088,.011,(0,1,0),.55,.13,.0078,.26);rod(b,'Vein',[o+(d*.56+V(0,-.10-.05*(i%2),0))*t+V(0,.13*4*t*(1-t)+.012,0) for t in np.linspace(.03,.93,8)],.0065,.0056)
    for a in(.4,2.5,4.6):b.ball((.04+C(a)*.060,1.055,S(a)*.060),(.042,)*3,'Trim',m=14)
    fruit(b,(.30,.20,-.10),12,.032);pine(b,(.36,.25,.10),1.15);pine(b,(.26,.23,.13),1.0);flag(b,'Flag',-.60,.92,.17);rod(b,'Mast',[V(-.60,.36,0),V(-.60,.98,0)],[.018,.012],.0062);wheel(b,(-.36,.40,0),.052)
    for s in(-1,1):cannon(b,.06,H.top(np.array(.06))+.01,s*(H.wide(np.array(.06))-.03),s,.050,.18)
    return b
def cata():
    b=Bag();q=Bag();H=hull(q,Hull(L=1.44,W=.26,H=.20,D=.20,bow=.20,stern=.18,lean=.12,e=2.0,tip=.80),planks=.055,rr=.022,wall=.024)
    for s in(-1,1):join(b,q,(0,0,s*.31))
    for x in np.linspace(-.44,.36,11):bam(b,(x,.235,-.40),(x,.235,.40),.030,('Bamboo','Bamboo2')[int(x*50)%2])
    for x in(-.40,.32):[rod(b,'Rope',[V(x-.05,.20,s*.31),V(x-.02,.275,s*.33),V(x+.05,.20,s*.31)],.012,.0060) for s in(-1,1)]
    # hut with a straw roof
    for x in(-.52,-.24):[bam(b,(x,.25,s*.18),(x,.66,s*.18),.018,'Bamboo2') for s in(-1,1)]
    b.add(lambda p:boxy(p,(-.38,.43,0),(.120,.160,.155),8)+.0045*S(p[...,1]*190),(-.52,.26,-.18),(-.24,.61,.18),'Bamboo',.0076,None,.28);thatch(b,'Straw',(-.38,.62,0),.30,.33,.32);b.add(lambda p:boxy(p,(-.262,.40,0),(.012,.105,.055),4),(-.29,.28,-.07),(-.23,.52,.07),'Dark',.0062,None,.3);[window(b,(-.38,.46,s*.156),(0,0,s),.040,True) for s in(-1,1)]
    for x,h,w,h0 in((.02,.84,.74,.48),(.44,.62,.54,.46)):rod(b,'Mast',[V(x,.24,0),V(x+.015,h0+h*.5,0),V(x,h0+h+.08,0)],[.030,.024,.013],.0066);leafsail(b,('Leaf','Leaf2')[x>.2],'Vein',x+.028,h0,h,w,.14)
    flag(b,'Flag',.02,1.40,.17)
    for s in(-1,1):
        # carved bird heads on the bows
        k=V(.80,.48,s*.31);b.add(lambda p:sm(.02,ell(p,k,(.060,.056,.046)),cone(p,k-V(0,.03,0),k-V(.10,.16,0),.042,.036)),k-V(.16,.22,.07),k+V(.08,.08,.07),('Red','Blue')[s>0],.0064,None,.28);rod(b,'Pine',[k+V(.04,.0,0),k+V(.12,-.005,0),k+V(.15,-.05,0)],[.030,.022,.006],.0060);[b.ball(k+V(.020,.020,t*.042),(.014,)*3,'White',m=10) or b.ball(k+V(.024,.022,t*.052),(.008,)*3,'Dark',m=8) for t in(-1,1)];[fin(b,'Leaf2',k+V(-.02,.04,0),k+V(-.09-.02*i,.13-.04*i,0),.018,.009,(0,0,1),.6) for i in range(3)]
        torch(b,(-.56,.62,s*.30),.95);rod(b,'Rope',[V(.02,1.22,0),V(-.60,.38,s*.30)],.0055,.0054)
        for x in(-.10,.16):cannon(b,x,.29,s*.40,s,.034,.13)
    rod(b,'Vein',[V(.02,1.18,0),V(.22,.98,.02),V(.44,1.06,0)],.008,.0056);[fin(b,'Leaf2',(.10+.07*i,1.07-.03*(i%2),.01),(.10+.07*i+.02,.98-.03*(i%2),.02),.016,.006,(0,0,1),.7) for i in range(5)];fruit(b,(.20,.29,-.12),8);pine(b,(.24,.32,.12));return b
def temple():
    b=Bag();H=hull(b,Hull(L=1.42,W=.68,H=.30,D=.20,bow=.16,stern=.16,lean=.07,e=2.7,tip=.55),planks=.065,rr=.036);stripe(b,H,'Brass',.095,.014,.014);vines(b,H,(-.52,-.36,-.20,-.04,.12,.28,.44))
    cr=lambda p:.0040*S(p[...,0]*52+1.3*S(p[...,1]*33))*S(p[...,1]*47+1)*S(p[...,2]*50)
    for i,(w,d,h) in enumerate(((.30,.265,.085),(.245,.215,.080),(.190,.165,.080),(.140,.120,.080))):y=.285+i*.155;b.add(lambda p,w=w,d=d,h=h,y=y:boxy(p,(-.24,y,0),(w,h,d),12)+cr(p),(-.24-w-.02,y-h-.02,-d-.02),(-.24+w+.02,y+h+.02,d+.02),('Stone','Stone2')[i%2],.0086,None,.26)
    for i in range(12):t=i/11;block(b,(.085-t*.235,.24+t*.56,0),(.028,.026,.068),'Stone',7)
    for s in(-1,1):b.add(lambda p:cone(p,(.115,.27,s*.090),(-.115,.86,s*.076),.026,.022),(-.16,.23,s*.09-.05),(.16,.90,s*.09+.05),'Stone2',.0070,None,.28);torch(b,(.030,.53,s*.238),.95);torch(b,(-.130,.965,s*.098),.80)
    block(b,(-.25,.86,0),(.085,.075,.080),'Stone',8);b.add(lambda p:boxy(p,(-.160,.85,0),(.012,.050,.034),4),(-.18,.79,-.05),(-.14,.91,.05),'Glow',.0060,None,.3);block(b,(-.25,.950,0),(.110,.022,.105),'Stone2',8);idol(b,(-.25,1.08,0),.78);[moss_(b,c,r) for c,r in(((-.44,.38,.24),(.09,.035,.05)),((-.10,.53,-.20),(.08,.030,.04)),((-.38,.70,.13),(.07,.028,.04)))]
    idol(b,(.70,.50,0),.95);x=.36;rod(b,'Mast',[V(x,.14,0),V(x,1.38,0)],[.038,.022],.0070)
    def mask(z,y):a=abs(z);d=np.maximum(np.maximum(a-.150,abs(y)-.165),(a+abs(y)-.255)*.7);d=np.maximum(d,-np.maximum(abs(a-.065)-.032,abs(y-.045)-.022));d=np.maximum(d,-np.maximum(a-.085,abs(y+.085)-.022));d=np.maximum(d,-np.maximum(a-.014,abs(y+.010)-.030));return np.minimum(d,np.minimum.reduce([np.maximum(np.hypot(a-q*.085,(y-.215)*.55)-.024,-9) for q in(0,1)]))
    sail(b,'Sail',x+.04,.64,.52,.76,.16,.86,.013,mask,sq=6);rod(b,'Mast',[V(x+.02,1.165,-.37),V(x+.02,1.185,0),V(x+.02,1.165,.37)],.020,.0064);[fin(b,('Red','Pine','Blue')[i%3],(x+.02,1.17,(i-3)*.115),(x+.0,1.30+.03*(i%2),(i-3)*.130),.026,.009,(1,0,0),.55) for i in range(7) if i!=3];flag(b,'Flag',x,1.40,.20)
    for s in(-1,1):
        for q0 in(-.42,-.18,.06):cannon(b,q0,H.top(np.array(q0))-.09,s*(H.wide(np.array(q0))-.02),s,.038,.15)
    wheel(b,(-.60,.40,0),.052);fruit(b,(.52,.30,-.12),8);return b
def moss_(b,c,r):b.add(lambda p:ell(p,c,r)+shag(p,70,.006),V(*c)-V(*r)-.02,V(*c)+V(*r)+.02,'Moss',.0076,None,.28)
def croc():
    b=Bag();H=hull(b,Hull(L=1.10,W=.60,H=.36,D=.04,bow=.08,stern=.10,lean=.05,e=2.8,tip=.55),planks=.060,rr=.032,deckd=.09);stripe(b,H,'Brass',.085,.014,.013)
    kn=lambda p:-.0075*np.cos(p[...,0]*58)*np.cos(p[...,2]*46)*np.clip((p[...,1]+.02)*9,0,1);z=lambda p:p*V(1,1.10,.86)
    b.add(lambda p:sm(.09,ell(p,(0,.02,0),(.72,.235,.43)),cone(z(p),(.48,.06,0),(.82,.18,0),.255,.215),cone(z(p),(-.50,.02,0),(-.90,-.01,0),.235,.150),cone(z(p),(-.90,-.01,0),(-1.18,.06,.10),.150,.090),cone(z(p),(-1.18,.06,.10),(-1.40,.26,.16),.090,.030))+kn(p),(-1.47,-.24,-.46),(1.06,.46,.46),'Croc',.0110,None,.26)
    # head with a long open mouth
    k=V(.90,.24,0);b.add(lambda p:sm(.05,ell(p,k+V(-.02,.03,0),(.185,.135,.200)),boxy(p,k+V(.235,.028,0),(.260,.060,.135-.0*0),3),ell(p,k+V(.460,.045,0),(.070,.055,.105)))+kn(p)*.8,k-V(.23,.13,.23),k+V(.56,.20,.23),'Croc',.0090,None,.27)
    b.add(lambda p:(lambda q0:sm(.04,boxy(q0,(.250,-.035,0),(.250,.036,.125),3),ell(q0,(.02,-.03,0),(.12,.07,.17))))((lambda d:np.stack([d[...,0]*C(-.26)+d[...,1]*S(-.26),-d[...,0]*S(-.26)+d[...,1]*C(-.26),d[...,2]],-1))(p-k+V(0,.055,0))),k-V(.14,.34,.21),k+V(.54,.05,.21),'Croc',.0088,None,.27);b.add(lambda p:(lambda q0:boxy(q0,(.235,-.004,0),(.225,.014,.095),3))((lambda d:np.stack([d[...,0]*C(-.26)+d[...,1]*S(-.26),-d[...,0]*S(-.26)+d[...,1]*C(-.26),d[...,2]],-1))(p-k+V(0,.055,0))),k-V(.05,.32,.13),k+V(.50,.03,.13),'Tongue',.0074,None,.28)
    for s in(-1,1):
        for i in range(6):x=.400-.062*i;w=.066+.052*(i/5);fin(b,'White',k+V(x,.050-.030*i/5,s*w*.9),k+V(x+.004,-.048-.026*i/5-.014*(i%2),s*w*.9),.020,.015,(0,0,1),.65)
        for i in range(5):x=.405-.070*i;o=V(x*C(.26),-.090-x*S(.26),s*(.062+.050*i/5));fin(b,'White',k+o,k+o+V(.02,.066,0),.017,.014,(0,0,1),.65)
        o=k+V(-.015,.150,s*.115);b.ball(o,(.072,.066,.060),'Croc');b.ball(o+V(.022,.012,s*.022),(.052,)*3,'Eye',(1,.1,s*.6),m=20);b.ball(o+V(.062,.018,s*.044),(.015,.034,.018),'Dark',(1,.1,s*.6),m=14);rod(b,'Croc',[o+V(.050,.050,-s*.040),o+V(.030,.068,s*.020),o+V(-.030,.054,s*.050)],[.018,.024,.014],.0062);b.ball(k+V(.505,.090,s*.045),(.017,.013,.013),'Dark',(.3,1,0))
        # legs that paddle
        for x0,f0 in((.42,1),(-.42,-1)):Q=[V(x0,.04,s*.36),V(x0-.04,.02,s*.52),V(x0+.08,-.05,s*.58)];rod(b,'Croc',Q,[.100,.072,.050],.0080);[rod(b,'Croc',[Q[-1],Q[-1]+V(.065,-.005,s*.028*t+s*.015)],[.030,.018],.0062) or b.ball(Q[-1]+V(.080,-.004,s*.034*t+s*.015),(.016,.010,.010),'White',m=8) for t in(-1,0,1)]
        for q0 in(-.28,-.02,.24):cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.02),s,.040,.15)
    T=smooth([(-.62,.23,0),(-.90,.135,0),(-1.18,.145,.10),(-1.40,.285,.16)],9);[fin(b,'Spike',(q0[0],q0[1]-.02,q0[2]+t*.055*(1-i/9)),(q0[0]-.055,q0[1]+.085-.006*i,q0[2]+t*.085*(1-i/9)),.034,.014,(0,0,1),.75) for i,q0 in enumerate(T) for t in(-1,1)];[fin(b,'Spike',(.62+.08*i,.33+.01*i,t*.055),(.58+.08*i,.41+.01*i,t*.085),.028,.013,(0,0,1),.75) for i in range(3) for t in(-1,1)]
    # stone temple, straw hut lookout and feather sail
    for i,(w,h) in enumerate(((.20,.075),(.155,.07),(.110,.065))):block(b,(-.34,.37+i*.135,0),(w,h,w*1.08),('Stone','Stone2')[i%2],12)
    idol(b,(-.34,.845,0),1.05);[torch(b,(-.15,.60,s*.20),1.0) for s in(-1,1)]
    x=.12;rod(b,'Mast',[V(x,.25,0),V(x+.01,.80,0),V(x,1.44,0)],[.040,.034,.022],.0070);leafsail(b,'Leaf','Vein',x+.035,.58,.82,.86,.17);flag(b,'Flag',x,1.46,.20)
    vines(b,H,(-.40,-.14,.10,.34));wheel(b,(-.08,.48,0),.052);fruit(b,(.32,.36,-.12),10);pine(b,(.36,.40,.10),1.1);return b
one=lambda x,y,z,w,t=1.3:('jungle','starter','Quiff','Happy','#d99a6c','#3b2a22',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='explorer':('jungle',k,'Side sweep','Smirk','#a96b42','#1f1a1c',x,y,z,t,w)
SHIPS=[('starter','Log Canoe','One hollow log, one big leaf and a pile of fruit.',(1,1,1,1),.76,canoe,J,[one(-.24,.045,0,.29)]),
 ('banana','Banana Boat','A giant banana with a palm tree for a sail. Slips over the waves.',(4,2,4,3),.92,banana,{**J,'Hull':'#f7cf3f','Ridge':'#e0ad2a','Trim':'#7a5230','White':'#fff3c4','Deck':'#e8c98a'},[two(-.22,.135,.08,.24),one(.16,.12,-.06,.24)]),
 ('cata','Vine Catamaran','Two hulls, a straw hut, leaf sails and carved birds on the front.',(4,6,6,5),1.0,cata,J,[two(-.13,.265,.10,.20),one(.22,.265,.04,.20)]),
 ('temple','Temple Barge','A mossy stone pyramid at sea, with stairs, torches and glowing idols.',(7,7,6,8),1.1,temple,{**J,'Rail':'#8a6a3c'},[two(.20,.245,.12,.20,k='dancer'),one(.50,.25,.05,.20)]),
 ('croc','Giant Crocodile','A huge crocodile with a temple on its back. The mouth goes first.',(10,9,10,10),1.12,croc,{**J,'Croc':'#5f9a3f','Spike':'#3f7030','Eye':'#ffd23a','Tongue':'#e8788a','Rail':'#b5834a'},[two(-.02,.28,.12,.19,k='jaguar'),one(.26,.28,.0,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'jungle')
