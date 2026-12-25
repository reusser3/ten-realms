"""Three directions for the ships, all as a pirate ship: a chubby toy, a storybook ship and a ship that is a creature."""
from ship import *
PC=dict(Hull='#8a5a38',Deck='#d9ab6c',Rail='#e8b53a',Trim='#6b3f28',Sail='#2c2c38',Emblem='#f7f0de',Mast='#7a4e30',Iron='#3f444f',Brass='#e8b53a',Dark='#15151b',Glow='#ffd873',Rope='#e2c48c',Flag='#d6322a',Red='#c8372f',Patch='#4a4a5c',Bone='#f3ead2')
def toy():
    b=Bag();H=hull(b,Hull(L=1.22,W=.74,H=.30,D=.22,bow=.15,stern=.17,lean=.05,e=2.7,tip=.62),planks=.075,rr=.040,wall=.046,deckd=.11);stripe(b,H,'Red',.115,.034,.013)
    # little cabin at the back
    c=V(-.40,.50,0);b.add(lambda p:boxy(p,c,(.155,.155,.235),6),c-.27,c+.27,'Hull',.0085,None,.25);b.add(lambda p:boxy(p,c+V(0,.165,0),(.195,.040,.280),4),c-.32,c+.32,'Rail',.0080,None,.25);window(b,c+V(.152,.02,-.105),(1,0,0),.050,True);window(b,c+V(.152,.02,.105),(1,0,0),.050,True)
    for s in(-1,1):window(b,c+V(-.01,.02,s*.232),(0,0,s),.050,True)
    window(b,c+V(-.150,.01,0),(-1,0,0),.075,True);lantern2(b,c+V(-.12,.285,0),1.25);wheel(b,c+V(.10,.315,0),.062)
    # one fat mast, one puffy sail, a crow's nest
    x=.10;rod(b,'Mast',[V(x,.12,0),V(x,1.40,0)],[.046,.036],.0075);sail(b,'Sail',x+.045,.56,.62,.92,.20,.84,.018,skull2(1.85),sq=4)
    for y,w in((1.185,.40),(.555,.47)):rod(b,'Mast',[V(x+.02,y,-w),V(x+.02,y,w)],.026,.0070);[b.ball((x+.02,y,s*w),(.038,)*3,'Brass') for s in(-1,1)]
    b.add(lambda p:cut(np.maximum(np.hypot(p[...,0]-x,p[...,2])-.105-.25*(p[...,1]-1.30),abs(p[...,1]-1.30)-.050),np.maximum(np.hypot(p[...,0]-x,p[...,2])-.080-.25*(p[...,1]-1.30),1.275-p[...,1]),.004),(x-.15,1.23,-.15),(x+.15,1.37,.15),'Trim',.0072,None,.28);flag(b,'Flag',x,1.46,.26);rod(b,'Mast',[V(x,1.35,0),V(x,1.54,0)],.015,.0065);b.ball((x,1.55,0),(.026,)*3,'Brass')
    # chunky cannons, bowsprit, a round skull at the front, anchor
    for s in(-1,1):
        for q0 in(-.12,.20):cannon(b,q0,H.top(np.array(q0))+.030,s*(H.wide(np.array(q0))-.02),s,.062,.22)
    rod(b,'Mast',[V(.52,.42,0),V(.86,.60,0)],[.040,.026],.0072);b.ball((.87,.605,0),(.040,)*3,'Brass')
    k=V(.655,.375,0);b.add(lambda p:sm(.03,ell(p,k,(.085,.090,.088)),boxy(p,k+V(.022,-.085,0),(.055,.045,.056),3)),k-.16,k+.14,'Bone',.0066,None,.3)
    for s in(-1,1):b.ball(k+V(.062,.008,s*.036),(.024,.026,.024),'Dark',(1,0,s*.4));rod(b,'Bone',[k+V(-.02,-.10,s*.05),k+V(-.02,-.17,s*.155)],.018,.0062);b.ball(k+V(-.02,-.185,s*.150),(.024,)*3,'Bone');b.ball(k+V(-.02,-.160,s*.172),(.024,)*3,'Bone')
    A=V(.36,.20,.385);rod(b,'Iron',[A+V(0,.11,0),A-V(0,.075,0)],.018,.0062);rod(b,'Iron',[A+V(S(a)*.080,-.01-C(a)*.080,0) for a in np.linspace(-1.35,1.35,9)],.017,.0062);rod(b,'Iron',[A+V(-.05,.085,0),A+V(.05,.085,0)],.013,.006)
    crate(b,(.36,.30,-.10),.062,r=.3);keg(b,(.34,.31,.10),.058,.070);return b
