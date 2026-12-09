# PDF 1 · Amapá em Dados: pesquisa e análise do que o novo governo recebe.
from ap_style import *

doc = Doc('AMAPÁ', 'EM DADOS', 'Amapá em Dados · o que o governo 2027–2030 recebe', 'Amapá em Dados · elaborado por Organizador de Dados')
pg = doc.pg
AP = UF['Amapá']; BR = UF['Brasil']
F25, F26, F24, F23, F22 = F['2025'], F['2026'], F['2024'], F['2023'], F['2022']
M = sorted(MUN.items(), key=lambda t: -t[1]['pop22'])
mac_sant = (MUN['1600303']['pop22'] + MUN['1600600']['pop22']) / POP22 * 100
cresc26 = (POP26 / POP22 - 1) * 100
pibpc_rank = sorted([(n, u['pibpc']) for n, u in UF.items() if 'pibpc' in u and n != 'Brasil'], key=lambda t: -t[1])
rk_pib = [n for n, _ in pibpc_rank].index('Amapá') + 1
esg_rank = sorted([(n, u['rede']) for n, u in UF.items() if 'rede' in u and n != 'Brasil'], key=lambda t: t[1])
cr_rank = sorted([(n, u['cresc']) for n, u in UF.items() if u.get('cresc') is not None and n != 'Brasil'], key=lambda t: -t[1])
rk_cr = [n for n, _ in cr_rank].index('Amapá') + 1
pib = D['pib_serie']
va21 = dict(agro=346361, ind=2365597, serv=7215089, adm=8578395); vat = sum(va21.values())
des = D['desoc']; ren = D['renda']; tri = list(des['Amapá'].keys())
inv = {a: (F[a]['liq:INVESTIMENTOS'], F[a]['dot:INVESTIMENTOS']) for a in ['2022', '2023', '2024', '2025', '2026']}
fpe_icms = F25['rcl:Cota-Parte do FPE'] / F25['rcl:ICMS']
transf_pct = F25['rec:TRANSFERÊNCIAS CORRENTES'] / F25['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)'] * 100
fun25 = F25['funcoes']
pc = lambda v: v / POP26
SIC = 'Tesouro Nacional, Siconfi: RREO e RGF do Estado do Amapá'

# 1 capa
doc.raw(f'''<section class="s" style="padding:0">
<div style="position:absolute;left:60px;top:40px;right:60px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {INK};padding-bottom:16px">{wordmark('AMAPÁ', 'EM DADOS', 40)}<span class="k" style="color:{GREY}">Pesquisa e análise de dados · Dezembro de 2026</span></div>
<div style="position:absolute;left:60px;top:132px;width:640px"><p class="k">Para o governo que assume em 1º de janeiro de 2027</p>
<h1 style="font-size:78px;line-height:.95;font-weight:300;margin-top:14px">O Amapá que<br>o novo governo<br><i style="color:{ACC}">vai receber.</i></h1>
<p style="font-size:16px;line-height:1.55;margin-top:26px;max-width:560px">Pessoas, economia, contas do Estado, saúde, saneamento, educação, segurança, ambiente, petróleo e infraestrutura. Dados oficiais, cruzados e com fonte em cada página.</p></div>
<div style="position:absolute;left:770px;right:60px;top:132px">{"".join(f'<div style="display:grid;grid-template-columns:150px 1fr;gap:12px;align-items:baseline;border-top:1px solid {INK if i==0 else RULE};padding:11px 0"><span style="font-family:Fraunces;font-weight:300;font-size:30px;color:{c}">{a}</span><span style="font-size:12px;line-height:1.35">{b}</span></div>' for i, (a, b, c) in enumerate([
 (f(POP26/1000) + ' mil', f'habitantes estimados em {D["est_ano"]} (IBGE)', INK), (bi(pib['2023']*1000, 1), 'PIB de 2023, o último publicado pelo IBGE', INK), (bi(F25['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)'], 1), 'receita do Estado em 2025', INK),
 (f(AP['rede'], 1) + '%', 'dos domicílios ligados à rede de esgoto: o menor do Brasil', RED), ('45,1', 'mortes violentas por 100 mil (2024): a maior taxa do país', RED), ('3', 'descobertas de petróleo no poço Morpho em 2026', ACC)]))}</div>
<div style="position:absolute;left:60px;right:60px;bottom:26px;display:flex;justify-content:space-between;font-family:IBM Plex Mono;font-size:9.5px;color:{GREY};border-top:1px solid {RULE};padding-top:8px"><span>IBGE · Tesouro Nacional (Siconfi) · FBSP · INPE · Petrobras · DNIT · MDS · SIVEP-Malária</span><span>01 / §TOT§</span></div></section>''')

