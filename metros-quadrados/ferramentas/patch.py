import sys,re
SP=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/'
src=open(sys.argv[1]).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
seg=lambda f:open(SP+f).read()

# ---------- nome e capa ----------
R('<title>Terra Cúbica</title>','<title>Metros Quadrados</title>\n<meta name="theme-color" content="#14202e">')
R('''<h1>TERRA CÚBICA</h1>
  <div class="sub">um mundo infinito de blocos, vilas e dragões · v1.02</div>''','''<div class="logo"><span class="lm">m²</span></div>
  <h1>METROS<br>QUADRADOS</h1>
  <div class="sub">uma cidade inteira mobiliada para explorar · v2.0</div>''')
R('''<button id="bNew" class="alt">Novo mundo</button><br>''','''<button id="bCity" class="alt">Ir para a cidade</button><br>
  <button id="bNew" class="alt">Novo mundo</button><br>''')
R("const SAVE_KEY='terra-cubica-v1';","const SAVE_KEY='metros-quadrados-v1';")
R("$('menu').innerHTML='<div class=\"box\"><h1>TERRA CÚBICA</h1>","$('menu').innerHTML='<div class=\"box\"><h1>METROS QUADRADOS</h1>")
R('h1{font-family:"Press Start 2P","Courier New",monospace;font-size:clamp(20px,5vw,34px);line-height:1.3;color:#b9f27a;text-shadow:0 3px 0 #3f7a26,0 6px 0 #1f3f15,0 10px 18px rgba(0,0,0,.5);margin-bottom:12px}',
  'h1{font-family:"Press Start 2P","Courier New",monospace;font-size:clamp(19px,4.6vw,32px);line-height:1.35;color:#ffd27a;text-shadow:0 3px 0 #b3562b,0 6px 0 #5e2a17,0 10px 18px rgba(0,0,0,.5);margin-bottom:12px;letter-spacing:1px}\n'
  '.logo{display:flex;justify-content:center;margin:-6px 0 10px}.lm{font-family:"Press Start 2P","Courier New",monospace;font-size:26px;color:#14202e;background:linear-gradient(#ffe39a,#ffb44a);border-radius:12px;padding:12px 14px 10px;box-shadow:0 4px 0 #b3562b,0 10px 22px rgba(0,0,0,.45)}\n'
  '.tabs{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:12px}.tabs button{min-width:0;font-size:17px;padding:5px 11px;margin:0;background:linear-gradient(#4b5068,#373b4f);box-shadow:0 3px 0 #20222f}.tabs button.on{background:linear-gradient(#f0a640,#c8742a);box-shadow:0 3px 0 #7a3f17}')
R('button{font:inherit;font-size:22px;color:#fff;background:linear-gradient(#5aa63a,#3c7d27);border:0;border-radius:8px;box-shadow:0 4px 0 #24521a,0 8px 16px rgba(0,0,0,.35);',
  'button{font:inherit;font-size:22px;color:#fff;background:linear-gradient(#f0a640,#c8742a);border:0;border-radius:8px;box-shadow:0 4px 0 #7a3f17,0 8px 16px rgba(0,0,0,.35);')
R('button:active{transform:translateY(3px);box-shadow:0 1px 0 #24521a}','button:active{transform:translateY(3px);box-shadow:0 1px 0 #7a3f17}')
R('<div class="sub" style="margin:4px 0 0">escolha um bloco para o espaço selecionado</div>\n  <div id="invgrid"></div>',
  '<div class="sub" style="margin:4px 0 0">escolha um item para o espaço selecionado · móveis viram de frente para você</div>\n  <div class="tabs" id="invtabs"></div>\n  <div id="invgrid"></div>')

# ---------- blocos: ids de 16 bits, itens a partir de 1000 ----------
R("{n:'Cama',t:[38,37,9]},{n:'Arenito',t:[39,39,39]}];\n","{n:'Cama',t:[38,37,9]},{n:'Arenito',t:[39,39,39]}];\n"+seg('seg_reg.js'))
R("const OPAQUE=new Uint8Array(NB), SOLID=new Uint8Array(NB), AOB=new Uint8Array(NB), PLANT=new Uint8Array(NB), EMIT=new Uint8Array(NB);",
  "const OPAQUE=new Uint8Array(NB), SOLID=new Uint8Array(NB), AOB=new Uint8Array(NB), PLANT=new Uint8Array(NB), EMIT=new Uint8Array(NB), MODEL=new Uint8Array(NB);")
R("SOLID[i]=(BL[i].liq||BL[i].pl)?0:1;AOB[i]=(OPAQUE[i]||i===7)?1:0;}","SOLID[i]=(BL[i].liq||BL[i].pl||BL[i].ns)?0:1;AOB[i]=(OPAQUE[i]||i===7)?1:0;MODEL[i]=BL[i].m?1:0;}")
R("const WATER=5,LAMP=18,BEDROCK=17,BAZ=100;","const ITEM0=1000,WATER=5,LAMP=18,BEDROCK=17,BAZ=1000;")
R("SWORD=101,BOW=102,PISTOL=103,SMG=104,SHOTGUN=105,GRENADE=106,MEAT=107;","SWORD=1001,BOW=1002,PISTOL=1003,SMG=1004,SHOTGUN=1005,GRENADE=1006,MEAT=1007;")
for a,b in [(100,'BAZ'),(101,'SWORD'),(102,'BOW'),(103,'PISTOL'),(104,'SMG'),(105,'SHOTGUN'),(106,'GRENADE'),(107,'MEAT')]:
    R(" %d:{n:'"%a," [%s]:{n:'"%b)
