# v3.0: pirâmides no deserto, praia com cruzeiro e Estátua da Liberdade na ilha, Cristo Redentor no morro e megaloja com réplica da estátua.
# Uso: patch11.py index.html (depois do patch10)
import sys
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.9','mobiliada para explorar · v3.0')
R("v:12,c3:","v:13,c3:")
R("isNewVer=s.v!==12;","isNewVer=s.v!==13;")
R("'Metros Quadrados 2.9: agora dá para ver o seu personagem — aperte V (ou o botão ◎) para trocar entre 1ª e 3ª pessoa. Visite também o DAE, a oeste da cidade.'",
  "'Metros Quadrados 3.0: pirâmides, praia com cruzeiro, Estátua da Liberdade, Cristo Redentor no morro e a Megaloja — use os botões do menu.'")

# ---------- blocos e texturas ----------
R("\nconst NB=BL.length;",r"""
/* v3.0 */
BL.push({n:'Cobre (estátua)',t:[206,206,206]});CBL.cobre=BL.length-1;
BL.push({n:'Pedra-sabão',t:[207,207,207]});CBL.sabao=BL.length-1;
for(let k=0;k<4;k++){BL.push({n:'Letreiro Megaloja '+(k+1),t:[51,208+k,51]});CBL['mg'+k]=BL.length-1;}
const NB=BL.length;""")
R("/* atlas em alta:",r"""(function(){ // v3.0: cobre, pedra-sabão e letreiro da megaloja
  const R=mulberry(3030),put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=255;}};
  {const a=[];for(let i=0;i<256;i++){const k=.88+R()*.2,s=R()<.08?.8:1;a.push([92*k*s,166*k,142*k]);}put(206,a);}
  {const a=[];for(let i=0;i<256;i++){const k=.95+R()*.08,v=((i*7)%23)<2?.93:1;a.push([246*k*v,243*k*v,230*k*v]);}put(207,a);}
  try{const c=document.createElement('canvas');c.width=64;c.height=16;const g=c.getContext('2d');g.fillStyle='#ffffff';g.fillRect(0,0,64,16);g.fillStyle='#0d3f9a';g.fillRect(0,0,64,2);g.fillRect(0,14,64,2);
    g.fillStyle='#0d3f9a';g.font='bold 11px Arial, Helvetica, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('MEGALOJA',32,8.5,62);
    const d=g.getImageData(0,0,64,16).data;for(let k=0;k<4;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=(y*64+k*16+x)*4;a.push([d[i],d[i+1],d[i+2]]);}put(208+k,a);}}catch(e){}
})();
/* atlas em alta:""")
R("for(let t=198;t<206;t++)EMB[t]=.2;","for(let t=198;t<206;t++)EMB[t]=.2;EMB[206]=.6;EMB[207]=.5;for(let t=208;t<212;t++)EMB[t]=.2;")

# ---------- áreas planas novas ----------
R("const FLATR=[[86,156,-36,36],[-162,82,86,218],[-82,82,-178,-86],[-160,-86,-36,36]];",
  "const FLATR=[[86,156,-36,36],[-162,82,86,218],[-82,82,-178,-86],[-160,-86,-36,36],[176,340,-70,42],[88,345,44,330],[186,274,-174,-86],[96,170,-84,-44]];")

