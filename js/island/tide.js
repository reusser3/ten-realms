/* The sea (Ethan's pick "Clear water"): close to an island you see the sandy bottom with light moving over it, and foam washes up the beach.
   Farther out it is deep, with a shine of the sky and glints of the sun. All of it is drawn on two flat pieces, so it costs a phone little. */
const Tide = (() => {
  const T = THREE, K = Kit, LOW = ['#6fdccf', '#6fdde6', '#8fe0c4', '#74e6c2', '#96ecdc', '#8cc0dc', '#8aeedd', '#6a96a4', '#b4e4ff', '#6ce4dc'];
  // A net of light, as the sun draws it on the bottom
  const NET = 'float lit=0.;{vec2 p=vW.xz*NK;for(int i=0;i<3;i++){float f=float(i);p=mat2(.8,-.6,.6,.8)*p*1.35+vec2(tM*.13,-tM*.10)*(1.+f*.3);vec2 q=p+.55*vec2(sin(p.y*1.6+tM*.8+f),cos(p.x*1.5-tM*.7));lit+=abs(sin(q.x*2.)*cos(q.y*2.));}lit=pow(max(0.,1.-lit/3.*1.25),3.);}';
  const EYE = 'vec3 to=cameraPosition-vW;float far=length(to),fr=1.-smoothstep(16.,60.,far),up=to.y/far;';
  function deep() {
    return K.wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .24 }), EYE + `float n1=texture2D(tN,vW.xz*vec2(.05,.09)+vec2(tM*.005,tM*.008)).r,n2=texture2D(tN,vW.xz*vec2(.08,.17)-vec2(tM*.008,0.)+n1*.25).g,n3=texture2D(tN,vW.xz*vec2(.42,.6)+vec2(tM*.02,-tM*.014)).b,n4=texture2D(tN,vW.zx*vec2(.5,.36)-vec2(tM*.017,tM*.011)).g;
 float w=(n3+n4-1.)*fr;diffuseColor.rgb*=.75+.5*n1+w*1.1;diffuseColor.rgb+=smoothstep(.62,.80,n2)*vec3(.0,.03,.035);
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.16,.42,.62),clamp(pow(1.-up,4.)*.42+w*.22*(1.-up),0.,.6));
 float cr=1.-smoothstep(.0,.05,abs(n3-n4)-.004);diffuseColor.rgb+=vec3(.02,.06,.07)*cr*fr*smoothstep(.45,.6,n1);
 vec2 tc=floor(vW.xz*5.);float tw=fract(sin(dot(tc,vec2(12.9898,78.233)))*43758.5);tw=step(.965,tw)*pow(max(0.,sin(tM*2.2+tw*900.)),6.)*(1.-smoothstep(.08,.30,length(fract(vW.xz*5.)-.5)));diffuseColor.rgb+=tw*vec3(1.,.95,.8)*(1.-smoothstep(10.,34.,far))*step(.5,n1);`);
  }
  let m0 = []; // one for each color of water
  const clear = (c, s) => K.wear(Object.assign(new T.MeshLambertMaterial({ color: K.col(c), vertexColors: true, transparent: true, depthWrite: false, side: T.DoubleSide }), {}), EYE + `float d=vColor.r;` + NET.replace('NK', (1.5 / s).toFixed(3)) + `
 vec2 P=vW.xz;float g1=texture2D(tN,P*.9).b,g2=texture2D(tN,P*${(.11 / s).toFixed(4)}).g,g3=texture2D(tN,P*.30+vec2(tM*.012,-tM*.009)).g,g4=texture2D(tN,P*.55-vec2(tM*.02,tM*.013)).b;
 float dp=smoothstep(-.05,3.4,d);vec3 sand=vec3(.34,.27,.13)*(.8+.4*g1);
 vec3 c=sand*mix(vec3(.9),diffuse*diffuse*1.5,smoothstep(-.1,.45,d)*.92);c=mix(c,c*vec3(.38,.60,.52),smoothstep(.55,.62,g2)*smoothstep(.45,1.1,d)*.8);
 c=mix(c,diffuse*diffuse*.36,dp*.8);c+=lit*mix(vec3(.55,.6,.45),diffuse,.5)*(.55-.38*dp)*mix(.35,1.,fr)*smoothstep(-.05,.35,d);c*=1.+(g3+g4-1.)*.5*fr;
 c=mix(c,vec3(.22,.50,.66),clamp(pow(1.-up,4.)*.30+(g3-.5)*.35*fr*(1.-up),0.,.5));
 float wash=.5+.5*sin(tM*.9+g2*5.),e=d*${s.toFixed(1)}+(g3-.5)*1.3,lace=smoothstep(.40,.56,texture2D(tN,P*.8+vec2(tM*.012,0.)).b);
 float line=1.-smoothstep(.02,.11,abs(e-.25-.75*wash)),in0=(1.-smoothstep(.0,.25+.75*wash,e))*mix(.12,.9,lace),out1=(1.-smoothstep(.03,.16,abs(e-2.2-.7*sin(tM*.5+g2*7.))))*smoothstep(.52,.62,g4)*.35;
 float foam=clamp(max(max(line*(1.-.45*wash),in0),out1),0.,1.);diffuseColor.rgb=mix(c,vec3(.72,.78,.78),foam*.9);diffuseColor.a=max(foam*.92,.93*(1.-smoothstep(.9,4.,d)));`);
  /* The water around an island. Red in the corners is how far it is from the beach */
  function shallows(l) {
    const home = l.kind == 'home', A = 180, D = [-.9, -.3, 0, .3, .7, 1.2, 2, 3, 4], v = [], c = [], ix = [];
    if (home && l.i == SKY) return;
    D.forEach((k, i) => { for (let j = 0; j < A; j++) { const a = j / A * TAU, r = (edge(l, a) + k) * l.S; v.push(Math.cos(a) * r, 0, Math.sin(a) * r); c.push(k, 0, 0, 1); if (i) { const f = (p, q) => p * A + q % A; ix.push(f(i - 1, j), f(i - 1, j + 1), f(i, j), f(i - 1, j + 1), f(i, j + 1), f(i, j)); } } });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(v.map((_, i) => i % 3 == 1 ? 1 : 0), 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 4)); g.setIndex(ix);
    const q = home ? LOW[l.i] : '#7fe2d2', key = q + l.S, o = new T.Mesh(g, m0[key] = m0[key] || clear(q, l.S)); o.position.set(l.x, .05, l.z); o.renderOrder = 1; scene.add(o); l.water = o;
  }
  return { deep, shallows };
})();
