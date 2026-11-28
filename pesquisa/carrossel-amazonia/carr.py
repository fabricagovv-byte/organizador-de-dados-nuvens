import base64
LOGO='data:image/png;base64,'+base64.b64encode(open('../cards/logo.png','rb').read()).decode()
# padrão de rios/curvas de nível em SVG, sem fotos
def rios(op=.10):
    paths=''.join(f'<path d="M-50 {y} C 250 {y-90}, 420 {y+110}, 700 {y-20} S 1000 {y+60}, 1150 {y-40}" fill="none" stroke="#A7D129" stroke-opacity="{op}" stroke-width="2"/>' for y in range(80,1400,70))
    return 'data:image/svg+xml;base64,'+base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350">{paths}</svg>'.encode()).decode()
BG=rios()
def folha(c,s,rot,x,y,op=.9):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);opacity:{op}" width="{s}" height="{s*1.6}" viewBox="0 0 100 160"><path d="M50 5 C 95 40, 95 110, 50 155 C 5 110, 5 40, 50 5Z" fill="{c}"/><path d="M50 15 L50 150" stroke="#0B2219" stroke-width="3" stroke-opacity=".5"/>' + ''.join(f'<path d="M50 {y2} L{x2} {y2-22}" stroke="#0B2219" stroke-width="2" stroke-opacity=".4"/>' for y2,x2 in [(50,78),(50,22),(85,82),(85,18),(118,76),(118,24)]) + '</svg>'
CSS=f'''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@500&display=swap"><style>
:root{{--bg:#0C261C;--bg2:#123A2A;--cream:#F3ECD9;--muted:#B9C7B4;--lima:#A7D129;--ambar:#F2A541;--rio:#4FC3D9;--acai:#D3609E;--fogo:#F2583E;--line:rgba(167,209,41,.22);
--fh:"Anton",Impact,sans-serif;--fb:"Poppins",Arial,sans-serif;--fm:"IBM Plex Mono",monospace}}
@page{{size:1080px 1350px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:var(--fb);color:var(--cream);-webkit-print-color-adjust:exact;print-color-adjust:exact;background:var(--bg)}}
.p{{width:1080px;height:1350px;position:relative;overflow:hidden;break-after:page;display:flex;flex-direction:column;padding:140px 72px 110px;
 background:radial-gradient(900px 700px at 85% 10%,#1C5A3C 0%,transparent 60%),radial-gradient(800px 700px at 0% 100%,#0F3B2B 0%,transparent 65%),url({BG}),var(--bg)}}
.in{{flex:1;display:flex;flex-direction:column;justify-content:space-between;position:relative;z-index:2}}
.H{{font-family:var(--fh);font-weight:400;text-transform:uppercase;line-height:1.02}}
.top{{position:absolute;left:72px;right:72px;top:44px;display:flex;justify-content:space-between;align-items:center;z-index:3}}
.logo{{background:#fff;border-radius:14px;padding:9px 14px;display:inline-flex}}.logo img{{height:44px}}
.top span{{font-family:var(--fm);font-size:16px;letter-spacing:.14em;color:var(--lima)}}
.foot{{position:absolute;left:72px;right:72px;bottom:42px;display:flex;justify-content:space-between;font-size:16px;color:var(--muted);z-index:3}}
.card{{background:rgba(255,255,255,.055);border:1px solid var(--line);border-radius:22px;padding:28px 32px;backdrop-filter:blur(2px)}}
.num{{font-family:var(--fh);line-height:.95}}
.eb{{font-family:var(--fm);font-size:18px;letter-spacing:.14em;text-transform:uppercase}}
.chip{{display:inline-block;font-weight:700;font-size:19px;padding:8px 18px;border-radius:999px;color:#0C261C}}
.lab{{font-size:22px;margin-top:12px;line-height:1.38;color:var(--cream)}}
.dark{{background:var(--lima);color:#0C261C;border:0}}
</style>'''
T=10; P=[]
def pg(i, rot, inner, src='', deco=''):
    return f'<section class="p">{deco}<div class="top"><span class="logo"><img src="{LOGO}" alt="DigitalGov"></span><span>{rot}</span></div><div class="in">{inner}</div><div class="foot"><span>{src}</span><span>{i:02d}/{T} · arraste →</span></div></section>'
