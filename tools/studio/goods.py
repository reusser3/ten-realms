"""The ten special goods, one for each realm, as one small pile to pick up. Writes beans/goods.json for the studio.
Run it in the folder with bean.py and weapons.py. The texts are what Ethan reads in the studio."""
from weapons import *
import sys,os,json
def blob_(b,slot,c,r,g=.0085,n=0,k=26,keep=.3):   # a soft lump with n little bumps
    c=V(*c);r=V(*r);b.add(lambda p:ell(p,c,r)+(n*S((p[...,0]-c[0])*k)*S((p[...,1]-c[1])*k+1)*S((p[...,2]-c[2])*k+2) if n else 0),c-r-.03,c+r+.03,slot,g,None,keep)
def spore():   # an open pouch, heaped with glowing dust
    b=Bag();turn_=lambda a:np.arctan2(a[...,2],a[...,0])
    def sack(p):
        r=np.hypot(p[...,0],p[...,2]);R=np.interp(p[...,1],(0,.05,.16,.27,.33,.39),(.17,.235,.245,.175,.145,.205));w=.010*S(turn_(p)*11)*np.clip((p[...,1]-.12)*5,0,1);return np.maximum(np.maximum((r-R-w)*.75,np.maximum(-p[...,1],p[...,1]-.385)),-np.maximum((r-R-w+.022)*.75,.30-p[...,1]))
    b.add(sack,(-.28,-.02,-.28),(.28,.42,.28),'Cloth',.0085,None,.3);b.add(lambda p:np.maximum(ell(p,(0,.33,0),(.170,.150,.170))+.008*S(p[...,0]*46)*S(p[...,2]*46+1),.30-p[...,1]),(-.2,.28,-.2),(.2,.52,.2),'Glow',.0080,None,.3)
    lathe(b,('Rope',),(0,.300,0),[(0,.166),(.012,.180),(.030,.180),(.042,.166)],28);rod(b,'Rope',curve([(.05,.32,.165),(.10,.24,.22),(.09,.14,.262)],10),.012);rod(b,'Rope',curve([(-.01,.32,.175),(-.03,.22,.235),(-.06,.16,.262)],10),.012)
    for i in range(14):a=i*2.4;r=.06+.20*((i*5%14)/14);b.ball((C(a)*r,.52+.24*((i*3%14)/14),S(a)*r),(.010+.012*((i*7%5)/5),)*3,'Glow',m=9)
    for x,z,h,r in((.29,.12,.13,.085),(-.28,.17,.09,.062),(.20,.27,.07,.050)):lathe(b,('Stem',),(x,0,z),[(0,.0),(0,r*.42),(h*.5,r*.30),(h,r*.34)],14);mcap(b,(x,h,z),r,r*.95,'Cap2','Spots','Gills',6,3,.2,(x*.4,1,z*.4))
    return b
def marble():   # cut blocks with grey and gold lines
    b=Bag()
    for k,(c,r,t) in enumerate((((-.12,.13,0),(.21,.13,.17),.10),((.25,.10,.05),(.13,.10,.14),-.25),((-.05,.36,.0),(.17,.10,.14),-.18))):
        c,r=V(*c),V(*r);co,si=np.cos(t),np.sin(t)
        def loc(p,c=c,co=co,si=si):q=p-c;return np.stack([q[...,0]*co-q[...,2]*si,q[...,1],q[...,0]*si+q[...,2]*co],-1)
        f=lambda p,r=r,loc=loc:(lambda q:np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.014)(abs(loc(p))-(r-.014));m=r[0]+r[2]*.3+.05;lo,hi=c-V(m,r[1]+.03,m),c+V(m,r[1]+.03,m);b.add(f,lo,hi,'Marble',.0090,None,.25)
        for j,(sl,o,w) in enumerate((('Vein',-.05,.0045),('Vein',.07,.0030),('Gold',.015,.0040))):b.add(lambda p,o=o,w=w,k=k,j=j,f=f,loc=loc:(lambda q:np.maximum(f(p)-.0022,abs(q[...,0]*.8+q[...,1]*(.7-j*.5)+q[...,2]*.4+.022*S(q[...,1]*22+j*2+k)+.012*S(q[...,2]*37+q[...,0]*19)-o)-w))(loc(p)),lo,hi,sl,.0058,None,.35)
    for x,z,s in((.33,.23,.035),(-.36,.16,.028),(.05,.25,.024)):b.add(lambda p,x=x,z=z,s=s:boxy(p,(x,s*.8,z),(s,s*.8,s*.9),4),(x-s-.02,-.01,z-s-.02),(x+s+.02,s*2+.01,z+s+.02),'Marble',.0062)
    return b
