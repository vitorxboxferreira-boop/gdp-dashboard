# v3.1: monumentos refeitos pelas fotos (Cristo, Liberdade, pirâmides, cruzeiro, megaloja), mundo mais alto,
# praia com banhistas de roupa de banho e vendedores (cachorro-quente, picolé, churros, coco). Uso: patch12.py index.html (depois do patch11)
import sys,re
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v3.0','mobiliada para explorar · v3.1')
R("v:13,c3:","v:14,c3:")
R("isNewVer=s.v!==13;","isNewVer=s.v!==14;")
R("'Metros Quadrados 3.0: pirâmides, praia com cruzeiro, Estátua da Liberdade, Cristo Redentor no morro e a Megaloja — use os botões do menu.'",
  "'Metros Quadrados 3.1: monumentos refeitos, praia cheia de banhistas e vendedores de cachorro-quente, picolé, churros e coco — use os botões do menu.'")
R("const H=96,","const H=128,")

# ---------- carrinhos de vendedor ----------
R("\nconst NB=BL.length;",r"""
{const W=[[1.5,0,3,3,3,6,108],[13,0,3,14.5,3,6,108],[1.5,0,10,3,3,13,108],[13,0,10,14.5,3,13,108]],UMB=(a,b)=>[[7.5,12,7.5,8.5,28,8.5,101],[-1,27,-1,17,28.4,17,a],[1,28.4,1,15,29.6,15,b],[5,29.6,5,11,30.4,11,a]],C2=[[0,0,0],[0,1,0]];
 regF({k:'hotdog',n:'Carrinho de cachorro-quente',cat:5,rot:4,cells:C2,b:[...W,[1,3,3,15,11,13,[44,33,44,33]],[1,11,3,15,12,13,45],[2.5,12,5,13.5,12.6,11,40],[3,12.6,6,8,13.6,7,33],[9,12.6,6,13,13.6,7,33],[3,12.6,9,13,13.4,10,35],...UMB(33,32)]});
 regF({k:'picole',n:'Carrinho de picolé',cat:5,rot:4,cells:C2,b:[...W,[2,3,3,14,12,13,[32,34,34,34]],[2,12,3,14,12.6,13,32],[4,3.5,13,12,10,13.4,[34,32,32,32]],...UMB(35,32)]});
 regF({k:'churros',n:'Carrinho de churros',cat:5,rot:4,cells:C2,b:[...W,[1,3,3,15,10,13,[40,41,41,41]],[2,10,4,14,15,12,11],[3,10.4,6,13,11.4,7,40],[3,10.4,8.5,13,11.4,9.5,40],[3,12,7,13,13,8,40],...UMB(33,35)]});
 regF({k:'coco',n:'Banca de coco',cat:5,rot:4,cells:C2,b:[[1,0,2,2.5,9,3.5,41],[13.5,0,2,15,9,3.5,41],[1,0,12.5,2.5,9,14,41],[13.5,0,12.5,15,9,14,41],[0,9,1,16,10,15,41],
   [2,10,3,6,13.5,7,111],[7,10,2.5,11,13.5,6.5,111],[11,10,6,15,13,10,111],[3,10,8,7,13,12,111],[8,10,9,12,13.5,13,111],[5,13,4,9,16,8,111],[9,13,8,12.5,15.5,11.5,111],...UMB(111,35)]});}
BL.push({n:'Letreiro Bem-vindo',t:[51,212,51]});CBL.bv0=BL.length-1;for(let k=1;k<4;k++){BL.push({n:'Letreiro Bem-vindo '+(k+1),t:[51,212+k,51]});CBL['bv'+k]=BL.length-1;}
const NB=BL.length;""")
R("/* atlas em alta:",r"""(function(){ // v3.1: letreiro BEM-VINDO
  const put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=255;}};
  try{const c=document.createElement('canvas');c.width=64;c.height=16;const g=c.getContext('2d');g.fillStyle='#0d3f9a';g.fillRect(0,0,64,16);g.fillStyle='#fff';g.font='bold 10px Arial, Helvetica, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('BEM-VINDO',32,8.5,62);
    const d=g.getImageData(0,0,64,16).data;for(let k=0;k<4;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=(y*64+k*16+x)*4;a.push([d[i],d[i+1],d[i+2]]);}put(212+k,a);}}catch(e){}
})();
/* atlas em alta:""")
R("for(let t=208;t<212;t++)EMB[t]=.2;","for(let t=208;t<216;t++)EMB[t]=.2;")

