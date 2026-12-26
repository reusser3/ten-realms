from kit import *
@hench('sky',6.4,arch='ray')
def ribbonkite():
    T,D,O,Y='#18908a','#0a3a40','#e8602a','#f0c050'
    m=Monster('ribbonkite',.04);m.pat=('feather',.02,7);Y0=2.2;m.bone('hips','root',(0,Y0,-.4));m.bone('spine','hips',(0,Y0,-.1));m.bone('chest','spine',(0,Y0,.15));m.bone('neck','chest',(0,Y0+.05,.5));m.bone('head','neck',(0,Y0+.1,.75));m.bone('jaw','head',(0,Y0,.85))
    m.e('chest',(0,Y0,0),(.36,.32,.75),T,.15);m.tube(['chest','neck','head'],[(0,Y0,.4),(0,Y0+.08,.75),(0,Y0+.12,1.0)],[.3,.25,.24],T,.12,one=True);m.e('hips',(0,Y0-.02,-.6),(.25,.22,.55),D,.15)
    # wings of torn paper on brass spars, with edges like razors
    s,e,w,t=V(.28,Y0+.05,.3),V(1.15,Y0+.42,.25),V(2.05,Y0+.72,-.05),V(2.95,Y0+.8,-.55);m.bone('wL1','chest',s);m.bone('wL2','wL1',e);m.bone('wL3','wL2',w);m.horn(['wL1','wL2','wL3'],[s,e,w,t],.09,Y,None,end=.4,n=14,gloss=.9)
    B=[[e,V(1.25,Y0+.2,-.5),V(1.3,Y0-.1,-1.35)],[w,V(2.15,Y0+.5,-.7),V(2.2,Y0+.15,-1.7)],[t,V(3.0,Y0+.65,-.95),V(3.15,Y0+.35,-1.5)]]
    A=[[s,V(.3,Y0,-.4),V(.25,Y0-.1,-1.1)]]+B
    for i,f in enumerate(A):m.horn(['chest','wL2','wL3','wL3'][i],f,.045,Y,n=8,seg=5)
    for i in range(3):membrane(m,(T if i%2 else O,D),A[i:i+2],(['wL1','wL2'],['wL2','wL3'],['wL3'])[i],edge=.4)
    m.horn('wL3',[t,t+V(.35,.08,-.15),t+V(.75,-.05,-.55)],.13,'#e8f0f4','#a8b8c0',flat=.1,wide=(0,0,1),prof=(.6,1,.03),gloss=1)
    # a mask painted on by the child, and what is under it
    m.e('head',(0,Y0+.18,1.18),(.34,.36,.12),'#f0e8d8',.03,pat=('none',0,1));m.cut('head',(.15,Y0+.28,1.3),(.1,.055,.1),'#050810',.02,rt=(0,0,30));m.eye('head',(.15,Y0+.28,1.2),.05,'full','#4affff',glow=1);m.e('head',(.15,Y0+.42,1.27),(.14,.035,.05),O,.02,rt=(0,0,28),pat=('none',0,1));m.e('head',(.17,Y0+.13,1.28),(.025,.14,.03),O,.02,pat=('none',0,1));m.cut('head',(.05,Y0+.15,1.28),(.14,.02,.1),'#1a1418',.01,rt=(0,0,62),one=True)
    m.cut('head',(0,Y0-.02,1.24),(.23,.07,.14),'#2a0610',.02);m.e('jaw',(0,Y0-.13,1.15),(.22,.05,.12),'#f0e8d8',.03,pat=('none',0,1));m.teeth('head',(0,Y0+.03,1.12),.2,.16,-80,80,12,.09,-1,.016,'#1a1418',.2);m.teeth('jaw',(0,Y0-.09,1.12),.19,.16,-80,80,11,.09,1,.016,'#1a1418',.2)
    m.horn('head',[(.24,Y0+.4,1.05),(.5,Y0+.78,.85),(.55,Y0+1.25,.6)],.16,O,Y,flat=.12,wide=(1,-.3,0),prof=(.5,1,.7,.02));m.horn('head',[(0,Y0+.5,1.1),(0,Y0+.95,.95),(0,Y0+1.4,.6)],.14,T,Y,flat=.15,wide=(1,0,0),prof=(.6,1,.7,.02))
    pr='hips'
    for i,p in enumerate(((0,Y0,-1.05),(0,Y0+.05,-1.8),(0,Y0-.1,-2.6),(0,Y0+.1,-3.4))):m.bone(f'tail{i+1}',pr,p);pr=f'tail{i+1}'
    for s,c,q in((-.55,O,.25),(0,Y,0),(.55,T,-.2)):m.horn(['tail1','tail2','tail3','tail4'],[(s*.2,Y0,-.95),(s*.8,Y0+.25+q,-1.7),(s*.6,Y0-.25+q,-2.5),(s*1.2,Y0+.2+q,-3.3),(s*1.1,Y0-.1+q,-4.1)],.17,c,D,flat=.08,wide=(1,0,0),prof=(.5,1,.9,1,.1),n=18,seg=6,one=True)
    for i in range(3):p=(0,Y0+[.05,-.02,.0][i],-1.4-.85*i);m.horn(f'tail{i+2}',[(-.42,p[1],p[2]),(0,p[1],p[2]),(.42,p[1],p[2])],.13,O if i%2 else Y,flat=.25,wide=(0,1,0),prof=(1,.12,1),end=1,n=7,one=True)
    return m.build()
