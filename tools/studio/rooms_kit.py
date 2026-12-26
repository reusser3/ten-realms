"""Where everything stands in a room. A realm gives a dict R of functions that draw its own walls, throne, statue and so on.
The middle of the workshop and the training yard stays open: that is where players will craft and train."""
from rooms_shape import *
from build import rack
O0=(0,0,0);BACK=(0,-1.13,0);LEFT=lambda z:(-1.44,z,np.pi/2);RIGHT=lambda z:(1.44,z,-np.pi/2)
def clothes(b,x,z,cs=('Cloth','White','Red','Leaf','Gold'),y=.40):   # clothes on a rail, and shoes
    cyl(b,'Gold',(x-.20,y,z),(x+.20,y,z),.008,7)
    for i,sl in enumerate(cs):c=V(x-.14+.070*i,y-.012,z);lathe(b,(sl,),c-V(0,.20+.02*(i%2),0),[(0,.040),(.10,.034),(.155,.033),(.185,.020),(.20,.006)],9)
    [b.ball((x-.13+.085*i,.052,z+.035),(.022,.018,.036),'Bark',m=8) for i in range(4)]
def closet(b,R):   # an open wardrobe in the colors of the realm; R['top'] draws what is on it
    x,z,w,h=0,0,.25,.47;sl,tr=R['closet'];slab(b,sl,(x-w,0,z-.10),(x+w,.035,z+.10));slab(b,sl,(x-w,.03,z-.10),(x+w,h,z-.085));[slab(b,sl,(x+s*w-.016,.03,z-.10),(x+s*w+.016,h,z+.09)) for s in(-1,1)];[cyl(b,tr,(x+s*w,0,z+.095),(x+s*w,h,z+.095),.020,9) for s in(-1,1)];slab(b,tr,(x-w-.035,h,z-.11),(x+w+.035,h+.030,z+.125));clothes(b,x,z);R['top'](b,x,h+.030,z)
def bed(b,R,l):   # the head is at the wall; R['head'] draws what stands behind the pillow
    sl,tr=R['closet'];w=.185+.012*l;L=.66;slab(b,sl,(-w,.045,.03),(w,.085,L));[cyl(b,tr,(s*w,0,z),(s*w,.13 if z>.1 else .10,z),.019,8) for s in(-1,1) for z in(.05,L-.01)];[b.ball((s*w,.142,L-.01),(.024,)*3,'Gold',m=9) for s in(-1,1)];slab(b,tr,(-w,.08,L-.022),(w,.125,L-.002))
    b.add(lambda p:boxy(p,(0,.105,.35),(w-.012,.040,.30),6),(-w,.06,.03),(w,.15,.67),'White',.0125,None,.35);b.add(lambda p:boxy(p,(0,.112,.445),(w+.004,.046,.215),6),(-w-.02,.05,.21),(w+.02,.17,.68),R.get('sheet','Cloth'),.0125,None,.35);slab(b,'Cloth2',(-w-.003,.1,.235),(w+.003,.161,.285));[b.ball((s*.075 if l>1 else 0,.155,.125),(.070 if l>1 else .10,.030,.052),'White' if s<0 else 'Cloth2',m=13) for s in((-1,1) if l>1 else (-1,))]
    R['head'](b,w,l)
    if l>2:slab(b,sl,(w+.05,0,.06),(w+.17,.12,.18));slab(b,tr,(w+.04,.12,.05),(w+.18,.135,.19));cyl(b,'White',(w+.11,.135,.12),(w+.11,.19,.12),.014,8);fire(b,'Fire',(w+.11,.19,.12),(w+.11,.235,.12),.010,g=.0050)
def fruitb(b,c,cs=('Red','Fruit','Leaf'),bowl='Gold'):c=V(*c);lathe(b,(bowl,),c,[(0,.028),(.008,.028),(.030,.052),(.034,.046),(.016,.010)],16);[b.ball(c+V(.024*C(a),.046,.024*S(a)),(.022,)*3,cs[i%len(cs)],m=9) for i,a in enumerate((0,2.1,4.2))]
def cups(b,c,n=2,sl='Gold'):c=V(*c);[lathe(b,(sl,),c+V(.045*(i-(n-1)/2),0,.03*(-1)**i),[(0,.018),(.008,.006),(.03,.006),(.036,.020),(.07,.023),(.066,.017)],12) for i in range(n)]
def tset(b,R):   # a long table with two stools, drawn at the left wall
    x=-.875;R['table'](b,x,.15,.115,.27);[R['stool'](b,x+.205,zz) for zz in(.0,.30)];fruitb(b,(x,.152,.05),bowl=R.get('bowl','Gold'));cups(b,(x,.152,.27),2,R.get('cup','Gold'))
