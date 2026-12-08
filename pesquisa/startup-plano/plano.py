import base64, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LOGO = 'data:image/png;base64,' + base64.b64encode(open('../cards/logo.png', 'rb').read()).decode()
NAVY, BLUE, CYAN, GREEN, LIME, AMBER, ORANGE, MAG = '#263053', '#1354b2', '#019be5', '#0fb053', '#96ca39', '#ffa229', '#fe8439', '#d52d6b'
PAL = [BLUE, CYAN, GREEN, LIME, AMBER, ORANGE, MAG]


def f(v, d=0):
    s = f'{v:,.{d}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


def mi(v): return 'R$ ' + f(v / 1e6, 1) + ' mi'


# ---------------- modelo financeiro (premissas explícitas) ----------------
P = dict(setup=55000, mrr=2500, churn=0.12, novos=[40, 90, 180], custo_setup=0.45, custo_rec=0.18,
         equipe=[1.10e6, 2.30e6, 4.10e6], vendas_pct=0.12, adm=[0.35e6, 0.55e6, 0.85e6], cac=6000)
anos = ['2027', '2028', '2029']
fin = []
base = 0
for i, n in enumerate(P['novos']):
    ini = base * (1 - P['churn'])
    fim = ini + n
    medio = (ini + fim) / 2
    r_setup = n * P['setup']
    r_rec = medio * P['mrr'] * 12
    rec = r_setup + r_rec
    cpv = r_setup * P['custo_setup'] + r_rec * P['custo_rec']
    lb = rec - cpv
    vend = rec * P['vendas_pct'] + n * P['cac']
    desp = P['equipe'][i] + P['adm'][i] + vend
    ebitda = lb - desp
    fin.append(dict(ano=anos[i], clientes=round(fim), novos=n, r_setup=r_setup, r_rec=r_rec, rec=rec, cpv=cpv, lb=lb, desp=desp, ebitda=ebitda,
                    arr=fim * P['mrr'] * 12, mb=lb / rec))
    base = fim
ltv = P['mrr'] * 12 * (1 - P['custo_rec']) / P['churn'] + P['setup'] * (1 - P['custo_setup'])
cac_total = P['cac'] + P['setup'] * P['vendas_pct']
json.dump(dict(premissas=P, anos=fin, ltv=ltv, cac=cac_total), open('modelo.json', 'w'), ensure_ascii=False, indent=1)

CSS = f'''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800;900&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500&display=swap"><style>
@page{{size:1280px 720px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:{NAVY};background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.s{{width:1280px;height:720px;position:relative;overflow:hidden;break-after:page;padding:100px 64px 60px;background:#fff}}
.hd{{position:absolute;left:64px;right:64px;top:28px;display:flex;justify-content:space-between;align-items:center}}
.hd img{{height:36px}}.hd span{{font-family:'IBM Plex Mono';font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6b7390}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:5px;display:flex}}.bar i{{flex:1}}
.ft{{position:absolute;left:64px;right:64px;bottom:18px;display:flex;justify-content:space-between;font-size:10.5px;color:#8a90a6}}
h1,h2,h3{{font-family:Montserrat,sans-serif;font-weight:800;letter-spacing:-.015em}}
h2{{font-size:38px;line-height:1.1;max-width:1050px}}h3{{font-size:19px;line-height:1.25}}
.k{{font-family:'IBM Plex Mono';font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:{CYAN}}}
.lead{{font-size:17px;line-height:1.55;color:#3c4466;max-width:980px;margin-top:12px}}
p{{font-size:14px;line-height:1.55}}.g{{color:#6b7390}}
.c2{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}.c3{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}}.c4{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.card{{border:1px solid #e3e6ee;border-radius:14px;padding:18px 20px;background:#fff}}
.soft{{background:#f4f6fa;border-radius:14px;padding:18px 20px}}
.dark{{background:{NAVY};color:#fff;border-radius:14px;padding:18px 20px}}.dark .g{{color:#b9c0d8}}
.big{{font-family:Montserrat;font-weight:900;font-size:44px;line-height:1;letter-spacing:-.02em}}
.top{{border-top:5px solid {BLUE}}}
table{{width:100%;border-collapse:collapse;font-size:13px}}th{{font-family:'IBM Plex Mono';font-weight:500;font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:#6b7390;text-align:left;border-bottom:2px solid {NAVY};padding:7px 8px}}
td{{padding:8px;border-bottom:1px solid #e6e8ef;vertical-align:top;line-height:1.4}}td.r,th.r{{text-align:right}}
ul.b{{list-style:none}}ul.b li{{font-size:14px;line-height:1.5;padding:6px 0 6px 18px;position:relative;border-bottom:1px solid #eef0f5}}ul.b li:before{{content:"";position:absolute;left:0;top:13px;width:8px;height:8px;border-radius:2px;background:{CYAN}}}
.pill{{display:inline-block;font-size:11px;font-weight:700;padding:4px 10px;border-radius:999px;color:#fff}}
.src{{font-size:10.5px;color:#8a90a6;margin-top:10px}}
</style>'''
BAR = '<div class="bar">' + ''.join(f'<i style="background:{c}"></i>' for c in [NAVY] + PAL) + '</div>'
S = []; N = [0]


def pg(sec, inner, src=''):
    N[0] += 1
    S.append(f'<section class="s"><div class="hd"><img src="{LOGO}" alt="DigitalGov"><span>{sec}</span></div>{inner}<div class="ft"><span>{src or "Acervo Vivo · DigitalGov · Plano de negócios 2027–2029"}</span><span>{N[0]:02d}</span></div>{BAR}</section>')


def kpi(n, l, c=NAVY): return f'<div class="card top" style="border-top-color:{c}"><p class="big" style="color:{c};font-size:38px;white-space:nowrap">{n}</p><p style="margin-top:10px">{l}</p></div>'


def hbars(items, mx, suf=''):
    return ''.join(f'<div style="display:grid;grid-template-columns:200px 1fr 80px;gap:12px;align-items:center;margin-top:9px"><span style="font-size:13px">{l}</span><div style="height:18px;background:#eef1f6;border-radius:4px"><div style="height:100%;width:{v/mx*100:.1f}%;background:{c};border-radius:4px"></div></div><b style="text-align:right;font-size:14px">{f(v)}{suf}</b></div>' for l, v, c in items)


