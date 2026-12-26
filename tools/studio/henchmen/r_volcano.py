from kit import *
@hench('volcano',5.2)
def cinderback():
    R,D,E,U='#6a2a1c','#1c1416','#ff6a1a','#b88a5a'
    m=quad('cinderback',R,U,hip=(1.4,-1.0,.68),chest=(1.55,.45,.82),mid=(1.5,-.25,.74),head=(1.5,1.45),neck=(.62,.48),front=(.62,.7),back=(.55,-1.05),leg=(.46,.36,.32),foot=.36,claw=0,pat=('fur',.05,6.5),tail=([(0,1.3,-1.6),(0,.95,-2.2),(0,.75,-2.8),(.1,.9,-3.3)],[.38,.27,.17,.04]))
    # overlapping plates of basalt, fire between them
    for i in range(7):z=1.0-.42*i;r=(.95+.14*math.sin(i*.55+.6));m.e('chest' if i<2 else 'spine' if i<4 else 'hips',(0,1.62-.02*i,z),(r,r*.98,.27),D,.03,rt=(-24,0,0),pat=('rock',.03,5));m.cut('spine',(0,1.0,z),(r*1.4,.35,.4),R,.1) if 0 else None
    for i in range(6):
        z=.95-.42*i
        for x in(.0,.42,.76):h=.42-.12*x;y=2.5-.42*x**2-.03*i;m.horn('chest' if i<2 else 'spine' if i<4 else 'hips',[(x,y-.12,z),(x*1.15,y+h*.55,z-.2),(x*1.28,y+h,z-.5)],.14,D,E,seg=6,glow=.0)
    for b,p in(('fL3',m.FF),('bL3',m.BF)):m.claws(b,p+V(0,-.02,.34),4,.5,.09,.5,D,E,fan=.15,up=.1)
    # a bear's skull with a furnace for a throat
    m.e('head',(0,1.62,1.5),(.48,.42,.46),R,.14);m.tube(['head'],[(0,1.55,1.75),(0,1.45,2.2)],[.27,.2],U,.1,one=True);m.e('head',(0,1.53,2.38),(.14,.1,.08),'#0c0606',.03,pat=('none',0,1));m.cut('head',(0,1.3,1.98),(.24,.11,.42),'#ff7a1a',.03);m.e('jaw',(0,1.13,1.9),(.22,.1,.42),R,.05);m.teeth('head',(0,1.38,1.95),.2,.4,-100,100,9,.15,-1,.04,'#2a2020',.4,.1,'#e8a050');m.teeth('jaw',(0,1.2,1.92),.18,.38,-95,95,8,.13,1,.036,'#2a2020',.4,.1,'#e8a050');m.horn('head',[(.15,1.42,2.25),(.17,1.18,2.32),(.15,.98,2.26)],.055,'#e8d0a0')
    m.eye('head',(.26,1.76,1.86),.075,'void','#ffe07a','#0a0404',yaw=22,glow=1,lid=D,tilt=30);m.e('head',(.26,1.68,1.9),(.16,.14,.1),'#2a1210',.05)
    m.horn('head',[(.38,1.92,1.3),(.55,2.12,1.2),(.52,2.25,1.05)],.17,R,D,flat=.5,wide=(1,0,0),prof=(1,1,.6,.1));
    for i in range(3):m.cut('head',(.2-.12*i,1.95-.05*i,1.7),(.03,.03,.2),E,.01,rt=(0,-20,0),one=True)
    m.paint=veins(E,2.5,.05,1,only=lambda P:(P[:,1]>1.25)*(P[:,2]<1.05));return m.build()