def tooltable(b,R,l):   # the wall is at z 0
    x,z=0,.255;R['table'](b,x,z,.33,.12);hammer2(b,(-.26,.180,z+.015),(-.15,.183,z+.035),.9);[slab(b,('Gold','Iron','Cut')[i%3],(-.13+.085*i-.030,.152,z-.02+.03*(i%2)),(-.13+.085*i+.030,.172,z+.02+.03*(i%2))) for i in range(1+l*2 if l<3 else 5)]
    slab(b,R['closet'][0],(-.31,.335,.02),(.31,.605,.045))
    for i in range(5):
        q=-.24+.12*i
        if i%2:cyl(b,'Wood',(q,.57,.06),(q,.42,.06),.009,6);slab(b,'Iron',(q-.030,.395,.045),(q+.030,.425,.075))
        else:fin(b,'Iron',(q,.56,.06),(q,.37,.06),.026,.006,(0,0,1),.4);cyl(b,'Red',(q,.53,.06),(q,.585,.06),.011,6);slab(b,'Gold',(q-.030,.522,.052),(q+.030,.534,.068))
def spots(r,k):   # where things go along the wall in every shape of room
    w=r.w
    if r.kind=='round':
        c=r.L-.13;return dict(closet=-1.27,bed=1.27,t=1.95,deco=-.80,chest=.80,h3=c-.33,flag=.62,win=dict(hall=(1.92,),work=(0,),market=(.62,1.95),yard=(),mon=(1.27,1.92))[k],forge=-.90,tools=.90,rack=0,shelf=1.62,logs=2.15,pots=-1.55,w2=-2.10,chest3=-2.62,w3=2.68,ms=.80,jar=1.36,crate=1.68,stands=(1.0,.42,1.05,-.14),yr=-.70,tg=(.42,.84),sh=(1.42,1.78),y2=-1.52,y3=-2.18,sw=2.42,ped=(.92,-.62,.98,.08),m1=2.3,plant=c,post=(.30,.95,1.6,2.25,2.9))
    if r.kind=='boat':
        c=r.L-.13;return dict(closet=-1.30,bed=1.30,t=2.12,deco=-.80,chest=.80,h3=c-.40,flag=.66,win=dict(hall=(2.05,),work=(.55,1.3),market=(.50,2.0),yard=(),mon=(1.4,2.1))[k],forge=-1.10,tools=1.10,rack=-.36,shelf=1.72,logs=2.30,pots=-1.75,w2=-2.25,chest3=-2.75,w3=2.75,ms=.98,jar=1.62,crate=1.90,stands=(.98,.45,1.02,-.12),yr=-.75,tg=(.42,.84),sh=(1.5,1.9),y2=-1.6,y3=-2.3,sw=2.5,ped=(.86,-.50,.94,.20),m1=2.4,plant=c,post=(.80,1.62,2.42))
    c=r.L-.13
    if r.kind=='bays':m=r.bay;e=r.bend;return dict(closet=-m,bed=m,t=e+.62,deco=-(e+.12) if e+.1<r.L else -.6,chest=.60,h3=c-.30,flag=.52,win=dict(hall=(e+.62,),work=(e+.75,),market=(.50,e+.6),yard=(),mon=(m,e+.6))[k],forge=-m,tools=.32,rack=-.40,shelf=m,logs=e+.25,pots=-(e+.12),w2=-(e+.55),chest3=-(e+1.0),w3=e+.80,ms=.62,jar=m,crate=e+.1,stands=(1.0,.45,1.02,-.12),yr=-.60,tg=(.40,.82),sh=(m-.2,m+.25),y2=-(e+.2),y3=-(e+.8),sw=e+.7,ped=(.90,-.55,.92,.15),m1=m,plant=c,post=(r.bay-(r.bend-r.bay),e))
    long_=w<1.2;wide=w>1.45;return dict(closet=-(w+.42) if long_ else -(w-.30),bed=(w+.36) if long_ else (w-.25),t=(w+1.22) if long_ else w+1.02,deco=-(w-.22) if long_ else -(w+.32),chest=(w-.20) if long_ else (w+.30 if w<1.3 else .68),h3=c-.36,flag=.62,win=dict(hall=(w+1.22,) if long_ else (w+1.02,),work=(0,w+1.3),market=(.62,w+.6),yard=(),mon=(.98 if w>1.25 else w+.4,w+1.0))[k],forge=-(w-.36),tools=(w+.60) if long_ else (w-.42),rack=0,shelf=(w-.30) if long_ else w+.30,logs=w+1.22 if long_ else w+.82,pots=-(w+.32),w2=-(w+.85),chest3=-(w+1.38),w3=min(c-.3,w+1.80 if long_ else w+1.40),ms=.86 if wide else .72,jar=w-.16 if not long_ else w+.18,crate=w+.20 if not long_ else w+.42,stands=(w-.26,.45,w-.26,-.15) if not wide else (w-.30,.36,w-.30,-.24),yr=-.78,tg=(.45,.90),sh=(w+.42,w+.80),y2=-(w+.40),y3=-(w+1.05),sw=w+1.42,ped=(min(.95,w-.2),-.62,min(.98,w-.2),.12),m1=w+.34,plant=c,post=(.30,w,w+.75,w+1.5))