R("const nameOf=id=>id>=100?ITEMS[id].n:id?BL[id].n:'';","const nameOf=id=>id>=ITEM0?ITEMS[id].n:id?BL[id].n:'';")
R("const INV_ORDER=[SWORD,BOW,PISTOL,SMG,SHOTGUN,GRENADE,BAZ,MEAT,1,2,3,9,4,34,12,19,6,8,7,10,11,18,TORCH,TNT,32,BED,28,29,30,31,20,21,22,23,13,14,15,16,OBS,5,LAVA,17];",
  """const INV_TABS=[{n:'Blocos',ids:[1,2,3,9,4,34,12,19,6,8,7,10,11,18,TORCH,TNT,32,BED,28,29,30,31,20,21,22,23,13,14,15,16,OBS,5,LAVA,17]},
 {n:'Construção',ids:['piso','taco','pbra','pbeg','pazu','pver','pros','azul','telv','telc','conc','vpre','asfa','fxns','fxlo','zbns','zblo','calc','pedp','sm0','sm1','sm2','sm3','sp0','sp1','sp2','sp3','sl0','sl1','sl2','sl3'].map(k=>CBL[k])},
 {n:'Sala',ids:[]},{n:'Cozinha',ids:[]},{n:'Banheiro',ids:[]},{n:'Quarto',ids:[]},{n:'Cidade',ids:[]},{n:'Armas',ids:[SWORD,BOW,PISTOL,SMG,SHOTGUN,GRENADE,BAZ,MEAT]}];
for(const d of FD)INV_TABS[d.cat?d.cat+1:1].ids.push(d.id);
const baseOf=id=>BL[id]&&BL[id].fp?FD[BL[id].fp.d].id:id;
const isBed=id=>id===BED||!!(BL[id]&&BL[id].fp&&FD[BL[id].fp.d].bed);""")

# ---------- texturas novas ----------
R("const AVG=[null];","\n"+seg('seg_tex.js')+"const AVG=[null];")
R("const ICACHE={};function iconCanvas(id){const src=ICACHE[id]||(ICACHE[id]=iconMake(id)),c=document.createElement('canvas');c.width=c.height=32;",
  "const ICACHE={};function iconCanvas(id){const src=ICACHE[id]||(ICACHE[id]=iconMake(id)),c=document.createElement('canvas');c.width=c.height=src.width;")
R("  if(id>=100){ITEMS[id].i(g);return c;}","  if(id>=ITEM0){ITEMS[id].i(g);return c;}\n  if(MODEL[id])return iconModel(id);")
R("/* ================= ruído ================= */","""const TCACHE={};
function iconModel(id){const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  const d=FD[BL[id].fp.d],bs=[];d.cells.forEach((cl,pi)=>{for(const q of BL[d.ids[pi][0]].m)bs.push({b:[q.b[0]+cl[0]*16,q.b[1]+cl[1]*16,q.b[2]+cl[2]*16,q.b[3]+cl[0]*16,q.b[4]+cl[1]*16,q.b[5]+cl[2]*16],ft:q.ft});});
  const PR=(x,y,z)=>[(x-z)*.866,(x+z)*.5-y];let a=1e9,b=1e9,e=-1e9,f=-1e9;
  for(const q of bs)for(const x of [q.b[0],q.b[3]])for(const y of [q.b[1],q.b[4]])for(const z of [q.b[2],q.b[5]]){const p=PR(x,y,z);a=Math.min(a,p[0]);b=Math.min(b,p[1]);e=Math.max(e,p[0]);f=Math.max(f,p[1]);}
  const sc=58/Math.max(e-a,f-b,8),ox=32-(a+e)/2*sc,oy=32-(b+f)/2*sc,S=p=>[ox+p[0]*sc,oy+p[1]*sc];
  bs.sort((p,q)=>(p.b[0]+p.b[3]+p.b[2]+p.b[5]+p.b[1]+p.b[4])-(q.b[0]+q.b[3]+q.b[2]+q.b[5]+q.b[1]+q.b[4]));
  const face=(A,B,D,t,k)=>{const o=S(PR(...A)),u=S(PR(...B)),v=S(PR(...D)),key=t+'_'+k,tc=TCACHE[key]||(TCACHE[key]=tileCanvas(t,k));g.setTransform((u[0]-o[0])/16,(u[1]-o[1])/16,(v[0]-o[0])/16,(v[1]-o[1])/16,o[0],o[1]);g.drawImage(tc,0,0);g.setTransform(1,0,0,1,0,0);};
  for(const q of bs){const [x0,y0,z0,x1,y1,z1]=q.b;face([x0,y1,z0],[x1,y1,z0],[x0,y1,z1],q.ft[2],1);face([x1,y1,z1],[x1,y1,z0],[x1,y0,z1],q.ft[0],.78);face([x0,y1,z1],[x1,y1,z1],[x0,y0,z1],q.ft[4],.62);}
  return c;}

/* ================= ruído ================= */""")

