from kit import *
@hench('pirate',6.4,arch='bird')
def reefraider():
    R,T,Y,B='#a8322a','#1f7a78','#d8902a','#d8ccb0'
    m=bird('reefraider',R,'#c8b090',body=(1.6,-.1,.5),chest=(1.95,.2,.62),head=(2.75,.6),neck=(.32,.26),wing=(.8,.95,.8),wy=2.2,feather=T,ftip=Y,fl=1.5,nf=11,pat=('feather',.05,5.5),talon=.42,foot=.22,tl=1.2,up=.35)
    # half of him is still feathers. The other half is what the sea left
    for i in range(4):y=2.15-.17*i;m.horn('chest',[(-.08,y+.05,.86-.03*i),(-.42,y+.02,.66-.03*i),(-.62,y-.03,.3)],.045,B,'#a89868',end=.6,n=8,one=True);m.cut('chest',(-.32,y-.06,.72-.03*i),(.26,.045,.16),'#1a0c0c',.02,one=True)
    m.e('head',(0,2.86,.62),(.36,.36,.38),R,.1);m.e('head',(-.16,2.88,.7),(.25,.3,.3),B,.04,one=True,pat=('none',0,1));m.cut('head',(-.25,2.92,.93),(.12,.13,.16),'#0a0606',.02,one=True);m.eye('head',(-.25,2.92,.86),.045,'full','#5affc8',yaw=-20,glow=1,one=True)
    m.eye('head',(.25,2.94,.9),.1,'round','#ffb02a','#0a0404',yaw=34,glow=1,one=True,lid='#3a0c0c',tilt=34)
    m.horn('head',[(0,2.88,.92),(0,2.95,1.3),(0,2.72,1.62),(0,2.28,1.55)],.23,Y,'#4a2a10',flat=.6,wide=(1,0,0),prof=(1,1,.68,.03),n=13,seg=11,gloss=.6);m.horn('jaw',[(0,2.62,.88),(0,2.5,1.12),(0,2.52,1.34)],.15,'#a86a20','#4a2a10',flat=.7,wide=(1,0,0),prof=(1,.8,.1));m.cut('head',(.1,2.8,1.3),(.1,.02,.2),'#3a1a08',.01)
    # a rotten bandana, a gold ring, and weed that never dries
    m.e('head',(0,3.04,.54),(.4,.26,.4),'#7a1418',.03,pat=('wrinkle',.03,4));m.horn('head',[(.3,3.0,.25),(.55,2.85,-.05),(.6,2.5,-.2)],.13,'#7a1418',flat=.25,wide=(0,1,0),prof=(.6,1,.7,.1),one=True);m.horn('head',[(.38+math.sin(t)*.0,2.62+.12*math.cos(t),.58+.12*math.sin(t)) for t in np.linspace(0,6,9)],.025,'#ffd04a',None,end=1,prof=(1,1),one=True)
    for i in range(6):a=i*1.05;m.horn('chest',[(math.sin(a)*.5,2.3,math.cos(a)*.5+.1),(math.sin(a)*.62,1.9,math.cos(a)*.62+.12),(math.sin(a)*.55,1.4-.15*(i%2),math.cos(a)*.6+.1)],.08,'#2f5a30','#7a9a3a',flat=.2,wide=(math.cos(a),0,-math.sin(a)),prof=(.5,1,.8,.1),one=True)
    p=m.at('bL3')*V(-1,1,1);m.c('bR3',p+V(0,.5,0),p+V(0,.12,0),.13,.12,'#6a4626',.02,('bark',.02,9),one=True);m.horn('bR3',[p+V(0,.15,.05),p+V(0,-.02,.5),p+V(0,.3,.8),p+V(0,.55,.6)],.075,'#a8b0b8','#e8f0f4',n=11,gloss=1,one=True)
    return m.build()
