  /* ---------- ESTÁDIOS (v2.7): vermelho na beira do lago (sul) e arena azul (norte) ---------- */
  {const P2=(x,y,z,id)=>V.put(x,y,z,id),L=64,W=42,KM=14,FAC=15;
   const stadium=(cx,cz,o)=>{const a=o.a,b=o.b,n=o.n,R0=(a+b)/2;
     const E=(dx,dz)=>Math.pow(Math.pow(Math.abs(dx)/a,n)+Math.pow(Math.abs(dz)/b,n),1/n);
     const SEC=(dx,dz)=>{const s=Math.floor((Math.atan2(dz/b,dx/a)+Math.PI)/(2*Math.PI)*64);return((s%64)+64)%64;};
     const X=Math.ceil(a*(o.roofE+.3))+1,Z=Math.ceil(b*(o.roofE+.3))+1;
     for(let dx=-X;dx<=X;dx++)for(let dz=-Z;dz<=Z;dz++){const x=cx+dx,z=cz+dz,e=E(dx,dz),sec=SEC(dx,dz),k=Math.floor((e-1)*R0),tun=(Math.abs(dz)<=2)||(Math.abs(dx)<=2);
       if(e<1){let id=((Math.floor((dx+L/2)/4))&1)?CBL.pver:1;
         if(Math.abs(dx)<=L/2&&Math.abs(dz)<=W/2){const ax=Math.abs(dx),az=Math.abs(dz);
           if(ax===L/2||az===W/2||dx===0||Math.abs(Math.hypot(dx,dz)-6)<.5||(ax>=L/2-11&&az===13)||(ax===L/2-11&&az<=13)||(ax>=L/2-4&&az===6)||(ax===L/2-4&&az<=6)||(ax===L/2-7&&dz===0))id=28;}
         P2(x,G-1,z,id);continue;}
       if(k<=KM){const aisle=sec%8===0;P2(x,G-1,z,CBL.conc);if((dx===0||dz===0)&&k>=4&&k%4===0)FU(ID,x,G+3,z,'lumteto');
         for(let y=G;y<=G+k;y++)P2(x,y,z,tun&&y<=G+3?0:y===G+k?(aisle?CBL.conc:o.seat(k,sec)):CBL.conc);
         if(!tun&&!aisle&&k>0&&k<KM&&((x*7+z*13)&15)===0)V.inside.push([x,G+k+1,z]);continue;}
       if(k===FAC){P2(x,G-1,z,CBL.conc);for(let y=G;y<=G+o.facH;y++)P2(x,y,z,tun&&y<=G+3?0:o.fac(y-G,sec));continue;}
       if(e<=o.roofE+.3){P2(x,G-1,z,CBL.calc);if(((dx*3+dz*5)%11+11)%11===0)walk.push([x,z]);if(o.rings&&e<o.ringE)for(const ry of o.rings)P2(x,G+ry,z,CBL.conc);if(!o.leaf&&sec%4===0&&e>o.roofE-.05&&e<=o.roofE&&!tun)for(let y=G;y<o.roofY+G;y++)P2(x,y,z,o.pil);}}
     if(o.leaf){const LE=o.leafE,span=LE-o.roofIn,hg=t=>G+o.leafLow+Math.round((o.roofY-o.leafLow)*(1-t*t*t));
       for(let dx=-X;dx<=X;dx++)for(let dz=-Z;dz<=Z;dz++){const e=E(dx,dz);if(e<o.roofIn||e>LE)continue;
         const f=(Math.atan2(dz/b,dx/a)+Math.PI)/(2*Math.PI)*65,fr=f-Math.floor(f),t=(e-o.roofIn)/span,edge=Math.min(fr,1-fr),groove=edge<.12;
         if(t>.82&&edge<.12+(t-.82)*2)continue;
         const y=hg(t)-(groove&&t>.04?1:0),y2=hg(Math.min(1,t+1/(span*Math.min(a,b)*e))),yl=Math.min(y,y2+1)-1;
         for(let yy=yl;yy<=y;yy++)P2(cx+dx,yy,cz+dz,t<.035?CBL.conc:groove?CBL.pbra:28);
         if(e<o.roofIn+.03&&fr>.45&&fr<.55&&Math.floor(f)%2===0)FU(ID,cx+dx,y-1,cz+dz,'refletor');}}
     if(!o.leaf)for(let dx=-X;dx<=X;dx++)for(let dz=-Z;dz<=Z;dz++){const e=E(dx,dz);if(e<o.roofIn||e>o.roofE)continue;const sec=SEC(dx,dz),r=o.roof(e,sec);
       if(r)P2(cx+dx,G+o.roofY+(r[1]||0),cz+dz,r[0]);if(e<o.roofIn+.025&&sec%4===2&&((dx+dz)&1)===0)FU(ID,cx+dx,G+o.roofY-1,cz+dz,'refletor');}
     FU(ID,cx+L/2+1,G,cz-2,'trave',3);FU(ID,cx-L/2-2,G,cz+1,'trave',1);FU(ID,cx,G,cz,'bola');
     const px=cx+Math.round(a*o.placE),pk=Math.floor((E(px-cx,0)-1)*R0);for(let r=0;r<2;r++)for(let k=0;k<4;k++){P2(px,G+pk+3-r,cz-2+k,CBL['pl'+(r*4+k)]);P2(px,G+pk+1,cz-2+k,CBL.conc);}
     for(const s of [-1,1])for(let x=cx-8;x<=cx+8;x+=8)FU(ID,x,G,cz+s*(W/2+2),'banco',s<0?0:2);};
   // estádio vermelho, na beira do lago
   stadium(0,150,{a:46,b:32,n:2,facH:15,roofIn:1.08,roofE:1.62,roofY:21,leaf:1,leafE:1.74,leafLow:1,placE:1.3,pil:CBL.pbra,
     seat:(k,s)=>k%6===5?28:29,fac:(h,s)=>h%4===0?CBL.conc:29,roof:()=>null});
   for(let z=86;z<98;z++)for(let x=-3;x<=3;x++)P2(x,G-1,z,Math.abs(x)===3?CBL.calc:x===0?CBL.fxns:CBL.asfa);
   for(let z=88;z<=215;z++){const sh=-81+Math.round(Math.sin(z*.11)*2.5+Math.sin(z*.037)*3);
     for(let x=-160;x<=sh+4;x++){if(x<sh-1){P2(x,G-1,z,0);for(let y=G-4;y<=G-2;y++)P2(x,y,z,WATER);P2(x,G-5,z,4);}else if(x<sh+1)P2(x,G-1,z,4);else P2(x,G-1,z,CBL.pedp);}
     if(z%4===0)walk.push([sh+2,z]);if(z%12===2)FU(ID,sh+3,G,z,'poste',3);if(z%12===8)FU(ID,sh+3,G,z,'banco',3);}
   // arena azul, ao norte
   stadium(0,-130,{a:36,b:25,n:5,facH:19,roofIn:1.03,roofE:1.6,roofY:20,placE:1.3,pil:CBL.conc,rings:[4,8],ringE:1.6,
     seat:(k,s)=>s%12===6?CBL.asfa:(k%7===6?28:30),fac:(h,s)=>h>=10?(h===10||h===19?CBL.conc:CBL.vpre):(h%4===0?CBL.conc:(s%2?CBL.vpre:CBL.conc)),
     roof:(e,s)=>[e<1.1?30:28,0]});
   {const a=36,b=25,R0=30.5,E=(dx,dz)=>Math.pow(Math.pow(Math.abs(dx)/a,5)+Math.pow(Math.abs(dz)/b,5),.2);   // letreiro GRÊMIO nas duas fachadas compridas
    if(CBL.sg0)for(const sd of [1,-1])for(let c=0;c<12;c++){const dx=sd>0?c-6:5-c;let dz=0;for(let q=0;q<=45;q++)if(Math.floor((E(dx,q)-1)*R0)===15)dz=q;
      for(let r=0;r<3;r++)P2(dx,G+16-r,-130+sd*dz,CBL['sg'+(r*12+c)]);}}
   for(let z=-90;z<=-86;z++)for(let x=-3;x<=3;x++)P2(x,G-1,z,Math.abs(x)===3?CBL.calc:x===0?CBL.fxns:CBL.asfa);
  }
