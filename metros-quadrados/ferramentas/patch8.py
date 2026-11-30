# v2.7: estádio vermelho na beira do lago (sul) e arena azul (norte). Uso: patch8.py index.html
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.6','mobiliada para explorar · v2.7')
R("v:9,st:structOn?1:0","v:10,st:structOn?1:0")
R("isNewVer=s.v!==9;","isNewVer=s.v!==10;")
R("'Metros Quadrados 2.6: abriu um ATACADO no fim da avenida principal (siga a rua para o leste) — ou use o botão Ir ao atacado no menu.'",
  "'Metros Quadrados 2.7: dois estádios! O vermelho fica ao sul, na beira do lago, e a arena azul ao norte — siga a avenida ou use os botões do menu.'")
R("\nconst NB=BL.length;","\n"+open(D+'seg_est_reg.js').read()+"\nconst NB=BL.length;")
R("/* atlas em alta:",open(D+'seg_est_tex.js').read()+"/* atlas em alta:")
R("for(let t=88;t<100;t++)EMB[t]=.2;","for(let t=88;t<100;t++)EMB[t]=.2;for(let t=150;t<160;t++)EMB[t]=.25;")
# áreas planas: cidade, atacado e estádios
R("const cd=Math.min(Math.max(Math.abs(x+.5),Math.abs(z+.5))-CITY_R,Math.max(87.5-x,x-156.5,-36.5-z,z-36.5));","const cd=flatD(x,z);")
R("const inCity=(x,z,m)=>Math.abs(x+.5)<=CITY_R+m&&Math.abs(z+.5)<=CITY_R+m||x>=86-m&&x<=156+m&&z>=-36-m&&z<=36+m;",
  "const FLATR=[[86,156,-36,36],[-162,82,86,218],[-82,82,-178,-86]];\n"
  "function flatD(x,z){let d=Math.max(Math.abs(x+.5),Math.abs(z+.5))-CITY_R;for(const r of FLATR)d=Math.min(d,Math.max(r[0]-.5-x,x-r[1]-.5,r[2]-.5-z,z-r[3]-.5));return d;}\n"
  "const inCity=(x,z,m)=>flatD(x,z)<=m;")
R("if(h<=SEA+2||h>60||b===2||(Math.abs(x)<150&&Math.abs(z)<150))continue;","if(h<=SEA+2||h>60||b===2||inCity(x,z,45))continue;")
R("if(ns&&ns.v.kind==='c'&&ns.d<140){","if(ns&&ns.v.kind==='c'&&ns.d<260){")
R("if(ni<14&&ns.v.inside.length)","if(ni<18&&ns.v.inside.length)")
R("else if(na<6&&g===1)addMob(","else if(na<6&&g===1&&!inCity(x,z,3))addMob(")
R("if(mobT<=0){mobT=structOn&&Math.abs(P.x)<110&&Math.abs(P.z)<110?.5:1.6;trySpawn();}","if(mobT<=0){mobT=structOn&&inCity(Math.floor(P.x),Math.floor(P.z),20)?.5:1.6;trySpawn();}")
# menu
R('<button id="bAtac" class="alt">Ir ao atacado</button><br>','<button id="bAtac" class="alt">Ir ao atacado</button><br>\n  <button id="bEst1" class="alt">Estádio vermelho</button><button id="bEst2" class="alt">Arena azul</button><br>')
R("$('bAtac').addEventListener(","const goTo=(x,z,yaw)=>{structOn=true;P.fly=false;spawn();P.x=x;P.z=z;P.y=CITY_H+.01;P.yaw=yaw;P.pitch=0;fallY=P.y;ensureChunk(Math.floor(x)>>4,Math.floor(z)>>4);play();};\n"
  "$('bEst1').addEventListener('click',()=>goTo(.5,103.5,Math.PI));$('bEst2').addEventListener('click',()=>goTo(.5,-91.5,0));\n$('bAtac').addEventListener(")
R("IN2(133,18);IN2(145,-1);}\n  return V;}","IN2(133,18);IN2(145,-1);}\n"+open(D+'seg_est_city.js').read()+"  return V;}")
open(p,'w').write(src);print('ok',len(src))
