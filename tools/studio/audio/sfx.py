from synth import *
def z(d):return np.zeros(int(d*SR))
def put(x,y,t,g=1.):
    i=int(t*SR);n=i+len(y)
    if n>len(x):x=np.r_[x,np.zeros(n-len(x))]
    x=x.copy();x[i:n]+=y*g;return x
def seq(*L):
    x=z(.01)
    for t,y,g in L:x=put(x,y,t,g)
    return x
def burst(d,lo,hi,k,s=0,a=.002):t=tt(d);return bp(noise(d,s),lo,hi)*np.exp(-t*k)*env(len(t),a,.03)
def sweep(d,f0,f1,k=0,c=1.):t=tt(d);u=t/d;f=f0*(f1/f0)**(u**c);return np.sin(TAU*np.cumsum(f)/SR)*np.exp(-t*k)*env(len(t),.004,.04)
def crackle(d,n,lo,hi,s=0,k=260,g=1):
    x=z(d+.05);r=rs(('cr',s))
    for i in range(n):x=put(x,burst(.03,lo,hi,k,(s,i)),r.rand()*d,g*r.uniform(.3,1))
    return x
def drops(d,n,f0,f1,s=0):
    x=z(d+.2);r=rs(('dr',s))
    for i in range(n):f=r.uniform(f0,f1);x=put(x,sweep(r.uniform(.03,.08),f,f*r.uniform(1.4,2.2),20),r.rand()**1.4*d,r.uniform(.2,.8))
    return x
def steps(f):return seq(*[(i*.36,f(i),1 if i%2 else .86) for i in range(4)])
def arp(inst,ns,st,d=.4,g=.6):return seq(*[(i*st,inst(m,d),g) for i,m in enumerate(ns)])
def chord(inst,ns,d,g=.3):return seq(*[(0,inst(m,d),g) for m in ns])
def whoosh(d,lo,hi,s=0):t=tt(d);u=t/d;n=noise(d,s);o=np.zeros(len(t));K=10
for_=None
def whoosh(d,f0,f1,s=0,q=.5):
    n=noise(d,s);t=tt(d);u=t/d;o=np.zeros(len(t));K=12;c=np.geomspace(f0,f1,K)
    for i in range(K):w=np.clip(1-abs(u*(K-1)-i),0,1);o+=bp(n,c[i]*(1-q*.6),c[i]*(1+q))*w
    return o*np.sin(np.pi*np.clip(u,0,1))**1.3*2.4
def splash(big=1.,s=0):return seq((0,burst(.5*big+.2,500,6500,7/big,s),1.),(0,sweep(.16,260,90,10),.6*big),(.05,drops(.7*big,int(16*big),500,1700,s),.32),(.04,burst(.7,1800,9000,6,(s,1)),.35))
def growl(d,f,s=0):t=tt(d);r=rs(s);j=np.interp(t,np.linspace(0,d,int(d*14)+2),r.uniform(.85,1.15,int(d*14)+2));ph=np.cumsum(f*j)/SR;y=2*(ph%1)-1;return sum(g*bp(y,a,b) for a,b,g in((120,420,1),(500,900,.7),(1200,1900,.25)))*env(len(t),.05,.15)
def chirp(f,d=.12,w=1.35,s=0):t=tt(d);u=t/d;fr=f*(1+(w-1)*np.sin(np.pi*u));return (np.sin(TAU*np.cumsum(fr)/SR)+.25*np.sin(2*TAU*np.cumsum(fr)/SR))*np.sin(np.pi*u)**.6
def loopn(x,f=1.):n=int(f*SR);o=x[:-n].copy();w=np.linspace(0,1,n);o[:n]=o[:n]*np.sqrt(w)+x[-n:]*np.sqrt(1-w);return o
def waves(d,s,per,lo,hi,floor):t=tt(d+1);a=noise(d+1,s);b=noise(d+1,(s,2));e=(.5-.5*np.cos(TAU*t/per))**2.2;return loopn(bp(a,lo,hi)*(floor+e)+lp(b,300)*(.5+.5*e)*.8)
def crick(d,s,f):
    x=z(d+1);r=rs(s)
    for k in range(3):
        t0=r.uniform(0,.5);fr=f*(1+.09*k)
        while t0<d:
            for j in range(3):t=tt(.035);x=put(x,np.sin(TAU*fr*t)*np.sin(np.pi*t/.035)*(.5-.13*k),t0+j*.05)[:int((d+1)*SR)]
            t0+=r.uniform(.55,.95)
    return loopn(x+bp(noise(d+1,(s,9)),200,900)*.05)
