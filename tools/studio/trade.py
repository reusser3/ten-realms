"""Three ideas for the trading island in the middle of the family's sea. Writes beans/trade.json for the studio.
Ten little stalls, one in the color of every realm, and small people to show the size. Run it in the folder with bean.py and build.py."""
from weapons import *
import sys,os,json
COL=['#8a4fc0','#e8643f','#c22f28','#4aa53c','#e0a030','#5f8fb0','#3a3a48','#ff6a1f','#5ab0f0','#19b0a8']
def rot(p,a):c,s=np.cos(a),np.sin(a);return V(p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c)
def at(b,f,c,a=0,s=1):   # draws f at c, turned by a, s times as big
    q=Bag();f(q);C_,S_=np.cos(a),np.sin(a);M=np.array([[C_,0,-S_],[0,1,0],[S_,0,C_]])
    o=Bag();o.L=[((v@M)*s+V(*c),n@M,*r) for v,n,*r in q.L];o.F=dict(q.F);into(b,o)
def person(b,k):   # a bean, only to show the size
    lathe(b,(f'R{k}',),(0,0,0),[(0,0),(.004,.020),(.030,.027),(.048,.025)],12);lathe(b,('Skin',),(0,.044,0),[(0,.0245),(.020,.0225),(.036,.014),(.042,0)],12);b.ball((0,.082,-.002),(.022,.011,.021),'Hair',m=10);[b.ball((s*.009,.064,.021),(.0032,.0045,.003),'Dark',m=6) for s in(-1,1)]
def stall(b,k):   # a counter with a striped roof; the front looks to +z
    c=f'R{k}'
    for x in(-.105,.105):
        for z,h in((-.06,.215),(.07,.18)):cyl(b,'Wood',(x,0,z),(x,h,z),.0075,6)
    slab(b,'Wood2',(-.115,0,.035),(.115,.070,.085));slab(b,'Wood',(-.125,.070,.025),(.125,.082,.095))
    for i in range(5):x0=-.13+i*.052;panel(b,c if i%2==0 else 'White',(x0,.222,-.085),(x0,.170,.115),(.052,0,0),.010)
    for i in range(5):x0=-.13+i*.052;b.ball((x0+.026,.166,.115),(.026,.016,.007),c if i%2==0 else 'White',m=10)
    for i,(x,r) in enumerate(((-.085,.018),(-.045,.014),(0,.019),(.045,.015),(.085,.018))):b.ball((x,.082+r*.8,.058),(r,r,r),('Gold',c,'Glow','White',c)[i],m=10)
    at(b,lambda q:person(q,k),(.0,0,-.02),0,1.1)
def crate(b,c,s,a=0):at(b,lambda q:(slab(q,'Wood2',(-s,0,-s),(s,2*s,s)),slab(q,'Wood',(-s*1.06,2*s*.8,-s*1.06),(s*1.06,2*s,s*1.06)),slab(q,'Wood',(-s*1.06,0,-s*1.06),(s*1.06,2*s*.2,s*1.06))),c,a)
def boat(b,k):   # a small rowing boat with a sail in the color of a realm
    b.add(lambda p:np.maximum(np.maximum(ell(p,(0,.045,0),(.060,.060,.135)),p[...,1]-.050),-ell(p,(0,.062,0),(.046,.045,.118))),(-.07,-.03,-.15),(.07,.06,.15),'Wood',.0085,None,.3);cyl(b,'Wood2',(0,.0,.02),(0,.24,.02),.0055,6)
    G=np.array([[V(.0+.030*np.sin(np.pi*v),.075+u*.155,.02+(v-.12)*.15*(1-u)) for v in np.linspace(0,1,8)] for u in np.linspace(0,1,8)]);surf(b,f'R{k}',G,lambda p:p*0+V(1,0,0));surf(b,f'R{k}',G-V(.002,0,0),lambda p:p*0+V(-1,0,0))
def dock(b,c,a,L=.34):   # a jetty that goes out to +z
    def f(q):[slab(q,'Wood' if i%2 else 'Wood2',(-.055,-.012,i*.034),(.055,.004,i*.034+.031)) for i in range(int(L/.034))];[(cyl(q,'Bark',(x,-.20,z),(x,.050,z),.011,7),q.ball((x,.052,z),(.013,.010,.013),'Rope',m=8)) for x in(-.058,.058) for z in(L*.35,L-.02)]
    at(b,f,c,a)
