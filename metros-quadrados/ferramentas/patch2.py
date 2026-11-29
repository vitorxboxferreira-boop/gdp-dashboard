# v2.1: texturas 32x32 com relevo, mais nitidez, moradores novos. Uso: patch2.py index.html (altera no lugar)
import sys,re
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)

# ---------- versão ----------
R('uma cidade inteira mobiliada para explorar · v2.0','uma cidade inteira mobiliada para explorar · v2.1')
R("v:3,st:structOn?1:0","v:4,st:structOn?1:0")
R("isNewVer=s.v!==3;","isNewVer=s.v!==4;if(s.v!==4&&isTouch&&GFX<1)GFX=1;")
R("setTimeout(()=>hint('Bem-vindo a Metros Quadrados! Entre nas casas, prédios, mercado, padaria e lanchonete — tudo mobiliado. Os móveis estão no inventário.',9000),600);",
  "setTimeout(()=>hint('Metros Quadrados 2.1: texturas em alta definição com relevo e moradores novos — chegue perto deles para conversar!',9000),600);")

# ---------- texturas em 32x32 com relevo ----------
R("const tex=gl.createTexture();","""/* atlas em alta: cada tile 16x16 vira 32x32 com relevo (luz rasante) e grão fino */
const AT2=new Uint8ClampedArray(512*512*4);
(function(){const R=mulberry(2468),EMB=new Float32Array(256).fill(.85);
  for(const t of [3,9,10,12,14,15,16,17,18,31,39,49,50,53,56,57,80,81,85])EMB[t]=1.25;     // pedra, tijolo, pisos, telhas: relevo forte
  for(const t of [0,1,2,4,6,7,13,40,41,42,43,71,102,54,55,84,86,100])EMB[t]=1.0;
  for(const t of [5,11,19,20,26,30,44,45,46,47,58,63,64,66,67,72,74,76,82,103,104,105,106,107])EMB[t]=.35;   // lisos, telas, vidro, luz
  for(let t=88;t<100;t++)EMB[t]=.2;
  for(const t of [51,52,77,78,79])EMB[t]=.6;
  const L=new Float32Array(256);
  for(let t=0;t<256;t++){const tx=(t%16)*16,ty=(t>>4)*16,ox=(t%16)*32,oy=(t>>4)*32;let any=false;
    for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=((ty+y)*256+tx+x)*4;L[y*16+x]=(AT[i]*.3+AT[i+1]*.59+AT[i+2]*.11)/255;if(AT[i+3])any=true;}
    if(!any)continue;const k=EMB[t];
    const hb=(x,y)=>{const fx=x/2-.25,fy=y/2-.25,x0=Math.floor(fx),y0=Math.floor(fy),ax=fx-x0,ay=fy-y0,g=(a,b)=>L[(b<0?0:b>15?15:b)*16+(a<0?0:a>15?15:a)];
      return (g(x0,y0)*(1-ax)+g(x0+1,y0)*ax)*(1-ay)+(g(x0,y0+1)*(1-ax)+g(x0+1,y0+1)*ax)*ay;};
    for(let y=0;y<32;y++)for(let x=0;x<32;x++){const si=((ty+(y>>1))*256+tx+(x>>1))*4,di=((oy+y)*512+ox+x)*4;
      const d=hb(Math.max(x-1,0),Math.max(y-1,0))-hb(Math.min(x+1,31),Math.min(y+1,31)),s=1+d*k*1.9+(R()-.5)*.07*k;
      AT2[di]=AT[si]*s;AT2[di+1]=AT[si+1]*s;AT2[di+2]=AT[si+2]*s;AT2[di+3]=AT[si+3];}}})();
const tex=gl.createTexture();""")
R("gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,256,256,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(AT.buffer));","gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,512,512,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(AT2.buffer));")
R("{let src=new Uint8Array(AT.buffer),w=256,lv=1;","{let src=new Uint8Array(AT2.buffer),w=512,lv=1;")
R("gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);\nconst partBuf",
  "gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);\n"
  "\nconst partBuf")

# ---------- nitidez: resolução segue a opção de gráficos ----------
R("function resize(){const dpr=Math.min(window.devicePixelRatio||1,isTouch?1.25:1.5)*rs,","function resize(){const dpr=Math.min(window.devicePixelRatio||1,[1,1.5,2][GFX]*(isTouch?.9:1))*rs,")
R("let GFX=isTouch?0:2;","let GFX=isTouch?1:2;")

