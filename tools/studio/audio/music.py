from synth import *
from multiprocessing import Pool
MAJ=[0,2,4,5,7,9,11];MIN=[0,2,3,5,7,8,10];DOR=[0,2,3,5,7,9,10];LYD=[0,2,4,6,7,9,11];MIX=[0,2,4,5,7,9,10];PHD=[0,1,4,5,7,8,10];PHR=[0,1,3,5,7,8,10]
def deg(sc,root,d):o,i=divmod(d-1,7);return root+12*o+sc[i]
def mel(s):
    o=[];t=0
    for w in s.split():
        a,b=w.split('/');b=float(b)
        if a!='r':o.append((t,int(a),b))
        t+=b
    return o,t
CH=lambda c:[c,c+2,c+4]
# name: root, scale, bpm, beats per bar, chords (one per bar), melody (degree/beats)
T=dict(
mushroom=(62,LYD,100,4,[1,2,1,5,6,2,4,5],'5/1 6/.5 5/.5 3/1 1/1 2/1 4/1 6/2 5/1 3/.5 5/.5 8/1.5 7/.5 5/2 r/1 5/1 6/1 8/.5 6/.5 3/1 5/1 6/1 4/.5 2/.5 4/1 6/1 4/1 5/.5 6/.5 8/1 6/1 5/3 r/1'),
greek=(57,MIX,92,4,[1,7,4,1,5,4,7,1],'1/1.5 2/.5 3/1 5/1 7/1.5 6/.5 5/2 6/1 5/.5 4/.5 6/1 8/1 5/3 r/1 9/1.5 8/.5 7/1 5/1 6/1 8/1 6/.5 5/.5 4/1 5/1 4/.5 3/.5 2/1 3/.5 2/.5 1/3 r/1'),
china=(62,MAJ,76,4,[1,6,4,5,1,6,2,1],'5/1 6/.5 8/.5 9/1 8/1 6/1.5 5/.5 3/2 6/1 8/.5 9/.5 8/1 6/1 5/3 r/1 3/1 5/.5 6/.5 8/1.5 9/.5 10/1 9/.5 8/.5 6/2 9/1 8/.5 6/.5 5/1 6/.5 5/.5 3/.5 2/.5 1/2 r/1'),
jungle=(57,DOR,114,4,[1,1,4,1,7,4,5,1],'1/.5 3/.5 4/.5 5/1 4/.5 3/1 1/.5 3/.5 4/.5 7/1 5/1.5 r/.5 8/.5 7/.5 6/1 4/.5 6/1 5/2 3/1 r/1 7/.5 9/1 7/.5 5/1 4/1 6/.5 8/1 6/.5 4/1 5/1 5/.5 4/.5 3/.5 2/.5 5/1 2/1 1/.5 3/.5 1/2 r/1'),
desert=(57,PHD,94,4,[1,1,2,1,4,2,7,1],'1/1.5 2/.5 3/1 2/.5 1/.5 5/2 4/.5 3/.5 2/1 4/1 6/.5 5/.5 4/1 2/1 3/1.5 2/.5 1/2 8/1.5 7/.5 6/1 8/1 6/1 5/.5 4/.5 6/2 5/.5 4/.5 3/.5 2/.5 4/1 2/1 1/3 r/1'),
viking=(55,MIN,84,4,[1,6,7,1,4,1,7,1],'1/1.5 3/.5 5/2 6/1 5/.5 4/.5 3/2 7/1.5 5/.5 4/1 2/1 1/3 r/1 8/1.5 7/.5 6/1 4/1 5/1 3/1 5/2 4/1 3/.5 2/.5 7/1 2/1 1/3 r/1'),
pirate=(62,DOR,168,3,[1,1,7,7,1,1,5,1,3,3,7,7,1,7,5,1],'5/1 1/1 2/1 3/2 4/1 2/1 7/1 2/1 4/2 3/1 5/1 1/1 3/1 5/1 6/1 5/1 4/1 2/1 4/1 1/2 r/1 7/2 5/1 7/1 9/1 7/1 9/2 7/1 4/2 r/1 8/1 7/1 5/1 4/1 5/1 7/1 5/1 4/1 2/1 1/2 r/1'),
volcano=(52,PHR,98,4,[1,1,2,1,6,7,2,1],'1/1 1/.5 3/.5 5/1.5 4/.5 3/1 2/.5 1/.5 5/2 6/1.5 5/.5 4/1 2/1 1/3 r/1 8/1 6/.5 8/.5 10/1 8/1 9/1 7/.5 5/.5 7/2 6/1 4/.5 2/.5 4/1 2/1 1/3 r/1'),
sky=(65,LYD,86,4,[1,2,6,5,4,1,2,5],'8/2 7/.5 5/.5 9/1 6/3 r/1 8/1.5 10/.5 9/1 8/1 7/2 5/2 6/1 8/1 11/1.5 10/.5 8/2 5/1 3/1 6/1.5 5/.5 4/1 6/1 5/3 r/1'),
sea=(60,MAJ,68,4,[1,3,4,5,6,3,4,1],'5/2 7/1 8/1 7/1.5 5/.5 3/2 6/1 8/1 10/1.5 9/.5 9/3 r/1 8/1.5 7/.5 5/1 3/1 5/1 7/1 5/2 6/1 5/.5 4/.5 3/1 2/1 1/3 r/1'),
sail=(62,MIX,138,3,[1,1,7,4,1,1,5,5,6,6,4,4,7,7,1,1],'1/2 3/1 5/2 6/1 7/2 6/1 4/3 5/2 3/1 1/2 3/1 2/3 r/3 8/2 7/1 6/2 5/1 6/1 8/1 6/1 4/3 7/2 5/1 2/2 4/1 3/2 2/1 1/2 r/1'),
arena=(50,MIN,140,4,[1,1,6,7,1,4,7,1],'1/1 1/.5 3/.5 5/1 3/1 5/1 7/.5 5/.5 8/2 6/1 8/.5 6/.5 10/1 8/1 9/1.5 7/.5 5/2 8/1 8/.5 7/.5 5/1 3/1 4/1 6/.5 8/.5 6/1 4/1 7/1 9/.5 7/.5 9/1 7/1 8/3 r/1'),
night=(60,MAJ,62,4,[1,5,6,3,4,1,2,5],'5/1.5 3/.5 5/1 8/1 7/2 5/2 6/1.5 5/.5 3/1 1/1 5/3 r/1 6/1.5 8/.5 6/1 4/1 5/2 3/2 4/1 3/.5 2/.5 4/1 6/1 5/3 r/1'),
levi=(43,PHR,72,4,[1,1,2,2,1,6,2,1],'1/3 2/1 1/4 4/2 2/2 2/3 r/1 8/2 9/1 8/1 6/2 5/2 4/2 2/2 1/3 r/1'))
# calm: lead, harmony, pad   lively: lead, harmony, pad, drums
def L(f,g=1,o=0):return (f,g,o)
AR=dict(
mushroom=(dict(lead=L(celesta,.9,12),har=L(pluck,.42),pad=L(pad,.20),bass=.30),dict(lead=L(marimba,1.,12),har=L(pluck,.34),two=L(flute,.26,12),pad=L(pad,.12),bass=.5,dr='bounce')),
greek=(dict(lead=L(pluck,.95,12),har=L(pluck,.36),pad=L(choir,.12),bass=.25),dict(lead=L(flute,.5,12),har=L(pluck,.55),two=L(pluck,.3,12),pad=L(strings,.16),bass=.45,dr='frame')),
china=(dict(lead=L(pluck,1.,12),har=L(bell,.10),pad=L(pad,.16),bass=.22),dict(lead=L(flute,.55,12),har=L(pluck,.5),two=L(pluck,.42,12),pad=L(strings,.14),bass=.35,dr='temple')),
jungle=(dict(lead=L(flute,.5,12),har=L(marimba,.42),pad=L(pad,.16),bass=.3,dr='soft'),dict(lead=L(marimba,1.,12),har=L(marimba,.5),two=L(flute,.28,12),pad=L(choir,.08),bass=.6,dr='jungle')),
desert=(dict(lead=L(pluck,.95,0),har=L(pluck,.3,-0),pad=L(strings,.12),bass=.25),dict(lead=L(reed,.34,12),har=L(pluck,.5),two=L(pluck,.4,0),pad=L(strings,.12),bass=.45,dr='desert')),
viking=(dict(lead=L(flute,.45,12),har=L(pluck,.5),pad=L(choir,.16,0),bass=.28),dict(lead=L(brass,.42,0),har=L(pluck,.42),two=L(flute,.2,12),pad=L(choir,.18),bass=.45,dr='war')),
pirate=(dict(lead=L(pluck,.9,12),har=L(pluck,.36),pad=L(strings,.12),bass=.3),dict(lead=L(reed,.42,12),har=L(pluck,.42),two=L(flute,.22,24),bass=.6,dr='jig')),
volcano=(dict(lead=L(brass,.30,12),har=L(pluck,.36),pad=L(choir,.18),bass=.4),dict(lead=L(brass,.5,12),har=L(strings,.20),two=L(choir,.14,12),bass=.6,dr='forge')),
sky=(dict(lead=L(celesta,.8,0),har=L(pluck,.42),pad=L(pad,.26),bass=.2),dict(lead=L(flute,.46,0),har=L(pluck,.5),two=L(bell,.22,12),pad=L(strings,.2),bass=.35,dr='light')),
sea=(dict(lead=L(bell,.42,0),har=L(celesta,.22),pad=L(pad,.32),bass=.3),dict(lead=L(marimba,.9,12),har=L(pluck,.4),two=L(bell,.18,12),pad=L(choir,.12),bass=.45,dr='light')),
sail=(dict(lead=L(flute,.42,12),har=L(pluck,.46),pad=L(strings,.16),bass=.3),dict(lead=L(strings,.42,12),har=L(pluck,.5),two=L(brass,.20,0),pad=L(strings,.16),bass=.5,dr='waltz')),
arena=(dict(lead=L(strings,.36,12),har=L(pluck,.42),pad=L(choir,.14),bass=.5,dr='war'),dict(lead=L(brass,.46,12),har=L(strings,.26),two=L(choir,.16,12),bass=.7,dr='battle')),
night=(dict(lead=L(celesta,.7,12),har=L(pluck,.26),pad=L(pad,.24),bass=.18),dict(lead=L(pluck,.8,12),har=L(bell,.09),pad=L(choir,.13),bass=.2)),
levi=(dict(lead=L(choir,.40,12),har=L(strings,.16),pad=L(brass,.16),bass=.6,dr='doom'),dict(lead=L(brass,.5,12),har=L(strings,.30),two=L(choir,.24,24),pad=L(brass,.18),bass=.8,dr='rage')))
def drums(M,k,bars,bpb,b):
    r=rs(k)
    for n in range(bars):
        t0=n*bpb*b;fill=n%4==3;a=lambda f,q,g,p=0:M.add(f,t0+q*b,g,p)
        if k=='bounce':[a(kick(),q,.55) for q in(0,2.5)];[a(block(760),q,.28,-.3) for q in(1,3)];[a(shaker(1 if q%1 else .6),q,.30,.4) for q in np.arange(0,4,.5)]
        if k=='frame':[a(frame(),q,.55) for q in(0,1.5,2.5)];[a(frame(True),q,.32,.3) for q in(1,2,3,3.5)]
        if k=='temple':a(taiko(),0,.42);[a(block(f),q,.24,.35) for q,f in((1.5,820),(2,660),(3,820),(3.5,980))];n%8==0 and a(gong(),0,.18)
        if k=='soft':[a(tom(95),q,.32) for q in(0,1.5,3)];[a(shaker(.7),q,.26,.4) for q in np.arange(0,4,.5)]
        if k=='jungle':[a(tom(f),q,g,p) for q,f,g,p in((0,80,.7,0),(.75,130,.42,-.4),(1.5,105,.5,.3),(2,80,.6,0),(2.5,160,.4,-.4),(3,130,.45,.4),(3.5,160,.36,-.3))];[a(shaker(1 if q%1==.5 else .55),q,.34,.45) for q in np.arange(0,4,.25)]
        if k=='desert':[a(frame(),q,.62) for q in(0,1.5,2)];[a(frame(True),q,.40,.3) for q in(.5,1,2.5,3,3.5)];[a(shaker(.8),q,.2,-.4) for q in np.arange(.5,4,1)]
        if k=='war':[a(taiko(),q,g) for q,g in((0,.62),(1.5,.30),(2,.48),(3,.34),(3.5,.34))]
        if k=='jig':a(kick(),0,.55);[a(clap(),q,.26,.2) for q in(1,2)];[a(shaker(),q,.22,-.4) for q in np.arange(0,3,.5)]
        if k=='forge':[a(taiko(),q,g) for q,g in((0,.66),(1,.34),(2,.55),(2.75,.34))];[a(anvil(),q,g,.4) for q,g in((1,.14),(3,.18),(3.5,.09))]
        if k=='light':a(kick(),0,.34);a(kick(),2.5,.24);[a(shaker(.8),q,.24,.4) for q in np.arange(.5,4,1)];[a(block(1500),q,.09,-.4) for q in(1.5,3.25)]
        if k=='waltz':a(kick(),0,.46);[a(shaker(),q,.28,.35) for q in(1,2)];n%2 and a(tom(120),2.5,.25)
        if k=='battle':[a(kick(),q,.72) for q in(0,.75,2,2.75)];[a(snare(),q,.36,.1) for q in(1,3)];[a(taiko(),q,.4) for q in((0,2) if not fill else (0,2,2.5,3,3.5))];[a(shaker(),q,.28,.4) for q in np.arange(0,4,.5)]
        if k=='doom':a(taiko(),0,.60);a(taiko(),.5,.34)
        if k=='rage':[a(taiko(),q,g) for q,g in((0,.7),(.5,.42),(2,.55),(2.5,.4),(3.25,.34),(3.5,.4))];a(anvil(),0,.05,.3)
        if fill and k in('bounce','frame','jungle','jig','desert'):[a(tom(f),bpb-1+i*.25,.34,(i-1.5)*.3) for i,f in enumerate((170,150,125,100))]