def make(R):
    lt=R['light'];cl=R['closet'][0]
    def begin(b,k,l):
        sh=dict(R['shape'][k]);kind=sh.pop('kind');r=Room(kind,**sh)
        if kind=='bays':t=[i for i,a in enumerate(r.turns) if a>.3 and i>=len(r.half)-1];r.bend=r.S[t[1]-len(r.half)+1];r.bay=(r.S[t[0]-len(r.half)+1]+r.bend)/2
        R['shell'](b,r,k,l);s=spots(r,k);s.update(R.get('spots',{}).get(k,{}));REC.clear();REC.update(outline=[[round(float(p[0]),3),round(float(p[1]),3)] for p in r.floor],cut=r.cut)
        [put(b,drawn(R['win'],k),O0,r.at(g*q)) for q in s['win'] for g in((-1,1) if q else (1,)) if q<r.L-.1];[put(b,drawn(R['plant']),O0,r.at(g*s['plant'],.13)) for g in(-1,1)];return r,s
    def rack2(n,kind):k=Bag();rack(k,(0,0,.075),n,kind,w='Wood');k.L=[(v*1.45,*x) for v,*x in k.L];return k
    def hall(l):
        b=Bag();r,s=begin(b,'hall',l);zb=r.back+R.get('deep',{}).get('hall',0);T=(0,zb,0);rug(b,0,max(.22,zb+1.40),.42+.06*l if r.w>1.2 else .40+.03*l,.30+.05*l)
        for i in range(l):put(b,drawn(R['step'],i,l),BACK,T)
        put(b,drawn(R['throne'],.036*l,l),BACK,T);[put(b,drawn(R['flag'],0,g),BACK,r.at(g*s['flag'],r.lean*.8)) for g in(-1,1)];put(b,drawn(closet,R),O0,r.at(s['closet'],.14));put(b,drawn(bed,R,l),O0,r.at(s['bed'],.02));put(b,drawn(tset,R),(-1.44,.15,np.pi/2),r.at(-s['t'],-.10));[lt(b,g*.40,zb+.16) for g in(-1,1)];put(b,drawn(R['hall1']),(1.15,-1.13,0),r.at(s['deco']))
        if 'guard' in R and l>1:[put(b,drawn(R['guard']),O0,(g*.30,zb+.86,0)) for g in(-1,1)]
        if l>1:put(b,drawn(tset,R),(-1.44,.15,np.pi/2),r.at(s['t'],-.10));put(b,drawn(R['hall2']),BACK,r.at(0))
        if l>2:put(b,drawn(chest2,0,0,1.10),O0,r.at(s['chest'],.17));[R['pillar'](b,g*.52,zb+.78) for g in(-1,1)];[put(b,drawn(R['hall3']),O0,r.at(g*s['h3'],.15)) for g in(-1,1)]
        REC.update(throne=[0,round(zb+.36,3),round(.036*l+.14,3)],bed=[round(float(q),3) for q in r.at(s['bed'],.36)],closet=[round(float(q),3) for q in r.at(s['closet'],.14)]);return b
    def work(l):
        b=Bag();r,s=begin(b,'work',l);rug(b,0,.32,.40,.28);put(b,drawn(R['forge'],0,0),O0,r.at(s['forge'],.25));q=Bag();turn(q,'Bark',(-.375,0,-.375),[(0,.085),(.03,.075),(.110,.070)],.0066,.003);cyl(q,'Cut',(-.375,.10,-.375),(-.375,.114,-.375),.068,18);anvil2(q,(-.39,.114,-.375),1.05);hammer2(q,(-.26,.02,-.30),(-.325,.24,-.345),1.15);put(b,q,(-.375,-.375,0),(-.36,-.34,0));put(b,drawn(tooltable,R,l),O0,r.at(s['tools']));L,G=sides(drawn(R['work1']));put(b,L,LEFT(-.45),r.at(s['pots']));put(b,G,RIGHT(-.62),r.at(s['logs']))
        if l>1:put(b,drawn(shelf2,0,0,.17,3,('Iron','Gold','Gem','Red'),cl,.56),O0,r.at(s['shelf'],.075));put(b,drawn(lambda q:rack(q,(0,0,0),4,'sword',w='Wood')),O0,r.at(s['rack'],.09));put(b,drawn(R['work2']),RIGHT(.12),r.at(s['w2']))
        if l>2:put(b,drawn(chest2,0,0,1.05),O0,r.at(s['chest3'],.17));put(b,drawn(R['work3']),RIGHT(.64),r.at(s['w3']))
        return b
    def market(l):
        b=Bag();r,s=begin(b,'market',l);rug(b,0,.30,.50,.32);counter(b);a,c,d,e=s['stands'];st=[(-a,c),(-d,e),(d,e),(a,c)];[R.get('stand',stand2)(b,x,z) for x,z in st];REC.update(stands=[[round(x,3),round(z,3)] for x,z in st]);put(b,drawn(shelf2,0,0,.20,3,R.get('goods'),cl,.50,3),O0,r.at(-s['ms'],.075));put(b,drawn(R['jar'],0,0),O0,r.at(-s['jar'],.13));put(b,drawn(lambda q:crate2(q,(0,0,0),.060,('Fruit','Red'))),O0,r.at(-s['crate'],.12))
        for g in(-1,1):
            P=[r.at(g*q,.06) for q in(0,.45,.9)];Y=min(.735,r.hat(.9)-.06);[lights(b,(p[0],Y,p[1]),(q[0],Y,q[1]),R['bulbs'],.05,3,1.25) for p,q in zip(P[:-1],P[1:])]
        if l>1:put(b,drawn(shelf2,0,0,.20,3,R.get('goods'),cl,.50,5),O0,r.at(s['ms'],.075));put(b,drawn(R['jar'],0,0),O0,r.at(s['jar'],.13));put(b,drawn(lambda q:crate2(q,(0,0,0),.060,('Leaf','Gold'))),O0,r.at(s['crate'],.12));put(b,drawn(R['sign']),BACK,r.at(0,R.get('deep',{}).get('market',0)))
        if l>2:put(b,drawn(chest2,0,0,1.05),O0,(0,r.back+R.get('deep',{}).get('market',0)+.18,0));R['mid'](b,0,.30);[put(b,drawn(lt,0,0),O0,r.at(g*(s['plant']-.28),.10)) for g in(-1,1)]
        return b
    def yard(l):
        b=Bag();r,s=begin(b,'yard',l);plate(b,'Sand',0,.08,.88,.62,2.5);ring=[V(np.sign(C(a))*abs(C(a))**.8*.90,.0,.08+np.sign(S(a))*abs(S(a))**.8*.63) for a in np.linspace(np.pi/2+.42,np.pi/2+2*np.pi-.42,29)]
        for q in ring[::4]:cyl(b,R['fence'][0],q,q+V(0,.15,0),.015,8);b.ball(q+V(0,.158,0),(.021,)*3,R['fence'][1],m=9)
        [cyl(b,R['fence'][2],p+V(0,.105,0),q+V(0,.105,0),.0085,5) for p,q in zip(ring[:-1],ring[1:])]
        put(b,rack2(3+l,'spear'),O0,r.at(s['yr']));dummy(b,(-.52,.0,-.20),1.25,.3);put(b,drawn(target,(0,.21,0),.140,(0,0,1)),O0,r.at(s['tg'][1],.17));[put(b,drawn(R['shield'],0,i),RIGHT(0),r.at(q)) for i,q in enumerate(s['sh'])];put(b,drawn(R['yard1']),BACK,r.at(0))
        if l>1:dummy(b,(0,0,-.33),1.25,-.2);put(b,drawn(target,(0,.21,0),.140,(0,0,1)),O0,r.at(s['tg'][0],.17));put(b,drawn(R['yard2']),LEFT(.06),r.at(s['y2']))
        if l>2:dummy(b,(.52,0,-.20),1.25,.1);put(b,rack2(4,'sword'),O0,r.at(s['sw']));put(b,drawn(R['yard3']),LEFT(.5),r.at(s['y3']))
        return b
    def mon(l):
        b=Bag();r,s=begin(b,'mon',l);rug(b,0,.54,.36,.24);y=0
        for i in range(l):R['mstep'](b,i,y);y+=.050
        R['statue'](b,y,l);a,c,d,e=s['ped'];[R['ped'](b,g*x,z,(g>0)^(z>0)) for x,z in(((a,c),(d,e)) if l>1 else ((a,c),)) for g in(-1,1)];[put(b,drawn(R['flag'],0,g),BACK,r.at(g*s['flag'],r.lean*.8)) for g in(-1,1)];candles(b,[(C(q)*.58,-.375+S(q)*.58,.05+.035*(i%2)) for i,q in enumerate(np.arange(8)*.785+.39)] if l>2 else [(-.44,.10,.06),(.44,.10,.08)])
        if l>2:q=Bag();R['mon1'](q,l);q.L and [put(b,g2,(g*1.30,-1.05,-g*np.pi/4),r.at(g*s['m1'])) for g,g2 in zip((-1,1),sides(q))]
        return b
    return hall,work,market,yard,mon
