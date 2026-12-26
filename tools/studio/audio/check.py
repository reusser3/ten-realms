from music import *
for m in(50,62,74,86):
    y=pluck(m,1.);y=y[4000:4000+32768]*np.hanning(32768);F=abs(np.fft.rfft(y,1<<20));f0=hz(m);k=np.arange(len(F))*SR/(1<<20);w=(k>f0*.94)&(k<f0*1.06);print('pluck',m,'cents off',round(1200*np.log2(k[w][F[w].argmax()]/f0),1))
for k,(root,sc,bpm,bpb,ch,ms) in T.items():
    N,b=mel(ms);want=len(ch)*bpb;pos=0;bars=[]
    bad=[]
    for t,d,l in N:
        c=ch[min(len(ch)-1,int(t//bpb))]
        if l>=1 and (t%bpb)%1==0:
            pc=(deg(sc,0,d))%12;cp=[deg(sc,0,x)%12 for x in CH(c)];h=[x for x in cp if (pc-x)%12==1 or ((pc-x)%12==11 and x!=cp[0])]
            if h:bad.append(f'bar{int(t//bpb)+1} beat{t%bpb:g} note{d} chord{c}')
    print(k,'beats',b,'want',want,'' if b==want else '<<<',bad)
