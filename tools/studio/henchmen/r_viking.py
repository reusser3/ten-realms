from kit import *
@hench('viking',5.0)
def fjordfang():
    G,D,U,E='#3a4a63','#161e2c','#8a9bb0','#58e0ff'
    m=quad('fjordfang',G,U,hip=(1.5,-1.05,.46),chest=(1.75,.5,.7),mid=(1.55,-.3,.44),head=(2.1,1.4),neck=(.52,.36),front=(.46,.72),back=(.42,-1.1),leg=(.36,.2,.17),foot=.26,pat=('fur',.045,7),tail=([(0,1.6,-1.5),(0,1.5,-2.1),(0,1.75,-2.75),(0,2.3,-3.0)],[.2,.3,.26,.04]))
    m.e('chest',(0,2.15,.25),(.6,.5,.62),D,.3,pat=('fur',.09,6));m.e('neck',(0,2.0,.85),(.55,.62,.45),U,.25,pat=('fur',.09,6))
    m.e('head',(0,2.2,1.4),(.4,.36,.45),G,.15);m.e('head',(0,2.12,1.85),(.22,.17,.42),G,.14);m.e('head',(.24,2.03,1.45),(.2,.2,.26),U,.12);m.e('head',(0,2.2,2.24),(.12,.09,.09),'#0b0d12',.05,pat=('none',0,1))
    for i in range(3):m.e('head',(0,2.31-.03*i,1.78+.12*i),(.16,.03,.035),D,.04)
    m.cut('head',(0,1.97,1.85),(.2,.1,.46),'#5a1018',.05);m.e('jaw',(0,1.82,1.75),(.17,.09,.46),U,.05);m.e('jaw',(.14,1.86,1.45),(.12,.12,.2),G,.1);m.teeth('head',(0,2.05,1.82),.17,.42,-105,105,13,.15,-1,.028);m.teeth('jaw',(0,1.88,1.78),.14,.4,-100,100,12,.13,1,.025);m.horn('head',[(.12,2.08,2.12),(.14,1.88,2.18),(.12,1.7,2.12)],.042,'#f3e9cf','#b9a47c',gloss=.8)
    m.eye('head',(.23,2.27,1.68),.105,'slit',E,'#06090d',yaw=30,pitch=6,glow=1,lid=D,tilt=32);m.cut('head',(-.25,2.26,1.72),(.025,.26,.14),'#c07a80',.015,rt=(0,0,-14),one=True)
    m.horn('head',[(.26,2.4,1.3),(.4,2.72,1.22),(.42,3.02,1.02)],.17,D,'#0c1018',flat=.35,wide=(1,0,.4),prof=(1,.95,.6,.05),gloss=.1)
    for i in range(9):m.horn('chest' if i<4 else 'spine',[(.05*(-1)**i,2.45-.09*i,.65-.24*i),(.08*(-1)**i,2.8-.1*i,.45-.24*i),(.06*(-1)**i,3.0-.13*i,.08-.26*i)],.14,D,'#5c7391',flat=.5,gloss=.1,one=True)
    for i in range(3):m.cut('chest',(.62,1.95-.13*i,.45),(.12,.02,.3),'#7a2a30',.02,rt=(0,0,20),one=True)
    shards(m,'chest',[(-.4,2.4,.1,-.2,.5,-.2),(-.55,2.2,-.15,-.35,.35,-.15)],'#8fd2ee','#effcff',.1);m.horn('jaw',[(.05,1.78,2.0),(.05,1.6,2.05),(.05,1.45,2.0)],.03,'#cfeaf6','#effcff',gloss=1);m.paint=stripes(lambda x,y,z:(np.abs(x)<.09+.05*np.sin(z*9))*(y>1.9)*(z<1.75)*1.,E,.35);return m.build()
