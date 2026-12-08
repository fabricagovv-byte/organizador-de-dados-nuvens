# Pesquisa separada: os dados que sustentam o plano do Organizador de Dados.
import os, csv, collections as C
os.chdir(os.path.dirname(os.path.abspath(__file__)))
_s = open('org2.py').read()
exec(_s[:_s.index('# capa nova')])
R = '/home/user/organizador-de-dados-nuvens/pesquisa/'
S = []; N = [0]
def pg(sec, inner, src=''):
    N[0] += 1
    S.append(f'<section class="s"><div class="side">{logo(34)}<div><span class="num">{N[0]:02d}</span><span class="sec">{sec}</span></div></div><div class="hd"><span>Pesquisa · dados que sustentam o plano</span><span>Dezembro 2026</span></div>{inner}<div class="ft"><span>{src or "Organizador de Dados · Pesquisa"}</span><span>{N[0]:02d} / §TOT§</span></div></section>')

def rd(p): return list(csv.DictReader(open(R + p, encoding='utf-8-sig'), delimiter=';'))
num = lambda s: float(s.replace(',', '.'))
EST = rd('licitacoes-pesquisa-estudos/Licitacoes-Pesquisa-Estudos.csv'); SRV = rd('licitacoes-servicos-metrica/Licitacoes-Servicos-por-Metrica.csv')
PCA = rd('digitalgov/planos-2027/Planos-2027-digitalizacao.csv')
ve = lambda r: num(r['valor_estimado'])
def agg(rows, k, vf):
    d = C.defaultdict(lambda: [0, 0.0])
    for r in rows: d[r[k]][0] += 1; d[r[k]][1] += vf(r)
    return sorted(d.items(), key=lambda t: -t[1][1])
def cap(s): return s.title().replace(' Da ', ' da ').replace(' De ', ' de ').replace(' Do ', ' do ').replace(' Dos ', ' dos ').replace(' Das ', ' das ').replace(' E ', ' e ')

# 1 capa
N[0] += 1
S.append(f'''<section class="s" style="padding:0">
<div style="position:absolute;left:60px;top:40px;right:60px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {INK};padding-bottom:16px">{logo(40)}<span class="k" style="color:{GREY}">Pesquisa · anexo do plano de negócios · Dezembro 2026</span></div>
<div style="position:absolute;left:60px;top:150px;width:700px"><p class="k">Pesquisa</p>
<h1 style="font-size:84px;line-height:.95;font-weight:300;margin-top:14px">Os dados<br>por trás<br><i style="color:{ACC}">do plano.</i></h1>
<p style="font-size:17px;line-height:1.55;margin-top:28px;max-width:560px">Compras públicas, planos de 2027, cruzamentos regionais e o impacto real da inteligência artificial no tempo, na segurança e na LGPD. Cada número com fonte.</p></div>
<div style="position:absolute;left:820px;right:60px;top:150px">{"".join(f'<div style="border-top:1px solid {INK};padding:12px 0 16px"><p style="font-family:Fraunces;font-weight:300;font-size:44px;line-height:1;color:{c}">{a}</p><p class="k" style="color:{GREY};margin-top:6px">{b}</p></div>' for a, b, c in [("950", "editais lidos no PNCP", INK), ("360", "licitações organizadas", ACC), ("R$ 533 mi", "em valor estimado", INK), ("4", "estudos sobre IA e 2 relatórios IBM", TEAL)])}</div>
<div style="position:absolute;left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-family:IBM Plex Mono;font-size:10px;color:{GREY};border-top:1px solid {RULE};padding-top:8px"><span>PNCP · IBGE · INPE · NASA FIRMS · Sespa · IBM · ANPD</span><span>01 / §TOT§</span></div></section>''')

