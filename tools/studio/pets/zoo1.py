from kit import *
BD=('body','head')
def stag(p):
    b=p.b;q=quad(p,L=.42,W=.19,D=.21,leg=.50,lr=.048,ur=.10,foot=(.058,.052,.07),neck=(.36,.20),nr=.105,head=(.145,.145,.17),footc='Hoof',low='Main',baby=dict(head=1.25,leg=.70),bs=.62)
    muzzle(p,q,.12,(.075,.066),.045,'Belly');eyes(p,q,.85,.16,.62,.036,.048);h=q.hc
    ear(p,h+A(.155,.075,-.05),(.050,.105,.026),(0,20,-62));p.paint((0,q.y-q.D*1.0,0),(q.W*.80,q.D*.62,q.L*1.0),'Belly',on=BD);p.paint((0,q.y+.03,q.L*1.12),(q.W*.62,q.D*.9,.16),'Belly',on=BD)
    p.e((0,q.y+q.D*.42,q.z0-.03),(.055,.09,.06),'Belly','tail',k=.03,rt=(-30,0,0))
    for i in range(5):
        a=-.9+i*.45;p.e((np.sin(a)*q.W*.75,q.y+q.D*.72+.02*np.cos(a),q.L*.55+.05*np.cos(a*3)),(.075,.055,.085),'Moss','body','skin',.02) if abs(a)>.01 else p.e((0,q.y+q.D*.95,q.L*.52),(.085,.05,.10),'Moss','body','skin',.02)
    for z,x in((-.05,.55),(-.30,.75),(-.55,.40),(.18,.85),(-.72,.85)):p.stud((0,q.y,z*q.L),(x,.8,0),(.026,.026,.008),'Dot')
    if b:
        p.c(tuple(h+A(.05,.10,-.02)),tuple(h+A(.065,.19,-.03)),.022,.018,'Horn','head','hard',.01);shroom(p,h+A(.066,.185,-.03),(.15,1,0),.055)
    else:
        a=h+A(.055,.11,-.03);p.t([tuple(a),tuple(h+A(.12,.26,-.10)),tuple(h+A(.27,.42,-.12)),tuple(h+A(.30,.62,-.05))],[.030,.027,.022,.014],'Horn','head','hard',.015)
        for s0,s1 in((A(.12,.26,-.10),A(.115,.40,.05)),(A(.22,.375,-.12),A(.20,.56,-.13)),(A(.285,.46,-.11),A(.42,.55,-.10))):p.t([tuple(h+s0),tuple(h+(s0+s1)/2+A(.012,-.01,0)),tuple(h+s1)],[.021,.018,.012],'Horn','head','hard',.015)
        for s1,r,d in((A(.30,.61,-.05),.075,(.1,1,.1)),(A(.115,.395,.05),.055,(-.1,1,.25)),(A(.20,.55,-.13),.060,(-.1,1,-.1)),(A(.42,.545,-.10),.062,(.4,1,0))):shroom(p,h+s1,d,r)