@hench('pirate',5.2)
def broadside():
    G,D,W,K='#2f6a5a','#14302c','#7a4a26','#2a2c34'
    m=quad('broadside',G,'#a8a878',hip=(1.05,-.85,.6),chest=(1.15,.5,.68),mid=(1.05,-.15,.68),head=(1.45,1.45),neck=(.5,.46),front=(.85,.65),back=(.78,-.95),leg=(.46,.38,.34),foot=.38,bend=.25,hock=.15,pat=('plate',.05,6),tail=([(0,.95,-1.4),(0,.6,-1.9),(0,.4,-2.2)],[.3,.18,.04]))
    # the deck of a wreck for a shell
    m.e('spine',(0,1.65,-.2),(1.25,.85,1.45),W,.06,pat=('plank',.05,2.6),one=True);m.e('spine',(0,1.2,-.2),(1.42,.16,1.6),'#4a2c18',.04,pat=('bark',.03,6))
    for i in range(7):a=math.radians(-75+25*i);z=math.cos(a)*0;p=V(math.sin(a)*1.22,1.65+math.cos(a)*.84,-.95+.0*i);m.horn('spine',[p*V(1,1,0)+V(0,.03,.75),p*V(1.03,1.03,0)+V(0,.04,-.2),p*V(1,1,0)+V(0,.0,-1.15)],.06,'#2a1a10',None,end=1,prof=(1,1),one=True,n=8,seg=5)
    for i in range(14):a=i*.4488;m.e('spine',(math.sin(a)*1.38,1.22,-.2+math.cos(a)*1.55),(.1,.09,.1),'#c8c0a0',.02,pat=('none',0,1),one=True)
    # three guns; the big one never cools
    m.bone('gun','spine',(0,2.45,-.4));m.c('gun',(0,2.6,-.95),(0,2.85,.75),.42,.32,K,.03,('none',0,1));
    for z,y,r in((-.8,2.62,.47),(-.2,2.72,.43),(.35,2.79,.39),(.78,2.85,.41)):m.c('gun',(0,y-.02,z-.05),(0,y,z+.05),r,r,'#4a4e5a',.02,('none',0,1))
    m.cut('gun',(0,2.87,.95),(.23,.23,.5),'#ff5a10',.03);m.horn('gun',[(0,2.55,-1.3),(0,2.5,-1.6)],.16,K,end=1,n=4);
    for x in(.85,):m.c('spine',(x,1.95,-.1),(x+.12,2.0,.85),.18,.14,K,.03,('none',0,1));m.cut('spine',(x+.13,2.0,1.0),(.08,.08,.25),'#ff5a10',.02);m.c('spine',(x+.02,1.96,.1),(x+.03,1.97,.18),.21,.21,'#4a4e5a',.02,('none',0,1))
    # a snapping turtle's skull: hooked, armored, and very old
    m.e('head',(0,1.5,1.5),(.44,.38,.46),G,.12);m.horn('head',[(0,1.55,1.85),(0,1.5,2.15),(0,1.22,2.2)],.3,'#5a5a3a','#1c1c12',flat=.7,wide=(1,0,0),prof=(1,.75,.03),n=9,seg=10,gloss=.5);m.cut('head',(0,1.24,1.75),(.36,.08,.38),'#5a1018',.03);m.e('jaw',(0,1.1,1.65),(.34,.11,.42),'#a8a878',.05);m.horn('jaw',[(0,1.14,2.0),(0,1.24,2.12),(0,1.4,2.1)],.12,'#5a5a3a','#1c1c12',flat=.7,wide=(1,0,0),n=6)
    m.eye('head',(.3,1.64,1.8),.085,'full','#ffd42a',yaw=36,pitch=8,glow=1,one=True,lid=D,tilt=30);m.e('head',(-.29,1.64,1.78),(.15,.14,.08),'#101010',.02,one=True,pat=('none',0,1));m.horn('head',[(-.44,1.82,1.5),(-.2,1.72,1.86),(.1,1.86,1.88),(.4,1.98,1.5)],.03,'#101010',None,end=1,one=True,prof=(1,1),n=10)
    for i in range(4):m.horn('head',[(.18+.1*i,1.82-.05*i,1.4),(.3+.16*i,2.05-.1*i,1.25),(.36+.2*i,2.15-.12*i,1.0)],.08,D,'#a8a878')
    for i in range(5):m.horn('jaw',[(-.2+.1*i,1.02,1.8),(-.22+.11*i,.82,1.86),(-.2+.1*i,.62-.06*(i%2),1.78)],.045,D,'#6a8a5a',one=True)
    m.tube(['spine'],[(-1.25,1.2,.9),(-1.4,.9,1.05),(-1.3,.55,.95)],[.05,.05,.05],K,.02,one=True);m.horn('spine',[(-1.3,.75,1.0),(-1.3,.3,1.02)],.06,K,end=1,one=True);m.horn('spine',[(-1.75,.62,1.0),(-1.55,.32,1.02),(-1.3,.24,1.03),(-1.05,.32,1.02),(-.88,.62,1.0)],.08,K,'#6a6e7a',prof=(.1,1,1.2,1,.1),one=True,n=12);return m.build()