def story():
    b=Bag();H=hull(b,Hull(L=1.44,W=.56,H=.24,D=.20,bow=.27,stern=.30,lean=.13,e=2.2,tip=.85),planks=.055,rr=.026);stripe(b,H,'Trim',.075,.022,.010);stripe(b,H,'Rail',.150,.012,.012)
    # tall crooked cabin with a roof
    tilt=lambda p:np.stack([p[...,0]+.16*(p[...,1]-.45),p[...,1],p[...,2]],-1)
    def bx(c,r,slot,e=6):c=V(*c);b.add(lambda p:boxy(tilt(p),c,r,e),c-V(*r)*1.25-V(.10,.02,.02),c+V(*r)*1.25+V(.05,.02,.02),slot,.0080,None,.25)
    bx((-.50,.56,0),(.150,.145,.190),'Hull');bx((-.50,.705,0),(.180,.022,.222),'Rail',4);bx((-.50,.80,0),(.118,.100,.150),'Hull')
    b.add(lambda p:(lambda q0:np.maximum(np.maximum(abs(q0[...,0]+.50)-.165,abs(q0[...,2])*.62+(q0[...,1]-1.045)*.78),.885-q0[...,1])*.9+.005*S(q0[...,1]*105))(tilt(p)),(-.82,.86,-.30),(-.30,1.12,.30),'Red',.0080,None,.28)
    X=lambda x,y:x-.16*(y-.45)
    for s in(-1,1):window(b,(X(-.50,.80),.80,s*.150),(0,0,s),.036);[window(b,(X(-.50+q0,.575),.575,s*.190),(0,0,s),.036) for q0 in(-.066,.066)]
    window(b,(X(-.350,.575),.575,.085),(1,-.0,0),.034);b.add(lambda p:boxy(p,(X(-.348,.52),.525,-.055),(.012,.085,.045),4),(-.45,.42,-.12),(-.30,.63,.01),'Trim',.0062,None,.3);b.ball((X(-.330,.52),.52,-.030),(.010,)*3,'Brass')
    for y,r in((.56,.058),(.80,.050)):window(b,(X(-.652 if y<.7 else -.620,y),y,0),(-1,-.1,0),r,True)
    lantern2(b,(-.80,.80,0),1.15);rod(b,'Iron',[V(-.66,.90,0),V(-.76,.92,0),V(-.80,.885,0)],.010,.0056);wheel(b,(-.24,.36,0),.050)
    # two masts with patched, torn sails
    for x,h0,ht,w,bg,e,lean in((-.02,.50,.50,.78,.16,skull2(1.45),-.06),(.44,.52,.36,.56,.12,None,.02)):
        t=h0+ht+.42 if x<0 else h0+ht+.16;rod(b,'Mast',[V(x,.08,0),V(x+lean*.4,h0+ht*.6,0),V(x+lean,t,0)],[.034,.030,.018],.0066);sail(b,'Sail',x+.03,h0,ht,w,bg,.80,.012,e,patch=((-.24,-.10,.050,'Patch'),(.25,.13,.042,'Red')) if e else ((.13,-.06,.045,'Patch'),),ragged=.030,sq=5)
        rod(b,'Mast',[V(x+.015,h0+ht+.005,-w*.47),V(x+.015,h0+ht+.030,0),V(x+.015,h0+ht+.005,w*.47)],.017,.0062)
        if x<0:sail(b,'Sail',x+lean+.02,h0+ht+.075,.235,.44,.085,.78,.010,sq=5,ragged=.02);rod(b,'Mast',[V(x+lean+.01,h0+ht+.315,-.20),V(x+lean+.01,h0+ht+.315,.20)],.013,.006)
        flag(b,'Flag',x+lean,t-.02,.20 if x<0 else .15)
    ropes(b,-.05,1.12,H,(-.16,-.06,.04),.0055)
    # long bowsprit with a front sail
    rod(b,'Mast',[V(.62,.44,0),V(.92,.62,0),V(1.08,.76,0)],[.028,.020,.011],.0062);tri=[(.50,.62),(1.02,.735),(.47,1.05)];b.add(lambda p:(lambda d:np.maximum(d,abs(p[...,2]-.045*np.clip(-d*9,0,1))-.009)*.8)(np.maximum.reduce([((p[...,0]-a[0])*(c[1]-a[1])-(p[...,1]-a[1])*(c[0]-a[0]))/np.hypot(c[0]-a[0],c[1]-a[1]) for a,c in zip(tri,tri[1:]+tri[:1])])),(.42,.58,-.05),(1.06,1.08,.09),'Sail',.0080,None,.3);rod(b,'Rope',[V(1.05,.745,0),V(.46,1.07,0)],.0060,.0056)
    # carved mermaid-like bird figurehead kept simple: a gold raven
    k=V(.90,.40,0);b.add(lambda p:sm(.03,ell(p,k,(.050,.080,.045)),ell(p,k+V(.030,.095,0),(.045,.042,.038)),cone(p,k+V(.06,.095,0),k+V(.130,.078,0),.022,.004),cone(p,k-V(.01,.04,0),V(.74,.22,0),.044,.020)),k-V(.22,.24,.08),k+V(.16,.16,.08),'Brass',.0062,None,.3)
    for s in(-1,1):fin(b,'Brass',k+V(-.01,.045,s*.040),k+V(-.170,.120,s*.110),.045,.010,(0,.4,s),.6);b.ball(k+V(.052,.105,s*.030),(.009,)*3,'Dark',m=8)
    for s in(-1,1):
        for q0 in(-.18,.02,.22):cannon(b,q0,H.top(np.array(q0))-.095,s*(H.wide(np.array(q0))-.030),s,.034,.13)
    crate(b,(.24,.25,-.08),.046,r=.4);keg(b,(.23,.26,.08),.042,.052);keg(b,(.33,.27,.02),.040,.050);return b
