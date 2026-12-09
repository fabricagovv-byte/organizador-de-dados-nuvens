# PDF 2 · Plano Amapá 2027–2030: missões, metas, orçamento e investimentos (proposta técnica).
from ap_style import *

doc = Doc('PLANO AMAPÁ', '2027–2030', 'Plano Amapá 2027–2030 · proposta técnica', 'Plano Amapá 2027–2030 · elaborado por Organizador de Dados')
pg = doc.pg
AP = UF['Amapá']; F25, F26 = F['2025'], F['2026']; fun = F25['funcoes']
REC25 = F25['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)']; REC26 = F26['prev:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)']
G = 0.05
anos = [2027, 2028, 2029, 2030]
rec = {a: REC26 * (1 + G) ** (a - 2026) for a in anos}
INV_ATUAL = F25['liq:INVESTIMENTOS'] / REC25          # 6,0% em 2025
INV_META = [0.08, 0.09, 0.10, 0.10]
inv_atual = {a: rec[a] * INV_ATUAL for a in anos}
inv_meta = {a: rec[a] * INV_META[i] for i, a in enumerate(anos)}
T_ATUAL, T_META = sum(inv_atual.values()), sum(inv_meta.values())
des = D['desoc']; tri = list(des['Amapá'].keys())

MIS = [
 dict(n='M1', cor=RED, nome='Saúde que chega', frase='Menos bebês mortos, malária sob controle e médico no interior.', pct=20,
      base=[('Mortalidade infantil', '19,2 por mil (2024)', '17', '15'), ('Casos de malária', '6.413 (2024)', '4.500', '< 3.000'), ('Médicos por mil habitantes', '≈ 1,5 (CFM)', '1,7', '2,0'), ('Expectativa de vida', '74,3 anos (2024)', '74,8', '75,5')],
      acoes=['Rede mãe-bebê: 7 ou mais consultas de pré-natal, transporte da gestante do interior e leito neonatal regulado', 'Malária Zero: diagnóstico e tratamento em 24 horas, busca ativa em garimpo e área rural, mosquiteiros', 'Unidades fluviais e telessaúde para comunidades ribeirinhas e do interior', 'Residência médica e bolsas com a UNIFAP para fixar médicos no estado', 'Fila de cirurgias e exames pública, por ordem e prazo'],
      fonte='SUS (fundo a fundo), emendas, Tesouro estadual', ind='Mortalidade infantil (SIM/Sinasc); casos (SIVEP-Malária)'),
 dict(n='M2', cor=BLUE, nome='Saneamento e moradia digna', frase='Sair do último lugar do Brasil em esgoto.', pct=14,
      base=[('Domicílios na rede de esgoto', f"{f(AP['rede'],1)}% (2022)", '22%', '35%'), ('Esgoto precário', f"{f(AP['precario'])}% (2022)", '44%', '35%'), ('Gasto estadual em saneamento', mi(fun['Saneamento'][0]) + ' (2025)', 'R$ 120 mi/ano', 'R$ 150 mi/ano')],
      acoes=['Painel público do contrato de concessão, com metas anuais de ligação e multa por atraso', 'Ligação gratuita para famílias de baixa renda (casa pronta para a rede) e tarifa social', 'Urbanização das áreas de ressaca de Macapá e Santana com regularização fundiária (REURB)', 'Fossas sépticas e água tratada em comunidades onde a rede não chega', 'Meta do Marco do Saneamento como referência: 90% de coleta até 2033'],
      fonte='Concessionária (investimento contratual), FGTS/Caixa, Novo PAC, BNDES, Tesouro', ind='Domicílios ligados (concessionária, SINISA, IBGE)'),
 dict(n='M3', cor=INK, nome='Segurança com resultado', frase='Deixar de ser o estado com a maior taxa de mortes violentas.', pct=12,
      base=[('Mortes violentas por 100 mil', '42,5 (2025)', '36', '30'), ('Gasto em segurança', bi(fun['Segurança Pública'][0], 2) + ' (2025)', 'igual, gasto melhor', 'igual, gasto melhor'), ('Dados abertos mensais', 'não', 'sim', 'sim')],
      acoes=['Metas por área (bairro e município) com reunião mensal de resultados', 'Centro integrado de inteligência com polícias, Ministério Público, fronteira e sistema prisional', 'Patrulha Maria da Penha e medidas protetivas monitoradas contra o feminicídio', 'Prevenção para jovens de 15 a 29 anos nos bairros com mais mortes', 'Câmeras corporais e protocolo para reduzir a letalidade policial'],
      fonte='Tesouro estadual, Fundo Nacional de Segurança Pública, emendas', ind='Mortes violentas intencionais (Sejusp, FBSP)'),
 dict(n='M4', cor=OCHRE, nome='Escola que ensina', frase='Sair do fim da fila do Ideb.', pct=16,
      base=[('Ideb ensino médio (rede estadual)', '3,6 (2023)', '4,1', '4,5'), ('Ideb anos finais', '4,1 (2023)', '4,5', '4,9'), ('Ideb anos iniciais', '4,8 (2023)', '5,2', '5,5'), ('Alfabetização 15+', f"{f(D['alfab']['Amapá'],1)}% (2022)", '95%', '96%')],
      acoes=['Avaliação estadual a cada bimestre e reforço para quem ficou para trás', 'Alfabetização na idade certa em parceria com os 16 municípios', 'Ensino médio em tempo integral e técnico ligado a petróleo, saúde e bioeconomia', 'Busca ativa de quem abandonou a escola', 'Internet e energia confiável em todas as escolas do interior'],
      fonte='Fundeb, salário-educação, MEC, Tesouro', ind='Ideb e Saeb (Inep); avaliação estadual'),
 dict(n='M5', cor=ACC, nome='Trabalho e economia da floresta', frase='Mais emprego privado e menos dependência do contracheque público.', pct=7,
      base=[('Desemprego', f"{f(des['Amapá'][tri[-1]],1)}% ({tri[-1][:2]} tri 2026)", '7%', '6%'), ('Setor público na economia', '46% (2021)', '44%', '42%'), ('Gasto em agricultura, indústria e comércio', mi(fun['Agricultura'][0] + fun['Indústria'][0] + fun['Comércio e Serviços'][0]) + ' (2025)', 'R$ 200 mi/ano', 'R$ 250 mi/ano')],
      acoes=['Açaí seguro: selo sanitário com rastreio para batedores e indústria', 'Pesca com gelo, frio e registro do pescado', 'Crédito orientado pela agência de fomento estadual para pequenos negócios', 'Cadastro e qualificação de fornecedores locais para petróleo, porto e obras', 'Turismo de natureza e de fronteira (Oiapoque e Guiana Francesa)'],
      fonte='Tesouro, BNDES, Banco da Amazônia (FNO), Sebrae, emendas', ind='Desemprego (PNAD); empresas e empregos formais (Caged)'),
 dict(n='M6', cor=BLUE, nome='Petróleo e floresta com responsabilidade', frase='Preparar o estado antes do dinheiro chegar.', pct=5,
      base=[('Regra estadual para royalties', 'não existe', 'lei aprovada', 'fundo ativo'), ('Desmatamento (Prodes)', '8 km² (2026)', '< 15 km²', '< 15 km²'), ('Gasto em gestão ambiental', mi(fun['Gestão Ambiental'][0]) + ' (2025)', 'R$ 30 mi/ano', 'R$ 40 mi/ano')],
      acoes=['Lei do Fundo do Futuro: parte dos royalties poupada e aplicada em educação e infraestrutura', 'Plano estadual de resposta a derramamento de óleo, com municípios da costa', 'Programa de conteúdo local: vagas e compras para empresas e trabalhadores do Amapá', 'Captação por resultado: REDD+ jurisdicional e Fundo Amazônia', 'Monitoramento com satélite perto da BR-156 e da costa'],
      fonte='Tesouro, Fundo Amazônia, mercado de carbono jurisdicional, royalties futuros', ind='Prodes (INPE); lei e fundo publicados'),
 dict(n='M7', cor=OCHRE, nome='Infraestrutura, energia e conexão', frase='Ligar o estado: estrada, energia que não cai e internet.', pct=19,
      base=[('BR-156 asfaltada', 'obras em 3 trechos', 'trechos do PAC entregues', 'Macapá–Oiapoque contínua'), ('Hospitais com energia de reserva', 'sem dado público', '100% dos regionais', '100%'), ('Escolas com internet', 'sem dado público', '80%', '100%')],
      acoes=['Escritório estadual que acompanha as obras federais da BR-156 (licença, prazo, desapropriação)', 'Energia solar com baterias em hospitais, escolas e captação de água', 'Estradas estaduais e pontes que levam a produção ao porto', 'Porto de Santana e aeroportos para a nova demanda do petróleo', 'Internet em escolas, postos de saúde e sedes municipais'],
      fonte='Novo PAC (federal), Tesouro, operações de crédito, PPPs', ind='Obras entregues; unidades com energia de reserva e internet'),
 dict(n='M8', cor=INK, nome='Gestão que entrega', frase='Transformar dinheiro autorizado em obra pronta.', pct=7,
      base=[('Execução do investimento', f"{f(F25['liq:INVESTIMENTOS']/F25['dot:INVESTIMENTOS']*100)}% (2025)", '70%', '80%'), ('Pessoal sobre a RCL', f"{f(F26['dtp'],1)}% (2026)", '≤ 44%', '≤ 44%'), ('Precatórios vencidos', mi(F26['rgf:Precatórios Posteriores a 05/05/2000 (inclusive) Vencidos e Não Pagos']), 'plano de quitação', 'zerados')],
      acoes=['Escritório de projetos: carteira de obras com projeto pronto antes do orçamento', 'Reunião mensal de metas com secretários, aberta ao público em painel', 'Serviços digitais: 100 serviços sem fila pelo celular', 'Dados abertos: orçamento, obras, saúde e segurança atualizados todo mês', 'Revisão de contratos e compras conjuntas com os municípios'],
      fonte='Tesouro, BID/Banco Mundial (programas de gestão), BNDES', ind='RREO e RGF (Siconfi); painel de obras'),
]
for m in MIS:
    m['valor'] = T_META * m['pct'] / 100

