"""Simple, chunky, cute characters. Three body shapes, each in several costumes."""
import sculpt
from sculpt import *
import os
sculpt.GS=1.2;sculpt.SIMPLE=.88
SH={
 'bean':dict(n='Bean',hc=(0,.655,.0),hr=(.205,.285,.190),tc=(0,.375,0),tr=(.222,.235,.200),k=.16,neck=.500,sh=(.190,.475),wr=(.335,.300),arm=(.052,.050),hand=.066,hip=.235,lx=.092,leg=.070,foot=(.074,.058,.108),ey=.030,ex=.40,eye=(.034,.050)),
 'round':dict(n='Big head',hc=(0,.660,.0),hr=(.268,.252,.236),tc=(0,.305,0),tr=(.168,.170,.140),k=.05,neck=.425,sh=(.140,.400),wr=(.285,.255),arm=(.045,.045),hand=.062,hip=.190,lx=.075,leg=.062,foot=(.068,.054,.100),ey=-.030,ex=.37,eye=(.040,.058)),
 'tough':dict(n='Little tough guy',hc=(0,.735,.010),hr=(.190,.195,.180),tc=(0,.420,0),tr=(.205,.200,.150),k=.07,neck=.575,sh=(.222,.520),wr=(.372,.310),arm=(.066,.060),hand=.084,hip=.255,lx=.096,leg=.068,foot=(.076,.062,.112),ey=-.010,ex=.40,eye=(.031,.045))}
def boxy(p,c,r,e=2.6):
    q=abs(p-V(*c))/V(*r);n=(q**e).sum(-1)**(1/e);return (n-1)*min(r)
