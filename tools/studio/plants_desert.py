"""Plants of the Desert realm"""
from plants import *
from build_desert import N as N0,pot
from plants_jungle import palm as palm1
def palm0():b=palm1();b.L=[(v,n,I,'Bark' if s=='Trim' else s,*r) for v,n,I,s,*r in b.L];return b
N={**N0,'Rock':'#d09a5c','Rock2':'#b97a44','Cactus':'#5f9a56','Cactus2':'#7fb566','Pink':'#f27a9a','Dry':'#d9b860','Dry2':'#c49a48','Moss':'#7fae4a'}
def ribbed(b,P,r,sl='Cactus',n=9):P=smooth(P,14);b.add(lambda p:tube(P,r)(p)+.006*np.cos(np.arctan2(p[...,2]-P[0][2],p[...,0]-P[0][0])*n),np.min(P,0)-r-.02,np.max(P,0)+r+.02,sl,.0090,None,.26)
def cactus():
    b=Bag();ribbed(b,[(0,-.02,0),(0,.35,0),(0,.70,0)],.075);ribbed(b,[(.04,.30,0),(.17,.31,0),(.20,.38,0),(.20,.56,0)],.048);ribbed(b,[(-.04,.22,0),(-.15,.23,.02),(-.18,.30,.02),(-.18,.42,.02)],.044)
    for c,k in(((0,.775,0),1),((.20,.612,0),.7),((-.18,.468,.02),.7)):[b.ball(V(*c)+V(C(a)*.026*k,0,S(a)*.026*k),(.022*k,.018*k,.022*k),'Pink',m=8) for a in np.arange(5)*1.257];b.ball(V(*c)+V(0,.012*k,0),(.013*k,)*3,'Gold',m=7)
    q=np.random.RandomState(1)
    for i in range(34):a=q.rand()*6.28;y=.10+.60*q.rand();o=V(C(a)*.080,y,S(a)*.080);cyl(b,'White',o,o+V(C(a)*.020,.006,S(a)*.020),.0024,4,.0004)
    return b
def round_():
    b=Bag()
    for x,z,r in((0,0,.105),(.135,.06,.070),(-.09,.11,.058)):
        b.add(lambda p:ell(p,(x,r*.80,z),(r,r*.92,r))+r*.055*np.cos(np.arctan2(p[...,2]-z,p[...,0]-x)*10),(x-r*1.2,-.01,z-r*1.2),(x+r*1.2,r*1.9,z+r*1.2),'Cactus2',.0080,None,.26);[b.ball((x+C(a)*r*.20,r*1.74,z+S(a)*r*.20),(r*.20,r*.15,r*.20),('Pink','Orange')[r<.08],m=8) for a in np.arange(5)*1.257]
        [cyl(b,'White',(x+C(a)*r*C(t)*.98,r*.80+S(t)*r*.92,z+S(a)*r*C(t)*.98),(x+C(a)*r*C(t)*1.20,r*.80+S(t)*r*1.10,z+S(a)*r*C(t)*1.20),.0022,4,.0004) for a in np.arange(10)*.628+.314 for t in(.1,.65)]
    return b
def dry():b=Bag();grass(b,(0,0,0),1.35,'Dry',9);grass(b,(.12,0,.06),1.0,'Dry2',7);grass(b,(-.10,0,.08),.9,'Dry',7);return b
def pots():b=Bag();pot(b,(0,.085,0),2.0);pot(b,(.16,.055,.08),1.35,'Blue','Gold');pot(b,(-.13,.05,.11),1.15,'Clay','Gem');return b
def stone():b=Bag();rock(b,(0,.07,0),.17,'Rock',6);rock(b,(.02,.20,-.01),.095,'Rock2',11);rock(b,(.18,.03,.07),.095,'Rock2',3);grass(b,(-.17,0,.09),.8,'Dry',6);return b
def archr():   # a natural arch of layered rock, half size
    b=Bag();f=lambda p:(lambda x,y,z:np.maximum(sm(.10,cone(p,(-.36,-.05,0),(-.30,.42,0),.20,.13),cone(p,(-.30,.42,0),(.02,.60,0),.13,.12),cone(p,(.02,.60,0),(.30,.44,.02),.12,.13),cone(p,(.30,.44,.02),(.40,-.05,.04),.13,.24))+.012*S(y*42+S(x*5)*1.2)+.010*S(x*13+z*9),-.02-y))(p[...,0],p[...,1],p[...,2]);b.add(f,(-.62,-.03,-.30),(.70,.78,.34),'Rock',.0165,None,.40);rock(b,(-.62,.06,.16),.15,'Rock2',4);rock(b,(.68,.05,.22),.13,'Rock2',7);return b
def oasis():   # water with palms around it, half size
    b=Bag();turn(b,'Sand',(0,0,0),[(-.03,.62),(.018,.58),(.030,.52)],.0160,.035,.5,5);turn(b,'Water',(0,.018,0),[(0,.50),(.018,.485)],.0150,.030,.5,5);A=np.arange(5)*1.257+.4
    for i,a in enumerate(A):
        q=palm0();k=.62+.08*(i%3);t=a*2.3;R=lambda v:np.stack([v[:,0]*C(t)+v[:,2]*S(t),v[:,1],-v[:,0]*S(t)+v[:,2]*C(t)],-1);q.L=[(R(v)*k,R(n),*r) for v,n,*r in q.L];join(b,q,(C(a)*.60,0,S(a)*.60));thin(b)
    [blade(b,('Leaf','Leaf2')[i%2],[(C(a)*.52,.02,S(a)*.52),(C(a)*.52,.12,S(a)*.52),(C(a)*.50,.20+.03*(i%3),S(a)*.50)],.016,(C(a),0,S(a))) for i,a in enumerate(np.concatenate([np.arange(5)*.10+k for k in(1.0,2.9,4.9)]))];[b.ball((x,.040,z),(.050,.006,.050),'Leaf',m=12) for x,z in((.2,.1),(.3,-.05),(-.2,-.2))];b.ball((.21,.052,.1),(.022,.018,.022),'Pink',m=8);return b
def thin(b):pass
R0=(.8,1.2)
PLANTS=[('oasis',oasis,2,[(-2.9,-3.0,1.15)],.62,1,1,(-.60,-.35,.70)),('arch',archr,2,[(1.2,-3.95,1.0)],.55,1,1,(.55,-.48,.72)),('palm',palm0,1,6,.10,.85,1.2,(.05,-.45,.72)),('cactus',cactus,1,10,.12,.8,1.25,(.98,-.05,.72)),('round',round_,1,9,.13,*R0,(-.40,.36,.85)),('dry',dry,1,13,.05,*R0,(.45,.32,.85)),('pots',pots,1,4,.13,.8,1.0,(.05,.36,.7)),('stone',stone,1,7,.18,*R0,(-.98,.28,.75))]
if __name__=='__main__':publish_plants(PLANTS,'desert',N)
