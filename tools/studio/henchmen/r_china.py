from kit import *
@hench('china',5.0)
def jadelion():
    W,G,J,Y='#cfd8c4','#1f7a5c','#3fae86','#d8a63a'
    m=quad('jadelion',W,'#b9c4ae',hip=(1.35,-.95,.55),chest=(1.6,.5,.82),mid=(1.4,-.25,.6),head=(2.0,1.3),neck=(.6,.5),front=(.6,.75),back=(.5,-1.0),leg=(.38,.3,.27),foot=.34,pat=('plate',.02,5),tail=([(0,1.5,-1.4),(0,1.9,-1.9),(0,2.5,-1.9),(0,2.9,-1.6)],[.16,.18,.3,.06]))
    # a mane of carved curls
    n=0
    for ring,(rad,z,c) in enumerate(((.62,1.28,9),(.86,1.02,12),(1.02,.68,13))):
        for i in range(c):
            a=math.radians(-150+300*(i+.5)/c);x,y=math.sin(a)*rad,2.12+math.cos(a)*rad*.95;r=.2+.03*ring;m.e('neck' if ring else 'head',(x,y,z),(r,r,r*.9),G if (i+ring)%2 else J,.03,pat=('none',0,1),one=True)
            m.horn('neck' if ring else 'head',[(x+math.cos(t)*r*.55*(1-t/11),y+math.sin(t)*r*.55*(1-t/11),z+r*.8) for t in np.linspace(0,9,14)],.035,'#bff0d8',None,n=16,seg=5,end=.8,one=True)
    m.e('head',(0,2.12,1.42),(.5,.44,.42),W,.12);m.e('head',(.2,1.95,1.76),(.24,.18,.22),W,.1);m.e('head',(0,2.08,1.86),(.17,.11,.12),'#2a4a3c',.05,pat=('none',0,1))
    # square stone jaws and bulging temple eyes
    maw(m,(0,1.7,1.62),(.42,.14,.34),W,'#5a1414',.13,up=(8,.16),lo=(8,.14),a=80,tr=.05,jag=.15,tooth='#f4ead0');m.horn('head',[(.3,1.8,1.86),(.34,1.55,1.95),(.32,1.32,1.88)],.075,'#f4ead0',gloss=.8);m.horn('jaw',[(.2,1.58,1.9),(.21,1.78,1.98),(.2,1.95,1.95)],.055,'#f4ead0',gloss=.8)
    m.eye('head',(.25,2.32,1.72),.14,'double','#ffd84a','#1a0c04',yaw=24,glow=.9,lid=G,tilt=22)
    for i in range(3):m.horn('head',[(.14+.13*i,2.5,1.66-.05*i),(.2+.15*i,2.66,1.7-.05*i),(.34+.16*i,2.68,1.6-.05*i)],.075,G,J,flat=.6,wide=(0,0,1))
    m.horn('head',[(.42,2.48,1.35),(.62,2.72,1.25),(.6,2.95,1.1)],.15,W,G,flat=.4,wide=(1,0,.4),prof=(.8,1,.5,.03));m.horn('head',[(0,2.55,1.5),(0,2.85,1.4),(0,3.1,1.12)],.13,Y,'#fff0b0',ridge=5)
    m.horn('jaw',[(.12,1.45,1.85),(.16,1.15,1.95),(.05,.85,1.8)],.1,G,J,flat=.5,wide=(1,0,0))
    band(m,'chest',(0,1.62,.62),(.72,.86),.09,'#a31f1c',n=12,stud=Y);m.e('chest',(0,1.25,1.42),(.17,.19,.13),Y,.03,pat=('ring',.02,14))
    m.eye('fL3',m.FF+V(0,-.02,.42),.24,'full','#ffb52a',glow=.35,one=True);m.paint=veins('#2f8a66',2.2,.05,0);return m.build()