def build(shape,fit):
    q=SH[shape];o=Out();hc=V(*q['hc']);hr=V(*q['hr']);tc=V(*q['tc']);tr=V(*q['tr']);sx,sy=q['sh'];wx,wy=q['wr'];a0,a1=q['arm'];h=q['hand'];hy=q['hip'];lx=q['lx'];lr=q['leg'];F=q['foot'];nk=q['neck']
    F1=dict(skin='#f0b58c',shirt='#2f9c94',pants='#2f4a6b',boot='#f3efe4',sole='#d94f3a',hand=None,brow='#5a2f1a')
    F1.update({'plain':{},'mushroom':dict(shirt='#f1e2c2',pants='#7a5a3a',boot='#5f8a45',sole='#3d5c2c',brow='#8a5230'),'viking':dict(shirt='#8a5a3a',pants='#4a5560',boot='#6b4630',sole='#3b2619',brow='#d9762b'),'pirate':dict(skin='#c98a5c',shirt='#f4efe4',pants='#2a2d3a',boot='#4a2d20',sole='#22150f',brow='#1f1a1c'),'shark':dict(shirt='#5f86a6',pants='#5f86a6',boot='#5f86a6',sole='#3f627f',brow='#4a2f22',skin='#8a5636',hand='#5f86a6')}[fit]);C=F1
    head=lambda p:boxy(p,hc,hr,2.25);torso=lambda p:sm(.05,boxy(p,tc,tr,2.35),cone(p,(0,sy-.01,0),(sx*.9,sy-.012,0),a0*1.05,a0*1.08));core=lambda p:su(head(p),torso(p),q['k'])
    zs=np.linspace(0,.5,500)
    def fr(x,y,f=core):return zs[np.argmin(abs(f(np.stack([abs(zs*0+x),zs*0+y,zs],-1))))]
    cutY=nk
    # skin
    def skinf(p):
        p=ax(p);d=core(p);e=ell(p,(hr[0]*.985,hc[1]+q['ey']-.035,-.01),(.030,.046,.036));d=su(d,e,.02);ny=hc[1]+q['ey']-.050;d=su(d,ell(p,(0,ny,fr(0,ny)+.004),(.024,.019,.022)),.018);return cut(d,p[...,1]-(cutY-.05),.002)
    if fit!='shark':o.mesh(skinf,(-.32,cutY-.06,-.27),(.32,1.0,.30),C['skin'],.0068)
    else:
        o.mesh(lambda p:both(skinf(p),ell(p,(0,hc[1]-.005,.22),(hr[0]*.90,hr[1]*.80,.25)),.004),(-.3,.3,-.02),(.3,1.0,.30),C['skin'],.0068)
    ex=hr[0]*q['ex'];ey=hc[1]+q['ey'];ew,eh=q['eye']
    # eyes, brows, mouth
    for s in(-1,1):
        if fit=='pirate' and s==1:continue
        z=fr(ex,ey);tilt=np.arctan2(fr(ex-.02,ey)-fr(ex+.02,ey),.04)*s
        o.ball((s*ex,ey,z-.012),1,(np.sin(tilt),0,np.cos(tilt)),[(np.pi*.55,'#17120f')],(ew,eh,.026));o.ball((s*ex+ew*.30,ey+eh*.38,z+.0125),1,(0,0,1),[(np.pi*.6,'#ffffff')],(ew*.30,eh*.25,.004));o.ball((s*ex-ew*.30,ey-eh*.42,z+.0115),1,(0,0,1),[(np.pi*.6,'#8f7a70')],(ew*.16,eh*.12,.003))
    by=ey+eh*1.62;f=lambda x,y:(x,y,fr(abs(x),y)+.006);bt=.0135 if shape!='tough' else .0155
    if fit not in('viking',) or True:o.mesh(lambda p:np.minimum(cone(p,f(ex*.50,by-.012),f(ex*1.55,by+.012),bt,bt*.72),cone(p,f(-ex*.50,by-.004),f(-ex*1.55,by+.026),bt,bt*.72)),(-.24,by-.06,0),(.24,by+.08,.32),C['brow'],.0040)
    my=ey-eh-.052
    if fit!='viking':
        T=np.linspace(-1,1,9)
        def mouth(p):
            d=9;g=lambda t:f(.052*t+.012,my+.017*t*t+.010*t)
            for a,b in zip(T[:-1],T[1:]):d=np.minimum(d,cone(p,g(a),g(b),.0068,.0068))
            return d
        o.mesh(mouth,(-.09,my-.04,0),(.1,my+.06,.32),'#7a2f28',.0032)
    # arms and hands
    ex2,ey2=(sx+wx)/2+.018,(sy+wy)/2+.012;armf=lambda p,g=0:su(cone(p,(sx,sy-.01,0),(ex2,ey2,-.012),a0+g,a0*.98+g),cone(p,(ex2,ey2,-.012),(wx,wy,.022),a0*.98+g,a1+g),.03);u=V(wx-ex2,wy-ey2)/np.hypot(wx-ex2,wy-ey2)
    hcx=(wx+u[0]*h*.75,wy+u[1]*h*.75,.030)
    def hands(p):
        p=ax(p);d=boxy(p,hcx,(h*.86,h*1.02,h*.98),2.3);d=su(d,cone(p,(hcx[0]-h*.30,hcx[1]+h*.25,hcx[2]+h*.70),(hcx[0]-h*.62,hcx[1]-h*.35,hcx[2]+h*1.0),h*.36,h*.32),h*.18)
        for z in(-.36,.12):d=cut(d,cone(p,(hcx[0]+h*.95,hcx[1]-h*.35,hcx[2]+h*z),(hcx[0]-h*.1,hcx[1]-h*1.2,hcx[2]+h*z),h*.055,h*.055),h*.10)
        return d
    o.mesh(hands,(-.62,wy-h*2.4,-.09),(.62,wy+h*1.1,.18),C['hand'] or C['skin'],.0062)
    # shirt
    hem=hy+.035;fold=lambda p0:np.sin(p0[...,0]*40+p0[...,1]*22)*.0016
    def shirt(p0):
        p=ax(p0);d=su(core(p)-.010,armf(p,.004),.035);d=cut(d,p[...,1]-hem,.012);d=cut(d,-(p[...,1]-(cutY-(p[...,2]*.10))),.012);w=(p[...,0]-wx)*u[0]+(p[...,1]-wy)*u[1];return np.maximum(d,np.where(p[...,0]>sx,w-.004,-9))+fold(p0)
    stripes=(lambda v:np.where((np.sin(v[:,1]*105)>0)[:,None],np.array(lin('#c8372f')),np.array(lin('#f4efe4')))) if fit=='pirate' else None
    o.mesh(shirt,(-.5,hem-.015,-.24),(.5,cutY+.06,.26),C['shirt'],.0066 if not stripes else .0045,stripes)
    def cuffs(p):p=ax(p);w=(p[...,0]-wx)*u[0]+(p[...,1]-wy)*u[1];return both(cone(p,(ex2,ey2,-.012),(wx+u[0]*.02,wy+u[1]*.02,.024),a1*1.02,a1*1.22),abs(w+.004)-.015,.012)
    cuff={'plain':'#f3efe4','mushroom':'#5f8a45','viking':'#e9ddc4','pirate':'#27406b','shark':'#dfe9ef'}[fit];o.mesh(cuffs,(-.5,wy-.05,-.10),(.5,wy+.09,.14),cuff,.0060)
    # pants and shoes
    def pants(p):p=ax(p);d=su(cone(p,(lx,hy+.03,0),(lx,.085,0),lr*1.03,lr*.98),both(torso(p)-.003,p[...,1]-(hem+.02),.004),.03);return cut(d,p[...,1]-.075,.01)
    o.mesh(pants,(-.3,.07,-.24),(.3,hem+.03,.24),C['pants'],.0072)
    X=lx*1.04
    def shoes(p):
        p=ax(p);d=sm(.035,boxy(p,(X,F[1]*.88,F[2]*.30),(F[0],F[1],F[2]),2.4),cone(p,(X,.055,-.004),(X,.108,-.002),lr*1.02,lr*1.10));return cut(cut(d,-(p[...,1]-.118),.008),p[...,1],.004)
    o.mesh(shoes,(-.22,-.006,-.12),(.22,.125,.18),C['boot'],.0056,lambda v:np.where((v[:,1]<.022)[:,None],np.array(lin(C['sole'])),np.array(lin(C['boot']))))
    topY=hc[1]+hr[1]
    def swirl(p,k=24,a=.004):return np.sin((p[...,0]*1.0+p[...,2]*.5-p[...,1]*.5)*k*4)*a
    G=max(hr[0],.2)
    def capcut(p,lift,back=.55):  # hair that leaves the face free
        q0=ax(p);d=ell(p,(0,hc[1]+.012,-.014),(hr[0]*1.075,hr[1]*1.06,hr[2]*1.09));lim=hc[1]+hr[1]*lift-.10*np.clip(q0[...,0]/hr[0]-.62,0,1);open_=np.maximum(-(q0[...,2]+.02),p[...,1]-lim);d=cut(d,open_,.03);return cut(d,p[...,1]-(hc[1]-hr[1]*.30),.03)
    belt=lambda y,col,buck,bw=.021:(o.mesh(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.021,abs(p[...,1]-y)-bw,.010),(-.30,y-.03,-.25),(.30,y+.03,.25),col,.0060),o.ball((0,y,fr(0,y,lambda p:core(p)-.021)-.006),1,(0,0,1),[(.95,buck[1]),(np.pi*.6,buck[0])],(.036,.034,.020)))
    if fit=='plain':
        o.mesh(lambda p:sm(.05,capcut(p,.50),ell(p,(-.02,topY-.015,hr[2]*.42),(hr[0]*.80,.070,hr[2]*.52)),ell(p,(-hr[0]*.38,topY+.022,hr[2]*.40),(hr[0]*.44,.052,hr[2]*.42)),cone(p,(-hr[0]*.45,topY-.01,hr[2]*.6),(-hr[0]*.86,topY-.055,hr[2]*.62),.040,.014))+swirl(p),(-.34,hc[1]-.2,-.30),(.34,topY+.13,.30),'#5a2f1a',.0066)
        by0=tc[1]+.015;o.mesh(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.0135,abs(p[...,1]-by0)-.026,.004),(-.30,by0-.035,-.25),(.30,by0+.035,.25),'#f3efe4',.0058)
        o.mesh(lambda p:sm(.02,both(core(ax(p))-.034,abs(p[...,1]-cutY+.004+p[...,2]*.10)-.020,.018),ell(p,(0,cutY-.02,-fr(0,cutY)*.92),(.115,.075,.050))),(-.32,cutY-.11,-.30),(.32,cutY+.06,.28),'#23857e',.0066)
    if fit=='mushroom':
        cy=hc[1]+hr[1]*.36;R=max(hr[0]*1.62,.33);Hh=.27
        def cap(p):d=ell(p,(0,cy,-.01),(R,Hh,R*.96));under=ell(p,(0,cy-.10,-.01),(R*.98,.155,R*.94));d=cut(d,p[...,1]-cy+.03*np.clip(1-np.hypot(p[...,0],p[...,2])/R,0,1)*0,.045);return d+np.sin(np.arctan2(p[...,2],p[...,0])*5)*.004
        o.mesh(cap,(-R*1.05,cy-.03,-R*1.05),(R*1.05,cy+Hh+.03,R*1.05),'#d63a2c',.0085)
        o.mesh(lambda p:both(ell(p,(0,cy,-.01),(R*.95,.045,R*.91)),p[...,1]-cy-.012,.01),(-R,cy-.06,-R),(R,cy+.02,R),'#f7e6c8',.0085)
        for a,t,s in((1.35,.42,.060),(.45,.62,.044),(2.35,.66,.050),(-.6,.45,.055),(-1.7,.5,.062),(3.5,.36,.05),(1.75,.86,.034),(.0,.08,.052),(1.0,.93,.030),(-2.5,.8,.04)):
            x,z=np.cos(a)*np.sin(t*np.pi/2)*R,np.sin(a)*np.sin(t*np.pi/2)*R*.96;y=np.cos(t*np.pi/2)*Hh;n=V(x/R**2,y/Hh**2,z/(R*.96)**2);n/=np.linalg.norm(n);o.ball((x,cy+y,z-.01),s,n,[(np.pi*.55,'#fff7e8')]) if False else o.mesh(lambda p,c=V(x,cy+y,z-.01),n=n,s=s:np.sqrt(((p-c)-((p-c)@n)[...,None]*n).__pow__(2).sum(-1)/s**2+((p-c)@n)**2/.013**2+1e-9)*.013-.013,(x-s-.01,cy+y-s-.01,z-s-.02),(x+s+.01,cy+y+s+.01,z+s),'#fff5e4',.0052)
        o.mesh(lambda p:capcut(p,.30)+swirl(p),(-.32,hc[1]-.2,-.30),(.32,cy+.03,.28),'#8a5230',.0072)
        # leafy collar
        def leaves(p0):
            d=9;r0=fr(0,cutY)
            for i in range(9):
                a=i*2*np.pi/9+.17;s,c0=np.sin(a),np.cos(a);rx=np.interp(abs(s),(0,1),(r0,tr[0]*.98));d=np.minimum(d,cone(p0,(s*rx*.97,cutY-.002,c0*r0*1.02),(s*rx*1.30,cutY-.085,c0*r0*1.32),.050,.006,.0+1))
            return d+.006
        o.mesh(leaves,(-.36,cutY-.12,-.32),(.36,cutY+.06,.32),'#5f8a45',.0070);belt(hem+.055,'#5a3a22',('#d9a441','#8a4fc0'))
    if fit=='viking':
        cy=hc[1]+hr[1]*.30
        o.mesh(lambda p:cut(ell(p,(0,cy-.01,-.008),(hr[0]*1.15,topY-cy+.055,hr[2]*1.16)),p[...,1]-cy,.01),(-.36,cy-.02,-.34),(.36,topY+.08,.34),'#8d98a3',.0072);o.mesh(lambda p:both(ell(p,(0,cy-.01,-.008),(hr[0]*1.20,topY-cy+.075,hr[2]*1.21)),np.minimum(abs(p[...,1]-cy-.022)-.026,np.maximum(abs(p[...,0])-.026,cy-p[...,1])),.008),(-.38,cy-.02,-.36),(.38,topY+.10,.36),'#d9a441',.0062)
        def horns(p):p=ax(p);A=[(hr[0]*1.02,cy+.075,0),(hr[0]*1.42,cy+.090,0),(hr[0]*1.66,cy+.180,.005),(hr[0]*1.62,cy+.300,.02)];r=[.056,.050,.036,.008];return sm(.02,*[cone(p,A[i],A[i+1],r[i],r[i+1]) for i in range(3)])
        o.mesh(horns,(-.5,cy,-.07),(.5,cy+.33,.09),'#f5ead2',.0060);o.mesh(lambda p:(lambda p:cone(p,(hr[0]*1.0,cy+.073,0),(hr[0]*1.20,cy+.080,0),.066,.064))(ax(p)),(-.42,cy-.01,-.08),(.42,cy+.16,.08),'#d9a441',.0062)
        bz=fr(0,my)
        def beard(p):
            q0=ax(p);d=sm(.05,ell(q0,(0,my-.055,bz*.72),(hr[0]*.80,.120,bz*.50)),cone(q0,(hr[0]*.80,ey-.02,bz*.30),(hr[0]*.62,my-.03,bz*.62),.050,.070),cone(q0,(.070,my-.12,bz*.98),(.082,my-.245,bz*1.06),.052,.030));d=su(d,cone(q0,(.012,my+.018,bz+.030),(.105,my-.010,bz*.94),.032,.012),.012);d=cut(d,ell(p,(0,my-.034,bz+.050),(.040,.012,.040)),.008);return d+np.sin(q0[...,0]*95+p[...,1]*18)*.0030
        o.mesh(beard,(-.27,my-.31,-.03),(.27,ey+.05,.42),'#d9762b',.0060)
        for s in(-1,1):o.ball((s*.082,my-.215,bz*1.05),1,(0,0,1),[(np.pi,'#d9a441')],(.037,.017,.037))
        o.mesh(lambda p:both(sm(.03,su(core(ax(p))-.05,cone(ax(p),(0,sy+.01,0),(sx,sy+.012,0),a0*1.35,a0*1.35),.03)),abs(p[...,1]-cutY+.012)-.050,.03)+.008*np.sin(p[...,0]*62)*np.sin(p[...,1]*62+1)*np.sin(p[...,2]*62),(-.38,cutY-.10,-.32),(.38,cutY+.06,.32),'#e9ddc4',.0074);belt(hem+.055,'#3f2a1c',('#d9a441','#b8842f'),.024)
        c=(0,tc[1]+.02,-fr(0,tc[1])-.050);o.mesh(lambda p:both(ell(p,(0,c[1],c[2]+.03),(.205,.205,.070)),p[...,2]-c[2]-.02,.01),(-.23,c[1]-.23,c[2]-.06),(.23,c[1]+.23,c[2]+.04),'#b8392e',.0044,lambda v:np.where((np.sin(np.arctan2(v[:,0],v[:,1]-c[1])*4)>0)[:,None],np.array(lin('#b8392e')),np.array(lin('#f0e2c4'))));o.mesh(lambda p:np.minimum(np.sqrt((np.hypot(p[...,0],p[...,1]-c[1])-.198)**2+(p[...,2]-c[2]-.012)**2)-.018,ell(p,(0,c[1],c[2]-.035),(.05,.05,.032))),(-.24,c[1]-.24,c[2]-.08),(.24,c[1]+.24,c[2]+.04),'#d9a441',.0062)
    if fit=='pirate':
        cy=hc[1]+hr[1]*.34
        o.mesh(lambda p:cut(ell(p,(0,cy-.01,-.008),(hr[0]*1.09,topY-cy+.03,hr[2]*1.10)),p[...,1]-cy+.12*np.clip(-p[...,2]-.02,0,1)*0,.01),(-.32,cy-.02,-.30),(.32,topY+.06,.30),'#c8372f',.0070)
        def hat(p):
            a=np.arctan2(p[...,0],p[...,2]);r=np.hypot(p[...,0]/(hr[0]*1.0),p[...,2]/(hr[2]*1.0));lift=.058+.070*np.cos(a*3*.5*2/1+np.pi)*0;tri=1.52+.20*np.cos(3*a+np.pi);y0=cy+.055+np.clip(r-1.02,0,1)**1.0*(.30-.16*np.cos(3*a+np.pi))
            brim=np.maximum(abs(p[...,1]-y0)-.017,np.maximum(r-tri,.85-r)*hr[0]);crown=both(ell(p,(0,cy+.05,-.005),(hr[0]*1.10,topY-cy+.055,hr[2]*1.11)),-(p[...,1]-cy-.045),.01);return su(brim*.62,crown,.03)
        o.mesh(hat,(-.50,cy+.0,-.46),(.50,cy+.40,.46),'#27406b',.0082)
        def trim(p):a=np.arctan2(p[...,0],p[...,2]);r=np.hypot(p[...,0]/hr[0],p[...,2]/hr[2]);tri=1.52+.20*np.cos(3*a+np.pi);y0=cy+.055+np.clip(tri-1.02,0,1)*(.30-.16*np.cos(3*a+np.pi));return (np.sqrt(((r-tri)*hr[0])**2+(p[...,1]-y0)**2)-.016)*.7
        o.mesh(trim,(-.50,cy+.0,-.46),(.50,cy+.42,.46),'#e3b341',.0068)
        kz=fr(0,cy+.14,lambda p:ell(p,(0,cy+.05,-.005),(hr[0]*1.10,topY-cy+.055,hr[2]*1.11)))
        z=fr(ex,ey);o.mesh(lambda p:sm(.01,ell(p,(ex,ey,z-.004),(ew*1.45,eh*1.18,.024)),*[cone(p,f(ex+(-1)*0+t*(hr[0]*1.0),ey+eh*.7+.0-t*.10*0),f(ex+(t+.18)*hr[0],ey+eh*.7+(t+.18)*0),.007,.007) for t in(.0,.12,.24)],*[cone(p,f(ex-t*hr[0]*1.35,ey+eh*.55+t*.17),f(ex-(t+.18)*hr[0]*1.35,ey+eh*.55+(t+.18)*.17),.007,.007) for t in(0,.18,.36,.54,.72)]),(-.24,ey-.09,0),(.30,ey+.26,.34),'#1b1a20',.0046)
        o.mesh(lambda p:capcut(p,.34)+swirl(p),(-.32,hc[1]-.2,-.30),(.32,cy+.03,.28),'#1f1a1c',.0072)
        def coat(p0):
            p=ax(p0);d=su(core(p)-.026,armf(p,.017),.035);d=np.maximum(d,-(core(p)-.013));d=cut(d,-(p[...,1]-(cutY-.012-(p[...,2]*.10))),.012);d=cut(d,p[...,1]-(hem-.028),.012);w=(p[...,0]-wx)*u[0]+(p[...,1]-wy)*u[1];d=np.maximum(d,np.where(p[...,0]>sx,w+.030,-9));op=.055+.10*np.clip((cutY-p[...,1])/.3,0,1)*0+.05*np.clip((p[...,1]-tc[1])/.15,0,1);return cut(d,np.maximum(p[...,0]-op,-p[...,2]),.010)
        o.mesh(coat,(-.5,hem-.08,-.26),(.5,cutY+.05,.27),'#27406b',.0062)
        for s in(-1,1):
            for y in(tc[1]+.075,tc[1]+.005,tc[1]-.065):o.ball((s*.090,y,fr(.090,y,lambda p:core(p)-.026)),1,(0,0,1),[(np.pi*.6,'#e3b341')],(.017,.017,.012))
        belt(hem+.035,'#3f2417',('#e3b341','#3f2417'),.020)
    if fit=='shark':
        S1,WH,hd='#5f86a6','#eef3f5',hc
        def hood(p):
            p=ax(p);d=ell(p,(0,hc[1]+.012,-.012),(hr[0]*1.15,hr[1]*1.13,hr[2]*1.16));d=su(d,ell(p,(0,topY-.035,hr[2]*.72),(hr[0]*.78,.085,.150)),.05);d=su(d,both(core(p)-.03,abs(p[...,1]-cutY)-.09,.02),.04);d=cut(d,-(p[...,1]-(cutY-.045))*1,.01) if False else d;m=ell(p,(0,hc[1]-.012,.24),(hr[0]*.88,hr[1]*.72,.24));return cut(d,m,.012)
        o.mesh(hood,(-.35,cutY-.09,-.34),(.35,topY+.09,.42),S1,.0074)
        def fin(p):return sm(.03,cone(p*V(3.2,1,1),(0,topY-.02,-.06),(0,topY+.150,-.150),.085,.012),cone(p*V(3.2,1,1),(0,topY-.02,-.13),(0,topY+.150,-.150),.075,.012))*.5
        o.mesh(fin,(-.06,topY-.06,-.28),(.06,topY+.19,.08),S1,.0060)
        T=[]
        for i in range(-3,4):
            t=i/3.6;x=np.sin(t*1.5)*hr[0]*.86;y=hc[1]-.012+np.cos(t*1.5)*hr[1]*.70;z=fr(min(abs(x),hr[0]*.8),min(y,topY-.05))+.030;T.append(((x,y+.012,z),(x*.93,y-.044,z+.004)))
        for i in range(-2,3):
            t=i/2.6;x=np.sin(t*1.25)*hr[0]*.78;y=hc[1]-.012-np.cos(t*1.25)*hr[1]*.70;z=fr(abs(x),y)+.030;T.append(((x,y-.010,z),(x*.94,y+.036,z+.004)))
        o.mesh(lambda p:np.minimum.reduce([cone(p,a,b,.021,.003) for a,b in T]),(-.28,hc[1]-.30,.02),(.28,topY+.03,.36),'#ffffff',.0048)
        for s in(-1,1):x=hr[0]*.66;y=topY-.012;z=hr[2]*.66;o.ball((s*(x+.028),y-.01,z),1,(s*.75,.15,.65),[(.42,'#ffffff'),(np.pi*.62,'#17120f')],(.030,.034,.030))
        zt=fr(0,tc[1],lambda p:core(p)-.012);o.mesh(lambda p:both(core(ax(p))-.0165,ell(p,(0,tc[1]-.02,zt),(tr[0]*.66,tr[1]*.62,.10)),.008),(-.2,.15,.03),(.2,cutY,.26),WH,.0064)
        o.mesh(lambda p:sm(.02,cone(p*V(2.6,1,1),(0,hem+.03,-tr[2]*.9),(0,hem-.02,-tr[2]-.16),.07,.045),cone(p*V(2.6,1,1),(0,hem-.02,-tr[2]-.15),(0,hem+.13,-tr[2]-.26),.05,.010),cone(p*V(2.6,1,1),(0,hem-.02,-tr[2]-.15),(0,hem-.09,-tr[2]-.22),.045,.010))*.5,(-.05,hem-.12,-tr[2]-.29),(.05,hem+.16,-tr[2]*.6),S1,.0066)
    return o
if __name__=='__main__':
    os.makedirs('people2',exist_ok=True);tot={};pick=sys.argv[1:] or list(SH)
    for s in pick:
        for f in('plain','mushroom','viking','pirate','shark'):
            t=time.time();d=build(s,f).save();tot[s+'-'+f]=d;json.dump(d,open(f'people2/{s}-{f}.json','w'));print(s,f,d['n'],round(time.time()-t,1),flush=True)
    json.dump(tot,open('chunky.json','w'))