# ---------- cidade: terreno plano, sem cavernas/árvores dentro ----------
R("""  let h=SEA+4+c*26+m*9+Math.pow(r,1.4)*150;
  return clamp(Math.round(h),3,H-10);
}""","""  let h=SEA+4+c*26+m*9+Math.pow(r,1.4)*150;
  const cd=Math.max(Math.abs(x+.5),Math.abs(z+.5))-CITY_R;if(cd<CITY_B){const t=cd<=0?0:cd/CITY_B,s=t*t*(3-2*t);h=CITY_H+(h-CITY_H)*s;}
  return clamp(Math.round(h),3,H-10);
}
const CITY_R=86,CITY_H=SEA+6,CITY_B=44,CROAD=7,CBLK=34,CX0=-85,CTOT=4*CBLK+5*CROAD;
const inCity=(x,z,m)=>Math.abs(x+.5)<=CITY_R+m&&Math.abs(z+.5)<=CITY_R+m;""")
R("function isCave(x,y,z){const a=","function isCave(x,y,z){if(inCity(x,z,26))return false;const a=")
R("const d=new Uint8Array(256*H),ox=cx*16,oz=cz*16;let top=SEA;","const d=new Uint16Array(256*H),ox=cx*16,oz=cz*16;let top=SEA;")
R("if(h>=SEA&&h<H-1&&d[((h-1)<<8)|ci]===1){","if(h>=SEA&&h<H-1&&d[((h-1)<<8)|ci]===1&&!inCity(wx,wz,1)){")
R("const wx=ox+x,wz=oz+z,r=hash2(wx,wz);if(r>.03)continue;","const wx=ox+x,wz=oz+z,r=hash2(wx,wz);if(r>.03||inCity(wx,wz,5))continue;")
R("function getStruct(gx,gz){","/* cidade */\n"+seg('seg_city.js')+"function getStruct(gx,gz){")
R("let v=villCache.get(k);if(v!==undefined)return v;v=null;const home=!gx&&!gz;\n  if(home||hash2(gx*91+7,gz*53+3)<.5){",
  "let v=villCache.get(k);if(v!==undefined)return v;v=null;const home=!gx&&!gz;\n  if(home){v=makeCity();villCache.set(k,v);return v;}\n  if(hash2(gx*91+7,gz*53+3)<.5){")
R("if(h<=SEA+2||h>60||b===2)continue;","if(h<=SEA+2||h>60||b===2||(Math.abs(x)<150&&Math.abs(z)<150))continue;")

# ---------- WebGL: atributo aT (UV livre) para os móveis ----------
R("function prog(vs,fs){const p=gl.createProgram();","function prog(vs,fs){const p=gl.createProgram();gl.bindAttribLocation(p,0,'aPos');")
R("const pMain=prog(`attribute vec3 aPos;attribute float aSky;attribute vec4 aUV;attribute vec4 aCol;","const pMain=prog(`attribute vec3 aPos;attribute float aSky;attribute vec4 aUV;attribute vec4 aCol;attribute vec2 aT;")
R("vUVD=vec3((aUV.xy+mix(vec2(0.002),vec2(0.998),vec2(cu,cv)))/16.0,length(p));","vUVD=vec3(aT.x>-0.5?aT:(aUV.xy+mix(vec2(0.002),vec2(0.998),vec2(cu,cv)))/16.0,length(p));")
R("const pLine=prog(`attribute vec3 aPos;uniform mat4 uMVP;uniform vec3 uOff;void main(){gl_Position=uMVP*vec4(aPos+uOff,1.0);}`","const pLine=prog(`attribute vec3 aPos;uniform mat4 uMVP;uniform vec3 uOff,uSc;void main(){gl_Position=uMVP*vec4(aPos*uSc+uOff,1.0);}`")
R("['l',pLine,['uMVP','uOff']]","['l',pLine,['uMVP','uOff','uSc']]")
R("sky:gl.getAttribLocation(pSky,'a'),line:gl.getAttribLocation(pLine,'aPos')};","sky:gl.getAttribLocation(pSky,'a'),line:gl.getAttribLocation(pLine,'aPos'),t:gl.getAttribLocation(pMain,'aT')};")
R("const pShadow=prog(`attribute vec3 aPos;attribute vec4 aUV;uniform mat4 uL;uniform vec3 uOff;varying vec2 vUV;\nvoid main(){float cu=mod(aUV.z,2.0),cv=mod(aUV.w,2.0);vUV=(aUV.xy+mix(vec2(0.002),vec2(0.998),vec2(cu,cv)))/16.0;",
  "const pShadow=prog(`attribute vec3 aPos;attribute vec4 aUV;attribute vec2 aT;uniform mat4 uL;uniform vec3 uOff;varying vec2 vUV;\nvoid main(){float cu=mod(aUV.z,2.0),cv=mod(aUV.w,2.0);vUV=aT.x>-0.5?aT:(aUV.xy+mix(vec2(0.002),vec2(0.998),vec2(cu,cv)))/16.0;")
