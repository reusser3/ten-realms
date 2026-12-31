"""The two heavy ones, heroic: woolly mammoth (Viking) and ember rhino (Volcano). python3 beasts.py <folder> [mammoth|rhino]"""
from plume import *
def leg(p,n,par,X,z,top,knee,foot,r,col,bend,fz=0):
    """A pillar with a joint in the middle. bend: which way the knee points"""
    a,b,c=A(X,top,z),A(X*1.02,knee,z+bend),A(X*1.02,foot,z+fz);p.bone(n,par,tuple(a),True);p.bone(n+'2',n,tuple(b),True);p.bone(n+'3',n+'2',tuple(c),True);p.c(tuple(a),tuple(b),r[0],r[1],col,n,k=.07);p.c(tuple(b),tuple(c),r[1],r[2],col,n+'2',k=.05);p.c(tuple(c),(c[0],.075,c[2]+.01),r[2],r[2]*1.06,col,n+'3',k=.04);return a,b,c
MAM=dict(Main='#8d5a38',Fur='#5e341d',Fur2='#7c4726',Fur3='#a4643a',Tusk='#fff0cf',Tusk2='#d9b987',Iron='#5d6b7a',Gold='#e9b53a',Nail='#e3cba6',Inner='#d08f78',Mouth='#8e3a3a',Lid='#7c4a2c',Ice='#8fdcff')
def mammoth():
    p=Plume(0);B=p.bone;p.soft=.045;B('body','root',(0,.92,-.12));B('chest','body',(0,1.0,.14));B('neck','chest',(0,1.16,.40));hc=A(0,1.36,.70);B('head','neck',tuple(hc-A(0,.02,.12)));B('tail','body',(0,1.02,-.62));B('tip','tail',(0,.80,-.70))
    p.e((0,1.06,.20),(.345,.385,.330),'Main','chest',k=.14);p.e((0,.94,-.12),(.325,.330,.36),'Main','body',k=.14);p.e((0,.90,-.38),(.300,.315,.270),'Main','body',k=.12);p.e((0,1.30,.20),(.20,.19,.24),'Main','chest',k=.14);p.c((0,1.16,.34),tuple(hc-A(0,.02,.08)),.27,.215,'Main','neck',k=.12)
    p.e(tuple(hc),(.225,.235,.215),'Main','head',k=.08);p.e(tuple(hc+A(0,.205,-.05)),(.165,.155,.160),'Main','head',k=.09);p.e(tuple(hc+A(.115,-.145,.10)),(.085,.090,.100),'Main','head',k=.05)
    for n,par,z,b in(('f','chest',.335,-.035),('b','body',-.40,.045)):
        a,k_,c=leg(p,n,par,.215,z,.76,.44,.17,(.155,.128,.118),'Main',b,.005);p.e((c[0],.070,c[2]+.035),(.145,.072,.155),'Main',n+'3',k=.03)
        for x in(-.085,-.03,.03,.085):p.stud((c[0]+x*.9,.055,c[2]+.04),(x*6,-.05,1),(.030,.032,.014),'Nail',n+'3',.3)
        for r,(y,l) in enumerate(((.02,.26),(-.07,.25),(-.17,.23))):
            for i in range(9):t=i/9*2*np.pi+r*.35;d=A(np.sin(t),0,np.cos(t));p.leaf(a+(k_-a)*(-y/.32)+d*.125,U(d*.14+A(0,-1,0)),d,l,.045,('Fur','Fur2','Fur3')[(i+r)%3],n if r<2 else n+'2',point=1,bend=-.08,seg=3,th=.3)
    for r in range(3):
        for i in range(6):t=-.35+i*.42+r*.15;d=(np.sin(t),.25-.35*r,np.cos(t));p.coat((.215,.78-.02*r,.335),d,.24,.050,('Fur2','Fur','Fur3')[(i+r)%3],'f',flow=(0,-1,0),lift=.14,point=1,bend=-.08,seg=3,th=.32)
    # trunk: five parts, with rings
    T=[hc+A(0,-.03,.16),hc+A(0,-.24,.33),hc+A(0,-.50,.39),hc+A(0,-.74,.42),hc+A(0,-.91,.50),hc+A(0,-.92,.66)];rr=[.128,.108,.090,.074,.062,.052];Q=spline(T,6);R=np.interp(np.arange(len(Q))/6,range(6),rr)
    for i in range(5):B(f't{i+1}','head' if i==0 else f't{i}',tuple(T[i]));p.t([tuple(q) for q in Q[6*i:6*i+7:3]],list(R[6*i:6*i+7:3]),'Main',f't{i+1}',k=.04 if i else .08,m=False,n=3)
    for i in range(3,30,2):
        z=U(Q[min(i+1,30)]-Q[i-1]);f=U(np.cross((1,0,0),z));f=f if f[2]>0 or f[1]>0 else -f;c=Q[i];P0=[c+(A(1,0,0)*np.sin(a)+f*np.cos(a))*R[i]*1.005 for a in np.linspace(-1.35,1.35,9)];p.spike(P0,[.004,.008,.0095,.0105,.011,.0105,.0095,.008,.004],'Lid',f't{min(5,i//6+1)}',n=4,mirror=False,base=.85)
    p.e(tuple(T[5]+A(0,.030,.012)),(.030,.030,.028),'Main','t5',k=.02);p.stud(tuple(T[5]),(0,.1,1),(.032,.026,.006),'Mouth','t5',.3)
    B('jaw','head',tuple(hc+A(0,-.17,.06)));p.t([tuple(hc+A(0,-.20,.06)),tuple(hc+A(0,-.275,.20))],[.085,.050],'Main','jaw','jaw',.02,m=False);p.gh['jaw']=.014;p.e(tuple(hc+A(0,-.185,.15)),(.060,.030,.10),'Mouth','jaw','jaw',.004)
    # huge tusks with iron bands
    C_=spline([hc+A(.125,-.17,.14),hc+A(.215,-.40,.27),hc+A(.315,-.60,.50),hc+A(.335,-.60,.80),hc+A(.245,-.40,1.02),hc+A(.110,-.16,1.06)],5);R_=np.interp(np.linspace(0,1,len(C_)),[0,.5,.8,1],[.066,.056,.036,.003]);p.spike(list(C_),list(R_),'Tusk','head',n=9,base=.82)
    for i in(4,6,13):z=U(C_[i+1]-C_[i-1]);p.spike([C_[i]-z*.022,C_[i]-z*.020,C_[i]+z*.020,C_[i]+z*.022],[R_[i]*.9,R_[i]*1.17,R_[i]*1.15,R_[i]*.9],'Iron' if i!=6 else 'Gold','head',n=9,base=.95)
    p.eyelid(hc,(.86,.10,.60),.030,.034,brow='Fur',h=1.6,fierce=1.5)
    eb=hc+A(.205,.045,-.075);B('ear','head',tuple(eb),True);p.e(tuple(eb+A(.075,-.045,-.03)),(.100,.125,.030),'Main','ear','ear',.02,(0,30,-18));p.gh['ear']=.015;p.paint(tuple(eb+A(.090,-.045,-.005)),(.070,.092,.040),'Inner',(0,30,-18),g='ear')
    for i in range(6):a=-1.2+i*.52;d=A(np.cos(a)*.8,np.sin(a),-.25);p.leaf(eb+A(.075,-.045,-.045)+d*.07,U(d+A(0,-.55,0)),(.4,.1,1),.13,.026,('Fur','Fur2')[i%2],'ear',point=1,seg=3,th=.3)
    # long wool, in rows from the back down to a skirt
    for row,(a,l,w,li) in enumerate(((.10,.20,.052,.16),(.42,.22,.054,.14),(.74,.24,.054,.12),(1.04,.27,.054,.12),(1.33,.32,.054,.14),(1.62,.36,.052,.10))):
        for i in range(13):
            z=-.60+.082*(i+.5*(row%2));y=np.interp(z,[-.6,0,.4],[.93,1.0,1.10]);bn='chest' if z>.10 else 'body';bn=('chest','body',float(np.clip((z+.02)/.2,0,1))) if -.02<z<.18 else bn;p.coat((0,y,z),(np.sin(a),np.cos(a),-.35 if i<2 else 0),l,w,('Fur2','Fur','Fur3')[(i*2+row)%3],bn,flow=(0,-1,-.45+.1*(i%3)),lift=li,point=1,bend=-.10,seg=3,mirror=a>.15 or True,th=.32)
    for r in range(4):
        for i in range(5):a=i/4.4*1.5+r*.12;p.coat((0,1.16-.07*r,.46-.03*r),(np.sin(a),-.12-.1*r,np.cos(a)),.25,.050,('Fur2','Fur3','Fur')[(i+r)%3],'neck' if r<2 else 'chest',flow=(0,-1,-.05),lift=.16,point=1,bend=-.08,seg=3,th=.32)
    # a wild tuft on the head and cheeks
    for i,(a,y,z,l) in enumerate(((0,1,.75,.24),(.3,1,.55,.23),(0,1,.35,.28),(.4,1,.15,.26),(0,1,-.05,.28),(.55,.8,-.2,.25),(.2,1,-.3,.26),(.2,1,.65,.22),(.75,.8,.35,.2),(0,1,-.5,.26),(.75,.6,.1,.22),(.6,.5,-.6,.25),(0,.4,-1,.25))):p.coat(tuple(hc+A(0,.14,-.04)),(a,y,z),l,.054,('Fur','Fur2','Fur3')[i%3],'head',flow=(a*.8,-.10 if z<.6 else -.35,-.5 if z<.6 else .5),lift=.40,point=1,bend=-.30,mirror=a>0,th=.32)
    for i in range(5):p.coat(tuple(hc-A(0,.04+.045*i,.03)),(1,-.1,-.15),.22,.044,('Fur2','Fur')[i%2],'head',flow=(0,-1,-.5),lift=.16,point=1,seg=3,th=.32)
    p.c((0,1.04,-.60),(0,.80,-.71),.045,.034,'Main','tail',k=.04);p.c((0,.80,-.71),(0,.62,-.70),.034,.028,'Main','tip',k=.03)
    for i in range(7):a=i/7*2*np.pi;p.leaf((np.sin(a)*.015,.66,-.70+np.cos(a)*.015),U(A(np.sin(a)*.3,-1,np.cos(a)*.3)),(np.sin(a),0,np.cos(a)),.24,.034,('Fur','Fur2')[i%2],'tip',point=1,mirror=False,seg=3)
    p.seat=(-.05,0);return p
