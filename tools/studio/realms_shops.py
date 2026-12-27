"""How the six new shops look in each realm: python3 realms_shops.py <realm> [shops]. The layouts are in shopkit.py."""
from shopkit import *
def cone_(b,x,y,z,r,h,sl='Roof',s2='Roof2',n=16,tip='Gold'):   # a round pointed roof with ribs
    lathe(b,(sl,),(x,y,z),[(-.012,r*.96),(0,r),(.014,r),(h,.012)],30);[cyl(b,s2,(x+C(a)*r*.99,y+.018,z+S(a)*r*.99),(x+C(a)*.02,y+h+.004,z+S(a)*.02),.0085,5,.005) for a in np.arange(n)*2*PI/n];tip and egg(b,tip,(x,y+h+.012,z),(0,.022,0),(.020,0,0),(0,0,.020),10,6)
def shed(b,w,d,y,sl='Roof',s2='Roof2',n=None):   # a sloping stall roof with tiles
    panel(b,sl,(-w/2,y+.045,-d/2-.015),(-w/2,y-.055,d/2+.03),V(w,0,0),.018);ribs(b,s2,(-w/2,y+.056,-d/2-.015),(-w/2,y-.044,d/2+.03),V(w,0,0),n or max(5,int(w/.055)),.0115)
def pal_tank(b,x,z,y0,h,r,band='Brass',water='Water',n=7,base='Stone2',cols=('Fish2','CapF','Gold')):   # a tall jar of water with fish swimming around it
    lathe(b,(base,),(x,0,z),[(-.02,r*1.12),(y0*.7,r*1.08),(y0*.8,r*1.2),(y0,r*1.2),(y0,r*.9)],22);lathe(b,(water,),(x,y0,z),[(0,r*.94),(h*.5,r*1.04),(h,r*.94),(h,0)],24);[cyl(b,band,(x+C(a)*r*1.06,y0-.01,z+S(a)*r*1.06),(x+C(a)*r*.98,y0+h+.01,z+S(a)*r*.98),.009,6) for a in np.arange(6)*1.047+.3];[ring(b,band,(x,y0+q*h,z),r*(1.0+.09*(q==.5)),.010) for q in(.03,.5,.98)];[fish(b,(x+C(a)*r*1.1,y0+.05+(h-.09)*i/max(1,n-1),z+S(a)*r*1.1),(-S(a),.15,C(a)),r*.36,cols[i%len(cols)]) for i,a in enumerate(np.arange(n)*.9+.4)]
def palm(b,c,h=.4,s=1,leaf='Leaf',nut=None):
    from plants import blade
    c=V(*c);P=[c+V(.05*np.sin(t*1.6)*s,h*t,0) for t in np.linspace(0,1,8)];[cyl(b,'Bark',p,q,(.020-.007*i/7)*s,7) for i,(p,q) in enumerate(zip(P[:-1],P[1:]))];o=P[-1]
    for i in range(8):a=i*PI/4+.2;d=V(C(a),0,S(a));blade(b,(leaf,'Leaf2')[i%2] if 0 else leaf,[o,o+(d*.08+V(0,.045,0))*s,o+(d*.17+V(0,.030,0))*s,o+(d*.235+V(0,-.035,0))*s],.040*s,(0,1,0),.2,.8)
    if nut:[egg(b,nut,o+V(C(a)*.03,-.02,S(a)*.03)*s,(.018*s,0,0),(0,.020*s,0),(0,0,.018*s),8,6) for a in(0,2.1,4.2)]
def pfence(sl,cap=None,h=.085):return lambda b,P:fence(b,P,h,sl)
def rail2(post_,bar_,top=None,h=.08):   # posts with two bars
    def f(b,P):P=smooth([V(*p) for p in P],8);[(cyl(b,post_,p-V(0,.01,0),p+V(0,h,0),.011,7),top and egg(b,top,p+V(0,h+.006,0),(0,.013,0),(.013,0,0),(0,0,.013),7,5)) for p in P];[cyl(b,bar_,p+V(0,h*q,0),r+V(0,h*q,0),.006,5) for p,r in zip(P[:-1],P[1:]) for q in(.42,.82)]
    return f
rnd=lambda *K:(lambda k:k in K)
DR=lambda k:(.115,.19) if k=='port' else (.150,.240)
ST={}
# ================= Greek and Roman
def greek():
    import build_greek as B;N=dict(B.N)
    def house(b,x,z,w,h,k,dr):
        rd=k in('bakery','garden','flat')
        if rd:
            turn(b,'Wall',(x,0,z),[(-.02,w*1.04),(.03,w*1.03),(.04,w*.98),(h,w*.96)],.0086,0,.26);lathe(b,('Marble2',),(x,0,z),[(-.01,w*1.08),(.04,w*1.08),(.04,w*.9)],28);lathe(b,('Marble',),(x,h-.02,z),[(0,w*1.0),(0,w*1.09),(.03,w*1.12),(.03,w*.8)],28);[column(b,'Marble',x+S(a)*w*1.08,.03,h-.02,z+C(a)*w*1.08,.020,'Marble') for a in(-1.45,-.62,.62,1.45,2.3,-2.3,3.14)];f=z+w*1.0;[S_.win(b,(x+S(a)*w*.98,h*.58,z+C(a)*w*.98),(S(a),0,C(a)),.036) for a in(-1.05,1.05)]
            if dr:door(b,(x,.006,f),.145,.225)
            if k=='flat':lathe(b,('Marble',),(x,h,z),[(0,w*1.12),(.02,w*1.36),(.04,w*1.36),(.04,0)],30);lathe(b,('Trim',),(x,h+.012,z),[(0,w*1.365),(.012,w*1.37)],30);return f,h+.04
            cone_(b,x,h+.012,z,w*1.26,.15);return f,h+.165
        d=w*.84;block(b,(x,h/2,z),(w,h/2,d),'Wall',10);block(b,(x,.022,z),(w+.014,.022,d+.014),'Marble2',10);rh=.10 if k=='port' else .145;B.gable(b,(x,h,z),w+.042,d+.032,rh);B.beam(b,(x,h-.018,z+d+.004),w+.01,.014,.016) if k!='port' else None;f=z+d
        if k!='decor':[S_.win(b,(x+s*w*(.64 if k!='port' else 9),h*.58,f+.004),(0,0,1),.034) for s in(-1,1)] if k!='port' else None
        if dr:door(b,(x,.005,f+.004),*DR(k))
        if k in('fish','butcher'):[column(b,'Marble',x+s*w*.92,.0,h-.01,f+.045,.019,'Marble') for s in(-1,1)]
        return f,h+rh+.015
    def upper(b,x,z,y,w,h,k):
        if k=='bakery':turn(b,'Wall',(x,y,z),[(-.06,w),(h,w*.94)],.0078,0,.3);wins_(b,x,z,w*.97,y+h*.55,(-.8,0,.8),.026);cone_(b,x,y+h,z,w*1.35,.10);return y+h+.11
        block(b,(x,y+h/2-.03,z),(w,h/2+.03,w*.8),'Wall',10);[pane(b,(x+q*w*.5,y+h*.55,z+w*.8+.004),(0,0,1),.027) for q in(-1,1)];B.gable(b,(x,y+h,z),w+.035,w*.8+.028,.085);return y+h+.10
    def wing(b,x,z,w,h,k):block(b,(x,h/2,z),(w,h/2,w*.9),'Wall',10);B.gable(b,(x,h,z),w+.035,w*.9+.028,.10);door(b,(x,.004,z+w*.9+.004),.09,.16,sill=False);return h+.115
    def ground(b,k,l):B.amph(b,(.58,0,-.24) if k in('butcher','decor') and l<2 else (-.52,0,-.30),1.0);k in('garden','bakery') and P_tree('Olive',None,.12,.055)(b,(-.42,0,-.40),1.6);l>1 and k!='garden' and B.amph(b,(-.42,0,-.40),.75,'Clay2','Clay')
    def fishw(b,i):   # a fountain with three bowls and a leaping fish
        x,z=i['x'],i['z'];y=0
        for r,h,yy in((.150,.055,0),(.100,.0,.21),(.062,0,.37)):lathe(b,('Marble',),(x,yy,z),[(-.02 if yy==0 else -.03,r*1.0 if yy==0 else .02),(h,r*1.02),(h+.02,r*1.12),(h+.035,r*1.12),(h+.035,r*.9)],26);cyl(b,'Water',(x,yy+h+.012,z),(x,yy+h+.026,z),r*.98,24)
        cyl(b,'Marble2',(x,.05,z),(x,.40,z),.024,12);[(lambda P:[cyl(b,'Water',p,q,.0065,5) for p,q in zip(P[:-1],P[1:])])([V(x+C(a)*(r0+.045*t),y0-.17*t*t+.03*S(t*PI),z+S(a)*(r0+.045*t)) for t in np.linspace(0,1,6)]) for a in np.arange(8)*PI/4 for r0,y0 in((.108,.245),(.066,.40))];fish(b,(x+.01,.535,z),(.35,1,.35),.115,'Gold','White');[fish(b,(x+C(a)*.105,.095,z+S(a)*.105),(-S(a),.3,C(a)),.042,('Fish','Fish2')[j%2]) for j,a in enumerate((.6,1.9,3.2,4.6))]
    def mill(b,i):   # a round white windmill with a tiled hat
        x,z=i['x'],i['z'];y=i['top']-.10;turn(b,'Wall',(x,y,z),[(-.06,.150),(.10,.125),(.30,.105),(.31,.112)],.0082,0,.3);wins_(b,x,z,.122,y+.11,(-1.1,1.1),.026);cone_(b,x,y+.31,z,.150,.13);sails(b,(x,y+.265,z+.150),.225,'Cloth2','Trim',8)
    S_=Style('greek',N,('#3f86b8','#a8423a','#d99a45','#2f6fb0','#7a9a4c','#d9869c'),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=fishw,bakery=mill,decor=lambda b,i:B.owl(b,(-.30,0,.50),.42)),uy=lambda t,k:t-.10,isround=rnd('bakery','garden','port_'),fence=rail2('Marble','Marble2','Gold'),post=lambda b,x,z,h:(cyl(b,'Marble',(x,-.01,z),(x,h,z),.015,10,.013),egg(b,'Gold',(x,h+.006,z),(0,.015,0),(.015,0,0),(0,0,.015),8,5)),lampp=lambda b,x,z:B.brazier(b,x,z,.22),roofd=lambda b,w,d,y,k:shed(b,w,d,y),rib='Marble',crown=4,bloom=('White','CapD','Violet','Gold'),
        seeds=(P_tree('Laurel',None,.02,.034),P_vine('Leaf','Fruit'),P_tree('Leaf','Red'),lambda b,c,k=1:(P_fern('Leaf',None,8,.062,.022,.5)(b,c,k),[egg(b,('White','Violet')[i%2],V(*c)+V(0,.040+.013*i,0)*k,(0,.010*k,0),((.016-.0025*i)*k,0,0),(0,0,(.016-.0025*i)*k),8,5) for i in range(5)]),P_tree('Leaf2','Gold')));return S_