def silk():   # rolls of cloth, one of them half open
    b=Bag()
    for x0,y,z,r,sl in((0,.12,-.10,.115,'Jade'),(0,.12,.13,.115,'Red'),(0,.315,.015,.115,'Violet')):
        def roll(q,r=r,sl=sl):lathe(q,(sl,),(0,0,0),[(-.30,0),(-.30,r*.93),(-.285,r),(.285,r),(.30,r*.93),(.30,0)],32);[lathe(q,('Gold',),(0,h,0),[(0,r+.001),(.004,r+.006),(.020,r+.006),(.024,r+.001)],32) for h in(-.245,.221)];[lathe(q,('Wood',),(0,h,0),[(-.05,0),(-.05,.030),(.05,.030),(.05,0)],14) for h in(-.33,.33)];[q.ball((0,h,0),(.036,)*3,'Gold',m=12) for h in(-.385,.385)];[lathe(q,('Light',),(0,h,0),[(0,rr-.007),(.004,rr-.007),(.004,rr),(0,rr)],28) for h in(-.303,.299) for rr in(r*.72,r*.45)]
        along(b,roll,(1,0,0),(x0,y,z))
    U,W=np.linspace(-.27,.27,40),np.linspace(0,1,34);P=[];path=smooth([(0,.432,.03),(0,.40,.115),(0,.27,.17),(0,.235,.215),(0,.14,.268),(0,.03,.285),(0,.012,.37),(0,.010,.47)],34)
    G=np.array([[V(u,p[1]+.007*S(u*26+k*.35)*min(1,k/8),p[2]+.010*S(u*31+1)*min(1,k/8)) for k,p in enumerate(path)] for u in U]);surf(b,'Violet',G+V(0,.006,0),lambda p:p*0+V(0,1,.6)) ;surf(b,'Light',G-V(0,.003,.003),lambda p:p*0+V(0,-1,-.6))
    for k in(30,):rod(b,'Gold',[G[i,k]+V(0,.008,0) for i in range(40)],.0065,.0056)
    return b
def amber():   # lumps like honey, one with a little bug inside
    b=Bag();bumps=lambda p:.010*S(p[...,0]*17+1)*S(p[...,1]*15)*S(p[...,2]*19+2)
    for c,r in(((-.04,.24,0),(.20,.235,.17)),((.24,.12,.08),(.125,.12,.115)),((-.27,.10,.10),(.115,.10,.10)),((.10,.065,.24),(.075,.065,.065))):c,r=V(*c),V(*r);b.add(lambda p,c=c,r=r:boxy(p,c,r,2.5)+bumps(p),c-r-.03,c+r+.03,'Amber',.0088,None,.3);b.add(lambda p,c=c,r=r:np.maximum(boxy(p,c,r*1.008,2.5)+bumps(p),-ell(p,c+V(.05,-.08,-.10),r*1.10)),c-r-.03,c+r+.03,'AmberL',.0066,None,.3)
    z=.168;b.ball((-.03,.24,z),(.034,.052,.016),'Dark',(0,0,1),m=16);b.ball((-.03,.302,z-.002),(.024,.022,.014),'Dark',(0,0,1),m=12)
    for s in(-1,1):
        for y,dy in((.275,.035),(.245,0),(.21,-.04)):rod(b,'Dark',[V(-.03+s*.026,y,z+.002),V(-.03+s*.062,y+dy*.6+.008,z-.002),V(-.03+s*.085,y+dy,z-.014)],.0052,.0050)
        rod(b,'Dark',[V(-.03+s*.010,.318,z),V(-.03+s*.032,.352,z-.010)],.0042,.0046)
    tleaf(b,(.16,.02,-.04),(.36,.10,-.10),.07);tleaf(b,(-.15,.02,-.05),(-.38,.13,-.06),.075,'Leaf2');tleaf(b,(-.12,.03,.17),(-.28,.03,.30),.05);return b