R("A.shp=gl.getAttribLocation(pShadow,'aPos');A.shuv=gl.getAttribLocation(pShadow,'aUV');","A.shp=gl.getAttribLocation(pShadow,'aPos');A.shuv=gl.getAttribLocation(pShadow,'aUV');A.sht=gl.getAttribLocation(pShadow,'aT');")
R("  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ibo);gl.enableVertexAttribArray(A.shp);gl.enableVertexAttribArray(A.shuv);\n  const lim=(SH.R+44)*(SH.R+44);",
  "  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ibo);gl.enableVertexAttribArray(A.shp);gl.enableVertexAttribArray(A.shuv);gl.vertexAttrib2f(A.sht,-1,-1);\n  const lim=(SH.R+44)*(SH.R+44);")
R("gl.drawElements(gl.TRIANGLES,Math.min(MAXQ,ch.count-q)*6,gl.UNSIGNED_SHORT,0);}}\n  gl.disableVertexAttribArray(A.shp);gl.disableVertexAttribArray(A.shuv);gl.disable(gl.POLYGON_OFFSET_FILL);}",
  """gl.drawElements(gl.TRIANGLES,Math.min(MAXQ,ch.count-q)*6,gl.UNSIGNED_SHORT,0);}}
  gl.enableVertexAttribArray(A.sht);
  for(const ch of chunks.values()){if(!ch.fcount||!ch.fvbo)continue;const ox=ch.cx*16-SH.c[0],oz=ch.cz*16-SH.c[2];if((ox+8)*(ox+8)+(oz+8)*(oz+8)>lim)continue;gl.uniform3f(U.sh.uOff,ox,-SH.c[1],oz);
    gl.bindBuffer(gl.ARRAY_BUFFER,ch.fvbo);for(let q=0;q<ch.fcount;q+=MAXQ){const o=q*128;gl.vertexAttribPointer(A.shp,3,gl.FLOAT,false,32,o);gl.vertexAttribPointer(A.sht,2,gl.FLOAT,false,32,o+12);gl.vertexAttribPointer(A.shuv,4,gl.UNSIGNED_BYTE,false,32,o+20);gl.drawElements(gl.TRIANGLES,Math.min(MAXQ,ch.fcount-q)*6,gl.UNSIGNED_SHORT,0);}}
  gl.disableVertexAttribArray(A.sht);gl.disableVertexAttribArray(A.shp);gl.disableVertexAttribArray(A.shuv);gl.disable(gl.POLYGON_OFFSET_FILL);}""")

# ---------- malha dos móveis ----------
R("const UVC=[[0,1],[1,1],[1,0],[0,0]],AOF=[.5,.68,.84,1];","""const UVC=[[0,1],[1,1],[1,0],[0,0]],AOF=[.5,.68,.84,1];
const FUV=FACES.map(f=>{const c0=f.c[0],c1=f.c[1],c2=f.c[2],au=[0,1,2].find(a=>c0[a]!==c1[a]),av=[0,1,2].find(a=>c1[a]!==c2[a]),su=(UVC[1][0]-UVC[0][0])/(c1[au]-c0[au]),sv=(UVC[2][1]-UVC[1][1])/(c2[av]-c1[av]);
  return{au,av,su,sv,u0:UVC[0][0]-su*c0[au],v0:UVC[1][1]-sv*c1[av]};});
function faceUV(U,cn,P3,fit){const u=U.u0*16+U.su*(fit?(cn[U.au]?16:0):P3[U.au]),v=U.v0*16+U.sv*(fit?(cn[U.av]?16:0):P3[U.av]);return[clamp(u,.04,15.96),clamp(v,.04,15.96)];}
let FB=new ArrayBuffer(1<<20),FBf=new Float32Array(FB),FBu=new Uint8Array(FB);
function fbGrow(n){if(n*32<=FB.byteLength)return;const nb=new ArrayBuffer(Math.max(FB.byteLength*2,n*32)),u=new Uint8Array(nb);u.set(FBu);FB=nb;FBf=new Float32Array(FB);FBu=u;}""")
R("  let pa=0,pw=0;const ao=[0,0,0,0];","""  let pa=0,pw=0,pf=0;const ao=[0,0,0,0];
  const model=(x,y,z,id)=>{const fp=BL[id].fp;
    for(const q of BL[id].m){const b=q.b;
      for(let fi=0;fi<6;fi++){const f=FACES[fi],n=f.n,ax=n[0]?0:n[1]?1:2,pos=n[ax]>0?b[ax+3]:b[ax];
        if((n[ax]>0&&pos===16)||(n[ax]<0&&pos===0)){const nid=get(x+n[0],y+n[1],z+n[2]);if(OPAQUE[nid])continue;const nf=BL[nid]&&BL[nid].fp;if(nf&&nf.d===fp.d&&MODEL[nid])continue;}
        const tile=q.ft[fi],tx=tile&15,ty=tile>>4,U=FUV[fi],s=f.sh*skyL(y+n[1],hmAt(x+n[0],z+n[2]))*255;fbGrow(pf+4);
        for(let k=0;k<4;k++){const cn=f.c[k],P3=[cn[0]?b[3]:b[0],cn[1]?b[4]:b[1],cn[2]?b[5]:b[2]],uv=faceUV(U,cn,P3,q.fit),o=pf*8,ob=pf*32,vx=x+P3[0]/16,vy=y+P3[1]/16,vz=z+P3[2]/16;
          FBf[o]=vx;FBf[o+1]=vy;FBf[o+2]=vz;FBf[o+3]=(tx*16+uv[0])/256;FBf[o+4]=(ty*16+uv[1])/256;
          FBu[ob+20]=0;FBu[ob+21]=0;FBu[ob+22]=fi<<2;FBu[ob+23]=0;FBu[ob+24]=200;FBu[ob+25]=200;FBu[ob+26]=200;FBu[ob+27]=q.e?255:nL?bl(vx,vy,vz):0;FBu[ob+28]=s;pf++;}}}};""")
