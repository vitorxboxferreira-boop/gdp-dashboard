# v2.9: Beira-Rio e Arena como nas fotos, marquise do Atacadão, DAE (água e esgoto) e personagem em 3ª pessoa. Uso: patch10.py index.html
import sys
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.8','mobiliada para explorar · v2.9')
R("v:11,st:structOn?1:0","v:12,c3:cam3?1:0,st:structOn?1:0")
R("isNewVer=s.v!==11;","isNewVer=s.v!==12;cam3=!!s.c3;")
R("'Metros Quadrados 2.8: Beira-Rio com a cobertura de folhas, Arena do Grêmio com o nome na fachada e o Atacadão laranja — use os botões do menu.'",
  "'Metros Quadrados 2.9: agora dá para ver o seu personagem — aperte V (ou o botão ◎) para trocar entre 1ª e 3ª pessoa. Visite também o DAE, a oeste da cidade.'")

# ---------- blocos novos (no fim) e texturas ----------
R("\nconst NB=BL.length;",r"""
/* v2.9 */
BL.push({n:'Esgoto',t:[197,197,197],liq:1,tr:1});CBL.esgoto=BL.length-1;
for(let r=0;r<2;r++)for(let c=0;c<4;c++){BL.push({n:'Letreiro DAE '+(r*4+c+1),t:[51,198+r*4+c,51]});CBL['dae'+(r*4+c)]=BL.length-1;}
const NB=BL.length;""")
R("/* atlas em alta:",r"""(function(){ // v2.9: esgoto e letreiro DAE
  const put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=255;}};
  {const R=mulberry(808),a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const k=.9+R()*.2+(((x+y*3)%11)<2?.15:0);a.push([104*k,92*k,52*k]);}put(197,a);}
  try{const c=document.createElement('canvas');c.width=64;c.height=32;const g=c.getContext('2d');g.fillStyle='#0b5fa8';g.fillRect(0,0,64,32);g.fillStyle='#fff';g.fillRect(0,0,64,2);g.fillRect(0,30,64,2);
    g.textAlign='center';g.textBaseline='middle';g.font='bold 17px Arial, sans-serif';g.fillText('DAE',32,12);g.font='bold 6px Arial, sans-serif';g.fillText('ÁGUA E ESGOTOS',32,25,60);
    const d=g.getImageData(0,0,64,32).data;for(let r=0;r<2;r++)for(let k=0;k<4;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=((r*16+y)*64+k*16+x)*4;a.push([d[i],d[i+1],d[i+2]]);}put(198+r*4+k,a);}}catch(e){}
})();
/* atlas em alta:""")
R("for(let t=88;t<100;t++)EMB[t]=.2;","for(let t=88;t<100;t++)EMB[t]=.2;for(let t=198;t<206;t++)EMB[t]=.2;EMB[197]=.6;")
# letreiro do Atacadão: faixa branca com letras verdes
R("g.fillStyle='#e8501c';g.fillRect(0,0,128,32);g.fillStyle='#c4161c';g.fillRect(0,0,128,4);g.fillRect(0,28,128,4);","g.fillStyle='#f6f6f2';g.fillRect(0,0,128,32);g.fillStyle='#e8501c';g.fillRect(0,0,128,2);g.fillRect(0,30,128,2);")
R("g.fillStyle='#ffffff';g.font='bold 22px Arial, Helvetica, sans-serif';","g.fillStyle='#1d7a4c';g.font='bold 22px Arial, Helvetica, sans-serif';")

# ---------- terreno plano também no DAE ----------
R("const FLATR=[[86,156,-36,36],[-162,82,86,218],[-82,82,-178,-86]];","const FLATR=[[86,156,-36,36],[-162,82,86,218],[-82,82,-178,-86],[-160,-86,-36,36]];")

