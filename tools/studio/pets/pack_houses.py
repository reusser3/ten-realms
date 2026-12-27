"""Splits the pet houses for the ideas page and makes their preview pictures: run ../pethouses.py and make.py first"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import sys,http.server,threading,functools,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.dirname(HERE)));threading.Thread(target=sv.serve_forever,daemon=True).start()
W,HH=430,430
open(HERE+'/bld.html','w').write('<body style="margin:0"><canvas id=c></canvas><script>'+open(HERE+'/../../../vendor/three.min.js').read()+'</script><script src="page/pets.js"></script><script>const W=%d,HH=%d;'%(W,HH)+'''
const T=THREE,Q=new T.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,alpha:true,preserveDrawingBuffer:true});Q.setSize(W,HH);Q.outputEncoding=T.sRGBEncoding;Q.toneMapping=T.ACESFilmicToneMapping;Q.shadowMap.enabled=true;const S=new T.Scene();const C=new T.PerspectiveCamera(28,W/HH,.05,60),sun=new T.DirectionalLight(Pets.hex('#ffe9c8'),2.6);sun.position.set(-1.6,3,2.4);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-1.2,right:1.2,top:1.2,bottom:-1.2});sun.shadow.normalBias=.01;S.add(sun,new T.HemisphereLight(Pets.hex('#dfeaf5'),Pets.hex('#8a7355'),1.05));const f=new T.Mesh(new T.CircleGeometry(9,48),new T.MeshStandardMaterial({color:Pets.hex('#a5c878'),roughness:1}));f.rotation.x=-Math.PI/2;f.position.y=-.02;f.receiveShadow=true;let g;
const un=(s,A)=>new A(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer);
function mk(d,c){const G=new T.Group(),p=un(d.p,Int16Array),n=un(d.m,Int8Array),ix=un(d.i,Uint16Array),s=un(d.s,Uint8Array);const pa=new T.BufferAttribute(new Float32Array(p).map(v=>v/32767*(d.k||1.6)),3),na=new T.BufferAttribute(new Float32Array(n).map(v=>v/127),3),B={};for(let i=0;i<ix.length;i+=3)(B[s[ix[i]]]=B[s[ix[i]]]||[]).push(ix[i],ix[i+1],ix[i+2]);for(const k in B){const q=new T.BufferGeometry();q.setAttribute('position',pa);q.setAttribute('normal',na);q.setIndex(B[k]);const col=c[d.slots[k]]||'#ff00ff',gl=/Glow|Lamp|Lava|Core|Fire/.test(d.slots[k]),m=new T.Mesh(q,new T.MeshStandardMaterial({color:Pets.hex(col),roughness:.62,emissive:gl?Pets.hex(col):0,emissiveIntensity:gl?.5:0}));m.castShadow=m.receiveShadow=true;G.add(m)}return G}
function show(L,yaw,ty,D){if(g)S.remove(g);g=new T.Group();for(const a of L)g.add(a);S.add(g);C.position.set(Math.sin(yaw)*D,ty+D*.32,Math.cos(yaw)*D);C.lookAt(0,ty,0);Q.render(S,C)}</script>''')

import json,os,base64
G={'snail':'snail','griffin':'walk','dragon':'low','toucan':'bird','scorpion':'crab','mammoth':'walk','parrot':'bird','rhino':'walk','manta':'float','seahorse':'swim'}
T={}
R='mushroom greek china jungle desert viking pirate volcano sky sea'.split();idx={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);q=b.new_page(viewport={'width':W,'height':HH});q.on('pageerror',lambda e:print('ERR',e));q.goto(f'http://127.0.0.1:{sv.server_port}/pets/bld.html')
    for r in R:
        o=json.load(open(HERE+f'/../beans/build-pet-{r}.json'));T[r]=[]
        for l in range(3):
            json.dump(dict(colors={k:v for k,v in o['colors'].items() if k in o['meshes'][l]['slots']},spot=o['spots'][l],mesh=o['meshes'][l]),open(HERE+f'/page/data/house-{r}-{l+1}.json','w'),separators=(',',':'))
            u=q.evaluate("""async([r,l,gt])=>{const o=await(await fetch('../beans/build-pet-'+r+'.json')).json(),d=(await(await fetch('page/data/'+o.pet+'.json')).json()).grown,g=Pets.make(d);Pets.pose(g,gt,.2,0);const h=new THREE.Group(),s=o.spots[l];h.add(g);h.scale.setScalar(.1875);h.position.set(s[0],s[1],s[2]);show([mk(o.meshes[l],o.colors),h],.38,.55,3.5);return document.getElementById('c').toDataURL()}""",[r,l,G[o['pet']]])
            im=Image.open(io.BytesIO(base64.b64decode(u[22:]))).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((250,250),Image.LANCZOS);w=io.BytesIO();im.save(w,'WEBP',quality=82);T[r].append(base64.b64encode(w.getvalue()).decode())
os.remove(HERE+'/bld.html');json.dump(T,open(HERE+'/page/data/houses.json','w'),separators=(',',':'));print(os.path.getsize(HERE+'/page/data/houses.json')//1024,'KB thumbs')
