# v2.6: atacado perto da cidade (fim da avenida principal, a leste). Uso: patch7.py index.html
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.5','mobiliada para explorar · v2.6')
R("v:8,st:structOn?1:0","v:9,st:structOn?1:0")
R("isNewVer=s.v!==8;","isNewVer=s.v!==9;")
R("'Metros Quadrados 2.5: os móveis agora assentam direitinho em cima de mesas, cadeiras, pias, tapetes e prateleiras — nada de objeto flutuando.'",
  "'Metros Quadrados 2.6: abriu um ATACADO no fim da avenida principal (siga a rua para o leste) — ou use o botão Ir ao atacado no menu.'")
R("\nconst NB=BL.length;","\n"+open(D+'seg_atac_reg.js').read()+"\nconst NB=BL.length;")
R("/* atlas em alta:",open(D+'seg_atac_tex.js').read()+"/* atlas em alta:")
R("for(let t=88;t<100;t++)EMB[t]=.2;","for(let t=88;t<100;t++)EMB[t]=.2;for(let t=130;t<146;t++)EMB[t]=.2;EMB[148]=.3;EMB[146]=.5;")
# terreno plano e sem árvores/cavernas também na área do atacado
R("const cd=Math.max(Math.abs(x+.5),Math.abs(z+.5))-CITY_R;","const cd=Math.min(Math.max(Math.abs(x+.5),Math.abs(z+.5))-CITY_R,Math.max(87.5-x,x-156.5,-36.5-z,z-36.5));")
R("const inCity=(x,z,m)=>Math.abs(x+.5)<=CITY_R+m&&Math.abs(z+.5)<=CITY_R+m;","const inCity=(x,z,m)=>Math.abs(x+.5)<=CITY_R+m&&Math.abs(z+.5)<=CITY_R+m||x>=86-m&&x<=156+m&&z>=-36-m&&z<=36+m;")
# menu: botão para ir ao atacado
R('<button id="bCity" class="alt">Ir para a cidade</button><br>','<button id="bCity" class="alt">Ir para a cidade</button><br>\n  <button id="bAtac" class="alt">Ir ao atacado</button><br>')
R("$('bCity').addEventListener('click',()=>{structOn=true;P.fly=false;spawn();play();});",
  "$('bCity').addEventListener('click',()=>{structOn=true;P.fly=false;spawn();play();});\n$('bAtac').addEventListener('click',()=>{structOn=true;P.fly=false;spawn();P.x=100.5;P.z=.5;P.y=CITY_H+.01;P.yaw=-Math.PI/2;fallY=P.y;ensureChunk(6,0);play();});")
# construção do atacado dentro da cidade
R("    else plaza(lotT(T0,0,0,34,0));}\n  return V;}",r"""    else plaza(lotT(T0,0,0,34,0));}
  /* ---------- ATACADO: fim da avenida principal, a leste (x 86..156, z -36..36) ---------- */
  {const AX0=88,AX1=156,AZ0=-36,AZ1=36,BX0=118,BX1=154,BZ0=-24,BZ1=24,P2=(x,y,z,id)=>V.put(x,y,z,id),IN2=(x,z)=>V.inside.push([x,G,z]);
   for(let x=86;x<=AX1;x++)for(let z=AZ0;z<=AZ1;z++){if(x<AX0&&(z<-3||z>3))continue;let id=CBL.asfa;
     if(x<96&&z>=-3&&z<=3)id=(z===-3||z===3)?CBL.calc:z===0?CBL.fxlo:CBL.asfa;
     else if(x>=BX0-2||x===AX0||z===AZ0||z===AZ1)id=CBL.calc;
     P2(x,G-1,z,id);}
   for(let x=86;x<96;x+=3){walk.push([x,-3]);walk.push([x,3]);}
   // estacionamento: 4 fileiras de vagas
   for(const rx of [90,97,104,110])for(let s=-34;s<=34;s+=3){if(Math.abs(s)<=5)continue;
     for(let x=rx;x<rx+4;x++)if(s+1<=AZ1-1)P2(x,G-1,s+1,CBL.vaga);
     if(RND()<.62)CAR(rx,s,CARS[RND()*CARS.length|0],1);}
   for(const z of [-30,-18,18,30])FU(ID,BX0-2,G,z,'poste',3);for(const z of [-24,-12,12,24])FU(ID,102,G,z,'poste',3);
   for(let z=BZ0;z<=BZ1;z+=4)walk.push([BX0-2,z]);for(let x=AX0;x<BX0-2;x+=4){walk.push([x,AZ0]);walk.push([x,AZ1]);}
   // galpão
   for(let x=BX0;x<=BX1;x++)for(let z=BZ0;z<=BZ1;z++){const edge=x===BX0||x===BX1||z===BZ0||z===BZ1;
     if(!edge){P2(x,G-1,z,CBL.piso);continue;}
     for(let y=G;y<=G+7;y++)P2(x,y,z,y<=G+1?CBL.conc:y===G+6?29:y===G+7?31:CBL.pbra);}
   for(let x=BX0;x<=BX1;x++)for(let z=BZ0;z<=BZ1;z++)P2(x,G+8,z,CBL.telc);
   for(let z=-8;z<=8;z++)for(let y=G;y<=G+3;y++)P2(BX0,y,z,Math.abs(z)<=2?0:10);
   for(let r=0;r<2;r++)for(let k=0;k<8;k++){P2(BX0,G+6-r,-4+k,CBL['sa'+(r*8+k)]);P2(BX0+1,G+6-r,-4+k,CBL.pbra);}
   for(let x=BX0-4;x<BX0;x++)for(let z=-7;z<=7;z++)P2(x,G+4,z,CBL.conc);for(const z of [-7,7])for(let y=G;y<=G+3;y++)P2(BX0-4,y,z,CBL.conc);
   // interior
   for(const xs of [124,130,136,142])for(const dx of [0,1])for(let z=-20;z<=16;z++){if(z>=-2&&z<=0)continue;FU(ID,xs+dx,G,z,(xs+z*7)%3?'portapallet':'portapalletf',1);}
   for(let z=-20;z<=20;z+=3)if(Math.abs(z)>4)FU(ID,121,G,z,'caixa',3);
   for(const z of [3,4,5,-3,-4,-5])for(const x of [119,120])FU(ID,x,G,z,'carrinho',3);
   for(let z=-22;z<=22;z++)FU(ID,BX1-1,G,z,'freezer');
   for(let z=-18;z<=18;z+=2)if(Math.abs(z)>2)FU(ID,148,G,z,RND()<.5?'pallet':'palletf');
   for(let x=125;x<=141;x++){FU(ID,x,G,20,'mesa');FU(ID,x,G+1,20,'fruteira');}
   for(let x=121;x<=151;x+=5)for(let z=-21;z<=21;z+=5)FU(ID,x,G+7,z,'lumgalpao');
   FU(ID,BX0+1,G,-9,'vaso');FU(ID,BX0+1,G,9,'vaso');FU(ID,BX0-3,G,-9,'lixeira');FU(ID,BX0-3,G,9,'lixeira');FU(ID,BX0-3,G,-10,'banco',3);FU(ID,BX0-3,G,10,'banco',3);
   for(const x of [127,133,139,145])for(const z of [-12,-4,6,14])IN2(x,z);for(const z of [-14,-8,8,14])IN2(123,z);IN2(133,18);IN2(145,-1);}
  return V;}""")
open(p,'w').write(src);print('ok',len(src))