@hench('volcano',5.2)
def tongs():
    R,D,I,E='#a82a1a','#2a1614','#4a4a54','#ff9a2a'
    m=biped('tongs',R,'#c8442a',hip=1.2,sh=2.15,wide=.82,chest=.76,waist=.6,head=(0,2.5,.5),neck=.42,arm=(.38,.32,.36),reach=(.62,.68),hand=.32,leg=(.36,.26,.24),stance=.48,hunch=.38,pat=('wrinkle',.015,4),foot=.5,tail=([(0,1.1,-.45),(.1,.7,-1.0),(-.1,.5,-1.6),(.2,.9,-2.1)],[.17,.11,.08,.05]))
    m.horn('tail4',[(.2,.88,-2.05),(.28,1.2,-2.3),(.3,1.6,-2.35)],.2,D,E,flat=.3,wide=(1,0,0),prof=(.4,1,.03),one=True)
    m.e('head',(0,2.58,.56),(.42,.4,.4),R,.14);m.e('head',(0,2.52,.98),(.1,.13,.14),R,.05);m.horn('head',[(0,2.6,.92),(0,2.56,1.22),(0,2.4,1.25)],.1,R,D);m.cut('head',(0,2.28,.84),(.3,.08,.2),'#3a0808',.03);m.e('jaw',(0,2.12,.74),(.36,.14,.28),R,.06);m.e('jaw',(0,2.06,.98),(.16,.12,.12),R,.08)
    m.teeth('head',(0,2.32,.76),.27,.24,-75,75,9,.08,-1,.028,'#d8c8a0',.1);m.teeth('jaw',(0,2.22,.76),.27,.24,-75,75,9,.08,1,.028,'#d8c8a0',.1);m.horn('jaw',[(.2,2.2,.95),(.25,2.42,1.03),(.22,2.58,.98)],.05,'#d8c8a0')
    # smith's goggles: two burning lenses bolted on
    for x in(.2,):
        m.horn('head',[(x,2.68,.84),(x*1.15,2.69,1.06)],.18,'#b8862a',None,end=1,prof=(1,1),n=4,seg=16,gloss=.9);m.eye('head',(x*1.16,2.69,.98),.145,'swirl','#ffb52a','#d8380a',yaw=8,glow=1)
    m.horn('head',[(.38,2.7,.75),(.44,2.72,.45),(.36,2.72,.15)],.06,D,end=1,flat=.4,wide=(0,1,0));m.e('head',(.3,2.93,.86),(.2,.06,.1),D,.03,rt=(0,0,24))
    m.horn('head',[(.24,2.9,.5),(.5,3.3,.35),(.42,3.8,.45),(.15,4.05,.75)],.15,D,E,ridge=9,n=15,gloss=.6);m.horn('head',[(.4,2.62,.45),(.78,2.72,.3),(1.05,2.95,.15)],.14,R,D,flat=.35,wide=(0,1,.2),prof=(.8,1,.6,.03))
    for i in range(7):a=math.radians(-60+20*i);m.horn('jaw',[(math.sin(a)*.26,2.05,.75+.22*math.cos(a)),(math.sin(a)*.34,1.75,.85+.26*math.cos(a)),(math.sin(a)*.2,1.42-.12*(i%2),.85+.2*math.cos(a))],.07,'#ff8a1a','#ffe08a',glow=.8,one=True)
    # a leather apron, scorched, and a hammer too big for anyone else
    m.e('chest',(0,1.75,.62),(.5,.5,.22),'#3a2418',.05,pat=('wrinkle',.02,4));m.horn('hips',[(0,1.45,.62),(0,.95,.72),(0,.42,.62)],.5,'#3a2418','#1a0e0a',flat=.1,wide=(1,0,0),prof=(1,1.05,.9),end=.9,n=8,seg=12,one=True);band(m,'hips',(0,1.28,.02),(.64,.58),.09,D,n=9,stud='#b8862a');shards(m,'aL1',[(m.S[0]+.1,m.S[1]+.2,.2,.25,.4,0),(m.S[0]+.2,m.S[1]+.1,.0,.4,.25,-.05)],I,'#a8b0b8',.12,6)
    m.e('aL1',m.S+V(.08,.1,0),(.46,.28,.44),I,.03,pat=('plate',.03,4));w=m.W+V(0,-.2,.12);m.horn('aL3',[w+V(0,-.9,-.25),w+V(0,.4,.15),w+V(0,1.75,.55)],.075,'#5a3a20',None,end=1,prof=(1,1),n=8,gloss=.2,one=True)
    h=w+V(0,1.85,.58);m.e('aL3',h,(.36,.34,.72),I,.03,pat=('plate',.03,4),rt=(-16,0,0),one=True)
    for s in(-1,1):q=h+V(0,-.2*s*-1*.28*0+.2*s*.28*3.6*.28,.7*s);m.e('aL3',q,(.44,.42,.12),'#6a6a76',.03,pat=('none',0,1),rt=(-16,0,0),one=True);m.e('aL3',q+V(0,.0,.12*s),(.36,.34,.06),'#ff7a1a',.02,pat=('none',0,1),rt=(-16,0,0),one=True)
    fingers(m,'aL3',m.W+V(0,-.12,.1),4,.22,.085,R,cl=.16,fan=.12);m.paint=lambda P,N,C:(C,((C[:,0]>.7)&(C[:,1]>.08)&(P[:,0]>.5))*.9);return m.build()
