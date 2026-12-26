from kit import *
@hench('jungle',6.2)
def drumgorilla():
    F,S,D,G='#2a2230','#5a4650','#120e16','#6a8a3a'
    m=biped('drumgorilla',F,S,hip=1.05,sh=2.25,wide=.95,chest=.95,waist=.66,head=(0,2.42,.85),neck=.5,arm=(.46,.4,.46),reach=(.85,.95),hand=.44,leg=(.42,.32,.3),stance=.52,hunch=.55,pat=('fur',.055,6),foot=.5,claw=False)
    m.e('chest',(.36,1.85,1.12),(.42,.32,.22),S,.08,pat=('wrinkle',.015,4));m.e('chest',(0,2.6,.05),(.85,.5,.62),F,.25);m.e('chest',(0,2.35,-.35),(.75,.6,.35),'#6a6470',.2)
    m.e('head',(0,2.55,.9),(.36,.42,.4),F,.14);m.e('head',(0,2.85,.75),(.2,.24,.32),F,.15);m.e('head',(0,2.45,1.14),(.3,.32,.18),'#3a2e36',.08,pat=('wrinkle',.02,5));m.e('head',(0,2.68,1.2),(.36,.09,.14),D,.05);m.e('head',(0,2.25,1.24),(.27,.2,.2),'#4a3a42',.08);m.e('head',(.1,2.38,1.36),(.1,.06,.08),D,.03);m.cut('head',(.09,2.36,1.43),(.045,.035,.05),'#050305',.02)
    m.eye('head',(.16,2.56,1.26),.06,'round','#ff9a1a','#0a0404',yaw=14,glow=1,lid=D,tilt=20);maw(m,(0,2.12,1.24),(.25,.08,.2),'#3a2e36','#6a1422',.11,up=(8,.09),lo=(8,.09),a=80,tr=.03,jag=.15)
    m.horn('head',[(.17,2.2,1.38),(.2,2.02,1.42),(.18,1.88,1.38)],.05,'#eadfc4');m.horn('jaw',[(.11,2.08,1.38),(.12,2.24,1.43),(.11,2.36,1.4)],.042,'#eadfc4')
    # war paint, a collar of skulls and drums of hide on both forearms
    for i in range(3):m.cut('head',(.3,2.42-.09*i,1.12),(.12,.02,.12),'#d8d0b8',.015,rt=(0,0,-12))
    e,w=m.E,m.W;c=e*.5+w*.5;d=(w-e)/np.linalg.norm(w-e)
    m.c('aL2',c-d*.3,c+d*.3,.5,.5,'#8a5a2c',.03,('plank',.03,6));
    for s in(-1,1):m.c('aL2',c+d*s*.3,c+d*s*.36,.53,.53,'#d8c090',.02,('none',0,1))
    for i in range(8):a=i*.785;p=np.cross(d,V(0,0,1));p/=np.linalg.norm(p);q=np.cross(d,p);o=p*math.cos(a)+q*math.sin(a);m.horn('aL2',[c-d*.32+o*.5,c+o*.56,c+d*.32+o*.5],.03,'#c8b080',None,end=1,prof=(1,1),n=4,seg=4)
    for i in range(5):a=math.radians(-60+30*i);x,z=math.sin(a)*.72,.55+math.cos(a)*.72;y=2.0-.25*math.cos(a);m.e('chest',(x,y,z),(.14,.15,.14),'#dcd0b0',.02,pat=('none',0,1),one=True);m.cut('chest',(x-.05,y+.01,z+.13),(.035,.045,.06),'#0a0606',.01,one=True);m.cut('chest',(x+.05,y+.01,z+.13),(.035,.045,.06),'#0a0606',.01,one=True)
    fingers(m,'aL3',m.W+V(0,-.32,.12),4,.26,.13,S,claw=D,tip='#4a4048',cl=.12,fan=.2,down=.5,fwd=.4);crown(m,'head',(0,2.92,.8),(.24,.3),9,.5,.09,G,'#b8d04a',out=.5,a0=60,a1=300,flat=.25);return m.build()
