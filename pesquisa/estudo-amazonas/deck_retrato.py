import base64, io, json, html as H
from PIL import Image, ImageOps, ImageEnhance
I='../foco-img/'
def img(p, w=1700, q=82, crop=None):
    im=Image.open(p).convert('L')
    if crop: im=ImageOps.fit(im,crop)
    im=ImageEnhance.Contrast(im).enhance(1.15); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=q)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
LOGO='data:image/png;base64,'+base64.b64encode(open('../cards/logo.png','rb').read()).decode()
CSS='''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>
@page{size:900px 1273px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{zoom:1.1509;font-family:Inter,sans-serif;color:#111;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.s{width:782px;height:1106px;position:relative;overflow:hidden;break-after:page;padding:104px 52px 70px;background:#fff}.c4{grid-template-columns:1fr 1fr!important}
.hd{position:absolute;left:52px;right:52px;top:30px;height:44px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #111;padding-bottom:10px}
.hd img{height:34px}.hd span{font-family:'IBM Plex Mono';font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#444}
.ft{position:absolute;left:52px;right:52px;bottom:24px;display:flex;justify-content:space-between;font-size:10.5px;color:#777;border-top:1px solid #ddd;padding-top:8px}
h1,h2,h3{font-family:'Source Serif 4',Georgia,serif;font-weight:600;letter-spacing:-.01em}
h2{font-size:36px;line-height:1.12;max-width:1000px}h3{font-size:20px;line-height:1.2}
.k{font-family:'IBM Plex Mono';font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#555}
.lead{font-size:16px;line-height:1.55;color:#333;max-width:900px;margin-top:12px}
p{font-size:13.5px;line-height:1.55}.g{color:#666}
.row{display:grid;gap:28px}.c2{grid-template-columns:1fr 1fr}.c3{grid-template-columns:repeat(3,1fr)}.c4{grid-template-columns:repeat(4,1fr)}
.box{border-top:2px solid #111;padding-top:12px}.box.l{border-top:1px solid #bbb}
.fill{background:#F2F2F0;padding:16px 18px}
.big{font-family:'Source Serif 4';font-weight:600;font-size:46px;line-height:1;letter-spacing:-.02em}
table{width:100%;border-collapse:collapse;font-size:12.5px}th{font-family:'IBM Plex Mono';font-weight:500;font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#555;text-align:left;border-bottom:1.5px solid #111;padding:7px 8px}
td{padding:8px;border-bottom:1px solid #ddd;vertical-align:top;line-height:1.4}
ul.b{list-style:none}ul.b li{font-size:13.5px;line-height:1.5;padding:5px 0 5px 16px;border-bottom:1px solid #e6e6e6;position:relative}ul.b li:before{content:"";position:absolute;left:0;top:13px;width:7px;height:1.5px;background:#111}
.ph{background-size:cover;background-position:center;position:relative}
.cap{font-size:10.5px;color:#666;margin-top:6px;font-family:'IBM Plex Mono'}
.news{border:1px solid #111;padding:18px 20px;height:100%}.news .v{font-family:'IBM Plex Mono';font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:#555}
.news h3{font-size:21px;margin-top:10px;line-height:1.25}
.scr{border:1.5px solid #111;background:#fff}.scr .bar{height:24px;border-bottom:1px solid #111;display:flex;align-items:center;gap:5px;padding:0 9px;font-size:10px;color:#555}.scr .bar i{width:8px;height:8px;border:1px solid #111;border-radius:50%;display:block}
.w{border:1px solid #bbb;padding:8px 10px;font-size:11px;line-height:1.4}.w b{font-weight:600}
.phone{width:205px;height:440px;border:2px solid #111;border-radius:30px;padding:14px 12px;background:#fff}
.num{font-family:'IBM Plex Mono';font-size:12px;color:#777}
</style>'''
P=[]; N=[0]; SEC=['']
def pg(inner, src=''):
    N[0]+=1
    P.append(f'<section class="s"><div class="hd"><img src="{LOGO}" alt="DigitalGov"><span>{SEC[0]}</span></div>{inner}<div class="ft"><span>{("Fonte: "+src) if src else "Estudo Amazonas 2026 · Documento de trabalho"}</span><span>{N[0]:02d}</span></div></section>')
def div(n, t, sub):
    SEC[0]=t; N[0]+=1
    P.append(f'<section class="s" style="padding:0"><div style="position:absolute;left:52px;top:48px"><img src="{LOGO}" style="height:44px"></div><div style="position:absolute;left:72px;top:360px;right:52px;border-top:2px solid #111;padding-top:24px;display:grid;grid-template-columns:150px 1fr"><p class="big" style="font-size:96px">{n}</p><div><h1 style="font-size:56px;line-height:1.05">{t}</h1><p class="lead">{sub}</p></div></div><div class="ft"><span>Estudo Amazonas 2026</span><span>{N[0]:02d}</span></div></section>')
def kpi(n,l): return f'<div class="box"><p class="big">{n}</p><p style="margin-top:10px">{l}</p></div>'
def bars(items, mx, unit='', w=520):
    return ''.join(f'<div style="display:grid;grid-template-columns:180px 1fr 70px;gap:12px;align-items:center;margin-top:12px"><span style="font-size:13px">{l}</span><div style="height:22px;background:#EDEDEB"><div style="height:100%;width:{v/mx*100:.1f}%;background:{c}"></div></div><b style="text-align:right;font-family:\'Source Serif 4\';font-size:18px">{f(v)}{unit}</b></div>' for l,v,c in items)
def f(v): return (f'{v:,.0f}' if float(v).is_integer() else f'{v:,.2f}').replace(',','X').replace('.',',').replace('X','.')

# ---------- CAPA
N[0]+=1
P.append(f'''<section class="s" style="padding:0"><div class="ph" style="position:absolute;left:0;right:0;bottom:0;height:480px;background-image:url({img(I+"amazonia.jpg")})"></div>
<div style="position:absolute;left:52px;top:56px"><img src="{LOGO}" style="height:60px"></div>
<div style="position:absolute;left:52px;top:170px;right:52px"><p class="k">Estudo técnico e de mercado · Dezembro de 2026</p>
<h1 style="font-size:64px;line-height:1.02;margin-top:18px">Amazonas 2026</h1>
<p style="font-family:'Source Serif 4';font-size:26px;line-height:1.3;margin-top:14px;color:#333">Diagnóstico territorial, ambiental e de governo digital, com proposta de plataforma integrada para o estado e os 62 municípios</p>
<div style="border-top:1px solid #111;margin-top:34px;padding-top:12px;display:flex;gap:40px"><p class="g" style="font-size:12px">Elaborado por<br><b style="color:#111">DigitalGov</b></p><p class="g" style="font-size:12px">Versão<br><b style="color:#111">1.0 · 04/12/2026</b></p><p class="g" style="font-size:12px">Classificação<br><b style="color:#111">Documento de trabalho</b></p></div></div>
<p style="position:absolute;right:16px;bottom:12px;font-family:'IBM Plex Mono';font-size:9.5px;color:#fff;background:rgba(0,0,0,.55);padding:3px 6px">Imagem: Amazônia, satélite NOAA-20 / NASA Worldview</p></section>''')

# ---------- SUMÁRIO
SEC[0]='Sumário'
toc=[("01","Contexto do estado","04"),("02","O que dizem as reportagens","08"),("03","Diagnóstico 2026: fogo, floresta, rios e saúde","12"),("04","Mercado público e compradores","23"),("05","A plataforma Amazonas Digital","29"),("06","Módulos da plataforma","33"),("07","Protótipos de tela","47"),("08","Arquitetura, segurança e governança","52"),("09","Implantação, investimento e resultados","57"),("10","Fontes","65")]
pg(f'''<h2>Sumário</h2><div style="margin-top:26px;columns:2;column-gap:60px">{"".join(f'<div style="display:grid;grid-template-columns:50px 1fr 40px;border-bottom:1px solid #ddd;padding:11px 0;break-inside:avoid"><span class="num">{a}</span><span style="font-family:\'Source Serif 4\';font-size:19px">{b}</span><span class="num" style="text-align:right">{c}</span></div>' for a,b,c in toc)}</div>''')

