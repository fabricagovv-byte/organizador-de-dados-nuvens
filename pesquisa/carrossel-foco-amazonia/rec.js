const { chromium } = require('playwright');
(async()=>{const dir=process.argv[2],fps=24,dur=56;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+dir+'/video.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
if(process.argv[3]==='test'){for(const t of [4,12,19,26,33,40,46,51,55]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${dir}/t${t}.png`});}}
else for(let i=0;i<fps*dur;i++){await p.evaluate(t=>render(t),i/fps);await p.screenshot({path:`${dir}/frames/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90});if(i%240==0)console.log(i,{flush:true});}
await b.close();})();
