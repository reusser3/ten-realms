from kit import *
@hench('desert',5.2,arch='bug')
def sunscarab():
    K,B,Y,R='#12121c','#1f3f9a','#e0a428','#d8281a'
    m=bug('sunscarab',K,'#2a2430',body=(1.35,-.65,.95,.72,1.15),chest=(1.4,.5,.72),head=(1.35,1.1),legs=3,reach=1.4,lr=(.2,.14,.07),knee=.85,pat=('plate',.02,5),foot=Y)
    m.e('chest',(0,1.62,.45),(.78,.4,.52),B,.06,pat=('none',0,1));band(m,'chest',(0,1.5,.12),(.86,.3),.1,Y)
    # the wing cases open like a tomb
    for i,n in enumerate(('wL1',)):m.bone('wL1','hips',(.3,1.95,.05));m.e('wL1',(.46,1.68,-.75),(.52,.52,1.12),B,.04,pat=('none',0,1),rt=(0,0,-12))
    for i in range(6):z=-1.6+.32*i;m.e('wL1',(.5,1.7,z),(.55*math.sqrt(max(.1,1-((z+.75)/1.2)**2)),.55*math.sqrt(max(.1,1-((z+.75)/1.2)**2)),.05),Y,.025,pat=('none',0,1),rt=(0,0,-12))
    m.e('head',(0,1.35,1.2),(.5,.36,.4),K,.1);m.horn('head',[(0,1.45,1.42),(0,1.65,1.95),(0,2.2,2.25),(0,2.75,2.1)],.22,K,Y,ridge=5,n=14,gloss=.8);m.horn('head',[(0,2.35,2.24),(.28,2.62,2.4),(.36,2.9,2.3)],.08,K,Y);m.horn('head',[(.36,1.4,1.4),(.75,1.5,1.7),(.8,1.4,2.15),(.45,1.3,2.35)],.13,K,Y,n=12,gloss=.9)
    for i in range(5):a=math.radians(-56+28*i);m.horn('head',[(math.sin(a)*.42,1.2,1.15+math.cos(a)*.38),(math.sin(a)*.6,1.14,1.18+math.cos(a)*.66)],.09,Y,K,flat=.5,wide=(math.cos(a),0,-math.sin(a)),one=True)
    m.cut('head',(0,1.12,1.42),(.2,.09,.2),'#5a1008',.03);m.horn('jaw',[(.14,1.12,1.5),(.18,.95,1.66),(.05,.85,1.72)],.05,'#d8c8a0')
    for x,y,z,r in((.36,1.55,1.4,.12),(.46,1.42,1.28,.08),(.2,1.62,1.5,.065),(.5,1.56,1.16,.06)):m.eye('head',(x,y,z),r,'compound','#4affe8','#04141a',yaw=40,pitch=20,glow=.9)
    # the sun he stole, held between horn and back
    m.eye('head',(0,2.0,1.72),.3,'full','#ffb52a',glow=1,pitch=0,one=True);crown(m,'head',(0,2.0,1.68),(0,0),1,.01,.01,Y)
    for i in range(12):a=i*.5236;m.horn('head',[(math.sin(a)*.3,2.0+math.cos(a)*.3,1.74),(math.sin(a)*(.52+.12*(i%2)),2.0+math.cos(a)*(.52+.12*(i%2)),1.72)],.06,'#ffd04a','#ff6a1a',glow=1,one=True,n=4)
    spikes(m,'chest',(.7,1.75,.75),(.75,1.7,.2),3,.42,.1,Y,'#fff0b0',up=(.7,1,0),back=.3);return m.build()