@hench('china',4.6,arch='float')
def lanternimp():
    R,D,Y,O='#b81c18','#3a0808','#e0a030','#ffb030'
    m=Monster('lanternimp',.042);m.bone('hips','root',(0,1.7,0));m.bone('spine','hips',(0,1.9,0));m.bone('chest','spine',(0,2.1,0));m.bone('neck','chest',(0,2.3,0));m.bone('head','neck',(0,2.4,0));m.bone('jaw','head',(0,2.0,.3));m.bone('tail1','hips',(0,1.25,0));m.bone('tail2','tail1',(0,.85,0));m.bone('tail3','tail2',(0,.45,0))
    m.e('head',(0,2.3,0),(1.02,.95,.95),R,.1,pat=('none',0,1));
    for i in range(12):a=2*math.pi*i/12;x,z=math.sin(a),math.cos(a);m.tube(['head'],[(x*.45,3.12,z*.42),(x*.95,2.75,z*.88),(x*1.08,2.28,z*1.0),(x*.92,1.78,z*.86),(x*.42,1.42,z*.4)],[.05,.06,.065,.06,.05],D,.04,one=True)
    m.e('head',(0,3.18,0),(.55,.13,.52),Y,.03,pat=('ring',.02,12));m.e('head',(0,1.42,0),(.52,.13,.5),Y,.03,pat=('ring',.02,12))
    # a face burnt through the paper
    m.e('head',(.4,2.78,.78),(.34,.11,.18),D,.05,rt=(0,24,32));m.cut('head',(.38,2.55,.86),(.25,.17,.3),'#ff9a20',.03,rt=(0,0,28));m.eye('head',(.38,2.53,.72),.09,'cross','#fff2b0','#5a1000',yaw=20,glow=1);m.cut('head',(0,2.36,.95),(.08,.12,.2),'#ff9a20',.02)
    m.cut('head',(0,1.95,.76),(.62,.2,.42),'#ff8a18',.03);m.e('jaw',(0,1.72,.62),(.58,.1,.38),D,.05)
    for i in range(7):x=-.45+.15*i;m.horn('head' if i%2 else 'jaw',[(x,2.18 if i%2 else 1.74,.98-.35*x*x),(x*.98,1.96,1.03-.35*x*x),(x*.95,1.78 if i%2 else 2.12,.99-.35*x*x)],.1,D,'#1a0404',flat=.4,wide=(1,0,0),one=True,n=5)
    m.horn('head',[(.5,2.95,.2),(.95,3.25,.15),(1.0,3.75,.3),(.8,4.0,.5)],.2,'#1a0c0a','#ff6a20',ridge=8,n=13,gloss=.7);m.horn('head',[(.95,2.55,-.05),(1.5,2.75,-.2),(1.85,2.65,-.35)],.22,D,R,flat=.25,wide=(0,1,.2),prof=(.5,1,.7,.03))
    m.horn('head',[(math.cos(t)*.24,3.42+math.sin(t)*.24,0) for t in np.linspace(-1.4,4.5,12)],.05,Y,None,end=1,prof=(1,1),n=18,gloss=.9,one=True)
    s,e,w=V(.85,2.0,.1),V(1.45,1.5,.05),V(1.75,1.3,.65);m.bone('aL1','head',s);m.bone('aL2','aL1',e);m.bone('aL3','aL2',w);m.tube(['aL1','aL2'],[s,e,w],[.13,.1,.12],D,.08,('ring',.015,14));m.e('aL3',w+V(0,-.02,.08),(.17,.15,.19),D,.08);fingers(m,'aL3',w+V(0,-.05,.18),4,.34,.055,D,claw='#ffb040',tip='#fff0b0',cl=.32,fan=.1,down=.6,fwd=.8)
    m.tube(['tail1','tail2','tail3'],[(0,1.4,0),(0,1.0,0),(.05,.6,.05),(0,.2,0)],[.14,.1,.09,.05],D,.08)
    for i in range(12):a=i*.52;x,z=math.sin(a),math.cos(a);m.horn(['tail2','tail3','tail3'],[(x*.08,.75,z*.08),(x*.26,.3,z*.26),(x*.2,-.35-.15*(i%3),z*.2)],.055,'#d82a20',O,n=7,seg=5,glow=.25,one=True)
    def p(P,N,C):f=np.clip(1-np.abs(P[:,1]-2.1)/1.0,0,1)*(C[:,0]>.2)*(C[:,1]<.09);h=(C[:,0]>.75)*(C[:,1]>.1)*(P[:,2]>.3);return C*(1+.5*f[:,None]),np.maximum(f*.5,h*1.)
    m.paint=p;return m.build()