@hench('sky',6.4,arch='float')
def brassbuoy():
    B,D,R,W='#b8842a','#3a2814','#b82a20','#e0d0a8'
    m=Monster('brassbuoy',.05);m.pat=('none',0,5);m.bone('hips','root',(0,1.3,0));m.bone('spine','hips',(0,1.5,0));m.bone('chest','spine',(0,1.7,0));m.bone('neck','chest',(0,2.2,0));m.bone('head','neck',(0,1.5,.1));m.bone('jaw','head',(0,1.15,.3));m.bone('bag','chest',(0,3.2,0))
    # an envelope patched too often, ribs pressing through it
    m.e('bag',(0,3.75,0),(1.45,1.5,1.45),W,.1);m.e('bag',(0,2.6,0),(.75,.5,.75),W,.4)
    for i in range(14):a=2*math.pi*i/14;x,z=math.sin(a),math.cos(a);m.horn('bag',[(x*.72,2.45,z*.72),(x*1.42,3.2,z*1.42),(x*1.42,4.2,z*1.42),(x*.3,5.22,z*.3)],.06,D,None,end=1,prof=(1,1),n=16,seg=5,one=True)
    band(m,'bag',(0,3.55,0),(1.5,1.5),.09,B,n=18,stud='#e8b04a');crown(m,'bag',(0,5.15,0),(.3,.3),7,.6,.14,B,'#fff0b0',out=.4,flat=.6);m.horn('bag',[(0,5.2,0),(0,6.0,0)],.12,B,'#fff0b0',one=True)
    for x,y,z,r in((.85,3.9,1.05,.32),(-.95,3.3,.98,.26),(.2,4.6,1.12,.25)):m.e('bag',(x,y,z),(r,r,.14),'#8a7a5a',.02,rt=(-10,x*50,0),pat=('wrinkle',.03,6),one=True)
    # a diver's helmet with something behind the glass
    m.e('head',(0,1.45,0),(.72,.68,.7),B,.06,pat=('plate',.02,4));m.e('hips',(0,.95,0),(.62,.22,.6),D,.05);m.horn('head',[(.27,1.58,.55),(.3,1.6,.82)],.26,'#8a6220',None,end=1,prof=(1,1),n=4,seg=18,gloss=.9);m.eye('head',(.3,1.6,.7),.2,'round','#ff4a1a','#100404',yaw=8,glow=1,lid=D,tilt=26,cover=.35);m.horn('head',[(0,1.98,.35),(0,2.02,.56)],.17,'#8a6220',None,end=1,prof=(1,1),n=4,seg=16,one=True,gloss=.9);m.eye('head',(0,2.0,.42),.13,'cross','#ffb02a','#1a0800',glow=1,pitch=14,one=True)
    m.cut('head',(0,1.12,.6),(.4,.12,.24),'#2a0a06',.03);m.e('jaw',(0,.95,.5),(.42,.09,.26),D,.03)
    for i in range(8):x=-.35+.1*i;m.horn('head' if i%2 else 'jaw',[(x,1.26 if i%2 else .98,.74-.4*x*x),(x,1.1 if i%2 else 1.14,.8-.4*x*x),(x,.98 if i%2 else 1.26,.76-.4*x*x)],.055,'#c8ccd0',D,flat=.4,wide=(1,0,0),one=True,n=4,gloss=1)
    for i in range(6):a=2*math.pi*(i+.5)/6;x,z=math.sin(a),math.cos(a);m.horn('chest',[(x*.62,1.85,z*.6),(x*.68,2.5,z*.68)],.035,D,end=1,one=True)
    # arms of pipe that end in hooks, and a rack of bombs
    s,e,w=V(.68,1.35,.05),V(1.25,1.0,.1),V(1.45,.65,.6);m.bone('aL1','head',s);m.bone('aL2','aL1',e);m.bone('aL3','aL2',w);m.tube(['aL1','aL2'],[s,e,w],[.13,.11,.13],D,.05,('ring',.025,14));m.horn('aL3',[w,w+V(0,-.1,.4),w+V(0,-.42,.55),w+V(0,-.62,.3),w+V(0,-.5,.08)],.1,'#a8b0b8','#e8f0f4',n=13,gloss=1);m.bone('tail1','hips',(0,.75,0));m.bone('tail2','tail1',(0,.45,0));m.bone('tail3','tail2',(0,.2,0))
    for x,z in((.3,.25),(.3,-.25),(0,-.42)):m.e('tail1',(x,.5,z),(.2,.27,.2),'#1a1a20',.02);m.horn('tail1',[(x,.72,z),(x,.95,z)],.04,D,end=1,one=x==0);m.horn('tail1',[(x,.25,z),(x,.1,z)],.1,R,one=x==0)
    m.paint=stripes(lambda x,y,z:np.sin(np.arctan2(x,z)*7)*(y>2.35),R,.85);return m.build()