# 1 CAPA
N[0] += 1
S.append(f'''<section class="s" style="padding:0;background:#fff">
<svg width="560" height="720" style="position:absolute;right:0;top:0">{"".join(f'<rect x="{40+x*52}" y="{30+y*52}" width="42" height="42" rx="6" fill="{PAL[(x*3+y)%7]}" opacity="{0.15+0.85*((x+y)%5)/4:.2f}"/>' for y in range(13) for x in range(10) if (x*7+y*3)%4!=0 and x+y>3)}</svg>
<div style="position:absolute;left:64px;top:56px"><img src="{LOGO}" style="height:58px"></div>
<div style="position:absolute;left:64px;top:210px;width:640px"><p class="k">Plano de negócios · Concurso de startups · Dezembro de 2026</p>
<h1 style="font-size:74px;line-height:1;margin-top:16px">Acervo Vivo</h1>
<p style="font-family:Montserrat;font-weight:700;font-size:26px;line-height:1.3;margin-top:16px;color:{BLUE}">O arquivo público que trabalha sozinho.</p>
<p class="lead" style="font-size:17px">Digitalização com validade legal, gestão de documentos e inteligência artificial para prefeituras e câmaras, em assinatura mensal e funcionando até sem internet.</p></div>
<div style="position:absolute;left:64px;bottom:46px;display:flex;gap:36px;font-size:12.5px;color:#6b7390"><span>Empresa: <b style="color:{NAVY}">DigitalGov</b></span><span>CNPJ 24.361.188/0001-61</span><span>Dados: PNCP, IBGE e pesquisa própria</span></div>{BAR}</section>''')

# 2 pitch em 1 minuto
pg('Resumo', f'''<p class="k">Pitch em um minuto</p><h2 style="margin-top:8px">5.570 municípios guardam a memória pública em papel. Nós transformamos esse papel em informação viva.</h2>
<div class="c4" style="margin-top:30px">{kpi("≈ 93", "editais de digitalização por mês no Brasil, no ritmo de out–nov/2026", BLUE)}{kpi("52%", "são compras por dispensa: venda rápida, sem disputa longa", GREEN)}{kpi("40%", "dos editais já pedem software, e não só escanear: receita recorrente", ORANGE)}{kpi("R$ 12,4 mi", "já vencidos pela DigitalGov em contratos públicos de 2024 a 2026", MAG)}</div>
<div class="dark" style="margin-top:22px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">
<div><p class="k" style="color:{LIME}">Problema</p><p style="margin-top:6px">Arquivos lotados, documento que some, pedido de informação sem resposta e prazo da Lei 14.133 batendo à porta.</p></div>
<div><p class="k" style="color:{LIME}">Solução</p><p style="margin-top:6px">Digitalizamos com validade legal e entregamos um acervo que se organiza, responde perguntas e cumpre a lei sozinho.</p></div>
<div><p class="k" style="color:{LIME}">Pedido</p><p style="margin-top:6px">R$ 1,5 milhão para levar o produto a 4 estados e chegar a {fin[2]["clientes"]} clientes e {mi(fin[2]["arr"])} de receita recorrente anual em 2029.</p></div></div>''', 'PNCP: amostra de 221 editais de digitalização (set–nov/2026); vendas da DigitalGov no PNCP')

# 3 missão visão valores
pg('Identidade', f'''<h2>Missão, visão e valores</h2>
<div class="c3" style="margin-top:28px">
<div class="card top" style="border-top-color:{BLUE}"><p class="k">Missão</p><p style="font-family:Montserrat;font-weight:700;font-size:20px;line-height:1.35;margin-top:10px">Fazer com que cada documento público seja encontrado em segundos, por qualquer servidor ou cidadão, em qualquer município do Brasil.</p></div>
<div class="card top" style="border-top-color:{GREEN}"><p class="k">Visão 2030</p><p style="font-family:Montserrat;font-weight:700;font-size:20px;line-height:1.35;margin-top:10px">Ser a plataforma de memória pública de 1.000 municípios e câmaras, do interior de Minas às cidades ribeirinhas da Amazônia.</p></div>
<div class="card top" style="border-top-color:{ORANGE}"><p class="k">Propósito</p><p style="font-family:Montserrat;font-weight:700;font-size:20px;line-height:1.35;margin-top:10px">Transparência que funciona na prática: menos papel perdido, mais resposta ao cidadão e mais controle do dinheiro público.</p></div></div>
<div class="c4" style="margin-top:20px">{"".join(f'<div class="soft"><h3 style="color:{c}">{a}</h3><p style="margin-top:6px">{b}</p></div>' for a, b, c in [("Simples", "Feito para quem tem pouca equipe e pouca internet.", BLUE), ("Legal", "Tudo conforme Decreto 10.278, LGPD e Lei de Acesso.", GREEN), ("Aberto", "Dados do órgão são do órgão. Sem aprisionamento.", AMBER), ("Medido", "Cada contrato vira resultado em números.", MAG)])}</div>''')

# 4 problema
pg('Problema', f'''<div class="c2"><div><p class="k">O problema</p><h2 style="margin-top:8px">O Brasil público ainda roda em papel</h2>
<ul class="b" style="margin-top:20px"><li><b>Arquivos lotados</b> com mofo, cheia e risco de incêndio: a memória do município se perde.</li>
<li><b>Pedidos da Lei de Acesso</b> e auditorias do tribunal de contas exigem achar documentos rápido.</li>
<li><b>Lei 14.133:</b> atos de licitação devem ser digitais. Municípios de até 20 mil habitantes têm prazo até <b>abril de 2027</b> para cumprir as regras de divulgação.</li>
<li><b>Pouca gente:</b> câmaras e prefeituras pequenas não têm arquivista nem equipe de TI.</li>
<li><b>Internet fraca</b> no interior e na Amazônia: sistemas que só funcionam online não servem.</li></ul></div>
<div><div class="dark"><p class="k" style="color:{LIME}">Quanto custa não resolver</p><p style="font-family:Montserrat;font-weight:700;font-size:21px;line-height:1.4;margin-top:10px">Horas de servidor procurando papel, multas e apontamentos do tribunal de contas, pedidos de informação sem resposta e risco de perder o histórico do município num único incêndio.</p></div>
<div class="soft" style="margin-top:16px"><p class="k">Quem sente</p><p style="margin-top:6px">Secretários de administração, controladores, presidentes de câmara, procuradores e o cidadão que pede um documento e espera semanas.</p></div></div></div>''', 'Leis 14.133/2021, 12.527/2011, 13.709/2018; Decreto 10.278/2020')

