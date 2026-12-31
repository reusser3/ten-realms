"""The giant snail of the mushroom forest, heroic: a fortress that carries its own garden"""
from plume import *
COL=dict(Main='#c98d55',Dark='#94602f',Light='#eac08a',Belly='#fff0d6',Shell='#6b3596',Shell2='#b777dc',Shell3='#4b2270',Gold='#f0b83a',Cap='#d8392b',Cap2='#a8261f',Stem='#f6ead0',Dot='#fff3de',Glow='#6ff5d6',Moss='#6f9a3a',Moss2='#4f7a2c',Mouth='#8e3a4a',Lid='#94602f',White='#fff8ea',Iris='#ffb42a')
def snail():
    p=Plume(0);B=p.bone;p.soft=.05;B('body','root',(0,.16,.0));B('chest','body',(0,.20,.30));B('neck','chest',(0,.38,.56));hc=A(0,.86,.80);B('head','neck',tuple(hc-A(0,.10,.05)));B('tail','body',(0,.12,-.45));B('tip','tail',(0,.08,-.80))
    p.e((0,.12,.0),(.32,.135,.62),'Main','body',k=.10);p.e((0,.10,.42),(.28,.13,.32),'Main','chest',k=.10);p.t([(0,.12,-.42),(0,.09,-.78),(0,.045,-1.12)],[.150,.095,.020],'Main','tail',k=.08,m=False);p.t([(0,.075,-.80),(0,.045,-1.15)],[.085,.015],'Main','tip',k=.04,m=False)
    p.t([(0,.18,.34),(0,.34,.60),(0,.60,.72),tuple(hc-A(0,.04,.02))],[.215,.195,.165,.155],'Main','neck',k=.10,m=False);p.e(tuple(hc),(.185,.165,.185),'Main','head',k=.06);p.e(tuple(hc+A(0,-.045,.11)),(.135,.100,.110),'Light','head',k=.05)
    B('jaw','head',tuple(hc+A(0,-.095,.03)));p.e(tuple(hc+A(0,-.120,.095)),(.105,.045,.110),'Light','jaw','jaw',.02);p.e(tuple(hc+A(0,-.090,.105)),(.082,.018,.092),'Mouth','jaw','jaw',.004);p.gh['jaw']=.013
    for x in(.028,.066):p.spike([hc+A(x,-.080,.200-x*.35),hc+A(x*.98,-.118,.196-x*.35)],[.017,.001],'White','jaw' if 0 else 'head',n=5)
    # a frilled skirt along the foot
    for i in range(20):
        t=i/19;z=.70-1.62*t;w=np.interp(t,[0,.12,.35,.6,.85,1],[.12,.235,.315,.285,.135,.05]);bn='chest' if z>.24 else 'body' if z>-.42 else 'tail' if z>-.8 else 'tip';p.leaf((w*.86,.085,z),U(A(1,-.42,-.25)),(0,1,.2),.115-.05*t,.060,('Dark','Main')[i%2],bn,tip='Light',seg=3,th=.22,bend=-.15,base=.9)
    # thick scales over neck and tail
    for r in range(6):
        o=A(0,.24,.44)*(1-r/5)+A(0,.74,.755)*(r/5)
        for i,a in enumerate(np.arange(.0 if r%2 else .28,2.3,.56)):p.coat(tuple(o),(np.sin(a),.35*np.cos(a),-np.cos(a)),.150,.064,'Shell','chest' if r<1 else 'neck' if r<5 else 'head',flow=(0,-1,-.35),lift=.20,tip='Shell2',mirror=a>.02,seg=3,cup=6,th=.16,cut=.72)
    for r in range(6):
        z=-.52-.095*r
        for a in((0,.75) if r%2 else (.38,)):p.coat((0,.07,z),(np.sin(a)*1.4,np.cos(a),0),.140-.010*r,.060-.006*r,'Shell','tail' if z>-.8 else 'tip',flow=(0,-.1,-1),lift=.18,tip='Shell2',mirror=a>0,seg=3,cup=6,th=.18,cut=.72)
    # bands down the front of the neck, plates on the forehead, thorns at the cheeks
    for r in range(8):t=r/7;o=A(0,.72,.755)*(1-t)+A(0,.26,.50)*t;P0,n0=p.on(tuple(o),(0,-.12,1));p.leaf(P0+n0*.002,U(A(0,-1,0)-n0*(-n0[1])+n0*.10),n0,.085,.095+.045*t,'Belly','neck' if t<.75 else 'chest',tip='Light',cut=.78,mirror=False,cup=6-2*t,th=.10,base=.92)
    for z,a,l,w in((.16,0,.12,.052),(.07,0,.14,.062),(.10,.55,.12,.048),(-.03,.30,.14,.060)):P0,n0=p.on(tuple(hc+A(0,0,z*.6)),(np.sin(a),np.cos(a),z*1.5));p.leaf(P0+n0*.003,U(A(0,.15,-1)-n0*(A(0,.15,-1)@n0)+n0*.16),n0,l,w,'Shell','head',tip='Shell2',cut=.72,mirror=a>0,cup=5,th=.18)
    for y,z,l in((-.03,.02,.10),(-.09,.05,.12)):P0,n0=p.on(tuple(hc+A(0,y,z)),(1,-.1,-.1));p.spike([P0-n0*.02,P0+U(A(.8,-.1,-.6))*l*.5,P0+U(A(.6,.15,-.9))*l],[.028,.019,.001],'Shell3','head',n=6,tip='Gold')
    # eyes on stalks, with lids that make it look stern
    for a in(1,):
        s0,s1,s2=hc+A(.085,.11,.02),hc+A(.135,.27,.045),hc+A(.175,.42,.10);B('st','head',tuple(s0),True);B('st2','st',tuple(s1),True);p.t([tuple(s0-A(0,.05,0)),tuple(s0),tuple(s1)],[.060,.050,.038],'Main','st',k=.04,m=True);p.t([tuple(s1),tuple(s2-A(0,.04,.01))],[.038,.042],'Main','st2',k=.02,m=True)
        e=s2;p.gh['eyes']=.011;p.e(tuple(e),(.094,.098,.094),'White','st2','eyes',.004);d=U(A(.18,-.02,1));p.stud(tuple(e),tuple(d),(.062,.066,.022),'Iris','st2',.45,g='eyes');p.stud(tuple(e+d*.010),tuple(d),(.036,.046,.022),'Eye','st2',.30,g='eyes');p.stud(tuple(e+d*.022),tuple(d+A(-.10,.22,0)),(.016,.016,.008),'Shine','st2',.1,g='eyes')
        V,F=[],[];K,M=6,14   # the lid: a cap that sits low and slants towards the middle
        for i in range(K):
            for j in range(M):t=i/(K-1)*1.46;q=2*np.pi*j/M;v=A(np.sin(t)*np.cos(q),np.cos(t),np.sin(t)*np.sin(q))*.106;V.append(e+rot((20,0,24))@v)
        for i in range(K-1):
            for j in range(M):x,y=i*M+j,i*M+(j+1)%M;F+=[(x,y,x+M),(y,y+M,x+M)]
        B('lid','st2',tuple(e),True);p.mesh(V,F,['Lid']*(len(F)-2*M)+['Dark']*2*M,'lid',np.linspace(1.05,.9,len(V)))
    for x,l,z in((.060,.13,.17),):q=hc+A(x,-.055,.17);p.spike([q,q+A(.045,-.02,.07),q+A(.075,.02,.12)],[.026,.021,.012],'Main','head',n=7);p.orb(q+A(.077,.024,.124),(.020,.020,.020),'Light','head')
    # the shell: a tube that winds inwards, with ridges, thorns and golden bands
    B('shell','body',(0,.24,-.10));R=.545;c=A(0,.225+R*.96,-.20);N=34;P,Q=[],[]
    for i in range(N):a=i/(N-1);th=-2.0+a*2*np.pi*1.78;rr=R*(1-a)**.95*.72;P.append(c+A(0,-np.cos(th+.6)*rr,np.sin(th+.6)*rr));Q.append(R*.41*(1-a)**.80+.034)
    sx=.60;f=lambda q:np.minimum.reduce([cone(q*A(sx,1,1).astype(q.dtype),P[i],P[i+1],Q[i],Q[i+1]) for i in range(N-1)]);p.add(f,c-R*1.75,c+R*1.75,'Shell','shell','shell',.012,False);p.gh['shell']=.0185
    ang=lambda q:np.arctan2(q[:,1]-c[1],q[:,2]-c[2]);rad=lambda q:np.hypot(q[:,1]-c[1],q[:,2]-c[2]);p.paintf(lambda q:np.sin(ang(q)*6+abs(q[:,0])*5)*rad(q)*.16,'Shell2',g='shell')
    for i in range(0,20,1):
        t=U(P[i+1]-P[i]);n=U(P[i]-c);r=Q[i]
        if P[i][1]<.35 and i<6:continue
        for j,b in enumerate((0,1.05)):
            dd=n*np.cos(b)+A(np.sin(b),0,0);q=P[i]*A(1,1,1)+A(dd[0]*r/sx,dd[1]*r,dd[2]*r);s=r*(.62 if j==0 else .40)
            if (i+j)%2==0:p.spike([q-dd*.02,q+dd*s*.55-t*s*.10,q+dd*s*1.05-t*s*.45],[s*.34,s*.22,.001],'Shell3','shell',n=7,mirror=b>0,tip='Gold')
    # moss, and mushrooms that glow
    ran=np.random.RandomState(4)
    for i in range(34):
        x,z=ran.uniform(-.24,.24),ran.uniform(-.50,.06);P0,n0=p.on((x*.5,c[1]+.18,z),(x*1.2,1,(z+.2)*.9),'shell');p.leaf(P0-n0*.006,U(A(x*2,-.55,(z+.2)*2)+n0*.25),n0,.13,.040,('Moss','Moss2')[i%2],'shell',point=1,seg=3,mirror=False,th=.3)
    def shroom_(x,z,s,cap,glow):
        P0,n0=p.on((x*.4,c[1]+.15,z),(x,1,(z+.2)*.9),'shell');d=U(n0+A(0,.7,0));t=P0+d*s*1.25;p.spike([P0-d*.02,P0+d*s*.6,t],[s*.30,s*.24,s*.22],'Stem','shell',n=8,mirror=False);x_=U(np.cross(d,(0,0,1)));y_=np.cross(d,x_);V,F,C=[],[],[];M=14;prof=[(0,.62),(.42,.55),(.74,.36),(.95,.10),(1.0,-.06),(.80,-.10),(.22,-.02)]
        for r_,h_ in prof:V+=[t+(x_*np.cos(q)+y_*np.sin(q))*r_*s*.92+d*h_*s for q in np.arange(M)*2*np.pi/M]
        for i in range(len(prof)-1):
            for j in range(M):a,b=i*M+j,i*M+(j+1)%M;F+=[(a,b,a+M),(b,b+M,a+M)];C+=[cap if i<4 else ('Glow' if glow else 'Dot')]*2
        t_=np.cross(A(*V[F[3*M][1]])-A(*V[F[3*M][0]]),A(*V[F[3*M][2]])-A(*V[F[3*M][0]]));F=F if t_@(V[F[3*M][0]]-t)>0 else [f[::-1] for f in F];p.mesh(V,F,C,'shell',np.ones(len(V)),mirror=False)
        for q in(.3,1.7,3.0,4.4,5.6):r_=.62;p.orb(t+(x_*np.cos(q)+y_*np.sin(q))*r_*s*.92+d*.44*s,(s*.13,)*3,'Dot','shell',mirror=False,n=6)
        p.orb(t+d*.62*s,(s*.15,s*.08,s*.15),'Dot','shell',mirror=False,n=6)
    shroom_(.06,-.17,.150,'Cap',1);shroom_(-.17,-.33,.105,'Cap',1);shroom_(.21,-.40,.085,'Cap2',1);shroom_(-.10,.03,.075,'Cap2',1);shroom_(.02,-.52,.070,'Cap',1)
    p.seat=(.12,0);return p
if __name__=='__main__':pet.LIGHT=.30;save(sys.argv[1],pack(snail(),COL,sys.argv[1],'snail',kind='snail',mouth=(0,.77,1.02)))
