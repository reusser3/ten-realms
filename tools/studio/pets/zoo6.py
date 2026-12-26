"""The eggs that the ten picked pets hatch from. Same color names as the pets, so an egg can have the pet's colors."""
from zoo5 import *
def egg(p,top,bot=None):
    p.scale=.80;p.bone('body','root',(0,.05,0));p.e((0,.33,0),(.255,.285,.255),bot or top);p.c((0,.36,0),(0,.50,0),.235,.150,top)
def nest(p,n=26,r=.30,col=('Nest','Nest2'),big=1.):
    R=np.random.RandomState(4)
    for i in range(n):
        a=i/n*2*np.pi*3;y=.035+.085*(i/n);q=r*(.92+.12*(i/n));l=.17;t=a+np.pi/2+R.uniform(-.3,.3);c=A(S_(a)*q,y,C(a)*q);d=A(S_(t),R.uniform(-.12,.16),C(t))*l;p.c(tuple(c-d),tuple(c+d),.026*big,.018*big,col[i%2],'root','nest',.006,False)
up=lambda v:np.arctan2(v[:,0],v[:,2])
def e_snail(p):egg(p,'Shell');p.paintf(lambda v:S_(up(v)*2+v[:,1]*17)*.03,'Shell2');nest(p);shroom(p,(.05,.62,0),(.2,1,.1),.065,'Cap','Stem','body',False);shroom(p,(.29,.10,.16),(.4,1,.2),.06,'Cap','Stem','root',False)
def e_griffin(p):egg(p,'White','Main');p.paintf(lambda v:v[:,1]-.36-.035*np.sign(S_(up(v)*7))*abs(S_(up(v)*7)),'Main');[p.stud((0,.34,0),(S_(a),y,C(a)),(.030,.036,.007),'Feather','body',m=False) for a,y in((0,.95),(1.1,1.2),(2.2,.8),(3.3,1.1),(4.4,.9),(5.4,1.3),(.5,-.1),(1.7,.05),(2.9,-.15),(4.0,.05),(5.1,-.1))];nest(p)
def e_dragon(p):
    egg(p,'Main')
    for j in range(8):
        y=.10+j*.066;n=11 if j<6 else 7
        for i in range(n):a=(i+.5*(j%2))/n*2*np.pi;p.stud((0,y,0),(S_(a),.12,C(a)),(.070,.052,.018),'Main' if (i+j)%4 else 'Gold','body',.35,m=False)
    p.paintf(lambda v:v[:,1]-.15,'Belly');nest(p)
def e_toucan(p):
    egg(p,'Main')
    for y,c_ in((.24,'Beak'),(.33,'Beak2'),(.42,'Tip'),(.51,'Ring')):p.paintf(lambda v,y=y:abs(v[:,1]-y-.012*S_(up(v)*6))-.026,c_)
    nest(p,30)
def e_scorpion(p):egg(p,'Main');p.paintf(lambda v:S_((v[:,1]-.02)*34)*.02,'Plate');[p.paint((S_(a)*.25,.36,C(a)*.25),(.055,.07,.055),'Gold',m=False) for a in np.arange(5)*2*np.pi/5];nest(p,22,.31,big=1.35)
def e_mammoth(p):
    egg(p,'Main')
    for j in range(6):
        for i in range(13):a=(i+.5*(j%2))/13*2*np.pi;y=.60-j*.085;r=.245*np.sqrt(max(.1,1-((y-.34)/.34)**2));o=A(S_(a)*r,y,C(a)*r);p.c(tuple(o),tuple(o+A(S_(a)*.045,-.105,C(a)*.045)),.046,.010,'Fur','body','fur',.012,False)
    for i in range(8):a=i/8*2*np.pi;p.c((S_(a)*.05,.665,C(a)*.05),(S_(a)*.15,.585,C(a)*.15),.055,.012,'Fur','body','fur',.012,False)
    tuft(p,(0,.68,0),(.2,1,0),.10,.045,'Fur','body','fur');nest(p,24,big=1.2)
def e_parrot(p):
    egg(p,'Main');z=lambda v,k:.045*(2/np.pi)*np.arcsin(S_(up(v)*k))
    p.paintf(lambda v:abs(v[:,1]-.44-z(v,7))-.028,'Gold');p.paintf(lambda v:abs(v[:,1]-.32-z(v,7))-.028,'Blue');p.paintf(lambda v:abs(v[:,1]-.20-z(v,7))-.028,'Gold');nest(p,28)
def e_rhino(p):
    egg(p,'Plate');K=[A(S_(a)*.25*s,y,C(a)*.25*s) for a,y,s in((0,.36,1),(1.0,.27,1),(1.1,.47,.9),(2.0,.38,1),(3.0,.28,1),(3.2,.48,.9),(4.1,.36,1),(5.1,.26,1),(5.2,.46,.9),(.1,.15,.8),(2.1,.15,.8),(4.2,.15,.8),(0,.62,.2))]
    def f(v):d=np.sort(np.stack([np.linalg.norm(v-k,axis=1) for k in K],1),1);return (d[:,1]-d[:,0])*.5-.013
    p.paintf(f,'Lava');p.paintf(lambda v:f(v)+.0085,'Fire',only=['Lava']);nest(p,18,.32,big=1.6)
def e_manta(p):
    egg(p,'Main');p.paintf(lambda v:v[:,1]-.20-.02*S_(up(v)*5),'Belly')
    for a,y,r in((.25,.38,.085),(2.3,.42,.080),(4.4,.36,.085)):
        c=A(S_(a)*.25,y,C(a)*.25);p.paintf(lambda v,c=c,r=r:abs(np.linalg.norm(v-c,axis=1)-r)-.014,'Swirl',only=['Main']);p.paintf(lambda v,c=c:np.linalg.norm(v-c,axis=1)-.030,'Swirl',only=['Main'])
    for i in range(11):a=i/11*2*np.pi;p.e((S_(a)*.29,.075+.02*(i%2),C(a)*.29),(.105,.080,.105),'Nest','root','nest',.03,None,False)
def e_seahorse(p):
    egg(p,'Main');p.paintf(lambda v:C(up(v)*9)*.03-.022,'Line');[p.stud((0,.36,0),(S_(a),y,C(a)),(.036,.036,.008),'Belly','body',m=False) for a,y in((.3,.5),(1.5,.1),(2.6,.6),(3.8,.1),(5.0,.5),(0,-.35),(2.1,-.4),(4.4,-.4))]
    nest(p,20,.31,('Nest','Fin'),1.3)
    for a in(.9,2.6,4.6):o=A(S_(a)*.33,.08,C(a)*.33);p.c(tuple(o),tuple(o+A(0,.15,0)),.030,.026,'Fin','root','nest',.01,False);p.c(tuple(o+A(0,.08,0)),tuple(o+A(.06,.16,.02)),.022,.02,'Fin','root','nest',.01,False)
EGGS={k[2:]:v for k,v in list(globals().items()) if k.startswith('e_')}
NEST=dict(snail='#7a5236 #a8784a',griffin='#a88a5a #d0b480',dragon='#8a6a3a #b8b060',toucan='#5a7a34 #8a6a3a',scorpion='#d9a860 #ecc88a',mammoth='#d9e6f0 #a8907a',parrot='#c9a868 #8a6a44',rhino='#3a3036 #6a5a5e',manta='#ffffff #dcecfa',seahorse='#e8d5a0 #f0b0a0')
