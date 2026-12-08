import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('plano.py').read()
exec(src[:src.index('# 1 CAPA')])  # CSS, f, mi, kpi, hbars, cores

BRAND = 'Organizador de Dados'
ICON = ''.join(f'<rect x="{x*9}" y="{y*9}" width="7" height="7" rx="1.5" fill="{c}"/>' for x, y, c in [(0,0,BLUE),(1,0,CYAN),(2,0,GREEN),(0,1,CYAN),(1,1,NAVY),(2,1,LIME),(0,2,GREEN),(1,2,AMBER),(2,2,MAG)])
def logo(h=34, dark=False):
    c = '#fff' if dark else NAVY
    return f'<div style="display:flex;align-items:center;gap:10px"><svg width="{h}" height="{h}" viewBox="0 0 25 25">{ICON}</svg><div style="font-family:Montserrat;font-weight:900;font-size:{h*0.5}px;line-height:.95;color:{c};letter-spacing:-.01em">ORGANIZADOR<br><span style="color:{CYAN}">DE DADOS</span></div></div>'

S = []; N = [0]
def pg(sec, inner, src=''):
    N[0] += 1
    S.append(f'<section class="s"><div class="hd">{logo()}<span>{sec}</span></div>{inner}<div class="ft"><span>{src or BRAND + " · Plano de negócios 2027–2029"}</span><span>{N[0]:02d}</span></div>{BAR}</section>')

# ---------- modelo financeiro ----------
L = dict(  # três linhas de receita
    assin=dict(nome='Radar de Licitações e Dados (assinatura)', preco=790, novos=[150, 420, 900], churn=0.25, custo=0.15),
    estudo=dict(nome='Estudos e relatórios sob encomenda', preco=28000, qtd=[24, 55, 100], custo=0.40),
    orgao=dict(nome='Painel de dados para órgãos públicos', preco=3500, novos=[6, 24, 60], churn=0.10, custo=0.20))
EQ = [0.95e6, 1.9e6, 3.4e6]; ADM = [0.25e6, 0.45e6, 0.7e6]; MKT = 0.10; CAC_A = 450; CAC_O = 9000
anos = ['2027', '2028', '2029']; fin = []
ba = bo = 0
for i in range(3):
    a, e, o = L['assin'], L['estudo'], L['orgao']
    fa = ba * (1 - a['churn']) + a['novos'][i]; ma = (ba * (1 - a['churn']) + fa) / 2
    fo = bo * (1 - o['churn']) + o['novos'][i]; mo = (bo * (1 - o['churn']) + fo) / 2
    ra = ma * a['preco'] * 12; re_ = e['qtd'][i] * e['preco']; ro = mo * o['preco'] * 12
    rec = ra + re_ + ro
    cpv = ra * a['custo'] + re_ * e['custo'] + ro * o['custo']
    vend = rec * MKT + a['novos'][i] * CAC_A + o['novos'][i] * CAC_O
    desp = EQ[i] + ADM[i] + vend
    fin.append(dict(ano=anos[i], assin=round(fa), orgaos=round(fo), estudos=e['qtd'][i], ra=ra, re=re_, ro=ro, rec=rec, cpv=cpv,
                    lb=rec - cpv, mb=(rec - cpv) / rec, desp=desp, ebitda=rec - cpv - desp, arr=(fa * a['preco'] + fo * o['preco']) * 12))
    ba, bo = fa, fo
ltv_a = L['assin']['preco'] * 12 * (1 - L['assin']['custo']) / L['assin']['churn']
cac_a = CAC_A + L['assin']['preco'] * 12 * MKT
json.dump(dict(linhas=L, anos=fin, ltv_assinante=ltv_a, cac_assinante=cac_a), open('modelo_org.json', 'w'), ensure_ascii=False, indent=1)
F3 = fin[2]
be = next((x['ano'] for x in fin if x['ebitda'] > 0), 'após 2029')

def cards(items, cols=4, big=False):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:16px">' + ''.join(
        f'<div class="card top" style="border-top-color:{c}"><h3 style="color:{c}">{a}</h3><p style="margin-top:8px">{b}</p></div>' for a, b, c in items) + '</div>'

# 1 CAPA
N[0] += 1
S.append(f'''<section class="s" style="padding:0">
<svg width="560" height="720" style="position:absolute;right:0;top:0">{"".join(f'<rect x="{40+x*52}" y="{30+y*52}" width="42" height="42" rx="6" fill="{PAL[(x*3+y)%7]}" opacity="{0.15+0.85*((x+y)%5)/4:.2f}"/>' for y in range(13) for x in range(10) if (x*7+y*3)%4!=0 and x+y>3)}</svg>
<div style="position:absolute;left:64px;top:56px">{logo(56)}</div>
<div style="position:absolute;left:64px;top:220px;width:640px"><p class="k">Plano de negócios · Concurso de startups · Dezembro de 2026</p>
<h1 style="font-size:64px;line-height:1.02;margin-top:16px">Organizador de Dados</h1>
<p style="font-family:Montserrat;font-weight:700;font-size:26px;line-height:1.3;margin-top:16px;color:{BLUE}">Dados públicos organizados, cruzados e prontos para decidir.</p>
<p class="lead" style="font-size:17px">Coletamos dados oficiais espalhados em dezenas de portais, organizamos, cruzamos e entregamos pesquisas, relatórios e alertas para empresas, governos e organizações sociais.</p></div>
<div style="position:absolute;left:64px;bottom:46px;display:flex;gap:36px;font-size:12.5px;color:#6b7390"><span>Fontes: PNCP, IBGE, INPE, NASA, Sespa, DataSUS</span><span>Dados coletados de set. a dez. de 2026</span></div>{BAR}</section>''')

