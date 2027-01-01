"""Puts the heroic pets into the game: python3 tools/studio/pets/upgrade/pack_game.py [folder with ready made ones]   (from anywhere; needs numpy, scikit-image and fast-simplification)
Without a folder it sculpts all ten first. Writes assets/pets/heroic: one file for every pet and age, and index.json with
  pets    for each pet and age: colors, bones, size, seat, and k: how much smaller the game draws it, so that its back is as high as it was with the first pets
  colors  the other four colors of every pet. The color names come from ../colors.json; the shades that only the heroic pets have are worked out here from the color they belong to"""
import json,os,sys,shutil,subprocess,tempfile,hashlib,colorsys
HERE=os.path.dirname(os.path.abspath(__file__));A=os.path.join(HERE,'..','..','..','..','assets','pets');OUT=os.path.join(A,'heroic');src=sys.argv[1] if len(sys.argv)>1 else None
if not src:
    src=tempfile.mkdtemp()
    for a in('griffin','dragon','toucan','snail','scorpion','beasts','parrot','manta','seahorse'):subprocess.check_call([sys.executable,os.path.join(HERE,a+'.py'),src]+(['heroic'] if a=='griffin' else []))
NEW=json.load(open(src+'/pets.json'));OLD=json.load(open(A+'/index.json'));os.makedirs(OUT,exist_ok=True)
# which color a shade belongs to
OF=dict(snail='Main:Dark,Light,Belly Shell:Plate,Plate2,Shell3 Cap:Cap2',griffin='Main:Light,Dark,Cream,Lid,Inner Feather:Tip,Horn',dragon='Main:Light,Dark,Lid Belly:Belly2 Mane:Mane2 Gold:Horn2,Claw',toucan='Main:Main2 Bib:Bib2 Wing:Wing2 Ring:Lid',scorpion='Main:Dark,Lid Plate:Plate2 Leg:Leg2',
    mammoth='Main:Dark,Lid Fur:Fur2,Fur3',parrot='Main:Main2 Gold:Gold2 Blue:Blue2',rhino='Main:Dark Plate:Plate2,Edge,Lid,Horn,Nail Lava:Inner Fire:Core',manta='Main:Dark,Lid,Light Tip:Mouth',seahorse='Main:Light,Lid,Dark Fin:Fin2,Fin3')
hls=lambda h:colorsys.rgb_to_hls(*(int(h[i:i+2],16)/255 for i in(1,3,5)))
def shade(part,base,to):   # as much lighter, darker or duller than `to` as `part` is than `base`
    (h,l,s),(H,L,S),(a,b,c)=hls(part),hls(base),hls(to);l2=b*l/L if l<L else b+(1-b)*(l-L)/(1-L);dh=((h-H+.5)%1-.5)*.5;return '#%02x%02x%02x'%tuple(round(255*x) for x in colorsys.hls_to_rgb((a+dh)%1,l2,min(1,c*min(1.4,max(.4,s/max(S,.05))))))
pets,colors,sig={},{},hashlib.md5()
for f in OLD['files']:
    i=f['id'];g=NEW[i];pal=dict(zip(g['slots'],g['pal']));pets[i]={};of={p:g_ for q in OF[i].split() for g_,b in[q.split(':')] for p in b.split(',')}
    for a in('baby','teen','grown'):
        n=i if a=='grown' else i+'-'+a;d=dict(NEW[n]);old=next(q for q in f['list'] if q['id']==a);d.pop('id');d['k']=round(old['seat'][0]/d['seat'][0],4);pets[i][a]=d;shutil.copy(f'{src}/{n}.bin',f'{OUT}/{i}-{a}.bin');sig.update(open(f'{src}/{n}.bin','rb').read())
    colors[i]=[]
    for name,c in OLD['colors'][i]:t=dict(c);t.update({p:shade(pal[p],pal[b],c[b]) for p,b in of.items() if b in c and p not in c and p in pal});colors[i].append(t)
json.dump(dict(v=sig.hexdigest()[:8],pets=pets,colors=colors),open(OUT+'/index.json','w'),separators=(',',':'));print(sum(os.path.getsize(OUT+'/'+x) for x in os.listdir(OUT))//1024,'KB',{i:[p[a]['k'] for a in p] for i,p in pets.items()})