# 5 solução
pg('Solução', f'''<p class="k">A solução</p><h2 style="margin-top:8px">Acervo Vivo: digitalizar, organizar e fazer o acervo responder</h2>
<div class="c4" style="margin-top:26px">{"".join(f'<div class="card top" style="border-top-color:{c}"><p class="big" style="font-size:34px;color:{c}">{n}</p><h3 style="margin-top:8px">{a}</h3><p style="margin-top:8px">{b}</p></div>' for n, a, b, c in [("1", "Digitaliza", "Equipe e scanner vão ao órgão. Imagem com validade legal, assinatura e metadados.", BLUE), ("2", "Organiza", "IA lê cada página, classifica, indexa e aplica a tabela de temporalidade.", GREEN), ("3", "Responde", "Busca por pergunta: “qual contrato do transporte escolar vence este ano?”.", ORANGE), ("4", "Cumpre a lei", "Publica no portal de transparência, controla prazos e protege dados pessoais.", MAG)])}</div>
<div class="soft" style="margin-top:20px;display:flex;gap:30px;align-items:center"><p style="font-family:Montserrat;font-weight:800;font-size:18px;white-space:nowrap">Funciona offline</p><p>O aplicativo digitaliza e consulta sem internet e sincroniza quando o sinal volta. Pensado para os 62 municípios do Amazonas e para o interior do país.</p></div>''')

# 6 produto módulos
mods = [("Captura", "Digitalização em lote e pelo celular, OCR em português, assinatura digital ICP-Brasil", BLUE), ("Classificação IA", "Tipo de documento, órgão, datas, valores e partes extraídos automaticamente", CYAN),
        ("Busca e Assistente", "Pergunta em linguagem comum com resposta que cita o documento de origem", GREEN), ("Temporalidade", "Prazos de guarda e descarte seguro conforme a lei de arquivos", LIME),
        ("Transparência", "Publicação automática no portal e no PNCP; pedidos da Lei de Acesso com prazo", AMBER), ("LGPD", "Detecta CPF e dados sensíveis, tarja na publicação e registra cada acesso", ORANGE),
        ("Offline", "App que funciona sem internet e sincroniza em pacotes pequenos", MAG), ("Painel do gestor", "Quantos documentos, quanto espaço liberado, pedidos atendidos no prazo", NAVY)]
pg('Produto', f'''<h2>O produto em 8 módulos</h2><div class="c4" style="margin-top:22px">{"".join(f'<div class="card" style="border-left:5px solid {c};padding:14px 16px"><h3 style="font-size:16.5px;color:{c}">{a}</h3><p style="margin-top:6px;font-size:13px">{b}</p></div>' for a, b, c in mods)}</div>
<div class="c3" style="margin-top:18px"><div class="soft"><p class="k">Tecnologia</p><p style="margin-top:6px">Nuvem no Brasil, OCR e modelos de linguagem com dados isolados por cliente, banco com busca semântica.</p></div><div class="soft"><p class="k">Validade legal</p><p style="margin-top:6px">Decreto 10.278/2020 e Lei 13.874/2019: o digital pode substituir o papel, com requisitos técnicos.</p></div><div class="soft"><p class="k">Propriedade intelectual</p><p style="margin-top:6px">Registro do software e da marca no INPI como parte do plano.</p></div></div>''')

# 7 protótipo
pg('Produto', f'''<p class="k">Protótipo de tela</p><h2 style="margin-top:6px;font-size:30px">Como o servidor usa o Acervo Vivo</h2>
<div style="border:1.5px solid {NAVY};border-radius:12px;margin-top:16px;overflow:hidden"><div style="height:30px;background:#f4f6fa;border-bottom:1px solid #e3e6ee;display:flex;align-items:center;gap:6px;padding:0 12px;font-size:11px;color:#6b7390"><i style="width:10px;height:10px;border-radius:50%;background:{MAG};display:block"></i><i style="width:10px;height:10px;border-radius:50%;background:{AMBER};display:block"></i><i style="width:10px;height:10px;border-radius:50%;background:{GREEN};display:block"></i><span style="margin-left:10px">acervovivo.app · Câmara Municipal de Exemplo</span><span style="margin-left:auto;background:#fff4d6;color:#8a5a00;padding:2px 8px;border-radius:6px">offline · 214 páginas aguardando envio</span></div>
<div style="display:grid;grid-template-columns:220px 1.3fr 1fr;min-height:400px">
<div style="background:{NAVY};color:#fff;padding:16px;font-size:13px;line-height:2.1">{"".join(f"<div style='opacity:{1 if i==1 else .7}'>{x}</div>" for i, x in enumerate(["Início", "Busca e assistente", "Digitalizar", "Temporalidade", "Transparência", "Pedidos LAI · 3 no prazo", "LGPD", "Painel"]))}</div>
<div style="padding:16px"><div style="border:1px solid #dfe3ec;border-radius:10px;padding:10px 12px;font-size:13px;color:#6b7390">🔎 leis municipais sobre transporte escolar desde 2015</div>
{"".join(f'<div style="border:1px solid #e6e8ef;border-radius:10px;padding:10px 12px;margin-top:9px;font-size:12.5px"><b>{a}</b><br><span class="g">{b}</span></div>' for a, b in [("Lei 1.245/2016 · Transporte escolar rural", "Legislativo · 6 páginas · guarda permanente"), ("Lei 1.402/2019 · Altera a Lei 1.245", "Legislativo · 2 páginas"), ("Ata da sessão de 14/03/2019", "Plenário · 11 páginas · cita a Lei 1.402"), ("Contrato 008/2024 · Transporte escolar", "Executivo · 22 páginas · vence 31/01/2027")])}</div>
<div style="padding:16px;background:#f4f6fa"><p class="k">Assistente</p><p style="background:#fff;border-radius:10px;padding:10px;margin-top:8px;font-size:13px">Quais leis tratam do transporte escolar e o que mudou?</p>
<p style="font-size:13px;margin-top:10px;line-height:1.55">São 2 leis. A <b>1.245/2016</b> criou o transporte escolar rural. A <b>1.402/2019</b> incluiu o transporte fluvial e mudou o valor por aluno.</p><p class="g" style="font-size:11px;margin-top:6px">Fontes: Lei 1.245/2016, art. 2º; Lei 1.402/2019, art. 1º</p>
<div style="background:{BLUE};color:#fff;border-radius:8px;padding:8px;text-align:center;font-weight:700;margin-top:12px;font-size:13px">Publicar no portal de transparência</div></div></div></div><p class="src">Tela ilustrativa com dados fictícios.</p>''')