@hench('sky',5.4)
def nimbusram():
    W,D,Y,E='#8a94b0','#262c44','#e0a83a','#5ac8ff'
    m=quad('nimbusram',W,'#c0c8d8',hip=(1.5,-.95,.6),chest=(1.75,.5,.8),mid=(1.55,-.25,.66),head=(1.95,1.5),neck=(.6,.42),front=(.52,.72),back=(.46,-1.05),leg=(.27,.18,.16),foot=.2,claw=0,bend=.15,hock=.34,pat=('wart',.05,4))
    g=np.random.default_rng(9)
    for i in range(46):
        a=g.uniform(-2.3,2.3);z=g.uniform(-1.4,.95);r=g.uniform(.2,.36);q=.75 if z>-.1 else .62;m.e('chest' if z>.2 else 'spine' if z>-.6 else 'hips',(math.sin(a)*q,1.68+math.cos(a)*q*.92,z),(r,r*.9,r),'#6a7494' if math.cos(a)<.1 else '#b8c0d4',.07,pat=('wart',.03,6),one=True)
    for b,p in(('fL3',m.FF),('bL3',m.BF)):
        for s in(-1,1):m.c(b,p+V(.08*s,-.04,.1),p+V(.09*s,-.1,.28),.14,.1,Y,.02,('none',0,1))
    # a face carved from thundercloud, no eyelids, lightning where the wool parts
    m.e('head',(0,2.02,1.5),(.35,.36,.38),D,.12);m.tube(['head'],[(0,1.98,1.65),(0,1.78,1.98),(0,1.66,2.16)],[.27,.21,.2],D,.1,one=True);m.e('head',(0,1.72,2.3),(.15,.08,.08),'#0a0c16',.03,pat=('none',0,1));m.cut('head',(0,1.52,2.02),(.24,.08,.26),'#0a2a5a',.03);m.e('jaw',(0,1.4,1.92),(.2,.09,.28),D,.05);m.teeth('head',(0,1.58,2.0),.2,.24,-85,85,8,.13,-1,.036,'#d8e8f8',.4);m.teeth('jaw',(0,1.46,1.98),.18,.24,-80,80,7,.12,1,.034,'#d8e8f8',.4)
    m.eye('head',(.26,2.08,1.78),.1,'full',E,yaw=34,glow=1,sy=.55,roll=26);m.e('head',(.25,2.19,1.78),(.2,.06,.14),'#10142a',.04,rt=(0,24,28))
    for i in range(5):a=math.radians(-60+30*i);m.e('head',(math.sin(a)*.26,2.34+.06*math.cos(a),1.4),(.19,.17,.2),'#b8c0d4',.05,one=True)
    m.horn('head',[(.28,2.22,1.4),(.75,2.42,1.1),(1.1,2.1,.95),(1.05,1.6,1.25),(.8,1.45,1.75),(.95,1.62,2.3)],.24,Y,'#fff0c0',ridge=17,n=32,seg=11,gloss=.8,prof=(1,.95,.85,.65,.4,.03))
    for P in([(.55,2.3,.6),(.95,2.6,.5),(.8,2.75,.35),(1.3,3.15,.2)],[(.3,2.4,-.3),(.5,2.8,-.45),(.3,2.95,-.5),(.6,3.45,-.8)],[(.6,1.9,-.9),(1.0,2.1,-1.1),(.95,2.3,-1.2),(1.35,2.6,-1.5)]):m.horn('chest' if P[0][2]>0 else 'hips',P,.055,E,'#f0fbff',glow=1,n=4,seg=5)
    for i in range(3):m.horn('hips',[(0,1.7,-1.45),(-.15+.15*i,1.6,-1.8),(-.3+.3*i,1.3-.1*i,-2.1)],.09,E,'#f0fbff',glow=.8,one=True,n=5)
    return m.build()
