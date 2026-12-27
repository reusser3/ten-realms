from kit import *
@hench('mushroom',5.2,arch='plant')
def snapbud():
    G,D,R,DR,Y,O='#3f8a3a','#1f5a38','#c22a2a','#6e1220','#ffc033','#ff7f22'
    m=Monster('snapbud',.044);m.pat=('fur',.012,9);m.bone('hips','root',(0,.75,0));m.bone('spine','hips',(0,1.25,-.12));m.bone('chest','spine',(0,1.75,-.32));m.bone('neck','chest',(0,2.25,-.4));m.bone('head','neck',(0,2.6,-.25));m.bone('jaw','head',(0,2.42,-.1))
    m.tube(['hips','spine','chest','neck'],[(0,.45,0),(0,1.0,-.1),(0,1.6,-.42),(0,2.2,-.62),(0,2.6,-.5)],[.3,.2,.19,.22,.34],D,.14,('bark',.03,8));m.e('hips',(0,.5,0),(.42,.34,.4),D,.2,pat=('bark',.05,7))
    m.bone('bL1','hips',(.2,.62,0));m.bone('bL2','bL1',(.62,.6,.25));m.bone('bL3','bL2',(.8,.12,.42));m.leg('bL1','bL2','bL3');m.tube(['bL1','bL2','bL3'],[(.15,.5,0),(.62,.62,.2),(.82,.2,.42),(.98,.06,.95)],[.22,.17,.17,.07],D,.12,('bark',.03,8))
    for a,l in((70,.8),(115,.75),(160,.6)):x,z=math.sin(math.radians(a)),math.cos(math.radians(a));m.tube(['bL3' if a<100 else 'hips'],[(x*.25,.42,z*.25),(x*l*.7,.32,z*l*.7),(x*l*1.25,.04,z*l*1.25)],[.17,.11,.03],D,.1,('bark',.02,8))
    # the pod: two halves full of teeth
    m.e('head',(0,2.86,.12),(.86,.62,.8),R,.12);m.e('head',(0,3.2,-.1),(.55,.32,.5),'#e0483a',.2);m.cut('head',(0,2.55,.42),(.9,.24,.85),'#3d0714',.05);m.e('jaw',(0,2.24,.2),(.84,.3,.82),DR,.05);m.e('jaw',(0,2.4,.25),(.62,.1,.62),'#8a1c3a',.08);m.tube(['jaw'],[(.1,2.42,0),(.14,2.5,.5),(.24,2.52,.8),(.36,2.6,.95)],[.16,.13,.08,.02],'#7a1230',.05)
    m.e('head',(0,2.68,.32),(.86,.09,.76),'#ff8a5a',.06);m.e('jaw',(0,2.42,.3),(.84,.08,.78),'#ff8a5a',.05)
    m.teeth('head',(0,2.64,.3),.76,.68,-100,100,13,.42,-1,.055,'#f6ecd2',.45,.1);m.teeth('jaw',(0,2.44,.3),.7,.66,-95,95,12,.36,1,.05,'#f6ecd2',.5,.1)
    m.e('head',(.4,3.12,.66),(.36,.13,.24),'#5a0f18',.08,rt=(-20,10,30));m.eye('head',(.36,2.98,.76),.15,'slit','#ffe14a','#120404',yaw=22,pitch=8,glow=1,lid='#4a0d16',tilt=30);m.eye('head',(.62,3.02,.42),.055,'full','#ff8a2a',yaw=55,pitch=20)
    for a in(-40,0,40):x=math.sin(math.radians(a));m.horn('head',[(x*.5,3.3,.1),(x*.62,3.55,.05),(x*.6,3.72,-.12)],.09,'#5a0f18','#ffb060',one=True)
    # petals: broad blades that start on the stem, wrap round the back of the pod and open behind it
    for i in range(14):
        a=2*math.pi*(i+.5)/14;x,y=math.sin(a),math.cos(a);b='head' if y>-.35 else 'jaw';P=[(x*.1,2.42+y*.1,-.68),(x*.5,2.66+y*.46,-.62),(x*.86,2.72+y*.74,-.28),(x*1.24,2.74+y*1.08,-.02),(x*1.5,2.76+y*1.36,-.22)];m.horn(['neck',b,b,b],P,.25,Y if i%2 else O,'#8a2408' if i%2 else '#c23a10',flat=.17,wide=(y,-x,0),prof=(.42,.95,1.12,1,.72,.04),n=12,seg=9,gloss=.2,one=True)
    crown(m,'neck',(0,2.3,-.72),(.2,.2),9,.5,.16,'#2f6e34','#79b84a',out=.8,flat=.2)
    # leaves for arms, with thorns
    m.bone('aL1','chest',(.15,1.55,-.3));m.bone('aL2','aL1',(.75,1.85,-.05));m.bone('aL3','aL2',(1.2,1.65,.4));m.tube(['aL1','aL2'],[(.1,1.5,-.35),(.7,1.86,-.08),(1.2,1.66,.4)],[.12,.1,.07],D,.08);m.horn(['aL2','aL3'],[(.62,1.84,-.08),(1.1,1.95,.35),(1.4,1.5,.95),(1.45,1.05,1.3)],.34,G,'#b8e04a',flat=.16,wide=(.6,.5,-.4),prof=(.2,.9,1,.6,.03),n=11,seg=9,gloss=.35)
    for i in range(5):u=.35+.13*i;p=V(.62,1.84,-.08)*(1-u)+V(1.45,1.1,1.25)*u+V(0,.28*math.sin(u*3),0);m.horn('aL3' if u>.5 else 'aL2',[p,p+V(.18,.05,.08),p+V(.32,-.02,.2)],.05,'#d8e88a','#6a1a1a',n=4,seg=6)
    spikes(m,['spine','chest'],[(0,1.0,-.26),(0,1.6,-.6),(0,2.0,-.8)],None,6,.25,.06,'#8ab84a','#5a1a14',up=(0,.5,-1),back=0);return m.build()