# ---------- moradores: aparência ----------
R("dead:false,dt:0};mobs.push(m);return m;}","dead:false,dt:0};if(type==='v'){m.look=villLook(Math.random()*1e9|0);m.h=1.8*m.look.sc;}mobs.push(m);return m;}\n"+r"""function villLook(seed){const R=mulberry(seed),pk=a=>a[R()*a.length|0],kid=R()<.2,fem=R()<.5;
  const look={kid,fem,sc:kid?.66:.93+R()*.12,skin:pk([[.98,.8,.67],[.92,.7,.55],[.78,.55,.4],[.6,.4,.27],[.42,.27,.18]]),hair:pk([[.12,.08,.06],[.3,.18,.1],[.52,.32,.16],[.86,.7,.4],[.62,.62,.64],[.55,.18,.1]]),
    shirt:pk([[.85,.2,.2],[.2,.45,.85],[.95,.75,.2],[.25,.65,.35],[.95,.95,.95],[.6,.3,.7],[.95,.5,.2],[.2,.7,.75],[.15,.18,.25],[.9,.45,.6]]),
    pants:pk([[.18,.24,.42],[.2,.2,.23],[.52,.43,.3],[.86,.85,.8],[.3,.36,.25],[.35,.4,.6]]),shoes:pk([[.12,.12,.13],[.95,.95,.95],[.4,.25,.15],[.8,.2,.2]]),
    eye:pk([[.25,.15,.08],[.12,.1,.08],[.2,.45,.75],[.25,.5,.3]]),cap:pk([[.85,.2,.2],[.15,.3,.7],[.1,.1,.1],[.95,.8,.2]])};
  look.style=fem?pk([1,1,2,1,2,0]):pk(kid?[0,3]:[0,0,3,4]);if(fem&&R()<.45)look.dress=pk([[.85,.25,.45],[.3,.5,.85],[.95,.85,.3],[.4,.75,.5],[.6,.3,.7]]);
  look.belt=look.pants.map(v=>v*.55);return look;}
const TALK=['Bom dia, vizinho!','Já foi na padaria? O pão tá saindo quentinho.','O mercado tá com promoção hoje!','Que dia bonito, hein?','Cuidado com os dragões à noite!','Moro naquele prédio ali, 3º andar.',
  'Adoro sentar na praça no fim da tarde.','Tá procurando apartamento? Tem vaga no prédio!','Oi! Tudo certo?','A lanchonete faz o melhor x-salada da cidade.','Minha casa é a azul, aparece lá!','Esse trânsito tá cada vez pior...'],
  TALKK=['Quer brincar de pega-pega?','Oi, moço! Tô indo pra praça!','Minha mãe tá no mercado.','Você sabe voar? Que legal!'];
const okPath=(x0,z0,x1,z1)=>{for(const f of [.2,.4,.6,.8]){const b=getBlock(Math.floor(x0+(x1-x0)*f),CITY_H-1,Math.floor(z0+(z1-z0)*f));if(b===CBL.asfa||b===CBL.fxns||b===CBL.fxlo)return false;}return true;};
let talkT=0;function talk(m){const now=performance.now();if(now-talkT<3500)return;talkT=now;const a=m.look&&m.look.kid?TALKK:TALK;hint((m.look&&m.look.kid?'Criança':'Morador')+': '+a[Math.random()*a.length|0],3200);sfx(520,700,.08,'sine',.05);sfx(700,560,.1,'sine',.04);}
""")
old=re.search(r"    else if\(m\.type==='v'\)\{const rb=.*?\n(?=    else\{const pig=)",src,re.S).group(0)
src=src.replace(old,r"""    else if(m.type==='v'){const L=m.look,bb=mmul(b,mSc(L.sc)),dk=c=>c.map(v=>v*.88),sk=C(L.skin),hr=C(L.hair),sh=C(L.shirt),pn=C(L.pants),so=C(L.shoes),asw=sw*.8;
      for(const sd of [-1,1]){const lg=mmul(bb,mmul(mT(sd*.115,.8,0),mRX(sd*asw)));bx(lg,0,-.37,0,.2,.74,.22,pn);bx(lg,0,-.75,.04,.22,.1,.3,so);}
      if(L.dress)bx(bb,0,.86,0,.5,.44,.32,C(L.dress));
      bx(bb,0,1.12,0,.46,.66,.26,L.dress?C(L.dress):sh);if(!L.dress)bx(bb,0,.82,0,.47,.06,.27,C(L.belt));bx(bb,0,1.42,.0,.3,.05,.27,dk(sh));bx(bb,0,1.47,0,.16,.08,.16,sk);
      const wv=m.greetT>0;for(const sd of [-1,1]){const ar=mmul(bb,mmul(mT(sd*.31,1.4,0),mmul(mRZ(sd*.06),mRX(wv&&sd>0?-2.7+Math.sin(m.t*10)*.35:-sd*asw*.9))));bx(ar,0,-.17,0,.15,.36,.16,L.dress?C(L.dress):sh);bx(ar,0,-.47,0,.13,.26,.14,sk);}
      const hd=mmul(bb,mmul(mT(0,1.5,0),mRY(m.look2||0)));bx(hd,0,.21,0,.42,.42,.42,sk);
      for(const sd of [-1,1]){bx(hd,sd*.1,.24,.212,.1,.07,.01,[.97,.97,.97]);bx(hd,sd*.1,.235,.218,.05,.06,.01,L.eye);bx(hd,sd*.1,.31,.213,.11,.025,.01,hr);}
      bx(hd,0,.18,.225,.06,.08,.04,dk(sk));bx(hd,0,.1,.212,.13,.025,.01,[.5,.2,.18]);
      const st=L.style;
      if(st===3){bx(hd,0,.44,0,.46,.08,.46,C(L.cap));bx(hd,0,.41,.29,.36,.03,.2,C(L.cap));bx(hd,0,.25,-.2,.44,.2,.06,hr);}
      else if(st===4){for(const sd of [-1,1])bx(hd,sd*.215,.3,-.08,.03,.14,.26,hr);bx(hd,0,.28,-.215,.44,.14,.03,hr);}
      else{bx(hd,0,.44,0,.46,.08,.46,hr);bx(hd,0,.3,-.2,.46,.26,.08,hr);for(const sd of [-1,1])bx(hd,sd*.217,.33,-.04,.04,.16,.38,hr);bx(hd,-.08,.39,.215,.3,.06,.03,hr);
        if(st===1){bx(hd,0,.04,-.23,.46,.56,.08,hr);for(const sd of [-1,1])bx(hd,sd*.227,.14,-.07,.05,.42,.3,hr);}
        if(st===2)bx(hd,0,.52,-.17,.18,.16,.16,hr);}}
""")