@hench('sky',6.0,arch='float')
def squall():
    P,D,Y,E='#4a3a80','#1a1434','#e0a83a','#6adcff'
    m=biped('squall',P,'#6a58a8',hip=1.5,sh=2.45,wide=.85,chest=.82,waist=.55,head=(0,2.85,.45),neck=.42,arm=(.38,.32,.32),reach=(.65,.75),hand=.3,leg=(.05,.05,.05),stance=.1,hunch=.3,pat=('wrinkle',.03,2.6),foot=.05,claw=False)
    m.Q=[q for q in m.Q if not m.B[int(q[27])][0].startswith('b')];m.legs=[]
    # below the belt he is only weather
    for i,(y,r) in enumerate(((1.4,.62),(1.05,.55),(.72,.42),(.42,.3),(.15,.18))):
        if i:m.bone(f'tail{i}','hips' if i==1 else f'tail{i-1}',(0,y,0))
        m.e(f'tail{i}' if i else 'hips',(.08*math.sin(i*2),y,.08*math.cos(i*2)),(r*1.25,.2,r*1.2),'#5a5a8a' if i%2 else D,.12,rt=(8*math.sin(i*2),0,10*math.cos(i*2)),pat=('fur',.05,5),one=True)
        for j in range(7):a=j*.9+i*.7;R=r*1.2;m.horn(f'tail{i}' if i else 'hips',[(math.sin(a)*R,y,math.cos(a)*R),(math.sin(a+.4)*R*1.3,y+.03,math.cos(a+.4)*R*1.3),(math.sin(a+.9)*R*1.45,y-.12,math.cos(a+.9)*R*1.45)],.13,'#8a88b8',D,flat=.5,one=True,n=6)
    m.e('head',(0,2.9,.5),(.4,.42,.4),P,.12);m.e('head',(.25,3.08,.76),(.22,.085,.16),D,.05,rt=(0,16,30));m.eye('head',(.18,2.94,.82),.085,'star',E,'#0a0820',yaw=18,glow=1);m.e('head',(0,2.86,.92),(.09,.16,.1),P,.05);m.cut('head',(0,2.6,.78),(.28,.15,.24),'#0a2a6a',.03);m.e('jaw',(0,2.42,.68),(.33,.13,.3),P,.05);m.teeth('head',(0,2.7,.72),.24,.24,-75,75,7,.13,-1,.034,'#e8f4ff');m.horn('jaw',[(.16,2.5,.9),(.2,2.72,.98),(.18,2.9,.94)],.05,'#e8f4ff')
    g=np.random.default_rng(3)
    for i in range(16):a=i*2.4;r=.34*math.sqrt((i+.5)/16);m.e('head',(math.sin(a)*r*1.3,3.32+.12*(1-r*2),.35+math.cos(a)*r*1.1),(.19,.17,.19),'#c8cce0',.05,pat=('wart',.02,7),one=True)
    for i in range(9):a=math.radians(-80+20*i);m.e('jaw',(math.sin(a)*.33,2.32-.1*math.cos(a),.6+math.cos(a)*.28),(.13,.16,.13),'#c8cce0',.05,one=True);m.horn('jaw',[(math.sin(a)*.3,2.25,.62+math.cos(a)*.28),(math.sin(a)*.36,1.9,.75+math.cos(a)*.3),(math.sin(a)*.2,1.5+.15*(i%2),.7+math.cos(a)*.28)],.1,'#c8cce0','#7a80a8',flat=.6,one=True)
    m.horn('head',[(.32,3.2,.45),(.72,3.45,.35),(.82,3.95,.5),(.6,4.25,.75)],.15,Y,'#fff0c0',ridge=7,n=14,gloss=.8)
    for b,p in(('aL2',m.E*.25+m.W*.75),):band(m,b,p,(.36,.36),.13,Y,n=6,stud=E)
    band(m,'spine',(0,1.68,.06),(.62,.55),.11,Y,n=8,stud=E);fingers(m,'aL3',m.W+V(0,-.12,.1),4,.26,.085,P,claw=E,tip='#fff',cl=.26,fan=.13)
    for b,p in(('aL3',m.W+V(0,-.35,.35)),('chest',V(.95,2.65,.0)),('aL1',m.S+V(.25,.2,0))):
        for i in range(3):a=i*2.1+.4;d=V(math.sin(a),.5+.3*i,math.cos(a));q=V(d[2],0,-d[0]);m.horn(b,[p,p+d*.2+q*.08,p+d*.28-q*.06,p+d*.55+q*.05],.04,E,'#fff',glow=1,n=4,seg=5)
    m.paint=veins(E,1.9,.03,.9,lo=1.6,hi=2.7);return m.build()