@hench('desert',5.4,arch='bug')
def dunesnapper():
    O,U,R,T='#b5602a','#e0b878','#a01c18','#2a9a9a'
    a=((.78,1.35,.55),(1.75,1.75,.75),(1.7,1.3,1.55));m=bug('dunesnapper',O,U,body=(1.15,-.45,1.0,.6,1.05),chest=(1.2,.4,.75),head=(1.3,1.0),legs=4,reach=1.45,lr=(.21,.15,.07),knee=.6,arm=a,pat=('rock',.035,5))
    m.e('hips',(0,1.55,-.3),(1.08,.42,1.1),O,.1,pat=('plate',.05,4));m.tube(['aL1','aL2'],a,[.26,.2,.24],O,.12);pincer(m,V(*a[2])+V(0,0,-.05),1.0,.42,R,'#3a0808',yaw=-.5,open=.5)
    m.horn('spine',[(0,1.8,-.1),(0,2.5,-.35),(0,3.0,-.95)],.62,T,'#0a3a44',flat=.14,wide=(0,0,1),prof=(1,.75,.3,.03),n=10,seg=12)
    for i in range(3):m.cut('spine',(0,2.35+.15*i,-.95+.02*i),(.2,.06,.14),T,.02)
    # a face that is only a trap: jaws that open sideways under four lamps
    m.e('head',(0,1.35,1.12),(.6,.36,.36),O,.12);m.cut('head',(0,1.15,1.42),(.34,.2,.24),'#5a0c10',.04)
    for y,l,r in((1.28,.62,.09),(1.08,.75,.11)):m.horn('jaw' if y<1.2 else 'head',[(.36,y,1.35),(.52,y-.02,1.35+l*.55),(.18,y-.08,1.35+l)],r,'#2a1410','#d8b070',n=10,gloss=.9)
    m.teeth('head',(0,1.28,1.3),.28,.2,-80,80,8,.14,-1,.028);m.teeth('jaw',(0,1.02,1.3),.26,.2,-80,80,7,.12,1,.026)
    for x,h,r in((.2,.42,.09),(.48,.3,.075)):m.tube(['head'],[(x,1.55,1.15),(x*1.15,1.6+h*.6,1.22),(x*1.2,1.62+h,1.3)],[.085,.06,.07],O,.05);m.eye('head',(x*1.2,1.64+h,1.34),r,'slit','#ffe03a','#1a0800',yaw=x*50,glow=1,lid='#5a2410',tilt=24)
    for i in range(7):a=math.radians(-90+30*i);m.horn('hips',[(math.sin(a)*.95,1.45,-.35-math.cos(a)*.9),(math.sin(a)*1.25,1.62,-.4-math.cos(a)*1.2),(math.sin(a)*1.4,1.9,-.4-math.cos(a)*1.4)],.11,U,R,one=True)
    return m.build()
@hench('desert',4.8)
def miragefox():
    O,W,D,T='#d8762a','#f0dcc0','#24140f','#2ab8b0'
    m=quad('miragefox',O,W,hip=(1.75,-.95,.36),chest=(1.9,.42,.46),mid=(1.8,-.25,.32),head=(2.45,1.15),neck=(.34,.26),front=(.34,.6),back=(.32,-1.0),leg=(.24,.13,.11),foot=.17,pat=('fur',.03,9),bend=.12,hock=.32)
    pr='hips';T1=[(0,1.8,-1.25),(0,2.0,-1.8),(0,2.6,-2.2),(0,3.3,-2.1)]
    for i,p in enumerate(T1):m.bone(f'tail{i+1}',pr,p);pr=f'tail{i+1}'
    # three tails that end in cold fire
    for s in(-1,0,1):P=[(0,1.8,-1.2),(s*.4,2.0-.1*abs(s),-1.85),(s*.95,2.6-.35*abs(s),-2.25),(s*1.25,3.45-.6*abs(s),-2.15),(s*1.1,3.95-.7*abs(s),-1.85)];m.tube(['tail1','tail2','tail3','tail4'],P,[.12,.25,.3,.2,.03],O,.1,('fur',.07,6),15,T,one=True)
    m.e('head',(0,2.5,1.2),(.32,.27,.32),O,.12);m.tube(['head'],[(0,2.46,1.35),(0,2.38,1.7),(0,2.34,1.98)],[.2,.12,.07],O,.08,one=True);m.e('head',(.19,2.38,1.32),(.17,.15,.2),W,.08);m.e('head',(0,2.37,2.03),(.055,.045,.04),D,.02,pat=('none',0,1))
    maw(m,(0,2.27,1.62),(.11,.045,.36),W,jh=.05,up=(11,.09),lo=(10,.07),a=110,tr=.018);m.horn('head',[(.06,2.32,1.86),(.065,2.18,1.9),(.06,2.06,1.86)],.026,'#fff4dc')
    # a cracked golden mask with a third eye
    m.e('head',(0,2.62,1.36),(.3,.2,.2),'#e0b040',.02,pat=('none',0,1));m.cut('head',(.16,2.53,1.52),(.12,.05,.12),D,.02,rt=(0,0,26));m.eye('head',(.16,2.53,1.45),.07,'slit','#6affff','#021014',yaw=22,glow=1,sx=1.4);m.eye('head',(0,2.7,1.53),.055,'slit','#ff3a6a','#1a0208',glow=1,pitch=16,one=True)
    m.horn('head',[(.18,2.68,1.1),(.38,3.15,1.02),(.4,3.62,.85)],.2,O,D,flat=.3,wide=(1,0,.3),prof=(.7,1,.6,.02),n=10);m.horn('head',[(.2,2.74,1.14),(.37,3.12,1.08),(.39,3.45,.95)],.12,W,D,flat=.25,wide=(1,0,.3),prof=(.6,1,.6,.02))
    band(m,'neck',(0,2.05,.62),(.42,.4),.07,'#e0b040',n=8,stud=T)
    for i in range(9):a=math.radians(-80+20*i);x,z=math.sin(a),math.cos(a);m.horn('neck',[(x*.38,2.0,.62+z*.38),(x*.5,1.8,.64+z*.52),(x*.46,1.55-.08*(i%2),.62+z*.5)],.07,T if i%2 else '#e0b040',D,flat=.3,wide=(z,0,-x),one=True)
    def p(P,N,C):
        f=np.clip((P[:,1]-2.6)*1.5,0,1)*(P[:,2]<-1.6);l=np.clip((.9-P[:,1])*2,0,1)*(np.abs(P[:,0])>.15);C=C*(1-l[:,None]*.85)+rgb(D)*l[:,None]*.85;return C,f*.8
    m.paint=p;return m.build()
