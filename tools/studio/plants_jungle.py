"""Plants of the Jungle realm"""
from plants import *
from build_jungle import N as N0,idol
N={**N0,'Rock':'#8f927a','Tree':'#3f8a3a','Tree2':'#57a544'}
def giant(h,seed=1):   # half size: a tall tree with vines
    def f():
        b=Bag();q=np.random.RandomState(seed);rod(b,'Bark',smooth([(0,-.02,0),(.04,h*.35,.02),(-.02,h*.7,0),(.0,h,0)],10),list(np.linspace(.105,.052,10)),.0100);[rod(b,'Bark',smooth([(C(a)*.06,.14,S(a)*.06),(C(a)*.13,.04,S(a)*.13),(C(a)*.22,-.01,S(a)*.22)],5),[.050,.042,.034,.024,.012],.0090) for a in np.arange(5)*1.257]
        L=[(0,h+.03,0,.21)]+[(C(i*1.257)*.25,h-.02+.05*(i%2),S(i*1.257)*.25,.155+.02*(i%3)) for i in range(5)];leafy(b,'Tree',L,.04,.0190,.22,36,.010);leafy(b,'Tree2',[(x*.9,y+.075,z*.9,r*.72) for x,y,z,r in L],.03,.0190,.22,36,.010)
        for i in range(4):a=i*1.6+.5;x,z=C(a)*.24,S(a)*.24;cyl(b,'Moss',(x,h-.06,z),(x*1.03,h-.30-.10*(i%2),z*1.03),.009,5);[blade(b,'Leaf',[(x,h-.12-.07*j,z),(x+.03*(-1)**j,h-.13-.07*j,z+.02),(x+.05*(-1)**j,h-.17-.07*j,z+.03)],.018,(0,0,1)) for j in range(3)]
        return b
    return f
def palm():
    b=Bag();P=smooth([(0,-.02,0),(.07,.25,.0),(.08,.50,.01),(.03,.76,.02)],9);rod(b,'Wood',P,list(np.linspace(.050,.030,9)),.0080);[rod(b,'Trim',[V(*q)-V(0,.004,0),V(*q)+V(0,.004,0)],.050-.0022*i,.0070,None,.14) for i,q in enumerate(P[1:-1])]
    for i in range(9):a=i*.698;d=V(C(a),0,S(a));o=V(*P[-1]);blade(b,('Leaf','Leaf2')[i%2],[o,o+d*.12+V(0,.085,0),o+d*.25+V(0,.06,0),o+d*.35-V(0,.03,0),o+d*.40-V(0,.13,0)],.068,(0,1,0),.35)
    [b.ball(V(*P[-1])+V(C(a)*.045,-.025,S(a)*.045),(.032,)*3,'Bark',m=9) for a in(.5,2.6,4.7)];return b
def broad():
    b=Bag()
    for i in range(9):a=i*2.4;d=V(C(a),0,S(a));h=.24-.018*i;L=.10+.018*i;P=[d*.01,d*L*.45+V(0,h*.75,0),d*L+V(0,h,0),d*L*1.75+V(0,h*.80,0),d*L*2.1+V(0,h*.50,0)];blade(b,('Leaf','Leaf2')[i%2],P,.062,d,.25,.8);
    return b
def flower():
    b=Bag();broad_=[blade(b,('Leaf','Vein')[i%2],[(0,0,0),(C(a)*.08,.05,S(a)*.08),(C(a)*.17,.035,S(a)*.17)],.036) for i,a in enumerate(np.arange(7)*.898)]
    for x,z,h,sl in((0,0,.24,'Red'),(.09,.05,.17,'Petal'),(-.08,.06,.15,'Pine')):cyl(b,'Moss',(x*.4,0,z*.4),(x,h,z),.009,6);[blade(b,sl,[(x,h,z),(x+C(a)*.045,h+.045,z+S(a)*.045),(x+C(a)*.095,h+.020,z+S(a)*.095)],.034) for a in np.arange(6)*1.047];b.ball((x,h+.022,z),(.020,.026,.020),'Core',m=9)
    return b
def ruin():b=Bag();idol(b,(0,.12,0),.95);b.L=[(v@np.array([[1,.0,0],[-.10,1,.0],[0,0,1]]),*q) for v,*q in b.L];rock(b,(.17,.02,.09),.09,'Rock',2,'Moss');grass(b,(-.16,0,.08),.9);return b
def stone():b=Bag();rock(b,(0,.06,0),.19,'Rock',8,'Moss');rock(b,(.18,.02,.08),.10,'Rock',3,'Moss');[blade(b,'Leaf2',[(-.16,0,.08),(-.16+C(a)*.05,.09,.08+S(a)*.05),(-.16+C(a)*.13,.08,.08+S(a)*.13)],.022,(C(a),0,S(a))) for a in np.arange(6)*1.047];return b
R0=(.8,1.25)
PLANTS=[('giant',giant(.95),2,[(-3.7,-1.2,.95),(-.9,-4.1,1.05),(3.9,-1.0,.85)],.24,1,1,(-.55,-.50,.70)),('giant2',giant(1.12,4),2,[(-2.7,-3.1,1.0),(1.3,-3.9,1.0)],.26,1,1,(.62,-.55,.68)),('palm',palm,1,10,.10,.95,1.35,(.02,-.20,.82)),('broad',broad,1,12,.05,*R0,(-.80,.22,.80)),('flower',flower,1,10,.05,*R0,(-.38,.42,.80)),('ruin',ruin,1,4,.14,.9,1.2,(.38,.38,.75)),('stone',stone,1,6,.18,*R0,(.85,.22,.75))]
if __name__=='__main__':publish_plants(PLANTS,'jungle',N)