RHI=dict(Main='#6d544d',Light='#94756a',Dark='#4a3835',Plate='#2f2a34',Plate2='#46404f',Edge='#5d5668',Lava='#ff6a1f',Fire='#ffd23a',Gold='#ffc83d',Horn='#2a2530',Nail='#28232c',Inner='#a8705f',Mouth='#8a2f26',Lid='#57413b')
def rhino():
    p=Plume(0);B=p.bone;p.soft=.045;B('body','root',(0,.80,-.12));B('chest','body',(0,.84,.14));B('neck','chest',(0,.94,.40));hc=A(0,.96,.76);B('head','neck',tuple(hc-A(0,-.02,.14)));B('tail','body',(0,.96,-.64));B('tip','tail',(0,.74,-.76))
    p.e((0,.86,.20),(.335,.345,.310),'Main','chest',k=.12);p.e((0,.78,-.12),(.315,.300,.36),'Main','body',k=.12);p.e((0,.80,-.40),(.305,.310,.265),'Main','body',k=.12);p.e((0,1.06,.22),(.20,.18,.22),'Main','chest',k=.14);p.c((0,.95,.34),tuple(hc-A(0,0,.10)),.265,.195,'Main','neck',k=.12)
    p.e(tuple(hc),(.180,.175,.235),'Main','head',k=.08);p.e(tuple(hc+A(0,-.045,.205)),(.138,.118,.165),'Main','head',k=.08);p.e(tuple(hc+A(.105,.045,.05)),(.065,.050,.110),'Main','head',k=.05);p.stud(tuple(hc+A(0,-.03,.25)),(.62,.30,1),(.022,.017,.007),'Mouth','head',.25)
    B('jaw','head',tuple(hc+A(0,-.10,.02)));p.t([tuple(hc+A(0,-.125,.03)),tuple(hc+A(0,-.155,.18)),tuple(hc+A(0,-.140,.300))],[.095,.078,.050],'Dark','jaw','jaw',.02,m=False);p.gh['jaw']=.014;p.e(tuple(hc+A(0,-.090,.19)),(.080,.026,.125),'Mouth','jaw','jaw',.004)
    p.eyelid(hc,(.90,.30,.42),.030,.032,brow='Plate',h=1.7,fierce=1.9)
    # horns: black rock that glows towards the tip
    def horn(P,r0,n,k):
        C_=spline(P,4);m=len(C_)-1
        for a,b,c in((0,.52,'Horn'),(.50,.78,'Lava'),(.76,1,'Fire')):i,j=round(a*m),round(b*m)+(0 if b==1 else 0);p.spike(list(C_[i:j+1]),[r0*(1-(q/m)**1.25)+.002 for q in range(i,j+1)],c,'head',n=n,mirror=False,base=.95)
        for q in range(1,round(m*.5)):z=U(C_[q+1]-C_[q-1]);r=r0*(1-(q/m)**1.25);p.spike([C_[q]-z*.012,C_[q],C_[q]+z*.012],[r*.98,r*1.10,r*.98],'Edge','head',n=n,mirror=False,base=1.)
    horn([hc+A(0,.045,.300),hc+A(0,.175,.385),hc+A(0,.385,.465),hc+A(0,.600,.440),hc+A(0,.760,.350)],.098,10,1);horn([hc+A(0,.125,.145),hc+A(0,.220,.185),hc+A(0,.345,.180),hc+A(0,.430,.130)],.070,9,.6)
    for i,(y,z,l) in enumerate(((-.085,.02,.13),(-.095,-.07,.16),(-.03,-.13,.17))):P0,n0=p.on(tuple(hc+A(0,y,z)),(1,-.1,0));p.spike([P0-n0*.02,P0+U(A(.9,-.1,-.55))*l*.5,P0+U(A(.7,.15,-.9))*l],[.034,.024,.001],'Plate','head',n=6,tip='Lava')
    for z,t,w,l in((-.10,0,.095,.17),(-.02,.62,.075,.17),(.075,0,.070,.14),(.12,.75,.062,.16),(-.12,.95,.075,.16)):P0,n0=p.on(tuple(hc+A(0,0,z+.05)),(np.sin(t),np.cos(t),0));f=U(A(0,0,-1)-n0*(-n0[2]));p.leaf(P0+n0*.008,U(f+n0*.12),n0,l,w,('Plate','Plate2')[t>0],'head',tip='Edge',cut=.86,cup=4,th=.20,mirror=t>0,base=.9)
    eb=hc+A(.135,.140,-.10);B('ear','head',tuple(eb),True);p.leaf(eb,(.55,1,-.25),(-.3,0,1),.165,.046,'Main','ear',th=.35,point=1);p.leaf(eb+A(0,.012,.016),(.55,1,-.25),(-.3,0,1),.115,.028,'Inner','ear',th=.3,point=1)
    for n,par,z,b in(('f','chest',.335,-.035),('b','body',-.40,.045)):
        a,k_,c=leg(p,n,par,.215,z,.66,.38,.15,(.155,.125,.108),'Main',b,.005);p.e((c[0],.062,c[2]+.03),(.130,.064,.140),'Main',n+'3',k=.03)
        for x in(-.072,0,.072):p.stud((c[0]+x*.9,.050,c[2]+.03),(x*6,-.05,1),(.036,.034,.017),'Nail',n+'3',.3)
        for r,(y,l,w) in enumerate(((.62,.22,.088),(.47,.20,.082),(.33,.17,.074))):
            for i,t in enumerate((.35,1.25,2.1) if r%2 else (.0,.8,1.65,2.5)):
                bn=n if y>.42 else n+'2';d=(np.sin(t),0,np.cos(t));cc=(a[0],y,z+b*(.5 if y>.42 else .8));P0,n0=p.on(cc,d);p.leaf(P0+n0*.004,U(A(0,-1,0)+n0*.13),n0,l,w,('Plate','Plate2')[(i+r)%2],bn,tip='Edge',cut=.86,cup=6,th=.16,mirror=True,seg=4)
        for t in(.4,1.5):d=A(np.sin(t),0,np.cos(t));q=k_+d*.115+A(0,.03,0);p.spike([q,q+d*.045+A(0,.015,0),q+d*.09+A(0,.05,0)],[.036,.024,.001],'Plate',n+'2',n=6,tip='Lava')
    # glowing cracks on the skin: jagged lines with side branches
    for o,bn,L in(((0,.78,-.14),'body',[[(1,.10,.75),(1,-.12,.42),(1,.02,.12),(1,-.22,-.18),(1,-.06,-.45)],[(1,-.12,.42),(1,-.42,.30),(1,-.62,.40)],[(1,-.22,-.18),(1,-.50,-.10),(1,-.78,-.22)]]),((0,.84,.22),'chest',[[(1,.02,-.15),(1,-.22,.12),(1,-.10,.42),(.8,-.34,.75)],[(1,-.22,.12),(1,-.52,.02)]]),((0,.80,-.42),'body',[[(1,-.05,.1),(1,-.25,-.2),(.8,-.08,-.6),(.5,-.28,-.95)]]),((0,.93,.42),'neck',[[(1,.30,-.2),(1,.05,.05),(1,.18,.35),(1,-.10,.62)],[(1,.05,.05),(1,-.35,.0),(1,-.55,.2)]]),(tuple(hc),'head',[[(1,-.1,-.45),(1,.02,-.12),(1,-.22,.18),(1,-.12,.55)]])):
        for D in L:p.ribbon(p.trace(o,D),.0125,'Lava',bn)
    # plates of rock in bands over the back, with a ridge of thorns
    for i in range(8):
        z=.46-.140*i;y=np.interp(z,[-.6,-.2,.2,.5],[.80,.80,.88,.94]);bn=('chest','body',float(np.clip((z+.02)/.2,0,1))) if -.02<z<.18 else ('chest' if z>.1 else 'body');bn='neck' if z>.38 else bn
        for j,t in enumerate((0,.52,1.00,1.44)):
            P0,n0=p.on((0,y,z),(np.sin(t),np.cos(t),-.45 if i==7 else 0));f=U(A(0,0,-1)-n0*(-n0[2]));p.leaf(P0+n0*(.018-.002*j),U(f+n0*.10),n0,.225-.012*j,.105,('Plate','Plate2')[(i+j)%2],bn,tip='Edge',cut=.86,cup=2.6,th=.20,mirror=j>0,base=.9)
        P0,n0=p.on((0,y,z-.04),(0,1,-.3 if i>5 else 0));s=(.75,.95,1.1,1.15,1.05,.95,.8,.6)[i];p.spike([P0,P0+A(0,.085,-.03)*s,P0+A(0,.150,-.10)*s,P0+A(0,.185,-.18)*s],[.052*s,.040*s,.022*s,.001],'Plate',bn,n=7,mirror=False,tip='Lava',flat=.8)
    for z,y,bn in((.30,.99,'chest'),(-.40,.92,'body')):P0,n0=p.on((0,y-.08,z),(1,.38,0));p.spike([P0-n0*.02,P0+n0*.07+A(0,.01,-.02),P0+n0*.13+A(0,.05,-.07)],[.060,.040,.001],'Plate',bn,n=7,tip='Lava')
    p.c((0,.98,-.60),(0,.74,-.77),.050,.036,'Main','tail',k=.05);p.c((0,.74,-.77),(0,.58,-.80),.036,.028,'Main','tip',k=.03)
    for i in range(7):a=i/7*2*np.pi;p.leaf((np.sin(a)*.012,.60,-.80+np.cos(a)*.012),U(A(np.sin(a)*.38,-1,np.cos(a)*.38-.1)),(np.sin(a),0,np.cos(a)),.21,.032,('Lava','Plate','Fire')[i%3],'tip',tip='Fire',point=1,mirror=False,seg=3)
    p.seat=(-.05,0);return p
if __name__=='__main__':
    pet.LIGHT=.30;W=sys.argv[2:] or ['mammoth','rhino']
    if 'mammoth' in W:save(sys.argv[1],pack(mammoth(),MAM,sys.argv[1],'mammoth',h=.019,kind='mammoth',feet=dict(f=.10,b=.10),mouth=(0,.44,1.40)))
    if 'rhino' in W:save(sys.argv[1],pack(rhino(),RHI,sys.argv[1],'rhino',h=.019,kind='rhino',feet=dict(f=.09,b=.09),mouth=(0,.86,1.14)))