@hench('pirate',5.0)
def barreljack():
    W,D,I,F='#7a4824','#2c180e','#5a6068','#ff7a1a'
    m=biped('barreljack',W,W,hip=.95,sh=1.95,wide=1.0,chest=.9,waist=.86,head=(0,2.3,.1),neck=.6,arm=(.26,.3,.42),reach=(.7,.85),hand=.44,leg=(.3,.28,.3),stance=.45,hunch=.05,pat=('plank',.05,3),foot=.5,claw=False)
    m.e('chest',(0,1.75,.05),(1.0,.95,.92),W,.12,pat=('plank',.06,3));m.e('hips',(0,1.0,.03),(.84,.4,.78),W,.12,pat=('plank',.06,3));m.e('head',(0,2.62,.05),(.78,.1,.72),D,.03,pat=('plank',.03,3))
    for y,r in((2.45,.88),(2.1,1.0),(1.2,1.0),(.85,.84)):m.e('chest' if y>1.5 else 'hips',(0,y,.05),(r*1.02,.085,r*.95),I,.02,pat=('none',0,1))
    # staves torn open into a face, powder fire inside
    m.cut('chest',(.36,1.98,.86),(.24,.13,.3),F,.02,rt=(0,0,26));m.eye('chest',(.35,1.96,.74),.075,'full','#fff0a0',glow=1);m.e('chest',(.36,2.18,.92),(.3,.075,.14),D,.03,rt=(0,18,28),pat=('bark',.02,8));m.cut('chest',(0,1.52,.88),(.6,.2,.34),F,.02);m.bone('mouth','chest',(0,1.4,.6))
    for i in range(9):x=-.54+.135*i;z=1.0-.32*x*x;m.horn('chest' if i%2 else 'hips',[(x,1.78 if i%2 else 1.24,z),(x*1.02,1.5,z+.05),(x*.98,1.3 if i%2 else 1.72-.06*(i%3),z)],.11,'#a8703a',D,flat=.35,wide=(1,0,0),prof=(1,.95,.6,.05),n=5,seg=6,one=True)
    for x,y in((.62,2.32),(.75,1.65),(.28,2.32),(.7,1.32)):m.horn('chest',[(x,y,.82-.32*x*x+.1),(x*1.03,y,.98-.32*x*x+.1)],.055,'#8a929c',n=3,end=.7,gloss=1)
    # the fuse, and a crown of burning rope
    m.bone('fuse','head',(0,2.68,0));m.tube(['fuse'],[(0,2.65,0),(.1,2.95,-.05),(-.05,3.2,.05),(.08,3.42,0)],[.09,.07,.065,.05],'#c8b088',.03,('bark',.02,12),one=True);m.eye('fuse',(.08,3.46,0),.09,'full','#fff0a0',glow=1,one=True)
    for i in range(14):a=i*2.4;b=(i%5)*.3;m.horn('fuse',[(.08,3.46,0),(.08+math.sin(a)*.2,3.5+b*.4,math.cos(a)*.2),(.08+math.sin(a)*.42,3.55+b,math.cos(a)*.42)],.05,'#ffd04a','#ff4a10',glow=1,n=4,seg=5,one=True)
    s,e,w=m.S,m.E,m.W;m.c('aL2',e*.35+w*.65,w+V(0,-.12,.06),.42,.46,I,.05,('plate',.02,4));m.e('aL3',w+V(0,-.3,.1),(.44,.42,.44),'#6a4a34',.06,pat=('wrinkle',.03,5));
    for i in range(4):m.e('aL3',w+V(-.27+.18*i,-.42,.42),(.105,.17,.13),'#6a4a34',.03)
    for i in range(4):m.horn('aL3',[w+V(-.27+.18*i,-.32,.5),w+V(-.27+.18*i,-.32,.72)],.075,'#a8b0b8',gloss=1,n=4)
    for i in range(6):a=i*1.047;d=V(math.sin(a),0,math.cos(a));m.horn('aL2',[e*.35+w*.65+d*.4,e*.35+w*.65+d*.62],.06,'#a8b0b8',gloss=1,n=4)
    m.horn('bL2',[m.at('bL2')+V(.24,.1,0),m.at('bL3')+V(.24,.15,.05)],.05,I,end=1);return m.build()
