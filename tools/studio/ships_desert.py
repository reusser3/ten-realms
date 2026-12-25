"""The five ships of the Desert"""
from ship import *
D=dict(Hull='#a8703c',Deck='#e0b878',Rail='#2f9c94',Trim='#7a4a28',Mast='#8a5a34',Iron='#5a4a40',Brass='#e8b53a',Dark='#1d1714',Glow='#ffe08a',Rope='#e8cf98',Flag='#e8a23a',Sail='#fbf1d8',Emblem='#d8762a',Reed='#dcc06a',Reed2='#c2a24c',Rug='#b5302a',Rug2='#2f5f9a',Rug3='#f2c45a',Wall='#f3e2bd',Dome='#2f9c94',Clay='#c8693a',Blue='#2a4fa0',Red='#d8432f',Gem='#3fc0b0',White='#ffffff',Skin3='#e8b53a')
def pot(b,c,s=1,sl='Clay',top='Rug3'):c=V(*c);b.add(lambda p:sm(.018*s,ell(p,c,(.048*s,.050*s,.048*s)),cone(p,c+V(0,.04*s,0),c+V(0,.068*s,0),.024*s,.030*s)),c-.07*s,c+.11*s,sl,.0062,None,.28);b.ball(c+V(0,.074*s,0),(.026*s,.016*s,.026*s),top,(0,1,0))
def rug(b,H,x,s,w=.13,L=.17,sl=('Rug','Rug3','Rug2')):   # a rug that hangs over the rail
    zz=lambda p:H.top(np.clip(p[...,0],-H.L/2,H.L/2))-p[...,1]
    def f(p,k=0):q=H.f(np.concatenate([p[...,:2],p[...,2:]],-1));return np.maximum(np.maximum(np.maximum(q-.016-k,-q),abs(p[...,0]-x)-w/2),np.maximum(zz(p)-L-.008*S(p[...,0]*190),-zz(p)-.03))*.85
    lo,hi=(x-w/2-.02,H.top(np.array(x))-L-.07,min(s*.02,s*(H.W/2+.06))),(x+w/2+.02,H.top(np.array(x))+.09,max(s*.02,s*(H.W/2+.06)));b.add(f,lo,hi,sl[0],.0076,None,.28);b.add(lambda p:np.maximum(f(p,.0045),np.minimum(abs(abs(p[...,0]-x)-w*.36)-.0065,np.maximum(np.minimum(abs(zz(p)-L*.85)-.007,abs(abs(p[...,0]-x)*1.1+abs(zz(p)-L*.45)-w*.20)-.010),abs(p[...,0]-x)-w*.36))),lo,hi,sl[1],.0062,None,.32)
def dome(b,slot,edge,c,r,h):   # an onion dome
    c=V(*c);prof=lambda t:r*np.interp(t,[0,.12,.32,.55,.75,.9,1],[.86,.97,1.0,.80,.42,.14,.02]);f=lambda p:(lambda y:np.maximum((np.hypot(p[...,0]-c[0],p[...,2]-c[2])-prof(np.clip(y,0,1)))*.62-.0045*abs(np.cos(np.arctan2(p[...,0]-c[0],p[...,2]-c[2])*5)),np.maximum(-y,y-1)*h))((p[...,1]-c[1])/h);b.add(f,c-V(r*1.1,.01,r*1.1),c+V(r*1.1,h+.02,r*1.1),slot,.0080,None,.28);rod(b,edge,[c+V(C(a)*r*.93,.004,S(a)*r*.93) for a in np.linspace(0,2*np.pi,25)],.015,.0064);[b.ball(c+V(0,h+.02+.035*i,0),(.020-.005*i,)*3,edge) for i in range(3)]