@hench('volcano',6.6)
def kilnguard():
    K,D,E='#3a3440','#16121a','#ff6a14'
    m=biped('kilnguard',K,'#4a424e',hip=1.25,sh=2.4,wide=1.02,chest=.92,waist=.62,head=(0,2.62,.4),neck=.5,arm=(.42,.38,.5),reach=(.75,.85),hand=.5,leg=(.46,.4,.42),stance=.56,hunch=.25,pat=('rock',.06,3.6),foot=.6,claw=False)
    m.e('aL1',m.S+V(.12,.16,0),(.6,.42,.56),D,.05,pat=('rock',.09,3));m.e('aL2',m.E*.3+m.W*.7,(.46,.52,.46),D,.06,pat=('rock',.08,3));m.e('aL3',m.W+V(0,-.35,.1),(.52,.46,.5),K,.06,pat=('rock',.06,3.4))
    for i in range(4):m.e('aL3',m.W+V(-.3+.2*i,-.5,.5),(.12,.19,.15),D,.03,pat=('none',0,1));m.horn('aL3',[m.W+V(-.3+.2*i,-.42,.58),m.W+V(-.3+.2*i,-.42,.8)],.08,E,'#ffd07a',glow=.9,n=4)
    # a kiln door for a chest
    m.cut('chest',(0,1.95,.95),(.42,.42,.4),'#ff8a1a',.03);m.horn('chest',[(math.sin(t)*.46,1.95+math.cos(t)*.46,.98) for t in np.linspace(0,6.283,19)],.075,'#8a6a3a',None,end=1,prof=(1,1),n=26,gloss=.8,one=True)
    for i in range(4):x=-.27+.18*i;m.horn('chest',[(x,1.54,1.0),(x,1.95,1.06),(x,2.36,1.0)],.045,'#1a1418',None,end=1,prof=(1,1),n=5,one=True)
    # a head like an anvil: no neck, no lips, a visor split by three burning slots
    m.e('head',(0,2.78,.42),(.44,.4,.44),K,.08);m.e('head',(0,3.0,.42),(.56,.16,.52),D,.05);m.e('head',(0,2.72,.8),(.34,.34,.12),D,.04,pat=('none',0,1));m.e('jaw',(0,2.42,.62),(.48,.17,.36),D,.05,pat=('rock',.04,4))
    for x,r in((.17,18),):m.cut('head',(x,2.82,.93),(.15,.035,.12),'#ffb02a',.015,rt=(0,0,r))
    m.cut('head',(0,2.6,.93),(.03,.17,.12),'#ffb02a',.015);m.eye('head',(.17,2.82,.83),.05,'full','#ffe08a',glow=1);
    for i in range(5):x=-.32+.16*i;m.horn('jaw',[(x,2.48,.9-.5*x*x),(x*1.08,2.66,.98-.5*x*x),(x*1.05,2.8-.12*abs(x),.94-.5*x*x)],.085,D,'#6a5a5a',seg=5,one=True,n=5)
    m.horn('head',[(.4,3.0,.4),(.85,3.15,.35),(1.05,3.55,.25),(.95,3.95,.35)],.2,D,E,seg=6,n=9,glow=.0,ridge=4);spikes(m,'chest',(.35,2.95,-.2),(1.15,2.7,-.15),4,.5,.16,D,E,seg=5,back=.3)
    band(m,'hips',(0,1.4,.02),(.7,.6),.12,'#8a6a3a',n=7,stud=E);m.paint=veins(E,2.1,.06,1,only=lambda P:(P[:,1]>.3)*1.);return m.build()