# 1 capa
doc.raw(f'''<section class="s" style="padding:0">
<div style="position:absolute;left:60px;top:40px;right:60px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {INK};padding-bottom:16px">{wordmark('PLANO AMAPÁ', '2027–2030', 40)}<span class="k" style="color:{GREY}">Proposta técnica · Dezembro de 2026</span></div>
<div style="position:absolute;left:60px;top:132px;width:660px"><p class="k">Missões, metas, orçamento e investimentos</p>
<h1 style="font-size:76px;line-height:.95;font-weight:300;margin-top:14px">Oito missões<br>para quatro anos<br><i style="color:{ACC}">de governo.</i></h1>
<p style="font-size:16px;line-height:1.55;margin-top:26px;max-width:580px">Cada meta parte de um número oficial do documento “Amapá em Dados”. Cada real tem destino, fonte e indicador para medir o resultado.</p></div>
<div style="position:absolute;left:780px;right:60px;top:132px">{"".join(f'<div style="display:grid;grid-template-columns:40px 1fr;gap:10px;border-top:1px solid {INK if i==0 else RULE};padding:9px 0"><span style="font-family:IBM Plex Mono;font-size:12px;color:{m["cor"]}">{m["n"]}</span><span style="font-family:Fraunces;font-size:19px;line-height:1.2">{m["nome"]}</span></div>' for i, m in enumerate(MIS))}</div>
<div style="position:absolute;left:60px;right:60px;bottom:26px;display:flex;justify-content:space-between;font-family:IBM Plex Mono;font-size:9.5px;color:{GREY};border-top:1px solid {RULE};padding-top:8px"><span>Documento técnico para discussão. Não é orçamento aprovado.</span><span>01 / §TOT§</span></div></section>''')

