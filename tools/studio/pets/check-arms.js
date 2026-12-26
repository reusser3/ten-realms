// node check-arms.js: how deep any arm goes into the body, for every emote and realm (0.02 or less is fine)
global.THREE=require('../../../vendor/three.min.js');const T=THREE,P=require('./page/pets.js'),fs=require('fs');
const D=__dirname+'/page/data/',J=n=>JSON.parse(fs.readFileSync(D+n+'.json'));const sh=J('rider-shared');
const RL='mushroom greek china jungle desert viking pirate volcano sky sea'.split(' '),EM='idle wave cheer clap laugh bow point dance spin flex cry faint sit spores hero petals beat snake stomp jig fire cloud bubbles'.split(' ');
const res={};
for(const r of RL){const G=P.rider({[r]:J('rider-'+r),shared:sh},r,true),B=G.userData.rig.B,body={},arms=[[],[]],seen=new Set();
 G.traverse(o=>{if(!o.isSkinnedMesh)return;const at=o.geometry.attributes,key=at.position;const used=new Set(o.geometry.index.array);for(const i of used){const x=at.position.getX(i),y=at.position.getY(i),z=at.position.getZ(i),b=at.skinIndex.getX(i),w=at.skinWeight.getX(i)+at.skinWeight.getY(i);
  if(b>=3&&at.skinWeight.getZ(i)<.1){const t=((Math.abs(x)-.235)*.121+(y-.46)*-.213+z*.04)/.0617;if(t>.45)arms[b<8?0:1].push([o,i]);}
  else if(b==0||(b>=3&&w<.2)){const a=Math.round(Math.atan2(x,z)/.15),k=a+'|'+Math.round(y/.03);if(z>-.12)body[k]=Math.max(body[k]||0,Math.hypot(x,z));}}});
 const R=(x,y,z)=>{const a=Math.round(Math.atan2(x,z)/.15),k=Math.round(y/.03);return body[a+'|'+k]||0},v=new T.Vector3(),inv=new T.Matrix4();
 for(const e of EM){let mx=0,n=0,tot=0,at='';for(let q=0;q<40;q++){const t=.3+q*.0505;P.emote(G,e,t);G.updateMatrixWorld(true);inv.copy(B.matrixWorld).invert();G.userData.sk;for(const s of[0,1])for(let c=0;c<arms[s].length;c+=5){const[o,i]=arms[s][c];const p=o.geometry.attributes.position;o.skeleton.update();v.set(0,0,0);const si=o.geometry.attributes.skinIndex,sw=o.geometry.attributes.skinWeight,p0=new T.Vector3(p.getX(i),p.getY(i),p.getZ(i));for(const g of['X','Y','Z','W']){const w=sw['get'+g](i);if(!w)continue;const b=si['get'+g](i);const m=new T.Matrix4().multiplyMatrices(o.skeleton.bones[b].matrixWorld,o.skeleton.boneInverses[b]);v.addScaledVector(p0.clone().applyMatrix4(m),w);}v.applyMatrix4(inv);tot++;const d=R(v.x,v.y,v.z)-Math.hypot(v.x,v.z);if(d>.012){n++;if(d>mx){mx=d;at=t.toFixed(2)+' y'+v.y.toFixed(2)}}}}
  (res[e]=res[e]||[]).push([mx,n/tot,r,at]);}}
for(const e of EM){const a=res[e].sort((x,y)=>y[0]-x[0]);console.log(e.padEnd(8),'worst',a[0][0].toFixed(3),a[0][2],a[0][3],' share',(100*a.reduce((q,x)=>q+x[1],0)/a.length).toFixed(1)+'%');}
