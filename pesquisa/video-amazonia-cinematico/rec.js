const { chromium } = require('playwright');
(async()=>{const dir=process.argv[2],fps=24,dur=50.6;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+dir+'/ov.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const test=process.argv[3]==='test';const ts=test?[3,9,13,17,24,30,36,43,48]:null;
const n=test?ts.length:Math.round(fps*dur);
for(let i=0;i<n;i++){const t=test?ts[i]:i/fps;await p.evaluate(t=>render(t),t);await p.screenshot({path:test?`${dir}/ovt/t${t}.png`:`${dir}/ov/o${String(i).padStart(5,'0')}.png`,omitBackground:true});}
await b.close();})();