# 2 como ler
pg('Como ler', f'''<h2>Como este plano foi feito</h2><div class="c3" style="margin-top:20px">
<div class="card"><h3>1. Diagnóstico com dados</h3><p style="margin-top:8px">Partimos do “Amapá em Dados”: IBGE, Tesouro Nacional, Inep, FBSP, INPE e Petrobras. Nenhuma meta sem linha de base.</p></div>
<div class="card" style="border-top-color:{ACC}"><h3>2. Poucas prioridades</h3><p style="margin-top:8px">Oito missões, cada uma com até quatro metas. O que não está aqui continua sendo feito, mas não é prioridade do governo.</p></div>
<div class="card" style="border-top-color:{OCHRE}"><h3>3. Dinheiro realista</h3><p style="margin-top:8px">O orçamento parte da receita real de 2025 e 2026. Royalties do petróleo não entram na conta até existirem.</p></div></div>
<div class="c2" style="margin-top:22px"><div class="soft"><p class="k">Princípios</p><ul class="b" style="margin-top:6px"><li>Toda meta tem número, prazo, responsável e fonte de dado.</li><li>Primeiro executar o que já está autorizado, depois pedir mais.</li><li>Interior e capital no mesmo mapa.</li><li>Dado aberto todo mês: o cidadão acompanha.</li></ul></div>
<div class="dark"><p class="k">Atenção</p><p style="margin-top:6px">Valores de investimento por missão são envelopes de planejamento, calculados como parte da receita projetada. Devem ser validados com a Secretaria de Planejamento no PPA 2028–2031 e nas leis orçamentárias.</p></div></div>''')

