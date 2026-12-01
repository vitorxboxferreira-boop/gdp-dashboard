# v3.2: Bairro Jardins — bairro planejado a noroeste da cidade (torre de escritórios, rua gastronômica, shopping,
# condomínio de sobrados, parque central, edifício residencial com piscina na cobertura, escola, casas e concessionária).
# Uso: patch13.py index.html (depois do patch12)
import sys
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v3.1','mobiliada para explorar · v3.2')
R("v:14,c3:","v:15,c3:")
R("isNewVer=s.v!==14;","isNewVer=s.v!==15;")
R("'Metros Quadrados 3.1: monumentos refeitos, praia cheia de banhistas e vendedores de cachorro-quente, picolé, churros e coco — use os botões do menu.'",
  "'Metros Quadrados 3.2: conheça o Bairro Jardins — torre de escritórios, rua gastronômica, shopping, parque, escola, condomínio e concessionária. Botão Bairro Jardins no menu.'")

# ---------- blocos novos ----------
R("\nconst NB=BL.length;",r"""
/* v3.2: Bairro Jardins */
for(const [k,n,t,o] of [['ripado','Ripado de madeira',[241,241,241]],['toldoV','Toldo vermelho',[242,242,242]],['toldoG','Toldo verde',[243,243,243]],['toldoA','Toldo azul',[244,244,244]],
  ['vverde','Vidro verde',[245,245,245]],['ipeR','Ipê rosa',[246,246,246],1],['ipeA','Ipê amarelo',[247,247,247],1],['graf','Painel grafite',[248,248,248]],['marm','Mármore',[48,48,48]]]){BL.push(o?{n,t,tr:1}:{n,t});CBL[k]=BL.length-1;}
for(const [pf,n,t0,len] of [['sz','Pizzaria',216,4],['sc','Churrascaria',220,6],['sf','Café',226,3],['ss','Shopping',229,4],['se','Escola',233,4],['sv','Veículos',237,4]])
  for(let k=0;k<len;k++){BL.push({n:'Letreiro '+n+' '+(k+1),t:[57,t0+k,57]});CBL[pf+k]=BL.length-1;}
const NB=BL.length;""")
R("for(const d of FD)if(!d.hide)INV_TABS","INV_TABS[1].ids.push(CBL.ripado,CBL.graf,CBL.marm,CBL.vverde,CBL.toldoV,CBL.toldoG,CBL.toldoA,CBL.ipeR,CBL.ipeA);\nfor(const d of FD)if(!d.hide)INV_TABS")

# ---------- texturas ----------
R("/* atlas em alta:",r"""(function(){ // v3.2: ripado, toldos, vidro verde, ipês, grafite e letreiros do bairro
  const R=mulberry(3232),q=k=>Math.round(k*14)/14,sh=(c,k)=>[c[0]*k,c[1]*k,c[2]*k,255];
  const gen=fn=>{const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++)a.push(fn(x,y));return a;};
  const put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=c.length>3?c[3]:255;}};
  put(241,gen((x,y)=>x%4===3?[58,36,22,255]:sh([176,118,70],q(1+Math.sin(y*.9+x)*.04+(R()-.5)*.06+(x%4===0?.08:0)))));
  const aw=c=>gen((x,y)=>((x>>2)&1)?sh([246,244,238],y>13?.85:1):sh(c,y>13?.85:1));
  put(242,aw([200,40,36]));put(243,aw([36,118,64]));put(244,aw([30,80,160]));
  put(245,gen((x,y)=>(x===0||y===0)?[56,66,62,255]:sh([60+y*3,132+y*3,116+y*2],q(1+((x+y)%11<2?.22:0)))));
  const leaf=(a,b)=>gen(()=>{const v=R();return v<.2?[0,0,0,0]:sh(v<.55?a:b,q(.85+R()*.3));});
  put(246,leaf([214,96,160],[246,150,200]));put(247,leaf([232,180,30],[252,220,80]));
  put(248,gen((x,y)=>sh([54,57,64],q(1+(x%8===0?-.2:0)+(R()-.5)*.05))));
  const sign=(t0,n,txt,bg,fg,fs)=>{try{const c=document.createElement('canvas');c.width=16*n;c.height=16;const g=c.getContext('2d');g.fillStyle=bg;g.fillRect(0,0,16*n,16);
      g.fillStyle='rgba(255,255,255,.18)';g.fillRect(0,0,16*n,1);g.fillStyle=fg;g.font='bold '+fs+'px Arial, Helvetica, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,8*n,8.5,16*n-4);
      const d=g.getImageData(0,0,16*n,16).data;for(let k=0;k<n;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=(y*16*n+k*16+x)*4;a.push([d[i],d[i+1],d[i+2],255]);}put(t0+k,a);}}catch(e){}};
  sign(216,4,'PIZZARIA','#a8221c','#fff4dc',11);sign(220,6,'CHURRASCARIA','#3b2416','#f0c060',11);sign(226,3,'CAFÉ','#f3e6cf','#5a3a22',12);
  sign(229,4,'SHOPPING','#0e2a47','#ffffff',11);sign(233,4,'ESCOLA','#f2b705','#13235c',12);sign(237,4,'VEÍCULOS','#121214','#ffffff',11);
})();
/* atlas em alta:""")
R("for(let t=208;t<216;t++)EMB[t]=.2;","for(let t=208;t<241;t++)EMB[t]=.2;for(const t of [242,243,244,245])EMB[t]=.35;EMB[248]=.5;")

# ---------- terreno plano ----------
R("[96,170,-84,-44]]","[96,170,-84,-44],[-246,-84,-202,-40]]")