@hench('mushroom',4.6)
def tunneler():
    B,D,P='#5a3a2c','#2e1c16','#d98a8a'
    m=biped('tunneler',B,'#7a5236',hip=.95,sh=1.75,wide=.9,chest=.95,waist=.85,head=(0,1.75,1.0),neck=.6,arm=(.42,.42,.46),reach=(.62,.62),hand=.44,leg=(.4,.3,.28),stance=.55,hunch=.55,pat=('fur',.05,7),foot=.5)
    m.e('chest',(0,1.95,.05),(.95,.6,.8),D,.3,pat=('fur',.09,6));m.e('head',(0,1.72,1.2),(.42,.36,.5),B,.2);m.e('head',(0,1.62,1.62),(.22,.18,.3),'#8a6248',.14)
    # a star of wet feelers where the nose should be
    for i in range(11):a=2*math.pi*i/11;x,y=math.sin(a),math.cos(a);m.horn('head',[(x*.08,1.62+y*.08,1.84),(x*.22,1.62+y*.22,1.98),(x*.36,1.6+y*.36,1.96+.08*(i%2))],.062,P,'#a8283a',end=.35,gloss=.9,one=True,seg=7)
    m.e('head',(0,1.62,1.86),(.11,.11,.07),'#7a1c2c',.05);maw(m,(0,1.38,1.42),(.24,.1,.32),D,up=(8,.12),lo=(0,0),jh=.1,tr=.03);m.horn('head',[(.06,1.46,1.68),(.07,1.25,1.74),(.06,1.05,1.7)],.06,'#e8c878','#a07a38',gloss=.7)
    m.e('head',(.27,1.93,1.3),(.16,.07,.16),D,.06,rt=(0,0,20));m.eye('head',(.27,1.84,1.4),.055,'void','#ffffff','#1a0c0a',yaw=35,glow=1);m.cut('head',(.3,1.72,1.35),(.02,.16,.1),'#b0504a',.02,rt=(0,0,20),one=True)
    for i in range(4):m.horn('head',[(.18,1.55,1.68),(.45,1.6+.06*i,1.72),(.75,1.52+.14*i,1.6)],.012,'#d8c8a8',one=False,n=5,seg=4)
    m.claws('aL3',m.W+V(0,-.32,.22),5,.82,.115,.5,'#e6d6ae','#8a6a3a',down=.35,fan=.17,up=.14)
    # the forest grows on his back
    for x,y,z,h,r,c in((-.1,2.42,-.05,.62,.42,'#d8582a'),(.45,2.35,.15,.4,.27,'#c22f2a'),(-.55,2.3,-.1,.36,.24,'#e08a3a'),(.2,2.3,-.5,.44,.26,'#b0402a')):
        m.tube(['chest'],[(x,y-.25,z),(x*1.05,y+h*.6,z-.05),(x*1.1,y+h,z-.08)],[r*.42,r*.3,r*.34],'#e8d8b0',.06,('none',0,1),one=True);m.e('chest',(x*1.1,y+h+.02,z-.08),(r,r*.55,r),c,.05,pat=('wart',.03,9),one=True)
    spikes(m,'spine',(0,1.9,-.65),(0,1.3,-.9),4,.25,.08,D,back=1);return m.build()