# 3 visão e missão
pg('Identidade', f'''<h2>Visão, missão e valores propostos</h2><div class="c3" style="margin-top:22px">
<div class="card" style="border-top-color:{ACC}"><p class="k">Visão 2030</p><p style="font-family:Fraunces;font-size:21px;line-height:1.35;margin-top:10px">Um Amapá que cuida da floresta e das pessoas, com serviços que chegam a todos os 16 municípios e uma economia que não depende só do governo.</p></div>
<div class="card" style="border-top-color:{BLUE}"><p class="k">Missão do governo</p><p style="font-family:Fraunces;font-size:21px;line-height:1.35;margin-top:10px">Entregar resultados medidos em saúde, segurança, educação, saneamento e emprego, usando bem cada real e prestando contas todo mês.</p></div>
<div class="card" style="border-top-color:{OCHRE}"><p class="k">Compromisso</p><p style="font-family:Fraunces;font-size:21px;line-height:1.35;margin-top:10px">Nenhuma meta sem número. Nenhum número sem fonte. Nenhuma obra sem projeto.</p></div></div>
<div class="c4" style="margin-top:20px">{"".join(f'<div class="soft"><h3 style="color:{c}">{a}</h3><p style="margin-top:6px">{b}</p></div>' for a, b, c in [("Resultado", "O que vale é o que muda na vida das pessoas.", ACC), ("Transparência", "Dados públicos, atualizados e fáceis de ler.", BLUE), ("Responsabilidade", "Contas em dia e limites da LRF respeitados.", INK), ("Floresta em pé", "Desenvolvimento que não destrói o maior ativo do estado.", OCHRE)])}</div>''')

# 4 visão geral missões
pg('Missões', f'''<h2>As oito missões</h2><div class="c4" style="margin-top:18px;row-gap:22px">{"".join(f'<div class="card" style="border-top-color:{m["cor"]}"><p class="k" style="color:{m["cor"]}">{m["n"]}</p><h3 style="margin-top:4px;font-size:16px">{m["nome"]}</h3><p style="margin-top:6px;font-size:12px">{m["frase"]}</p><p style="font-family:IBM Plex Mono;font-size:11px;margin-top:8px;color:{GREY}">{bi(m["valor"],2)} · {m["pct"]}% do investimento</p></div>' for m in MIS)}</div>
<p class="src" style="margin-top:16px">Investimento estadual proposto 2027–2030: {bi(T_META,1)} (ver páginas de orçamento).</p>''')

# 5-12 missões
for m in MIS:
    pg(f'{m["n"]} · {m["nome"]}', f'''<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:30px"><div><p class="k" style="color:{m['cor']}">Missão {m['n'][1]}</p><h2 style="margin-top:4px;font-size:34px">{m['nome']}</h2><p class="lead" style="margin-top:6px">{m['frase']}</p>
<table style="margin-top:14px"><tr><th>Indicador</th><th>Hoje</th><th class="r">Meta 2028</th><th class="r">Meta 2030</th></tr>{"".join(f"<tr><td>{a}</td><td>{b}</td><td class='r'>{c}</td><td class='r'><b>{d}</b></td></tr>" for a, b, c, d in m['base'])}</table>
<div class="c2" style="margin-top:14px;gap:16px">{kpi(bi(m['valor'],2), 'investimento estadual proposto em 4 anos', m['cor'], 34)}<div class="card" style="border-top-color:{m['cor']}"><p class="k" style="color:{GREY}">Fontes de recursos</p><p style="margin-top:6px;font-size:12px">{m['fonte']}</p><p class="k" style="color:{GREY};margin-top:8px">Como medir</p><p style="margin-top:4px;font-size:12px">{m['ind']}</p></div></div></div>
<div><p class="k">Cinco ações</p><ol style="list-style:none;margin-top:6px">{"".join(f'<li style="display:grid;grid-template-columns:30px 1fr;gap:8px;border-top:1px solid {RULE};padding:9px 0"><span style="font-family:Fraunces;font-size:22px;line-height:1;color:{m["cor"]}">{i+1}</span><span style="font-size:13px;line-height:1.45">{a}</span></li>' for i, a in enumerate(m['acoes']))}</ol></div></div>''',
       'Linhas de base: Amapá em Dados (IBGE, Siconfi, FBSP, Inep, INPE, CFM, SIVEP). Metas: proposta deste plano.')