def yard(b,sl,x,y0,L,rise,bulge=.13,em=None,duty=None):   # a lateen: one long slanted beam and a three-cornered sail
    A=V(x+L*.50,y0+.02,0);T=V(x-L*.34,y0+rise,0);B2=V(x-L*.46,y0-.02,0);rod(b,'Mast',[A+(A-T)*.06,(A+T)/2+V(-.012,.010,0),T+(T-A)*.08],[.015,.022,.012],.0066);trisail(b,sl,A,B2,T,bulge,.011,em);b.ball(T+(T-A)*.08,(.020,)*3,'Brass')
diag=lambda n,k:(lambda p:(abs((((p[...,0]*.35+p[...,1])/n)%1)-.5)-k)*n)
def reed():
    b=Bag();H=hull(b,Hull(L=1.08,W=.46,H=.14,D=.15,bow=.10,stern=.10,lean=.08,e=2.1,tip=.62),planks=.4,rr=.040,wall=.050,deckd=.09,wood='Reed',rail='Reed2',deck='Reed')
    b.add(lambda p:np.maximum(np.maximum(H.f(p,.008)+.010*abs(np.cos((np.arctan2(p[...,2],p[...,1]-.20))*11)),p[...,1]-H.top(p[...,0])+.03),-H.f(p,-.02)),(-.66,-.18,-.27),(.68,.28,.27),'Reed',.0084,None,.34)
    for s in(-1,1):   # the ends are tied up high
        P=[V(s*.44,.10,0),V(s*.60,.22,0),V(s*.68,.40,0),V(s*.62,.54,0)];rod(b,'Reed',P,[.100,.078,.055,.044],.0076);[rod(b,'Rope',[q0-V(s*.006,.010,0),q0+V(s*.006,.010,0)],r,.0062) for q0,r in((P[1],.086),(P[2],.063))]
        for i in range(5):fin(b,'Reed2',P[3]-V(0,.02,0),P[3]+V(-s*.02+.03*(i-2),.11,.035*(i-2)),.017,.010,(0,0,1),.6)
    for x in(-.30,-.10,.10,.30):P=hugging(H,x,-1.5,1.5,13,.018);rod(b,'Rope',P,.012,.0062)
    x=.06;rod(b,'Mast',[V(x,.03,0),V(x,.94,0)],[.024,.015],.0064);sail(b,'Sail',x+.028,.34,.44,.56,.11,.86,.011,sun(.80,8),sq=7);rod(b,'Mast',[V(x+.015,.785,-.29),V(x+.015,.785,.29)],.014,.006);rod(b,'Mast',[V(x+.015,.335,-.29),V(x+.015,.335,.29)],.013,.006);flag(b,'Flag',x,.95,.13);oar(b,(-.18,.30,.10),(-.36,.07,.42),'Mast');pot(b,(.24,.10,-.08),.9);pot(b,(.31,.10,.06),.8,'Clay','Gem');return b