# 2 método
pg('Método', f'''<h2>Como a pesquisa foi feita</h2>
<table style="margin-top:18px"><tr><th style="width:26%">Base</th><th style="width:14%" class="r">Registros</th><th>Como coletamos</th><th style="width:16%">Data</th></tr>
<tr><td><b>Editais de digitalização</b></td><td class="r">950 → 221</td><td>Busca no PNCP por palavras-chave; leitura do objeto; remoção de ruído</td><td>set.–nov. 2026</td></tr>
<tr><td><b>Serviços de software e digitalização</b></td><td class="r">{len(SRV)}</td><td>Editais abertos; itens lidos para achar a unidade de medida (mês, hora, UST, página)</td><td>07/12/2026</td></tr>
<tr><td><b>Pesquisa e estudos</b></td><td class="r">{len(EST)}</td><td>Editais abertos de estudos, censos, planos e levantamentos</td><td>dez. 2026</td></tr>
<tr><td><b>Planos de compra 2027 (PCA)</b></td><td class="r">61 órgãos</td><td>Planos anuais dos órgãos que já compraram digitalização</td><td>27/11/2026</td></tr>
<tr><td><b>Saúde e ambiente</b></td><td class="r">—</td><td>Boletim de malária da Sespa × focos de calor NASA FIRMS (Pará); IBGE; INPE</td><td>nov. 2026</td></tr>
<tr><td><b>IA, segurança e LGPD</b></td><td class="r">6 fontes</td><td>Estudos científicos publicados, relatórios IBM/Ponemon, leis e resoluções</td><td>2023–2026</td></tr></table>
<div class="soft" style="margin-top:16px"><p><b>Limites:</b> valores são estimativas dos órgãos, não preços pagos. O PNCP falhou em 51 páginas de busca; as amostras podem estar subestimadas. Fotos de um dia não são média anual.</p></div>''')

# 3 digitalização
pg('Digitalização', f'''<div class="c2"><div><p class="k">221 editais · set. a nov. de 2026</p><h2 style="margin-top:6px;font-size:34px">Demanda por digitalização todo mês</h2>
<div style="margin-top:16px">{hbars([("Setembro", 35, GREY), ("Outubro", 90, INK), ("Novembro (até 26)", 96, ACC)], 96)}</div>
<p class="k" style="margin-top:22px">Forma de compra</p>{hbars([("Dispensa", 116, ACC), ("Pregão eletrônico", 96, INK), ("Inexigibilidade", 7, GREY)], 116)}
<p class="g" style="font-size:12px;margin-top:10px">Valor mediano: R$ 63.500, logo abaixo do teto da dispensa (R$ 65.492,11). 55% dos editais ficam abaixo do teto.</p></div>
<div><p class="k">Quem compra</p>{hbars([("Prefeituras", 80, INK), ("Câmaras municipais", 49, ACC), ("Outros órgãos", 35, GREY), ("Governos estaduais", 14, TEAL), ("Educação", 10, TEAL), ("Saúde", 9, TEAL), ("Saneamento", 8, OCHRE), ("Previdência", 7, OCHRE)], 80)}
<p class="k" style="margin-top:20px">O que pedem</p>{hbars([("Software de gestão (GED)", 40, ACC), ("Organizar arquivo físico", 33, INK), ("Indexação e OCR", 29, INK), ("Guarda de documentos", 19, GREY), ("Validade legal", 6, GREY), ("LGPD", 0.5, OCHRE)], 40, "%")}</div></div>''', 'PNCP, 221 editais. Um edital pode pedir mais de um item. LGPD: 1 edital em 221.')

# 4 serviços por métrica
mt = agg(SRV, 'metrica_principal', ve); sv = agg(SRV, 'servico', ve)
pg('Serviços', f'''<p class="k">{len(SRV)} licitações abertas · R$ {f(sum(map(ve, SRV))/1e6, 1)} mi</p><h2 style="margin-top:6px;font-size:34px">Como o governo paga por serviço de software</h2>
<div class="c2" style="margin-top:16px"><table><tr><th>Forma de pagamento</th><th class="r">Editais</th><th class="r">R$ mi</th></tr>{"".join(f"<tr><td>{k}</td><td class='r'>{a}</td><td class='r'>{f(b/1e6, 1)}</td></tr>" for k, (a, b) in mt)}</table>
<table><tr><th>Tipo de serviço</th><th class="r">Editais</th><th class="r">R$ mi</th></tr>{"".join(f"<tr><td>{k}</td><td class='r'>{a}</td><td class='r'>{f(b/1e6, 1)}</td></tr>" for k, (a, b) in sv)}</table></div>
<div class="dark" style="margin-top:16px"><p><b>Leitura:</b> mais da metade paga um valor fixo por mês. Para quem vende, isso é receita recorrente: o mesmo modelo de assinatura que o Organizador de Dados propõe.</p></div>''', 'PNCP, editais abertos em 07/12/2026; métrica principal = item de maior valor')

