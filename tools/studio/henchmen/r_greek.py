from kit import *
@hench('greek',5.0)
def bronzebull():
    B,D,E='#8f5a26','#2a1a10','#ff7a1a'
    m=quad('bronzebull',B,'#6a4018',hip=(1.55,-1.05,.5),chest=(1.8,.5,.86),mid=(1.6,-.25,.6),head=(1.78,1.5),neck=(.62,.44),front=(.55,.75),back=(.45,-1.1),leg=(.4,.27,.24),foot=.27,claw=0,pat=('plate',.045,5),tail=([(0,1.7,-1.5),(0,1.5,-1.95),(.1,.9,-2.1),(0,.5,-2.3)],[.1,.06,.05,.05]))
    m.e('chest',(0,2.35,.15),(.62,.5,.75),D,.3,pat=('fur',.09,6));m.e('neck',(0,2.1,.85),(.5,.5,.5),D,.25,pat=('fur',.09,6))
    for b,p in(('fL3',m.FF),('bL3',m.BF)):m.c(b,p+V(-.09,-.04,.12),p+V(-.1,-.1,.3),.16,.13,'#1a1210',.03,('none',0,1));m.c(b,p+V(.09,-.04,.12),p+V(.1,-.1,.3),.16,.13,'#1a1210',.03,('none',0,1))
    # a mask of plates riveted over the skull
    m.e('head',(0,1.85,1.5),(.4,.42,.42),B,.14);m.tube(['head'],[(0,1.8,1.6),(0,1.55,1.98),(0,1.42,2.16)],[.32,.25,.23],B,.12,one=True);m.e('head',(0,1.95,1.72),(.16,.36,.1),'#c98a3a',.04,rt=(-34,0,0),pat=('none',0,1))
    for i in range(3):m.horn('head',[(.1+.1*i,2.1-.02*i,1.78-.05*i),(.11+.1*i,2.1-.02*i,1.86-.05*i)],.04,'#e8b45a',None,n=3,seg=7,end=.6,gloss=.9)
    m.cut('head',(.1,1.46,2.34),(.055,.075,.09),'#ff5a10',.03);m.cut('head',(0,1.28,2.0),(.24,.05,.26),'#ff6a10',.03);m.e('jaw',(0,1.2,1.9),(.2,.11,.3),D,.06);m.teeth('jaw',(0,1.24,1.92),.17,.26,-80,80,8,.09,1,.035,'#c9a060',.1)
    m.horn('head',[(math.sin(t)*.13,1.3-.13*math.cos(t)-.02,2.36+.05*math.sin(t*.5)) for t in np.linspace(-2.6,2.6,13)],.036,'#ffd060',None,end=1,n=20,prof=(1,1),gloss=1,one=True)
    m.eye('head',(.28,1.9,1.78),.095,'full',E,'#200',yaw=40,glow=1,lid=D,tilt=30);m.horn('head',[(.42,1.98,1.4),(.7,1.98,1.3),(.92,1.86,1.32)],.12,D,flat=.4,wide=(0,1,.3),prof=(.6,1,.7,.04))
    m.horn('head',[(.28,2.12,1.45),(.95,2.3,1.3),(1.4,2.2,1.65),(1.45,2.35,2.25),(1.3,2.62,2.6)],.24,'#d8c49a','#2a1a10',ridge=12,n=20,seg=10,gloss=.6)
    crown(m,'neck',(0,2.32,1.05),(.12,.35),8,.55,.12,'#b81e1e','#ff5a30',out=.2,tilt=-.5)
    m.paint=veins(E,3.0,.055,.9,only=lambda P:(np.abs(P[:,0])>.12)*(P[:,2]<1.3)*(P[:,1]>.6)*.9);return m.build()