def snail(p):
    b=p.b;s=1;p.bone('body','root',(0,.1,0));p.bone('head','body',(0,.18,.42));p.bone('tail','body',(0,.08,-.35));p.scale=.50 if b else 1;hz=p.m(.62,.50);hy=p.m(.50,.42)
    p.e((0,.085,-.02),(.23,.105,.66),'Main');p.e((0,.055,-.55),(.13,.055,.28),'Main','tail');p.t([(0,.13,.36),(0,.20,.54),(0,hy,hz)],[.18,.155,.15],'Main','head',k=.1);r=p.m(.175,.215);p.e((0,hy+.02,hz+.02),(r,r*.90,r*.92),'Main','head')
    for x,y,z in((.095,p.m(.36,.31),.05),):
        top=(x*1.35,hy+y,hz+z+.03);p.bone('st','head',(x,hy+.1,hz),True);p.t([(x,hy+.11,hz+.03),(x*1.05,hy+y*.6,hz+z),top],[.036,.028,.034],'Main','st',k=.03);p.e(top,(.072,.078,.072),'Belly','st','hard');p.stud(top,(.12,.05,1),(.046,.056,.03),'Eye','st',.5,g='hard',also=lambda P,put,n,u,x:put(P+n*.017+u*.02+x*.014,(.014,.014,.006),'Shine',n))
    smile(p,A(0,hy,hz),.085,-.20,.22);p.stud((0,hy,hz),(.62,-.10,.75),(.034,.022,.008),'Cheek','head')
    # the shell: one tube that winds inward, a little to both sides
    R=p.m(.40,.34);c=A(0,.165+R*.96,-.13);N=30;P=[];Q=[]
    for i in range(N):a=i/(N-1);th=-2.0+a*2*np.pi*1.72;rr=R*(1-a)**.95*.72;P.append(c+A(0,-np.cos(th+.6)*rr,np.sin(th+.6)*rr));Q.append(R*.40*(1-a)**.80+.028)
    def tube(i0,i1,col,w):p.add(lambda q:np.minimum.reduce([cone(q*A(.62 if 1 else 1,1,1).astype(q.dtype),P[i],P[i+1],Q[i],Q[i+1]) for i in range(i0,i1)]),c-R*1.75,c+R*1.75,col,'body','shell',.012,False)
    tube(0,N-1,'Shell',1);p.paintf(lambda q:np.sin(np.arctan2(q[:,1]-c[1],q[:,2]-c[2])*6+abs(q[:,0])*5)*np.hypot(q[:,1]-c[1],q[:,2]-c[2])*.16,'Shell2',g='shell')
    p.gh['shell']=.014
    if not b:
        for x,y,z,s in((.10,.90,-.33,.075),(.0,.98,-.20,.0),(-.13,.86,-.38,.055)):
            if s:shtop(p,(x,.6,z),s)
    else:shtop(p,(.03,.3,c[2]-.05),.075)
    p.seat=(c[2]+.09,0)
def shtop(p,at,s):p.kk=1;P=p.surf(A(at[0],1.6,at[2]),A(0,-1,0),'shell',1);shroom(p,tuple(P-A(0,.02,0)),(at[0]*2,1,-.3),s,'Cap','Stem','body',False)
def toad(p):
    b=p.b;p.scale=.56 if b else 1;p.bone('body','root',(0,.28,0));p.bone('head','body',(0,.34,.10));w=p.m(.36,.30)
    p.e((0,.31,-.10),(w,.27,p.m(.42,.32)),'Main');p.e((0,.40,.20),(w*.92,p.m(.22,.235),.27),'Main','head',k=.12);p.e((0,.22,.12),(w*.80,.19,.26),'Belly','body',k=.05)
    p.e((w*.50,.60,.24),(.105,.105,.10),'Main','head',k=.05);p.stud((w*.52,.615,.25),(.35,.12,1),(.068,.074,.04),'Gold','head',.45,also=lambda P,put,n,u,x:(put(P+n*.016,(.046,.052,.024),'Eye',n),put(P+n*.034+u*.024+x*.016,(.016,.016,.007),'Shine',n)))
    smile(p,A(0,.40,.16),.185,-.13,.09,.010);p.stud((0,.40,.2),(.72,-.12,.62),(.045,.030,.008),'Cheek','head');p.stud((0,.42,.2),(.10,.12,1),(.010,.008,.005),'Eye','head')
    X=w*1.05;p.bone('b','body',(X*.9,.26,-.28),True);p.e((X,.25,-.24),(.125,.17,.21),'Main','b',k=.05,rt=(-25,12,0));p.t([(X,.13,-.36),(X*1.12,.07,-.22),(X*1.16,.05,-.05)],[.075,.055,.05],'Main','b',k=.04)
    p.bone('f','body',(w*.72,.22,.24),True);p.t([(w*.70,.24,.22),(w*.92,.14,.28),(w*.86,.05,.33)],[.080,.062,.055],'Main','f',k=.05)
    for x0,z0,bn in((X*1.16,-.02,'b'),(w*.86,.36,'f')):
        for a in(-.55,0,.55):p.c((x0,.035,z0),(x0+np.sin(a)*.12,.026,z0+np.cos(a)*.12),.034,.032,'Belly',bn,k=.02)
    R=np.random.RandomState(3)
    for x,y,z,r in((0,1,-.05,.075),(.42,1,-.10,.062),(.18,1,-.38,.070),(.62,.72,-.32,.058),(.20,.85,-.72,.056),(.80,.55,-.02,.045),(.50,.45,-.72,.045),(.22,1,.22,.040)):p.stud((0,.32,-.10),(x,y,z*1.15),(r,r,r*.62),'Glow','body',.25)
    p.seat=(-.13,0)
