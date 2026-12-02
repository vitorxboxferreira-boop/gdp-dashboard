# v3.4: distância de visão até 24 chunks e nível de gráfico Ultra (mais resolução e sombras 4096). Uso: patch15.py index.html
import sys,re
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v3.3','mobiliada para explorar · v3.4')
R("v:16,c3:","v:17,c3:")
R("isNewVer=s.v!==16;","isNewVer=s.v!==17;if(s.v<17){GFX=3;if(RD<12)RD=12;}")
old=re.findall(r"'Metros Quadrados 3\.3[^']*'",src)[0]
R(old,"'Metros Quadrados 3.4: distância de visão até 24 chunks e gráficos Ultra. Se o celular esquentar ou travar, baixe em Gráficos ou na distância de visão.'")
R('<input type="range" id="rDist" min="3" max="10" step="1">','<input type="range" id="rDist" min="3" max="24" step="1">')
R('if(s.rd)RD=clamp(s.rd|0,3,10);','if(s.rd)RD=clamp(s.rd|0,3,24);')
R('let RD=6','let RD=12')
R("const GFXN=['Baixo','Médio','Alto'];","const GFXN=['Baixo','Médio','Alto','Ultra'];")
R("setGfx((GFX+1)%3)","setGfx((GFX+1)%4)")
R("GFX=clamp(s.g|0,0,2)","GFX=clamp(s.g|0,0,3)")
R("let GFX=2;","let GFX=3;")
R("[1,1.5,2][GFX]","[1,1.5,2,2.6][GFX]")
R("shInit(GFX>=2?2048:1024)","shInit(GFX>=3?4096:GFX>=2?2048:1024)")
# sombras cobrem mais área no Ultra
R("const SH={size:0,fbo:null,tex:null,col:null,R:58,","const SH={size:0,fbo:null,tex:null,col:null,R:58,")
R("function shadowPass(ex,ey,ez,L){","function shadowPass(ex,ey,ez,L){SH.R=GFX>=3?84:58;")
# carregar e montar mais chunks por quadro para acompanhar a distância maior
R("if(performance.now()-t0>7)break;","if(performance.now()-t0>(RD>12?10:7))break;")
R("if(performance.now()-t0>12)break;","if(performance.now()-t0>(RD>12?16:12))break;")
open(p,'w').write(src);print('ok',len(src))
