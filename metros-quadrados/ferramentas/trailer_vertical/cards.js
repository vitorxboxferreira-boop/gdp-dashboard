const {chromium}=require('playwright');const fs=require('fs');
const C={c1:{n:120,top:'UM NOVO JOGO DE CONSTRUÇÃO',lines:['UMA CIDADE','FEITA','DE BLOCOS.']},c2:{n:60,lines:['CADA CASA,','MOBILIADA.']},c3:{n:60,lines:['RUAS','VIVAS.']},
 c4:{n:60,top:'FUTEBOL',lines:['DO BEIRA-RIO','À ARENA.']},c5:{n:60,lines:['DO DESERTO','AO MAR.']},c6:{n:60,lines:['DIA','E NOITE.']},c7:{n:60,top:'NA SUA VISÃO',lines:['EM 1ª OU','3ª PESSOA.']},logo:{n:180,logo:1}};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
await p.goto('file://'+__dirname+'/cards.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const [k,c] of Object.entries(C)){const d=__dirname+'/k_'+k+'/';fs.mkdirSync(d,{recursive:true});
  for(let f=0;f<c.n;f++){await p.evaluate(([c,f])=>frame(c,f,c.n),[c,f]);await p.screenshot({path:d+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:93});}}
await b.close();console.log('cards ok');})();
