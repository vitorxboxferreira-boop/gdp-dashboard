# v2.5: móveis assentam na superfície real que está embaixo deles (sem flutuar). Uso: patch6.py index.html
import sys
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.4','mobiliada para explorar · v2.5')
R("v:7,st:structOn?1:0","v:8,st:structOn?1:0")
R("isNewVer=s.v!==7;","isNewVer=s.v!==8;")
R("'Metros Quadrados 2.4: moradores com muito mais detalhes — roupas, óculos, barba, mochila, idosos de bengala e crianças com balão. Chegue perto para conversar!'",
  "'Metros Quadrados 2.5: os móveis agora assentam direitinho em cima de mesas, cadeiras, pias, tapetes e prateleiras — nada de objeto flutuando.'")
# cálculo novo do assentamento
R("let dy=0;{const bid=y>0?get(x,y-1,z):0;if(MODEL[bid]&&BL[bid].fp.d!==fp.d&&FD[fp.d].cells[fp.p][1]===0){const t=BL[bid].bb[4]*16;if(t>0&&t<15.95)dy=t-16;}}",
  "let dy=furnDy(x,y,z,id,get);")
R("/* ================= malha dos chunks ================= */",r"""/* ================= assentamento dos móveis =================
   Um móvel colocado em cima de outro móvel mais baixo (tapete, rack, mesa, assento da cadeira, bancada...) desce até a
   superfície que está de fato embaixo dele. Partes altas do móvel de baixo que não ficam sob o objeto (encosto, torneira,
   cabeceira, espelho do fogão) são ignoradas. Móveis de várias partes descem juntos, pelo apoio mais alto. */
function supTop(bid,fx0,fz0,fx1,fz1){let t=-1;for(const q of BL[bid].m){const b=q.b;if(b[4]>16.5||b[3]<=fx0||b[0]>=fx1||b[5]<=fz0||b[2]>=fz1)continue;if(b[4]>t)t=b[4];}return t;}
function furnDy(x,y,z,id,get){const fp=BL[id].fp;if(!fp)return 0;const d=FD[fp.d],c=d.cells[fp.p],vr=fp.r,o=RV[vr](c[0],c[2]),ox=x-o[0],oy=y-c[1],oz=z-o[1];let dy=-99;
  d.cells.forEach((cc,pi)=>{if(cc[1])return;const oo=RV[vr](cc[0],cc[2]),px=ox+oo[0],pz=oz+oo[1],bid=oy>0?get(px,oy-1,pz):0;let v=0;
    if(MODEL[bid]&&BL[bid].fp.d!==fp.d){let a=16,b=16,e=0,f=0;for(const q of BL[d.ids[pi][vr]].m){a=Math.min(a,q.b[0]);b=Math.min(b,q.b[2]);e=Math.max(e,q.b[3]);f=Math.max(f,q.b[5]);}
      a=Math.max(a,0);b=Math.max(b,0);e=Math.min(e,16);f=Math.min(f,16);const qx=(e-a)*.25,qz=(f-b)*.25,t=supTop(bid,a+qx,b+qz,e-qx,f-qz);if(t>=0&&t<15.95)v=t-16;}
    if(v>dy)dy=v;});return dy===-99?0:dy;}

/* ================= malha dos chunks ================= */""")
# o contorno de seleção acompanha o móvel assentado
R("const bb=BL[target.id].bb||[0,0,0,1,1,1];gl.uniform3f(U.l.uOff,target.x-ex+bb[0],target.y-ey+bb[1],target.z-ez+bb[2]);",
  "const bb=BL[target.id].bb||[0,0,0,1,1,1],tdy=MODEL[target.id]?furnDy(target.x,target.y,target.z,target.id,getBlock)/16:0;gl.uniform3f(U.l.uOff,target.x-ex+bb[0],target.y-ey+bb[1]+tdy,target.z-ez+bb[2]);")
open(p,'w').write(src);print('ok',len(src))