def wins_(b,x,z,r,y,A,s=.03):[pane(b,(x+S(a)*r,y,z+C(a)*r),(S(a),0,C(a)),s) for a in A]
# ================= Chinese temple
def china():
    import build_china as B;N=dict(B.N)
    def cb(b,x,y,z,w,d,h,front=True,sides=True,n=3):   # white walls, red pillars and beams
        block(b,(x,y+h/2,z),(w*.92,h/2,d*.92),'Wall',10);[B.pil(b,x+a*w,y,h,z+c*d,.016) for a in(-1,1) for c in(-1,1)];block(b,(x,y+h-.018,z),(w+.018,.018,d+.018),'Red',12)
        if front:[B.lattice(b,(x+q*w*.62,y+h*.50,z+d*.92),w*.20,h*.26,(0,0,1)) for q in((-1,1) if front!=2 else (-1,0,1))]
        if sides:[B.lattice(b,(x+q*w*.92,y+h*.50,z),d*.40,h*.27,(q,0,0)) for q in(-1,1)]
    def house(b,x,z,w,h,k,dr):
        o=.055 if k=='port' else .115;d=w*(.80 if k!='bakery' else .95);y=0 if k=='port' else .030;k!='port' and block(b,(x,.015,z+.01),(w+.09,.015,d+.09),'Stone',14);cb(b,x,y,z,w,d,h,k not in('port','decor'),k!='port');f=z+d*.92;rh=.09 if k=='port' else .155
        if dr:B.gates(b,(x,y,f+.004),.050 if k=='port' else .078,.150 if k=='port' else .185)
        if k=='flat':block(b,(x,h+.036,z),(w+.10,.018,d+.12),'Red',14);block(b,(x,h+.058,z),(w+.12,.008,d+.14),'Gold',14);return f,h+.064
        if k in('butcher',):B.eaves(b,(x,y+h-.004,z),w+o+.03,d+o+.03,.10,.055);block(b,(x,y+h+.095,z),(w*.70,.035,d*.66),'Wall',10);B.eaves(b,(x,y+h+.125,z),w*.70+.08,d*.66+.08,.10,.045);return f,y+h+.225
        B.eaves(b,(x,y+h-.004,z),w+o,d+o,rh,.030 if k=='port' else .055);k not in('fish','port') and B.finial(b,(x,y+h+rh-.012,z),.7);return f,y+h+rh
    def upper(b,x,z,y,w,h,k):cb(b,x,y,z,w,w*.8,h,2);B.eaves(b,(x,y+h-.004,z),w+.095,w*.8+.095,.105,.045);k!='decor' and B.finial(b,(x,y+h+.09,z),.6);return y+h+.10
    def wing(b,x,z,w,h,k):cb(b,x,0,z,w,w*.85,h,False);B.gates(b,(x,0,z+w*.85*.92+.004),.050,.15);B.eaves(b,(x,h-.004,z),w+.075,w*.85+.075,.11,.040);return h+.10
    def bam(b,x,z,n=5):[cyl(b,('Bamboo','Bamboo2')[i%2],(x+.022*S(i*2.4),0,z+.03*C(i*2.4)),(x+.045*S(i*2.4),.36+.06*(i%3),z+.05*C(i*2.4)),.0095,7) for i in range(n)];[MS.leafs(b,(x+.045*S(i*2.4),.27+.05*(i%3),z+.05*C(i*2.4)),4,.07,.011,.35,'Leaf',i) for i in range(n)]
    def ground(b,k,l):
        if k in('fish','bakery','garden'):bam(b,-.50,-.32)
        else:B.vase(b,(.55,0,-.02) if k=='butcher' and l<2 else (-.55 if l<2 else .60,0,-.22 if l<2 else .02),1.1)
        l>1 and paper(b,(.12 if k!='decor' else .25,.40,.04),.7) if 0 else None
    def koiw(b,i):   # a carp that leaps out of a round pond
        x,z=i['x'],i['z'];lathe(b,('Stone2',),(x,0,z),[(-.02,.165),(.05,.160),(.06,.172),(.08,.172),(.08,.14)],26);cyl(b,'Water',(x,.045,z),(x,.068,z),.148,24)
        for a in np.arange(5)*1.257:P=smooth([V(x+C(a)*.12,.07,z+S(a)*.12),V(x+C(a)*.15,.14,z+S(a)*.15),V(x+C(a+.3)*.12,.18,z+S(a+.3)*.12),V(x+C(a+.4)*.095,.15,z+S(a+.4)*.095)],8);rod(b,'Water',P,list(np.linspace(.030,.010,8)),.0070);egg(b,'White',P[-1],(.016,0,0),(0,.016,0),(0,0,.016),8,5)
        B.koi(b,(x,.08,z-.03),.95);[fish(b,(x+C(a)*.10,.082,z+S(a)*.10),(-S(a),.1,C(a)),.040,('Fish2','White')[j%2]) for j,a in enumerate((.9,2.4,4.0))]
    def steamer(b,i):   # a tower of bamboo steamers on the roof, with hot buns
        x,z=i['x'],i['z'];y=i['top']-.11;block(b,(x,y+.03,z),(.15,.05,.15),'Red',12);y+=.075
        for j in range(4):r=.135-.004*j;lathe(b,('Bamboo',),(x,y,z),[(0,r),(.060,r),(.060,r*.86)],28);[ring(b,'Bamboo2',(x,y+q,z),r*1.01,.0062,k=24) for q in(.008,.053)];y+=.064
        cyl(b,'Cloth2',(x,y-.012,z),(x,y-.004,z),.118,22);[bun(b,(x+C(a)*q,y-.006,z+S(a)*q),.034,'White') for a,q in((0,.062),(1.26,.062),(2.51,.062),(3.77,.062),(5.03,.062))];bun(b,(x,y+.024,z),.036,'White');puffs(b,'Steam',[(x,y+.115,z,.034),(x-.035,y+.18,z,.046),(x+.02,y+.255,z,.056)],.02,.0082);[paper(b,(x+s*.20,y-.20,z+.16),.7) for s in(-1,1)]
    def gate(b,i):   # a red gate with lanterns
        for s in(-1,1):cyl(b,'Red',(s*.17+.10,0,.62),(s*.17+.10,.36,.62),.016,10);paper(b,(s*.10+.10,.26,.62),.62)
        rod(b,'Red',[V(-.13,.355,.62),V(.10,.342,.62),V(.33,.355,.62)],.014,.0060);rod(b,'Red',[V(-.10,.30,.62),V(.30,.30,.62)],.010,.0056)
    return Style('china',N,('#2f74ab','#8a2230','#e0962f','#35509a','#4f9a48','#8450a8'),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=koiw,bakery=steamer,butcher=gate,decor=lambda b,i:[paper(b,(i['x']+s*.29,.30,i['f']+.10),.75) for s in(-1,1)]),uy=lambda t,k:t-.075 if k!='butcher' else t-.06,isround=rnd(),fence=rail2('Red','Red','Gold'),post=lambda b,x,z,h:(cyl(b,'Red',(x,-.01,z),(x,h,z),.013,9),egg(b,'Gold',(x,h+.006,z),(0,.014,0),(.014,0,0),(0,0,.014),8,5)),lampp=lambda b,x,z:(cyl(b,'Red',(x,0,z),(x,.26,z),.010,8),cyl(b,'Red',(x,.25,z),(x,.25,z+.06),.007,6),paper(b,(x,.195,z+.055),.62)),roofd=lambda b,w,d,y,k:B.eaves(b,(0,y-.045,0),w*.53,d*.60,.075,.022),pz=.17,rib='Red',crown=0,bloom=('Pink','Violet','White','Lamp'),
        seeds=(lambda b,c,k=1:(lathe(b,('Porc',),c,[(0,.022*k),(.012*k,.034*k),(.022*k,.036*k),(.022*k,.03*k)],14),cyl(b,'Water',V(*c)+V(0,.012*k,0),V(*c)+V(0,.018*k,0),.031*k,14),[egg(b,('Pink','Pink2')[j],V(*c)+V(C(a)*r,.030+.010*j,S(a)*r)*k,V(C(a)*.7,.8+.5*j,S(a)*.7)*.015*k,V(-S(a),0,C(a))*.009*k,V(-C(a)*.8,.7,-S(a)*.8)*.003*k,7,5) for j,(r,n) in enumerate(((.018,8),(.009,5))) for a in np.arange(n)*2*PI/n],egg(b,'Gold',V(*c)+V(0,.032,0)*k,(0,.007*k,0),(.007*k,0,0),(0,0,.007*k),7,5)),P_tree('Pink','White',.06,.030),P_flower('Gold',.07,.026,'Edge',3),P_vine('Violet','Violet','Bark'),P_orb('Lamp','Glow',4)))
