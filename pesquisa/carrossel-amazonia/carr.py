import base64, io
from PIL import Image
F='/home/user/organizador-de-dados-nuvens/pesquisa/fotos-amazonia/'
def img(n, w=1080):
    im=Image.open(F+n).convert('RGB'); im.thumbnail((w*1.4, w*1.8)); b=io.BytesIO(); im.save(b,'JPEG',quality=82)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
LOGO='data:image/png;base64,'+base64.b64encode(open('../cards/logo.png','rb').read()).decode()
CSS='''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@500&display=swap"><style>
:root{--paper:#F7F8FC;--grid:rgba(36,48,94,.05);--navy:#2F3C60;--ink:#1C2440;--muted:#5D6580;--ciano:#1BA6E0;--mag:#E6197F;--lar:#F7941D;--verde:#7CB342;--roxo:#8E44AD;--soft:#E8ECF6;
--fh:"Anton",Impact,sans-serif;--fb:"Poppins",Arial,sans-serif;--fm:"IBM Plex Mono",monospace}
@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--fb);color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.p{display:flex;flex-direction:column;width:1080px;height:1350px;position:relative;overflow:hidden;break-after:page;background:var(--paper);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:36px 36px;padding:130px 72px 0}
.H{font-family:var(--fh);font-weight:400;text-transform:uppercase;line-height:1.02}
.mos{position:absolute;left:0;right:0;top:0;height:12px;display:flex}.mos i{flex:1}
.top{position:absolute;left:72px;right:72px;top:40px;display:flex;justify-content:space-between;align-items:center}.top img{height:52px}
.top span{font-family:var(--fm);font-size:15px;letter-spacing:.12em;color:var(--muted)}
.foot{position:absolute;left:72px;right:72px;bottom:38px;display:flex;justify-content:space-between;font-size:15px;color:var(--muted)}
.card{background:#fff;border-radius:20px;box-shadow:0 14px 34px -22px rgba(36,48,94,.5);border:1px solid rgba(36,48,94,.07);padding:26px 30px}
.num{font-family:var(--fh);line-height:.95}
.eb{font-family:var(--fm);font-size:17px;letter-spacing:.14em;text-transform:uppercase}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.chip{display:inline-block;font-weight:700;font-size:17px;padding:7px 16px;border-radius:999px;color:#fff}
.sw{font-family:var(--fm);font-size:16px;color:var(--muted);position:absolute;right:72px;bottom:38px}
</style>'''
MOS='<div class="mos">'+''.join(f'<i style="background:{c}"></i>' for c in ['#1BA6E0','#2F3C60','#E6197F','#F7941D','#7CB342','#8E44AD','#1BA6E0','#F7941D','#E6197F','#7CB342'])+'</div>'
T=10; P=[]
FOT={2:'foto-011.jpg',3:'foto-029.jpg',5:'foto-006.jpg',6:'foto-034.jpg',7:'foto-043.jpg',8:'foto-025.jpg',9:'foto-039.jpg'}
def pg(i, rot, inner, src=''):
    ph = f'<div style="flex:1;min-height:0;margin:26px 0 92px;border-radius:22px;background:url({img(FOT[i])}) center/cover"></div>' if i in FOT else ''
    return f'<section class="p">{MOS}<div class="top"><img src="{LOGO}" alt="DigitalGov"><span>{rot}</span></div><div>{inner}</div>{ph}<div class="foot"><span>{src}</span><span>{i:02d}/{T} · arraste →</span></div></section>'
def big(n, lab, cor='var(--navy)', size=88):
    return f'<div class="card"><p class="num" style="font-size:{size}px;color:{cor}">{n}</p><p style="font-size:20px;margin-top:10px;line-height:1.35">{lab}</p></div>'
