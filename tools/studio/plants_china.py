"""Plants of the Chinese temple realm"""
from plants import *
from build_china import N as N0,eaves
N={**N0,'Rock':'#a8a49a','Moss':'#8fae5a','Twig':'#5b3b2c','Pine':'#4f8a5a','Pine2':'#69a56a'}
def cherry():
    b=Bag();rod(b,'Twig',smooth([(0,-.02,0),(.06,.16,.0),(-.04,.36,.03),(.05,.55,0)],9),list(np.linspace(.070,.034,9)),.0080);[rod(b,'Twig',[V(.0,.34,.02),V(*q)],[.030,.018],.0068) for q in((-.20,.50,.0),(.21,.53,.05),(.02,.50,-.16))];leafy(b,'Pink',[(.03,.70,0,.185),(-.22,.60,.0,.145),(.24,.63,.06,.155),(.02,.60,-.20,.13),(.02,.60,.18,.13)],.035,.0125);leafy(b,'Pink2',[(.06,.80,.03,.120),(-.20,.68,.03,.095),(.25,.72,.08,.095)],.03,.0120);[blade(b,'Pink2',[(x,.008,z),(x+.02,.012,z+.01),(x+.04,.008,z+.015)],.014) for x,z in((.2,.2),(-.18,.24),(.28,-.1),(-.27,-.05),(.05,.31))];return b
def bamboo():
    b=Bag();q=np.random.RandomState(6)
    for i in range(6):
        a=i*2.4;o=V(C(a),0,S(a))*.050*np.sqrt(i+.3);h=.72+.35*q.rand();t=V(C(a),0,S(a))*.10*q.rand();rod(b,('Bamboo','Bamboo2')[i%2],[o,o+t+V(0,h,0)],[.019,.013],.0066,None,.16);[rod(b,'Leaf',[o+t*k+V(0,h*k-.005,0),o+t*k+V(0,h*k+.005,0)],.021-.005*k,.0068,None,.12) for k in(.25,.5,.75)]
        for j in range(7):k=.45+.09*j;e=V(C(j*2.1+i),0,S(j*2.1+i));p=o+t*k+V(0,h*k,0);blade(b,('Leaf','Bamboo')[j%2],[p,p+e*.07+V(0,.035,0),p+e*.15-V(0,.005,0)],.021)
    return b
def pine():
    b=Bag();rod(b,'Twig',smooth([(0,-.02,0),(-.07,.12,.02),(.05,.27,.0),(.0,.42,.02)],9),list(np.linspace(.055,.026,9)),.0076);[rod(b,'Twig',[V(.02,.24,0),V(*q)],[.022,.013],.0066) for q in((.18,.30,.02),(-.16,.36,.0))];[leafy(b,s,[(x,y,z,r) for x,z,r in((c[0],c[2],k),(c[0]+k*.8,c[2]+.02,k*.72),(c[0]-k*.8,c[2]-.02,k*.72)) for y in(c[1],)],.02,.0115,.22) for c,k,s in(((.21,.33,.02),.070,'Pine'),((-.18,.39,0),.075,'Pine2'),((.01,.49,.02),.090,'Pine'))];return b
def lampst():b=Bag();turn(b,'Stone',(0,0,0),[(0,.085),(.03,.075),(.045,.034),(.20,.030),(.215,.070),(.24,.075)],.0074);block(b,(0,.285,0),(.052,.046,.052),'Glow',7);[rod(b,'Stone2',[V(a*.052,.235,c*.052),V(a*.052,.335,c*.052)],.011,.0060) for a in(-1,1) for c in(-1,1)];b.add(lambda p:np.maximum(np.maximum(abs(p[...,0]),abs(p[...,2]))-.105*np.clip(1-(p[...,1]-.335)/.075,.02,1),abs(p[...,1]-.372)-.040),(-.12,.32,-.12),(.12,.42,.12),'Stone',.0080,None,.28);b.ball((0,.425,0),(.020,.026,.020),'Stone2',m=10);return b
def rocks():b=Bag();rock(b,(0,.09,0),.17,'Rock',4,'Moss');rock(b,(.02,.21,-.01),.10,'Rock',9);rock(b,(.18,.03,.08),.10,'Rock',2,'Moss');grass(b,(-.17,0,.10),.9);return b
def peony():
    b=Bag();leafy(b,'Pine2',[(0,.07,0,.095),(.10,.05,.03,.070),(-.09,.05,.04,.07)],.03,.0120)
    for x,y,z,s in((0,.17,.03,1),(.12,.12,.06,.8),(-.10,.12,.07,.85)):
        for k,(r,h,sl) in enumerate(((.060,.0,'Pink'),(.042,.018,'Pink2'))):[b.ball((x+C(a+k)*r*s*.62,y+h,z+S(a+k)*r*s*.62),(.030*s,.022*s,.030*s),sl,m=7) for a in np.arange(5)*1.257]
        b.ball((x,y+.034*s,z),(.016*s,)*3,'Gold',m=7)
    return b
R0=(.8,1.2)
PLANTS=[('cherry',cherry,1,10,.13,.95,1.4,(-.45,-.40,.82)),('bamboo',bamboo,1,11,.13,.85,1.2,(.17,-.42,.72)),('pine',pine,1,7,.11,.9,1.3,(.70,-.25,.85)),('lampst',lampst,1,5,.10,.8,1.0,(-.05,.30,.72)),('rocks',rocks,1,6,.18,*R0,(-.85,.18,.72)),('peony',peony,1,11,.08,*R0,(.42,.40,.80))]
if __name__=='__main__':publish_plants(PLANTS,'china',N)
