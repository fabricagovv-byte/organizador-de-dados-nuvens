import base64
Y='#FFC21A'
grid='data:image/svg+xml;base64,'+base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".045" stroke-width="1"/></svg>').decode()
CSS=f'''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800;900&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap"><style>
@page{{size:1080px 1350px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:#F4F1EA;background:#121417;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{width:1080px;height:1350px;position:relative;overflow:hidden;break-after:page;padding:150px 84px 150px;background:url({grid}),#121417}}
.top{{position:absolute;left:84px;right:84px;top:56px;display:flex;justify-content:space-between;align-items:center}}
.wm{{font-family:Archivo;font-weight:900;font-size:34px;letter-spacing:-.02em;display:flex;align-items:center;gap:0}}.wm b{{background:{Y};color:#121417;padding:2px 10px;margin-right:6px}}
.top span{{font-family:'JetBrains Mono';font-size:18px;color:#9AA0A6;letter-spacing:.08em}}
.foot{{position:absolute;left:84px;right:84px;bottom:52px;display:flex;justify-content:space-between;font-family:'JetBrains Mono';font-size:17px;color:#7D838A;border-top:1px solid #2C3036;padding-top:18px}}
h1,h2{{font-family:Archivo;font-weight:900;text-transform:uppercase;letter-spacing:-.025em;line-height:.95}}
h1{{font-size:112px}}h2{{font-size:84px}}.y{{color:{Y}}}
.eb{{font-family:'JetBrains Mono';font-weight:700;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:{Y}}}
.lead{{font-size:34px;line-height:1.4;color:#D9D6CF;margin-top:34px}}
.row{{display:flex;gap:26px;align-items:flex-start;border-top:1px solid #2C3036;padding:24px 0}}
.ic{{width:64px;height:64px;flex:none;border:2.5px solid {Y};display:flex;align-items:center;justify-content:center}}
.ic svg{{width:36px;height:36px;stroke:{Y};fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}}
.row h3{{font-family:Archivo;font-weight:800;font-size:34px;text-transform:uppercase}}.row p{{font-size:27px;line-height:1.4;color:#C9C6BF;margin-top:6px}}
.tag{{display:inline-block;background:{Y};color:#121417;font-family:Archivo;font-weight:900;font-size:26px;padding:8px 16px;text-transform:uppercase}}
</style>'''
IC={'cam':'<path d="M4 8h4l2-3h4l2 3h4v11H4z"/><circle cx="12" cy="13" r="3.5"/>','up':'<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>','ruler':'<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>','pc':'<rect x="3" y="4" width="18" height="12"/><path d="M8 20h8M12 16v4"/>','crane':'<path d="M6 21V5h12M6 5l4-3M18 5v4M16 9h4v3h-4zM3 21h8"/>','pres':'<rect x="3" y="4" width="18" height="12"/><path d="M7 12l3-3 3 2 4-4M9 20l3-4 3 4"/>',
'trowel':'<path d="M14 4l6 6-8 8H6v-6z"/><path d="M3 21l3-3"/>','helmet':'<path d="M3 17h18M5 17a7 7 0 0114 0M10 10V6h4v4"/>','home':'<path d="M3 11l9-7 9 7M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>','hammer':'<path d="M14 4l6 6-2 2-6-6zM12 8l-9 9 2 2 9-9"/>','clock':'<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>','spark':'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>'}
def ic(k): return f'<div class="ic"><svg viewBox="0 0 24 24">{IC[k]}</svg></div>'
P=[];N=[0];T=9
def pg(inner,lab=''):
    N[0]+=1
    P.append(f'<section class="p"><div class="top"><div class="wm"><b>V4</b>PJ</div><span>{lab}</span></div>{inner}<div class="foot"><span>V4PJ · uma inovação da V4 Tecnologia</span><span>{N[0]:02d} / {T:02d}</span></div></section>')
