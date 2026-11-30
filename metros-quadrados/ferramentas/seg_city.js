/* ================= a cidade (pré-determinada, sempre igual) ================= */
const RC=[(x,z)=>[x,z],(x,z)=>[z,-x-1],(x,z)=>[-x-1,-z-1],(x,z)=>[-z-1,x]];   // giro de células
const RV=[(x,z)=>[x,z],(x,z)=>[z,-x],(x,z)=>[-x,-z],(x,z)=>[-z,x]];           // giro de vetores
function mkT(par,ox,oz,k){return{k:((par?par.k:0)+k)%4,f(x,z){const r=RC[k](x,z),a=r[0]+ox,b=r[1]+oz;return par?par.f(a,b):[a,b];}};}
const lotT=(par,lx,lz,S,k)=>mkT(par,lx+[0,0,S,S][k],lz+[0,S,S,0][k],k);
function makeCity(){
  const V=mkStruct(0,0,'c'),G=CITY_H,RND=mulberry(20251116),walk=[];V.walk=walk;V.seeds=[];V.inside=[];const IN=(T,x,z,y)=>{const w=T.f(x,z);V.inside.push([w[0],y,w[1]]);};
  const P=(T,x,y,z,id)=>{const w=T.f(x,z);V.put(w[0],y,w[1],id);};
  const FILL=(T,x0,y0,z0,x1,y1,z1,id)=>{for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++)for(let y=y0;y<=y1;y++)P(T,x,y,z,id);};
  const FU=(T,x,y,z,key,r)=>{const d=FDK[key],k=((r||0)+T.k)%4,vr=d.rotN===1?0:k%d.rotN,w=T.f(x,z);
    d.cells.forEach((c,pi)=>{const o=RV[vr](c[0],c[2]);V.put(w[0]+o[0],y+c[1],w[1]+o[1],d.ids[pi][vr]);});};
  const tree=(T,x,z,ht)=>{const h=ht||5;for(let y=0;y<h;y++)P(T,x,G+y,z,6);
    for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++)for(let dz=-2;dz<=2;dz++){if(dx*dx+dy*dy*1.4+dz*dz>5.2||(!dx&&!dz&&dy<1))continue;P(T,x+dx,G+h-1+dy,z+dz,7);}};
  const W0=CBL.pbra;
  /* ---------- casa térrea mobiliada (lote 17x17, frente em +z) ---------- */
  function house(T,v){
    const WL=[CBL.pbra,CBL.pbeg,CBL.pazu,CBL.pver,CBL.pros][v%5],RF=(v>>1)%2?CBL.telc:CBL.telv;
    FILL(T,0,G-1,0,16,G-1,16,1);FILL(T,5,G-1,13,5,G-1,16,CBL.calc);
    FILL(T,2,G-1,2,14,G-1,13,CBL.taco);FILL(T,9,G-1,3,13,G-1,12,CBL.piso);
    for(let x=2;x<=14;x++)for(let z=2;z<=13;z++)if(x===2||x===14||z===2||z===13)FILL(T,x,G,z,x,G+2,z,WL);
    FILL(T,3,G,7,13,G+2,7,WL);FILL(T,8,G,3,8,G+2,12,WL);
    for(const [x,z] of [[5,13],[5,7],[11,7],[8,12]]){P(T,x,G,z,0);P(T,x,G+1,z,0);}
    for(const [x,z] of [[3,13],[10,13],[11,13],[12,13],[2,9],[2,4],[14,4],[14,10],[5,2],[11,2]])P(T,x,G+1,z,10);
    FILL(T,2,G+3,2,14,G+3,13,W0);
    for(let k=0;k<=6;k++)FILL(T,1,G+4+k,1+k,15,G+4+k,14-k,RF);
    IN(T,6,11,G);IN(T,11,12,G);IN(T,5,5,G);
    // sala
    FU(T,3,G,10,'rack',1);FU(T,3,G+1,10,'tv',1);FU(T,7,G,9,'sofa',3);FU(T,5,G,10,'mesacentro');
    for(const [x,z] of [[4,9],[4,10],[4,11],[5,9],[5,11],[6,9],[6,10],[6,11]])FU(T,x,G,z,'tapete');
    FU(T,3,G,12,'poltrona',1);FU(T,3,G,8,'lumpe');FU(T,7,G,8,'vaso');FU(T,7,G+1,9,'quadro',3);FU(T,5,G+2,10,'lumteto');
    // cozinha
    FU(T,13,G,8,'geladeira',3);FU(T,13,G,9,'balcao',3);FU(T,13,G+1,9,'micro',3);FU(T,13,G,10,'pia',3);FU(T,13,G,11,'fogao',3);FU(T,13,G+1,11,'panela');
    FU(T,13,G,12,'balcao',3);FU(T,13,G+1,12,'pratos');FU(T,13,G+2,9,'aereo',3);FU(T,13,G+2,10,'aereo',3);FU(T,13,G+2,12,'aereo',3);
    FU(T,12,G,8,'balcao',0);FU(T,12,G+1,8,'cafeteira',0);
    FU(T,10,G,10,'mesa');FU(T,10,G+1,10,'fruteira');FU(T,10,G,9,'cadeira',0);FU(T,10,G,11,'cadeira',2);FU(T,9,G,10,'cadeira',1);FU(T,11,G,10,'cadeira',3);
    FU(T,9,G,8,'lixeira');FU(T,11,G+2,10,'lumteto');
    // banheiro
    FU(T,9,G,4,'privada',1);FU(T,13,G,5,'piaban',3);FU(T,13,G+1,5,'espelho',3);FU(T,13,G,3,'box');FU(T,9,G,6,'maquina',1);FU(T,11,G,5,'tapete');FU(T,11,G+2,4,'lumteto');
    // quarto
    FU(T,3,G,3,'cama',0);FU(T,5,G,3,'criado',0);FU(T,5,G+1,3,'abajur');FU(T,7,G,3,'guarda',3);FU(T,7,G,4,'guarda',3);
    FU(T,3,G,6,'escrivaninha',1);FU(T,3,G+1,6,'notebook',1);FU(T,4,G,6,'cadeira',3);FU(T,6,G,6,'vaso');FU(T,5,G,5,'tapete');FU(T,6,G,4,'tapete');FU(T,5,G+2,5,'lumteto');
    // quintal
    if(v%3!==1)tree(T,14,15,4+(v%2));else FU(T,13,G,15,'banco',0);
    for(let x=0;x<=16;x++)if(x!==5&&(x+v)%3===0&&x<12)P(T,x,G,15,[22,23,21][(x+v)%3]);
  }
  /* ---------- apartamento (região 10x18; cozinha em x=0, frente em z=17, porta do corredor em x=10,z=12) ---------- */
  function apt(T,y0){
    FILL(T,0,y0,8,9,y0+2,8,W0);FILL(T,6,y0,0,6,y0+2,7,W0);
    for(const [x,z] of [[2,8],[7,8],[10,12]]){P(T,x,y0,z,0);P(T,x,y0+1,z,0);}
    FILL(T,0,y0-1,0,9,y0-1,17,CBL.taco);FILL(T,7,y0-1,0,9,y0-1,7,CBL.piso);FILL(T,0,y0-1,9,1,y0-1,14,CBL.piso);
    IN(T,8,12,y0);IN(T,4,11,y0);
    FU(T,0,y0,9,'geladeira',1);FU(T,0,y0,10,'balcao',1);FU(T,0,y0+1,10,'micro',1);FU(T,0,y0,11,'pia',1);FU(T,0,y0,12,'fogao',1);FU(T,0,y0+1,12,'panela');
    FU(T,0,y0,13,'balcao',1);FU(T,0,y0+1,13,'cafeteira',1);for(const z of [10,11,13])FU(T,0,y0+2,z,'aereo',1);
    FU(T,2,y0,11,'mesa');FU(T,2,y0+1,11,'fruteira');FU(T,2,y0,10,'cadeira',0);FU(T,2,y0,12,'cadeira',2);FU(T,3,y0,11,'cadeira',3);
    FU(T,6,y0,17,'rack',2);FU(T,6,y0+1,17,'tv',2);FU(T,6,y0,14,'sofa',0);FU(T,6,y0,15,'mesacentro');for(const [x,z] of [[7,15],[6,16],[7,16],[5,15],[5,16]])FU(T,x,y0,z,'tapete');
    FU(T,9,y0,15,'poltrona',3);FU(T,9,y0,17,'lumpe');FU(T,4,y0,17,'vaso');FU(T,9,y0+1,14,'quadro',3);FU(T,6,y0+2,15,'lumteto');FU(T,2,y0+2,12,'lumteto');FU(T,1,y0,9,'lixeira');
    FU(T,1,y0,0,'cama',0);FU(T,0,y0,0,'criado',0);FU(T,0,y0+1,0,'abajur');FU(T,3,y0,0,'criado',0);FU(T,3,y0+1,0,'abajur');FU(T,5,y0,0,'guarda',3);FU(T,5,y0,1,'guarda',3);
    FU(T,0,y0,5,'escrivaninha',1);FU(T,0,y0+1,5,'notebook',1);FU(T,1,y0,5,'cadeira',3);FU(T,2,y0,3,'tapete');FU(T,3,y0,3,'tapete');FU(T,5,y0,7,'vaso');FU(T,2,y0+2,4,'lumteto');
    FU(T,9,y0,0,'box');FU(T,7,y0,0,'privada',0);FU(T,9,y0,3,'piaban',3);FU(T,9,y0+1,3,'espelho',3);FU(T,9,y0,5,'maquina',3);FU(T,8,y0,4,'tapete');FU(T,8,y0+2,3,'lumteto');
  }
  /* ---------- prédio de 5 andares (quadra 34x34, frente em +z) ---------- */
  function building(T){
    const NF=5;FILL(T,0,G-1,0,33,G-1,33,1);FILL(T,0,G-1,28,33,G-1,33,CBL.calc);FILL(T,16,G-1,27,18,G-1,33,CBL.calc);
    for(const x of [2,6,10,23,27])FU(T,x,G,29,['gol','lancer','fusca','picape','bugatti'][x%5],0);
    for(const [x,z] of [[4,3],[12,4],[21,4],[29,3]])tree(T,x,z,5);
    for(let f=0;f<NF;f++){const y0=G+4*f;
      FILL(T,3,y0-1,8,31,y0-1,27,CBL.conc);FILL(T,15,y0-1,9,19,y0-1,26,CBL.piso);
      for(let x=3;x<=31;x++)for(let z=8;z<=27;z++){if(!(x===3||x===31||z===8||z===27))continue;const lin=(x===3||x===31)?z:x,pil=(x===3||x===31)&&(z===8||z===27)||lin%4===3;
        for(let y=y0;y<=y0+2;y++)P(T,x,y,z,pil?CBL.conc:(y===y0+1&&lin%4!==1)?10:CBL.pbeg);}
      FILL(T,14,y0,9,14,y0+2,26,W0);FILL(T,20,y0,9,20,y0+2,26,W0);
      apt(mkT(T,4,9,0),y0);apt(mkT(T,31,27,2),y0);
      FU(T,17,y0+2,18,'lumteto');FU(T,17,y0+2,24,'lumteto');FU(T,15,y0,25,'vaso');FU(T,19,y0,25,'vaso');
}
    for(let f=0;f<NF-1;f++){const y0=G+4*f,r=f%2?11:10,xs=f%2?[18,17,16]:[16,17,18],rr=f%2?1:3;
      xs.forEach((x,i)=>{for(let y=y0;y<y0+i;y++)P(T,x,y,r,CBL.conc);FU(T,x,y0+i,r,'escada',rr);});
      for(const x of [16,17,18])P(T,x,y0+3,r,0);}
    const top=G+4*NF-1;FILL(T,3,top,8,31,top,27,CBL.conc);
    for(let x=3;x<=31;x++)for(let z=8;z<=27;z++)if(x===3||x===31||z===8||z===27)P(T,x,top+1,z,CBL.conc);
    FILL(T,15,top+1,14,19,top+3,18,CBL.conc);FU(T,17,top+4,16,'poste',0);
    for(const x of [16,17,18])for(let y=G;y<=G+1;y++)P(T,x,y,27,0);P(T,16,G+2,27,10);P(T,17,G+2,27,10);P(T,18,G+2,27,10);
    FU(T,14,G,29,'banco',0);FU(T,20,G,29,'banco',0);
  }
  /* ---------- mercado (quadra 34x34, frente em +z) ---------- */
  function market(T){
    FILL(T,0,G-1,0,33,G-1,33,CBL.calc);FILL(T,0,G-1,0,33,G-1,2,1);
    for(let x=2;x<=31;x++)for(let z=4;z<=27;z++){if(!(x===2||x===31||z===4||z===27)){P(T,x,G-1,z,CBL.piso);continue;}
      for(let y=G;y<=G+4;y++)P(T,x,y,z,(z===27&&y<=G+3&&x>3&&x<30)?((x-2)%6===0?CBL.conc:10):CBL.pbra);}
    FILL(T,2,G+5,4,31,G+5,27,CBL.conc);for(let x=2;x<=31;x++)for(let z=4;z<=27;z++)if(x===2||x===31||z===4||z===27)P(T,x,G+6,z,CBL.conc);
    for(let x=15;x<=18;x++)for(let y=G;y<=G+2;y++)P(T,x,y,27,0);
    ['sm0','sm1','sm2','sm3'].forEach((s,i)=>{P(T,15+i,G+4,27,CBL[s]);P(T,15+i,G+4,26,CBL.pbra);});
    for(const [x,z] of [[16,14],[16,19],[10,11],[24,15],[8,19],[26,11]])IN(T,x,z,G);
    for(let x=3;x<=30;x++)FU(T,x,G,5,'freezer');
    for(const z of [9,13,17])for(let x=4;x<=29;x++)if(x<14||x>19)FU(T,x,G,z,'prateleira',0);
    for(let x=14;x<=19;x++){FU(T,x,G,21,'mesa');FU(T,x,G+1,21,'fruteira');}
    for(const x of [5,9,24,28])FU(T,x,G,23,'caixa',0);
    for(let x=5;x<=29;x+=6)for(let z=7;z<=25;z+=6)FU(T,x,G+4,z,'lumteto');
    FU(T,13,G,26,'vaso');FU(T,20,G,26,'vaso');FU(T,14,G,28,'lixeira');FU(T,19,G,28,'lixeira');
    for(const [x,c] of [[2,'gol'],[6,'fusca'],[10,'picape'],[22,'lancer'],[26,'taxi'],[30,'f40']])FU(T,x,G,29,c,0);
    for(let x=0;x<=33;x++)for(let z=28;z<=33;z++)if(x<14||x>19)P(T,x,G-1,z,CBL.asfa);
  }
  /* ---------- padaria / lanchonete (lote 17x17, frente em +z) ---------- */
  function shop(T,kind){
    const sg=kind?['sl0','sl1','sl2','sl3']:['sp0','sp1','sp2','sp3'],WL=kind?CBL.pros:CBL.pbeg;
    FILL(T,0,G-1,0,16,G-1,16,CBL.calc);FILL(T,1,G-1,2,15,G-1,13,CBL.piso);
    for(let x=1;x<=15;x++)for(let z=2;z<=13;z++)if(x===1||x===15||z===2||z===13)for(let y=G;y<=G+2;y++)P(T,x,y,z,(z===13&&y===G+1&&x>2&&x<14&&x!==8)?10:WL);
    P(T,8,G,13,0);P(T,8,G+1,13,0);FILL(T,1,G+3,2,15,G+3,13,CBL.conc);for(let x=1;x<=15;x++){P(T,x,G+4,2,CBL.conc);P(T,x,G+4,13,CBL.conc);}
    sg.forEach((s,i)=>P(T,6+i,G+3,13,CBL[s]));for(let z=2;z<=13;z++){P(T,1,G+4,z,CBL.conc);P(T,15,G+4,z,CBL.conc);}
    IN(T,6,10,G);IN(T,10,10,G);
    if(!kind){for(let x=3;x<=13;x++)if(x!==8)FU(T,x,G,9,'vitrine',0);
      FU(T,3,G,3,'fogao',0);FU(T,4,G,3,'fogao',0);for(const x of [5,6,7])FU(T,x,G,3,'balcao',0);FU(T,6,G+1,3,'cafeteira',0);FU(T,7,G+1,3,'pratos');
      FU(T,11,G,3,'prateleira',0);FU(T,12,G,3,'prateleira',0);FU(T,13,G,3,'geladeira',0);FU(T,9,G,6,'mesa');FU(T,10,G,6,'mesa');FU(T,9,G+1,6,'fruteira');
      FU(T,3,G,11,'mesa');FU(T,4,G,11,'cadeira',3);FU(T,13,G,11,'mesa');FU(T,12,G,11,'cadeira',1);FU(T,14,G,12,'vaso');}
    else{for(let x=3;x<=12;x++)FU(T,x,G,8,'balcao',0);FU(T,13,G,8,'caixa',0);for(const x of [4,7,10])FU(T,x,G+1,8,'pratos');
      FU(T,3,G,3,'fogao',0);FU(T,4,G,3,'fogao',0);FU(T,5,G,3,'geladeira',0);FU(T,6,G,3,'pia',0);FU(T,7,G,3,'balcao',0);FU(T,7,G+1,3,'micro',0);FU(T,9,G,3,'freezer');FU(T,10,G,3,'freezer');FU(T,13,G,3,'geladeira',0);
      for(const x of [4,8,12]){FU(T,x,G,11,'mesa');FU(T,x-1,G,11,'cadeira',1);FU(T,x+1,G,11,'cadeira',3);}}
    FU(T,5,G+2,6,'lumteto');FU(T,11,G+2,6,'lumteto');FU(T,8,G+2,11,'lumteto');FU(T,2,G,12,'lixeira');
    for(const x of [3,13]){FU(T,x,G,15,'mesa');FU(T,x-1,G,15,'cadeira',1);FU(T,x+1,G,15,'cadeira',3);}FU(T,1,G,14,'vaso');FU(T,15,G,14,'vaso');
  }
  /* ---------- praça (quadra 34x34) ---------- */
  function plaza(T){
    FILL(T,0,G-1,0,33,G-1,33,1);
    for(let x=0;x<=33;x++)for(let z=0;z<=33;z++){const ring=x<2||x>31||z<2||z>31,cross=(x>=15&&x<=18)||(z>=15&&z<=18),d=Math.hypot(x-16.5,z-16.5);
      if(ring||cross||d<6.6){P(T,x,G-1,z,CBL.pedp);if(d>=6.2)walk.push(T.f(x,z));}
      else if(RND()<.12)P(T,x,G,z,[22,23,21,21][RND()*4|0]);
      if(d<5.3){if(d>=4.2)P(T,x,G,z,34);else{P(T,x,G-1,z,WATER);P(T,x,G-2,z,34);}}}
    FILL(T,16,G-1,16,17,G+1,17,34);for(const [x,z] of [[16,16],[16,17],[17,16],[17,17]]){P(T,x,G+2,z,WATER);const w=T.f(x,z);V.seeds.push([w[0],G+2,w[1]]);}
    for(const [x,z] of [[6,6],[10,10],[27,6],[23,10],[6,27],[10,23],[27,27],[23,23]])tree(T,x,z,5+((x+z)&1));
    for(const s of [[14,8,1],[19,8,3],[14,25,1],[19,25,3],[8,14,0],[8,19,2],[25,14,0],[25,19,2]])FU(T,s[0],G,s[1],'banco',s[2]);
    for(const [x,z] of [[14,10],[19,10],[14,23],[19,23]])FU(T,x,G,z,'lixeira');
    for(const [x,z,r] of [[14,14,0],[19,14,0],[14,19,2],[19,19,2],[2,2,0],[31,2,0],[2,31,2],[31,31,2]])FU(T,x,G,z,'poste',r);
  }
  /* ---------- ruas, calçadas, postes e carros ---------- */
  const PER=CBLK+CROAD,ID=mkT(null,0,0,0);
  for(let x=CX0;x<CX0+CTOT;x++)for(let z=CX0;z<CX0+CTOT;z++){const lx=x-CX0,lz=z-CX0,rx=lx%PER,rz=lz%PER,bx=rx-CROAD,bz=rz-CROAD;
    if(rx>=CROAD&&rz>=CROAD)continue;let id=CBL.asfa;
    if(rx<CROAD&&rz<CROAD)id=((rx===0||rx===6)&&(rz===0||rz===6))?CBL.calc:CBL.asfa;
    else if(rz<CROAD){if(rz===0||rz===6){id=CBL.calc;if(bx%4===1)walk.push([x,z]);if(bx%12===5&&rz===0)FU(ID,x,G,z,'poste',0);if(bx%12===11&&rz===6)FU(ID,x,G,z,'poste',2);}
      else if(bx<=1||bx>=32)id=CBL.zblo;else if(rz===3)id=CBL.fxlo;}
    else{if(rx===0||rx===6){id=CBL.calc;if(bz%4===1)walk.push([x,z]);if(bz%12===5&&rx===0)FU(ID,x,G,z,'poste',1);if(bz%12===11&&rx===6)FU(ID,x,G,z,'poste',3);}
      else if(bz<=1||bz>=32)id=CBL.zbns;else if(rx===3)id=CBL.fxns;}
    V.put(x,G-1,z,id);}
  const CARS=['gol','lancer','fusca','picape','taxi','policia','f40','bugatti','gol','fusca','lancer','picape','gol','taxi'],occ=new Set();
  const CAR=(x,z,k,r)=>{const d=FDK[k],cs=d.cells.filter(c=>!c[1]).map(c=>{const o=RV[r](c[0],c[2]);return(x+o[0])+','+(z+o[1]);});if(cs.some(c=>occ.has(c)))return;cs.forEach(c=>occ.add(c));FU(ID,x,G,z,k,r);};
  CAR(CX0+2*PER-PER+11,CX0+2*PER+2,'onibus',1);FU(ID,CX0+2*PER-PER+13,G,CX0+2*PER,'ponto',0);
  for(let r=0;r<=4;r++)for(let b=0;b<4;b++){const r0=CX0+r*PER,b0=CX0+CROAD+b*PER;
    for(let s=4;s<=26;s+=7){if(RND()<.55)CAR(b0+s,r0+2,CARS[RND()*CARS.length|0],1);if(RND()<.55)CAR(b0+s+3,r0+4,CARS[RND()*CARS.length|0],3);
      if(RND()<.55)CAR(r0+1,b0+s,CARS[RND()*CARS.length|0],0);if(RND()<.55)CAR(r0+5,b0+s+3,CARS[RND()*CARS.length|0],2);}}
  /* ---------- quadras ---------- */
  const LAY=[['c','c','c','p'],['c','z','m','c'],['c','p','s','c'],['c','c','c','c']];let hv=0;
  for(let j=0;j<4;j++)for(let i=0;i<4;i++){const T0=mkT(null,CX0+CROAD+i*PER,CX0+CROAD+j*PER,0),t=LAY[j][i];
    if(t==='c'||t==='s'){for(let a=0;a<2;a++)for(let b=0;b<2;b++){const T=lotT(T0,a*17,b*17,17,b?0:2);if(t==='s'&&!b)shop(T,a);else house(T,hv++);}}
    else if(t==='p')building(lotT(T0,0,0,34,j<2?0:2));
    else if(t==='m')market(lotT(T0,0,0,34,0));
    else plaza(lotT(T0,0,0,34,0));}
  return V;}
