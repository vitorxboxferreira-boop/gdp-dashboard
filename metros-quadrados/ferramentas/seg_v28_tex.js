(function(){ // v2.8: chapa laranja do Atacadão e letreiro GRÊMIO
  const put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=255;}};
  {const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const k=(x%4===0)?.78:(x%4===1?1.08:1);a.push([236*k,104*k,30*k]);}put(160,a);}
  try{const c=document.createElement('canvas');c.width=192;c.height=48;const g=c.getContext('2d');g.fillStyle='#0d86c8';g.fillRect(0,0,192,48);g.fillStyle='#111';g.fillRect(0,0,192,5);g.fillRect(0,43,192,5);
    g.fillStyle='#fff';g.fillRect(0,5,192,2);g.fillRect(0,41,192,2);g.font='bold 34px Arial, Helvetica, sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineWidth=4;g.strokeStyle='#111';
    g.strokeText('GRÊMIO',96,27,184);g.fillText('GRÊMIO',96,27,184);const d=g.getImageData(0,0,192,48).data;
    for(let r=0;r<3;r++)for(let k=0;k<12;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=((r*16+y)*192+k*16+x)*4;a.push([d[i],d[i+1],d[i+2]]);}put(161+r*12+k,a);}}catch(e){}
})();
