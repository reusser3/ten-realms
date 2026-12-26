from pet import *
def quad(p,L=.42,W=.23,D=.24,leg=.36,lr=.085,ur=.12,foot=(.095,.06,.12),neck=(.20,.24),nr=.15,head=(.20,.19,.20),chest=1.,rump=1.,col='Main',low=None,footc=None,baby=None,bs=.6,seat=.02,st=.62,bk=0,hipz=.72):
    """A four legged body with a neck and a head. Returns the places other pieces hang on."""
    if p.age:
        q=dict(leg=.62,L=.68,W=.86,D=.84,neck=.62,nr=.86,head=1.10,lr=.98,ur=.86,foot=.92);q.update(baby or {});q={k:1+(v-1)*p.age for k,v in q.items()};leg*=q['leg'];L*=q['L'];W*=q['W'];D*=q['D'];neck=(neck[0]*q['neck'],neck[1]*q['neck']);nr*=q['nr'];head=tuple(h*q['head'] for h in head);lr*=q['lr'];ur*=q['ur'];foot=tuple(f*q['foot'] for f in foot);p.scale=1+(bs-1)*p.age
    y=leg+D*.80;bc=A(0,y,0);hc=A(0,y+D*.35+neck[0],L*.72+neck[1]);low=low or col
    p.bone('body','root',(0,y,0));p.bone('head','body',(0,y+D*.3,L*.72));p.bone('tail','body',(0,y+D*.25,-L*.95));p.bone('tip','tail',(0,y+D*.3,-L*1.5))
    p.e((0,y,L*.36),(W*chest,D*chest,L*.70),col);p.e((0,y+bk*D,-L*.40),(W*rump,D*rump*.97,L*.66),col,k=.12)
    for n,z,X in(('f',L*hipz,W*chest*st),('b',-L*(hipz+.02),W*rump*st)):
        p.bone(n,'body',(X,y-D*.15,z),True);p.e((X,y-D*.22,z),(ur*.92,ur*1.35,ur*1.1),col,n);p.c((X,y-D*.35,z),(X,leg*.42+.02,z-(.02 if n=='b' else 0)),ur*.86,lr,low,n,k=.05);p.c((X,leg*.42+.02,z-(.02 if n=='b' else 0)),(X,foot[1],z+.005),lr,lr*.95,low,n,k=.03);p.e((X,foot[1]*.82,z+foot[2]*.30),foot,footc or low,n,k=.03)
        p.paintf(lambda q:np.where(1,q[:,1]-.0,0)*1.+9,col)
    p.pt.clear();p.c((0,y+D*.25,L*.62),tuple(hc-A(0,.02,.05)),nr*1.15,nr*.92,col,'head',k=.10);p.e(tuple(hc),head,col,'head',k=.05);p.seat=(L*seat,0);return NS(y=y,L=L,W=W,D=D,leg=leg,hc=hc,hr=A(*head),X=W*st,top=y+D,z0=-L*1.02,lr=lr)
def muzzle(p,q,l=.13,r=(.095,.075),drop=.05,col='Belly',nose='Nose',nr=(.036,.026,.02),mouth=True,k=.04,fwd=.62):
    h=q.hc;m=A(0,h[1]-drop,h[2]+q.hr[2]*fwd);f=1-.20*p.age;l*=f;p.e(tuple(m+A(0,0,l*.45)),(r[0],r[1],l),col,'head',k=k);q.m=m+A(0,0,l*.5);q.ml=l
    if nose:p.stud(q.m,(0,.42,1),nr,nose,'head',.2)
    if mouth:smile(p,q.m-A(0,r[1]*.05,0),r[0]*.62)
def smile(p,o,w,dy=-.34,curve=.30,r=.0075,col='Eye',bone='head'):p.late.append(NS(smile=1,o=o,w=w,dy=dy,curve=curve,r=r,col=col,bone=bone))
def eyes(p,q,x=.62,y=.12,z=.80,w=.040,h=.052,**k):
    f=1+.22*p.age;p.eye(q.hc,(x,y,z),w*f,h*f,**{**(dict(lid=None) if p.b else {}),**{a:b for a,b in k.items() if not(p.b and a=='lid')}})