@hench('jungle',4.4)
def darthopper():
    T,D,Y,O='#12a08a','#06302e','#ffd84a','#ff6a1a'
    m=quad('darthopper',T,Y,hip=(1.15,-.65,.45),chest=(1.55,.25,.5),mid=(1.35,-.2,.45),head=(2.05,.72),neck=(.42,.4),front=(.5,.5),back=(.6,-.45),leg=(.27,.14,.12),foot=.2,bend=-.05,hock=.85,claw=0,pat=('wart',.02,7))
    m.e('bL1',(.85,1.0,-.1),(.3,.34,.62),T,.15);m.e('head',(0,2.1,.78),(.62,.4,.55),T,.16);m.e('jaw',(0,1.88,.78),(.56,.2,.52),Y,.1);m.e('jaw',(0,1.72,.6),(.42,.3,.35),O,.2,pat=('wrinkle',.03,4))
    # eyes on turrets, lips like the barrel of a blowgun
    m.e('head',(.42,2.5,.78),(.26,.28,.26),T,.1);m.eye('head',(.47,2.54,.88),.22,'round','#ff3a1a','#0a0204',yaw=32,pitch=4,glow=.9,lid=D,tilt=28,cover=.55)
    m.tube(['head'],[(0,2.02,1.15),(0,2.02,1.42),(0,2.04,1.62)],[.24,.15,.17],D,.08,('ring',.02,14),one=True);m.cut('head',(0,2.04,1.72),(.1,.1,.22),'#3a0a08',.02);crown(m,'head',(0,2.04,1.56),(0,0),1,.01,.01,D)
    for i in range(8):a=i*.785;m.horn('head',[(math.sin(a)*.15,2.04+math.cos(a)*.15,1.6),(math.sin(a)*.24,2.04+math.cos(a)*.24,1.74)],.035,'#f0e0b8',n=4,seg=6,one=True)
    # the hat of the last hunter, sewn with teeth
    m.e('head',(0,2.78,.55),(.95,.055,.92),'#2c2418',.02,pat=('ring',.012,18),rt=(-12,0,0),one=True);m.e('head',(0,2.98,.48),(.42,.34,.4),'#3a3020',.05,pat=('ring',.015,16),rt=(-12,0,0));m.e('head',(0,2.86,.52),(.45,.06,.43),'#8a1a14',.02,rt=(-12,0,0),pat=('none',0,1))
    for i in range(9):a=math.radians(-80+20*i);m.horn('head',[(math.sin(a)*.44,2.92-.1*math.cos(a)*.5,.5+math.cos(a)*.43),(math.sin(a)*.5,2.76-.1*math.cos(a)*.5,.52+math.cos(a)*.5)],.05,'#f0e0b8',n=4,seg=6,one=True)
    m.horn('head',[(.3,3.0,.4),(.5,3.4,.2),(.45,3.8,-.2)],.12,'#c81e2a','#ffb030',flat=.2,wide=(0,1,.4),prof=(.4,1,.8,.05),one=True)
    for b,p in(('fL3',m.FF),('bL3',m.BF)):
        for a in(-.7,-.23,.23,.7):d=V(math.sin(a),0,math.cos(a));l=.42 if b=='fL3' else .62;m.c(b,p+d*.05,p+d*l+V(0,-.08,0),.07,.045,T,.06);m.e(b,p+d*(l+.05)+V(0,-.09,0),(.1,.055,.1),O,.03)
    for i in range(6):m.horn('chest' if i<3 else 'spine',[(.12*(-1)**i,1.98-.13*i,.15-.18*i),(.16*(-1)**i,2.3-.13*i,-.05-.2*i)],.035,'#f0e0b8','#a01818',one=True,n=4,seg=5)
    m.paint=spots('#04211f',5,3,.24);return m.build()