C5=72
S={ # group, name, two versions
'step_grass':('Footsteps','Grass',lambda:steps(lambda i:burst(.13,900,5200,34,i)*1.+.35*drum(110,70,.1,40,0)[:int(.13*SR)][:int(.13*SR)] if 0 else seq((0,burst(.13,900,5200,34,i),1),(0,drum(110,70,.1,40,0),.35))),lambda:steps(lambda i:seq((0,burst(.05,1500,7000,60,i),.8),(.045,burst(.11,700,3600,36,i+9),.9)))),
'step_sand':('Footsteps','Sand',lambda:steps(lambda i:burst(.2,1800,7500,20,i,.03)),lambda:steps(lambda i:seq((0,burst(.16,700,3000,24,i,.02),1),(.02,burst(.18,3000,9000,24,i+5,.03),.5)))),
'step_snow':('Footsteps','Snow',lambda:steps(lambda i:seq((0,crackle(.12,26,1400,5200,i,220),1),(0,burst(.16,500,1800,22,i),.6))),lambda:steps(lambda i:seq((0,crackle(.16,40,2600,8000,i,300),1),(0,drum(140,90,.12,30,.2),.4)))),
'step_wood':('Footsteps','Wood and docks',lambda:steps(lambda i:seq((0,drum(230+i%2*24,170,.14,30,.5,i),1),(0,block(420),.18))),lambda:steps(lambda i:seq((0,drum(170,120+i%2*14,.2,20,.35,i),1),(.01,burst(.05,1500,4500,70,i),.3)))),
'step_stone':('Footsteps','Stone',lambda:steps(lambda i:seq((0,burst(.05,1600,6000,80,i),1),(0,block(1250),.16),(0,drum(180,130,.07,50,.2),.5))),lambda:verb(steps(lambda i:seq((0,burst(.05,1100,4200,70,i),1),(0,drum(200,140,.08,46,.2),.7))),1.1,.30).mean(0)),
'chop':('Gathering','Chop a tree',lambda:seq((0,seq((0,block(520),.7),(0,burst(.09,700,4200,46,1),1),(0,drum(190,95,.16,26,.4),1)),1),(.5,seq((0,block(480),.7),(0,burst(.09,700,4200,46,2),1),(0,drum(180,90,.16,26,.4),1)),1),(.62,crackle(.5,16,700,3000,3,150),.5)),lambda:seq(*[(i*.34,seq((0,marimba(50+i*2,.2),.8),(0,burst(.06,900,5000,60,i),.7)),1) for i in range(3)])),
'mine':('Gathering','Break a rock',lambda:seq((0,anvil(),.35),(0,burst(.1,1200,7000,42,1),1),(.45,anvil(),.35),(.45,burst(.1,1200,7000,42,2),1),(.5,crackle(.45,22,900,5200,4,120),.7)),lambda:seq(*[(i*.34,seq((0,bell(79+i*3,.2),.22),(0,burst(.07,1500,8000,60,i),.8),(0,drum(210,120,.08,40,.2),.6)),1) for i in range(3)])),
'pick':('Gathering','Pick plants',lambda:seq((0,crackle(.22,20,1500,7000,1,170),.8),(.2,sweep(.09,420,880,16),.6),(.3,celesta(84,.2),.3)),lambda:seq((0,burst(.18,1200,6000,18,2,.04),.8),(.16,pluck(76,.1,.7),.5),(.24,pluck(83,.1,.7),.5))),
'build':('Building','Build something',lambda:seq(*[(t,seq((0,block(f),.6),(0,drum(200,120,.12,30,.4),1)),1) for t,f in((0,620),(.2,560),(.4,700),(.5,640))],(.75,chord(pluck,(60,64,67,72),.8),.9)),lambda:seq(*[(i*.13,marimba(m,.2),.6) for i,m in enumerate((55,60,64,67,72,76))],(.82,drum(150,60,.5,8,.4),.9),(.82,chord(bell,(72,76,79),.8),.35))),
'upgrade':('Building','Upgrade a building',lambda:seq((0,arp(brass,(60,64,67),.13,.14,.42),1),(.42,chord(brass,(60,64,67,72),.9,.24),1),(.42,taiko(),.5)),lambda:seq((0,whoosh(.7,300,5000,1),.35),(0,arp(celesta,(60,64,67,71,74,79,83,86),.075,.3,.45),1),(.62,chord(bell,(72,79,84),1,.3),1))),
'swing':('Fighting','Swing and hit',lambda:seq((0,whoosh(.26,500,3200,1),.9),(.2,burst(.12,600,5000,36,2),1),(.2,drum(210,80,.18,20,.5),1.1)),lambda:seq((0,whoosh(.22,900,6000,3),.8),(.18,anvil(),.42),(.18,burst(.08,2000,9000,50,4),.7),(.18,drum(170,90,.1,30,.3),.6))),
'bow':('Fighting','Bow shot',lambda:seq((0,pluck(43,.2,.35,.96),.9),(.01,whoosh(.32,2600,700,1),.6),(.36,drum(260,140,.1,34,.5),.9),(.36,block(700),.3)),lambda:seq((0,sweep(.12,700,240,18),.7),(0,whoosh(.4,4200,1200,2),.55),(.4,burst(.08,800,5000,50,3),.9))),
'magic':('Fighting','Magic',lambda:seq((0,sweep(.45,300,1500,2,.7),.35),(0,arp(bell,(79,84,88,91,96),.06,.3,.28),1),(.3,burst(.5,2000,9000,7,2),.35)),lambda:seq((0,chord(choir,(60,67,72),.35,.5),1),(.12,sweep(.5,1400,260,3),.4),(.15,whoosh(.55,600,4200,5),.5))),
'hurt':('Fighting','You get hurt',lambda:seq((0,sweep(.2,420,170,6),.8),(0,drum(160,60,.2,16,.5),1)),lambda:seq((0,reed(58,.09),.6),(.09,reed(53,.16),.6),(0,drum(140,70,.16,20,.4),.8))),
'poof':('Critters and pets','Beat a critter',lambda:seq((0,burst(.35,300,2600,12,1,.01),1),(0,sweep(.25,900,260,8),.5),(.22,arp(celesta,(79,84),.08,.2,.4),1)),lambda:seq((0,chirp(900,.12,.6),.7),(.1,burst(.3,500,4000,14,3),1),(.28,sweep(.08,500,1100,14),.7),(.38,sweep(.08,700,1500,14),.6))),
'eat':('Critters and pets','Eat',lambda:seq(*[(i*.22,crackle(.10,22,700,4200,i,150),1) for i in range(3)],(.75,sweep(.22,260,150,6),.6)),lambda:seq(*[(i*.2,seq((0,burst(.07,400,2000,44,i),1),(.02,sweep(.06,300,520,20),.5)),1) for i in range(3)],(.68,arp(pluck,(72,79),.09,.2,.4),1))),
'hatch':('Critters and pets','An egg hatches',lambda:seq((0,crackle(.1,8,1600,6000,1,200),.9),(.4,crackle(.12,12,1600,6000,2,200),.9),(.75,crackle(.3,40,1200,6500,3,160),1.1),(1.05,chirp(1500,.12),.5),(1.22,chirp(1900,.16),.5)),lambda:seq((0,block(1400),.4),(.3,block(1500),.4),(.55,crackle(.35,46,1000,6000,4,140),1),(.85,arp(celesta,(72,76,79,84,88),.07,.4,.5),1),(1.3,chirp(1700,.18),.45))),
'happy':('Critters and pets','Happy pet',lambda:seq((0,chirp(620,.16,1.5),.8),(.2,chirp(780,.22,1.6),.8)),lambda:seq(*[(i*.11,chirp(1100+i*160,.09,1.25),.6) for i in range(4)])),
'cast':('Fishing','Cast the line',lambda:seq((0,whoosh(.36,700,4200,1),.8),(.05,crackle(.45,30,2500,8000,2,500),.4),(.55,splash(.45,1),.9)),lambda:seq((0,sweep(.4,380,1300,2),.3),(0,whoosh(.4,1200,6000,2),.6),(.5,sweep(.12,620,200,14),.9),(.5,drops(.4,8,700,1600,3),.5))),
'bite':('Fishing','A fish bites',lambda:seq((0,sweep(.1,480,180,16),.9),(0,splash(.35,4),.6),(.16,bell(88,.2),.4),(.27,bell(88,.2),.4)),lambda:seq((0,drops(.25,7,300,700,5),1),(.1,reed(76,.07),.4),(.2,reed(83,.12),.4))),
'caught':('Fishing','You caught it',lambda:seq((0,splash(1.,6),.7),(.3,arp(marimba,(67,72,76,79),.1,.2,.7),1),(.72,chord(marimba,(72,76,84),.4,.5),1)),lambda:seq((0,splash(.8,7),.6),(.3,arp(brass,(67,67,72),.12,.1,.4),1),(.68,chord(brass,(64,67,72,76),.6,.24),1))),
'waves':('Sea and weather','Waves (loops)',lambda:waves(12,1,6,250,2600,.10),lambda:waves(12,2,4,500,4800,.18)),
'night':('Sea and weather','Night (loops)',lambda:crick(9,1,4300),lambda:np.r_[crick(9,2,3500)]*1.+0),
'wind':('Sea and weather','Wind (loops)',lambda:loopn(sum(bp(noise(11,i),f,f*1.7)*(.5+.5*np.sin(TAU*tt(11)*k/10+i))**2 for i,(f,k) in enumerate(((300,2),(520,3),(900,1),(1400,4))))),lambda:loopn(sum(bp(noise(11,i+9),f,f*1.12,1)*(.5+.5*np.sin(TAU*tt(11)*k/10+i*2))**2 for i,(f,k) in enumerate(((420,2),(640,3),(980,2)))))),
'horn':('Sea and weather','Ship horn',lambda:chord(brass,(43,50),1.2,.6),lambda:seq((0,bell(67,1),.7),(.5,bell(67,1),.7))),
'ram':('Sea and weather','Ships crash',lambda:seq((0,drum(120,45,.6,7,.9),1.3),(0,crackle(.5,40,400,2600,1,90),1),(.05,splash(1.1,8),.6)),lambda:seq((0,taiko(),1.2),(0,burst(.35,300,2400,12,2),1),(.08,crackle(.7,26,500,3000,3,70),.9))),
'roar':('Sea and weather','Leviathan roar',lambda:verb(seq((0,growl(2.,58,1),1),(.1,growl(1.7,87,2),.5),(0,gong(),.3)),2.8,.5,3000).mean(0),lambda:verb(seq((0,sweep(1.9,150,62,.4,.6),.8),(0,growl(2.1,43,3),1),(.3,chord(choir,(34,35,41),1.3,.5),.6)),3.2,.6,2400).mean(0)),
'tap':('Buttons and rewards','Button tap',lambda:sweep(.05,700,1100,40),lambda:seq((0,block(1050),.6),(0,burst(.02,2000,8000,200,1),.4))),
'credits':('Buttons and rewards','Earn credits',lambda:arp(lambda m,d:bell(m,d,1.5),(88,95),.07,.2,.5),lambda:seq(*[(i*.055,seq((0,bell(91+(i*5)%7,.1,1.8),.35),(0,burst(.02,4000,11000,160,i),.3)),1) for i in range(6)])),
'message':('Buttons and rewards','New message',lambda:arp(celesta,(76,81),.11,.2,.6),lambda:seq((0,sweep(.07,520,780,14),.8),(.1,sweep(.09,780,1170,12),.8))),
'xp':('Buttons and rewards','Earn XP',lambda:seq((0,sweep(.16,660,1320,6),.45),(.03,celesta(91,.1),.35)),lambda:arp(pluck,(79,84,91),.045,.1,.5)),
'level':('Buttons and rewards','New rank',lambda:verb(seq((0,arp(brass,(60,60,60,64,67),.13,.11,.42),1),(.66,chord(brass,(60,64,67,72,76),1.4,.22),1.1),(.66,gong(),.35),(0,snare(),.3),(.13,snare(),.3),(.26,snare(),.35),(.39,snare(),.4),(.52,snare(),.5)),1.8,.3).mean(0),lambda:verb(seq((0,whoosh(1.,250,7000,2),.35),(0,arp(celesta,(60,64,67,72,76,79,84,88,91),.09,.4,.45),1),(.82,chord(choir,(60,67,72,76),1.4,.5),1),(.82,chord(bell,(84,88,91),1,.28),1)),2.4,.4).mean(0)),
}
LOOP={'waves','night','wind'}
def job(a):
    k,v=a;x=np.asarray(S[k][2+v](),float)
    if k in LOOP:x=x*(.085/np.sqrt((x**2).mean()))
    else:
        x=x*env(len(x),.001,.03)
        w=int(.05*SR);e=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same')).max();x=x*(.24/e)
    m=abs(x).max();x=np.tanh(x*1.1)/1.1 if m>.8 else x;x=x*min(1,.9/abs(x).max());f=f'out/s-{k}-{"ab"[v]}.mp3';mp3(x,f,'64k');return k,v,round(len(x)/SR,2),round(float(abs(x).max()),2),bool(np.isfinite(x).all()),os.path.getsize(f)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as P:R=P.map(job,[(k,v) for k in S for v in(0,1)])
    for r in R:print(*r)
    print(len(S),'sounds',sum(r[-1] for r in R)//1024,'KB')
