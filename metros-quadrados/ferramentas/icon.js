const {chromium}=require('playwright');const fs=require('fs');
const OUT='/home/user/gdp-dashboard/metros-quadrados/arte/';
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:700}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/gdp-dashboard/metros-quadrados/index.html');await p.waitForTimeout(2500);
await p.evaluate(()=>document.fonts.load('40px "Press Start 2P"'));await p.waitForTimeout(500);
const res=await p.evaluate(()=>{const g=window.__game,FD=g.FD,FDK=g.FDK,BL=g.BL;
 const items=[];const RV=[(x,z)=>[x,z],(x,z)=>[z,-x],(x,z)=>[-x,-z],(x,z)=>[-z,x]];
 const T=(t)=>[t,t,t,t,t,t];
 const furn=(key,x,y,z,r)=>{const d=FDK[key],vr=d.rotN===1?0:r%d.rotN;d.cells.forEach((c,pi)=>{const o=RV[vr](c[0],c[2]);for(const q of BL[d.ids[pi][vr]].m)items.push({b:[q.b[0]+(x+o[0])*16,q.b[1]+(y+c[1])*16,q.b[2]+(z+o[1])*16,q.b[3]+(x+o[0])*16,q.b[4]+(y+c[1])*16,q.b[5]+(z+o[1])*16],ft:q.ft,e:q.e});});};
 const box=(b,ft)=>items.push({b,ft});
 const N=5,WH=3;
 // paredes e piso
 box([-8,0,-8,0,WH*16,N*16],[77,77,77,77,77,77]);box([0,0,-8,N*16,WH*16,0],[52,52,52,52,52,52]);
 box([0,-6,0,N*16,0,N*16],[50,50,50,50,50,50]);
 box([52,18,-.6,76,38,.2],[58,58,58,58,58,58]);
 const scene0=items.length;
 for(const [x,z] of [[1,1],[1,2],[1,3],[2,1],[3,1],[3,2],[3,3],[2,3]])furn('tapete',x,0,z,0);
 furn('rack',2,0,0,0);furn('tv',2,1,0,0);furn('sofa',0,0,3,1);furn('mesacentro',2,0,2,0);furn('lumpe',0,0,0,0);furn('vaso',4,0,0,0);furn('quadro',0,1,1,1);furn('poltrona',4,0,3,3);furn('lumteto',2,2,2,0);
 const fx=items.slice(scene0).sort((p,q)=>(p.b[0]+p.b[3]+p.b[2]+p.b[5])-(q.b[0]+q.b[3]+q.b[2]+q.b[5])||(p.b[1]-q.b[1]));items.length=scene0;items.push(...fx);
 const TC={};const tc=(t,k)=>TC[t+'_'+k]||(TC[t+'_'+k]=tileCanvas(t,k));
 function render(size,pad,opts){const c=document.createElement('canvas');c.width=c.height=size;const x=c.getContext('2d');x.imageSmoothingEnabled=false;
  const PR=(X,Y,Z)=>[(X-Z)*.866,(X+Z)*.5-Y];let a=1e9,bb=1e9,e=-1e9,f=-1e9;
  for(const q of items)for(const X of [q.b[0],q.b[3]])for(const Y of [q.b[1],q.b[4]])for(const Z of [q.b[2],q.b[5]]){const p=PR(X,Y,Z);a=Math.min(a,p[0]);bb=Math.min(bb,p[1]);e=Math.max(e,p[0]);f=Math.max(f,p[1]);}
  const sc=(size-2*pad)/Math.max(e-a,f-bb),ox=size/2-(a+e)/2*sc,oy=size/2-(bb+f)/2*sc+(opts.dy||0)*size,S=(X,Y,Z)=>{const p=PR(X,Y,Z);return[ox+p[0]*sc,oy+p[1]*sc];};
  // face param: origem A, eixos U,V (3D), extents em unidades; subdivide em células de 16
  const face=(A,U,V,lu,lv,t,k)=>{const img=tc(t,k);for(let u=0;u<lu-1e-6;){const du=Math.min(16-(u%16),lu-u);for(let v=0;v<lv-1e-6;){const dv=Math.min(16-(v%16),lv-v);
     const P0=[A[0]+U[0]*u+V[0]*v,A[1]+U[1]*u+V[1]*v,A[2]+U[2]*u+V[2]*v],o=S(...P0),pu=S(P0[0]+U[0]*du,P0[1]+U[1]*du,P0[2]+U[2]*du),pv=S(P0[0]+V[0]*dv,P0[1]+V[1]*dv,P0[2]+V[2]*dv);
     x.setTransform((pu[0]-o[0])/du,(pu[1]-o[1])/du,(pv[0]-o[0])/dv,(pv[1]-o[1])/dv,o[0],o[1]);x.drawImage(img,u%16,v%16,du,dv,-.02,-.02,du+.04,dv+.04);v+=dv;}u+=du;}x.setTransform(1,0,0,1,0,0);};
  for(const q of items){const [x0,y0,z0,x1,y1,z1]=q.b,k=q.e?1.25:1;
    face([x0,y1,z0],[1,0,0],[0,0,1],x1-x0,z1-z0,q.ft[2],1*k);
    face([x1,y1,z1],[0,0,-1],[0,-1,0],z1-z0,y1-y0,q.ft[0],.8*k);
    face([x0,y1,z1],[1,0,0],[0,-1,0],x1-x0,y1-y0,q.ft[4],.64*k);}
  return c;}
 window.__render=render;
 const out={};
 // primeiro plano do ícone adaptativo (432, conteúdo no centro ~62%)
 const fg=render(432,92,{dy:.03});out.fg=fg.toDataURL();
 // ícone completo 512
 const full=(size,round)=>{const c=document.createElement('canvas');c.width=c.height=size;const x=c.getContext('2d');
   const gr=x.createLinearGradient(0,0,0,size);gr.addColorStop(0,'#ffcf73');gr.addColorStop(.55,'#f39a3d');gr.addColorStop(1,'#c4562a');
   x.save();x.beginPath();if(round)x.arc(size/2,size/2,size/2,0,7);else x.roundRect(0,0,size,size,size*.22);x.clip();x.fillStyle=gr;x.fillRect(0,0,size,size);
   x.globalAlpha=.16;x.fillStyle='#fff';for(let i=0;i<7;i++){x.fillRect(0,size*(.08+i*.13),size,size*.035);}x.globalAlpha=1;
   const sc=render(size,size*(round?.2:.13),{dy:.05});x.drawImage(sc,0,0);
   // selo m²
   const bw=size*.3,bh=size*.2,bx=size*(round?.6:.64)-0,by=size*(round?.12:.06);x.fillStyle='#14202e';x.beginPath();x.roundRect(bx,by,bw,bh,size*.05);x.fill();
   x.fillStyle='#ffd27a';x.font=`${Math.round(size*.095)}px "Press Start 2P"`;x.textAlign='center';x.textBaseline='middle';x.fillText('m',bx+bw*.42,by+bh*.56);x.font=`${Math.round(size*.05)}px "Press Start 2P"`;x.fillText('2',bx+bw*.76,by+bh*.34);
   x.restore();return c;};
 out.full=full(512,false).toDataURL();out.round=full(512,true).toDataURL();
 const bg=document.createElement('canvas');bg.width=bg.height=432;{const x=bg.getContext('2d'),gr=x.createLinearGradient(0,0,0,432);gr.addColorStop(0,'#ffcf73');gr.addColorStop(.55,'#f39a3d');gr.addColorStop(1,'#c4562a');x.fillStyle=gr;x.fillRect(0,0,432,432);x.globalAlpha=.16;x.fillStyle='#fff';for(let i=0;i<7;i++)x.fillRect(0,432*(.08+i*.13),432,432*.035);}
 out.bg=bg.toDataURL();
 // selo m² sozinho p/ primeiro plano adaptativo (fica em cima da cena)
 {const x=fg.getContext('2d'),s=432,bw=s*.2,bh=s*.13,bx=s*.6,by=s*.2;x.fillStyle='#14202e';x.beginPath();x.roundRect(bx,by,bw,bh,s*.03);x.fill();x.fillStyle='#ffd27a';x.font=`${Math.round(s*.062)}px "Press Start 2P"`;x.textAlign='center';x.textBaseline='middle';x.fillText('m',bx+bw*.42,by+bh*.56);x.font=`${Math.round(s*.033)}px "Press Start 2P"`;x.fillText('2',bx+bw*.76,by+bh*.34);out.fg=fg.toDataURL();}
 return out;});
for(const k of ['fg','full','round','bg'])fs.writeFileSync(OUT+'icone_'+k+'.png',Buffer.from(res[k].split(',')[1],'base64'));
console.log(errs.join('\n'));await b.close();})();
