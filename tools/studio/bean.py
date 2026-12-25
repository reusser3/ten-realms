"""The bean: the body every player has. Everything is made of pieces with a color slot, so colors can change in the game,
and with a weight for arms and legs, so it can walk. Realms add their outfits in realm_*.py."""
import numpy as np, json, base64, os
from sculpt import ell,cone,su,sm,cut,both,ax,V
from chunky import boxy,SH
from skimage.measure import marching_cubes
import fast_simplification as fs
from scipy.spatial import cKDTree
q=SH['bean'];HC=V(*q['hc']);HR=V(*q['hr']);TC=V(*q['tc']);TR=V(*q['tr']);SX,SY=q['sh'];WX,WY=q['wr'];A0,A1=q['arm'];H=q['hand'];HY=q['hip'];LX=q['lx'];LR=q['leg'];F=q['foot'];NK=q['neck'];EY=HC[1]+q['ey'];EX=HR[0]*q['ex'];EW,EH=q['eye'];TOP=HC[1]+HR[1];HEM=HY+.035
EX2,EY2=(SX+WX)/2+.018,(SY+WY)/2+.012;U=V(WX-EX2,WY-EY2)/np.hypot(WX-EX2,WY-EY2);HAND=(WX+U[0]*H*.75,WY+U[1]*H*.75,.030)
head=lambda p:boxy(p,HC,HR,2.25)
torso=lambda p:sm(.05,boxy(p,TC,TR,2.35),cone(p,(0,SY-.01,0),(SX*.9,SY-.012,0),A0*1.05,A0*1.08))
core=lambda p:su(head(p),torso(p),q['k'])
arm=lambda p,g=0:su(cone(p,(SX,SY-.01,0),(EX2,EY2,-.012),A0+g,A0*.98+g),cone(p,(EX2,EY2,-.012),(WX,WY,.022),A0*.98+g,A1+g),.03)
along=lambda p:(p[...,0]-WX)*U[0]+(p[...,1]-WY)*U[1]   # how far down the arm, 0 at the wrist
ZS=np.linspace(0,.6,600)
def fr(x,y,f=core):return ZS[np.argmin(abs(f(np.stack([abs(ZS*0+x),ZS*0+y,ZS],-1))))]
def bk(x,y,f=core):return -fr(x,y,f)
def armw(v):p=abs(v)*V(1,0,0)+v*V(0,1,1);return np.clip(.5+(torso(p)-arm(p))/.075,0,1)*(v[:,1]<NK+.03)
def legw(v):return np.clip((.262-v[:,1])/.085,0,1)
LIMIT=42000
class Bag:
    """Pieces of one outfit, hair style or face"""
    def __init__(s):s.L=[];s.F={}
    def add(s,f,lo,hi,slot,g=.0068,w=None,keep=.13,mirror=True):
        axs=[np.arange(a,b+g,g) for a,b in zip(lo,hi)];d=f(np.stack(np.meshgrid(*axs,indexing='ij'),-1))
        if d.min()>0:print('  empty',slot);return
        v,i,_,_=marching_cubes(d,0,spacing=(g,)*3);v=v+V(*lo)
        if len(i)>300:v,i=fs.simplify(v.astype(np.float32),i.astype(np.int32),1-keep*.55,agg=4);v=v.astype(float)
        s.finish(f,v,i,slot,w)
    def finish(s,f,v,i,slot,w):
        e=.0012;n=np.stack([f(v+V(*o))-f(v-V(*o)) for o in((e,0,0),(0,e,0),(0,0,e))],-1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        t=np.cross(v[i[:,1]]-v[i[:,0]],v[i[:,2]]-v[i[:,0]])
        if (t*n[i[:,0]]).sum()<0:i=i[:,::-1]
        s.put(v,n,i,slot,w);s.F[len(s.L)-1]=(f,slot,w)
    def put(s,v,n,i,slot,w=None):
        W=np.zeros(len(v)) if w is None else (w(v) if callable(w) else np.full(len(v),float(w)));kind=0 if w is None else (3 if w is legw or w=='leg' else 1)
        bone=np.where(v[:,0]<0,kind,kind+1) if kind else np.zeros(len(v),int);s.L.append((v,n,i,slot,W,bone))
    def ball(s,c,r,slot,fwd=(0,0,1),end=np.pi,m=18,w=None):
        """A smooth ball (or part of one) squashed to the radii r, with its pole along fwd"""
        f=V(*fwd)/np.linalg.norm(fwd);u=np.cross(V(0,1,.001),f);u/=np.linalg.norm(u);x=np.cross(f,u);k=max(4,int(end/.26));P=[]
        for a in np.linspace(0,end,k):
            for b in np.linspace(0,2*np.pi,m+1):P.append(f*np.cos(a)+(u*np.cos(b)+x*np.sin(b))*np.sin(a))
        N=np.array(P);I=[]
        for i in range(k-1):
            for j in range(m):z=i*(m+1)+j;I+=[[z,z+m+1,z+1],[z+1,z+m+1,z+m+2]]
        r=V(*r);n=N/r;n/=np.linalg.norm(n,axis=1,keepdims=True);s.put(N*r+V(*c),n,np.array(I),slot,w)
    def save(s):
        # Stay light enough for phones: thin out the biggest pieces of very detailed outfits
        for _ in range(4):
            T=sum(len(x[2]) for x in s.L);big=[k for k in s.F if len(s.L[k][2])>350]
            if T<=LIMIT or not big:break
            tb=sum(len(s.L[k][2]) for k in big);r=max(.3,(LIMIT*.97-(T-tb))/tb)
            for k in big:
                v0,n0,i0,slot,w0,b0=s.L[k];v,i=fs.simplify(v0.astype(np.float32),i0.astype(np.int32),1-r,agg=3);v=v.astype(float);_,j=cKDTree(v0).query(v,3);n=n0[j[:,0]]*2+n0[j[:,1]]+n0[j[:,2]];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;t=np.cross(v[i[:,1]]-v[i[:,0]],v[i[:,2]]-v[i[:,0]]);i=i[:,::-1] if (t*n[i[:,0]]).sum()<0 else i;s.L[k]=(v,n,i,slot,w0[j].mean(1),b0[j[:,0]])
        slots=[];P,N,I,S,W,B=[],[],[],[],[],[];n=0
        for v,m,i,slot,w,b in s.L:
            if slot not in slots:slots.append(slot)
            P.append(v);N.append(m);I.append(i+n);S.append(np.full(len(v),slots.index(slot)));W.append(w);B.append(b);n+=len(v)
        P,N,I,S,W,B=[np.concatenate(x) for x in(P,N,I,S,W,B)];e=lambda a:base64.b64encode(a.tobytes()).decode();assert n<65536,n
        return dict(slots=slots,p=e((np.clip(P/1.6,-1,1)*32767).astype(np.int16)),m=e((np.clip(N,-1,1)*127).astype(np.int8)),s=e(S.astype(np.uint8)),w=e((W*255).astype(np.uint8)),b=e(B.astype(np.uint8)),i=e(I.astype(np.uint16)),t=len(I))
# ---------- pieces that costumes share
def skin(b,cover=None):
    ny=EY-.050;nz=fr(0,ny)
    def f(p):
        p=ax(p);d=core(p);d=su(d,ell(p,(HR[0]*.985,EY-.035,-.01),(.030,.046,.036)),.02);d=su(d,ell(p,(0,ny,nz+.004),(.024,.019,.022)),.018);d=cut(d,p[...,1]-(NK-.05),.002);return both(d,cover(p),.004) if cover else d
    b.add(f,(-.27,NK-.06,-.24),(.27,TOP+.01,.27),'Skin',.0070)
def handf(p):
    p=ax(p);h=H;x,y,z=HAND;d=boxy(p,HAND,(h*.86,h*1.02,h*.98),2.3);d=su(d,cone(p,(x-h*.30,y+h*.25,z+h*.70),(x-h*.62,y-h*.35,z+h*1.0),h*.36,h*.32),h*.18)
    for t in(-.36,.12):d=cut(d,cone(p,(x+h*.95,y-h*.35,z+h*t),(x-h*.1,y-h*1.2,z+h*t),h*.055,h*.055),h*.10)
    return d
def hands(b,slot='Skin',g=0):b.add(lambda p:handf(p)-g,(-.50,WY-H*2.4,-.09),(.50,WY+H*1.1,.15),slot,.0064,armw)
def shirt(b,slot,g=.010,sleeve=0.,hem=HEM,neck=NK,wave=None,puff=0,name=None):
    def f(p0):
        p=ax(p0);s=along(p);d=su(core(p)-g,arm(p,.004+puff*np.exp(-((s+.055)/.045)**2)),.035);d=cut(d,p[...,1]-(hem+(wave(p0) if wave else 0)),.012);d=cut(d,-(p[...,1]-(neck-p[...,2]*.10)),.012);return np.maximum(d,np.where(p[...,0]>SX,s+sleeve-.004,-9))+np.sin(p0[...,0]*40+p0[...,1]*22)*.0014
    b.add(f,(-.42,hem-.05,-.25),(.42,neck+.06,.27),slot,.0070,armw,.15)
def cuffs(b,slot,r=1.22,at=.004,h=.016):b.add(lambda p:(lambda p:both(cone(p,(EX2,EY2,-.012),(WX+U[0]*.02,WY+U[1]*.02,.024),A1*1.02,A1*r),abs(along(p)+at)-h,.012))(ax(p)),(-.43,WY-.05,-.10),(.43,WY+.11,.14),slot,.0062,armw,.18)
def pants(b,slot,g=0,low=.075):b.add(lambda p:(lambda p:cut(su(cone(p,(LX,HY+.03,0),(LX,.085,0),LR*1.03+g,LR*.98+g),both(torso(p)-.003-g,p[...,1]-(HEM+.02),.004),.03),p[...,1]-low,.01))(ax(p)),(-.26,.06,-.23),(.26,HEM+.03,.23),slot,.0074,legw)
def shoef(p,g=0):p=ax(p);X=LX*1.04;d=sm(.035,boxy(p,(X,F[1]*.88,F[2]*.30),(F[0]+g,F[1]+g,F[2]+g),2.4),cone(p,(X,.055,-.004),(X,.108,-.002),LR*1.02+g,LR*1.10+g));return d
def shoes(b,slot,sole='Soles',cuff=None,top=.118,g=0):
    b.add(lambda p:cut(cut(shoef(p,g),-(p[...,1]-top),.008),p[...,1]-.014,.003),(-.20,.01,-.11),(.20,top+.01,.17),slot,.0062,legw,.18);b.add(lambda p:both(shoef(p,.004+g),abs(p[...,1]-.0125)-.0125,.005),(-.21,-.004,-.11),(.21,.03,.17),sole,.0058,legw,.2)
    if cuff:b.add(lambda p:(lambda p:both(cone(p,(LX*1.04,top-.02,-.002),(LX*1.04,top+.02,-.002),LR*1.17+g,LR*1.26+g),abs(p[...,1]-top)-.018,.013))(ax(p)),(-.20,top-.025,-.11),(.20,top+.025,.11),cuff,.0060,legw,.18)
def belt(b,y,slot,buckle='Buckle',bw=.021,g=.021,gem=None):
    b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-g,abs(p[...,1]-y)-bw,.010),(-.27,y-.03,-.25),(.27,y+.03,.25),slot,.0064);z=fr(0,y,lambda p:core(p)-g);b.ball((0,y,z-.006),(.036,.034,.020),buckle,end=np.pi*.6)
    if gem:b.ball((0,y,z+.008),(.021,.020,.012),gem,end=np.pi*.6)