# 13 orçamento
pg('Orçamento', f'''<div class="c2"><div><p class="k">Receita projetada · R$ bilhões</p>{vbars([('2025', REC25/1e9, GREY), ('2026p', REC26/1e9, GREY)] + [(str(a), rec[a]/1e9, ACC) for a in anos], w=500, h=220, fmt=lambda v: f(v,1))}
<p class="src">2025: realizado. 2026p: previsão atualizada no RREO de out/2026. 2027–2030: +{f(G*100)}% ao ano (nominal), premissa conservadora diante do crescimento de {f((REC25/F['2022']['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)'])**(1/3)*100-100)}% ao ano de 2022 a 2025.</p></div>
<div><h2 style="font-size:30px">{bi(sum(rec.values()),1)} de receita em quatro anos. Quanto vira investimento?</h2>
<table style="margin-top:14px"><tr><th>Cenário</th><th class="r">% da receita</th><th class="r">Total 2027–2030</th></tr>
<tr><td>Ritmo de 2025</td><td class="r">{f(INV_ATUAL*100,1)}%</td><td class="r">{bi(T_ATUAL,1)}</td></tr>
<tr><td><b>Proposta do plano</b></td><td class="r"><b>8% → 10%</b></td><td class="r"><b>{bi(T_META,1)}</b></td></tr>
<tr><td>Diferença</td><td class="r"></td><td class="r" style="color:{ACC}"><b>+{bi(T_META-T_ATUAL,1)}</b></td></tr></table>
<div class="soft" style="margin-top:14px"><p><b>De onde sai a diferença:</b> o orçamento de 2025 já autorizava {bi(F25['dot:INVESTIMENTOS'],2)} em investimento, mas só {bi(F25['liq:INVESTIMENTOS'],2)} foram liquidados. Executar 80% do autorizado, com receita crescendo, já cobre quase toda a meta, sem aumentar imposto.</p></div></div></div>''', 'Siconfi (RREO 2025 e 2026); projeções e cenários deste plano')

# 14 distribuição
pg('Orçamento', f'''<div class="c2"><div><p class="k">Investimento estadual proposto por missão · 2027–2030 · R$ milhões</p>{hbars([(m['n'] + ' ' + m['nome'], m['valor']/1e6, m['cor']) for m in MIS], dec=0, lw=230)}</div>
<div><table><tr><th>Ano</th><th class="r">Receita</th><th class="r">% invest.</th><th class="r">Investimento</th></tr>{"".join(f"<tr><td>{a}</td><td class='r'>{bi(rec[a],1)}</td><td class='r'>{f(INV_META[i]*100)}%</td><td class='r'>{bi(inv_meta[a],2)}</td></tr>" for i, a in enumerate(anos))}<tr><td><b>Total</b></td><td class='r'><b>{bi(sum(rec.values()),1)}</b></td><td></td><td class='r'><b>{bi(T_META,2)}</b></td></tr></table>
<div class="soft" style="margin-top:14px"><p><b>Custeio continua:</b> saúde ({bi(fun['Saúde'][0],2)}), educação ({bi(fun['Educação'][0],2)}) e segurança ({bi(fun['Segurança Pública'][0],2)}) já recebem muito em despesa corrente (2025). O investimento acima é adicional e vai para obra, equipamento e sistema.</p></div></div></div>''', 'Cálculo do plano sobre receita projetada; despesa por função: Siconfi, RREO 2025, Anexo 2')

