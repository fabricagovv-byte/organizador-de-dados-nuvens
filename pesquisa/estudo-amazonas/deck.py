import base64, io, json, html as H
from PIL import Image
I='../foco-img/'; F='/home/user/organizador-de-dados-nuvens/pesquisa/fotos-amazonia/'
def img(p, w=1600, q=84):
    im=Image.open(p).convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=q)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
LOGO='data:image/png;base64,'+base64.b64encode(open('../cards/logo.png','rb').read()).decode()
def rios():
    p=''.join(f'<path d="M-50 {y} C 300 {y-80}, 520 {y+90}, 820 {y-15} S 1150 {y+50}, 1350 {y-30}" fill="none" stroke="#A7D129" stroke-opacity=".08" stroke-width="2"/>' for y in range(40,760,52))
    return 'data:image/svg+xml;base64,'+base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">{p}</svg>'.encode()).decode()
CSS=f'''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@500&display=swap"><style>
:root{{--bg:#0C261C;--cream:#F3ECD9;--muted:#B9C7B4;--lima:#A7D129;--ambar:#F2A541;--rio:#4FC3D9;--acai:#D3609E;--fogo:#F2583E;--line:rgba(167,209,41,.22)}}
@page{{size:1280px 720px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Poppins,sans-serif;color:var(--cream);background:var(--bg);-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.s{{width:1280px;height:720px;position:relative;overflow:hidden;break-after:page;padding:92px 64px 56px;
 background:radial-gradient(800px 600px at 90% 0%,#1C5A3C 0%,transparent 60%),radial-gradient(700px 600px at 0% 100%,#0F3B2B 0%,transparent 65%),url({rios()}),var(--bg)}}
.top{{position:absolute;left:64px;right:64px;top:26px;display:flex;justify-content:space-between;align-items:center}}
.logo{{background:#fff;border-radius:10px;padding:6px 10px;display:inline-flex}}.logo img{{height:30px}}
.top span{{font-family:'IBM Plex Mono';font-size:12px;letter-spacing:.14em;color:var(--lima);text-transform:uppercase}}
.ft{{position:absolute;left:64px;right:64px;bottom:20px;display:flex;justify-content:space-between;font-size:11.5px;color:var(--muted)}}
.H{{font-family:Anton,Impact,sans-serif;text-transform:uppercase;line-height:1.02;font-weight:400}}
.eb{{font-family:'IBM Plex Mono';font-size:13px;letter-spacing:.14em;text-transform:uppercase}}
.card{{background:rgba(255,255,255,.055);border:1px solid var(--line);border-radius:16px;padding:18px 20px}}
.num{{font-family:Anton;line-height:.95}}
.mut{{color:var(--muted)}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}}.g4{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}
.dark{{background:var(--lima);color:#0C261C;border:0}}
.sat{{border-radius:16px;background-size:cover;background-position:center;position:relative;border:1px solid var(--line)}}
.leg{{position:absolute;left:10px;right:10px;bottom:10px;font-family:'IBM Plex Mono';font-size:10.5px;background:rgba(8,24,18,.75);padding:6px 9px;border-radius:8px;color:#fff}}
.tag{{display:inline-block;font-size:11px;font-weight:700;padding:3px 9px;border-radius:999px;color:#0C261C}}
.news{{background:#F6F1E4;color:#1b1b1b;border-radius:12px;padding:14px 16px;position:relative}}
.news .v{{font-family:'IBM Plex Mono';font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:#7a2b1f}}
.news h4{{font-family:'Source Serif 4',Georgia,serif;font-size:17px;line-height:1.25;margin-top:6px}}
.news p{{font-size:11.5px;color:#555;margin-top:6px;line-height:1.35}}
table{{width:100%;border-collapse:collapse;font-size:13px}}td,th{{padding:8px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}th{{font-family:'IBM Plex Mono';font-size:10.5px;letter-spacing:.1em;color:var(--lima);text-transform:uppercase;font-weight:500}}
/* protótipos */
.phone{{width:250px;height:500px;border-radius:36px;background:#0a0f0d;border:9px solid #2a2a2a;overflow:hidden;position:relative}}
.scr{{background:#F7F8F5;color:#16241d;border-radius:12px;overflow:hidden;border:1px solid #2a3a32}}
.bar{{height:26px;background:#e4e9e3;display:flex;align-items:center;gap:6px;padding:0 10px}}.bar i{{width:9px;height:9px;border-radius:50%;background:#c9d0c8;display:block}}
</style>'''
SRC_ALL=[]
P=[]; N=[0]
def pg(rot, inner, src='', bg=''):
    N[0]+=1
    if src: SRC_ALL.append(src)
    return f'<section class="s" style="{bg}"><div class="top"><span class="logo"><img src="{LOGO}" alt="DigitalGov"></span><span>{rot}</span></div>{inner}<div class="ft"><span>{src}</span><span>Estudo Amazonas 2026 · {N[0]:02d}</span></div></section>'