@hench('pirate',6.6,arch='ray')
def wraithfin():
    N,U,E='#1c2c5a','#a8b8c8','#4affd8'
    m=Monster('wraithfin',.042);m.pat=('wrinkle',.012,3);Y=2.1;m.bone('hips','root',(0,Y,-.5));m.bone('spine','hips',(0,Y,-.1));m.bone('chest','spine',(0,Y,.2));m.bone('neck','chest',(0,Y,.5));m.bone('head','neck',(0,Y,.7));m.bone('jaw','head',(0,Y-.12,.75))
    m.e('chest',(0,Y,.1),(.75,.36,1.05),N,.2);m.e('chest',(0,Y-.14,.1),(.62,.26,.9),U,.12);m.e('head',(0,Y+.02,.85),(.6,.3,.42),N,.2)
    s,e,w,t=V(.55,Y,.1),V(1.35,Y+.22,-.05),V(2.15,Y+.4,-.4),V(2.95,Y+.25,-.95)
    m.bone('wL1','chest',s);m.bone('wL2','wL1',e);m.bone('wL3','wL2',w)
    for b,c,r in(('wL1',(.85,Y+.06,.05),(.65,.17,.85)),('wL2',(1.55,Y+.24,-.12),(.62,.12,.66)),('wL3',(2.2,Y+.36,-.42),(.52,.08,.46)),('wL3',(2.75,Y+.28,-.8),(.35,.05,.28))):m.e(b,c,r,N,.22,rt=(0,24,12))
    for i in range(8):u=(i+.5)/8;p=spline([s+V(0,0,-.6),e+V(0,0,-.55),w+V(0,0,-.4),t],8)[i];m.horn(['wL1','wL2','wL3'][min(2,int(u*3))],[p+V(0,0,.1),p+V(.06,-.12,-.3),p+V(.02,-.3-.2*(i%2),-.7-.25*(i%2))],.14,N,E,flat=.12,wide=(1,0,0),prof=(.8,1,.6,.03),glow=.25,n=6)
    # horns that funnel you into a mouth without a throat
    m.horn('head',[(.42,Y+.02,1.05),(.62,Y-.04,1.5),(.5,Y-.18,1.9),(.28,Y-.25,2.0)],.17,N,'#0a1230',flat=.5,wide=(0,1,0),n=11);m.cut('head',(0,Y-.06,1.22),(.44,.13,.36),'#02040a',.03);m.e('jaw',(0,Y-.22,1.05),(.42,.07,.32),U,.05)
    for i in range(12):a=math.radians(-80+14.5*i);m.horn('head',[(math.sin(a)*.4,Y+.05,.95+math.cos(a)*.36),(math.sin(a)*.39,Y-.08,1.0+math.cos(a)*.37),(math.sin(a)*.36,Y-.22-.05*(i%2),.97+math.cos(a)*.35)],.022,'#e8f4f0',E,glow=.3,n=5,seg=5,one=True)
    m.eye('head',(.5,Y+.17,.98),.1,'crescent',E,'#02060c',yaw=46,pitch=14,glow=1,lid='#0a1230',tilt=26);m.eye('head',(.36,Y+.26,.72),.05,'full',E,yaw=30,pitch=50,glow=1)
    # ribs of light under the skin, and a double tail with hooks
    for i in range(6):z=.45-.24*i;m.horn('chest' if i<3 else 'hips',[(.03,Y+.36-.02*i,z),(.35,Y+.3-.02*i,z-.06),(.62,Y+.14,z-.16)],.03,E,'#1a8a9a',glow=.9,n=7,seg=5)
    m.bone('tail1','hips',(0,Y,-1.0));m.bone('tail2','tail1',(0,Y+.05,-1.6));m.bone('tail3','tail2',(0,Y+.1,-2.2));
    for s in(-1,1):m.tube(['tail1','tail2','tail3'],[(s*.1,Y,-.85),(s*.25,Y+.02,-1.5),(s*.2,Y+.1,-2.2),(s*.5,Y+.05,-2.95)],[.17,.1,.07,.03],N,.08,one=True);m.horn('tail3',[(s*.45,Y+.06,-2.8),(s*.58,Y+.3,-3.1),(s*.45,Y+.55,-3.0)],.07,'#e8f4f0',E,one=True,glow=.4)
    spikes(m,['chest','hips','tail1'],[(0,Y+.36,.2),(0,Y+.3,-.7),(0,Y+.12,-1.3)],None,7,.32,.07,'#0a1230',E)
    m.paint=lambda P,N_,C:(C,np.clip((np.abs(P[:,0])-1.8)*.25,0,.3)*(P[:,1]>Y));return m.build()
