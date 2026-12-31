"""The giant parrot of the pirate cove, heroic: a battle macaw"""
from birds import *
COL=dict(Main='#d92f22',Main2='#a81f1c',Gold='#ffc52e',Gold2='#ff9a24',Blue='#1f63c4',Blue2='#49a4ee',White='#fff6e6',White2='#e6d5bd',Beak='#f3e6cb',Beak2='#2c262e',Black='#211c24',Leg='#6e626c',Leg2='#4b424c',Claw='#1b171d',Mouth='#7e2a34',Tongue='#4a3a44',Lid='#e8d6ba',Ring='#ffd23a',Green='#3aa655')
def parrot():
    p=Plume(0);hc=A(0,1.38,.27);h=1.06;X=.135;B=p.bone;body(p,hc,h)
    # white face with thin feather lines
    p.paint((.10,hc[1]-.005,hc[2]+.095),(.085,.095,.115),'White',only=['Main'],on=('head',))
    for k in range(3):p.ribbon(p.trace(tuple(hc),[(.55,-.18-.16*k,.80-.02*k),(.80,-.22-.17*k,.55),(1,-.16-.17*k,.22)],5),.0055,'Main2','head')
    # hooked beak, its lower half on a bone
    n=A(0,hc[1]+.02,hc[2]+.125);p.gh['hard']=.0115;p.t([tuple(n+A(0,.0,-.02)),tuple(n+A(0,.048,.09)),tuple(n+A(0,.018,.205)),tuple(n+A(0,-.090,.255)),tuple(n+A(0,-.205,.222))],[.100,.098,.076,.044,.006],'Beak','head','hard',.02,m=False,n=5);p.e(tuple(n+A(0,.005,.0)),(.108,.108,.030),'White2','head','hard',.006);p.paintf(lambda v:v[:,1]-(n[1]-.105),'Beak2',g='hard',only=['Beak'])
    p.stud(tuple(n+A(0,.05,.02)),(.8,.8,.25),(.014,.009,.004),'Black','head',.2,g='hard')
    B('jaw','head',tuple(n+A(0,-.060,-.01)));p.t([tuple(n+A(0,-.085,-.01)),tuple(n+A(0,-.125,.075)),tuple(n+A(0,-.120,.150))],[.070,.062,.024],'Beak2','jaw','jaw',.01,m=False,n=4);p.gh['jaw']=.0115;p.e(tuple(n+A(0,-.072,.060)),(.046,.016,.070),'Mouth','jaw','jaw',.004);p.e(tuple(n+A(0,-.056,.060)),(.022,.014,.050),'Tongue','jaw','jaw',.003)
    ed=(.82,.20,.54);p.eyelid(hc,ed,.037,.041,brow='Black',h=1.3,fierce=1.7)
    # tall crest
    for i,(a,y,z,l) in enumerate(((0,1,.45,.17),(0,1,.18,.26),(.25,1,.05,.23),(0,1,-.12,.33),(.30,.95,-.25,.29),(0,.85,-.55,.33),(.38,.7,-.60,.28),(0,.45,-1,.27),(.5,.3,-.9,.22),(.7,.1,-.7,.18))):p.coat(tuple(hc),(a,y,z),l*1.08,.045,('Gold','Main','Gold','Main2')[i%4],'head',flow=(a*.4,.62,-1),lift=.55,tip=('Gold2','Gold','Blue2')[i%3],bend=.30,mirror=a>0,base=.85)
    # red all over, a golden chest, green where the wings begin
    def paint(r,i,a,t):
        front=a<1.05-.75*max(0,t-.45)
        if front and .20<t<.80:return ('Gold2' if (r+i)%3==0 else 'Gold'),('Gold2' if t>.6 else None)
        return ('Main2' if (r*2+i)%3==0 else 'Main'),None
    feathers(p,hc,h,paint);legs(p,X,('Main','Gold','Blue'),('Main2','Gold2','Blue2'))
    # a golden ring on the leg, and one in the skin of the neck
    for c,r,bn in((A(X*1.12,.150,-.050),.050,'b3'),):
        Q=[c+A(np.cos(a)*r,.0,np.sin(a)*r) for a in np.linspace(0,2*np.pi,13)];p.spike(Q,[.0125]*13,'Ring',bn,n=6,base=1.)
    # a very long tail
    for i,(a,l) in enumerate(((0,1.06),(.07,1.0),(.15,.90),(.25,.76),(.37,.60),(.52,.46))):
        o=A(.010+.016*i,.70-.006*i,-.33);d=U(A(np.sin(a),-.42,-np.cos(a)));c=('Main','Blue','Main','Blue','Gold','Green')[i];p.leaf(o,d,(0,1,0),l*.55,.046,c,'tail',mirror=i>0,th=.10,base=.75);p.leaf(o+d*l*.26,d,(0,1,0),l*.76,.050,c,'tip',tip=('Blue2','Blue2','Gold','Gold','Gold2','Blue')[i],bend=.05,mirror=i>0,th=.10,base=.8)
    for i in range(5):a=(i-2)*.32;p.leaf((np.sin(a)*.06,.775,-.31),U(A(np.sin(a),-.20,-1)),(0,1,0),.20,.046,'Blue' if i%2 else 'Gold','tail',mirror=False,seg=3)
    p.bigwing((.175,1.00,.03),1.14,1.10,'Blue',('Gold','Gold2'),('Main','Main2'),('Main','Main2'),('Blue2','Gold'),'Main',tip='Black');p.seat=(-.09,0);return p
FEET=dict(b=.175);MOUTH=(0,1.31,.62)
if __name__=='__main__':pet.LIGHT=.30;save(sys.argv[1],pack(parrot(),COL,sys.argv[1],'parrot',kind='parrot',feet=FEET,mouth=MOUTH))