# ================= Jungle
def jungle():
    import build_jungle as B;N=dict(B.N)
    def hut(b,x,z,r,h,y,rh,k,dr=True,win=(-.95,.95),lay=2):
        turn(b,'Bamboo',(x,y,z),[(-.02 if y else 0,r),(h,r*.96)],.0080,.004,.28,18);[turn(b,'Bamboo2',(x,y+q,z),[(0,r+.008),(.016,r+.008)],.0062) for q in(.02,h*.55)];B.thatchr(b,(x,y+h-.05,z),r*1.55,r*1.55,rh,lay);dr and door(b,(x,y+.004,z+r),*DR(k));[pane(b,(x+S(a)*r,y+h*.56,z+C(a)*r),(S(a),0,C(a)),.034) for a in win];return y+h-.05+rh
    def house(b,x,z,w,h,k,dr):
        f=z+w*1.0
        if k=='flat':t=hut_flat(b,x,z,w,h);door(b,(x,.004,f),.135,.215);return f,t
        return f,hut(b,x,z,w,h+.02,0,.15 if k=='port' else .22,k,dr,() if k in('port','decor') else (-.95,.95),3 if k in('butcher','decor') else 2)
    def hut_flat(b,x,z,r,h):turn(b,'Bamboo',(x,0,z),[(0,r),(h,r*.96)],.0080,.004,.28,18);[turn(b,'Bamboo2',(x,q,z),[(0,r+.008),(.016,r+.008)],.0062) for q in(.02,h*.55)];B.thatchr(b,(x,h-.09,z),r*1.62,r*1.62,.10,1);cyl(b,'Bamboo2',(x,h-.03,z),(x,h+.022,z),r*1.32,28);[pane(b,(x+S(a)*r,h*.56,z+C(a)*r),(S(a),0,C(a)),.034) for a in(-.95,.95)];return h+.02
    def ground(b,k,l):[B.leafs(b,(q,0,w),1.0) for q,w in((-.44,-.34),(.56,-.30) if l<2 or k in('fish',) else (-.62,-.22))]
    def totem(b,i):   # a carved pole of three big fish with a flame on top
        x,z=i['x'],i['z'];lathe(b,('Stone2',),(x,0,z),[(-.02,.14),(.05,.13),(.05,0)],16)
        for j,(sl,s2) in enumerate((('CapF','Fish2'),('Fish2','Pine'),('Pine','CapF'))):
            y=.13+.175*j;egg(b,sl,(x,y,z),(.098,0,0),(0,.096,0),(0,0,.092),16,10);egg(b,'Dark',(x,y-.028,z+.078),(.050,0,0),(0,.020,0),(0,0,.018),12,6);[slab(b,'White',(x+q-.008,y-.022,z+.086),(x+q+.008,y-.008,z+.098)) for q in(-.030,-.010,.010,.030)];[(egg(b,'White',(x+g*.042,y+.032,z+.076),(.024,0,0),(0,.024,0),(0,0,.014),10,6),egg(b,'Dark',(x+g*.042,y+.032,z+.089),(.011,0,0),(0,.011,0),(0,0,.007),8,5),egg(b,s2,(x+g*.125,y+.005,z+.01),V(.055*g,.030,-.01),V(-.02*g,.036,0),(0,0,.010),9,6)) for g in(-1,1)];ring(b,'Rope',(x,y+.088,z),.070,.012)
        egg(b,'Pine',(x,.60,z-.01),(.010,0,0),(0,.075,0),(0,0,.055),9,6);B.torch(b,x-.17,z+.10,.22);B.torch(b,x+.15,z-.14,.24)
    def mill(b,i):   # a bamboo mill whose sails are giant leaves
        from plants import blade
        x,z=i['x'],i['z'];y=i['top']-.08;t=hut(b,x,z,.105,.26,y,.15,'x',False,(-1.1,1.1));o=V(x,y+.18,z+.155);cyl(b,'Wood',o-V(0,0,.07),o+V(0,0,.02),.016,8);egg(b,'Pine',o+V(0,0,.028),(0,0,.018),(.026,0,0),(0,.026,0),12,6)
        for j in range(6):a=.3+j*PI/3;d=V(C(a),S(a),0);blade(b,('Leaf','Leaf2')[j%2],[o+V(0,0,.012),o+d*.09+V(0,0,.022),o+d*.18+V(0,0,.014),o+d*.265],.052,(0,0,1),.15,.8)
    def masks(b,i):[B.idol(b,(i['x']+s*.36,.13,.44 if s>0 else .10),.75) for s in(1,)];B.torch(b,.30,.40,.24)
    return Style('jungle',N,('#3f9fb0','#b04a38','#d9b45c','#c8862f','#6aa83a','#cf5f92'),re=('Straw','Straw2'),house=house,upper=lambda b,x,z,y,w,h,k:hut(b,x,z,w*.95,h,y,.15,k,False,(-.7,0,.7)),wing=lambda b,x,z,w,h,k:(hut(b,x,z,w*.98,h,0,.16,'port',True,()),h+.09)[1],ground=ground,wonder=dict(fish=totem,bakery=mill,butcher=masks,decor=lambda b,i:B.idol(b,(-.28,.13,.52),.7)),uy=lambda t,k:t-.05,isround=lambda k:True,round=True,fence=rail2('Bamboo','Rope','Red'),post=lambda b,x,z,h:cyl(b,'Bamboo',(x,-.01,z),(x,h,z),.013,9),lampp=lambda b,x,z:B.torch(b,x,z,.22),roofd=lambda b,w,d,y,k:B.thatchr(b,(0,y-.055,0),w*.58,d*.74,.13,2),rib='Bamboo2',crown=1,bloom=('Petal','Pine','White','Violet'),
        seeds=(P_flower('Petal',.085,.022,'Pine',3),lambda b,c,k=1:(MS.leafs(b,c,3,.03*k,.010*k,.4),cyl(b,'Leaf',c,V(*c)+V(0,.045,0)*k,.006*k,6),[(egg(b,'Leaf2',V(*c)+V(g*.014,.062,0)*k,V(g*.012,.020,0)*k,V(0,0,.026)*k,V(.005,-.003*g,0)*k,10,6),egg(b,'Red',V(*c)+V(g*.010,.062,0)*k,V(g*.010,.018,0)*k,V(0,0,.022)*k,V(.003,0,0)*k,9,5),[cyl(b,'White',V(*c)+V(g*.024,.080,q)*k,V(*c)+V(g*.012,.090,q)*k,.002*k,4) for q in(-.016,0,.016)]) for g in(-1,1)]),P_fern('Leaf2','Pine',6,.095,.022,1.1),P_tree('Leaf','Fruit',.07,.028),lambda b,c,k=1:[(lathe(b,(('Leaf2','Red')[i%2],),V(*c)+V(C(a)*.018,0,S(a)*.018)*k,[(0,.004*k),(.02*k,.012*k),(.055*k,.011*k),(.062*k,.016*k),(.060*k,.010*k)],10),egg(b,'Leaf',V(*c)+V(C(a)*.018,.074,S(a)*.018)*k,(.012*k,0,.004*k),(0,.003*k,0),(-.003*k,0,.012*k),8,4)) for i,a in enumerate((.3,2.4,4.5))]))