# 2 pitch
pg('Resumo', f'''<p class="k">Pitch em um minuto</p><h2 style="margin-top:8px">O Brasil publica muitos dados, mas quase ninguém consegue usar. Nós transformamos dado solto em decisão.</h2>
<div class="c4" style="margin-top:28px">{kpi("R$ 533 mi", "em licitações que mapeamos e organizamos em 3 pesquisas (digitalização, serviços de software, estudos)", BLUE)}{kpi("32", "relatórios e estudos entregues em 3 meses, com 605 páginas", GREEN)}{kpi("8 fontes", "oficiais cruzadas: PNCP, IBGE, INPE, NASA, Sespa e outras", ORANGE)}{kpi("Dias", "para um estudo que levaria semanas de trabalho manual", MAG)}</div>
<div class="dark" style="margin-top:22px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">
<div><p class="k" style="color:{LIME}">Problema</p><p style="margin-top:6px">Dados oficiais em dezenas de portais, formatos diferentes e sistemas que caem. Quem precisa decidir perde dias juntando planilhas.</p></div>
<div><p class="k" style="color:{LIME}">Solução</p><p style="margin-top:6px">Robôs coletam, a plataforma organiza e cruza, e a equipe entrega pesquisa pronta: relatório, mapa, lista de licitações e alertas.</p></div>
<div><p class="k" style="color:{LIME}">Pedido</p><p style="margin-top:6px">R$ 1 milhão para virar produto: {f(F3["assin"])} assinantes, {F3["orgaos"]} órgãos e {mi(F3["rec"])} de receita em 2029.</p></div></div>''', 'Soma das pesquisas de licitações: R$ 250,6 mi + R$ 179,9 mi + R$ 103 mi. Portfólio no repositório do projeto.')

# 3 missão
pg('Identidade', f'''<h2>Missão, visão e valores</h2>
<div class="c3" style="margin-top:28px">
<div class="card top" style="border-top-color:{BLUE}"><p class="k">Missão</p><p style="font-family:Montserrat;font-weight:700;font-size:20px;line-height:1.35;margin-top:10px">Organizar os dados públicos do Brasil e transformá-los em pesquisas simples que qualquer gestor, empresa ou cidadão consiga usar.</p></div>
<div class="card top" style="border-top-color:{GREEN}"><p class="k">Visão 2030</p><p style="font-family:Montserrat;font-weight:700;font-size:20px;line-height:1.35;margin-top:10px">Ser a principal fonte de pesquisa organizada sobre municípios, compras públicas e território no Brasil.</p></div>
<div class="card top" style="border-top-color:{ORANGE}"><p class="k">Propósito</p><p style="font-family:Montserrat;font-weight:700;font-size:20px;line-height:1.35;margin-top:10px">Decisão com dado verdadeiro: menos achismo, mais transparência e dinheiro público mais bem gasto.</p></div></div>
<div class="c4" style="margin-top:20px">{"".join(f'<div class="soft"><h3 style="color:{c}">{a}</h3><p style="margin-top:6px">{b}</p></div>' for a, b, c in [("Fonte sempre", "Todo número tem origem e data.", BLUE), ("Simples", "Linguagem que todo mundo entende.", GREEN), ("Honesto", "Mostramos o que o dado não diz.", AMBER), ("Rápido", "Pesquisa em dias, não em meses.", MAG)])}</div>''')

# 4 problema
pg('Problema', f'''<div class="c2"><div><p class="k">O problema</p><h2 style="margin-top:8px">Dado público existe. Dado organizado, não.</h2>
<ul class="b" style="margin-top:20px"><li><b>Espalhado:</b> compras no PNCP, população no IBGE, queimadas no INPE e NASA, saúde em boletins estaduais. Cada um com um formato.</li>
<li><b>Instável:</b> na nossa coleta, 51 páginas da busca do PNCP falharam e cada consulta de detalhe chegou a levar 20 segundos.</li>
<li><b>Bagunçado:</b> o mesmo serviço aparece como “valor global”, “fixo mensal”, “UST” ou “ponto de função”. Comparar é difícil.</li>
<li><b>Caro:</b> consultoria tradicional leva semanas e custa caro para prefeitura pequena, ONG ou empresa iniciante.</li></ul></div>
<div><div class="dark"><p class="k" style="color:{LIME}">Quem perde</p><p style="font-family:Montserrat;font-weight:700;font-size:21px;line-height:1.4;margin-top:10px">A empresa que não acha a licitação certa, a prefeitura que decide sem diagnóstico e a organização social que não consegue provar o problema que quer resolver.</p></div>
<div class="soft" style="margin-top:16px"><p class="k">Exemplo real</p><p style="margin-top:6px">Na pesquisa de serviços, de cada 100 editais lidos muitos eram ruído (estacionamento, relógio de ponto, controle de pragas). Separar isso à mão toma dias.</p></div></div></div>''', 'Registros de coleta do projeto, PNCP, dez. 2026')