# ---------- o bairro ----------
R("liberty(102,G,-50,.85);}}",r"""liberty(102,G,-50,.85);}}
  /* ================= BAIRRO JARDINS (noroeste): 3x3 quadras de 40 com avenidas-bulevar de 9 ================= */
  {const BX0=-242,BZ0=-198,RW=9,PR=49,P2=(x,y,z,id)=>V.put(x,y,z,id);
   const SIGN=(T,x,y,z,pf,n)=>{for(let k=0;k<n;k++)P(T,x+k,y,z,CBL[pf+k]);};
   const ground=(T,id)=>FILL(T,0,G-1,0,39,G-1,39,id);
   const ipe=(T,x,z,c)=>{for(let y=0;y<5;y++)P(T,x,G+y,z,6);for(let dx=-3;dx<=3;dx++)for(let dz=-3;dz<=3;dz++)for(let dy=-1;dy<=1;dy++){const d=dx*dx+dz*dz+dy*dy*5;if(d>10.5||(d>8&&((dx+dz+dy)&1)))continue;P(T,x+dx,G+5+dy,z+dz,c);}};
   const FX=(T,x,y,z,dir,say)=>{const w=T.f(x,z),v=RV[T.k](dir[0],dir[1]);V.fixed.push({x:w[0],y,z:w[1],yaw:Math.atan2(v[0],v[1]),seed:(w[0]*73+w[1]*31)|0,say});};
   const IN3=(T,x,y,z)=>{const w=T.f(x,z);V.inside.push([w[0],y,w[1]]);};
   // ---- avenidas: calçada de pedra portuguesa, duas faixas por sentido e canteiro central com ipês ----
   for(let x=BX0;x<BX0+3*PR+RW;x++)for(let z=BZ0;z<BZ0+3*PR+RW;z++){const lx=x-BX0,lz=z-BZ0,rx=lx%PR,rz=lz%PR,inX=rz<RW,inZ=rx<RW;if(!inX&&!inZ)continue;
     let id=CBL.asfa;
     if(inX&&!inZ){const b=rx-RW;if(rz<=1||rz>=7){id=CBL.pedp;if(b%4===1)walk.push([x,z]);if(rz===1&&b%10===5)FU(ID,x,G,z,'poste',0);if(rz===7&&b%10===0)FU(ID,x,G,z,'poste',2);}
       else if(rz===4){id=1;if(b%8===4&&b>2&&b<37)ipe(ID,x,z,((b>>3)+(lz>>5))&1?CBL.ipeR:CBL.ipeA);else if(b>1&&b<38&&b%2)P2(x,G,z,b%4===1?22:23);}
       else if(b<=1||b>=38)id=CBL.zblo;}
     else if(inZ&&!inX){const b=rz-RW;if(rx<=1||rx>=7){id=CBL.pedp;if(b%4===1)walk.push([x,z]);if(rx===1&&b%10===5)FU(ID,x,G,z,'poste',1);if(rx===7&&b%10===0)FU(ID,x,G,z,'poste',3);}
       else if(rx===4){id=1;if(b%8===4&&b>2&&b<37)ipe(ID,x,z,((b>>3)+(lx>>5))&1?CBL.ipeA:CBL.ipeR);else if(b>1&&b<38&&b%2)P2(x,G,z,b%4===1?23:22);}
       else if(b<=1||b>=38)id=CBL.zbns;}
     P2(x,G-1,z,id);}
   for(let z=-85;z<=-43;z++)P2(-86,G-1,z,CBL.pedp);for(let z=-51;z<=-43;z++)P2(-86,G-1,z,(z<=-50||z>=-44)?CBL.pedp:CBL.asfa);
   const BLK=(i,j,k)=>lotT(mkT(null,BX0+RW+i*PR,BZ0+RW+j*PR,0),0,0,40,k);

   /* ---- (0,0) EDIFÍCIO HORIZONTE: torre corporativa de 12 andares sobre embasamento de vidro ---- */
   {const T=BLK(0,0,0);ground(T,1);FILL(T,4,G-1,4,35,G-1,39,CBL.pedp);FILL(T,6,G-1,31,33,G-1,37,CBL.marm);
    for(let x=10;x<=29;x++){P(T,x,G-1,35,WATER);P(T,x,G-2,35,CBL.azul);}
    for(const z of [10,18,26])for(const x of [4,35])ipe(T,x,z,z===18?CBL.ipeA:CBL.ipeR);
    for(const x of [8,31])FU(T,x,G,36,'banco',0);
    // embasamento: saguão de pé-direito duplo
    for(let x=8;x<=31;x++)for(let z=8;z<=30;z++){const e=x===8||x===31||z===8||z===30;P(T,x,G-1,z,CBL.marm);P(T,x,G+8,z,CBL.graf);
      if(e)for(let y=G;y<=G+7;y++){const col=((x===8||x===31)&&(z===8||z===30))||((x===8||x===31)?z%5===3:x%5===3);P(T,x,y,z,col||y===G+7?CBL.graf:10);}}
    for(let x=18;x<=21;x++)for(let y=G;y<=G+2;y++)P(T,x,y,30,0);
    FILL(T,14,G+4,31,25,G+4,34,CBL.graf);for(const x of [14,25])for(let y=G;y<G+4;y++)P(T,x,y,34,CBL.graf);
    for(let x=17;x<=22;x++)FU(T,x,G,16,'balcao',0);FU(T,19,G+1,16,'notebook',0);FU(T,21,G+1,16,'notebook',0);FX(T,20,G,15,[0,1],'Bem-vindo ao Edifício Horizonte! Os escritórios ficam do 1º ao 12º andar.');
    FU(T,11,G,24,'sofa',1);FU(T,13,G,24,'mesacentro');FU(T,28,G,23,'sofa',3);FU(T,26,G,24,'mesacentro');for(const [x,z] of [[9,9],[30,9],[9,29],[30,29],[16,28],[23,28]])FU(T,x,G,z,'vaso');
    for(let x=11;x<=29;x+=6)for(let z=11;z<=27;z+=6)FU(T,x,G+7,z,'lumgalpao');IN3(T,15,G,22);IN3(T,24,G,22);
    // torre
    const TF=12;for(let f=0;f<TF;f++){const y0=G+9+4*f;
      for(let x=12;x<=27;x++)for(let z=12;z<=26;z++){const e=x===12||x===27||z===12||z===26;P(T,x,y0+3,z,e?CBL.graf:CBL.marm);
        if(e)for(let y=y0;y<=y0+2;y++){const col=((x===12||x===27)&&(z===12||z===26))||((x===12||x===27)?z%4===0:x%4===0);P(T,x,y,z,col?CBL.graf:10);}}
      for(let x=18;x<=21;x++)for(let z=17;z<=20;z++)for(let y=y0;y<=y0+2;y++)if(x===18||x===21||z===17||z===20)P(T,x,y,z,(z===20&&(x===19||x===20)&&y<y0+2)?CBL.vverde:CBL.graf);
      for(const x of [14,16,24,26])for(const z of [14,22]){FU(T,x,y0,z,'escrivaninha',0);FU(T,x,y0+1,z,'notebook',0);FU(T,x,y0,z+1,'cadeira',2);}
      FU(T,13,y0,25,'vaso');FU(T,26,y0,13,'vaso');for(const [x,z] of [[15,18],[24,18],[15,24],[24,24]])FU(T,x,y0+2,z,'lumteto');}
    for(let y=G+8;y<=G+9+4*TF;y++)for(let x=18;x<=21;x++)for(let z=17;z<=20;z++)if(x===18||x===21||z===17||z===20)if(y<G+9||y>G+8+4*TF-1)P(T,x,y,z,CBL.graf);
    const TOP=G+9+4*TF;for(let x=12;x<=27;x++)for(let z=12;z<=26;z++)if(x===12||x===27||z===12||z===26)for(let y=TOP;y<=TOP+3;y++)if(y===TOP+3||(x+z)%4===0)P(T,x,y,z,CBL.graf);
    for(let y=TOP;y<=TOP+12;y++)P(T,19,y,19,CBL.graf);P(T,19,TOP+13,19,18);FILL(T,15,TOP,15,23,TOP,23,CBL.conc);for(let x=17;x<=21;x++)P(T,x,TOP,19,31);for(const x of [17,21])for(let z=17;z<=21;z++)P(T,x,TOP,z,31);}

   /* ---- (1,0) RUA GASTRONÔMICA: pizzaria, churrascaria e café com terraços voltados ao parque ---- */
   {const T=BLK(1,0,0);ground(T,CBL.pedp);FILL(T,0,G-1,0,39,G-1,5,CBL.calc);FILL(T,0,G-1,30,39,G-1,38,CBL.taco);
    const RS=[{x0:1,x1:12,w:11,aw:CBL.toldoV,sg:'sz',n:4},{x0:14,x1:25,w:CBL.ripado,aw:CBL.toldoG,sg:'sc',n:6},{x0:27,x1:38,w:CBL.pbra,aw:CBL.toldoA,sg:'sf',n:3}];
    for(const r of RS){const xc=Math.floor((r.x0+r.x1)/2);
      for(let x=r.x0;x<=r.x1;x++)for(let z=7;z<=28;z++){const e=x===r.x0||x===r.x1||z===7||z===28;P(T,x,G-1,z,CBL.taco);P(T,x,G+5,z,CBL.graf);
        if(e)for(let y=G;y<=G+4;y++){let id=r.w;if(z===28&&x>r.x0&&x<r.x1&&y<=G+2)id=(x-r.x0)%3===0?CBL.graf:10;P(T,x,y,z,id);}
        if(e)P(T,x,G+6,z,r.w===11?11:CBL.graf);}
      for(let x=r.x0;x<=r.x1;x++){P(T,x,G+3,29,r.aw);P(T,x,G+3,30,r.aw);}
      for(const x of [xc,xc+1])for(let y=G;y<=G+1;y++)P(T,x,y,28,0);
      SIGN(T,xc+1-Math.floor(r.n/2),G+4,28,r.sg,r.n);
      for(const tx of [r.x0+2,r.x0+6,r.x0+10])for(const tz of [33,36]){FU(T,tx,G,tz,'mesa');FU(T,tx-1,G,tz,'cadeira',1);if(tx+1<=r.x1)FU(T,tx+1,G,tz,'cadeira',3);FU(T,tx,G+1,tz,'pratos');}
      for(let x=r.x0;x<=r.x1;x+=3)FU(T,x,G,38,'vaso');
      for(const [x,z] of [[r.x0+3,12],[r.x1-3,12],[r.x0+3,22],[r.x1-3,22]])FU(T,x,G+4,z,'lumteto');IN3(T,xc,G,20);}
    // pizzaria: forno a lenha de tijolos, balcão e salão
    FILL(T,2,G,8,5,G+2,10,11);FILL(T,3,G+3,8,4,G+3,9,11);P(T,3,G,10,0);P(T,4,G,10,0);P(T,3,G,9,18);P(T,4,G,9,18);for(let y=G+3;y<=G+7;y++)P(T,3,y,8,11);
    for(let x=6;x<=10;x++)FU(T,x,G,12,'balcao',0);FU(T,7,G+1,12,'pratos');FU(T,9,G+1,12,'cafeteira',0);FU(T,8,G,8,'fogao',0);FU(T,10,G,8,'geladeira',0);FU(T,11,G,8,'pia',0);
    for(const [x,z] of [[4,16],[9,16],[4,21],[9,21],[4,25]]){FU(T,x,G,z,'mesa');FU(T,x-1,G,z,'cadeira',1);FU(T,x+1,G,z,'cadeira',3);FU(T,x,G+1,z,'pratos');}
    FU(T,2,G+1,18,'quadro',1);FU(T,11,G+1,20,'quadro',3);FX(T,5,G,11,[0,1],'Pizza de calabresa saindo do forno a lenha! Vai uma fatia?');
    // churrascaria: churrasqueira, buffet de saladas, mesas compridas e adega
    for(let x=15;x<=24;x++)P(T,x,G+1,8,11);for(let x=16;x<=19;x++){FU(T,x,G,9,'fogao',0);FU(T,x,G+1,9,'panela');}for(let x=20;x<=23;x++)FU(T,x,G,9,'balcao',0);
    for(let x=17;x<=22;x++){FU(T,x,G,13,'balcao',0);FU(T,x,G+1,13,x%2?'fruteira':'pratos');}
    for(const tz of [17,18,19,23,24,25])for(const tx of [17,22]){FU(T,tx,G,tz,'mesa');FU(T,tx-1,G,tz,'cadeira',1);FU(T,tx+1,G,tz,'cadeira',3);FU(T,tx,G+1,tz,'pratos');}
    for(let z=14;z<=16;z++)for(let y=G;y<=G+2;y++)P(T,24,y,z,32);FX(T,19,G,15,[0,1],'É espeto corrido! Picanha, maminha, costela e fraldinha. Bom apetite!');
    // café: vitrine de doces, máquina de expresso e mesinhas
    for(let x=29;x<=33;x++)FU(T,x,G,14,'vitrine',0);for(let x=34;x<=36;x++)FU(T,x,G,14,'balcao',0);FU(T,35,G+1,14,'cafeteira',0);FU(T,36,G+1,14,'micro',0);
    FU(T,29,G,8,'geladeira',0);FU(T,31,G,8,'pia',0);FU(T,32,G,8,'balcao',0);FU(T,32,G+1,8,'cafeteira',0);
    for(const [x,z] of [[30,19],[35,19],[30,24],[35,24]]){FU(T,x,G,z,'mesa');FU(T,x,G,z-1,'cadeira',0);FU(T,x,G,z+1,'cadeira',2);FU(T,x,G+1,z,'fruteira');}
    FU(T,28,G,26,'poltrona',1);FU(T,37,G,26,'poltrona',3);for(let z=17;z<=19;z++)for(let y=G;y<=G+1;y++)P(T,37,y,z,32);FX(T,35,G,13,[0,1],'Um expresso e um pão de queijo? Saindo agorinha!');
    for(let x=2;x<=37;x+=5)FU(T,x,G,2,'lixeira');ipe(T,7,3,CBL.ipeR);ipe(T,32,3,CBL.ipeA);}

   /* ---- (2,0) SHOPPING JARDINS: dois pisos, átrio com claraboia, fonte, escada e 16 lojas ---- */
   {const T=BLK(2,0,0);ground(T,CBL.pedp);const X0=3,X1=36,Z0=4,Z1=31,F2=G+5,RF=G+11;
    const voidF2=(x,z)=>x>=17&&x<=22&&z>=10&&z<=25;
    for(let x=X0;x<=X1;x++)for(let z=Z0;z<=Z1;z++){const e=x===X0||x===X1||z===Z0||z===Z1;P(T,x,G-1,z,CBL.marm);if(!voidF2(x,z))P(T,x,F2,z,CBL.marm);P(T,x,RF,z,voidF2(x,z)?10:CBL.pbra);
      if(e){for(let y=G;y<RF;y++){let id=CBL.pbra;const lin=(z===Z0||z===Z1)?x:z;
          if(z===Z1&&x>=15&&x<=24)id=(x%3===0||y===F2)?CBL.graf:10;
          else if(y===F2)id=CBL.graf;else if((y===G+7||y===G+8))id=lin%4===0?CBL.pbra:CBL.vpre;else if(y>=G+1&&y<=G+3&&lin%5!==0&&z===Z1)id=10;
          P(T,x,y,z,id);}P(T,x,RF+1,z,CBL.graf);}}
    for(let x=18;x<=21;x++)for(let y=G;y<=G+2;y++)P(T,x,y,Z1,0);SIGN(T,18,G+4,Z1,'ss',4);
    FILL(T,12,F2,Z1+1,27,F2,Z1+4,CBL.graf);for(const x of [12,27])for(let y=G;y<F2;y++)P(T,x,y,Z1+4,CBL.graf);
    // lojas: 4 por lado e por piso
    const SEG=[[5,9],[11,15],[17,21],[23,30]],TH=[['moveis','eletro','roupas','livros'],['cozinha','quarto','sorvete','brinq'],['roupas','moveis','eletro','quarto'],['livros','cozinha','sorvete','moveis']];
    const shopFill=(side,z0,z1,y,th)=>{const bx=side?35:4,fw=side?-1:1,r=side?3:1,X=d=>bx+fw*d,zc=Math.floor((z0+z1)/2);
      if(th==='moveis'){FU(T,X(0),y,side?z0:z0+1,'sofa',r);FU(T,X(2),y,zc,'mesacentro');FU(T,X(0),y,z1,'abajur');FU(T,X(4),y,z0,'poltrona',r);FU(T,X(0),y+1,zc,'quadro',r);FU(T,X(3),y,z1,'tapete');}
      else if(th==='eletro'){for(let z=z0;z<=z1;z+=2){FU(T,X(0),y,z,'rack',r);FU(T,X(0),y+1,z,'tv',r);}FU(T,X(4),y,zc,'balcao',r);FU(T,X(4),y+1,zc,'notebook',r);FU(T,X(6),y,z0,'geladeira',r);FU(T,X(6),y,z1,'maquina',r);}
      else if(th==='roupas'){for(let z=z0;z<=z1;z++)FU(T,X(0),y,z,'guarda',r);FU(T,X(3),y,zc,'tapete');FU(T,X(3),y+1,z0,'espelho',side?0:0);FU(T,X(6),y,z1,'caixa',r);}
      else if(th==='livros'){for(let z=z0;z<=z1;z++){P(T,X(0),y,z,32);P(T,X(0),y+1,z,32);}FU(T,X(3),y,zc,'mesa');FU(T,X(3),y+1,zc,'notebook',r);FU(T,X(5),y,z0,'poltrona',r);FU(T,X(5),y,z1,'poltrona',r);}
      else if(th==='cozinha'){FU(T,X(0),y,z0,'geladeira',r);FU(T,X(0),y,z0+1,'fogao',r);FU(T,X(0),y,z0+2,'pia',r);FU(T,X(0),y,z0+3,'balcao',r);FU(T,X(0),y+1,z0+3,'micro',r);FU(T,X(3),y,zc,'mesa');FU(T,X(3),y+1,zc,'fruteira');FU(T,X(4),y,zc,'cadeira',side?1:3);}
      else if(th==='quarto'){FU(T,X(side?1:0),y,side?z0:z0,'cama',r===1?1:3);FU(T,X(0),y,z1,'criado',r);FU(T,X(0),y+1,z1,'abajur');FU(T,X(5),y,z1,'guarda',r);}
      else if(th==='sorvete'){for(let z=z0;z<=z1;z++)FU(T,X(0),y,z,'freezer');FU(T,X(3),y,zc,'mesa');FU(T,X(3),y,zc-1,'cadeira',0);FU(T,X(3),y,zc+1,'cadeira',2);FU(T,X(6),y,z0,'caixa',r);}
      else{for(let z=z0;z<=z1;z++)FU(T,X(0),y,z,'prateleira',side?1:1);FU(T,X(4),y,zc,'bola');FU(T,X(5),y,z0,'bola');FU(T,X(6),y,z1,'caixa',r);}
      FU(T,X(4),y+3,zc,'lumteto');};
    for(const side of [0,1])for(let fl=0;fl<2;fl++){const y=fl?F2+1:G,fx=side?25:14,bx=side?35:4;
      for(let s=0;s<4;s++){const [z0,z1]=SEG[s];if(s<3)for(let x=Math.min(bx,fx);x<=Math.max(bx,fx);x++)for(let yy=y;yy<=y+3;yy++)P(T,x,yy,z1+1,CBL.pbra);
        for(let z=z0;z<=z1;z++)for(let yy=y;yy<=y+3;yy++){const zc=Math.floor((z0+z1)/2);P(T,fx,yy,z,(z===zc||z===zc+1)&&yy<=y+1?0:(yy===y+3?CBL.graf:10));}
        shopFill(side,z0,z1,y,TH[fl*2+side][s]);IN3(T,side?31:8,y,Math.floor((z0+z1)/2));}}
    for(let x=16;x<=23;x++)for(const z of [9,26])if(!(z===26&&(x===18||x===19)))P(T,x,F2+1,z,10);for(let z=9;z<=26;z++){P(T,16,F2+1,z,10);P(T,23,F2+1,z,10);}
    for(let i=0;i<5;i++)for(const x of [18,19]){for(let y=G;y<G+i;y++)P(T,x,y,21+i,CBL.marm);FU(T,x,G+i,21+i,'escada',2);}
    for(let dx=-3;dx<=3;dx++)for(let dz=-3;dz<=3;dz++){const d=Math.hypot(dx-.5,dz-.5);if(d<1.9){P(T,19+dx,G-1,15+dz,WATER);}else if(d<2.9)P(T,19+dx,G,15+dz,34);}
    for(let y=G;y<=G+2;y++)P(T,19,y,15,34);P(T,19,G+3,15,WATER);
    for(const [x,z] of [[15,8],[24,8],[15,27],[24,27]])FU(T,x,G,z,'vaso');FU(T,15,G,15,'banco',1);FU(T,24,G,15,'banco',3);
    FX(T,21,G,29,[0,1],'Bem-vindo ao Shopping Jardins! Hoje tem liquidação no segundo piso.');IN3(T,19,G,12);IN3(T,20,F2+1,8);
    for(const x of [2,37])for(let z=6;z<=30;z+=8)ipe(T,x,z,z%16?CBL.ipeA:CBL.ipeR);}

   /* ---- (0,1) CONDOMÍNIO VILLA JARDINS: 5 sobrados geminados com varanda de vidro, clube com piscina ---- */
   {const T=BLK(0,1,1);ground(T,1);
    for(let u=0;u<5;u++){const x0=2+7*u,x1=x0+7,W=u%2?CBL.pbeg:CBL.pbra;
      for(let x=x0;x<=x1;x++)for(let z=18;z<=31;z++){const e=x===x0||x===x1||z===18||z===31;P(T,x,G-1,z,CBL.taco);P(T,x,G+3,z,e?CBL.graf:CBL.taco);P(T,x,G+7,z,CBL.graf);
        if(e)for(let y=G;y<=G+6;y++){if(y===G+3)continue;let id=W;const ix=x-x0;
          if(z===31&&ix>0&&ix<7){if(y<=G+1)id=(ix===4)?0:(ix===3?W:10);else if(y===G+2)id=W;else if(y<=G+5)id=(ix>=2&&ix<=5)?10:CBL.ripado;else id=CBL.ripado;}
          if(z===18&&ix>1&&ix<6&&(y===G+1||y===G+5))id=10;P(T,x,y,z,id);}
        if(e)P(T,x,G+8,z,CBL.graf);}
      FILL(T,x0+1,G+3,32,x1-1,G+3,33,CBL.graf);for(let x=x0+1;x<=x1-1;x++)P(T,x,G+4,33,10);
      for(let i=0;i<3;i++){for(let y=G;y<G+i;y++)P(T,x0+6,y,22+i,CBL.conc);FU(T,x0+6,G+i,22+i,'escada',2);P(T,x0+6,G+3,22+i,0);}
      FU(T,x0+1,G,27,'sofa',1);FU(T,x0+5,G,26,'rack',3);FU(T,x0+5,G+1,26,'tv',3);FU(T,x0+3,G,26,'tapete');FU(T,x0+3,G,27,'tapete');
      FU(T,x0+1,G,19,'geladeira',0);FU(T,x0+2,G,19,'fogao',0);FU(T,x0+3,G,19,'pia',0);FU(T,x0+4,G,19,'balcao',0);FU(T,x0+4,G+1,19,'micro',0);
      FU(T,x0+3,G,22,'mesa');FU(T,x0+2,G,22,'cadeira',1);FU(T,x0+4,G,22,'cadeira',3);FU(T,x0+3,G+1,22,'fruteira');FU(T,x0+3,G+2,24,'lumteto');FU(T,x0+3,G+2,28,'lumteto');
      FU(T,x0+2,G+4,19,'cama',0);FU(T,x0+1,G+4,19,'criado',0);FU(T,x0+1,G+5,19,'abajur');FU(T,x0+4,G+4,19,'criado',0);FU(T,x0+4,G+5,19,'abajur');FU(T,x0+5,G+4,21,'guarda',3);
      FU(T,x0+1,G+4,24,'box');FU(T,x0+1,G+4,26,'privada',1);FU(T,x0+1,G+4,27,'piaban',1);FU(T,x0+1,G+5,27,'espelho',1);FU(T,x0+4,G+4,29,'poltrona',2);FU(T,x0+3,G+6,22,'lumteto');FU(T,x0+3,G+6,27,'lumteto');
      FILL(T,x0+1,G-1,32,x0+2,G-1,39,CBL.pedp);FILL(T,x0+4,G-1,32,x0+4,G-1,39,CBL.pedp);FU(T,x0+1,G,34,['gol','fusca','lancer','picape','taxi'][u],0);
      for(let z=33;z<=37;z++)P(T,x0+5,G,z,(z+u)%2?22:23);P(T,x0+6,G,39,7);P(T,x0+3,G,39,7);IN3(T,x0+3,G,25);}
    for(let x=1;x<=38;x++)P(T,x,G,12,7);for(const x of [6,20,33])P(T,x,G,12,0);
    FILL(T,4,G-1,1,35,G-1,10,CBL.taco);for(let x=8;x<=31;x++)for(let z=3;z<=8;z++){const rim=x===8||x===31||z===3||z===8;if(rim)P(T,x,G-1,z,CBL.pedp);else{P(T,x,G-1,z,WATER);P(T,x,G-2,z,WATER);P(T,x,G-3,z,CBL.azul);}}
    for(let x=10;x<=30;x+=4)FU(T,x,G,10,'banco',2);for(let x=34;x<=38;x++)for(let z=2;z<=6;z++){P(T,x,G+3,z,CBL.telv);if((x===34||x===38)&&(z===2||z===6))for(let y=G;y<G+3;y++)P(T,x,y,z,6);}
    FU(T,35,G,3,'fogao',0);FU(T,37,G,3,'balcao',0);FU(T,36,G,5,'mesa');ipe(T,2,15,CBL.ipeR);ipe(T,37,15,CBL.ipeA);ipe(T,19,15,CBL.ipeR);}

   /* ---- (1,1) PARQUE CENTRAL: lago com fonte, coreto, parquinho, alamedas e ipês ---- */
   {const T=BLK(1,1,0);ground(T,1);const cx=19.5,cz=19.5;
    for(let x=0;x<40;x++)for(let z=0;z<40;z++){const dx=x-cx,dz=z-cz,d=Math.hypot(dx,dz),ring=x<2||x>37||z<2||z>37,diag=Math.abs(Math.abs(dx)-Math.abs(dz))<1.3&&d>10.5&&d<26,circ=d>=9.2&&d<11.4;
      if(ring||diag||circ){P(T,x,G-1,z,CBL.pedp);if((x*7+z*3)%9===0)walk.push(T.f(x,z));}
      else if(d<7.4){P(T,x,G-1,z,WATER);P(T,x,G-2,z,WATER);P(T,x,G-3,z,4);}
      else if(d<9.2){P(T,x,G-1,z,CBL.pedp);if(d<8.3)P(T,x,G,z,34);}
      else if((x*7+z*3)%13===0&&d>12)P(T,x,G,z,(x+z)%2?22:23);}
    for(const [x,z] of [[19,19],[20,19],[19,20],[20,20]])for(let y=G-1;y<=G+2;y++)P(T,x,y,z,34);for(const [x,z] of [[19,19],[20,19],[19,20],[20,20]])P(T,x,G+3,z,WATER);
    {const gx=8,gz=31;for(let dx=-3;dx<=3;dx++)for(let dz=-3;dz<=3;dz++){const d=Math.hypot(dx,dz);if(d>3.4)continue;P(T,gx+dx,G,gz+dz,CBL.pbra);if(d>2.6&&((dx+dz)&1)===0&&(dx===0||dz===0||Math.abs(dx)===Math.abs(dz)))for(let y=G+1;y<=G+3;y++)P(T,gx+dx,y,gz+dz,CBL.pbra);}
      for(let k=0;k<=3;k++)for(let dx=-4;dx<=4;dx++)for(let dz=-4;dz<=4;dz++)if(Math.hypot(dx,dz)<=4-k*1.2)P(T,gx+dx,G+4+k,gz+dz,CBL.telv);FU(T,gx,G+3,gz,'lumteto');}
    FILL(T,26,G-1,4,35,G-1,13,4);for(const [x,z] of [[28,6],[33,6]])for(let y=G;y<=G+3;y++)P(T,x,y,z,CBL.graf);for(let x=28;x<=33;x++)P(T,x,G+3,6,CBL.graf);
    for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){const edges=(a%2===0)+(b%2===0)+(c%2===0);if(edges>=2)P(T,28+a,G+b,9+c,[29,30,31][(a+b+c)%3]);}
    for(let i=0;i<3;i++){for(let y=G;y<G+i;y++)P(T,33,y,9+i,CBL.pbeg);FU(T,33,G+i,9+i,'escada',2);}P(T,33,G+2,12,CBL.pbeg);
    for(const [x,z,c] of [[6,7,CBL.ipeR],[33,33,CBL.ipeA],[6,20,CBL.ipeA],[33,20,CBL.ipeR],[20,5,CBL.ipeR],[26,34,CBL.ipeA],[13,14,CBL.ipeA],[26,26,CBL.ipeR]])ipe(T,x,z,c);
    for(const [x,z,r] of [[19,7,0],[20,32,2],[7,19,1],[32,20,3],[15,7,0],[24,32,2]])FU(T,x,G,z,'banco',r);
    for(const [x,z,r] of [[12,5,0],[27,5,0],[12,34,2],[27,34,2]])FU(T,x,G,z,'poste',r);for(const [x,z] of [[21,7],[18,32],[7,17],[32,22]])FU(T,x,G,z,'lixeira');
    FU(T,23,G,34,'picole',0);FX(T,23,G,33,[0,1],'Olha o picolé! Tem de coco, uva e limão!');}

   /* ---- (2,1) EDIFÍCIO JARDINS: residencial de 8 andares, sacadas de vidro e piscina na cobertura ---- */
   {const T=BLK(2,1,3),NF=8;ground(T,1);FILL(T,14,G-1,28,20,G-1,39,CBL.pedp);
    for(let f=0;f<NF;f++){const y0=G+4*f;FILL(T,3,y0-1,8,31,y0-1,27,CBL.conc);FILL(T,15,y0-1,9,19,y0-1,26,CBL.marm);
      for(let x=3;x<=31;x++)for(let z=8;z<=27;z++){if(!(x===3||x===31||z===8||z===27))continue;const lin=(x===3||x===31)?z:x,pil=((x===3||x===31)&&(z===8||z===27))||lin%4===3;
        for(let y=y0;y<=y0+2;y++){let id;if(pil)id=CBL.graf;else if(z===27||z===8)id=y<=y0+1?10:CBL.ripado;else id=(y===y0+1&&lin%4!==1)?10:CBL.pbra;P(T,x,y,z,id);}}
      FILL(T,14,y0,9,14,y0+2,26,W0);FILL(T,20,y0,9,20,y0+2,26,W0);apt(mkT(T,4,9,0),y0);apt(mkT(T,31,27,2),y0);FU(T,17,y0+2,18,'lumteto');FU(T,17,y0+2,24,'lumteto');
      if(f>0)for(let x=4;x<=30;x++){if(x>=14&&x<=20)continue;for(const [z1,z2] of [[28,29],[7,6]]){P(T,x,y0-1,z1,CBL.conc);P(T,x,y0-1,z2,CBL.conc);P(T,x,y0,z2,10);}
        if(x===4||x===13||x===21||x===30)for(const z of [28,7])P(T,x,y0,z,10);}
      if(f>0){FU(T,7,y0,28,'vaso');FU(T,27,y0,28,'vaso');FU(T,10,y0,28,'cadeira',0);FU(T,24,y0,28,'cadeira',0);}}
    for(let f=0;f<NF-1;f++){const y0=G+4*f,r=f%2?11:10,xs=f%2?[18,17,16]:[16,17,18],rr=f%2?1:3;xs.forEach((x,i)=>{for(let y=y0;y<y0+i;y++)P(T,x,y,r,CBL.conc);FU(T,x,y0+i,r,'escada',rr);});for(const x of [16,17,18])P(T,x,y0+3,r,0);}
    const top=G+4*NF-1;FILL(T,3,top,8,31,top,27,CBL.taco);for(let x=3;x<=31;x++)for(let z=8;z<=27;z++)if(x===3||x===31||z===8||z===27)P(T,x,top+1,z,10);
    for(let x=6;x<=13;x++)for(let z=12;z<=23;z++){const rim=x===6||x===13||z===12||z===23;P(T,x,top+1,z,rim?CBL.azul:WATER);}
    for(let x=20;x<=28;x++)for(let z=12;z<=22;z+=2)P(T,x,top+3,z,8);for(const [x,z] of [[20,12],[28,12],[20,22],[28,22]])for(let y=top+1;y<=top+2;y++)P(T,x,y,z,6);
    for(let z=13;z<=21;z+=4)FU(T,24,top+1,z,'mesa');for(const z of [14,18])FU(T,22,top+1,z,'banco',1);for(const [x,z] of [[5,10],[29,10],[5,25],[29,25]])FU(T,x,top+1,z,'vaso');FU(T,24,top+2,17,'lumteto');
    for(const x of [16,17,18])for(let y=G;y<=G+1;y++)P(T,x,y,27,0);FILL(T,13,G+3,28,21,G+3,31,CBL.graf);for(const x of [13,21])for(let y=G;y<G+3;y++)P(T,x,y,31,CBL.graf);
    FX(T,17,G,25,[0,1],'Bem-vindo ao Edifício Jardins! Tem apartamento à venda no 7º andar, com vista para o parque.');
    for(const [x,z,c] of [[6,34,CBL.ipeR],[28,34,CBL.ipeA],[6,3,CBL.ipeA],[28,3,CBL.ipeR]])ipe(T,x,z,c);for(const x of [3,8,25,30])FU(T,x,G,33,['lancer','gol','f40','fusca'][x%4],0);}

   /* ---- (0,2) ESCOLA JARDINS: 2 andares, salas de aula, biblioteca e quadra poliesportiva ---- */
   {const T=BLK(0,2,2);ground(T,1);const X0=4,X1=35,Z0=21,Z1=33,ROOMS=[[5,10],[12,17],[19,24],[26,34]],COL=[31,30,29,CBL.pver];
    for(let f=0;f<2;f++){const y0=G+4*f;
      for(let x=X0;x<=X1;x++)for(let z=Z0;z<=Z1;z++){const e=x===X0||x===X1||z===Z0||z===Z1;P(T,x,y0-1,z,CBL.piso);
        if(e)for(let y=y0;y<=y0+2;y++){let id=CBL.pbra;const ri=ROOMS.findIndex(r=>x>=r[0]-1&&x<=r[1]+1);
          if(z===Z1){id=(y===y0+1&&x%3!==0)?10:(ri>=0?COL[ri]:CBL.pbra);}else if(z===Z0&&y===y0+1&&x%2===0)id=10;P(T,x,y,z,id);}}
      for(let x=X0;x<=X1;x++)P(T,x,y0,29,CBL.pbra),P(T,x,y0+1,29,CBL.pbra),P(T,x,y0+2,29,CBL.pbra);
      ROOMS.forEach(([a,b],i)=>{if(i<3)for(let z=22;z<=28;z++)for(let y=y0;y<=y0+2;y++)P(T,b+1,y,z,CBL.pbra);const xc=Math.floor((a+b)/2);
        P(T,xc,y0,29,0);P(T,xc,y0+1,29,0);for(let x=xc-1;x<=xc+1;x++)P(T,x,y0+1,Z0,CBL.asfa);
        if(f===1&&i===3){for(let x=a;x<=b;x++)for(let y=y0;y<=y0+1;y++)P(T,x,y,22,32);for(const x of [a+2,b-2]){FU(T,x,y0,26,'mesa');FU(T,x-1,y0,26,'cadeira',1);FU(T,x+1,y0,26,'cadeira',3);FU(T,x,y0+1,26,'notebook',0);}}
        else{FU(T,xc,y0,23,'escrivaninha',2);FU(T,xc,y0+1,23,'notebook',2);for(let x=a+1;x<=b-1;x+=2)for(const z of [25,27]){FU(T,x,y0,z,'escrivaninha',2);FU(T,x,y0,z+1,'cadeira',2);}}
        FU(T,xc,y0+2,25,'lumteto');IN3(T,xc,y0,24);});
      FU(T,6,y0,31,'vaso');FU(T,12,y0+2,31,'lumteto');FU(T,24,y0+2,31,'lumteto');for(const x of [10,16,22])FU(T,x,y0,32,'banco',2);}
    for(let i=0;i<3;i++){for(let y=G;y<G+i;y++)P(T,31+i,y,31,CBL.conc);FU(T,31+i,G+i,31,'escada',3);P(T,31+i,G+3,31,0);}
    FILL(T,X0,G+7,Z0,X1,G+7,Z1,CBL.graf);for(let x=X0;x<=X1;x++){P(T,x,G+8,Z0,CBL.graf);P(T,x,G+8,Z1,CBL.graf);}
    for(const x of [19,20])for(let y=G;y<=G+1;y++)P(T,x,y,Z1,0);SIGN(T,18,G+7,Z1,'se',4);FILL(T,16,G+3,34,23,G+3,36,CBL.graf);for(const x of [16,23])for(let y=G;y<G+3;y++)P(T,x,y,36,CBL.pbra);
    FX(T,8,G,22,[0,1],'Bom dia, turma! Hoje tem prova de matemática, hein!');
    for(let x=5;x<=34;x++)for(let z=3;z<=17;z++){const line=x===5||x===34||z===3||z===17||x===19||x===20||Math.abs(Math.hypot(x-19.5,z-10)-3)<.5;P(T,x,G-1,z,line?28:30);}
    FU(T,5,G,12,'trave',1);FU(T,34,G,9,'trave',3);for(let x=6;x<=33;x+=4)FU(T,x,G,19,'banco',2);
    for(let x=2;x<=37;x++)for(const z of [1,19])if(z===1||x<4||x>35)P(T,x,G,z,7);ipe(T,2,36,CBL.ipeA);ipe(T,37,36,CBL.ipeR);ipe(T,2,26,CBL.ipeR);ipe(T,37,26,CBL.ipeA);}

   /* ---- (1,2) CASAS DE FAMÍLIA: 4 casas mobiliadas com quintal ---- */
   {const T0=BLK(1,2,0);ground(T0,1);for(let a=0;a<2;a++)for(let b=0;b<2;b++)house(lotT(T0,2+a*19,2+b*19,17,b?0:2),hv++);for(const z of [6,19,33])ipe(T0,19,z,z===19?CBL.ipeA:CBL.ipeR);}

   /* ---- (2,2) JARDINS VEÍCULOS: concessionária com showroom de vidro, pátio de seminovos e oficina ---- */
   {const T=BLK(2,2,2);ground(T,CBL.asfa);const X0=4,X1=35,Z0=14,Z1=30,HT=G+6;
    for(let x=X0;x<=X1;x++)for(let z=Z0;z<=Z1;z++){const e=x===X0||x===X1||z===Z0||z===Z1;P(T,x,G-1,z,CBL.marm);
      if(e)for(let y=G;y<HT;y++){let id;if(z===Z0)id=y===HT-1?CBL.graf:CBL.pbra;else id=y===HT-1?CBL.graf:((z===Z1?x:z)%4===0?CBL.graf:10);P(T,x,y,z,id);}}
    FILL(T,2,HT,12,37,HT,34,CBL.graf);for(const x of [19,20])for(let y=G;y<=G+2;y++)P(T,x,y,Z1,0);SIGN(T,18,HT-1,Z1,'sv',4);for(const x of [19,20])for(let y=G;y<=G+1;y++)P(T,x,y,Z0,0);
    for(const [x,z,k,r] of [[6,16,'f40',0],[11,22,'bugatti',0],[17,24,'lancer',1],[26,17,'carrov',0],[30,23,'picape',0]])FU(T,x,G,z,k,r);
    for(const x of [15,23]){FU(T,x,G,28,'escrivaninha',2);FU(T,x,G+1,28,'notebook',2);FU(T,x,G,29,'cadeira',2);FU(T,x,G,27,'cadeira',0);}
    FU(T,6,G,27,'sofa',1);FU(T,8,G,26,'mesacentro');FU(T,5,G,29,'balcao',0);FU(T,5,G+1,29,'cafeteira',0);for(const [x,z] of [[5,15],[34,15],[34,29]])FU(T,x,G,z,'vaso');
    for(let x=7;x<=33;x+=6)for(let z=17;z<=27;z+=5)FU(T,x,HT-1,z,'lumteto');
    FX(T,19,G,27,[0,-1],'Olá! Esse aqui tá com taxa zero e a primeira revisão grátis. Quer fazer um test drive?');IN3(T,22,G,20);
    for(let x=3;x<=35;x+=4)if(x<16||x>23)for(let z=32;z<=37;z++)P(T,x-1,G-1,z,CBL.vaga);
    for(const [x,k] of [[4,'gol'],[8,'fusca'],[12,'taxi'],[25,'lancer'],[29,'carrob'],[33,'carroa']])FU(T,x,G,33,k,0);
    for(let x=6;x<=33;x++)for(let z=2;z<=12;z++){const e=x===6||x===33||z===2||z===12;P(T,x,G-1,z,CBL.conc);P(T,x,G+5,z,CBL.graf);if(e)for(let y=G;y<=G+4;y++)P(T,x,y,z,(z===12&&x>=15&&x<=24&&y<=G+3)?0:CBL.conc);}
    FU(T,9,G,4,'gol',0);FU(T,26,G,4,'picape',0);for(let x=14;x<=20;x++)FU(T,x,G,3,'balcao',0);FU(T,21,G,3,'lixeira');FU(T,17,G+4,7,'lumgalpao');}
  }""")