@hench('greek',6.4)
def marblemunch():
    W,S,G='#d8d2c2','#8f8a7e','#c9a04a'
    m=biped('marblemunch',W,S,hip=1.15,sh=2.3,wide=.92,chest=.78,waist=.66,head=(0,2.95,.18),neck=.5,arm=(.34,.3,.42),reach=(.8,.85),hand=.46,leg=(.4,.36,.36),stance=.5,hunch=.12,pat=('rock',.03,3.2),foot=.52,claw=False)
    # a broken column for a body: grooves, and the capital of a temple for a head
    for i in range(9):a=math.radians(-72+18*i);x,z=math.sin(a),math.cos(a);m.cut('chest',(x*.98,1.85,z*.78+.08),(.045,.72,.06),'#4a463e',.03,one=True)
    m.e('head',(0,2.9,.2),(.6,.46,.52),W,.08);m.e('head',(0,3.34,.12),(.92,.13,.68),W,.05,pat=('none',0,1));m.e('head',(0,3.52,.12),(1.02,.09,.76),G,.03,pat=('none',0,1));m.e('head',(-.2,3.66,.05),(.7,.12,.55),S,.05,one=True)
    for t in np.linspace(0,13,46):
        r=.33*(1-t/16);m.e('head',(.86+math.cos(t)*r*.9,3.12+math.sin(t)*r,.3),(.07,.07,.36),W,.025,pat=('none',0,1))
    # an old carved face, split from top to bottom
    m.e('head',(0,2.98,.72),(.1,.22,.12),W,.06);m.e('head',(.22,3.14,.66),(.22,.07,.1),W,.05,rt=(0,0,24),pat=('none',0,1));m.cut('head',(.22,3.0,.72),(.15,.1,.13),'#0c0a10',.03);m.eye('head',(.22,2.99,.62),.055,'full','#8affd0',glow=1);m.cut('head',(.07,2.95,.7),(.018,.5,.3),'#2a2620',.02,rt=(0,0,9),one=True)
    m.cut('head',(0,2.6,.64),(.34,.13,.22),'#16121a',.03);m.e('jaw',(0,2.42,.52),(.42,.12,.24),S,.04)
    for i in range(7):x=-.27+.09*i;m.e('head' if i%2 else 'jaw',(x,2.68 if i%2 else 2.5,.72-.25*x*x),(.042,.075,.04),W,.012,pat=('none',0,1),one=True)
    for x,y,l in((.3,2.42,.5),(.1,2.36,.75),(.2,2.38,.6)):m.horn('jaw',[(x,y,.62),(x*1.1,y-l*.5,.68),(x*.9,y-l,.6)],.09,S,W,one=False)
    m.e('aL3',m.W+V(0,-.25,.08),(.46,.42,.44),W,.08,pat=('rock',.05,3));
    for i in range(4):m.e('aL3',m.W+V(-.26+.18*i,-.42,.4),(.1,.17,.13),W,.03,pat=('none',0,1))
    m.e('aL1',m.S+V(.1,.14,0),(.5,.3,.46),S,.06,pat=('rock',.06,3.4));spikes(m,'aL1',m.S+V(.1,.36,.25),m.S+V(.14,.36,-.3),3,.4,.12,W,S,back=0,seg=5)
    for i in range(12):a=i*.52;m.horn('chest',[(math.sin(a)*.86,2.12-.5*(math.cos(a)>0)*abs(math.cos(a)),math.cos(a)*.72+.1),(math.sin(a)*1.02,2.05-.5*(math.cos(a)>0)*abs(math.cos(a)),math.cos(a)*.9+.1),(math.sin(a)*1.0,1.85-.5*(math.cos(a)>0)*abs(math.cos(a)),math.cos(a)*.95+.1)],.11,'#3f6a34','#8ab04a',flat=.25,wide=(math.cos(a),0,-math.sin(a)),prof=(.4,1,.05),one=True)
    m.paint=veins('#8affd0',1.7,.03,.7,lo=1.0,hi=2.5);return m.build()
@hench('greek',7.4,arch='bird')
def stormharpy():
    P,D,G,L='#5b2f8a','#1d0f33','#ffc030','#fff39a'
    m=bird('stormharpy',P,'#8a62b8',body=(1.75,-.1,.5),chest=(2.1,.2,.72),head=(2.95,.55),neck=(.36,.28),wing=(.85,.95,.8),wy=2.4,feather=D,ftip=G,fl=1.7,nf=13,pat=('feather',.045,5.5),talon=.42,foot=.24,tl=1.3,up=.42)
    m.e('head',(0,3.02,.55),(.34,.36,.36),P,.12,pat=('feather',.03,8));m.e('head',(0,2.95,.8),(.24,.24,.16),'#d9c7a8',.08,pat=('none',0,1))
    m.horn('head',[(0,3.0,.84),(0,3.0,1.22),(0,2.82,1.48),(0,2.55,1.46)],.17,G,'#5a3008',flat=.75,wide=(1,0,0),prof=(1,.92,.6,.03),n=12,gloss=.8);m.horn('jaw',[(0,2.8,.82),(0,2.72,1.1),(0,2.66,1.28)],.11,'#c98a20','#5a3008',flat=.6,wide=(1,0,0),gloss=.8);m.tube(['jaw'],[(0,2.84,.85),(0,2.8,1.18)],[.05,.02],'#a01830',.02)
    m.eye('head',(.19,3.1,.8),.1,'star','#ffe95a','#1a0830',yaw=32,glow=1,lid=D,tilt=36);m.e('head',(.2,3.0,.86),(.05,.16,.04),D,.04,rt=(0,0,-14))
    for i in range(7):a=math.radians(-60+20*i);m.horn('head',[(math.sin(a)*.24,3.25,.42),(math.sin(a)*.42,3.62,.22),(math.sin(a)*.5+.05*(i%2),3.95-.12*abs(i-3),-.1)],.11,G if i%2 else P,L,flat=.3,wide=(1,0,0),one=True)
    for s in(.25,.5):m.horn('chest',[(s,2.5,.62),(s*1.15,2.32,.78),(s*.9,2.2,.72),(s*1.1,1.95,.82)],.06,L,G,glow=.9,n=4,seg=5,gloss=1)
    band(m,'neck',(0,2.55,.3),(.4,.36),.09,G,n=8,stud='#8af0ff')
    for i in range(5):u=i/4;p=V(.6,2.6,.02)*(1-u)+V(2.1,3.2,-.25)*u;m.horn('wL1' if u<.4 else 'wL2' if u<.7 else 'wL3',[p,p+V(.1,.3,.04),p+V(.02,.38,0),p+V(.16,.72,-.05)],.055,L,G,glow=1,n=4,seg=5)
    return m.build()