R("const id=d[(y<<8)|(z<<4)|x];if(!id)continue;const isW=","const id=d[(y<<8)|(z<<4)|x];if(!id)continue;if(MODEL[id]){model(x,y,z,id);continue;}const isW=")
R("  c.wcount=pw/48;c.dirty=false;SH.dirty=true;","  if(pf){if(!c.fvbo)c.fvbo=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,c.fvbo);gl.bufferData(gl.ARRAY_BUFFER,new Uint8Array(FB,0,pf*32),gl.STATIC_DRAW);}\n  c.fcount=pf/4;c.wcount=pw/48;c.dirty=false;SH.dirty=true;")
R("function freeChunk(c){if(c.vbo)gl.deleteBuffer(c.vbo);if(c.wvbo)gl.deleteBuffer(c.wvbo);}","function freeChunk(c){if(c.vbo)gl.deleteBuffer(c.vbo);if(c.wvbo)gl.deleteBuffer(c.wvbo);if(c.fvbo)gl.deleteBuffer(c.fvbo);}")

# ---------- jogador: hotbar inicial, spawn na cidade ----------
R("hotC=[1,3,8,18,SWORD,BOW,PISTOL,SHOTGUN,BAZ]","hotC=[FDK.sofa.id,FDK.mesa.id,FDK.cadeira.id,FDK.geladeira.id,FDK.fogao.id,FDK.cama.id,FDK.privada.id,CBL.pbra,SWORD]")
R("function spawn(){\n","function spawn(){\n  if(structOn){P.x=.5;P.z=.5;P.y=CITY_H+.01;P.vx=P.vy=P.vz=0;P.yaw=Math.PI/4;P.pitch=-.08;ensureChunk(0,0);fallY=P.y;return;}\n")
R("if(!hotC.includes(BAZ))hotC[8]=BAZ;","")

# ---------- colocar / quebrar / copiar ----------
R("const HARD=new Float32Array(NB).fill(1);","const HARD=new Float32Array(NB).fill(1);for(let i=1;i<NB;i++)if(MODEL[i])HARD[i]=.35;")
R("const has=id=>mode!=='s'||(id>=100&&id!==MEAT)||(inv.get(id)||0)>0;","const has=id=>mode!=='s'||(id>=ITEM0&&id!==MEAT)||(inv.get(id)||0)>0;")
R("function breakAt(h){setBlock(h.x,h.y,h.z,0);burst(h.x,h.y,h.z,h.id);const p=PLANT[h.id];sfx(p?520:220,p?260:70,.12,p?'triangle':'square',.08);if(mode==='s'){const d=DROP[h.id];if(d!==0)give(d||h.id,1);}}",
  """const yawRot=()=>((Math.round(P.yaw/(Math.PI/2))%4)+4)%4;
function furnCells(d,x,y,z,r){return d.cells.map((c,pi)=>{const o=RV[r](c[0],c[2]);return[x+o[0],y+c[1],z+o[1],d.ids[pi][r]];});}
function removeFurn(x,y,z,id){const fp=BL[id].fp,d=FD[fp.d],c=d.cells[fp.p],o=RV[fp.r](c[0],c[2]);for(const [px,py,pz,pid] of furnCells(d,x-o[0],y-c[1],z-o[1],fp.r))if(getBlock(px,py,pz)===pid)setBlock(px,py,pz,0);}
function breakAt(h){if(MODEL[h.id])removeFurn(h.x,h.y,h.z,h.id);else setBlock(h.x,h.y,h.z,0);burst(h.x,h.y,h.z,h.id);const p=PLANT[h.id];sfx(p?520:220,p?260:70,.12,p?'triangle':'square',.08);if(mode==='s'){const d=DROP[h.id];if(MODEL[h.id])give(baseOf(h.id),1);else if(d!==0)give(d||h.id,1);}}""")
R("function doBreak(){const it=hotbar[sel];if(it>=100){useItem();return;}","function doBreak(){const it=hotbar[sel];if(it>=ITEM0){useItem();return;}")
R("""function doPlace(){const id=hotbar[sel];if(id>=100){useItem();return;}const h=raycast();if(!h)return;
  if(!keys.ShiftLeft&&!keys.ShiftRight){if(h.id===BED&&id!==BED){sleep();return;}""","""function doPlace(){const id=hotbar[sel];if(id>=ITEM0){useItem();return;}const h=raycast();if(!h)return;
  if(!keys.ShiftLeft&&!keys.ShiftRight){if(isBed(h.id)&&!isBed(id)){sleep();return;}""")