# ---------- faces
def face(b,kind):
    s0=lambda x,y,g=.006:(x,y,fr(abs(x),y)+g)
    for s in(-1,1):
        z=fr(EX,EY);t=np.arctan2(fr(EX-.02,EY)-fr(EX+.02,EY),.04)*s
        if kind=='Happy':
            T=np.linspace(-1,1,7);g=lambda t:s0(s*EX+t*EW*1.15,EY+.016*(1-t*t)-.004);b.add(lambda p:np.minimum.reduce([cone(p,g(a),g(c),.0095,.0095) for a,c in zip(T[:-1],T[1:])]),(s*EX-.06,EY-.04,z-.06),(s*EX+.06,EY+.04,z+.04),'Eyes',.0038,None,.4);continue
        b.ball((s*EX,EY,z-.012),(EW,EH,.026),'Eyes',(np.sin(t),0,np.cos(t)),np.pi*.55,24);b.ball((s*EX+EW*.30,EY+EH*.38,z+.0125),(EW*.30,EH*.25,.004),'Shine',end=np.pi*.6,m=12);b.ball((s*EX-EW*.30,EY-EH*.42,z+.0115),(EW*.16,EH*.12,.003),'Shine2',end=np.pi*.6,m=10)
        if kind=='Lashes':
            for a,(dx,dy) in enumerate(((.030,.030),(.040,.012),(.018,.044))):x,y=s*(EX+EW*(.75,.95,.40)[a]),EY+EH*(.62,.30,.88)[a];b.add(lambda p:cone(p,s0(x,y,.004),(x+s*dx*.8,y+dy*.75,fr(abs(x),y)+.006),.0075,.003),(min(x,x+s*.05)-.012,y-.012,z-.07),(max(x,x+s*.05)+.012,y+.06,z+.05),'Eyes',.0036,None,.4)
    by=EY+EH*1.62;bt=.0135 if kind!='Lashes' else .0090;dn=0 if kind in('Happy','Lashes','Big smile') else 1
    b.add(lambda p:np.minimum(cone(p,s0(EX*.50,by-.012*dn),s0(EX*1.55,by+.012*dn),bt,bt*.72),cone(p,s0(-EX*.50,by-.004*dn),s0(-EX*1.55,by+.026*dn+.004),bt,bt*.72)),(-.17,by-.05,.05),(.17,by+.06,.28),'Hair',.0044,None,.3)
    my=EY-EH-.052
    if kind in('Big smile','Happy'):
        z=fr(0,my);b.add(lambda p:cut(ell(p,(0,my+.014,z-.004),(.056,.050,.018)),-(p[...,1]-my-.012-abs(p[...,0])*.10),.004),(-.07,my-.05,z-.04),(.07,my+.04,z+.03),'Mouth',.0040,None,.3);b.add(lambda p:both(ell(p,(0,my+.014,z-.002),(.049,.046,.018)),np.maximum(abs(p[...,1]-my-.004)-.008,-9),.004),(-.06,my-.03,z-.04),(.06,my+.03,z+.03),'Teeth',.0038,None,.3)
    elif kind not in('Moustache','Big beard'):
        T=np.linspace(-1,1,9);w,lift=(.052,.010) if kind!='Lashes' else (.040,0);g=lambda t:s0(w*t+(.012 if lift else 0),my+.017*t*t+lift*t);b.add(lambda p:np.minimum.reduce([cone(p,g(a),g(c),.0068,.0068) for a,c in zip(T[:-1],T[1:])]),(-.08,my-.03,.1),(.09,my+.05,.28),'Mouth',.0036,None,.4)
    if kind=='Freckles':
        for s in(-1,1):
            for x,y in((.098,.012),(.120,-.004),(.104,-.018)):b.ball((s*x,my+.050+y,fr(x,my+.050+y)),(.0058,.0058,.003),'Freckles',end=np.pi*.6,m=8)
    if kind in('Lashes','Happy'):
        for s in(-1,1):y=EY-EH*1.05;b.ball((s*.118,y,fr(.118,y)-.003),(.024,.015,.006),'Cheeks',(s*.35,0,1),np.pi*.55,16)
    bz=fr(0,my)
    if kind in('Moustache','Big beard'):
        def f(p):
            z=ax(p);d=sm(.02,cone(z,(.014,my+.022,bz+.020),(.075,my+.002,fr(.075,my)+.012),.029,.019),cone(z,(.075,my+.002,fr(.075,my)+.012),(.118,my+.030,fr(.118,my+.03)+.006),.019,.005))
            if kind=='Big beard':d=su(d,sm(.05,ell(z,(0,my-.052,bz*.72),(HR[0]*.80,.105,bz*.50)),cone(z,(HR[0]*.80,EY-.02,bz*.30),(HR[0]*.62,my-.03,bz*.62),.048,.066),cone(z,(0,my-.10,bz*.95),(0,my-.215,bz*1.02),.085,.030)),.012);d=cut(d,ell(p,(0,my-.034,bz+.056),(.036,.011,.034)),.008)
            return d+np.sin(z[...,0]*95+p[...,1]*18)*.0026
        b.add(f,(-.25,my-.27,-.03),(.25,EY+.05,.32),'Hair',.0062,None,.2)