def planta(w=900,h=520,col=Y):
    return f'''<svg viewBox="0 0 900 520" width="{w}" height="{h}" fill="none" stroke-linecap="square">
<g stroke="#F4F1EA" stroke-width="12"><path d="M40 40H560V250M560 330V480H40V40"/><path d="M560 40H860V480H640"/><path d="M300 40V200M300 280V480"/><path d="M560 250H700M780 250H860"/></g>
<g stroke="{col}" stroke-width="3"><path d="M300 200A80 80 0 0 1 380 280" stroke-dasharray="6 6"/><path d="M300 200H380"/><path d="M560 250A80 80 0 0 0 640 330"/><path d="M700 250A80 80 0 0 1 780 250" stroke-dasharray="6 6"/></g>
<g stroke="{col}" stroke-width="2" font-family="JetBrains Mono" font-size="20"><path d="M40 505H560M40 498V512M560 498V512"/><path d="M885 40V480M878 40H892M878 480H892"/></g>
<g fill="{col}" font-family="JetBrains Mono" font-size="20" font-weight="700"><text x="270" y="500" stroke="none" text-anchor="middle" style="paint-order:stroke" >5,20 m</text></g>
<g fill="#9AA0A6" font-family="JetBrains Mono" font-size="22"><text x="150" y="150">SALA</text><text x="140" y="180" font-size="17">18,4 m²</text><text x="400" y="400">COZINHA</text><text x="405" y="430" font-size="17">9,6 m²</text><text x="680" y="150">QUARTO</text><text x="680" y="180" font-size="17">12,0 m²</text><text x="700" y="390">BANHO</text></g></svg>'''