def tit(a,b,cor='var(--lima)',size=50): return f'<h2 class="H" style="font-size:{size}px">{a} <span style="color:{cor}">{b}</span></h2>'
def kpi(n,l,c='var(--cream)',s=44): return f'<div class="card"><p class="num" style="font-size:{s}px;color:{c}">{n}</p><p style="font-size:13.5px;margin-top:8px;line-height:1.35">{l}</p></div>'

# 1 capa
N[0]+=1
P.append(f'''<section class="s" style="padding:0"><div style="position:absolute;inset:0;background:url({img(I+"amazonia.jpg",1800)}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,24,18,.96) 0%,rgba(8,24,18,.85) 45%,rgba(8,24,18,.2) 100%)"></div>
<div style="position:absolute;left:64px;top:56px" class="logo"><img src="{LOGO}" alt="DigitalGov" style="height:44px"></div>
<div style="position:absolute;left:64px;top:190px;width:700px">
<p class="eb" style="color:var(--lima)">Estudo de mercado · dezembro de 2026</p>
<h1 class="H" style="font-size:92px;margin-top:18px">Amazonas<br><span style="color:var(--lima)">2026</span></h1>
<p style="font-size:22px;margin-top:18px;line-height:1.4">Fogo, rios, floresta e saúde: os dados do ano, o que as reportagens mostram, quem compra tecnologia no estado e as soluções que podemos desenvolver.</p>
<div style="display:flex;gap:8px;margin-top:24px">{"".join(f'<span class="tag" style="background:{c}">{t}</span>' for t,c in [("Pesquisa","var(--lima)"),("Reportagens","var(--ambar)"),("Licitações","var(--rio)"),("Protótipos","var(--acai)")])}</div></div>
<p style="position:absolute;right:40px;bottom:20px;font-family:'IBM Plex Mono';font-size:11px;color:#ddd">Imagem real: Amazônia vista do satélite NOAA-20 (NASA)</p></section>''')

# 2 números
P.append(pg('O estado',f'''{tit("O Amazonas","em números")}
<div class="g4" style="margin-top:26px">{kpi("3,94 mi","habitantes (Censo 2022); mais da metade em Manaus","var(--lima)")}{kpi("62","municípios, muitos só acessíveis por rio ou avião","var(--rio)")}{kpi("1,56 mi km²","o maior estado do Brasil, 18% do território","var(--ambar)")}{kpi("R$ 161,8 bi","PIB de 2023 (IBGE), puxado pela Zona Franca de Manaus","var(--cream)")}</div>
<div class="g2" style="margin-top:16px">
<div class="card"><p class="eb" style="color:var(--lima)">Por que o Amazonas é diferente</p><p style="font-size:15px;line-height:1.5;margin-top:10px">Distâncias enormes, internet fraca no interior e transporte que depende do nível dos rios. Toda solução precisa funcionar <b>offline</b>, por <b>celular</b> e com <b>sincronização</b> quando o sinal volta.</p></div>
<div class="card dark"><p class="eb">Oportunidade</p><p style="font-size:15px;line-height:1.5;margin-top:10px;font-weight:500">Governo do estado, PRODAM, 62 prefeituras, 62 câmaras, consórcios e órgãos federais em Manaus compram software, digitalização e IA todos os anos pelo PNCP.</p></div></div>''','IBGE: Censo 2022 e PIB dos estados 2023'))

# 3 reportagens
news=[("ClimaInfo · 23/09/2026","Fumaça em Manaus atinge pior nível do ano após recorde de calor na cidade","Índices passaram do limite da escala do sistema SELVA, da UEA."),
("InfoAmazonia · 19/10/2026","Fogo se aproxima de Manaus em 2026 e MMA suspeita de queimadas intencionais","1.920 focos num raio de 300 km da capital em setembro, o maior desde 2021."),
("Vocativo · 08/10/2026","Amazonas dobra focos de queimada em 2026 e Manaus lidera poluição entre capitais","6.901 focos no estado até 8 de outubro."),
("Portal Amazônia · 2026","Rio Madeira vira \"deserto\" de areia e Porto Velho entra em estado de emergência","Mais de 22 mil pessoas afetadas; navegação noturna desaconselhada."),
("Correio da Manhã · 11/2026","AM tem menor número de casos de malária desde 2016","38.149 casos de janeiro a outubro, queda de 29%."),
("Portal Amazônia · 2026","Amazonas segue entre estados que mais desmatam, apesar da queda histórica na Amazônia","525 km² no PRODES 2026: 3º lugar no bioma.")]
P.append(pg('Reportagens',f'''{tit("O que saiu","nas reportagens","var(--ambar)")}
<div class="g3" style="margin-top:22px">{"".join(f'<div class="news"><p class="v">{v}</p><h4>{H.escape(h)}</h4><p>{p}</p></div>' for v,h,p in news)}</div>
<p class="mut" style="font-size:13px;margin-top:14px">Seleção de manchetes de 2026. Os links completos estão na página de fontes.</p>''','ClimaInfo, InfoAmazonia, Vocativo, Portal Amazônia, Correio da Manhã'))

