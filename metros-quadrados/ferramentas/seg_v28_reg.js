/* ================= v2.8: blocos novos (registrados no fim) ================= */
BL.push({n:'Chapa laranja',t:[160,160,160]});CBL.laranja=BL.length-1;
for(let r=0;r<3;r++)for(let c=0;c<12;c++){BL.push({n:'Letreiro Grêmio '+(r*12+c+1),t:[30,161+r*12+c,30]});CBL['sg'+(r*12+c)]=BL.length-1;}