@hench('volcano',7.6,arch='bird')
def ashwing():
    O,R,Y,K='#d84a14','#6a1410','#ffc83a','#1e1614'
    m=bird('ashwing',R,O,body=(1.75,-.1,.46),chest=(2.1,.15,.58),head=(3.0,.6),neck=(.27,.2),wing=(.85,1.0,.95),wy=2.4,feather=O,ftip=Y,fl=1.8,nf=12,pat=('feather',.05,5.5),talon=.44,foot=.24,tf=7,tl=2.4,up=.5)
    m.e('head',(0,3.05,.62),(.27,.27,.32),R,.1);m.e('head',(0,3.05,.8),(.2,.2,.2),K,.05,pat=('none',0,1))
    m.horn('head',[(0,3.08,.88),(0,3.06,1.3),(0,2.92,1.72),(0,2.7,1.86)],.13,K,'#7a4a2a',flat=.8,wide=(1,0,0),n=11,gloss=.8);m.horn('jaw',[(0,2.94,.86),(0,2.86,1.2),(0,2.78,1.5)],.085,K,flat=.8,wide=(1,0,0));m.teeth('head',(0,2.99,1.1),.085,.4,-120,120,10,.07,-1,.016,Y,.2)
    m.eye('head',(.19,3.14,.84),.075,'crescent','#fff0a0','#1a0400',yaw=48,pitch=4,glow=1,lid=K,tilt=34);m.e('head',(.17,3.0,.92),(.03,.18,.03),E:='#ff8a1a',.02,rt=(0,0,-20),pat=('none',0,1))
    for i in range(9):a=math.radians(-48+12*i);h=1-.03*(i-4)**2;m.horn('head',[(math.sin(a)*.16,3.22,.55),(math.sin(a)*.42,3.22+.5*h,.3),(math.sin(a)*.66,3.2+1.0*h,-.15)],.11,'#ff8a1a',Y,flat=.35,wide=(1,0,0),prof=(.5,1,.6,.02),glow=.9,one=True)
    for i in range(12):a=i*.5236;m.horn('neck',[(math.sin(a)*.24,2.75,.32+math.cos(a)*.24),(math.sin(a)*.5,2.55,.34+math.cos(a)*.5),(math.sin(a)*.56,2.2-.12*(i%2),.36+math.cos(a)*.58)],.1,O if i%2 else K,Y,flat=.3,wide=(math.cos(a),0,-math.sin(a)),one=True)
    # half burnt away: coals in the ribs, bare bone at the wing joints
    for i in range(4):y=2.2-.15*i;m.cut('chest',(.2,y,.72),(.2,.04,.14),'#ff7a1a',.015,rt=(0,0,-20))
    m.horn('wL2',[m.WE+V(-.05,.02,0),m.WE+V(.1,.3,.05),m.WE+V(.02,.55,.15)],.07,'#d8c8a8',K);m.horn('wL3',[m.WW,m.WW+V(.1,.25,.05),m.WW+V(.05,.5,.15)],.06,'#d8c8a8',K)
    m.paint=chain(veins('#ff8a1a',3.2,.05,1,only=lambda P:(np.abs(P[:,0])<.8)*(P[:,1]<2.7)));return m.build()