# 2 resumo
ach = [("Contas", f"O Estado fechou 2025 com receita de {bi(F25['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)'],1)} e caixa maior que a dívida (dívida líquida negativa de {bi(-F26['rgf:DÍVIDA CONSOLIDADA LÍQUIDA (DCL) (III) = (I - II)'],2)} em ago/2026). Pessoal em {f(F26['dtp'],1)}% da receita corrente líquida, abaixo do limite de 49%."),
       ("Investimento", f"O dinheiro existe, a execução não: em 2025 só {f(inv['2025'][0]/inv['2025'][1]*100)}% do investimento autorizado foi liquidado ({mi(inv['2025'][0])} de {mi(inv['2025'][1])})."),
       ("Dependência", f"{f(transf_pct)}% da receita vem de transferências. Para cada R$ 1 de ICMS o Estado recebe R$ {f(fpe_icms,1)} de FPE. A administração pública é {f(va21['adm']/vat*100)}% da economia."),
       ("Saneamento", f"Só {f(AP['rede'],1)}% dos domicílios têm esgoto na rede, o pior índice do Brasil. Metade ({f(AP['precario'])}%) usa fossa rudimentar, vala ou rio."),
       ("Saúde", "Expectativa de vida de 74,3 anos e mortalidade infantil de 19,2 por mil (2024): entre as piores do país. Malária voltou a subir em 2023–2024."),
       ("Segurança", "Maior taxa de mortes violentas do Brasil em 2024 (45,1 por 100 mil) e de novo em 2025 (42,5), apesar de queda. O governo estadual contesta a metodologia."),
       ("Trabalho", f"Desemprego de {f(des['Amapá'][tri[-1]],1)}% no {tri[-1]}, contra {f(des['Brasil'][tri[-1]],1)}% no Brasil. Renda média de R$ {f(ren['Amapá'][tri[-1]])}."),
       ("Oportunidade", "Petróleo na Foz do Amazonas (3 descobertas em 2026), BR-156 com obras do Novo PAC e 70% do território protegido: base para bioeconomia.")]
pg('Resumo', f'''<p class="k">Resumo executivo</p><h2 style="margin-top:6px">Oito fatos que o novo governo precisa saber no primeiro dia</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:30px;margin-top:16px">{"".join(f'<div style="display:grid;grid-template-columns:110px 1fr;gap:12px;border-top:1px solid {RULE};padding:9px 0"><span class="k" style="color:{RED if i in (3,4,5) else ACC}">{a}</span><p style="font-size:12.5px">{b}</p></div>' for i, (a, b) in enumerate(ach))}</div>''',
   'IBGE; Siconfi; FBSP Anuário 2025 e 2026; IBGE Tábuas de Mortalidade 2024; Petrobras')

# 3 mapa população
pg('Território', f'''<div style="display:grid;grid-template-columns:470px 1fr;gap:30px"><div><p class="k">16 municípios</p><h2 style="margin-top:6px;font-size:32px">Três em cada quatro amapaenses vivem em Macapá e Santana</h2>
{mapa({k: m['pop26'] for k, m in MUN.items()}, w=330, h=400, breaks=[8000, 13000, 25000, 100000], fmtv=lambda v: f(v/1000, 0) + ' mil', title=f'População {D["est_ano"]}')}</div>
<div><table><tr><th>Município</th><th class="r">Censo 2022</th><th class="r">Estimativa {D["est_ano"]}</th><th class="r">Variação</th><th class="r">PIB 2023</th></tr>{"".join(f"<tr><td>{m['nome']}</td><td class='r'>{f(m['pop22'])}</td><td class='r'>{f(m['pop26'])}</td><td class='r'>+{f((m['pop26']/m['pop22']-1)*100,1)}%</td><td class='r'>{mi(m['pib']*1000)}</td></tr>" for k, m in M)}
<tr><td><b>Amapá</b></td><td class='r'><b>{f(POP22)}</b></td><td class='r'><b>{f(POP26)}</b></td><td class='r'><b>+{f(cresc26,1)}%</b></td><td class='r'><b>{mi(pib['2023']*1000)}</b></td></tr></table>
<p class="src">Macapá e Santana: {f(mac_sant)}% da população em 2022.</p></div></div>''', f'IBGE, Censo 2022 (tabela 4709), Estimativas de População {D["est_ano"]} (tabela 6579), PIB dos Municípios 2023 (tabela 5938); malha municipal IBGE')

# 4 população
pg('População', f'''<div class="c2"><div><p class="k">Crescimento</p><h2 style="margin-top:6px;font-size:32px">Um estado jovem que cresce acima da média</h2>
<div class="c2" style="margin-top:18px;gap:16px">{kpi(f(AP['cresc'],2)+'%', f'crescimento ao ano de 2010 a 2022, {rk_cr}º maior do país (Brasil: {f(BR["cresc"],2)}%)', ACC)}{kpi('+'+f(cresc26,1)+'%', f'de 2022 a {D["est_ano"]}, segundo a estimativa do IBGE', INK)}{kpi(f(AP['dom']/1000)+' mil', 'domicílios ocupados no Censo 2022', INK)}{kpi(f(D['alfab']['Amapá'],1)+'%', f'sabem ler e escrever (15 anos ou mais), acima do Brasil ({f(D["alfab"]["Brasil"],1)}%)', ACC)}</div></div>
<div><p class="k">População estimada · Amapá</p>{lines([('Amapá', ACC, [(a[-2:], D['est_uf'].get(f'Amapá|{a}')) for a in [str(y) for y in range(2011, int(D['est_ano'])+1)] if D['est_uf'].get(f'Amapá|{a}')])], w=500, h=230, fmt=lambda v: f(v/1000) + ' mil')}
<div class="soft" style="margin-top:10px"><p><b>O que significa:</b> mais gente pede mais escola, posto de saúde e emprego todo ano. Em quatro anos de governo, o estado deve ganhar algo como 40 a 50 mil habitantes, se o ritmo recente continuar.</p></div></div></div>''', 'IBGE, Censo 2022 (tabelas 4709 e 9543) e Estimativas de População (tabela 6579). Estimativas de 2010 e de anos de censo não constam da série.')