def pegasus(p):
    q=quad(p,L=.44,W=.21,D=.23,leg=.52,lr=.060,ur=.115,foot=(.074,.062,.082),neck=(.36,.22),nr=.125,head=(.140,.150,.17),footc='Gold',baby=dict(head=1.22,leg=.72),bs=.60,seat=-.02);h=q.hc
    muzzle(p,q,.155,(.088,.082),.065,'Belly',None,mouth=True);p.stud(q.m,(.42,.28,1),(.014,.018,.007),'Eye','head');eyes(p,q,.85,.14,.62,.038,.052);ear(p,h+A(.070,.165,-.05),(.034,.080,.026),(-10,0,-14))
    for i,(y,z,r) in enumerate(((.155,.045,.050),(.170,-.05,.066),(.09,-.135,.074),(-.02,-.185,.076),(-.13,-.215,.076),(-.235,-.235,.070))):
        f=1 if not p.b else .86;p.e((0,h[1]+y*f,h[2]+z*f),(r*.72,r*1.15,r*1.05),'Mane' if i%2 else 'Mane2','head','hair',.012,(25,0,0))
    a=A(0,q.y+q.D*.45,q.z0);l=p.m(1,.55)
    for x,c in((0,'Mane'),(.045,'Mane2')):p.t([tuple(a+A(x*.3,0,.03)),tuple(a+A(x,.03*l,-.13*l)),tuple(a+A(x*1.3,-.17*l,-.24*l)),tuple(a+A(x*1.2,-.40*l,-.20*l))],[.045,.066,.066,.018],c,'tail','hair',.012)
    wing(p,(q.W*.72,q.y+q.D*.50,q.L*.20),p.m(.80,.36),('Main','Feather','Mane'));p.stud(h,(0,.62,.8),(.028,.036,.012),'Gold','head')
def lion(p):
    q=quad(p,L=.45,W=.24,D=.24,leg=.40,lr=.078,ur=.13,foot=(.095,.062,.115),neck=(.20,.20),nr=.15,head=(.185,.170,.170),chest=1.1,rump=.92,low='Main',seat=-.05);h=q.hc
    muzzle(p,q,.10,(.100,.075),.055,'Belly',nr=(.044,.030,.022));eyes(p,q,.52,.17,.85,.037,.046,lid='Mane');N=p.m(13,0)
    for i in range(N):
        a=i/N*2*np.pi;R=.225;p.e((np.sin(a)*R*.95,h[1]-.02+np.cos(a)*R,h[2]-.075-(.05 if np.cos(a)<-.3 else 0)),(.090,.120,.105),'Mane','head','hair',.05,(0,0,-np.degrees(a)),False)
    if not p.b:
        p.e((0,h[1]-.04,h[2]-.16),(.255,.285,.20),'Mane2','head','hair',.05);p.e((0,q.y-.02,q.L*.90),(.17,.21,.12),'Mane2','head','hair',.06);ear(p,h+A(.155,.17,-.0),(.060,.060,.034),(0,0,-35),g='ears')
    else:
        ear(p,h+A(.165,.145,-.03),(.070,.070,.038),(0,0,-40));[p.e((x,h[1]+.19,h[2]+.02),(.035,.06,.045),'Mane','head','hair',.02,(20,0,-x*400),False) for x in(-.04,0,.04)]
    t=A(0,q.y+q.D*.4,q.z0);l=p.m(1,.75);p.t([tuple(t+A(0,0,.04)),tuple(t+A(0,-.05,-.18)*l),tuple(t+A(0,.10,-.34)*l),tuple(t+A(0,.28,-.36)*l)],[.042,.034,.032,.030],'Main','tail');p.e(tuple(t+A(0,.33,-.36)*l),(.062,.090,.062),'Mane','tip','hair',.03);p.paint((0,q.y-q.D,0),(q.W*.72,q.D*.55,q.L*.95),'Belly',on=BD)
