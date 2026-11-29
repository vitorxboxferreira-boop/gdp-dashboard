# v2.2: física (água que escorre, areia cai, objetos sem apoio caem), objetos assentam no móvel de baixo,
# moradores dentro de casas/lojas, sem ficar presos, mais moradores e mais qualidade. Uso: patch3.py index.html
import sys
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)

# ---------- versão e qualidade ----------
R('mobiliada para explorar · v2.1','mobiliada para explorar · v2.2')
R("v:4,st:structOn?1:0","v:5,st:structOn?1:0")
R("isNewVer=s.v!==4;if(s.v!==4&&isTouch&&GFX<1)GFX=1;","isNewVer=s.v!==5;if(s.v!==5){GFX=2;if(RD<6)RD=6;}")
R("let GFX=isTouch?1:2;","let GFX=2;")
R("let RD=isTouch?4:6","let RD=6")
R("'Metros Quadrados 2.1: texturas em alta definição com relevo e moradores novos — chegue perto deles para conversar!'",
  "'Metros Quadrados 2.2: água que escorre, areia que cai, mais moradores (nas ruas, casas e lojas) e gráficos no máximo. Se pesar, baixe em Gráficos.'")

# ---------- objetos assentam em cima do móvel de baixo (TV no rack, abajur no criado-mudo...) ----------
R("const model=(x,y,z,id)=>{const fp=BL[id].fp;","const model=(x,y,z,id)=>{const fp=BL[id].fp;let dy=0;{const bid=y>0?get(x,y-1,z):0;if(MODEL[bid]&&BL[bid].fp.d!==fp.d&&FD[fp.d].cells[fp.p][1]===0){const t=BL[bid].bb[4]*16;if(t>0&&t<15.95)dy=t-16;}}")
R("if((n[ax]>0&&pos===16)||(n[ax]<0&&pos===0)){const nid=","if(!(dy&&ax===1)&&((n[ax]>0&&pos===16)||(n[ax]<0&&pos===0))){const nid=")
R("vy=y+P3[1]/16","vy=y+(P3[1]+dy)/16")

# ---------- física: água, areia e objetos sem apoio ----------
R("    const n=chunks.get(key(cx+dx,cz+dz));if(n)n.dirty=true;}\n}","    const n=chunks.get(key(cx+dx,cz+dz));if(n)n.dirty=true;}\n  simQ(x,y,z);\n}")
R("function initNoise(seed){villCache.clear();","function initNoise(seed){villCache.clear();seedInit=false;FL.clear();SQ.clear();")
R("function updWorld(dt){wCool-=dt;flashT-=dt;","function updWorld(dt){wCool-=dt;flashT-=dt;simTick(dt);")
R("/* ================= física ================= */",r"""/* ================= física de blocos: água corrente, areia, objetos sem apoio ================= */
const FL=new Map(),SQ=new Set(),N4=[[1,0],[-1,0],[0,1],[0,-1]];let simT=0,seedInit=false,seedPend=[];
const skey=(x,y,z)=>x+','+y+','+z,freeW=b=>!b||PLANT[b],loadedXZ=(x,z)=>chunks.has(key(x>>4,z>>4));
function simQ(x,y,z){if(SQ.size>6000)return;SQ.add(skey(x,y,z));SQ.add(skey(x+1,y,z));SQ.add(skey(x-1,y,z));SQ.add(skey(x,y+1,z));SQ.add(skey(x,y-1,z));SQ.add(skey(x,y,z+1));SQ.add(skey(x,y,z-1));}
function simTick(dt){
  if(!seedInit){seedInit=true;const v=structOn?getStruct(0,0):null;seedPend=v&&v.seeds?v.seeds.slice():[];}
  for(let i=seedPend.length-1;i>=0;i--){const s=seedPend[i];if(loadedXZ(s[0]-1,s[2]-1)&&loadedXZ(s[0]+1,s[2]+1)&&loadedXZ(s[0]-1,s[2]+1)&&loadedXZ(s[0]+1,s[2]-1)){simQ(s[0],s[1],s[2]);seedPend.splice(i,1);}}
  simT-=dt;if(simT>0||!SQ.size)return;simT=.11;
  const list=[];for(const k of SQ){list.push(k);if(list.length>=220)break;}for(const k of list)SQ.delete(k);
  for(const k of list){const a=k.split(','),x=+a[0],y=+a[1],z=+a[2];if(y<1||y>=H-1||!loadedXZ(x,z))continue;const id=getBlock(x,y,z);
    if(id===WATER){const src=!FL.has(k),d=src?0:FL.get(k);
      if(!src){let ok=getBlock(x,y+1,z)===WATER;if(!ok)for(const [u,w] of N4){const nk=skey(x+u,y,z+w);if(getBlock(x+u,y,z+w)===WATER&&(!FL.has(nk)||FL.get(nk)<d)){ok=true;break;}}
        if(!ok){FL.delete(k);setBlock(x,y,z,0);continue;}}
      const bl=getBlock(x,y-1,z);
      if(freeW(bl)&&y>1){FL.set(skey(x,y-1,z),1);setBlock(x,y-1,z,WATER);}
      else if(bl!==WATER&&d<4)for(const [u,w] of N4){const nb=getBlock(x+u,y,z+w);if(freeW(nb)&&loadedXZ(x+u,z+w)){FL.set(skey(x+u,y,z+w),d+1);setBlock(x+u,y,z+w,WATER);}}}
    else if(id===4||id===9&&false){const bl=getBlock(x,y-1,z);if(freeW(bl)||bl===WATER){FL.delete(skey(x,y-1,z));setBlock(x,y,z,0);setBlock(x,y-1,z,id);}}
    else if(MODEL[id]){const b=BL[id],d=FD[b.fp.d];if(b.ns&&!d.hang&&d.cells.length===1){const bl=getBlock(x,y-1,z);if(freeW(bl)||bl===WATER){setBlock(x,y,z,0);burst(x,y,z,id);sfx(300,120,.12,'square',.05);if(mode==='s')give(d.id,1);}}}}}

/* ================= física ================= */""")