@hench('viking',5.0)
def runeram():
    W,D,H,E='#b8a88a','#33241c','#8a6a44','#5affe0'
    m=quad('runeram',W,'#d8ccb0',hip=(1.55,-.95,.56),chest=(1.75,.5,.78),mid=(1.6,-.25,.62),head=(1.95,1.4),neck=(.56,.44),front=(.5,.72),back=(.44,-1.05),leg=(.32,.2,.17),foot=.2,claw=0,pat=('wart',.1,4.2),tail=([(0,1.7,-1.4),(0,1.5,-1.75),(0,1.2,-1.85)],[.2,.2,.08]))
    for b,p in(('fL2',m.FF),('bL2',m.BF)):m.c(b,p+V(0,.5,.02),p+V(0,.1,0),.19,.15,D,.1,('fur',.03,9))
    for b,p in(('fL3',m.FF),('bL3',m.BF)):
        for s in(-1,1):m.c(b,p+V(.08*s,-.04,.1),p+V(.09*s,-.1,.28),.14,.1,'#141010',.02,('none',0,1))
    # a long black skull face, all bone and hollow
    m.e('head',(0,2.02,1.42),(.36,.38,.4),D,.12,pat=('fur',.02,10));m.tube(['head'],[(0,1.95,1.55),(0,1.7,1.92),(0,1.55,2.12)],[.27,.19,.16],D,.08,('bark',.02,7),one=True);m.e('head',(0,2.02,1.76),(.12,.34,.08),'#d8ccb0',.04,rt=(-38,0,0),pat=('none',0,1));m.cut('head',(.08,1.55,2.26),(.04,.06,.06),'#050303',.02)
    m.cut('head',(0,1.42,1.95),(.17,.05,.26),'#3a0c12',.03);m.e('jaw',(0,1.33,1.85),(.14,.08,.28),D,.05);m.teeth('head',(0,1.47,1.98),.13,.2,-60,60,6,.08,-1,.03,'#cdbb8a',.1);m.teeth('jaw',(0,1.38,1.96),.12,.2,-60,60,6,.08,1,.03,'#cdbb8a',.1)
    m.cut('head',(.24,2.02,1.7),(.13,.1,.14),'#040606',.03,rt=(0,0,20));m.eye('head',(.25,2.02,1.62),.085,'goat',E,'#021010',yaw=42,glow=1);m.e('head',(.26,2.15,1.68),(.18,.07,.14),D,.04,rt=(0,30,28))
    # horns wound twice, cut with the names of broken gates
    m.horn('head',[(.24+.1*t+.62*(1-t*.09)*(1-math.cos(t))*.55,2.35+.62*(1-t*.1)*math.sin(t+.35)-.12*t*.3,1.1-.12*t+.62*(1-t*.1)*(math.cos(t+.35)*-1+.9)*.9) for t in np.linspace(0,6.6,18)],.27,H,'#e8dcb8',ridge=22,n=44,seg=10,gloss=.5,prof=(1,.95,.8,.55,.04))
    for t in np.linspace(.6,4.2,6):p=V(.24+.1*t+.62*(1-t*.09)*(1-math.cos(t))*.55+.2,2.35+.62*(1-t*.1)*math.sin(t+.35)-.036*t,1.1-.12*t+.62*(1-t*.1)*(math.cos(t+.35)*-1+.9)*.9);m.horn('head',[p-V(.03,.08,0),p+V(.03,.02,.03),p+V(0,.1,0)],.03,E,'#d0fff4',glow=1,n=4,seg=5)
    for i in range(7):a=math.radians(-75+25*i);m.horn('jaw',[(math.sin(a)*.1,1.28,1.85+.1*math.cos(a)),(math.sin(a)*.16,1.05,1.92),(math.sin(a)*.1,.75-.1*(i%2),1.85)],.06,'#d8ccb0',D,one=True)
    band(m,'chest',(0,1.75,.92),(.72,.4),.08,'#4a3020',n=7,stud='#a8a8b0');m.paint=lambda P,N,C:(C,np.zeros(len(P)));return m.build()
