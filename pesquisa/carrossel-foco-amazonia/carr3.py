import base64, io
from PIL import Image
src=open('carr2.py').read(); exec(src[:src.index('# 1 capa')])
I='../foco-img/'
def img(n, w=1300):
    im=Image.open(I+n).convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
CSS += '''<style>.sat{border-radius:22px;background-size:cover;background-position:center;position:relative;overflow:hidden;border:1px solid var(--line)}
.leg{position:absolute;left:16px;bottom:16px;right:16px;font-family:var(--fm);font-size:15px;color:#fff;background:rgba(8,24,18,.72);padding:10px 14px;border-radius:12px;line-height:1.4}
.real{display:inline-block;background:var(--fogo);color:#fff;font-family:var(--fm);font-size:15px;padding:6px 12px;border-radius:8px;letter-spacing:.08em}</style>'''
T=10; P=[]
def sat(n, h, leg, extra=''):
    return f'<div class="sat" style="height:{h}px;background-image:url({img(n)});{extra}"><span class="real" style="position:absolute;left:16px;top:16px">IMAGEM REAL DE SATÉLITE</span><p class="leg">{leg}</p></div>'
# 1 capa
P.append(f'''<section class="p" style="padding:0"><div style="position:absolute;inset:0;background:url({img("sat-vertical.jpg",1400)}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,24,18,.55) 0%,rgba(8,24,18,0) 30%,rgba(8,24,18,.75) 62%,rgba(8,24,18,.97) 100%)"></div>
<div class="top"><span class="logo"><img src="{LOGO}" alt="DigitalGov"></span><span class="real">IMAGEM REAL · NASA</span></div>
<div style="position:absolute;left:72px;right:72px;bottom:120px">
<p class="eb" style="color:var(--lima)">Pesquisa · Sistema Foco Amazônia</p>
<h1 class="H" style="font-size:138px;margin-top:22px">Cada ponto<br><span style="color:var(--fogo)">vermelho</span><br>é fogo</h1>
<p style="font-size:28px;margin-top:24px;line-height:1.4">Satélite NOAA-20, 8 de setembro de 2024, sobre Rondônia, Amazonas e Mato Grosso. A fumaça cobriu a floresta inteira.</p></div>
<div class="foot"><span>NASA Worldview · VIIRS</span><span>arraste →</span></div></section>''')
# 2 problema
P.append(pg(2,'O PROBLEMA',f'''<div><p class="eb" style="color:var(--fogo)">2024, o pior ano em 17 anos</p>{tit("A floresta","pegando fogo","var(--fogo)",100)}</div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">{big("137,5 mil","focos de calor na Amazônia em 2024","var(--ambar)",58)}{big("15,6 mi&nbsp;ha","queimados: 52% do Brasil","var(--fogo)",58)}{big("209","botos mortos no Lago Tefé na seca de 2023","var(--rio)",58)}</div>
{sat("fumaca24.jpg",500,"10/09/2024 · sul do Amazonas e Rondônia · a névoa cinza é fumaça; os pontos são focos ativos")}''','INPE, MapBiomas · imagem: NASA Worldview, NOAA-20'))
# 3 desmatamento
P.append(pg(3,'DESMATAMENTO',f'''<div><p class="eb" style="color:var(--ambar)">Visto de cima</p>{tit("A espinha","de peixe","var(--ambar)",100)}
<p style="font-size:25px;margin-top:16px;line-height:1.4;color:var(--muted)">Estradas abertas na mata viram ramais, e cada ramal vira pasto. O marrom é floresta que já foi cortada.</p></div>
{sat("fishbone.jpg",560,"20/07/2024 · Rondônia, região de Ariquemes e Machadinho · verde-escuro = floresta em pé")}
<div class="card dark"><p style="font-size:25px;line-height:1.4"><b>5.796 km²</b> desmatados na Amazônia de ago/2024 a jul/2025: quase 4 cidades de São Paulo.</p></div>''','PRODES/INPE · imagem: NASA Worldview, MODIS Terra'))
# 4 comparação
P.append(pg(4,'2024 × 2025',f'''<div><p class="eb" style="color:var(--rio)">Mesmo lugar, mesmo dia do ano</p>{tit("A chuva ajudou.","E na próxima seca?","var(--rio)",84)}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
<div><div class="sat" style="height:520px;background-image:url({img("fumaca24.jpg")})"></div><p style="font-size:30px;font-weight:800;color:var(--fogo);margin-top:12px">10/09/2024</p><p style="font-size:20px;color:var(--muted)">fumaça cobre tudo, centenas de focos</p></div>
<div><div class="sat" style="height:520px;background-image:url({img("fumaca25.jpg")})"></div><p style="font-size:30px;font-weight:800;color:var(--lima);margin-top:12px">10/09/2025</p><p style="font-size:20px;color:var(--muted)">céu limpo, floresta visível</p></div></div>
<div class="card dark"><p style="font-size:24px;line-height:1.4">Em 2025 os focos caíram cerca de 80% com o clima úmido. <b>Foi sorte do clima, não prevenção.</b> O sistema existe para não depender disso.</p></div>''','NASA Worldview · VIIRS NOAA-20 · mesma área: 6°S–14°S, 54°O–66°O'))
# 5 agora
P.append(pg(5,'ESTA SEMANA',f'''<div><p class="eb" style="color:var(--fogo)">24 de novembro de 2026 · Pará</p>{tit("Agora mesmo","tem fogo","var(--fogo)",100)}</div>
{sat("agora.jpg",700,"24/11/2026 · Pará, do rio Amazonas (Santarém) ao sul de Marabá · cada ponto vermelho é um foco detectado pelos satélites VIIRS")}
<p style="font-size:23px;line-height:1.4">Mesmo no fim do ano, o satélite mostra centenas de focos em um só dia. <b>Sem alguém avisando, ninguém chega a tempo.</b></p>''','NASA Worldview · VIIRS NOAA-20 e Suomi NPP'))
# 6 o sistema
mods=[('Sinais de calor','focos de vários satélites a cada 10 min','var(--ambar)'),('Desmatamento','corte e degradação, até sob nuvens com radar','var(--fogo)'),('Fauna','risco de mortandade em rios e lagos na seca','var(--rio)'),('Teste de Terra','saúde do solo e da vegetação ao longo do tempo','var(--lima)'),('Alertas','WhatsApp e SMS para brigadas e comunidades','var(--acai)'),('CRM ambiental','cada ocorrência com dono, prazo e histórico','var(--cream)')]
P.append(pg(6,'A SOLUÇÃO',f'''<div><span class="chip" style="background:var(--lima)">A pesquisa</span>{tit("Sistema","Foco Amazônia","var(--lima)")}
<p style="font-size:27px;margin-top:16px;line-height:1.4;color:var(--muted)">Junta tudo o que os satélites veem em um só painel e avisa quem precisa agir.</p></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{"".join(f'<div class="card" style="border-left:10px solid {c};padding:30px"><p style="font-size:29px;font-weight:800;color:{c}">{t}</p><p style="font-size:21px;margin-top:8px;color:var(--muted);line-height:1.35">{d}</p></div>' for t,d,c in mods)}</div>''','Proposta DigitalGov · novembro de 2026'))
# 7 satélites
fontes=[('GOES-19','focos','2 km','a cada 10 min'),('VIIRS (3 satélites)','focos','375 m','várias por dia'),('DETER/INPE','desmatamento','64 m','quase diária'),('Sentinel-1 radar','corte sob nuvens','10–20 m','6 a 12 dias'),('Sentinel-2 e Landsat','área queimada','10–30 m','5 a 16 dias'),('INMET e ANA','chuva, vento, rio','estações','de hora em hora')]
P.append(pg(7,'DE ONDE VÊM OS DADOS',f'''<div><p class="eb" style="color:var(--rio)">Dados reais e abertos</p>{tit("Olhos no céu","24 horas por dia","var(--rio)",96)}</div>
<div class="card" style="padding:14px 30px">{"".join(f'<div style="display:grid;grid-template-columns:1.3fr 1.2fr .8fr 1fr;gap:14px;padding:16px 0;border-bottom:1px solid var(--line);font-size:22px;align-items:center"><b style="color:var(--rio)">{a}</b><span>{b}</span><span style="color:var(--muted)">{c}</span><span style="color:var(--lima);text-align:right">{d}</span></div>' for a,b,c,d in fontes)}</div>
{sat("pluma2.jpg",330,"10/08/2024 · sul do Amazonas · fumaça sobre o rio e áreas abertas · MODIS Terra")}''','INPE, NASA, ESA, INMET, ANA'))
# 8 alertas
niv=[('Atenção','mais de 10 dias sem chuva e umidade do ar abaixo de 30%','#F5D547'),('Alerta','fogo a menos de 5 km de comunidade, reserva ou lavoura','var(--ambar)'),('Emergência','foco ativo há mais de 24 horas e crescendo','var(--fogo)')]
P.append(pg(8,'COMO AJUDA',f'''<div><p class="eb" style="color:var(--ambar)">Do satélite ao celular</p>{tit("Avisar antes","de virar incêndio","var(--ambar)")}</div>
<div style="display:grid;gap:18px">{"".join(f'<div class="card" style="display:grid;grid-template-columns:64px 1fr;gap:24px;align-items:center"><span style="width:64px;height:64px;border-radius:50%;background:{c};box-shadow:0 0 40px {c}"></span><div><p style="font-size:34px;font-weight:800;color:{c}">{t}</p><p style="font-size:22px;margin-top:4px;line-height:1.35">{d}</p></div></div>' for t,d,c in niv)}</div>
<div class="card dark"><p style="font-size:25px;line-height:1.45">O alerta chega no <b>WhatsApp da brigada, da defesa civil e da comunidade</b>, e vira ficha com responsável e prazo.</p></div>''','Níveis de alerta do Sistema Foco Amazônia'))
# 9 quem ganha
quem=[('Brigadas e bombeiros','chegam no foco enquanto ele ainda é pequeno','var(--fogo)'),('Prefeituras e estados','sabem onde agir e provam resultado com dados','var(--lima)'),('Comunidades e aldeias','recebem aviso antes da fumaça chegar','var(--ambar)'),('Rios e animais','alerta de mortandade em lagos nas secas fortes','var(--rio)')]
P.append(pg(9,'QUEM GANHA',f'''<div><p class="eb" style="color:var(--lima)">Como ajuda a Amazônia</p>{tit("Menos fogo,","mais floresta","var(--lima)")}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{"".join(f'<div class="card" style="border-top:8px solid {c};padding:32px"><p style="font-size:30px;font-weight:800;color:{c};line-height:1.15">{t}</p><p style="font-size:22px;margin-top:12px;line-height:1.4">{d}</p></div>' for t,d,c in quem)}</div>
<div class="card dark"><p style="font-size:25px;line-height:1.45">Prevenir custa muito menos do que apagar: <b>cada hora de antecedência</b> é floresta, saúde e dinheiro público salvos.</p></div>'''))
# 10 cta
P.append(f'''<section class="p" style="padding:0"><div style="position:absolute;inset:0;background:url({img("amazonia.jpg",1500)}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,24,18,.3) 0%,rgba(8,24,18,.93) 58%)"></div>
<div class="top"><span></span><span class="real">IMAGEM REAL · NASA</span></div>
<div style="position:absolute;left:72px;right:72px;bottom:120px">
<span class="logo" style="padding:14px 20px"><img src="{LOGO}" alt="DigitalGov" style="height:68px"></span>
<h2 class="H" style="font-size:120px;margin-top:36px">Foco<br><span style="color:var(--lima)">Amazônia</span></h2>
<p style="font-size:29px;margin-top:22px;line-height:1.45">O satélite já vê o fogo. Falta avisar quem pode apagar. Levamos o sistema para estados, municípios e consórcios.</p>
<div class="card dark" style="margin-top:30px"><p style="font-size:27px;font-weight:700">Salve, compartilhe e fale com a DigitalGov.</p></div></div>
<div class="foot"><span>Amazônia vista do satélite NOAA-20 · 15/08/2024</span><span>{T}/{T}</span></div></section>''')
open('carrossel3.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Foco Amazônia Carrossel</title>'+CSS+'</head><body>'+''.join(P)+'</body></html>')
print(len(P))