# 4 fogo
mx=3726
bars=''.join(f'<div style="display:grid;grid-template-columns:150px 1fr 80px;gap:12px;align-items:center;margin-top:12px"><span style="font-size:14px;font-weight:600">{l}</span><div style="height:26px;background:rgba(255,255,255,.07);border-radius:6px"><div style="height:100%;width:{v/mx*100:.0f}%;background:{c};border-radius:6px"></div></div><b style="text-align:right;font-family:Anton;font-size:22px">{v:,}</b></div>'.replace(',','.') for l,v,c in [("Setembro de 2025",942,"rgba(243,236,217,.45)"),("Setembro de 2026",3726,"var(--fogo)")])
P.append(pg('Fogo e fumaça',f'''<div style="display:grid;grid-template-columns:1.15fr 1fr;gap:22px;height:560px">
<div>{tit("Fogo perto","de Manaus","var(--fogo)")}
<div class="card" style="margin-top:18px"><p class="eb" style="color:var(--fogo)">Focos de calor no Amazonas</p>{bars}<p class="mut" style="font-size:12px;margin-top:10px">Quase 4 vezes mais em um ano.</p></div>
<div class="g2" style="margin-top:12px">{kpi("6.901","focos no estado em 2026 até 8/10. Em todo 2025 foram 4.545","var(--ambar)",38)}{kpi("25%","dos focos na Região Metropolitana de Manaus, quase o dobro de 2025","var(--fogo)",38)}</div>
<div class="card dark" style="margin-top:12px"><p style="font-size:14px;line-height:1.45"><b>9 de outubro:</b> Manaus amanheceu sob fumaça, escolas municipais fechadas e pior ar do país. O Ministério Público de Contas pediu investigação das ações estaduais.</p></div></div>
<div class="sat" style="background-image:url({img(I+"pluma.jpg")})"><span class="tag" style="position:absolute;left:12px;top:12px;background:var(--fogo);color:#fff">IMAGEM REAL DE SATÉLITE</span><p class="leg">24/08/2024 · sul do Amazonas (Lábrea e Canutama) · fumaça e focos de fogo · MODIS Aqua, NASA</p></div></div>''','INPE via InfoAmazonia, Vocativo, O Cafezinho, Amazonas Atual · NASA Worldview'))