@hench('mushroom',5.6,arch='octo')
def puffbell():
    P,D,L,M='#6a4fc0','#24123f','#a892f0','#6ff0d0'
    m=Monster('puffbell',.046);m.pat=('wart',.02,6);m.bone('hips','root',(0,1.95,0));m.bone('spine','hips',(0,2.2,0));m.bone('chest','spine',(0,2.45,0));m.bone('neck','chest',(0,2.7,0));m.bone('head','neck',(0,2.8,0));m.bone('jaw','head',(0,2.3,.3));m.bone('bell','head',(0,3.1,0))
    m.e('head',(0,2.55,.02),(.62,.6,.6),D,.2,pat=('wrinkle',.015,5));m.e('hips',(0,2.05,0),(.5,.42,.5),D,.25)
    # the cap: wide, ribbed, with a torn rim and gills under it
    m.e('bell',(0,3.35,0),(1.25,.62,1.25),P,.1);m.e('bell',(0,3.75,0),(.72,.5,.72),P,.3);m.cut('bell',(0,2.95,0),(1.08,.34,1.08),'#3a1f66',.08);m.e('head',(0,2.75,0),(.55,.4,.52),D,.12)
    for i in range(18):a=2*math.pi*i/18;x,z=math.sin(a),math.cos(a);m.e('bell',(x*1.17,3.14,z*1.17),(.17,.12,.17),L,.08,one=True);m.horn('bell',[(x*1.16,3.12,z*1.16),(x*1.24,2.9-.1*(i%3),z*1.24),(x*1.14,2.68-.2*(i%2),z*1.14)],.09,L,'#4a2f90',flat=.4,wide=(z,0,-x),one=True,n=6,seg=6);m.horn('bell',[(x*.35,3.12,z*.35),(x*.75,3.17,z*.75),(x*1.1,3.1,z*1.1)],.09,'#c8b4ff',flat=.12,wide=(0,1,0),prof=(.5,1,.4),n=5,seg=4,one=True)
    for i in range(20):a=i*2.4;h=(i+.5)/20;x,z,y=math.sin(a)*1.2*math.sqrt(1-h**2.2),math.cos(a)*1.2*math.sqrt(1-h**2.2),3.42+.78*h;m.e('bell',(x,y,z),(.13-.05*h,.07,.13-.05*h),M,.03,pat=('none',0,1),one=True)
    m.horn('bell',[(0,4.1,0),(.05,4.5,-.1),(-.05,4.85,-.3)],.16,M,'#2a8a8a',one=True)
    # the face: a brow like a hood, lidless eyes, a mouth that opens downward
    m.e('head',(.24,2.82,.46),(.27,.09,.16),'#150826',.07,rt=(-14,14,26));m.eye('head',(.24,2.64,.5),.135,'swirl','#ff4a7a','#1a0414',yaw=20,glow=1,lid='#150826',tilt=34);m.cut('head',(0,2.28,.5),(.17,.24,.24),'#7a1030',.05)
    for x,l in((.05,.3),(.13,.42)):m.horn('head',[(x,2.46,.55),(x*1.2,2.3,.66),(x*1.05,2.46-l,.62)],.04,'#f4ecd8','#b8a0d8',gloss=.8)
    m.teeth('jaw',(0,2.1,.44),.12,.16,-70,70,5,.16,1,.025,'#f4ecd8')
    def tip(m,b,p,d):
        d=d/np.linalg.norm(d);w=np.cross(d,V(0,1,0));m.horn(b,[p-d*.06,p+d*.2,p+d*.42,p+d*.82],.25,'#4a22a0','#8a5cf0',flat=.3,wide=w,prof=(.45,1,.62,.02),n=9,seg=8,gloss=.5);m.horn(b,[p+d*.02+V(0,.05,0),p+d*.35+V(0,.08,0),p+d*.7+V(0,.02,0)],.04,'#c4a8ff',n=5,seg=5)
    for _ in tentacles(m,'#7a5ad0',8,(0,1.95,0),0,[.27,.25,.21,.16,.11],1.62,1.85,tip=tip,col2='#a98bf5',suck=M,bones=3,curl=.3,k=.06):pass
    return m.build()