# 15 fontes de financiamento
fin = [('Tesouro estadual', 'Investimento próprio, contrapartidas', 'Melhorar a execução é o primeiro passo'),
       ('Operações de crédito', 'Saneamento, energia, estradas, gestão', f"Dívida líquida negativa ({f(F26['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'],1)}% da RCL) dá espaço; depende da CAPAG e do Senado"),
       ('Novo PAC (União)', 'BR-156, saneamento, habitação, saúde', 'BR-156: R$ 550 mi (116 km) + ≈ R$ 158 mi (Tronco Sul) já anunciados'),
       ('Fundo Amazônia e REDD+', 'Floresta, bioeconomia, fiscalização', 'Pagamento por resultado exige séries de desmatamento auditáveis'),
       ('BNDES, FNO e bancos de desenvolvimento', 'Crédito produtivo, infraestrutura, gestão', 'Linhas para estados e para empresas locais'),
       ('Concessões e PPPs', 'Saneamento, iluminação, terminais', 'Investimento privado com metas no contrato'),
       ('Emendas parlamentares', 'Saúde, educação, equipamentos', 'Alinhar a bancada às 8 missões'),
       ('Royalties do petróleo', 'Fundo do Futuro', 'Não contar antes da produção: cenário apenas')]
pg('Financiamento', f'''<h2 style="font-size:32px">De onde vem o dinheiro</h2><table style="margin-top:14px"><tr><th style="width:24%">Fonte</th><th style="width:30%">Para quê</th><th>Observação</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in fin)}</table>''', 'Siconfi (RGF 2026); DNIT/Novo PAC; Atlas GovTech Brasil (fontes de fomento)')

# 16 carteira
cart = [('M1', 'Rede mãe-bebê e leitos neonatais regionais', 'Macapá, Santana, Oiapoque, Laranjal do Jari'), ('M1', 'Unidades fluviais e telessaúde', 'Arquipélago do Bailique, interior'),
        ('M2', 'Urbanização de áreas de ressaca com REURB', 'Macapá e Santana'), ('M2', 'Ligações de esgoto para baixa renda', 'Todos os municípios com rede'),
        ('M3', 'Centro integrado de inteligência', 'Macapá, com núcleos regionais'), ('M4', 'Escolas de tempo integral e técnico', '16 municípios'),
        ('M5', 'Selo do açaí e polos de frio da pesca', 'Macapá, Santana, Oiapoque, Calçoene, Amapá'), ('M6', 'Plano de resposta a derramamento de óleo', 'Costa: Oiapoque, Calçoene, Amapá'),
        ('M7', 'Energia solar com baterias em hospitais e escolas', 'Interior primeiro'), ('M7', 'Acompanhamento das obras da BR-156', 'Trechos Sul e Norte'),
        ('M8', 'Escritório de projetos e painel de obras', 'Governo do Estado')]
pg('Investimentos', f'''<h2 style="font-size:32px">Carteira inicial de investimentos</h2><table style="margin-top:12px"><tr><th style="width:8%">Missão</th><th>Projeto</th><th style="width:36%">Onde</th></tr>{"".join(f"<tr><td style='color:{next(m['cor'] for m in MIS if m['n']==a)}'><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in cart)}</table>
<p class="src">Custos por projeto dependem de projeto básico. O valor de cada missão (página de orçamento) é o teto de planejamento.</p>''')

# 17 100 dias
cem = [('Dias 1–30', ['Publicar o painel com as linhas de base deste plano', 'Raio-x das obras paradas e do investimento autorizado e não executado', 'Nomear responsável por cada missão']),
       ('Dias 31–60', ['Plano de ação da malária para a estação de chuvas', 'Cobrar da concessionária o cronograma de esgoto por município', 'Pacto de metas da segurança por área']),
       ('Dias 61–100', ['Enviar à Assembleia a Lei do Fundo do Futuro (royalties)', 'Lançar o escritório de projetos e a primeira carteira de obras', 'Primeira reunião pública de resultados, com dados abertos'])]
pg('Primeiros 100 dias', f'''<h2>Primeiros 100 dias</h2><div class="c3" style="margin-top:22px">{"".join(f'<div class="card" style="border-top-color:{c}"><p class="big" style="font-size:30px;color:{c}">{a}</p><ul class="b" style="margin-top:10px">{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for (a, xs), c in zip(cem, [ACC, BLUE, OCHRE]))}</div>''')