# ================= Desert
def desert():
    import build_desert as B;N=dict(B.N);N['Cactus']='#5f9a56';N['Pink']='#f27a9a'
    def house(b,x,z,w,h,k,dr):
        if k in('bakery','garden','flat'):
            turn(b,'Wall',(x,0,z),[(-.02,w*1.10),(.05,w*1.02),(h*.9,w*.95),(h*.92,w*1.02),(h+.02,w*1.02)],.0090,0,.26);lathe(b,('Trim',),(x,h*.80,z),[(0,w*.975),(.018,w*.972)],28);f=z+w*.99;[B.arch(b,(x+S(a)*w*.97,h*.52,z+C(a)*w*.97),.036,(S(a),0,C(a))) for a in(-.95,.95)];dr and door(b,(x,.004,f+.006),.140,.225)
            if k=='flat':lathe(b,('Wall2',),(x,h,z),[(0,w*1.05),(.02,w*1.32),(.04,w*1.32),(.04,0)],30);return f,h+.04
            B.dome(b,(x,h+.015,z),w*.92,w*.95);return f,h+.02+w*.95
        d=w*.84;B.box2(b,x,z,w,d,h,0,k!='port');f=z+d;dr and door(b,(x,0,f+.006),*DR(k));k not in('port','decor') and [B.arch(b,(x+s*w*.66,h*.55,f),.034) for s in(-1,1)];r=w*(.62 if k!='port' else .8);B.dome(b,(x,h-.005,z),r,r*1.15);return f,h+r*1.15
    def upper(b,x,z,y,w,h,k):turn(b,'Wall',(x,y,z),[(-.08,w*1.0),(h*.85,w*.97),(h*.87,w*1.07),(h,w*1.07)],.0086,0,.28);[B.arch(b,(x+S(a)*w*.98,y+h*.42,z+C(a)*w*.98),.026,(S(a),0,C(a))) for a in(-.8,0,.8)];B.dome(b,(x,y+h,z),w*.92,w*.95);return y+h+w*.95
    def wing(b,x,z,w,h,k):B.box2(b,x,z,w,w*.9,h);door(b,(x,0,z+w*.9+.006),.09,.16,sill=False);return h+.03
    def ground(b,k,l):B.pot(b,(-.52,.05,-.26),1.2,'Clay','Rug3');(k in('garden','decor','bakery') or l<2) and P_cactus('Cactus','Pink')(b,(.60 if k!='garden' or l<2 else -.62,0,-.28 if k!='decor' or l<2 else .06),3.2);k=='butcher' and B.rugb(b,(.06,.006,.46),.075,.09,(0,1,0))
    def oasis(b,i):   # a pool with palm trees and jumping fish
        x,z=i['x'],i['z'];lathe(b,('Stone2',),(x,0,z),[(-.02,.175),(.03,.170),(.045,.180),(.055,.170),(.055,.14)],24);cyl(b,'Water',(x,.030,z),(x,.046,z),.155,24);palm(b,(x-.13,0,z-.13),.50,1.1,'Leaf','Clay');palm(b,(x+.10,0,z-.16),.36,.85,'Leaf','Clay');fish(b,(x+.01,.15,z+.02),(.6,.8,.3),.085,'Fish2');fish(b,(x-.07,.075,z+.07),(1,.35,.2),.050,'Fish');fish(b,(x+.09,.070,z-.02),(-.4,.5,.6),.045,'Fish3');[MS.leafs(b,(x+C(a)*.17,.02,z+S(a)*.17),4,.08,.008,2.2,'Leaf',a) for a in(1.9,2.6,.4)]
    def mill(b,i):   # a tower with six cloth sails
        x,z=i['x'],i['z'];y=i['top']-.13;t=upper(b,x,z,y,.115,.30,'x');sails(b,(x,y+.235,z+.150),.25,'Rug','Cloth2',6)
    return Style('desert',N,('#2f86b8','#b0402c','#e0a13c','#2a4fa0','#4f9a5a','#a0529c'),re=('Dome',),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=oasis,bakery=mill,butcher=lambda b,i:B.camel(b,(.30,0,.50),1.0,-1.0),decor=lambda b,i:(B.rugb(b,(-.30,.006,.53),.07,.10,(0,1,0)),[B.minaret(b,i['x']+s*(i['w']+.045),i['z']-.08,.036,.50) for s in(-1,)])),uy=lambda t,k:t-.11,isround=rnd('bakery','garden'),fence=rail2('Wood','Rope','Gold'),post=lambda b,x,z,h:(cyl(b,'Wood',(x,-.01,z),(x,h,z),.012,8),egg(b,'Gold',(x,h+.006,z),(0,.014,0),(.014,0,0),(0,0,.014),8,5)),lampp=lambda b,x,z:(cyl(b,'Gold',(x,0,z),(x,.24,z),.009,8),lathe(b,('Gold',),(x,0,z),[(0,.035),(.015,.03),(.02,.01)],12),egg(b,'Glow',(x,.265,z),(0,.030,0),(.026,0,0),(0,0,.026),12,7),lathe(b,('Gold',),(x,.285,z),[(0,.022),(.03,.003)],10)),cl=(.19,-.08,.10),rib='Gold',crown=4,bloom=('Pink','White','Orange','Gold'),
        seeds=(P_fern('Cactus',None,9,.062,.014,.7),lambda b,c,k=1:(egg(b,'Clay',V(*c)+V(0,.020,0)*k,(0,.026*k,0),(.020*k,0,0),(0,0,.020*k),10,7),[(cyl(b,'Clay',V(*c)+V(0,.035,0)*k,V(*c)+V(C(a)*.025,.065,S(a)*.025)*k,.005*k,5),egg(b,'Pink',V(*c)+V(C(a)*.026,.072,S(a)*.026)*k,(.013*k,0,0),(0,.007*k,0),(0,0,.013*k),8,5)) for a in(0,1.57,3.14,4.71)]),lambda b,c,k=1:[(egg(b,'Cactus',V(*c)+V(x,y,0)*k,(.019*k,0,0),(0,.025*k,0),(0,0,.007*k),10,6),egg(b,'Red',V(*c)+V(x,y+.027,0)*k,(.006*k,0,0),(0,.009*k,0),(0,0,.006*k),6,5)) for x,y in((0,.022),(-.020,.058),(.022,.056))],lambda b,c,k=1:(cyl(b,'Bark',c,V(*c)+V(0,.055,0)*k,.010*k,7,.006*k),[cyl(b,'Bark',V(*c)+V(0,.05,0)*k,V(*c)+V(C(a)*.028,.078,S(a)*.028)*k,.004*k,5) for a in np.arange(6)*1.047],egg(b,'Leaf',V(*c)+V(0,.084,0)*k,(.044*k,0,0),(0,.010*k,0),(0,0,.044*k),14,5)),P_cactus('Cactus','White',1,.10,.016)))