def ear(p,c,r,rt,col='Main',inn='Inner',bone='head',k=.03,g='skin',d=.5):
    c=A(*c);p.e(tuple(c),r,col,bone,g,k,rt)
    if inn:R=rot(rt);f=R@A(0,0,1);p.paint(tuple(c+f*r[2]*.95-R@A(0,r[1]*.08,0)),(r[0]*.62,r[1]*.74,r[2]*.9),inn,rt,g=g,only=[col])
def feathers(p,root,tipz,n,L,W,col,bone,ang=(10,80),g='wing',y=0,T=.018,tier=None):pass
def wing(p,o,S,cols,g='wing',bone='w',n=6,sweep=1.,thick=.022,up=.0):
    """A spread wing: an arm, then rows of round tipped feathers. S is its length"""
    o=A(*o);p.bone(bone,'body',tuple(o),True);j=o+A(S*.42,S*(.26+up),-S*.02);e=o+A(S*.80,S*(.30+up),-S*.10);p.bone(bone+'2',bone,tuple(j),True)
    p.t([tuple(o),tuple(j),tuple(e)],[S*.085,S*.075,S*.045],cols[0],bone,g,.03)
    for row,(ln,c) in enumerate(((.62,cols[-1]),(.40,cols[1] if len(cols)>2 else cols[-1]),(.22,cols[0]))):
        for i in range(n+(row<2)):
            t=i/(n-.0);a=o+(j-o)*min(1,t*1.7) if t<.59 else j+(e-j)*((t-.59)/.41);ang=np.radians(8+72*t**1.25*sweep);d=A(np.sin(ang)*.95,-.10+.16*t,-np.cos(ang));l=S*ln*(.72+.5*t);b=a+d*l;off=A(0,(.010-.013*row)*-1*S*1.4,0)
            p.add_flat(a+off,b+off,S*(.085-.010*row),thick*(1-.12*row),c,bone+('2' if t>.5 else ''),g)
def tuft(p,c,d,l,r,col,bone,g='skin',k=.03,m=None):c=A(*c);d=A(*d)/np.linalg.norm(d);p.c(tuple(c),tuple(c+d*l),r,r*.18,col,bone,g,k,m)
def _flat(s,a,b,w,th,col,bone,g):
    """A feather: long, flat and round at the end"""
    a,b=np.asarray(a,float),np.asarray(b,float);d=b-a;l=np.linalg.norm(d);z=d/l;x=np.cross(A(0,1,0),z);x/=np.linalg.norm(x)+1e-9;y=np.cross(z,x);R=np.c_[x,y,z];c=(a+b)/2;r=A(w,th,l*.54);m=np.full(3,max(r));s.add(lambda p:ell(p,c,r,R),c-m,c+m,col,bone,g,.006,abs(c[0])>1e-6)
Pet.add_flat=_flat
_b=Pet.build
def build(s,**k):
    L=[z for z in s.late if hasattr(z,'smile')];s.late=[z for z in s.late if not hasattr(z,'smile')];s.kk=1
    for z in L:
        P=[]
        for t in np.linspace(-1,1,7):
            d=A(t*z.w*7.2,z.dy+z.curve*t*t,1);d/=np.linalg.norm(d);P.append(tuple(s.surf(z.o,d)))
        s.t(P,[z.r*.75,z.r,z.r,z.r*.75],z.col,z.bone,'line',.002,m=False,n=2);s.gh['line']=.0052
    return _b(s,**k)
Pet.build=build
def shroom(p,c,d,s,cap='Cap',stem='Stem',bone='head',m=None,dot=True):
    c=A(*c);d=A(*d)/np.linalg.norm(d);t=c+d*s*1.1;p.c(tuple(c),tuple(t),s*.30,s*.24,stem,bone,'hard',.01,m);x=np.degrees(np.arctan2(d[0],d[1]));p.e(tuple(t+d*s*.18),(s*.78,s*.46,s*.78),cap,bone,'hard',.004,(0,0,-x),m)
    if dot:
        for a in(0,2.1,4.2):q=A(np.cos(a)*.62,.62,np.sin(a)*.62);p.stud(tuple(t+d*s*.18),tuple(q+d*.2),(s*.17,s*.17,s*.06),'Dot',bone,.4,m if m is not None else abs(c[0])>1e-6,'hard')
