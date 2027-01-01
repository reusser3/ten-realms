"""The armored scorpion of the desert, heroic"""
from plume import *
COL=dict(Main='#1f4f8c',Dark='#143257',Plate='#2f74b8',Plate2='#4b97d6',Gold='#f0b530',Gold2='#c9861c',Leg='#1b4274',Leg2='#2d66a4',Sting='#e0402c',Glow='#c45bff',Eye2='#15121a',Iris='#ffb21f',Lid='#173c6b',Claw='#fff0c4',Mouth='#7a2a3a')
def scorpion():
    p=Plume(0);B=p.bone;Y=.46;B('body','root',(0,Y,-.05));B('head','body',(0,Y,.18))
    p.e((0,Y,.20),(.34,.165,.27),'Main','head',k=.06);p.e((0,Y-.02,-.10),(.33,.16,.24),'Main','body',k=.08);p.e((0,Y-.01,-.40),(.26,.135,.24),'Main','body',k=.08);p.paint((0,Y-.17,-.1),(.30,.10,.60),'Dark',m=False,only=['Main'])
    # overlapping plates with golden rims, and thorns along the sides
    for i in range(6):
        z=.02-.115*i;r=(1.0,1.0,.97,.90,.80,.68)[i]
        for j,t in enumerate((0,.62,1.12)):P0,n0=p.on((0,Y-.02,z),(np.sin(t)*1.5,np.cos(t),0));f=U(A(0,0,-1)-n0*(-n0[2]));p.leaf(P0+n0*(.018-.003*j)-f*.01,U(f+n0*.10),n0,.185,.125*r-.012*j,('Plate','Plate2')[i%2] if j<2 else 'Plate','body',tip='Gold',cut=.88,cup=2.4/r,th=.13,mirror=j>0,base=.86)
        P0,n0=p.on((0,Y-.02,z-.03),(1,.10,-.1));p.spike([P0-n0*.02,P0+n0*.05+A(0,.01,-.03),P0+n0*.085+A(0,.03,-.085)],[.034,.022,.001],'Gold','body',n=6)
    # shield over the head with a golden scarab mark
    for j,(t,w,l) in enumerate(((0,.15,.34),(.66,.13,.32),(1.12,.10,.28))):P0,n0=p.on((0,Y-.02,.33),(np.sin(t)*1.45,np.cos(t),.35));f=U(A(0,0,-1)-n0*(-n0[2]));p.leaf(P0+n0*(.020-.003*j),U(f+n0*.05),n0,l,w,'Plate2' if j!=1 else 'Plate','head',tip='Gold',cut=.90,cup=2.2,th=.13,mirror=j>0,base=.92)
    P0,n0=p.on((0,Y,.20),(0,1,.02));c=P0+n0*.040;p.orb(c,(.045,.018,.060),'Gold','head',mirror=False,n=10);p.orb(c+A(0,.004,.062),(.026,.015,.020),'Gold','head',mirror=False)
    for a,l in((.5,.10),(1.1,.13),(1.7,.10)):p.leaf(c+A(np.sin(a)*.035,-.004,np.cos(a)*.035),U(A(np.sin(a),-.22,np.cos(a))),(0,1,0),l,.014,'Gold','head',point=1,seg=3,th=.3)
    # face: two big stern eyes, four small ones, jaws
    hc=A(0,Y,.24);p.eyelid(hc,(.50,.36,.80),.046,.048,iris='Iris',brow='Gold',h=1.9,fierce=1.7)
    for x,y in((.20,.62),(.95,.40)):p.stud(tuple(hc),(x,y,.80 if x<.5 else .50),(.017,.017,.010),'Eye2','head',.4)
    B('m','head',(.055,Y-.035,.44),True);p.e((.062,Y-.045,.455),(.044,.046,.070),'Plate','m','jaws',.02);p.gh['jaws']=.012;p.spike([(.075,Y-.05,.50),(.068,Y-.065,.565),(.030,Y-.075,.590)],[.026,.018,.001],'Gold','m',n=6)
    # tail: six armored parts and a sting that glows
    T=[A(0,Y+.02,-.60),A(0,Y+.14,-.86),A(0,Y+.42,-1.05),A(0,Y+.78,-1.10),A(0,Y+1.12,-.98),A(0,Y+1.33,-.72),A(0,Y+1.36,-.42)];par='body'
    for i in range(6):
        nm=f's{i+1}';B(nm,par,tuple(T[i]));par=nm;a,b=T[i],T[i+1];d=U(b-a);r=.125-.010*i;m=(a+b)/2;p.t([tuple(a+d*.03),tuple(m),tuple(b-d*.03)],[r*.72,r,r*.74],'Main',nm,'tail',.03,m=False,n=3);up=U(np.cross(d,(1,0,0)));up=up if (up@A(0,.3,-1))>0 or i==0 and up[1]>0 else -up
        for j,t in enumerate((0,.85,1.7)):n0=up*np.cos(t)+A(np.sin(t),0,0);q=a+d*.02+n0*(r*.86);p.leaf(q,U(d+n0*.13),n0,np.linalg.norm(b-a)*.98,r*.62,('Plate','Plate2')[(i+j)%2],nm,tip='Gold',cut=.86,cup=1/r,th=.14,mirror=j>0,base=.85)
        for k in(.35,.75):q=a+(b-a)*k+up*r*.95;p.spike([q,q+up*.05+d*.01,q+up*.10+d*.045],[.030,.020,.001],'Gold',nm,n=6,mirror=False)
    p.gh['tail']=.0165;e=T[-1];B('s7','s6',tuple(e));p.e(tuple(e+A(0,-.02,.10)),(.115,.110,.135),'Gold','s7','tail',.03);C_=spline([e+A(0,.02,.19),e+A(0,.02,.30),e+A(0,-.08,.40),e+A(0,-.22,.41)],4);R_=np.interp(np.linspace(0,1,len(C_)),[0,.5,1],[.074,.048,.002]);p.spike(list(C_),list(R_),'Sting','s7',n=8,mirror=False,base=.85);p.orb(C_[-1]+A(0,-.004,0),(.020,.034,.020),'Glow','s7',mirror=False)
    for a in np.arange(6)*np.pi/3:d=A(np.cos(a),np.sin(a),0);c=e+A(0,-.02,.10);p.ribbon([(c+U(A(d[0]*np.sin(t),d[1]*np.sin(t),np.cos(t)))*A(.117,.112,.137),U(A(d[0]*np.sin(t),d[1]*np.sin(t),np.cos(t)))) for t in np.linspace(.75,2.3,7)],.010,'Glow','s7',mirror=False)
    # eight legs with a knee
    for i,(z,a) in enumerate(((.17,.52),(.02,.12),(-.13,-.28),(-.28,-.66))):
        d=A(np.cos(a),0,np.sin(a));o=A(.25,Y-.03,z);k_=o+d*.24+A(0,.19,0);f=A(o[0],.012,o[2])+d*.50;n=f'l{i+1}';B(n,'body',tuple(o),True);B(f'k{i+1}',n,tuple(k_),True);p.t([tuple(o),tuple(o+d*.12+A(0,.13,0)),tuple(k_)],[.056,.052,.044],'Leg',n,'legs',.015,m=True,n=3);p.t([tuple(k_),tuple(k_+(f-k_)*.5+d*.035),tuple(f)],[.044,.036,.010],'Leg2',f'k{i+1}','legs',.012,m=True,n=3)
        p.spike([k_+A(0,.02,0),k_+d*.03+A(0,.075,0),k_+d*.075+A(0,.115,0)],[.032,.020,.001],'Gold',f'k{i+1}',n=6);p.spike([f+(k_-f)*.16,f+(k_-f)*.10,f-A(0,.004,0)],[.022,.018,.002],'Gold',f'k{i+1}',n=6)
    p.gh['legs']=.0145
    # huge claws: arm, hand and a finger that closes
    a,b,c=A(.27,Y-.02,.33),A(.50,Y+.07,.46),A(.47,Y+.03,.66);B('c','head',tuple(a),True);B('c2','c',tuple(b),True);p.t([tuple(a),tuple((a+b)/2+A(0,.03,-.01)),tuple(b)],[.072,.074,.066],'Leg2','c','claw',.02,m=True,n=3);p.t([tuple(b),tuple(c)],[.066,.062],'Leg2','c2','claw',.02,m=True,n=3);h=c+A(-.005,.01,.16);p.e(tuple(h),(.165,.125,.200),'Main','c2','claw',.03);p.gh['claw']=.0165
    p.t([tuple(h+A(.075,0,.12)),tuple(h+A(.115,-.005,.27)),tuple(h+A(.060,-.015,.40)),tuple(h+A(-.030,-.02,.455))],[.082,.066,.042,.006],'Main','c2','claw',.03,m=True);B('c3','c2',tuple(h+A(-.095,0,.12)),True);p.t([tuple(h+A(-.095,0,.11)),tuple(h+A(-.130,-.005,.24)),tuple(h+A(-.110,-.01,.35)),tuple(h+A(-.040,-.02,.425))],[.060,.050,.034,.005],'Gold','c3','fing',.02,m=True);p.gh['fing']=.013
    for i in range(4):q=h+A(.028-.012*i,-.005,.205+.060*i);p.spike([q+A(.045,0,0),q],[.021-.002*i,.001],'Claw','c2',n=5)
    for i in range(3):q=h+A(-.090+.012*i,-.005,.215+.060*i);p.spike([q-A(.01,0,0),q+A(.036,0,.006)],[.018-.002*i,.001],'Claw','c3',n=5)
    for i,(x,y,z,s) in enumerate(((.15,.05,-.06,1),(.165,.03,.06,1.15),(.150,.02,.18,.9))):q=h+A(x*.86,y,z);p.spike([q,q+A(.045,.02,0)*s,q+A(.085,.055,-.02)*s],[.032*s,.021*s,.001],'Gold','c2',n=6)
    for j,(t,l) in enumerate(((-.5,.27),(.25,.30),(1.0,.26))):n0=U(A(np.sin(t)*1.1,np.cos(t),0));q=h+n0*A(.165,.125,.2)-A(0,0,.15);p.leaf(q,U(A(0,0,1)+n0*.16),n0,l,.088,('Plate2','Plate','Plate2')[j],'c2',tip='Gold',cut=.86,cup=5,th=.14,base=.88)
    p.seat=(-.12,0);p.smax=.9;return p
Plume.BABY=dict(Plume.BABY,body=(.96,.98,.88),head=(1.06,1.10,1.0),m=(1.05,1.05,1.),l=(.86,.92,.86),k=(.80,.86,.80),s=(.86,.68,.72),c=(.86,.92,.80),lid=(1.06,1.1,1.))
if __name__=='__main__':pet.LIGHT=.30;pack(scorpion,COL,sys.argv[1],'scorpion',kind='scorpion',mouth=(0,1.60,-.01))