# 8 cruzamento de dados
cz = [("Demanda", "≈ 93 editais de digitalização por mês; R$ 250,6 mi estimados em 3 meses", "PNCP, 221 editais"),
      ("Forma de compra", "52% por dispensa; valor mediano R$ 63.500, logo abaixo do teto de R$ 65.492,11", "PNCP, 221 editais"),
      ("Recorrência", "40% dos editais de digitalização pedem software; 59 de 108 licitações abertas de serviços de software pagam fixo mensal", "PNCP, 221 + 108 editais"),
      ("Lacuna", "Só 1 em 221 editais cita LGPD no objeto: diferencial ainda não disputado", "PNCP, 221 editais"),
      ("Calendário", "Prazo de abril de 2027 para municípios até 20 mil habitantes; out–nov concentram compras", "Lei 14.133; PNCP"),
      ("Planejamento 2027", "Órgãos já previram R$ 6,57 mi em digitalização nos planos de 2027; 45 de 61 ainda não publicaram", "PNCP, PCA 2027"),
      ("Território", "Amazonas: 62 municípios, internet fraca, PRODAM contratou R$ 46,9 mi em plataforma no-code e licita IA", "IBGE; DOE-AM; PNCP"),
      ("Tração", "R$ 12,4 mi vencidos; ata de Araçuaí de R$ 10,98 mi permite adesão", "PNCP, CNPJ da DigitalGov")]
pg('Cruzamento de dados', f'''<h2 style="font-size:32px">O que os dados dizem quando cruzados</h2>
<table style="margin-top:16px"><tr><th style="width:17%">Dimensão</th><th>Evidência</th><th style="width:22%">Fonte</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td class='g'>{c}</td></tr>" for a, b, c in cz)}</table>
<div class="dark" style="margin-top:14px;padding:14px 20px"><p><b style="color:{LIME}">Conclusão:</b> há demanda constante, compra rápida por dispensa, desejo crescente por software e uma lacuna em LGPD e IA. Quem juntar digitalização com assinatura de software ganha receita recorrente num mercado que já compra todo mês.</p></div>''')

# 9 gráfico demanda
pg('Mercado', f'''<div class="c2"><div><p class="k">A demanda está aquecida</p><h2 style="margin-top:8px;font-size:32px">Editais de digitalização por mês</h2>
<div style="margin-top:20px">{hbars([("Setembro de 2026", 35, "#c4cbe0"), ("Outubro de 2026", 90, CYAN), ("Novembro (até 26)", 96, BLUE)], 96)}</div>
<p class="g" style="margin-top:12px;font-size:12.5px">Setembro está subestimado: a amostra começa no fim de agosto e uma página da consulta falhou.</p>
<p class="k" style="margin-top:26px">Como compram</p>{hbars([("Dispensa", 116, GREEN), ("Pregão eletrônico", 96, BLUE), ("Inexigibilidade", 7, AMBER)], 116)}</div>
<div><p class="k">Quem compra</p>{hbars([("Prefeituras", 80, BLUE), ("Câmaras municipais", 49, MAG), ("Outros órgãos", 35, "#c4cbe0"), ("Governos estaduais", 14, CYAN), ("Educação", 10, GREEN), ("Saúde", 9, LIME), ("Saneamento", 8, AMBER), ("Previdência", 7, ORANGE)], 80)}
<div class="soft" style="margin-top:18px"><p><b>72% das compras são municipais.</b> As câmaras são 22%: arquivo antigo, pouca equipe e compra por dispensa.</p></div></div></div>''', 'PNCP: amostra de 221 editais de digitalização publicados de set. a nov. de 2026')

# 10 TAM SAM SOM
ent = 5570 * 2
tam = ent * 30000
pg('Tamanho do mercado', f'''<h2>Tamanho do mercado</h2><div style="display:grid;grid-template-columns:1fr 1.1fr;gap:36px;margin-top:20px;align-items:center">
<svg viewBox="0 0 460 420" width="460" height="420"><circle cx="230" cy="210" r="200" fill="{BLUE}" opacity=".12"/><circle cx="230" cy="260" r="140" fill="{BLUE}" opacity=".25"/><circle cx="230" cy="310" r="80" fill="{BLUE}"/>
<text x="230" y="60" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" fill="{NAVY}">TAM · R$ 334 mi/ano</text><text x="230" y="160" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="18" fill="{NAVY}">SAM · R$ 128 mi/ano</text><text x="230" y="305" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="17" fill="#fff">SOM 2029</text><text x="230" y="328" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="17" fill="#fff">{mi(fin[2]["rec"])}</text></svg>
<div><div class="card top" style="border-top-color:{BLUE}"><h3>TAM · mercado total recorrente</h3><p style="margin-top:6px">5.570 prefeituras + 5.570 câmaras = {f(ent)} órgãos × R$ 2.500/mês de software = <b>R$ 334 mi por ano</b>, sem contar estados, autarquias e a digitalização em si.</p></div>
<div class="card top" style="border-top-color:{CYAN};margin-top:12px"><h3>SAM · onde vamos atuar</h3><p style="margin-top:6px">MG (853), SP (645), BA (417) e MA (217): 2.132 municípios × 2 órgãos × R$ 30 mil/ano = <b>R$ 128 mi por ano</b>. São 4 dos 5 estados que mais compram digitalização.</p></div>
<div class="card top" style="border-top-color:{GREEN};margin-top:12px"><h3>SOM · meta em 3 anos</h3><p style="margin-top:6px">{fin[2]["clientes"]} clientes em 2029 (cerca de 7% do SAM), com receita de {mi(fin[2]["rec"])} no ano.</p></div>
<p class="src">A digitalização avulsa soma mais: os 221 editais de set–nov/2026 estimaram R$ 250,6 mi em 3 meses.</p></div></div>''', 'IBGE (número de municípios); PNCP; premissas de preço do plano')

