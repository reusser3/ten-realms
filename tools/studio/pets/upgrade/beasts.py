"""The two heavy ones, heroic: woolly mammoth (Viking) and ember rhino (Volcano). python3 beasts.py <folder> [mammoth|rhino]"""
from plume import *
def leg(p,n,par,X,z,top,knee,foot,r,col,bend,fz=0):
    """A pillar with a joint in the middle. bend: which way the knee points"""
    a,b,c=A(X,top,z),A(X*1.02,knee,z+bend),A(X*1.02,foot,z+fz);p.bone(n,par,tuple(a),True);p.bone(n+'2',n,tuple(b),True);p.bone(n+'3',n+'2',tuple(c),True);p.c(tuple(a),tuple(b),r[0],r[1],col,n,k=.07);p.c(tuple(b),tuple(c),r[1],r[2],col,n+'2',k=.05);p.c(tuple(c),(c[0],.075,c[2]+.01),r[2],r[2]*1.06,col,n+'3',k=.04);return a,b,c
MAM=dict(Main='#7d5847',Dark='#5a3d31',Fur='#4a2a1a',Fur2='#6e4024',Fur3='#96602f',Tusk='#fff0cf',Tusk2='#d9b987',Iron='#5b6978',Iron2='#8796a6',Gold='#e9b53a',Cloth='#a02c2a',Cloth2='#24476e',Nail='#e8d5b4',Inner='#c98a78',Mouth='#8e3a3a',Lid='#6b4a3b',Ice='#8fdcff',Ice2='#d8f6ff')
def mammoth():
    p=Plume(0);B=p.bone;p.soft=.045;G=1-.45*p.AGE;B('body','root',(0,.92,-.12));B('chest','body',(0,1.0,.14));B('neck','chest',(0,1.16,.40));hc=A(0,1.40,.70);B('head','neck',tuple(hc-A(0,.02,.12)));B('tail','body',(0,1.02,-.62));B('tip','tail',(0,.80,-.70))
    # a high hump over the shoulders and a back that slopes down
    p.e((0,1.04,.20),(.330,.385,.320),'Main','chest',k=.14);p.e((0,.94,-.12),(.310,.325,.36),'Main','body',k=.14);p.e((0,.88,-.38),(.285,.300,.260),'Main','body',k=.12);p.e((0,1.32,.18),(.19,.21,.23),'Main','chest',k=.14);p.c((0,1.16,.34),tuple(hc-A(0,.02,.08)),.25,.205,'Main','neck',k=.12)
    p.e(tuple(hc),(.215,.215,.215),'Main','head',k=.08);p.e(tuple(hc+A(0,.200,-.04)),(.165,.165,.165),'Main','head',k=.09);p.e(tuple(hc+A(.115,-.135,.10)),(.080,.090,.105),'Main','head',k=.05);p.e(tuple(hc+A(.110,.075,.135)),(.075,.036,.060),'Main','head',k=.04)
    for n,par,z,bd in(('f','chest',.335,-.035),('b','body',-.40,.045)):
        a,k_,c=leg(p,n,par,.215,z,.76,.44,.17,(.150,.128,.118),'Main',bd,.005);p.e((c[0],.070,c[2]+.035),(.150,.074,.160),'Main',n+'3',k=.03)
        for x in(-.090,-.032,.032,.090):p.stud((c[0]+x*.9,.052,c[2]+.04),(x*6,-.05,1),(.036,.036,.016),'Nail',n+'3',.3)
        # wool like a wide trouser leg
        for r,(y,l,rr,cc) in enumerate(((.60,.25,.062,'Fur'),(.51,.24,.058,'Fur2'),(.42,.21,.052,'Fur3'))):
            for i in range(8):t=(i+.5*(r%2))/8*2*np.pi;d=A(np.sin(t),0,np.cos(t));p.lock(A(a[0],y,z+bd*.6)+d*(.105+.012*r),d*.16+A(0,-1,0),l,rr,cc,n if r<1 else n+'2',g='cuff',droop=0,m=True)
    p.gh['cuff']=.0225
    # trunk: five parts, with rings
    T=[hc+A(0,-.03,.16),hc+A(0,-.24,.33),hc+A(0,-.50,.39),hc+A(0,-.76,.42),hc+A(0,-.94,.50),hc+A(0,-.95,.66)];rr=[.125,.108,.090,.074,.062,.052];Q=spline(T,6);R=np.interp(np.arange(len(Q))/6,range(6),rr)
    for i in range(5):B(f't{i+1}','head' if i==0 else f't{i}',tuple(T[i]));p.t([tuple(q) for q in Q[6*i:6*i+7:3]],list(R[6*i:6*i+7:3]),'Main',f't{i+1}',k=.04 if i else .08,m=False,n=3)
    for i in range(3,30,2):
        z=U(Q[min(i+1,30)]-Q[i-1]);f=U(np.cross((1,0,0),z));f=f if f[2]>0 or f[1]>0 else -f;c=Q[i];P0=[c+(A(1,0,0)*np.sin(a)+f*np.cos(a))*R[i]*1.005 for a in np.linspace(-1.35,1.35,9)];p.spike(P0,[.004,.008,.0095,.0105,.011,.0105,.0095,.008,.004],'Dark',f't{min(5,i//6+1)}',n=4,mirror=False,base=.95,keep=True)
    p.e(tuple(T[5]+A(0,.030,.012)),(.030,.030,.028),'Main','t5',k=.02);p.stud(tuple(T[5]),(0,.1,1),(.032,.026,.006),'Mouth','t5',.3)
    B('jaw','head',tuple(hc+A(0,-.17,.06)));p.t([tuple(hc+A(0,-.20,.06)),tuple(hc+A(0,-.275,.20))],[.085,.050],'Main','jaw','jaw',.02,m=False);p.gh['jaw']=.014;p.e(tuple(hc+A(0,-.185,.15)),(.060,.030,.10),'Mouth','jaw','jaw',.004)
    # huge tusks with forged bands
    o=hc+A(.125,-.17,.14);C_=spline([o]+[o+(hc+A(*q)-o)*G for q in((.225,-.42,.27),(.340,-.64,.52),(.365,-.64,.84),(.260,-.42,1.08),(.100,-.14,1.12))],5);R_=np.interp(np.linspace(0,1,len(C_)),[0,.5,.8,1],[.072,.060,.038,.003])*(1-.30*p.AGE);p.spike(list(C_),list(R_),'Tusk','head',n=10,base=.85,keep=True)
    for i,w,cc in((4,.030,'Iron'),(5,.010,'Gold'),(7,.014,'Gold'),(14,.030,'Iron'),(15,.010,'Gold')):z=U(C_[i+1]-C_[i-1]);w*=1-.4*p.AGE;p.spike([C_[i]-z*w,C_[i]-z*w*.9,C_[i]+z*w*.9,C_[i]+z*w],[R_[i]*.9,R_[i]*1.18,R_[i]*1.16,R_[i]*.9],cc,'head',n=10,base=.95,keep=True)
    p.eyelid(hc,(.84,.06,.62),.031,.035,brow='Fur',h=1.7,fierce=1.5)
    eb=hc+A(.205,.055,-.075);B('ear','head',tuple(eb),True);p.e(tuple(eb+A(.085,-.060,-.03)),(.110,.140,.030),'Main','ear','ear',.02,(0,30,-20));p.gh['ear']=.015;p.paint(tuple(eb+A(.100,-.060,-.005)),(.078,.105,.040),'Inner',(0,30,-20),g='ear')
    # the great coat of wool: a thick mantle, and rows of heavy locks that hang from it, dark below and lighter at the top
    hem=lambda q:.98-.14*np.cos(q[...,2]*3.2)-.05*np.sin(q[...,2]*21);p.armor('mantle',('chest','body'),slab(-.74,.44,hem,.05),lambda q:.036,'Fur2','body',gh=.022)
    p.pr[-1].bone='body';M=p.pr.pop();zm=lambda q,a,b_:np.maximum(M.f(q),abs(q[...,2]-(a+b_)/2)-abs(b_-a)/2)
    p.add(lambda q:zm(q,.10,.50).astype(q.dtype),A(M.lo[0],M.lo[1],.06),A(M.hi[0],M.hi[1],.54),'Fur2','chest','mantle',.004,True);p.add(lambda q:zm(q,-.80,.10).astype(q.dtype),A(M.lo[0],M.lo[1],-.84),A(M.hi[0],M.hi[1],.14),'Fur2','body','mantle',.004,True)
    bn=lambda z:'chest' if z>.09 else 'body'
    for r,(a,l,w,cc,dz) in enumerate(((1.62,.34,.070,'Fur',0),(1.36,.32,.070,'Fur2',.5),(1.06,.30,.068,'Fur3',0),(.74,.27,.064,'Fur2',.5))):
        for i in range(9):
            z=-.58+.118*(i+dz)
            if z>.44:continue
            y=np.interp(z,[-.6,0,.4],[.90,.98,1.10]);P0,n0=p.on((0,y,z),(np.sin(a),np.cos(a),-.30 if i==0 else 0));p.lock(P0-n0*.012,U(A(0,-1,-.16+.05*(i%3)))+n0*.20,l*(1+.12*((i*7)%3-1)),w,('Fur','Fur2','Fur3')[(r+i)%3] if r in(1,2) else cc,bn(z),droop=.2)
    for i in range(3):
        for r in range(3):t=(i*.62+.31*(r%2));P0,n0=p.on((0,1.12-.10*r,.42),(np.sin(t),-.25-.12*r,np.cos(t)));p.lock(P0-n0*.01,A(0,-1,.05)+n0*.25,.27-.02*r,.062,('Fur3','Fur2','Fur')[r],'neck' if r<1 else 'chest',droop=.1,m=t>.01)
    for i in range(7):z=.40-.155*i;P0,n0=p.on((0,1.0,z),(0,1,-.3 if i>5 else 0));p.lock(P0-n0*.02,A(0,.62,-1),.20*G+.03,.066,('Fur3','Fur2')[i%2],bn(z),droop=.5,m=False)
    p.gh['fur']=.0225
    # hair: swept back over the head, with a beard and two long braids in golden rings
    for i,(x,y,z,dx,dy,dz_,l,w) in enumerate(((0,.33,.10,0,1,.25,.20,.058),(.065,.33,.08,.45,1,.1,.20,.054),(0,.35,.0,0,1,-.35,.27,.062),(.080,.32,-.01,.55,.85,-.4,.25,.058),(0,.33,-.10,0,.8,-.8,.29,.062),(.085,.29,-.10,.6,.55,-.8,.27,.058),(.135,.23,-.03,.9,.25,-.5,.23,.052),(.05,.22,-.19,.3,.2,-1,.27,.058),(.130,.15,-.14,.8,-.15,-.8,.25,.054),(0,.30,.155,0,.35,1,.13,.044),(.060,.285,.150,.4,.2,1,.13,.040))):p.lock(hc+A(x,y-.02,z),(dx,dy,dz_),l*(1-.25*p.AGE),w,('Fur2','Fur3','Fur')[i%3],'head',g='hair',droop=.9,m=x>0)
    for i,(x,y,z) in enumerate(((.185,-.02,-.02),(.175,-.12,.0),(.145,-.21,.03))):p.lock(hc+A(x,y,z),(.25,-1,-.25),.22,.052,('Fur2','Fur','Fur2')[i],'head',g='hair',droop=.1)
    p.gh['hair']=.016
    q0=hc+A(.205,-.055,.055)
    for i in range(7):c=q0+A(.030*np.sin(i*1.1)+.012*i,-.066*i,.012*np.cos(i*1.6));p.orb(c,(.043-.0025*i,.046,.040-.0025*i),('Fur3','Fur2')[i%2],'head',n=8,shade=.96)
    for i in(2,5):c=q0+A(.030*np.sin(i*1.1)+.012*i,-.066*i-.033,0);p.spike([c+A(0,.016,0),c+A(0,.015,0),c-A(0,.015,0),c-A(0,.016,0)],[.030,.050,.050,.030],'Gold','head',n=9,base=1.,keep=True)
    c=q0+A(.030*np.sin(7*1.1)+.085,-.066*7,0);p.spike([c+A(0,.03,0),c-A(0,.03,0),c-A(.004,.12,0)],[.034,.030,.002],'Fur2','head',n=8,keep=True)
    if p.AGE<1:
        # forged brow plate, and a saddle cloth with golden trim over the back
        zb=lambda q:np.maximum(np.maximum(abs(q[...,0])-.105-.25*np.maximum(0,q[...,1]-hc[1]-.10),(hc[1]+.055)-q[...,1]+.55*q[...,0]),q[...,1]-hc[1]-.265+.35*q[...,0]);p.armor('brow',('head',),lambda q:np.maximum(zb(q),hc[2]+.02-q[...,2]),lambda q:.026,'Iron','head',rim='Gold',rimw=.018,gh=.0125,lo=(-.25,hc[1]-.02,hc[2]),hi=(.25,hc[1]+.34,hc[2]+.34));P0,n0=p.on(tuple(hc+A(0,.06,0)),(0,.42,1));p.orb(P0+n0*.034,(.030,.034,.018),'Ice','head',mirror=False,n=10)
        zc=slab(-.30,.13,lambda q:.905+.03*np.cos(q[...,2]*14),.03);p.armor('cloth',('chest','body'),zc,lambda q:.092-.10*np.clip(1.15-q[...,1],0,.22),'Cloth','body',rim='Gold',rimw=.026,gh=.0185);p.paintf(lambda v:np.maximum(abs(v[:,2]+.085)-.055,-9),'Cloth2',g='cloth',only=['Cloth'])
        for z in(-.20,.03):
            for y in(1.02,1.12):P0,n0=p.on((0,y-.05,z),(1,.25,0),'cloth');p.orb(P0+n0*.004,(.013,.020,.020),'Gold','body',n=8)
    # ice grows on its shoulders
    for x,z,dx,dz_,l,w in((.13,.26,.35,.2,.17,.038),(.19,.17,.6,0,.14,.032),(.09,.13,.2,-.2,.21,.042),(.22,.29,.8,.3,.11,.028),(.05,.32,.1,.5,.13,.030)):P0,n0=p.on((x*.6,1.20,z),(dx,1,dz_*.3));d=U(n0+A(dx*.4,.3,dz_));p.spike([P0-n0*.02,P0+d*l*.72,P0+d*l],[w*.8,w,.001],'Ice','chest',n=5,tip='Ice2',base=.95)
    p.c((0,1.00,-.60),(0,.80,-.71),.045,.034,'Main','tail',k=.04);p.c((0,.80,-.71),(0,.62,-.70),.034,.028,'Main','tip',k=.03)
    for i in range(6):a=i/6*2*np.pi;p.lock((np.sin(a)*.018,.665,-.70+np.cos(a)*.018),(np.sin(a)*.3,-1,np.cos(a)*.3),.24,.040,('Fur','Fur2')[i%2],'tip',g='tuft',droop=0,m=False)
    p.gh['tuft']=.016;p.seat=(-.05,0);return p