# ---------- SUMÁRIO EXECUTIVO
pg(f'''<p class="k">Sumário executivo</p><h2 style="margin-top:8px">2026 mostrou que o Amazonas precisa de informação em tempo real, que funcione também onde não há internet</h2>
<div class="row c3" style="margin-top:26px">
<div class="box"><h3>O problema</h3><p style="margin-top:8px">Focos de calor quase quadruplicaram em setembro, a fumaça fechou escolas em Manaus e o Rio Madeira chegou a 2,46 m. Os dados existem, mas estão espalhados e não chegam a quem decide no município.</p></div>
<div class="box"><h3>A proposta</h3><p style="margin-top:8px">Uma plataforma única, <b>Amazonas Digital</b>, com 12 módulos: alertas de fogo e fumaça, rios, saúde, desmatamento, arquivo digital, IA, serviços ao cidadão e um observatório para o governo. Funciona offline e sincroniza quando há sinal.</p></div>
<div class="box"><h3>O caminho</h3><p style="margin-top:8px">Implantação em 36 meses, começando por um piloto antes da seca de 2027. Investimento total estimado na ordem de R$ 600 milhões, dividido em componentes que podem ser contratados separadamente.</p></div></div>
<div class="fill" style="margin-top:26px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">
{"".join(f'<div><p class="big" style="font-size:34px">{a}</p><p style="font-size:12px;margin-top:6px">{b}</p></div>' for a,b in [("3.726","focos em set/2026, contra 942 em set/2025"),("525 km²","desmatados no ciclo 2026, 3º maior do bioma"),("2,46 m","Rio Madeira em Porto Velho, 17/10/2026"),("−29%","casos de malária, menor nível desde 2016")])}</div>''')

# ========== 01 CONTEXTO
div("01","Contexto do estado","O maior estado do país, com população concentrada na capital e municípios ligados quase só por rios.")
pg(f'''<h2>O Amazonas em números</h2><div class="row c4" style="margin-top:30px">{kpi("3,94 mi","habitantes no Censo 2022")}{kpi("62","municípios")}{kpi("1,56 mi km²","de área; o maior estado do Brasil")}{kpi("R$ 161,8 bi","de PIB em 2023")}</div>
<div class="row c2" style="margin-top:36px"><div class="box l"><h3>Concentração na capital</h3><p style="margin-top:8px">Manaus reúne mais da metade da população e a maior parte da atividade econômica, puxada pelo Polo Industrial da Zona Franca. O interior depende de transferências públicas, pesca, agricultura familiar e extrativismo.</p></div>
<div class="box l"><h3>O que isso significa para tecnologia</h3><p style="margin-top:8px">Governo do estado e capital têm estrutura de TI; a maioria das prefeituras e câmaras do interior não. Soluções precisam ser simples de operar, baratas de manter e independentes de internet contínua.</p></div></div>''','IBGE, Censo Demográfico 2022 e Contas Regionais 2023')
pg(f'''<h2>Logística: o rio é a estrada</h2><p class="lead">Na maior parte do estado não há ligação rodoviária com a capital. Pessoas, combustível, alimentos, medicamentos, urnas e documentos viajam de barco ou avião.</p>
<div class="row c3" style="margin-top:30px">
<div class="box"><h3>Rios principais</h3><p style="margin-top:8px">Negro, Solimões, Amazonas, Madeira, Purus, Juruá. O Madeira é a hidrovia de grãos e combustível entre Porto Velho e Itacoatiara.</p></div>
<div class="box"><h3>Sazonalidade</h3><p style="margin-top:8px">Cheia no primeiro semestre e vazante de julho a novembro. Nas secas extremas de 2023 e 2024, comunidades ficaram isoladas e o rio Negro bateu recordes de mínima em Manaus.</p></div>
<div class="box"><h3>Conectividade</h3><p style="margin-top:8px">Sinal de celular restrito às sedes municipais e trechos de rio. Satélite resolve pontos, mas é caro. Sistemas offline com sincronização são condição de projeto, não diferencial.</p></div></div>
<div class="fill" style="margin-top:30px"><p><b>Consequência para o projeto:</b> toda funcionalidade crítica (registro de saúde, alerta, protocolo, digitalização) deve funcionar no aparelho sem conexão e enviar os dados quando a conexão voltar.</p></div>''','Serviço Geológico do Brasil; Ministério de Portos e Aeroportos')
pg(f'''<div style="display:grid;grid-template-columns:1fr 1.25fr;gap:40px"><div><h2>Quem é o cliente público no Amazonas</h2><p class="lead">O mercado é formado por quatro níveis de compradores, com capacidades diferentes.</p></div>
<table><tr><th>Nível</th><th>Quem</th><th>Capacidade de TI</th></tr>
<tr><td><b>Estado</b></td><td>Secretarias, PRODAM, FVS-RCP, SEMA, IPAAM, Defesa Civil, AADESAM</td><td>Alta. Contratos grandes, equipe técnica própria</td></tr>
<tr><td><b>Capital</b></td><td>Prefeitura e Câmara de Manaus, autarquias</td><td>Média a alta</td></tr>
<tr><td><b>Interior</b></td><td>61 prefeituras, 62 câmaras, institutos de previdência, consórcios</td><td>Baixa. Dependem de fornecedor</td></tr>
<tr><td><b>Federal no AM</b></td><td>UFAM, IFAM, DNIT, Exército, Ibama, ICMBio, Funai</td><td>Média. Compras via PNCP</td></tr></table></div>''','Levantamento DigitalGov; PNCP')

# ========== 02 REPORTAGENS
div("02","O que dizem as reportagens","Manchetes de 2026 sobre fogo, fumaça, rios, floresta e saúde no Amazonas.")
news=[("ClimaInfo · 23/09/2026","Fumaça em Manaus atinge pior nível do ano após recorde de calor na cidade","Os índices de poluição passaram do limite da escala do sistema SELVA, da Universidade do Estado do Amazonas."),
("InfoAmazonia · 19/10/2026","Fogo se aproxima de Manaus em 2026 e MMA suspeita de queimadas intencionais","Foram 1.920 focos num raio de 300 km da capital em setembro, o maior número desde 2021."),
("Vocativo · 08/10/2026","Amazonas dobra focos de queimada em 2026 e Manaus lidera poluição entre capitais","O estado somou 6.901 focos até 8 de outubro, contra 4.545 em todo o ano anterior."),
("Portal Amazônia · 2026","Rio Madeira vira “deserto” de areia e Porto Velho entra em estado de emergência","Mais de 22 mil pessoas afetadas; bancos de areia e restrição de navegação."),
("Portal Amazônia · 2026","Amazonas segue entre estados que mais desmatam, apesar da queda histórica na Amazônia","O estado teve 525 km² no PRODES 2026 e ficou em 3º lugar no bioma."),
("Correio da Manhã · 11/2026","AM tem menor número de casos de malária desde 2016","38.149 casos de janeiro a outubro, queda de 29% sobre 2025.")]
for k in (0,3):
    pg(f'''<h2>Reportagens 2026 {"(1/2)" if k==0 else "(2/2)"}</h2><div class="row c3" style="margin-top:28px;height:400px">{"".join(f'<div class="news"><p class="v">{v}</p><h3>{H.escape(h)}</h3><p class="g" style="margin-top:12px">{p}</p></div>' for v,h,p in news[k:k+3])}</div>''', ', '.join(n[0].split(' ·')[0] for n in news[k:k+3]))
pg(f'''<h2>Leitura das reportagens</h2><div class="row c2" style="margin-top:26px"><ul class="b">
<li>A fumaça deixou de ser problema “do sul do estado” e chegou à capital, com escolas fechadas.</li>
<li>O Ministério do Meio Ambiente suspeita de queimadas intencionais perto de Manaus.</li>
<li>O Ministério Público de Contas pediu investigação das ações do estado contra o fogo.</li>
<li>A seca do Madeira afetou abastecimento e transporte entre Rondônia e o Amazonas.</li></ul>
<ul class="b"><li>O desmatamento caiu, mas o Amazonas segue entre os três maiores do bioma.</li>
<li>A maior parte dos focos ocorre em imóveis do Cadastro Ambiental Rural, o que permite responsabilização.</li>
<li>Na saúde, a queda da malária mostra que ação focada e remédio novo funcionam.</li>
<li><b>Em comum:</b> faltou informação rápida, compartilhada e que chegue ao município.</li></ul></div>''','ClimaInfo, InfoAmazonia, Vocativo, Portal Amazônia, Amazonas Atual, Correio da Manhã')

