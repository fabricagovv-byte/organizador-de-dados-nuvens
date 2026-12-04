<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>overlay</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Cormorant+Garamond:ital,wght@1,500;1,600&family=Poppins:wght@500;700&family=IBM+Plex+Mono:wght@500&display=swap">
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Poppins,sans-serif}
.bar{position:absolute;left:0;right:0;height:150px;background:#000}
.x{position:absolute;left:80px;right:80px;opacity:0}
.H{font-family:Anton,Impact,sans-serif;text-transform:uppercase;line-height:1.02;text-shadow:0 8px 50px rgba(0,0,0,.7)}
.I{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;line-height:1.05;text-shadow:0 6px 40px rgba(0,0,0,.8)}
.m{font-family:'IBM Plex Mono',monospace;letter-spacing:.18em;text-transform:uppercase;text-shadow:0 2px 14px rgba(0,0,0,.8)}
.cn{position:absolute;width:100px;height:100px;border:0 solid rgba(255,255,255,.85)}
#shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,0) 22%,rgba(0,0,0,0) 55%,rgba(0,0,0,.6));opacity:0}
.num{font-family:Anton;line-height:.92;text-shadow:0 8px 50px rgba(0,0,0,.7)}
.lbl{font-size:36px;font-weight:700;line-height:1.3;text-shadow:0 3px 20px rgba(0,0,0,.9)}
.src{font-family:'IBM Plex Mono';font-size:20px;color:#ddd;margin-top:12px;text-shadow:0 2px 10px #000}
</style></head><body>
<div id="shade"></div>
<div class="x" id="a1" style="top:300px"><p class="m" style="font-size:26px;color:#d9f2a0">Amazônia · 2026</p></div>
<div class="x" id="a2" style="bottom:330px"><p class="I" style="font-size:118px">Ela ainda<br>está aqui.</p><p class="m" style="font-size:22px;margin-top:24px;opacity:.85">Onça-pintada</p></div>
<div class="x" id="b1" style="bottom:330px"><p class="I" style="font-size:110px">Milhões<br>de vidas…</p></div>
<div class="x" id="c1" style="bottom:330px"><p class="I" style="font-size:110px">…numa<br>floresta só.</p></div>
<div class="x" id="hud" style="left:0;right:0;top:0;bottom:0">
 <div class="cn" style="left:70px;top:230px;border-left-width:5px;border-top-width:5px"></div><div class="cn" style="right:70px;top:230px;border-right-width:5px;border-top-width:5px"></div>
 <div class="cn" style="left:70px;bottom:230px;border-left-width:5px;border-bottom-width:5px"></div><div class="cn" style="right:70px;bottom:230px;border-right-width:5px;border-bottom-width:5px"></div>
 <div style="position:absolute;left:505px;top:925px;width:70px;height:70px;border:3px solid rgba(255,255,255,.7);border-radius:50%"></div>
 <p class="m" style="position:absolute;left:100px;top:260px;font-size:26px"><span id="rec" style="display:inline-block;width:20px;height:20px;border-radius:50%;background:#f33;margin-right:12px;vertical-align:middle"></span>REC</p>
 <p class="m" style="position:absolute;right:100px;top:260px;font-size:26px;text-align:right">ALT <b id="alt" style="font-size:40px;letter-spacing:.05em">0 M</b></p>
 <p class="m" style="position:absolute;left:100px;bottom:262px;font-size:22px">2°26'S 54°42'O · SANTARÉM, PA</p>
 <p class="I" id="d1" style="position:absolute;left:80px;right:80px;top:700px;text-align:center;font-size:120px;opacity:0">Vamos subir.</p>
</div>
<div class="x" id="e1" style="bottom:330px"><p class="I" style="font-size:104px">Lá de cima,<br>a verdade aparece.</p></div>
<div class="x" id="f1" style="top:290px"><p class="H" style="font-size:128px;color:#FFB020">O desmatamento</p><p class="H" style="font-size:128px">acaba com<br>o mundo</p><p class="H" style="font-size:128px;color:#FF4B2B">cada vez mais</p></div>
<div class="x" id="g1" style="top:330px"><p class="m" style="font-size:26px;color:#FFB020">Dados de 2026</p><p class="num" id="n1" style="font-size:230px;color:#FF4B2B;margin-top:16px">0</p><p class="lbl">focos de fogo na Amazônia<br>em 2026 (até 1º de dezembro)</p></div>
<div class="x" id="g2" style="bottom:300px"><p class="num" id="n2" style="font-size:170px;color:#FFB020">+0%</p><p class="lbl">do que o ano inteiro de 2025</p><p class="src">INPE · Programa Queimadas</p></div>
<div class="x" id="h1" style="top:300px"><p class="m" style="font-size:26px;color:#FFB020">Novembro de 2026</p><p class="H" style="font-size:118px;margin-top:16px">O pior<br>novembro<br><span style="color:#FF4B2B">em 22 anos</span></p></div>
<div class="x" id="h2" style="bottom:300px"><p class="num" id="n3" style="font-size:180px;color:#FF4B2B">0</p><p class="lbl">focos só em novembro · 2 em cada 3 no Pará</p>
<p class="lbl" style="margin-top:26px;font-size:32px;font-weight:500">E mesmo com o menor desmatamento da história, foram <b style="color:#FFB020">3.335 km²</b> de floresta no chão: quase 1 campo de futebol por minuto.</p><p class="src">INPE · Queimadas e PRODES 2026</p></div>
<div class="x" id="i1" style="top:560px;text-align:center"><img src="%V4%" alt="V4" style="height:230px"><p class="I" style="font-size:110px;margin-top:70px">Cuide da<br>Amazônia.</p><p style="font-size:36px;margin-top:30px;font-weight:500;opacity:.9">Ela cuida de todo mundo.</p></div>
<div class="x" id="cr" style="bottom:175px"><p style="font-family:'IBM Plex Mono';font-size:17px;color:#aaa;text-align:center;line-height:1.5">Imagens: TV Brasil/EBC (CC BY 3.0) · onça: Wikimedia Commons (CC BY-SA 2.0) · NASA Worldview<br>Dados: INPE 2026 · Trilha original</p></div>
<div class="bar" id="bt" style="top:0"></div><div class="bar" id="bb" style="bottom:0"></div>
<script>
const $=id=>document.getElementById(id),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const W=[['a1',.6,6.8],['a2',1.6,7.0],['b1',8.0,11.1],['c1',11.9,15.0],['e1',22.7,26.8],['f1',27.4,32.8],['g1',33.4,40.0],['g2',34.8,40.0],['h1',40.4,45.3],['h2',41.6,45.3],['i1',46.0,99],['cr',47.0,99]];
const fmt=n=>Math.round(n).toLocaleString('pt-BR');
function render(t){
 for(const [id,a,b] of W){const e=$(id);const o=cl((t-a)/.6)*cl((b-t)/.5);e.style.opacity=o;e.style.transform=`translateY(${(1-ease((t-a)/.9))*30}px)`;e.style.filter=`blur(${(1-ease((t-a)/.7))*8}px)`;}
 const hd=cl((t-15.4)/.5)*cl((22.4-t)/.4);$('hud').style.opacity=hd;$('hud').style.transform='none';$('hud').style.filter='none';
 $('d1').style.opacity=cl((t-15.9)/.5)*cl((18.6-t)/.5);
 const ap=cl((t-15.6)/6.6);$('alt').textContent=Math.round(80+ap*ap*620)+' M';$('rec').style.opacity=(Math.floor(t*2)%2)?1:.2;
 $('shade').style.opacity=t<46?1:0;
 $('n1').textContent=fmt(70125*ease((t-33.6)/2.2));$('n2').textContent='+'+Math.round(62.6*ease((t-35)/1.6))+'%';$('n3').textContent=fmt(21638*ease((t-41.8)/1.8));
 const lb=t<0.1?1:1;$('bt').style.height=$('bb').style.height=(150)+'px';
}
render(0);
</script></body></html>