@hench('sky',7.4,arch='bird')
def tempestrook():
    K,B,G,E='#141828','#2a4a8a','#8a94a0','#6affea'
    m=bird('tempestrook',K,B,body=(1.7,-.1,.55),chest=(2.05,.2,.7),head=(2.85,.7),neck=(.4,.3),wing=(.9,1.0,.9),wy=2.35,feather=K,ftip=B,fl=1.9,nf=14,pat=('feather',.055,5),talon=.5,foot=.26,tl=1.7,tf=9,up=.1)
    # plague doctor of the sky: a bare skull beak, sunken lamps, a ragged ruff
    m.e('head',(0,2.92,.72),(.34,.32,.38),K,.12);m.e('head',(0,2.9,.98),(.25,.24,.2),'#c8c4b8',.05,pat=('rock',.015,6));m.horn('head',[(0,2.95,1.05),(0,2.93,1.6),(0,2.78,2.05),(0,2.52,2.3)],.2,'#c8c4b8','#2a2620',flat=.85,wide=(0,1,0),n=14,seg=10,gloss=.6);m.horn('jaw',[(0,2.72,1.0),(0,2.62,1.45),(0,2.5,1.85)],.12,'#a8a498','#2a2620',flat=.8,wide=(0,1,0));m.cut('head',(.1,2.98,1.35),(.05,.03,.1),'#0a0808',.01)
    m.cut('head',(.2,3.0,1.06),(.12,.11,.14),'#04060a',.03);m.eye('head',(.21,3.0,.98),.065,'ring',E,'#02100e',yaw=32,glow=1);m.cut('head',(.05,3.12,1.1),(.02,.16,.1),'#3a342c',.01,rt=(0,0,-22),one=True)
    for i in range(6):m.horn('head',[(.04,2.84-.01*i,1.2+.14*i),(.06,2.76-.02*i,1.22+.14*i)],.022,'#2a2620',n=3,seg=5)
    for i in range(18):a=i*.349;m.horn('neck',[(math.sin(a)*.34,2.62,.42+math.cos(a)*.32),(math.sin(a)*.62,2.6-.05*(i%2),.42+math.cos(a)*.6),(math.sin(a)*.82,2.3-.15*(i%3),.42+math.cos(a)*.78)],.12,K,G if i%3==0 else B,flat=.25,wide=(math.cos(a),0,-math.sin(a)),one=True)
    for i in range(5):a=math.radians(-30+15*i);m.horn('head',[(math.sin(a)*.18,3.15,.55),(math.sin(a)*.45,3.55-.03*abs(i-2),.15),(math.sin(a)*.7,3.75-.1*abs(i-2),-.4)],.11,K,E,flat=.3,wide=(1,0,0),one=True)
    for b in('bL3',):m.e(b,m.at(b)+V(0,.12,0),(.15,.12,.16),'#6a7480',.03,pat=('none',0,1))
    m.e('chest',(0,2.25,.75),(.34,.3,.14),'#6a7480',.04,pat=('plate',.03,5));m.eye('chest',(0,2.25,.8),.1,'full',E,glow=.8,one=True);shards(m,'chest',[(.5,2.6,.1,.35,.35,-.1),(.62,2.45,-.1,.45,.2,-.1)],'#6a7480','#c8d0d8',.1);return m.build()