@hench('viking',6.2,arch='bird')
def frostpuffin():
    K,W,O,I='#161c2c','#c8d4dc','#ff7a1a','#a8e8ff'
    m=bird('frostpuffin',K,W,body=(1.45,-.05,.66),chest=(1.85,.15,.74),head=(2.65,.42),neck=(.5,.44),wing=(.75,.85,.7),wy=2.15,feather=K,ftip='#5a86a8',fl=1.35,nf=11,pat=('feather',.04,6),talon=.36,foot=.24,leg=(.24,.13,.12),stance=.38,tl=.7,up=.15)
    m.e('head',(0,2.75,.42),(.5,.46,.46),K,.15);m.e('head',(.25,2.72,.66),(.24,.28,.18),W,.06,pat=('none',0,1))
    # a beak like an axe, banded and chipped
    m.horn('head',[(0,2.72,.75),(0,2.78,1.15),(0,2.55,1.55),(0,2.28,1.62)],.38,'#7a8aa0',O,flat=.36,wide=(0,1,0),prof=(1,1.0,.6,.03),n=13,seg=12,gloss=.8);
    for i,z in enumerate((.92,1.05,1.18)):m.horn('head',[(0,2.76,z),(0,2.765,z+.06)],.4-.02*i,O if i%2==0 else '#ffd04a',flat=.38,wide=(0,1,0),prof=(1,1),n=3,seg=12,gloss=.8)
    m.horn('jaw',[(0,2.46,.75),(0,2.34,1.05),(0,2.3,1.35)],.17,'#5a6a80',O,flat=.6,wide=(1,0,0),prof=(1,.8,.05));m.teeth('head',(0,2.52,1.05),.12,.38,-110,110,10,.1,-1,.025,I,.4)
    m.eye('head',(.31,2.86,.76),.085,'round','#ff2a2a','#040608',yaw=42,pitch=6,glow=1,lid='#0a0e18',tilt=36);m.e('head',(.36,2.72,.72),(.05,.16,.06),'#ff4a1a',.03,rt=(0,0,-16),pat=('none',0,1))
    # an iron helmet frozen onto his head
    m.e('head',(0,3.0,.36),(.52,.34,.5),'#6a7482',.03,pat=('none',0,1));band(m,'head',(0,2.92,.38),(.54,.52),.06,'#c8a04a',n=9,stud='#e8e0c0');m.e('head',(0,2.9,.86),(.07,.22,.06),'#c8a04a',.02,pat=('none',0,1));m.horn('head',[(.45,3.05,.35),(.95,3.15,.3),(1.15,3.6,.45),(1.0,3.95,.6)],.17,'#d8ccb0','#3a2c20',ridge=7,n=14)
    for i in range(12):a=i*.5236;m.horn('head',[(math.sin(a)*.5,2.9,.38+math.cos(a)*.48),(math.sin(a)*.54,2.72,.38+math.cos(a)*.52),(math.sin(a)*.52,2.5-.12*(i%3),.38+math.cos(a)*.5)],.05,I,'#fff',gloss=1,one=True,seg=5) if abs(math.sin(a))>.45 or math.cos(a)<0 else None
    shards(m,'chest',[(.6,2.35,-.1,.35,.45,-.15),(.45,2.45,-.3,.2,.6,-.3),(.7,2.15,.1,.4,.25,.05)],'#8fd2ee','#effcff',.11);shards(m,'wL2',[(1.45,2.4,-.1,.15,.5,0),(1.7,2.4,-.12,.2,.35,0)],'#8fd2ee','#effcff',.08);return m.build()