def griffin(p):
    q=quad(p,L=.42,W=.22,D=.235,leg=.42,lr=.066,ur=.12,foot=(.085,.058,.105),neck=(.29,.19),nr=.145,head=(.170,.165,.175),chest=1.08,rump=.95,seat=-.06);h=q.hc
    p.paintf(lambda v:-(v[:,1]*.55+v[:,2]*1.0-(q.y*.55+q.L*.62)),'White');p.paintf(lambda v:np.maximum(v[:,1]-q.leg*.62,-(v[:,2]-.02)),'Beak')
    n=A(0,h[1]-.015,h[2]+q.hr[2]*.72);p.t([tuple(n),tuple(n+A(0,.012,.10)),tuple(n+A(0,-.045,.165)),tuple(n+A(0,-.105,.165))],[.080,.066,.040,.010],'Beak','head','hard',.02);p.e(tuple(n+A(0,-.055,.045)),(.052,.030,.075),'Beak2','head','hard',.004);eyes(p,q,.70,.20,.70,.036,.044,iris='Gold',lid='White')
    for i,(x,y,z) in enumerate(((0,.17,-.07),(.055,.15,-.09),(0,.10,-.17),(.075,.06,-.16),(.10,-.06,-.14),(0,0,-.20))):tuft(p,h+A(x,y,z)*.9,(x*3,.55,-1),p.m(.15,.09),.050,'White' if i%2 else 'Feather','head',k=.02)
    for a in(-.5,0,.5):p.c((q.X*1.08+np.sin(a)*.05,.035,q.L*.80),(q.X*1.08+np.sin(a)*.10,.018,q.L*.80+.10),.030,.012,'Beak','f',k=.015)
    t=A(0,q.y+q.D*.4,q.z0);l=p.m(1,.7);p.t([tuple(t+A(0,0,.04)),tuple(t+A(0,-.05,-.18)*l),tuple(t+A(0,.08,-.33)*l),tuple(t+A(0,.24,-.36)*l)],[.042,.034,.031,.029],'Main','tail');p.e(tuple(t+A(0,.29,-.36)*l),(.058,.085,.058),'Feather','tip',k=.03)
    wing(p,(q.W*.75,q.y+q.D*.50,q.L*.22),p.m(.80,.34),('Feather','Feather2','White'))
P1='mushroom greek'
PETS=[
('mushroom','stag','Mosshorn stag','Mushrooms grow on its antlers','Takes long leaps',stag,'walk',dict(Main='#a9683a',Belly='#f3dcb4',Hoof='#4a3024',Moss='#6f9a3a',Horn='#e0c595',Cap='#d8392b',Stem='#f6ead0',Dot='#fff3de',Inner='#e8a98a',Nose='#3a221a')),
('mushroom','snail','Giant snail','Carries its garden along','Slow, but climbs walls',snail,'snail',dict(Main='#e3b98a',Belly='#fff3de',Shell='#8a4fb8',Shell2='#c58be0',Cap='#d8392b',Stem='#f6ead0',Dot='#fff3de',Cheek='#ee8f78')),
('mushroom','toad','Glowback toad','Its back lights up at night','Makes huge hops',toad,'hop',dict(Main='#5f8f4a',Belly='#e6e6a4',Glow='#5ff0d4',Gold='#ffc83d',Cheek='#e88a6a')),
('greek','pegasus','Pegasus','The winged horse of the gods','Gallops, then glides',pegasus,'walk',dict(Main='#fbf8f2',Belly='#f6dcd2',Feather='#dcebfa',Mane='#4f93dc',Mane2='#8cc4f4',Gold='#e8b53a',Inner='#f0b8a8')),
('greek','lion','Golden lion','Its mane shines like the sun','Short bursts of speed',lion,'walk',dict(Main='#eeb044',Belly='#ffe6b0',Mane='#b4541e',Mane2='#8f3d16',Inner='#c9793a',Nose='#4a241a')),
('greek','griffin','Griffin cub','Half eagle, half lion','Swoops off hills',griffin,'walk',dict(Main='#d99a4a',White='#fbf3e2',Feather='#8a5228',Feather2='#b87838',Beak='#f6b426',Beak2='#d98a1a',Gold='#ffcf3a')),
]
