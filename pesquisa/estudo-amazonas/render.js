const { chromium } = require('playwright');
(async()=>{const [src,out,png]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+(process.env.W||1280),height:+(process.env.HH||720)}});
await p.goto('file://'+src,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const o=[];document.querySelectorAll('.s').forEach((s,i)=>{if(s.style.padding==='0px')return;const sb=s.getBoundingClientRect();s.querySelectorAll('.card,.news,table,.scr,.phone,.sat,h2,p').forEach(e=>{if(e.closest('.ft')||e.closest('.phone')&&!e.classList.contains('phone'))return;const bb=e.getBoundingClientRect();if(bb.bottom>sb.bottom-40)o.push((i+1)+' '+e.tagName+'.'+e.className+' '+Math.round(bb.bottom-sb.top))})});return o.slice(0,30)});
console.log(r.join('\n')||'layout ok');await p.pdf({path:out,width:(process.env.W||1280)+'px',height:(process.env.HH||720)+'px',printBackground:true});
if(png){const els=await p.$$('.s');for(let i=0;i<els.length;i++)await els[i].screenshot({path:png+'/s'+String(i+1).padStart(2,'0')+'.png'});}await b.close();})();