def tleaf(b,a,c,w=.040,sl='Leaf',n=(0,1,.3)):frond(b,sl,[a,(V(*a)+V(*c))/2+V(0,.04,0),c],w,n,.22)
def spices():   # three clay bowls with heaps of powder
    b=Bag()
    for x,z,s,sl,k in((-.20,.0,1.0,'SpiceR',1),(.21,-.03,.98,'SpiceY',2),(.01,.24,.78,'SpiceO',3)):
        lathe(b,('Clay',),(x,0,z),[(0,0),(0,.095*s),(.015,.105*s),(.03,.095*s),(.09*s,.160*s),(.150*s,.190*s),(.165*s,.196*s),(.172*s,.186*s),(.150*s,.172*s),(.14*s,0)],34);lathe(b,('Gold',),(x,0,z),[(.108*s,.172*s),(.110*s,.178*s),(.126*s,.186*s),(.128*s,.180*s)],34)
        b.add(lambda p,x=x,z=z,s=s,k=k:(lambda r:np.maximum((p[...,1]-(.14+.215*np.clip(1-r/.18,0,1)**.85)*s-.006*S(p[...,0]*70+k)*S(p[...,2]*70))*.62,r*s-.176*s))(np.hypot(p[...,0]-x,p[...,2]-z)/s),(x-.2*s,.12*s,z-.2*s),(x+.2*s,.40*s,z+.2*s),sl,.0076,None,.3)
    for i in range(3):a=(.36,.40,.30)[i];rod(b,'Bark',[V(a,.022,.16+i*.05),V(a-.15,.022+(i==2)*.0,.23+i*.05)],.020,.0062)
    st=V(-.27,.02,.27);[along(b,lambda q:lathe(q,('Bark2',),(0,.0,0),[(0,.006),(.03,.019),(.065,.012),(.085,.0)],8),(C(a),.12,S(a)),st) for a in np.arange(8)*np.pi/4];b.ball(st+V(0,.008,0),(.018,.012,.018),'Bark',m=10);return b
def furs():   # rolled furs, tied with leather
    b=Bag()
    def fur(b,c,r,L,sl,k):
        c=V(*c);tuft=lambda p:.013*abs(S(p[...,0]*24+k+2*S(p[...,1]*21)))*abs(S(np.arctan2(p[...,1]-c[1],p[...,2]-c[2])*7+p[...,0]*9+k))+.005*S(p[...,0]*75)*S(p[...,1]*62+p[...,2]*58)
        b.add(lambda p:both(np.hypot(p[...,1]-c[1],p[...,2]-c[2])-r*(1-.12*np.exp(-((abs(p[...,0]-c[0])-L*.52)/.035)**2)),abs(p[...,0]-c[0])-L,.03)*.8-tuft(p),c-V(L+.04,r+.04,r+.04),c+V(L+.04,r+.04,r+.04),sl,.0085,None,.34)
        for s in(-1,1):
            x=c[0]+s*L*.52;along(b,lambda q:lathe(q,('Leather',),(0,-.016,0),[(0,r*.86),(.004,r*.99),(.028,r*.99),(.032,r*.86)],26),(1,0,0),(x,c[1],c[2]));e=V(c[0]+s*(L+.006),c[1],c[2]);A=np.linspace(0,13,46);rod(b,'Hide',[e+V(0,S(a)*r*.06*a,C(a)*r*.06*a) for a in A],.0075,.0066,None,.3)
    fur(b,(0,.125,-.13),.125,.27,'Fur2',1);fur(b,(0,.125,.13),.125,.27,'Fur',2);fur(b,(0,.335,0),.125,.26,'Fur3',4);[knob(b,(s*.135,.335-.0,.128),(.018,.018,.012),'Bone',10) for s in(-1,1)];return b