def big(n, lab, cor, size=96):
    return f'<div class="card"><p class="num" style="font-size:{size}px;color:{cor}">{n}</p><p class="lab">{lab}</p></div>'
def tit(a,b,cor,size=108): return f'<h2 class="H" style="font-size:{size}px;margin-top:18px">{a}<br><span style="color:{cor}">{b}</span></h2>'
# 1 capa
deco = folha('#A7D129',260,-28,760,120,.95)+folha('#2E7D4F',220,18,880,330,.9)+folha('#4FC3D9',150,-60,690,420,.85)+folha('#F2A541',120,40,950,90,.9)
P.append(f'''<section class="p">{deco}<div class="top"><span class="logo"><img src="{LOGO}" alt="DigitalGov"></span><span></span></div>
<div class="in" style="justify-content:flex-end">
<p class="eb" style="color:var(--lima)">Pesquisa · tecnologia · Amazônia</p>
<h1 class="H" style="font-size:150px;margin-top:26px">4 pesquisas<br><span style="color:var(--lima)">para salvar</span><br>a Amazônia</h1>
<p style="font-size:30px;margin-top:30px;line-height:1.4;max-width:900px">Fogo, malária, dados confiáveis e saúde da floresta: o que descobrimos e como a tecnologia pode ajudar.</p>
<div style="display:flex;gap:12px;margin-top:40px">{"".join(f'<span class="chip" style="background:{c}">{t}</span>' for t,c in [("Fogo","var(--ambar)"),("Malária","var(--lima)"),("Cruzamento de dados","var(--rio)"),("Informação","var(--acai)")])}</div></div>
<div class="foot"><span>DigitalGov · novembro de 2026</span><span>arraste →</span></div></section>''')
# 2
P.append(pg(2,'O PROBLEMA',f'''<div><p class="eb" style="color:var(--fogo)">O que está em jogo</p>{tit("A floresta","pede socorro","var(--fogo)")}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">
{big("137,5 mil","focos de calor na Amazônia em 2024, o maior número em 17 anos","var(--ambar)")}
{big("15,6 mi ha","queimados em 2024: 52% de toda a área queimada do Brasil","var(--fogo)")}
{big("5.796 km²","de floresta desmatada entre ago/2024 e jul/2025","var(--lima)")}
{big("209 botos","mortos no Lago Tefé (AM) na seca de 2023, com a água acima de 40 °C","var(--rio)")}</div>
<div class="card dark"><p style="font-size:25px;line-height:1.45">Em 2025 os focos caíram cerca de 80% com o clima mais úmido. <b>O risco volta na próxima seca forte.</b> Prevenção não pode depender da sorte.</p></div>''','Fontes: INPE, MapBiomas, PRODES'))
# 3
mods=[('Sinais de calor','focos de vários satélites a cada 10 min','var(--ambar)'),('Desmatamento','corte e degradação, até sob nuvens com radar','var(--fogo)'),('Fauna','risco de mortandade em rios e lagos na seca','var(--rio)'),('Teste de Terra','saúde do solo e da vegetação ao longo do tempo','var(--lima)'),('Alertas','WhatsApp e SMS para brigadas e comunidades','var(--acai)'),('CRM ambiental','cada ocorrência com dono, prazo e histórico','var(--cream)')]
P.append(pg(3,'PESQUISA 1 DE 4',f'''<div><span class="chip" style="background:var(--ambar)">Pesquisa 1 · Fogo e desmatamento</span>{tit("Sistema","Foco Amazônia","var(--ambar)")}
<p style="font-size:27px;margin-top:18px;line-height:1.4;color:var(--muted)">Fogo, desmatamento, fauna e saúde da terra em um só painel.</p></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{"".join(f'<div class="card" style="border-left:10px solid {c};padding:30px 30px"><p style="font-size:29px;font-weight:800;color:{c}">{t}</p><p style="font-size:21px;margin-top:8px;color:var(--muted);line-height:1.35">{d}</p></div>' for t,d,c in mods)}</div>''','Proposta DigitalGov · novembro de 2026'))
# 4
niv=[('Atenção','mais de 10 dias sem chuva e umidade do ar abaixo de 30%','#F5D547'),('Alerta','fogo a menos de 5 km de comunidade, reserva ou lavoura','var(--ambar)'),('Emergência','foco ativo há mais de 24 horas e crescendo','var(--fogo)')]
P.append(pg(4,'COMO AJUDA',f'''<div><p class="eb" style="color:var(--ambar)">Foco Amazônia na prática</p>{tit("Avisar antes","de virar incêndio","var(--ambar)")}</div>
<div style="display:grid;gap:18px">{"".join(f'<div class="card" style="display:grid;grid-template-columns:64px 1fr;gap:24px;align-items:center"><span style="width:64px;height:64px;border-radius:50%;background:{c};box-shadow:0 0 40px {c}"></span><div><p style="font-size:34px;font-weight:800;color:{c}">{t}</p><p style="font-size:22px;margin-top:4px;line-height:1.35">{d}</p></div></div>' for t,d,c in niv)}</div>
<div class="card dark"><p style="font-size:25px;line-height:1.45">A brigada recebe no celular, o caso vira ficha com <b>responsável e prazo</b> e a fauna dos rios ganha alerta nas secas.</p></div>''','Níveis de alerta do Sistema Foco Amazônia'))
# 5
P.append(pg(5,'PESQUISA 2 DE 4',f'''<div><span class="chip" style="background:var(--lima)">Pesquisa 2 · Saúde</span>{tit("Malária","no Amapá","var(--lima)")}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">
{big("112.204","casos no Amapá de 2014 a 2024","var(--cream)")}
{big("91%","por P. vivax, que volta meses depois se o tratamento não for completo","var(--lima)")}
{big("6.413","casos em 2024, o dobro de 2022","var(--fogo)")}
{big("−82%","em Macapá entre 2024 e 2025: ação organizada funciona","var(--rio)")}</div>
<div class="card dark"><p style="font-size:25px;line-height:1.45"><b>Onde começar:</b> Calçoene, Mazagão e Santana somam 44% dos casos. Garimpo, roça e beira de rio são as causas locais.</p></div>''','SIVEP-Malária via Oliveira et al. (2025); Prefeitura de Macapá'))
# 6
P.append(pg(6,'COMO AJUDA',f'''<div><p class="eb" style="color:var(--lima)">Malária · o achado que muda tudo</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:22px">{big("88%","dos casos só foram achados porque a pessoa procurou o posto","var(--cream)",132)}{big("12%","vieram de busca ativa da equipe de saúde","var(--lima)",132)}</div></div>
{tit("Ir até quem","não chega ao posto","var(--lima)",84)}
<div style="display:grid;gap:16px">{"".join(f'<div class="card" style="display:flex;gap:26px;align-items:center;padding:24px 30px"><span class="num" style="font-size:62px;color:var(--lima);width:64px">{k}</span><p style="font-size:24px;line-height:1.4">{t}</p></div>' for k,t in [(1,"Mapa de casos por garimpo, roça e aldeia para guiar a busca ativa"),(2,"App offline para o agente registrar teste e tratamento na mata"),(3,"Lembrete por WhatsApp até o fim do tratamento do vivax")])}</div>''','Pesquisa Malária no Amapá · plano ibradep'))
# 7 com gráfico
loc=[('Garimpo',9748,6842),('Rural',9297,5987),('Área indígena',4703,4330),('Urbana',543,337)]
bars=''.join(f'<div style="display:grid;grid-template-columns:200px 1fr 170px;gap:16px;align-items:center;margin-top:14px"><span style="font-size:22px;font-weight:700">{n}</span><div><div style="height:16px;width:{a/9748*100:.0f}%;background:rgba(243,236,217,.25);border-radius:0 6px 6px 0"></div><div style="height:22px;margin-top:5px;width:{b/9748*100:.0f}%;background:{"var(--acai)" if "ind" in n else "var(--rio)"};border-radius:0 6px 6px 0"></div></div><span style="font-size:21px;text-align:right">{b:,}'.replace(',','.')+f' <b style="color:{"var(--acai)" if "ind" in n else "var(--lima)"}">{(b/a-1)*100:+.0f}%</b></span></div>' for n,a,b in loc)
P.append(pg(7,'PESQUISA 3 DE 4',f'''<div><span class="chip" style="background:var(--rio)">Pesquisa 3 · Cruzamento de dados</span>{tit("Pará","Vivo","var(--rio)")}
<p style="font-size:25px;margin-top:16px;line-height:1.4;color:var(--muted)">Malária da Sespa × focos de calor da NASA × mapa do IBGE, município por município.</p></div>
<div class="card"><p class="eb" style="color:var(--rio)">Onde a pessoa pega malária · 2024 → 2025</p>{bars}
<p style="font-size:17px;color:var(--muted);margin-top:14px">Barra clara = 2024 · barra colorida = 2025</p></div>
<div class="card dark"><p style="font-size:24px;line-height:1.45">Os casos caíram 28%, mas <b>nas aldeias só 8%</b>. Jacareacanga e Itaituba concentram 67,5%. As terras indígenas precisam de ação própria, com DSEI e agentes indígenas.</p></div>''','Sespa, Boletim nº 12/2025; NASA FIRMS; IBGE'))
# 8
P.append(pg(8,'PESQUISA 4 DE 4',f'''<div><span class="chip" style="background:var(--acai)">Pesquisa 4 · Informação confiável</span>{tit("Fonte","Brasil","var(--acai)")}
<p style="font-size:27px;margin-top:16px;line-height:1.4;color:var(--muted)">Só fontes verificadas, cruzadas e entregues prontas.</p></div>
<div style="display:grid;gap:16px">{"".join(f'<div class="card" style="border-left:10px solid var(--acai)"><p style="font-size:28px;font-weight:800">{t}</p><p style="font-size:21px;color:var(--muted);margin-top:6px;line-height:1.35">{d}</p></div>' for t,d in [("Dados oficiais primeiro","IBGE, INPE, DataSUS, ANA, PNCP e diários oficiais como prova principal"),("Detector de boatos","checa o que viraliza sobre queimadas e saúde antes de virar pânico"),("Dossiê do município","indicadores, contratos, notícias e pesquisas em um só lugar"),("Liga com o Foco Amazônia","o alerta de fogo chega junto com a informação confiável")])}</div>''','Proposta DigitalGov · novembro de 2026'))
# 9
steps=[('Satélite e dados','INPE, NASA, Sespa, IBGE','var(--ambar)'),('Cruzamento e IA','onde olhar primeiro','var(--rio)'),('Alerta no celular','brigada, saúde, prefeitura','var(--acai)'),('Ação no campo','registrada com prazo e dono','var(--lima)'),('Resultado medido','menos fogo, menos malária','var(--cream)')]
P.append(pg(9,'AS 4 JUNTAS',f'''<div><p class="eb" style="color:var(--lima)">As 4 pesquisas juntas</p>{tit("Do satélite","ao resultado","var(--lima)")}</div>
<div style="display:grid;gap:14px">{"".join(f'<div class="card" style="display:grid;grid-template-columns:80px 1fr;gap:22px;align-items:center;padding:22px 30px"><span class="num" style="font-size:66px;color:{c}">{k+1}</span><div><p style="font-size:29px;font-weight:800">{t}</p><p style="font-size:21px;color:var(--muted)">{d}</p></div></div>' for k,(t,d,c) in enumerate(steps))}</div>
<div class="card dark"><p style="font-size:24px;line-height:1.45">Fogo e malária andam juntos: <b>garimpo e desmatamento</b> aparecem nas duas pesquisas. Um painel só economiza tempo e dinheiro público.</p></div>'''))
# 10
deco = folha('#A7D129',300,24,700,80,.9)+folha('#2E7D4F',230,-20,560,250,.85)+folha('#F2A541',140,60,900,380,.9)+folha('#D3609E',110,-40,960,140,.85)
P.append(f'''<section class="p">{deco}<div class="top"><span></span><span>{T}/{T}</span></div>
<div class="in" style="justify-content:flex-end">
<span class="logo" style="align-self:flex-start;padding:14px 20px"><img src="{LOGO}" alt="DigitalGov" style="height:70px"></span>
<h2 class="H" style="font-size:128px;margin-top:40px">Tecnologia<br><span style="color:var(--lima)">a serviço</span><br>da floresta</h2>
<p style="font-size:29px;margin-top:28px;line-height:1.45">Levamos estes sistemas para estados, municípios e consórcios da Amazônia.</p>
<div class="card dark" style="margin-top:34px"><p style="font-size:27px;font-weight:700">Salve, compartilhe e fale com a DigitalGov.</p></div></div>
<div class="foot"><span>DigitalGov Tecnologia da Informação</span><span></span></div></section>''')
open('carrossel2.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>4 Pesquisas Amazônia</title>'+CSS+'</head><body>'+''.join(P)+'</body></html>')
print(len(P))
