"""Where everything stands in a room. A realm gives a dict R of functions that draw its own walls, throne, statue and so on.
The middle of the workshop and the training yard stays open: that is where players will craft and train."""
from rooms import *
from build import rack
def clothes(b,x,z,cs=('Cloth','White','Red','Leaf','Gold'),y=.40):   # clothes on a rail, and shoes
    cyl(b,'Gold',(x-.20,y,z),(x+.20,y,z),.008,7)
    for i,sl in enumerate(cs):c=V(x-.14+.070*i,y-.012,z);b.add(lambda p:sm(.012,cone(p,c,c-V(0,.045,0),.012,.034),cone(p,c-V(0,.045,0),c-V(0,.20+.02*(i%2),0),.032,.042)),c-V(.05,.28,.05),c+V(.05,.02,.05),sl,.0062,None,.3)
    [b.ball((x-.13+.085*i,.052,z+.035),(.022,.018,.036),'Bark',m=9) for i in range(4)]
def closet(b,x,z,R):   # an open wardrobe in the colors of the realm; R['top'] draws what is on it
    w,h=.25,.47;sl,tr=R['closet'];slab(b,sl,(x-w,0,z-.10),(x+w,.035,z+.10));slab(b,sl,(x-w,.03,z-.10),(x+w,h,z-.085));[slab(b,sl,(x+s*w-.016,.03,z-.10),(x+s*w+.016,h,z+.09)) for s in(-1,1)];[cyl(b,tr,(x+s*w,0,z+.095),(x+s*w,h,z+.095),.020,9) for s in(-1,1)];slab(b,tr,(x-w-.035,h,z-.11),(x+w+.035,h+.030,z+.125));clothes(b,x,z);R['top'](b,x,h+.030,z)
def fruitb(b,c,cs=('Red','Fruit','Leaf'),bowl='Gold'):c=V(*c);lathe(b,(bowl,),c,[(0,.028),(.008,.028),(.030,.052),(.034,.046),(.016,.010)],16);[b.ball(c+V(.024*C(a),.046,.024*S(a)),(.022,)*3,cs[i%len(cs)],m=9) for i,a in enumerate((0,2.1,4.2))]
def cups(b,c,n=2,sl='Gold'):c=V(*c);[lathe(b,(sl,),c+V(.045*(i-(n-1)/2),0,.03*(-1)**i),[(0,.018),(.008,.006),(.03,.006),(.036,.020),(.07,.023),(.066,.017)],12) for i in range(n)]
def tset(b,x,R,l=1):   # a long table with two stools
    s=1 if x>0 else -1;R['table'](b,x,.15,.115,.27);[R['stool'](b,x-s*.205,zz) for zz in(.0,.30)];fruitb(b,(x,.152,.05),bowl=R.get('bowl','Gold'));cups(b,(x,.152,.27),2,R.get('cup','Gold'))
def tooltable(b,R,l):
    R['table'](b,.60,-.875,.33,.12);hammer2(b,(.34,.180,-.86),(.45,.183,-.84),.9);[slab(b,('Gold','Iron','Cut')[i%3],(.47+.085*i-.030,.152+.0,-.90+.03*(i%2)),(.47+.085*i+.030,.172,-.86+.03*(i%2))) for i in range(1+l*2 if l<3 else 5)]
    slab(b,R['closet'][0],(.29,.335,-1.125),(.91,.605,-1.100))
    for i in range(5):
        q=.36+.12*i
        if i%2:cyl(b,'Wood',(q,.57,-1.08),(q,.42,-1.08),.009,6);slab(b,'Iron',(q-.030,.395,-1.095),(q+.030,.425,-1.065))
        else:fin(b,'Iron',(q,.56,-1.08),(q,.37,-1.08),.026,.006,(0,0,1),.4);cyl(b,'Red',(q,.53,-1.08),(q,.585,-1.08),.011,6);slab(b,'Gold',(q-.030,.522,-1.088),(q+.030,.534,-1.072))