@hench('greek',4.8)
def shieldback():
    G,D,R,Y='#4c6b34','#22331a','#a31f1c','#d8a63a'
    m=quad('shieldback',G,'#8a9a56',hip=(1.05,-.85,.55),chest=(1.1,.55,.6),mid=(1.05,-.15,.62),head=(1.35,1.55),neck=(.44,.36),front=(.78,.72),back=(.72,-.95),leg=(.42,.34,.3),foot=.34,bend=.3,hock=.2,pat=('scale',.035,8),tail=([(0,.95,-1.3),(0,.7,-1.8),(0,.45,-2.2)],[.3,.18,.04]))
    m.e('spine',(0,1.55,-.15),(1.25,.95,1.5),R,.06,pat=('none',0,1),one=True);m.e('spine',(0,1.12,-.15),(1.38,.2,1.62),Y,.04,pat=('ring',.02,8))
    # his back is a shield wall
    for x,y,z,s in((0,2.42,.35,.42),(.62,2.25,-.1,.4),(0,2.5,-.55,.42),(.55,2.02,-.85,.36),(.72,2.0,.65,.34)):m.e('spine',(x,y,z),(s,.12,s*1.1),'#c62a22',.03,rt=(math.degrees(z*-.35)*-1,0,-math.degrees(x*.7)),pat=('none',0,1));m.horn('spine',[(x*.98,y+.05,z),(x*1.2,y+.38,z*1.08),(x*1.35,y+.62,z*1.15)],.14,Y,'#fff0b0',gloss=.8)
    for i in range(5):m.cut('spine',(.35+.2*i,1.55,1.18-.14*i),(.02,.6,.3),'#4a0c0a',.02)
    m.e('head',(0,1.42,1.62),(.34,.32,.42),G,.12);m.horn('head',[(0,1.42,1.98),(0,1.34,2.18),(0,1.14,2.16)],.15,'#3a3a22','#15150c',flat=.7,wide=(1,0,0),prof=(1,.8,.03),gloss=.6);m.cut('head',(0,1.2,1.85),(.26,.05,.26),'#3a0c10',.03);m.e('jaw',(0,1.1,1.7),(.27,.1,.32),'#8a9a56',.05)
    # an old iron helmet that has grown into his skull
    m.e('head',(0,1.68,1.5),(.44,.32,.46),'#7d8790',.03,pat=('none',0,1));m.e('head',(0,1.6,1.93),(.08,.26,.07),'#9aa6b0',.02,pat=('none',0,1));m.e('head',(.33,1.38,1.68),(.07,.3,.2),'#7d8790',.03,pat=('none',0,1));m.cut('head',(.19,1.55,1.95),(.13,.075,.16),'#0a0c08',.02);m.eye('head',(.19,1.54,1.84),.05,'goat','#ffcf3a','#0a0c08',yaw=14,glow=1);m.cut('head',(-.2,1.85,1.75),(.02,.16,.2),'#3a4046',.01,rt=(0,0,25),one=True)
    for i in range(11):u=i/10;m.horn('head',[(0,1.98-.12*abs(u-.4),1.85-.95*u),(0,2.3-.12*abs(u-.4),1.8-1.05*u),(0,2.58-.2*abs(u-.4),1.62-1.12*u)],.13,'#c81e1e','#4a0808',flat=.35,wide=(0,0,1),prof=(.7,1,.9,.1),gloss=.1)
    m.horn('jaw',[(.2,1.15,1.95),(.24,1.32,2.05),(.22,1.46,2.02)],.05,'#eadfc4');return m.build()