# 5 economia
pg('Economia', f'''<div class="c2"><div><p class="k">Produto Interno Bruto · R$ bilhões correntes</p>{lines([('PIB do Amapá', ACC, [(a[-2:], pib[a]/1e6) for a in sorted(pib)])], w=520, h=250, fmt=lambda v: f(v, 1))}
<p class="src">Valores nominais, sem descontar a inflação. Último ano publicado: 2023.</p></div>
<div><h2 style="font-size:32px">Economia de {bi(pib['2023']*1000,1)}, que cresceu {f((pib['2023']/pib['2022']-1)*100,1)}% em 2023 (valor nominal)</h2>
<div class="c2" style="margin-top:16px;gap:16px">{kpi('R$ '+f(AP['pibpc']/1000,1)+' mil', f'PIB por habitante em 2023: {rk_pib}º entre os 27 estados', INK)}{kpi('R$ '+f(BR['pibpc']/1000,1)+' mil', 'PIB por habitante do Brasil', GREY)}</div>
<p class="k" style="margin-top:18px">PIB por habitante · estados vizinhos e Brasil, R$ mil</p>{hbars([(n, UF[n]['pibpc']/1000, ACC if n=='Amapá' else (GREY if n=='Brasil' else INK)) for n in ['Brasil','Roraima','Amapá','Amazonas','Pará','Acre']], suf='', lw=120)}</div></div>''', 'IBGE, Contas Regionais / PIB dos Municípios (tabela 5938) e Censo 2022')

# 6 estrutura econômica
pg('Economia', f'''<div class="c2"><div><p class="k">De onde vem a riqueza · valor adicionado 2021</p><h2 style="margin-top:6px;font-size:32px">Quase metade da economia é o próprio governo</h2>
<div style="margin-top:18px">{hbars([('Administração, saúde e educação públicas', va21['adm']/vat*100, RED), ('Comércio e serviços privados', va21['serv']/vat*100, INK), ('Indústria (inclui energia e mineração)', va21['ind']/vat*100, BLUE), ('Agropecuária', va21['agro']/vat*100, ACC)], 50, '%', lw=230)}</div>
<div class="soft" style="margin-top:18px"><p><b>Leitura:</b> quando o salário do servidor atrasa ou o repasse federal cai, toda a economia sente. Diversificar é questão de sobrevivência, não de enfeite.</p></div></div>
<div><p class="k">PIB por município 2023 · R$ milhões</p>{hbars([(m['nome'], m['pib']/1000, ACC if i < 2 else INK) for i, (k, m) in enumerate(sorted(MUN.items(), key=lambda t: -t[1]['pib'])[:10])], lw=150, dec=0)}
<p class="src">Macapá responde por {f(MUN['1600303']['pib']/pib['2023']*100)}% do PIB do estado.</p></div></div>''', 'IBGE, PIB dos Municípios (tabela 5938): composição de 2021, último ano com abertura por setor no momento da consulta; PIB municipal de 2023')

# 7 trabalho
pg('Trabalho e renda', f'''<h2 style="font-size:30px">Desemprego acima da média e renda abaixo do Brasil</h2><div class="c2" style="margin-top:14px"><div><p class="k">Taxa de desemprego · %</p>{lines([('Amapá', RED, [(t[:2]+t[-2:], des['Amapá'][t]) for t in tri]), ('Norte', OCHRE, [(t[:2]+t[-2:], des['Norte'][t]) for t in tri]), ('Brasil', INK, [(t[:2]+t[-2:], des['Brasil'][t]) for t in tri])], w=460, h=230, ymin=0, every=2)}</div>
<div><p class="k">Rendimento médio do trabalho · R$</p>{lines([('Amapá', ACC, [(t[:2]+t[-2:], ren['Amapá'][t]) for t in tri]), ('Norte', OCHRE, [(t[:2]+t[-2:], ren['Norte'][t]) for t in tri]), ('Brasil', INK, [(t[:2]+t[-2:], ren['Brasil'][t]) for t in tri])], w=460, h=230, ymin=2400, fmt=lambda v: f(v), every=2)}</div></div>
<div class="dark" style="margin-top:6px"><p>No {tri[-1]}, o desemprego no Amapá foi de <b>{f(des['Amapá'][tri[-1]],1)}%</b>, contra {f(des['Brasil'][tri[-1]],1)}% no Brasil. A renda média (R$ {f(ren['Amapá'][tri[-1]])}) é maior que a do Norte, mas {f((1-ren['Amapá'][tri[-1]]/ren['Brasil'][tri[-1]])*100)}% menor que a do Brasil.</p></div>''', 'IBGE, PNAD Contínua trimestral (tabelas 4099 e 5436). Rótulos: 1º–4º trimestre e ano')