@hench('china',5.2)
def bamboobandit():
    F,D,C,B,G='#9c3818','#24100c','#e8d4b4','#7fa03c','#1f4a40'
    m=biped('bamboobandit',F,D,hip=1.25,sh=2.1,wide=.6,chest=.58,waist=.46,head=(0,2.5,.42),neck=.3,arm=(.24,.2,.22),reach=(.52,.6),hand=.2,leg=(.32,.23,.2),stance=.42,hunch=.32,fore=.1,pat=('fur',.035,8),foot=.48,tail=([(0,1.2,-.4),(0,.9,-1.1),(.2,1.1,-1.8),(.35,1.8,-2.2)],[.2,.34,.36,.06]))
    m.e('head',(0,2.58,.5),(.42,.36,.38),F,.14);m.e('head',(.26,2.48,.62),(.2,.18,.2),C,.08);m.e('head',(0,2.42,.86),(.17,.13,.2),C,.08);m.e('head',(0,2.47,1.05),(.07,.05,.05),'#120606',.02,pat=('none',0,1));maw(m,(0,2.3,.82),(.15,.055,.18),C,jh=.06,up=(6,.09),lo=(5,.07),tr=.02);m.horn('head',[(.08,2.34,.96),(.09,2.2,1.0),(.08,2.06,.96)],.03,'#fff0d0',gloss=.9)
    # a torn hood and a mask pulled over one side
    m.e('head',(0,2.74,.34),(.48,.32,.46),G,.05,pat=('wrinkle',.03,3));m.cut('head',(0,2.56,.98),(.36,.24,.34),F,.05);m.e('head',(0,2.6,.74),(.4,.09,.2),D,.04,pat=('none',0,1));m.eye('head',(.17,2.61,.88),.07,'slit','#c8ff4a','#0a1004',yaw=20,glow=1,lid=D,tilt=30);m.e('neck',(0,2.18,.28),(.52,.2,.46),G,.08,pat=('wrinkle',.04,3));m.horn('neck',[(-.2,2.2,-.15),(-.45,2.05,-.7),(-.35,1.75,-1.3)],.2,G,'#0f2a24',flat=.25,wide=(.3,1,0),prof=(.6,1,.9,.1),one=True)
    m.horn('head',[(.3,2.86,.32),(.46,3.1,.3),(.46,3.3,.15)],.17,F,C,flat=.4,wide=(1,0,.4),prof=(1,1,.5,.03))
    for i in range(3):m.cut('chest',(0,1.8-.14*i,.72),(.34,.018,.2),'#d8a080',.015,rt=(0,0,14))
    band(m,'spine',(0,1.5,.08),(.5,.44),.13,'#c9942a',n=0,pat=('ring',.03,10));m.horn('hips',[(.2,1.35,.36),(.24,1.0,.42),(.2,.7,.34)],.14,G,flat=.25,wide=(1,0,0),prof=(.8,1,.8,.3))
    # the staff: a split bamboo with a blade at both ends, held in the left hand
    w=m.W+V(0,-.16,.12);d=V(-.92,.32,.1);d/=np.linalg.norm(d)
    for i in range(7):a,b=w+d*(-1.35+.56*i),w+d*(-1.35+.56*(i+1));m.horn('aL3',[a,(a+b)/2,b],.085,B,'#4a6a20',prof=(1.15,.88,1.15),n=7,seg=9,gloss=.5,one=True)
    for s,q in((-1,w-d*1.35),(1,w+d*2.57)):m.horn('aL3',[q,q+d*s*.35+V(0,.05,0),q+d*s*.85+V(0,-.12,0)],.17,'#dfe6ea','#8a98a0',flat=.12,wide=(0,1,0),prof=(.5,1,.7,.02),gloss=1,one=True);m.horn('aL3',[q,q+V(.05,-.2,.02),q+V(-.02,-.42,0)],.05,'#c81e1e',one=True)
    fingers(m,'aL3',m.W+V(0,-.1,.1),4,.16,.055,D,cl=.18,fan=.08);m.paint=stripes(lambda x,y,z:np.sin(np.hypot(y*2,z)*7.5)*(z<-.75),'#2a0f0a',.85);return m.build()