# 11 concorrência
pg('Concorrência', f'''<h2>Concorrência e diferencial</h2>
<table style="margin-top:18px"><tr><th style="width:24%">Quem disputa hoje</th><th>Digitaliza</th><th>Software recorrente</th><th>IA e busca por pergunta</th><th>Offline</th><th>LGPD integrada</th><th>Venda por dispensa</th></tr>
{"".join(f"<tr><td><b>{a}</b></td>" + "".join(f"<td style='font-size:16px;color:{GREEN if x=='●' else ('#c4cbe0' if x=='○' else AMBER)}'>{x}</td>" for x in b) + "</tr>" for a, b in [("Empresas de digitalização tradicionais", "●○○○○●"), ("Sistemas de gestão pública (ERP municipal)", "○●○○◐○"), ("GED genérico de mercado", "○●◐○◐○"), ("Grandes empresas de TI", "◐●●○●○"), ("Acervo Vivo · DigitalGov", "●●●●●●")])}</table>
<p class="g" style="font-size:12px;margin-top:8px">● atende · ◐ atende em parte · ○ não atende. Comparação por categoria de concorrente, a partir dos objetos dos editais.</p>
<div class="c3" style="margin-top:16px"><div class="soft"><h3 style="color:{BLUE}">Pacote que cabe na dispensa</h3><p style="margin-top:6px">Oferta pronta até R$ 65 mil: contrato em semanas.</p></div><div class="soft"><h3 style="color:{GREEN}">Atestados reais</h3><p style="margin-top:6px">Contratos entregues em Minas viram prova técnica para novos editais.</p></div><div class="soft"><h3 style="color:{MAG}">LGPD + IA</h3><p style="margin-top:6px">Ninguém leva isso junto: só 1 de 221 editais cita LGPD.</p></div></div>''')

# 12 modelo de negócio
pg('Modelo de negócio', f'''<h2>Como ganhamos dinheiro</h2><div class="c3" style="margin-top:22px">
<div class="card top" style="border-top-color:{BLUE}"><p class="k">Entrada</p><h3 style="margin-top:6px">Digitalização + implantação</h3><p class="big" style="font-size:34px;margin-top:10px;color:{BLUE}">R$ 35–64 mil</p><p style="margin-top:8px">Pacote fechado abaixo do teto da dispensa: até 100 mil páginas + 12 meses de software.</p></div>
<div class="card top" style="border-top-color:{GREEN}"><p class="k">Recorrente</p><h3 style="margin-top:6px">Assinatura Acervo Vivo</h3><p class="big" style="font-size:34px;margin-top:10px;color:{GREEN}">R$ 1,5–8 mil/mês</p><p style="margin-top:8px">Software, armazenamento, IA, suporte e atualização legal. Média do plano: R$ 2.500/mês.</p></div>
<div class="card top" style="border-top-color:{ORANGE}"><p class="k">Escala</p><h3 style="margin-top:6px">Atas e consórcios</h3><p class="big" style="font-size:34px;margin-top:10px;color:{ORANGE}">R$ 0,3–1,5 mi</p><p style="margin-top:8px">Prefeituras médias por pregão; consórcios atendem dezenas de municípios com um único processo.</p></div></div>
<div class="dark" style="margin-top:18px"><p><b style="color:{LIME}">Por que funciona:</b> a digitalização paga a entrada e gera caixa; a assinatura fica. Em 2029, {f(fin[2]["r_rec"]/fin[2]["rec"]*100)}% da receita já é recorrente.</p></div>''', 'Faixas a partir dos valores dos editais do PNCP; preço médio é premissa do plano')

# 13 unit economics
pg('Economia da unidade', f'''<h2>Economia de cada cliente</h2><div class="c4" style="margin-top:24px">{kpi("R$ " + f(P["setup"]/1000) + " mil", "entrada média (digitalização + implantação)", BLUE)}{kpi("R$ " + f(P["mrr"]/1000, 1) + " mil", "assinatura mensal média", GREEN)}{kpi("R$ " + f(cac_total/1000, 1) + " mil", "custo para conquistar um cliente (CAC)", ORANGE)}{kpi("R$ " + f(ltv/1000) + " mil", "valor do cliente ao longo da vida (LTV)", MAG)}</div>
<div class="c2" style="margin-top:20px"><div class="soft"><h3>LTV / CAC = {f(ltv/cac_total, 0)}x</h3><p style="margin-top:6px">Acima de 3x já é considerado saudável. O CAC é baixo porque a demanda chega pelo PNCP: o cliente publica o que quer comprar.</p></div>
<div class="soft"><h3>Retorno do CAC na entrada</h3><p style="margin-top:6px">A margem da digitalização (R$ {f(P["setup"]*(1-P["custo_setup"])/1000)} mil) paga o custo de aquisição já no primeiro contrato. A assinatura é lucro desde o 1º mês.</p></div></div>
<p class="src">Premissas: perda de {f(P["churn"]*100)}% dos clientes ao ano; custo da digitalização {f(P["custo_setup"]*100)}% da entrada; custo do software {f(P["custo_rec"]*100)}% da assinatura; CAC = R$ {f(P["cac"])} de prospecção + {f(P["vendas_pct"]*100)}% de comissão.</p>''')