def tree(b,c,s=1,n=7):
    c=V(*c);t=c+V(.05,.30,.02)*s;rod(b,'Bark',[c,c+V(.02,.15,.0)*s,t],[.022*s,.016*s,.012*s],.0075)
    for i in range(n):a=i*2*np.pi/n+.3;d=V(C(a),0,S(a));frond(b,('Leaf','Leaf2')[i%2],[t,t+(d*.10+V(0,.035,0))*s,t+(d*.19+V(0,-.045,0))*s],.040*s,(0,1,0),.12)
    [b.ball(t+V(C(i*2.1)*.02,-.018,S(i*2.1)*.02)*s,(.014*s,)*3,'Bark',m=8) for i in range(3)]
def lantern(b,c,s=1):c=V(*c);cyl(b,'Bark',c,c+V(0,.16,0)*s,.008*s,6);b.ball(c+V(0,.185,0)*s,(.026*s,.030*s,.026*s),'Glow',m=12);lathe(b,('Wood2',),c+V(0,.207*s,0),[(0,.030*s),(.012*s,.018*s),(.020*s,0)],10)
def market():   # stalls around a lantern tower, on wooden decks
    b=Bag();n=44
    for j in range(n):   # planks of the deck, like the slices of a cake
        a0,a1=j*2*np.pi/n,(j+.93)*2*np.pi/n;P=[V(C(a)*r,0,S(a)*r) for a,r in((a0,.30),(a1,.30),(a1,1.0),(a0,1.0))];T=np.array([p+V(0,.10,0) for p in P]);D=T-V(0,.035,0);sl=('Wood','Wood2','Wood3')[j*7%3];up=np.array([V(0,1,0)]*4);b.put(T,up,np.array([[0,2,1],[0,3,2]]) if np.cross(T[2]-T[0],T[1]-T[0])[1]>0 else np.array([[0,1,2],[0,2,3]]),sl);o=V(C((a0+a1)/2),0,S((a0+a1)/2));b.put(np.array([T[2],T[3],D[3],D[2]]),np.array([o]*4),np.array([[0,1,2],[0,2,3]]),'Bark')
    [cyl(b,'Bark',(C(a)*r,-.10,S(a)*r),(C(a)*r,.09,S(a)*r),.022,8) for r in(.55,.93) for a in np.arange(10)*np.pi/5+.31];hoop(b,'Bark',(0,.055,0),1.005,.05,.02,44)
    lathe(b,('Stone','Stone2'),(0,.0,0),[(-.05,.33),(.10,.32),(.16,.31),(.17,.24),(.34,.20),(.52,.165),(.70,.145)],28,2);lathe(b,('Wood2',),(0,.70,0),[(0,.145),(.0,.235),(.03,.240),(.035,0)],28);lathe(b,('Glow',),(0,.735,0),[(0,.10),(.03,.135),(.12,.150),(.21,.135),(.24,.10)],24)
    for a in np.arange(8)*np.pi/4:cyl(b,'Wood2',(C(a)*.155,.73,S(a)*.155),(C(a)*.155,.98,S(a)*.155),.010,6)
    lathe(b,('R2',),(0,.975,0),[(-.01,.0),(-.01,.265),(.02,.225),(.10,.120),(.19,.045),(.25,.012),(.26,0)],28);b.ball((0,1.25,0),(.026,)*3,'Gold',m=12);cyl(b,'Gold',(0,1.25,0),(0,1.33,0),.006,6);door(b,(0,.10,.32),.12,.20,(0,0,1),'Wood2','Wood')
    for k in range(10):
        a=np.pi/2+(k+.5)*np.pi/5;c=V(C(a),0,S(a));at(b,lambda q:stall(q,k),c*.74+V(0,.10,0),np.pi/2-a,1.12);lights(b,c*.20+V(0,.74,0),c*.93+V(0,.36,0),('Glow','R4','R9','R7'),.05,6,.9);cyl(b,'Bark',c*.93+V(0,.10,0),c*.93+V(0,.38,0),.009,6)
    for k in range(5):a=np.pi/2+k*2*np.pi/5;o=V(C(a),0,S(a));dock(b,o*.98+V(0,.09,0),np.pi/2-a,.36);at(b,lambda q:boat(q,k*2),rot(V(.14,-.0,1.20),np.pi/2-a),np.pi/2-a+.1,1.25)
    crate(b,(.36,.10,.36),.035,.4);crate(b,(.43,.10,.30),.028,.9);crate(b,(-.42,.10,.30),.034,.2);at(b,lambda q:person(q,4),(.10,.10,.46),.3,1.2);at(b,lambda q:person(q,8),(-.08,.10,.50),-.5,1.2);return b