# ---------- moradores: dentro das casas/lojas, não ficam presos, mais gente ----------
R("let nv=0;for(const m of mobs)if(m.type==='v')nv++;if(nv<16){const w=ns.v.walk","let nv=0,ni=0;for(const m of mobs)if(m.type==='v'){nv++;if(m.inside)ni++;}\n    if(ni<14&&ns.v.inside.length){for(let t=0;t<4;t++){const q=ns.v.inside[Math.random()*ns.v.inside.length|0];if(Math.hypot(q[0]-P.x,q[2]-P.z)<45&&chunks.get(key(q[0]>>4,q[2]>>4))&&!SOLID[getBlock(q[0],q[1],q[2])]&&!SOLID[getBlock(q[0],q[1]+1,q[2])]){const m=addMob('v',q[0]+.5,q[1],q[2]+.5);m.home=[q[0],q[2]];m.city=ns.v.walk;m.inside=true;break;}}}\n    if(nv-ni<26){const w=ns.v.walk")
R("else if(m.type==='v'&&m.city){m.greetT=Math.max(0,(m.greetT||0)-dt);",
  "else if(m.type==='v'&&m.city){m.greetT=Math.max(0,(m.greetT||0)-dt);m.chk=(m.chk||0)+dt;if(m.chk>2.5){if(m.tg&&!(m.idle>0)&&Math.hypot(m.x-(m.px||0),m.z-(m.pz||0))<.45){m.tg=null;m.idle=.6;m.stk=(m.stk||0)+1;if(m.stk>3&&!m.inside){const W=m.city;let bd=1e9,bp=null;for(const q of W){const e=Math.hypot(q[0]+.5-m.x,q[1]+.5-m.z);if(e<bd){bd=e;bp=q;}}if(bp&&bd<12){m.x=bp[0]+.5;m.z=bp[1]+.5;m.y=CITY_H;m.vy=0;}m.stk=0;}}else m.stk=0;m.chk=0;m.px=m.x;m.pz=m.z;}")
R("if(!m.tg||Math.hypot(m.tg[0]+.5-m.x,m.tg[1]+.5-m.z)<.7||m.wt<=0){const W=m.city,cand=[];",
  "if(m.inside&&(!m.tg||Math.hypot(m.tg[0]+.5-m.x,m.tg[1]+.5-m.z)<.7||m.wt<=0)){const a=Math.random()*6.283,r=.6+Math.random()*2.6;m.tg=[Math.floor(m.home[0]+Math.cos(a)*r),Math.floor(m.home[1]+Math.sin(a)*r)];m.wt=5;if(Math.random()<.5)m.idle=2+Math.random()*5;}\n        else if(!m.inside&&(!m.tg||Math.hypot(m.tg[0]+.5-m.x,m.tg[1]+.5-m.z)<.7||m.wt<=0)){const W=m.city,cand=[];")
R("sp=m.look&&m.look.kid?1.6:1.2;","sp=m.inside?.8:m.look&&m.look.kid?1.6:1.2;")
open(p,'w').write(src);print('ok',len(src))