# 8 receitas
yrs = ['2022', '2023', '2024', '2025']
pg('Contas do Estado', f'''<div class="c2"><div><p class="k">Receita realizada · R$ bilhões</p>{vbars([(a, F[a]['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)']/1e9, ACC) for a in yrs] + [('2026*', F26['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)']/1e9, GREY)], w=500, h=230, fmt=lambda v: f(v,1))}
<p class="src">* 2026 até outubro (5º bimestre).</p>
<p class="k" style="margin-top:12px">Principais fontes · 12 meses até out/2026 · R$ bilhões</p>{hbars([('Cota do FPE (União)', F26['rcl:Cota-Parte do FPE']/1e9, RED), ('ICMS', F26['rcl:ICMS']/1e9, ACC), ('Transferências do Fundeb', F26['rcl:Transferências do FUNDEB']/1e9, INK), ('IPVA', F26['rcl:IPVA']/1e9, INK)], suf='', dec=2, lw=170)}</div>
<div><h2 style="font-size:32px">Receita subiu {f((F25['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)']/F22['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)']-1)*100)}% em três anos, mas depende da União</h2>
<div class="c2" style="margin-top:16px;gap:16px">{kpi(f(transf_pct)+'%', 'da receita de 2025 veio de transferências correntes', RED)}{kpi('R$ '+f(fpe_icms,1), 'de FPE para cada R$ 1 de ICMS arrecadado', INK)}{kpi(bi(F26['rcl:RECEITA CORRENTE LÍQUIDA (III) = (I - II)'],1), 'receita corrente líquida em 12 meses até out/2026', ACC)}{kpi(mi(F26['rec:OPERAÇÕES DE CRÉDITO']), 'em empréstimos recebidos em 2026 até outubro', INK)}</div></div></div>''', SIC + ' (Anexos 1 e 3). Valores nominais.')

# 9 despesas
pg('Contas do Estado', f'''<div class="c2"><div><p class="k">Investimento: autorizado × executado · R$ milhões</p>
<table style="margin-top:8px"><tr><th>Ano</th><th class="r">Autorizado</th><th class="r">Liquidado</th><th class="r">Execução</th></tr>{"".join(f"<tr><td>{a}{'*' if a=='2026' else ''}</td><td class='r'>{f(d/1e6)}</td><td class='r'>{f(l/1e6)}</td><td class='r'><b style='color:{RED if l/d<.5 else INK}'>{f(l/d*100)}%</b></td></tr>" for a, (l, d) in inv.items())}</table>
<p class="src">* 2026 até outubro.</p>
<div class="soft" style="margin-top:14px"><p><b>O gargalo é gestão:</b> todo ano metade ou mais do investimento autorizado não sai do papel. Projeto, licitação e obra travam antes do dinheiro acabar.</p></div></div>
<div><p class="k">Para onde foi o dinheiro em 2025 · R$ bilhões liquidados</p>{hbars([('Pessoal e encargos', F25['liq:PESSOAL E ENCARGOS SOCIAIS']/1e9, INK), ('Custeio (outras despesas correntes)', F25['liq:OUTRAS DESPESAS CORRENTES']/1e9, OCHRE), ('Investimentos', F25['liq:INVESTIMENTOS']/1e9, ACC), ('Amortização da dívida', F25['liq:AMORTIZAÇÃO DA DÍVIDA']/1e9, GREY), ('Juros da dívida', F25['liq:JUROS E ENCARGOS DA DÍVIDA']/1e9, GREY)], dec=2, lw=210)}
<p style="margin-top:14px">Pessoal ficou com <b>{f(F25['liq:PESSOAL E ENCARGOS SOCIAIS']/F25['liq:DESPESAS (EXCETO INTRA-ORÇAMENTÁRIAS) (VIII)']*100)}%</b> da despesa liquidada; investimento com <b>{f(F25['liq:INVESTIMENTOS']/F25['liq:DESPESAS (EXCETO INTRA-ORÇAMENTÁRIAS) (VIII)']*100,1)}%</b>.</p></div></div>''', SIC + ' (Anexo 1, despesas por categoria). Liquidado = serviço entregue e reconhecido.')

# 10 por função
fs = sorted(((n, v[0]) for n, v in fun25.items() if v[0]), key=lambda t: -t[1])[:14]
pg('Contas do Estado', f'''<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:30px"><div><p class="k">Despesa liquidada por área em 2025 · R$ milhões</p>{hbars([(n, v/1e6, RED if n in ('Gestão Ambiental','Saneamento') else (ACC if n in ('Saúde','Educação','Segurança Pública') else INK)) for n, v in fs] + [('Saneamento', fun25['Saneamento'][0]/1e6, RED), ('Gestão Ambiental', fun25['Gestão Ambiental'][0]/1e6, RED)], dec=0, lw=170)}</div>
<div><h2 style="font-size:30px">Saúde e educação lideram. Saneamento e ambiente quase não aparecem.</h2>
<table style="margin-top:14px"><tr><th>Área</th><th class="r">Por habitante/ano</th></tr>{"".join(f"<tr><td>{n}</td><td class='r'>R$ {f(fun25[n][0]/POP26)}</td></tr>" for n in ['Saúde','Educação','Segurança Pública','Saneamento','Gestão Ambiental'])}</table>
<div class="soft" style="margin-top:14px"><p>O estado com o pior esgoto do país liquidou {mi(fun25['Saneamento'][0])} em saneamento em 2025, e {mi(fun25['Gestão Ambiental'][0])} em gestão ambiental, num território 70% protegido. Parte do saneamento é responsabilidade da concessionária, mas o Estado precisa fiscalizar e completar.</p></div></div></div>''', SIC + f' (Anexo 2, por função). Por habitante: população estimada {D["est_ano"]}.')

