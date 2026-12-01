# v3.3: cidade conectada e preenchida — terreno plano unificado, sem o rio ao lado do Beira-Rio, avenida de contorno,
# malha de ruas ligando todas as zonas e quadras novas (casas, comércio, prédios, praças, mercados) em todo espaço livre.
# Uso: patch14.py index.html (depois do patch13)
import sys
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v3.2','mobiliada para explorar · v3.3')
R("v:15,c3:","v:16,c3:")
R("isNewVer=s.v!==15;","isNewVer=s.v!==16;")
R("'Metros Quadrados 3.2: conheça o Bairro Jardins — torre de escritórios, rua gastronômica, shopping, parque, escola, condomínio e concessionária. Botão Bairro Jardins no menu.'",
  "'Metros Quadrados 3.3: a cidade agora é uma só — avenida de contorno, ruas ligando todos os bairros e novas quadras de casas, lojas, prédios e praças.'")
# terreno plano em toda a região (sem lagos naturais no meio da cidade)
R("[-246,-84,-202,-40]]","[-246,-84,-202,-40],[-262,362,-222,352]]")
# sem o rio ao lado do Beira-Rio
a=src.index("   for(let z=88;z<=215;z++){const sh=-81");b=src.index("   // arena azul, ao norte")
src=src[:a]+src[b:]
# moradores em toda a área urbana
R("if(ns&&ns.v.kind==='c'&&ns.d<420){","if(ns&&ns.v.kind==='c'&&ns.d<640){")
# malha urbana nova
R("FU(T,17,G+4,7,'lumgalpao');}\n  }",r"""FU(T,17,G+4,7,'lumgalpao');}
  }
  /* ================= v3.3: malha urbana que liga tudo e preenche os vazios =================
     Grade de módulos de 50 (rua de 7 + quadra de 43) cobrindo toda a região; ruas e quadras só entram onde o chão está livre. */
  {const MX0=-252,MZ0=-212,MOD=50,NX=12,NZ=11,EX1=MX0+MOD*NX+7,EZ1=MZ0+MOD*NZ+7,OW=EX1-MX0,OH=EZ1-MZ0,occ=new Uint8Array(OW*OH);
   for(const [k,a] of V.ch){const cx=Math.floor(k/65536)-32768,cz=(k%65536)-32768;for(let i=0;i<a.length;i+=2){const ix=a[i],x=cx*16+(ix&15)-MX0,z=cz*16+((ix>>4)&15)-MZ0;if(x>=0&&z>=0&&x<OW&&z<OH)occ[z*OW+x]=1;}}
   const free=(x,z)=>{const i=(z-MZ0)*OW+(x-MX0);return x>=MX0&&z>=MZ0&&x<EX1&&z<EZ1&&!occ[i];};
   const freeR=(x0,z0,x1,z1)=>{for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++)if(!free(x,z))return false;return true;};
   const P3=(x,y,z,id)=>{if(free(x,z))V.put(x,y,z,id);};
   // ruas: faixa norte e oeste de cada módulo, mais o fechamento leste e sul (avenida de contorno)
   for(let i=0;i<=NX;i++)for(let z=MZ0;z<EZ1;z++)for(let o=0;o<7;o++){const x=MX0+i*MOD+o,iz=z-MZ0;if((iz%MOD)<7&&i<NX)continue;
     if(!free(x,z))continue;let id=CBL.asfa;if(o===0||o===6){id=CBL.calc;if(iz%4===1)walk.push([x,z]);if(iz%14===7)FU(ID,x,G,z,'poste',o===0?1:3);}else if(o===3&&iz%6<3)id=CBL.fxns;V.put(x,G-1,z,id);}
   for(let j=0;j<=NZ;j++)for(let x=MX0;x<EX1;x++)for(let o=0;o<7;o++){const z=MZ0+j*MOD+o,ix=x-MX0;if(!free(x,z))continue;
     const cross=(ix%MOD)<7;let id=CBL.asfa;
     if(!cross){if(o===0||o===6){id=CBL.calc;if(ix%4===1)walk.push([x,z]);if(ix%14===7)FU(ID,x,G,z,'poste',o===0?0:2);}else if(o===3&&ix%6<3)id=CBL.fxlo;
       else if((ix%MOD)<9||(ix%MOD)>47)id=CBL.zblo;}
     V.put(x,G-1,z,id);}
   // quadras
   const hsh=(a,b)=>{let h=Math.imul(a,73856093)^Math.imul(b,19349663)^0x5bd1e995;h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296;};
   const tree2=(T,x,z)=>{const c=hsh(x*3+1,z*7+2);if(c<.35&&CBL.ipeR)for(let y=0;y<5;y++)P(T,x,G+y,z,6);if(c<.35&&CBL.ipeR){for(let dx=-2;dx<=2;dx++)for(let dz=-2;dz<=2;dz++)for(let dy=-1;dy<=1;dy++)if(dx*dx+dz*dz+dy*dy*3<=6)P(T,x+dx,G+5+dy,z+dz,c<.17?CBL.ipeR:CBL.ipeA);}else tree(T,x,z,5);};
   let nb=0;
   for(let i=0;i<NX;i++)for(let j=0;j<NZ;j++){const bx=MX0+i*MOD+7,bz=MZ0+j*MOD+7,T=mkT(null,bx,bz,0);
     if(freeR(bx-1,bz-1,bx+43,bz+43)){nb++;const r=hsh(i,j);FILL(T,0,G-1,0,42,G-1,42,1);
       if(r<.13){building(lotT(T,4,4,34,j%2?0:2));for(const [x,z] of [[1,1],[41,1],[1,41],[41,41]])tree2(T,x,z);}
       else if(r<.22){plaza(lotT(T,4,4,34,0));}
       else if(r<.27){market(lotT(T,4,4,34,0));}
       else{for(let a=0;a<2;a++)for(let b=0;b<2;b++){const L=lotT(T,2+a*22,2+b*22,17,b?0:2),q=hsh(i*5+a,j*7+b);
           if(r<.45&&!b)shop(L,a);else house(L,hv++);}
         for(const z of [2,21,40])for(const x of [20,21])if((x+z)%2===0)tree2(T,x,z);
         for(let x=2;x<=40;x+=3)P(T,x,G,20,(x%2)?22:23);}
       continue;}
     // quadra parcialmente ocupada: aproveita cada quarto livre com uma casa ou uma pracinha
     for(let a=0;a<2;a++)for(let b=0;b<2;b++){const x0=bx+a*22,z0=bz+b*22;if(!freeR(x0-1,z0-1,x0+20,z0+20))continue;
       const T2=mkT(null,x0,z0,0);FILL(T2,0,G-1,0,20,G-1,20,1);
       if(hsh(x0,z0)<.7)house(lotT(T2,2,2,17,b?0:2),hv++);
       else{for(let x=0;x<=20;x++)for(let z=0;z<=20;z++)if(x===10||z===10)P(T2,x,G-1,z,CBL.pedp);for(const [x,z] of [[4,4],[16,4],[4,16],[16,16]])tree2(T2,x,z);
         FU(T2,10,G,13,'banco',2);FU(T2,13,G,10,'banco',3);FU(T2,7,G,10,'banco',1);FU(T2,10,G,7,'banco',0);for(let k=1;k<20;k+=3){P(T2,k,G,1,22);P(T2,k,G,19,23);}}}}
   V.nfill=nb;}""")
open(p,'w').write(src);print('ok',len(src))