def turtle():   # the market rides on the back of a sleepy sea turtle
    b=Bag();g=.0125
    b.add(lambda p:sm(.06,ell(p,(0,.05,-.02),(.80,.20,.88)),cone(p,(0,.07,.72),(0,.13,1.02),.17,.15),ell(p,(0,.17,1.17),(.205,.175,.235))),(-.9,-.2,-1.0),(.9,.42,1.45),'Skin2',g,None,.22)
    for s in(-1,1):
        b.add(lambda p:sm(.05,ell(rotp(p,V(s*.95,.03,.52),s*.62),(0,0,0),(.42,.050,.165))),(s*.95-.5,-.12,.05),(s*.95+.5,.18,1.05),'Skin2',g,None,.25);b.add(lambda p:ell(rotp(p,V(s*.66,.02,-.80),-s*.75),(0,0,0),(.27,.045,.13)),(s*.66-.35,-.1,-1.15),(s*.66+.35,.14,-.45),'Skin2',g,None,.25)
        b.ball((s*.152,.225,1.27),(.040,.036,.046),'White',m=14);b.add(lambda p:np.maximum(ell(p,(s*.150,.228,1.268),(.050,.046,.056)),-(p[...,1]-.222)),(s*.15-.07,.17,1.2),(s*.15+.07,.30,1.34),'Skin3',.0075,None,.4);b.ball((s*.182,.208,1.288),(.014,.020,.020),'Dark',m=8);b.ball((s*.055,.205,1.392),(.010,.008,.008),'Dark',m=6)
        [b.ball((s*(.80+.14*i),.075-.012*i,.56-.10*i),(.050-.008*i,.014,.040-.006*i),'Skin3',m=8) for i in range(4)]
    rod(b,'Mouth',curve([(-.165,.115,1.29),(-.08,.095,1.385),(0,.098,1.405),(.08,.095,1.385),(.165,.115,1.29)],16),.0075,.0068)
    b.add(lambda p:np.maximum(ell(p,(0,.10,-.05),(.86,.36,.93))-.012*np.minimum(1,abs(S(p[...,0]*9))*abs(S(p[...,2]*8+p[...,0]*2))*2.2),-(p[...,1]-.12)),(-.95,.10,-1.05),(.95,.52,.95),'Shell',g,None,.22);b.add(lambda p:both(ell(p,(0,.12,-.05),(.90,.40,.97)),abs(p[...,1]-.125)-.030,.02),(-1.0,.07,-1.1),(1.0,.18,1.0),'Shell2',g,None,.22)
    P0=np.array([(C(a)*.71,S(a)*.77-.05) for a in np.arange(12)*np.pi/6+.13])
    for x,z in P0:b.add(lambda p:both(ell(p,(0,.10,-.05),(.880,.378,.950)),np.hypot(p[...,0]-x,(p[...,2]-z))-.135-.012*C(np.arctan2(p[...,2]-z,p[...,0]-x)*6),.02),(x-.18,.12,z-.18),(x+.18,.46,z+.18),'Scute',.0105,None,.3)
    b.add(lambda p:np.maximum(ell(p,(0,.10,-.05),(.78,.385,.84))-.010*S(p[...,0]*13)*S(p[...,2]*11),-(p[...,1]-(.335+.02*S(np.arctan2(p[...,0],p[...,2])*9)))),(-.8,.30,-.9),(.8,.55,.8),'Grass',g,None,.25)
    top=lambda x,z:.10+.375*np.sqrt(max(0,1-(x/.80)**2-((z+.05)/.86)**2))+.022
    b.add(lambda p:both(np.hypot(p[...,0],p[...,2]+.05)-.235,abs(p[...,1]-.475)-.030,.012),(-.27,.42,-.32),(.27,.53,.22),'Stone',.0095,None,.3)
    lathe(b,('Wood2',),(0,.50,-.05),[(0,.135),(.20,.120),(.21,0)],20);lathe(b,('Leaf2','Leaf'),(0,.68,-.05),[(0,.23),(.05,.19),(.12,.12),(.19,.045),(.21,0)],22,1);door(b,(0,.505,.085),.10,.16,(0,0,1),'Wood','Gold');cyl(b,'Bark',(0,.88,-.05),(0,1.12,-.05),.009,6);banner2(b,(.075,1.11,-.05),.15,.12,'R7')
    for k in range(10):a=np.pi/2+(k+.5)*np.pi/5;x,z=C(a)*.46,S(a)*.50-.05;at(b,lambda q:(stall(q,k),slab(q,'Wood2',(-.14,-.06,-.10),(.14,.002,.13))),(x,top(x,z)+.018,z),np.pi/2-a,.98)
    for x,z,s in((-.36,.60,.75),(.60,-.36,.85),(-.60,-.40,.95),(.10,-.72,.8)):tree(b,(x,top(x,z)-.03,z),s)
    for x,z in((.30,.62),(-.63,.22),(.64,.18),(-.30,-.66)):lantern(b,(x,top(x,z)-.02,z),.9)
    # wooden steps from the water up the shell
    for i in range(9):t=i/8;x,z=.0,1.0-t*.40;y=.12+(top(0,z)-.10)*t if t<1 else top(0,z);slab(b,'Wood' if i%2 else 'Wood2',(.42-.075,.06+.40*t,1.04-t*.50-.030),(.42+.075,.085+.40*t,1.04-t*.50+.030))
    dock(b,(.42,.075,1.05),.25,.36);at(b,lambda q:boat(q,0),(.72,-.0,1.24),.25,1.3);at(b,lambda q:boat(q,4),(-1.18,-.0,-.28),2.6,1.3);at(b,lambda q:person(q,2),(.44,.085,1.14),.3,1.2);return b