# 11 LRF
pg('Contas do Estado', f'''<p class="k">Limites da Lei de Responsabilidade Fiscal</p><h2 style="margin-top:6px">As contas estão em ordem, e isso é um ativo para quem chega</h2>
<div class="c4" style="margin-top:18px">{kpi(f(F26['dtp'],1)+'%', 'despesa com pessoal do Executivo sobre a RCL (2º quadr. 2026). Limite: 49%; alerta: 44,1%', ACC)}{kpi(bi(F26['rgf:DÍVIDA CONSOLIDADA - DC (I)'],2), 'dívida consolidada em ago/2026', INK)}{kpi(f(F26['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'],1)+'%', 'dívida líquida sobre a RCL: negativa, o caixa supera a dívida. Limite: 200%', ACC)}{kpi(mi(F26['rgf:Precatórios Posteriores a 05/05/2000 (inclusive) Vencidos e Não Pagos']), 'em precatórios vencidos e não pagos', RED)}</div>
<div class="c2" style="margin-top:20px"><div><p class="k">Dívida líquida sobre a RCL · %</p>{vbars([(a, F[a]['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'], INK if F[a]['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)']>0 else ACC) for a in ['2022','2023']], w=200, h=150, fmt=lambda v: f(v,1)+'%')}
<p class="src">2024: {f(F24['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'],1)}% · 2025: {f(F25['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'],1)}% · 2026: {f(F26['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'],1)}% (negativos)</p></div>
<div class="soft"><p><b>Caixa:</b> disponibilidade bruta de {bi(F26['rgf:Disponibilidade de Caixa Bruta'],1)} em ago/2026. Atenção: grande parte é dinheiro carimbado (previdência, saúde, educação, convênios) e não pode ser gasto livremente. O ponto positivo é o espaço para novas operações de crédito, que dependem da nota de capacidade de pagamento (CAPAG) do Tesouro.</p></div></div>''', 'Tesouro Nacional, Siconfi: RGF do Poder Executivo do Amapá, anexos 1 e 2 (3º quadr. 2022–2025; 2º quadr. 2026)')

# 12 saúde
mal = [(2014,14721),(2015,15381),(2016,13501),(2017,16566),(2018,16337),(2019,11659),(2020,3794),(2021,4416),(2022,3094),(2023,6322),(2024,6413)]
pg('Saúde', f'''<div class="c2"><div><p class="k">Indicadores de saúde</p><h2 style="margin-top:6px;font-size:32px">Vive-se menos e morrem mais bebês no Amapá</h2>
<div class="c2" style="margin-top:16px;gap:16px">{kpi('74,3 anos', 'expectativa de vida ao nascer em 2024; Brasil: 76,6 anos', RED)}{kpi('19,2‰', 'mortalidade infantil em 2024 por mil nascidos vivos, a 2ª maior do país', RED)}{kpi('≈ 1,5', 'médico por mil habitantes (CFM, 2024); Brasil: 2,98 em 2025', INK)}{kpi('R$ '+f(fun25['Saúde'][0]/POP26), 'gasto estadual em saúde por habitante em 2025', ACC)}</div></div>
<div><p class="k">Casos de malária por ano</p>{vbars([(str(a)[-2:], v, RED if a >= 2023 else (GREY if 2020 <= a <= 2022 else INK)) for a, v in mal], w=520, h=250, fmt=lambda v: f(v/1000,1)+' mil')}
<p class="src">Cinza: anos de pandemia, com possível subnotificação. Vermelho: casos dobraram em relação a 2022. Jan–abr/2025: 1.251 casos, contra 1.571 no mesmo período de 2024.</p></div></div>''', 'IBGE, Tábuas Completas de Mortalidade 2024; CFM, Demografia Médica; SIVEP-Malária via Oliveira et al. (2025); Governo do Amapá; Siconfi')

# 13 saneamento
pg('Saneamento', f'''<div style="display:grid;grid-template-columns:470px 1fr;gap:28px"><div><p class="k">Domicílios com esgoto precário · Censo 2022</p>
{mapa({k: m['precario'] for k, m in MUN.items()}, w=320, h=390, breaks=[50, 60, 75, 90], fmtv=lambda v: f(v) + '%', title='Fossa rudimentar, vala, rio ou sem banheiro')}</div>
<div><h2 style="font-size:32px">O pior esgoto do Brasil</h2>
<div class="c2" style="margin-top:14px;gap:16px">{kpi(f(AP['rede'],1)+'%', 'dos domicílios ligados à rede de esgoto: 27º de 27 estados', RED)}{kpi(f(AP['precario'])+'%', 'com fossa rudimentar, vala, rio ou sem banheiro', RED)}</div>
<p class="k" style="margin-top:16px">Rede de esgoto · estados com menor cobertura e Brasil</p>{hbars([(n, UF[n]['rede'], RED if n=='Amapá' else (GREY if n=='Brasil' else INK)) for n, _ in esg_rank[:5]] + [('Brasil', BR['rede'], GREY)], 100, '%', lw=120)}
<p class="src" style="margin-top:10px">Municípios com menos de 1% de domicílios na rede: {", ".join(m['nome'] for m in MUN.values() if m['rede'] < 1)}. O Marco do Saneamento (Lei 14.026/2020) exige 90% de coleta de esgoto até 2033.</p></div></div>''', 'IBGE, Censo 2022, tabela 6805 (domicílios por tipo de esgotamento sanitário); Lei 14.026/2020')

