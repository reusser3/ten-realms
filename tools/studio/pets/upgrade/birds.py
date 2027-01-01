"""What the toucan and the parrot share: body, feathers and legs"""
from plume import *
sm=lambda t,a,b:float(np.clip((t-a)/(b-a),0,1))
def body(p,hc,h):
    B=p.bone
    B('body','root',(0,.76,-.06));B('chest','body',(0,.84,.05));B('neck','chest',(0,1.04,.15));B('head','neck',tuple(hc-A(0,.09,.06)));B('tail','body',(0,.70,-.32));B('tip','tail',(0,.58,-.62))
    p.e((0,.90,.08),(.245,.265,.235),'Main','chest',k=.09,rt=(-20,0,0));p.e((0,.76,-.10),(.205,.205,.255),'Main','body',k=.12,rt=(-24,0,0));p.e((0,.70,-.28),(.120,.095,.140),'Main','body',k=.10)
    p.t([(0,.98,.11),(0,1.16,.19),tuple(hc-A(0,.03,.03))],[.200,.150,.138],'Main','neck',k=.09,m=False);p.e(tuple(hc),(.158*h,.152*h,.168*h),'Main','head',k=.05)
def feathers(p,hc,h,paint):
    """paint(row, number, angle, down) gives the color and the color of the tip"""
    rows=15;C0=hc-A(0,.105,.03);C1=A(0,.70,-.03)
    for r in range(rows):
        t=r/(rows-1);o=C0+(C1-C0)*t+A(0,0,.05*np.sin(t*np.pi));m=6 if t<.25 else 8
        for i in range(m):
            a=(i+.5*(r%2))/(m-1)*np.pi
            if a>np.pi:continue
            d=A(np.sin(a),-.10-.25*t+(.25*t if a>1.6 else 0),np.cos(a));l=.095+.050*t
            col,tip=paint(r,i,a,t)
            bn=('neck','chest',1-sm(t,.22,.42)) if t<.42 else ('chest','body',1-sm(t,.62,.92));bn=bn if .01<bn[2]<.99 else (bn[0] if bn[2]>.5 else bn[1])
            p.coat(tuple(o),d,l,l*.36,col,bn,flow=(d[0]*.15,-1,-.45 if a<1.6 else -.75),lift=.16,tip=tip,mirror=.02<a<np.pi-.02,bend=-.10,seg=3)
def legs(p,X,thigh,ends):
    # legs: feathered thigh, scaled shin that bends back, big talons
    hip,kn,an,ft=A(X*.95,.66,-.06),A(X*1.12,.50,.055),A(X*1.12,.265,-.085),A(X*1.12,.05,-.015);B=p.bone;B('b','body',tuple(hip),True);B('b2','b',tuple(kn),True);B('b3','b2',tuple(an),True)
    p.e(tuple(hip+A(.005,-.03,.02)),(.105,.145,.125),'Main','b',k=.07);p.c(tuple(hip+A(0,-.06,.03)),tuple(kn),.090,.066,'Main','b',k=.05);p.c(tuple(kn),tuple(an),.055,.036,'Leg','b2','hard',.02);p.c(tuple(an),tuple(ft),.036,.034,'Leg','b3','hard',.02);p.e(tuple(an),(.040,.040,.040),'Leg','b3','hard',.015)
    for r,(y,l) in enumerate(((.09,.16),(.03,.145),(-.02,.12))):
        for i in range(8):a=i/8*2*np.pi+r*.4;d=A(np.sin(a),0,np.cos(a));o=hip+(kn-hip)*(.55+.18*r)+A(0,.02,0);p.leaf(o+d*(.088-.010*r),U(d*.12+A(0,-1,.25)),d,l,.040,thigh[r],'b' if r<2 else 'b2',tip=ends[r],bend=-.10,seg=3)
    for a,l in((-.50,.150),(0,.180),(.50,.150),(np.pi,.115)):
        d=A(np.sin(a),0,np.cos(a));q=ft+A(0,.005,0);e=q+d*l;e[1]=.032;mid=q+d*l*.55;mid[1]=.056;p.t([tuple(q),tuple(mid),tuple(e)],[.036,.030,.025],'Leg','b3','hard',.012,m=True,n=3);p.spike([e+d*.006,e+d*.044+A(0,.012,0),e+d*.084+A(0,-.026,0)],[.021,.015,.001],'Claw','b3',n=6)
        if a<3:
            for i in range(3):c=q+(e-q)*(.42+.22*i);p.stud(tuple(c),(0,1,.2),(.024,.016,.006),'Leg2','b3',.3,g='hard')
    for c0,c1,bn in((kn,an,'b2'),(an,ft,'b3')):
        for i in range(4):c=c0+(c1-c0)*(i+.7)/4.4;p.stud(tuple(c),(0,.12,1),(.034,.022,.007),'Leg2',bn,.35,g='hard')