# ================= Viking
def viking():
    import build_viking as B;N=dict(B.N)
    def house(b,x,z,w,h,k,dr):
        d=w*.92;h2=h*.80;n=max(4,int(w*2/.055))
        if k=='flat':
            slab(b,'Stone2',(x-w-.012,-.01,z-d-.012),(x+w+.012,.035,z+d+.012));m=max(4,int(d*2/.06));[cyl(b,('Wall','Plank')[i%3==1],(x-w+w*2*(i+.5)/n,.01,z+s*d),(x-w+w*2*(i+.5)/n,h,z+s*d),w/n*1.02,8) for s in(-1,1) for i in range(n)];[cyl(b,('Wall','Plank')[i%3==1],(x+s*w,.01,z-d+d*2*(i+.5)/m),(x+s*w,h,z-d+d*2*(i+.5)/m),d/m*1.02,8) for s in(-1,1) for i in range(m)];lathe(b,('Roof',),(x,h-.01,z),[(0,w*1.35),(.035,w*1.42),(.055,w*1.36),(.055,0)],26);f=z+d+w/n+.004;dr and door(b,(x,0,f),.140,.220);[pane(b,(x+s*w*.64,h*.62,f-.004),(0,0,1),.026) for s in(-1,1)];return f,h+.045
        rh=.13 if k=='port' else .20;B.lhouse(b,x,z,w,d,h2,rh,.03 if k=='port' else .055,'Roof','Roof2',k in('fish','butcher','decor'),.55 if k!='port' else .42,dr,over=.03 if k=='port' else .05) if k!='decor' else B.lhouse(b,x,z,w,d,h2,rh,.055,'Roof','Roof2',True,.55,False);f=z+d+w/n+.004
        k in('fish','bakery','garden') and [pane(b,(x+s*w*.66,h2*.62,f-.004),(0,0,1),.024) for s in(-1,1)]
        k=='butcher' and [B.shield(b,(x+s*w*.68,h2*.62,f+.010),(0,0,1),.040,('Red','Blue')[s>0]) for s in(-1,1)];return f,h2+rh+.01
    def upper(b,x,z,y,w,h,k):q=Bag();B.lhouse(q,0,0,w*.95,w*.92,h,.12,.035,'Roof','Roof2',1 if k!='decor' else False,.42,False,'Wall',y,.035);pane(q,(0,y+h*.62,w*.92+w*.95/4+.006),(0,0,1),.028);move(b,q,(x,0,z));return y+h+.125
    def wing(b,x,z,w,h,k):B.lhouse(b,x,z,w,w*.95,h*.75,.13,.03,'Roof','Roof2',False,.42,True,over=.035);return h*.75+.13
    def snow(b,c,r):egg(b,'Snow',c,(r,0,0),(0,r*.32,0),(0,0,r*.8),14,7)
    def ground(b,k,l):[snow(b,c,r) for c,r in(((-.52,0,-.36),.11),((.58,0,-.38),.09))];k in('butcher','bakery') and logs(b,(-.60 if k=='bakery' else .56,0,-.12),2,.07,.026,(0,0,1));k in('fish','decor') and B.rstone(b,(-.42 if l<2 else -.60,0,-.40),.045,.24,3,2,.8)
    def whale(b,i):   # whale bones with fish hung up to dry
        x,z=i['x'],i['z']
        for j in range(4):
            zz=z-.20+.125*j;s=[.85,1,1,.88][j]
            for g in(-1,1):P=smooth([V(x+g*.135*s,-.02,zz),V(x+g*.170*s,.17*s,zz),V(x+g*.135*s,.36*s,zz),V(x+g*.03,.45*s,zz)],10);rod(b,'Bone',P,list(np.linspace(.021,.010,10)),.0066)
        P=[V(x,.385,z-.24),V(x,.455,z-.08),V(x,.455,z+.08),V(x,.39,z+.22)];rod(b,'Bone',smooth(P,10),.020,.0068);[egg(b,'Bone',p,(.034,0,0),(0,.016,0),(0,0,.018),9,6) for p in smooth(P,7)];hangfish(b,(x,.40,z-.16),(x,.40,z+.16),4,.058,('Fish','Fish2','Fish3'),.0);[egg(b,'Ice',(x+C(a)*.08,.01,z+S(a)*.12),(.045,0,0),(0,.030,0),(0,0,.040),7,5) for a in(.4,2.0,3.6,5.1)];B.fires(b,(x+.0,0,z+.0) if 0 else (x-.15,0,z+.32),.85)
    def mill(b,i):   # a mill of logs with shields on its walls
        x,z=i['x'],i['z'];y=i['top']-.13;t=upper(b,x,z,y,.115,.22,'bakery');sails(b,(x,y+.215,z+.205),.25,'Cloth','Cloth2',4,.6,.12)
    return Style('viking',N,('#4f86a6','#8f3328','#c9923c','#44608f','#6f9a4a','#96588c'),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=whale,bakery=mill,butcher=lambda b,i:[B.fires(b,(q,0,.42),.9) for q in(.24,)],decor=lambda b,i:B.shield(b,(-.30,.06,.52),(.1,.7,1),.070,'Blue')),uy=lambda t,k:t-.145,isround=rnd(),fence=pfence('Plank',None,.095),post=lambda b,x,z,h:(cyl(b,'Wood',(x,-.01,z),(x,h,z),.014,8),cyl(b,'Cut',(x,h,z),(x,h+.022,z),.014,8,.002)),lampp=lambda b,x,z:B.fires(b,(x,0,z),.95),roofd=lambda b,w,d,y,k:(panel(b,'Roof',(-w/2,y+.050,-d/2-.015),(-w/2,y-.050,d/2+.03),V(w,0,0),.018),[panel(b,'Roof2',(-w/2+w*(i+.5*(j%2))/7,y+.062-.030*j,-d/2+.0+(d+.045)/3.2*j),(-w/2+w*(i+.5*(j%2))/7,y+.040-.030*j,-d/2+.055+(d+.045)/3.2*j),V(w/15,0,0),.010) for j in range(3) for i in range(7)]),rib='Wood',crown=4,bloom=('Ice','White','Red','Violet'),
        seeds=(P_flower('Ice',.075,.024,'White',2),P_bell('White',3,.075),P_tree('Leaf','Red',.065,.028),lambda b,c,k=1:(P_tree('Leaf',None,.05,.036)(b,c,k),[cyl(b,'Ice',V(*c)+V(q,.02,.008)*k,V(*c)+V(q+.003,.042,.008)*k,.0025*k,4) for q in(-.004,.003)]),lambda b,c,k=1:(P_fern('Leaf',None,6,.045,.009,.5)(b,c,k),cyl(b,'Leaf',c,V(*c)+V(0,.075,0)*k,.004*k,5),egg(b,'Leaf',V(*c)+V(0,.078,0)*k,(0,.011*k,0),(.012*k,0,0),(0,0,.012*k),8,5),[cyl(b,'Violet',V(*c)+V(0,.082,0)*k,V(*c)+V(C(a)*.016*q,.104,S(a)*.016*q)*k,.0028*k,4) for q in(.4,1) for a in np.arange(7)*.9])))