def rugdhow():
    b=Bag();H=hull(b,Hull(L=1.22,W=.72,H=.28,D=.22,bow=.20,stern=.12,lean=.08,e=2.6,tip=.64),planks=.075,rr=.038,wall=.044,deckd=.11);stripe(b,H,'Brass',.105,.018,.013)
    for s in(-1,1):
        for i,x in enumerate((-.36,-.04,.26)):rug(b,H,x,s,.17,.23,(('Rug','Rug3'),('Rug2','Rug3'),('Rug','Sail'))[i])
        cannon(b,.11,H.top(np.array(.11))+.01,s*(H.wide(np.array(.11))-.02),s,.052,.19)
    x=.12;rod(b,'Mast',[V(x,.12,0),V(x-.02,1.30,0)],[.044,.026],.0074)
    tl=lambda p:np.minimum(diag(.17,.25)(p),9);yard(b,'Sail',x-.02,.56,1.16,.80,.20,tl);flag(b,'Flag',x-.02,1.32,.22)
    # a tent made of rugs, cushions and a tea pot
    for s in(-1,1):[rod(b,'Mast',[V(q,.24,s*.22),V(q,.60,s*.22)],.014,.0062) for q in(-.54,-.24)]
    b.add(lambda p:np.maximum(np.maximum(abs(p[...,1]-.70+.42*abs(p[...,2])+.09*S(np.clip((p[...,0]+.56)/.34,0,1)*np.pi))-.013,abs(p[...,0]+.39)-.185),abs(p[...,2])-.27)*.8,(-.60,.44,-.30),(-.18,.73,.30),'Rug',.0076,None,.28);b.add(lambda p:np.maximum(np.maximum(abs(p[...,1]-.70+.42*abs(p[...,2])+.09*S(np.clip((p[...,0]+.56)/.34,0,1)*np.pi))-.018,abs(p[...,0]+.39)-.180),np.minimum(abs(abs(p[...,2])-.225)-.014,abs(abs(p[...,0]+.39)*1.0+abs(p[...,2])-.105)-.018))*.8,(-.60,.44,-.30),(-.18,.73,.30),'Rug3',.0066,None,.3)
    for i in range(7):[b.ball((-.56+.055*i,.585-.09*S(min(1,max(0,(.055*i)/.34))*np.pi)+.0,s*.272),(.014,.018,.014),'Brass',m=8) for s in(-1,1)]
    for x0,z,c in((-.46,.10,'Rug2'),(-.46,-.10,'Rug3')):b.add(lambda p:boxy(p,(x0,.27,z),(.065,.032,.070),3),(x0-.09,.22,z-.09),(x0+.09,.32,z+.09),c,.0062,None,.3)
    for i in range(3):   # rolled rugs in front
        z=(i-1)*.085;y=.27+.0*i;b.add(lambda p:np.maximum(np.hypot(p[...,1]-y,p[...,2]-z)-.040,abs(p[...,0]-.38)-.085),(.27,y-.05,z-.05),(.49,y+.05,z+.05),('Rug','Rug2','Rug')[i],.0066,None,.28);b.add(lambda p:np.maximum(np.hypot(p[...,1]-y,p[...,2]-z)-.044,abs(abs(p[...,0]-.38)-.055)-.009),(.27,y-.06,z-.06),(.49,y+.06,z+.06),'Rug3',.0060,None,.3)
    P=[V(.60,.40,0),V(.74,.50,0),V(.76,.64,0),V(.66,.68,0),V(.62,.60,0),V(.67,.57,0)];rod(b,'Brass',P,[.050,.042,.030,.022,.015,.010],.0066);return b
