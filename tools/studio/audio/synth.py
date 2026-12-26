"""Makes all the music and sounds of Ten Realms from nothing: no recordings, no samples of other people. python3 synth.py -> out/"""
import numpy as np,json,base64,subprocess,os,sys,zlib
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=44100;TAU=2*np.pi
def rs(s):return np.random.RandomState(zlib.crc32(str(s).encode())%2**31)
def tt(d):return np.arange(int(d*SR))/SR
def env(n,a=.005,r=.05):
    e=np.ones(n);A=min(n//2,max(1,int(a*SR)));R=min(n//2,max(1,int(r*SR)));e[:A]=np.linspace(0,1,A)**.7;e[-R:]*=np.linspace(1,0,R)**1.4;return e
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[max(20,lo),min(hi,SR*.48)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,min(f,SR*.48),'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def noise(d,s=0):return rs(s).uniform(-1,1,int(d*SR))
hz=lambda m:440*2**((m-69)/12)
# ---- instruments: midi note, length in seconds -> sound
def pluck(m,d,br=.5,dec=.996,seed=0):
    """A plucked string: a short noise that runs around a loop as long as one wave"""
    f=hz(m);D=SR/f-.5;N=int(D);fr=D-N;n=int((d+1.6)*SR);x=np.zeros(n);k=.75-.7*br;b=lfilter([1-k],[1,-k],rs((m,seed)).uniform(-1,1,N));x[:N]=b-b.mean();g=dec**(110/f*.6);a=np.zeros(N+3);a[0]=1;a[N]=-g*.5*(1-fr);a[N+1]=-g*.5;a[N+2]=-g*.5*fr;y=lfilter([1],a,x);y/=abs(y).max()+1e-9;return y*env(n,.002,.5)
def marimba(m,d):
    t=tt(1.3);f=hz(m);return (np.sin(TAU*f*t)*np.exp(-t*5.5)+.35*np.sin(TAU*f*3.93*t)*np.exp(-t*14)+.10*np.sin(TAU*f*9.6*t)*np.exp(-t*30)+.10*lp(noise(1.3,m),900)*np.exp(-t*60))*env(len(t),.002,.1)
def bell(m,d,br=1):
    t=tt(2.6);f=hz(m);return sum(a*np.sin(TAU*f*r*t+p)*np.exp(-t*k) for r,a,k,p in((1,.8,1.7,0),(2.0,.42*br,2.6,1),(3.01,.26*br,4.2,2),(4.17,.14*br,6,.5),(5.43,.08*br,9,.2)))*env(len(t),.002,.4)
def celesta(m,d):
    t=tt(1.9);f=hz(m);return (np.sin(TAU*f*t)*np.exp(-t*2.6)+.30*np.sin(TAU*f*4*t)*np.exp(-t*7)+.08*np.sin(TAU*f*8*t)*np.exp(-t*18))*env(len(t),.002,.3)
def flute(m,d,air=.10,vib=5.2):
    t=tt(d+.12);f=hz(m);v=1+.006*np.sin(TAU*vib*t)*np.clip((t-.18)*4,0,1);ph=TAU*np.cumsum(f*v)/SR;e=env(len(t),.05,.12);return (np.sin(ph)+.22*np.sin(2*ph)+.10*np.sin(3*ph)+.03*np.sin(4*ph)+air*bp(noise(d+.12,m),f*.9,f*2.4)*2)*e*(1+.08*np.sin(TAU*vib*t))
def reed(m,d,det=.008,cut=2600):
    t=tt(d+.06);f=hz(m);y=0
    for q in(1,1+det,1-det):
        ph=(f*q*t)%1;y=y+(2*ph-1)+.6*np.where(ph<.5,1,-1)
    return lp(y/3,min(cut,f*9))*env(len(t),.025,.06)*(1+.06*np.sin(TAU*5.5*t))
def brass(m,d,b=1.):
    t=tt(d+.10);f=hz(m);A=np.clip(t/.09,0,1)*(.75+.25*np.exp(-t*3));return sum(np.sin(TAU*f*k*(t+.0004*np.sin(TAU*5*t)/k**.0*np.clip(t-.25,0,.4)))*(A**(1+k*.35*b))/k**(1.05) for k in range(1,12) if f*k<9000)*env(len(t),.03,.10)*.8
def strings(m,d,cut=1900):
    t=tt(d+.5);f=hz(m);r=rs(('st',m));y=sum(2*((f*q*t+r.rand())%1)-1 for q in(1,1.004,.996,1.008,.9925));return lp(y/5,cut+f*.8)*env(len(t),.16,.45)
def pad(m,d,cut=900):
    t=tt(d+1.);f=hz(m);r=rs(('pad',m));y=sum(2*((f*q*t+r.rand())%1)-1 for q in(1,1.006,.994,.5));return lp(y/4,cut*(1.),2)*env(len(t),.45,.95)
def choir(m,d,v=((620,80,1),(1050,100,.5),(2500,160,.12))):
    t=tt(d+.6);f=hz(m);r=rs(('ch',m));y=sum(2*((f*q*(t+.0006*np.sin(TAU*(4.6+i*.35)*t+i))+r.rand())%1)-1 for i,q in enumerate((1,1.005,.994)));return sum(g*bp(y,a-b,a+b) for a,b,g in v)*env(len(t),.28,.55)*1.6
def bass(m,d):
    t=tt(d+.12);f=hz(m);return (np.sin(TAU*f*t)+.42*np.sin(2*TAU*f*t)*np.exp(-t*3)+.16*np.sin(3*TAU*f*t)*np.exp(-t*6))*env(len(t),.008,.12)*np.exp(-t*.9)
# ---- drums
def drum(f0,f1,d,k=9,n=.2,seed=0):
    t=tt(d);f=f1+(f0-f1)*np.exp(-t*28);return (np.sin(TAU*np.cumsum(f)/SR)*np.exp(-t*k)+n*lp(noise(d,seed),2600)*np.exp(-t*45))*env(len(t),.001,.05)
kick=lambda:drum(120,48,.42,9,.12);tom=lambda f=110:drum(f*1.6,f,.5,8,.18);taiko=lambda:drum(105,58,1.1,4.2,.35)
def frame(hi=False):return drum(330 if hi else 150,260 if hi else 88,.35,16 if hi else 9,.5,hi)
def shaker(l=1.):t=tt(.09);return hp(noise(.09,'sh'),5200)*np.exp(-t*50)*.55*l*env(len(t),.008,.02)
def block(f=900):t=tt(.14);return (np.sin(TAU*f*t)+.5*np.sin(TAU*f*1.51*t))*np.exp(-t*46)
def anvil():t=tt(1.);return sum(a*np.sin(TAU*f*t)*np.exp(-t*k) for f,a,k in((1180,.5,7),(1893,.4,9),(2740,.35,11),(4120,.25,15),(5960,.15,22)))
def snare():t=tt(.22);return bp(noise(.22,'sn'),900,7000)*np.exp(-t*22)*.8+.4*np.sin(TAU*185*t)*np.exp(-t*30)
def clap():t=tt(.2);e=sum(np.where(t>o,np.exp(-(t-o)*70),0) for o in(0,.012,.025))+.4*np.exp(-t*24);return bp(noise(.2,'cl'),900,3200)*e*.6
def gong():t=tt(4);return sum(a*np.sin(TAU*f*t+i)*np.exp(-t*k)*np.clip(t*w,0,1) for i,(f,a,k,w) in enumerate(((92,.8,.8,90),(147,.5,1,60),(211,.4,1.3,20),(318,.35,1.7,9),(467,.25,2.2,6),(690,.15,2.8,5))))
# ---- room
_ir={}
def verb(x,sec=1.6,wet=.25,bright=5200):
    k=(sec,bright)
    if k not in _ir:
        t=tt(sec);_ir[k]=np.stack([lp(rs((c,'ir')).normal(size=len(t)),bright)*np.exp(-t*6.2/sec)*np.clip(t*90,0,1) for c in(0,1)]);_ir[k]/=np.sqrt((_ir[k]**2).sum(1,keepdims=True))
    if x.ndim==1:x=np.stack([x,x])
    y=np.stack([fftconvolve(x[c],_ir[k][c]) for c in(0,1)]);y[:,:x.shape[1]]*=wet;y[:,x.shape[1]:]*=wet;y[:,:x.shape[1]]+=x;return y
class Mix:
    def __init__(s,sec):s.n=int(sec*SR);s.b=np.zeros((2,s.n+SR*6))
    def add(s,x,t,g=1.,p=0.):
        i=int(t*SR);n=min(len(x),s.b.shape[1]-i)
        if n>0:a=(p+1)*np.pi/4;s.b[0,i:i+n]+=x[:n]*g*np.cos(a)*1.2;s.b[1,i:i+n]+=x[:n]*g*np.sin(a)*1.2
    def loop(s,sec=1.8,wet=.25,bright=5200):
        y=verb(s.b,sec,wet,bright);o=y[:,:s.n].copy();r=y[:,s.n:]
        while r.shape[1]:k=min(s.n,r.shape[1]);o[:,:k]+=r[:,:k];r=r[:,k:]   # the tail comes back in at the start, so it loops without a gap
        return o
def master(x,peak=.86,rms=.13):
    x=hp(x,32);x=x*(rms/(np.sqrt((x**2).mean())+1e-9));x=np.tanh(x*1.05);m=abs(x).max();return x*(peak/m) if m>peak else x
def mp3(x,name,br='96k'):
    x=np.atleast_2d(x);d=(np.clip(x,-1,1)*32767).astype('<i2').T.tobytes();subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac',str(len(x)),'-i','-','-b:a',br,name],input=d,check=True)