# ================= Pirate cove
def pirate():
    import build_pirate as B;N=dict(B.N);N['Purple']='#8a5ab0'
    def house(b,x,z,w,h,k,dr):
        d=w*.84;f=z+d+.016
        if k in('bakery','garden','flat'):   # a giant barrel to live in
            turn(b,'Plank',(x,0,z),[(-.01,w*.92),(h*.5,w*1.08),(h,w*.94)],.0088,0,.28);[turn(b,'Iron',(x,h*q,z),[(0,w*r),(.020,w*r)],.0066) for q,r in((.10,1.0),(.36,1.095),(.70,1.085),(.90,1.0))];[cyl(b,'Trim',(x+C(a)*w*1.0,.0,z+S(a)*w*1.0),(x+C(a)*w*1.085,h*.5,z+S(a)*w*1.085),.004,4) for a in np.arange(20)*PI/10];f=z+w*1.045;dr and door(b,(x,.004,f),.140,.220);[pane(b,(x+S(a)*w*1.09,h*.53,z+C(a)*w*1.09),(S(a),0,C(a)),.034) for a in(-.95,.95)]
            if k=='flat':lathe(b,('Hull',),(x,h,z),[(-.01,w*.94),(.01,w*1.30),(.035,w*1.32),(.035,0)],28);return f,h+.03
        else:
            B.shack(b,x,z,w,d,h,0,3 if k=='fish' else 7);dr and door(b,(x,0,f),*DR(k));k not in('port','decor') and [pane(b,(x+s*w*.68,h*.58,f-.006),(0,0,1),.030) for s in(-1,1)]
        rh=.10 if k=='port' else .17;B.broof(b,(x,h+.01,z),(w*.84+.03) if k=='port' else d+.075,w+(.06 if k=='port' else .165),rh,'Hull');return f,h+rh+.01
    def upper(b,x,z,y,w,h,k):B.shack(b,x,z,w*.92,w*.74,h+.02,y-.02,5);[pane(b,(x+q*w*.5,y+h*.55,z+w*.74+.014),(0,0,1),.026) for q in((-1,1) if w>.12 else (0,))];B.broof(b,(x,y+h+.005,z),w*.74+.05,w+.08,.11,'Hull');return y+h+.115
    def wing(b,x,z,w,h,k):B.shack(b,x,z,w*.95,w*.85,h,0,9);door(b,(x,0,z+w*.85+.016),.09,.16,sill=False);B.broof(b,(x,h+.005,z),w*.85+.045,w+.065,.12,'Hull');return h+.115
    def ground(b,k,l):B.kegs(b,(-.54,0,-.30),2);k in('garden','decor','fish') and palm(b,(-.36,0,-.44),.52,1.0,'Leaf','Bark')
    def catch(b,i):   # a mast with a net and one enormous fish
        x,z=i['x'],i['z'];cyl(b,'Mast',(x,-.02,z),(x,.72,z),.024,10,.016);cyl(b,'Mast',(x-.17,.60,z),(x+.17,.60,z),.013,8);B.flagb(b,x,z,.72,.13);cyl(b,'Rope',(x+.13,.60,z),(x+.13,.545,z),.005,5);fish(b,(x+.13,.355,z+.01),(0,1,.001),.150,'CapF','Belly',up=(-1,0,.2));B.kegs(b,(x-.12,0,z+.13),2)
        for a in np.linspace(0,1,6):cyl(b,'Rope',(x-.16+.13*a,.59,z),(x-.17+.11*a,.20,z+.05),.0035,4)
        [cyl(b,'Rope',(x-.16-.004*q,.59-.065*q,z+.008*q),(x-.03-.012*q,.59-.065*q,z+.008*q),.0035,4) for q in range(1,6)];[fish(b,(x-.10+.03*(-1)**q,.30+.09*q,z+.045-.01*q),(.8,.4*(-1)**q,.2),.036,('Fish2','Fish3','Fish')[q]) for q in range(3)]
    def mill(b,i):   # a mast whose old sails turn in the wind
        x,z=i['x'],i['z'];y=i['top']-.09;upper(b,x,z,y,.115,.20,'x');cyl(b,'Mast',(x,y+.28,z),(x,y+.44,z),.012,8);B.flagb(b,x,z,y+.44,.10);sails(b,(x,y+.16,z+.150),.25,'Cloth2','Sail',4,.45);B.skullb(b,(x,y+.16,z+.180),.40,bones=False)
    return Style('pirate',N,('#2f8fb5','#a03428','#d99f48','#2f3550','#5a9a52','#8f52a0'),re=('Hull',),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=catch,bakery=mill,butcher=lambda b,i:(B.skullb(b,(i['x'],i['h']+.035,i['f']+.05),.75),),decor=lambda b,i:B.chest(b,(-.30,0,.52),.9)),uy=lambda t,k:t-.055,isround=rnd('bakery','garden'),fence=pfence('Plank',None,.095),post=lambda b,x,z,h:(cyl(b,'Wood',(x,-.01,z),(x,h,z),.014,8),cyl(b,'Rope',(x,h*.8,z),(x,h*.8+.02,z),.018,8)),lampp=lambda b,x,z:(cyl(b,'Wood',(x,0,z),(x,.25,z),.011,8),cyl(b,'Wood',(x,.24,z),(x,.24,z+.06),.007,6),lantern2(b,(x,.185,z+.055),.55)),rib='Rail',crown=1,bloom=('Red','White','Gold','Violet'),
        seeds=(P_flower('Red',.07,.028,'Gold',2),lambda b,c,k=1:(P_fern('Leaf',None,8,.055,.009,.7)(b,c,k),egg(b,'Gold',V(*c)+V(0,.050,0)*k,(0,.026*k,0),(.017*k,0,0),(0,0,.017*k),10,8),[cyl(b,'Trim',V(*c)+V(C(a)*.0165,.036+.01*(j%3),S(a)*.0165)*k,V(*c)+V(C(a+.5)*.0165,.048+.01*(j%3),S(a+.5)*.0165)*k,.0016*k,4) for j,a in enumerate(np.arange(9)*.7)],MS.leafs(b,V(*c)+V(0,.072,0)*k,6,.034*k,.006*k,1.8)),P_tree('Leaf','Purple',.02,.036),lambda b,c,k=1:(cyl(b,'Leaf',c,V(*c)+V(.012,.09,0)*k,.004*k,5),MS.leafs(b,c,4,.04*k,.012*k,.6),[(egg(b,'Bone',V(*c)+V(x,y,.004)*k,(.012*k,0,0),(0,.012*k,0),(0,0,.010*k),9,6),[egg(b,'Dark',V(*c)+V(x+g*.0045,y+.001,.0125)*k,(.0030*k,0,0),(0,.0034*k,0),(0,0,.002*k),6,4) for g in(-1,1)]) for x,y in((.012,.092),(-.010,.070),(.026,.066))]),P_tree('Gold','Rail',.06,.030)))
# ================= Volcano forge
def volcano():
    import build_volcano as B;N=dict(B.N);from ships_volcano import gear,coal
    def house(b,x,z,w,h,k,dr):
        d=w*.84;f=z+d
        if k=='flat':B.wall(b,x,z,w,w*.95,h,0,'Rock',False,.06);lathe(b,('Iron2',),(x,h,z),[(0,w*1.0),(.012,w*1.38),(.04,w*1.38),(.04,0)],28);[egg(b,'Gold',(x+C(a)*w*1.36,h+.028,z+S(a)*w*1.36),(.012,0,0),(0,.012,0),(0,0,.012),7,5) for a in np.arange(14)*PI/7];f=z+w*.95-.012;dr and door(b,(x,0,f),.145,.22,frame='Iron2');[B.glowin(b,(x+s*w*.66,h*.55,f-.004),.026) for s in(-1,1)];return f,h+.04
        rh=.10 if k=='port' else .16;B.brickhouse(b,x,z,w,d,h,rh);dr and door(b,(x,0,f+.005),*DR(k),frame='Iron2');k not in('port','decor') and [B.glowin(b,(x+s*w*.70,h*.58,f+.003),.026) for s in(-1,1)];k in('butcher','bakery') and B.chimney(b,x-w*.55,z-.08,h+.04,.22,.034);k=='fish' and gear(b,(x,h+.070,f+.012),.045,1,'Brass',9,.012);return f,h+rh+.012
    def upper(b,x,z,y,w,h,k):
        if k=='bakery':B.tower(b,x,z,w*.70,h+.09,y-.05,True,True,(-.6,.6));return y+h+.04+w*.7*2.6
        B.wall(b,x,z,w,w*.85,h+.05,y-.05,'Rock',True,.05);[B.glowin(b,(x+q*w*.5,y+h*.45,z+w*.85-.002),.024) for q in((-1,1) if w>.12 else (0,))];lathe(b,('Roof',),(x,y+h+.012,z),[(0,w*.80),(.035,w*.70),(.05,0)],4) if 0 else None;panel(b,'Roof',(x-w*.8,y+h+.020,z-w*.65),(x-w*.8,y+h+.020,z+w*.65),V(w*1.6,0,0),.014);return y+h+.03
    def wing(b,x,z,w,h,k):B.brickhouse(b,x,z,w,w*.88,h*.92,.11);door(b,(x,0,z+w*.88+.005),.09,.16,frame='Iron2',sill=False);return h*.92+.115
    def ground(b,k,l):coal(b,(-.54,0,-.30),.07,.06,8);k in('fish','garden','decor') and [gem(b,('Rock2','Rock')[j%2],(q,-.02,w),(q+.02,.16+.05*j,w-.01),.042) for j,(q,w) in enumerate(((-.40,-.42),(-.31,-.46)))]
    def spring(b,i):   # a tank of hot water over glowing lava
        x,z=i['x'],i['z'];lathe(b,('Rock',),(x,0,z),[(-.02,.175),(.05,.165),(.07,.15)],14);lathe(b,('Lava',),(x,.055,z),[(0,.150),(.035,.146)],22);[fire(b,('Fire','Core')[j%2],(x+C(a)*.142,.06,z+S(a)*.142),(x+C(a)*.150,.150,z+S(a)*.150),.018,(.008,0,0)) for j,a in enumerate(np.arange(7)*.9)];pal_tank(b,x,z,.13,.42,.108,'Iron',"Water",6,'Iron2',('Fish2','Gold','Red'));lathe(b,('Iron2',),(x,.55,z),[(0,.135),(.02,.13),(.07,.05),(.12,.045),(.12,.03)],18);puffs(b,'Steam',[(x,.715,z,.036),(x-.035,.785,z,.048),(x+.01,.865,z,.058)],.02,.0082);gear(b,(x+.10,.34,z+.115),.055,1,'Brass',10,.012)
    def mill(b,i):   # great gears that turn the millstones, driven by steam
        x,z=i['x'],i['z'];y=i['top']-.12;B.wall(b,x,z,.125,.11,.30,y-.03,'Rock',True,.05);gear(b,(x-.01,y+.20,z+.125),.120,1,'Brass',14,.014);gear(b,(x+.145,y+.10,z+.135),.066,1,'Iron',9,.013);gear(b,(x-.135,y+.075,z+.130),.050,1,'CapB',8,.012);[B.chimney(b,x+q,z-.05,y+.26,.16,.030) for q in(-.06,.06)]
    return Style('volcano',N,('#3f92ad','#8a2632','#d9822c','#4a5a80','#5f9a58','#7f58bd'),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=spring,bakery=mill,butcher=lambda b,i:B.torchv(b,(.60,0,-.18),1.0),decor=lambda b,i:B.cart(b,(-.32,0,.53),.8,a=.2)),uy=lambda t,k:t-.115 if k!='decor2' else t,isround=rnd(),fence=rail2('Iron2','Iron','Gold'),post=lambda b,x,z,h:(cyl(b,'Iron2',(x,-.01,z),(x,h,z),.012,8),egg(b,'Gold',(x,h+.006,z),(0,.014,0),(.014,0,0),(0,0,.014),8,5)),lampp=lambda b,x,z:B.torchv(b,(x,0,z),.95),roofd=lambda b,w,d,y,k:shed(b,w,d,y),rib='Iron',crown=0,bloom=('Fire','Red','Gem2','Core'),step='Stone',
        seeds=(P_flower('Fire',.075,.026,'Core',2,'Leaf'),P_vine('Coal','Lava','Iron'),P_fern('Rock2','Steam',9,.075,.012,.9),lambda b,c,k=1:[gem(b,('Coal','Rock')[i%2],V(*c)+V(0,-.004,0),V(*c)+V(C(a)*.030*(i>0),.085-.012*(i%3),S(a)*.030*(i>0))*k,.010*k) for i,a in enumerate(np.arange(7)*1.047)],lambda b,c,k=1:(P_flower('Red',.065,.024,'Dark',2,'Rock2')(b,c,k),[egg(b,'Steam',V(*c)+V(.006*(-1)**i,.090+.014*i,0)*k,((.007+.002*i)*k,0,0),(0,(.007+.002*i)*k,0),(0,0,(.007+.002*i)*k),7,5) for i in range(2)])))