# 14 educação
alf = sorted(((m['nome'], m['alfab']) for m in MUN.values()), key=lambda t: t[1])
pg('Educação', f'''<div class="c2"><div><p class="k">Educação</p><h2 style="margin-top:6px;font-size:32px">Quase todos leem, mas aprendem pouco na escola</h2>
<div class="c3" style="margin-top:16px;gap:14px">{kpi('3,6', 'Ideb do ensino médio da rede estadual em 2023', RED, 36)}{kpi('4,1', 'Ideb dos anos finais do fundamental, rede estadual', RED, 36)}{kpi('4,8', 'Ideb dos anos iniciais, rede estadual', INK, 36)}</div>
<p class="g" style="font-size:11.5px;margin-top:10px">Imprensa e MEC apontam o Amapá com as menores notas do país no Ideb 2023. Valores da rede estadual a confirmar no painel do Inep antes de uso oficial.</p>
<div class="soft" style="margin-top:12px"><p>O Estado liquidou <b>{bi(fun25['Educação'][0],2)}</b> em educação em 2025, cerca de <b>R$ {f(fun25['Educação'][0]/POP26)}</b> por habitante.</p></div></div>
<div><p class="k">Alfabetização (15 anos ou mais) por município · 2022 · %</p>{hbars([(n, v, RED if v < 89 else INK) for n, v in alf[:8]] + [('Amapá', D['alfab']['Amapá'], ACC), ('Brasil', D['alfab']['Brasil'], GREY)], 100, '%', lw=170)}</div></div>''', 'Inep, Ideb 2023 (via MEC e imprensa); IBGE, Censo 2022 (tabela 9543); Siconfi')

# 15 segurança
pg('Segurança', f'''<div class="c2"><div><p class="k">Mortes violentas intencionais por 100 mil habitantes</p><h2 style="margin-top:6px;font-size:32px">A taxa caiu, mas continua a maior do país</h2>
<div style="margin-top:16px">{hbars([('Amapá · 2024', 45.1, RED), ('Bahia · 2024', 40.6, INK), ('Ceará · 2024', 37.5, INK), ('Brasil · 2024', 20.8, GREY)], 50, '', lw=150)}</div>
<div style="margin-top:12px">{hbars([('Amapá · 2025', 42.5, RED), ('Bahia · 2025', 36.8, INK), ('Ceará · 2025', 34.7, INK), ('Brasil · 2025', 19.1, GREY)], 50, '', lw=150)}</div></div>
<div><div class="c2" style="gap:16px">{kpi(bi(fun25['Segurança Pública'][0],2), 'liquidados em segurança pública em 2025', INK)}{kpi('R$ '+f(fun25['Segurança Pública'][0]/POP26), 'por habitante/ano', INK)}</div>
<div class="soft" style="margin-top:16px"><p><b>Ressalvas:</b> a Secretaria de Justiça e Segurança do Amapá contesta a metodologia do Anuário. Em 2024, o estado teve a maior queda de homicídios do país (−30,6% na taxa de homicídios, segundo levantamento divulgado pelo Portal Amazônia). Os números exigem a mesma base de comparação.</p></div>
<div class="dark" style="margin-top:12px"><p>Prioridade: feminicídios, facções e letalidade policial precisam de metas e dados públicos mensais.</p></div></div></div>''', 'Fórum Brasileiro de Segurança Pública, Anuário 2025 (dados de 2024) e 2026 (dados de 2025), via imprensa; Sejusp-AP; MJSP; Siconfi')

# 16 ambiente
pg('Ambiente', f'''<div class="c2"><div><p class="k">O estado mais preservado do Brasil</p><h2 style="margin-top:6px;font-size:32px">Floresta em pé é o maior patrimônio, e quase não recebe gasto estadual</h2>
<div class="c2" style="margin-top:16px;gap:16px">{kpi('≈ 70%', 'do território em áreas protegidas e terras indígenas', ACC)}{kpi('8 km²', 'desmatados de ago/2025 a jul/2026, queda de 52,9% (Prodes)', ACC)}{kpi('14 km²', 'estimativa Prodes 2025 (ago/2024–jul/2025)', INK)}{kpi(mi(fun25['Gestão Ambiental'][0]), 'liquidados em gestão ambiental pelo Estado em 2025', RED)}</div></div>
<div><div class="soft"><p><b>Oportunidades com dado:</b></p><ul class="b" style="margin-top:6px"><li>Pagamento por resultado (REDD+ jurisdicional) exige séries de desmatamento confiáveis, e o Amapá tem das menores taxas da Amazônia.</li><li>Bioeconomia: açaí, castanha, andiroba, copaíba e pesca.</li><li>Fiscalização preventiva perto da BR-156 e da nova fronteira do petróleo.</li><li>Áreas de ressaca de Macapá: risco de alagamento e falta de saneamento.</li></ul></div></div></div>''', 'INPE, Prodes 2025 (estimativa) e 2026; Atlas GovTech Amapá; Siconfi. Números do Prodes 2025 podem mudar na consolidação.')

