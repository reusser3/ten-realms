"""The giant toucan of the jungle, heroic"""
from birds import *
COL=dict(Main='#23252f',Main2='#3a4260',Bib='#fff0bc',Bib2='#ffd873',Red='#e0402c',Beak='#ff9a1f',Beak2='#6fc24a',Beak3='#ffd23a',Tip='#d8322b',Black='#26242c',Ring='#3fb0e0',Wing='#2f74bc',Wing2='#58b4ec',Leg='#5a86b4',Leg2='#3f6690',Claw='#1f1c22',Gold='#ffcf3a',Mouth='#8f2e36',Tongue='#e87a5a',Lid='#2f8fc0')
def toucan():
    p=Plume(0);B=p.bone;hc=A(0,1.36,.27);h=1.02;X=.135
    body(p,hc,h)
    p.paint((0,1.19,.36),(.150,.235,.200),'Bib',m=False,only=['Main'],on=('neck','head','chest'))
    # the beak: huge, curved, with bands of color, a ridge and teeth along the edge like a real toucan
    n=A(0,hc[1]+.005,hc[2]+.125);Pk=[n+A(0,.0,-.02),n+A(0,.052,.14),n+A(0,.056,.30),n+A(0,.004,.45),n+A(0,-.095,.535)];p.gh['hard']=.0115
    p.t([tuple(q) for q in Pk],[.100,.104,.086,.058,.012],'Beak','head','hard',.02,m=False,n=5);p.e(tuple(n+A(0,.0,.005)),(.112,.110,.030),'Black','head','hard',.006)
    zz=lambda v:v[:,2]+.45*(v[:,1]-n[1]);p.paintf(lambda v:np.maximum(n[2]+.375-zz(v),0*v[:,0]-1),'Tip',g='hard',only=['Beak']);p.paintf(lambda v:np.maximum(abs(v[:,1]-(n[1]+.070-.55*np.maximum(0,v[:,2]-n[2]-.22)))-.028,zz(v)-n[2]-.335),'Beak3',g='hard',only=['Beak']);p.paintf(lambda v:np.maximum(v[:,1]-(n[1]-.015-.30*np.maximum(0,v[:,2]-n[2]-.20)),zz(v)-n[2]-.335),'Beak2',g='hard',only=['Beak']);p.paintf(lambda v:abs(zz(v)-(n[2]+.352))-.017,'Black',g='hard',only=['Beak','Tip','Beak2','Beak3'])
    B('jaw','head',tuple(n+A(0,-.060,.0)));p.t([tuple(n+A(0,-.078,0)),tuple(n+A(0,-.068,.14)),tuple(n+A(0,-.070,.28)),tuple(n+A(0,-.110,.400))],[.066,.058,.044,.014],'Beak2','jaw','jaw',.01,m=False,n=4);p.gh['jaw']=.0115;p.paintf(lambda v:n[2]+.27-v[:,2],'Tip',g='jaw');p.e(tuple(n+A(0,-.034,.13)),(.044,.014,.150),'Mouth','jaw','jaw',.004);p.e(tuple(n+A(0,-.022,.14)),(.018,.009,.125),'Tongue','jaw','jaw',.003)
    for i in range(6):z=.09+.052*i;x=np.interp(z,[0,.14,.30,.45],[.092,.092,.074,.048]);p.spike([n+A(x*.95,-.018-.10*max(0,z-.2),z),n+A(x*.95,-.050-.10*max(0,z-.2),z-.008)],[.013,.001],'Black','head',n=4)
    p.stud(tuple(n+A(0,.05,.03)),(.8,.8,.2),(.013,.008,.004),'Black','head',.2,g='hard')
    # bright skin around the eye, a fierce brow
    ed=(.84,.20,.50);p.stud(tuple(hc),ed,(.064,.062,.012),'Ring','head',.3);p.stud(tuple(hc),ed,(.050,.049,.016),'Wing2','head',.2);p.eyelid(hc,ed,.036,.040,brow='Gold',h=1.2,fierce=1.5)
    # crest
    for i,(a,y,z,l) in enumerate(((0,1,.42,.13),(0,1,.10,.19),(.28,1,.0,.17),(0,1,-.25,.23),(.34,.9,-.35,.21),(0,.75,-.75,.24),(.42,.6,-.70,.20),(0,.35,-1,.20),(.5,.2,-.9,.17))):p.coat(tuple(hc),(a,y,z),l*1.1,.040,('Main','Red','Main2')[i%3],'head',flow=(a*.4,.42,-1),lift=.42,tip=('Red','Beak','Wing2')[i%3],bend=.22,mirror=a>0,point=.0,base=.85)
    # cream throat, a red band, then black with a blue shine
    def paint(r,i,a,t):
        front=a<1.15-.55*max(0,t-.35);col=('Bib2' if (r+i)%4==0 else 'Bib') if front and t<.46 else 'Red' if a<1.25 and .46<=t<.62 else ('Main2' if (r*2+i)%3==0 else 'Main');return col,'Main2' if col=='Main' else 'Bib2' if col=='Bib' and t>.36 else None
    feathers(p,hc,h,paint);legs(p,X,('Main2','Main','Red'),('Wing','Main2','Beak'))
    # tail: long feathers in a fan
    for i,(a,l) in enumerate(((0,.62),(.13,.59),(.27,.54),(.42,.47),(.58,.40))):
        o=A(.012+.020*i,.70-.006*i,-.33);d=U(A(np.sin(a),-.40,-np.cos(a)));p.leaf(o,d,(0,1,0),l*.5,.052,('Main','Wing','Main','Wing','Red')[i],'tail',bend=.0,mirror=i>0,th=.10,base=.75);p.leaf(o+d*l*.22,d,(0,1,0),l*.80,.058,('Main2','Wing','Main2','Wing','Red')[i],'tip',tip=('Red','Wing2','Red','Wing2','Beak')[i],bend=.04,mirror=i>0,th=.10,base=.8)
    for i in range(5):a=(i-2)*.32;p.leaf((np.sin(a)*.06,.775,-.31),U(A(np.sin(a),-.20,-1)),(0,1,0),.19,.046,'Red' if i%2 else 'Beak','tail',mirror=False,seg=3)
    p.bigwing((.175,1.00,.03),1.10,1.06,'Wing',('Main2','Main'),('Red','Beak'),('Main','Main2'),('Wing2','Wing'),'Main',tip='Main')
    p.seat=(-.09,0);return p
FEET=dict(b=.175);MOUTH=(0,1.37,.94)
if __name__=='__main__':pet.LIGHT=.30;save(sys.argv[1],pack(toucan(),COL,sys.argv[1],'toucan',kind='toucan',feet=FEET,mouth=MOUTH))