# ---------- hair. low=True keeps only what shows under a hat
def capcut(p,lift,low=.30,g=0):
    z=ax(p);d=ell(p,(0,HC[1]+.012,-.014),(HR[0]*1.075+g,HR[1]*1.06+g,HR[2]*1.09+g));lim=HC[1]+HR[1]*lift-.10*np.clip(z[...,0]/HR[0]-.62,0,1);d=cut(d,np.maximum(-(z[...,2]+.02),p[...,1]-lim),.03);return cut(d,p[...,1]-(HC[1]-HR[1]*low),.03)
swirl=lambda p,a=.004,k=96:np.sin((p[...,0]+p[...,2]*.5-p[...,1]*.5)*k)*a
def hairf(kind):
    x,y,z=HR;T=TOP
    if kind=='Quiff':return lambda p:sm(.05,capcut(p,.50),ell(p,(-.02,T-.015,z*.42),(x*.80,.070,z*.52)),ell(p,(-x*.38,T+.022,z*.40),(x*.44,.052,z*.42)),cone(p,(-x*.45,T-.01,z*.6),(-x*.86,T-.055,z*.62),.040,.014))+swirl(p)
    if kind=='Short':return lambda p:capcut(p,.60,.10,-.004)+swirl(p,.0012,190)
    if kind=='Side sweep':return lambda p:sm(.05,capcut(p,.55),ell(p,(.05,T-.030,z*.36),(x*.92,.064,z*.66)),cone(p,(.10,T-.045,z*.72),(-x*.98,T-.150,z*.42),.066,.026),cone(p,(.12,T-.05,z*.55),(x*1.00,T-.125,z*.40),.052,.024))+np.sin((p[...,1]*1.1+p[...,0]*.55)*85)*.0036
    if kind=='Long':return lambda p:sm(.05,capcut(p,.55,.55,.006),cone(ax(p),(x*.98,HC[1]+.12,.02),(x*1.13,NK-.065,.035),.056,.040),ell(p,(0,HC[1]-.06,-z*.80),(x*1.10,.285,z*.46)),cone(p,(.04,T-.02,z*.55),(-x*.80,T-.110,z*.74),.050,.028),cone(p,(.04,T-.02,z*.55),(x*.90,T-.120,z*.62),.046,.026),ell(p,(0,T-.015,0),(x*.86,.050,z*.9)))+swirl(p,.0032,80)
    if kind=='Ponytail':return lambda p:sm(.035,capcut(p,.52,.05),ell(p,(0,T-.02,z*.30),(x*.84,.048,z*.66)),cone(p,(.05,T-.02,z*.55),(-x*.86,T-.115,z*.66),.044,.018),cone(p,(0,T-.01,-z*.8),(0,T+.030,-z*1.42),.050,.082),cone(p,(0,T+.030,-z*1.42),(.02,T-.150,-z*1.86),.082,.070),cone(p,(.02,T-.150,-z*1.86),(.045,T-.300,-z*1.66),.070,.010))+swirl(p,.0034,85)
    if kind=='Curly':
        C=[];n=70
        for i in range(n):
            u=1-1.32*i/(n-1);a=i*2.39996;r=np.sqrt(max(0,1-u*u));c=V(np.cos(a)*r*x*1.10,HC[1]+.015+u*y*1.02,np.sin(a)*r*z*1.10-.012)
            if c[2]>-.02 and c[1]<HC[1]+y*.62:continue
            C.append(c)
        def f(p):
            d=capcut(p,.60)
            for c in C:d=su(d,np.linalg.norm(p-c,axis=-1)-.064,.016)
            return d
        return f
    if kind=='Buns':return lambda p:sm(.02,capcut(p,.54),ell(ax(p),(x*.70,T+.030,-.01),(.082,.080,.082)),ell(p,(0,T-.012,z*.25),(x*.80,.044,z*.68)),cone(p,(0,T-.015,z*.6),(-x*.84,T-.120,z*.64),.042,.022),cone(p,(0,T-.015,z*.6),(x*.84,T-.120,z*.64),.042,.022))+swirl(p,.0032,85)
    if kind=='Mohawk':
        def f(p):
            d=capcut(p,.56,.10,-.008)
            for i in range(6):a=-.62+i*.44;c,s=np.cos(a),np.sin(a);d=su(d,cone(p*V(1.25,1,1),(0,HC[1]+y*.93*c,-s*z*.93+.01),(0,HC[1]+y*.93*c+.150*c+.02,-s*z*.93-.150*s+.02),.062,.012),.03)
            return d
        return f
    if kind=='Braids':
        def f(p):
            z0=ax(p);d=sm(.03,capcut(p,.54,.20),ell(p,(0,T-.012,z*.22),(x*.82,.044,z*.70)),cone(p,(.0,T-.015,z*.6),(-x*.86,T-.120,z*.62),.042,.022),cone(p,(0,T-.015,z*.6),(x*.86,T-.120,z*.62),.042,.022));P=[(x*1.06,HC[1]-.03),(x*1.17,HC[1]-.095),(x*1.22,HC[1]-.160),(x*1.22,HC[1]-.222),(x*1.18,HC[1]-.275)]
            for i,(a,b0) in enumerate(P):d=su(d,ell(z0,(a,b0,.065+i*.010),(.050-i*.003,.043,.046-i*.002)),.010)
            return su(d,cone(z0,P[-1]+(.108,),(x*1.12,HC[1]-.345,.120),.026,.008),.01)
        return f