@hench('mushroom',4.4)
def nutmeg():
    F,D,C,B='#b04a1c','#5a2412','#f0c890','#4a3020'
    m=biped('nutmeg',F,C,hip=.95,sh=1.85,wide=.66,chest=.68,waist=.66,head=(0,2.2,.62),neck=.42,arm=(.28,.24,.25),reach=(.5,.55),hand=.24,leg=(.42,.26,.24),stance=.42,hunch=.42,pat=('fur',.045,7.5),foot=.6)
    P=[(0,.95,-.55),(0,1.0,-1.25),(0,1.9,-1.75),(0,2.95,-1.5),(0,3.5,-.85),(0,3.25,-.4)]
    pr='hips'
    for i,p in enumerate(P[:5]):m.bone(f'tail{i+1}',pr,p);pr=f'tail{i+1}'
    m.tube([f'tail{i+1}' for i in range(5)],P,[.24,.42,.58,.6,.44,.08],F,.2,('fur',.13,5),20,'#e8a050')
    m.e('head',(0,2.28,.72),(.44,.4,.44),F,.16);m.e('head',(.2,2.12,1.0),(.24,.2,.22),C,.12);m.e('head',(0,2.24,1.14),(.16,.13,.14),F,.1);m.e('head',(0,2.29,1.27),(.075,.055,.05),'#1c0a08',.03,pat=('none',0,1))
    maw(m,(0,1.97,1.05),(.21,.09,.22),C,up=None,lo=(5,.12),jh=.09);m.horn('head',[(.075,2.08,1.2),(.08,1.86,1.29),(.075,1.58,1.22)],.075,'#e8c45a','#a8802a',flat=.55,wide=(1,0,0),end=.55,gloss=.7)
    # one eye wide open, one half shut under a scar
    m.e('head',(.23,2.52,1.0),(.2,.08,.13),D,.06,rt=(-10,10,26));m.eye('head',(.25,2.38,1.03),.105,'ring','#ff9a1a','#160804',yaw=34,one=True,lid=D,tilt=32);m.eye('head',(-.25,2.37,1.02),.085,'slit','#ff5a1a','#160804',yaw=-34,sy=.6,one=True,lid=D);m.e('head',(-.25,2.44,1.03),(.14,.07,.1),D,.04,one=True);m.cut('head',(-.26,2.36,1.04),(.022,.24,.12),'#d88a80',.015,rt=(0,0,12),one=True)
    m.horn('head',[(.28,2.55,.65),(.46,2.9,.55),(.42,3.2,.35)],.19,F,D,flat=.35,wide=(1,0,.5),prof=(.9,1,.6,.03));m.horn('head',[(.42,3.1,.42),(.44,3.35,.38),(.4,3.5,.25)],.05,D)
    # armor of bark and nutshells, and an acorn as big as a player
    for i in range(3):m.e('aL1',m.S+V(.08+.08*i,.16-.15*i,.02),(.34-.05*i,.12,.36-.05*i),B,.03,pat=('bark',.05,8),rt=(0,0,28))
    m.e('chest',(0,1.62,.95),(.42,.4,.16),B,.06,pat=('bark',.05,8));spikes(m,'aL1',m.S+V(.12,.28,.2),m.S+V(.12,.28,-.22),3,.32,.07,'#c8a060',back=0,up=(.6,1,0))
    w=m.W;m.e('aL3',(0,w[1]-.12,1.35),(.42,.48,.42),'#a8651e',.03,pat=('plank',.02,7),one=True);m.e('aL3',(0,w[1]+.2,1.35),(.5,.24,.5),B,.03,pat=('scale',.06,7),one=True);m.horn('aL3',[(0,w[1]+.35,1.35),(0,w[1]+.6,1.35)],.07,B,one=True);m.horn('aL3',[(0,w[1]-.5,1.35),(0,w[1]-.85,1.35)],.12,'#5a3410','#e0b060',one=True)
    fingers(m,'aL3',w+V(-.05,-.1,.12),4,.2,.075,D,fan=.12,down=.4,fwd=.9);return m.build()