# 1
N[0]+=1
P.append(f'''<section class="p"><div class="top"><div class="wm"><b>V4</b>PJ</div><span>LANÇAMENTO</span></div>
<p class="eb">O futuro chegou à construção civil</p>
<h1 style="margin-top:26px">Da foto<br>ao <span class="y">projeto.</span></h1>
<p class="lead">E se você pudesse transformar uma simples fotografia em um ponto de partida para desenvolver um projeto?</p>
<div style="margin-top:56px;display:flex;align-items:center;gap:28px">
<div style="width:270px;height:330px;background:#F4F1EA;padding:14px 14px 56px;transform:rotate(-4deg);flex:none"><div style="width:100%;height:100%;background:#2A2E34;position:relative;overflow:hidden"><svg viewBox="0 0 240 260" width="100%" height="100%"><path d="M0 180L80 140H170L240 180V260H0z" fill="#3B4048"/><path d="M80 140V30H170V140" fill="#454B54"/><path d="M0 0L80 30V140L0 180z" fill="#353A41"/><path d="M240 0L170 30V140L240 180z" fill="#353A41"/><rect x="105" y="60" width="40" height="80" fill="#2A2E34"/><path d="M20 60L60 70V120L20 125z" fill="#5A616B"/></svg></div></div>
<svg width="90" height="40" viewBox="0 0 90 40"><path d="M0 20H80M66 6L82 20 66 34" stroke="{Y}" stroke-width="5" fill="none"/></svg>
<div style="flex:1">{planta(470,280)}</div></div>
<div class="foot"><span>Mais tecnologia · mais possibilidades · mais produtividade</span><span>01 / 09</span></div></section>''')
# 2
pg(f'''<p class="eb">O que é</p><h2 style="margin-top:22px">O sistema que<br>lê suas fotos<br><span class="y">e ajuda a projetar</span></h2>
<p class="lead" style="font-size:30px">O V4PJ usa tecnologia e inteligência artificial para auxiliar na criação de projetos e plantas a partir de fotografias e imagens enviadas por você.</p>
<div style="margin-top:40px">{"".join(f'<div class="row" style="align-items:center">{ic(a)}<h3 style="font-size:32px">{b}</h3></div>' for a,b in [("cam","Envie suas fotografias"),("ruler","Desenvolva plantas e projetos"),("pc","Use uma plataforma digital"),("crane","Organize ideias e propostas")])}</div>''','O QUE É')
# 3
st=[("cam","Capture","Tire fotos do ambiente, terreno, espaço ou estrutura."),("up","Envie","Adicione as imagens ao sistema V4PJ."),("ruler","Desenvolva","Use os recursos da plataforma para elaborar projetos e plantas."),("pres","Apresente","Use o material gerado para apresentar suas propostas e serviços.")]
pg(f'''<p class="eb">Como funciona</p><h2 style="margin-top:22px">Simples em<br><span class="y">4 passos</span></h2>
<div style="margin-top:44px">{"".join(f'<div class="row"><div style="font-family:Archivo;font-weight:900;font-size:76px;color:{Y};width:90px;line-height:.9">{i+1}</div><div><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate(st))}</div>
<p style="font-size:28px;margin-top:20px;color:#9AA0A6">Tudo isso em uma experiência 100% digital.</p>''','COMO FUNCIONA')
# 4
pub=[("trowel","Pedreiros","Mais recursos para apresentar ideias e propostas aos clientes."),("crane","Construtores","Apoio na organização e no desenvolvimento de projetos."),("helmet","Engenheiros","Uma ferramenta tecnológica complementar ao trabalho profissional."),("home","Arquitetos","Novas possibilidades para trabalhar com imagens e plantas."),("hammer","Reformas","Mais facilidade para apresentar ideias de transformação de ambientes.")]
pg(f'''<p class="eb">Para quem é</p><h2 style="margin-top:22px;font-size:76px">Feito para quem<br><span class="y">constrói</span></h2>
<div style="margin-top:34px">{"".join(f'<div class="row" style="padding:20px 0">{ic(a)}<div><h3 style="font-size:30px">{b}</h3><p style="font-size:25px">{c}</p></div></div>' for a,b,c in pub)}</div>''','PARA QUEM')
# 5
pg(f'''<p class="eb">Oportunidade</p><h2 style="margin-top:22px">Transforme<br>tecnologia em<br><span class="y">novos serviços</span></h2>
<p class="lead">Não é só para facilitar o seu trabalho. Os materiais desenvolvidos podem fazer parte dos serviços que você oferece aos seus clientes.</p>
<div style="margin-top:44px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px">{"".join(f'<div style="border:2px solid {Y};padding:26px 22px"><p style="font-family:Archivo;font-weight:900;font-size:30px;text-transform:uppercase;line-height:1.05">{a}</p><p style="font-size:22px;color:#C9C6BF;margin-top:10px;line-height:1.35">{b}</p></div>' for a,b in [("Amplie","seu portfólio"),("Apresente","propostas mais profissionais"),("Agregue","valor ao seu atendimento")])}</div>
<p style="font-size:30px;margin-top:40px;font-weight:600">O V4PJ pode ser mais uma ferramenta para <span class="y">impulsionar seu negócio.</span></p>''','OPORTUNIDADE')
# 6
pg(f'''<p class="eb">Agilidade</p><h2 style="margin-top:22px">Tecnologia que<br><span class="y">economiza tempo</span></h2>
<p class="lead">O mercado da construção civil exige cada vez mais organização, planejamento e agilidade.</p>
<div style="margin-top:50px;display:grid;grid-template-columns:1fr 1fr;gap:0;border:2px solid #2C3036">
<div style="padding:34px 30px;border-right:2px solid #2C3036"><p class="eb" style="color:#7D838A">Antes</p><p style="font-family:Archivo;font-weight:800;font-size:38px;margin-top:14px;text-transform:uppercase;color:#9AA0A6;line-height:1.05">Mais processos manuais</p></div>
<div style="padding:34px 30px;background:{Y};color:#121417"><p class="eb" style="color:#121417">Com o V4PJ</p><p style="font-family:Archivo;font-weight:900;font-size:38px;margin-top:14px;text-transform:uppercase;line-height:1.05">Mais trabalho com tecnologia</p></div></div>
<p style="font-size:28px;margin-top:40px;color:#C9C6BF;line-height:1.45">Uma solução digital para auxiliar no desenvolvimento de projetos, com menos dependência de processos manuais em determinadas etapas.</p>''','TEMPO')
# 7
def plano(nome,itens,preco,dest):
    bg=Y if dest else 'transparent'; fg='#121417' if dest else '#F4F1EA'
    return f'''<div style="border:3px solid {Y};background:{bg};color:{fg};padding:40px 34px;display:flex;flex-direction:column"><p style="font-family:'JetBrains Mono';font-weight:700;font-size:20px;letter-spacing:.1em">PLANO</p><p style="font-family:Archivo;font-weight:900;font-size:50px;text-transform:uppercase;line-height:1;margin-top:6px">{nome}</p>
<div style="margin-top:26px;flex:1">{"".join(f'<p style="font-size:25px;line-height:1.35;padding:12px 0;border-top:1px solid {"rgba(18,20,23,.25)" if dest else "#2C3036"}">✓&nbsp; {x}</p>' for x in itens)}</div>
<p style="font-family:'JetBrains Mono';font-size:18px;margin-top:20px;letter-spacing:.08em">INVESTIMENTO</p><p style="font-family:Archivo;font-weight:900;font-size:56px;line-height:1;white-space:nowrap">R$ {preco}</p></div>'''
pg(f'''<p class="eb">Planos</p><h2 style="margin-top:22px">Conheça<br>os <span class="y">planos</span></h2>
<div style="margin-top:50px;display:grid;grid-template-columns:1fr 1fr;gap:22px;height:720px">{plano("Profissional",["6 meses de acesso","Até 10 projetos","Recursos da plataforma V4PJ"],"699,00",False)}{plano("Completo",["6 meses de acesso","Estrutura de uso profissional","Mais possibilidades para seus projetos"],"3.000,00",True)}</div>''','PLANOS')
# 8
pg(f'''<p class="eb">Oferta de lançamento</p><h2 style="margin-top:22px;font-size:96px">Quer pagar<br><span class="y">menos?</span></h2>
<p class="lead">A V4 preparou uma condição especial para quem ajudar a divulgar o lançamento do V4PJ.</p>
<div style="margin-top:46px;background:{Y};color:#121417;padding:44px 40px;position:relative"><p style="font-family:'JetBrains Mono';font-weight:700;font-size:22px;letter-spacing:.1em">COMPARTILHOU, GANHOU</p>
<p style="font-family:Archivo;font-weight:900;font-size:150px;line-height:.9;margin-top:14px;letter-spacing:-.04em">R$ 100</p><p style="font-family:Archivo;font-weight:900;font-size:44px;text-transform:uppercase">de desconto na contratação</p></div>
<div class="row" style="margin-top:30px;border:0;align-items:center">{ic("clock")}<p style="font-size:28px;line-height:1.4">A partir de <b class="y">10 de janeiro de 2027</b>, compartilhe a divulgação oficial do produto e garanta o desconto.</p></div>''','OFERTA')
# 9
N[0]+=1
P.append(f'''<section class="p" style="background:{Y};color:#121417"><div class="top"><div class="wm"><b style="background:#121417;color:{Y}">V4</b>PJ</div><span style="color:#121417">UMA INOVAÇÃO DA V4 TECNOLOGIA</span></div>
<p class="eb" style="color:#121417">A construção civil está evoluindo</p><h1 style="margin-top:26px;font-size:104px">O próximo<br>projeto pode<br>começar aqui.</h1>
<p style="font-size:34px;line-height:1.4;margin-top:34px;font-weight:500">Não fique de fora dessa evolução. Conheça o V4PJ e descubra novas possibilidades para o seu trabalho.</p>
<div style="margin-top:56px;border-top:3px solid #121417;padding-top:30px"><p style="font-family:Archivo;font-weight:900;font-size:40px;text-transform:uppercase;line-height:1.1">Fotografia, tecnologia e projetos em um só lugar.</p>
<div style="margin-top:34px;display:inline-flex;align-items:center;gap:18px;background:#121417;color:{Y};padding:22px 30px"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{Y}" stroke-width="2.2"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/></svg><span style="font-family:Archivo;font-weight:900;font-size:32px;text-transform:uppercase">Entre em contato e conheça o sistema</span></div></div>
<div class="foot" style="color:#121417;border-color:rgba(18,20,23,.3)"><span>V4PJ · uma inovação da V4 Tecnologia</span><span>09 / 09</span></div></section>''')
open('v4pj.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>V4PJ</title>'+CSS+'</head><body>'+''.join(P)+'</body></html>')
print(len(P))
