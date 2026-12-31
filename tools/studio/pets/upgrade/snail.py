"""The giant snail of the mushroom forest, heroic: a knight that carries a spiral castle"""
from plume import *
COL=dict(Main='#d9a368',Dark='#a26c38',Light='#f4d7a6',Belly='#fff0d2',Shell='#5f2a8c',Shell2='#a35fd0',Shell3='#3f1b62',Plate='#54307c',Plate2='#6b3f9a',Gold='#f0b83a',Cap='#d8392b',Cap2='#a8261f',Stem='#f6ead0',Dot='#fff3de',Glow='#6ff5d6',Moss='#6f9a3a',Moss2='#4f7a2c',Mouth='#8e3a4a',Lid='#54307c',White='#fff8ea',Iris='#ffb42a')
def snail():
    p=Plume(0);B=p.bone;p.soft=.05;Y=1-.35*p.AGE
    B('body','root',(0,.16,.0));B('chest','body',(0,.22,.30));B('neck','chest',(0,.44,.52));hc=A(0,.93,.70);B('head','neck',tuple(hc-A(0,.10,.07)));B('tail','body',(0,.12,-.45));B('tip','tail',(0,.08,-.82))
    # one strong foot, a deep chest and an arched neck
    p.e((0,.12,.0),(.30,.135,.62),'Main','body',k=.10);p.e((0,.17,.34),(.265,.205,.30),'Main','chest',k=.12);p.t([(0,.12,-.42),(0,.09,-.80),(0,.05,-1.20)],[.150,.095,.016],'Main','tail',k=.08,m=False);p.t([(0,.075,-.82),(0,.05,-1.22)],[.085,.014],'Main','tip',k=.04,m=False)
    p.t([(0,.24,.34),(0,.44,.55),(0,.70,.62),tuple(hc-A(0,.04,.04))],[.240,.205,.160,.145],'Main','neck',k=.12,m=False)
    # a broad head with a heavy brow, strong cheeks and a jaw
    p.e(tuple(hc),(.172,.140,.175),'Main','head',k=.06);p.e(tuple(hc+A(.080,-.035,.075)),(.085,.080,.105),'Main','head',k=.05);p.t([tuple(hc+A(0,.0,.06)),tuple(hc+A(0,-.020,.215))],[.110,.082],'Main','head',k=.05,m=False);p.stud(tuple(hc+A(0,.0,.16)),(.36,.30,1),(.013,.010,.005),'Dark','head',.2)
    B('jaw','head',tuple(hc+A(0,-.085,.03)));p.t([tuple(hc+A(0,-.115,.03)),tuple(hc+A(0,-.130,.13)),tuple(hc+A(0,-.110,.215))],[.082,.078,.050],'Light','jaw','jaw',.02,m=False);p.gh['jaw']=.0135;p.e(tuple(hc+A(0,-.075,.135)),(.075,.020,.090),'Mouth','jaw','jaw',.004)
    for x,z,l in((.030,.255,.034),(.062,.225,.048),(.088,.165,.034)):p.spike([hc+A(x,-.070,z),hc+A(x*1.02,-.070-l,z-.006)],[.015,.001],'White','head',n=5)
    # the foot has a wavy golden-brown hem
    hem=lambda v:v[:,1]-.075-.016*np.sin(v[:,2]*34);p.paintf(hem,'Dark',only=['Main'],on=('body','chest','tail','tip'));p.paintf(lambda v:hem(v)+.030,'Light',only=['Dark'],on=('body','chest','tail','tip'))
    for i in range(11):
        t=i/10;z=.52-1.45*t;w=np.interp(t,[0,.12,.35,.6,.85,1],[.215,.265,.300,.265,.120,.05]);bn='chest' if z>.24 else 'body' if z>-.42 else 'tail' if z>-.8 else 'tip';P0,n0=p.on((0,.17-.05*t,z),(1,.30,0));p.orb(P0+n0*.002,(.010,.026-.010*t,.026-.010*t),'Glow',bn,n=8)
    # belly plates on the neck
    front=lambda v:np.interp(v[:,1],[.15,.30,.50,.75,.95],[.60,.665,.700,.705,.80])-v[:,2]+.9*np.maximum(0,abs(v[:,0])-.085-.05*(1-v[:,1]))
    p.paintf(front,'Belly',only=['Main'],on=('neck','chest'));p.paintf(lambda v:abs((v[:,1]*13+.35*np.cos(v[:,0]*16))%1-.5)-.13,'Light',only=['Belly'],on=('neck','chest'))
    for i in range(20):
        t=i/19;z=.60-1.62*t;w=np.interp(t,[0,.10,.30,.6,.85,1],[.13,.225,.290,.255,.115,.04]);bn='chest' if z>.24 else 'body' if z>-.42 else 'tail' if z>-.8 else 'tip';p.leaf((w*.90,.082,z),U(A(1,-.40,-.22+.5*(i==0))),(0,1,.2),.125-.055*t,.066-.012*t,('Dark','Main')[i%2],bn,tip='Light',seg=3,th=.24,bend=-.15,base=.9)
    # armor: four plates over the neck like a collar, a helmet, a guard on the tail
    ax=lambda q:(q[...,1]-.24)*.80+(q[...,2]-.34)*.42   # how far along the neck
    for i,(a,b_,nm,bn,t1) in enumerate(((.02,.17,'n0','chest',.066),(.145,.285,'n1','neck',.060),(.260,.395,'n2','neck',.054),(.370,.500,'n3','neck',.048))):
        zone=lambda q,a=a,b_=b_:np.hypot(np.maximum(abs(ax(q)-(a+b_)/2)-(b_-a)/2+.045,0),np.maximum(-( .445+.36*(q[...,1]-.24)-q[...,2])+.045,0))+np.minimum(np.maximum(abs(ax(q)-(a+b_)/2)-(b_-a)/2+.045,-(.445+.36*(q[...,1]-.24)-q[...,2])+.045),0)-.045
        p.armor(nm,('neck','chest'),zone,lambda q,a=a,b_=b_,t1=t1:t1-.030*np.clip((ax(q)-a)/(b_-a),0,1),('Plate','Plate2')[i%2],bn,rim='Gold',rimw=.017,gh=.0165,lo=(-.36,.10,.0),hi=(.36,1.02,.95))
    zh=lambda q:np.maximum(np.maximum(hc[1]+.040+.10*np.clip((q[...,2]-hc[2]-.02)/.2,0,1)-q[...,1],q[...,2]-hc[2]-.235),hc[2]-.150-q[...,2]);p.armor('helm',('head',),lambda q:np.maximum(zh(q),.062-np.hypot(q[...,0]-.085,q[...,2]-hc[2]-.015)),lambda q:.022+.014*np.clip((hc[2]-q[...,2])/.15,0,1),'Plate2','head',rim='Gold',rimw=.014,gh=.0125)
    P0,n0=p.on(tuple(hc),(0,.75,.85),'helm');p.spike([P0-n0*.01,P0+n0*.05+A(0,.03,0),P0+n0*.085+A(0,.10,-.02),P0+n0*.075+A(0,.19,-.075)],[.040,.034,.022,.001],'Gold','head',n=8,mirror=False)
    for y,z,l in((-.01,-.02,.13),(-.075,.0,.11)):P0,n0=p.on(tuple(hc+A(0,y,z)),(1,-.05,-.1));p.spike([P0-n0*.02,P0+U(A(.85,.0,-.55))*l*.55,P0+U(A(.62,.32,-.85))*l],[.032,.022,.001],'Plate','head',n=7,tip='Gold')
    zt=slab(-.86,-.60,lambda q:.075,.04);p.armor('tg',('tail','tip'),zt,lambda q:.020+.020*np.clip((-.6-q[...,2])/.26,0,1),'Plate','tail',rim='Gold',rimw=.015,gh=.0135);zt2=slab(-1.02,-.84,lambda q:.065,.035);p.armor('tg2',('tail','tip'),zt2,lambda q:.018+.016*np.clip((-.84-q[...,2])/.18,0,1),'Plate2','tip',rim='Gold',rimw=.013,gh=.0125)
    # eyes on thick stalks, each under a visor of its own
    s0,s1,s2=hc+A(.085,.075,.015),hc+A(.125,.205,.030),hc+A(.155,.315,.080);B('st','head',tuple(s0),True);B('st2','st',tuple(s1),True);p.t([tuple(s0-A(0,.05,0)),tuple(s0),tuple(s1)],[.062,.056,.046],'Main','st',k=.03,m=True);p.t([tuple(s1),tuple(s2-A(0,.03,.01))],[.046,.054],'Main','st2',k=.02,m=True)
    c=(s0+s1)/2;z_=U(s1-s0);p.spike([c-z_*.016,c-z_*.014,c+z_*.014,c+z_*.016],[.050,.066,.064,.050],'Gold','st',n=10,base=1.,keep=True)
    q=1+.16*p.AGE;p.gh['eyes']=.0105;e=s2;p.e(tuple(e),(.080*q,.082*q,.080*q),'White','st2','eyes',.004);d=U(A(.10,-.05,1));p.stud(tuple(e),tuple(d),(.054*q,.056*q,.020),'Iris','st2',.45,g='eyes');p.stud(tuple(e+d*.010),tuple(d),(.024*q,.046*q,.020),'Eye','st2',.30,g='eyes');p.stud(tuple(e+d*.020),tuple(d+A(-.12,.26,0)),(.013*q,.014*q,.008),'Shine','st2',.1,g='eyes')
    B('lid','st2',tuple(e),True);K,M=7,16;V,F,C=[],[],[];R_=rot((6-14*p.AGE,0,27-15*p.AGE))
    for i in range(K):
        for j in range(M):t=i/(K-1)*(1.30-.10*p.AGE);a=2*np.pi*j/M;rr=(.094+.010*(i==K-1))*q;V.append(e+R_@(A(np.sin(t)*np.cos(a),np.cos(t),np.sin(t)*np.sin(a))*rr))
    for i in range(K-1):
        for j in range(M):x,y=i*M+j,i*M+(j+1)%M;F+=[(x,y,x+M),(y,y+M,x+M)];C+=['Gold' if i==K-2 else 'Plate2']*2
    p.mesh(V,F,C,'lid',np.full(len(V),1.));P0=e+R_@A(0,.094*q,0);p.spike([P0-R_@A(0,.01,0),P0+R_@A(0,.045,-.02),P0+R_@A(0,.075,-.07)],[.024,.018,.001],'Gold','lid',n=6)
    for l_,y in((.13,-.075),(.09,-.115)):o=hc+A(.055,y,.175);p.spike([o,o+A(.045,-.03,.05),o+A(.085,-.02,l_)],[.024,.019,.010],'Main','head',n=7,keep=True);p.orb(o+A(.087,-.017,l_+.003),(.017,)*3,'Glow','head')
    # the shell: a real spiral, wound like a ram's horn, with ribs, golden thorns and light in the groove
    B('shell','body',(0,.24,-.10));R=.665;gr=.36;kk=-np.log(1-gr)/(2*np.pi)*1.55;c=A(0,.725,-.235);th0=np.radians(-68);sx=.66
    def turns(q,n):
        y,z=q[...,1]-c[1],q[...,2]-c[2];ro=np.hypot(y,z);ph=(np.arctan2(y,z)-th0)%(2*np.pi);return ro,ph+2*np.pi*n
    rad=lambda th:R*.70*np.exp(-kk*th);tube=lambda th:rad(th)*.405*(1+.030*np.cos(th*9))
    def fs(q):
        d=None
        for n in range(4):ro,th=turns(q,n);r=rad(th);t=tube(th);e=np.sqrt((ro-r)**2+(q[...,0]*sx)**2)-t;d=e if d is None else np.minimum(d,e)
        return (d*.86).astype(q.dtype)
    p.add(fs,c-A(.48,.70,.78),c+A(.48,.70,.78),'Shell','shell','shell',.004,True);p.gh['shell']=.0205
    def near(v):
        best=np.full(len(v),9.);T=np.zeros(len(v));W=np.zeros(len(v))
        for n in range(4):ro,th=turns(v,n);r=rad(th);t=tube(th);e=np.sqrt((ro-r)**2+(v[:,0]*sx)**2)-t;k=e<best;best=np.where(k,e,best);T=np.where(k,th,T);W=np.where(k,(ro-r)/t,W)
        return T,W
    p.paintf(lambda v:np.cos(near(v)[0]*4.5+1.1*abs(near(v)[1]))*.05,'Shell2',g='shell');p.paintf(lambda v:.74+near(v)[1]-9*(near(v)[0]>11.5)*0,'Glow',g='shell',only=['Shell','Shell2']);p.paintf(lambda v:abs(near(v)[0]-.10)*R*.7-.030,'Gold',g='shell')
    at=lambda th:c+A(0,np.sin(th0+th),np.cos(th0+th))*rad(th);out=lambda th:A(0,np.sin(th0+th),np.cos(th0+th))
    for i in range(9):
        th=.95+.53*i;o=out(th);tg=U(at(th+.05)-at(th));t=tube(th);P0=at(th)+o*t
        if P0[1]<.40 and P0[2]>-.55:continue
        s=1.25-.05*i;p.spike([P0-o*.03,P0+o*.055*s+tg*.01,P0+o*.105*s+tg*.035,P0+o*.135*s+tg*.080],[.052*s,.042*s,.024*s,.001],'Shell3','shell',n=8,mirror=False,tip='Gold')
    for i in range(12):
        th=.7+.70*i;t=tube(th);a=.55;o=U(out(th)*np.sin(a)*.6+A(np.cos(a)/sx,0,0));P0=at(th)+A(t*np.cos(a)/sx,0,0)+out(th)*t*np.sin(a);k=np.exp(-kk*th*.8);p.spike([P0-o*.02,P0+o*.045*k,P0+o*.080*k+A(0,.01,0)],[.036*k,.026*k,.001],'Gold','shell',n=7)
    # moss on top, and a small forest of mushrooms that glow from below
    ran=np.random.RandomState(4)
    for i in range(30):x,z=ran.uniform(-.20,.20),ran.uniform(-.46,.02);P0,n0=p.on((x*.5,c[1]+.30,z),(x*1.2,1,(z+.23)*.9),'shell');p.leaf(P0-n0*.006,U(A(x*2,-.55,(z+.23)*2)+n0*.25),n0,.13,.042,('Moss','Moss2')[i%2],'shell',point=1,seg=3,mirror=False,th=.3)
    def shroom_(x,z,s,cap,lean=0):
        s*=1+.25*p.AGE;P0,n0=p.on((x*.4,c[1]+.30,z),(x,1,(z+.23)*.9),'shell');d=U(n0+A(lean,.9,0));t=P0+d*s*1.15;p.spike([P0-d*.02,P0+d*s*.6,t],[s*.34,s*.25,s*.23],'Stem','shell',n=9,mirror=False,keep=True);x_=U(np.cross(d,(0,0,1)));y_=np.cross(d,x_);V,F,C=[],[],[];M=16;prof=[(0,.68),(.34,.62),(.66,.44),(.90,.18),(1.0,-.06),(.86,-.14),(.24,.0)]
        for r_,h_ in prof:V+=[t+(x_*np.cos(a)+y_*np.sin(a))*r_*s+d*h_*s for a in np.arange(M)*2*np.pi/M]
        for i in range(len(prof)-1):
            for j in range(M):a,b=i*M+j,i*M+(j+1)%M;F+=[(a,b,a+M),(b,b+M,a+M)];C+=[cap if i<4 else 'Glow']*2
        V=np.array(V);f0=F[3*M];t_=np.cross(V[f0[1]]-V[f0[0]],V[f0[2]]-V[f0[0]]);F=F if t_@(V[f0[0]]-t)>0 else [f[::-1] for f in F];p.mesh(V,F,C,'shell',np.ones(len(V)),mirror=False)
        for a in(.3,1.6,2.9,4.2,5.4):p.orb(t+(x_*np.cos(a)+y_*np.sin(a))*.60*s+d*.485*s,(s*.13,)*3,'Dot','shell',mirror=False,n=7)
        p.orb(t+d*.66*s,(s*.16,s*.07,s*.16),'Dot','shell',mirror=False,n=7)
    shroom_(.04,-.22,.165,'Cap');shroom_(-.18,-.38,.115,'Cap',-.5);shroom_(.20,-.42,.095,'Cap2',.6);shroom_(-.13,-.02,.080,'Cap2',-.4);shroom_(.17,-.06,.070,'Cap',.5)
    p.seat=(.10,0);return p
Plume.BABY=dict(Plume.BABY,body=(.96,.95,.84),chest=(1.02,.92,.9),neck=(1.10,.74,.90),head=(1.30,1.24,1.2),jaw=(1.30,1.24,1.2),st=(1.24,.92,1.15),lid=(1.24,1.24,1.24),shell=(.86,.80,.80),tail=(.95,.95,.68),tip=(.95,.95,.65))
if __name__=='__main__':pet.LIGHT=.20;pack(snail,COL,sys.argv[1],'snail',kind='snail',mouth=(0,.86,.95))
