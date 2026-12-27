"""Packs the Lantern market (trade.py) and the ten special goods (goods.py) into assets/homes for the game. Run it in the folder with bean.py, weapons.py and beans/, after pack_homes.py: python3 pack_market.py
The boats and the people of the studio model are left out: in the game the players and their ships are there."""
import os,sys,json,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));GAME=os.environ.get('GAME','/home/claude/ten-realms');OUT=GAME+'/assets/homes'
P0=os.path.join(GAME,'tools/studio/pack.py');e={'__file__':P0};s=open(P0).read();exec(s[:s.index('class File')],e);read,thin=e['read'],e['thin']
import bean,trade
trade.person=trade.boat=lambda b,k:None
def put(name,Ms):
    b=b'';R=[]
    for p,m,sl,_,_,I in Ms:
        b+=b'\0'*(-len(b)%4);R.append([len(b),len(p),len(I)]);b+=I.astype(np.uint16).tobytes()+p.astype(np.int16).tobytes()+m.tobytes()+sl.tobytes()
    open(f'{OUT}/{name}.bin','wb').write(b);print(name,R,len(b)//1024,'KB');return R
bean.LIMIT=60000;d=trade.market().save();M=read(d);v=M[0]/32767*1.6;print(d['t'],v.min(0).round(2),v.max(0).round(2))
J=json.load(open(OUT+'/index.json'));S=J['shared'];C={k:c for k,c in trade.BASE.items() if k in d['slots']};hi,lo=put('market',[thin(M,38000),thin(M,6000)]);S['market']=dict(s=d['slots'],size=1,colors=C,b=hi);S['marketlow']=dict(s=d['slots'],size=1,colors=C,b=lo,f='market')
G=json.load(open('beans/goods.json'));R=put('goods',[thin(read(g['mesh']),1500) for g in G])
for g,r in zip(G,R):q=read(g['mesh'])[0]/32767*1.6;S['good-'+g['realm']]=dict(s=g['mesh']['slots'],size=1,colors=g['colors'],b=r,f='goods',o=[round(float(q[:,0].min()+q[:,0].max())/2,3),round(float(q[:,1].min()),3),round(float(q[:,2].min()+q[:,2].max())/2,3)],w=round(float((q.max(0)-q.min(0)).max()),3))
import hashlib;J['v']=hashlib.md5((J['v']+'market').encode()).hexdigest()[:8];json.dump(J,open(OUT+'/index.json','w'),separators=(',',':'))
