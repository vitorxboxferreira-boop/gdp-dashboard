# v2.4: moradores muito mais detalhados (rosto, roupas, acessórios, idosos, crianças com balão). Uso: patch5.py index.html
import sys,re
p=sys.argv[1];src=open(p).read()
def R(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: raise SystemExit('count %d != %d for: %s'%(n,cnt,old[:120]))
    src=src.replace(old,new)
R('mobiliada para explorar · v2.3','mobiliada para explorar · v2.4')
R("v:6,st:structOn?1:0","v:7,st:structOn?1:0")
R("isNewVer=s.v!==6;","isNewVer=s.v!==7;")
R("'Metros Quadrados 2.3: carros novos e detalhados — superesportivo, hipercarro, hatch, sedã, besouro, picape, táxi, viatura e ônibus. Veja na aba Carros do inventário!'",
  "'Metros Quadrados 2.4: moradores com muito mais detalhes — roupas, óculos, barba, mochila, idosos de bengala e crianças com balão. Chegue perto para conversar!'")
R("sp=m.inside?.8:m.look&&m.look.kid?1.6:1.2;","sp=m.inside?.8:m.look&&m.look.kid?1.6:m.look&&m.look.old?.75:1.2;")

LOOK=r"""function villLook(seed){const R=mulberry(seed),pk=a=>a[R()*a.length|0],ch=p=>R()<p,kid=ch(.2),old=!kid&&ch(.14),fem=ch(.5);
  const col=()=>pk([[.85,.2,.2],[.2,.45,.85],[.95,.75,.2],[.25,.65,.35],[.95,.95,.95],[.6,.3,.7],[.95,.5,.2],[.2,.7,.75],[.15,.18,.25],[.9,.45,.6],[.55,.35,.2],[.4,.55,.3],[.1,.1,.12]]);
  const L={kid,old,fem,sc:kid?.62+R()*.08:old?.9+R()*.06:.94+R()*.1,
    skin:pk([[.98,.8,.67],[.94,.72,.57],[.8,.57,.42],[.62,.42,.29],[.44,.29,.19]]),
    hair:old?pk([[.84,.84,.86],[.64,.64,.66],[.93,.93,.9]]):pk([[.12,.08,.06],[.3,.18,.1],[.52,.32,.16],[.86,.7,.4],[.55,.18,.1],[.08,.08,.1]]),
    eye:pk([[.35,.2,.1],[.18,.12,.08],[.2,.45,.75],[.25,.5,.3]]),shirt:col(),c2:col(),jk:pk([[.2,.25,.4],[.35,.25,.18],[.15,.15,.17],[.5,.15,.15],[.3,.4,.3]]),
    pants:pk([[.18,.24,.42],[.2,.2,.23],[.52,.43,.3],[.86,.85,.8],[.3,.36,.25],[.35,.4,.6],[.12,.16,.3]]),
    shoes:pk([[.12,.12,.13],[.95,.95,.95],[.4,.25,.15],[.8,.2,.2],[.2,.35,.7]]),sole:pk([[.95,.95,.95],[.15,.15,.15]]),
    top:old?pk(['long','polo','jacket']):pk(['tee','tee','long','jacket','polo','stripe']),
    bottom:fem?pk(['pants','pants','skirt','shorts','dress']):kid?pk(['shorts','pants']):pk(['pants','pants','pants','shorts']),
    style:fem?pk(old?[2,5]:[1,1,2,5,1,5]):pk(old?[0,4,4]:kid?[0,6,0]:[0,0,4,6,0]),
    hat:ch(old?.35:.17)?pk(['cap','beanie','sunhat']):null,hc:col(),
    glasses:ch(old?.6:.16)?'grau':ch(.1)?'sol':null,beard:!fem&&!kid&&ch(.38)?pk(['full','mustache','goatee']):null,
    bag:kid?(ch(.35)?'mochila':null):fem?(ch(.35)?'bolsa':ch(.15)?'mochila':null):(ch(.2)?'mochila':null),bagc:col(),
    watch:!kid&&ch(.4),earrings:fem&&ch(.6),necklace:!kid&&ch(.22),cane:old&&ch(.6),balloon:kid&&ch(.3)?pk([[.95,.2,.25],[.2,.5,.95],[.98,.85,.2],[.4,.85,.4],[.9,.4,.85]]):null,
    bp:2.5+R()*3};
  if(L.hat==='cap'&&fem&&ch(.5))L.hat=null;L.belt=L.pants.map(v=>v*.55);return L;}
"""
src=re.sub(r"function villLook\(seed\)\{.*?\n(?=const TALK=)",lambda m:LOOK,src,count=1,flags=re.S)

DRAW=r"""    else if(m.type==='v'){const L=m.look,dist=Math.hypot(m.x-ex,m.z-ez),near=dist<16,mid=dist<34,bb=mmul(b,mSc(L.sc)),dk=c=>c.map(v=>v*.82),
      sk=C(L.skin),hr=C(L.hair),sh=C(L.shirt),c2=C(L.c2),pn=C(L.pants),so=C(L.shoes),sl=C(L.sole),jk=C(L.jk),asw=sw*(L.old?.5:.8);
      const tb=L.old?mmul(bb,mmul(mT(0,.8,.03),mmul(mRX(.12),mT(0,-.8,0)))):bb;
      // pernas e calçados
      for(const sd of [-1,1]){const lg=mmul(bb,mmul(mT(sd*.115,.8,0),mRX(sd*asw)));
        if(L.bottom==='shorts'){bx(lg,0,-.15,0,.21,.3,.23,pn);bx(lg,0,-.5,0,.17,.42,.18,sk);}
        else if(L.bottom==='skirt'||L.bottom==='dress')bx(lg,0,-.45,0,.17,.6,.18,sk);
        else{bx(lg,0,-.37,0,.2,.74,.22,pn);if(near)bx(lg,0,-.4,.111,.006,.5,.004,dk(pn));}
        bx(lg,0,-.72,.04,.22,.1,.3,so);bx(lg,0,-.775,.04,.226,.035,.31,sl);if(near){bx(lg,0,-.695,.19,.1,.02,.008,sl);bx(lg,0,-.735,.19,.1,.02,.008,sl);}}
      if(L.bottom==='skirt')bx(bb,0,.85,0,.5,.34,.32,c2);if(L.bottom==='dress')bx(bb,0,.82,0,.52,.42,.34,sh);
      // tronco
      if(L.top==='jacket'){bx(tb,0,1.12,0,.48,.66,.28,jk);bx(tb,0,1.12,.141,.14,.62,.01,sh);if(mid)for(const sd of [-1,1])bx(tb,sd*.09,1.36,.143,.05,.14,.01,dk(jk));if(near)bx(tb,.15,1.02,.142,.1,.08,.01,dk(jk));}
      else bx(tb,0,1.12,0,.46,.66,.26,sh);
      if(L.top==='stripe'&&mid)for(const y of [.94,1.06,1.18,1.3])bx(tb,0,y,0,.466,.045,.266,c2);
      if(L.top==='polo'){bx(tb,0,1.44,.05,.3,.05,.18,dk(sh));if(near)for(const y of [1.37,1.31])bx(tb,0,y,.131,.022,.022,.006,[.92,.92,.92]);}
      if(L.top==='tee'&&near)bx(tb,0,1.2,.131,.17,.13,.006,c2);
      if(L.top==='long'&&near)bx(tb,0,1.42,.132,.2,.03,.006,dk(sh));
      if(L.bottom!=='dress'&&L.top!=='jacket'){bx(bb,0,.82,0,.47,.05,.27,C(L.belt));if(near)bx(bb,0,.82,.137,.06,.04,.01,[.85,.7,.25]);}
      if(L.necklace&&near){bx(tb,0,1.42,.132,.13,.015,.006,[.9,.75,.3]);bx(tb,0,1.395,.133,.03,.03,.006,[.9,.75,.3]);}
      bx(tb,0,1.47,0,.16,.08,.16,sk);
      if(L.bag==='mochila'){const bc=C(L.bagc);bx(tb,0,1.14,-.2,.36,.44,.14,bc);if(near){bx(tb,0,1.03,-.275,.26,.16,.02,dk(bc));for(const sd of [-1,1])bx(tb,sd*.13,1.22,.133,.05,.42,.008,dk(bc));}}
      // braços e mãos
      const wv=m.greetT>0,longS=L.top==='long'||L.top==='jacket';
      for(const sd of [-1,1]){let ang=-sd*asw*.9;if(wv&&sd>0)ang=-2.7+Math.sin(m.t*10)*.35;else if(L.cane&&sd>0)ang=-.25;else if(L.balloon&&sd<0)ang=-.45;
        const ar=mmul(tb,mmul(mT(sd*.31,1.4,0),mmul(mRZ(sd*.06),mRX(ang)))),sc2=L.top==='jacket'?jk:sh;
        if(longS){bx(ar,0,-.24,0,.15,.5,.16,sc2);if(near)bx(ar,0,-.47,0,.155,.04,.165,dk(sc2));}
        else{bx(ar,0,-.09,0,.155,.18,.165,L.bottom==='dress'?sh:sc2);bx(ar,0,-.36,0,.13,.38,.14,sk);}
        bx(ar,0,-.54,0,.12,.11,.13,sk);if(near)bx(ar,-sd*.0,-.52,.075,.045,.05,.04,sk);
        if(L.watch&&sd<0&&near){bx(ar,0,-.46,0,.14,.035,.15,[.15,.15,.17]);bx(ar,0,-.46,.077,.05,.04,.008,[.85,.85,.9]);}
        if(L.bag==='bolsa'&&sd>0&&!wv){const bc=C(L.bagc);bx(ar,0,-.7,0,.03,.22,.02,dk(bc));bx(ar,0,-.86,0,.09,.16,.25,bc);if(near)bx(ar,0,-.8,.13,.04,.03,.01,[.85,.7,.25]);}
        if(L.cane&&sd>0){bx(ar,0,-.98,.05,.035,.86,.035,[.36,.22,.12]);bx(ar,0,-.55,.1,.035,.035,.13,[.36,.22,.12]);}
        if(L.balloon&&sd<0){const bw=Math.sin(m.t*1.3)*.06;bx(ar,bw/2,.32,.06,.01,1.74,.01,[.92,.92,.92]);bx(ar,bw,1.5,.06,.5,.58,.5,C(L.balloon));bx(ar,bw,1.19,.06,.1,.06,.1,C(L.balloon));if(near)bx(ar,bw+.1,1.65,.312,.09,.12,.01,[1,1,1]);}}
      // cabeça
      const hd=mmul(tb,mmul(mT(0,1.5,0),mRY(m.look2||0)));bx(hd,0,.21,0,.42,.42,.42,sk);
      if(mid)for(const sd of [-1,1])bx(hd,sd*.226,.21,0,.035,.1,.08,dk(sk));
      const blink=(m.t%L.bp)<.13;
      for(const sd of [-1,1]){if(blink){bx(hd,sd*.1,.24,.212,.1,.025,.01,dk(sk));}
        else{bx(hd,sd*.1,.24,.212,.1,.07,.01,[.97,.97,.97]);bx(hd,sd*.095,.235,.217,.055,.065,.01,L.eye);if(mid){bx(hd,sd*.095,.232,.221,.026,.034,.01,[.04,.04,.05]);if(near)bx(hd,sd*.095+.012,.247,.225,.012,.012,.006,[1,1,1]);}}
        if(L.fem&&near)bx(hd,sd*.1,.281,.213,.11,.014,.01,[.1,.08,.08]);
        bx(hd,sd*.1,.31,.213,.11,.025,.01,hr);
        if(L.fem&&near)bx(hd,sd*.135,.15,.211,.06,.035,.006,C(L.skin.map((v,i)=>v*.85+[.15,.02,.04][i])));
        if(L.earrings&&near)bx(hd,sd*.227,.12,.02,.022,.045,.022,[.95,.8,.3]);}
      bx(hd,0,.18,.225,.06,.08,.04,dk(sk));
      const fz=L.beard==='full'?.226:.212,talk=wv&&Math.sin(m.t*18)>0,lip=L.fem?[.72,.28,.32]:[.5,.2,.18];
      if(L.beard==='full'){bx(hd,0,.07,.18,.44,.14,.08,hr);for(const sd of [-1,1])bx(hd,sd*.205,.13,.05,.04,.2,.3,hr);}
      if(L.beard==='goatee')bx(hd,0,.04,.205,.12,.08,.03,hr);
      if(talk){bx(hd,0,.095,fz,.12,.05,.01,[.25,.06,.06]);bx(hd,0,.113,fz+.002,.1,.014,.01,[.97,.97,.95]);}else bx(hd,0,.1,fz,.13,.025,.01,lip);
      if(L.beard)bx(hd,0,.135,fz+.004,.17,.03,.012,hr);
      // cabelo e chapéus
      const st=L.style,hatOn=!!L.hat;
      if(st!==4){if(!hatOn){bx(hd,0,.44,0,.46,.08,.46,hr);if(st===5)bx(hd,0,.38,.215,.44,.08,.03,hr);else bx(hd,-.08,.39,.215,.3,.06,.03,hr);}
        bx(hd,0,.3,-.2,.46,.26,.08,hr);for(const sd of [-1,1])bx(hd,sd*.217,.33,-.04,.04,.16,.38,hr);
        if(st===1){bx(hd,0,.04,-.23,.46,.56,.08,hr);for(const sd of [-1,1])bx(hd,sd*.227,.14,-.07,.05,.42,.3,hr);}
        if(st===5){for(const sd of [-1,1])bx(hd,sd*.227,.2,-.02,.05,.3,.38,hr);bx(hd,0,.18,-.22,.46,.34,.06,hr);}
        if(st===2&&!hatOn){bx(hd,0,.52,-.17,.18,.16,.16,hr);if(near)bx(hd,0,.46,-.17,.12,.03,.12,c2);}
        if(st===6&&!hatOn)for(const [x,z,h] of [[-.13,.05,.1],[0,.02,.14],[.13,.05,.1],[-.06,-.12,.12],[.07,-.12,.11]])bx(hd,x,.48+h/2,z,.09,h,.09,hr);}
      else{for(const sd of [-1,1])bx(hd,sd*.215,.3,-.08,.03,.14,.26,hr);bx(hd,0,.28,-.215,.44,.14,.03,hr);}
      const hc=C(L.hc);
      if(L.hat==='cap'){bx(hd,0,.45,0,.47,.09,.47,hc);bx(hd,0,.41,.29,.36,.03,.2,hc);if(near)bx(hd,0,.45,.237,.09,.05,.006,[.96,.96,.96]);}
      if(L.hat==='beanie'){bx(hd,0,.45,0,.47,.12,.47,hc);bx(hd,0,.39,0,.48,.05,.48,dk(hc));bx(hd,0,.54,0,.08,.06,.08,[.96,.96,.96]);}
      if(L.hat==='sunhat'){bx(hd,0,.42,0,.72,.025,.72,hc);bx(hd,0,.48,0,.46,.11,.46,hc);bx(hd,0,.445,0,.47,.035,.47,c2);}
      // óculos
      if(L.glasses&&mid){const fr=[.08,.08,.09];
        if(L.glasses==='sol')for(const sd of [-1,1])bx(hd,sd*.1,.24,.217,.13,.09,.01,[.06,.06,.08]);
        else for(const sd of [-1,1]){bx(hd,sd*.1,.285,.216,.13,.015,.008,fr);bx(hd,sd*.1,.195,.216,.13,.015,.008,fr);bx(hd,sd*.165,.24,.216,.015,.09,.008,fr);bx(hd,sd*.035,.24,.216,.015,.09,.008,fr);}
        bx(hd,0,.255,.217,.06,.015,.008,fr);for(const sd of [-1,1])bx(hd,sd*.218,.255,.1,.01,.015,.22,fr);}}
"""
src=re.sub(r"    else if\(m\.type==='v'\)\{const L=m\.look,bb=.*?\n(?=    else\{const pig=)",lambda m:DRAW,src,count=1,flags=re.S)
assert 'near=dist<16' in src and 'bagc:col()' in src
open(p,'w').write(src);print('ok',len(src))
