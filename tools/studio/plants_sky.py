"""Plants of the Sky islands realm"""
from plants import *
from build_sky import N as N0,isle,puff,puffs,turn,lathe,hoop,plat
N={**N0,'Rock2':'#cfc6b6','Moss':'#8fcf7a','LeafP':'#f8b8d0','LeafP2':'#fdd8e4','LeafY':'#ffd75a','LeafY2':'#ffe89a','Leaf2':'#b4e08a','Twig':'#9a7a5a','Crys':'#8fd8ff'}
def tree(s1,s2,seed=0):
    def f():
        b=Bag();rod(b,'Twig',smooth([(0,-.02,0),(-.04,.16,0),(.04,.34,.02),(-.02,.52,0)],9),list(np.linspace(.054,.026,9)),.0076);[rod(b,'Twig',[V(.02,.32,.01),V(*q)],[.022,.012],.0064) for q in((.17,.46,.02),(-.16,.44,-.02))];L=[(0,.64,0,.155),(.18,.54,.02,.115),(-.18,.53,-.02,.12),(.0,.52,.15,.105),(.0,.53,-.14,.105)];leafy(b,s1,L,.03,.0130);leafy(b,s2,[(x*.95,y+.075,z*.95,r*.68) for x,y,z,r in L[:3]],.03,.0130);return b
    return f
def cbush():b=Bag();[cyl(b,'Twig',(0,-.02,0),(x,.13,z),.010,6) for x,z in((.05,.0),(-.05,.02))];puff(b,(0,.19,0),1.25,'Cloud',1);puff(b,(.02,.27,0),.70,'LeafP2',2);return b
def frock():   # a floating rock
    b=Bag();isle(b,(0,.42,0),.155);[blade(b,'Leaf2',[(.05*C(a)+.04,.43,.05*S(a)),(.08*C(a)+.04,.50,.08*S(a)),(.12*C(a)+.04,.53,.12*S(a))],.016,(C(a),0,S(a))) for a in np.arange(5)*1.257];cyl(b,'Twig',(-.05,.42,0),(-.05,.50,0),.010,6);leafy(b,'LeafY',[(-.05,.55,0,.062),(-.02,.53,.02,.045)],.02,.0100);puff(b,(0,.13,0),.85,'Cloud',3);return b
def dandy():   # seeds that fly in the wind
    b=Bag();grass(b,(0,0,0),.8,'Leaf2',6)
    for x,z,h in((0,0,.27),(.08,.04,.20),(-.07,.05,.17)):
        cyl(b,'Moss',(x*.4,0,z*.4),(x,h,z),.006,5);b.ball((x,h,z),(.016,)*3,'Wood',m=6)
        for i in range(12):t=np.arccos(1-2*(i+.5)/12);a=i*2.4;d=V(S(t)*C(a),C(t),S(t)*S(a));cyl(b,'White',(x,h,z),V(x,h,z)+d*.038,.0025,4);b.ball(V(x,h,z)+d*.044,(.011,)*3,'White',m=5)
    return b
def crys():b=Bag();[gem(b,'Crys',(C(a)*.04*k,-.02,S(a)*.04*k),(C(a)*.13*k,h,S(a)*.13*k),.030) for a,k,h in((0,.3,.31),(1.0,1,.20),(2.3,1.1,.24),(3.6,1,.16),(4.8,1.1,.21))];return b
def kite():   # a kite that got stuck
    from build_viking import panel3
    b=Bag();rod(b,'Twig',smooth([(0,-.02,0),(.03,.25,0),(-.02,.52,0)],7),list(np.linspace(.030,.014,7)),.0066);rod(b,'Twig',[V(.01,.36,0),V(.12,.47,.02)],[.014,.007],.0058);c=V(-.01,.60,.03);T=[c+V(0,.15,0),c+V(.10,.03,0),c-V(0,.13,0),c+V(-.10,.03,0)];m=c+V(0,.03,.02)
    for i in range(4):
        P=[m,T[i],T[(i+1)%4]];n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);b.put(np.array(P*2),np.array([n]*3+[-n]*3),np.array([[0,1,2],[3,5,4]]),('Red','Cloth2')[i%2])
    Q=smooth([T[2],T[2]+V(.05,-.06,.02),T[2]+V(-.02,-.13,.04),T[2]+V(.05,-.20,.05)],8);rod(b,'Rope',Q,.0045,.0052);[b.ball(Q[i]+V(s*.016,0,0),(.017,.009,.006),('Yellow','Cloth')[i%2],m=7) for i in(2,4,6) for s in(-1,1)];return b
def fount():   # a cloud fountain, half size
    b=Bag();lathe(b,('Stone',),(0,0,0),[(-.02,.42),(.055,.41),(.075,.435),(.10,.435),(.10,.385),(.06,.385)],30);hoop(b,'Gold',(0,.086,0),.440,.016,.02);plat(b,'Water',(0,.0,0),.388,.075);turn(b,'Wall',(0,.07,0),[(0,.075),(.24,.055),(.27,.18),(.30,.19)],.0110);b.ball((0,.365,0),(.165,.012,.165),'Water',m=22);turn(b,'Wall',(0,.36,0),[(0,.035),(.13,.030)],.0095);puff(b,(0,.55,0),1.05,'Cloud',2);b.ball((0,.68,0),(.045,)*3,'Glow',m=14)
    [rod(b,'Water',smooth([V(C(a)*.17,.375,S(a)*.17),V(C(a)*.25,.32,S(a)*.25),V(C(a)*.29,.10,S(a)*.29)],6),.018,.0095) for a in np.arange(6)*1.047];cloud_=[puff(b,(C(a)*.46,.04,S(a)*.46),1.0,'Cloud',i) for i,a in enumerate(np.arange(5)*1.257+.5)];return b
def stone():b=Bag();rock(b,(0,.07,0),.17,'Rock2',8,'Moss');rock(b,(.17,.03,.07),.09,'Rock2',3);puff(b,(-.13,.035,.08),.8,'Cloud',2);return b
R0=(.8,1.2)
PLANTS=[('fount',fount,2,[(-2.9,-2.9,1.1)],.48,1,1,(.02,-.55,.72)),('pinkt',tree('LeafP','LeafP2'),1,8,.12,.95,1.4,(-.72,-.40,.90)),('goldt',tree('LeafY','LeafY2'),1,8,.12,.95,1.4,(.68,-.40,.90)),('cbush',cbush,1,8,.13,*R0,(-.95,.25,.80)),('frock',frock,1,6,.16,.9,1.3,(.98,.05,.80)),('dandy',dandy,1,9,.05,*R0,(-.45,.40,.95)),('crys',crys,1,5,.12,*R0,(.40,.38,.90)),('kite',kite,1,3,.06,.95,1.15,(-.28,-.05,.85)),('stone',stone,1,6,.18,*R0,(.80,.50,.75))]
if __name__=='__main__':publish_plants(PLANTS,'sky',N)
