"""python3 pack_page.py: puts the sounds and voices where the ideas page looks for them (../pets/page/data)."""
import base64,json,glob,os,shutil
H=os.path.dirname(os.path.abspath(__file__));O=H+'/out/';P=H+'/../pets/page/data/';os.makedirs(P,exist_ok=True);b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
names=lambda p:sorted({os.path.basename(f)[2:-6] for f in glob.glob(O+p+'-*')})
json.dump({k:{v:b(f'{O}s-{k}-{v}.mp3') for v in 'ab'} for k in names('s')},open(P+'sfx.json','w'))
for k in names('m'):json.dump({v:b(f'{O}m-{k}-{v}.mp3') for v in 'ab'},open(P+f'music-{k}.json','w'))
for f in glob.glob(H+'/voices/*.json'):shutil.copy(f,P)
print(len(names('s')),'sounds',len(names('m')),'tunes',len(glob.glob(H+'/voices/*.json')),'voices')