REC={}
def standard(b,r,st):   # walls and floor in the colors st of a realm
    r.ground(b,st['floor'],st.get('gap','Gap'),st.get('side','Trim'));r.walls(b,st['wall'],st.get('outer'));e,er=st['edge'];r.tube(b,e,er);st.get('base') and r.tube(b,st['base'],.020,.010,.020,6)
    if st.get('dado'):d,t,h=st['dado'];r.strip(b,d,.0,h,.008);r.strip(b,t,h,h+.016,.016)
    if st.get('band'):d,y0,y1=st['band'];r.strip(b,d,y0,y1,.010)
    if st.get('post'):
        k=getattr(r,'posts',None) or spots(r,'hall')['post']
        [put(b,drawn(st['post'],r.hat(g*q)),O0,r.at(g*min(q,r.L-.03))) for q in k if q<r.L+.05 for g in((-1,1) if q else (1,))]
def people(realm,N,name,ids,sk,hc,hair='Quiff'):   # the list for publish_rooms
    hall,work,market,yard,mon=people.f;me=lambda x,z,t,f='starter':(realm,f,hair,'Happy',sk,hc,x,0,z,t,.30)
    return [('hall',name,hall,N,[me(.05,.50,.4,ids[2])]),('work','Workshop',work,N,[me(-.10,.20,-.5)]),('market','Market',market,N,lambda:[(realm,i,'Bald','Smirk','#c9a77c','#1f1712',x,.083,z,.45 if x<0 else -.45,.29) for i,(x,z) in zip(ids,REC['stands'])]+[me(.0,.66,3.4)]),('yard','Training yard',yard,N,[me(.05,.25,-.9,ids[1])]),('mon','Monument',mon,N,[me(.30,.52,2.6,ids[0])])]