def make(R):
    lt=R['light']
    def hall(l):
        b=Bag();R['shell'](b,'hall',l);rug(b,0,.22,.42+.09*l,.30+.05*l)
        for i in range(l):R['step'](b,i,l)
        R['throne'](b,.036*l,l);[R['flag'](b,s*.52,s) for s in(-1,1)];closet(b,-1.17,-1.00,R);tset(b,-.875,R);[lt(b,s*.36,-1.0) for s in(-1,1)];R['hall1'](b)
        if l>1:tset(b,.875,R);R['hall2'](b)
        if l>2:chest2(b,.74,-.96,1.15);[R['pillar'](b,s*.475,-.375) for s in(-1,1)];R['hall3'](b)
        return b
    def work(l):
        b=Bag();R['shell'](b,'work',l);rug(b,0,.30,.42,.30);R['forge'](b,-.95,-.90);turn(b,'Bark',(-.375,0,-.375),[(0,.085),(.03,.075),(.110,.070)],.0066,.003);cyl(b,'Cut',(-.375,.10,-.375),(-.375,.114,-.375),.068,18);anvil2(b,(-.39,.114,-.375),1.05);hammer2(b,(-.26,.02,-.30),(-.325,.24,-.345),1.15);tooltable(b,R,l);R['work1'](b)
        if l>1:shelf2(b,1.18,-1.07,.17,3,('Iron','Gold','Gem','Red'),R['closet'][0],.56);rack(b,(-.20,0,-1.06),4,'sword',w='Wood');R['work2'](b)
        if l>2:chest2(b,-1.22,.66,1.05);R['work3'](b)
        return b
    def market(l):
        b=Bag();R['shell'](b,'market',l);rug(b,0,.30,.50,.32);counter(b);[R.get('stand',stand2)(b,x,z) for x,z in STANDS];shelf2(b,-.86,-1.07,.20,3,R.get('goods'),R['closet'][0],.50,3);R['jar'](b,-1.32,-.76);crate2(b,(-1.10,0,-.86),.060,('Fruit','Red'),.3);lights(b,(-1.05,.735,-1.06),(0,.735,-1.06),R['bulbs'],.07,4,1.25);lights(b,(0,.735,-1.06),(1.05,.735,-1.06),R['bulbs'],.07,4,1.25)
        if l>1:shelf2(b,.86,-1.07,.20,3,R.get('goods'),R['closet'][0],.50,5);R['jar'](b,1.33,-.74);crate2(b,(1.12,0,-.86),.060,('Leaf','Gold'),-.2);R['sign'](b)
        if l>2:chest2(b,0,-.94,1.05);R['mid'](b,0,.30);[lt(b,s*1.36,.14) for s in(-1,1)]
        return b
    def yard(l):
        b=Bag();R['shell'](b,'yard',l);plate(b,'Sand',0,.05,.90,.62,2.6);ring=[V(np.sign(C(a))*abs(C(a))**.75*.92,.0,.05+np.sign(S(a))*abs(S(a))**.75*.63) for a in np.linspace(np.pi/2+.42,np.pi/2+2*np.pi-.42,29)]
        for q in ring[::4]:cyl(b,R['fence'][0],q,q+V(0,.15,0),.015,8);b.ball(q+V(0,.158,0),(.021,)*3,R['fence'][1],m=9)
        [cyl(b,R['fence'][2],p+V(0,.105,0),q+V(0,.105,0),.0085,5) for p,q in zip(ring[:-1],ring[1:])]
        k=Bag();rack(k,(0,0,0),3+l,'spear',w='Wood');k.L=[(v*1.45,*x) for v,*x in k.L];join(b,k,(-.80,0,-1.03));dummy(b,(-.55,.0,-.25),1.25,.3);target(b,(.80,.21,-.95),.150,(0,0,1));[R['shield'](b,z,i) for i,z in enumerate((-.35,.05))];R['yard1'](b)
        if l>1:dummy(b,(0,0,-.40),1.25,-.2);target(b,(.40,.21,-.95),.150,(0,0,1));R['yard2'](b)
        if l>2:dummy(b,(.55,0,-.25),1.25,.1);k=Bag();rack(k,(0,0,0),4,'sword',ax=(0,0,-1.),w='Wood');k.L=[(v*1.45,*x) for v,*x in k.L];join(b,k,(1.28,0,.50));R['yard3'](b)
        return b
    def mon(l):
        b=Bag();R['shell'](b,'mon',l);rug(b,0,.50,.36,.24);y=0
        for i in range(l):R['mstep'](b,i,y);y+=.050
        R['statue'](b,y,l);[R['ped'](b,x,z,(x>0)^(z>0)) for x in(-.95,.95) for z in((-.65,.10) if l>1 else (-.65,))];[R['flag'](b,s*.52,s) for s in(-1,1)];candles(b,[(C(a)*.58,-.375+S(a)*.58,.05+.035*(i%2)) for i,a in enumerate(np.arange(8)*.785+.39)] if l>2 else [(-.44,.08,.06),(.44,.08,.08)]);R['mon1'](b,l);return b
    return hall,work,market,yard,mon
def people(realm,N,name,ids,sk,hc,hair='Quiff'):   # the list for publish_rooms
    hall,work,market,yard,mon=people.f;me=lambda x,z,t,f='starter':(realm,f,hair,'Happy',sk,hc,x,0,z,t,.30)
    return [('hall',name,hall,N,[me(.05,.45,.4,ids[2])]),('work','Workshop',work,N,[me(-.10,.10,-.5)]),('market','Market',market,N,sellers(realm,ids)+[me(.0,.66,3.4)]),('yard','Training yard',yard,N,[me(.05,.25,-.9,ids[1])]),('mon','Monument',mon,N,[me(.30,.48,2.6,ids[0])])]
