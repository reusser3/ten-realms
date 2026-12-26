"""Plants of the Mushroom forest"""
from plants import *
from build_mushroom import N as N0,glows
N={**N0,'Rock':'#9a9088','Fern':'#6fae4a','Fern2':'#8fc85a','Pink':'#d85a92'}
def tree(cap,h,seed=2):   # half size
    def f():
        b=Bag();turn(b,'Stem',(0,0,0),[(-.02,.150),(h*.08,.120),(h*.35,.082),(h*.8,.068),(h,.085)],.0110,.004);mcap(b,(0,h+.01,0),.34,.20,cap,'Spots','Gills',11,seed,.15);turn(b,'Gills',(0,h*.80,0),[(-.02,.100),(0,.088),(.012,.070)],.0090,.004);[rod(b,'Stem',[V(C(a)*.10,.05,S(a)*.10),V(C(a)*.20,-.01,S(a)*.20)],[.045,.012],.0085) for a in(.4,2.4,4.5)];glows(b,[(.17,.10,1.0,'Teal'),(-.15,.14,.8,'Violet')]);return b
    return f
def trio(c1,c2):
    def f():
        b=Bag()
        for x,z,h,r,c,l in((0,0,.40,.235,c1,(0,1,0)),(.23,.10,.24,.145,c2,(.25,1,.1)),(-.19,.14,.17,.115,c1,(-.2,1,.2))):turn(b,'Stem',(x,0,z),[(-.02,r*.42),(h*.25,r*.34),(h*.75,r*.26),(h,r*.32)],.0080,.002);mcap(b,(x,h,z),r,r*.66,c,'Spots','Gills',7,4,.17,l)
        return b
    return f
def lights(a,c):
    def f():
        b=Bag();glows(b,[(0,0,2.4,a),(.13,.05,1.7,c),(-.11,.07,1.5,a),(.03,.14,1.2,c),(-.05,-.11,1.6,c),(.12,-.09,1.2,a)]);return b
    return f
def fern():
    b=Bag()
    for i in range(8):
        a=i*.785;d=V(C(a),0,S(a));P=smooth([V(0,0,0),d*.13+V(0,.17,0),d*.29+V(0,.16,0),d*.37+V(0,.07,0)],9);rod(b,'Moss',P,.0085,.0066);e=np.cross(d,V(0,1,0))
        for j in range(1,9):
            for s in(-1,1):w=.085*(1-abs(j-3.5)/7.5);blade(b,('Fern','Fern2')[i%2],[P[j],V(*P[j])+(e*s*w+d*w*.45)*.5+V(0,.004,0),V(*P[j])+e*s*w+d*w*.45-V(0,.018,0)],.022,m=0)
    return b
def curls():   # curled young ferns
    b=Bag()
    for x,z,h,s in((0,0,.40,1),(.12,.06,.27,-1),(-.10,.08,.21,1)):Q=[V(x,0,z),V(x-.02*s,h*.5,z)]+[V(x+s*(.055-.055*C(t)*(1-t/9.5)),h+.055*S(t)*(1-t/9.5),z) for t in np.linspace(.2,7.6,18)];rod(b,'Fern2',Q,list(np.linspace(.024,.009,len(Q))),.0070)
    return b
def stone():b=Bag();rock(b,(0,.05,0),.20,'Rock',3,'Moss');rock(b,(.19,.02,.10),.10,'Rock',7,'Moss');glows(b,[(-.19,.12,1.0,'Teal'),(-.23,.05,.7,'Violet')]);return b
R0=(.8,1.15)
PLANTS=[('tall',tree('Cap2',1.15),2,[(-2.8,-3.0,1.05),(1.1,-4.0,.95)],.30,1,1,(-.50,-.50,.68)),('tall2',tree('Cap4',.92,5),2,[(-3.8,-1.1,.95),(-1.1,-4.15,1.0)],.28,1,1,(.10,-.60,.68)),('tall3',tree('Cap3',.76,7),2,[(2.6,-3.2,1.0)],.26,1,1,(.65,-.48,.68)),('trio',trio('Cap','Cap3'),1,6,.13,*R0,(-.95,.05,.45)),('trio2',trio('Pink','Cap2'),1,6,.13,*R0,(.95,.02,.45)),('lights',lights('Teal','Violet'),1,12,.07,*R0,(-.45,.38)),('fern',fern,1,9,.05,*R0,(.10,.36)),('curls',curls,1,8,.05,.8,1.2,(.55,.42)),('stone',stone,1,6,.20,.7,1.2,(.92,.45,.45))]
if __name__=='__main__':publish_plants(PLANTS,'mushroom',N)
