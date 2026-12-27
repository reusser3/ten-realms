"""Packs the new shops for the preview page: python3 pack_shops.py <realm> <folder>. Run it after build_<realm>_shops.py and rooms_<realm>_shops.py, in the folder that has beans/.
The files are laid out as in assets/homes (see pack_homes.py), so the game can read them too."""
import sys,os,json,base64,numpy as np
realm,OUTDIR=sys.argv[1],sys.argv[2];HERE=os.path.dirname(os.path.abspath(__file__));src=open(os.path.join(HERE,'pack_homes.py')).read();e={'__file__':os.path.join(HERE,'pack_homes.py')};a=sys.argv;sys.argv=['x'];import tempfile
head=src[:src.index("if __name__=='__main__'")].replace("os.path.join(HERE,'../../assets/homes')","'"+tempfile.mkdtemp()+"'");exec(head,e);sys.argv=a;read,gentle,File=e['read'],e['gentle'],e['File']
SHARP=(17000,21000,26000);ROOM=38000
def put(name,L):   # several models in one file. The numbers are stored as differences and zipped, about a third of the size
    out=b'';R=[]
    for M in L:
        p,m,k,_,_,I=M;o=np.lexsort((p[:,2],p[:,1]//512,p[:,0]//512,k));inv=np.empty(len(o),int);inv[o]=np.arange(len(o));p,m,k,I=p[o].astype(np.int16),m[o].astype(np.int8),k[o].astype(np.uint8),inv[I]
        r=np.argmin(I,1);I=np.stack([I[np.arange(len(I)),(r+j)%3] for j in range(3)],1);I=I[np.argsort(I[:,0],kind='stable')];q=np.stack([np.diff(I[:,0],prepend=0),I[:,1]-I[:,0],I[:,2]-I[:,0]],1).astype(np.int32)&0xffff;q=q.astype(np.uint16);d=np.diff(p.astype(np.int32),axis=0,prepend=np.zeros((1,3),np.int32)).astype(np.int32)&0xffff;d=d.astype(np.uint16);e=np.diff(m.astype(np.int16),axis=0,prepend=np.zeros((1,3),np.int16)).astype(np.int16)&0xff
        by=lambda a:np.concatenate([(a&255).astype(np.uint8).T.ravel(),(a>>8).astype(np.uint8).T.ravel()]).tobytes()
        R.append([len(out),len(p),len(I)]);out+=by(q)+by(d)+e.astype(np.uint8).T.tobytes()+k.tobytes()
    import gzip;open(os.path.join(OUTDIR,name+'.bin'),'wb').write(gzip.compress(out,9,mtime=0));return R
def blocked(M,y0,y1):   # 64 x 64 squares of .05: 1 = something stands here
    p,_,_,_,_,I=M;P=p/32767*1.6;A,B,C=P[I[:,0]],P[I[:,1]],P[I[:,2]];g=np.zeros((64,64),bool)
    for i in range(13):
        for j in range(13-i):q=A*(1-(i+j)/12)+B*(i/12)+C*(j/12);q=q[(q[:,1]>y0)&(q[:,1]<y1)];g[np.clip(np.floor(q[:,2]/.05+32).astype(int),0,63),np.clip(np.floor(q[:,0]/.05+32).astype(int),0,63)]=True
    return g
bits=lambda g:base64.b64encode(np.packbits(g,axis=1,bitorder='little').tobytes()).decode()
def inside(P,x,z):
    c=False
    for (a,b),(q,w) in zip(P,P[-1:]+P[:-1]):
        if (b>z)!=(w>z) and x<(q-a)*(z-b)/(w-b)+a:c=not c
    return c
if __name__=='__main__':
    from collections import deque
    B=json.load(open(f'beans/shops-{realm}.json'));R={r['id']:r for r in json.load(open(f'beans/shoprooms-{realm}.json'))};O=[]
    for b in B:
        r=R[b['id']];X,Y,L=[],[],[]
        for l in range(3):
            M=gentle(read(b['meshes'][l]),SHARP[l]);Q=gentle(read(r['meshes'][l]),ROOM);X.append(M);Y.append(Q);g=blocked(Q,.03,.30);out=r['plan']['outline'];mid=lambda i:(i-31.5)*.05
            ok=np.array([[not g[j,i] and inside(out,mid(i),mid(j)) for i in range(64)] for j in range(64)]);fr=max(p[1] for p in out);s=(int((fr-.16)/.05+32),32);D=deque([s]);seen={s}
            while D:
                j,i=D.popleft()
                for dj,di in((0,1),(1,0),(0,-1),(-1,0)):
                    q=(j+dj,i+di)
                    if q not in seen and 0<=q[0]<64 and 0<=q[1]<64 and ok[q]:seen.add(q);D.append(q)
            near=min(mid(j) for j,i in seen if abs(mid(i))<.45);P=M[0]/32767*1.6;bad='' if near<.05 else '  <-- CANNOT REACH THE COUNTER'
            L.append(dict(o=dict(c=[b['colors'].get(k,'#888888') for k in b['meshes'][l]['slots']],s=b['meshes'][l]['slots'],g=bits(blocked(M,.03,.17)),h=round(float(P[:,1].max()),2)),i=dict(c=[r['colors'].get(k,'#888888') for k in r['meshes'][l]['slots']],s=r['meshes'][l]['slots'],g=bits(g))))
            print(realm,b['id'],l+1,'out',len(M[5]),'in',len(Q[5]),'floor %.0f%%'%(100*len(seen)/ok.sum()),'counter z %.2f'%near+bad,flush=True)
        W=read(r['crew'][0]);c=r['crewc'][0];k=dict(c=[c.get(q,'#888888') for q in r['crew'][0]['slots']],s=['']*len(r['crew'][0]['slots']))
        for q,m in zip(L,put(f"{realm}-{b['id']}",X)):q['o']['m']=m
        Z=put(f"{realm}-{b['id']}-in",Y+[W])
        for q,m in zip(L,Z):q['i']['m']=m
        k['m']=Z[3];O.append(dict(id=b['id'],name=b['name'],about=b['about'],outline=r['plan']['outline'],cut=r['plan']['cut'],crew=k,levels=L))
    from ship import crew
    cm,cc=crew([(realm,'starter','Quiff','Happy','#f0b58c','#5a2f1a',0,0,0,0,1.0)]);json.dump(dict(shops=O,me=dict(m=put(realm+'-me',[read(cm)])[0],c=[cc[k] for k in cm['slots']],s=['']*len(cc))),open(os.path.join(OUTDIR,realm+'.json'),'w'),separators=(',',':'))