@hench('china',4.7)
def belltoad():
    P,U,B,D='#5a3f7a','#b8a888','#9a7a34','#241636'
    m=quad('belltoad',P,U,hip=(.95,-.7,.72),chest=(1.1,.35,.9),mid=(1.0,-.15,.85),head=(1.35,.95),neck=(.75,.7),front=(.85,.6),back=(.95,-.6),leg=(.36,.26,.22),foot=.3,bend=.05,hock=.65,claw=0,pat=('wart',.06,5.5))
    m.e('bL1',(1.15,.85,-.35),(.42,.42,.72),P,.2);m.e('head',(0,1.35,.95),(.95,.52,.72),P,.2);m.e('jaw',(0,.98,.95),(.98,.3,.74),U,.05,pat=('wrinkle',.03,3));m.cut('head',(0,1.16,1.3),(.92,.055,.5),'#6a1430',.03);m.e('jaw',(0,.8,.95),(.7,.38,.55),U,.2,pat=('wrinkle',.03,3))
    m.teeth('head',(0,1.2,1.0),.86,.66,-84,84,17,.12,-1,.035,jag=.6);m.teeth('jaw',(0,1.1,1.02),.82,.64,-60,60,5,.26,1,.05)
    m.e('head',(.5,1.78,1.02),(.27,.27,.27),P,.12);m.eye('head',(.53,1.82,1.12),.21,'goat','#e8ff5a','#0c0a04',yaw=28,pitch=6,glow=.9,lid=D,tilt=24,cover=.55);m.cut('head',(.12,1.5,1.66),(.03,.025,.05),D,.02)
    for x,y,z in((.8,1.25,1.35),(.88,1.05,1.1),(.62,1.42,1.5)):m.e('head',(x,y,z),(.1,.1,.1),'#a86ac0',.04,pat=('none',0,1))
    for b,p in(('fL3',m.FF),('bL3',m.BF)):
        for a in(-.6,-.2,.2,.6):d=V(math.sin(a),0,math.cos(a));m.c(b,p+d*.1,p+d*.52+V(0,-.08,0),.085,.06,P,.06);m.e(b,p+d*.55+V(0,-.08,0),(.1,.07,.1),'#a86ac0',.04)
    # the bell: he grew into it. Cracked bronze, green with age, a clapper of bone
    L=[(0,2.55),(.42,2.5),(.72,2.2),(.86,1.7),(1.0,1.35),(1.22,1.12)]
    for i,(r,y) in enumerate(L[1:]):m.e('spine',(0,y,-.35),(r,.2+.1*(i==0),r*1.02),B,.05 if i else .12,pat=('ring',.02,6))
    m.e('spine',(0,1.9,-.35),(.8,.7,.82),B,.1,pat=('plate',.02,4));m.e('spine',(0,1.55,-.35),(.98,.07,1.0),'#d8b04a',.02,pat=('none',0,1));m.e('spine',(0,2.2,-.35),(.76,.06,.78),'#d8b04a',.02,pat=('none',0,1))
    for i in range(10):a=2*math.pi*(i+.5)/10;x,z=math.sin(a),math.cos(a);m.horn('spine',[(x*.84,1.85,z*.86-.35),(x*1.0,1.87,z*1.0-.35),(x*1.12,1.95,z*1.14-.35)],.09,'#d8b04a','#5a4418',n=5,gloss=.9,one=True)
    m.horn('spine',[(math.cos(t)*.24,2.78+math.sin(t)*.25,-.35) for t in np.linspace(-.9,4.05,12)],.085,'#6a5020',None,end=1,prof=(1,1),n=16,gloss=.8,one=True);m.cut('spine',(.5,1.75,.35),(.05,.55,.3),'#120a06',.02,rt=(0,0,-22),one=True)
    m.paint=lambda Pp,N,C:C*(1-(q:=np.clip(np.sin(Pp[:,0]*7+Pp[:,1]*3)*np.sin(Pp[:,2]*6)-.1,0,1)*((Pp[:,1]>1.25)&(Pp[:,2]<.55))*.8)[:,None])+rgb('#3f8a78')*q[:,None];return m.build()