def seaglass():   # smooth pieces of old bottles in a shell
    b=Bag()
    def shell(p):
        r=np.hypot(p[...,0],p[...,2]);a=np.arctan2(p[...,0],p[...,2]+.30);return np.maximum(abs(p[...,1]-.45*np.clip(r,0,.5)**1.7*1.6-.012-.010*C(a*26))-.012,ell(p,(0,.1,0),(.38,.5,.33)))*.6
    b.add(shell,(-.42,-.03,-.36),(.42,.26,.36),'Shell',.0085,None,.3)
    P=[(0,.10,0,.10),(.16,.12,.03,.09),(-.15,.12,.04,.095),(.05,.11,.17,.085),(-.07,.12,-.14,.09),(.11,.13,-.13,.08),(-.07,.22,.05,.085),(.08,.22,.03,.09),(.0,.21,-.07,.07),(.02,.30,.02,.075),(-.17,.20,-.06,.06),(.19,.21,-.05,.055)]
    for i,(x,y,z,s) in enumerate(P):
        q=Bag();sq=(2.6,3.2,2.3)[i%3];d=V(s*1.05,s*.55,s*(.72+.2*(i%2)));q.add(lambda p:boxy(p,(0,0,0),d,sq)+.004*S(p[...,0]*40+i)*S(p[...,2]*36),-d-.02,d+.02,('GlassG','GlassB','GlassW','GlassT')[i%4],.0076,None,.3);into(b,mul(q,(.55*S(i*2.1),1,.55*C(i*1.7)),(S(i*1.3),0,C(i*1.3)),(x,y,z)))
    for x,z,i in((.40,.24,0),(-.38,.25,1),(.24,.36,3)):blob_(b,('GlassG','GlassB','GlassW','GlassT')[i],(x,.026,z),(.050,.026,.038),.0066)
    return b
def obsidian():   # sharp black glass on warm rock
    b=Bag();b.add(lambda p:np.maximum(boxy(p,(0,.03,0),(.33,.085,.25),2.4)+.016*S(p[...,0]*19)*S(p[...,2]*22+1)+.008*S(p[...,0]*45+p[...,1]*30),-p[...,1]),(-.38,-.02,-.30),(.38,.16,.30),'Rock',.0088,None,.3)
    b.add(lambda p:np.maximum(boxy(p,(0,.03,0),(.334,.090,.254),2.4)+.016*S(p[...,0]*19)*S(p[...,2]*22+1)+.008*S(p[...,0]*45+p[...,1]*30)-.001,abs(S(p[...,0]*11+2*S(p[...,2]*9))*.05+(p[...,2]-.02)*.35+.02*S(p[...,0]*31))-.0055+np.clip(abs(p[...,0])-.24,0,1)*.3),(-.38,.0,-.30),(.38,.17,.30),'Lava',.0066,None,.35)
    for i,(x,z,h,r,tx,tz) in enumerate(((0,0,.56,.095,.05,.0),(.15,.04,.40,.080,.42,.10),(-.15,.02,.43,.085,-.38,.05),(.05,.15,.30,.065,.15,.50),(-.08,-.13,.36,.070,-.15,-.40),(.24,-.05,.22,.055,.75,-.15),(-.25,.09,.20,.050,-.7,.30))):
        n=6;A=np.arange(n)*2*np.pi/n+i;R=[r*(.78+.34*((i*3+j*5)%7)/6) for j in range(n)];d=V(tx,1,tz)/np.linalg.norm(V(tx,1,tz));u=np.cross(d,V(0,0,1));u/=np.linalg.norm(u);w=np.cross(d,u);o=V(x,.05,z);lo=[o+(u*C(a)+w*S(a))*q*.72 for a,q in zip(A,R)];mi=[o+d*h*(.60+.12*((j*3+i)%4)/3)+(u*C(a)+w*S(a))*q for j,(a,q) in enumerate(zip(A,R))];tip=o+d*h+u*r*.25
        for j in range(n):
            k=(j+1)%n
            for T in((lo[j],lo[k],mi[k]),(lo[j],mi[k],mi[j]),(mi[j],mi[k],tip)):
                T=np.array(T);m=np.cross(T[1]-T[0],T[2]-T[0]);m/=np.linalg.norm(m);out_=T.mean(0)-(o+d*h*.4);I=np.array([[0,1,2]])
                if m@out_<0:m=-m;I=I[:,::-1]
                b.put(T,np.array([m]*3),I,('Obs','Obs','ObsE')[(i+j)%3])
    return b
