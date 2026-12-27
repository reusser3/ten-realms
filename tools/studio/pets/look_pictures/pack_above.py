'''Packs the pictures of above.js for the square mini map: page/data/look-above-*.webp (from straight above), look-lean-*.webp (from the front) and the plants in look-map.json.
Run in the folder that holds cap/, after map.js and above.js for all realms and the world.'''
import json,os
from PIL import Image,ImageEnhance
K=['mushroom','greek','china','jungle','desert','viking','pirate','volcano','sky','sea','world'];D=os.path.dirname(os.path.abspath(__file__))+'/../page/data/'
M=json.load(open(D+'look-map.json'));M['flora']=[];n=0
for i,k in enumerate(K):
    for v in('above','lean'):
        o=D+f'look-{v}-{k}.webp';ImageEnhance.Contrast(ImageEnhance.Color(Image.open(f'cap/{v}-{i if i<10 else "world"}.png').convert('RGB')).enhance(1.22)).enhance(1.1).save(o,quality=82,method=5);n+=os.path.getsize(o)
    if i>9:continue
    J=json.load(open(f'cap/above-{i}.json'));A=Image.open(f'cap/above-{i}.png').convert('RGB');L=[]
    for q,x,z,s in J['stand']:
        r=(J['kinds'][q][1] or 0)*s;r=max(.12,min(.8,r*1.5));X=512+x*1.6*16;Y=512+z*1.6*16;w=max(2,int(r*12));c=A.crop((int(X-w),int(Y-w),int(X+w),int(Y+w))).resize((1,1),Image.BOX).getpixel((0,0));L.append([x,z,round(r,2),'#%02x%02x%02x'%c])
    M['flora'].append(L)
json.dump(M,open(D+'look-map.json','w'),separators=(',',':'));print(n/1e6,[len(f) for f in M['flora']],os.path.getsize(D+'look-map.json'))
