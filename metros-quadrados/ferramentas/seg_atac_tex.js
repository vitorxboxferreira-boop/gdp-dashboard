(function(){ // texturas do atacado (v2.6)
  const R=mulberry(5050),q=k=>Math.round(k*14)/14,sh=(c,k)=>[c[0]*k,c[1]*k,c[2]*k,255];
  const gen=fn=>{const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++)a.push(fn(x,y));return a;};
  const put=(t,a)=>{const tx=(t%16)*16,ty=(t>>4)*16;for(let y=0;y<16;y++)for(let x=0;x<16;x++){const c=a[y*16+x],i=((ty+y)*256+tx+x)*4;AT[i]=c[0];AT[i+1]=c[1];AT[i+2]=c[2];AT[i+3]=c.length>3?c[3]:255;}};
  const card=(x,y)=>(x===0||y===0||x===15||y===15)?sh([150,112,70],1):(x===7||x===8)?sh([214,186,140],1):sh([192,150,100],q(1+(R()-.5)*.08));
  put(125,gen(card));
  put(126,gen((x,y)=>(x>=2&&x<=6&&y>=9&&y<=13)?((y===11&&x<6)||(y===10&&x<5)?[30,30,30,255]:[246,246,240,255]):card(x,y)));
  put(128,gen((x,y)=>sh([236,118,28],q(1+(y%4===0?-.12:0)+(R()-.5)*.05))));
  put(129,gen((x,y)=>(x%4===1&&y%3===1)?[20,30,60,255]:sh([40,82,176],q(1+(R()-.5)*.06))));
  {const C=[[40,150,60],[30,90,200],[200,40,40],[240,200,40],[240,240,240]];put(146,gen((x,y)=>{const c=C[((x>>2)+(y>>3)*2)%5];if(y%8===0)return[230,230,230,255];if((x&3)===3)return sh(c,.55);return sh(c,(y%8)<2?1.25:((x&3)===1?1.15:.9));}));}
  {const asf=[];for(let i=0;i<256;i++){const j=((54>>4)*16+(i>>4))*256*4+((54%16)*16+(i&15))*4;asf.push([AT[j],AT[j+1],AT[j+2],255]);}
   put(147,gen((x,y)=>(y===7||y===8)?[236,236,230,255]:asf[y*16+x]));}
  put(148,gen((x,y)=>(x%4===0||y%4===0)?[206,210,216,255]:[0,0,0,0]));
  try{const c=document.createElement('canvas');c.width=128;c.height=32;const g=c.getContext('2d');g.fillStyle='#c4161c';g.fillRect(0,0,128,32);g.fillStyle='#ffd400';g.fillRect(0,0,128,3);g.fillRect(0,29,128,3);
    g.fillStyle='#ffd400';g.font='bold 25px Arial, Helvetica, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('ATACADO',64,17,122);const d=g.getImageData(0,0,128,32).data;
    for(let r=0;r<2;r++)for(let k=0;k<8;k++){const a=[];for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=((r*16+y)*128+k*16+x)*4;a.push([d[i],d[i+1],d[i+2],255]);}put(130+r*8+k,a);}}catch(e){}
})();