# 5 solução
pg('Solução', f'''<p class="k">A solução</p><h2 style="margin-top:8px">Coletar, organizar, cruzar e entregar</h2>
<div class="c4" style="margin-top:26px">{"".join(f'<div class="card top" style="border-top-color:{c}"><p class="big" style="font-size:34px;color:{c}">{n}</p><h3 style="margin-top:8px">{a}</h3><p style="margin-top:8px">{b}</p></div>' for n, a, b, c in [("1", "Coleta", "Robôs leem portais oficiais todos os dias, com repetição automática quando o sistema cai.", BLUE), ("2", "Organiza", "Classifica por tema, métrica, valor e região; remove ruído e duplicados.", GREEN), ("3", "Cruza", "Junta bases diferentes: malária × queimadas, demanda × prazo da lei, compra × plano anual.", ORANGE), ("4", "Entrega", "Relatório em PDF, planilha, mapa, painel e alerta no WhatsApp ou e-mail.", MAG)])}</div>
<div class="soft" style="margin-top:20px;display:flex;gap:30px;align-items:center"><p style="font-family:Montserrat;font-weight:800;font-size:18px;white-space:nowrap">Pesquisador + robô</p><p>A automação faz o trabalho pesado; um pesquisador confere, explica e escreve em linguagem simples. Toda página traz a fonte.</p></div>''')

# 6 produtos
mods = [("Radar de Licitações", "Editais abertos por tema, métrica (fixo mensal, UST, hora, página) e prazo, todo dia", BLUE), ("Planos de compra", "Lê os planos anuais (PCA) e avisa o que o órgão vai comprar no próximo ano", CYAN),
        ("Dossiê de município", "População, economia, saúde, ambiente e contratos num só relatório", GREEN), ("Cruzamento de dados", "Duas ou mais bases juntas para mostrar causa, risco e prioridade", LIME),
        ("Mapas e calor", "Mapas de focos de calor, casos de doença e investimento por município", AMBER), ("Estudos e planos", "Estudos técnicos, planos de ação e apresentações para captar recursos", ORANGE),
        ("Fonte Brasil", "Verifica afirmações e mede a confiança de cada informação", MAG), ("API e painel", "Dados limpos para integrar a outros sistemas", NAVY)]
pg('Produto', f'''<h2>Os produtos</h2><div class="c4" style="margin-top:22px">{"".join(f'<div class="card" style="border-left:5px solid {c};padding:14px 16px"><h3 style="font-size:16.5px;color:{c}">{a}</h3><p style="margin-top:6px;font-size:13px">{b}</p></div>' for a, b, c in mods)}</div>
<div class="c3" style="margin-top:18px"><div class="soft"><p class="k">Tecnologia</p><p style="margin-top:6px">Python, robôs de coleta com repetição e coleta em paralelo, banco de dados e IA para classificar textos.</p></div><div class="soft"><p class="k">Entrega</p><p style="margin-top:6px">PDF, planilha (CSV), imagens para redes, vídeo e painel online.</p></div><div class="soft"><p class="k">Propriedade intelectual</p><p style="margin-top:6px">Classificadores, base histórica organizada e marca registrada no INPI.</p></div></div>''')

# 7 como funciona (pipeline real)
steps = [("Busca", "PNCP: 950 editais lidos sobre digitalização", BLUE), ("Filtro", "221 relevantes; ruído removido por regras", CYAN), ("Detalhe", "Valor, prazo, itens e unidade de medida de cada um", GREEN), ("Métrica", "Fixo mensal, valor global, hora, UST, página…", AMBER), ("Cruzamento", "Com prazo da lei, planos 2027 e vendas", ORANGE), ("Entrega", "PDF de 28 páginas + planilha", MAG)]
pg('Como funciona', f'''<p class="k">Caso real · pesquisa de licitações de serviços, dez. 2026</p><h2 style="margin-top:6px;font-size:32px">Do portal bagunçado ao relatório pronto</h2>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-top:30px">{"".join(f'<div style="position:relative"><div style="background:{c};color:#fff;border-radius:12px;padding:16px 14px;min-height:150px"><p style="font-family:Montserrat;font-weight:900;font-size:26px">{i+1}</p><h3 style="font-size:17px;margin-top:4px">{a}</h3><p style="font-size:12.5px;margin-top:6px;line-height:1.45">{b}</p></div></div>' for i, (a, b, c) in enumerate(steps))}</div>
<div class="c3" style="margin-top:24px">{kpi("108", "licitações de serviço organizadas, R$ 179,9 mi", BLUE)}{kpi("59", "pagam fixo mensal: receita recorrente para quem vence", GREEN)}{kpi("6 em paralelo", "consultas simultâneas, com repetição quando o portal falha", ORANGE)}</div>''', 'Pesquisa “Licitações de serviços por métrica”, PNCP, 07/12/2026')