def merchant():
    b=Bag();H=hull(b,Hull(L=1.46,W=.58,H=.26,D=.20,bow=.32,stern=.28,lean=.14,e=2.2,tip=.80),planks=.055,rr=.028);stripe(b,H,'Brass',.080,.012,.012);stripe(b,H,'Rail',.150,.026,.010)
    [b.ball(P+V(0,0,s*.004),(.017,.017,.008),'Brass',(0,0,s),m=10) for s in(-1,1) for x in np.linspace(-.52,.50,12) for P in [hugging(H,x,s*1.05,s*1.051,2,.012)[0]]]
    # a white tower with onion domes
    block(b,(-.50,.52,0),(.165,.150,.195),'Wall',9);block(b,(-.50,.675,0),(.190,.018,.220),'Brass',8);dome(b,'Dome','Brass',(-.50,.69,0),.165,.30)
    for s in(-1,1):window(b,(-.57,.54,s*.196),(0,0,s),.040);window(b,(-.43,.54,s*.196),(0,0,s),.040);block(b,(-.34,.74,s*.185),(.028,.060,.028),'Wall',7);dome(b,'Dome','Brass',(-.34,.79,s*.185),.042,.085);block(b,(-.66,.74,s*.185),(.028,.060,.028),'Wall',7);dome(b,'Dome','Brass',(-.66,.79,s*.185),.042,.085)
    window(b,(-.333,.54,.075),(1,0,0),.036);b.add(lambda p:boxy(p,(-.334,.50,-.055),(.012,.090,.046),3),(-.36,.38,-.12),(-.30,.61,.01),'Trim',.0062,None,.3);window(b,(-.667,.54,0),(-1,0,0),.062,True);wheel(b,(-.23,.38,0),.050)
    for x,y0,L,r,h,k in((-.04,.60,1.02,.80,1.24,.18),(.44,.62,.72,.56,1.02,.13)):rod(b,'Mast',[V(x,.10,0),V(x-.04,h,0)],[.034,.018],.0068);yard(b,'Sail',x-.03,y0,L,r,k,(lambda yy,r:lambda p:abs((p[...,1]-yy-r*.20))-.050)(y0,r));flag(b,'Flag',x-.04,h+.02,.17)
    # crates of spices, camel head at the bow
    for x,z,c in((.16,-.09,'Red'),(.24,.07,'Rug3'),(.10,.09,'Gem')):o=V(x,.225,z);b.add(lambda p:np.maximum(boxy(p,o,(.048,.042,.048),9),-boxy(p,o+V(0,.03,0),(.038,.042,.038),9)),o-.07,o+.07,'Trim',.0062,None,.3);b.ball(o+V(0,.030,0),(.040,.036,.040),c,(0,1,0))
    k=V(1.02,.68,0);b.add(lambda p:sm(.03,cone(p,(.72,.40,0),(.86,.42,0),.062,.056),cone(p,(.86,.42,0),(.96,.64,0),.056,.046),ell(p,k,(.068,.054,.048)),ell(p,k+V(.070,-.018,0),(.050,.036,.038))),(.62,.30,-.08),(1.18,.78,.08),'Camel',.0066,None,.28)
    for s in(-1,1):b.ball(k+V(.022,.022,s*.044),(.012,.015,.007),'Dark',(0,0,s));fin(b,'Camel',k+V(-.040,.035,s*.030),k+V(-.055,.095,s*.050),.016,.010,(1,0,0),.7);b.ball(k+V(.112,-.008,s*.016),(.006,.005,.005),'Dark',m=8)
    rod(b,'Rug',[k+V(.045+.0*t,-.012+.050*C(t),.048*S(t)) for t in np.linspace(0,2*np.pi,17)],.0085,.0056);rod(b,'Rug',[V(.915,.54,0)+V(-.024*C(t),.052*C(t),.057*S(t)) for t in np.linspace(0,2*np.pi,17)],.012,.0058);b.ball((.965,.505,0),(.020,.024,.018),'Brass')
    for s in(-1,1):[cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.03),s,.034,.13) for q0 in(-.16,.04,.24)]
    return b