# ========== 03 DIAGNÓSTICO
div("03","Diagnóstico 2026","Fogo e fumaça, desmatamento, seca dos rios e saúde: os números do ano.")
pg(f'''<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:44px"><div><h2>Fogo: quase quatro vezes mais focos em setembro</h2>
<div style="margin-top:26px"><p class="k">Focos de calor no Amazonas, mês de setembro</p>{bars([("Setembro de 2025",942,"#9a9a9a"),("Setembro de 2026",3726,"#111")],3726)}</div>
<div style="margin-top:26px"><p class="k">Focos no ano</p>{bars([("2025 (ano inteiro)",4545,"#9a9a9a"),("2026 (até 8/10)",6901,"#111")],6901)}</div></div>
<div class="row" style="gap:22px">{kpi("25%","dos focos do estado na Região Metropolitana de Manaus, quase o dobro de 2025")}{kpi("1.920","focos num raio de 300 km de Manaus em setembro, maior número desde 2021")}</div></div>''','INPE/BDQueimadas via InfoAmazonia e Vocativo')
pg(f'''<h2>Fumaça em Manaus: cronologia</h2><div style="margin-top:34px;position:relative"><div style="position:absolute;left:0;right:0;top:9px;border-top:1.5px solid #111"></div>
<div class="row c4">{"".join(f'<div><div style="width:18px;height:18px;border-radius:50%;background:{"#111" if i!=1 else "#fff"};border:2px solid #111;position:relative"></div><p class="k" style="margin-top:14px">{d}</p><h3 style="margin-top:6px">{t}</h3><p style="margin-top:6px">{x}</p></div>' for i,(d,t,x) in enumerate([("Setembro","Fogo cerca a capital","1.920 focos num raio de 300 km. Recorde de calor na cidade."),("23 de setembro","Escala estourada","A medição de qualidade do ar do sistema SELVA/UEA ultrapassa o limite."),("9 de outubro","Escolas fechadas","Manaus registra o pior ar entre as capitais; aulas suspensas na rede municipal."),("Outubro","Pedido de investigação","O Ministério Público de Contas cobra ações do governo do estado.")]))}</div></div>
<div class="fill" style="margin-top:44px"><p><b>Lacuna identificada:</b> não havia um sistema que cruzasse focos, vento e qualidade do ar por bairro para avisar escolas e unidades de saúde com antecedência.</p></div>''','ClimaInfo; Vocativo; O Cafezinho; InfoAmazonia')
pg(f'''<div style="display:grid;grid-template-columns:1.7fr 1fr;gap:34px;height:540px"><div><div class="ph" style="height:480px;background-image:url({img(I+"pluma.jpg")})"></div><p class="cap">Imagem de satélite real · 24/08/2024 · sul do Amazonas (Lábrea e Canutama) · MODIS Aqua, NASA Worldview</p></div>
<div><h2 style="font-size:30px">O que o satélite mostra</h2><p class="lead" style="font-size:14.5px">As plumas de fumaça nascem no sul do estado, ao longo das rodovias BR-319 e BR-230, e são levadas pelo vento para o centro e o norte, chegando a Manaus.</p>
<ul class="b" style="margin-top:16px"><li>Os satélites detectam focos várias vezes ao dia</li><li>Os dados são públicos e gratuitos (INPE e NASA)</li><li>O que falta é transformar o dado em alerta para o município</li></ul></div></div>''','NASA Worldview')
pg(f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:34px"><div><div class="ph" style="height:250px;background-image:url({img(I+"fumaca24.jpg",1200)})"></div><p class="cap">10/09/2024 · fumaça cobrindo a região</p><div class="ph" style="height:250px;margin-top:12px;background-image:url({img(I+"fumaca25.jpg",1200)})"></div><p class="cap">10/09/2025 · mesma área e data, um ano depois</p></div>
<div><h2 style="font-size:30px">Antes e depois na mesma data</h2><p class="lead" style="font-size:14.5px">A comparação por imagem permite mostrar a gestores e à população, sem linguagem técnica, como a situação mudou. É um recurso previsto no módulo Observatório.</p></div></div>''','NASA Worldview, VIIRS/MODIS')
pg(f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:44px"><div><h2>Desmatamento: caiu, mas segue alto</h2>
<div class="row c2" style="margin-top:24px">{kpi("525 km²","desmatados no Amazonas de ago/2025 a jul/2026")}{kpi("−46%","em relação ao ciclo anterior, de 979 km²")}</div>
<p class="lead" style="font-size:14.5px">O PRODES 2026 registrou 3.335 km² em toda a Amazônia, o menor valor da série. O Amazonas respondeu por 15,7% do total.</p></div>
<div><p class="k">PRODES 2026 · estimativa por estado</p><table style="margin-top:8px"><tr><th>Estado</th><th>km²</th><th>Participação</th></tr><tr><td>Pará</td><td>1.130</td><td>33,9%</td></tr><tr><td>Mato Grosso</td><td>849</td><td>25,5%</td></tr><tr><td><b>Amazonas</b></td><td><b>525</b></td><td><b>15,7%</b></td></tr><tr><td>Demais estados</td><td>831</td><td>24,9%</td></tr><tr><td><b>Total</b></td><td><b>3.335</b></td><td><b>100%</b></td></tr></table></div></div>''','INPE, PRODES 2026, estimativa de 16/10/2026')
pg(f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:44px"><div><h2>Onde o desmatamento se concentra</h2><p class="lead" style="font-size:14.5px">Poucos municípios do sul do estado concentram a maior parte dos alertas. Isso permite uma ação focada, com custo menor e resultado mensurável.</p>
<div class="fill" style="margin-top:20px"><p>O Amazonas concentra 18% das áreas sob risco de desmatamento previstas para 2026 pela ferramenta PrevisIA, do Imazon.</p></div></div>
<div><p class="k">Alertas de desmatamento · 2025</p>{bars([("Apuí",543,"#111"),("Lábrea",334,"#444"),("Boca do Acre",232,"#777")],543)}
<p class="k" style="margin-top:28px">Área desmatada (hectares)</p>{bars([("Apuí",18500,"#111"),("Lábrea",12200,"#444"),("Novo Aripuanã",6400,"#777")],18500)}</div></div>''','Portal Amazônia; Imazon/PrevisIA')
madeira=''.join(f'<rect x="{80+k*120}" y="{260-v*50}" width="74" height="{v*50}" fill="{c}"/><text x="{117+k*120}" y="{250-v*50}" font-size="17" text-anchor="middle" font-family="Source Serif 4" font-weight="600">{str(v).replace(".",",")} m</text><text x="{117+k*120}" y="282" font-size="12" fill="#555" text-anchor="middle" font-family="Inter">{l}</text>' for k,(v,l,c) in enumerate([(4.20,"ago/2026","#999"),(3.07,"30/set","#666"),(2.46,"17/out","#111"),(3.93,"média de out.","#d0d0d0")]))
pg(f'''<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:44px"><div><h2>Rio Madeira: a hidrovia secou</h2><p class="lead" style="font-size:14.5px">O Madeira liga Porto Velho a Itacoatiara e abastece o Amazonas com combustível, alimentos e cargas. Em 2026 o nível ficou bem abaixo da média, com bancos de areia e pedras expostas.</p>
<div class="row c2" style="margin-top:20px">{kpi("22 mil+","pessoas afetadas em Porto Velho")}{kpi("Nível II","decreto de emergência por desastre")}</div></div>
<div><p class="k">Nível do Rio Madeira em Porto Velho</p><svg viewBox="0 0 580 300" style="width:100%;margin-top:10px"><line x1="50" y1="260" x2="570" y2="260" stroke="#111"/><line x1="50" y1="60" x2="570" y2="60" stroke="#111" stroke-dasharray="5 5"/><text x="54" y="52" font-size="11" text-anchor="start" font-family="IBM Plex Mono">abaixo de 4 m: restrição à navegação</text>{madeira}</svg>
<p class="g" style="font-size:11px">Valores citados por Defesa Civil, Ministério de Portos e imprensa. O boletim do SGB de 29/09 registra 3,86 m; os números variam por estação e horário.</p></div></div>''','Portal Amazônia; Portal BE News; Ministério de Portos e Aeroportos; SGB')
pg(f'''<h2>Seca dos rios: um problema que se repete</h2><div class="row c3" style="margin-top:28px">
<div class="box"><p class="k">2023</p><h3 style="margin-top:6px">Seca histórica</h3><p style="margin-top:8px">O rio Negro em Manaus chegou a 13,59 m, então o menor nível já registrado. Comunidades isoladas e mortandade de botos no lago de Tefé.</p></div>
<div class="box"><p class="k">2024</p><h3 style="margin-top:6px">Novo recorde</h3><p style="margin-top:8px">O rio Negro baixou ainda mais, para 12,11 m em outubro. Municípios decretaram emergência e o abastecimento por barco foi interrompido.</p></div>
<div class="box"><p class="k">2026</p><h3 style="margin-top:6px">Madeira em colapso</h3><p style="margin-top:8px">O Negro ficou perto do normal em Manaus (22,95 m em 08/09), mas o Madeira caiu a 2,46 m, afetando a principal rota de carga do sul do estado.</p></div></div>
<div class="fill" style="margin-top:30px"><p><b>Lacuna identificada:</b> barqueiros, prefeituras e Defesa Civil não têm um canal único com nível do rio, previsão e trechos perigosos. A informação está nos sites da ANA e do SGB, mas não chega ao celular de quem navega.</p></div>''','SGB; Porto de Manaus; Portal Amazônia')
pg(f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:44px"><div><h2>Malária: o Amazonas está vencendo</h2>
<div class="row c3" style="margin-top:24px;gap:18px">{kpi("38.149","casos de jan a out de 2026")}{kpi("−29%","sobre o mesmo período de 2025")}{kpi("2016","último ano com tão poucos casos")}</div></div>
<div><div class="box l"><h3>O que funcionou</h3><p style="margin-top:8px">A tafenoquina, remédio de dose única contra a malária vivax, já é usada em 33 municípios para adultos e em 27 para crianças. A teleconsulta do Saúde AM Digital chegou aos 62 municípios.</p></div>
<div class="box l" style="margin-top:20px"><h3>O desafio que resta</h3><p style="margin-top:8px">Os casos restantes estão em garimpos, aldeias e comunidades ribeirinhas, sem internet. Encontrar, testar e acompanhar o tratamento nesses locais exige registro offline e mapa atualizado.</p></div></div></div>''','FVS-RCP via Correio da Manhã (nov/2026); Governo do Amazonas')
pg(f'''<h2>Síntese do diagnóstico</h2><table style="margin-top:22px"><tr><th style="width:16%">Tema</th><th style="width:30%">Situação em 2026</th><th style="width:30%">Lacuna de informação</th><th>Prioridade</th></tr>
<tr><td><b>Fogo e fumaça</b></td><td>3.726 focos em setembro; escolas fechadas em Manaus</td><td>Alerta por bairro e aviso a escolas e unidades de saúde</td><td>Muito alta</td></tr>
<tr><td><b>Rios e seca</b></td><td>Madeira a 2,46 m; emergência em Porto Velho</td><td>Nível, previsão e trechos perigosos no celular</td><td>Muito alta</td></tr>
<tr><td><b>Desmatamento</b></td><td>525 km²; concentrado em poucos municípios</td><td>Cruzamento de alertas com CAR e fiscalização municipal</td><td>Alta</td></tr>
<tr><td><b>Saúde</b></td><td>Malária em queda; teleconsulta nos 62 municípios</td><td>Registro offline e acompanhamento de tratamento</td><td>Alta</td></tr>
<tr><td><b>Gestão pública</b></td><td>Papel ainda predominante no interior</td><td>Arquivo digital, protocolo e transparência</td><td>Alta e contínua</td></tr>
<tr><td><b>Decisão</b></td><td>Dados em sistemas separados</td><td>Painel único para governador e prefeitos</td><td>Alta</td></tr></table>''')