def cloudwool():   # a fluffy heap of cloud, spun onto a spindle
    b=Bag();L=[(0,.17,0,.17),(.18,.13,.04,.13),(-.19,.13,.02,.135),(.08,.12,.16,.12),(-.09,.12,.15,.125),(.10,.29,.0,.125),(-.09,.31,.0,.13),(.0,.13,-.14,.13),(.29,.09,.08,.085),(-.30,.09,.07,.085),(.01,.40,.0,.095)]
    b.add(lambda p:sm(.045,*[ell(p,(x,y,z),(r,r*.94,r)) for x,y,z,r in L])-.0075*abs(S(p[...,0]*30+2*S(p[...,1]*17)))*abs(S(p[...,1]*28+2*S(p[...,2]*19))),(-.44,-.02,-.32),(.44,.54,.33),'Wool',.0092,None,.3)
    def sp(q):
        lathe(q,('Wood',),(0,0,0),[(-.05,0),(-.03,.018),(.0,.022),(.60,.016),(.63,.026),(.655,.022),(.67,0)],14);lathe(q,('Wood2',),(0,.02,0),[(0,0),(0,.105),(.012,.115),(.030,.115),(.042,.105),(.042,0)],28)
        lathe(q,('Yarn',),(0,.065,0),[(0,.02),(.01,.075),(.10,.105),(.20,.100),(.33,.045),(.37,.018)],26);n=17*12;rod(q,'Yarn2',[V(C(a)*rr,.075+.34*k,S(a)*rr) for k,a,rr in ((k,k*2*np.pi*17,np.interp(.34*k,(0,.01,.09,.19,.32,.35),(.05,.078,.107,.102,.048,.026))) for k in np.linspace(0,1,n))],.0075,.0066,None,.35)
    along(b,sp,(-.62,.75,.10),(.40,.02,.24),1);rod(b,'Yarn2',curve([(.17,.42,.26),(.05,.40,.24),(.0,.30,.23),(-.02,.24,.20)],16),.0075,.0060);return b
def pearls():   # an open clam full of pearls
    b=Bag()
    def half(q,sl,inn):
        f=lambda p:ell(p,(0,0,0),(.34,.150,.29))+.0085*C(np.arctan2(p[...,0],p[...,2]+.34)*24)*np.clip((p[...,2]+.30)*4,0,1);g=lambda p:ell(p,(0,.02,0),(.305,.125,.255));q.add(lambda p:np.maximum(np.maximum(f(p),p[...,1]-.012),-g(p)-.004),(-.38,-.18,-.33),(.38,.04,.33),sl,.0085,None,.3);q.add(lambda p:np.maximum(np.maximum(g(p)-.010,p[...,1]-.006),-g(p)-.014),(-.34,-.15,-.29),(.34,.03,.29),inn,.0076,None,.3)
    q=Bag();half(q,'Shell','ShellIn');into(b,mul(q,(0,1,0),(0,0,1),(0,.16,0)));q=Bag();half(q,'Shell','ShellIn');into(b,mul(q,(0,-.42,.91),(0,.91,.42),(0,.300,-.355)))
    for i,(x,y,z,r) in enumerate(((0,.185,.05,.085),(.135,.165,.03,.062),(-.135,.165,.04,.060),(.075,.16,.155,.052),(-.07,.16,.16,.050),(.06,.165,-.08,.055),(-.075,.165,-.075,.058),(.215,.165,.06,.036),(-.21,.165,.065,.036),(.0,.285,.06,.050),(.155,.165,.125,.034),(-.15,.165,.125,.034))):b.ball((x,y,z),(r,)*3,('Pearl','Pearl','PearlP','Pearl','PearlB')[i%5],m=22)
    for x,z,r in((.33,.24,.030),(-.30,.26,.026),(.24,.31,.024)):b.ball((x,r,z),(r,)*3,'Pearl',m=16)
    rod(b,'Weed',curve([(-.34,.0,-.05),(-.42,.12,-.03),(-.37,.24,-.06),(-.44,.36,-.04)],14),list(np.linspace(.020,.006,14)),.0066);rod(b,'Weed',curve([(.35,.0,-.08),(.42,.10,-.06),(.39,.20,-.10),(.45,.28,-.08)],14),list(np.linspace(.018,.006,14)),.0066);return b