# 17 petróleo e energia
pg('Petróleo e energia', f'''<div class="c2"><div><p class="k">Margem Equatorial · bloco FZA-M-59</p><h2 style="margin-top:6px;font-size:32px">O petróleo chegou à porta. A receita ainda não.</h2>
<table style="margin-top:14px"><tr><th style="width:26%">Data</th><th>Fato</th></tr>
<tr><td>out/2025</td><td>Ibama autoriza a Petrobras a perfurar na Foz do Amazonas</td></tr>
<tr><td>fev/2026</td><td>Vazamento de fluido de perfuração; multa do Ibama de R$ 2,5 mi</td></tr>
<tr><td>14/08/2026</td><td>1ª descoberta no poço Morpho, a 175 km da costa, 2.886 m de lâmina d’água</td></tr>
<tr><td>02/10/2026</td><td>2ª descoberta, em intervalo mais profundo</td></tr>
<tr><td>29/10/2026</td><td>3ª descoberta; Petrobras prevê 3 poços de avaliação a partir do 1º trimestre de 2027</td></tr></table></div>
<div><div class="dark"><p class="k">O que isso muda para o governo</p><ul class="b" style="margin-top:6px"><li>Ainda não há declaração de comercialidade: royalties só depois de anos de avaliação e desenvolvimento.</li><li>Antes do dinheiro vem a demanda: porto, aeroporto, mão de obra, fornecedores e plano de resposta a acidentes.</li><li>Decidir já as regras de uso de royalties futuros (fundo de longo prazo) evita a “maldição do petróleo”.</li></ul></div>
<div class="soft" style="margin-top:12px"><p><b>Energia:</b> o apagão de novembro de 2020 deixou o estado 22 dias com energia racionada. Hospitais, escolas e água ainda dependem de um sistema frágil.</p></div></div></div>''', 'Petrobras (comunicados de ago. e out. 2026, via World Oil, S&P Global, Agência Brasil); Ibama; Atlas GovTech Amapá')

# 18 infraestrutura e social
pg('Infraestrutura e social', f'''<div class="c2"><div><p class="k">BR-156: a obra federal mais antiga do Brasil, iniciada em 1932</p>
<table style="margin-top:10px"><tr><th>Trecho</th><th class="r">Extensão</th><th class="r">Investimento</th></tr>
<tr><td>Macapá–Laranjal do Jari e Calçoene–Oiapoque (Novo PAC, ordens de serviço de 2024)</td><td class="r">≈ 116 km</td><td class="r">R$ 550 mi</td></tr>
<tr><td>Tronco Sul, lote 4 (DNIT e Exército)</td><td class="r">61,1 km</td><td class="r">≈ R$ 158 mi</td></tr></table>
<p class="src">Valores federais anunciados. O Estado deve acompanhar prazos, licenças e as obras do entorno.</p>
<div class="soft" style="margin-top:14px"><p><b>Sem ligação por estrada com o resto do Brasil:</b> tudo chega por rio, mar ou avião. Logística cara pesa no preço de comida, remédio e obra.</p></div></div>
<div><p class="k">Proteção social</p><div class="c2" style="margin-top:6px;gap:16px">{kpi('115,4 mil', 'famílias no Bolsa Família em junho de 2026', INK)}{kpi('≈ 57%', 'proporção aproximada sobre os 201 mil domicílios do Censo 2022', RED)}</div>
<p class="g" style="font-size:11.5px;margin-top:10px">Família e domicílio não são a mesma coisa; a proporção serve só como ordem de grandeza.</p>
<div class="soft" style="margin-top:12px"><p>Com renda abaixo da média nacional e desemprego alto, a transferência federal sustenta parte grande do consumo. Programas estaduais devem somar, sem repetir, o que a União já paga.</p></div></div></div>''', 'DNIT; Ministério dos Transportes / Novo PAC; MDS (apresentação de junho de 2026); IBGE, Censo 2022')

# 19 cruzamentos
cz = [("Caixa × investimento", f"Caixa bruto de {bi(F26['rgf:Disponibilidade de Caixa Bruta'],1)} e dívida líquida negativa, mas só {f(inv['2025'][0]/inv['2025'][1]*100)}% do investimento autorizado executado em 2025.", "Falta capacidade de projeto e execução, não só dinheiro."),
      ("Esgoto × saúde infantil", f"{f(AP['precario'])}% dos domicílios com esgoto precário e mortalidade infantil de 19,2‰, a 2ª maior do país.", "Correlação conhecida na literatura; saneamento é política de saúde."),
      ("Economia × receita", f"Setor público = {f(va21['adm']/vat*100)}% da economia; FPE = {f(fpe_icms,1)}× o ICMS.", "Choques federais viram crise local; diversificar e ampliar arrecadação própria."),
      ("População × interior", f"{f(mac_sant)}% vivem em Macapá e Santana; no interior, a rede de esgoto é quase zero e a alfabetização mais baixa.", "Serviços móveis e regionais para o interior."),
      ("Segurança × gasto", f"{bi(fun25['Segurança Pública'][0],2)} em 2025 e ainda a maior taxa de mortes violentas.", "Gastar melhor: inteligência, metas por área e dados públicos."),
      ("Ambiente × orçamento", f"≈ 70% do território protegido e {mi(fun25['Gestão Ambiental'][0])} de gasto em gestão ambiental.", "Captar recursos por resultado (REDD+, Fundo Amazônia)."),
      ("Petróleo × preparo", "3 descobertas em 2026 e nenhuma regra estadual para royalties futuros.", "Criar fundo e plano de fornecedores locais antes do dinheiro.")]
