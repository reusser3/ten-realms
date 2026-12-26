"""python3 vieww.py realm [turn] -> w_<realm>.jpg: the ten weapons of a realm"""
import asyncio,sys,http.server,threading,functools
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8099),functools.partial(H,directory='.'));threading.Thread(target=sv.serve_forever,daemon=True).start()
s=open('v2.html').read();i=s.index('let D,ms=[];');open('v4.html','w').write(s[:i].replace('W=1600,H=900','W=500,H=520').replace('roughness:.62','roughness:.5')+'''let ms=[];S.remove(fl);let L;async function go(r,k,yaw){L=L||await(await fetch('beans/weapon-'+r+'.json')).json();const o=L[k];ms.forEach(m=>S.remove(m));const g=new T.Group(),m=mesh(o.mesh,o.colors);m.position.set(...o.mid.map(v=>-v));g.add(m);g.rotation.y=yaw;S.add(g);ms=[g];sun.position.set(-2,4,5);C.position.set(0,.18,o.big*2.85);C.lookAt(0,0,0);R.render(S,C)}</script>''')
async def main():
 from PIL import Image
 async with async_playwright() as p:
  b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);q=await b.new_page(viewport={'width':500,'height':520});q.on('pageerror',lambda e:print('ERR',e));await q.goto('http://127.0.0.1:8099/v4.html');r=sys.argv[1];o=Image.new('RGB',(2500,1040))
  for k in range(10):
   await q.evaluate(f"go('{r}',{k},{sys.argv[2] if len(sys.argv)>2 else .35})");await q.screenshot(path='wb.jpg',type='jpeg',quality=93);o.paste(Image.open('wb.jpg'),(k%5*500,k//5*520))
  o.resize((2000,832)).save(f'w_{r}.jpg',quality=90);await b.close()
asyncio.run(main())