# ---------- marquise do Atacadão e DAE ----------
R("IN2(133,18);IN2(145,-1);}",r"""IN2(133,18);IN2(145,-1);
   // marquise laranja na frente, com estacionamento coberto
   for(let x=99;x<=117;x++)for(let z=-26;z<=26;z++)P2(x,G+6,z,CBL.laranja);
   for(let z=-27;z<=27;z++)for(let y=G+5;y<=G+7;y++)P2(98,y,z,CBL.laranja);
   for(let z=-7;z<=6;z++)for(let y=G+5;y<=G+7;y++)P2(98,y,z,CBL.pbra);
   for(let r=0;r<2;r++)for(let k=0;k<8;k++)P2(98,G+7-r,-4+k,CBL['sa'+(r*8+k)]);
   for(const x of [101,108,115])for(let z=-24;z<=24;z+=8)for(let y=G;y<=G+5;y++)P2(x,y,z,CBL.asfa);
   for(const x of [103,112])for(let z=-22;z<=22;z+=6)FU(ID,x,G+5,z,'lumgalpao');}
  /* ---------- DAE — Departamento de Água e Esgotos (oeste da cidade) ---------- */
  {const P2=(x,y,z,id)=>V.put(x,y,z,id);
   for(let x=-150;x<=-86;x++)for(let z=-32;z<=32;z++){let id=1;
     if(z>=-3&&z<=3&&x>=-142)id=(z===-3||z===3)?CBL.calc:z===0?CBL.fxlo:CBL.asfa;
     if(x>-92&&(z<-3||z>3))continue;
     P2(x,G-1,z,id);if(x<=-92&&(x===-150||z===-32||z===32)&&!(z>=-3&&z<=3))P2(x,G,z,7);}
   for(let x=-142;x<=-86;x+=4){walk.push([x,-3]);walk.push([x,3]);}
   for(let x=-136;x<=-96;x+=12){FU(ID,x,G,-3,'poste',0);FU(ID,x+6,G,3,'poste',2);}
   // prédio administrativo (2 andares)
   const BX0=-112,BX1=-96,BZ0=6,BZ1=16;
   for(let x=BX0;x<=BX1;x++)for(let z=BZ0;z<=BZ1;z++){const edge=x===BX0||x===BX1||z===BZ0||z===BZ1;P2(x,G-1,z,CBL.piso);P2(x,G+3,z,CBL.conc);P2(x,G+7,z,CBL.conc);
     if(!edge){P2(x,G+3,z,CBL.piso);continue;}
     for(let y=G;y<=G+6;y++){if(y===G+3)continue;const win=(y===G+1||y===G+5)&&((x+z)%3!==0)&&!(x===BX0||x===BX1)&&!(z===BZ0||z===BZ1)?0:((y===G+1||y===G+5)&&(x+z)%3!==0);P2(x,y,z,win?10:(y===G+2||y===G+6)?30:CBL.pbra);}}
   for(let x=-106;x<=-103;x++)for(let y=G;y<=G+1;y++)P2(x,y,BZ0,0);
   for(let r=0;r<2;r++)for(let k=0;k<4;k++)P2(-102-k,G+9-r,BZ0,CBL['dae'+(r*4+k)]);for(let k=0;k<4;k++)P2(-102-k,G+8,BZ0+1,CBL.pbra);
   for(const [x,z] of [[-110,9],[-110,13],[-98,9],[-98,13]]){FU(ID,x,G,z,'escrivaninha',x<-104?1:3);FU(ID,x,G+1,z,'notebook',x<-104?1:3);FU(ID,x+(x<-104?1:-1),G,z,'cadeira',x<-104?3:1);}
   for(let x=-107;x<=-102;x++)FU(ID,x,G,11,'balcao',0);FU(ID,-104,G+1,11,'notebook',0);FU(ID,-111,G,7,'vaso');FU(ID,-97,G,7,'vaso');FU(ID,-104,G,15,'lixeira');
   for(const x of [-108,-100])for(const z of [9,13]){FU(ID,x,G+2,z,'lumteto');FU(ID,x,G+6,z,'lumteto');}
   for(const [x,z] of [[-110,10],[-100,15]])FU(ID,x,G+4,z,'escrivaninha',x<-104?1:3);
   V.inside.push([-104,G,8],[-108,G,12],[-100,G,12]);
   // caixa d'água elevada
   {const cx=-126,cz=16;for(let y=G;y<=G+12;y++)for(let dx=-1;dx<=1;dx++)for(let dz=-1;dz<=1;dz++)P2(cx+dx,y,cz+dz,CBL.conc);
    for(let y=G+13;y<=G+20;y++){const r=y>=G+19?(y===G+20?1.6:3.2):4.6;for(let dx=-5;dx<=5;dx++)for(let dz=-5;dz<=5;dz++){const d=Math.hypot(dx,dz);if(d<=r)P2(cx+dx,y,cz+dz,y===G+16||y===G+17?30:y>=G+19?CBL.conc:28);}}}
   // ETA: floculadores, decantadores e filtros (água limpa)
   for(let x=-146;x<=-132;x++)for(let z=6;z<=26;z++){const wall=x===-146||x===-132||z===6||z===26||z===13||z===20||(z>20&&(x===-141||x===-137));
     for(let y=G-3;y<=G;y++)P2(x,y,z,wall?CBL.conc:(y===G?0:(z>20&&y===G-3?4:WATER)));}
   for(let x=-146;x<=-132;x+=7)for(let z=6;z<=26;z+=20)FU(ID,x,G+1,z,'poste',z>10?2:0);
   // ETE: tanque de aeração (lodos ativados) e decantadores circulares
   for(let x=-148;x<=-138;x++)for(let z=-28;z<=-8;z++){const wall=x===-148||x===-138||z===-28||z===-8||z===-18;for(let y=G-3;y<=G;y++)P2(x,y,z,wall?CBL.conc:(y===G?0:CBL.esgoto));}
   for(const [cx,cz] of [[-126,-18],[-108,-18]]){for(let dx=-8;dx<=8;dx++)for(let dz=-8;dz<=8;dz++){const d=Math.hypot(dx,dz),x=cx+dx,z=cz+dz;if(d>7.6)continue;
       if(d>6.6){for(let y=G-3;y<=G;y++)P2(x,y,z,CBL.conc);}else{for(let y=G-3;y<=G-1;y++)P2(x,y,z,d<1.2?CBL.conc:(y===G-3?CBL.conc:WATER));P2(x,G,z,d<1.2?CBL.conc:0);}
       if(dz===0&&dx>=0&&d<=7.6)P2(x,G+1,z,CBL.conc);}
     P2(cx,G+1,cz,CBL.conc);P2(cx,G+2,cz,CBL.telc);}
   for(let x=-137;x<=-134;x++)P2(x,G+1,-18,CBL.telc);for(let x=-117;x<=-116;x++)P2(x,G+1,-18,CBL.telc);
   for(const [x,z] of [[-150+4,-6],[-122,-30],[-96,-28],[-96,28],[-120,30]]){for(let y=0;y<5;y++)P2(x,G+y,z,6);for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++)for(let dz=-2;dz<=2;dz++)if(dx*dx+dy*dy*1.4+dz*dz<=5.2&&(dx||dz||dy>=1))P2(x+dx,G+4+dy,z+dz,7);}
   for(let x=-92;x<=-86;x++)for(let z=-3;z<=3;z++)P2(x,G-1,z,(z===-3||z===3)?CBL.calc:z===0?CBL.fxlo:CBL.asfa);}""")