R("""  if(SOLID[id]&&x+1>P.x-PW&&x<P.x+PW&&y+1>P.y&&y<P.y+PH&&z+1>P.z-PW&&z<P.z+PW)return;
  setBlock(x,y,z,id);take(id);sfx(140,190,.08,'triangle',.12);}""","""  const inP=(x,y,z)=>x+1>P.x-PW&&x<P.x+PW&&y+1>P.y&&y<P.y+PH&&z+1>P.z-PW&&z<P.z+PW;
  if(MODEL[id]){const d=FD[BL[id].fp.d],r=d.rotN===1?0:yawRot()%d.rotN,cs=furnCells(d,x,y,z,r);
    for(const [px,py,pz,pid] of cs){const b=getBlock(px,py,pz);if(py<1||py>=H||(b&&b!==WATER&&!PLANT[b])||(SOLID[pid]&&inP(px,py,pz))){hint('Sem espaço para '+d.n.toLowerCase()+' aqui',1600);return;}}
    for(const [px,py,pz,pid] of cs)setBlock(px,py,pz,pid);take(id);sfx(160,230,.09,'triangle',.12);return;}
  if(SOLID[id]&&inP(x,y,z))return;
  setBlock(x,y,z,id);take(id);sfx(140,190,.08,'triangle',.12);}""")
R("function doPick(){const h=raycast();if(!h)return;const i=hotbar.indexOf(h.id);if(i>=0)sel=i;else if(mode==='c')hotbar[sel]=h.id;drawHotbar();}",
  "function doPick(){const h=raycast();if(!h)return;const b=baseOf(h.id),i=hotbar.indexOf(b);if(i>=0)sel=i;else if(mode==='c')hotbar[sel]=b;drawHotbar();}")

# ---------- moradores na cidade ----------
R("function trySpawn(){const ns=nearStruct();\n","""function trySpawn(){const ns=nearStruct();
  if(ns&&ns.v.kind==='c'&&ns.d<140){let nv=0;for(const m of mobs)if(m.type==='v')nv++;if(nv<10){const w=ns.v.walk[Math.random()*ns.v.walk.length|0],x=w[0],z=w[1];
    if(Math.hypot(x-P.x,z-P.z)<70&&chunks.get(key(x>>4,z>>4))&&!SOLID[getBlock(x,CITY_H,z)]&&!SOLID[getBlock(x,CITY_H+1,z)]){const m=addMob('v',x+.5,CITY_H,z+.5);m.home=[x,z];}}}
""")

# ---------- interface ----------
R("  if(mode==='s'&&id&&(id<100||id===MEAT)){const c=document.createElement('em');","  if(mode==='s'&&id&&(id<ITEM0||id===MEAT)){const c=document.createElement('em');")
R("""function buildInv(){const g=$('invgrid'),cr=$('craft');g.innerHTML='';cr.innerHTML='';const sv=mode==='s';
  const list=sv?[SWORD,BOW,PISTOL,SMG,SHOTGUN,GRENADE,BAZ,...[...inv.keys()].sort((a,b)=>a-b)]:INV_ORDER;""","""let invTab=2;
function buildInv(){const g=$('invgrid'),cr=$('craft'),tb=$('invtabs');g.innerHTML='';cr.innerHTML='';tb.innerHTML='';const sv=mode==='s';let list;
  if(sv){tb.style.display='none';list=[SWORD,BOW,PISTOL,SMG,SHOTGUN,GRENADE,BAZ,...[...inv.keys()].sort((a,b)=>a-b)];}
  else{tb.style.display='';INV_TABS.forEach((t,i)=>{const b=document.createElement('button');b.textContent=t.n;if(i===invTab)b.className='on';b.addEventListener('click',e=>{e.stopPropagation();invTab=i;buildInv();});tb.appendChild(b);});list=INV_TABS[invTab].ids;}""")