# 1 capa
P.append(f'''<section class="p" style="padding:0"><div class="ph" style="background-image:url({img("foto-000.jpg")})"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,22,48,.55) 0%,rgba(14,22,48,.1) 35%,rgba(14,22,48,.85) 72%,rgba(14,22,48,.96) 100%)"></div>{MOS}
<div style="position:absolute;left:72px;top:56px;background:#fff;border-radius:16px;padding:12px 18px"><img src="{LOGO}" style="height:58px" alt="DigitalGov"></div>
<div style="position:absolute;left:72px;right:72px;bottom:120px;color:#fff">
<p class="eb" style="color:#7FD3F5">Pesquisa · tecnologia · Amazônia</p>
<h1 class="H" style="font-size:132px;margin-top:22px">4 pesquisas<br><span style="color:var(--ciano)">para salvar</span><br>a Amazônia</h1>
<p style="font-size:27px;margin-top:26px;line-height:1.4;max-width:880px">Fogo, malária, dados confiáveis e saúde da floresta. O que descobrimos e como a tecnologia pode ajudar.</p></div>
<p style="position:absolute;right:72px;bottom:44px;color:#fff;font-family:var(--fm);font-size:17px">arraste →</p></section>''')
# 2 problema
P.append(pg(2,'O PROBLEMA',f'''<p class="eb" style="color:var(--mag)">O que está em jogo</p>
<h2 class="H" style="font-size:96px;color:var(--navy);margin-top:14px">A floresta<br><span style="color:var(--mag)">pede socorro</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:40px">
{big("137,5 mil","focos de calor na Amazônia em 2024, o maior número em 17 anos","var(--lar)")}
{big("15,6 mi ha","queimados em 2024: 52% de toda a área queimada do Brasil","var(--mag)")}
{big("5.796 km²","de floresta desmatada entre ago/2024 e jul/2025","var(--navy)")}
{big("209 botos","mortos no Lago Tefé (AM) na seca de 2023, com a água acima de 40 °C","var(--ciano)")}</div>
<div class="card" style="margin-top:18px;background:var(--navy);color:#fff"><p style="font-size:22px;line-height:1.45">Em 2025 os focos caíram cerca de 80% com o clima mais úmido. <b>O risco volta na próxima seca forte.</b> Prevenção não pode depender da sorte.</p></div>''','Fontes: INPE, MapBiomas, PRODES'))
# 3 foco
mods=[('Sinais de calor','focos de vários satélites a cada 10 min','var(--lar)'),('Desmatamento','corte e degradação, até sob nuvens com radar','var(--mag)'),('Fauna','risco de mortandade em rios e lagos na seca','var(--ciano)'),('Teste de Terra','saúde do solo e da vegetação ao longo do tempo','var(--verde)'),('Alertas','WhatsApp e SMS para brigadas e comunidades','var(--roxo)'),('CRM ambiental','cada ocorrência com dono, prazo e histórico','var(--navy)')]
P.append(pg(3,'PESQUISA 1 DE 4',f'''<span class="chip" style="background:var(--lar)">Pesquisa 1 · Fogo e desmatamento</span>
<h2 class="H" style="font-size:100px;color:var(--navy);margin-top:22px">Sistema<br><span style="color:var(--lar)">Foco Amazônia</span></h2>
<p style="font-size:24px;margin-top:18px;line-height:1.4">Fogo, desmatamento, fauna e saúde da terra em um só painel.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:34px">{"".join(f'<div class="card" style="border-left:10px solid {c};padding:22px 26px"><p style="font-size:25px;font-weight:800;color:{c}">{t}</p><p style="font-size:18px;margin-top:6px;color:var(--muted)">{d}</p></div>' for t,d,c in mods)}</div>''','Proposta DigitalGov · novembro de 2026'))
# 4 como ajuda foco
P.append(f'''<section class="p" style="padding:0"><div class="ph" style="background-image:url({img("foto-040.jpg")});height:560px;bottom:auto"></div>{MOS}
<div style="position:absolute;left:72px;top:46px;background:#fff;border-radius:14px;padding:10px 16px"><img src="{LOGO}" style="height:46px" alt="DigitalGov"></div>
<div style="position:absolute;left:72px;right:72px;top:520px">
<div class="card" style="padding:34px 36px"><p class="eb" style="color:var(--lar)">Como ajuda a Amazônia</p>
<h2 class="H" style="font-size:70px;color:var(--navy);margin-top:12px">Avisar antes<br>de virar incêndio</h2>
<div style="display:grid;gap:14px;margin-top:24px;font-size:21px;line-height:1.4">
<p><b style="color:#C8A400">● Atenção</b> · mais de 10 dias sem chuva e umidade abaixo de 30%</p>
<p><b style="color:var(--lar)">● Alerta</b> · fogo a menos de 5 km de comunidade, reserva ou lavoura</p>
<p><b style="color:#E53935">● Emergência</b> · foco ativo há mais de 24 horas e crescendo</p></div>
<p style="font-size:20px;margin-top:22px;color:var(--muted)">A brigada recebe no celular, o caso vira ficha com responsável e prazo, e a fauna dos rios ganha alerta nas secas.</p></div></div>
<div class="foot"><span>Níveis de alerta do Sistema Foco Amazônia</span><span>04/{T} · arraste →</span></div></section>''')
# 5 malaria
P.append(pg(5,'PESQUISA 2 DE 4',f'''<span class="chip" style="background:var(--verde)">Pesquisa 2 · Saúde</span>
<h2 class="H" style="font-size:100px;color:var(--navy);margin-top:22px">Malária<br><span style="color:var(--verde)">no Amapá</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:36px">
{big("112.204","casos no Amapá de 2014 a 2024","var(--navy)")}
{big("91%","por P. vivax, que volta meses depois se o tratamento não for completo","var(--verde)")}
{big("6.413","casos em 2024, o dobro de 2022","var(--mag)")}
{big("−82%","em Macapá entre 2024 e 2025: ação organizada funciona","var(--ciano)")}</div>
<div class="card" style="margin-top:18px"><p style="font-size:21px;line-height:1.45"><b>Onde começar:</b> Calçoene, Mazagão e Santana somam 44% dos casos. Garimpo, roça e beira de rio são as causas locais.</p></div>''','SIVEP-Malária via Oliveira et al. (2025); Prefeitura de Macapá'))
# 6 como ajuda malaria
P.append(pg(6,'COMO A TECNOLOGIA AJUDA',f'''<p class="eb" style="color:var(--verde)">Malária · o achado que muda tudo</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:20px">
{big("88%","dos casos só foram achados porque a pessoa procurou o posto","var(--navy)",120)}
{big("12%","vieram de busca ativa da equipe de saúde","var(--verde)",120)}</div>
<h2 class="H" style="font-size:66px;color:var(--navy);margin-top:36px">Ir até quem<br><span style="color:var(--verde)">não chega ao posto</span></h2>
<div style="display:grid;gap:14px;margin-top:26px">
{"".join(f'<div class="card" style="display:flex;gap:22px;align-items:center;padding:20px 26px"><span class="num" style="font-size:52px;color:var(--verde);width:60px">{k}</span><p style="font-size:21px;line-height:1.4">{t}</p></div>' for k,t in [(1,"Mapa de casos por garimpo, roça e aldeia para guiar a busca ativa"),(2,"App offline para o agente registrar teste e tratamento na mata"),(3,"Lembrete por WhatsApp até o fim do tratamento do vivax")])}</div>''','Pesquisa Malária no Amapá · plano ibradep'))
# 7 para
P.append(pg(7,'PESQUISA 3 DE 4',f'''<span class="chip" style="background:var(--ciano)">Pesquisa 3 · Cruzamento de dados</span>
<h2 class="H" style="font-size:100px;color:var(--navy);margin-top:22px">Pará<br><span style="color:var(--ciano)">Vivo</span></h2>
<p style="font-size:23px;margin-top:14px;line-height:1.4">Malária da Sespa × focos de calor da NASA × mapa do IBGE, município por município.</p>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;margin-top:32px">
{big("−28%","casos de malária em 2025 (17.514)","var(--ciano)",72)}
{big("39%","dos casos vêm do garimpo","var(--lar)",72)}
{big("−8%","foi a queda nas aldeias, contra −30% no garimpo","var(--mag)",72)}</div>
<div class="card" style="margin-top:18px;background:var(--navy);color:#fff"><p class="eb" style="color:#7FD3F5">O que o cruzamento mostrou</p><p style="font-size:23px;margin-top:10px;line-height:1.45">Jacareacanga e Itaituba concentram 67,5% dos casos. <b>As terras indígenas ficaram para trás</b> e precisam de ação própria, com DSEI, lideranças e agentes indígenas.</p></div>''','Sespa, Boletim nº 12/2025; NASA FIRMS; IBGE'))
# 8 fonte
P.append(pg(8,'PESQUISA 4 DE 4',f'''<span class="chip" style="background:var(--roxo)">Pesquisa 4 · Informação confiável</span>
<h2 class="H" style="font-size:100px;color:var(--navy);margin-top:22px">Fonte<br><span style="color:var(--roxo)">Brasil</span></h2>
<p style="font-size:23px;margin-top:14px;line-height:1.4">Só fontes verificadas, cruzadas e entregues prontas.</p>
<div style="display:grid;gap:14px;margin-top:30px">
{"".join(f'<div class="card" style="border-left:10px solid var(--roxo);padding:20px 26px"><p style="font-size:24px;font-weight:800">{t}</p><p style="font-size:18px;color:var(--muted);margin-top:4px">{d}</p></div>' for t,d in [("Dados oficiais primeiro","IBGE, INPE, DataSUS, ANA, PNCP e diários oficiais como prova principal"),("Detector de boatos","checa o que viraliza sobre queimadas e saúde antes de virar pânico"),("Dossiê do município","indicadores, contratos, notícias e pesquisas em um só lugar"),("Liga com o Foco Amazônia","o alerta de fogo chega junto com a informação confiável")])}</div>''','Proposta DigitalGov · novembro de 2026'))
# 9 juntas
steps=[('Satélite e dados','INPE, NASA, Sespa, IBGE','var(--lar)'),('Cruzamento e IA','onde olhar primeiro','var(--ciano)'),('Alerta no celular','brigada, saúde, prefeitura','var(--mag)'),('Ação no campo','registrada com prazo e dono','var(--verde)'),('Resultado medido','menos fogo, menos malária','var(--navy)')]
P.append(pg(9,'JUNTAS',f'''<p class="eb" style="color:var(--mag)">As 4 pesquisas juntas</p>
<h2 class="H" style="font-size:92px;color:var(--navy);margin-top:14px">Do satélite<br><span style="color:var(--mag)">ao resultado</span></h2>
<div style="display:grid;gap:12px;margin-top:34px">{"".join(f'<div class="card" style="display:grid;grid-template-columns:70px 1fr;gap:20px;align-items:center;padding:18px 26px"><span class="num" style="font-size:56px;color:{c}">{k+1}</span><div><p style="font-size:25px;font-weight:800">{t}</p><p style="font-size:18px;color:var(--muted)">{d}</p></div></div>' for k,(t,d,c) in enumerate(steps))}</div>
<p style="font-size:21px;margin-top:22px;line-height:1.45">Fogo e malária andam juntos: <b>garimpo e desmatamento</b> aparecem nas duas pesquisas. Um painel só economiza tempo e dinheiro público.</p>'''))
# 10 cta
P.append(f'''<section class="p" style="padding:0"><div class="ph" style="background-image:url({img("foto-026.jpg")})"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,22,48,.2) 0%,rgba(14,22,48,.92) 60%)"></div>{MOS}
<div style="position:absolute;left:72px;right:72px;bottom:110px;color:#fff">
<div style="display:inline-block;background:#fff;border-radius:16px;padding:12px 18px"><img src="{LOGO}" style="height:64px" alt="DigitalGov"></div>
<h2 class="H" style="font-size:104px;margin-top:34px">Tecnologia<br><span style="color:var(--ciano)">a serviço</span><br>da floresta</h2>
<p style="font-size:26px;margin-top:22px;line-height:1.45">Levamos estes sistemas para estados, municípios e consórcios da Amazônia. Salve, compartilhe e fale com a DigitalGov.</p>
<p style="font-family:var(--fm);font-size:18px;margin-top:22px;color:#7FD3F5">DigitalGov Tecnologia da Informação</p></div>
<p style="position:absolute;right:72px;bottom:44px;color:#fff;font-family:var(--fm);font-size:16px">10/{T}</p></section>''')
open('carrossel.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>4 Pesquisas Amazônia</title>'+CSS+'</head><body>'+''.join(P)+'</body></html>')
print(len(P))