@hench('mushroom',5,arch='bird',many=3)
def berrybat():
    P,D,W,R='#4a2350','#1e0c24','#8a2f66','#d01f4a'
    m=Monster('berrybat',.04);m.pat=('fur',.04,8);m.bone('hips','root',(0,1.65,0));m.bone('spine','hips',(0,1.85,0));m.bone('chest','spine',(0,2.1,.05));m.bone('neck','chest',(0,2.45,.15));m.bone('head','neck',(0,2.6,.25));m.bone('jaw','head',(0,2.5,.42))
    m.e('chest',(0,2.12,.05),(.55,.6,.48),P,.2);m.e('hips',(0,1.68,-.02),(.36,.42,.34),P,.25);m.e('neck',(0,2.45,.15),(.5,.32,.42),D,.2,pat=('fur',.1,6));m.e('head',(0,2.72,.35),(.38,.34,.36),P,.14);m.e('head',(0,2.6,.68),(.2,.15,.18),'#7a4a70',.1)
    # leaf nose, huge ears, needle teeth
    m.horn('head',[(0,2.6,.82),(0,2.82,.9),(0,3.12,.78)],.13,'#c86a8a','#5a1a34',flat=.35,wide=(1,0,0),prof=(1,.9,.55,.03));m.horn('head',[(.05,2.62,.84),(.17,2.7,.88),(.27,2.66,.8)],.06,'#c86a8a',flat=.5,wide=(0,1,0));maw(m,(0,2.46,.64),(.18,.12,.2),P,jh=.06,up=(8,.13),lo=(7,.11),tr=.022);m.horn('head',[(.09,2.52,.8),(.1,2.36,.86),(.08,2.16,.82)],.035,'#fff4dc',gloss=.9)
    m.e('head',(.2,2.9,.58),(.16,.06,.1),D,.05,rt=(-10,0,34));m.eye('head',(.2,2.79,.63),.085,'full','#ff2a3a','#100',yaw=30,glow=1,lid=D);m.eye('head',(.31,2.72,.52),.04,'full','#ff7a3a',yaw=55)
    m.horn('head',[(.22,2.92,.3),(.55,3.35,.25),(.62,3.85,.0)],.3,P,D,flat=.22,wide=(1,-.5,.5),prof=(.6,1,.75,.02),n=11,gloss=.2);m.horn('head',[(.27,2.98,.36),(.54,3.35,.32),(.6,3.68,.1)],.17,'#c86a8a','#5a1a34',flat=.2,wide=(1,-.5,.5),prof=(.5,1,.7,.02),n=9)
    for i in range(11):a=i*2.4;r=.26*math.sqrt(i/11);x,y=math.sin(a)*r,2.02+math.cos(a)*r*1.2;m.e('chest',(x,y,.5-.45*r),(.1,.1,.09),R,.02,pat=('none',0,1),one=True)
    # fingers of bone with torn skin between them
    s,e,w=V(.42,2.4,-.02),V(1.15,2.95,-.2),V(1.75,2.7,-.15);m.bone('wL1','chest',s);m.bone('wL2','wL1',e);m.bone('wL3','wL2',w);m.c('wL1',s,e,.13,.09,P,.12);m.c('wL2',e,w,.09,.07,P,.06);F=[[w,V(2.4,3.0,-.3),V(3.0,2.65,-.6)],[w,V(2.35,2.35,-.35),V(2.75,1.65,-.7)],[w,V(1.95,1.95,-.3),V(2.05,1.15,-.6)],[e,V(1.2,2.1,-.3),V(1.25,1.2,-.5)],[V(.4,2.2,-.1),V(.5,1.7,-.2),V(.42,1.3,-.2)]]
    for i,f in enumerate(F):m.horn(['wL3'] if i<3 else ['wL2'] if i==3 else ['chest'],f,.055,D,'#caa',n=8,seg=6)
    for i in range(4):membrane(m,(W,'#3a0f38'),F[i:i+2],(['wL3'],['wL3'],['wL3','wL2'],['wL2','wL1'])[i],edge=.32)
    m.horn('wL2',[e,e+V(-.05,.28,.05),e+V(.08,.42,.2)],.06,'#e8d8b8','#5a1a34');m.claws('hips',(.18,1.28,.05),3,.34,.05,.6,'#e8d8b8','#5a1a34',down=.8,fan=.06);m.c('hips',(.17,1.5,0),(.18,1.3,.02),.1,.07,D,.08)
    spikes(m,'neck',(0,2.8,-.2),(0,2.2,-.45),5,.3,.05,'#4f8a3a','#a0d050',up=(0,.6,-1),back=0,flat=.4,wide=(1,0,0));return m.build()
