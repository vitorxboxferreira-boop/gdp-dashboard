const {chromium}=require('playwright');const fs=require('fs');
const name=process.argv[2],S=JSON.parse(fs.readFileSync(__dirname+'/shots.json'))[name],OUT=__dirname+'/f_'+name+'/';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto('file:///home/user/gdp-dashboard/metros-quadrados/index.html');await p.waitForTimeout(3000);
await p.evaluate(()=>{document.getElementById('bDrag').click();const g=window.__game;g.play();g.hotbar[g.sel]=0;g.drawHotbar();});
await p.addStyleTag({content:'#hint,#info,#hotbar,#bname,#hp,#cross,#boss,#mine,.tbtn,#joy{display:none!important}'});
const set=(pos,tgt,dt,fly)=>p.evaluate(([pos,tgt,dt,fly])=>{const g=window.__game,P=g.P;P.fly=fly;P.x=pos[0];P.y=pos[1]-1.62;P.z=pos[2];P.vx=P.vy=P.vz=0;
  const dx=tgt[0]-pos[0],dy=tgt[1]-pos[1],dz=tgt[2]-pos[2];P.yaw=Math.atan2(-dx,-dz);P.pitch=Math.atan2(dy,Math.hypot(dx,dz));g.dayT=dt;for(let i=g.mobs.length-1;i>=0;i--){const m=g.mobs[i];if(Math.hypot(m.x-pos[0],m.z-pos[2])<3.2&&Math.abs(m.y-pos[1])<4)g.mobs.splice(i,1);}
  return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));},[pos,tgt,dt,fly]);
const L=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
if(S.third){await p.evaluate(()=>{const g=window.__game,P=g.P;P.fly=false;P.x=0.5;P.y=38;P.z=-1;P.yaw=Math.PI*0.9;P.pitch=-.1;g.dayT=.22;g.toggleCam();});
  await p.waitForTimeout(14000);
  for(let i=0;i<S.n;i++){await p.evaluate(i=>{const g=window.__game,P=g.P,y0=Math.PI*0.9;P.yaw=y0+i*.004;P.pitch=-.1;P.x=0.5-Math.sin(y0)*0.075*i;P.z=-1-Math.cos(y0)*0.075*i;P.y=38;P.vx=-Math.sin(y0)*4.3;P.vz=-Math.cos(y0)*4.3;
    return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r))));},i);await p.screenshot({timeout:120000,path:OUT+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}}
else{await set(S.p0,S.t0,S.dt,true);await p.waitForTimeout(16000);await set(S.p0,S.t0,S.dt,true);await p.waitForTimeout(2000);
  for(let i=0;i<S.n;i++){const t=i/(S.n-1),e=t*t*(3-2*t);await set(L(S.p0,S.p1,e),L(S.t0,S.t1,e),S.dt,true);await p.screenshot({timeout:120000,path:OUT+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}}
await b.close();console.log('ok',name);})().catch(e=>{console.log('ERRO',name,e.message);process.exit(1);});