# 5 desmatamento
P.append(pg('Floresta',f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">
<div>{tit("Desmatamento:","caiu, mas segue alto")}
<div class="g2" style="margin-top:18px">{kpi("525 km²","derrubados no Amazonas (ago/25 a jul/26), estimativa PRODES","var(--lima)")}{kpi("−46%","em relação ao ciclo anterior (979 km²)","var(--rio)")}</div>
<div class="card" style="margin-top:12px"><p class="eb" style="color:var(--ambar)">3º estado que mais desmata no bioma</p>
<table style="margin-top:6px"><tr><th>Estado</th><th>km² 2026</th><th>Parte</th></tr><tr><td>Pará</td><td>1.130</td><td>33,9%</td></tr><tr><td>Mato Grosso</td><td>849</td><td>25,5%</td></tr><tr><td><b style="color:var(--lima)">Amazonas</b></td><td><b>525</b></td><td><b>15,7%</b></td></tr></table></div></div>
<div><div class="card"><p class="eb" style="color:var(--fogo)">Onde se concentra · alertas de 2025</p>
<table style="margin-top:6px"><tr><th>Município</th><th>Alertas</th><th>Área (ha)</th></tr><tr><td>Apuí</td><td>543</td><td>18,5 mil</td></tr><tr><td>Lábrea</td><td>334</td><td>12,2 mil</td></tr><tr><td>Boca do Acre</td><td>232</td><td>–</td></tr><tr><td>Novo Aripuanã</td><td>–</td><td>6,4 mil</td></tr></table>
<p class="mut" style="font-size:12px;margin-top:8px">De ago/2025 a jan/2026, Canutama, Lábrea e Apuí tiveram as maiores áreas devastadas.</p></div>
<div class="card dark" style="margin-top:12px"><p style="font-size:14.5px;line-height:1.45"><b>Leitura:</b> o problema está concentrado no sul do estado, ao longo da BR-319 e da BR-230. Poucos municípios, ação focada: bom para um piloto.</p></div>
<p class="mut" style="font-size:12px;margin-top:10px">O Amazonas concentra 18% das áreas sob risco de desmatamento previstas para 2026 (PrevisIA/Imazon).</p></div></div>''','INPE PRODES 2026 (estimativa de 16/10/2026) · Portal Amazônia · Imazon'))

# 6 rio madeira e rios
P.append(pg('Rios',f'''<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:22px">
<div>{tit("Rio Madeira:","a estrada secou","var(--rio)")}
<p style="font-size:15px;line-height:1.5;margin-top:12px">O Madeira liga Porto Velho a Itacoatiara e abastece o Amazonas com combustível, comida e cargas. Na seca, aparecem bancos de areia e pedras.</p>
<div class="g2" style="margin-top:14px">{kpi("2,46 m","nível em Porto Velho em 17/10/2026; a média de outubro é 3,93 m","var(--rio)",40)}{kpi("< 4 m","abaixo disso há restrição para a navegação","var(--ambar)",40)}</div>
<div class="g2" style="margin-top:12px">{kpi("22 mil+","pessoas afetadas; emergência nível II em Porto Velho","var(--fogo)",40)}{kpi("12,11 m","menor cota já medida do rio Negro em Manaus (out/2024)","var(--cream)",40)}</div></div>
<div><div class="card" style="height:100%"><p class="eb" style="color:var(--rio)">Nível do Madeira em Porto Velho (m)</p>
<svg viewBox="0 0 520 300" style="width:100%;margin-top:10px"><line x1="40" y1="20" x2="40" y2="250" stroke="rgba(243,236,217,.3)"/><line x1="40" y1="250" x2="510" y2="250" stroke="rgba(243,236,217,.3)"/>
<line x1="40" y1="{250-4*45}" x2="510" y2="{250-4*45}" stroke="#F2A541" stroke-dasharray="6 6"/><text x="505" y="{244-4*45}" fill="#F2A541" font-size="12" text-anchor="end" font-family="IBM Plex Mono">limite p/ navegação · 4 m</text>
{"".join(f'<rect x="{70+k*110}" y="{250-v*45}" width="70" height="{v*45}" rx="6" fill="{c}"/><text x="{105+k*110}" y="{240-v*45}" fill="#F3ECD9" font-size="18" text-anchor="middle" font-family="Anton">{str(v).replace(".",",")}</text><text x="{105+k*110}" y="272" fill="#B9C7B4" font-size="12" text-anchor="middle" font-family="Poppins">{l}</text>' for k,(v,l,c) in enumerate([(4.20,"ago/26","#4FC3D9"),(3.07,"30/set","#4FC3D9"),(2.46,"17/out","#F2583E"),(3.93,"média out.","rgba(243,236,217,.35)")]))}
</svg><p class="mut" style="font-size:11.5px">Medições citadas por Defesa Civil, Ministério de Portos e imprensa local; o boletim do SGB de 29/09 traz 3,86 m. Confira as estações oficiais antes de usar.</p></div></div></div>''','Portal Amazônia, Portal BE News, Ministério de Portos e Aeroportos, SGB, A Capital da Notícia'))

# 7 malária
P.append(pg('Saúde',f'''{tit("Malária:","o Amazonas está vencendo","var(--lima)")}
<div class="g3" style="margin-top:22px">{kpi("38.149","casos de jan a out de 2026 (dados preliminares)","var(--cream)",52)}{kpi("−29%","em relação ao mesmo período de 2025","var(--lima)",52)}{kpi("2016","foi a última vez que o estado teve tão poucos casos","var(--rio)",52)}</div>
<div class="g2" style="margin-top:16px"><div class="card"><p class="eb" style="color:var(--lima)">O que ajudou</p><p style="font-size:15px;line-height:1.5;margin-top:8px">Tafenoquina, remédio de dose única contra o vivax, já usada em 33 municípios (adultos) e 27 (crianças). Saúde AM Digital nos 62 municípios, com teleconsulta.</p></div>
<div class="card dark"><p class="eb">Onde a tecnologia entra</p><p style="font-size:15px;line-height:1.5;margin-top:8px;font-weight:500">Manter a queda exige achar casos em garimpos, aldeias e comunidades ribeirinhas, onde não há internet. É exatamente o que um app offline para agentes resolve.</p></div></div>''','FVS-RCP via Correio da Manhã (11/2026) · Governo do Amazonas'))

# 8 governo digital e compras
ab=json.load(open('../am-dl/am_abertas.json'))
ab=[a for a in ab if 'BARREIRINHA' not in a['orgao']]
rows=''.join(f'<tr><td><b>{H.escape(a["cidade"])}</b><br><span class="mut" style="font-size:11.5px">{H.escape(a["orgao"].title()[:46])}</span></td><td style="font-size:12.5px">{H.escape((a["obj"] or "").replace("[LICITANET] - ","").replace("[Portal de Compras Públicas] - ","")[:105])}…</td><td style="white-space:nowrap">{a["fim"][8:10]}/{a["fim"][5:7]}</td><td style="white-space:nowrap">{("R$ "+f"{a["valor"]:,.0f}".replace(",",".")) if a["valor"] else "sigiloso"}</td></tr>' for a in sorted(ab,key=lambda x:x['fim']))
P.append(pg('Quem compra',f'''{tit("Quem compra","tecnologia agora","var(--rio)",44)}
<div style="display:grid;grid-template-columns:1.55fr 1fr;gap:18px;margin-top:16px">
<div class="card" style="padding:10px 16px"><p class="eb" style="color:var(--rio);margin-top:6px">Licitações abertas no Amazonas · dezembro de 2026</p><table style="margin-top:4px"><tr><th>Quem</th><th>O quê</th><th>Prazo</th><th>Valor</th></tr>{rows}</table></div>
<div><div class="card"><p class="eb" style="color:var(--lima)">Sinais do governo do estado</p><p style="font-size:13.5px;line-height:1.5;margin-top:8px">• PRODAM contratou em fev/2026 plataforma no-code de apps: <b>R$ 46,9 mi</b> (inexigibilidade)<br>• PRODAM licita IA (LLM) até 10/12<br>• AADesam busca IA para documentos até 16/12<br>• Saúde AM Digital nos 62 municípios</p></div>
<div class="card" style="margin-top:12px"><p class="eb" style="color:var(--ambar)">Já compraram gestão documental</p><p style="font-size:13.5px;line-height:1.5;margin-top:8px">ADAF (3 processos), Câmara de Envira, Câmara de Barreirinha, Sec. de Governo de Manaus (SEI), 12ª Região Militar, DNIT no AM.</p></div></div></div>''','PNCP (consulta de 04/12/2026) · Diário Oficial do Amazonas · PRODAM'))

# 9 soluções
sol=[("Foco Amazonas","Alerta de fogo e fumaça perto das cidades, com qualidade do ar por bairro e aviso para escolas e postos de saúde.","var(--fogo)","Fogo e fumaça"),
("Rio Vivo","Nível dos rios em tempo real, previsão de seca e alerta para barqueiros, Defesa Civil e abastecimento das cidades.","var(--rio)","Rios e seca"),
("Malária Zero AM","App offline para o agente achar, testar e acompanhar o tratamento até o fim, com mapa de casos.","var(--lima)","Saúde"),
("Desmate Zero Municipal","Painel para Apuí, Lábrea, Canutama e Boca do Acre: alertas de corte com CAR, embargos e fiscalização.","var(--ambar)","Floresta"),
("GED Ribeirinho","Digitalização e arquivo digital para prefeituras e câmaras, que funciona sem internet e sincroniza depois.","var(--acai)","Gestão pública"),
("Assistente IA Gov","IA que lê, resume e redige documentos públicos com base nas leis do estado, integrada ao GED.","var(--cream)","IA")]
P.append(pg('Soluções',f'''{tit("6 soluções","para desenvolver")}
<div class="g3" style="margin-top:20px">{"".join(f'<div class="card" style="border-top:6px solid {c};padding:20px 20px"><span class="tag" style="background:{c}">{t}</span><p style="font-size:22px;font-weight:800;margin-top:10px;color:{c}">{n}</p><p style="font-size:13.5px;line-height:1.45;margin-top:8px">{d}</p></div>' for n,d,c,t in sol)}</div>
<p class="mut" style="font-size:13px;margin-top:14px">Todas pensadas para o interior: celular, uso offline, sincronização e linguagem simples.</p>'''))

# 10 matriz
mat=[("Foco Amazonas","SEMA, Defesa Civil, Prefeitura de Manaus","Alta: fumaça fechou escolas em 2026","Pregão · consórcio","90 dias"),
("Rio Vivo","Defesa Civil AM, SEINFRA, prefeituras ribeirinhas","Alta: seca do Madeira e do Negro","Pregão · emergência","60 dias"),
("Malária Zero AM","FVS-RCP, SES-AM, prefeituras","Média: casos em queda, manter","Pregão · convênio MS","90 dias"),
("Desmate Zero Municipal","Prefeituras do sul do AM, IPAAM","Alta: 3º estado que mais desmata","Pregão · Fundo Amazônia","120 dias"),
("GED Ribeirinho","62 prefeituras e 62 câmaras","Contínua: lei de arquivos e LAI","Ata de registro de preços","45 dias"),
("Assistente IA Gov","PRODAM, AADesam, secretarias","Alta: licitações abertas agora","Pregão SaaS","60 dias")]
P.append(pg('Matriz',f'''{tit("Quem compra","cada solução","var(--rio)",44)}
<div class="card" style="margin-top:16px;padding:8px 18px"><table><tr><th>Solução</th><th>Comprador provável</th><th>Urgência</th><th>Como compra</th><th>Piloto</th></tr>{"".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a,b,c,d,e in mat)}</table></div>
<p class="mut" style="font-size:12.5px;margin-top:12px">Urgência baseada nos dados e reportagens de 2026. Prazos de piloto são estimativas para uma primeira versão funcional.</p>'''))

# 11 protótipo 1: painel fogo e fumaça
dots=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2583E" fill-opacity=".85"/>' for x,y,r in [(250,120,5),(270,140,4),(300,110,6),(330,160,4),(210,180,5),(360,130,3),(390,190,5),(280,200,4),(240,90,3),(420,150,4),(320,230,5),(180,140,4)])
P.append(pg('Protótipo 1',f'''<div style="display:grid;grid-template-columns:1fr 2fr;gap:22px">
<div><span class="tag" style="background:var(--fogo);color:#fff">Protótipo</span>{tit("Foco","Amazonas","var(--fogo)",48)}
<p style="font-size:14.5px;line-height:1.5;margin-top:12px">Tela do painel para Defesa Civil e Prefeitura de Manaus.</p>
<div class="card" style="margin-top:12px"><p style="font-size:13.5px;line-height:1.55">• Focos dos satélites a cada 10 min<br>• Qualidade do ar por bairro<br>• Aviso automático para escolas e UBS<br>• Cada foco vira chamado com responsável</p></div></div>
<div class="scr"><div class="bar"><i></i><i></i><i></i><span style="font-size:11px;margin-left:8px;color:#555">foco.amazonas · painel</span></div>
<div style="display:grid;grid-template-columns:1.5fr 1fr;gap:10px;padding:12px">
<div style="background:#13301f;border-radius:10px;position:relative;height:300px;overflow:hidden"><svg viewBox="0 0 520 300" style="width:100%;height:100%"><path d="M0 210 C 120 190, 200 240, 330 205 S 470 170, 520 185" stroke="#4FC3D9" stroke-width="10" fill="none" opacity=".7"/><path d="M60 0 C 90 80, 150 140, 330 205" stroke="#4FC3D9" stroke-width="6" fill="none" opacity=".5"/>{dots}<circle cx="330" cy="205" r="12" fill="#fff"/><text x="345" y="200" fill="#fff" font-size="14" font-family="Poppins" font-weight="700">Manaus</text><circle cx="300" cy="150" r="60" fill="#F2583E" fill-opacity=".12" stroke="#F2583E" stroke-dasharray="4 4"/></svg>
<span style="position:absolute;left:10px;top:10px;background:#F2583E;color:#fff;font-size:11px;font-weight:700;padding:3px 8px;border-radius:6px">47 focos em 24 h · raio 100 km</span></div>
<div style="display:grid;gap:8px;align-content:start"><div style="background:#fff;border-radius:10px;padding:10px;border:1px solid #e1e6df"><p style="font-size:10px;color:#777;font-family:'IBM Plex Mono'">QUALIDADE DO AR · MANAUS</p><p style="font-family:Anton;font-size:34px;color:#B3261E">Muito ruim</p><div style="height:8px;border-radius:4px;background:linear-gradient(90deg,#7CB342,#F5D547,#F2A541,#F2583E,#8E24AA)"></div></div>
{"".join(f'<div style="background:#fff;border-radius:10px;padding:8px 10px;border-left:5px solid {c};font-size:11.5px"><b>{a}</b><br><span style="color:#666">{b}</span></div>' for a,b,c in [("Emergência · Iranduba","foco ativo há 26 h, 3 km de escola","#F2583E"),("Alerta · Careiro","foco a 4 km de comunidade","#F2A541"),("Aviso enviado","18 escolas: suspender atividade ao ar livre","#4FC3D9")])}</div></div></div></div>'''))

# 12 protótipo 2: Rio Vivo + Malária (celulares)
def phone(title, body, cor):
    return f'<div class="phone"><div style="background:{cor};padding:16px 16px 12px;color:#0C261C"><p style="font-size:10px;font-family:IBM Plex Mono">09:41</p><p style="font-weight:800;font-size:17px;margin-top:4px">{title}</p></div><div style="background:#F7F8F5;color:#16241d;height:100%;padding:12px">{body}</div></div>'
rio_body='''<p style="font-size:10px;color:#777;font-family:IBM Plex Mono">RIO MADEIRA · HUMAITÁ</p><p style="font-family:Anton;font-size:46px;color:#0f6f86">3,12 m</p><p style="font-size:11.5px;color:#B3261E;font-weight:700">▼ 9 cm por dia · abaixo da média</p>
<svg viewBox="0 0 210 80" style="width:100%;margin-top:8px"><polyline points="0,10 30,18 60,25 90,34 120,44 150,52 180,61 210,70" fill="none" stroke="#0f6f86" stroke-width="3"/><line x1="0" y1="45" x2="210" y2="45" stroke="#F2A541" stroke-dasharray="4 4"/></svg>
<div style="background:#FDECEA;border-radius:10px;padding:9px;font-size:11.5px;margin-top:8px"><b>Navegação noturna:</b> evitar entre Humaitá e Manicoré. Banco de areia no km 112.</div>
<div style="background:#fff;border-radius:10px;padding:9px;font-size:11.5px;margin-top:8px;border:1px solid #e1e6df">Previsão: abaixo de 2,5 m em 12 dias</div>'''
mal_body='''<p style="font-size:10px;color:#777;font-family:IBM Plex Mono">SEM INTERNET · 6 PENDENTES PARA ENVIAR</p>
<div style="background:#fff;border-radius:10px;padding:9px;font-size:11.5px;margin-top:8px;border:1px solid #e1e6df"><b>Comunidade São Raimundo</b><br>14 testados · 2 positivos (vivax)</div>
<div style="background:#EEF7E3;border-radius:10px;padding:9px;font-size:11.5px;margin-top:8px"><b>Maria, 34 anos</b><br>Tratamento: dia 3 de 7 ✓✓✓▢▢▢▢</div>
<div style="background:#EEF7E3;border-radius:10px;padding:9px;font-size:11.5px;margin-top:8px"><b>João, 52 anos</b><br>Tafenoquina · dose única ✓</div>
<div style="background:#0C261C;color:#fff;border-radius:10px;padding:10px;font-size:12px;margin-top:10px;text-align:center;font-weight:700">+ Registrar teste</div>'''
P.append(pg('Protótipos 2 e 3',f'''<div style="display:grid;grid-template-columns:1fr 250px 250px;gap:30px;align-items:start">
<div>{tit("Apps que","funcionam no rio","var(--rio)",46)}
<div class="card" style="margin-top:16px;border-left:6px solid var(--rio)"><p style="font-size:18px;font-weight:800;color:var(--rio)">Rio Vivo</p><p style="font-size:13.5px;line-height:1.5;margin-top:6px">Nível do rio, tendência e aviso de trechos perigosos para barqueiros e Defesa Civil. Dados da ANA e do SGB.</p></div>
<div class="card" style="margin-top:12px;border-left:6px solid var(--lima)"><p style="font-size:18px;font-weight:800;color:var(--lima)">Malária Zero AM</p><p style="font-size:13.5px;line-height:1.5;margin-top:6px">O agente registra testes e tratamentos sem internet. Quando chega no sinal, tudo vai para a FVS-RCP.</p></div>
<p class="mut" style="font-size:11.5px;margin-top:12px">Telas ilustrativas, com números fictícios.</p></div>
{phone("Rio Vivo",rio_body,"#4FC3D9")}{phone("Malária Zero AM",mal_body,"#A7D129")}</div>'''))

# 13 protótipo 4: GED ribeirinho + IA
P.append(pg('Protótipos 4 e 5',f'''<div style="display:grid;grid-template-columns:1fr 1.9fr;gap:22px">
<div>{tit("GED Ribeirinho","+ IA Gov","var(--acai)",44)}
<p style="font-size:14.5px;line-height:1.5;margin-top:12px">Arquivo digital da prefeitura e da câmara, com busca por texto e assistente que resume e redige documentos.</p>
<div class="card" style="margin-top:12px"><p style="font-size:13.5px;line-height:1.55">• Digitaliza no município, mesmo sem internet<br>• Sincroniza com a nuvem quando há sinal<br>• Busca em todo o texto (OCR)<br>• Prazos de guarda conforme a lei de arquivos<br>• IA responde citando o documento de origem</p></div>
<p class="mut" style="font-size:11.5px;margin-top:10px">Tela ilustrativa.</p></div>
<div class="scr"><div class="bar"><i></i><i></i><i></i><span style="font-size:11px;margin-left:8px;color:#555">ged · Prefeitura de Manicoré</span><span style="margin-left:auto;font-size:10.5px;background:#FFF4D6;color:#8a5a00;padding:2px 8px;border-radius:6px">offline · 128 docs aguardando envio</span></div>
<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:10px;padding:12px">
<div><div style="background:#fff;border:1px solid #dfe5dc;border-radius:10px;padding:9px 12px;font-size:12.5px;color:#666">🔍 contrato de transporte escolar fluvial 2025</div>
{"".join(f'<div style="background:#fff;border:1px solid #e6ebe4;border-radius:10px;padding:9px 12px;margin-top:8px;font-size:12px"><b>{a}</b><br><span style="color:#777">{b}</span></div>' for a,b in [("Contrato 014/2025 · Transporte escolar fluvial","Secretaria de Educação · 18 páginas · guarda: 10 anos"),("Aditivo 01 ao Contrato 014/2025","Secretaria de Educação · 4 páginas"),("Parecer jurídico 233/2025","Procuradoria · 6 páginas"),("Nota de empenho 2025NE00871","Finanças · 1 página")])}</div>
<div style="background:#0C261C;color:#F3ECD9;border-radius:10px;padding:12px;font-size:12.5px;line-height:1.5"><p style="font-family:'IBM Plex Mono';font-size:10px;color:#A7D129">ASSISTENTE IA GOV</p>
<p style="background:rgba(255,255,255,.08);border-radius:8px;padding:8px;margin-top:8px">Quando vence o contrato do transporte fluvial?</p>
<p style="margin-top:8px">O contrato 014/2025 vence em <b style="color:#A7D129">31/01/2027</b>, já com o aditivo 01. O valor atualizado é de R$ 1,2 mi.</p><p style="font-size:10.5px;color:#B9C7B4;margin-top:6px">Fonte: Contrato 014/2025, cláusula 5ª; Aditivo 01</p>
<div style="background:#A7D129;color:#0C261C;border-radius:8px;padding:7px;text-align:center;font-weight:700;margin-top:10px">Gerar minuta de renovação</div></div></div></div></div>'''))

# 14 o que entregamos (pesquisa)
pac=[("1","Estudo Amazonas completo","Dados de fogo, rios, floresta e saúde por município, reportagens, compradores e licitações. PDF + planilha + painel.","var(--lima)"),
("2","Estudo + protótipo","O estudo e um protótipo clicável da solução escolhida, para apresentar ao comprador.","var(--rio)"),
("3","Piloto em 1 município","Sistema funcionando em um município ou órgão por 90 dias, com resultados medidos.","var(--ambar)"),
("4","Escala no estado","Ata de registro de preços ou consórcio para levar aos demais municípios.","var(--acai)")]
P.append(pg('Como comprar',f'''{tit("Caso comprem","a pesquisa")}
<p style="font-size:16px;margin-top:10px" class="mut">Quatro etapas. Cada uma pode ser contratada separadamente.</p>
<div class="g4" style="margin-top:20px">{"".join(f'<div class="card" style="border-top:6px solid {c};padding:20px"><p class="num" style="font-size:54px;color:{c}">{n}</p><p style="font-size:17px;font-weight:800;margin-top:6px">{t}</p><p style="font-size:13px;line-height:1.45;margin-top:8px">{d}</p></div>' for n,t,d,c in pac)}</div>
<div class="card dark" style="margin-top:16px"><p style="font-size:15px;line-height:1.45"><b>Próximo passo:</b> escolher 1 solução e 1 comprador da matriz, e montar o protótipo e a proposta antes das licitações de 2027.</p></div>'''))

# 15 roadmap
rm=[("Jan","Escolher solução e comprador; reunião com PRODAM ou prefeitura","var(--lima)"),("Fev","Protótipo clicável e proposta técnica","var(--rio)"),("Mar–Mai","Piloto em 1 município, antes da seca","var(--ambar)"),("Jun–Set","Operação na seca: fogo, fumaça e rios baixos","var(--fogo)"),("Out–Dez","Resultados, ata de registro de preços e expansão","var(--acai)")]
P.append(pg('Cronograma',f'''{tit("Plano para","2027","var(--ambar)")}
<div style="position:relative;margin-top:40px;height:330px"><div style="position:absolute;left:0;right:0;top:44px;height:6px;background:rgba(243,236,217,.15);border-radius:3px"></div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:14px;position:relative">{"".join(f'<div><div style="width:30px;height:30px;border-radius:50%;background:{c};margin:32px 0 0 0;box-shadow:0 0 20px {c}"></div><p class="num" style="font-size:34px;color:{c};margin-top:20px">{m}</p><p style="font-size:14px;line-height:1.45;margin-top:8px">{t}</p></div>' for m,t,c in rm)}</div></div>
<div class="card" style="margin-top:-20px"><p style="font-size:14.5px;line-height:1.45">A seca no Amazonas vai de <b>julho a novembro</b>. O sistema precisa estar no ar antes de junho para mostrar resultado na temporada de fogo e de rios baixos.</p></div>'''))

# 16 fontes
fontes=["IBGE: Censo 2022 e PIB dos municípios/estados 2023 (API servicodados)",
"INPE · PRODES 2026, estimativa divulgada em 16/10/2026 · gov.br/inpe",
"InfoAmazonia, 19/10/2026: Fogo se aproxima de Manaus em 2026 e MMA suspeita de queimadas intencionais",
"ClimaInfo, 23/09/2026: Fumaça em Manaus atinge pior nível do ano",
"Vocativo, 08/10/2026: Amazonas dobra focos de queimada em 2026; O Cafezinho, 09/10/2026; Amazonas Atual (CAR)",
"Portal Amazônia: Rio Madeira vira deserto de areia; Amazonas segue entre estados que mais desmatam; PrevisIA",
"Portal BE News e Ministério de Portos e Aeroportos (hidrovias); SGB, boletins hidrológicos 2026; A Capital da Notícia",
"Correio da Manhã, 11/2026: AM tem menor número de casos de malária desde 2016 (dados FVS-RCP)",
"PNCP, consulta de 04/12/2026: editais abertos e encerrados no Amazonas",
"PRODAM: termos de referência e extratos 2026; Diário Oficial do Amazonas",
"NASA Worldview (VIIRS/MODIS): imagens de satélite"]
P.append(pg('Fontes',f'''{tit("Fontes","consultadas","var(--muted)",40)}
<div class="card" style="margin-top:16px"><ol style="padding-left:20px;font-size:13.5px;line-height:1.75">{"".join(f"<li>{H.escape(f)}</li>" for f in fontes)}</ol></div>
<p class="mut" style="font-size:12.5px;margin-top:12px">Dados de 2026 são preliminares e podem ser revisados pelos órgãos. Números de nível de rio variam entre estações e datas.</p>'''))
open('estudo-amazonas.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Estudo Amazonas 2026</title>'+CSS+'</head><body>'+''.join(P)+'</body></html>')
print(len(P))