G=[('spore','Spore dust','mushroom','Mushroom forest',spore,'Glowing powder that falls from the caps at night. Mixed into wood and clay it makes a building grow strong.',{'Cloth':'#8a5a3a','Rope':'#e2c48a','Glow':'#4fe3c4','Stem':'#f3e6cc','Cap2':'#7a43c4','Spots':'#f6efe0','Gills':'#e2c9a4'}),
('marble','Marble','greek','Greek and Roman',marble,'White stone with lines of grey and gold. Nothing else looks as good on a temple.',{'Marble':'#f3f0ea','Vein':'#a3a5ae','Gold':'#d9a032'}),
('silk','Silk','china','Chinese temple',silk,'Soft shining cloth on wooden rolls. It hangs in every hall and covers every seat of honor.',{'Jade':'#2fa07a','Red':'#c8302a','Violet':'#7a3fc0','Light':'#f0dcc0','Gold':'#e0a82e','Wood':'#7a4526'}),
('amber','Amber','jungle','Jungle',amber,'Tree sap that turned to stone long ago. If you are lucky there is a bug in it.',{'Amber':'#d86a06','AmberL':'#f09a1c','Dark':'#3a1c0c','Leaf':'#4f9a3c','Leaf2':'#2f7a3a'}),
('spice','Spices','desert','Desert',spices,'Red, yellow and orange powder with a strong smell. Traders cross the whole desert for it.',{'Clay':'#b0643a','Gold':'#e0a82e','SpiceR':'#c9301c','SpiceY':'#f0b51e','SpiceO':'#e8741e','Bark':'#8a4f2a','Bark2':'#6a3a20'}),
('fur','Furs','viking','Viking',furs,'Thick warm furs, rolled up and tied. No longhouse stays warm without them.',{'Fur':'#a06a3c','Fur2':'#6a4a34','Fur3':'#d8cdbb','Leather':'#4a2c1c','Hide':'#e2c49a','Bone':'#f0e6d0'}),
('glass','Sea glass','pirate','Pirate cove',seaglass,'Pieces of old bottles that the sea made smooth. Pirates put them in windows and lamps.',{'Shell':'#f0d2b4','GlassG':'#3fb56a','GlassB':'#2f8ad0','GlassW':'#e4f4ee','GlassT':'#3fd0c4'}),
('obs','Obsidian','volcano','Volcano forge',obsidian,'Black glass from cooled lava. It is sharp, and it never cracks in the heat.',{'Rock':'#5a4640','Lava':'#ff6a1a','Obs':'#2a2438','ObsE':'#5a4a86'}),
('wool','Cloud wool','sky','Sky islands',cloudwool,'Wool combed from low clouds and spun into yarn. A house stuffed with it nearly floats.',{'Wool':'#f4f8ff','Wood':'#b07a48','Wood2':'#8a5630','Yarn':'#bfe0f8','Yarn2':'#8fc4ee'}),
('pearl','Pearls','sea','Undersea',pearls,'Round and shining, straight from the clam. Undersea builders use them as lamps.',{'Shell':'#c88aa0','ShellIn':'#f8e2e4','Pearl':'#f6f1ea','PearlP':'#f4c6d2','PearlB':'#c6dcf0','Weed':'#3f8a5a'})]
if __name__=='__main__':
    one=sys.argv[1:];old={x['id']:x for x in json.load(open('beans/goods.json'))} if os.path.exists('beans/goods.json') else {};o=[]
    for i,n,r,rn,f,about,C0 in G:
        if one and i not in one and i in old:q=old[i];q.update(about=about,name=n,colors=C0);o.append(q);continue
        bean.LIMIT=16000;b=f();P=np.concatenate([x[0] for x in b.L]);lo,hi=P.min(0),P.max(0);d=b.save();print(i,d['t'],(hi-lo).round(2),[s for s in d['slots'] if s not in C0],flush=True)
        o.append(dict(id=i,name=n,realm=r,realmName=rn,about=about,good=1,hold='',mid=[round(float(q),3) for q in (lo+hi)/2],big=round(float(max(hi[0]-lo[0],(hi[1]-lo[1])*1.3,.86)),3),colors=C0,mesh=d))
    ix={r['id']:r['list'] for r in json.load(open(os.environ.get('GAME','/home/claude/ten-realms')+'/assets/critters/index.json'))['realms']}   # who gives it
    for q in o:q['from']=[[c['name'],k+1] for k,c in enumerate(ix[q['realm']])]
    json.dump(o,open('beans/goods.json','w'));print(os.path.getsize('beans/goods.json')//1024,'KB')