@hench('desert',5.4)
def cactusjack():
    G,D,Y,F='#3f7a34','#173a1a','#e8e0a0','#ff4a7a'
    m=biped('cactusjack',G,'#58964a',hip=1.2,sh=2.2,wide=.66,chest=.68,waist=.62,head=(0,2.85,.15),neck=.56,arm=(.3,.28,.3),reach=(.65,.7),hand=.28,leg=(.36,.28,.27),stance=.42,hunch=.12,pat=('plank',.07,3.2),foot=.46,claw=False)
    m.e('head',(0,2.95,.15),(.62,.72,.56),G,.2);m.tube(['chest'],[(-.55,2.3,-.1),(-1.0,2.5,-.15),(-1.1,3.1,-.12),(-1.05,3.4,-.1)],[.24,.24,.22,.12],G,.12,one=True)
    # a face torn into the plant: sewn eyes and a mouth that never closed
    m.cut('head',(.24,3.12,.6),(.16,.1,.18),'#0c0a04',.03,rt=(0,0,28));m.eye('head',(.24,3.1,.54),.045,'full','#ff5a1a',yaw=12,glow=1);m.cut('head',(0,2.72,.58),(.42,.16,.24),'#1a0a06',.04);m.e('jaw',(0,2.52,.42),(.46,.12,.26),G,.06);m.cut('head',(.36,2.86,.52),(.12,.06,.2),'#1a0a06',.03,rt=(0,0,40))
    for i in range(8):x=-.35+.1*i;m.horn('head',[(x,2.92-.05*math.cos(x*6),.68-.35*x*x),(x*1.02,2.74,.74-.35*x*x),(x*.98,2.6+.04*(i%2),.68-.35*x*x)],.04,Y,'#8a5a2a',one=True,n=5)
    for i in range(6):x=-.28+.11*i;m.horn('jaw',[(x,2.54,.66-.35*x*x),(x,2.72+.05*(i%2),.71-.35*x*x)],.035,Y,'#8a5a2a',one=True,n=4)
    g=np.random.default_rng(4)
    for b,A,B,r,n in(('head',V(0,2.5,.12),V(0,3.5,.12),.6,34),('chest',V(0,1.7,.08),V(0,2.3,.08),.72,26),('hips',V(0,1.1,0),V(0,1.5,0),.62,14)):
        for i in range(n):a=i*2.4;u=(i+.5)/n;p=A*(1-u)+B*u;q=r*(1 if b!='head' else math.sqrt(max(.12,1-((u-.45)/.62)**2)));d=V(math.sin(a),.25,math.cos(a)*.88);
        for i in range(n):
            a=i*2.4;u=(i+.5)/n;p=A*(1-u)+B*u;q=r*(1 if b!='head' else math.sqrt(max(.12,1-((u-.45)/.62)**2)));d=V(math.sin(a),.2,math.cos(a)*.9)
            if b=='head' and d[2]>.3 and abs(d[0])<.75 and u<.75:continue
            m.horn(b,[p+d*q*.9,p+d*(q+.16),p+d*(q+.34+.1*(i%3))],.03,Y,'#5a3a1a',n=4,seg=5,one=True)
    for b,A,B in(('aL1',m.S,m.E),('aL2',m.E,m.W)):
        for i in range(9):u=(i+.5)/9;a=i*2.4;p=A*(1-u)+B*u;d=V(math.sin(a),.1,math.cos(a));m.horn(b,[p+d*.24,p+d*.45,p+d*.62],.03,Y,'#5a3a1a',n=4,seg=5)
    for i in range(5):m.horn('aL3',m.W+np.array([(-.2+.1*i,-.3,.15),(-.3+.15*i,-.6,.4),(-.32+.16*i,-.95,.3)]),.09,G,Y,n=7)
    for x,y,z,c in((.2,3.62,.2,F),(-.22,3.6,.05,'#ff9a2a'),(.0,3.68,-.15,'#d81e4a'),(-1.05,3.45,-.1,F)):
        for i in range(8):a=i*.785;m.horn('head' if y>3.5 else 'chest',[(x,y,z),(x+math.sin(a)*.16,y+.14,z+math.cos(a)*.16),(x+math.sin(a)*.3,y+.12,z+math.cos(a)*.3)],.08,c,'#5a0a2a',flat=.3,wide=(math.cos(a),0,-math.sin(a)),prof=(.3,1,.05),one=True,n=5,seg=5)
    band(m,'hips',(0,1.42,.03),(.7,.62),.09,'#5a2a14',n=9,stud='#2ab8b0');return m.build()