# ---------- banhistas: roupa de banho, deitados, vendedores ----------
R("function villLook(seed){","function villLook(seed,swim){")
R("L.belt=L.pants.map(v=>v*.55);return L;}",
  "L.belt=L.pants.map(v=>v*.55);\n  if(swim){const sw=pk([[.95,.2,.35],[.1,.45,.9],[.98,.82,.15],[.15,.7,.45],[.95,.45,.1],[.1,.1,.12],[.9,.9,.9]]);Object.assign(L,{swim:1,top:'none',bottom:'swim',sw,shirt:L.skin,c2:sw,pants:L.skin,shoes:L.skin,sole:L.skin.map(v=>v*.85),belt:sw,bag:null,cane:false,watch:false,necklace:false,glasses:ch(.4)?'sol':null,hat:ch(.25)?'sunhat':null});if(L.old&&ch(.5))L.top='none';}\n  return L;}")
R("else if(L.bottom==='skirt'||L.bottom==='dress')bx(lg,0,-.45,0,.17,.6,.18,sk);","else if(L.bottom==='skirt'||L.bottom==='dress'||L.swim)bx(lg,0,-.45,0,.17,.6,.18,sk);")
R("if(L.bottom==='skirt')bx(bb,0,.85,0,.5,.34,.32,c2);","if(L.bottom==='skirt')bx(bb,0,.85,0,.5,.34,.32,c2);if(L.swim){const swc=C(L.sw);bx(bb,0,.86,0,.475,.17,.275,swc);if(L.fem){bx(tb,0,1.31,.006,.475,.13,.275,swc);if(near)bx(tb,0,1.31,.143,.05,.05,.01,swc.map(v=>v*.7));}}")
R("let b=mmul(mT(m.x-ex,m.y-ey,m.z-ez),mRY(m.yaw));if(m.dead)","let b=mmul(mT(m.x-ex,m.y-ey,m.z-ez),mRY(m.yaw));if(m.lie)b=mmul(b,mmul(mT(0,.17,.9),mRX(-1.5708)));if(m.dead)")
R("m.walk+=Math.hypot(m.vx,m.vz)*dt*3.2;}}","if(m.anchor){m.x=m.anchor[0];m.z=m.anchor[2];m.y=m.anchor[1]+(m.bob?Math.sin(m.t*1.7+m.anchor[0])*.07:0);m.vx=m.vy=m.vz=0;if(m.lie||m.vend)m.yaw=m.fx.yaw;}\n    m.walk+=Math.hypot(m.vx,m.vz)*dt*3.2;}}")
R("function talk(m){","function talk(m){if(m.say){const now=performance.now();if(now-talkT<2500)return;talkT=now;hint(m.say,4000);sfx(520,700,.08,'sine',.05);sfx(700,560,.1,'sine',.04);return;}")
R("if(ns&&ns.v.kind==='c'&&ns.d<260){","if(ns&&ns.v.kind==='c'&&ns.d<420){if(ns.v.fixed)for(const f of ns.v.fixed){if(Math.hypot(f.x-P.x,f.z-P.z)>55||mobs.some(m=>m.fx===f)||!chunks.get(key(f.x>>4,f.z>>4)))continue;\n    const m=addMob('v',f.x+.5,f.y,f.z+.5);m.fx=f;m.look=villLook(f.seed,f.swim);m.h=1.8*m.look.sc;m.yaw=f.yaw;m.idle=1e9;m.wt=1e9;m.city=ns.v.walk;m.home=[f.x,f.z];m.anchor=[f.x+.5,f.y,f.z+.5];m.lie=f.lie;m.say=f.say;m.bob=f.bob;m.vend=f.vend;}\n  ")
R("const m=addMob('v',x+.5,CITY_H,z+.5);m.home=[x,z];m.city=ns.v.walk;}}}","const m=addMob('v',x+.5,CITY_H,z+.5);m.home=[x,z];m.city=ns.v.walk;if(x>=88&&z>=54&&z<=92){m.look=villLook(Math.random()*1e9|0,true);m.h=1.8*m.look.sc;}}}}")

