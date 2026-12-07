const { chromium } = require('playwright');
(async()=>{const [w,h,dir,fps,dur]=process.argv.slice(2).map((v,i)=>i==2?v:+v);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto('file://'+__dirname+'/'+process.env.PAGE,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const n=fps*dur;for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/fps);await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.png`});}
await b.close();})();
