"""python3 shot.py -> img/*.webp: a small picture of every weapon in ../beans/weapon-*.json (run the weapons_*.py files first)"""
import json,base64,io,os
os.makedirs('img',exist_ok=True)
from playwright.sync_api import sync_playwright
from PIL import Image
R='../../../'
page='<body style="margin:0"><canvas id=c width=440 height=440></canvas><script>'+open(R+'vendor/three.min.js').read()+'</script><script>const T3=THREE,hex=h=>new T3.Color(h).convertSRGBToLinear();'+open('un.js').read()+'\n'+open('shape.js').read()+'''
const Q=new T3.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,alpha:true,preserveDrawingBuffer:true});Q.outputEncoding=T3.sRGBEncoding;Q.toneMapping=T3.ACESFilmicToneMapping;Q.toneMappingExposure=1.05;
const S=new T3.Scene(),C=new T3.PerspectiveCamera(20,1,.05,60),sun=new T3.DirectionalLight(hex('#ffe9cc'),3);sun.position.set(-2.4,4,5);S.add(sun,new T3.HemisphereLight(hex('#dfe6f5'),hex('#7b5d45'),1.15));let g;
function go(o){if(g)S.remove(g);g=new T3.Group();const a=new T3.Group();for(const{slot,g:geo}of shape(o.mesh)){const c=o.colors[slot];a.add(new T3.Mesh(geo,new T3.MeshStandardMaterial({color:hex(c||'#f0f'),roughness:/Steel|Edge|Gold|Shine|Silver|Bronze|Jade|Crys/.test(slot)?.38:.6})))}
a.rotation.set(0,.4,0);const h=new T3.Group();h.add(a);g.add(h);S.add(g);
let bx=new T3.Box3().setFromObject(g),z=bx.getSize(new T3.Vector3());if(z.y>z.x*1.9)h.rotation.z=-.72;else if(z.x>z.y*1.9)h.rotation.z=.3;g.updateMatrixWorld(true);bx=new T3.Box3();const v=new T3.Vector3();g.traverse(m=>{if(m.isMesh){const I=m.geometry.index.array,p=m.geometry.attributes.position;for(let i=0;i<I.length;i+=5)bx.expandByPoint(v.fromBufferAttribute(p,I[i]).applyMatrix4(m.matrixWorld))}});
const c=bx.getCenter(new T3.Vector3()),s=bx.getSize(new T3.Vector3());C.position.set(c.x,c.y,c.z+s.z/2+Math.max(s.x,s.y)*.54/Math.tan(Math.PI/18));C.lookAt(c);Q.render(S,C);return[document.getElementById('c').toDataURL(),Object.keys(o.colors).length]}</script>'''
open('shot.html','w').write(page);sheet=Image.new('RGB',(10*150,6*150),'#e9dcc0')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);q=b.new_page();q.on('pageerror',lambda e:print('ERR',e));q.goto('file://'+os.path.abspath('shot.html'))
    for y,r in enumerate('mushroom greek china jungle desert viking'.split()):
        for x,o in enumerate(json.load(open(R+f'tools/studio/beans/weapon-{r}.json'))):
            miss=[s for s in o['mesh']['slots'] if s not in o['colors']]
            if miss:print(r,o['id'],miss)
            u=q.evaluate('o=>go(o)',o)[0];i=Image.open(io.BytesIO(base64.b64decode(u[22:]))).convert('RGBA');i.resize((300,300),Image.LANCZOS).save(f'img/{r}-{o["id"]}.webp',quality=86);t=i.resize((150,150));sheet.paste(t,(x*150,y*150),t)
sheet.save('sheet.jpg',quality=88)
