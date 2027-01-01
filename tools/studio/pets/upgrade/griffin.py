"""The griffin in four upgraded styles. python3 griffin.py <folder> [style ...] writes griffin-<style>.bin and griffin.json"""
from plume import *
import json
BASE=dict(L=1.,W=1.,hy=.57,sy=.60,neck=.40,nk=(.165,.125),head=1.,hz=.17,eye=1.,beak=1.,ears=1.,wing=.86,wl=1.,leg=1.,paw=1.,tail=1.,rump=1.,chest=1.,waist=1.)
STYLE=dict(
 detail=dict(BASE),
 hero=dict(BASE,L=1.12,W=1.04,hy=.66,sy=.73,neck=.47,nk=(.175,.115),head=.86,hz=.20,eye=.78,beak=1.12,ears=1.5,wing=1.14,wl=1.06,leg=1.05,paw=1.12,tail=1.12,rump=.94,chest=1.24,waist=.84),
 magic=dict(BASE,L=1.02,hy=.60,sy=.64,neck=.44,nk=(.155,.112),head=.96,eye=1.08,beak=.92,ears=1.25,wing=1.02,wl=1.04,leg=.95,tail=1.2,waist=.92),
 real=dict(BASE,L=1.28,W=.92,hy=.68,sy=.72,neck=.42,nk=(.150,.098),head=.70,hz=.24,eye=.60,beak=.98,ears=.75,wing=1.10,leg=.86,paw=.92,tail=1.25,rump=.92,chest=1.02,waist=.84))
COL=dict(
 detail=dict(Main='#d08f3e',Light='#edc383',Dark='#a9682a',White='#fbf3e2',Cream='#ecd9b4',Feather='#8a5228',Feather2='#b87838',Tip='#4f2c18',Beak='#f6b426',Beak2='#d98a1a',Claw='#3a2a26',Gold='#ffcf3a',Mouth='#a8463c',Inner='#e8a98a',Lid='#e7cf9f'),
 hero=dict(Main='#b8662a',Light='#dfa055',Dark='#7e3c1a',White='#fff3dc',Cream='#efbf6a',Feather='#6e3418',Feather2='#a85a24',Tip='#33180f',Beak='#ffb41f',Beak2='#d17a14',Claw='#241a1c',Gold='#ffc42e',Mouth='#a03a34',Inner='#c9764a',Lid='#dcb67a',Horn='#5a3a30',Horn2='#f0c060',Scar='#8f4d1f'),
 magic=dict(Main='#e9dcc4',Light='#fbf4e4',Dark='#c9b48e',White='#ffffff',Cream='#d8e6fa',Feather='#2f5fb4',Feather2='#6d9fe6',Tip='#ffd45a',Beak='#ffc63a',Beak2='#e09a24',Claw='#c98f1e',Gold='#ffd45a',Mouth='#a8463c',Inner='#a9c6f2',Lid='#d5e2f6',Rune='#ffd45a',Star='#8fe6ff'),
 real=dict(Main='#b98a55',Light='#dcbf94',Dark='#8d6238',White='#8f6236',Cream='#b98a52',Feather='#4a3020',Feather2='#6f4b2c',Tip='#2f1f16',Beak='#efb63a',Beak2='#6a5a4a',Claw='#26201e',Gold='#f0b429',Mouth='#9a4a40',Inner='#b98260',Lid='#7d5630'))
