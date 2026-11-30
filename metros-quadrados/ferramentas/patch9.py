# v2.8: Beira-Rio com as 65 folhas, Atacadão laranja, GRÊMIO escrito na arena. Uso: patch9.py index.html (depois do patch8)
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.7','mobiliada para explorar · v2.8')
R("v:10,st:structOn?1:0","v:11,st:structOn?1:0")
R("isNewVer=s.v!==10;","isNewVer=s.v!==11;")
R("'Metros Quadrados 2.7: dois estádios! O vermelho fica ao sul, na beira do lago, e a arena azul ao norte — siga a avenida ou use os botões do menu.'",
  "'Metros Quadrados 2.8: Beira-Rio com a cobertura de folhas, Arena do Grêmio com o nome na fachada e o Atacadão laranja — use os botões do menu.'")
R("\nconst NB=BL.length;","\n"+open(D+'seg_v28_reg.js').read()+"\nconst NB=BL.length;")
R("/* atlas em alta:",open(D+'seg_v28_tex.js').read()+"/* atlas em alta:")
R("for(let t=88;t<100;t++)EMB[t]=.2;","for(let t=88;t<100;t++)EMB[t]=.2;for(let t=161;t<197;t++)EMB[t]=.2;EMB[160]=.6;")
# Atacadão: chapa laranja, faixa vermelha e letreiro ATACADÃO
R("for(let y=G;y<=G+7;y++)P2(x,y,z,y<=G+1?CBL.conc:y===G+6?29:y===G+7?31:CBL.pbra);","for(let y=G;y<=G+7;y++)P2(x,y,z,y<=G+1?CBL.conc:y===G+7?29:CBL.laranja);")
R("g.fillStyle='#c4161c';g.fillRect(0,0,128,32);g.fillStyle='#ffd400';g.fillRect(0,0,128,3);g.fillRect(0,29,128,3);","g.fillStyle='#e8501c';g.fillRect(0,0,128,32);g.fillStyle='#c4161c';g.fillRect(0,0,128,4);g.fillRect(0,28,128,4);")
R("g.fillStyle='#ffd400';g.font='bold 25px Arial, Helvetica, sans-serif';","g.fillStyle='#ffffff';g.font='bold 22px Arial, Helvetica, sans-serif';")
R("g.fillText('ATACADO',64,17,122);","g.fillText('ATACADÃO',64,18,122);")
# menu
R('<button id="bAtac" class="alt">Ir ao atacado</button><br>','<button id="bAtac" class="alt">Ir ao Atacadão</button><br>')
R('<button id="bEst1" class="alt">Estádio vermelho</button><button id="bEst2" class="alt">Arena azul</button><br>','<button id="bEst1" class="alt">Beira-Rio</button><button id="bEst2" class="alt">Arena do Grêmio</button><br>')
open(p,'w').write(src);print('ok',len(src))