RHI=dict(Main='#4a3a3a',Dark='#2e2528',Plate='#39343f',Plate2='#4b4553',Edge='#8d8798',Rivet='#d9a441',Lava='#ff5a14',Fire='#ffc62a',Core='#ffe98a',Gold='#ffc83d',Horn='#26212b',Nail='#1f1b22',Inner='#ff7a2a',Mouth='#c23a16',Lid='#39343f')
def rhino():
    p=Plume(0);B=p.bone;p.soft=.045;B('body','root',(0,.80,-.12));B('chest','body',(0,.84,.14));B('neck','chest',(0,.94,.40));hc=A(0,.96,.78);B('head','neck',tuple(hc-A(0,-.02,.14)));B('tail','body',(0,.96,-.64));B('tip','tail',(0,.74,-.76))
    p.e((0,.86,.20),(.335,.350,.310),'Main','chest',k=.12);p.e((0,.78,-.12),(.305,.300,.36),'Main','body',k=.12);p.e((0,.80,-.40),(.305,.315,.265),'Main','body',k=.12);p.e((0,1.08,.22),(.21,.19,.22),'Main','chest',k=.14);p.c((0,.95,.34),tuple(hc-A(0,0,.10)),.255,.190,'Main','neck',k=.12)
    p.e(tuple(hc),(.178,.172,.235),'Main','head',k=.08);p.e(tuple(hc+A(0,-.045,.205)),(.138,.118,.165),'Main','head',k=.08);p.e(tuple(hc+A(.105,.045,.05)),(.062,.048,.105),'Main','head',k=.05);p.stud(tuple(hc+A(0,-.03,.25)),(.62,.30,1),(.024,.019,.008),'Lava','head',.25)
    B('jaw','head',tuple(hc+A(0,-.10,.02)));p.t([tuple(hc+A(0,-.125,.03)),tuple(hc+A(0,-.155,.18)),tuple(hc+A(0,-.140,.300))],[.095,.078,.050],'Dark','jaw','jaw',.02,m=False);p.gh['jaw']=.014;p.e(tuple(hc+A(0,-.090,.19)),(.080,.026,.125),'Lava','jaw','jaw',.004)
    p.eyelid(hc,(.90,.26,.42),.032,.034,iris='Fire',brow='Plate2',h=1.8,fierce=1.9)
    L={}
    for n,par,z,bd in(('f','chest',.335,-.035),('b','body',-.40,.045)):
        L[n]=leg(p,n,par,.215,z,.66,.38,.15,(.150,.122,.105),'Main',bd,.005);c=L[n][2];p.e((c[0],.062,c[2]+.03),(.130,.064,.140),'Dark',n+'3',k=.03)
        for x in(-.075,0,.075):p.stud((c[0]+x*.9,.048,c[2]+.03),(x*6,-.05,1),(.040,.036,.019),'Nail',n+'3',.3)
    p.c((0,.98,-.60),(0,.74,-.77),.050,.036,'Main','tail',k=.05);p.c((0,.74,-.77),(0,.58,-.80),.036,.028,'Main','tip',k=.03)
    # its body is molten: everything under the armor glows, brighter towards the top
    glow=lambda v:.56+.05*np.sin(v[:,2]*17)+.03*np.sin(v[:,2]*41)-v[:,1];p.paintf(glow,'Lava',on=('body','chest'),only=['Main']);p.paintf(lambda v:glow(v)+.17+.03*np.sin(v[:,2]*23),'Fire',on=('body','chest'),only=['Lava']);p.paintf(lambda v:np.maximum(hc[2]-.16-v[:,2],-9)*-1+0*v[:,0]-.0,'Lava',on=('neck',),only=['Main'])
    for n in('f','b'):
        a,k_,c=L[n];p.paintf(lambda v,k_=k_:abs(v[:,1]-k_[1]-.012*np.sin(np.arctan2(v[:,0]-k_[0],v[:,2]-k_[2])*5))-.055,'Lava',on=(n,n+'2'),only=['Main']);p.paintf(lambda v:abs(v[:,1]-.135-.012*np.sin(np.arctan2(v[:,0]-.22,v[:,2])*6))-.022,'Lava',on=(n+'2',n+'3'),only=['Main','Dark'])
    # the armor: a collar, a shoulder shield, bands over the back, a shield over the hips. Each one lifts at the back and covers the next
    TORSO=('chest','body');low=lambda y,s=0:(lambda q:y+s*q[...,2]+.018*np.cos(q[...,2]*30));lift=lambda a,b_,t0,t1:(lambda q:t0+(t1-t0)*np.clip((b_-q[...,2])/(b_-a),0,1))
    for i,(a,b_,y,bn,over,t0,t1) in enumerate(((.455,.585,.86,'neck',('neck','chest'),.030,.062),(.335,.470,.76,'neck',('neck','chest'),.030,.064),(.030,.370,.62,'chest',TORSO,.034,.072),(-.095,.050,.655,'body',TORSO,.030,.062),(-.215,-.075,.665,'body',TORSO,.030,.062),(-.335,-.195,.660,'body',TORSO,.030,.062),(-.720,-.315,.60,'body',TORSO,.034,.066))):
        a+=.017;b_-=.017;nm=f'plate{i}';p.armor(nm,over,slab(a,b_,low(y),.055),lift(a,b_,t0,t1),('Plate','Plate2')[i%2],bn,rim='Edge',rimw=.020,gh=.0175 if i not in(2,6) else .0195)
        for t in((1.22,.85,.45) if i>1 else (1.05,.55)):
            P0,n0=p.on((0,.92 if i<2 else .80,b_-.040),(np.sin(t),np.cos(t),0),nm);p.orb(P0+n0*.004,(.0125,.0125,.0125),'Rivet',bn,n=6)
        if i in(2,6):
            for t in(1.22,.85,.45):P0,n0=p.on((0,.80,a+(.045 if i==2 else .20)),(np.sin(t),np.cos(t),0),nm);p.orb(P0+n0*.004,(.0125,.0125,.0125),'Rivet',bn,n=6)
    # cracks through the big shields
    for o,nm,bn,D in(((0,.84,.20),'plate2','chest',[[(1,.95,-.25),(1,.60,-.02),(1,.62,.14),(1,.18,.10),(1,.02,.32)],[(1,.60,-.02),(1,.30,-.25)]]),((0,.80,-.48),'plate6','body',[[(1,.90,.45),(1,.55,.20),(1,.52,-.05),(1,.12,.02),(1,-.10,-.25)],[(1,.52,-.05),(1,.42,-.45)]])):
        for d in D:p.ribbon(p.trace(o,d,4,nm),.0135,'Lava',bn,h=.007)
    # legs: a guard over the thigh, a knee cap with a thorn, a greave
    for n,par in(('f','chest'),('b','body')):
        a,k_,c=L[n];cx,cz=a[0],(a[2]+k_[2])/2
        p.armor(n+'guard',(n,),lambda q,k_=k_:np.maximum(np.maximum(k_[1]+.075+.10*np.clip((q[...,2]-k_[2])/.15,-1,1)**2-q[...,1],q[...,1]-.70),.195-q[...,0]),lambda q:.040+.03*np.clip((.68-q[...,1])/.25,0,1),'Plate2',n,rim='Edge',rimw=.020,gh=.0165)
        p.armor(n+'greave',(n+'2',),lambda q,k_=k_,c=c:np.maximum(np.maximum(.175-q[...,1],q[...,1]-(k_[1]-.075)),np.maximum(k_[2]-.055-q[...,2],-(q[...,0]-.10))),lambda q:.030+.028*np.clip((.33-q[...,1])/.16,0,1),'Plate',n+'2',rim='Edge',rimw=.018,gh=.0155)
        q=k_+A(.105,.005,.045);p.orb(q,(.052,.062,.055),'Plate2',n+'2',n=10);p.spike([q+A(.03,0,.01),q+A(.075,.012,.03),q+A(.125,.055,.045)],[.034,.024,.001],'Horn',n+'2',n=7,tip='Lava')
    # a helmet with cheek guards, open at the eyes and the mouth
    eye=hc+A(.155,.05,.085);zh=lambda q:np.maximum(np.maximum(np.maximum(hc[1]+.012+.10*np.clip((q[...,2]-hc[2])/.2,0,1)-q[...,1],q[...,2]-hc[2]-.30),hc[2]-.135-q[...,2]),.062-np.sqrt((q[...,0]-eye[0])**2*.2+(q[...,1]-eye[1])**2+((q[...,2]-eye[2])*.8)**2));p.armor('helm',('head',),zh,lambda q:.024+.020*np.clip((hc[2]+.05-q[...,2])/.2,0,1),'Plate','head',rim='Edge',rimw=.015,gh=.0135)
    zk=lambda q:np.maximum(np.maximum(q[...,1]-hc[1]+.020,hc[1]-.150-q[...,1]),np.maximum(hc[2]-.135-q[...,2],q[...,2]-hc[2]-.075+.5*(hc[1]-q[...,1])));p.armor('cheek',('head',),zk,lambda q:.030,'Plate2','head',rim='Edge',rimw=.015,gh=.0135)
    # horns: forged at the root, molten above
    G=1-.55*p.AGE
    def horn(P,r0,n):
        P=[A(*P[0])]+[A(*P[0])+(A(*q)-A(*P[0]))*G for q in P[1:]];C_=spline(P,4);m=len(C_)-1;r0*=1-.30*p.AGE
        for a,b,c in((0,.40,'Horn'),(.38,.74,'Lava'),(.72,1,'Fire')):i,j=round(a*m),round(b*m);p.spike(list(C_[i:j+1]),[r0*(1-(q/m)**1.25)+.002 for q in range(i,j+1)],c,'head',n=n,mirror=False,base=.95,keep=True)
        for q in range(1,round(m*.42)):z=U(C_[q+1]-C_[q-1]);r=r0*(1-(q/m)**1.25);p.spike([C_[q]-z*.013,C_[q],C_[q]+z*.013],[r*.98,r*1.12,r*.98],'Edge','head',n=n,mirror=False,base=1.,keep=True)
        for a in range(3):   # veins that climb up the dark part
            V=[]
            for q in np.linspace(0,.42*m,7):i=min(m-1,int(q));f=q-i;c=C_[i]*(1-f)+C_[i+1]*f;z=U(C_[i+1]-C_[i]);x=U(np.cross((1,.01,0),z));y=np.cross(z,x);g=a*2.1+.35*np.sin(q*2.2);d=x*np.cos(g)+y*np.sin(g);V.append((c+d*r0*(1-(q/m)**1.25)*1.06,d))
            p.ribbon(V,.010,'Lava','head',mirror=False)
    horn([hc+A(0,.035,.300),hc+A(0,.175,.395),hc+A(0,.400,.485),hc+A(0,.640,.460),hc+A(0,.820,.350)],.108,11);horn([hc+A(0,.125,.145),hc+A(0,.225,.190),hc+A(0,.365,.190),hc+A(0,.470,.130)],.076,9)
    eb=hc+A(.135,.140,-.10);B('ear','head',tuple(eb),True);p.leaf(eb,(.55,1,-.25),(-.3,0,1),.165,.046,'Main','ear',th=.35,point=1);p.leaf(eb+A(0,.012,.016),(.55,1,-.25),(-.3,0,1),.115,.028,'Inner','ear',th=.3,point=1)
    # flames of glowing rock burst out between the plates, all along the back
    for i,(z,s) in enumerate(((.455,.75),(.335,.95),(.035,1.25),(-.085,1.20),(-.205,1.1),(-.325,1.0),(-.52,.85),(-.63,.65))):
        bn='neck' if z>.32 else 'chest' if z>.1 else 'body';P0,n0=p.on((0,.90,z),(0,1,-.45 if z<-.6 else 0))
        for x,q in((0,1),(.075,.66)):P1,n1=p.on((0,.90,z),(x*4.2,1,-.45 if z<-.6 else 0));d=U(n1+A(0,.25,-.55));p.spike([P1+n1*.01,P1+n1*.06+d*.07*s*q,P1+n1*.06+d*.17*s*q,P1+n1*.06+d*.26*s*q],[.036*s*q,.040*s*q,.024*s*q,.001],'Lava',bn,n=6,mirror=x>0,tip='Fire',flat=.8,young=.4)
    for i in range(3):P0,n0=p.on((0,.86,.26-.10*i),(1,.52-.16*i,0),'plate2');p.spike([P0-n0*.02,P0+n0*.065+A(0,.01,-.02),P0+n0*.125+A(0,.05,-.07)],[.052-.007*i,.034,.001],'Horn','chest',n=7,tip='Lava')
    for i in range(8):a=i/8*2*np.pi;p.leaf((np.sin(a)*.012,.62,-.80+np.cos(a)*.012),U(A(np.sin(a)*.42,-1,np.cos(a)*.42-.1)),(np.sin(a),0,np.cos(a)),.25,.038,('Lava','Fire')[i%2],'tip',tip='Core',point=1,mirror=False,seg=3)
    p.seat=(-.05,0);return p
if __name__=='__main__':
    pet.LIGHT=.17;W=sys.argv[2:] or ['mammoth','rhino']
    if 'mammoth' in W:pack(mammoth,MAM,sys.argv[1],'mammoth',h=.019,kind='mammoth',feet=dict(f=.10,b=.10),mouth=(0,.46,1.40))
    if 'rhino' in W:pack(rhino,RHI,sys.argv[1],'rhino',h=.019,kind='rhino',feet=dict(f=.09,b=.09),mouth=(0,.86,1.16))