@hench('viking',5.0,arch='fish')
def shieldseal():
    G,D,W,R='#5a6b7a','#232c36','#c8c0ae','#a8221c'
    m=serpent('shieldseal',G,P=[(0,.35,-3.1),(0,.38,-2.3),(0,.55,-1.4),(0,.85,-.55),(0,1.4,.0),(0,2.1,.12),(0,2.65,.35)],R=[.12,.34,.62,.88,.92,.72,.48],n=4,pat=('wrinkle',.022,2.2),k=.16)
    m.e('chest',(0,1.5,.35),(.72,.95,.6),W,.2);m.e('neck',(0,2.3,.1),(.72,.42,.62),D,.2,pat=('fur',.08,6))
    H=V(0,2.8,.55);m.e('head',H,(.46,.4,.48),G,.15);m.e('head',H+V(0,-.1,.42),(.32,.22,.28),G,.12);m.e('head',H+V(.14,-.16,.62),(.17,.14,.13),W,.05,pat=('wart',.02,14));m.e('head',H+V(0,.0,.72),(.1,.07,.06),'#0c0a0a',.03,pat=('none',0,1));maw(m,H+V(0,-.32,.48),(.24,.1,.26),G,'#6a1420',.1,up=(6,.1),lo=(7,.13),a=75,tr=.03)
    m.horn('head',[H+V(.17,-.2,.68),H+V(.23,-.75,.78),H+V(.16,-1.35,.6)],.085,'#efe2c0','#a88a50',ridge=6,n=13,gloss=.8)
    m.eye('head',H+V(.25,.14,.34),.095,'round','#c8f4ff','#04080c',yaw=36,glow=1,lid=D,tilt=30);m.cut('head',H+V(.26,.1,.4),(.02,.24,.12),'#c89090',.015,rt=(0,0,-18),one=True)
    for i in range(5):m.horn('head',[H+V(.22,-.12-.03*i,.7),H+V(.55,-.2-.1*i,.78),H+V(.8,-.42-.14*i,.62)],.016,'#f0e8d0',n=7,seg=4)
    for i in range(5):a=math.radians(-50+25*i);m.horn('jaw',[H+V(math.sin(a)*.18,-.5,.45),H+V(math.sin(a)*.24,-.8,.5),H+V(math.sin(a)*.14,-1.15,.4)],.07,D,'#8a9aa8',one=True)
    # flippers with nails, and the captain's shield strapped over one shoulder
    s,e,w=V(.72,1.5,.25),V(1.3,.85,.45),V(1.75,.18,.75);m.bone('aL1','chest',s);m.bone('aL2','aL1',e);m.bone('aL3','aL2',w);m.tube(['aL1','aL2','aL3'],[s,e,w,w+V(.3,-.06,.5)],[.34,.27,.22,.06],D,.18);m.horn(['aL2','aL3'],[e,w,w+V(.35,-.08,.55)],.42,D,G,flat=.22,wide=(.7,0,-.7),prof=(.4,1,.5));m.claws('aL3',w+V(.2,-.06,.4),4,.24,.05,.8,fan=.12)
    c=V(-1.05,1.95,.35);m.bone('shield','aR1',c);n=V(-.75,.2,.6);n/=np.linalg.norm(n);u=np.cross(n,V(0,1,0));u/=np.linalg.norm(u);v=np.cross(u,n)
    m.horn('shield',[c-n*.06,c+n*.02,c+n*.1],.95,'#8a5a30','#6a4020',prof=(1,1,.98),end=1,n=4,seg=28,one=True,gloss=.2);m.horn('shield',[c+n*.08,c+n*.2,c+n*.34],.24,'#8a929c','#c8d0d8',n=6,seg=14,one=True,gloss=1)
    for i in range(16):a=i*.3927;p=c+(u*math.cos(a)+v*math.sin(a))*.94;m.horn('shield',[p-n*.05,p+n*.06,p+n*.16],.085,'#8a929c',n=4,seg=7,one=True,gloss=1)
    for i in range(4):a=i*1.5708+.4;p=lambda r,da:c+n*.12+(u*math.cos(a+da)+v*math.sin(a+da))*r;m.horn('shield',[p(.24,0),p(.55,.12),p(.88,.28)],.2,R,None,flat=.12,wide=np.cross(n,u*math.cos(a)+v*math.sin(a)),prof=(.5,1,1.1),end=1,one=True,n=5)
    for i in range(3):m.horn('chest',[(.35-.3*i,2.45,-.3-.05*i),(.4-.33*i,2.95,-.6),(.42-.36*i,3.2,-1.0)],.045,'#6a4020','#c8a060',one=True);m.horn('chest',[(.42-.36*i,3.15,-.95),(.42-.37*i,3.45,-1.2)],.12,'#c8361a','#fff',flat=.2,wide=(1,0,0),one=True)
    for s in(-1,1):m.horn('tail4',[(s*.05,.35,-2.95),(s*.4,.3,-3.5),(s*.75,.25,-3.85)],.26,D,G,flat=.2,wide=(1,0,.3),prof=(.4,1,.7,.05),one=True)
    return m.build()