# 14 go-to-market
pg('Estratégia comercial', f'''<h2>Como vamos vender</h2><div class="c4" style="margin-top:22px">{"".join(f'<div class="card top" style="border-top-color:{c}"><h3 style="color:{c}">{a}</h3><p style="margin-top:8px">{b}</p></div>' for a, b, c in [("Monitor diário do PNCP", "Robô que lê todos os editais e cotações do dia e responde em 24 horas.", BLUE), ("Programa Câmaras", "Kit para câmaras: acervo legislativo, atas e leis. 5.570 câmaras no país.", MAG), ("Carona na ata", "Ata de registro de preço de Araçuaí permite adesão de outros órgãos, dentro da lei.", GREEN), ("Consórcios", "Um processo, dezenas de municípios atendidos.", ORANGE)])}</div>
<div class="c4" style="margin-top:14px">{"".join(f'<div class="card top" style="border-top-color:{c}"><h3 style="color:{c}">{a}</h3><p style="margin-top:8px">{b}</p></div>' for a, b, c in [("Atestados que vendem", "Cada entrega vira atestado técnico e caso de sucesso com números.", CYAN), ("Calendário de compras", "Out–nov concentram compras: propostas prontas em setembro.", AMBER), ("Novos estados", "SP, BA e MA com representante local; Amazonas como projeto-piloto offline.", LIME), ("Parceiros", "Escritórios de contabilidade pública e consultorias que já atendem municípios.", NAVY)])}</div>''', 'Estratégia do relatório DigitalGov 2026 a partir dos dados do PNCP')

# 15 tração
pg('Tração', f'''<div class="c2"><div><p class="k">Já vendemos para governo</p><h2 style="margin-top:8px">R$ 12,4 milhões vencidos de 2024 a 2026</h2>
<svg viewBox="0 0 520 260" style="width:100%;margin-top:16px">{"".join(f'<rect x="{60+i*160}" y="{230-v/11*190}" width="100" height="{v/11*190}" rx="6" fill="{c}"/><text x="{110+i*160}" y="{220-v/11*190}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" fill="{NAVY}">R$ {f(v,1)} mi</text><text x="{110+i*160}" y="252" text-anchor="middle" font-family="Inter" font-size="14" fill="#6b7390">{a}</text>' for i, (a, v, c) in enumerate([("2024", 0.18, CYAN), ("2025", 10.98, BLUE), ("2026", 1.28, GREEN)]))}</svg></div>
<div><table><tr><th>Ano</th><th>Órgão</th><th class="r">Valor</th></tr><tr><td>2026</td><td>Prefeitura de Ibiá · solução integrada e LGPD</td><td class="r">R$ 1.179.000</td></tr><tr><td>2026</td><td>Prefeitura de Cordisburgo · digitalização e software</td><td class="r">R$ 99.990</td></tr><tr><td>2025</td><td>Prefeitura de Araçuaí · ata de registro de preço</td><td class="r">R$ 10.980.650</td></tr><tr><td>2024</td><td>Santo Antônio do Itambé · digitalização e indexação</td><td class="r">R$ 149.865</td></tr><tr><td>2024</td><td>Câmara de Manhumirim · arquivologia</td><td class="r">R$ 30.600</td></tr></table>
<div class="soft" style="margin-top:14px"><p><b>O que falta:</b> a receita depende de poucos contratos grandes. O Acervo Vivo transforma esses projetos em assinatura recorrente e muitos contratos médios.</p></div></div></div>''', 'PNCP, resultados com o CNPJ 24.361.188/0001-61. Araçuaí é ata: o valor é o teto, não o já pago. Santo Antônio do Itambé está suspenso.')

# 16 projeções
mx = max(x['rec'] for x in fin)
pg('Projeções financeiras', f'''<h2 style="font-size:32px">Projeção de receita e resultado 2027–2029</h2>
<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:30px;margin-top:14px"><svg viewBox="0 0 520 330" style="width:100%">{"".join(f'<rect x="{70+i*150}" y="{290-x["r_setup"]/mx*250}" width="90" height="{x["r_setup"]/mx*250}" fill="{CYAN}"/><rect x="{70+i*150}" y="{290-x["rec"]/mx*250}" width="90" height="{x["r_rec"]/mx*250}" fill="{BLUE}"/><text x="{115+i*150}" y="{280-x["rec"]/mx*250}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="18" fill="{NAVY}">{mi(x["rec"])}</text><text x="{115+i*150}" y="315" text-anchor="middle" font-family="Inter" font-size="14" fill="#6b7390">{x["ano"]}</text>' for i, x in enumerate(fin))}
<rect x="70" y="6" width="12" height="12" fill="{BLUE}"/><text x="88" y="17" font-size="12" font-family="Inter">Assinatura</text><rect x="180" y="6" width="12" height="12" fill="{CYAN}"/><text x="198" y="17" font-size="12" font-family="Inter">Digitalização e implantação</text></svg>
<table><tr><th></th>{"".join(f"<th class='r'>{x['ano']}</th>" for x in fin)}</tr>
{"".join(f"<tr><td>{l}</td>" + "".join(f"<td class='r'>{fn(x)}</td>" for x in fin) + "</tr>" for l, fn in [("Clientes no fim do ano", lambda x: f(x["clientes"])), ("Novos clientes", lambda x: f(x["novos"])), ("Receita de digitalização", lambda x: mi(x["r_setup"])), ("Receita de assinatura", lambda x: mi(x["r_rec"])), ("<b>Receita total</b>", lambda x: "<b>" + mi(x["rec"]) + "</b>"), ("Margem bruta", lambda x: f(x["mb"]*100) + "%"), ("Despesas (equipe, vendas, adm.)", lambda x: mi(x["desp"])), ("<b>EBITDA</b>", lambda x: "<b>" + mi(x["ebitda"]) + "</b>"), ("Receita recorrente anual (ARR)", lambda x: mi(x["arr"]))])}</table></div>
<p class="src">Modelo com premissas explícitas (página seguinte). Valores nominais, antes de impostos.</p>''')

