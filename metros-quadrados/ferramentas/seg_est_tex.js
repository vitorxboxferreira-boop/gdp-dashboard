(function(){ // texturas dos estádios (v2.7)
  const gen=fn=>{const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++)a.push(fn(x,y));return a;};
  const put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=c.length>3?c[3]:255;}};
  put(150,gen((x,y)=>(x%3===0||y%3===0)?[244,244,240,255]:[0,0,0,0]));
  put(151,gen((x,y)=>{for(const [cx,cy] of [[8,8],[2,3],[14,3],[2,13],[14,13],[8,0],[8,16]])if(Math.hypot(x+.5-cx,y+.5-cy)<2.3)return[24,24,26,255];return[246,246,244,255];}));
  try{const c=document.createElement('canvas');c.width=64;c.height=32;const g=c.getContext('2d');g.fillStyle='#0c0d10';g.fillRect(0,0,64,32);g.fillStyle='#2a2d34';g.fillRect(0,0,64,1);g.fillRect(0,31,64,1);
    g.textAlign='center';g.textBaseline='middle';g.fillStyle='#ffb020';g.font='bold 8px Arial, sans-serif';g.fillText('45:00',32,6);
    g.fillStyle='#ffffff';g.font='bold 15px Arial, sans-serif';g.fillText('0 x 0',32,20);g.fillStyle='#e0262b';g.fillRect(3,12,6,14);g.fillStyle='#1d5fd6';g.fillRect(55,12,6,14);
    const d=g.getImageData(0,0,64,32).data;for(let r=0;r<2;r++)for(let k=0;k<4;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=((r*16+y)*64+k*16+x)*4;a.push([d[i],d[i+1],d[i+2],255]);}put(152+r*4+k,a);}}catch(e){}
})();
