/* The sea: 0 as now, 1 clear water with light on the bottom, 2 big rolling waves, 3 painted lines of foam, 4 a sea full of life */
const Sea = (() => {
  const { T, V, col, time, night, NOISE } = Hero, S = Math.sin, C = Math.cos, PI = Math.PI;
  const COLOR = [['#2f7fa8', '#8fe0d8'], ['#1f78c0', '#7fe0e6'], ['#2a7f9a', '#a4e4d0'], ['#1c8f9a', '#8ff0d0'], ['#1f8fb8', '#a8f0e0'], ['#2a5f88', '#9fc8dc'], ['#1a86b0', '#9ff0e0'], ['#2a4a68', '#6a90a0'], ['#4a90d8', '#c8ecff'], ['#1a7a9a', '#7fe8e0']];
  const WAVE = `uniform float uT,uA;vec3 wv(vec2 p,vec2 d,float L,float a,float sp){d=normalize(d);float k=6.2832/L,f=k*(dot(d,p)-sp*uT);return vec3(d*a*.75*cos(f),a*sin(f)).xzy;}
vec3 sea(vec2 p){float near=smoothstep(R0,R0+1.6,length(p-uO));vec3 o=wv(p,vec2(1.,.55),3.1,.105,.75)+wv(p,vec2(-.35,1.),2.0,.060,.62)+wv(p,vec2(.8,-.65),1.15,.030,.50);return o*uA*(.18+.82*near);}`;
  function water(r, how, o = {}) {
    const [deep, low] = COLOR[r].map(col), size = o.size || 9, n = how == 2 ? 190 : 60, g = new T.PlaneGeometry(size, size, n, n).rotateX(-PI / 2), R0 = (o.R ?? 1.75), at = o.at || [0, 0];
    const U = { uT: time, uN: night, uDeep: { value: deep }, uLow: { value: low }, uSand: { value: col('#e8d8ac') }, uA: { value: how == 2 ? 1.15 : how == 3 ? .30 : how ? .34 : .0 }, uO: { value: new T.Vector2(...at) } };
    const m = new T.ShaderMaterial({ uniforms: U, transparent: true, extensions: { derivatives: true }, defines: { MODE: how, R0: R0.toFixed(3), ...(R0 > 0 ? { LAND: 1 } : {}) },
      vertexShader: `varying vec3 vW;varying float vH;uniform vec2 uO;${WAVE}void main(){vec3 p=position;vec3 o=sea(p.xz);p+=o;vH=o.y;vW=(modelMatrix*vec4(p,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
      fragmentShader: `varying vec3 vW;varying float vH;uniform float uT,uN,uA;uniform vec2 uO;uniform vec3 uDeep,uLow,uSand;${NOISE}
float net(vec2 p){float a=0.;mat2 m=mat2(.8,-.6,.6,.8);for(int i=0;i<3;i++){float f=float(i);p=m*p*1.35+vec2(uT*.13,-uT*.10)*(1.+f*.3);vec2 q=p+.55*vec2(sin(p.y*1.6+uT*.8+f),cos(p.x*1.5-uT*.7));a+=abs(sin(q.x*2.)*cos(q.y*2.));}return pow(1.-a/3.*1.25,3.2);}
void main(){vec2 p=vW.xz;float d=length(p-uO)-R0;vec3 n=normalize(cross(dFdx(vW),dFdy(vW)));if(n.y<0.)n=-n;vec3 v=normalize(cameraPosition-vW);
#ifndef LAND
d=9.;
#endif
float sh=1.-smoothstep(0.,1.9,d);vec3 c=mix(uDeep,uLow,sh);float al=.94;
#if MODE==0
 float b=nn(vec3(p*2.1+uT*.10,uT*.12));c=mix(c,vec3(.86,.95,.96),smoothstep(.70,.74,b)*.45);c=mix(c,vec3(1.),(1.-smoothstep(.05,.12,d+.04*sin(uT*1.2)))*.6);
#endif
#if MODE==1||MODE==4
 float ca=net(p*1.15),dp=smoothstep(-.1,2.3,d);vec3 bottom=uSand*(.80+.25*nn(vec3(p*7.,1.)))*mix(vec3(.95),uLow*1.05,.78);bottom=mix(bottom,uLow*.86,.42);bottom=mix(bottom,bottom*vec3(.45,.62,.55),smoothstep(.58,.64,nn(vec3(p*1.4,4.)))*smoothstep(.5,1.,d));c=mix(bottom,uDeep,dp*.92);c+=ca*mix(vec3(.80,.90,.75),uLow,.4)*(.62-.36*dp);float w=nn(vec3(p*3.,uT*.45))+.5*nn(vec3(p*7.+uT*.2,uT*.6));vec3 q=normalize(vec3((nn(vec3(p*4.+.05,uT*.4))-nn(vec3(p*4.-.05,uT*.4)))*2.2,1.,(nn(vec3(p.yx*4.+.05,uT*.4))-nn(vec3(p.yx*4.-.05,uT*.4)))*2.2));n=normalize(n+q*.8);float fr=pow(1.-max(0.,dot(n,v)),3.);c=mix(c,vec3(.40,.70,.95),fr*.45);
 float e=d+.05*sin(atan(p.y-uO.y,p.x-uO.x)*9.+uT*.6)+.05*nn(vec3(p*6.,uT*.3));float wash=.5+.5*sin(uT*.9);float f1=1.-smoothstep(.02,.06,abs(e-.10-.10*wash)),lace=smoothstep(.42,.55,nn(vec3(p*15.,uT*.5)));c=mix(c,vec3(1.),max(f1*(1.-.5*wash),(1.-smoothstep(.0,.14+.10*wash,e))*lace)*.92);al=mix(.70,.96,dp);
#endif
#if MODE==2
 float cr=smoothstep(.055,.165,vH/1.15);float sl=1.-n.y;c=mix(uDeep*.62,uLow*.85,clamp(.30+vH*3.4,0.,1.)*.8+sh*.35);c+=uLow*pow(max(0.,dot(v,-normalize(vec3(-3.,1.2,4.)))),2.)*.3;c+=vec3(.20,.42,.40)*smoothstep(.02,.18,vH)*.55;float la=nn(vec3(p*9.+vec2(uT*.4,0.),uT*.5))*.6+nn(vec3(p*24.,uT))*.4;c=mix(c,vec3(1.),smoothstep(.62-.50*cr,.74-.44*cr,la)*cr);float tr=smoothstep(.60,.66,nn(vec3(p.x*3.+p.y*2.,p.y*9.-p.x*5.,uT*.25)))*smoothstep(.10,-.06,vH);c=mix(c,vec3(.85,.97,1.),tr*.35);float fr=pow(1.-max(0.,dot(n,v)),3.);c=mix(c,vec3(.45,.72,.95),fr*.45);
 float e=d+.10*nn(vec3(p*5.,uT*.6))-.04;c=mix(c,vec3(1.),(1.-smoothstep(.10,.26,e+.08*sin(uT*1.3)))*smoothstep(.30,.50,la+.2));
#endif
#if MODE==3
 c=mix(uDeep,uLow,floor(sh*4.+.6*nn(vec3(p*2.,2.)))/4.);vec2 q=p+.22*vec2(sin(p.y*2.1+uT*.5),cos(p.x*1.9-uT*.4));float l=sin(q.y*8.5+q.x*2.+1.8*nn(vec3(q*1.1,uT*.08))*3.),wdt=smoothstep(.45,.75,nn(vec3(q.x*1.5-uT*.12,q.y*2.6,3.)));float ln=(1.-smoothstep(.06,.10,abs(l)))*wdt;c=mix(c,vec3(.93,1.,.98),ln*.9);c=mix(c,uDeep*.80,(1.-smoothstep(.10,.18,abs(l+.32)))*wdt*.5);
 for(int i=0;i<3;i++){float f=float(i),k=fract(uT*.16+f/3.),w=.035*(1.-k);float e=d+.05*sin(atan(p.y-uO.y,p.x-uO.x)*(7.+f)+f*2.);c=mix(c,vec3(1.),(1.-smoothstep(w,w+.018,abs(e-.06-.85*k)))*(1.-k*.8)*step(.25,nn(vec3(p*2.6,f*3.))));}c=mix(c,vec3(1.),1.-smoothstep(.05,.08,d+.03*sin(uT*1.4)));
#endif
#if MODE>0
 vec3 sun=normalize(vec3(-3.,5.,4.));float sp=pow(max(0.,dot(normalize(sun+v),n)),MODE==3?60.:160.);c+=sp*vec3(1.,.95,.8)*(MODE==3?.35:1.1)*(1.-uN);vec2 tc=floor(p*30.);float tw=step(.985,hh(vec3(tc,floor(uT*2.5+hh(vec3(tc,2.))))))*step(.55,nn(vec3(p*1.5,uT*.2)))*(1.-smoothstep(.06,.24,length(fract(p*30.)-.5)));c+=tw*vec3(1.,.97,.85)*.8*(1.-uN);
 c=mix(c,c*vec3(.16,.22,.42)+uLow*.02,uN*.9);
 #if MODE==4
 float gl=smoothstep(.52,.75,nn(vec3(p*3.2+uT*.12,uT*.15)))*nn(vec3(p*20.,uT*.8));c+=vec3(.10,.95,.85)*gl*uN*.7+vec3(.1,.8,.9)*net(p*1.1)*uN*.35;
 #endif
#else
 c=mix(c,c*vec3(.22,.28,.48),uN*.9);
#endif
 float far=smoothstep(${(size * .36).toFixed(2)},${(size * .497).toFixed(2)},length(p-uO));al*=1.-far;gl_FragColor=vec4(c,al);
 #include <encodings_fragment>
}` });
    const w = new T.Mesh(g, m); w.position.y = o.y ?? 0; w.renderOrder = 2; w.frustumCulled = false; w.userData.mat = m; return w;
  }
  /* How high the water is at a place, so that ships ride on the big waves */
  function height(how, x, z, t, R0, at = [0, 0]) { const A = how == 2 ? 1.15 : how == 3 ? .30 : how ? .34 : 0, near = Places.smooth(R0, R0 + 1.6, Math.hypot(x - at[0], z - at[1])), w = (dx, dz, L, a, sp) => { const l = Math.hypot(dx, dz), k = 6.2832 / L; return a * S(k * ((dx * x + dz * z) / l - sp * t)); }; return (w(1, .55, 3.1, .105, .75) + w(-.35, 1, 2, .06, .62) + w(.8, -.65, 1.15, .03, .5)) * A * (.18 + .82 * near); }
  /* Fish that swim under the water, dolphins that jump, gulls in the air and light that glows at night */
  function fishShape(c, belly) { const g = new T.SphereGeometry(1, 14, 10).scale(.34, .52, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const z = p.getZ(i), k = z < 0 ? 1 - .55 * z * z : 1 - .2 * z * z; p.setX(i, p.getX(i) * k); p.setY(i, p.getY(i) * k); } g.computeVertexNormals(); const f = new T.ConeGeometry(.42, .7, 4, 1).scale(.18, 1, 1).rotateX(PI / 2).translate(0, 0, -1.22), d = new T.ConeGeometry(.24, .5, 4, 1).scale(.2, 1, 1).rotateX(-.6).translate(0, .62, -.1); return Gear.join([Gear.paint(g, c, 6, (x, y) => y < -.12 ? 1.6 : 1), Gear.paint(f, belly, 6), Gear.paint(d, belly, 6)]); }
  function dolphin(c = '#5a8fc0') { const g = new T.SphereGeometry(1, 20, 14).scale(.26, .28, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const z = p.getZ(i), k = z < 0 ? 1 - .62 * z * z : 1 - .15 * z * z; p.setX(i, p.getX(i) * k); p.setY(i, p.getY(i) * k); } g.computeVertexNormals(); const nose = Gear.at(Gear.paint(new T.SphereGeometry(.13, 12, 8).scale(.8, .6, 1.9), c, 6), 0, -.05, 1.02), fin = Gear.horn([[0, .20, .10], [0, .42, -.08], [0, .52, -.28]], [.10, .06, .001], c, 6), tail = [1, -1].map(s => Gear.horn([[0, 0, -.90], [s * .22, .02, -1.08], [s * .38, .02, -1.30]], [.08, .07, .001], c, 6)), fl = [1, -1].map(s => Gear.horn([[s * .16, -.10, .32], [s * .36, -.24, .16], [s * .44, -.32, -.02]], [.07, .05, .001], c, 6)), eye = [1, -1].map(s => Gear.at(Gear.paint(new T.SphereGeometry(.04, 8, 6), '#17120f', 6), s * .185, .03, .74)); const body = Gear.paint(g, c, 6, (x, y) => y < -.08 ? 1.9 : 1); return Gear.mesh(Gear.join([body, nose, fin, ...tail, ...fl, ...eye])); }
  function life(r, R, size) {
    const g = Places.group(), H = T; for (const [k, c, b, n, d] of [[0, '#ff9a3a', '#fff0d0', 14, .55], [1, '#4ab8f0', '#ffe06a', 16, 1.0], [2, '#f06a9a', '#ffd0e0', 10, 1.4]]) { const geo = fishShape(c, b), m = Hero.mat({ carve: 0 }), I = new T.InstancedMesh(geo, m, n), o = new T.Object3D(); I.frustumCulled = false; g.userData.add(I, t => { for (let i = 0; i < n; i++) { const a = (k % 2 ? -1 : 1) * (t * (.22 + .05 * k)) + k * 2 + i * .11 + .05 * S(i * 4 + t), q = R + d + .12 * S(i * 7) + .08 * S(t * .7 + i); o.position.set(C(a) * q, -.10 - .05 * S(i * 3), S(a) * q); o.rotation.set(0, -a + (k % 2 ? PI : 0) + .22 * S(t * 9 + i), 0); o.scale.setScalar(.055 + .012 * (i % 3)); o.updateMatrix(); I.setMatrixAt(i, o.matrix); } I.instanceMatrix.needsUpdate = true; }); }
    for (let i = 0; i < 3; i++) { const D = dolphin(['#5a8fc0', '#4a7fb4', '#6a9fcc'][i]); D.scale.setScalar(.22); const drops = Places.many(Places.ball, new T.MeshStandardMaterial({ color: 0xeafcff, roughness: .2 }), 12, () => {}); g.add(drops[0]); g.userData.add(D, t => { const u = ((t * .30 + i * .13) % 1), up = u * 2.2, a0 = -.9 + .16 * i, q = R + .75 + .22 * i, a = a0 + (Math.floor(t * .30 + i * .13) % 2) * 1.6 + .55 * up, y = up < 1 ? S(up * PI) * .55 - .08 : -.4; D.visible = up < 1.02; D.position.set(S(a) * q, y, C(a) * q); D.rotation.set(0, 0, 0); D.rotation.order = 'YXZ'; D.rotation.y = a + PI / 2; D.rotation.x = -C(Math.min(1, up) * PI) * .95; const o = new T.Object3D(), I = drops[0]; for (let j = 0; j < 12; j++) { const w = up < .5 ? up * 2 : (up - .92) * 6, ok = up < .5 || up > .92 && w < 1, A = up < .5 ? a0 + (Math.floor(t * .30 + i * .13) % 2) * 1.6 : a, e = j / 12 * 6.28; o.position.set(S(A) * q + C(e) * .16 * w, .02 + .34 * w * (1 - w) * (1 + .5 * S(j * 3)) * 2, C(A) * q + S(e) * .16 * w); o.scale.setScalar(ok ? .022 * (1 - w * .8) : 1e-5); o.updateMatrix(); I.setMatrixAt(j, o.matrix); } I.instanceMatrix.needsUpdate = true; }); }
    const bird = Hero.strip([0, .3, .7, 1], t => .22 * Hero.lerp(t, [0, .3, .7, 1], [.6, 1, .7, .05]), t => .18 * S(t * 2.4), .02), white = new T.MeshStandardMaterial({ color: 0xffffff, side: T.DoubleSide, roughness: .8 }); for (let i = 0; i < 4; i++) { const b = new T.Group(), L = new T.Mesh(bird, white), Q = new T.Mesh(bird, white), bd = new T.Mesh(new T.SphereGeometry(.05, 10, 8).scale(.8, .8, 2.2), white); L.scale.setScalar(.28); Q.scale.setScalar(.28); L.rotation.y = PI / 2; Q.rotation.y = -PI / 2; const wl = new T.Group(), wr = new T.Group(); wl.add(L); wr.add(Q); b.add(wl, wr, bd); g.userData.add(b, t => { const a = t * .35 + i * 1.3, q = R * .8 + .35 * i; b.position.set(C(a) * q, 1.55 + .14 * i + .06 * S(t + i), S(a) * q); b.rotation.set(0, -a, .25); const f = .5 * S(t * 5 + i * 2) * Math.max(.15, S(t * .5 + i)); wl.rotation.z = f; wr.rotation.z = -f; }); }
    return g;
  }
  return { water, height, life, dolphin, COLOR };
})();