# ---------- construções ----------
R("  }\n  return V;}",r"""  }
  /* ---------- v3.0: monumentos, praia, pirâmides e megaloja ---------- */
  {const P2=(x,y,z,id)=>V.put(x,y,z,id);
   // estátua em voxels a partir de formas simples (elipsoides, cápsulas e caixas) em unidades; s = blocos por unidade
   const RAST=(prims,ox,oy,oz,s)=>{const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];
     for(const q of prims)for(let a=0;a<3;a++){let l,h;if(q.f){const m=Math.max(a===0?q.r0[0]:q.r0[1],a===0?q.r1[0]:q.r1[1]);if(a===1){l=q.y0;h=q.y1;}else{const c=a===0?q.f[0]:q.f[1];l=c-m;h=c+m;}}else if(q.e){l=q.e[a]-q.r[a];h=q.e[a]+q.r[a];}else if(q.c){l=Math.min(q.c[a],q.d[a])-q.r;h=Math.max(q.c[a],q.d[a])+q.r;}else{l=q.lo[a];h=q.hi[a];}lo[a]=Math.min(lo[a],l);hi[a]=Math.max(hi[a],h);}
     const O=[ox,oy,oz];
     for(let bx=Math.floor(ox+lo[0]*s);bx<=Math.ceil(ox+hi[0]*s);bx++)for(let by=Math.floor(oy+lo[1]*s);by<=Math.ceil(oy+hi[1]*s);by++)for(let bz=Math.floor(oz+lo[2]*s);bz<=Math.ceil(oz+hi[2]*s);bz++){
       const p=[(bx+.5-ox)/s,(by+.5-oy)/s,(bz+.5-oz)/s];let m=0;
       for(const q of prims){let hit=false;
         if(q.f){if(p[1]>=q.y0&&p[1]<=q.y1){const t=(p[1]-q.y0)/(q.y1-q.y0),rx=q.r0[0]+(q.r1[0]-q.r0[0])*t,rz=q.r0[1]+(q.r1[1]-q.r0[1])*t;hit=((p[0]-q.f[0])/rx)**2+((p[2]-q.f[1])/rz)**2<=1;}}
         else if(q.e)hit=((p[0]-q.e[0])/q.r[0])**2+((p[1]-q.e[1])/q.r[1])**2+((p[2]-q.e[2])/q.r[2])**2<=1;
         else if(q.c){const v=[q.d[0]-q.c[0],q.d[1]-q.c[1],q.d[2]-q.c[2]],w=[p[0]-q.c[0],p[1]-q.c[1],p[2]-q.c[2]],L2=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]||1,t=Math.max(0,Math.min(1,(w[0]*v[0]+w[1]*v[1]+w[2]*v[2])/L2));
           hit=Math.hypot(w[0]-v[0]*t,w[1]-v[1]*t,w[2]-v[2]*t)<=q.r;}
         else hit=p[0]>=q.lo[0]&&p[0]<=q.hi[0]&&p[1]>=q.lo[1]&&p[1]<=q.hi[1]&&p[2]>=q.lo[2]&&p[2]<=q.hi[2];
         if(hit)m=q.m;}
       if(m)P2(bx,by,bz,m);}};
   const CU=CBL.cobre,SB=CBL.sabao;
   const liberty=(x,y,z,s)=>{const pr=[{lo:[-4,-11,-4],hi:[4,-8,4],m:CBL.conc},{lo:[-3,-8,-3],hi:[3,-.6,3],m:34},{lo:[-3.4,-.6,-3.4],hi:[3.4,0,3.4],m:CBL.conc},
       {e:[0,2,0],r:[2.6,2.4,2.2],m:CU},{e:[0,5,0],r:[2.3,2.4,2],m:CU},{e:[0,8,0],r:[2,2.2,1.8],m:CU},{e:[0,11,0],r:[1.7,2,1.4],m:CU},
       {c:[0,12.4,0],d:[0,13.6,0],r:.6,m:CU},{e:[0,14.4,0],r:[1.15,1.3,1.15],m:CU},
       {c:[1.4,12.4,0],d:[2.2,19.5,.3],r:.55,m:CU},{c:[2.2,19.5,.3],d:[2.3,21,.3],r:.45,m:CU},{e:[2.3,21.9,.3],r:[.8,1,.8],m:18},
       {c:[-1.5,12,0],d:[-2,9,.8],r:.5,m:CU},{lo:[-2.6,8,.4],hi:[-1.6,12,1.4],m:CU}];
     for(let k=0;k<7;k++){const a=(k-3)*.42,dir=[Math.sin(a),.35,Math.cos(a)];pr.push({c:[dir[0]*.9,15+dir[1]*.9,dir[2]*.9],d:[dir[0]*3,15+dir[1]*3,dir[2]*3],r:.32,m:CU});}
     RAST(pr,x+.5,y+11*s,z+.5,s);};
   const cristo=(x,y,z,s)=>RAST([{lo:[-2.4,-4,-2.4],hi:[2.4,0,2.4],m:CBL.conc},
       {e:[0,3,0],r:[1.8,3.2,1.4],m:SB},{e:[0,7,0],r:[1.7,3,1.3],m:SB},{e:[0,10.5,0],r:[1.9,1.8,1.3],m:SB},
       {c:[-8,11.3,0],d:[8,11.3,0],r:.7,m:SB},{e:[-4.2,10.5,0],r:[2.6,.95,.6],m:SB},{e:[4.2,10.5,0],r:[2.6,.95,.6],m:SB},
       {c:[0,12,0],d:[0,12.7,0],r:.5,m:SB},{e:[0,13.4,0],r:[.85,1.05,.9],m:SB}],x+.5,y+4*s,z+.5,s);
   const palm=(x,z,h)=>{for(let i=0;i<h;i++)P2(x+(i>h-3?1:0),G+i,z,6);const tx=x+1,ty=G+h;P2(tx,ty,z,7);
     for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]])for(let i=1;i<=3;i++)P2(tx+dx*i,ty-(i>2?1:0),z+dz*i,7);};
   // ---- deserto com 3 pirâmides ----
   for(let x=176;x<=340;x++)for(let z=-70;z<=42;z++)P2(x,G-1,z,4);
   for(const [cx,cz,hb] of [[215,-22,30],[268,-28,26],[310,-40,14]]){for(let k=0;k<=hb;k++){const r=hb-k;for(let dx=-r;dx<=r;dx++)for(let dz=-r;dz<=r;dz++)if(Math.abs(dx)===r||Math.abs(dz)===r||k===hb)P2(cx+dx,G+k,cz+dz,k===hb&&hb>20?31:34);}}
   for(const [x,z] of [[190,24],[240,30],[300,20],[330,-10],[200,-60]])palm(x,z,6);
   for(let x=176;x<=200;x+=4)walk.push([x,36]);
   // ---- praia: calçadão, areia, mar, cruzeiro e Estátua da Liberdade na ilha ----
   for(let x=88;x<=345;x++){const shore=86+Math.round(Math.sin(x*.07)*2);
     for(let z=44;z<=330;z++){if(z<50)P2(x,G-1,z,1);else if(z<=53)P2(x,G-1,z,CBL.pedp);else if(z<shore)P2(x,G-1,z,4);
       else{P2(x,G-1,z,WATER);P2(x,G-2,z,WATER);P2(x,G-3,z,WATER);P2(x,G-4,z,4);}}
     if(x%4===0)walk.push([x,52]);if(x%14===3)FU(ID,x,G,53,'poste',0);if(x%14===10)FU(ID,x,G,51,'banco',0);if(x%9===5)walk.push([x,60+(x%13)]);}
   for(let x=96;x<=340;x+=11){const z=64+(x%3)*5,c=[29,30,31,28][(x/11|0)%4];for(let y=G;y<G+3;y++)P2(x,y,z,6);
     for(let dx=-1;dx<=1;dx++)for(let dz=-1;dz<=1;dz++)P2(x+dx,G+3,z+dz,(dx+dz)&1?28:c);P2(x+2,G-1,z,c===28?30:c);P2(x+2,G-1,z+1,c===28?30:c);FU(ID,x-2,G,z+1,'cadeira',0);}
   for(let x=92;x<=340;x+=17)palm(x,56,7);
   for(const qx of [130,210,290]){for(let x=qx;x<=qx+5;x++)for(let z=57;z<=61;z++){P2(x,G-1,z,8);P2(x,G+3,z,8);if((x===qx||x===qx+5)&&(z===57||z===61))for(let y=G;y<G+3;y++)P2(x,y,z,6);}
     for(let x=qx+1;x<=qx+4;x++)FU(ID,x,G,58,'balcao',0);FU(ID,qx+2,G,57,'geladeira',0);for(const dx of [0,5])FU(ID,qx+dx,G,64,'mesa'),FU(ID,qx+dx+1,G,64,'cadeira',3);}
   {const lx=250,lz=78;for(const [dx,dz] of [[0,0],[2,0],[0,2],[2,2]])for(let y=G;y<G+4;y++)P2(lx+dx,y,lz+dz,6);for(let dx=-1;dx<=3;dx++)for(let dz=-1;dz<=3;dz++){P2(lx+dx,G+4,lz+dz,8);P2(lx+dx,G+7,lz+dz,29);}FU(ID,lx+1,G+5,lz+1,'cadeira',0);}
   // ilha com a Estátua da Liberdade
   {const ix=286,iz=232;for(let dx=-11;dx<=11;dx++)for(let dz=-11;dz<=11;dz++){const d=Math.hypot(dx,dz);if(d>10.5)continue;for(let y=G-4;y<G-1;y++)P2(ix+dx,y,iz+dz,4);P2(ix+dx,G-1,iz+dz,d<8?1:4);}
    liberty(ix,G,iz,1.25);for(const [dx,dz] of [[-8,-3],[7,5],[-4,8]])palm(ix+dx,iz+dz,5);}
   // cruzeiro
   {const cx=190,cz=180,L=36;
    const hw=x=>{const f=x-cx;return f>L-14?Math.max(1,Math.round(7*(L-f)/14)):f<-L+3?6:7;};
    for(let x=cx-L;x<=cx+L;x++){const w=hw(x);for(let dz=-w;dz<=w;dz++)for(let y=G-3;y<=G+3;y++){const side=Math.abs(dz)===w||x===cx-L;P2(x,y,cz+dz,y<G?29:y===G+2?30:y===G+3?(side?28:CBL.taco):(side?28:28));}}
    for(let x=cx-30;x<=cx+18;x++){const w=Math.min(hw(x)-1,6);for(let lvl=0;lvl<3;lvl++){const yb=G+4+lvl*3,sh=lvl;for(let dz=-w+sh;dz<=w-sh;dz++){const side=Math.abs(dz)===w-sh||x===cx-30+lvl*2||x===cx+18-lvl*3;
        if(x<cx-30+lvl*2||x>cx+18-lvl*3)continue;for(let y=yb;y<=yb+2;y++)P2(x,y,cz+dz,!side?0:(y===yb+1?10:28));P2(x,yb+2,cz+dz,28);}}}
    for(let x=cx-22;x<=cx+10;x++)for(let dz=-3;dz<=3;dz++)P2(x,G+13,cz+dz,(x>cx-6&&x<cx+2&&Math.abs(dz)<=2)?WATER:CBL.taco);
    for(let dx=-2;dx<=2;dx++)for(let dz=-2;dz<=2;dz++)if(dx*dx+dz*dz<=5)for(let y=G+13;y<=G+19;y++)P2(cx-24+dx,y,cz+dz,y>=G+18?CBL.conc:29);
    for(let x=cx-24;x<=cx+10;x+=6)for(const sd of [-1,1])for(let k=0;k<3;k++)P2(x+k,G+6,cz+sd*7,31);
    for(let dz=-5;dz<=5;dz++)P2(cx+17,G+12,cz+dz,10);}
   // ---- morro com o Cristo Redentor ----
   {const mx=230,mz=-130,MR=42,MH=32;
    for(let dx=-MR;dx<=MR;dx++)for(let dz=-MR;dz<=MR;dz++){const d=Math.hypot(dx,dz);if(d>MR)continue;const n=Math.sin(dx*.31)*Math.cos(dz*.27)*1.6,h=d<4?MH:Math.max(0,Math.round(MH*Math.pow(1-d/MR,1.15)+(d>6?n:0)));
      for(let y=0;y<h;y++)P2(mx+dx,G+y,mz+dz,y===h-1?(h>MH-3?3:1):(h-y<3?2:3));
      if(h>2&&h<MH-4&&((dx*7+dz*13)%29===0))for(let t=0;t<4;t++)P2(mx+dx,G+h+t,mz+dz,t<3?6:7);}
    cristo(mx,G+MH,mz,1.1);}
   // ---- megaloja (loja de departamento) com réplica da Estátua da Liberdade ----
   {const X0=120,X1=164,Z0=-80,Z1=-56;
    for(let x=96;x<=170;x++)for(let z=-84;z<=-44;z++)P2(x,G-1,z,(z>-56)?((x-100)%4===0&&z>-52?CBL.vaga:CBL.asfa):1);
    for(let x=X0;x<=X1;x++)for(let z=Z0;z<=Z1;z++){const edge=x===X0||x===X1||z===Z0||z===Z1;P2(x,G-1,z,CBL.piso);P2(x,G+9,z,CBL.conc);
      if(edge)for(let y=G;y<=G+8;y++)P2(x,y,z,(y===G+7||y===G+8)?30:CBL.pbra);}
    for(let x=139;x<=145;x++)for(let y=G;y<=G+2;y++)P2(x,y,Z1,y===G+2?10:0);for(let k=0;k<4;k++)P2(140+k,G+5,Z1,CBL['mg'+k]);
    for(let x=124;x<=160;x+=3)for(let y=G;y<=G+7;y++)P2(x,y,Z1+2,CBL.pbra);for(let x=122;x<=162;x++)P2(x,G+8,Z1+2,CBL.pbra);
    for(let k=0;k<=5;k++)for(let x=134+k;x<=150-k;x++)P2(x,G+9+k,Z1+2,CBL.pbra);
    for(let x=X0+3;x<=X1-3;x+=2)for(const z of [-77,-74]){if(x<136)FU(ID,x,G,z,'prateleira',0);}
    for(const [x,k] of [[138,'sofa'],[142,'cama'],[147,'mesa'],[150,'geladeira'],[152,'geladeira'],[155,'rack'],[158,'poltrona']])FU(ID,x,G,-76,k,0);FU(ID,155,G+1,-76,'tv',0);
    for(let x=124;x<=134;x+=2)FU(ID,x,G,-62,'caixa',0);for(let x=X0+3;x<=X1-3;x+=5)for(let z=-77;z<=-59;z+=5)FU(ID,x,G+8,z,'lumgalpao');
    V.inside.push([130,G,-68],[145,G,-70],[155,G,-66]);liberty(142,G,-49,.62);}}
  return V;}""")

# ---------- botões do menu ----------
R('<button id="bDae" class="alt">DAE (água e esgoto)</button><br>','<button id="bDae" class="alt">DAE (água e esgoto)</button><br>\n  <button id="bPir" class="alt">Pirâmides</button><button id="bPraia" class="alt">Praia</button><br>\n  <button id="bCristo" class="alt">Cristo Redentor</button><button id="bMega" class="alt">Megaloja</button><br>')
R("$('bDae').addEventListener('click',()=>goTo(-90.5,.5,Math.PI/2));",
  "$('bDae').addEventListener('click',()=>goTo(-90.5,.5,Math.PI/2));\n$('bPir').addEventListener('click',()=>goTo(181.5,32.5,Math.atan2(-60,54)));$('bPraia').addEventListener('click',()=>goTo(200.5,52.5,Math.PI));\n$('bCristo').addEventListener('click',()=>goTo(230.5,-85.5,0));$('bMega').addEventListener('click',()=>goTo(142.5,-44.5,0));")
open(p,'w').write(src);print('ok',len(src))
