# v2.3: carros detalhados (superesportivo, hipercarro, hatch, sedã, besouro, picape, táxi, viatura, ônibus) e ponto de ônibus. Uso: patch4.py index.html
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.2','mobiliada para explorar · v2.3')
R("v:5,st:structOn?1:0","v:6,st:structOn?1:0")
R("isNewVer=s.v!==5;if(s.v!==5){GFX=2;if(RD<6)RD=6;}","isNewVer=s.v!==6;if(s.v<5){GFX=2;if(RD<6)RD=6;}")
R("'Metros Quadrados 2.2: água que escorre, areia que cai, mais moradores (nas ruas, casas e lojas) e gráficos no máximo. Se pesar, baixe em Gráficos.'",
  "'Metros Quadrados 2.3: carros novos e detalhados — superesportivo, hipercarro, hatch, sedã, besouro, picape, táxi, viatura e ônibus. Veja na aba Carros do inventário!'")
R("\nconst NB=BL.length;","\n"+open(D+'seg_cars.js').read()+"\nconst NB=BL.length;")
R("{n:'Cidade',ids:[]},{n:'Armas'","{n:'Cidade',ids:[]},{n:'Carros',ids:[]},{n:'Armas'")
R("for(const d of FD)INV_TABS[d.cat?d.cat+1:1].ids.push(d.id);","for(const d of FD)if(!d.hide)INV_TABS[d.cat?d.cat+1:1].ids.push(d.id);")
R("/* atlas em alta:",open(D+'seg_cartex.js').read()+"/* atlas em alta:")
R("for(let t=88;t<100;t++)EMB[t]=.2;","for(let t=88;t<100;t++)EMB[t]=.2;\n  for(const t of [103,104,105,106,109,110,111,112,114,115,117,118,122,123,124])EMB[t]=.25;")
open(p,'w').write(src);print('ok',len(src))