@hench('jungle',5.6,arch='serpent')
def vineviper():
    G,D,U,Y='#2f7a34','#0c2a18','#b8c46a','#f0c030'
    m=serpent('vineviper',G,P=way([(1.0,.3,1.1),(1.5,.3,.0),(.4,.32,-1.4),(-1.3,.36,-.7),(-1.0,.5,.75),(.55,.75,.75),(.75,1.0,-.45),(-.25,1.3,-.6),(-.05,1.95,-.35),(0,2.6,.0)]),R=[.03,.2,.33,.42,.44,.42,.38,.36,.36,.3],n=tails(),pat=('scale',.05,7.5),k=.06,col2='#3f8a30')
    # a hood like two torn leaves, with ribs, and a false face on it
    m.e('neck',(.42,2.75,-.2),(.62,.72,.1),G,.12);m.e('neck',(.72,2.98,-.16),(.48,.5,.09),G,.12);m.e('neck',(.5,2.8,-.1),(.4,.5,.06),U,.06,pat=('ring',.02,9));m.eye('neck',(.72,3.0,-.28),.2,'ring',Y,D,yaw=180,glow=.5)
    for i in range(6):a=.2+.24*i;m.horn('neck',[(.2,2.4+.12*i,-.08),(.75+.1*math.sin(a*2),2.35+.2*i,-.06),(1.22+.16*math.sin(a*2.2),2.3+.27*i,-.2)],.05,D,U,n=8,seg=6)
    m.e('neck',(0,2.55,-.1),(.34,.6,.24),G,.12);m.e('neck',(0,2.4,.1),(.24,.7,.16),U,.08,pat=('ring',.03,9))
    H=V(0,3.2,.45);m.e('head',H,(.44,.28,.5),G,.14);m.e('head',H+V(0,-.02,.5),(.27,.16,.3),G,.12);m.e('head',H+V(.2,.2,.3),(.16,.08,.3),D,.06,rt=(8,0,24));m.cut('head',H+V(0,-.2,.45),(.32,.13,.48),'#8a1630',.04);m.bone('fang','jaw',(0,2.8,.6));m.e('jaw',(0,2.78,.78),(.3,.09,.5),U,.05,rt=(18,0,0))
    m.eye('head',H+V(.29,.09,.32),.1,'slit',Y,'#0a0800',yaw=48,pitch=8,glow=1,lid=D,tilt=30)
    m.horn('head',[H+V(.13,-.08,.72),H+V(.15,-.4,.86),H+V(.13,-.72,.66)],.06,'#fff4d8','#c8d86a',gloss=1);m.horn('head',[H+V(.22,-.1,.55),H+V(.24,-.3,.6),H+V(.23,-.46,.5)],.04,'#fff4d8','#c8d86a',gloss=1);m.teeth('jaw',(0,2.86,.8),.24,.42,-80,80,9,.13,1,.024)
    m.horn('jaw',[(0,2.86,1.05),(0,2.88,1.5),(.02,2.8,1.75)],.035,'#c81e3a',end=.7,n=6,one=True);
    for s in(-1,1):m.horn('jaw',[(.02,2.8,1.74),(s*.08,2.78,1.95),(s*.18,2.88,2.1)],.022,'#c81e3a',one=True,n=5)
    crown(m,'head',(0,3.42,.25),(.26,.3),9,.55,.1,'#4f9a3a','#c8e060',out=.5,tilt=-.3);m.horn('head',[H+V(0,.22,.55),H+V(0,.5,.62),H+V(0,.72,.5)],.08,'#d87a2a','#fff0b0')
    L=m.L
    if LONG:
        for i in range(3,15):q=1 if i%2 else -1;p=L[i]+V(0,.3,0);m.horn('tail%d'%(16-i),[p-V(0,.1,0),p+V(.12*q,.18,-.1),p+V(.4*q,.2,-.25)],.13,'#5aa03a','#c8e060',flat=.2,wide=(0,.3,1),prof=(.4,1,.6,.03),one=True)
    else:
      for i in range(7):p=spline([(1.5,.6,.0),(.4,.66,-1.4),(-1.3,.74,-.7),(-1.0,.9,.75),(.55,1.12,.75)],7)[i];m.horn('tail%d'%max(1,9-i),[p-V(0,.1,0),p+V(.12,.18,.05),p+V(.4,.2,.18)],.13,'#5aa03a','#c8e060',flat=.2,wide=(0,.3,1),prof=(.4,1,.6,.03),one=True)
    m.paint=stripes(lambda x,y,z:np.sin(z*6+np.abs(x)*4 if LONG else np.arctan2(x,z+.2)*7+y*3)*(y<1.9),'#c8d040',.55);return m.build()