@hench('desert',5.2)
def urnwarden():
    C,D,B,Y='#b8683a','#4a2010','#1f4a9a','#d8a83a'
    m=biped('urnwarden',C,'#c87a44',hip=1.0,sh=2.25,wide=.95,chest=.92,waist=.72,head=(0,2.6,.0),neck=.5,arm=(.2,.17,.2),reach=(.9,.95),hand=.24,leg=(.3,.24,.24),stance=.4,hunch=.05,pat=('none',0,5),foot=.42,claw=False)
    m.e('chest',(0,1.95,.03),(1.08,.72,.98),C,.15);m.e('hips',(0,1.25,0),(.6,.5,.56),C,.3);m.e('head',(0,2.72,.02),(.62,.14,.58),Y,.05,pat=('ring',.02,10));m.cut('head',(0,2.85,.02),(.52,.3,.48),'#0a0604',.03);m.e('chest',(0,2.3,.02),(1.02,.06,.93),Y,.03);m.e('chest',(0,1.45,.02),(.9,.06,.82),B,.03)
    # what lives inside looks out: a skull of sand over the rim, and a second face pressed into the clay
    m.e('head',(0,2.98,.12),(.34,.36,.34),'#d8b878',.06,pat=('fur',.03,9));m.cut('head',(.13,3.04,.4),(.1,.11,.14),'#120804',.03);m.eye('head',(.13,3.03,.32),.05,'full','#4affc8',yaw=10,glow=1);m.cut('head',(0,2.92,.46),(.035,.06,.08),'#120804',.02);m.cut('head',(0,2.78,.42),(.17,.05,.14),'#120804',.02);m.teeth('head',(0,2.82,.3),.15,.16,-75,75,8,.07,-1,.02,'#f0dcb0',.1)
    m.e('chest',(.34,2.12,.86),(.24,.07,.12),D,.04,rt=(0,20,28));m.cut('chest',(.33,1.98,.92),(.17,.07,.16),'#1a0a06',.03,rt=(0,0,24));m.eye('chest',(.33,1.97,.82),.06,'goat','#ffb52a','#1a0800',yaw=16,glow=1);m.cut('chest',(0,1.68,.9),(.46,.09,.2),'#1a0a06',.03);m.bone('mouth','chest',(0,1.6,.8))
    for i in range(9):x=-.4+.1*i;m.e('chest',(x,1.75 if i%2 else 1.61,.92-.3*x*x),(.045,.075,.05),'#e8d8b0',.012,pat=('none',0,1),one=True)
    m.horn('chest',[(.85,2.35,0),(1.3,2.65,0),(1.45,2.25,0),(1.1,1.85,0)],.11,Y,None,end=1,prof=(1,1),n=14,gloss=.7)
    # arms and legs of running sand, wrapped in old linen
    for b,A,E in(('aL1',m.S,m.E),('aL2',m.E,m.W)):
        for i in range(4):p=A*(1-(i+.5)/4)+E*(i+.5)/4;m.e(b,p,(.24,.055,.24),'#d8ccaa',.03,rt=(12,0,20-10*i),pat=('none',0,1))
    m.horn('aL2',[m.E,m.E+V(.1,-.5,-.25),m.E+V(0,-1.0,-.3)],.1,'#d8ccaa','#8a7a5a',flat=.15,wide=(1,0,0),prof=(.7,1,.8,.4));fingers(m,'aL3',m.W+V(0,-.12,.05),4,.3,.06,'#d8b878',claw='#4a3420',tip='#f0dcb0',cl=.2,fan=.1,down=.7,fwd=.5)
    for i in range(10):a=i*.628;m.horn('head',[(math.sin(a)*.5,2.75,math.cos(a)*.47),(math.sin(a)*.72,2.5,math.cos(a)*.7),(math.sin(a)*.8,1.9-.2*(i%3),math.cos(a)*.86)],.09,'#e0c080','#b8904a',flat=.5,wide=(math.cos(a),0,-math.sin(a)),one=True)
    for i in range(16):a=i*.3927;m.horn('chest',[(math.sin(a)*1.05,1.6,math.cos(a)*.95+.02),(math.sin(a)*1.13,1.56,math.cos(a)*1.02+.02)],.05,B if i%2 else Y,n=3,end=.7,one=True)
    m.paint=veins('#4affc8',1.8,.035,.7,lo=1.0,hi=2.6);return m.build()