# 8 cruzamentos
cz = [("Compras × prazo da lei", "221 editais de digitalização em 3 meses (≈ 93/mês); municípios até 20 mil habitantes têm prazo em abril de 2027", "PNCP; Lei 14.133"),
      ("Compras × forma de pagamento", "Das 108 licitações de serviço, 59 pagam fixo mensal, 33 valor global, 6 hora técnica, 5 ponto de função", "PNCP, 108 editais"),
      ("Planos 2027 × editais", "61 órgãos compradores: 16 publicaram plano 2027, 4 previram digitalização (R$ 6,57 mi); 45 ainda não publicaram", "PNCP, PCA 2027"),
      ("Malária × queimadas (Pará)", "Casos de malária por município (Sespa) cruzados com focos de calor da NASA na mesma semana", "Sespa 12/2025; NASA FIRMS"),
      ("Rios × saúde (Minas)", "Qualidade da água dos rios mineiros cruzada com território e população", "IGAM; IBGE"),
      ("Território × investimento (Amazonas)", "62 municípios, internet fraca e contratos de tecnologia do Estado para propor 12 programas", "IBGE; INPE; PNCP; DOE-AM"),
      ("Pesquisa × mercado de estudos", "31 licitações abertas para pesquisa e estudos somam R$ 103 mi: o governo compra o que fazemos", "PNCP, 31 editais")]
pg('Cruzamento de dados', f'''<h2 style="font-size:32px">Cruzamentos que já fizemos</h2>
<table style="margin-top:14px"><tr><th style="width:22%">Cruzamento</th><th>O que mostrou</th><th style="width:19%">Fonte</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td class='g'>{c}</td></tr>" for a, b, c in cz)}</table>
<div class="dark" style="margin-top:12px;padding:14px 20px"><p><b style="color:{LIME}">Conclusão:</b> o valor não está em um dado só, e sim na junção. Cada cruzamento virou um relatório que alguém usou para vender, planejar ou pedir recursos.</p></div>''')

# 9 mercado gráfico
pg('Mercado', f'''<div class="c2"><div><p class="k">O governo compra pesquisa e organização de dados</p><h2 style="margin-top:8px;font-size:30px">Valor das licitações que mapeamos</h2>
<div style="margin-top:20px">{hbars([("Digitalização (3 meses)", 250.6, BLUE), ("Serviços de software (abertos)", 179.9, GREEN), ("Pesquisa e estudos (abertos)", 103, ORANGE)], 250.6, " mi")}</div>
<p class="g" style="margin-top:12px;font-size:12.5px">Valores estimados pelos órgãos, em R$ milhões. As duas últimas são fotos de um dia: editais abertos naquele momento.</p>
<p class="k" style="margin-top:24px">Maiores editais de pesquisa e estudos</p>{hbars([("VALEC", 28.9, CYAN), ("SEAB · Paraná", 28, CYAN), ("Codevasf", 21, CYAN), ("Metrô de São Paulo", 14.3, CYAN)], 28.9, " mi")}</div>
<div><p class="k">Como os serviços são pagos</p>{hbars([("Fixo mensal", 59, GREEN), ("Valor global", 33, BLUE), ("Hora técnica", 6, AMBER), ("Ponto de função", 5, ORANGE), ("Por página", 4, MAG), ("UST", 1, NAVY)], 59)}
<div class="soft" style="margin-top:18px"><p><b>Quem vende ao governo precisa achar o edital certo, no dia certo.</b> 5.570 prefeituras, 5.570 câmaras, estados, autarquias e consórcios publicam todos os dias no PNCP.</p></div></div></div>''', 'Pesquisas do projeto no PNCP: set.–dez. de 2026')

# 10 TAM SAM SOM
pg('Tamanho do mercado', f'''<h2>Tamanho do mercado</h2><div style="display:grid;grid-template-columns:1fr 1.1fr;gap:36px;margin-top:20px;align-items:center">
<svg viewBox="0 0 460 420" width="460" height="420"><circle cx="230" cy="210" r="200" fill="{BLUE}" opacity=".12"/><circle cx="230" cy="260" r="140" fill="{BLUE}" opacity=".25"/><circle cx="230" cy="310" r="80" fill="{BLUE}"/>
<text x="230" y="60" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" fill="{NAVY}">TAM · R$ 412 mi/ano</text><text x="230" y="160" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="18" fill="{NAVY}">SAM · R$ 96 mi/ano</text><text x="230" y="305" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="17" fill="#fff">SOM 2029</text><text x="230" y="328" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="17" fill="#fff">{mi(F3["rec"])}</text></svg>
<div><div class="card top" style="border-top-color:{BLUE}"><h3>TAM · mercado total</h3><p style="margin-top:6px">Pesquisa e estudos comprados por governo: R$ 103 mi abertos num único dia, cerca de <b>R$ 412 mi por ano</b> se o estoque girar 4 vezes, sem contar empresas e ONGs.</p></div>
<div class="card top" style="border-top-color:{CYAN};margin-top:12px"><h3>SAM · onde vamos atuar</h3><p style="margin-top:6px">10 mil fornecedores de governo × R$ 790/mês = R$ 95 mi, mais estudos para municípios pequenos: <b>cerca de R$ 96 mi por ano</b>.</p></div>
<div class="card top" style="border-top-color:{GREEN};margin-top:12px"><h3>SOM · meta em 3 anos</h3><p style="margin-top:6px">{f(F3["assin"])} assinantes, {F3["orgaos"]} órgãos e {F3["estudos"]} estudos no ano: {mi(F3["rec"])} em 2029.</p></div>
<p class="src">Premissas do plano. O número de 10 mil fornecedores ativos é estimativa conservadora e deve ser validado com dados do PNCP.</p></div></div>''')

