const {chromium}=require('playwright');
const OUT='/home/user/gdp-dashboard/metros-quadrados/arte/';
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1024,height:500},deviceScaleFactor:2});
await p.goto('file:///home/user/gdp-dashboard/metros-quadrados/index.html');await p.waitForTimeout(2500);
await p.addStyleTag({content:'#menu,#hint,#info{display:none!important}'});
const [px,py,pz,tx,ty,tz,dt]=process.argv.slice(2).map(Number);
await p.evaluate(([px,py,pz,tx,ty,tz,dt])=>{const g=window.__game,P=g.P;P.fly=true;const set=()=>{P.x=px;P.y=py;P.z=pz;const dx=tx-px,dy=ty-py,dz=tz-pz;P.yaw=Math.atan2(-dx,-dz);P.pitch=Math.atan2(dy,Math.hypot(dx,dz));g.dayT=dt;};set();window.__set=set;setInterval(set,50);},[px,py,pz,tx,ty,tz,dt]);
await p.waitForTimeout(16000);
await p.evaluate(()=>{const d=document.createElement('div');d.innerHTML=`<div style="position:fixed;left:44px;top:50%;transform:translateY(-50%);z-index:50;font-family:'Press Start 2P',monospace;color:#ffd27a;text-shadow:0 3px 0 #b3562b,0 6px 0 #5e2a17,0 12px 26px rgba(0,0,0,.6)">
 <div style="display:inline-block;font-size:30px;color:#14202e;background:linear-gradient(#ffe39a,#ffb44a);border-radius:14px;padding:14px 16px 12px;text-shadow:none;box-shadow:0 5px 0 #b3562b,0 12px 26px rgba(0,0,0,.45);margin-bottom:22px">m²</div>
 <div style="font-size:46px;line-height:1.3">METROS<br>QUADRADOS</div>
 <div style="font-family:VT323,monospace;font-size:30px;color:#fff;text-shadow:0 2px 0 #000,0 0 14px rgba(0,0,0,.8);margin-top:14px;letter-spacing:1px">uma cidade inteira mobiliada para explorar</div></div>
 <div style="position:fixed;inset:0;z-index:40;background:linear-gradient(90deg,rgba(10,14,28,.78) 0%,rgba(10,14,28,.45) 38%,rgba(10,14,28,0) 62%)"></div>`;document.body.appendChild(d);});
await p.waitForTimeout(800);await p.screenshot({path:OUT+'capa_1024x500.png'});await b.close();})();