# menu: botão DAE
R('<button id="bEst1" class="alt">Beira-Rio</button><button id="bEst2" class="alt">Arena do Grêmio</button><br>',
  '<button id="bEst1" class="alt">Beira-Rio</button><button id="bEst2" class="alt">Arena do Grêmio</button><br>\n  <button id="bDae" class="alt">DAE (água e esgoto)</button><br>')
R("$('bEst1').addEventListener(","$('bDae').addEventListener('click',()=>goTo(-90.5,.5,Math.PI/2));\n$('bEst1').addEventListener(")

# ---------- personagem em 3ª pessoa ----------
R("/* ================= física de blocos:",r"""/* ================= personagem do jogador e câmera em 3ª pessoa ================= */
let cam3=false;
const PLOOK={kid:false,old:false,fem:false,sc:1,skin:[.86,.64,.48],hair:[.16,.1,.07],eye:[.3,.18,.08],shirt:[.96,.96,.96],c2:[.9,.22,.2],jk:[.16,.32,.62],
  pants:[.2,.28,.48],shoes:[.96,.96,.96],sole:[.85,.2,.2],top:'jacket',bottom:'pants',style:0,hat:'cap',hc:[.86,.18,.16],glasses:null,beard:null,bag:'mochila',bagc:[.22,.24,.28],
  watch:true,earrings:false,necklace:false,cane:false,balloon:null,bp:3.3,belt:[.1,.12,.22]};
const PLM={type:'v',look:PLOOK,x:0,y:0,z:0,yaw:0,t:0,walk:0,hurt:0,dead:false,greetT:0,h:1.8,look2:0};
function toggleCam(){cam3=!cam3;saveDirty=true;hint(cam3?'Câmera em 3ª pessoa':'Câmera em 1ª pessoa',1400);}
/* ================= física de blocos:""")
R("const ex=P.x,ey=P.y+EYE+","let ex=P.x,ey=P.y+EYE+")
R("const f=[-sy*cp,sp,-cy*cp],r=[cy,0,-sy],u=[sy*sp,cp,cy*sp];",
  "const f=[-sy*cp,sp,-cy*cp],r=[cy,0,-sy],u=[sy*sp,cp,cy*sp];\n"
  "  if(cam3&&played){PLM.x=P.x;PLM.y=P.y;PLM.z=P.z;PLM.yaw=P.yaw+Math.PI;PLM.walk=walkT*1.6;PLM.t=performance.now()/1000;PLM.hurt=hurtA>.5?.1:0;"
  "let dd=4.4;for(let s=.4;s<=4.4;s+=.2){if(solidAt(Math.floor(ex-f[0]*s+r[0]*.6),Math.floor(ey-f[1]*s),Math.floor(ez-f[2]*s+r[2]*.6))){dd=Math.max(.4,s-.4);break;}}"
  "ex+=-f[0]*dd+r[0]*.6*dd/4.4;ey+=-f[1]*dd+.25;ez+=-f[2]*dd+r[2]*.6*dd/4.4;}")