# 17 premissas
pg('Projeções financeiras', f'''<h2>Premissas do modelo</h2><div class="c2" style="margin-top:20px"><table><tr><th>Premissa</th><th class="r">Valor</th><th>Base</th></tr>
<tr><td>Novos clientes/ano</td><td class="r">40 · 90 · 180</td><td class="g">Meta 2027 do plano comercial: 40 contratos</td></tr>
<tr><td>Entrada média</td><td class="r">R$ {f(P["setup"])}</td><td class="g">Mediana dos editais: R$ 63.500</td></tr>
<tr><td>Assinatura média</td><td class="r">R$ {f(P["mrr"])}/mês</td><td class="g">Faixa de R$ 1,5 a 8 mil/mês</td></tr>
<tr><td>Perda de clientes</td><td class="r">{f(P["churn"]*100)}% ao ano</td><td class="g">Conservador: contratos públicos de 12 a 60 meses</td></tr>
<tr><td>Custo da digitalização</td><td class="r">{f(P["custo_setup"]*100)}% da entrada</td><td class="g">Equipe de campo, deslocamento, scanner</td></tr>
<tr><td>Custo do software</td><td class="r">{f(P["custo_rec"]*100)}% da assinatura</td><td class="g">Nuvem, IA, suporte</td></tr></table>
<table><tr><th>Despesa</th>{"".join(f"<th class='r'>{a}</th>" for a in anos)}</tr><tr><td>Equipe (produto, operação, suporte)</td>{"".join(f"<td class='r'>{mi(v)}</td>" for v in P["equipe"])}</tr><tr><td>Administrativo</td>{"".join(f"<td class='r'>{mi(v)}</td>" for v in P["adm"])}</tr><tr><td>Vendas (comissão + prospecção)</td>{"".join(f"<td class='r'>{mi(x['rec']*P['vendas_pct']+x['novos']*P['cac'])}</td>" for x in fin)}</tr></table></div>
<div class="soft" style="margin-top:16px"><p><b>Sensibilidade:</b> com metade dos novos clientes, a receita de 2029 cai para cerca de {mi(sum([0]) + fin[2]["rec"]*0.5)} e o ponto de equilíbrio atrasa cerca de um ano. O plano é ajustável por estado e por pacote.</p></div>''')

# 18 uso dos recursos
uso = [("Produto: IA, offline e LGPD", 40, BLUE), ("Comercial: 4 estados, representantes", 30, GREEN), ("Operação: kits de digitalização móvel", 20, ORANGE), ("Reserva de caixa", 10, "#c4cbe0")]
pg('Investimento', f'''<div class="c2"><div><p class="k">O que pedimos</p><h2 style="margin-top:8px">R$ 1,5 milhão para escalar</h2>
<p class="lead" style="font-size:16px">Prêmio, aceleração e investimento-semente. Também buscamos subvenção (Centelha, Finep) e parceria com governos estaduais.</p>
<div style="margin-top:20px">{hbars([(a, v, c) for a, v, c in uso], 40, "%")}</div></div>
<div><div class="dark"><p class="k" style="color:{LIME}">O que entregamos com isso em 24 meses</p><ul class="b" style="margin-top:8px">{"".join(f"<li style='border-color:#3a4370'>{x}</li>" for x in ["Acervo Vivo com IA e modo offline em produção", "125 clientes e presença em MG, SP, BA e MA", "Piloto em município do Amazonas sem internet estável", "Registro do software e da marca no INPI", "Ponto de equilíbrio operacional em " + next((x["ano"] for x in fin if x["ebitda"] > 0), "2029")])}</ul></div></div></div>''', 'Fontes de fomento citadas no Atlas GovTech Brasil; confira regras e prazos nos sites oficiais')

# 19 impacto
pg('Impacto', f'''<h2>Impacto social e ambiental</h2><div class="c4" style="margin-top:22px">{"".join(f'<div class="card top" style="border-top-color:{c}"><p class="big" style="font-size:36px;color:{c}">{n}</p><p style="margin-top:8px">{t}</p></div>' for n, t, c in [("Segundos", "para achar um documento que antes levava dias", BLUE), ("100%", "dos pedidos da Lei de Acesso acompanhados com prazo", GREEN), ("Toneladas", "de papel retiradas de salas lotadas e úmidas", ORANGE), ("Memória", "do município protegida contra cheias e incêndios", MAG)])}</div>
<div class="c3" style="margin-top:18px"><div class="soft"><p class="k">ODS 16</p><p style="margin-top:6px">Instituições eficazes, responsáveis e transparentes.</p></div><div class="soft"><p class="k">ODS 9 e 11</p><p style="margin-top:6px">Inovação no setor público e cidades mais resilientes.</p></div><div class="soft"><p class="k">Amazônia</p><p style="margin-top:6px">Modo offline leva gestão digital a municípios ribeirinhos sem internet estável.</p></div></div>
<p class="src">Indicadores serão medidos em cada contrato e publicados no painel do gestor.</p>''')

# 20 roadmap
rm = [("T1 2027", "Pacotes prontos, monitor do PNCP, 3 casos de sucesso, IA de classificação", BLUE), ("T2 2027", "Programa Câmaras em MG: 300 câmaras contatadas", MAG), ("T3 2027", "Consórcios e adesões à ata; modo offline em produção", GREEN), ("T4 2027", "Pico de compras: 40 contratos no ano", ORANGE), ("2028", "SP, BA e MA; piloto no Amazonas; 125 clientes", CYAN), ("2029", f"{fin[2]['clientes']} clientes; ARR de {mi(fin[2]['arr'])}", NAVY)]
pg('Plano de ação', f'''<h2>Plano de ação</h2><div style="position:relative;margin-top:44px"><div style="position:absolute;left:0;right:0;top:15px;height:4px;background:#e3e6ee"></div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:14px;position:relative">{"".join(f'<div><div style="width:34px;height:34px;border-radius:50%;background:{c};border:5px solid #fff;box-shadow:0 0 0 2px {c}"></div><p style="font-family:Montserrat;font-weight:800;font-size:20px;color:{c};margin-top:14px">{a}</p><p style="margin-top:6px;font-size:13.5px">{b}</p></div>' for a, b, c in rm)}</div></div>
<div class="c3" style="margin-top:40px"><div class="soft"><p class="k">Meta 2027</p><p style="margin-top:6px"><b>40 contratos</b>, 4 estados com venda, 30% da receita em software.</p></div><div class="soft"><p class="k">Janela crítica</p><p style="margin-top:6px">Abril de 2027: prazo para municípios pequenos. Outubro e novembro: pico de compras.</p></div><div class="soft"><p class="k">Indicador-chave</p><p style="margin-top:6px">Receita recorrente mensal (MRR) e páginas digitalizadas por mês.</p></div></div>''')

