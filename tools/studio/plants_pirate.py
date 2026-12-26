"""Plants of the Pirate cove realm"""
from plants import *
from build_pirate import N as N0,kegs,chest,anchor
N={**N0,'Rock':'#b0a58f','Rock2':'#8a7a68','Moss':'#7fae4a','Leaf':'#5fae4a','Leaf2':'#8fc85a','Coco':'#6b4a2e','Pink':'#f28a9a','Orange':'#f0903a','Shell':'#f6d9c0','Dry':'#c9b45c'}
def palm(k=1,lean=.30,n=9,hat=0):
    def f():
        b=Bag();P=smooth([(0,-.02,0),(lean*.45,.26,0),(lean*.85,.55,.01),(lean,.86*k,.02)],10);rod(b,'Wood',P,list(np.linspace(.050,.028,10)),.0080);[rod(b,'Trim',[V(*q)-V(0,.004,0),V(*q)+V(0,.004,0)],.050-.0021*i,.0070,None,.14) for i,q in enumerate(P[1:-1])];o=V(*P[-1])
        for i in range(n):a=i*2*np.pi/n;d=V(C(a),0,S(a));blade(b,('Leaf','Leaf2')[i%2],[o,o+d*.11+V(0,.080,0),o+d*.24+V(0,.055,0),o+d*.34-V(0,.04,0),o+d*.38-V(0,.15,0)],.062,(0,1,0),.35)
        [b.ball(o+V(C(a)*.045,-.028,S(a)*.045),(.034,)*3,'Coco',m=9) for a in(.5,2.6,4.7)];return b
    return f
def cave():   # half size: a rock shaped like a skull
    b=Bag();f=lambda p:np.maximum(np.maximum(sm(.10,ell(p,(0,.44,-.06),(.50,.42,.44)),boxy(p,(0,.12,.12),(.29,.22,.26),3.2))+.012*S(p[...,0]*17+1)*S(p[...,1]*15)*S(p[...,2]*16),-sm(.03,ell(p,(-.185,.44,.37),(.115,.125,.20)),ell(p,(.185,.44,.37),(.115,.125,.20)))),np.maximum(-ell(p,(0,.265,.40),(.050,.070,.10)),-.03-p[...,1]));b.add(f,(-.56,-.04,-.54),(.56,.92,.46),'Rock',.0180,None,.42);[b.ball((s*.185,.44,.235),(.085,.095,.02),'Dark',m=14) for s in(-1,1)];b.ball((0,.265,.31),(.035,.05,.02),'Dark',m=10);[b.add(lambda p:boxy(p,(q*.096,.055,.375),(.040,.075,.035),4),(q*.096-.06,-.04,.32),(q*.096+.06,.15,.43),'Bone',.0100,None,.34) for q in(-2,-1,0,1,2)]
    for s in(-1,1):fire(b,'Fire',(s*.185,.385,.285),(s*.185,.50,.29),.034,g=.0080);fire(b,'Core',(s*.185,.385,.300),(s*.185,.455,.305),.019,g=.0070)
    b.add(lambda p:np.maximum(f(p)-.014,(.70+.05*S(p[...,0]*11)+.05*S(p[...,2]*12)-p[...,1])*.7),(-.50,.56,-.52),(.50,.94,.42),'Moss',.0170,None,.34);rock(b,(-.52,.05,.25),.14,'Rock2',4);rock(b,(.55,.04,.20),.12,'Rock2',7);[blade(b,'Leaf',[(-.50+C(a)*.03,0,.42+S(a)*.03),(-.50+C(a)*.07,.10,.42+S(a)*.07),(-.50+C(a)*.15,.10,.42+S(a)*.15)],.022,(C(a),0,S(a))) for a in np.arange(6)*1.047];return b
def loot():b=Bag();b.ball((0,.0,0),(.20,.045,.15),'Sand',m=20);q=Bag();chest(q,(0,0,0),1.25);join(b,q,(0,.015,0));[b.ball((.17*C(a),.022,.02+.13*S(a)),(.018,.006,.018),'Gold',m=8) for a in(.3,.9,1.5,2.2,2.9)];return b
def cargo():from build import crate2,cyl;b=Bag();kegs(b,(-.06,0,-.02),2);crate2(b,(.15,0,.06),.062,('Orange','Leaf2'));cyl(b,'Rope',(-.10,.0,.12),(-.10,.03,.12),.045,12);return b
def anch():b=Bag();q=Bag();anchor(q,(0,-.06,0),.62,'Iron',.25);join(b,q);b.ball((0,0,0),(.14,.03,.09),'Sand',m=16);grass(b,(.10,0,.04),.7,'Dry');return b
def shells():
    b=Bag();st=lambda p:(lambda a,r:np.maximum((r-.050-.045*np.maximum(0,np.cos(a*2.5))**1.5*np.sign(1))*.6,abs(p[...,1]-.012)-.016+r*.10))(((np.arctan2(p[...,2],p[...,0])+np.pi/5)%(2*np.pi/5)-np.pi/5)/1.0,np.hypot(p[...,0],p[...,2]));b.add(st,(-.12,-.01,-.12),(.12,.045,.12),'Orange',.0062,None,.3)
    o=V(.17,.0,.07);[b.ball(o+V(C(a)*.032,.020,S(a)*.032),(.030,.024,.030) if 0 else (.026,.022,.026),('Shell','Pink')[i%2],m=8) for i,a in enumerate(np.linspace(0,np.pi,6))];turn(b,'Shell',(-.15,0,.10),[(0,.050),(.02,.046),(.05,.030),(.09,.004)],.0062,.005,.3,5);grass(b,(.03,0,-.14),.8,'Dry');return b
def bushf():b=Bag();L=[(0,.09,0,.115),(.11,.06,.04,.080),(-.10,.06,.05,.085)];leafy(b,'Leaf',L);dots(b,L,('Pink','Orange','White'),11,.026,5,.1);return b
def stone():b=Bag();rock(b,(0,.07,0),.18,'Rock',8,'Moss');rock(b,(.18,.03,.07),.10,'Rock2',3);grass(b,(-.17,0,.09),.8,'Dry');return b
R0=(.8,1.2)
PLANTS=[('cave',cave,2,[(-2.95,-2.95,1.2)],.62,1,1,(-.58,-.45,.78)),('palm',palm(),1,8,.11,.95,1.35,(.02,-.45,.95)),('palm2',palm(.8,-.22,8),1,6,.11,.95,1.3,(.78,-.40,.95)),('loot',loot,1,3,.17,.8,1.0,(-.42,.40,.80)),('cargo',cargo,1,5,.16,.8,1.0,(.46,.32,.85)),('anch',anch,1,2,.14,.9,1.1,(-.95,.22,.85)),('shells',shells,1,9,.05,*R0,(.05,.55,.80) if 0 else (-.02,.62,.8)),('bush',bushf,1,8,.12,*R0,(.92,.10,.80)),('stone',stone,1,6,.18,*R0,(.95,.50,.70))]
if __name__=='__main__':publish_plants(PLANTS,'pirate',N)