# ---------- moradores: comportamento na cidade ----------
R("const m=addMob('v',x+.5,CITY_H,z+.5);m.home=[x,z];}}}","const m=addMob('v',x+.5,CITY_H,z+.5);m.home=[x,z];m.city=ns.v.walk;}}}")
R("let nv=0;for(const m of mobs)if(m.type==='v')nv++;if(nv<10){const w=ns.v.walk","let nv=0;for(const m of mobs)if(m.type==='v')nv++;if(nv<16){const w=ns.v.walk")
R("    else{m.wt-=dt;if(m.wt<=0){m.wt=2+Math.random()*4;",r"""    else if(m.type==='v'&&m.city){m.greetT=Math.max(0,(m.greetT||0)-dt);
      if(m.flee>0){m.flee-=dt;tx=-dx/d;tz=-dz/d;sp=3.4;}
      else if(d<2.8&&Math.abs(P.y-m.y)<2&&state==='play'){m.yaw+=wrapA(Math.atan2(dx,dz)-m.yaw)*Math.min(1,6*dt);if(!m.said){m.said=1;m.greetT=1.8;talk(m);}}
      else{if(d>6)m.said=0;m.wt-=dt;m.look2=Math.sin(m.t*.7)*.35;
        if(m.idle>0)m.idle-=dt;
        else{if(!m.tg||Math.hypot(m.tg[0]+.5-m.x,m.tg[1]+.5-m.z)<.7||m.wt<=0){const W=m.city,cand=[];
            for(const p of W){const q=Math.hypot(p[0]+.5-m.x,p[1]+.5-m.z);if(q>3&&q<20&&(Math.abs(p[0]+.5-m.x)<1.2||Math.abs(p[1]+.5-m.z)<1.2)&&okPath(m.x,m.z,p[0]+.5,p[1]+.5))cand.push(p);}
            if(cand.length)m.tg=cand[Math.random()*cand.length|0];else{let bd=1e9;for(const p of W){const q=Math.hypot(p[0]+.5-m.x,p[1]+.5-m.z);if(q>1.5&&q<bd){bd=q;m.tg=p;}}}
            m.wt=16;if(Math.random()<.25)m.idle=1.5+Math.random()*3;}
          if(m.tg){const ax=m.tg[0]+.5-m.x,az=m.tg[1]+.5-m.z,al=Math.hypot(ax,az)||1;tx=ax/al;tz=az/al;sp=m.look&&m.look.kid?1.6:1.2;}}}}
    else{m.wt-=dt;if(m.wt<=0){m.wt=2+Math.random()*4;""")
open(p,'w').write(src);print('ok',len(src))
src=open(p).read()
R("if(mobT<=0){mobT=1.6;trySpawn();}","if(mobT<=0){mobT=structOn&&Math.abs(P.x)<110&&Math.abs(P.z)<110?.5:1.6;trySpawn();}")
open(p,'w').write(src);print('ok2')