@hench('pirate',6.0,arch='octo')
def captaininky():
    P,D,S,Y='#5a2a78','#241034','#e88a9a','#d8a83a'
    m=Monster('captaininky',.045);m.pat=('wart',.03,5);m.bone('hips','root',(0,1.35,0));m.bone('spine','hips',(0,1.65,0));m.bone('chest','spine',(0,1.95,-.05));m.bone('neck','chest',(0,2.2,0));m.bone('head','neck',(0,2.4,.05));m.bone('jaw','head',(0,1.95,.45))
    m.e('hips',(0,1.35,0),(.78,.45,.72),P,.25);m.e('head',(0,2.25,.1),(.72,.62,.66),P,.3);m.e('head',(0,2.85,-.35),(.78,.85,.75),P,.3);m.e('head',(-.3,3.1,-.6),(.4,.4,.4),P,.2,one=True)
    m.e('head',(.38,2.5,.55),(.32,.13,.24),D,.08,rt=(0,20,26));m.eye('head',(.36,2.32,.62),.16,'goat','#ffcf2a','#0c0408',yaw=28,glow=1,lid=D,tilt=28,cover=.45,one=True);m.eye('head',(-.36,2.32,.62),.16,'void','#e8f0f0','#d8d0c8',yaw=-28,glow=0,one=True,lid=D,tilt=28);m.cut('head',(-.38,2.36,.72),(.03,.42,.16),'#c890a0',.015,rt=(0,0,14),one=True)
    # a beard of small arms around a beak
    m.cut('head',(0,1.95,.68),(.24,.18,.24),'#3a0818',.05);m.horn('head',[(0,2.08,.7),(0,2.04,.95),(0,1.84,1.02)],.15,'#1a1416','#6a5a4a',flat=.8,wide=(1,0,0),gloss=.9);m.horn('jaw',[(0,1.82,.68),(0,1.78,.9),(0,1.9,1.0)],.12,'#1a1416','#6a5a4a',flat=.8,wide=(1,0,0),gloss=.9)
    for i in range(9):a=math.radians(-80+20*i);x,z=math.sin(a),math.cos(a);m.tube(['jaw'],[(x*.42,1.95,.2+z*.45),(x*.58,1.6,.3+z*.62),(x*.5,1.15-.1*(i%3),.3+z*.6),(x*.72,.95-.1*(i%2),.3+z*.78)],[.13,.1,.07,.03],P,.05,one=True)
    # the hat of the last captain
    m.e('head',(0,3.3,.12),(1.05,.09,.55),'#141826',.03,rt=(-14,0,0),pat=('none',0,1));m.e('head',(0,3.5,.0),(.52,.34,.42),'#141826',.06,rt=(-14,0,0),pat=('none',0,1));m.horn('head',[(-1.0,3.25,.15),(-.55,3.72,.42),(0,3.92,.52),(.55,3.72,.42),(1.0,3.25,.15)],.32,'#1c2234','#1c2234',flat=.14,wide=(0,1,.1),prof=(.1,.8,1.15,.8,.1),n=13,one=True);m.horn('head',[(-1.0,3.34,.22),(-.55,3.98,.5),(0,4.24,.6),(.55,3.98,.5),(1.0,3.34,.22)],.045,Y,None,end=1,prof=(1,1),n=17,gloss=.9,one=True)
    m.e('head',(0,3.72,.62),(.15,.15,.07),'#e8e0c8',.02,pat=('none',0,1));m.cut('head',(.055,3.74,.7),(.04,.045,.06),'#0a0a10',.01);m.horn('head',[(-.18,3.48,.62),(.18,3.62,.66)],.035,'#e8e0c8',end=1,one=True);m.horn('head',[(.18,3.48,.62),(-.18,3.62,.66)],.035,'#e8e0c8',end=1,one=True);m.horn('head',[(.6,3.6,.1),(1.0,4.05,-.15),(1.15,4.5,-.6)],.15,'#c8281e','#ff8a3a',flat=.18,wide=(1,0,.3),prof=(.5,1,.9,.05),one=True)
    for i,N,Q in tentacles(m,P,8,(0,1.35,0),0,[.36,.32,.26,.18,.07],1.75,1.3,suck=S,bones=3,curl=.75,k=.14,col2='#7a4098',off=0):
        if i==0:
            q=V(*Q[3]);band(m,N[2],(q[0]*.93,q[1]+.12,q[2]*.93),(.24,.24),.05,Y)
    m.horn('t3L3',[(.75,.6,-1.75),(.9,1.1,-2.0),(.95,1.75,-2.1)],.0001,Y,one=True)
    # a cutlass in one arm
    t=m.at('t1L3');q=t+V(.35,.05,.05);m.horn('t1L3',[q+V(0,.1,0),q+V(.12,.6,.25),q+V(.1,1.15,.6),q+V(-.05,1.6,1.05)],.17,'#c8d0d8','#8a98a0',flat=.1,wide=(0,-.5,1),prof=(.6,.9,1,.05),n=9,gloss=1,one=True);m.horn('t1L3',[q+V(-.2,.08,0),q+V(0,.22,.06),q+V(.2,.12,.12)],.08,Y,one=True,end=.8);return m.build()