# ================= Sky islands
def sky():
    import build_sky as B;N=dict(B.N)
    def house(b,x,z,w,h,k,dr):
        if k=='flat':turn(b,'Wall',(x,0,z),[(-.01,w*1.08),(.03,w*1.03),(h,w*.97)],.0092,0,.24);hoop(b,'Gold',(x,.012,z),w*1.085,.016);lathe(b,('Gold',),(x,h-.01,z),[(0,w*1.0),(.012,w*1.36),(.035,w*1.36),(.035,0)],30);t=h+.03;wins_(b,x,z,w*.99,h*.60,(-.95,.95),.034)
        else:rh=.14 if k=='port' else .24;B.house(b,x,z,w,h,rh,0,k not in('port','decor'),False);t=h+rh
        dr and door(b,(x,0,z+w*1.02),*DR(k),wood='Roof2',frame='Gold');return z+w*1.02,t
    def ground(b,k,l):B.puff(b,(-.46,.045,-.38),1.0,'Cloud',1);B.puff(b,(.44,.040,-.42),.9,'Cloud2',2);l>1 and B.puff(b,(-.60,.035,-.10),.7,'Cloud2',4)
    def fishship(b,i):   # an airship in the shape of a fish
        x,z=i['x']+.02,i['z'];y=.60;fish(b,(x,y,z),(.75,.10,.65),.215,'CapF','Belly');[ring(b,'Gold',V(x,y-.005,z)+V(.75,.10,.65)*q*.2,r,.007,(.75,.10,.65),20) for q,r in((.30,.082),(-.35,.075))] if 0 else None;block(b,(x,y-.255,z),(.060,.040,.052),'Wicker',7);slab(b,'Wood',(x-.066,y-.220,z-.058),(x+.066,y-.210,z+.058));[cyl(b,'Rope',(x+a*.055,y-.215,z+c*.045),(x+a*.075,y-.075,z+c*.030),.004,5) for a in(-1,1) for c in(-1,1)];[fish(b,(x-.03+.03*j,y-.185,z),(.2,1,.2*(-1)**j),.034,('Fish2','Fish3','Fish')[j]) for j in range(3)];cyl(b,'Rope',(x,y-.295,z),(x,.06,z),.0045,5);keg(b,(x,.045,z),.040,.045);B.puff(b,(x-.17,y+.02,z-.06),.9,'Cloud',5);B.puff(b,(x+.14,y-.20,z+.10),.6,'Cloud2',6)
    def mill(b,i):   # a white windmill on a cloud
        x,z=i['x'],i['z'];y=i['top']-.15;B.house(b,x,z,.115,.26,.20,y,False,False);wins_(b,x,z,.115,y+.09,(-.9,.9),.024);[B.puff(b,(x+q,y+.0,z+w),1.0,'Cloud',s) for q,w,s in((-.12,.05,1),(.12,.03,2),(0,.12,3))];sails(b,(x,y+.225,z+.150),.27,'Cloth','Cloth2',4,.4)
    return Style('sky',N,('#46a8d8','#e0604f','#f0ad42','#3f78cc','#74c462','#ee86b6'),house=house,upper=lambda b,x,z,y,w,h,k:(B.house(b,x,z,w*.95,h,.17,y,False,False),wins_(b,x,z,w*.95,y+h*.55,(-.7,0,.7),.024),y+h+.17)[2],wing=lambda b,x,z,w,h,k:(B.house(b,x,z,w*.95,h,.18,0,False,False),door(b,(x,0,z+w*.97),.09,.16,wood='Roof2',frame='Gold',sill=False),h+.05)[2],ground=ground,wonder=dict(fish=fishship,bakery=mill,butcher=lambda b,i:B.balloon(b,(i['x']+.36,.88,i['z']-.02),.10,'CapM','Cloth2'),decor=lambda b,i:B.balloon(b,(i['x']-.40,.92,i['z']+.05),.11,'CapD','Cloth2')),uy=lambda t,k:t-.155,isround=lambda k:True,round=True,fence=rail2('White','Gold','Cloth'),post=lambda b,x,z,h:(cyl(b,'White',(x,-.01,z),(x,h,z),.012,9),egg(b,'Gold',(x,h+.006,z),(0,.015,0),(.015,0,0),(0,0,.015),8,5)),cl=(.15,-.115,.12),lampp=lambda b,x,z:B.lampsky(b,(x,0,z),1.15),rib='Gold',crown=2,bloom=('Pink','Yellow','White','Purple'),
        seeds=(P_orb('Cloud','Cloud2',4,.075,.018),P_vine('Leaf','Glow','Wood'),lambda b,c,k=1:[(cyl(b,'Leaf',c,V(*c)+V(C(a)*.02*(i>0),h,S(a)*.02*(i>0))*k,.004*k,5),[egg(b,('Red','Orange','Yellow','Green','Cloth','Purple')[(j+i)%6],V(*c)+V(C(a)*.02*(i>0)+C(q)*.007,h+.010,S(a)*.02*(i>0)+S(q)*.007)*k,(0,.016*k,0),(.008*k,0,0),(0,0,.008*k),7,5) for j,q in enumerate(np.arange(6)*1.047)]) for i,(a,h) in enumerate(((0,.075),(1.2,.058),(3.6,.052)))],lambda b,c,k=1:(cyl(b,'Bark',c,V(*c)+V(0,.075,0)*k,.006*k,6),[(cyl(b,'Leaf',V(*c)+V(0,.076,0)*k,V(*c)+V(C(a)*.030,.074,S(a)*.030)*k,.004*k,5),cyl(b,'Leaf',V(*c)+V(C(a)*.030,.074,S(a)*.030)*k,V(*c)+V(C(a)*.034,.034,S(a)*.034)*k,.003*k,4),egg(b,'Gold',V(*c)+V(C(a)*.034,.030,S(a)*.034)*k,(0,.007*k,0),(.005*k,0,0),(0,0,.005*k),6,4)) for a in np.arange(8)*PI/4]),P_orb('Cloth','Roof',5,.085,.015)))