def barge():
    b=Bag();H=hull(b,Hull(L=1.44,W=.64,H=.28,D=.19,bow=.30,stern=.34,lean=.12,e=2.5,tip=.74),planks=.9,rr=.034)
    for i,c in enumerate(('Blue','Red','Blue')):stripe(b,H,c,.085+.075*i,.022,.011)
    oars(b,H,np.linspace(-.36,.26,6),.32,'Brass',.02,.09)
    # lotus flower at the stern
    P=[V(-.74,.56,0),V(-.86,.74,0),V(-.84,.94,0),V(-.72,1.02,0)];rod(b,'Brass',P,[.060,.050,.042,.045],.0070);[fin(b,('Blue','Sail')[i%2],P[-1]+V(.0,-.01,0),P[-1]+V(.17,.02+.10*C(a),.13*S(a)),.034,.012,(-.2,1,.1),.6) for i,a in enumerate(np.linspace(0,2*np.pi,9)[:-1])]
    # throne under a golden canopy
    for i in range(2):block(b,(-.40,.33+i*.045,0),(.235-i*.035,.026,.245-i*.03),('Wall','Brass')[i],10)
    for s in(-1,1):
        for x in(-.58,-.22):rod(b,('Blue'),[V(x,.38,s*.195),V(x,.80,s*.195)],.021,.0066);[rod(b,'Brass',[V(x,y-.010,s*.195),V(x,y+.010,s*.195)],.027,.0060) for y in(.42,.52,.62,.72)];[fin(b,'Gem',(x,.77,s*.195),(x+C(a)*.045,.85,s*.195+S(a)*.045),.018,.008,(C(a),0,S(a)),.6) for a in np.arange(5)*1.257]
    block(b,(-.40,.86,0),(.235,.024,.240),'Brass',10);block(b,(-.40,.895,0),(.255,.016,.260),'Blue',10);[b.ball((-.40+(i-3)*.068,.935,s*.235),(.022,.030,.012),'Red' if i%2 else 'Gem',(0,0,s),m=12) for i in range(7) for s in(-1,1)];b.ball((-.40,.935,0),(.110,.050,.110),'Brass',(0,1,0))
    block(b,(-.46,.46,0),(.060,.060,.075),'Brass',7);block(b,(-.515,.57,0),(.018,.130,.075),'Brass',7);b.ball((-.505,.72,0),(.020,.045,.045),'Red',(1,0,0))
    # sphinx at the bow
    k=V(.72,.62,0);b.add(lambda p:sm(.03,ell(p,(.50,.47,0),(.170,.070,.085)),cone(p,(.60,.48,0),(.70,.58,0),.070,.062),ell(p,k+V(0,.045,0),(.066,.082,.062))),(.30,.36,-.12),(.84,.78,.12),'Skin3',.0070,None,.28);[rod(b,'Skin3',[V(.58,.45,s*.050),V(.76,.435,s*.052),V(.83,.440,s*.052)],[.036,.028,.030],.0062) for s in(-1,1)]
    b.add(lambda p:cut(sm(.02,ell(p,k+V(-.012,.055,0),(.084,.092,.090)),np.maximum(boxy(p,k+V(-.025,-.045,0),(.040,.085,.115),3),-9)),ell(p,k+V(.075,.030,0),(.075,.070,.050)),.006),k-V(.11,.15,.14),k+V(.10,.17,.14),'Blue',.0066,None,.28);b.add(lambda p:np.maximum(cut(sm(.02,ell(p,k+V(-.012,.055,0),(.0875,.0955,.0935)),boxy(p,k+V(-.025,-.045,0),(.0435,.0885,.1185),3)),ell(p,k+V(.075,.030,0),(.078,.073,.053)),.004),(abs(((p[...,1]/.034)%1)-.5)-.25)*.034),k-V(.12,.15,.14),k+V(.11,.17,.14),'Brass',.0060,None,.32)
    for s in(-1,1):b.ball(k+V(.060,.052,s*.026),(.008,.010,.014),'White',(1,0,s*.3));b.ball(k+V(.067,.052,s*.027),(.005,.008,.008),'Dark',(1,0,s*.3),m=8)
    rod(b,'Dark',[k+V(.064,.006,-.016),k+V(.067,.003,0),k+V(.064,.006,.016)],.004,.0045);rod(b,'Blue',[k+V(.055,-.030,0),k+V(.066,-.075,0)],[.012,.015],.0056)
    x=.18;rod(b,'Mast',[V(x,.12,0),V(x,1.40,0)],[.038,.022],.0070);sail(b,'Sail',x+.04,.62,.56,.84,.17,.88,.013,sun(1.4,16),sq=7);[rod(b,'Brass',[V(x+.02,y,-.44),V(x+.02,y,.44)],.020,.0066) for y in(.61,1.20)];[b.ball((x+.02,y,s*.45),(.028,)*3,'Blue') for y in(.61,1.20) for s in(-1,1)];b.ball((x,1.44,0),(.050,)*3,'Red');flag(b,'Flag',x,1.37,.20)
    for s in(-1,1):[cannon(b,q0,H.top(np.array(q0))-.005,s*(H.wide(np.array(q0))-.03),s,.038,.15) for q0 in(-.06,.10)];pot(b,(.34,.27,s*.10),.95,'Brass','Gem')
    return b