# 5 serviços: maiores e estados
top = sorted(SRV, key=ve, reverse=True)[:8]; uf = agg(SRV, 'uf', ve)[:10]
pg('Serviços', f'''<div class="c2" style="grid-template-columns:1.35fr 1fr"><div><p class="k">Maiores editais abertos</p>
<table style="margin-top:8px"><tr><th>Órgão</th><th>UF</th><th>Pagamento</th><th class="r">R$ mi</th></tr>{"".join(f"<tr><td>{cap(r['orgao'])[:44]}</td><td>{r['uf']}</td><td>{r['metrica_principal'].split(' /')[0]}</td><td class='r'>{f(ve(r)/1e6, 1)}</td></tr>" for r in top)}</table></div>
<div><p class="k">Valor por estado · R$ mi</p>{hbars([(k, b/1e6, ACC if i < 3 else INK) for i, (k, (a, b)) in enumerate(uf)], uf[0][1][1]/1e6)}</div></div>''', 'PNCP, editais abertos em 07/12/2026')

# 6 pesquisa e estudos
tp = agg(EST, 'tipo', ve); md = agg(EST, 'modalidade', ve)
pg('Pesquisa e estudos', f'''<p class="k">{len(EST)} licitações abertas · R$ {f(sum(map(ve, EST))/1e6, 1)} mi</p><h2 style="margin-top:6px;font-size:34px">O governo compra pesquisa: o mercado do que fazemos</h2>
<div class="c2" style="margin-top:16px"><div><p class="k">Por tipo · R$ mi</p>{hbars([(k, b/1e6, ACC if i == 0 else INK) for i, (k, (a, b)) in enumerate(tp)], tp[0][1][1]/1e6)}
<table style="margin-top:14px"><tr><th>Tipo</th><th class="r">Editais</th></tr>{"".join(f"<tr><td>{k}</td><td class='r'>{a}</td></tr>" for k, (a, b) in tp)}</table></div>
<div><p class="k">Por modalidade</p><table style="margin-top:8px"><tr><th>Modalidade</th><th class="r">Editais</th><th class="r">R$ mi</th></tr>{"".join(f"<tr><td>{k}</td><td class='r'>{a}</td><td class='r'>{f(b/1e6, 2)}</td></tr>" for k, (a, b) in md)}</table>
<div class="soft" style="margin-top:14px"><p><b>Leitura:</b> há dois mercados. Estudos grandes por concorrência (viabilidade, ambiental, censo) e planos municipais menores, onde uma startup entra primeiro.</p></div></div></div>''', 'PNCP, editais abertos em dez. 2026')

# 7 maiores estudos
pg('Pesquisa e estudos', f'''<p class="k">Maiores editais abertos de pesquisa e estudos</p>
<table style="margin-top:10px"><tr><th>Órgão</th><th>UF</th><th>Tipo</th><th>Propostas até</th><th class="r">Valor estimado</th></tr>{"".join(f"<tr><td>{cap(r['orgao'])[:52]}</td><td>{r['uf']}</td><td>{r['tipo']}</td><td>{r['propostas_ate'][:10]}</td><td class='r'>R$ {f(ve(r))}</td></tr>" for r in sorted(EST, key=ve, reverse=True)[:10])}</table>''', 'PNCP; links de cada edital na planilha Licitacoes-Pesquisa-Estudos.csv')