# ---------- monumentos refeitos ----------
a=src.index("   const liberty=");b=src.index("   const palm=")
src=src[:a]+r"""   const RAST0=RAST;
   const liberty=(x,y,z,s)=>{const T=34,DK=9,pr=[{lo:[-6.6,-15,-6.6],hi:[6.6,-12.6,6.6],m:CBL.conc},{lo:[-4.4,-12.6,-4.4],hi:[4.4,-2.2,4.4],m:T},{lo:[-4.5,-8.8,-4.5],hi:[4.5,-5.6,4.5],m:DK}];
     for(const k of [-3,-1.5,0,1.5,3]){pr.push({lo:[k-.4,-8.8,-4.62],hi:[k+.4,-5.6,4.62],m:T},{lo:[-4.62,-8.8,k-.4],hi:[4.62,-5.6,k+.4],m:T});}
     pr.push({lo:[-4.9,-5.6,-4.9],hi:[4.9,-4.7,4.9],m:T},{lo:[-4.9,-12.6,-4.9],hi:[4.9,-11.7,4.9],m:T},{lo:[-4.8,-2.8,-4.8],hi:[4.8,-2,4.8],m:T},{lo:[-3.5,-2,-3.5],hi:[3.5,0,3.5],m:T},
       {f:[0,0],y0:0,y1:11,r0:[2.8,2.45],r1:[2.05,1.75],m:CU},{f:[0,0],y0:10.9,y1:13.4,r0:[2.05,1.75],r1:[1.9,1.5],m:CU},
       {c:[-1.9,13,.6],d:[1.3,6.5,1.3],r:.72,m:CU},{c:[1.6,1,1.6],d:[1.8,8,1.4],r:.5,m:CU},
       {c:[0,13.2,0],d:[0,14.1,0],r:.62,m:CU},{e:[0,14.7,0],r:[1.12,1.35,1.15],m:CU},{e:[0,15.45,0],r:[1.3,.38,1.3],m:CU},
       {c:[1.5,13.1,0],d:[1.9,20.4,.2],r:.55,m:CU},{e:[1.95,20.8,.2],r:[.62,.62,.62],m:CU},{c:[1.95,21,.2],d:[2,22.5,.2],r:.32,m:31},{e:[2,22.8,.2],r:[.7,.28,.7],m:31},{e:[2,23.5,.2],r:[.45,.75,.45],m:18},
       {c:[-1.6,12.6,0],d:[-2.3,9.6,.8],r:.5,m:CU},{lo:[-3.1,7.6,.3],hi:[-1.75,12,1.5],m:CU});
     for(let k=0;k<7;k++){const ang=(k-3)*.45,dir=[Math.sin(ang),.32,Math.cos(ang)];pr.push({c:[dir[0]*1.1,15.4+dir[1]*1.1,dir[2]*1.1],d:[dir[0]*3.2,15.4+dir[1]*3.2,dir[2]*3.2],r:.3,m:CU});}
     RAST(pr,x+.5,y+15*s,z+.5,s);};
   const cristo=(x,y,z,s)=>{const pr=[{lo:[-8,-9.5,-8],hi:[8,-8,8],m:CBL.conc},{lo:[-3.4,-8,-3.4],hi:[3.4,0,3.4],m:9},{lo:[-3.7,-1,-3.7],hi:[3.7,0,3.7],m:CBL.conc},
       {f:[0,0],y0:0,y1:18.6,r0:[2.75,2.25],r1:[2.45,2.0],m:SB},{f:[0,0],y0:18.5,y1:22.6,r0:[2.45,2.0],r1:[3.3,2.15],m:SB},{e:[0,22.6,0],r:[3.7,1.7,2.1],m:SB},
       {c:[-14,22.7,0],d:[14,22.7,0],r:.95,m:SB},{e:[-14.7,22.7,.2],r:[1,1,.7],m:SB},{e:[14.7,22.7,.2],r:[1,1,.7],m:SB},
       {c:[0,24,0],d:[0,25.1,0],r:.95,m:SB},{e:[0,26.5,.1],r:[1.35,1.65,1.4],m:SB},{e:[0,27.2,-.1],r:[1.4,1.15,1.45],m:SB}];
     for(const sd of [-1,1])pr.push({e:[sd*5,21.2,0],r:[2.7,2.3,1.25],m:SB},{e:[sd*8.5,21.8,0],r:[2.5,1.5,.95],m:SB},{e:[sd*11.6,22.2,0],r:[1.7,1,.85],m:SB});
     RAST(pr,x+.5,y+9.5*s,z+.5,s);};
"""+src[b:]
a=src.index("   // ---- deserto com 3 pirâmides ----");b=src.index("liberty(142,G,-49,.62);}}")+len("liberty(142,G,-49,.62);}}")
src=src[:a]+r"""   V.fixed=V.fixed||[];
   // ---- deserto com 3 pirâmides (inclinação real ~52°) ----
   for(let x=176;x<=340;x++)for(let z=-70;z<=42;z++){P2(x,G-1,z,4);const du=Math.sin(x*.09)*Math.cos(z*.07);if(du>.82&&(x+z)%3===0)P2(x,G,z,4);}
   for(const [cx,cz,hb,cap] of [[222,-18,30,0],[270,-36,28,1],[306,-52,15,0],[322,-30,5,0],[322,-40,5,0],[330,-50,4,0]]){const h=Math.round(hb*1.27);
     for(let k=0;k<=h;k++){const r=Math.round(hb*(1-k/h));for(let dx=-r;dx<=r;dx++)for(let dz=-r;dz<=r;dz++)if(Math.abs(dx)===r||Math.abs(dz)===r||k===h)P2(cx+dx,G+k,cz+dz,cap&&k>h*.8?CBL.pbeg:((dx*7+dz*3+k*5)%17===0?CBL.pbeg:34));}}
   for(const [x,z] of [[190,24],[240,30],[300,20],[200,-60]])palm(x,z,6);
   for(let x=176;x<=200;x+=4)walk.push([x,36]);
   // ---- praia (Copacabana): calçadão, areia, banhistas, vendedores, mar raso e fundo ----
   const PL=[[96,'Hmm, picolé de limão!'],[0,'A água tá uma delícia!'],[0,'Bora dar um mergulho?'],[0,'Que sol, hein!'],[0,'Cuidado com a onda!'],[0,'Passa o protetor aí!']];
   let sd=1;const RS=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};
   for(let x=88;x<=345;x++){const shore=86+Math.round(Math.sin(x*.07)*2);
     for(let z=44;z<=330;z++){if(z<50)P2(x,G-1,z,1);else if(z<=53)P2(x,G-1,z,CBL.pedp);else if(z<shore)P2(x,G-1,z,4);
       else if(z<shore+9){P2(x,G-1,z,WATER);P2(x,G-2,z,4);P2(x,G-3,z,4);P2(x,G-4,z,4);}
       else{P2(x,G-1,z,WATER);P2(x,G-2,z,WATER);P2(x,G-3,z,WATER);P2(x,G-4,z,4);}}
     if(x%4===0)walk.push([x,52]);if(x%14===3)FU(ID,x,G,53,'poste',0);if(x%14===10)FU(ID,x,G,51,'banco',0);if(x%7===5)walk.push([x,60+(x%19)]);
     if(x%6===2&&x<340){const z=shore+2+((x*7)%5);V.fixed.push({x,y:G-1,z,yaw:RS()*6.28,swim:1,bob:1,seed:x*977+z,say:PL[1+(x%5)][1]});}}
   for(let x=96;x<=340;x+=11){const z=64+(x%3)*5,c=[29,30,31,28][(x/11|0)%4];for(let y=G;y<G+3;y++)P2(x,y,z,6);
     for(let dx=-1;dx<=1;dx++)for(let dz=-1;dz<=1;dz++)P2(x+dx,G+3,z+dz,(dx+dz)&1?28:c);P2(x+2,G-1,z,c===28?30:c);P2(x+2,G-1,z+1,c===28?30:c);FU(ID,x-2,G,z+1,'cadeira',0);
     if((x/11|0)%2===0)V.fixed.push({x:x+2,y:G,z,yaw:0,swim:1,lie:1,seed:x*31+7,say:'Tô pegando um bronze, não me atrapalha!'});
     else V.fixed.push({x:x-2,y:G,z:z+3,yaw:0,swim:1,seed:x*53+1,say:'Hoje a praia tá lotada!'});}
   for(let x=92;x<=340;x+=17)palm(x,57,7);
   for(const [x,k,say] of [[150,'hotdog','Olha o cachorro-quente! Completo, com purê e batata palha!'],[186,'picole','Olha o picolé! Tem de limão, morango e chocolate!'],
       [222,'churros','Churros quentinho, recheado com doce de leite!'],[258,'coco','Olha o coco gelado! Coquinho verde, geladinho!'],[294,'picole','Picolé, sorvete, açaí! Vai um aí?'],[118,'coco','Água de coco! Geladinha!']]){
     FU(ID,x,G,55,k,2);V.fixed.push({x,y:G,z:56,yaw:Math.PI,seed:x*13+k.length,say,vend:1});}
   for(const qx of [130,210,290]){for(let x=qx;x<=qx+5;x++)for(let z=60;z<=64;z++){P2(x,G-1,z,8);P2(x,G+3,z,8);if((x===qx||x===qx+5)&&(z===60||z===64))for(let y=G;y<G+3;y++)P2(x,y,z,6);}
     for(let x=qx+1;x<=qx+4;x++)FU(ID,x,G,61,'balcao',0);FU(ID,qx+2,G,60,'geladeira',0);}
   {const lx=250,lz=78;for(const [dx,dz] of [[0,0],[2,0],[0,2],[2,2]])for(let y=G;y<G+4;y++)P2(lx+dx,y,lz+dz,6);for(let dx=-1;dx<=3;dx++)for(let dz=-1;dz<=3;dz++){P2(lx+dx,G+4,lz+dz,8);P2(lx+dx,G+7,lz+dz,29);}
    FU(ID,lx+1,G+5,lz+1,'cadeira',0);V.fixed.push({x:lx+1,y:G+5,z:lz+2,yaw:0,seed:7,say:'Salva-vidas de plantão! Nada só até a bandeira.'});}
   // ilha com a Estátua da Liberdade
   {const ix=286,iz=232;for(let dx=-12;dx<=12;dx++)for(let dz=-12;dz<=12;dz++){const d=Math.hypot(dx,dz);if(d>11.5)continue;for(let y=G-4;y<G-1;y++)P2(ix+dx,y,iz+dz,4);P2(ix+dx,G-1,iz+dz,d<9.5?CBL.calc:4);}
    liberty(ix,G,iz,1.7);for(const [dx,dz] of [[-10,-3],[9,5],[-5,9]])palm(ix+dx,iz+dz,5);}
   // cruzeiro (casco longo, muitos andares de varandas, proa arredondada e chaminé escura)
   {const cx=190,cz=186,L=62,HW=9,WH=CBL.pbra,GL=CBL.vpre;
    const hw=x=>{const f=x-cx;return f>L-22?Math.max(1,Math.round(HW*Math.sqrt(Math.max(0,(L-f)/22)))):f<-L+2?HW-1:HW;};
    for(let x=cx-L;x<=cx+L;x++){const w=hw(x);for(let dz=-w;dz<=w;dz++)for(let y=G-3;y<=G+5;y++){const side=Math.abs(dz)===w||x===cx-L;
      P2(x,y,cz+dz,y<G-1?29:!side?WH:(y===G+1||y===G+3)&&(x&1)?GL:WH);}}
    for(let lv=0;lv<15;lv++){const y=G+6+lv,xs=cx-L+3+Math.max(0,lv-9)*3,xe=cx+L-24-Math.max(0,lv-11)*2;
      for(let x=xs;x<=xe;x++){const w=Math.min(hw(x),HW)-(lv>12?1:0);for(let dz=-w;dz<=w;dz++){const shell=Math.abs(dz)===w||x===xs||x===xe;P2(x,y,cz+dz,shell&&(lv%2===0)&&lv<13?GL:WH);}}}
    for(let x=cx-L+6;x<=cx+L-30;x+=7)for(let k=0;k<4;k++)for(const s of [-1,1])P2(x+k,G+7,cz+s*(HW+1),CBL.laranja);
    for(let x=cx-30;x<=cx+20;x++)for(let dz=-6;dz<=6;dz++)P2(x,G+21,cz+dz,(x>cx-12&&x<cx-2&&Math.abs(dz)<=3)?WATER:(x>cx+4&&x<cx+12&&Math.abs(dz)<=2?WATER:CBL.taco));
    for(let x=cx-44;x<=cx-34;x++)for(let dz=-4;dz<=4;dz++)for(let y=G+21;y<=G+27;y++)if(Math.abs(dz)<=4-Math.max(0,y-G-25)*2)P2(x,y,cz+dz,y>=G+26?28:CBL.asfa);
    for(let dz=-HW-2;dz<=HW+2;dz++)for(let y=G+18;y<=G+19;y++)P2(cx+L-25,y,cz+dz,y===G+18?GL:WH);}
   // ---- morro com o Cristo Redentor ----
   {const mx=230,mz=-130,MR=42,MH=24;
    for(let dx=-MR;dx<=MR;dx++)for(let dz=-MR;dz<=MR;dz++){const d=Math.hypot(dx,dz);if(d>MR)continue;const n=Math.sin(dx*.31)*Math.cos(dz*.27)*1.6,h=d<9?MH:Math.max(0,Math.round(MH*Math.pow(1-(d-9)/(MR-9),1.3)+(d>12?n:0)));
      for(let y=0;y<h;y++)P2(mx+dx,G+y,mz+dz,d<9&&y===h-1?CBL.conc:y===h-1?(h>MH-4&&d<14?3:1):(h-y<3?2:3));
      if(h>2&&d>11&&((dx*7+dz*13)%23===0))for(let t=0;t<5;t++)P2(mx+dx,G+h+t,mz+dz,t<3?6:7);}
    cristo(mx,G+MH,mz,1);}
   // ---- megaloja (prédio branco com pórtico de colunas e frontão, como na foto) com réplica da Estátua da Liberdade ----
   {const X0=104,X1=166,Z0=-82,Z1=-62;
    for(let x=96;x<=170;x++)for(let z=-84;z<=-44;z++)P2(x,G-1,z,(z>-62)?((x-100)%4===0&&z>-54&&z<-46?CBL.vaga:CBL.asfa):1);
    for(let x=X0;x<=X1;x++)for(let z=Z0;z<=Z1;z++){const edge=x===X0||x===X1||z===Z0||z===Z1;P2(x,G-1,z,CBL.piso);P2(x,G+10,z,CBL.pbra);if(edge)for(let y=G;y<=G+9;y++)P2(x,y,z,CBL.pbra);}
    for(const bx0 of [108,153])for(let x=bx0;x<bx0+5;x++)for(let y=G+3;y<=G+7;y++)P2(x,y,Z1,30);
    for(let x=126;x<=144;x++)for(let y=G;y<=G+3;y++)P2(x,y,Z1,(x-126)%4===0?CBL.pbra:(y===G+3?CBL.pbra:10));for(let x=134;x<=136;x++)for(let y=G;y<=G+2;y++)P2(x,y,Z1,0);
    for(let k=0;k<4;k++)P2(133+k,G+5,Z1,CBL['bv'+k]);
    for(let x=124;x<=146;x+=4)for(let y=G;y<=G+9;y++){P2(x,y,Z1+5,CBL.pbra);P2(x+1,y,Z1+5,CBL.pbra);}
    for(let x=123;x<=148;x++)for(let z=Z1+1;z<=Z1+6;z++)P2(x,G+10,z,CBL.pbra);
    for(let k=0;k<=8;k++)for(let x=123+Math.round(k*1.5);x<=148-Math.round(k*1.5);x++)for(let z=Z1+1;z<=Z1+6;z++)P2(x,G+11+k,z,CBL.pbra);
    for(let k=0;k<4;k++)P2(134+k,G+13,Z1+6,CBL['mg'+k]);
    for(let x=110;x<=160;x+=3)for(const z of [-79,-75])if(x<128||x>142)FU(ID,x,G,z,'prateleira',0);
    for(const [x,k] of [[130,'sofa'],[134,'cama'],[138,'mesa'],[141,'geladeira']])FU(ID,x,G,-78,k,0);
    for(let x=110;x<=122;x+=3)FU(ID,x,G,-66,'caixa',0);for(let x=X0+3;x<=X1-3;x+=6)for(let z=-79;z<=-65;z+=5)FU(ID,x,G+9,z,'lumgalpao');
    for(let y=G;y<=G+14;y++)P2(160,y,-56,101>0?CBL.conc:0);P2(160,G+14,-55,29);P2(160,G+13,-55,29);
    V.inside.push([130,G,-70],[145,G,-72],[155,G,-68]);liberty(102,G,-50,.85);}}"""+src[b:]

# ---------- botões que levam aos novos ângulos ----------
R("$('bCristo').addEventListener('click',()=>goTo(230.5,-85.5,0));","$('bCristo').addEventListener('click',()=>goTo(230.5,-84.5,0));")
open(p,'w').write(src);print('ok',len(src))