# ---------- menu ----------
R('<button id="bCristo" class="alt">Cristo Redentor</button><button id="bMega" class="alt">Megaloja</button><br>',
  '<button id="bCristo" class="alt">Cristo Redentor</button><button id="bMega" class="alt">Megaloja</button><br>\n  <button id="bBairro">Bairro Jardins (novo)</button><br>')
R("$('bCristo').addEventListener('click',()=>goTo(230.5,-84.5,0));","$('bCristo').addEventListener('click',()=>goTo(230.5,-84.5,0));$('bBairro').addEventListener('click',()=>goTo(-164.5,-142.5,Math.PI));")
open(p,'w').write(src);print('ok',len(src))
src=open(p).read()
# a cidade (célula 0,0) passa a ser vista de qualquer distância — o bairro vai além das células vizinhas
R("if(structOn){const gx=Math.floor(ox/VCELL),gz=Math.floor(oz/VCELL);for(let a=-1;a<=1;a++)for(let b2=-1;b2<=1;b2++){const v=getStruct(gx+a,gz+b2),arr=v&&v.ch.get(k);",
  "if(structOn){const gx=Math.floor(ox/VCELL),gz=Math.floor(oz/VCELL),CL=[];for(let a=-1;a<=1;a++)for(let b2=-1;b2<=1;b2++)CL.push([gx+a,gz+b2]);if(Math.abs(gx)>1||Math.abs(gz)>1)CL.push([0,0]);for(const [ca,cb] of CL){const v=getStruct(ca,cb),arr=v&&v.ch.get(k);")
R("function nearStruct(){if(!structOn)return null;const gx=Math.floor(P.x/VCELL),gz=Math.floor(P.z/VCELL);let best=null,bd=1e9;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const v=getStruct(gx+a,gz+b);",
  "function nearStruct(){if(!structOn)return null;const gx=Math.floor(P.x/VCELL),gz=Math.floor(P.z/VCELL);let best=null,bd=1e9;const CL=[];for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)CL.push([gx+a,gz+b]);if(Math.abs(gx)>1||Math.abs(gz)>1)CL.push([0,0]);for(const [ca,cb] of CL){const v=getStruct(ca,cb);")
open(p,'w').write(src);print('ok3',len(src))