# 11 concorrência
pg('Concorrência', f'''<h2>Concorrência e diferencial</h2>
<table style="margin-top:18px"><tr><th style="width:26%">Alternativa hoje</th><th>Lista editais</th><th>Organiza por métrica</th><th>Cruza bases diferentes</th><th>Relatório pronto</th><th>Preço acessível</th><th>Fonte em cada dado</th></tr>
{"".join(f"<tr><td><b>{a}</b></td>" + "".join(f"<td style='font-size:16px;color:{GREEN if x=='●' else ('#c4cbe0' if x=='○' else AMBER)}'>{x}</td>" for x in b) + "</tr>" for a, b in [("Fazer à mão nos portais oficiais", "◐○○○●●"), ("Sites de aviso de licitação", "●○○○●◐"), ("Consultorias tradicionais", "○◐●●○◐"), ("Ferramentas de BI genéricas", "○◐◐○◐○"), ("Organizador de Dados", "●●●●●●")])}</table>
<p class="g" style="font-size:12px;margin-top:8px">● atende · ◐ atende em parte · ○ não atende. Comparação por tipo de alternativa.</p>
<div class="c3" style="margin-top:16px"><div class="soft"><h3 style="color:{BLUE}">Velocidade</h3><p style="margin-top:6px">Estudo de 66 páginas sobre o Amazonas montado em dias.</p></div><div class="soft"><h3 style="color:{GREEN}">Cruzamento</h3><p style="margin-top:6px">Saúde, ambiente, compras e território na mesma página.</p></div><div class="soft"><h3 style="color:{MAG}">Linguagem simples</h3><p style="margin-top:6px">Feito para quem decide, não só para especialista.</p></div></div>''')

# 12 modelo de negócio
pg('Modelo de negócio', f'''<h2>Como ganhamos dinheiro</h2><div class="c3" style="margin-top:22px">
<div class="card top" style="border-top-color:{BLUE}"><p class="k">Assinatura</p><h3 style="margin-top:6px">Radar de Licitações e Dados</h3><p class="big" style="font-size:34px;margin-top:10px;color:{BLUE}">R$ 290–1.990/mês</p><p style="margin-top:8px">Para empresas que vendem ao governo. Alertas diários, filtros por métrica e planos 2027. Média: R$ 790.</p></div>
<div class="card top" style="border-top-color:{GREEN}"><p class="k">Projeto</p><h3 style="margin-top:6px">Estudos sob encomenda</h3><p class="big" style="font-size:34px;margin-top:10px;color:{GREEN}">R$ 8–80 mil</p><p style="margin-top:8px">Diagnósticos, planos, cruzamentos e apresentações para governos, ONGs e empresas. Média: R$ 28 mil.</p></div>
<div class="card top" style="border-top-color:{ORANGE}"><p class="k">Licença</p><h3 style="margin-top:6px">Painel para órgãos</h3><p class="big" style="font-size:34px;margin-top:10px;color:{ORANGE}">R$ 3,5 mil/mês</p><p style="margin-top:8px">Prefeituras, consórcios e secretarias com seus dados organizados e atualizados. Compra por dispensa.</p></div></div>
<div class="dark" style="margin-top:18px"><p><b style="color:{LIME}">Por que funciona:</b> o mesmo robô de coleta serve aos três produtos. Cada estudo feito vira base para a assinatura. Em 2029, {f((F3["ra"]+F3["ro"])/F3["rec"]*100)}% da receita é recorrente.</p></div>''')

# 13 unit economics
pg('Economia da unidade', f'''<h2>Economia de cada cliente</h2><div class="c4" style="margin-top:24px">{kpi("R$ 790", "assinatura mensal média", BLUE)}{kpi("R$ " + f(cac_a), "custo para conquistar um assinante (CAC)", ORANGE)}{kpi("R$ " + f(ltv_a/1000, 1) + " mil", "valor do assinante ao longo da vida (LTV)", GREEN)}{kpi(f(ltv_a/cac_a, 1) + "x", "LTV dividido pelo CAC", MAG)}</div>
<div class="c2" style="margin-top:20px"><div class="soft"><h3>Margem alta no software</h3><p style="margin-top:6px">Depois que o robô existe, atender mais um assinante custa pouco: {f((1-L["assin"]["custo"])*100)}% de margem bruta na assinatura.</p></div>
<div class="soft"><h3>Estudos pagam o crescimento</h3><p style="margin-top:6px">Cada estudo de R$ 28 mil deixa {f((1-L["estudo"]["custo"])*100)}% de margem e gera caixa desde o primeiro mês, sem depender só de investimento.</p></div></div>
<p class="src">Premissas: perda de {f(L["assin"]["churn"]*100)}% dos assinantes ao ano (conservador para assinatura de baixo valor); CAC = R$ {CAC_A} de anúncio e prospecção + {f(MKT*100)}% do primeiro ano em marketing.</p>''')

