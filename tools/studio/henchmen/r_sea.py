from kit import *
def fin(m,par,cols,s,F,bones=('wL1','wL2'),r=.055,e=.25):
    if bones[0] not in[b[0] for b in m.B]:
        m.bone(bones[0],par,s)
        if len(bones)>1:m.bone(bones[1],bones[0],(V(*F[1][1])+V(*s))/2)
    for f in F:m.horn(list(bones),f,r,cols[0],cols[2],gloss=.4)
    for i in range(len(F)-1):membrane(m,(cols[1],cols[2]),F[i:i+2],list(bones),edge=e)
@hench('sea',5.0,arch='fish')
def thornpuffer():
    T,U,D,O='#1f7a6a','#d8c890','#0a2c30','#ff7a2a'
    m=fish('thornpuffer',T,U,c=(0,2.05,0),r=(1.2,1.2,1.2),tail=.75,pat=('wart',.05,5),jaw=(0,1.75,.7))
    g=np.random.default_rng(2)
    for i in range(120):
        u=1-2*(i+.5)/120;a=i*2.39996;q=math.sqrt(1-u*u);d=V(q*math.sin(a),u,q*math.cos(a))
        if d[2]>.62 and abs(d[0])<.72 and -.55<d[1]<.62:continue
        p=V(0,2.05,.1)+d*V(1.18,1.18,1.02);l=.34+.24*(i%3==0);m.e('chest',p,(.09,.09,.09),D,.06,pat=('none',0,1),one=True) if i%2 else None;m.horn('chest',[p-d*.1,p+d*l*.55,p+d*l],.075,D if u>-.2 else '#8a7a4a',O,n=4,seg=6,gloss=.8,one=True)
    # a small skull inside a swollen body: heavy lips, plates for teeth
    m.e('head',(0,2.05,.95),(.62,.5,.42),T,.2);m.e('head',(0,1.98,1.35),(.46,.13,.18),'#5a2a3a',.06,pat=('wrinkle',.02,6));m.cut('head',(0,1.8,1.3),(.42,.13,.34),'#4a0c18',.04);m.e('jaw',(0,1.62,1.2),(.45,.13,.28),'#5a2a3a',.06,pat=('wrinkle',.02,6))
    for x in(.11,.3):m.horn('head',[(x,1.95,1.42-.3*x),(x*1.02,1.78,1.48-.3*x),(x*.98,1.64,1.42-.3*x)],.11,'#e8dcb8','#8a7a4a',flat=.4,wide=(1,0,0),prof=(1,1,.75),end=.7,n=5,gloss=.8);m.horn('jaw',[(x,1.64,1.38-.3*x),(x*1.02,1.76,1.43-.3*x),(x,1.88,1.38-.3*x)],.1,'#e8dcb8','#8a7a4a',flat=.4,wide=(1,0,0),prof=(1,.9,.4),n=5,gloss=.8)
    m.e('head',(.5,2.42,.98),(.3,.28,.28),T,.12);m.eye('head',(.55,2.43,1.1),.21,'double','#ffe04a','#100804',yaw=34,glow=.95,lid=D,tilt=30,cover=.5)
    F=[[(1.1,2.3,.1),(1.5,2.55,-.05),(1.85,2.65,-.4)],[(1.15,2.05,.1),(1.65,2.1,-.1),(2.05,2.05,-.5)],[(1.1,1.8,.1),(1.5,1.65,-.1),(1.8,1.45,-.45)]];fin(m,'chest',(D,T,O),(1.1,2.05,.1),F)
    t=m.T[2];K=[[t,t+V(0,.45,-.35),t+V(0,.85,-.8)],[t,t+V(0,.05,-.45),t+V(0,.05,-.8)],[t,t+V(0,-.4,-.35),t+V(0,-.75,-.75)]]
    for f in K:m.horn('tail3',f,.06,D,O,one=True)
    for i in(0,1):membrane(m,(T,O),K[i:i+2],['tail3'])
    m.paint=spots('#06201f',2.2,1,.3,.8,lo=1.9);return m.build()
