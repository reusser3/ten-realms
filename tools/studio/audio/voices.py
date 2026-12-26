"""Made-up talk for the characters: python3 voices.py <piper model.onnx> <output folder>
Uses the LibriTTS voice of Piper (voice-en-us-libritts-high, trained on LibriTTS, CC BY 4.0: credit it in assets/CREDITS.md).
Needs: pip install piper-tts scipy, and ffmpeg. It speaks invented words, so it sounds like people without being a language."""
import sys,json,base64,subprocess,numpy as np
from scipy.signal import resample_poly,butter,sosfiltfilt
# id: name, speaker, pitch (1 is untouched), how much quicker than normal speech, kind of words
VOICES=dict(gruff=('Gruff',540,1.38,1.30,'mum'),button=('Button',245,1.52,1.42,'bub'),bubble=('Bubble',590,1.48,1.45,'bub'),mochi=('Mochi',650,1.56,1.38,'mum'),pip=('Pip',60,1.58,1.55,'pip'),peep=('Peep',65,1.80,1.60,'pip'),giggle=('Giggle',745,1.72,1.70,'gig'),squeak=('Squeak',265,2.05,1.65,'pip'),parrot=('Parrot',285,1.95,1.45,'par'))
W=dict(
 bub=dict(short=['Bobu!','Bibi!','Dubu.','Yaba.'],mid=['Bobu dibi doo.','Yaba dubu bee.','Dibi dabi bobu.','Bilu bola dee.','Dodo bibi yaba.'],long=['Bobu dibi doo, yaba lili bee.','Dibi dabi bobu dee, bola yaya doo.','Yaba dubu bibi loo, dabi dobu yay.','Bilu bola bobu dee, dubu yaba lee.'],ask=['Bobu?','Dibi yaba doo?','Bola bibi dubu, yaba lee?'],wow=['Yaya, bobu!','Bibi, bibi!','Woo, dabi doo!']),
 mum=dict(short=['Momo!','Nuna!','Mimu.','Yomo.'],mid=['Momo nami noo.','Yomo mimi na.','Nuna momo lee.','Mimu lomo na.','Nana yumi mo.'],long=['Momo nami noo, yomo lulu ma.','Nuna mimi yomo na, lomo nana moo.','Yomo mimu nana lee, momo yumi na.','Mimi nomo luna moo, yaya nami no.'],ask=['Momo?','Nami yomo na?','Lomo mimi nuna, yumi ma?'],wow=['Yay, momo!','Nana, nana!','Woo, nami moo!']),
 pip=dict(short=['Pipi!','Tiki!','Pippo.','Kiki.'],mid=['Pipi tiki too.','Tiku pippo pay.','Kiki tipi ta.','Pika tibi po.','Tipi kipi pa.'],long=['Pipi tiki too, kipi tibi pa.','Tiku pippo kiki tee, pipi taki po.','Kiki tipi pika too, teppo kiku pay.','Pika tibi tiki pa, kipi pippo tee.'],ask=['Pipi?','Tiki pippo tee?','Kipi pika tibi, tiku pay?'],wow=['Tiki, tiki!','Yay, pipi!','Wee, pika too!']),
 gig=dict(short=['Heehee!','Lala!','Lulu.','Yaya.'],mid=['Heehee lala loo.','Lulu hoho lay.','Lala heehee ya.','Hoho yaya loo.','Yaya lulu lee.'],long=['Heehee lala loo, yaya hoho lay.','Lulu heehee lala ya, hoho yaya lee.','Hoho lala lulu loo, heehee yaya la.','Yaya heehee lulu lay, lala hoho loo.'],ask=['Lala?','Lulu hoho ya?','Heehee lala lulu, yaya lee?'],wow=['Heehee, lala!','Haha, heehee!','Yay, lulu loo!']),
 par=dict(short=['Rawka!','Kraa!','Awk.','Raka.'],mid=['Rawka raka kraa.','Karka rawki ra.','Raki kraka awk.','Kraa rawka ree.','Awka raki kaa.'],long=['Rawka raka kraa, karka rawki ree.','Raki kraka rawka ra, awka karka ree.','Kraa rawka raki kaa, raka kraki ra.','Awka raki rawka kree, kraka raka raa.'],ask=['Rawka?','Raki kraa ree?','Karka rawka raki, kraa?'],wow=['Kraa, kraa!','Awk, rawka!','Raa, raka kree!']))
def run(model,out):
    from piper import PiperVoice,SynthesisConfig
    V=PiperVoice.load(model);SR=V.config.sample_rate;info={}
    for k,(name,spk,rate,quick,kind) in VOICES.items():
        ln=rate/quick
        D={}
        for g,L in W[kind].items():
            D[g]=[]
            for t in L:
                a=np.concatenate([c.audio_float_array for c in V.synthesize(t,SynthesisConfig(speaker_id=spk,length_scale=ln,noise_scale=.75,noise_w_scale=.6))]).astype(float)
                if rate!=1:a=resample_poly(a,100,int(round(100*rate)))
                a=sosfiltfilt(butter(2,70,'high',fs=SR,output='sos'),a);e=np.sqrt(np.convolve(a*a,np.ones(400)/400,'same'));i=np.where(e>e.max()*.035)[0];a=a[max(0,i[0]-300):i[-1]+900]
                r=np.sqrt((a[e[max(0,i[0]-300):i[-1]+900]>e.max()*.2]**2).mean());a=a*.13/r;m=abs(a).max();a=np.tanh(a*1.0)/1. if m>.9 else a;n=220;a[:n]*=np.linspace(0,1,n);a[-n*3:]*=np.linspace(1,0,n*3)
                p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','56k','-f','mp3','-'],input=a.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
                D[g].append([round(len(a)/SR,2),base64.b64encode(p).decode()]);info.setdefault(k,[]).append((len(a)/SR,abs(a).max()))
        json.dump(D,open(f'{out}/voice-{k}.json','w'),separators=(',',':'))
    for k,v in info.items():print(k,'seconds',[round(x[0],1) for x in v],'peak',round(max(x[1] for x in v),2))
if __name__=='__main__':run(*sys.argv[1:3])