@hench('jungle',6.6,arch='bird')
def mangomacaw():
    R,B,Y,D='#c81e22','#1a4a9a','#ffc020','#3a0a0c'
    m=bird('mangomacaw',R,'#e04a28',body=(1.7,-.1,.55),chest=(2.0,.2,.68),head=(2.75,.55),neck=(.44,.38),wing=(.8,.9,.8),wy=2.25,feather=B,ftip='#2ac0a0',fl=1.6,nf=13,pat=('feather',.045,6),talon=.4,foot=.22,tl=1.9,tf=5,up=.25)
    m.e('head',(0,2.88,.55),(.44,.44,.42),R,.12);m.e('head',(.24,2.82,.78),(.2,.24,.14),'#eadcc4',.05,pat=('wrinkle',.02,9))
    # a beak like bolt cutters, cracked, with old marks on it
    m.horn('head',[(0,2.98,.86),(0,3.08,1.28),(0,2.8,1.62),(0,2.32,1.6)],.3,'#1c1a20','#6a6058',flat=.62,wide=(1,0,0),prof=(1,1.02,.72,.03),n=14,seg=12,gloss=.7);m.horn('jaw',[(0,2.6,.82),(0,2.45,1.1),(0,2.5,1.36)],.2,'#1c1a20','#4a4440',flat=.7,wide=(1,0,0),prof=(1,.9,.1),gloss=.7);m.tube(['jaw'],[(0,2.68,.85),(0,2.66,1.2),(0,2.74,1.35)],[.08,.07,.03],'#4a1420',.02)
    for i in range(4):m.horn('head',[(.16,2.68-.02*i,1.06+.13*i),(.17,2.52-.02*i,1.08+.13*i)],.04,'#eadfc4',n=4,seg=6)
    m.eye('head',(.29,3.0,.82),.105,'ring','#fff04a','#0a0402',yaw=42,glow=.95,lid=D,tilt=32)
    for i in range(9):a=math.radians(-40+10*i);c=(R,Y,B)[i%3];m.horn('head',[(math.sin(a)*.25,3.2,.5),(math.sin(a)*.6,3.7,.3),(math.sin(a)*1.0,4.05-.02*(i-4)**2,-.15)],.12,c,D,flat=.25,wide=(1,0,0),prof=(.5,1,.7,.04),one=True)
    for i in range(3):m.cut('chest',(-.18+.04*i,2.05-.2*i,.8),(.34,.022,.2),'#5a0a10',.015,rt=(0,0,24),one=True)
    band(m,'neck',(0,2.42,.28),(.47,.45),.05,'#8a6a3a');
    for i in range(7):a=math.radians(-66+22*i);m.horn('neck',[(math.sin(a)*.46,2.4,.28+math.cos(a)*.44),(math.sin(a)*.52,2.24,.3+math.cos(a)*.54),(math.sin(a)*.5,2.08,.3+math.cos(a)*.52)],.055,'#f0e4c8','#8a7a5a',one=True)
    m.e('bL3',(0,.5,.3),(.01,.01,.01),Y,.01,one=True);return m.build()
@hench('jungle',5.2)
def canopycat():
    Y,W,D,G='#c8862a','#e8d8b8','#1a100a','#b8ff3a'
    m=quad('canopycat',Y,W,hip=(1.5,-1.15,.48),chest=(1.65,.5,.64),mid=(1.5,-.35,.46),head=(1.75,1.45),neck=(.46,.36),front=(.46,.72),back=(.42,-1.2),leg=(.33,.22,.19),foot=.28,pat=('fur',.02,10),tail=([(0,1.6,-1.6),(0,1.2,-2.3),(0,1.0,-3.0),(.1,1.5,-3.5),(.1,1.9,-3.4)],[.13,.11,.1,.1,.08]))
    m.e('chest',(.32,2.12,.35),(.26,.26,.4),Y,.15);m.e('head',(0,1.88,1.5),(.42,.36,.4),Y,.14);m.e('head',(.3,1.7,1.5),(.2,.24,.26),Y,.12);m.e('head',(.12,1.72,1.88),(.17,.13,.16),W,.06);m.e('head',(0,1.88,1.84),(.12,.12,.2),Y,.07);m.e('head',(0,1.83,2.04),(.09,.055,.05),'#3a1418',.02,pat=('none',0,1))
    maw(m,(0,1.52,1.8),(.22,.13,.26),W,'#7a1420',.09,up=(7,.07),lo=(7,.07),a=70,tr=.022,jag=.1,tongue='#c0405a');m.horn('head',[(.14,1.64,2.0),(.16,1.36,2.06),(.14,1.08,1.98)],.055,'#fff4dc',gloss=1);m.horn('jaw',[(.11,1.42,1.98),(.12,1.58,2.04),(.11,1.7,2.0)],.036,'#fff4dc',gloss=1)
    m.eye('head',(.2,1.98,1.8),.085,'slit',G,'#081004',yaw=22,pitch=4,glow=1,lid=D,tilt=30,sx=1.2,sy=.85);m.e('head',(.18,1.78,1.88),(.02,.12,.05),D,.02,rt=(0,0,-20),pat=('none',0,1))
    m.horn('head',[(.3,2.14,1.35),(.42,2.36,1.28),(.42,2.48,1.18)],.17,Y,D,flat=.5,wide=(1,0,0),prof=(1,1,.7,.1),seg=10)
    for i in range(4):m.horn('head',[(.2,1.7+.03*i,1.96),(.55,1.72+.06*i,2.0),(.85,1.6+.12*i,1.85)],.008,'#fff',n=6,seg=4)
    for i in range(11):a=math.radians(-100+20*i);x,z=math.sin(a),math.cos(a);m.horn('neck',[(x*.52,1.66,.95+z*.32),(x*.66,1.42,1.0+z*.5),(x*.62,1.12-.1*(i%2),1.0+z*.5)],.08,'#1a8a7a' if i%2 else '#c8361a','#f0c050',flat=.3,wide=(z,0,-x),one=True)
    m.paint=spots('#1a0e08',7,11,.27,.92,'#7a4a1c',lo=.35);return m.build()