def song(k,v):
    root,sc,bpm,bpb,ch,ms=T[k];b=60/bpm*(1.12 if v==0 and k not in('night','levi','arena') else 1);A=AR[k][v];N,beats=mel(ms);bars=len(ch);assert abs(beats-bars*bpb)<1e-6,(k,beats,bars*bpb);M=Mix(beats*b);r=rs((k,v))
    f,g,o=A['lead'];hum=lambda:r.uniform(-.008,.008)
    for t,d,l in N:M.add(f(deg(sc,root,d)+o,l*b*.95),max(0,t*b+hum()),g*r.uniform(.86,1)*.5,.08)
    if 'two' in A:
        f,g,o=A['two']
        for i,(t,d,l) in enumerate(N):
            if t>=beats/2 and l>=1:M.add(f(deg(sc,root,d-2)+o,l*b*.95),t*b+hum()*.5+.004,g*.5,-.35)
    f,g,o=A['har'];sus=f in(strings,)
    for n,c in enumerate(ch):
        cr=CH(c);t0=n*bpb
        if sus:
            for q in np.arange(0,bpb,.5):M.add(f(deg(sc,root,cr[0 if q%2 else 2])+o,.32*b),(t0+q)*b,g*(.62 if q%1 else .9)*.5,-.3)
        else:
            pat=([0,2,1,2] if bpb==3 else [0,2,1,2,3,2,1,2]) if v else ([0,1,2] if bpb==3 else [0,1,2,3]);st=bpb/len(pat);cc=cr+[c+7]
            for i,q in enumerate(pat):M.add(f(deg(sc,root,cc[q])+o,st*b),(t0+i*st)*b+abs(hum()),g*r.uniform(.8,1)*.5,-.32+.16*(i%3))
        if 'pad' in A:
            pf,pg,po=A['pad']
            for i,d in enumerate(cr):
                m=deg(sc,root,d)+po
                while m>root+9+po:m-=12
                M.add(pf(m,bpb*b*.98),t0*b,pg*.5,(i-1)*.5)
        m=deg(sc,root-12,c)
        while m>root-3:m-=12
        while m<33:m+=12
        if v:[M.add(bass(m+(7 if q and i%2 and sc not in(PHD,PHR) else 0),l*b*.9),(t0+q)*b,A['bass']*.6) for i,(q,l) in enumerate(((0,1.5),(2,1.5)) if bpb==4 else ((0,2),))]
        else:M.add(bass(m,bpb*b*.9),t0*b,A['bass']*.6)
    if A.get('dr'):drums(M,A['dr'],bars,bpb,b)
    wet,sec=dict(sky=(.40,2.6),sea=(.42,2.8),night=(.38,2.6),levi=(.45,3.2),china=(.32,2.2),greek=(.28,2.)).get(k,(.24,1.6));return master(M.loop(sec,wet),.86,.125 if v else .10)
def job(a):
    k,v=a;x=song(k,v);mp3(x,f'out/m-{k}-{"ab"[v]}.mp3','96k');return k,v,round(x.shape[1]/SR,1),round(float(np.sqrt((x**2).mean())),3),round(float(abs(x).max()),2)
if __name__=='__main__':
    with Pool(2) as P:
        for z in P.imap(job,[(k,v) for k in T for v in(0,1)]):print(*z,flush=True)
