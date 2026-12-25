"""Sculpts smooth cartoon people from blended soft shapes and saves them as meshes. Height is 1, facing +z, x is mirrored."""
import numpy as np, json, base64, sys, time
from skimage.measure import marching_cubes
GS=1.2
SIMPLE=0   # share of triangles to drop from single-color pieces
V=lambda *a:np.array(a,float)
def ell(p,c,r):
    r=V(*r);q=(p-V(*c));k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-9)
def cone(p,a,b,ra,rb,flat=1):
    a=V(*a);b=V(*b);pa=p-a;ba=b-a;h=np.clip((pa@ba)/(ba@ba),0,1);d=pa-h[...,None]*ba
    if flat!=1:d=d*V(1,1,1/flat)
    return np.linalg.norm(d,axis=-1)-(ra+(rb-ra)*h)
def su(a,b,k):h=np.maximum(k-abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def sm(k,*L):
    d=L[0]
    for x in L[1:]:d=su(d,x,k)
    return d
def cut(a,b,k=.004):return -su(-a,b,k)     # a without b
def both(a,b,k=.004):return -su(-a,-b,k)
def lin(h):h=h.lstrip('#');return [int(h[i:i+2],16) for i in(0,2,4)]
class Out:
    def __init__(s):s.P=[];s.N=[];s.C=[];s.I=[];s.n=0
    def add(s,P,N,C,I):s.P.append(P);s.N.append(N);s.C.append(np.broadcast_to(C,P.shape));s.I.append(I+s.n);s.n+=len(P)
    def mesh(s,f,lo,hi,col,g=.0085,paint=None):
        """Mesh where f<0, inside a box. Only x>=0 is worked out, the rest is mirrored in f through abs(x)."""
        if g>.0045:g*=GS
        ax=[np.arange(a,b+g,g) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d=f(G)
        if d.min()>0:return
        v,i,_,_=marching_cubes(d,0,spacing=(g,)*3);v=v+V(*lo)
        if SIMPLE and not paint and len(i)>400:
            import fast_simplification as fs
            v,i=fs.simplify(v.astype(np.float32),i.astype(np.int32),SIMPLE,agg=4);v=v.astype(float)
        e=.0012;n=np.stack([f(v+V(*o))-f(v-V(*o)) for o in((e,0,0),(0,e,0),(0,0,e))],-1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        t=np.cross(v[i[:,1]]-v[i[:,0]],v[i[:,2]]-v[i[:,0]]);
        if (t*n[i[:,0]]).sum()<0:i=i[:,::-1]
        s.add(v,n,paint(v) if paint else np.array(lin(col)),i)
    def ball(s,c,r,fwd,rings,sq=(1,1,1)):
        """A ball with its pole along fwd. rings = [(angle, color)...] painted from the pole outward."""
        f=V(*fwd)/np.linalg.norm(fwd);u=np.cross(V(0,1,0),f);u/=np.linalg.norm(u);w=np.cross(f,u);a0=0;m=28
        for a1,c1 in rings:
            k=max(2,int((a1-a0)/.14)+1);A=np.linspace(a0,a1,k);B=np.linspace(0,2*np.pi,m+1);P=[];
            for a in A:
                for b in B:P.append(f*np.cos(a)+(u*np.cos(b)+w*np.sin(b))*np.sin(a))
            N=np.array(P);I=[]
            for i in range(k-1):
                for j in range(m):q=i*(m+1)+j;I+=[[q,q+m+1,q+1],[q+1,q+m+1,q+m+2]]
            s.add(N*r*V(*sq)+V(*c),N,np.array(lin(c1)),np.array(I));a0=a1
    def save(s):
        P=np.concatenate(s.P);N=np.concatenate(s.N);C=np.concatenate(s.C).astype(np.uint8);I=np.concatenate(s.I).astype(np.uint32)
        b=lambda a:base64.b64encode(a.tobytes()).decode()
        return dict(n=len(P),t=len(I),p=b((np.clip(P/1.6,-1,1)*32767).astype(np.int16)),m=b((np.clip(N,-1,1)*127).astype(np.int8)),c=b(C),i=b(I))
def ax(p):q=p.copy();q[...,0]=abs(q[...,0]);return q

# hw,hh,hd half head; ch chin height; sx,sy shoulder; cr chest; wy,wr waist; hy,hr hip; lx leg x; leg radii; arm radii; hand; foot; er eye size
ST={
 'storybook':dict(n='Storybook',hw=.128,hh=.150,hd=.124,ch=.690,nk=.030,sx=.078,sy=.640,cr=(.080,.066),wy=.50,wr=(.076,.066),hy=.40,hr=(.082,.068),lx=.043,leg=(.046,.038,.032),arm=(.030,.026,.021),wrist=(.158,.405),hand=.029,foot=(.040,.034,.070),er=.285,ey=-.10,nose=.75,jaw=.80,cheek=1.0),
 'adventure':dict(n='Animated film',hw=.092,hh=.114,hd=.096,ch=.768,nk=.027,sx=.093,sy=.715,cr=(.086,.060),wy=.575,wr=(.066,.052),hy=.490,hr=(.076,.058),lx=.043,leg=(.045,.035,.026),arm=(.029,.024,.0185),wrist=(.165,.445),hand=.0255,foot=(.033,.030,.064),er=.262,ey=-.05,nose=1.0,jaw=.74,cheek=.7),
 'hero':dict(n='Tall hero',hw=.067,hh=.087,hd=.075,ch=.823,nk=.027,sx=.108,sy=.772,cr=(.100,.063),wy=.625,wr=(.068,.050),hy=.530,hr=(.074,.055),lx=.042,leg=(.046,.034,.024),arm=(.031,.025,.018),wrist=(.178,.475),hand=.0235,foot=(.029,.026,.058),er=.215,ey=-.01,nose=1.15,jaw=.80,cheek=.4),
 'toy':dict(n='Soft and round',hw=.150,hh=.168,hd=.142,ch=.655,nk=.034,sx=.088,sy=.605,cr=(.096,.084),wy=.46,wr=(.108,.096),hy=.345,hr=(.102,.090),lx=.050,leg=(.052,.046,.040),arm=(.037,.034,.029),wrist=(.180,.375),hand=.035,foot=(.047,.040,.078),er=.235,ey=-.09,nose=.9,jaw=.90,cheek=1.2)}
def person(q,her=False,skin='#e3a981',hairc='#6a3a1e',shirt='#4f8fa8',pants='#6b5140',boot='#5a3521',belt='#3f2a1c',iris='#4b7a5a'):
    o=Out();q=dict(q);q['hand']*=1.22;q['arm']=(q['arm'][0]*1.04,q['arm'][1]*1.10,q['arm'][2]*1.16)
    if her:
        q['sx']*=.88;q['cr']=(q['cr'][0]*.88,q['cr'][1]*.95);q['wr']=(q['wr'][0]*.86,q['wr'][1]*.9);q['hr']=(q['hr'][0]*1.04,q['hr'][1]);q['arm']=tuple(a*.86 for a in q['arm']);q['leg']=tuple(a*.94 for a in q['leg']);q['hand']*=.9;q['jaw']*=.88;q['er']*=1.08;q['nose']*=.78;q['nk']*=.84;w=q['wrist'];q['wrist']=(w[0]*.94,w[1])
    W,H,D=q['hw'],q['hh'],q['hd'];cy=1-H;c=(0,cy,0);dark='#24160f';lip='#b4604f' if not her else '#c0544f'
    ex,ey=W*.41,cy+H*q['ey'];er=W*q['er'];
    def skull(p):
        d=sm(W*.55,ell(p,(0,cy+H*.10,-D*.04),(W,H*.88,D)),ell(p,(0,cy-H*.42,D*.12),(W*q['jaw'],H*.50,D*.74)))
        d=su(d,ell(p,(0,cy-H*.80,D*.42),(W*.30*(1.05 if not her else .75),H*.15,D*.27)),W*.42)                    # chin
        return su(d,ell(p,(W*.52,cy-H*.36,D*.50),(W*.33,H*.24,D*.34)),W*.35*q['cheek']+.004)                     # cheeks
    zs=np.linspace(0,D*1.4,160);front=lambda x,y:zs[np.argmin(abs(skull(np.stack([zs*0+x,zs*0+y,zs],-1))))]
    ez=front(ex,ey)-er*.58;look=(.05,-.02,1)
    ea=(W*.98,cy-H*.10,-D*.06)
    def headf(p):
        p=ax(p);d=skull(p);d=cut(d,ell(p,(ex,ey,ez+er*.75),(er*1.12,er*1.12,er*1.0)),W*.13)                       # eye sockets
        nz=front(0,cy-H*.26);k=q['nose'];d=sm(W*.13,d,cone(p,(0,cy-H*.02,front(0,cy-H*.02)-W*.05),(0,cy-H*.29,nz+W*.10*k),W*.055,W*.10*k),ell(p,(W*.085*k,cy-H*.31,nz+W*.02),(W*.07*k,W*.06*k,W*.08*k)))
        d=su(d,cone(p,(0,ey+er*1.35,front(0,ey+er*1.35)-W*.07),(ex*1.35,ey+er*1.55,front(ex*1.35,ey+er*1.55)-W*.09),W*.07,W*.06),W*.12)   # brow
        lid=both(ell(p,(ex,ey,ez),(er*1.13,er*1.13,er*1.13)),-(p[...,1]-(ey+er*.66-abs(p[...,0]-ex)*.10)),.002);d=su(d,lid,W*.06)
        d=su(d,ell(p,(0,cy-H*.625,front(0,cy-H*.625)-W*.035),(W*.17,H*.040,W*.045)),W*.12)                         # lower lip
        e=cut(ell(p,ea,(W*.13,H*.21,D*.17)),ell(p,(ea[0]+W*.12,ea[1]+H*.01,ea[2]+D*.05),(W*.085,H*.135,D*.105)),W*.03);d=su(d,e,W*.06)
        d=su(d,cone(p,(0,cy-H*.55,-D*.12),(0,q['sy']-.035,-.006),q['nk']*1.02,q['nk']*1.15),W*.10);return d
    X=.30
    o.mesh(headf,(-W*1.3,q['sy']-.05,-D*1.25),(W*1.3,1.01,D*1.5),skin,.0040 if W<.1 else .0056)
    for s in(-1,1):
        o.ball((s*ex,ey,ez),er,(s*.05,-.03,1),[(.27,'#120d0c'),(.62,iris),(.70,'#1f2f28'),(np.pi*.62,'#fbf7f1')])
        o.ball((s*ex+er*.20,ey+er*.26,ez+er*.90),er*.15,(0,0,1),[(np.pi,'#ffffff')])
    lashr=er*(.13 if her else .075)
    def lash(p):
        p=ax(p);d=9
        for a,b in zip(np.linspace(-1,1.12 if her else 1,8)[:-1],np.linspace(-1,1.12 if her else 1,8)[1:]):
            f=lambda t:(ex+er*1.06*t,ey+er*(.70-.52*t*t+.06*t),ez+er*1.16*np.sqrt(max(.03,1-min(1,abs(t*.92))**2-(.70-.52*t*t)**2*.80)));d=np.minimum(d,cone(p,f(a),f(b),lashr,lashr))
        return d
    if her:o.mesh(lash,(-W*1.1,ey-er,0),(W*1.1,ey+er*1.4,D*1.5),dark,.0028)
    by=ey+er*(1.55 if her else 1.50);bt=W*(.045 if her else .066)
    def brow(p):
        p=ax(p);f=lambda x,y:(x,y,front(x,y)+W*.03);return sm(W*.05,cone(p,f(ex*.50,by+er*.02),f(ex*1.0,by+er*.17),bt,bt*.95),cone(p,f(ex*1.0,by+er*.17),f(ex*1.60,by-er*.14),bt*.95,bt*.45))
    o.mesh(brow,(-W*1.1,by-W*.4,0),(W*1.1,by+W*.4,D*1.4),hairc,.0032)
    my=cy-H*.53
    def mouth(p):
        p=ax(p);d=9;T=np.linspace(0,1,6)
        for a,b in zip(T[:-1],T[1:]):f=lambda t:(W*.36*t,my+H*.105*t*t,front(W*.36*t,my+H*.105*t*t)+W*.004);d=np.minimum(d,cone(p,f(a),f(b),W*.036*(1-a*.45),W*.036*(1-b*.45)))
        return d
    o.mesh(mouth,(-W*.6,my-H*.2,0),(W*.6,my+H*.2,D*1.4),lip,.0026)
    # Hair: a cap that follows the head, open at the face, with locks
    def hair(p0):
        p=ax(p0);x0=p0[...,0];cap=ell(p,(0,cy+H*.15,-D*.10),(W*1.10,H*.93,D*1.08))
        line=cy+H*(.52 if not her else .50)-H*.55*np.clip(p[...,0]/W-.55,0,1)**1.3;faceb=np.maximum(-(p[...,2]-D*.02-W*.25*np.clip(1-p[...,0]/W,0,1)),p[...,1]-line);d=cut(cap,faceb,W*.10)
        d=cut(d,p[...,1]-(cy-H*(.34 if not her else .5))+0*x0,W*.10);d=np.maximum(d,-9)
        r=lambda *L:sm(W*.09,*L)
        if her:
            d=r(d,ell(p,(0,cy-H*.30,-D*.62),(W*.98,H*.86,D*.52)),cone(p,(W*.86,cy+H*.42,D*.22),(W*1.04,cy-H*.72,D*.02),W*.20,W*.17),cone(p,(W*1.0,cy-H*.6,-D*.1),(W*.88,cy-H*1.18,-D*.10),W*.22,W*.08))
            for a in range(4):t=a/3;d=r(d,cone(p0,(W*.30,cy+H*.93,D*.25),(W*(.42-1.22*t),cy+H*(.60-.22*t*t),D*(1.02-.55*t*t)),W*.16,W*.09))
            d=r(d,cone(p0,(W*.30,cy+H*.93,D*.25),(W*.93,cy+H*.36,D*.60),W*.16,W*.08))
        else:
            tw=p0[...,0]-W*.10;quiff=sm(W*.16,ell(p0,(-W*.02,cy+H*.80,D*.50),(W*.80,H*.23,D*.46)),ell(p0,(-W*.38,cy+H*.90,D*.50),(W*.46,H*.20,D*.42)),ell(p0,(W*.05,cy+H*.90,-D*.10),(W*.78,H*.22,D*.72)),cone(p0,(-W*.55,cy+H*.80,D*.62),(-W*.95,cy+H*.66,D*.55),W*.15,W*.05))
            d=r(d,quiff+np.sin((tw*1.0+p0[...,2]*.55-p0[...,1]*.5)/W*15)*W*.022)
            d=r(d,cone(p,(W*.95,cy+H*.25,D*.16),(W*.95,cy-H*.16,D*.20),W*.09,W*.05))
        st=np.sin((np.arctan2(p0[...,0],p0[...,2]+D*.2)*13+p0[...,1]/H*3))*W*.008;return d+st
    o.mesh(hair,(-W*1.55,cy-H*1.5,-D*1.45),(W*1.55,1.09,D*1.45),hairc,.0052 if W<.1 else .0066)
    # Body
    sx,sy,wx,wy2=q['sx'],q['sy'],*q['wrist'];A=q['arm'];ex2,ey2=(sx+wx)/2+.012,(sy+wy2)/2+.004;hand=q['hand'];wz=.030
    def arm(p,g=0):return su(cone(p,(sx,sy-.018,-.004),(ex2,ey2,-.010),A[0]+g,A[1]+g),cone(p,(ex2,ey2,-.010),(wx,wy2,wz),A[1]+g,A[2]+g),.012)
    def hands(p):
        p=ax(p);d=cone(p,(ex2,ey2,-.010),(wx,wy2,wz),A[1]*.90,A[2]*.92);dx,dy=V(wx-ex2,wy2-ey2)/np.hypot(wx-ex2,wy2-ey2);h=hand;c=lambda a,b,z:(wx+dx*a*h+dy*b*h*-.0,wy2+dy*a*h+0*b,wz+z*h)
        d=su(d,ell(p,c(.95,0,.12),(h*.52,h*.82,h*.74)),h*.5)
        for z,l in((.62,1.0),(.22,1.18),(-.18,1.12),(-.54,.90)):d=su(d,sm(h*.1,cone(p,c(1.35,0,z),c(1.35+l*.55,0,z*1.05+.10),h*.25,h*.23),cone(p,c(1.35+l*.55,0,z*1.05+.10),(wx+dx*(1.3+l)*h-h*.16,wy2+dy*(1.3+l)*h,wz+(z*1.02+.22)*h),h*.23,h*.19)),h*.13)
        return su(d,sm(h*.1,cone(p,c(.55,0,.60),c(1.05,0,1.12),h*.29,h*.25),cone(p,c(1.05,0,1.12),c(1.62,0,1.22),h*.25,h*.20)),h*.22)
    o.mesh(hands,(-wx-hand*2.2,wy2-hand*3.4,-.06),(wx+hand*2.2,ey2+.01,.12),skin,.0046)
    cr,wr,hr,wy,hy=q['cr'],q['wr'],q['hr'],q['wy'],q['hy'];hem=hy-.030
    def trunk(p):
        d=sm(.055,ell(p,(0,sy-.052,.002),(cr[0],.078,cr[1])),ell(p,(0,wy,.0),(wr[0],.090,wr[1])),ell(p,(0,hy+.005,-.004),(hr[0],.070,hr[1])));d=su(d,cone(p,(0,sy-.004,-.006),(sx*.86,sy-.020,-.006),q['nk']*1.05,A[0]*1.02),.030)
        return su(d,ell(p,(cr[0]*.47,sy-.072,cr[1]*.52),(cr[0]*.46,.040,cr[1]*.52)),.02) if her else d
    beltY=wy-(wy-hy)*.52
    def shirtf(p0):
        p=ax(p0);sleeve=cut(arm(p,.0095),-((p[...,1]-(wy2+(ey2-wy2)*.42))+(p[...,0]-wx)*.35)*1 if False else (p[...,1]-(wy2+(ey2-wy2)*.55)),.004);d=su(trunk(p)-.007,sleeve,.022)
        t=np.clip((beltY-p[...,1])/(beltY-hem),0,1);skirt=ell(p,(0,hem+.02,0),(hr[0]*1.30,(beltY-hem)*1.35+.03,hr[1]*1.36));d=su(d,skirt,.02);d=cut(d,p[...,1]-hem,.006)
        w=np.sin(p0[...,0]*95+p0[...,1]*34)*.0016*np.exp(-((p[...,1]-beltY)/.05)**2)+np.sin(p[...,1]*150+p[...,0]*60)*.0011*np.exp(-((p[...,0]-ex2)/.03)**2)
        return cut(d,sm(.01,ell(p,(0,sy+.028,.012),(q['nk']*1.45,.040,q['nk']*1.7)),cone(p,(0,sy+.01,cr[1]*1.1),(0,sy-.040,cr[1]*1.25),q['nk']*.55,.004)),.006)+w
    B=max(wx+A[1]+.03,hr[0]*1.3)
    o.mesh(shirtf,(-B,hem-.012,-.13),(B,sy+.05,.14),shirt,.0062)
    lt=skin
    o.mesh(lambda p:both(trunk(ax(p))-.0005,-(p[...,1]-(sy-.075)),.002),(-.09,sy-.08,-.09),(.09,sy+.04,.11),skin,.0062)
    o.mesh(lambda p:both(sm(.03,np.minimum(trunk(ax(p))-.0140,ell(ax(p),(0,hem+.02,0),(hr[0]*1.30,(beltY-hem)*1.35+.03,hr[1]*1.36))-.0075),ell(ax(p),(0,beltY,0),(wr[0]*1.02,.03,wr[1]*1.05))),abs(p[...,1]-beltY-.02*p[...,2])-.0115,.005),(-.16,beltY-.02,-.13),(.16,beltY+.02,.14),belt,.0052)
    bz=max(front2(lambda p:np.minimum(trunk(p)-.0140,ell(p,(0,hem+.02,0),(hr[0]*1.30,(beltY-hem)*1.35+.03,hr[1]*1.36))-.0075),0,beltY),0)+.0025
    o.mesh(lambda p:cut(sm(.002,np.max(abs(p-V(0,beltY,bz))-V(.0125,.0115,.0035),-1)-.003),np.max(abs(p-V(0,beltY,bz))-V(.0075,.0065,.02),-1),.002),(-.022,beltY-.022,bz-.012),(.022,beltY+.022,bz+.012),'#d9a441',.0022)
    L=q['leg'];lx=q['lx'];kn=hy*.50+.01;an=.050;F=q['foot']
    def legs(p0):
        p=ax(p0);d=sm(.022,cone(p,(lx,hy-.01,0),(lx*1.06,kn,.008),L[0],L[1]),cone(p,(lx*1.06,kn,.008),(lx*1.10,an,-.006),L[1]*1.02,L[2]*1.12),ell(p,(lx*1.10,kn-.055,-.012),(L[1]*.92,.05,L[1]*.95)));d=su(d,ell(p,(0,hy,0),(hr[0]*.93,.050,hr[1]*.93)),.03)
        return d+np.sin(p[...,1]*170+p[...,2]*70)*.0010*np.exp(-((p[...,1]-kn)/.035)**2)
    o.mesh(legs,(-.14,.05,-.12),(.14,hy+.03,.12),pants,.0066)
    bt=kn*.80
    def boots(p0):
        p=ax(p0);X=lx*1.10;d=cone(p,(X,an+.01,-.008),(X,bt,-.006),L[2]*1.52,L[1]*1.34);d=cut(d,-(p[...,1]-bt),.006);d=sm(.03,d,ell(p,(X+.004,F[1]*.62,F[2]*.42),(F[0],F[1],F[2])),ell(p,(X,.028,-.018),(F[0]*.82,.032,.032)));cuff=both(cone(p,(X,bt-.018,-.006),(X,bt+.006,-.006),L[1]*1.46,L[1]*1.54),abs(p[...,1]-bt+.004)-.014,.005);d=np.minimum(d,cuff);return cut(d,p[...,1]-.0,.003)
    o.mesh(boots,(-.15,-.006,-.09),(.15,bt+.03,.17),boot,.0062,lambda v:np.where((v[:,1]<.0125)[:,None],np.array(lin('#2c1a10')),np.array(lin(boot))))
    return o
def front2(f,x,y):
    z=np.linspace(0,.2,300);return z[np.argmin(abs(f(np.stack([z*0+x,z*0+y,z],-1))))]
if __name__=='__main__':
    out={}
    for k,q in ST.items():
        for her in(False,True):
            t=time.time();o=person(q,her) if not her else person(q,True,skin='#c98a62',hairc='#2f1c14',shirt='#c4584a',iris='#5b3d22');d=o.save();d['name']=q['n'];out[k+('-her' if her else '-him')]=d;print(k,her,d['n'],d['t'],round(time.time()-t,1),flush=True)
    import os
    os.makedirs('people',exist_ok=True)
    for k,d in out.items():json.dump(d,open(f'people/{k}.json','w'))
    json.dump(out,open('styles.json','w'));print(os.path.getsize('styles.json')//1024,'KB')