def beast():
    b=Bag();H=hull(b,Hull(L=1.30,W=.64,H=.26,D=.22,bow=.20,stern=.26,lean=.09,e=2.4,tip=.70),wood='Hull',rail='Bone',planks=.060,rr=.032);
    # ribs of bone around the hull
    for x in(-.44,-.29,-.14,.01,.16):
        P=[]
        for a in np.linspace(-1.75,1.75,15):
            y0=H.top(np.array(x));lo,hi=0,.7;o=V(x,y0-.02,0);d=V(0,-C(a),S(a))
            if abs(a)>1.5:P.append(V(x,y0+.055,np.sign(a)*(H.wide(np.array(x))+.020)));continue
            for _ in range(18):m=(lo+hi)/2;lo,hi=(m,hi) if H.f((o+d*m)[None])[0]<.006 else (lo,m)
            P.append(o+d*lo)
        rod(b,'Bone',P,[.012]+[.021]*13+[.012],.0066)
    # the front is a giant skull that bites the water
    k=V(.62,.36,0);sk=lambda p:sm(.06,ell(p,k+V(-.02,.09,0),(.225,.190,.205)),ell(p,k+V(.170,.010,0),(.150,.090,.130)));eye=lambda p:(lambda z:ell(z,k+V(.120,.110,.118),(.068,.060,.060)))(np.concatenate([p[...,:2],abs(p[...,2:])],-1));no=lambda p:(lambda z:ell(z,k+V(.300,.050,.030),(.040,.030,.018)))(np.concatenate([p[...,:2],abs(p[...,2:])],-1))
    b.add(lambda p:cut(cut(cut(sk(p),eye(p),.02),no(p),.01),p[...,1]-k[1]+.055,.02),k-V(.28,.12,.24),k+V(.36,.32,.24),'Bone',.0078,None,.28)
    b.add(lambda p:cut(sm(.04,ell(p,k+V(.08,-.170,0),(.215,.070,.150)),ell(p,k+V(-.10,-.13,0),(.12,.12,.185))),ell(p,k+V(.09,-.110,0),(.170,.060,.105)),.02),k-V(.26,.28,.22),k+V(.34,.02,.22),'Bone',.0078,None,.28)
    for s in(-1,1):
        b.ball(k+V(.118,.108,s*.118),(.038,)*3,'Eye',(1,.1,s*.6));b.ball(k+V(.148,.112,s*.138),(.016,.022,.012),'Dark',(1,.1,s*.6),m=10)
        for i in range(5):
            t=i/4;x=.300-.225*t;z=s*(.030+.105*t**.7);fin(b,'Tooth',k+V(x,-.040,z),k+V(x+.006,-.040-(.075 if i%2==0 else .055),z*1.02),.020,.016,(1-t,0,s*t),.55)
            if i<4:fin(b,'Tooth',k+V(x-.040,-.135,z*.98),k+V(x-.034,-.080,z),.016,.014,(1-t,0,s*t),.55)
        H0=[k+V(-.02,.20,s*.13),k+V(-.05,.33,s*.24),k+V(-.01,.46,s*.29),k+V(.09,.54,s*.27)];rod(b,'Horn',H0,[.050,.042,.028,.006],.0068)
    # bat wing sails on a crooked mast
    x=-.06;rod(b,'Mast',[V(x,.10,0),V(x-.02,.75,0),V(x+.01,1.36,0)],[.042,.034,.020],.0070)
    for s in(-1,1):
        J=V(x+.02,1.16,s*.030);W0=V(x+.02,1.27,s*.335);T=[V(x-.02,1.02,s*.66),V(x+.02,.70,s*.60),V(x+.02,.52,s*.36),V(x+.01,.50,s*.045)];rod(b,'Mast',[J,W0],[.022,.018],.0062)
        for t in T:rod(b,'Mast',[W0,(W0+t)/2+V(.05,.02,0),t],[.018,.014,.008],.0060)
        fire(b,'Bone',W0,W0+V(0,.095,s*.020),.018)
        def mem(p):
            d=np.full(p.shape[:-1],9.)
            for A,B in((T[0],T[1]),(T[1],T[2]),(T[2],T[3]),(T[3],J)):
                a=W0[1:];q0=p[...,1:]-a;M=np.linalg.inv(np.stack([(A-W0)[1:],(B-W0)[1:]],1));uv=q0@M.T;u,v=uv[...,0],uv[...,1];t=u+v;w=np.clip(v/np.maximum(t,.05),0,1);sc=1-.62*w*(1-w);L=.42;xs=x+.02+.10*np.clip(t,0,1)*(1-np.clip(t,0,1))*4*.9+.07*w*(1-w)*4*np.clip(t,0,1);d=np.minimum(d,np.maximum(np.maximum(-u,-v)*L*.75,np.maximum((t-sc)*L*.7,abs(p[...,0]-xs)-.010)))
            return d*.75
        b.add(mem,(x-.06,.46,min(s*.70,0)-.01),(x+.22,1.30,max(s*.70,0)+.01),'Sail',.0085,None,.25)
        # red eye mark on each wing
        b.ball((0,0,-9),(.001,)*3,'Dark',m=4) if 0 else None
    b.add(lambda p:cut(np.maximum(np.hypot(p[...,0]-x,p[...,2])-.080-.3*(p[...,1]-1.30),abs(p[...,1]-1.32)-.038),np.maximum(np.hypot(p[...,0]-x,p[...,2])-.060-.3*(p[...,1]-1.30),1.300-p[...,1]),.004),(x-.13,1.26,-.13),(x+.13,1.38,.13),'Bone',.0070,None,.28);flag(b,'Flag',x+.01,1.44,.22);rod(b,'Mast',[V(x+.01,1.34,0),V(x+.01,1.50,0)],.012,.006)
    # cabin with glowing eyes, spine tail
    c=V(-.45,.50,0);b.add(lambda p:boxy(p,c,(.130,.130,.195),4),c-.23,c+.23,'Hull',.0082,None,.25);b.add(lambda p:boxy(p,c+V(0,.140,0),(.165,.028,.230),4),c-.27,c+.27,'Bone',.0078,None,.25)
    for s in(-1,1):window(b,c+V(.127,.015,s*.085),(1,0,0),.038,True);window(b,c+V(0,.01,s*.190),(0,0,s),.042,True);lantern2(b,c+V(-.10,.235,s*.17),.95)
    wheel(b,c+V(.06,.270,0),.055);P=[V(-.66,.46,0),V(-.80,.56,0),V(-.88,.72,0),V(-.84,.88,0),V(-.74,.94,0)];rod(b,'Bone',P,[.045,.040,.034,.026,.012],.0068)
    for i in range(4):q0=(P[i]+P[i+1])/2;d=q0-V(-.70,.80,0);d/=np.linalg.norm(d);fin(b,'Horn',q0,q0+d*.105,.024,.014,(0,0,1),.6)
    for s in(-1,1):
        for q0 in(-.215,-.065,.085):cannon(b,q0,H.top(np.array(q0))-.085,s*(H.wide(np.array(q0))-.020),s,.040,.15)
    crate(b,(.20,.27,-.09),.050,r=.3);keg(b,(.22,.28,.09),.045,.055);return b