# 18 painel de metas
pg('Painel de metas', f'''<h2 style="font-size:32px">Painel de metas 2027–2030</h2><table style="margin-top:12px"><tr><th style="width:8%">Missão</th><th>Indicador</th><th>Hoje</th><th class="r">2028</th><th class="r">2030</th></tr>{"".join(f"<tr><td style='color:{m['cor']}'><b>{m['n']}</b></td><td>{a}</td><td>{b}</td><td class='r'>{c}</td><td class='r'><b>{d}</b></td></tr>" for m in MIS for a, b, c, d in m['base'][:2])}</table>''', 'Linhas de base: Amapá em Dados. Metas: proposta deste plano.')

# 19 governança
pg('Governança', f'''<h2>Como o governo vai acompanhar</h2><div class="c3" style="margin-top:20px">
<div class="card" style="border-top-color:{ACC}"><h3>Escritório de entregas</h3><p style="margin-top:8px">Pequena equipe ligada ao governador que acompanha as 8 missões, cobra prazos e destrava problemas entre secretarias.</p></div>
<div class="card" style="border-top-color:{BLUE}"><h3>Rotina mensal</h3><p style="margin-top:8px">Cada missão apresenta seus números todo mês. A cada trimestre, uma reunião aberta à imprensa e à sociedade.</p></div>
<div class="card" style="border-top-color:{OCHRE}"><h3>Painel público</h3><p style="margin-top:8px">Metas, obras e gastos na internet, atualizados com os mesmos dados do Siconfi, IBGE e sistemas do Estado.</p></div></div>
<div class="dark" style="margin-top:22px"><p><b>Regra simples:</b> se uma meta ficar dois trimestres seguidos fora do rumo, a missão apresenta um plano de correção com prazo e responsável.</p></div>''')

# 20 riscos
pg('Riscos', f'''<h2>Riscos e como reduzir</h2><table style="margin-top:16px"><tr><th style="width:28%">Risco</th><th style="width:10%">Impacto</th><th>Como reduzir</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
 ('Queda de transferências federais', 'Alto', f'{f(F25["rec:TRANSFERÊNCIAS CORRENTES"]/REC25*100)}% da receita vem da União: reserva de caixa e aumento da arrecadação própria'),
 ('Investimento continuar travado', 'Alto', 'Escritório de projetos, projeto pronto antes do orçamento, compras planejadas'),
 ('Petróleo não virar produção', 'Médio', 'Plano não conta com royalties; fundo só recebe se houver receita'),
 ('Acidente ambiental na costa', 'Alto', 'Plano de resposta, simulados e exigência de garantias das empresas'),
 ('Atraso da concessão de saneamento', 'Alto', 'Metas anuais públicas, multa contratual e regulação ativa'),
 ('Crescimento da folha de pessoal', 'Médio', 'Meta de ficar abaixo do limite de alerta (44,1% da RCL)'),
 ('Dados oficiais com atraso', 'Médio', 'Painel estadual próprio, com atualização mensal')])}</table>''')

# 21 fontes
pg('Fontes', f'''<h2>Fontes</h2><ul class="b" style="margin-top:12px;columns:2;column-gap:30px">
<li>Amapá em Dados (documento que acompanha este plano).</li><li>Tesouro Nacional. Siconfi: RREO e RGF do Estado do Amapá, 2022–2026.</li><li>IBGE. Censo 2022, Estimativas de População, PIB dos Municípios, PNAD Contínua, Tábuas de Mortalidade 2024.</li><li>FBSP. Anuário Brasileiro de Segurança Pública 2025 e 2026.</li><li>Inep. Ideb 2023.</li>
<li>INPE. Prodes 2025 e 2026.</li><li>CFM. Demografia Médica.</li><li>SIVEP-Malária via Oliveira et al. (2025).</li><li>Petrobras. Comunicados do poço Morpho (2026).</li><li>DNIT e Ministério dos Transportes. BR-156 / Novo PAC.</li><li>MDS. Bolsa Família (jun. 2026).</li><li>Lei 14.026/2020 (Marco do Saneamento); LC 101/2000 (LRF).</li></ul>
<p class="src" style="margin-top:14px">Metas, cenários e valores por missão são propostas técnicas para discussão e devem ser validados pelas secretarias e pelos instrumentos de planejamento (PPA, LDO e LOA).</p>''')

doc.save('ap2.html', 'Plano Amapá 2027–2030')
print(doc.N, bi(T_ATUAL), bi(T_META), {m['n']: bi(m['valor']) for m in MIS})