@hench('sea',6,arch='serpent')
def electriceel():
    N,U,D,E='#2a2c4a','#7a7a9a','#0c0e1e','#5affff'
    m=serpent('electriceel',N,P=way([(1.3,1.0,-2.9),(-.3,.75,-2.7),(-1.3,.85,-1.7),(-.3,1.1,-.9),(.95,1.35,-.75),(.95,1.85,.05),(-.05,2.25,.2),(0,2.7,.75)]),R=[.04,.2,.3,.38,.44,.46,.44,.42],n=tails(),pat=('wrinkle',.012,4),k=.08,col2='#3a3c60')
    H=V(0,2.8,1.05);m.e('head',H,(.46,.36,.55),N,.15);m.e('head',H+V(0,-.02,.5),(.36,.22,.32),N,.12);m.cut('head',H+V(0,-.2,.5),(.42,.09,.52),'#1a4a6a',.03);m.e('jaw',H+V(0,-.36,.42),(.4,.12,.5),U,.05);m.bone('barb','jaw',H+V(0,-.45,.6))
    # rows of glass needles, blind white eyes, organs that light up along the jaw
    m.teeth('head',H+V(0,-.12,.45),.38,.5,-105,105,19,.2,-1,.02,'#d8ffff',.6,.2,E);m.teeth('jaw',H+V(0,-.28,.44),.36,.48,-100,100,18,.2,1,.02,'#d8ffff',.6,.2,E);m.eye('head',H+V(.33,.14,.38),.09,'void',E,'#c8d8e0',yaw=46,glow=1,lid=D,tilt=28)
    for i in range(5):m.eye('jaw',H+V(.3-.015*i,-.36,.7-.2*i),.045,'full',E,yaw=70,glow=1)
    m.horn('head',[H+V(.4,.05,-.1),H+V(.8,.2,-.35),H+V(1.05,.05,-.75)],.24,'#6a4aa0',E,flat=.15,wide=(0,1,0),prof=(.7,1,.6,.03));m.horn('head',[H+V(.38,-.1,-.15),H+V(.7,-.2,-.45),H+V(.8,-.4,-.8)],.18,'#6a4aa0',E,flat=.15,wide=(0,1,0),prof=(.7,1,.6,.03));m.horn('jaw',[H+V(.12,-.45,.65),H+V(.2,-.8,.85),H+V(.1,-1.1,.8)],.03,U,E,glow=.6)
    L=spline(way([(1.3,1.0,-2.9),(-.3,.75,-2.7),(-1.3,.85,-1.7),(-.3,1.1,-.9),(.95,1.35,-.75),(.95,1.85,.05),(-.05,2.25,.2),(0,2.7,.75)]),40);nm=[f'tail{i}' for i in range(tails(),0,-1)]+['hips','spine','chest','neck']
    for i in range(2,38):
        r=np.interp(i/39,np.linspace(0,1,8),[.04,.2,.3,.38,.44,.46,.44,.42]);T=L[i+1]-L[i-1];T/=np.linalg.norm(T);sd=np.cross(T,V(0,1,0));sd/=np.linalg.norm(sd);up=np.cross(sd,T);b=nm[min(len(nm)-1,i*len(nm)//40)];h=.3+.12*math.sin(i*1.7);m.horn(b,[L[i]+up*r*.9,L[i]+up*(r+h*.6)-T*.06,L[i]+up*(r+h)-T*.2],.13,'#6a4aa0',E,flat=.18,wide=T,one=True,n=4,seg=5)
        if i%2==0:
            for s in(-1,1):o=sd*s*.86+up*.32;m.horn(b,[L[i]+o*r*.9,L[i]+o*(r+.05)],.075*min(1,r*3),E,'#fff',glow=1,n=3,seg=7,end=.5,one=True)
        if i%6==3:
            for s in(-1,1):q=L[i]+up*r;m.horn(b,[q,q+sd*s*.25+up*.2,q+sd*s*.2+up*.35,q+sd*s*.5+up*.65],.03,E,'#fff',glow=1,n=4,seg=4,one=True)
    m.e('chest',(0,2.05,.25),(.34,.5,.3),N,.2);s,e,w=V(.35,2.25,.4),V(.85,1.95,.75),V(1.05,1.75,1.25);m.bone('wL1','chest',s);m.bone('wL2','wL1',e);m.horn(['wL1','wL2'],[s,e,w],.3,'#6a4aa0',E,flat=.12,wide=(0,1,-.5),prof=(.4,1,.8,.04),n=8);return m.build()
@hench('sea',5.8,arch='bug')
def snappingcrab():
    R,U,D,B='#b0381c','#e0a878','#3a0e0c','#5a6a4a'
    a=((.9,1.25,.55),(1.95,1.5,.55),(1.9,1.5,1.35));m=bug('snappingcrab',R,U,body=(1.2,-.1,1.25,.62,.85),chest=(1.2,.35,.8),head=(1.4,.75),legs=4,reach=1.5,lr=(.2,.15,.07),knee=.55,arm=a,pat=('wart',.05,6),lz=(.5,-.75))
    m.e('hips',(0,1.5,-.1),(1.3,.42,.88),R,.1,pat=('rock',.05,4));m.tube(['aL1','aL2'],a,[.27,.22,.28],R,.12)
    # one claw is a hammer, the other a pair of shears
    pincer(m,V(*a[2])+V(0,0,-.05),1.25,.55,'#c84a20',D,yaw=-.55,open=.55);q=V(-1.75,1.5,2.0);m.e('aR3',q,(.52,.5,.6),'#c84a20',.2,one=True,pat=('rock',.08,4))
    for i in range(7):a_=i*.9;d=V(math.sin(a_)*.8,math.cos(a_)*.8,.5);m.horn('aR3',[q+d*.42,q+d*.62,q+d*.8],.13,D,'#e8c890',one=True,n=4,seg=6)
    # the front of the shell is a face: hollow, barnacled, with a grinder for a mouth
    m.e('head',(0,1.5,.72),(.72,.3,.26),R,.1);m.e('head',(.4,1.62,.88),(.3,.09,.14),D,.05,rt=(0,10,26));m.cut('head',(.38,1.48,.94),(.17,.09,.16),'#0a0404',.03,rt=(0,0,22));m.eye('head',(.38,1.47,.84),.065,'slit','#ff8a1a','#1a0400',yaw=14,glow=1);m.cut('head',(0,1.15,.95),(.4,.22,.2),'#2a0608',.04)
    for s,y,r in((1,1.26,.1),(1,1.08,.09)):m.horn('head' if y>1.2 else 'jaw',[(.42,y,.9),(.3,y-.04,1.12),(.04,y-.06,1.1)],r,U,D,n=8,gloss=.7)
    for i in range(6):x=-.25+.1*i;m.horn('head',[(x,1.32,.95),(x,1.1,1.0),(x,.98,.94)],.035,'#f0e0c0',one=True,n=4);m.horn('jaw',[(x,.94,.93),(x,1.08,.98)],.032,'#f0e0c0',one=True,n=4)
    for x in(.24,.52):m.tube(['head'],[(x,1.72,.72),(x*1.15,2.05,.82),(x*1.2,2.25,.9)],[.08,.06,.07],R,.04);m.eye('head',(x*1.2,2.3,.92),.1,'round','#ffd03a','#0a0402',yaw=x*60,glow=1,lid=D,tilt=24)
    for x,y,z,r in((.75,1.82,.2,.17),(.95,1.72,-.2,.13),(.5,1.9,-.2,.14),(-.2,1.95,.1,.2),(-.6,1.9,-.45,.15)):
        m.horn('hips',[(x,y-.08,z),(x*1.03,y+r*.9,z)],r,'#c8c0a8','#e8e4d8',end=.55,n=4,seg=8,one=True);m.horn('hips',[(x*1.02,y+r*.6,z),(x*1.03,y+r*1.0,z)],r*.4,'#1a1412',end=.8,n=3,one=True)
    for i in range(9):b=math.radians(-100+25*i);m.horn('hips',[(math.sin(b)*1.22,1.42,-.1+math.cos(b)*.8*(-1)),(math.sin(b)*1.5,1.55,-.1-math.cos(b)*1.0),(math.sin(b)*1.68,1.78,-.1-math.cos(b)*1.15)],.12,R,D,one=True)
    m.horn('hips',[(-.75,1.75,-.1),(-.95,2.5,-.2),(-.8,3.3,-.35)],.05,'#6a6e76',end=1,one=True,gloss=.8);m.horn('hips',[(-1.2,3.05,-.32),(-1.0,3.3,-.35),(-.8,3.42,-.36),(-.6,3.3,-.35),(-.4,3.0,-.32)],.07,'#6a6e76',prof=(.05,1,1.1,1,.05),one=True,n=11,gloss=.8);return m.build()
@hench('sea',5.0,arch='fish')
def lanternlurker():
    P,D,K='#3d2458','#170c26','#c04a8a'
    m=fish('lanternlurker',P,'#6b4a7a',c=(0,2.1,0),r=(1.0,1.05,1.3),pat=('wart',.05,5),jaw=(0,1.75,.2))
    m.e('head',(0,2.45,.75),(.85,.55,.62),P,.2);m.cut('head',(0,1.95,1.1),(.8,.42,.85),'#5a0f1c',.06);m.e('jaw',(0,1.52,.75),(.92,.3,.85),P,.08);m.e('jaw',(0,1.62,1.42),(.55,.16,.24),D,.12);m.e('jaw',(0,1.72,.7),(.45,.1,.5),'#7a1c30',.08)
    m.teeth('head',(0,2.3,.7),.72,.8,-88,88,15,.6,-1,.045,'#dfe8c8',.6,.12,'#8a9a6a');m.teeth('jaw',(0,1.72,.72),.78,.86,-88,88,14,.68,1,.05,'#dfe8c8',.6,.14,'#8a9a6a')
    m.eye('head',(.52,2.62,1.18),.15,'round','#d8f7ff','#0a0810',yaw=24,glow=.9,lid=D,tilt=32,cover=.5);m.eye('head',(.74,2.5,.95),.06,'full','#8affea',yaw=60);m.eye('head',(.7,2.74,.8),.045,'full','#8affea',yaw=60,pitch=20)
    m.bone('lure1','head',(0,2.95,.7));m.bone('lure2','lure1',(0,3.7,1.1));m.tube(['lure1','lure1','lure2'],[(0,2.9,.6),(0,3.6,.7),(0,4.0,1.3),(0,3.7,1.95),(0,3.42,2.1)],[.13,.08,.06,.05,.045],D,.05);m.eye('lure2',(0,3.25,2.12),.2,'full','#b8ffe9',glow=1,pitch=0,one=True)
    for i in range(6):a=i*1.047;m.horn('lure2',[(math.sin(a)*.1,3.2,2.12+math.cos(a)*.1),(math.sin(a)*.2,2.95,2.12+math.cos(a)*.2),(math.sin(a)*.12,2.7-.08*(i%2),2.12+math.cos(a)*.14)],.03,'#8affea','#2a8a9a',glow=.7,one=True,n=5,seg=5)
    F=[[(.85,2.1,.1),(1.5,2.4,-.3),(1.95,2.5,-.85)],[(.85,1.9,.0),(1.6,1.9,-.4),(2.15,1.8,-1.0)],[(.85,1.7,-.1),(1.45,1.45,-.4),(1.8,1.15,-.9)]];fin(m,'chest',(D,'#5b3478',K),(.85,1.9,.0),F)
    S=[[(0,2.95-.06*i,.35-.42*i),(0,3.45-.1*i,.05-.44*i),(0,3.75-.18*i,-.4-.46*i)] for i in range(4)]
    for f in S:m.horn('spine',f,.07,D,K)
    t=m.T[2];Q=[[t,t+V(0,.6,-.4),t+V(0,1.1,-1.0)],[t,t+V(0,.05,-.5),t+V(0,.05,-.95)],[t,t+V(0,-.5,-.4),t+V(0,-.95,-.95)]]
    for f in Q:m.horn('tail3',f,.07,D,K,one=True)
    for i in(0,1):membrane(m,('#5b3478',K),Q[i:i+2],['tail3'])
    return m.build()
@hench('sea',5.6,arch='fish')
def crownshark():
    B,U,D,Y='#33586e','#c8d4d8','#13242e','#e8b03a'
    m=fish('crownshark',B,U,c=(0,2.1,-.1),r=(.78,.82,1.55),tail=1.9,pat=('fur',.012,12),jaw=(0,1.8,.75))
    m.e('head',(0,2.2,1.15),(.62,.5,.75),B,.2);m.e('head',(0,2.24,1.78),(.36,.26,.42),B,.15);m.e('head',(0,1.98,1.25),(.5,.24,.6),U,.12);m.cut('head',(0,1.82,1.45),(.5,.2,.62),'#7a1420',.05);m.e('jaw',(0,1.56,1.2),(.46,.13,.6),U,.06)
    for r,l,z in((1,.2,0),(.86,.15,-.08)):m.teeth('head',(0,1.97,1.34+z),.46*r,.6*r,-100,100,15,l,-1,.042,'#f4f0e4',.15,.05);m.teeth('jaw',(0,1.66,1.3+z),.42*r,.56*r,-95,95,14,l,1,.04,'#f4f0e4',.15,.05)
    m.eye('head',(.48,2.3,1.55),.085,'void','#ffd04a','#020304',yaw=56,glow=1,lid=D,tilt=30,cover=.3)
    for i in range(5):m.cut('chest',(.72-.01*i,2.1,.55-.17*i),(.12,.34,.022),'#3a0c14',.015,rt=(0,0,-8))
    for a,b in(((.5,2.45,1.0),(.34,2.05,1.5)),((-.3,2.62,1.2),(-.5,2.2,1.45)),((-.55,2.4,.6),(-.45,2.7,.1))):c=(V(*a)+V(*b))/2;m.cut('head',c,(.03,.26,.12),'#c08a90',.015,rt=(0,0,-30 if a[0]>0 else 30),one=True)
    # the crown has grown into the skull; one jewel is an eye
    band(m,'head',(0,2.62,1.0),(.46,.46),.09,Y);
    for i in range(9):a=2*math.pi*i/9;x,z=math.sin(a),math.cos(a);m.horn('head',[(x*.44,2.64,1.0+z*.44),(x*.5,2.95,.98+z*.5),(x*.58,3.3-.16*(i%2),.92+z*.58)],.13,Y,'#fff0b0',flat=.5,wide=(z,0,-x),gloss=1,one=True)
    m.eye('head',(0,2.68,1.42),.085,'slit','#ff2a3a','#1a0004',pitch=10,glow=1,one=True);m.horn('head',[(.45,2.64,1.05),(.47,2.64,1.12)],.07,'#5affc8',glow=.6,end=.6,n=3)
    m.horn('spine',[(0,2.75,.1),(0,3.5,-.35),(0,3.95,-1.05)],.62,B,D,flat=.13,wide=(0,0,1),prof=(1,.75,.35,.03),n=11,seg=12);m.cut('spine',(0,3.2,-.75),(.2,.1,.2),D,.02)
    m.bone('wL1','chest',(.65,1.8,.25));m.bone('wL2','wL1',(1.3,1.5,-.1));m.horn(['wL1','wL2'],[(.55,1.85,.3),(1.4,1.5,-.05),(2.15,1.1,-.75)],.46,B,D,flat=.13,wide=(.4,0,1),prof=(1,.9,.6,.03),n=11,seg=12);t=m.T[2]
    m.horn('tail3',[t+V(0,-.05,.2),t+V(0,.75,-.45),t+V(0,1.6,-1.15)],.42,B,D,flat=.13,wide=(0,.3,1),prof=(.7,1,.7,.03),n=11,seg=10,one=True);m.horn('tail3',[t+V(0,.05,.2),t+V(0,-.5,-.3),t+V(0,-.95,-.75)],.32,B,D,flat=.13,wide=(0,-.3,1),prof=(.7,1,.6,.03),n=9,seg=10,one=True)
    for x,z,l in((.35,.0,.9),(-.4,-.4,.7)):m.horn('chest',[(x,2.75,z),(x*1.3,2.75+l*.6,z-.25),(x*1.45,2.75+l,z-.45)],.035,'#6a4a2a',end=1,one=True);m.horn('chest',[(x*1.45,2.72+l,z-.43),(x*1.6,2.98+l,z-.56)],.07,'#a8b0b8',one=True,gloss=1)
    return m.build()