def crew(L):   # light characters standing on deck, joined into one mesh with their own colors
    import importlib.util,sys as y;from scipy.sparse import coo_matrix
    a=y.argv;y.argv=['x','--'];src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pack.py')).read();e={'__file__':os.path.abspath(__file__)};exec(src[:src.index('class File')],e);y.argv=a
    P=[[] for _ in range(6)];slots=[];col={};n=0;sh=json.load(open('beans/shared.json'))
    for k,(realm,fit,hair,face,skin,hc,x,yy,z,t,w) in enumerate(L):
        q=[f for f in json.load(open(f'beans/{realm}.json')) if f['id']==fit][0];C0={'Eyes':'#17120f','Shine':'#ffffff','Shine2':'#8f7a70','Mouth':'#7a2f28','Teeth':'#ffffff','Cheeks':'#f0917e','Skin':skin,'Hair':hc,**q['colors']}
        for d,lim in[(sh['head'],900),(sh['face'][face],700),(q['mesh'],7000)]+([(sh['hands'],700)] if q['hands'] else [])+([(sh['under' if q['hat'] else 'hair'][hair],1200)] if q['hat']<2 else []):
            p,m,s0,w0,b0,I=e['thin'](e['read'](d),lim);v=p/32767*1.6;v=np.stack([v[:,0]*np.cos(t)+v[:,2]*np.sin(t),v[:,1],-v[:,0]*np.sin(t)+v[:,2]*np.cos(t)],-1)*w+V(x,yy,z);mm=m/127;mm=np.stack([mm[:,0]*np.cos(t)+mm[:,2]*np.sin(t),mm[:,1],-mm[:,0]*np.sin(t)+mm[:,2]*np.cos(t)],-1);ids=[]
            for g in d['slots']:
                key=f'{k}{g}'
                if key not in slots:slots.append(key);col[key]=C0.get(g,'#888888')
                ids.append(slots.index(key))
            for A,B in zip(P,(v,mm,np.array(ids)[s0],I+n)):A.append(B)
            n+=len(v)
    v,m,s0,I=[np.concatenate(P[i]) for i in range(4)];e2=lambda a:base64.b64encode(a.tobytes()).decode();assert n<65536
    return dict(slots=slots,p=e2((v/1.6*32767).astype(np.int16)),m=e2((m*127).astype(np.int8)),s=e2(s0.astype(np.uint8)),w=e2(np.zeros(n,np.uint8)),b=e2(np.zeros(n,np.uint8)),i=e2(I.astype(np.uint16)),t=len(I)),col