# ========== 04 MERCADO
div("04","Mercado público e compradores","Quem já compra tecnologia no Amazonas, o que está aberto agora e quais sinais indicam demanda.")
pg(f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:44px"><div><h2>Sinais do governo do estado</h2><p class="lead" style="font-size:14.5px">O governo do Amazonas está investindo em plataformas digitais e inteligência artificial.</p></div>
<ul class="b"><li><b>PRODAM, fevereiro de 2026:</b> contratação de plataforma no-code para desenvolvimento de aplicativos, R$ 46.863.500,00, por inexigibilidade, vigente até 09/02/2027.</li>
<li><b>PRODAM, dezembro de 2026:</b> licitação de licenças de modelos de linguagem (IA), propostas até 10/12.</li>
<li><b>AADESAM:</b> registro de preços para soluções de IA, propostas até 16/12, e contratação de infraestrutura de TIC até 15/12.</li>
<li><b>Saúde AM Digital:</b> teleconsulta implantada nos 62 municípios.</li></ul></div>''','Diário Oficial do Amazonas; PRODAM; PNCP')
ab=json.load(open('../am-dl/am_abertas.json')); ab=[a for a in ab if 'BARREIRINHA' not in a['orgao']]
nm={'AGENCIA AMAZONENSE DE DESENVOLVIMENTO ECONOMICO, SOCIAL E AMBIENTAL - AADESAM':'AADESAM','PRODAM PROCESSAMENTO DE DADOS AMAZONAS S A':'PRODAM','MUNICIPIO DE MANICORE':'Prefeitura de Manicoré','INSTITUTO DE PREVIDENCIA DO MUNICIPIO DE COARI/AM':'Coari Previdência'}
rows=''.join(f'<tr><td><b>{nm.get(a["orgao"],a["orgao"].title())}</b><br><span class="g">{a["cidade"]}</span></td><td>{H.escape((a["obj"] or "").replace("[LICITANET] - ","").replace("[Portal de Compras Públicas] - ","")[:170].capitalize())}…</td><td>{a["fim"][8:10]}/{a["fim"][5:7]}/2026</td><td>{("R$ "+f(a["valor"])) if a["valor"] else "Sigiloso"}</td></tr>' for a in sorted(ab,key=lambda x:x['fim']))
pg(f'''<h2>Licitações de tecnologia abertas no Amazonas</h2><table style="margin-top:20px"><tr><th style="width:18%">Órgão</th><th>Objeto</th><th style="width:11%">Prazo</th><th style="width:12%">Valor</th></tr>{rows}</table>''','PNCP, consulta de 04/12/2026')
pg(f'''<div style="display:grid;grid-template-columns:1fr 1.2fr;gap:44px"><div><h2>Quem já comprou gestão documental</h2><p class="lead" style="font-size:14.5px">Órgãos no Amazonas que publicaram no PNCP compras de digitalização ou gestão eletrônica de documentos. São a base natural para o módulo de arquivo digital.</p></div>
<table><tr><th>Órgão</th><th>Tipo de compra</th></tr><tr><td>ADAF · Agência de Defesa Agropecuária</td><td>Gestão documental (3 processos)</td></tr><tr><td>Câmara Municipal de Envira</td><td>Digitalização</td></tr><tr><td>Câmara Municipal de Barreirinha</td><td>Digitalização</td></tr><tr><td>Secretaria Municipal de Governo de Manaus</td><td>Sistema SEI</td></tr><tr><td>DNIT · Superintendência no AM</td><td>Gestão documental</td></tr><tr><td>12ª Região Militar</td><td>Digitalização</td></tr><tr><td>UFAM</td><td>Capacitação em preservação digital</td></tr></table></div>''','PNCP')
pg(f'''<h2>Tamanho do mercado endereçável</h2><p class="lead">Estimativa de unidades compradoras para os módulos da plataforma.</p>
<div class="row c4" style="margin-top:28px">{kpi("1","governo estadual, com mais de 20 secretarias e órgãos")}{kpi("62","prefeituras")}{kpi("62","câmaras municipais")}{kpi("60+","autarquias, institutos de previdência, consórcios e órgãos federais")}</div>
<div class="fill" style="margin-top:30px"><p><b>Modelo de escala:</b> o estado contrata a plataforma central e uma ata de registro de preços permite que prefeituras e câmaras adiram aos módulos de que precisam, sem novo processo licitatório completo.</p></div>''','IBGE; PNCP; levantamento DigitalGov')
pg(f'''<h2>Formas de contratação possíveis</h2><table style="margin-top:20px"><tr><th style="width:24%">Instrumento</th><th>Como funciona</th><th style="width:28%">Indicado para</th></tr>
<tr><td><b>Pregão eletrônico</b></td><td>Licitação por menor preço ou técnica e preço, pela Lei 14.133/2021</td><td>Componentes de software e serviços</td></tr>
<tr><td><b>Ata de registro de preços</b></td><td>O estado registra preços e prefeituras aderem conforme a necessidade</td><td>Expansão para os 62 municípios</td></tr>
<tr><td><b>Consórcio público</b></td><td>Municípios se unem para comprar e operar juntos</td><td>Arquivo digital e serviços municipais</td></tr>
<tr><td><b>Convênios e transferências</b></td><td>Recursos federais para saúde, Defesa Civil e meio ambiente</td><td>Módulos de saúde, rios e fogo</td></tr>
<tr><td><b>Fundos e financiamento</b></td><td>Fundo Amazônia, bancos de fomento e organismos multilaterais, sujeitos a aprovação</td><td>Projeto completo de longo prazo</td></tr></table>
<p class="g" style="margin-top:14px;font-size:12px">Cada instrumento precisa ser validado com a assessoria jurídica e a área de compras do órgão contratante.</p>''')

# ========== 05 PLATAFORMA
div("05","A plataforma Amazonas Digital","Uma base única de dados e serviços, com módulos que atendem estado, municípios e cidadãos.")
layers=[("Canais","Painel web · App do agente (offline) · App do cidadão · WhatsApp e SMS · Portal de transparência"),
("Módulos","Fogo e fumaça · Rios · Saúde · Floresta · Arquivo digital · IA · Protocolo · Arrecadação · Educação · Defesa Civil · Observatório"),
("Serviços comuns","Cadastro único · Mapas · Alertas · Assinatura digital · Fluxos de trabalho · Sincronização offline"),
("Dados","Lago de dados do estado · Integração com INPE, ANA, SGB, CAR, DATASUS, IBGE, PNCP"),
("Infraestrutura","Nuvem com data center no Brasil · Backup · Segurança · Monitoramento 24 h")]
pg(f'''<div style="display:grid;grid-template-columns:1fr 1.7fr;gap:40px"><div><h2>Visão geral em camadas</h2><p class="lead" style="font-size:14.5px">Os módulos compartilham cadastro, mapa, alertas e arquivo. O município contrata o que precisa, e tudo conversa entre si.</p></div>
<div>{"".join(f'<div style="display:grid;grid-template-columns:150px 1fr;border:1.5px solid #111;margin-top:{0 if i==0 else -1.5}px;background:{"#111" if i==1 else "#fff"};color:{"#fff" if i==1 else "#111"}"><div style="padding:16px 14px;border-right:1.5px solid {"#fff" if i==1 else "#111"};font-weight:700;font-size:14px">{a}</div><div style="padding:16px 14px;font-size:13px;line-height:1.5">{b}</div></div>' for i,(a,b) in enumerate(layers))}</div></div>''')
pg(f'''<h2>Princípios de projeto</h2><div class="row c3" style="margin-top:26px;row-gap:30px">{"".join(f'<div class="box"><p class="num">{i+1:02d}</p><h3 style="margin-top:4px">{a}</h3><p style="margin-top:8px">{b}</p></div>' for i,(a,b) in enumerate([("Funciona sem internet","Registro e consulta no aparelho; envio automático quando houver sinal."),("Linguagem simples","Telas feitas para agente de saúde, barqueiro e servidor do interior."),("Dado público aberto","Uso de dados gratuitos do INPE, ANA, SGB, IBGE e DATASUS."),("Um cadastro só","Cidadão, imóvel e comunidade cadastrados uma vez e usados por todos os módulos."),("Segurança e LGPD","Criptografia, controle de acesso e registro de quem viu cada dado."),("Contratação por módulo","Cada componente pode ser comprado, implantado e medido separadamente.")]))}</div>''')
pg(f'''<h2>Para quem a plataforma trabalha</h2><table style="margin-top:20px"><tr><th style="width:22%">Usuário</th><th>O que ganha</th><th style="width:28%">Canal principal</th></tr>
<tr><td><b>Governador e secretários</b></td><td>Visão do estado em uma tela, com alertas e indicadores</td><td>Observatório (web e tablet)</td></tr>
<tr><td><b>Prefeitos e secretários municipais</b></td><td>Situação do município, prazos, documentos e alertas</td><td>Painel municipal</td></tr>
<tr><td><b>Defesa Civil e bombeiros</b></td><td>Focos, rios e ocorrências com responsável</td><td>Painel e app</td></tr>
<tr><td><b>Agentes de saúde e endemias</b></td><td>Registro de testes e tratamentos sem internet</td><td>App offline</td></tr>
<tr><td><b>Servidores administrativos</b></td><td>Arquivo digital, protocolo e assinatura</td><td>Web</td></tr>
<tr><td><b>Cidadãos e barqueiros</b></td><td>Alertas, nível do rio, serviços e protocolo</td><td>App, WhatsApp e SMS</td></tr></table>''')

# ========== 06 MÓDULOS
div("06","Módulos da plataforma","Doze módulos, cada um com problema, usuários, funções, integrações e indicadores.")
mods=[
("M01","Foco Amazonas","Fogo e qualidade do ar","A fumaça chegou a Manaus e fechou escolas sem aviso antecipado.","Defesa Civil, SEMA, bombeiros, secretarias de educação e saúde",
["Focos de satélite atualizados várias vezes ao dia","Previsão de deslocamento da fumaça com dados de vento","Qualidade do ar por bairro, com sensores de baixo custo","Aviso automático a escolas e unidades de saúde","Cada foco vira chamado com responsável e prazo"],"INPE/BDQueimadas, NASA FIRMS, sensores de ar, CAR","Tempo entre detecção e resposta; dias com aviso antecipado; focos atendidos"),
("M02","Rio Vivo","Rios e navegação","Barqueiros e prefeituras não recebem nível do rio nem aviso de trechos perigosos.","Defesa Civil, Capitania, barqueiros, prefeituras ribeirinhas, abastecimento",
["Nível dos rios em tempo real por estação","Previsão de cota para 15 e 30 dias","Mapa de bancos de areia e trechos críticos","Alerta por WhatsApp e SMS para quem navega","Planejamento de abastecimento de combustível e alimentos na seca"],"ANA (HidroWeb), SGB, Marinha, relatos de usuários","Comunidades avisadas antes do isolamento; acidentes; dias de abastecimento garantido"),
("M03","Malária Zero AM","Vigilância em saúde","Os casos restantes estão onde não há internet.","FVS-RCP, secretarias municipais de saúde, agentes de endemias",
["Registro de teste e tratamento offline","Acompanhamento diário da dose até a cura","Mapa de casos por comunidade","Estoque de medicamentos e testes por município","Envio automático ao sistema estadual"],"SIVEP-Malária, DATASUS, cadastro de comunidades","Tratamentos concluídos; tempo até diagnóstico; casos por 1.000 habitantes"),
("M04","Desmate Zero Municipal","Floresta e fiscalização","O desmatamento se concentra em poucos municípios que não têm estrutura de fiscalização.","Prefeituras do sul do AM, IPAAM, SEMA, Ministério Público",
["Alertas de desmatamento cruzados com CAR e embargos","Fila de fiscalização priorizada por risco","Registro de vistoria com foto e GPS offline","Relatório automático para órgãos de controle","Painel de metas por município"],"INPE DETER/PRODES, SICAR, Ibama, IPAAM","Área desmatada por município; alertas vistoriados; tempo de resposta"),
("M05","GED Ribeirinho","Arquivo digital","Prefeituras e câmaras do interior guardam processos em papel, sujeitos a perda e cheia.","Prefeituras, câmaras, institutos de previdência, secretarias",
["Digitalização no município com valor legal (Decreto 10.278/2020)","Busca em todo o texto dos documentos","Tabela de temporalidade e descarte seguro","Funciona offline e sincroniza com a nuvem","Assinatura digital e trilha de auditoria"],"ICP-Brasil, gov.br, sistemas de protocolo existentes","Documentos digitalizados; tempo de busca; papel eliminado"),
("M06","Assistente IA Gov","Inteligência artificial","Servidores gastam horas lendo e redigindo documentos repetitivos.","Secretarias, procuradorias, controladorias, câmaras",
["Resumo de processos e contratos","Minutas de ofícios, pareceres e termos","Respostas citando o documento de origem","Busca por perguntas em linguagem comum","Uso restrito aos documentos do órgão, com registro de uso"],"Arquivo digital (M05), legislação estadual, modelos de linguagem contratados","Horas economizadas; prazo médio de processos; satisfação dos servidores"),
("M07","Protocolo Cidadão","Serviços ao cidadão","No interior o cidadão viaja até a sede para abrir um pedido simples.","Cidadãos, prefeituras, câmaras",
["Abertura de pedidos pelo celular ou WhatsApp","Acompanhamento do andamento","Pedidos de acesso à informação (LAI)","Atendimento assistido em pontos comunitários","Integração com o arquivo digital"],"gov.br (login), M05","Pedidos digitais; tempo de resposta; deslocamentos evitados"),
("M08","Arrecadação Municipal","Receita própria","Municípios arrecadam pouco IPTU e ISS por falta de cadastro atualizado.","Secretarias municipais de finanças",
["Cadastro imobiliário com imagem de satélite e drone","Emissão de guias e pagamento por PIX","Nota fiscal de serviço eletrônica","Painel de inadimplência","Cruzamento com dados do estado"],"Receita Estadual, cartórios, PIX","Receita própria por habitante; imóveis cadastrados; inadimplência"),
("M09","Escola no Rio","Educação e transporte fluvial","O transporte escolar por barco é caro, difícil de fiscalizar e para na seca.","Secretarias de educação, Ministério Público, conselhos",
["Rotas de barco escolar com rastreamento","Frequência do aluno pelo celular do professor, offline","Alerta de rota afetada pela seca (integração M02)","Prestação de contas do transporte escolar","Comunicação com famílias"],"Censo Escolar, PNATE, M02","Dias letivos garantidos; frequência; custo por aluno transportado"),
("M10","Defesa Civil Integrada","Gestão de desastres","Cheias, secas e fogo exigem coordenação entre estado e municípios.","Defesa Civil estadual e municipais",
["Registro de ocorrências com foto e GPS","Cadastro de famílias afetadas e ajuda entregue","Decretos e relatórios para reconhecimento federal","Logística de cestas, água e combustível","Integração com M01 e M02"],"S2iD (federal), M01, M02, cadastro único","Tempo até atendimento; famílias assistidas; prazo para reconhecimento federal"),
("M11","Saúde Itinerante","Atendimento por barco","Barcos de saúde e ações itinerantes não têm agenda nem histórico integrados.","SES-AM, secretarias municipais, Saúde AM Digital",
["Agenda de viagens e comunidades atendidas","Prontuário simplificado offline","Encaminhamento para teleconsulta","Estoque a bordo","Indicadores por comunidade"],"e-SUS, Saúde AM Digital, M03","Pessoas atendidas; retornos; comunidades sem atendimento"),
("M12","Observatório Amazonas","Painel de decisão","Os dados estão em sistemas separados e chegam tarde a quem decide.","Governador, secretários, prefeitos, órgãos de controle",
["Indicadores de todos os módulos em uma tela","Mapas e comparação por imagem de satélite","Alertas para o gestor responsável","Relatórios mensais automáticos","Portal público de transparência"],"Todos os módulos, IBGE, PNCP","Uso pelos gestores; decisões registradas; dados publicados")]
pg(f'''<h2>Os 12 módulos</h2><div class="row c4" style="margin-top:22px;gap:0">{"".join(f'<div style="border-top:1px solid #111;border-right:{"1px solid #ddd" if i%4!=3 else "0"};padding:12px 14px 16px"><p class="num">{m[0]}</p><p style="font-family:\'Source Serif 4\';font-size:19px;font-weight:600;margin-top:4px">{m[1]}</p><p class="g" style="font-size:12px;margin-top:2px">{m[2]}</p></div>' for i,m in enumerate(mods))}</div>''')
for m in mods:
    cod,nome,area,prob,users,funcs,integ,ind=m
    pg(f'''<div style="display:grid;grid-template-columns:1fr 1.25fr;gap:44px"><div><p class="k">Módulo {cod} · {area}</p><h2 style="margin-top:6px;font-size:40px">{nome}</h2>
<div class="fill" style="margin-top:18px"><p class="k">Problema</p><p style="margin-top:6px;font-size:15px">{prob}</p></div>
<div class="box l" style="margin-top:18px"><p class="k">Usuários</p><p style="margin-top:6px">{users}</p></div>
<div class="box l" style="margin-top:14px"><p class="k">Dados e integrações</p><p style="margin-top:6px">{integ}</p></div></div>
<div><p class="k">Funcionalidades</p><ul class="b" style="margin-top:6px">{"".join(f"<li>{x}</li>" for x in funcs)}</ul>
<div class="box" style="margin-top:22px"><p class="k">Como medir o resultado</p><p style="margin-top:6px">{ind}</p></div></div></div>''')

# ========== 07 PROTÓTIPOS
div("07","Protótipos de tela","Esboços das telas principais. Os números exibidos são fictícios e servem apenas para ilustrar.")
dots=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>' for x,y,r in [(250,120,5),(270,140,4),(300,110,6),(330,160,4),(210,180,5),(360,130,3),(390,190,5),(280,200,4),(240,90,3),(420,150,4),(320,230,5),(180,140,4)])
pg(f'''<p class="k">Protótipo · M01 Foco Amazonas</p><h2 style="font-size:28px;margin-top:4px">Painel da Defesa Civil</h2>
<div class="scr" style="margin-top:14px"><div class="bar"><i></i><i></i><i></i><span style="margin-left:8px">amazonasdigital.am.gov.br/foco</span></div>
<div style="display:grid;grid-template-columns:1.6fr 1fr;gap:12px;padding:12px"><div style="border:1px solid #bbb;height:400px;position:relative"><svg viewBox="0 0 520 300" style="width:100%;height:100%"><path d="M0 210 C 120 190, 200 240, 330 205 S 470 170, 520 185" stroke="#999" stroke-width="12" fill="none"/><path d="M60 0 C 90 80, 150 140, 330 205" stroke="#bbb" stroke-width="7" fill="none"/>{dots}<rect x="324" y="199" width="12" height="12" fill="#fff" stroke="#111" stroke-width="2"/><text x="345" y="198" font-size="13" font-family="Inter" font-weight="700">Manaus</text><circle cx="300" cy="150" r="70" fill="none" stroke="#111" stroke-dasharray="4 4"/></svg><span style="position:absolute;left:10px;top:10px;background:#111;color:#fff;font-size:11px;padding:3px 8px">47 focos em 24 h · raio de 100 km</span></div>
<div style="display:grid;gap:8px;align-content:start"><div class="w"><span class="k" style="font-size:9.5px">Qualidade do ar · Manaus</span><p style="font-family:'Source Serif 4';font-size:30px;font-weight:600">Muito ruim</p><div style="height:8px;background:linear-gradient(90deg,#eee,#111)"></div></div>
{"".join(f'<div class="w" style="border-left:4px solid {c}"><b>{a}</b><br><span class="g">{b}</span></div>' for a,b,c in [("Emergência · Iranduba","Foco ativo há 26 h, a 3 km de escola","#111"),("Alerta · Careiro","Foco a 4 km de comunidade","#777"),("Aviso enviado","18 escolas: suspender atividades ao ar livre","#bbb"),("Chamado 2026-0912","Equipe de bombeiros a caminho · prazo 4 h","#bbb")])}</div></div></div>''')
def phone(t,b): return f'<div class="phone"><p class="num" style="font-size:10px">09:41</p><p style="font-weight:700;font-size:16px;margin-top:4px;border-bottom:1px solid #111;padding-bottom:8px">{t}</p><div style="margin-top:10px">{b}</div></div>'
rio='<p class="k" style="font-size:9.5px">Rio Madeira · Humaitá</p><p style="font-family:\'Source Serif 4\';font-size:42px;font-weight:600">3,12 m</p><p style="font-size:11.5px;font-weight:700">▼ 9 cm por dia · abaixo da média</p><svg viewBox="0 0 200 70" style="width:100%;margin-top:6px"><polyline points="0,8 30,16 60,23 90,31 120,40 150,48 180,57 200,64" fill="none" stroke="#111" stroke-width="2.5"/><line x1="0" y1="42" x2="200" y2="42" stroke="#111" stroke-dasharray="3 3"/></svg><div class="w" style="margin-top:8px;background:#111;color:#fff;border-color:#111"><b>Evitar navegação noturna</b> entre Humaitá e Manicoré. Banco de areia no km 112.</div><div class="w" style="margin-top:8px">Previsão: abaixo de 2,5 m em 12 dias</div>'
mal='<p class="k" style="font-size:9.5px">Sem internet · 6 registros a enviar</p><div class="w" style="margin-top:8px"><b>Comunidade São Raimundo</b><br>14 testados · 2 positivos</div><div class="w" style="margin-top:8px"><b>Paciente 0231</b><br>Tratamento: dia 3 de 7 ■■■□□□□</div><div class="w" style="margin-top:8px"><b>Paciente 0232</b><br>Dose única aplicada ✓</div><div style="background:#111;color:#fff;padding:10px;font-size:12px;margin-top:12px;text-align:center;font-weight:600">+ Registrar teste</div>'
esc='<p class="k" style="font-size:9.5px">Rota 04 · Lago do Limão</p><div class="w" style="margin-top:8px"><b>Barco escolar em trânsito</b><br>Chegada prevista 06:50</div><div class="w" style="margin-top:8px"><b>Frequência de hoje</b><br>23 de 26 alunos ✓</div><div class="w" style="margin-top:8px;background:#111;color:#fff;border-color:#111"><b>Atenção:</b> trecho raso no Paraná do Ramos. Rota alternativa sugerida.</div>'
pg(f'''<p class="k">Protótipos · M02, M03 e M09</p><h2 style="font-size:28px;margin-top:4px">Aplicativos de campo, que funcionam sem internet</h2>
<div style="display:flex;gap:14px;margin-top:30px;justify-content:center">{phone("Rio Vivo",rio)}{phone("Malária Zero AM",mal)}{phone("Escola no Rio",esc)}</div>''')
pg(f'''<p class="k">Protótipo · M05 GED Ribeirinho + M06 Assistente IA</p><h2 style="font-size:28px;margin-top:4px">Arquivo digital da prefeitura</h2>
<div class="scr" style="margin-top:14px"><div class="bar"><i></i><i></i><i></i><span style="margin-left:8px">ged · Prefeitura de Manicoré</span><span style="margin-left:auto;border:1px solid #111;padding:1px 7px">offline · 128 documentos aguardando envio</span></div>
<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;padding:12px"><div><div class="w" style="color:#666">Buscar: contrato de transporte escolar fluvial 2025</div>
{"".join(f'<div class="w" style="margin-top:8px"><b>{a}</b><br><span class="g">{b}</span></div>' for a,b in [("Contrato 014/2025 · Transporte escolar fluvial","Secretaria de Educação · 18 páginas · guarda: 10 anos"),("Aditivo 01 ao Contrato 014/2025","Secretaria de Educação · 4 páginas"),("Parecer jurídico 233/2025","Procuradoria · 6 páginas"),("Nota de empenho 2025NE00871","Finanças · 1 página"),("Ata da sessão de 12/03/2025","Câmara Municipal · 9 páginas")])}</div>
<div style="background:#111;color:#fff;padding:14px;font-size:12.5px;line-height:1.5"><p class="k" style="color:#bbb">Assistente IA Gov</p><p style="border:1px solid #555;padding:8px;margin-top:8px">Quando vence o contrato do transporte fluvial?</p><p style="margin-top:10px">O contrato 014/2025 vence em <b>31/01/2027</b>, já considerando o aditivo 01. O valor atualizado é de R$ 1,2 milhão.</p><p style="font-size:10.5px;color:#aaa;margin-top:6px">Fonte: Contrato 014/2025, cláusula 5ª; Aditivo 01</p><div style="background:#fff;color:#111;padding:8px;text-align:center;font-weight:600;margin-top:12px">Gerar minuta de renovação</div></div></div></div>''')
pg(f'''<p class="k">Protótipo · M12 Observatório Amazonas</p><h2 style="font-size:28px;margin-top:4px">Painel do governador</h2>
<div class="scr" style="margin-top:14px"><div class="bar"><i></i><i></i><i></i><span style="margin-left:8px">observatorio.am.gov.br</span></div>
<div style="padding:12px"><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px">{"".join(f'<div class="w"><span class="k" style="font-size:9px">{a}</span><p style="font-family:\'Source Serif 4\';font-size:26px;font-weight:600">{b}</p><span class="g">{c}</span></div>' for a,b,c in [("Focos 24 h","312","▲ 18% na semana"),("Ar em Manaus","Ruim","3 dias seguidos"),("Rios em alerta","7","de 21 estações"),("Malária no mês","2.140","▼ 12%"),("Docs digitalizados","1,8 mi","em 34 municípios")])}</div>
<div style="display:grid;grid-template-columns:1.4fr 1fr;gap:10px;margin-top:10px"><div class="w" style="height:230px"><span class="k" style="font-size:9px">Municípios em atenção</span><svg viewBox="0 0 500 190" style="width:100%">{"".join(f'<rect x="{10+i*48}" y="{180-h}" width="34" height="{h}" fill="{"#111" if h>110 else "#999"}"/><text x="{27+i*48}" y="{172-h}" font-size="9" text-anchor="middle" font-family="Inter">{n}</text>' for i,(n,h) in enumerate([("Lábrea",150),("Apuí",140),("Humaitá",120),("Manicoré",100),("Canutama",95),("Borba",70),("Tefé",55),("Coari",45),("Parintins",30),("Tabatinga",20)]))}</svg></div>
<div style="display:grid;gap:8px;align-content:start">{"".join(f'<div class="w" style="border-left:4px solid #111"><b>{a}</b><br><span class="g">{b}</span></div>' for a,b in [("Decisão pendente","Decreto de emergência · Humaitá"),("Prazo","Relatório ao MPC em 5 dias"),("Licitação","Ata de arquivo digital: 12 adesões")])}</div></div></div></div>''')

# ========== 08 ARQUITETURA
div("08","Arquitetura, segurança e governança","Como a plataforma é construída, protegida e administrada.")
pg(f'''<h2>Arquitetura técnica</h2><div class="row c2" style="margin-top:24px"><ul class="b">
<li><b>Nuvem com data center no Brasil</b>, com possibilidade de operação no ambiente da PRODAM</li>
<li><b>Microsserviços</b> por módulo, com interfaces abertas (APIs) para integração</li>
<li><b>Banco de dados geográfico</b> para mapas, imóveis, rios e comunidades</li>
<li><b>Sincronização offline</b> com resolução de conflitos e envio em pacotes pequenos</li>
<li><b>Lago de dados</b> com histórico para análises e o Observatório</li></ul>
<ul class="b"><li><b>Login gov.br</b> para cidadãos e servidores</li>
<li><b>Assinatura digital</b> ICP-Brasil e gov.br</li>
<li><b>Mensageria</b> por WhatsApp, SMS e notificações do app</li>
<li><b>Modelos de IA</b> contratados com dados isolados, sem uso para treinamento de terceiros</li>
<li><b>Código e dados de propriedade do estado</b>, com documentação e transferência de conhecimento</li></ul></div>''')
pg(f'''<h2>Segurança da informação e LGPD</h2><table style="margin-top:20px"><tr><th style="width:26%">Requisito</th><th>Como é atendido</th></tr>
<tr><td><b>Proteção de dados pessoais</b></td><td>Base legal registrada por tipo de dado, consentimento quando aplicável, encarregado (DPO) designado</td></tr>
<tr><td><b>Dados de saúde</b></td><td>Acesso restrito por perfil, anonimização nos painéis públicos, registro de cada consulta</td></tr>
<tr><td><b>Criptografia</b></td><td>Em trânsito e armazenada, inclusive nos aparelhos que funcionam offline</td></tr>
<tr><td><b>Controle de acesso</b></td><td>Perfis por órgão e função, autenticação em dois fatores para gestores</td></tr>
<tr><td><b>Continuidade</b></td><td>Backup diário, cópia em outra região, plano de recuperação testado</td></tr>
<tr><td><b>Auditoria</b></td><td>Trilha de quem acessou, alterou ou assinou cada registro, disponível para órgãos de controle</td></tr></table>''','Lei 13.709/2018 (LGPD); Lei 14.133/2021')
pg(f'''<h2>Governança do projeto</h2><div class="row c3" style="margin-top:26px">
<div class="box"><h3>Comitê gestor</h3><p style="margin-top:8px">Casa Civil, PRODAM e secretarias usuárias. Define prioridades, aprova entregas e acompanha indicadores.</p></div>
<div class="box"><h3>Escritório de projetos</h3><p style="margin-top:8px">Equipe que controla prazos, custos, riscos e contratos de todos os módulos, com relatórios mensais.</p></div>
<div class="box"><h3>Comitê municipal</h3><p style="margin-top:8px">Representação dos municípios por região, para adaptar o sistema à realidade do interior.</p></div></div>
<div class="fill" style="margin-top:30px"><p><b>Transparência:</b> painel público com andamento do projeto, valores pagos por entrega e indicadores de resultado, para acompanhamento por órgãos de controle e pela sociedade.</p></div>''')
pg(f'''<h2>Capacitação e suporte</h2><div class="row c2" style="margin-top:24px"><ul class="b">
<li>Formação presencial nas sedes das 9 sub-regiões do estado</li><li>Cursos a distância gravados, que funcionam com internet fraca</li>
<li>Multiplicadores em cada município</li><li>Manuais em linguagem simples, com vídeos curtos</li></ul>
<ul class="b"><li>Central de atendimento por telefone e WhatsApp</li><li>Suporte em horário estendido na temporada de seca e fogo</li>
<li>Acordo de nível de serviço com prazos por gravidade</li><li>Pesquisa de satisfação trimestral com usuários</li></ul></div>''')

# ========== 09 IMPLANTAÇÃO E INVESTIMENTO
div("09","Implantação, investimento e resultados","Fases, cronograma, estrutura indicativa de investimento, indicadores e riscos.")
fases=[("Fase 1","Meses 1 a 6","Fundação","Base de dados, cadastro único, Observatório inicial, Foco Amazonas e Rio Vivo em operação antes da seca de 2027."),
("Fase 2","Meses 7 a 18","Expansão","Arquivo digital, Protocolo e Assistente IA nos órgãos do estado e em 20 municípios; módulos de saúde em campo."),
("Fase 3","Meses 19 a 36","Escala","Todos os módulos nos 62 municípios, arrecadação, educação fluvial e transferência de conhecimento.")]
pg(f'''<h2>Fases de implantação</h2><div class="row c3" style="margin-top:26px">{"".join(f'<div class="box"><p class="k">{a} · {b}</p><h3 style="margin-top:6px;font-size:26px">{c}</h3><p style="margin-top:10px">{d}</p></div>' for a,b,c,d in fases)}</div>''')
G=[("Fundação de dados e cadastro único",0,6),("M01 Foco Amazonas",2,8),("M02 Rio Vivo",2,8),("M12 Observatório",3,12),("M05 GED Ribeirinho",6,30),("M06 Assistente IA",8,20),("M07 Protocolo Cidadão",9,24),("M03 Malária e M11 Saúde Itinerante",6,22),("M04 Desmate Zero",10,20),("M10 Defesa Civil",8,18),("M09 Escola no Rio",14,26),("M08 Arrecadação",18,34),("Capacitação e suporte",3,36)]
gx=lambda m: 300+m*24
pg(f'''<h2 style="font-size:30px">Cronograma de 36 meses</h2><svg viewBox="0 0 1140 500" style="width:100%;margin-top:10px">{"".join(f'<line x1="{gx(m)}" y1="20" x2="{gx(m)}" y2="480" stroke="#ddd"/><text x="{gx(m)+3}" y="14" font-size="11" font-family="IBM Plex Mono">{m}</text>' for m in range(0,37,6))}
{"".join(f'<rect x="{gx(6*k)}" y="20" width="{6*24}" height="460" fill="#F2F2F0" opacity="{1 if k in (1,3,5) else 0}"/>' for k in range(6))}
{"".join(f'<text x="0" y="{50+i*34}" font-size="12.5" font-family="Inter">{n}</text><rect x="{gx(a)}" y="{38+i*34}" width="{(b-a)*24}" height="16" fill="#111"/>' for i,(n,a,b) in enumerate(G))}
<text x="{gx(6)}" y="496" font-size="10.5" font-family="IBM Plex Mono" fill="#555">jul–nov/2027: 1ª seca com o sistema</text></svg>''')
inv=[("Infraestrutura, nuvem e conectividade em pontos remotos",18),("Arquivo digital e digitalização (GED) para estado e municípios",22),("Saúde: Malária Zero e Saúde Itinerante",14),("Meio ambiente: Foco Amazonas e Desmate Zero",14),("Rios e Defesa Civil",9),("Inteligência artificial e Observatório",8),("Serviços ao cidadão, arrecadação e educação",7),("Implantação, capacitação, suporte e gestão do projeto",8)]
pg(f'''<div style="display:grid;grid-template-columns:1fr 1.5fr;gap:44px"><div><h2>Estrutura indicativa de investimento</h2><p class="lead" style="font-size:14.5px">Distribuição de referência para um projeto da ordem de <b>R$ 600 milhões em 36 meses</b>.</p>
<div class="fill" style="margin-top:18px"><p style="font-size:12.5px"><b>Proposta para discussão, não é orçamento.</b> Os valores serão definidos por pesquisa de preços, escopo de cada módulo e número de municípios atendidos.</p></div></div>
<table><tr><th>Componente</th><th style="width:12%">%</th><th style="width:20%">R$ milhões</th></tr>{"".join(f'<tr><td>{a}</td><td>{p}%</td><td><div style="display:flex;align-items:center;gap:8px"><div style="height:10px;width:{p*4}px;background:#111"></div>{p*6}</div></td></tr>' for a,p in inv)}<tr><td><b>Total</b></td><td><b>100%</b></td><td><b>600</b></td></tr></table></div>''')
pg(f'''<h2>Desembolso por fase</h2><div class="row c3" style="margin-top:28px">{"".join(f'<div class="box"><p class="k">{a}</p><p class="big" style="margin-top:8px">R$ {b} mi</p><p style="margin-top:8px">{c}</p></div>' for a,b,c in [("Fase 1 · meses 1 a 6","120","Base, infraestrutura e primeiros módulos de alerta (20%)"),("Fase 2 · meses 7 a 18","240","Arquivo digital, IA, saúde e expansão para 20 municípios (40%)"),("Fase 3 · meses 19 a 36","240","Escala para os 62 municípios e operação assistida (40%)")])}</div>
<div class="fill" style="margin-top:30px"><p><b>Pagamento por entrega:</b> cada parcela vinculada a uma entrega verificável (módulo em produção, municípios atendidos, documentos digitalizados, usuários treinados).</p></div>''','Estimativa DigitalGov para discussão')
pg(f'''<h2>Indicadores de resultado</h2><table style="margin-top:20px"><tr><th style="width:22%">Área</th><th>Indicador</th><th style="width:30%">Meta em 36 meses (proposta)</th></tr>
<tr><td><b>Fogo e fumaça</b></td><td>Escolas e unidades de saúde avisadas antes de episódio de ar ruim</td><td>100% na Região Metropolitana</td></tr>
<tr><td><b>Rios</b></td><td>Comunidades com alerta de seca com 15 dias de antecedência</td><td>Todas as cadastradas</td></tr>
<tr><td><b>Saúde</b></td><td>Tratamentos de malária acompanhados até o fim</td><td>Acima de 90%</td></tr>
<tr><td><b>Floresta</b></td><td>Alertas de desmatamento vistoriados em municípios prioritários</td><td>Acima de 80%</td></tr>
<tr><td><b>Gestão</b></td><td>Municípios com arquivo digital e protocolo em funcionamento</td><td>62</td></tr>
<tr><td><b>Cidadão</b></td><td>Pedidos abertos sem deslocamento à sede</td><td>Maioria dos pedidos</td></tr></table>''')
pg(f'''<h2>Riscos e mitigação</h2><table style="margin-top:20px"><tr><th style="width:26%">Risco</th><th style="width:12%">Impacto</th><th>Mitigação</th></tr>
<tr><td><b>Falta de internet no interior</b></td><td>Alto</td><td>Projeto offline desde o início; pontos de satélite nas sedes</td></tr>
<tr><td><b>Baixa adesão dos municípios</b></td><td>Alto</td><td>Ata de registro de preços, capacitação local e resultados visíveis no primeiro ano</td></tr>
<tr><td><b>Mudança de gestão</b></td><td>Médio</td><td>Contratos por fase, governança formal e dados de propriedade do estado</td></tr>
<tr><td><b>Questionamento em órgãos de controle</b></td><td>Médio</td><td>Pesquisa de preços robusta, transparência ativa e pagamento por entrega</td></tr>
<tr><td><b>Segurança de dados</b></td><td>Alto</td><td>LGPD, criptografia, auditoria e testes periódicos</td></tr>
<tr><td><b>Dependência de fornecedor</b></td><td>Médio</td><td>Interfaces abertas, documentação e transferência de conhecimento</td></tr></table>''')
pg(f'''<h2>Próximos passos</h2><div class="row c4" style="margin-top:28px">{"".join(f'<div class="box"><p class="big" style="font-size:40px">{i+1}</p><h3 style="margin-top:8px">{a}</h3><p style="margin-top:8px">{b}</p></div>' for i,(a,b) in enumerate([("Apresentação","Reunião com Casa Civil, PRODAM e secretarias usuárias em janeiro de 2027."),("Escopo","Escolher módulos prioritários e municípios do piloto."),("Prova de conceito","Protótipo navegável de Foco Amazonas e Rio Vivo em 30 dias."),("Contratação","Estudo técnico preliminar e termo de referência para a Fase 1.")]))}</div>
<div class="fill" style="margin-top:34px"><p><b>Janela crítica:</b> para que o sistema opere na seca de 2027 (julho a novembro), a Fase 1 precisa começar até o primeiro trimestre.</p></div>''')

# ========== FONTES
SEC[0]='Fontes'
fontes=["IBGE. Censo Demográfico 2022 e Contas Regionais 2023 (API servicodados).","INPE. PRODES 2026, estimativa divulgada em 16/10/2026. gov.br/mma, apresentação coletiva.","INPE. BDQueimadas, focos de calor 2025 e 2026.","InfoAmazonia, 19/10/2026. Fogo se aproxima de Manaus em 2026 e MMA suspeita de queimadas intencionais.","ClimaInfo, 23/09/2026. Fumaça em Manaus atinge pior nível do ano após recorde de calor na cidade.","Vocativo, 08/10/2026. Amazonas dobra focos de queimada em 2026 e Manaus lidera poluição entre capitais.","BNC Amazonas. Queimadas disparam 282% no Amazonas enquanto fumaça encobre Manaus.","Amazonas Atual. Maior foco de incêndios no Amazonas ocorre em imóveis do Cadastro Rural.","Portal Amazônia. Rio Madeira vira deserto de areia e Porto Velho entra em estado de emergência.","Portal Amazônia. Amazonas segue entre estados que mais desmatam, apesar da queda histórica na Amazônia.","Imazon. PrevisIA, áreas sob risco de desmatamento 2026.","Serviço Geológico do Brasil. Boletins de monitoramento hidrológico 2023, 2024 e 2026.","Ministério de Portos e Aeroportos; Portal BE News. Navegação no Rio Madeira 2026.","Correio da Manhã, 11/2026. AM tem menor número de casos de malária desde 2016 (dados FVS-RCP).","PRODAM. Termo de referência e extrato de inexigibilidade 01/2026; Diário Oficial do Amazonas, 12/02/2026.","PNCP. Consulta de editais no Amazonas em 04/12/2026.","NASA Worldview. Imagens VIIRS e MODIS de 2024 e 2025."]
pg(f'''<h2>Fontes</h2><ol style="margin-top:18px;padding-left:22px;columns:2;column-gap:44px;font-size:12px;line-height:1.55">{"".join(f'<li style="margin-bottom:6px;break-inside:avoid">{H.escape(x)}</li>' for x in fontes)}</ol>
<p class="g" style="margin-top:16px;font-size:11.5px">Dados de 2026 são preliminares e podem ser revisados pelos órgãos responsáveis. Telas de protótipo são ilustrativas. Valores de investimento são indicativos.</p>''')
N[0]+=1
P.append(f'''<section class="s" style="padding:0"><div style="position:absolute;left:72px;top:440px;right:52px;border-top:2px solid #111;padding-top:30px;display:flex;justify-content:space-between;align-items:center"><img src="{LOGO}" style="height:80px"><div style="text-align:right"><p style="font-family:'Source Serif 4';font-size:28px">Estudo Amazonas 2026</p><p class="g" style="margin-top:6px">Documento de trabalho · Dezembro de 2026</p></div></div></section>''')
open('estudo-amazonas-pe.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Estudo Amazonas 2026</title>'+CSS+'</head><body>'+''.join(P)+'<script>document.querySelectorAll(\'.s\').forEach(s=>{[...s.children].forEach(e=>{const g=e.style.gridTemplateColumns;if(!g)return;if(/repeat\(4/.test(g))e.style.gridTemplateColumns=\'repeat(2,1fr)\';else if(!/repeat\(5/.test(g))e.style.gridTemplateColumns=\'1fr\';e.style.height=\'auto\'})});</script></body></html>')
print(len(P))