@hench('volcano',6.4)
def basaltdrake():
    K,R,E,U='#2e2830','#5a1c1c','#ff7a1a','#7a5a4a'
    m=quad('basaltdrake',K,U,hip=(1.45,-1.05,.56),chest=(1.7,.45,.76),mid=(1.5,-.3,.56),head=(2.75,1.75),neck=(.44,.32),front=(.56,.7),back=(.5,-1.1),leg=(.4,.28,.24),foot=.33,claw=0,pat=('scale',.05,6),tail=([(0,1.4,-1.6),(0,1.05,-2.3),(0,.85,-3.1),(.2,1.05,-3.9),(.1,1.4,-4.4)],[.42,.3,.21,.12,.04]))
    for b,p in(('fL3',m.FF),('bL3',m.BF)):m.claws(b,p+V(0,-.02,.3),4,.42,.085,.6,'#0e0a0c','#c8a080',fan=.14,up=.08)
    # head of a dragon that has been struck many times
    m.e('head',(0,2.82,1.75),(.36,.33,.42),K,.12);m.tube(['head'],[(0,2.78,2.0),(0,2.68,2.4),(0,2.66,2.72)],[.27,.2,.2],K,.1,one=True);m.cut('head',(.09,2.74,2.9),(.05,.05,.07),E,.02);maw(m,(0,2.52,2.3),(.26,.1,.56),R,'#ff5a10',.09,up=(13,.15),lo=(12,.13),a=112,tr=.03,tooth='#e0d0b0',tt='#4a2a1a');m.horn('head',[(.17,2.6,2.68),(.2,2.38,2.76),(.17,2.2,2.72)],.05,'#e0d0b0')
    m.eye('head',(.29,2.92,2.05),.095,'slit','#ffd02a','#1a0400',yaw=50,pitch=6,glow=1,lid=K,tilt=32,sx=1.25)
    for i in range(4):m.horn('head',[(.24+.05*i,3.02-.09*i,1.95-.16*i),(.42+.1*i,3.22-.14*i,1.7-.2*i),(.5+.14*i,3.38-.2*i,1.3-.22*i)],.1-.01*i,'#1a1416','#c8a080',n=9)
    m.horn('head',[(.2,3.08,1.6),(.42,3.5,1.25),(.5,3.75,.7),(.4,3.75,.2)],.16,'#1a1416','#e8c8a0',ridge=10,n=17,gloss=.6);m.horn('jaw',[(0,2.36,2.6),(0,2.1,2.72),(0,1.95,2.6)],.09,'#1a1416','#c8a080');m.horn('head',[(0,2.82,2.72),(0,3.05,2.78),(0,3.22,2.6)],.09,'#1a1416','#c8a080')
    spikes(m,['neck','chest','spine','hips','tail1','tail2','tail3','tail4'],[(0,3.0,1.3),(0,2.5,.6),(0,2.15,-.4),(0,1.85,-1.4),(0,1.3,-2.4),(0,1.05,-3.2),(0,1.15,-3.9)],None,17,.55,.13,'#1a1416',E,seg=5,flat=.55,wide=(0,0,1))
    s,e,w=V(.5,2.25,.15),V(1.25,3.0,-.3),V(2.0,3.35,-.55);m.bone('wL1','chest',s);m.bone('wL2','wL1',e);m.bone('wL3','wL2',w);m.c('wL1',s,e,.2,.13,K,.14);m.c('wL2',e,w,.13,.09,K,.08);F=[[w,V(2.75,3.5,-.9),V(3.35,3.1,-1.5)],[w,V(2.65,2.85,-1.1),V(3.0,2.1,-1.7)],[w,V(2.2,2.5,-1.1),V(2.25,1.55,-1.6)],[e,V(1.4,2.4,-.8),V(1.45,1.5,-1.3)],[V(.48,2.1,-.1),V(.55,1.8,-.6),V(.5,1.5,-.95)]]
    for i,f in enumerate(F):m.horn(['wL3'] if i<3 else ['wL2'] if i==3 else ['chest'],f,.07,K,'#c8a080',n=9,seg=6)
    for i in range(4):membrane(m,(R,'#c8401a'),F[i:i+2],(['wL3'],['wL3'],['wL3','wL2'],['wL2','wL1'])[i],edge=.3)
    m.horn('wL2',[e,e+V(-.05,.35,.1),e+V(.05,.6,.35)],.08,'#1a1416','#e8c8a0');m.horn('wL3',[w,w+V(.05,.35,.1),w+V(.15,.55,.35)],.08,'#1a1416','#e8c8a0')
    m.paint=veins(E,2.6,.05,1,only=lambda P:np.clip((1.9-P[:,1])*1.4,0,1)*(P[:,2]>-1.7)*(P[:,2]<1.4));return m.build()