HAIR=['Quiff','Short','Side sweep','Long','Ponytail','Curly','Buns','Mohawk','Braids'];FACES=['Smirk','Big smile','Lashes','Freckles','Happy','Moustache','Big beard']
def shared():
    out={'hair':{},'under':{},'face':{}}
    for k in HAIR:
        f=hairf(k);b=Bag();b.add(f,(-.36,NK-.16,-.44),(.36,TOP+.22,.32),'Hair',.0066,None,.34);out['hair'][k]=b.save();LOW=HC[1]+HR[1]*.40
        if k!='Mohawk':b=Bag();b.add(lambda p:cut(f(p),-(p[...,1]-LOW),.006),(-.36,NK-.16,-.44),(.36,LOW+.02,.32),'Hair',.0066,None,.34);out['under'][k]=b.save()
        else:b=Bag();b.add(lambda p:cut(capcut(p,.4,.1,-.008),-(p[...,1]-LOW),.006),(-.36,NK,-.3),(.36,LOW+.02,.32),'Hair',.0066,None,.34);out['under'][k]=b.save()
    for k in FACES:b=Bag();face(b,k);out['face'][k]=b.save()
    b=Bag();skin(b);out['head']=b.save();b=Bag();hands(b);out['hands']=b.save();return out
if __name__=='__main__':
    os.makedirs('beans',exist_ok=True);o=shared();json.dump(o,open('beans/shared.json','w'));print(os.path.getsize('beans/shared.json')//1024,'KB')
    for k in('hair','under','face'):print(k,{a:b['t'] for a,b in o[k].items()})
    print(o['head']['t'],o['hands']['t'])
