"""Plants of the Viking realm"""
from plants import *
from build_viking import N as N0,rstone,barrels
N={**N0,'Rock':'#8f9694','Pine':'#3f6b58','Pine2':'#4f8068','Birch':'#efe9dc','BLeaf':'#c9b850','Moss':'#7f9f5a','Heath':'#a06ab0'}
def pine():
    b=Bag();cyl(b,'Bark',(0,-.02,0),(0,.25,0),.042,9,.034)
    for i in range(4):
        y=.15+.185*i;r=.235-.048*i;h=.27-.022*i;f=lambda p:(lambda q,yy,a:np.maximum((q-r*(1-yy/h)*(1+.09*np.cos(a*8+i)))*.72,-yy-.030*np.cos(a*8+i)-.004))(np.hypot(p[...,0],p[...,2]),p[...,1]-y,np.arctan2(p[...,2],p[...,0]));lo,hi=(-r*1.15,y-.05,-r*1.15),(r*1.15,y+h+.01,r*1.15);b.add(f,lo,hi,('Pine','Pine2')[i%2],.0130,None,.22);b.add(lambda p:np.maximum(f(p)-.009,(y+h*.42+.030*np.cos(np.arctan2(p[...,2],p[...,0])*5+i*2)-p[...,1])*.8),(-r*1.15,y+h*.25,-r*1.15),(r*1.15,y+h+.03,r*1.15),'Snow',.0125,None,.24)
    return b
def birch():
    b=Bag();rod(b,'Birch',smooth([(0,-.02,0),(.02,.25,0),(-.02,.50,.01),(.02,.72,0)],9),list(np.linspace(.040,.020,9)),.0072);[rod(b,'Birch',[V(-.01,.45,0),V(*q)],[.018,.010],.0062) for q in((.15,.62,.03),(-.15,.60,-.02))];[slab(b,'Dark',(.012*S(i*2.)+.02*S(i)-.018,.07+.075*i,.026),(.012*S(i*2.)+.02*S(i)+.010,.078+.075*i,.040)) for i in range(5)];leafy(b,'BLeaf',[(.02,.82,0,.135),(.17,.70,.03,.105),(-.16,.69,-.02,.110),(.02,.70,-.12,.09),(.01,.68,.12,.09)],.03);return b
def stump():
    b=Bag();turn(b,'Bark',(0,0,0),[(-.02,.125),(.03,.098),(.14,.086)],.0078,.005);turn(b,'Cut',(0,.138,0),[(0,.080),(.008,.078)],.0066);b.ball((0,.147,0),(.045,.003,.045),'Bark',m=16);b.ball((0,.148,0),(.034,.0035,.034),'Cut',m=16);A,B2=V(.02,.155,.0),V(.155,.285,.04);cyl(b,'Wood',A,B2,.011,7);d=(B2-A)/np.linalg.norm(B2-A);b.add(lambda p:np.maximum(np.hypot(p[...,0]-.012,p[...,1]-.182)-.042,abs(p[...,2])-.009),(-.05,.12,-.03),(.08,.24,.03),'Iron',.0056,None,.35);from build import logs;logs(b,(-.17,0,.08),2,.08,.028,(.3,0,1));return b
def berry():b=Bag();L=[(0,.09,0,.115),(.11,.06,.04,.080),(-.10,.06,.05,.085),(.02,.06,-.09,.08)];leafy(b,'Leaf',L);dots(b,L,('Fruit','Fruit','White'),16,.019,5,.05);return b
def heath():
    b=Bag();q=np.random.RandomState(2)
    for i in range(15):a=i*2.4;r=.038*np.sqrt(i);d=V(C(a),0,S(a));t=d*r*1.5+V(0,.10+.05*q.rand(),0);cyl(b,'Moss',d*r*.8,t,.0050,5);[b.ball(t+d*.0+V(.006*(-1)**j,.010+.022*j,0),(.015-.003*j,.017,.015-.003*j),('Heath','White')[i%6==5],m=6) for j in range(2)]
    return b
def rune():b=Bag();rstone(b,(0,-.02,0),.085,.36,4,3,.85);grass(b,(.11,0,.05),.8);grass(b,(-.11,0,.04),.7);return b
def stone():b=Bag();rock(b,(0,.07,0),.18,'Rock',8,'Snow');rock(b,(.18,.03,.07),.10,'Rock',3,'Snow');grass(b,(-.17,0,.09),.8,'Moss');return b
def mount(h=1.05,seed=3):   # half size: a rocky mountain with snow
    def f():
        b=Bag();q=np.random.RandomState(seed);T=[(0,0,h,.50),(.34,.10,h*.62,.36),(-.33,.06,h*.55,.36),(.05,.32,h*.36,.32)];D=[(q.rand(7)*6.28,q.rand(7)) for _ in T]
        def g(p):
            o=9.
            for (x,z,H,r),(A,K) in zip(T,D):u,w=p[...,0]-x,p[...,2]-z;s=np.max([u*np.cos(a)+w*np.sin(a)-r*(.70+.25*k) for a,k in zip(np.arange(7)*.9+A*.09,K)],0);o=np.minimum(o,(s+r*np.clip(p[...,1]/H,0,2)*.93)*.62)
            return np.maximum(o,-.03-p[...,1])
        lo,hi=(-.80,-.04,-.62),(.82,h*1.12,.76);b.add(g,lo,hi,'Rock',.0210,None,.30);b.add(lambda p:np.maximum(g(p)-.016,(h*.50+.05*S(p[...,0]*17)+.05*S(p[...,2]*15+1)-p[...,1])*.7),(-.6,h*.35,-.5),(.6,h*1.16,.5),'Snow',.0190,None,.34)
        for x,z,s in((.55,.46,.42),(-.48,.50,.36),(.30,.60,.30)):
            t=pine();t.L=[(v*s,*r) for v,*r in t.L];join(b,t,(x,0,z))
        return b
    return f
R0=(.8,1.2)
PLANTS=[('mount',mount(),2,[(-2.9,-3.05,1.15)],.62,1,1,(-.60,-.50,.70)),('mount2',mount(.86,8),2,[(.9,-4.05,1.0)],.58,1,1,(.62,-.55,.66)),('pine',pine,1,17,.12,.85,1.3,(.02,-.30,.75)),('birch',birch,1,7,.10,.9,1.2,(-.98,.10,.72)),('stump',stump,1,4,.13,.8,1.0,(.40,.30,.80)),('berry',berry,1,7,.12,*R0,(-.42,.36,.80)),('heath',heath,1,11,.06,*R0,(-.80,.55,.80)),('rune',rune,1,3,.12,.9,1.1,(.92,.10,.80)),('stone',stone,1,7,.18,*R0,(.85,.48,.75))]
if __name__=='__main__':publish_plants(PLANTS,'viking',N)