pg('Cruzamento de dados', f'''<h2 style="font-size:32px">O que os dados mostram quando cruzados</h2>
<table style="margin-top:12px"><tr><th style="width:18%">Cruzamento</th><th>Evidência</th><th style="width:32%">Implicação</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in cz)}</table>''', 'Páginas anteriores deste documento')

# 20 herança
pg('O que o governo recebe', f'''<h2>Balanço da herança: o que ajuda e o que pesa</h2><div class="c2" style="margin-top:18px">
<div><p class="k">Ativos</p><ul class="b" style="margin-top:6px">{"".join(f"<li>{x}</li>" for x in [f"Contas dentro dos limites da LRF: pessoal em {f(F26['dtp'],1)}% da RCL", f"Caixa maior que a dívida (DCL de {f(F26['rgf:% da DCL sobre a RCL AJUSTADA (III/VI)'],1)}% da RCL)", f"Receita crescente: {bi(F25['rec:RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)'],1)} em 2025", "População jovem e alfabetização acima da média nacional", "Menor desmatamento da Amazônia e 70% do território protegido", "Descobertas de petróleo e obras federais na BR-156"])}</ul></div>
<div><p class="k" style="color:{RED}">Passivos</p><ul class="b" style="margin-top:6px">{"".join(f"<li>{x}</li>" for x in [f"Pior cobertura de esgoto do Brasil ({f(AP['rede'],1)}%)", "Maior taxa de mortes violentas do país", "Mortalidade infantil e expectativa de vida entre as piores", "Ideb entre os mais baixos do país", f"Investimento executado: só {f(inv['2025'][0]/inv['2025'][1]*100)}% do autorizado", f"Precatórios vencidos de {mi(F26['rgf:Precatórios Posteriores a 05/05/2000 (inclusive) Vencidos e Não Pagos'])}", f"Desemprego de {f(des['Amapá'][tri[-1]],1)}% e dependência de transferências"])}</ul></div></div>''')

# 21 método e limites
pg('Método', f'''<h2>Como esta pesquisa foi feita</h2><div class="c2" style="margin-top:16px"><div><ul class="b">
<li><b>IBGE (API SIDRA):</b> Censo 2022, estimativas de população, PIB dos municípios, PNAD Contínua, alfabetização e esgotamento sanitário. Coleta em 09/12/2026.</li>
<li><b>Tesouro Nacional (API Siconfi):</b> RREO de 2022 a 2026 (até o 5º bimestre) e RGF do Poder Executivo. Coleta em 09/12/2026.</li>
<li><b>Malha municipal:</b> IBGE, API de malhas.</li>
<li><b>Outros:</b> FBSP, IBGE Tábuas de Mortalidade, CFM, Inep, INPE, Petrobras, DNIT, MDS, SIVEP-Malária, reunidos por busca e conferidos em mais de uma fonte quando possível.</li></ul></div>
<div><div class="soft"><p><b>Limites:</b></p><ul class="b" style="margin-top:6px"><li>Valores em reais correntes, sem correção pela inflação.</li><li>2026 é parcial (até outubro nas receitas e despesas; até agosto no RGF).</li><li>Segurança, Ideb, médicos e Bolsa Família vêm de reportagens sobre as publicações oficiais; confira nas fontes primárias antes de uso formal.</li><li>O portal de compras públicas (PNCP) não respondeu na data da coleta; as compras do Estado ficam para a próxima versão.</li></ul></div></div></div>''')

# 22 fontes
pg('Fontes', f'''<h2>Fontes</h2><ul class="b" style="margin-top:12px;columns:2;column-gap:30px">
<li>IBGE. Censo Demográfico 2022: tabelas 4709, 6805, 9543.</li><li>IBGE. Estimativas de População: tabela 6579.</li><li>IBGE. PIB dos Municípios: tabela 5938.</li><li>IBGE. PNAD Contínua: tabelas 4099 e 5436.</li><li>IBGE. Tábuas Completas de Mortalidade 2024.</li><li>IBGE. API de malhas territoriais.</li>
<li>Tesouro Nacional. Siconfi: RREO (Anexos 1, 2 e 3) e RGF (Anexos 1 e 2), Estado do Amapá, 2022–2026.</li><li>Fórum Brasileiro de Segurança Pública. Anuário 2025 e 2026.</li><li>Inep. Ideb 2023.</li><li>CFM. Demografia Médica 2024 e 2025.</li>
<li>INPE. Prodes 2025 (estimativa) e 2026.</li><li>Petrobras. Comunicados sobre o poço Morpho, ago. e out. 2026.</li><li>DNIT e Ministério dos Transportes. BR-156 / Novo PAC.</li><li>MDS. Bolsa Família, jun. 2026.</li><li>Oliveira et al. (2025). Malária no Amapá 2014–2024 (SIVEP-Malária).</li><li>Lei 14.026/2020 (Marco do Saneamento); LC 101/2000 (LRF).</li></ul>''')

doc.save('ap1.html', 'Amapá em Dados 2027')
print(doc.N)