def scarab():
    b=Bag();H=hull(b,Hull(L=1.12,W=.62,H=.34,D=.04,bow=.08,stern=.16,lean=.06,e=2.7,tip=.58),planks=.060,rr=.032,deckd=.09);stripe(b,H,'Gem',.085,.014,.013)
    b.add(lambda p:sm(.06,ell(p,(-.04,.06,0),(.80,.245,.45)),ell(p,(.60,.13,0),(.255,.205,.32)))-.0055*np.cos(p[...,0]*42)*np.clip(-(p[...,0]-.40)*6,0,1),(-.90,-.21,-.49),(.90,.38,.49),'Shell3',.0104,None,.26)
    k=V(.90,.20,0);b.add(lambda p:sm(.05,ell(p,k,(.165,.150,.200)),boxy(p,k+V(.120,-.035,0),(.085,.040,.150),2.6)),k-V(.20,.18,.23),k+V(.24,.19,.23),'Shell3',.0084,None,.27)
    H0=[k+V(.05,.12,0),k+V(.12,.27,0),k+V(.26,.38,0),k+V(.42,.40,0)];rod(b,'Horn2',H0,[.060,.046,.034,.012],.0070)
    for s in(-1,1):
        d=V(.62,.25,s*.75);d/=np.linalg.norm(d);o=k+V(.060,.065,s*.150);b.ball(o,(.060,)*3,'White',m=22);b.ball(o+d*.036,(.033,.038,.033),'Dark',d,m=16);b.ball(o+d*.062+V(0,.015,0),(.010,)*3,'White',m=8);rod(b,'Horn2',[k+V(.150,-.045,s*.085),k+V(.270,-.040,s*.120),k+V(.330,-.035,s*.060)],[.030,.024,.008],.0062)
        rod(b,'Horn2',[k+V(.11,.09,s*.09),k+V(.20,.18,s*.18),k+V(.30,.20,s*.23)],[.011,.009,.010],.0058);[fin(b,'Horn2',k+V(.29,.20,s*.225),k+V(.35+.01*i,.20+.045*(i-1),s*(.25+.02*i)),.014,.008,(0,.3,1),.6) for i in range(3)]
        for i,(x0,dx) in enumerate(((.46,.20),(.06,.02),(-.34,-.18))):
            Q=[V(x0,.06,s*.36),V(x0+dx*.5,.20,s*.62),V(x0+dx,-.04,s*.80),V(x0+dx*1.6,-.09,s*.84)];rod(b,'Horn2',Q,[.052,.044,.030,.012],.0068);[fire(b,'Horn2',Q[1]*(1-t)+Q[2]*t,Q[1]*(1-t)+Q[2]*t+V(.02,.02,s*.055),.013,g=.0058) for t in(.35,.65)]
        # wing cases open like sails, thin wings behind them
        A=V(.20,.36,s*.29);T=V(-.40,1.42,s*.80);ax0=(T-A)/np.linalg.norm(T-A);nn=np.cross(ax0,V(0,0,s*1.))*1.0;nn=V(.72,.20,-s*.60);nn/=np.linalg.norm(nn);fin(b,'Shell3',A,T,.265,.020,nn,.50,-.10,.0100,.26);w2=np.cross(ax0,nn);fin(b,'Horn2',A+nn*.0,T,.030,.034,nn,.4,-.10,.0074)
        for q in(-.52,.52):rod(b,'Gem',[A+(T-A)*t+w2*q*.265*np.sin(np.clip(t*.93+.05,0,1)*np.pi)**.5-nn*.10*4*t*(1-t)*1.0+nn*.022*0 for t in np.linspace(.10,.90,12)],.020,.0066)
        fin(b,'Wing2',V(-.06,.36,s*.26),V(-.92,1.00,s*.66),.150,.009,(.45,.35,-s*.8),.5,-.04,.0082);[rod(b,'Horn2',[V(-.06,.36,s*.26),V(-.92,1.00,s*.66)*.93+V(-.06,.36,s*.26)*.07+V(.10*q,.12*q,0)],[.010,.005],.0058) for q in(-1,0,1)]
        [cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.02),s,.040,.15) for q0 in(-.26,-.04)]
    # it rolls the sun in front of it
    o=V(1.36,.22,0);b.ball(o,(.150,)*3,'Glow',m=30);rod(b,'Brass',[o+V(.158*C(t),.158*S(t),0) for t in np.linspace(0,2*np.pi,29)],.013,.0064);rod(b,'Brass',[o+V(0,.158*C(t),.158*S(t)) for t in np.linspace(0,2*np.pi,29)],.013,.0064)
    block(b,(-.40,.44,0),(.130,.070,.165),'Wall',10);dome(b,'Dome','Brass',(-.40,.51,0),.145,.25);[window(b,(-.40,.45,s*.166),(0,0,s),.036,True) for s in(-1,1)];window(b,(-.268,.45,0),(1,0,0),.036,True)
    x=.10;rod(b,'Mast',[V(x,.22,0),V(x,1.30,0)],[.036,.022],.0070);sail(b,'Sail',x+.035,.66,.44,.56,.12,.86,.012,sun(1.0,14),sq=7);[rod(b,'Brass',[V(x+.02,y,-.30),V(x+.02,y,.30)],.017,.0064) for y in(.65,1.11)];b.ball((x,1.34,0),(.040,)*3,'Red');flag(b,'Flag',x,1.27,.18);wheel(b,(-.12,.44,0),.052);pot(b,(.28,.37,-.10),.9);pot(b,(.34,.37,.02),.9,'Brass','Gem');return b