# 14 go-to-market
pg('Estratégia comercial', f'''<h2>Como vamos vender</h2>{cards([("Conteúdo gratuito", "Carrosséis e resumos semanais de licitações nas redes atraem fornecedores.", BLUE), ("Teste de 14 dias", "O fornecedor recebe os alertas do seu ramo antes de pagar.", GREEN), ("Clientes âncora", "Empresas que já usaram nossas pesquisas viram casos de sucesso.", ORANGE), ("Dispensa para órgãos", "Painel municipal abaixo do teto de R$ 65.492,11.", MAG)])}
<div style="margin-top:14px">{cards([("Parcerias", "Associações comerciais, Sebrae, contadores e consultorias de licitação.", CYAN), ("Editais de inovação", "Centelha, Finep e programas estaduais de govtech.", AMBER), ("ONGs e institutos", "Estudos para captar recursos, como o plano de malária feito para a ibradep.", LIME), ("Calendário", "Venda forte em setembro: órgãos compram em outubro e novembro.", NAVY)])}</div>''')

# 15 tração
port = [("Estudo Amazonas 2026", 66), ("Territórios de Minas", 45), ("Oportunidades DigitalGov", 28), ("Licitações de serviços por métrica", 28), ("Pará Vivo: água e malária", 25), ("Atlas GovTech Amazônia", 23), ("Licitações abertas Brasil", 22), ("Plano malária para ibradep", 16)]
pg('Tração', f'''<div class="c2"><div><p class="k">O que já entregamos</p><h2 style="margin-top:8px">32 relatórios, 605 páginas em 3 meses</h2>
<div style="margin-top:14px">{hbars([(a, v, PAL[i % 7]) for i, (a, v) in enumerate(port)], 66, " pág.")}</div></div>
<div><div class="c2" style="gap:14px">{kpi("3", "clientes atendidos: DigitalGov, ibradep e V4PJ", BLUE)}{kpi("10", "vídeos e animações para redes", GREEN)}{kpi("8", "planilhas de dados abertos organizadas", ORANGE)}{kpi("42", "entregas registradas no histórico do projeto", MAG)}</div>
<div class="soft" style="margin-top:14px"><p><b>Prova de uso:</b> o relatório de mercado da DigitalGov mostrou R$ 12,4 mi já vencidos em contratos públicos e virou base do plano comercial de 2027.</p></div></div></div>''', 'Contagem de arquivos e páginas no repositório do projeto, dez. 2026')

# 16 projeção
mx = max(x['rec'] for x in fin)
pg('Projeções financeiras', f'''<h2 style="font-size:32px">Projeção de receita e resultado 2027–2029</h2>
<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:30px;margin-top:14px"><svg viewBox="0 0 520 330" style="width:100%">{"".join(f'<rect x="{70+i*150}" y="{290-x["re"]/mx*250}" width="90" height="{x["re"]/mx*250}" fill="{GREEN}"/><rect x="{70+i*150}" y="{290-(x["re"]+x["ro"])/mx*250}" width="90" height="{x["ro"]/mx*250}" fill="{ORANGE}"/><rect x="{70+i*150}" y="{290-x["rec"]/mx*250}" width="90" height="{x["ra"]/mx*250}" fill="{BLUE}"/><text x="{115+i*150}" y="{280-x["rec"]/mx*250}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="18" fill="{NAVY}">{mi(x["rec"])}</text><text x="{115+i*150}" y="315" text-anchor="middle" font-family="Inter" font-size="14" fill="#6b7390">{x["ano"]}</text>' for i, x in enumerate(fin))}
<rect x="40" y="6" width="12" height="12" fill="{BLUE}"/><text x="58" y="17" font-size="12" font-family="Inter">Assinaturas</text><rect x="150" y="6" width="12" height="12" fill="{ORANGE}"/><text x="168" y="17" font-size="12" font-family="Inter">Painel órgãos</text><rect x="270" y="6" width="12" height="12" fill="{GREEN}"/><text x="288" y="17" font-size="12" font-family="Inter">Estudos</text></svg>
<table><tr><th></th>{"".join(f"<th class='r'>{x['ano']}</th>" for x in fin)}</tr>
{"".join(f"<tr><td>{l}</td>" + "".join(f"<td class='r'>{fn(x)}</td>" for x in fin) + "</tr>" for l, fn in [("Assinantes no fim do ano", lambda x: f(x["assin"])), ("Órgãos com painel", lambda x: f(x["orgaos"])), ("Estudos entregues", lambda x: f(x["estudos"])), ("Receita de assinaturas", lambda x: mi(x["ra"])), ("Receita de painéis", lambda x: mi(x["ro"])), ("Receita de estudos", lambda x: mi(x["re"])), ("<b>Receita total</b>", lambda x: "<b>" + mi(x["rec"]) + "</b>"), ("Margem bruta", lambda x: f(x["mb"]*100) + "%"), ("Despesas", lambda x: mi(x["desp"])), ("<b>EBITDA</b>", lambda x: "<b>" + mi(x["ebitda"]) + "</b>")])}</table></div>
<p class="src">Valores nominais, antes de impostos. Premissas na página seguinte.</p>''')