R("    if(sv&&(id<100||id===MEAT)){const c=document.createElement('em');","    if(sv&&(id<ITEM0||id===MEAT)){const c=document.createElement('em');")
R("[[30,1],[[WOOL,1],[16,1]]]];","""[[30,1],[[WOOL,1],[16,1]]],
 [[CBL.pbra,8],[[3,4]]],[[CBL.piso,4],[[3,2],[4,1]]],[[CBL.taco,4],[[8,2]]],[[CBL.telv,4],[[11,2]]],
 [[FDK.mesa.id,1],[[8,4]]],[[FDK.cadeira.id,2],[[8,3]]],[[FDK.sofa.id,1],[[WOOL,3],[8,2]]],[[FDK.poltrona.id,1],[[29,2],[8,1]]],[[FDK.cama.id,1],[[WOOL,4],[8,4]]],
 [[FDK.tapete.id,2],[[29,2]]],[[FDK.lumteto.id,2],[[10,1],[15,1]]],[[FDK.abajur.id,1],[[8,1],[TORCH,1]]],[[FDK.tv.id,1],[[10,2],[13,2]]],[[FDK.rack.id,1],[[8,3]]],
 [[FDK.geladeira.id,1],[[14,4]]],[[FDK.fogao.id,1],[[14,3],[13,1]]],[[FDK.pia.id,1],[[14,1],[3,2]]],[[FDK.balcao.id,1],[[8,2],[3,1]]],
 [[FDK.privada.id,1],[[3,3]]],[[FDK.piaban.id,1],[[3,2],[14,1]]],[[FDK.box.id,1],[[10,3]]],[[FDK.guarda.id,1],[[8,6]]],[[FDK.vaso.id,1],[[2,1],[7,1]]]];""")
R("$('bPlay').addEventListener('click',play);","$('bPlay').addEventListener('click',play);\n$('bCity').addEventListener('click',()=>{structOn=true;P.fly=false;spawn();play();});")
R("setTimeout(()=>hint(structOn?'Novo na 1.02: vilas com moradores e pirâmides no deserto — siga a seta no canto da tela':'Novo na 1.02: vilas e pirâmides aparecem em mundos novos (menu de pausa → Novo mundo)',9000),600);",
  "setTimeout(()=>hint('Bem-vindo a Metros Quadrados! Entre nas casas, prédios, mercado, padaria e lanchonete — tudo mobiliado. Os móveis estão no inventário.',9000),600);")
R("'<b>Lado esquerdo</b> — arraste para andar<br>","'<b>Lado esquerdo</b> — arraste para andar<br><b>Móveis</b> — escolha no ☰ e toque em ▣; eles viram de frente para você<br>")
R("<b>E</b> — inventário, armas e fabricação<br>","<b>E</b> — inventário: móveis por cômodo, blocos e armas<br>")
R("const ns=nearStruct();if(ns){const dx=ns.v.x-P.x,dz=ns.v.z-P.z,a=Math.atan2(dx*Math.cos(P.yaw)-dz*Math.sin(P.yaw),-dx*Math.sin(P.yaw)-dz*Math.cos(P.yaw));navTxt='\\n'+(ns.v.kind==='v'?'vila':'pirâmide')+(ns.d<24?",
  "const ns=nearStruct();if(ns){const dx=ns.v.x-P.x,dz=ns.v.z-P.z,a=Math.atan2(dx*Math.cos(P.yaw)-dz*Math.sin(P.yaw),-dx*Math.sin(P.yaw)-dz*Math.cos(P.yaw));navTxt='\\n'+({v:'vila',p:'pirâmide',c:'cidade'}[ns.v.kind])+(ns.d<(ns.v.kind==='c'?120:24)?")

# ---------- render ----------
R("let heldId=0,heldQ=0;\nfunction buildHeld(id){heldId=id;","""let heldId=0,heldQ=0,heldModel=false;
function buildHeld(id){heldId=id;heldModel=!!MODEL[id];
  if(heldModel){const d=FD[BL[id].fp.d],bs=[];d.cells.forEach((cl,pi)=>{for(const q of BL[d.ids[pi][0]].m)bs.push({b:[q.b[0]+cl[0]*16,q.b[1]+cl[1]*16,q.b[2]+cl[2]*16,q.b[3]+cl[0]*16,q.b[4]+cl[1]*16,q.b[5]+cl[2]*16],ft:q.ft,fit:q.fit,e:q.e});});
    const mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(const q of bs)for(let a=0;a<3;a++){mn[a]=Math.min(mn[a],q.b[a]);mx[a]=Math.max(mx[a],q.b[a+3]);}
    const sc=1/Math.max(mx[0]-mn[0],mx[1]-mn[1],mx[2]-mn[2]),off=[0,1,2].map(a=>.5-(mn[a]+mx[a])/2*sc),fb=new ArrayBuffer(bs.length*24*32),vf=new Float32Array(fb),vu=new Uint8Array(fb);let n=0;
    for(const q of bs)for(let fi=0;fi<6;fi++){const f=FACES[fi],tile=q.ft[fi];for(let k=0;k<4;k++){const cn=f.c[k],P3=[cn[0]?q.b[3]:q.b[0],cn[1]?q.b[4]:q.b[1],cn[2]?q.b[5]:q.b[2]],uv=faceUV(FUV[fi],cn,P3.map((v,a)=>v-Math.floor(q.b[a]/16)*16),q.fit),o=n*8,ob=n*32;
      vf[o]=P3[0]*sc+off[0];vf[o+1]=P3[1]*sc+off[1];vf[o+2]=P3[2]*sc+off[2];vf[o+3]=((tile&15)*16+uv[0])/256;vf[o+4]=((tile>>4)*16+uv[1])/256;vu[ob+22]=fi<<2;vu[ob+24]=vu[ob+25]=vu[ob+26]=200;vu[ob+27]=q.e?255:0;vu[ob+28]=f.sh*245;n++;}}
    gl.bindBuffer(gl.ARRAY_BUFFER,heldBuf);gl.bufferData(gl.ARRAY_BUFFER,new Uint8Array(fb,0,n*32),gl.STATIC_DRAW);heldQ=n/4;return;}""")