# 8 PCA 2027
vp = lambda r: num(r['Valor previsto (R$)'].replace('.', '')) if r['Valor previsto (R$)'] else 0
ct = agg(PCA, 'Categoria', vp)
pg('Planos 2027', f'''<div class="c2"><div><p class="k">Planos de Contratações Anuais 2027</p><h2 style="margin-top:6px;font-size:34px">Dá para saber hoje o que será comprado em 2027</h2>
<div class="c2" style="margin-top:18px;gap:16px">{kpi("61", "órgãos que já compraram digitalização foram checados", INK)}{kpi("45", "ainda não publicaram o plano de 2027", ACC)}{kpi("16", "publicaram; 4 preveem digitalização", INK)}{kpi("R$ 6,57 mi", "previstos em digitalização, acervo e guarda", TEAL)}</div></div>
<div><p class="k">Itens previstos por categoria · R$ mil</p>{hbars([(k, b/1e3, ACC if i == 0 else INK) for i, (k, (a, b)) in enumerate(ct)], ct[0][1][1]/1e3)}
<div class="soft" style="margin-top:16px"><p><b>Por que importa:</b> o plano anual avisa a compra com meses de antecedência. Ler esses planos é um dos produtos do Radar.</p></div></div></div>''', 'PNCP, PCA 2027, consulta de 27/11/2026')

# 9 cruzamentos
pg('Cruzamentos', f'''<h2 style="font-size:34px">Cruzamentos feitos e o que mostraram</h2>
<table style="margin-top:14px"><tr><th style="width:22%">Cruzamento</th><th>O que mostrou</th><th style="width:19%">Fonte</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td class='g'>{c}</td></tr>" for a, b, c in cz)}</table>''')

# 10-13 IA
exec(open('ia.py').read())

# 14 conclusões
pg('Conclusões', f'''<h2>O que os dados autorizam dizer</h2><div class="c2" style="margin-top:20px">
<div><p class="k">Podemos afirmar</p><ul class="b" style="margin-top:6px"><li>Há demanda pública constante por digitalização, software e pesquisa.</li><li>Mais da metade dos serviços de software é paga por mês: modelo recorrente.</li><li>Quase ninguém pede LGPD nos editais: é uma lacuna.</li><li>IA bem usada reduz tempo de trabalho e custo de vazamento, segundo estudos publicados.</li><li>O plano anual (PCA) antecipa compras e quase 3 em 4 órgãos ainda não publicaram.</li></ul></div>
<div><p class="k">Não podemos afirmar</p><ul class="b" style="margin-top:6px"><li>Que os valores estimados serão pagos: são tetos dos órgãos.</li><li>Que a média de 3 meses vale para o ano todo.</li><li>Que os ganhos de tempo dos estudos se repetem igual em qualquer tarefa.</li><li>Que o PL 2338/2023 será aprovado com o texto atual.</li></ul></div></div>''')

# 15 fontes
pg('Fontes', f'''<h2>Fontes</h2><ul class="b" style="margin-top:14px">
<li>PNCP · Portal Nacional de Contratações Públicas: pncp.gov.br (buscas, editais, itens e PCA 2027).</li>
<li>Peng, S. et al. (2023). The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. arXiv 2302.06590.</li>
<li>Noy, S.; Zhang, W. (2023). Experimental evidence on the productivity effects of generative AI. Science 381(6654).</li>
<li>Dell’Acqua, F. et al. (2023). Navigating the Jagged Technological Frontier. Harvard Business School, Working Paper 24-013.</li>
<li>Brynjolfsson, E.; Li, D.; Raymond, L. (2023). Generative AI at Work. NBER Working Paper 31161.</li>
<li>IBM e Ponemon Institute. Cost of a Data Breach Report 2025 (dados do Brasil) e 2026.</li>
<li>Lei 13.709/2018 (LGPD); Lei 12.527/2011 (LAI); Lei 14.133/2021; Resolução CD/ANPD nº 15/2024.</li>
<li>Senado Federal. PL 2338/2023 (regulação da IA), tramitação.</li>
<li>Sespa, boletim de malária 12/2025; NASA FIRMS; INPE; IBGE.</li></ul>''')

open('pesq.html', 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Organizador de Dados · Pesquisa</title>' + CSS + '</head><body>' + ''.join(S).replace('§TOT§', str(len(S))) + '</body></html>')
print(len(S))
