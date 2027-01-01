"""The wind manta of the sky islands, heroic: it carries a storm"""
from plume import *
COL=dict(Main='#2f6fbe',Dark='#1d4688',Light='#69aee8',Belly='#eaf6ff',Tip='#17366e',Swirl='#c9efff',Bolt='#ffe45a',Cloud='#f4faff',Cloud2='#cfe4f7',Iris='#ffd23a',Lid='#275fa6',Mouth='#23406e',Gold='#ffd23a')
def manta():
    p=Plume(0);B=p.bone;Y=.85;W=1.42;B('body','root',(0,Y,-.05));B('head','body',(0,Y,.40));p.soft=.05
    p.e((0,Y,.04),(.33,.170,.55),'Main','body',k=.10);p.e((0,Y+.045,-.05),(.20,.170,.42),'Main','body',k=.10);p.e((0,Y-.005,.38),(.300,.150,.22),'Main','head',k=.08)
    # wings: thick at the body, swept back to a point
    zf=lambda t:.40-.10*t-.62*t**2.2;zb=lambda t:-.42-.05*np.sin(t*np.pi)-.36*t**2.6;B('w','body',(.24,Y,-.02),True);B('w2','w',(.66,Y+.02,-.06),True);B('w3','w2',(1.05,Y+.04,-.24),True);N=20;xs=np.linspace(.12,W,N);ye=lambda t:Y+.085*t*t
    for i,x in enumerate(xs):t=x/W;a,b=zf(t),zb(t);c=max(.03,(a-b)/2*(1-t**6));bn='w' if x<.66 else 'w2' if x<1.05 else 'w3';p.e((x,ye(t),(a+b)/2),(W/N*1.55,.105*(1-t)**1.15+.020,c),'Main',bn,k=.045)
    p.paintf(lambda v:v[:,1]-(ye(np.clip(abs(v[:,0])/W,0,1))-.028),'Belly');p.paintf(lambda v:W*.80-abs(v[:,0])-.10*np.sin(v[:,2]*14),'Tip',only=['Main']);p.paintf(lambda v:abs(v[:,0])-.13-.05*np.sin(v[:,2]*9),'Dark',only=['Main'],on=('body',))
    # feathery cloud edge at the back of the wings, dark thorns on the front
    for i in range(17):
        t=.14+.86*i/16.5;x=t*W;bn='w' if x<.66 else 'w2' if x<1.05 else 'w3';o=A(x,ye(t),zb(t)+.05)
        for k,(l,w,c,dy) in enumerate(((.25,.050,'Cloud',0),(.17,.044,'Cloud2',.012))):p.leaf(o+A(.02*k,dy,.01*k),U(A(.35*t+.05,-.04,-1)),(0,1,0),l*(1.05-.35*t),w,c,bn,tip='Swirl',th=.22,bend=.12,seg=4)
    for i in range(6):t=.34+.105*i;x=t*W;bn='w' if x<.66 else 'w2' if x<1.05 else 'w3';o=p.on((x,ye(t),zf(t)-.14),(0,0,1))[0]-A(0,0,.014);p.spike([o,o+A(.012,.006,.045),o+A(.040,.012,.080)],[.024,.016,.001],'Tip',bn,n=6,tip='Swirl')
    # wind swirls and lightning on top
    def top(x,z):return p.on((x,ye(abs(x)/W)-.0,z),(0,1,0))
    for cx,cz,R,s,bn in((.47,.02,.155,1,'w'),(.84,-.16,.110,-1,'w2')):p.ribbon([top(cx+np.cos(a*s+.6)*R*(.10+.90*u),cz+np.sin(a*s+.6)*R*(.10+.90*u)) for u in np.linspace(0,1,22) for a in [u*2*np.pi*1.55]],.0125,'Swirl',bn,h=.008)
    for Z,bn in(([(.26,.24),(.36,.17),(.33,.13),(.46,.235),(.435,.265),(.60,.23)],'w'),([(.62,.10),(.74,.04),(.71,.00),(.90,.0),(.875,-.045),(1.00,-.10)],'w2'),([(1.04,-.16),(1.13,-.22),(1.105,-.26),(1.25,-.36)],'w3'),([(.24,-.30),(.36,-.24),(.345,-.30),(.50,-.27),(.49,-.33),(.63,-.30)],'w')):Q=[(A(*Z[i])*(1-t)+A(*Z[i+1])*t) for i in range(len(Z)-1) for t in(0,.5)]+[A(*Z[-1])];p.ribbon([top(*q) for q in Q],.0125,'Bolt',bn,h=.009)
    # a ridge of thorns
    for i in range(8):z=.34-.115*i;P0,n0=top(0,z);s=(.7,1,1.2,1.25,1.15,1,.85,.7)[i];p.spike([P0-n0*.012,P0+A(0,.055,-.03)*s,P0+A(0,.095,-.10)*s],[.036*s,.024*s,.001],'Tip','head' if z>.3 else 'body',n=7,mirror=False,tip='Bolt',flat=.8)
    # head: horns in front that scoop the wind, stern eyes
    h=A(0,Y,.38);B('c','head',(.185,Y-.01,.50),True);p.t([(.185,Y-.005,.48),(.250,Y-.02,.64),(.225,Y-.05,.80),(.150,Y-.07,.88)],[.080,.066,.044,.010],'Main','c',k=.05,m=True);p.eyelid(h,(.98,.22,.36),.034,.036,iris='Iris',brow='Tip',h=2.1,fierce=1.9);p.paint((0,Y-.055,.60),(.150,.030,.05),'Mouth',m=False,on=('head',))
    # a tail like a whip with a fin and a bolt at the end
    T=[A(0,Y+.02,-.50),A(0,Y+.03,-.82),A(0,Y+.03,-1.14),A(0,Y+.07,-1.46),A(0,Y+.17,-1.76)];par='body'
    for i in range(4):nm=f't{i+1}';B(nm,par,tuple(T[i]));par=nm;r=(.090,.050,.034,.024,.016);p.t([tuple(T[i]+(A(0,0,.08) if i==0 else 0)),tuple(T[i+1])],[r[i],r[i+1]],'Main',nm,k=.05 if i==0 else .015,m=False,n=4)
    for i in range(3):p.leaf(T[1]+A(0,.02,.10-.07*i),U(A(0,.75,-1)),(1,0,0),.22-.03*i,.05,'Light','t1',tip='Swirl',mirror=False,th=.14)
    e=T[-1]
    for a in(-.95,-.45,.45,.95):p.leaf(e-A(0,0,-.05),U(A(np.sin(a),.10,-np.cos(a))),(0,1,0),.26 if abs(a)<.5 else .20,.050,'Light','t4',tip='Tip',mirror=False,th=.14)
    Z=[(0,0),(.055,-.10),(.020,-.10),(.075,-.24),(-.045,-.075),(-.010,-.075),(-.045,.02)];V=[e+A(x*1.3,.012,z*1.3-.10) for x,z in Z]+[e+A(x*1.3,-.012,z*1.3-.10) for x,z in Z];F=[(0,1,2),(0,2,5),(0,5,6),(5,2,3),(5,3,4)];F=[f if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[1]>0 else f[::-1] for f in F];F+=[(a+7,c_+7,b+7) for a,b,c_ in F];p.mesh(V,F,['Bolt']*len(F),'t4',np.ones(14),mirror=False)
    p.seat=(-.04,0);return p
Plume.BABY=dict(Plume.BABY,body=(1.02,1.08,.90),head=(1.16,1.22,1.08),lid=(1.16,1.22,1.08),w=(.74,1.,.84),c=(1.,1.1,.72),t=(1.,1.,.62))
if __name__=='__main__':pet.LIGHT=.30;pack(manta,COL,sys.argv[1],'manta',h=.0175,kind='manta',mouth=(0,.83,.95))