one=lambda x,y,z,w,t=1.3:('desert','starter','Quiff','Happy','#d99a6c','#3b2a22',x,y,z,t,w)
two=lambda x,y,z,w,t=1.3,k='nomad':('desert',k,'Side sweep','Smirk','#a96b42','#1f1a1c',x,y,z,t,w)
SHIPS=[('starter','Reed Boat','Bundles of river reeds tied together with rope.',(1,1,1,1),.74,reed,D,[one(-.24,.055,.0,.30)]),
 ('rug','Rug Dhow','A round trading boat with a striped sail, a rug tent and rugs over the sides.',(4,2,4,3),.92,rugdhow,D,[two(-.24,.19,.08,.24),one(.24,.19,.16,.23)]),
 ('merchant','Spice Trader','Tall slanted sails, a white tower with blue domes, and a camel at the front.',(4,6,6,5),1.0,merchant,{**D,'Hull':'#8a4f2a','Camel':'#c08a52'},[two(-.25,.205,.10,.20,k='guard'),one(.02,.18,.0,.20)]),
 ('barge',"Pharaoh's Barge",'A golden throne ship with rows of oars, a lotus stern and a sphinx at the front.',(7,7,6,8),1.1,barge,{**D,'Hull':'#f0c24a','Rail':'#2a4fa0','Mast':'#c98a35'},[two(-.445,.525,0,.19,k='pharaoh'),one(.0,.215,.0,.20)]),
 ('scarab','Golden Scarab','A giant golden beetle that rolls the sun ahead of it. Its wings open as sails.',(10,9,10,10),1.12,scarab,{**D,'Shell3':'#e8a92a','Horn2':'#3a2f4a','Wing2':'#8fe0e8','Hull':'#7a4a28','Rail':'#2f9c94','Gem':'#2fb8a8'},[two(-.12,.265,.11,.19,k='jackal'),one(.22,.26,.0,.19)])]
if __name__=='__main__':publish_ships(SHIPS,'desert')