# 17 premissas
pg('Projeções financeiras', f'''<h2>Premissas do modelo</h2><div class="c2" style="margin-top:20px"><table><tr><th>Premissa</th><th class="r">Valor</th></tr>
<tr><td>Novos assinantes por ano</td><td class="r">150 · 420 · 900</td></tr><tr><td>Assinatura média</td><td class="r">R$ 790/mês</td></tr><tr><td>Perda de assinantes</td><td class="r">25% ao ano</td></tr>
<tr><td>Estudos por ano</td><td class="r">24 · 55 · 100</td></tr><tr><td>Preço médio do estudo</td><td class="r">R$ 28.000</td></tr><tr><td>Novos órgãos com painel</td><td class="r">6 · 24 · 60</td></tr>
<tr><td>Custo direto</td><td class="r">15% assin. · 40% estudo · 20% painel</td></tr></table>
<table><tr><th>Despesa</th>{"".join(f"<th class='r'>{a}</th>" for a in anos)}</tr><tr><td>Equipe</td>{"".join(f"<td class='r'>{mi(v)}</td>" for v in EQ)}</tr><tr><td>Administrativo</td>{"".join(f"<td class='r'>{mi(v)}</td>" for v in ADM)}</tr><tr><td>Marketing e vendas</td>{"".join(f"<td class='r'>{mi(x['desp']-EQ[i]-ADM[i])}</td>" for i, x in enumerate(fin))}</tr></table></div>
<div class="soft" style="margin-top:16px"><p><b>Sensibilidade:</b> se vendermos metade das assinaturas previstas, a receita de 2029 cai cerca de {mi(F3["ra"]/2)} e os estudos seguram o caixa. O ponto de equilíbrio operacional previsto é {be}.</p></div>''')

# 18 investimento
uso = [("Produto: robôs, painel e IA", 40, BLUE), ("Marketing e vendas", 30, GREEN), ("Equipe de pesquisa", 20, ORANGE), ("Reserva de caixa", 10, "#c4cbe0")]
pg('Investimento', f'''<div class="c2"><div><p class="k">O que pedimos</p><h2 style="margin-top:8px">R$ 1 milhão para virar produto</h2>
<p class="lead" style="font-size:16px">Prêmio, aceleração e investimento-semente. Também buscamos subvenção (Centelha, Finep) e o Inova Simples para formalizar a startup.</p>
<div style="margin-top:20px">{hbars(uso, 40, "%")}</div></div>
<div><div class="dark"><p class="k" style="color:{LIME}">O que entregamos em 24 meses</p><ul class="b" style="margin-top:8px">{"".join(f"<li style='border-color:#3a4370'>{x}</li>" for x in ["Radar de Licitações online com alertas diários", f"{f(fin[1]['assin'])} assinantes e {fin[1]['orgaos']} órgãos com painel", "Base histórica organizada de compras públicas", "Marca e software registrados no INPI", "Ponto de equilíbrio operacional em " + be])}</ul></div></div></div>''', 'Fontes de fomento citadas no Atlas GovTech Brasil; confira regras e prazos nos sites oficiais')

# 19 impacto
pg('Impacto', f'''<h2>Impacto social</h2>{cards([("Transparência", "Compras públicas fáceis de ler e comparar.", BLUE), ("Pequenas empresas", "Fornecedor pequeno acha o edital que antes só o grande via.", GREEN), ("Saúde e ambiente", "Cruzamentos como malária × queimadas apontam onde agir primeiro.", ORANGE), ("Municípios pequenos", "Diagnóstico que antes custava caro agora cabe no orçamento.", MAG)])}
<div class="c3" style="margin-top:18px"><div class="soft"><p class="k">ODS 16</p><p style="margin-top:6px">Instituições transparentes e acesso à informação.</p></div><div class="soft"><p class="k">ODS 3 e 13</p><p style="margin-top:6px">Saúde e clima: dados de malária, rios e queimadas.</p></div><div class="soft"><p class="k">ODS 8 e 9</p><p style="margin-top:6px">Mais concorrência e inovação nas compras públicas.</p></div></div>''')

# 20 roadmap
rm = [("T1 2027", "Radar de Licitações em teste com 50 empresas", BLUE), ("T2 2027", "Lançamento pago; leitura dos planos 2027", MAG), ("T3 2027", "Painel municipal; primeiros órgãos", GREEN), ("T4 2027", f"{fin[0]['assin']} assinantes e {fin[0]['estudos']} estudos no ano", ORANGE), ("2028", f"{f(fin[1]['assin'])} assinantes; API aberta", CYAN), ("2029", f"{f(F3['assin'])} assinantes; {mi(F3['rec'])}", NAVY)]
pg('Plano de ação', f'''<h2>Plano de ação</h2><div style="position:relative;margin-top:44px"><div style="position:absolute;left:0;right:0;top:15px;height:4px;background:#e3e6ee"></div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:14px;position:relative">{"".join(f'<div><div style="width:34px;height:34px;border-radius:50%;background:{c};border:5px solid #fff;box-shadow:0 0 0 2px {c}"></div><p style="font-family:Montserrat;font-weight:800;font-size:20px;color:{c};margin-top:14px">{a}</p><p style="margin-top:6px;font-size:13.5px">{b}</p></div>' for a, b, c in rm)}</div></div>
<div class="c3" style="margin-top:40px"><div class="soft"><p class="k">Indicador-chave</p><p style="margin-top:6px">Receita recorrente mensal e número de assinantes ativos.</p></div><div class="soft"><p class="k">Qualidade</p><p style="margin-top:6px">100% dos números com fonte; erros corrigidos em 48 horas.</p></div><div class="soft"><p class="k">Satisfação</p><p style="margin-top:6px">Pesquisa com clientes a cada estudo entregue.</p></div></div>''')

