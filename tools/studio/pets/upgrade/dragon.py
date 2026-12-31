"""The river dragon of the Chinese temple, heroic"""
from plume import *
COL=dict(Main='#1b917c',Dark='#0e5f58',Light='#46c4a4',Belly='#fbe3a0',Belly2='#e0b45c',Mane='#e03a24',Mane2='#ff8a34',Gold='#f2b632',Horn2='#fff0b4',Claw='#f6cf66',Tooth='#fff8e6',Mouth='#9c2c3a',Tongue='#e8707a',Inner='#f08a6a',Lid='#157564')
def dragon():
    p=Plume(0);B=p.bone
    # the spine, from the tail to the head
    N=[('tip',(0,1.12,-1.52)),('s5',(0,.84,-1.42)),('s4',(0,.58,-1.18)),('s3',(0,.52,-.88)),('s2',(0,.62,-.56)),('s1',(0,.69,-.24)),('body',(0,.63,.08)),('chest',(0,.66,.36)),('neck',(0,.88,.58)),('neck2',(0,1.14,.60)),('head',(0,1.36,.70))];Z=dict(N);R=dict(tip=.026,s5=.052,s4=.085,s3=.122,s2=.168,s1=.182,body=.188,chest=.205,neck=.172,neck2=.140,head=.128)
    B('body','root',Z['body'])
    for a,b in(('s1','body'),('s2','s1'),('s3','s2'),('s4','s3'),('s5','s4'),('tip','s5'),('chest','body'),('neck','chest'),('neck2','neck'),('head','neck2')):B(a,b,Z[a])
    names=[n for n,_ in N];P=[A(*z) for _,z in N];n=6;Q=spline(P,n);rr=np.interp(np.arange(len(Q))/n,np.arange(len(P)),[R[k] for k in names])
    # a bone moves what lies between it and the next one: towards the tail for the back half, towards the head for the front half
    own=[('s5' if i==0 else names[i] if i<=5 else 'body') if i<6 else names[i] for i in range(len(N)-1)];own=['s5','s4','s3','s2','s1','body','body','chest','neck','neck2']
    for i,o in enumerate(own):p.t([tuple(x) for x in Q[i*n:(i+1)*n+1:3]],list(rr[i*n:(i+1)*n+1:3]),'Main',o,k=.05,m=False,n=3)
    hc=A(0,1.42,.80);p.e(tuple(hc),(.168,.142,.180),'Main','head',k=.06)
    # chest and hips are stronger than the rest
    p.e((0,.66,.34),(.215,.225,.20),'Main','chest',k=.08);p.e((0,.61,-.56),(.185,.175,.19),'Main','s2',k=.08)
    # long snout with flared nostrils, and a jaw that opens
    p.t([tuple(hc+A(0,-.02,.08)),tuple(hc+A(0,-.012,.22)),tuple(hc+A(0,-.020,.335))],[.120,.090,.064],'Main','head',k=.05,m=False);p.e(tuple(hc+A(.046,.040,.345)),(.034,.032,.036),'Main','head',k=.025);p.stud(tuple(hc+A(.046,.040,.34)),(.55,.45,.8),(.013,.010,.006),'Claw' if 0 else 'Eye','head',.25)
    p.e(tuple(hc+A(0,.045,.20)),(.034,.030,.13),'Light','head',k=.03)
    for i in range(5):P0,n0=p.on(tuple(hc+A(0,-.01,.10+.052*i)),(0,1,0));p.leaf(P0-n0*.006-A(0,0,-.02),U(A(0,.30,-1)),(0,1,.3),.078-.007*i,.028-.0025*i,'Gold' if i%2 else 'Light','head',mirror=False,seg=3,th=.25)
    for i,(y,z,l) in enumerate(((-.035,.10,.075),(-.055,.045,.095),(-.050,-.02,.115))):P0,n0=p.on(tuple(hc+A(0,y,z)),(1,-.15,0));p.spike([P0-n0*.01,P0+U(A(.75,-.05,-1))*l*.5,P0+U(A(.60,.10,-1))*l],[.020,.014,.001],'Gold','head',n=6,tip='Horn2')
    for z in(.13,.19,.25,.31):P0,n0=p.on(tuple(hc+A(0,-.045,z)),(1,-.05,0));p.orb(P0-n0*.002,(.008,.012,.020),'Light','head',n=6)
    B('jaw','head',tuple(hc+A(0,-.075,.05)));p.t([tuple(hc+A(0,-.092,.05)),tuple(hc+A(0,-.108,.20)),tuple(hc+A(0,-.098,.305))],[.066,.060,.046],'Belly','jaw','jaw',.02,m=False);p.gh['jaw']=.012;p.e(tuple(hc+A(0,-.062,.18)),(.050,.018,.125),'Mouth','jaw','jaw',.004);p.e(tuple(hc+A(0,-.046,.20)),(.024,.010,.095),'Tongue','jaw','jaw',.003);p.paint(tuple(hc+A(0,-.115,.20)),(.088,.044,.18),'Mouth',m=False,only=['Main'],on=('head',))
    for i,(x,z,l) in enumerate(((.050,.375,.040),(.070,.325,.060),(.078,.270,.036),(.084,.225,.034),(.090,.180,.030))):p.spike([hc+A(x,-.060,z),hc+A(x*1.02,-.060-l*.55,z+.004),hc+A(x*.98,-.060-l,z-.004)],[.0125 if i!=1 else .017,.009,.001],'Tooth','head',n=5)
    for x,z,l in((.040,.315,.034),(.052,.265,.048),(.056,.215,.030)):p.spike([hc+A(x,-.075,z),hc+A(x*1.05,-.075+l*.6,z),hc+A(x*1.05,-.075+l,z-.004)],[.011,.008,.001],'Tooth','jaw',n=5)
    p.eyelid(hc,(.74,.40,.62),.036,.040,brow='Gold',h=1.15,fierce=1.4)
    # antlers with three points, ears, whiskers
    for pts,rs in(([(.075,.105,-.02),(.115,.20,-.10),(.155,.31,-.19),(.150,.43,-.25)],[.030,.026,.019,.002]),([(.120,.215,-.11),(.165,.265,-.075),(.180,.340,-.055)],[.019,.014,.002]),([(.150,.300,-.180),(.205,.345,-.200),(.235,.420,-.215)],[.016,.012,.002])):C_=spline([hc+A(*q) for q in pts],3);p.spike(list(C_),list(np.interp(np.linspace(0,1,len(C_)),np.linspace(0,1,len(rs)),rs)),'Gold','head',n=7,tip='Horn2',base=.8,org=hc+A(.075,.105,-.02),young=.62)
    eb=hc+A(.135,.045,-.075);B('ear','head',tuple(eb),True);p.leaf(eb,(1,.30,-.75),(-.2,1,.5),.185,.046,'Main','ear',tip='Mane2',th=.3,point=1);p.leaf(eb+A(.004,.010,.012),(1,.30,-.75),(-.2,1,.5),.130,.026,'Inner','ear',th=.25,point=1)
    w=[hc+A(.080,-.012,.335),hc+A(.165,-.050,.40),hc+A(.250,-.030,.38),hc+A(.325,.050,.29),hc+A(.390,.055,.17),hc+A(.440,.000,.05),hc+A(.480,-.01,-.06)];B('wh','head',tuple(w[0]),True);B('wh2','wh',tuple(w[2]),True);B('wh3','wh2',tuple(w[4]),True);C_=spline(w,4);R_=np.linspace(.0150,.002,25)**1.0;[p.spike(list(C_[a:b]),list(R_[a:b]),'Gold' if nm!='wh3' else 'Horn2',nm,n=6,keep=True) for a,b,nm in((0,9,'wh'),(8,17,'wh2'),(16,25,'wh3'))]
    # beard and mane: flames
    for i,(x,z,l) in enumerate(((0,.24,.15),(.030,.19,.16),(0,.14,.17),(.045,.11,.14))):p.leaf(hc+A(x,-.135,z),(x*2,-1,-.55),(0,-.3,1),l,.030,('Mane','Mane2')[i%2],'jaw',tip='Mane2',point=1,bend=-.25,mirror=x>0,seg=3)
    for i,(d,l) in enumerate((((0,1,-.35),.21),((.35,1,-.45),.20),((0,.8,-.9),.25),((.55,.7,-.7),.23),((.85,.35,-.62),.22),((0,.35,-1),.24),((.55,.2,-1),.23),((.95,0,-.55),.21),((.95,-.40,-.40),.18),((.75,-.75,-.40),.16),((.5,-.1,-1),.20))):p.coat(tuple(hc-A(0,0,.02)),d,l*1.12,.052,('Mane','Mane2','Mane')[i%3],'head',flow=(d[0]*.6,.25*d[1],-1),lift=.42,tip='Mane2' if i%3!=1 else 'Horn2',point=1,bend=.16,mirror=d[0]>0)
    # the flame ridge along the back, scales on the sides, plates on the belly
    T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
    def at(s):i=min(len(Q)-2,int(s));f=s-i;return Q[i]*(1-f)+Q[i+1]*f,U(T[i]*(1-f)+T[i+1]*f),np.interp(s,np.arange(len(Q)),rr)
    def bone(s):
        """Blends over a joint the way the skin does"""
        q=s/n;i=min(9,int(q));f=q-i
        if f<.25 and i>0 and own[i]!=own[i-1]:return (own[i],own[i-1],.5+2*f)
        if f>.75 and i<9 and own[i]!=own[i+1]:return (own[i],own[i+1],.5+2*(1-f))
        return own[i]
    s=4.;i=0
    while s<58:
        c,t,r=at(s);up=U(np.cross(t,(1,0,0)));up=up if up[1]>0 or t[1]>.7 else -up;up=-up if t[1]>.9 and up[2]>0 else up;big=.10+.55*r+(.05 if s>42 else 0);p.leaf(c+up*r*.86,U(-t*.95+up*.80),up+t,big,.034+.06*r,'Mane' if i%2 else 'Mane2',bone(s),tip='Mane2' if i%2 else 'Horn2',point=1,bend=.22,mirror=False,th=.30);i+=1;s+=1.25+1.6*r
    s=9.;row=0
    while s<56:
        c,t,r=at(s);up=U(np.cross(t,(1,0,0)));up=up if up[1]>0 or abs(t[1])>.7 else -up
        if t[1]>.5 and up[2]>0:up=-up
        for a in np.arange(.36+.23*(row%2),1.92,.46):
            d=up*np.cos(a)+A(np.sin(a),0,0);P0,n0=p.on(tuple(c),tuple(d));f_=U(-t-n0*(-t@n0));p.leaf(P0+n0*.001,f_+n0*.13,n0,.055+.42*r,.012+.245*r,'Dark' if a<.5 else 'Main',bone(s),tip='Main' if a<.5 else 'Light',seg=3,th=.10,cut=.70,base=.78,cup=1/r,bend=-.10)
        row+=1;s+=.62+4.6*r
    idx=lambda v:np.argmin(((v[:,None,1:]-Q[None,:,1:])**2).sum(-1),1)
    def belly(v):
        j=idx(v);d=v-Q[j];d=d-T[j]*(d*T[j]).sum(1,keepdims=True);dn=np.cross(A(1,0,0),T[j]);dn=dn*np.where((dn[:,1]<0)|((abs(T[j][:,1])>.7)&(dn[:,2]>0)),1,-1)[:,None];return .52-(d*dn).sum(1)/(np.linalg.norm(d,axis=1)+1e-6)
    p.paintf(belly,'Belly',only=['Main'],on=tuple(set(own)))
    s=8.
    while s<57.5:
        c,t,r=at(s);dn=U(np.cross(A(1,0,0),t));dn=-dn if dn[1]>0 or (abs(t[1])>.7 and dn[2]<0) else dn;P0,n0=p.on(tuple(c),tuple(dn));p.leaf(P0-n0*.012+t*.03,U(-t+n0*.10),n0,.075+.20*r,.62*r+.008,'Belly',bone(s),tip='Belly2',cut=.80,bend=-.05,mirror=False,th=.09,base=.92);s+=.75+2.6*r
    # tail flame
    e=P[0];dd=U(Q[0]-Q[2])
    for r_,(m,l,sp) in enumerate(((7,.22,.75),(6,.32,.42),(4,.42,.14))):
        for i in range(m):a=i/m*2*np.pi+r_*.5;s1=A(1,0,0);s2=np.cross(dd,s1);d=s1*np.cos(a)+s2*np.sin(a);p.leaf(e-dd*.03+d*.012,U(dd+d*sp),d,l,.046,('Mane','Mane2','Mane')[r_],'tip',tip=('Mane2','Horn2','Mane2')[r_],point=1,bend=-.22,mirror=False)
    # legs: strong, with a flame at the elbow and four claws
    for nm,par,z,y,k in(('f','chest',.36,.60,1),('b','s2',-.58,.56,-1)):
        X=.165;sh=A(X,y,z);el=A(X+.055,y*.60,z-.075*k+(.0 if k>0 else .02));wr=A(X+.045,.115,z+(.02 if k>0 else -.055));B(nm,par,tuple(sh),True);B(nm+'2',nm,tuple(el),True);B(nm+'3',nm+'2',tuple(wr),True);f=1. if k>0 else 1.08
        p.e(tuple(sh+A(.01,-.03,0)),(.092*f,.135*f,.115*f),'Main',nm,k=.07);p.c(tuple(sh+A(.02,-.07,0)),tuple(el),.082*f,.060*f,'Main',nm,k=.04);p.c(tuple(el),tuple(wr),.060*f,.042*f,'Main',nm+'2',k=.03);p.e((wr[0],.055,wr[2]+.045),(.062,.042,.072),'Main',nm+'3',k=.03)
        for a,l in((-.62,.085),(-.2,.105),(.22,.105),(.64,.085)):d=A(np.sin(a),0,np.cos(a));q=A(wr[0],.045,wr[2]+.055);e_=q+d*l;e_[1]=.030;p.c(tuple(q),tuple(e_),.027,.021,'Main',nm+'3',k=.012);p.spike([e_-d*.004+A(0,.006,0),e_+d*.034+A(0,.012,0),e_+d*.072+A(0,-.024,0)],[.0175,.013,.001],'Claw',nm+'3',n=6)
        for i in range(5):p.leaf(el+A(.01,.03-.022*i,-.045),(.25,.55-.28*i,-1),(0,1,.3),.185-.018*i,.036,('Mane','Mane2')[i%2],nm+('' if i<2 else '2'),tip='Mane2' if i%2==0 else 'Horn2',point=1,bend=.2,seg=3)
        for i in range(4):
            for j in range(2):p.coat(tuple(sh+A(0,.02-.05*i,0)),(1,.05,.55*(j*2-1)+(.2 if i%2 else -.1)),.105,.046,'Main',nm,flow=(0,-1,-.35),lift=.06,tip='Light',seg=3,th=.13)
        for i in range(3):c=el+(wr-el)*(i+.8)/3.4;p.stud(tuple(c),(.12,.2,1),(.036,.020,.007),'Belly2',nm+'2',.3)
    p.seat=(-.02,0);return p
FEET=dict(f=.105,b=.105);MOUTH=(0,1.36,1.16)
if __name__=='__main__':pet.LIGHT=.30;pack(dragon,COL,sys.argv[1],'dragon',kind='dragon',feet=FEET,mouth=MOUTH)
