'''Makes page/data/look-*. In an empty folder, run after icons.js, islands.js (twice, also with ph-) and rooms.js for every realm, style 1 to 3 and view 10 to 12.
look-card-1 to 3 are cut from the page itself: open a sale card in each style at 1366 x 1080, crop to 1.6 : 1.'''
import json,base64,io,glob,os
from PIL import Image
K=['mushroom','greek','china','jungle','desert','viking','pirate','volcano','sky','sea'];P=os.path.dirname(os.path.abspath(__file__));D=P+'/../page/data/';GAME=os.environ.get('GAME',P+'/../../../..')
J=json.load(open('icons.json'))
def tidy(b,n,q=86):
    m=Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA');m=m.crop(m.getchannel('A').point(lambda a:255*(a>8)).getbbox());s=max(m.size);o=Image.new('RGBA',(s,s));o.paste(m,((s-m.width)//2,(s-m.height)//2));o=o.resize((n,n),3);f=io.BytesIO();o.save(f,'WEBP',quality=q);return base64.b64encode(f.getvalue()).decode()
I={k:tidy(v,144) for k,v in J.items() if not k.startswith('item-') and k!='err'}
for r in ['wood','stone','bronze','silver','gold','levi']:I['rank-'+r]=tidy(base64.b64encode(open(GAME+f'/assets/rank/{r}.png','rb').read()).decode(),144)
json.dump(I,open(D+'look-icons.json','w'))
for r,k in enumerate(K):
    json.dump([tidy(J[f'item-{k}-{i}'],160) for i in range(8)],open(D+f'look-{k}.json','w'))
    for t in('day','night'):
        Image.open(f'cap/{r}-{t}.png').convert('RGB').save(D+f'look-{k}-{t}.webp',quality=74)
        Image.open(f'cap/ph-{r}-{t}.png').convert('RGB').resize((585,1140),3).save(D+f'look-{k}-{t}-phone.webp',quality=70)
    for s in(1,2,3):
        S=Image.new('RGB',(640,1200))  # clothes left, clothes right, ships, below each other
        for n,q in enumerate((10,11,12)):S.paste(Image.open(f'shots/s-{r}_{s}_{s}_{q}.jpg').convert('RGB').resize((640,400),3),(0,n*400))
        S.save(D+f'look-{k}-{s}.webp',quality=72)
f=glob.glob(D+'look-*');print(len(f),sum(map(os.path.getsize,f))/1e6,max(map(os.path.getsize,f)))