@hench('viking',7.0)
def glaciertroll():
    I,D='#4d86b8','#1c3450'
    m=biped('glaciertroll',I,'#7fb0d4',hip=1.3,sh=2.55,wide=.95,chest=.88,waist=.62,head=(0,2.72,.72),neck=.36,arm=(.44,.36,.42),reach=(.75,1.0),hand=.42,leg=(.44,.36,.32),stance=.52,hunch=.5,pat=('rock',.05,4.2),foot=.62)
    m.e('chest',(0,2.95,.1),(.8,.42,.55),D,.25,pat=('rock',.09,3.2));m.e('head',(0,2.78,.8),(.4,.38,.42),I,.14);m.e('head',(0,2.97,1.08),(.44,.11,.18),D,.07);m.e('head',(0,2.72,1.24),(.15,.22,.18),D,.08);m.cut('head',(.2,2.83,1.17),(.13,.09,.12),'#08121c',.04)
    m.cut('head',(0,2.5,1.12),(.3,.1,.2),'#3a1018',.05);m.e('jaw',(0,2.36,1.02),(.4,.16,.36),I,.08);m.teeth('jaw',(0,2.44,.98),.33,.36,-80,80,7,.16,1,.045);m.horn('jaw',[(.27,2.42,1.2),(.38,2.7,1.34),(.34,3.0,1.24)],.085,'#efe6cf','#a99468',gloss=.7)
    m.eye('head',(.2,2.83,1.12),.075,'void','#b8f8ff','#04080c',yaw=12,glow=1);m.horn('head',[(.32,3.0,.75),(.75,3.2,.7),(1.05,3.0,.95),(1.05,2.7,1.25)],.18,'#6b5a48','#d8c9a8',ridge=9,n=16,seg=10,gloss=.3)
    for i in range(11):a=math.radians(-75+15*i);x=math.sin(a)*.36;m.horn('jaw',[(x,2.32,.98+.32*math.cos(a)),(x*1.1,1.95-.1*(i%3),1.1+.34*math.cos(a)),(x*.8,1.5-.2*(i%2),1.08+.28*math.cos(a))],.075,'#a8d8ee','#f4fdff',gloss=.9,seg=6,one=True)
    for x,y,z,h in((.55,3.1,.1,.6),(.25,3.25,-.1,.85),(.95,2.85,.1,.55),(.7,2.8,-.35,.6),(.1,3.1,-.4,.6)):m.horn('chest',[(x,y-.15,z),(x*1.1,y+h*.5,z-.12),(x*1.2,y+h,z-.3)],.16,'#8fd2ee','#effcff',seg=5,gloss=1,n=5)
    # the block of ice on his arm still has a shield frozen in it
    w=m.W+V(.05,-.55,.15);m.e('aL3',w,(.62,.6,.58),'#8fd2ee',.05,one=True,pat=('rock',.14,2));shards(m,'aL3',[(w[0]+dx*.45,w[1]+dy*.45,w[2]+dz*.45,dx*.55,dy*.55,dz*.55) for dx,dy,dz in((1,0,.2),(.3,-1,.3),(0,-.2,1),(.7,-.6,.6),(-.5,-.7,.7),(.6,.6,.6))],'#a8e4fa','#fff',.2) if 0 else [m.horn('aL3',[w+V(*d)*.4,w+V(*d)*.75,w+V(*d)*1.05],.2,'#a8e4fa','#fff',seg=5,n=5,gloss=1,one=True) for d in((1,0,.2),(.3,-1,.3),(0,-.2,1),(.7,-.6,.6),(-.5,-.7,.7),(.6,.6,.6))]
    fingers(m,'aL3',m.W+V(0,-.3,.12),4,.26,.12,I,claw='#d9f3fb',tip='#7fb8d0',cl=.34,fan=.19,down=.6,fwd=.4);band(m,'hips',(0,1.42,.05),(.7,.58),.14,'#4a3424',pat=('fur',.05,6));
    for x in(.1,.3,.5):m.horn('hips',[(x,1.4,.55-.2*x),(x*1.1,1.05,.65-.2*x),(x*1.05,.7-.1*(x>.2),.55-.2*x)],.16,'#4a3424','#8a7050',flat=.3,wide=(1,0,-.2),prof=(.8,1,.6,.05))
    return m.build()
