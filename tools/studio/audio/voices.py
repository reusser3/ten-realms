"""Made-up talk for the characters: python3 voices.py <piper model.onnx> <output folder>
Uses the LibriTTS voice of Piper (voice-en-us-libritts-high, trained on LibriTTS, CC BY 4.0: credit it in assets/CREDITS.md).
Needs: pip install piper-tts scipy, and ffmpeg. It speaks invented words, so it sounds like people without being a language."""
import sys,json,base64,subprocess,numpy as np
from scipy.signal import resample_poly,butter,sosfiltfilt
# id: name, speaker, pitch and speed change (1 is untouched), length before that change
VOICES=dict(deep=('Deep',90,1.0,.98),warm=('Warm',540,1.0,.95),young=('Young',245,1.0,.92),calm=('Calm',590,1.0,.98),bright=('Bright',60,1.0,.92),kid=('Kid',265,1.26,1.18),giant=('Giant',605,.80,.80),tiny=('Tiny',65,1.52,1.38),parrot=('Parrot',650,1.66,1.15))
SAY=dict(short=['Bolu!','Heya!','Nami.','Oota.'],mid=['Bolu kimina.','Tovay sima landoo.','Minna rovi tah.','Sho lemi pano.','Kala voo ribena.'],long=['Bolu kimina tovay, sima landoo.','Rovi panna lemi, sho tiku balana.','Minna voo kala, reeb a dova nimi soo.','Tala bimi oro, vay lunda keeno.'],ask=['Bolu nami?','Tovay lemi sora?','Sima landoo kee, rovi panna?'],wow=['Heya, bolu!','Woo, tiku tiku!','Oh, landoo!'])
def run(model,out):
    from piper import PiperVoice,SynthesisConfig
    V=PiperVoice.load(model);SR=V.config.sample_rate;info={}
    for k,(name,spk,rate,ln) in VOICES.items():
        D={}
        for g,L in SAY.items():
            D[g]=[]
            for t in L:
                a=np.concatenate([c.audio_float_array for c in V.synthesize(t,SynthesisConfig(speaker_id=spk,length_scale=ln,noise_scale=.6,noise_w_scale=.8))]).astype(float)
                if rate!=1:a=resample_poly(a,100,int(round(100*rate)))
                a=sosfiltfilt(butter(2,70,'high',fs=SR,output='sos'),a);e=np.sqrt(np.convolve(a*a,np.ones(400)/400,'same'));i=np.where(e>e.max()*.035)[0];a=a[max(0,i[0]-300):i[-1]+900]
                r=np.sqrt((a[e[max(0,i[0]-300):i[-1]+900]>e.max()*.2]**2).mean());a=a*.13/r;m=abs(a).max();a=np.tanh(a*1.0)/1. if m>.9 else a;n=220;a[:n]*=np.linspace(0,1,n);a[-n*3:]*=np.linspace(1,0,n*3)
                p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','56k','-f','mp3','-'],input=a.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
                D[g].append([round(len(a)/SR,2),base64.b64encode(p).decode()]);info.setdefault(k,[]).append((len(a)/SR,abs(a).max()))
        json.dump(D,open(f'{out}/voice-{k}.json','w'),separators=(',',':'))
    for k,v in info.items():print(k,'seconds',[round(x[0],1) for x in v],'peak',round(max(x[1] for x in v),2))
if __name__=='__main__':run(*sys.argv[1:3])
