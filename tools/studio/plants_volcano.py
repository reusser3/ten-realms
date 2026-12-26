"""Plants and rocks of the Volcano forge realm"""
from plants import *
from build_volcano import N as N0,cells,rocky,puffs
N={**N0,'Ember':'#e8542a','Ember2':'#ff9a3a','Twig':'#3a2f30'}
def ember():   # a dark tree with leaves like fire
    b=Bag();rod(b,'Twig',smooth([(0,-.02,0),(.04,.16,0),(-.04,.36,.02),(.03,.56,0)],9),list(np.linspace(.066,.030,9)),.0080);[rod(b,'Twig',[V(.0,.32,.01),V(*q)],[.028,.016],.0066) for q in((-.19,.50,.0),(.20,.48,.05),(.02,.50,-.15))];L=[(.02,.68,0,.165),(-.21,.58,0,.125),(.22,.57,.06,.13),(.02,.58,-.18,.115),(.02,.57,.17,.115)];leafy(b,'Ember',L,.03,.0130);leafy(b,'Ember2',[(x*.95,y+.075,z*.95,r*.68) for x,y,z,r in L[:3]],.03,.0130);return b
def spikes():b=Bag();[gem(b,('Coal','Rock2')[i%2],(C(a)*.045*k,-.03,S(a)*.045*k),(C(a)*.15*k,h,S(a)*.15*k),.036) for i,(a,k,h) in enumerate(((0,.3,.42),(.9,1,.28),(2.1,1.1,.33),(3.3,1,.22),(4.2,1.1,.30),(5.3,1.1,.24)))];return b
def pool():
    from build import turn
    b=Bag();turn(b,'Rock',(0,0,0),[(-.03,.26),(.030,.235),(.045,.205),(.020,.18)],.0100,.012,.4,5);b.ball((0,.022,0),(.195,.014,.195),'Lava',m=24);[b.ball((C(a)*.10*k,.036,S(a)*.10*k),(r,r*.6,r),s,m=9) for a,k,r,s in((0,1,.026,'Fire'),(1.5,.6,.020,'Core'),(2.6,1.3,.030,'Fire'),(4.1,.9,.022,'Core'),(5.2,1.4,.018,'Fire'))];rock(b,(.22,.02,.08),.075,'Rock2',3);rock(b,(-.20,.02,-.10),.085,'Rock',5);return b
def flower():   # flowers that burn
    b=Bag();[blade(b,'Twig',[(0,0,0),(C(a)*.07,.045,S(a)*.07),(C(a)*.14,.030,S(a)*.14)],.026) for a in np.arange(6)*1.047]
    for x,z,h in((0,0,.21),(.08,.05,.15),(-.07,.06,.13)):cyl(b,'Twig',(x*.4,0,z*.4),(x,h,z),.008,6);[blade(b,'Ember',[(x,h-.01,z),(x+C(a)*.040,h+.020,z+S(a)*.040),(x+C(a)*.055,h+.065,z+S(a)*.055)],.024,(C(a),0,S(a))) for a in np.arange(5)*1.257];[fire(b,sl,(x,h+.005,z),(x+.004,h+.085*k,z),.022*k) for sl,k in(('Fire',1),('Core',.65))]
    return b
def vent():
    from build import turn
    b=Bag();turn(b,'Rock2',(0,0,0),[(-.02,.155),(.05,.115),(.11,.072),(.12,.060)],.0084,.010,.34,5);b.ball((0,.112,0),(.052,.016,.052),'Lava',m=12);puffs(b,'Steam',[(0,.18,0,.042),(-.03,.26,.01,.055),(.01,.35,0,.065),(-.04,.45,.0,.060)],.03,.0105,None,.2);return b
def hot():   # a rock with lava in the cracks
    b=Bag();q=np.random.RandomState(6);D=q.randn(11,3);D/=np.linalg.norm(D,axis=1,keepdims=True);D=np.concatenate([D,np.eye(3),-np.eye(3)]);h=np.concatenate([.66+.28*q.rand(11),[.95,.8,.95,.95,.95,.95]]);c=V(0,.09,0);r=.19;f=lambda p:.014*np.log(np.exp(np.clip(((p-c)@D.T-r*h)/.014,-30,30)).sum(-1));rocky(b,f,cells(5,30,(-.2,-.05,-.2),(.2,.3,.2)),(-.24,-.03,-.24),(.24,.32,.24),'Rock2',.022,.0100,.34);rock(b,(.19,.03,.08),.09,'Rock',3);return b
def stone():b=Bag();rock(b,(0,.07,0),.18,'Rock',8);rock(b,(.18,.03,.07),.10,'Rock2',3);[blade(b,'Ember',[(-.17,0,.08),(-.17+C(a)*.03,.07,.08+S(a)*.03),(-.17+C(a)*.08,.11,.08+S(a)*.08)],.014,(C(a),0,S(a))) for a in np.arange(5)*1.257];return b
R0=(.8,1.25)
PLANTS=[('ember',ember,1,12,.12,.9,1.35,(-.45,-.40,.90)),('spikes',spikes,1,10,.14,*R0,(.30,-.35,.95)),('pool',pool,1,5,.24,.9,1.2,(.80,.0,.85)),('vent',vent,1,4,.14,.9,1.2,(-.92,.02,.80)),('hot',hot,1,8,.19,.8,1.2,(.88,.50,.75)),('flower',flower,1,11,.05,*R0,(-.40,.42,.90)),('stone',stone,1,6,.18,*R0,(.32,.42,.78))]
if __name__=='__main__':publish_plants(PLANTS,'volcano',N)