R("function drawMesh(buf,quads){","function drawModel(buf,quads){gl.bindBuffer(gl.ARRAY_BUFFER,buf);for(let s=0;s<quads;s+=MAXQ){const o=s*128;gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,32,o);gl.vertexAttribPointer(A.t,2,gl.FLOAT,false,32,o+12);gl.vertexAttribPointer(A.uv,4,gl.UNSIGNED_BYTE,false,32,o+20);gl.vertexAttribPointer(A.col,4,gl.UNSIGNED_BYTE,true,32,o+24);gl.vertexAttribPointer(A.light,1,gl.UNSIGNED_BYTE,true,32,o+28);gl.drawElements(gl.TRIANGLES,Math.min(MAXQ,quads-s)*6,gl.UNSIGNED_SHORT,0);}}\nfunction drawMesh(buf,quads){")
R("  const vis=[],lim2=(vd+12)*(vd+12);\n  for(const ch of chunks.values()){if(!ch.vbo||(!ch.count&&!ch.wcount))continue;",
  "  gl.vertexAttrib2f(A.t,-1,-1);const vis=[],lim2=(vd+12)*(vd+12);\n  for(const ch of chunks.values()){if(!ch.vbo||(!ch.count&&!ch.wcount&&!ch.fcount))continue;")
R("    if(ch.count){gl.uniform3f(U.m.uOff,ox,-ey,oz);drawMesh(ch.vbo,ch.count);}}\n  mainAttr(false);drawEntities(",
  "    if(ch.count){gl.uniform3f(U.m.uOff,ox,-ey,oz);drawMesh(ch.vbo,ch.count);}}\n  gl.enableVertexAttribArray(A.t);for(const ch of vis)if(ch.fcount){gl.uniform3f(U.m.uOff,ch.cx*16-ex,-ey,ch.cz*16-ez);drawModel(ch.fvbo,ch.fcount);}gl.disableVertexAttribArray(A.t);\n  mainAttr(false);drawEntities(")
R("target=(state==='play'&&!invOpen&&hotbar[sel]<100)?raycast():null;","target=(state==='play'&&!invOpen&&hotbar[sel]<ITEM0)?raycast():null;")
R("gl.uniform3f(U.l.uOff,target.x-ex,target.y-ey,target.z-ez);","const bb=BL[target.id].bb||[0,0,0,1,1,1];gl.uniform3f(U.l.uOff,target.x-ex+bb[0],target.y-ey+bb[1],target.z-ez+bb[2]);gl.uniform3f(U.l.uSc,bb[3]-bb[0],bb[4]-bb[1],bb[5]-bb[2]);")
R("else if(played&&hotbar[sel]>=100){","else if(played&&hotbar[sel]>=ITEM0){")
R("gl.uniform3fv(U.m.uAmb,mix3(dayCol,[1,1,1],.25));gl.uniform3f(U.m.uSunCol,0,0,0);gl.uniform1f(U.m.uShOn,0);drawMesh(heldBuf,heldQ);}",
  "gl.uniform3fv(U.m.uAmb,mix3(dayCol,[1,1,1],.25));gl.uniform3f(U.m.uSunCol,0,0,0);gl.uniform1f(U.m.uShOn,0);if(heldModel){gl.enableVertexAttribArray(A.t);drawModel(heldBuf,heldQ);gl.disableVertexAttribArray(A.t);}else drawMesh(heldBuf,heldQ);}")
R("if(h0){if(it>=100)useItem();","if(h0){if(it>=ITEM0)useItem();")
R("if(locked&&held[2]&&it<100&&now-lastAct>210)","if(locked&&held[2]&&it<ITEM0&&now-lastAct>210)")
R("float bl=aCol.a*aCol.a;vB=vec4(bl*vec3(1.15,0.90,0.58)*col","float bl=aCol.a*aCol.a;vB=vec4(bl*vec3(1.12,0.96,0.76)*col")
R("window.__game={nearStruct,","window.__ic=iconCanvas;window.__game={saveNow(){saveDirty=true;save();},FD,FDK,CBL,BL,spawn,meshChunk,makeCity,nearStruct,")
import base64
F='/home/user/gdp-dashboard/metros-quadrados/fontes/'
b64=lambda f:base64.b64encode(open(F+f,'rb').read()).decode()
R('<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">',
  '<style>@font-face{font-family:"Press Start 2P";font-style:normal;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,'+b64('ps2p.woff2')+') format("woff2")}@font-face{font-family:"VT323";font-style:normal;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,'+b64('vt323.woff2')+') format("woff2")}</style>')
assert '>=100' not in src and '<100' not in src, [m.start() for m in re.finditer('[<>]=?100',src)]
open(sys.argv[2],'w').write(src)
print('ok',len(src))