def rotp(p,c,a):q=p-c;k,s=np.cos(a),np.sin(a);return np.stack([q[...,0]*k-q[...,2]*s,q[...,1],q[...,0]*s+q[...,2]*k],-1)
def hand():   # a giant stone hand holds the market above the waves
    b=Bag();g=.0125;ro=lambda p:.012*S(p[...,0]*14+1)*S(p[...,1]*13)*S(p[...,2]*15+2)
    F=[((-.52,.46,-.30),(-.86,.66,-.42),(-.98,.98,-.40),(-.86,1.22,-.34),.155),((-.22,.44,-.56),(-.34,.70,-.94),(-.36,1.10,-1.02),(-.30,1.38,-.88),.165),((.14,.44,-.60),(.16,.72,-1.00),(.17,1.16,-1.08),(.14,1.46,-.92),.170),((.46,.45,-.44),(.60,.68,-.76),(.66,1.04,-.82),(.58,1.30,-.72),.155)]
    T=((.56,.40,.20),(.94,.52,.34),(1.12,.78,.36),(1.06,.98,.32),.165)
    def f(p):
        L=[ell(p,(0,.36,-.04),(.78,.22,.72)),cone(p,(0,.30,.0),(.06,-.12,.10),.44,.36)]
        for a,c,d,e,r in F+[T]:L+=[cone(p,a,c,r*1.10,r),cone(p,c,d,r,r*.93),cone(p,d,e,r*.93,r*.76)]
        return np.maximum(sm(.075,*L)-ro(p),-np.maximum(ell(p,(0,.86,-.02),(.80,.40,.72)),-(p[...,1]-.47)))
    b.add(f,(-1.2,-.14,-1.3),(1.35,1.66,.86),'Stone',g,None,.20)
    for a,c,d,e,r in F+[T]:   # nails and rings of moss
        e,d=V(*e),V(*d);u=(e-d)/np.linalg.norm(e-d);out_=V(e[0],0,e[2]);out_/=np.linalg.norm(out_);b.add(lambda p:np.maximum(ell(p,e+out_*r*.52+u*.01,(r*.62,r*.75,r*.62)),-(cone(p,d,e+u*.02,r*.93,r*.80)+.012)) ,e-.18,e+.18,'Stone2',.0095,None,.35)
    b.add(lambda p:np.maximum(f(p)-.012,-(p[...,1]-.05*S(np.arctan2(p[...,0],p[...,2])*7)-.10)*-1+0) if False else np.maximum(f(p)-.012,p[...,1]-.09-.05*S(np.arctan2(p[...,0],p[...,2])*7)),(-.7,-.13,-.6),(.75,.18,.7),'Moss',g,None,.25)
    lathe(b,('Wood','Wood2'),(0,.475,-.02),[(0,0),(0,.60),(.030,.61),(.034,.60),(.034,.45),(.034,.30),(.034,.15),(.034,0)],36,2)
    lathe(b,('Stone2',),(0,.505,-.02),[(0,.13),(.05,.125),(.06,.10),(.16,.045),(.20,.10),(.23,.115),(.235,0)],20);lathe(b,('Water',),(0,.735,-.02),[(0,.10),(.006,0)],18);b.ball((0,.79,-.02),(.045,)*3,'Glow',m=14)
    for k in range(10):a=np.pi/2+(k+.5)*np.pi/5;at(b,lambda q:stall(q,k),(C(a)*.44,.508,S(a)*.44-.02),np.pi/2-a,1.0)
    tips=[V(*x[3]) for x in F+[T]]
    for i,t in enumerate(tips):lantern(b,t+V(0,.08,0),1.15)
    [lights(b,tips[i]+V(0,.24,0),tips[i+1]+V(0,.24,0),('Glow','R4','R9','R7'),.10,9,1.1) for i in range(3)];lights(b,tips[3]+V(0,.24,0),tips[4]+V(0,.24,0),('Glow','R4','R9','R7'),.14,11,1.1)
    # stairs from the jetty up to the palm
    for i in range(13):t=i/12;slab(b,'Wood' if i%2 else 'Wood2',(-.30-.08,.06+.41*t-.012,1.05-t*.50-.026),(-.30+.08,.06+.41*t+.010,1.05-t*.50+.026))
    for x in(-.385,-.215):rod(b,'Rope',curve([(x,.17,1.05),(x,.33,.82),(x,.60,.55)],10),.007,.0062);[cyl(b,'Bark',(x,y0,z),(x,y1,z),.010,6) for y0,y1,z in((-.1,.19,1.06),(.0,.37,.80))]
    dock(b,(-.30,.055,1.05),0,.36);at(b,lambda q:boat(q,8),(-.10,0,1.26),.1,1.3);at(b,lambda q:boat(q,2),(-.52,0,1.20),-.15,1.3);at(b,lambda q:person(q,3),(-.30,.062,1.22),.2,1.2);at(b,lambda q:person(q,6),(.05,.51,.30),.4,1.15);return b