R("if(!dragons.length&&!shots.length&&!mobs.length&&!tnts.length&&!tracers.length)return;","if(!dragons.length&&!shots.length&&!mobs.length&&!tnts.length&&!tracers.length&&!(cam3&&played))return;")
R("  for(const m of mobs){const hr=m.hurt>0","  for(const m of (cam3&&played&&state==='play'?mobs.concat([PLM]):mobs)){const hr=m.hurt>0")
R("if(played&&hotbar[sel]===BAZ)","if(played&&!cam3&&hotbar[sel]===BAZ)")
R("else if(played&&hotbar[sel]>=ITEM0)","else if(played&&!cam3&&hotbar[sel]>=ITEM0)")
R("else if(played&&hotbar[sel]){","else if(played&&!cam3&&hotbar[sel]){")
R("if(e.code==='KeyF'&&!e.repeat)toggleFly();","if(e.code==='KeyF'&&!e.repeat)toggleFly();if(e.code==='KeyV'&&!e.repeat)toggleCam();")
R('<button class="tbtn sm" id="tFly" style="right:110px;top:10px">✈</button>','<button class="tbtn sm" id="tFly" style="right:110px;top:10px">✈</button>\n<button class="tbtn sm" id="tCam" style="right:160px;top:10px">◎</button>')
R("tbtn('tPlace',doPlace);","tbtn('tPlace',doPlace);tbtn('tCam',toggleCam);")
R("<b>F</b> — voar no criativo","<b>V</b> — câmera em 1ª ou 3ª pessoa<br><b>F</b> — voar no criativo")
R("'<b>Lado esquerdo</b> — arraste para andar<br>","'<b>Lado esquerdo</b> — arraste para andar<br><b>◎</b> — câmera em 1ª ou 3ª pessoa<br>")
R("window.__game={saveNow(){","window.__game={toggleCam,get cam3(){return cam3;},saveNow(){")
open(p,'w').write(src);print('ok',len(src))
