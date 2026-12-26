"""Plants of the Greek and Roman realm"""
from plants import *
from build_greek import N as N0,amph
N={**N0,'Rock':'#d8cdb8','Moss':'#9fae5e','Pine':'#4f7a45','Pine2':'#5f8c50','Lav':'#9a7ad0','Pink':'#e88aa8','Twig':'#8a6a4a'}
def cypress():
    b=Bag();rod(b,'Twig',[V(0,-.02,0),V(0,.16,0)],[.034,.026],.0074);b.add(lambda p:np.maximum((np.hypot(p[...,0],p[...,2])-np.interp(p[...,1],[.10,.18,.40,.75,1.05,1.22],[.02,.105,.135,.110,.060,.005]))*.8+.012*S(p[...,1]*38+np.arctan2(p[...,2],p[...,0])*3)*S(np.arctan2(p[...,2],p[...,0])*5),0*p[...,0]-9),(-.17,.08,-.17),(.17,1.26,.17),'Pine',.0125,None,.20);return b
def olive():
    b=Bag();rod(b,'Twig',smooth([(0,-.02,0),(.03,.12,.01),(-.03,.25,.0),(.04,.38,.02)],8),[.070,.056,.050,.048,.046,.044,.040,.034],.0080);[rod(b,'Twig',[V(-.0,.26,0),V(s*.16,.42,.03*s)],[.034,.020],.0070) for s in(-1,1)];L=[(0,.53,0,.17),(-.18,.47,-.03,.125),(.19,.48,.04,.135),(.04,.45,.15,.105),(-.02,.46,-.15,.11)];leafy(b,'Olive',L);dots(b,L,('Fruit',),15,.021);return b
def lavender():
    b=Bag();q=np.random.RandomState(4)
    for i in range(22):a=i*2.4;r=.030*np.sqrt(i);d=V(C(a),0,S(a));t=d*r*1.7+V(0,.17+.05*q.rand(),0);rod(b,'Leaf',[d*r*.7,t],.0050,.0062,None,.12);b.ball(t+V(0,.018,0),(.013,.036,.013),'Lav',m=6)
    return b
def bush():b=Bag();L=[(0,.10,0,.125),(.12,.07,.04,.085),(-.11,.07,.05,.09),(.02,.07,-.10,.085)];leafy(b,'Pine2',L);dots(b,L,('Pink','White'),14,.022,4,.1);return b
def ruin():b=Bag();column(b,'Marble',0,0,.34,0,.055,'Marble2');b.add(lambda p:np.maximum(np.hypot(p[...,1]-.052,p[...,2]-.17-.15*(p[...,0]-.10))-.050+.0030*abs(np.sin(np.arctan2(p[...,1]-.052,p[...,2]-.17)*5)),abs(p[...,0]-.10)-.12),(-.04,-.01,.05),(.24,.12,.29),'Marble',.0080,None,.28);b.ball((.04,.33,0),(.05,.03,.05),'Marble2',m=8);[blade(b,'Leaf',[(C(a)*.07,0,S(a)*.07),(C(a)*.10,.07,S(a)*.10),(C(a)*.15,.10,S(a)*.15)],.018,(C(a),0,S(a))) for a in np.arange(6)*1.047];return b
def pots():b=Bag();amph(b,(0,0,0),1.15);amph(b,(.13,0,.07),.8,'Clay2','Clay');leafy(b,'Leaf2',[(0,.27,0,.070),(.045,.25,.03,.045),(-.04,.25,-.02,.045)],.02,.0100);[b.ball((.055*C(i*1.26),.30+.012*(i%2),.055*S(i*1.26)),(.020,)*3,('Red','Pink')[i%2],m=8) for i in range(5)];return b
def stone():b=Bag();rock(b,(0,.05,0),.18,'Rock',5,'Moss');rock(b,(.17,.02,.09),.09,'Rock',2);grass(b,(-.17,0,.08),.8,'Leaf2');return b
R0=(.8,1.2)
PLANTS=[('cypress',cypress,1,15,.12,.85,1.25,(-.80,-.35,.72)),('olive',olive,1,10,.15,.9,1.25,(-.15,-.40,.85)),('lavender',lavender,1,12,.06,*R0,(-.48,.34,.75)),('bush',bush,1,8,.12,*R0,(.42,.38,.75)),('ruin',ruin,1,4,.16,.9,1.2,(.48,-.30,.80)),('pots',pots,1,4,.12,.8,1.0,(-.02,.40,.75)),('stone',stone,1,6,.18,.7,1.2,(.90,.10,.75))]
if __name__=='__main__':publish_plants(PLANTS,'greek',N)