BASE={**{f'R{k}':c for k,c in enumerate(COL)},'Wood':'#b07a48','Wood2':'#8a5630','Wood3':'#9c6a3c','Bark':'#6a4228','Rope':'#e2c48a','White':'#f6efe0','Gold':'#e0a82e','Glow':'#ffc85a','Skin':'#f0b58c','Hair':'#5a2f1a','Dark':'#2a1a14','Stone':'#b9b2a4','Stone2':'#8f887c','Leaf':'#5fae4a','Leaf2':'#2f8a4a','Moss':'#5f8a45','Grass':'#6cae4c','Skin2':'#6fae7a','Skin3':'#4f8f62','Shell':'#a8703c','Shell2':'#d9b070','Mouth':'#2f5a42','Water':'#3fc0d0','Iron':'#4a4a52','Scute':'#8a5530'}
IDEAS=[('market','Lantern market',market,'Ten stalls on wooden decks around a tall lantern tower. The lantern shines over the whole sea at night, so everyone finds it.',{}),
('turtle','Turtle market',turtle,'The market rides on the back of a huge, sleepy sea turtle. It could swim very slowly around the sea, so it is in a different place every day.',{}),
('hand','The giant hand',hand,'A stone hand from an old giant holds the market above the waves. Lanterns hang between its fingers, and you climb the steps to the palm.',{'Stone':'#a9a7a8','Stone2':'#d9cdb4'})]
if __name__=='__main__':
    one=sys.argv[1:];old={x['id']:x for x in json.load(open('beans/trade.json'))} if os.path.exists('beans/trade.json') else {};o=[]
    for i,n,f,about,C1 in IDEAS:
        C0={**BASE,**C1}
        if one and i not in one and i in old:q=old[i];q.update(name=n,about=about);o.append(q);continue
        bean.LIMIT=62000;b=f();P=np.concatenate([x[0] for x in b.L]);lo,hi=P.min(0),P.max(0);m=max(abs(lo).max(),hi.max());k=min(1,1.55/m);b.L=[(v*k,*q) for v,*q in b.L];lo,hi=lo*k,hi*k;d=b.save();print(i,d['t'],lo.round(2),hi.round(2),[s for s in d['slots'] if s not in C0],flush=True)
        o.append(dict(id=i,name=n,about=about,trade=1,hold='',mid=[round(float(lo[0]+hi[0])/2,3),0,round(float(lo[2]+hi[2])/2,3)],big=round(float(max(hi[0]-lo[0],hi[2]-lo[2])),3),colors={k:v for k,v in C0.items() if k in d['slots']},mesh=d))
    json.dump(o,open('beans/trade.json','w'));print(os.path.getsize('beans/trade.json')//1024,'KB')