# 21 riscos
pg('Riscos', f'''<h2>Riscos e como reduzimos</h2><table style="margin-top:18px"><tr><th style="width:30%">Risco</th><th style="width:11%">Impacto</th><th>Mitigação</th></tr>
{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [("Portal oficial muda ou sai do ar", "Alto", "Repetição automática, várias fontes e base própria guardada"), ("Erro de classificação", "Médio", "Revisão por pesquisador e regras de exclusão de ruído"), ("Concorrente copia o radar", "Médio", "Cruzamentos e estudos são difíceis de copiar; base histórica própria"), ("Dados pessoais (LGPD)", "Alto", "Só dados públicos; nada de dado sensível de pessoa física"), ("Dependência de poucos clientes de estudo", "Médio", "Assinatura de baixo valor para muitos clientes"), ("Churn alto da assinatura", "Médio", "Alertas úteis todo dia e relatório mensal do ramo do cliente")])}</table>''')

# 22 equipe
pg('Equipe', f'''<h2>Equipe</h2><div class="c4" style="margin-top:22px">{"".join(f'<div class="card top" style="border-top-color:{c}"><div style="width:64px;height:64px;border-radius:50%;background:#eef1f6;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:800;color:{c};font-size:18px">{i}</div><h3 style="margin-top:12px">[Nome]</h3><p class="k" style="margin-top:4px;color:{c}">{a}</p><p style="margin-top:8px">{b}</p></div>' for i, a, b, c in [("CEO", "CEO · Comercial", "Clientes, parcerias e captação.", BLUE), ("DADOS", "Dados e tecnologia", "Robôs de coleta, banco e IA.", GREEN), ("PESQ", "Pesquisa", "Cruzamentos, textos e conferência de fontes.", ORANGE), ("DES", "Design", "Relatórios, mapas, carrosséis e vídeos.", MAG)])}</div>
<div class="soft" style="margin-top:18px"><p>Preencha nomes, formação e resultados de cada sócio. Mentores e parceiros (DigitalGov, ibradep) podem entrar como conselho.</p></div>''')

# 23 fechamento
N[0] += 1
S.append(f'''<section class="s" style="background:{NAVY};color:#fff;padding:0">
<svg width="1280" height="720" style="position:absolute;inset:0">{"".join(f'<rect x="{900+x*46}" y="{40+y*46}" width="36" height="36" rx="5" fill="{PAL[(x+y)%7]}" opacity="{0.2+0.8*((x*y)%5)/4:.2f}"/>' for y in range(14) for x in range(8) if (x+2*y)%3)}</svg>
<div style="position:absolute;left:64px;top:56px">{logo(44, True)}</div>
<div style="position:absolute;left:64px;top:190px;width:780px"><p class="k" style="color:{LIME}">Por que agora</p>
<h1 style="font-size:50px;line-height:1.08;margin-top:14px">Com o PNCP, todo o governo publica no mesmo lugar. Falta alguém organizar.</h1>
<p style="font-size:18px;line-height:1.55;margin-top:20px;color:#d7dcef">Lei 14.133, prazo de abril de 2027 e milhares de editais por mês. Já provamos o método com 32 relatórios. Falta virar produto.</p>
<div style="display:flex;gap:16px;margin-top:30px">{"".join(f'<div style="border:1px solid #4a5585;border-radius:12px;padding:14px 18px"><p style="font-family:Montserrat;font-weight:900;font-size:28px;color:{c}">{a}</p><p style="font-size:12.5px;color:#d7dcef;margin-top:4px">{b}</p></div>' for a, b, c in [("R$ 1 mi", "investimento", LIME), (f(F3["assin"]), "assinantes em 2029", CYAN), (mi(F3["rec"]), "receita em 2029", AMBER)])}</div>
<p style="margin-top:30px;font-size:14px;color:#b9c0d8">Contato: [nome] · [telefone] · [e-mail] · [site]</p></div></section>''')

# 24 fontes
pg('Fontes', f'''<h2>Fontes e método</h2><ul class="b" style="margin-top:18px">
<li>PNCP: 221 editais de digitalização (set.–nov./2026); 108 licitações de serviços por métrica (07/12/2026); 31 licitações de pesquisa e estudos; planos anuais 2027 de 61 órgãos.</li>
<li>IBGE: municípios e população; Censo 2022.</li>
<li>INPE e NASA FIRMS: focos de calor; Sespa: boletim de malária 12/2025.</li>
<li>IGAM e órgãos estaduais: qualidade da água em Minas Gerais.</li>
<li>Diário Oficial do Amazonas e PRODAM: contratos de tecnologia do Estado.</li>
<li>Leis 14.133/2021, 12.527/2011 (LAI), 13.709/2018 (LGPD); Lei Complementar 182/2021 (marco das startups).</li>
<li>Portfólio do projeto: 32 PDFs, 605 páginas, 10 vídeos, 8 planilhas (contagem de dez. 2026).</li></ul>
<p class="src" style="margin-top:14px">As projeções financeiras são estimativas a partir das premissas declaradas e devem ser ajustadas com custos reais.</p>''')

open('org.html', 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Organizador de Dados · Plano de negócios</title>' + CSS + '</head><body>' + ''.join(S) + '</body></html>')
print(len(S), [(x['ano'], round(x['rec']), round(x['ebitda']), x['assin'], x['orgaos']) for x in fin], round(ltv_a), round(cac_a))