@hench('greek',6.0,arch='quad')
def emberhydra():
    R,D,Y='#b5341a','#4a0f0c','#f0a848'
    m=quad('emberhydra',R,Y,hip=(1.3,-.95,.62),chest=(1.6,.3,.8),mid=(1.4,-.35,.66),head=(3.15,1.15),neck=(.34,.26),front=(.66,.65),back=(.55,-1.0),leg=(.4,.28,.24),foot=.32,pat=('scale',.04,7),tail=([(0,1.25,-1.4),(.2,.8,-2.0),(-.1,.45,-2.7),(.2,.35,-3.4)],[.42,.3,.17,.03]))
    def skull(b,j,c,h):
        x,y,z=c;m.e(b,(x,y,z),(.27,.25,.34),R,.12,one=True);m.e(b,(x,y-.03,z+.38),(.18,.13,.26),R,.1,one=True);m.cut(b,(x,y-.16,z+.36),(.19,.06,.34),'#ff6a18',.03,one=True);m.e(j,(x,y-.26,z+.28),(.16,.07,.34),D,.04,one=True);m.teeth(b,(x,y-.12,z+.32),.15,.32,-100,100,9,.13,-1,.024);m.teeth(j,(x,y-.21,z+.3),.13,.3,-95,95,8,.1,1,.022)
        for s in(-1,1):m.eye(b,(x+s*.16,y+.09,z+.25),.065,h,'#ffe04a','#1a0400',yaw=s*38,pitch=10,glow=1,one=True,lid=D,tilt=30);m.horn(b,[(x+s*.14,y+.2,z-.05),(x+s*.3,y+.42,z-.3),(x+s*.28,y+.72,z-.45)],.08,'#3a1410','#f0c070',ridge=6,n=9,one=True);m.horn(b,[(x+s*.06,y+.04,z+.6),(x+s*.09,y+.15,z+.62)],.035,D,one=True,n=4)
        for i in range(5):m.horn(b,[(x,y+.2-.05*i,z+.1-.14*i),(x,y+.5-.07*i,z-.08-.18*i),(x,y+.75-.12*i,z-.35-.2*i)],.08,'#ff8a20','#ffe060',flat=.4,wide=(0,0,1),glow=.6,one=True)
    skull('head','jaw',(0,3.2,1.2),'slit')
    P=[V(.38,1.95,.45),V(1.05,2.2,.75),V(1.35,2.65,.95)];m.bone('hL1','chest',P[0]);m.bone('hL2','hL1',P[1]);m.bone('hL3','hL2',P[2]);m.bone('hL4','hL3',P[2]+V(.02,-.12,.15));m.tube(['hL1','hL2','hL3'],[V(.2,1.7,.35),P[0]+V(.15,0,.05),P[1],P[2]+V(0,-.02,-.02)],[.42,.32,.27,.23],R,.18)
    x=len(m.Q);skull('hL3','hL4',(1.38,2.72,1.12),'round');Q=m.Q[x:];
    for q in Q:
        import copy;n=q.copy();n[3]*=-1;n[18]*=-1;M=np.diag([-1,1,1.]);n[9:18]=(M@q[9:18].reshape(3,3)@M).reshape(-1);n[27]=m.idx(m.B[int(q[27])][0].replace('L','R'));m.Q.append(n)
    k=[p for p in m.parts];nm=[b[0] for b in m.B];mm={nm.index('hL3'),nm.index('hL4')}
    for p in k:
        if int(p[3][0]) in mm:m.parts.append([p[0]*V(-1,1,1),p[1][:,::-1],p[2].copy(),np.array([nm.index(nm[i].replace('L','R')) for i in p[3]]),p[4],p[5]])
    m.eyes+=[[e[0].replace('L','R'),-e[1],*e[2:]] for e in m.eyes if e[0]=='hL3']
    spikes(m,['chest','spine','spine','hips','tail1','tail2','tail3'],[(0,2.3,.1),(0,2.05,-.6),(0,1.85,-1.2),(0,1.05,-2.1),(0,.55,-2.8)],None,12,.42,.1,'#3a1410','#ff9a30',flat=.5,wide=(0,0,1))
    m.paint=veins('#ff8a20',2.6,.05,.9,only=lambda P:np.clip((1.9-P[:,1])*1.5,0,1)*(P[:,2]<.6));return m.build()
