"""Sculpts every piece and packs it for the preview: page/m/<island>.bin and m/index.json. A piece: triangles uint16, points int16 (32767 = 1.6), then normal int8 x3 and color slot per point."""
import json,os,sys,base64
from pieces import *
OUT=os.path.join(HERE,'page/m');os.makedirs(OUT,exist_ok=True)
IV=dict(Vine='#4c6b3c',Vine2='#6a8348',Stem='#4a4030',Hang='#7d8f6a',Hang2='#64775a',Glow='#ffc766',Gold='#7a5f3a',Brass='#7a5f3a',Iron='#4d5258',Rust='#94502f',Dark='#15131a',Rope='#a3946f')
C0={
'timber':dict(IV,Bark='#4d3f3a',Fir='#2f5548',Fir2='#3c6552',Leaf='#37553f',Leaf2='#466346',Dead='#6d625c',Moss='#74894e',Shelf='#cdb58c',Pale='#d5e6c8',Cut='#b39468',Wall='#6b5444',Wall2='#7d6450',Plank='#917658',Trim='#41332c',Roof='#4d5a4e',Roof2='#5d6857',Stone='#7f8580',Post='#584a41',Rail='#7d6a58',Rail2='#6c5a4b',Path='#8b8a80',Grass='#66804a',Dry='#a39b68'),
'quarry':dict(IV,Stone='#a9a79e',Stone2='#92938f',Stone3='#bab5a6',Moss='#7f8564',Dead='#7a7068',Wall='#74604f',Wall2='#86705c',Plank='#99805f',Trim='#54453a',Roof='#8b6a50',Roof2='#77604d',Post='#6b5a4b',Rail='#8f7b64',Rail2='#7d6a56',Path='#b5b0a2',Grass='#869055',Dry='#b8ab78'),
'farm':dict(IV,Wheat='#d9ab48',Wheat2='#c2954a',Stalk='#b39b58',Dead='#6e6058',Moss='#87904c',Wall='#8a7866',Wall2='#9c8a74',Plank='#ab977c',Trim='#54443a',Roof='#5d5450',Roof2='#6e635a',Barn='#7d4238',Barn2='#8c5040',Stone='#928c80',Cloth='#cfc4a8',Post='#6a594a',Rail='#927d66',Rail2='#7d6a56',Path='#a59a80',Grass='#8c8c4c',Dry='#bfa963'),
'crystal':dict(IV,Crys='#8d5cf0',Crys2='#5f7df0',Crys3='#c48af8',Rock='#5b5470',Rock2='#6d6484',Petri='#8b84a0',Wall='#5d5262',Wall2='#6f6271',Plank='#857685',Trim='#3e3646',Roof='#4a4766',Roof2='#5a5678',Roof3='#6b6488',Stone='#77718c',Moss='#6b8070',Vine='#4d6e62',Vine2='#67877a',Post='#5d5262',Rail='#7d6f7e',Rail2='#6c606e',Path='#8f89a4',Grass='#6d7f7c',Dry='#9a92a6',Wood='#6f6271'),
'iron':dict(IV,Rock='#5e4a46',Rock2='#6f564e',Ore='#c06a35',Ore2='#d98a4a',Dead='#574a47',Moss='#6f7648',Wall='#6b5444',Wall2='#7d6450',Plank='#8f745a',Trim='#40332e',Stone='#7b726e',Brick='#87513f',Brick2='#744538',Ash='#3a3638',Post='#5a4a42',Rail='#6f5b4c',Rail2='#5f4d42',Path='#857468',Grass='#7a7a4a',Dry='#a8915f')}
FEN=[('fence0',fence(0),1,3000),('fence1',fence(1),1,3000),('fence2',fence(2),1,3000)];PTH=[('path%d'%i,flag_(i),1,900) for i in range(4)];ALL=FEN+PTH+[('posts',posts,1,3000),('tuft',tuft,1,900)]
P={
'timber':ALL+[('fir1',firr(1,1.30,.10),1,3400),('fir2',firr(2,1.15,-.14),1,3400),('fir3',firr(5,1.42,.05),1,3400),('gnarl1',gnarl(3,.86),2,9000),('gnarl2',gnarl(8,.80),2,9000),('dead1',dead(2),1,3600),('dead2',dead(11,.85),1,3600),('log',log,1,3000),('stumpax',stumpax,1,3000),('stump',oldstump,1,1600),('fern',fern,1,2500),('pale',pale,1,1500),('mill',sawmill,1,30000)],
'quarry':ALL+[('blocks0',blocks(0),1,3400),('blocks1',blocks(1),1,3000),('blocks2',blocks(2),1,3600),('spire1',spire(3),2,4000),('spire2',spire(9),2,4000),('rubble0',rubble(0),1,1800),('rubble1',rubble(1),1,1800),('dead1',dead(5,.9),1,3600),('dead2',dead(14,.8,lean=.3),1,3600),('crane',crane,1,14000),('hut',hut,1,30000)],
'farm':ALL+[('wheat1',wheat(1),1,3000),('wheat2',wheat(2,12,.46,.6),1,3000),('wheat3',wheat(3,15,.58,.12),1,3400),('flat',flatwheat,1,2500),('sheaf',sheaf,1,4500),('dead1',dead(7,.86),1,3600),('dead2',dead(21,.9,lean=.25),1,3600),('mill',windmill,1,30000),('sails',sails,1,9000),('barn',barn,1,30000)],
'crystal':ALL+[('gem0',cluster(0),1,2500),('gem1',cluster(1),1,2500),('gem2',cluster(2),1,2500),('heart',heart,2,9000),('stree1',stonetree(4),1,4000),('stree2',stonetree(16,.85),1,4000),('slate0',slate(0),1,2200),('slate1',slate(1),1,2200),('hut',cutter,1,30000)],
'iron':ALL+[('ore0',ore(0),1,2600),('ore1',ore(1),1,2600),('spikes0',spikes(0),1,1500),('spikes1',spikes(1),1,1500),('dead1',dead(9,.80),1,3600),('dead2',dead(13,.8,lean=.3),1,3600),('rail0',rail(0),1,1500),('rail1',rail(1),1,1500),('rail2',rail(2),1,1500),('mine',mount,2,16000),('smelter',smelter,1,30000)]}
only=sys.argv[1:];idx=json.load(open(OUT+'/index.json')) if os.path.exists(OUT+'/index.json') else {}   # keeps the player figure and the islands that are not made again
for k,L in P.items():
    if only and k not in only:continue
    buf=b'';M={}
    for n,f,size,lim in L:
        bean.LIMIT=lim;b=f();m=b.save();D=lambda x,t:np.frombuffer(base64.b64decode(m[x]),t);bad=[s for s in m['slots'] if s not in C0[k]];top=max(v[:,1].max() for v,*_ in b.L);w=max(np.hypot(v[:,0],v[:,2]).max() for v,*_ in b.L);over=max(abs(v).max() for v,*_ in b.L)
        buf+=b'\0'*(-len(buf)%4);M[n]=dict(at=len(buf),v=len(D('s',np.uint8)),t=m['t'],size=size,slots=m['slots'],top=round(float(top)*size,3),w=round(float(w)*size,3));buf+=D('i',np.uint16).tobytes()+D('p',np.int16).tobytes()+D('m',np.int8).tobytes()+D('s',np.uint8).tobytes();print(k,n,m['t'],'top %.2f r %.2f'%(top,w),'MISSING '+str(bad) if bad else '','TOO BIG' if over>1.6 else '',flush=True)
    open(f'{OUT}/{k}.bin','wb').write(buf);idx[k]=dict(colors=C0[k],pieces=M);print(k,len(buf)//1024,'KB')
json.dump(idx,open(OUT+'/index.json','w'))