INFO=dict(toy=('Chubby toy','Short, round and bouncy, like a bath toy. Big sail, big cannons. Your character looks bigger on it.'),story=('Storybook','Tall, curvy and a little crooked, with a house on the back, ladders and patched sails. The most detail.'),beast=('Living ship','The ship is a creature of its realm. Here a skull with teeth, horns, ribs and bat wing sails.'))
CREW=dict(toy=[('pirate','captain','Short','Smirk','#d99a6c','#3b2a22',-.40,.71,0,1.4,.26),('pirate','starter','Quiff','Happy','#f0b58c','#c8722e',.24,.215,0,1.2,.26)],story=[('pirate','captain','Short','Smirk','#d99a6c','#3b2a22',-.30,.215,.05,1.4,.20),('pirate','starter','Quiff','Happy','#f0b58c','#c8722e',.12,.175,0,1.2,.20)],beast=[('pirate','captain','Short','Smirk','#d99a6c','#3b2a22',-.44,.67,0,1.4,.23),('pirate','starter','Quiff','Happy','#f0b58c','#c8722e',.10,.195,0,1.2,.23)])
if __name__=='__main__':
    import sys;o=[];M=dict(toy=toy,story=story,beast=beast)
    for n,f in M.items():
        d=f().save();C0=dict(PC);
        if n=='story':C0.update(Hull='#7a4a2e',Sail='#34303f',Rail='#d9a441',Red='#a8302c')
        if n=='beast':C0.update(Hull='#4a3630',Sail='#8a2026',Rail='#e8d8b0',Eye='#ffb52e',Tooth='#fffaf0',Horn='#c9a981',Mast='#5a3f33')
        cm,cc=crew(CREW[n]);o.append(dict(id=n,name=INFO[n][0],about=INFO[n][1],ship=1,colors={k:v for k,v in C0.items() if k in d['slots']},mesh=d,crew=cm,crewc=cc));print(n,d['t'],[s for s in d['slots'] if s not in C0],flush=True)
    json.dump(o,open('beans/ships.json','w'));print(os.path.getsize('beans/ships.json')//1024,'KB')