# 21 riscos
pg('Riscos', f'''<h2>Riscos e como reduzimos</h2><table style="margin-top:18px"><tr><th style="width:30%">Risco</th><th style="width:11%">Impacto</th><th>Mitigação</th></tr>
{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [("Ciclo político e troca de gestão", "Alto", "Contratos de 12 a 60 meses, atas e dados que pertencem ao órgão"), ("Dependência de poucos contratos grandes", "Alto", "Foco em muitos contratos médios e assinatura recorrente"), ("Concorrência por preço em pregão", "Médio", "Diferencial de IA, LGPD e offline; venda por dispensa"), ("Questionamento em tribunal de contas", "Médio", "Preços dentro do que o PNCP mostra; documentação técnica e legal completa"), ("Segurança de dados", "Alto", "Criptografia, controle de acesso, registro de acessos, nuvem no Brasil"), ("Atraso de pagamento público", "Médio", "Carteira em muitos órgãos e reserva de caixa de 10%")])}</table>''')

# 22 equipe
pg('Equipe', f'''<h2>Equipe</h2><div class="c4" style="margin-top:22px">{"".join(f'<div class="card top" style="border-top-color:{c}"><div style="width:64px;height:64px;border-radius:50%;background:#eef1f6;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:800;color:{c};font-size:20px">{i}</div><h3 style="margin-top:12px">[Nome]</h3><p class="k" style="margin-top:4px;color:{c}">{a}</p><p style="margin-top:8px">{b}</p></div>' for i, a, b, c in [("CEO", "CEO · Comercial", "Relação com governos, licitações e parcerias.", BLUE), ("CTO", "CTO · Produto", "Plataforma, IA, segurança e modo offline.", GREEN), ("OPS", "Operações", "Equipes de digitalização, qualidade e prazos.", ORANGE), ("ARQ", "Arquivologia e legal", "Temporalidade, Decreto 10.278 e LGPD.", MAG)])}</div>
<div class="soft" style="margin-top:18px"><p><b>Experiência comprovada:</b> a DigitalGov já executa contratos públicos de digitalização e software em Minas Gerais desde 2024. Preencha os nomes, a formação e os resultados de cada sócio.</p></div>''')

# 23 por que agora / fechamento
N[0] += 1
S.append(f'''<section class="s" style="background:{NAVY};color:#fff;padding:0">
<svg width="1280" height="720" style="position:absolute;inset:0">{"".join(f'<rect x="{900+x*46}" y="{40+y*46}" width="36" height="36" rx="5" fill="{PAL[(x+y)%7]}" opacity="{0.2+0.8*((x*y)%5)/4:.2f}"/>' for y in range(14) for x in range(8) if (x+2*y)%3)}</svg>
<div style="position:absolute;left:64px;top:56px;background:#fff;border-radius:10px;padding:8px 12px"><img src="{LOGO}" style="height:40px;display:block"></div>
<div style="position:absolute;left:64px;top:190px;width:780px"><p class="k" style="color:{LIME}">Por que agora</p>
<h1 style="font-size:52px;line-height:1.08;margin-top:14px">O papel está acabando no setor público. Alguém vai organizar o que sobra.</h1>
<p style="font-size:18px;line-height:1.55;margin-top:20px;color:#d7dcef">Lei 14.133, prazo de abril de 2027, 93 editais por mês e só 1 em 221 pedindo LGPD. Já temos contratos, atestados e a ata. Falta escala.</p>
<div style="display:flex;gap:16px;margin-top:30px">{"".join(f'<div style="border:1px solid #4a5585;border-radius:12px;padding:14px 18px"><p style="font-family:Montserrat;font-weight:900;font-size:28px;color:{c}">{a}</p><p style="font-size:12.5px;color:#d7dcef;margin-top:4px">{b}</p></div>' for a, b, c in [("R$ 1,5 mi", "investimento", LIME), (str(fin[2]["clientes"]), "clientes em 2029", CYAN), (mi(fin[2]["arr"]), "ARR em 2029", AMBER)])}</div>
<p style="margin-top:30px;font-size:14px;color:#b9c0d8">Contato: [nome] · [telefone] · [e-mail] · [site]</p></div></section>''')

# 24 fontes
pg('Fontes', f'''<h2>Fontes e método</h2><ul class="b" style="margin-top:18px">
<li>PNCP: amostra de 221 editais de digitalização publicados de setembro a 26/11/2026 (950 lidos).</li>
<li>PNCP: 108 licitações abertas de serviços de digitalização e software em 07/12/2026, por métrica de pagamento.</li>
<li>PNCP: Planos de Contratações Anuais (PCA) 2027 de 61 órgãos compradores de digitalização, consulta de 27/11/2026.</li>
<li>PNCP: resultados de processos com o CNPJ 24.361.188/0001-61 (vendas da DigitalGov 2024–2026).</li>
<li>IBGE: número de municípios por estado; Censo 2022.</li>
<li>Estudo Amazonas 2026 (DigitalGov): IBGE, INPE, PRODAM, Diário Oficial do Amazonas.</li>
<li>Leis 14.133/2021, 13.874/2019, 13.709/2018 (LGPD), 12.527/2011 (LAI); Decreto 10.278/2020.</li>
<li>Atlas GovTech Brasil (DigitalGov, nov/2026): fontes de fomento à inovação.</li></ul>
<p class="src" style="margin-top:14px">Projeções financeiras são estimativas a partir de premissas declaradas no plano e devem ser revisadas com os números reais de custo da empresa.</p>''')

open('plano.html', 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Acervo Vivo · Plano de negócios</title>' + CSS + '</head><body>' + ''.join(S) + '</body></html>')
print(len(S), json.dumps([{k: round(v) if isinstance(v, float) else v for k, v in x.items()} for x in fin], ensure_ascii=False), round(ltv), round(cac_total))