@hench('china',6.2,arch='serpent')
def clouddragon():
    B,D,W,Y='#2f7fb8','#123a5e','#e6e4d4','#e0a838'
    m=serpent('clouddragon',B,P=way([(1.6,.45,-2.6),(.4,.35,-2.9),(-1.2,.55,-2.2),(-1.5,.9,-.9),(-.4,1.1,-.3),(.75,1.35,-.5),(.8,2.1,-.7),(.1,2.75,-.35),(0,3.05,.35)]),R=[.04,.2,.33,.42,.48,.5,.46,.4,.36],n=tails(),pat=('scale',.045,7),k=.1,col2='#5aa8d8')
    H=V(0,3.15,.6);m.e('head',H,(.38,.34,.42),B,.14);m.e('head',H+V(0,-.05,.5),(.24,.17,.4),B,.1);m.e('head',H+V(.12,.06,.82),(.11,.1,.12),W,.05);maw(m,(0,2.94,1.08),(.22,.09,.42),W,'#7a1420',.09,up=(13,.14),lo=(12,.12),a=105,tr=.026,tongue='#c83a5a');m.horn('head',[(.15,3.0,1.38),(.17,2.8,1.45),(.15,2.62,1.4)],.04,'#fff4dc',gloss=.9)
    m.eye('head',H+V(.24,.13,.28),.1,'crescent','#7affff','#041018',yaw=34,glow=1,lid=D,tilt=32)
    m.horn('head',[(.18,3.42,.45),(.4,3.85,.15),(.75,4.25,.05),(.95,4.75,-.15)],.11,Y,'#fff0c0',ridge=8,n=14);m.horn('head',[(.42,3.88,.13),(.3,4.25,.3),(.42,4.5,.4)],.07,Y,'#fff0c0');m.horn('head',[(.72,4.2,.05),(1.05,4.35,.2),(1.3,4.6,.2)],.06,Y,'#fff0c0')
    m.horn(['head'],[(.2,3.08,1.35),(.7,2.9,1.6),(1.05,3.15,1.3),(1.5,2.85,1.0)],.035,W,Y,n=16,seg=5)
    for i in range(9):a=math.radians(-120+30*i);x,y=math.sin(a),math.cos(a);m.horn('head',[(x*.3,3.1+y*.3,.4),(x*.62,3.1+y*.62,.1),(x*.85,3.1+y*.9,-.4)],.13,W,B,flat=.35,wide=(y,-x,0),one=True)
    for i in range(5):m.horn('jaw',[(.05*i-.1,2.78,1.0),(.06*i-.12,2.45,1.05),(.05*i-.1,2.15-.08*(i%2),.85)],.05,W,'#9ab8c8',one=True,seg=5)
    L=spline(way([(1.6,.45,-2.6),(.4,.35,-2.9),(-1.2,.55,-2.2),(-1.5,.9,-.9),(-.4,1.1,-.3),(.75,1.35,-.5),(.8,2.1,-.7),(.1,2.75,-.35)]),26);nm=[f'tail{i}' for i in range(tails(),0,-1)]+['hips','spine','chest']
    for i in range(3,26):p=L[i];T=L[min(25,i+1)]-L[i-1];T/=np.linalg.norm(T);u=V(0,1,0)-T*T[1];u/=np.linalg.norm(u)+1e-6;u=u if i<20 or LONG else V(0,.2,-1);h=.35+.2*math.sin(i*.9)**2;m.horn(nm[min(len(nm)-1,i*(len(nm)+1)//26)],[p+u*.36,p+u*(.36+h*.7)-T*.12,p+u*(.36+h)-T*.35],.12,Y,'#fff0c0',flat=.4,wide=T,one=True,n=6,seg=6)
    # short arms with hooked talons, and the storm he lies on
    s,e,w=V(.35,2.2,-.45),V(.95,1.9,-.1),V(1.05,1.55,.5);m.bone('aL1','chest',s);m.bone('aL2','aL1',e);m.bone('aL3','aL2',w);m.tube(['aL1','aL2'],[s,e,w],[.22,.16,.12],B,.12);m.e('aL3',w,(.15,.12,.18),B,.08);m.claws('aL3',w+V(0,-.03,.14),4,.42,.055,.8,Y,'#fff0c0',fan=.08,up=.1)
    for x,y,z,r in((-1.0,.25,-1.6,.7),(.2,.22,-2.4,.75),(-.3,.3,-.6,.75),(.9,.28,-1.2,.72),(1.3,.2,-2.3,.55),(-1.6,.22,-.9,.55),(.5,.2,.05,.5))*(not LONG):m.e('root',(x,y,z),(r,r*.42,r*.85),'#8f9fb8',.3,pat=('wart',.05,3),one=True)
    return m.build()
