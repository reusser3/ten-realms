"""The giant seahorse of the undersea realm, heroic: a knight in coral armor"""
from plume import *
COL=dict(Main='#f58a38',Dark='#c95f1e',Light='#ffbe72',Belly='#ffe7b2',Line='#eeb45e',Fin='#e0357a',Fin2='#ff7aa6',Fin3='#ffc2d6',Gold='#ffd052',Dark2='#6a2a24',Iris='#ffd23a',Lid='#d9701f',Glow='#7ff2ff',Mouth='#7c2a34')
def seahorse():
    p=Plume(0);B=p.bone;p.soft=.045
    N=[('s6',(0,.17,.10)),('s5',(0,.14,-.12)),('s4',(0,.32,-.27)),('s3',(0,.56,-.22)),('s2',(0,.80,-.10)),('s1',(0,1.02,.0)),('body',(0,1.24,.06)),('chest',(0,1.46,.05)),('neck',(0,1.68,-.03)),('head',(0,1.90,.04))];Z=dict(N);R=dict(s6=.045,s5=.068,s4=.092,s3=.122,s2=.165,s1=.215,body=.252,chest=.232,neck=.165,head=.140)
    B('body','root',Z['body'])
    for a,b in(('s1','body'),('s2','s1'),('s3','s2'),('s4','s3'),('s5','s4'),('s6','s5'),('chest','body'),('neck','chest'),('head','neck')):B(a,b,Z[a])
    P=[A(0,.28,.16),A(0,.17,.20)]+[A(*z) for _,z in N];rs=[.014,.030]+[R[k] for k,_ in N];n=6;Q=spline(P,n);rr=np.interp(np.arange(len(Q))/n,np.arange(len(P)),rs);own=['s6','s6','s5','s4','s3','s2','s1','body','chest','neck'];own=['s6','s6','s5','s4','s3','s2','s1','body','chest','neck']
    for i,o in enumerate(own):p.t([tuple(x) for x in Q[i*n:(i+1)*n+1:3]],list(rr[i*n:(i+1)*n+1:3]),'Main',o,k=.05 if i>4 else .012,m=False,n=3)
    # head like a war horse: strong cheeks and a long snout
    hc=A(0,1.96,.12);p.e(tuple(hc),(.150,.150,.175),'Main','head',k=.07);p.e(tuple(hc+A(.070,-.045,.04)),(.075,.090,.095),'Main','head',k=.05);p.t([tuple(hc+A(0,-.03,.10)),tuple(hc+A(0,-.075,.27)),tuple(hc+A(0,-.110,.42))],[.092,.060,.058],'Main','head',k=.05,m=False);p.e(tuple(hc+A(0,-.115,.44)),(.062,.058,.035),'Light','head',k=.02);p.stud(tuple(hc+A(0,-.115,.44)),(0,-.1,1),(.034,.032,.012),'Mouth','head',.3)
    B('jaw','head',tuple(hc+A(0,-.14,.36)));p.eyelid(hc,(.88,.24,.46),.040,.044,iris='Iris',brow='Gold',h=1.6,fierce=1.5)
    for i in range(5):P0,n0=p.on(tuple(hc+A(0,-.02,.10+.07*i)),(0,1,.1));p.leaf(P0-n0*.006,U(A(0,.45,-1)),(0,1,.4),.085-.009*i,.030-.003*i,'Gold','head',mirror=False,seg=3,th=.25)
    for y,z,l in((-.06,-.02,.12),(-.12,.05,.10)):P0,n0=p.on(tuple(hc+A(0,y,z)),(1,-.2,-.1));p.spike([P0-n0*.01,P0+U(A(.9,-.1,-.5))*l*.5,P0+U(A(.8,.1,-.9))*l],[.026,.018,.001],'Gold','head',n=6)
    # crown of coral
    for pts,r in(([(0,.12,.0),(0,.25,.02),(0,.40,-.03)],.040),([(.045,.11,-.03),(.10,.22,-.03),(.13,.35,-.09)],.032),([(.095,.215,-.03),(.155,.27,.0),(.170,.34,.015)],.018),([(0,.10,-.10),(0,.21,-.15),(0,.33,-.24)],.034),([(.05,.07,-.11),(.09,.15,-.18),(.10,.25,-.27)],.026)):
        m=pts[0][0]>0;C_=spline([hc+A(*q) for q in pts],3);p.spike(list(C_),list(np.linspace(r,r*.45,len(C_))),'Fin','head',n=7,mirror=m,org=hc+A(pts[0][0]*(1 if pts[0][0]<.09 else .5),.10,pts[0][2]),young=.45);C_=[hc+A(pts[0][0]*(1 if pts[0][0]<.09 else .5),.10,pts[0][2])+(C_[-1]-hc-A(pts[0][0]*(1 if pts[0][0]<.09 else .5),.10,pts[0][2]))*(1-.45*p.AGE)];p.orb(C_[-1],(r*.62*(1-.3*p.AGE),)*3,'Fin3','head',mirror=m,n=7)
    # ears of fin, and a mane down the neck and back
    eb=hc+A(.125,.02,-.06);B('ear','head',tuple(eb),True)
    for i,(y,l) in enumerate(((.55,.21),(.12,.24),(-.32,.20))):p.leaf(eb+A(0,.02*(1-i),0),U(A(.75,y,-.65)),(-.5,0,-.8),l,.042,'Fin','ear',tip='Fin3',th=.14,mid='Fin2')
    T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
    def at(s):i=min(len(Q)-2,int(s));f=s-i;return Q[i]*(1-f)+Q[i+1]*f,U(T[i]*(1-f)+T[i+1]*f),np.interp(s,np.arange(len(Q)),rr)
    def bone(s):
        q=s/n;i=min(9,int(q));f=q-i
        if f<.25 and i>0 and own[i]!=own[i-1]:return (own[i],own[i-1],.5+2*f)
        if f>.75 and i<9 and own[i]!=own[i+1]:return (own[i],own[i+1],.5+2*(1-f))
        return own[i]
    out=lambda t:(lambda b:b if (b@A(0,0,-1))>0 else -b)(U(np.cross(t,(1,0,0))))   # away from the belly
    def back(s):
        c,t,r=at(s);b=U(np.cross((1,0,0),t));return c,t,r,b
    sg=1 if back(48)[3][2]<0 else -1
    for i,s in enumerate(np.arange(40,60.1,1.45)):
        c,t,r,b=back(s);b=b*sg;p.leaf(c+b*r*.85,U(b+t*.55),t,.17+.07*np.sin((s-40)/20*np.pi),.046,('Fin','Fin2')[i%2],bone(s),tip='Fin3',bend=.22,mirror=False,th=.16) if 0 else p.leaf(c+b*r*.85,U(b+t*.55),A(1,0,0),.18+.08*np.sin((s-40)/20*np.pi),.050,('Fin','Fin2')[i%2],bone(s),tip='Fin3',mirror=False,th=.14)
    # armor: rings of plates with a thorn on each side and on the back, plates over the belly
    s=9.;row=0
    while s<60.5:
        c,t,r,b=back(s);b=b*sg
        for j,a in enumerate((.42,1.02,1.62,2.16)):
            d=b*np.cos(a)+A(np.sin(a),0,0);P0,n0=p.on(tuple(c),tuple(d));f=U(t-n0*(t@n0));p.leaf(P0+n0*.002-f*(.02+.10*r),U(f+n0*.16),n0,.050+.36*r,.012+.34*r,('Main','Dark')[(row+j)%2] if j!=2 else 'Light',bone(s),tip='Light' if j!=2 else 'Gold',cut=.80,cup=1/r,th=.12,seg=3,base=.82)
        if row%2==0:
            d=b*np.cos(1.15)+A(np.sin(1.15),0,0);P0,n0=p.on(tuple(c),tuple(d));l=.05+.30*r;p.spike([P0-n0*.01,P0+n0*l*.5+t*l*.1,P0+n0*l*.9+t*l*.45],[l*.32,l*.20,.001],'Gold',bone(s),n=6)
        P0,n0=p.on(tuple(c),tuple(-b));f=U(t-n0*(t@n0));p.leaf(P0+n0*.001-f*(.02+.08*r),U(f+n0*.12),n0,.050+.32*r,.62*r+.006,'Belly',bone(s),tip='Line',cut=.80,mirror=False,cup=.9/r,th=.09,seg=4,base=.92);row+=1;s+=.75+4.4*r
    # breastplate with a glowing pearl
    P0,n0=p.on((0,1.44,.05),(0,-.05,1));p.orb(P0+n0*.018,(.050,.050,.030),'Glow','chest',mirror=False,n=12);p.spike([P0+n0*.022+(A(np.cos(a),np.sin(a),0))*.062 for a in np.linspace(0,2*np.pi,15)],[.0155]*15,'Gold','chest',n=6,mirror=False,base=1.,keep=True)
    # big fins like wings, and one on the back
    o=A(.215,1.44,-.04);B('f','chest',tuple(o),True);B('f2','f',tuple(o+A(.20,.08,-.09)),True)
    for i in range(8):a=-.75+i*.27;d=U(A(np.cos(a)*.95,np.sin(a),-.42));l=.40+.12*np.sin((i+.5)/8*np.pi);p.leaf(o+A(0,.012*(i-3.5),0),d,(-.35,0,-1),l*.50,.050,'Fin','f',th=.12,base=.8);p.leaf(o+d*l*.32+A(0,.012*(i-3.5),0),d,(-.35,0,-1),l*.72,.056,'Fin2','f2',tip='Fin3',th=.11,base=.9)
    p.e(tuple(o+A(-.01,0,0)),(.055,.080,.060),'Gold','f','fin',.01)
    B('d','body',(0,1.18,-.17))
    for i in range(6):a=-.75+i*.30;d=U(A(0,np.sin(a),-np.cos(a)));p.leaf((0,1.18+.03*(i-2.5),-.15),d,(1,0,0),.30+.07*np.sin((i+.5)/6*np.pi),.050,('Fin','Fin2')[i%2],'d',tip='Fin3',mirror=False,th=.13)
    p.seat=(-.06,0);p.smax=1.62;return p
Plume.BABY=dict(Plume.BABY,s=(.92,.78,.86),chest=(.98,.86,.98),body=(.98,.86,.98),neck=(1.06,.72,.98),f=(.72,.74,.74),d=(.8,.8,.8))
if __name__=='__main__':pet.LIGHT=.30;pack(seahorse,COL,sys.argv[1],'seahorse',kind='seahorse',mouth=(0,1.84,.60))