# ================= Undersea
def sea():
    import build_sea as B;N=dict(B.N);N['Leaf']='#3fa56a';from ships_sea import port as sport,coral,star
    def body(b,x,z,r,h,k,dr):
        B.dome2(b,x,0,z,r,h*1.05,'Wall');zf=z+r*.92
        if dr:a,c=(.080,.10) if k=='port' else (.100,.13);b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]-x)-a,abs(p[...,2]-zf+.02)-.055),np.maximum(np.where(p[...,1]>c,np.hypot(p[...,0]-x,p[...,1]-c)-a,-9),-.01-p[...,1])),(x-a-.02,-.02,zf-.10),(x+a+.02,c+a+.02,zf+.06),'Shell2',.0086,None,.26);door(b,(x,0,zf+.040),*((.105,.165) if k=='port' else (.135,.200)),wood='Cloth',frame='Gold')
        k not in('port','decor') and [sport(b,(x+S(a)*r*.90,h*.44,z+C(a)*r*.90),(S(a),.25,C(a)),.032) for a in(-.85,.85)];return zf+.040
    def house(b,x,z,w,h,k,dr):
        r=w*1.02;f=body(b,x,z,r,h,k,dr)
        if k=='flat':lathe(b,('Shell','Shell2'),(x,h*.80,z),[(0,r*.55),(h*.10,r*1.22),(h*.20,r*1.36),(h*.24,r*1.34),(h*.24,0)],32,1);return f,h*1.03
        H=.17 if k=='port' else .24+.03*(k=='butcher');B.shellup(b,x,h*.82,z,r*(.74 if k!='port' else .8),H,4);return f if k!='decor' else z+r*.98,h*.82+H
    def upper(b,x,z,y,w,h,k):lathe(b,('Wall',),(x,y,z),[(-.05,w*.85),(h*.5,w*.98),(h,w*.86),(h,0)],26);[sport(b,(x+S(a)*w*.97,y+h*.50,z+C(a)*w*.97),(S(a),0,C(a)),.022) for a in(-.7,0,.7)];B.shellup(b,x,y+h-.015,z,w*1.02,.17,4);return y+h+.15
    def wing(b,x,z,w,h,k):r=w*.95;lathe(b,('Wall',),(x,0,z),[(-.01,r*.96),(h*.5,r*1.02),(h,r*.86),(h,0)],26);door(b,(x,0,z+r*.99),.09,.155,wood='Cloth',frame='Gold',sill=False);B.shellup(b,x,h-.015,z,r*1.12,.18,4);return h+.06
    def ground(b,k,l):B.kelp(b,(-.50,0,-.32),.36,1.0,6);coral(b,(.58 if l<2 else -.62,0,-.32 if l<2 else -.16),1.1,('Coral','Coral2','Coral3')[KINDS.index(k)%3],3,6);B.bubbles(b,(-.40,.30,-.36),5,1.0,3)
    def bubble(b,i):   # a big air bubble with fish around it, on a coral stand
        x,z=i['x'],i['z'];lathe(b,('Shell','Shell2'),(x,0,z),[(-.02,.06),(.03,.09),(.09,.155),(.12,.165),(.12,.12)],24,1);b.ball((x,.30,z),(.175,.175,.175),'Glass',m=34);egg(b,'White',(x-.075,.385,z+.115),V(-.02,.022,.01),V(.016,.014,0),V(.003,-.002,.008),9,6);[fish(b,(x+C(a)*.200,.20+.05*((j*2)%5),z+S(a)*.200),(-S(a),.12,C(a)),.052,('Fish2','CapF','Gold','Fish3')[j%4]) for j,a in enumerate(np.arange(7)*.9+.3)];[B.kelp(b,(x+C(a)*.15,.02,z+S(a)*.15),.26,.8,5,ph=a) for a in(2.6,4.0,5.2)];B.jelly(b,(x+.02,.63,z),1.15);B.bubbles(b,(x+.16,.50,z),5,1.0,6)
    def mill(b,i):   # a mill of shells that turns in the current
        x,z=i['x'],i['z'];y=i['top']-.17;t=upper(b,x,z,y,.125,.20,'x');o=V(x,y+.12,z+.165);cyl(b,'Gold',o-V(0,0,.05),o+V(0,0,.02),.016,9);B.pearl(b,o+V(0,0,.030),.032)
        for j in range(5):
            a=.35+j*2*PI/5;d=V(C(a),S(a),0);s=V(-S(a),C(a),0);A=np.linspace(-.42,.42,9);P=np.array([[o+(d*C(q)+s*S(q))*(.05+.20*t)+V(0,0,.010+.010*abs(S(q*11))*t) for q in A] for t in np.linspace(0,1,5)]);sl=('Coral2','Cloth2')[j%2];surf(b,sl,P,lambda p:p*0+V(0,0,1));surf(b,sl,P-V(0,0,.012),lambda p:p*0-V(0,0,1));[cyl(b,'Gold',o+(d*C(q)+s*S(q))*.05+V(0,0,.014),o+(d*C(q)+s*S(q))*.248+V(0,0,.020),.0042,4) for q in(-.42,-.14,.14,.42)]
        B.bubbles(b,(x+.17,y+.22,z+.10),6,1.0,7)
    return Style('sea',N,('#3aa0d4','#d6524c','#f0ab58','#33709f','#49b076','#bf82e0'),re=('Shell','Shell2'),house=house,upper=upper,wing=wing,ground=ground,wonder=dict(fish=bubble,bakery=mill,butcher=lambda b,i:star(b,(.28,.02,.46),(0,1,.3),.055),decor=lambda b,i:(B.jelly(b,(-.52,.52,.0),1.1),B.jelly(b,(.42,.62,.02),.9,'Coral2'))),uy=lambda t,k:t-.16,isround=lambda k:True,round=True,fence=rail2('Coral3','Rope','Pearl'),post=lambda b,x,z,h:(cyl(b,'Iron2',(x,-.01,z),(x,h,z),.012,8),egg(b,'Pearl',(x,h+.008,z),(0,.018,0),(.018,0,0),(0,0,.018),9,6)),cl=(.135,-.10,.10),lampp=lambda b,x,z:B.lampsea(b,(x,0,z),1.1),rib='Gold',crown=0,bloom=('Coral','Coral2','Pearl','Jelly'),
        seeds=(lambda b,c,k=1:(lathe(b,('Shell','White'),V(*c)+V(0,.030,0)*k,[(0,.006*k),(.012*k,.024*k),(.026*k,.034*k),(.026*k,.028*k),(.012*k,.012*k)],16,1),cyl(b,'Leaf',c,V(*c)+V(0,.032,0)*k,.006*k,6),egg(b,'Pearl',V(*c)+V(0,.056,0)*k,(0,.014*k,0),(.014*k,0,0),(0,0,.014*k),11,7),MS.leafs(b,c,4,.04*k,.010*k,.5)),lambda b,c,k=1:(cyl(b,'Fan2',c,V(*c)+V(0,.03,0)*k,.005*k,6),egg(b,'Fan',V(*c)+V(0,.062,0)*k,(.040*k,0,0),(0,.040*k,0),(0,0,.004*k),18,8),[cyl(b,'Fan2',V(*c)+V(0,.028,.004)*k,V(*c)+V(C(a)*.036,.060+S(a)*.034,.004)*k,.0022*k,4) for a in np.linspace(.1,3.04,7)]),lambda b,c,k=1:(P_tree('Leaf',None,.012,.030)(b,c,k),[egg(b,'Bubble',V(*c)+V(.014*S(i*2),.075+.013*i,.010*C(i*3))*k,((.008-.001*i)*k,0,0),(0,(.008-.001*i)*k,0),(0,0,(.008-.001*i)*k),8,5) for i in range(4)]),lambda b,c,k=1:B.jelly(b,V(*c)+V(0,.075,0)*k,.52*k),lambda b,c,k=1:(P_fern('Weed',None,7,.075,.013,.8)(b,c,k),[star(b,V(*c)+V(C(a)*.026,.050,S(a)*.026)*k,(C(a),1,S(a)),.012*k,'Star') for a in(.4,2.5,4.6)])))
# ================= Mushroom forest: only the port is new here, the other five are in build_mushroom_shops.py
def mushroom():
    from build_mushroom import stalk
    def house(b,x,z,w,h,k,dr):stalk(b,(x,0,z),w,h+.02,.003,.0080);MS.cap(b,(x,h+.025,z),.185,.125,'Roof',7,5,.17);dr and door(b,(x,.004,z+w*1.06),.115,.19);return z+w,h+.15
    return Style('mushroom',dict(NM),[NM[c] for c in('CapF','CapM','CapB','CapP','CapG','CapD')],house=house,roofd=lambda b,w,d,y,k:mcap2(b,w,d,y),post=lambda b,x,z,h:cyl(b,'Stem',(x,-.01,z),(x,h,z),.013,9))
def mcap2(b,w,d,y):   # a long cap over the counter
    n=max(1,int(round(w/.30)));[MS.cap(b,(q,y-.035,0),w/n*.60,.105,'Roof' if i%2==0 else 'Cap',6,3+i,.17) for i,q in enumerate(np.linspace(-w/2,w/2,2*n+1)[1::2])]
ALL=dict(greek=greek,china=china,jungle=jungle,desert=desert,viking=viking,pirate=pirate,volcano=volcano,sky=sky,sea=sea,mushroom=mushroom)
if __name__=='__main__':publish(ALL[sys.argv[1]](),sys.argv[2:])