def griffin(style):
    k=STYLE[style];p=Plume(0);hero,magic,real=(style==s for s in('hero','magic','real'));L,W=k['L'],k['W'];sy,hy=k['sy'],k['hy'];X=.150*W;zf,zb=.245*L,-.285*L;ch=k['chest'];lg=k['leg'];pw=k['paw']
    B=p.bone;B('body','root',(0,hy+.02,-.10*L));B('chest','body',(0,sy+.02,.08*L));nb=A(0,sy+.10,.25*L);hc=A(0,sy+.10+k['neck'],.25*L+k['hz']);B('neck','chest',tuple(nb));B('head','neck',tuple(hc-A(0,.09,.07)*k['head']))
    h=k['head'];hr=A(.168,.158,.180)*h
    # body
    p.e((0,sy+.02,.17*L),(.205*W*ch,.225*ch,.235*L),'Main','chest',k=.10);p.e((0,(sy+hy)/2+.015,-.07*L),(.178*W*k['waist'],.180*k['waist'],.27*L),'Main','body',k=.12);p.e((0,hy+.035,-.27*L),(.182*W*k['rump'],.195*k['rump'],.205*L),'Main','body',k=.10)
    p.t([(0,sy+.06,.18*L),tuple(nb*.5+hc*.5+A(0,-.01,-.015)),tuple(hc-A(0,.03,.03))],[k['nk'][0]*1.12,(k['nk'][0]+k['nk'][1])/2,k['nk'][1]],'White','neck',k=.09)
    p.e(tuple(hc),tuple(hr),'White','head',k=.05);p.e((.085*h,hc[1]+.055*h,hc[2]+.095*h),(.062*h,.034*h,.075*h),'White','head',k=.035)
    if hero:p.e((0,sy-.03,.30*L),(.13,.15,.12),'White','chest',k=.08)
    # hind legs: thigh, shin, hock and paw. The knee points forward and the hock back
    hip,kn,hk,pa=A(X,hy-.02,zb),A(X*1.08,hy*.62,zb+.115),A(X*1.05,.175,zb-.085),A(X*1.05,.045,zb-.015)
    B('b','body',tuple(hip),True);B('b2','b',tuple(kn),True);B('b3','b2',tuple(hk),True)
    p.e(tuple(hip*A(.95,1,1)+A(0,-.045,.012)),(.098*lg,.175,.150),'Main','b',k=.07,rt=(-18,0,0));p.c(tuple(hip+A(0,-.09,.04)),tuple(kn),.092*lg,.070*lg,'Main','b');p.c(tuple(kn),tuple(hk),.069*lg,.042*lg,'Main','b2',k=.04);p.c(tuple(hk),tuple(pa),.042*lg,.047*lg,'Main','b3',k=.03);p.e(tuple(pa+A(0,-.004,.045)),(.066*pw,.044*pw,.092*pw),'Main','b3',k=.03)
    for x in(-.040,-.013,.014,.041):t=pa+A(x*pw,-.014,(.112-abs(x)*.5)*pw);p.e(tuple(t),(.021*pw,.027*pw,.034*pw),'Light','b3',k=.012);p.spike([t+A(0,.006,.022*pw),t+A(0,.004,.048*pw),t+A(0,-.018,.062*pw)],[.0095*pw,.007*pw,.001],'Claw','b3',n=5)
    # eagle legs in front
    sh,el,wr=A(X*.98,sy-.03,zf),A(X*1.02,sy*.52,zf-.055),A(X*1.02,.095,zf+.012);B('f','chest',tuple(sh),True);B('f2','f',tuple(el),True);B('f3','f2',tuple(wr),True)
    p.e(tuple(sh+A(-.012,-.03,-.005)),(.098*lg,.155*ch,.125),'Main','f',k=.08);p.c(tuple(sh+A(0,-.07,-.01)),tuple(el),.090*lg,.066*lg,'Main','f',k=.05);p.c(tuple(el),tuple(wr),.052*lg,.036*lg,'Beak','f2',k=.02);p.e(tuple(wr+A(0,-.035,.012)),(.044*pw,.042*pw,.050*pw),'Beak','f3',k=.02)
    for a,l in((-.52,.105),(0,.125),(.52,.105),(np.pi,.075)):
        d=A(np.sin(a),0,np.cos(a));q=wr+A(0,-.05,.01);e=q+d*l*pw;e[1]=.030;mid=q+d*l*.55*pw;mid[1]=.052;p.t([tuple(q),tuple(mid),tuple(e)],[.030*pw,.024*pw,.020*pw],'Beak','f3',k=.012,m=True,n=3);p.spike([e+d*.008,e+d*.036*pw+A(0,.010,0),e+d*(.066*pw)+A(0,-.024,0)],[.0165*pw,.012*pw,.001],'Claw','f3',n=6)
    for i in range(5):t=(i+.7)/5.6;c=el+(wr-el)*t;p.stud(tuple(c),(0,.15,1),(.030*lg,.020,.007),'Beak2','f2',.35)
    # colors on the skin: pale belly, darker back
    p.paint((0,min(sy,hy)-.16,-.06*L),(.15,.12,.36*L),'Light',m=False,only=['Main'],on=('body','chest'));p.paintf(lambda v:-(v[:,1]-(sy+.205*ch-.055)-.02*np.sin(v[:,2]*38))+np.maximum(0,v[:,2]-.16*L)*3,'Dark',only=['Main'],on=('body','chest'))
    if real:
        p.paint((X*1.4,.34,zb),(.09,.16,.09),'Light',only=['Main'],on=('b','b2'))
    # beak: upper half with a hook, lower half on a bone of its own
    b=k['beak']*h;n=A(0,hc[1]-.012*h,hc[2]+hr[2]*.72);p.gh['hard']=.0105
    p.t([tuple(n),tuple(n+A(0,.024,.085)*b),tuple(n+A(0,-.018,.160)*b),tuple(n+A(0,-.092,.172)*b)],[.074*b,.060*b,.037*b,.007],'Beak','head','hard',.02,n=6);p.e(tuple(n+A(0,.004,.022)*b),(.080*b,.070*b,.036*b),'Beak2' if not real else 'Gold','head','hard',.006)
    if real:p.paintf(lambda v,n=n,b=b:(n[2]+.105*b)-v[:,2]-.3*(n[1]-v[:,1]),'Beak2',g='hard')
    B('jaw','head',tuple(n+A(0,-.045,-.02)*b));p.t([tuple(n+A(0,-.050,-.01)*b),tuple(n+A(0,-.062,.070)*b),tuple(n+A(0,-.060,.118)*b)],[.046*b,.036*b,.014*b],'Beak2','jaw','jaw',.01,n=4);p.gh['jaw']=.010;p.e(tuple(n+A(0,-.040,.040)*b),(.034*b,.016*b,.062*b),'Mouth','jaw','jaw',.004)
    p.stud(tuple(n+A(0,.02,.055)*b),(.9,.42,.25),(.010*b,.007*b,.004),'Claw','head',.2,g='hard')
    # eyes, with a lid that can close
    ew,eh=.036*h*k['eye'],.045*h*k['eye'];ed=(.72,.17,.68);p.eye(tuple(hc),ed,ew,eh,iris='Gold',lid=None);P,nn=p.on(hc,ed);x=U(np.cross((0,1,0),nn));u=np.cross(nn,x);c=P+u*eh*.98;B('lid','head',tuple(c),True)
    V,F=[],[];K,M=5,10
    for i in range(K):
        for j in range(M+1):s,t=i/(K-1)*2-1,j/M*2-1;q=np.sqrt(max(0,1-min(1,s*s+t*t*(1-s*s*0))));V.append(P-nn*ew*.24+u*eh*1.10*s+x*ew*1.16*t*np.sqrt(max(0,1-s*s*.92))+nn*ew*(.86*np.sqrt(max(0,1-s*s*.95))*np.sqrt(max(0,1-t*t*.9))))
    for i in range(K-1):
        for j in range(M):a=i*(M+1)+j;F+=[(a,a+1,a+M+1),(a+1,a+M+2,a+M+1)]
    p.mesh(V,F,['Lid']*len(F),'lid',np.full(len(V),.97))
    # a dark stripe behind the eye and the brow
    br=P+u*eh*1.05;p.paint(tuple(P-x*np.sign(1)*0+A(.0,.004,-.085)*h),(.05*h,.026*h,.085*h),'Feather2' if not magic else 'Feather2',rt=(-10,0,0),only=['White'],on=('head',))
    p.spike([br+nn*.002-x*ew*1.05-u*.006,br+nn*.009+u*.004*h,br-nn*.004+x*ew*1.05+u*(.012+.008*hero)*h],[.003,.0115*h,.003],'Feather' if (hero or real) else 'Feather2','head',n=6,base=1.)
    # crest and ears
    for i,(a,y,z,l) in enumerate(((0,1,.10,.12),(.34,1,-.05,.13),(0,1,-.30,.17),(.40,.85,-.42,.16),(0,.75,-.80,.19),(.42,.5,-.80,.16),(0,.32,-1,.18),(.45,.1,-.95,.15))):
        l*=h*k['ears']**.5*(1.18 if hero else .85 if real else 1);p.coat(tuple(hc),(a,y,z),l,.040*h,('White','Cream','Feather2')[i%3] if not real else ('Cream','White')[i%2],'head',flow=(a*.5,.10,-1),lift=.34 if not real else .16,tip='Feather' if i%2 or hero else None,bend=.18,mirror=a>0)
    eb=hc+A(.098*h,.115*h,-.045*h);el_=.17*h*k['ears'];B('ear','head',tuple(eb),True);ed2=U((.42,1,-.42));p.leaf(eb,ed2,(-.35,.15,1),el_,.046*h,'Feather2','ear',tip='Feather',bend=-.10,th=.34,point=1);p.leaf(eb+A(-.002,.008,.014)*h,ed2,(-.35,.15,1),el_*.72,.026*h,'Inner','ear',bend=-.10,th=.30,point=1)
    # the ruff: rows of feathers down the neck and over the chest
    rows=9 if not real else 10;C0=hc-A(0,.115*h,.03);C1=A(0,sy-.055,.205*L)
    for r in range(rows):
        t=r/(rows-1);o=C0+(C1-C0)*t;m=5 if t<.35 else 6
        for i in range(m):
            a=(i+.5*(r%2))/m*np.pi*(1.02 if t<.55 else .74)
            if a>np.pi:continue
            d=(np.sin(a),-.05-.12*t,np.cos(a));l=(.088+.052*t)*(1.12 if hero else .85 if real else 1);top=t<.62 or a<1.0
            col='White' if (r+i)%3 and t<.8 else 'Cream'
            p.coat(tuple(o),d,l,l*.36,col,'neck' if t<.66 else 'chest',flow=(d[0]*.25,-1,d[2]*.25-.05),lift=.20,tip='Light' if t>.85 and not magic else ('Feather2' if magic and t>.7 else None),mirror=a>.02,bend=-.10,seg=3) if t<.62 or a<1.25 else None
    # feather trousers over the yellow legs, and shoulder feathers
    for r,(y,l,cc) in enumerate(((.05,.115,'White'),(.0,.105,'Cream'))):
        for i in range(7):a=i/7*2*np.pi+r*.45;d=A(np.sin(a),0,np.cos(a));o=el+A(0,y+.02,0);p.leaf(o+d*(.060-.006*r)*lg,U(d*.16+A(0,-1,0)),d,l,.033*lg,cc if not magic else ('Feather2','Cream')[r],'f',bend=-.10,seg=3)
    # tail: four parts and a big tuft
    T=[A(0,hy+.09,-.43*L),A(0,hy+.03,-.59*L),A(0,hy-.03,-.75*L),A(0,hy+.02,-.91*L),A(0,hy+.15,-1.02*L)];T=[T[0]+(q-T[0])*k['tail'] for q in T]
    for i,nm in enumerate(('tail','t2','t3','tip')):B(nm,'body' if not i else('tail','t2','t3')[i-1],tuple(T[i]))
    for i,nm in enumerate(('tail','t2','t3','tip')):r=(.044,.034,.029,.026,.022);Q=spline([T[0]+A(0,.02,.07)]+T,6);p.t([tuple(q) for q in Q[(6+6*i if i else 0):13+6*i:2]],[r[i],r[i+1]],'Main' if i<3 else 'Dark',nm,k=.012,m=False,n=2)
    e=T[-1];dd=U(T[-1]-T[-2])
    for r,(m,l,s) in enumerate(((7,.15,.62),(6,.22,.36),(4,.28,.13))):
        for i in range(m):a=i/m*2*np.pi+r*.5;s1=U(np.cross(dd,(1,0,0)));s2=A(1,0,0);d=s1*np.sin(a)+s2*np.cos(a);p.leaf(e-dd*(.045-.02*r)+d*.012,U(dd+d*s),d,l*k['tail'],.034,('Feather2','Feather','Feather')[r],'tip',tip='Tip',bend=-.18,point=0 if not real else 1,mirror=False)
    # wings: upper arm, forearm and hand, each with its own feathers
    S=k['wing'];o=A(.125*W*ch,sy+.150*ch,.13*L);j=o+A(.26,.03,-.11)*S;w=o+A(.52,.05,.02)*S;e=o+A(.74,.05,-.07)*S;B('w','chest',tuple(o),True);B('w2','w',tuple(j),True);B('w3','w2',tuple(w),True);wl=k['wl']
    for a,b_,r0,r1,bn in((o+A(-.03,-.03,0),j,.078,.052,'w'),(j,w,.052,.042,'w2'),(w,e,.042,.020,'w3')):p.c(tuple(a),tuple(b_),r0*S,r1*S,'Main' if not magic else 'Light',bn,'arm',.02)
    p.gh['arm']=.0165
    def fan(seg,n,ph0,ph1,l0,l1,wd,bn,c,tip,y,row,cut=.78):
        a,b_=seg
        for i in range(n):
            t=(i+.5)/n;ph=np.radians(ph0+(ph1-ph0)*t);d=A(np.sin(ph),.02*t-(.03 if y<0 else 0),-np.cos(ph));l=(l0+(l1-l0)*t)*S*wl;p.leaf(a+(b_-a)*t+A(0,(y+.0022*i*(1 if row<2 else .6))*S,-.008*S),d,(0,1 if y>=0 else -1,0),l,wd*S,c if not isinstance(c,tuple) else c[i%len(c)],bn,tip=tip,bend=.05 if y>=0 else -.03,th=.10,cut=cut,base=.70)
    up='Feather2'
    fan((w,e),7,26,80,.56,.60,.047,'w3','Feather','Tip',.004,0);fan((j,w),6,6,24,.44,.54,.050,'w2','Feather','Tip',.010,0);fan((o,j),4,-6,6,.36,.44,.052,'w','Feather','Tip',.016,0)
    fan((w,e),6,30,78,.33,.30,.042,'w3',up,None,.020,1);fan((j,w),6,8,30,.29,.32,.043,'w2',up,None,.026,1);fan((o,j),4,-6,8,.25,.29,.046,'w',up,None,.032,1)
    lc='White' if not real else 'Cream';fan((w,e),5,34,76,.17,.13,.034,'w3',lc,None,.038,2);fan((j,w),6,10,34,.16,.17,.036,'w2',lc,None,.044,2);fan((o,j),4,-4,10,.15,.16,.040,'w',(lc,'Cream'),None,.050,2)
    fan((w,e),5,32,78,.30,.26,.042,'w3','Cream',None,-.016,1);fan((j,w),5,8,30,.27,.30,.046,'w2','Cream',None,-.018,1);fan((o,j),3,-4,8,.24,.27,.050,'w','Cream',None,-.020,1)
    # small feathers all around the arm, so that no bare skin shows
    for (a,b_),n,bn,R in(((o,j),4,'w',(.078,.052)),((j,w),5,'w2',(.052,.042)),((w,e),4,'w3',(.042,.020))):
        for row,(y,z,l,cc) in enumerate(((-.80,-.60,.20,'Cream'),(-.98,-.05,.17,'White'),(-.70,.70,.135,'White'),(.30,.95,.12,'White'),(.90,.40,.12,'White'))):
            for i in range(n):
                q=a+(b_-a)*((i+.5*(row%2)+.25)/n);rr=np.interp((i+.5)/n,[0,1],R)*S;m=U(A(0,y,z));d=A(.38,0,-1);d=U(d-m*(d@m)*.92);p.leaf(q+m*rr*.86,U(d+m*.10),m,l*S,.044*S,cc,bn,th=.16,seg=3,bend=-.08)
    # ---------- what only one style has ----------
    if hero:
        for a,bb,cc in(((.070,.120,.02),(.165,.235,-.20),(.175,.345,-.40)),):p.spike([hc+A(*a)*h,hc+A(.120,.185,-.07)*h,hc+A(*bb)*h,hc+A(*cc)*h],[.046*h,.040*h,.027*h,.002],'Horn','head',n=8,tip='Horn2',base=.85)
        for i in range(3):p.spike([el+A(.01,.03+.045*i,-.055),el+A(.012,.04+.045*i,-.095),el+A(.012,.075+.045*i,-.130)],[.020,.013,.001],'Horn','f',n=6,tip='Horn2')
    if magic:
        # swirls of light on hip and shoulder, laid on the skin
        def swirl(c,d,R,turn,bn,N=22,w=.0085,s=1):
            c,d=A(*c),U(d);x=U(np.cross((0,1,0),d));u=np.cross(d,x);Q=[]
            for i in range(N):t=i/(N-1);a=turn*2*np.pi*t*s;r=R*(.12+.88*t);P0,n0=p.on(c+(x*np.cos(a)+u*np.sin(a))*r,d);Q.append((P0,n0))
            V,F=[],[]
            for i,(P0,n0) in enumerate(Q):
                z=U(Q[min(i+1,N-1)][0]-Q[max(i-1,0)][0]);y=np.cross(n0,z);k_=w*(1-abs(i/(N-1)-.45)**3*4);V+=[P0+y*k_+n0*.001,P0+n0*.0062,P0-y*k_+n0*.001]
            for i in range(N-1):
                for j_ in(0,1):a_=i*3+j_;F+=[(a_,a_+3,a_+1),(a_+1,a_+3,a_+4)]
            t=np.cross(A(*V[3])-A(*V[0]),A(*V[1])-A(*V[0]));F=F if t@Q[0][1]>0 else [f[::-1] for f in F];p.mesh(V,F,['Rune']*len(F),bn,np.ones(len(V)))
        swirl((0,hy+.02,-.265*L),(1,.05,0),.105,1.6,'b');swirl((0,sy+.015,.165*L),(1,-.05,-.05),.075,1.5,'f',s=-1,N=18)
        for i,(y,z) in enumerate(((.13,-.08),(.15,-.01),(.13,.06))):P0,n0=p.on((0,sy-.02,z*L),(1,y*3,0));p.orb(P0,(.010,.010,.010),'Rune','body',n=6)
        P0,n0=p.on(hc,(0,.62,.8));B('gem','head',tuple(P0));p.spike([P0-n0*.012+A(0,-.034,0),P0+n0*.010,P0-n0*.004+A(0,.042,-.004)],[.001,.013,.001],'Star','gem',n=6,mirror=False,base=1.)
        # a wreath of golden leaves that floats behind the head, and three stars around it
        hc2=hc+A(0,.10,-.13)*h;B('halo','head',tuple(hc2))
        for i in range(8):
            a=.32+i/7.6*2.45;q=hc2+A(np.sin(a),np.cos(a)*.98,-.05*np.cos(a))*.205;t=A(-np.cos(a),np.sin(a),0)*-1
            p.leaf(q,U(A(-np.cos(a),np.sin(a),0)+A(np.sin(a),np.cos(a),0)*.5),(0,.1,1),.082,.019,'Rune','halo',th=.26,base=1.,seg=3);p.leaf(q,U(A(-np.cos(a),np.sin(a),0)-A(np.sin(a),np.cos(a),0)*.35),(0,.1,1),.062,.016,'Rune','halo',th=.26,base=1.,seg=3)
        for i in range(3):
            c=A(0,sy+.05,0);nm=f'star{i}';B(nm,'root',tuple(c));r=.030+.006*i
            for q in range(4):a=q*np.pi/2;d=A(np.sin(a),np.cos(a),0);sd=A(np.cos(a),-np.sin(a),0);V=[c+d*r*1.5,c+sd*r*.36,c-sd*r*.36,c+A(0,0,r*.34),c-A(0,0,r*.34)];F=[(0,3,1),(0,2,3),(0,1,4),(0,4,2)];F=[f if np.dot(np.cross(A(*V[f[1]])-A(*V[f[0]]),A(*V[f[2]])-A(*V[f[0]])),(A(*V[f[0]])+A(*V[f[1]])+A(*V[f[2]]))/3-c)>0 else f[::-1] for f in F];p.mesh(V,F,['Star']*4,nm,np.ones(5),mirror=False)
    p.seat=(-.045*L,0);return p
GLOW=['Rune','Star']
if __name__=='__main__':
    import time;out=sys.argv[1];os.makedirs(out,exist_ok=True);R={}
    if os.path.exists(out+'/griffin.json'):R=json.load(open(out+'/griffin.json'))
    pet.LIGHT=.30
    if sys.argv[2:]==['heroic']:pack(lambda:griffin('hero'),COL['hero'],out,'griffin',feet=dict(f=.095,b=.12));sys.exit()   # the style that was picked
    for s in sys.argv[2:] or list(STYLE):
        t=time.time();p=griffin(s);raw,d=p.finish(COL[s],h=.0165);open(f'{out}/griffin-{s}.bin','wb').write(raw);d['id']=s;R[s]=d;print(s,d['at'],len(raw)//1024,'KB',d['size'],'seat',d['seat'],len(d['bones']),'bones',round(time.time()-t),'s')
    json.dump(R,open(out+'/griffin.json','w'),separators=(',',':'))
