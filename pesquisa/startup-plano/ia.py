# Páginas sobre IA: tempo, segurança e LGPD. Executado dentro de org2.py e pesq.py (usa pg, kpi, hbars, f e as cores).

# IA 1 — onde entra
_ia = [("Coleta", "Robô lê o PNCP e outros portais, repete quando o sistema cai", "Sem IA: regra fixa e registro de cada consulta"),
       ("Filtro e classificação", "IA lê o objeto do edital e diz o tema e a forma de pagamento", "Regras de exclusão de ruído e amostra conferida por pessoa"),
       ("Extração", "Tira valor, prazo, unidade de medida e órgão do texto", "Comparação com os campos oficiais do PNCP"),
       ("Relatório", "Escreve o primeiro rascunho em linguagem simples", "Pesquisador revisa; todo número tem fonte e data"),
       ("Perguntas", "Assistente responde citando o documento de origem", "Sem fonte, não responde: evita resposta inventada"),
       ("Proteção de dados", "Acha CPF, nomes e dados sensíveis e tarja antes de publicar", "Registro de quem acessou o quê e quando")]
pg('Inteligência artificial', f'''<p class="k">Algo real, não promessa</p><h2 style="margin-top:6px">Onde a IA entra no trabalho e onde a pessoa decide</h2>
<table style="margin-top:16px"><tr><th style="width:20%">Etapa</th><th>O que a IA faz</th><th style="width:38%">Controle humano</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td class='g'>{c}</td></tr>" for a, b, c in _ia)}</table>
<div class="dark" style="margin-top:12px;padding:13px 20px"><p><b>Regra da casa:</b> a IA faz o trabalho pesado e repetitivo; a decisão, a conferência e a assinatura do relatório são sempre de uma pessoa. Isso atende ao artigo 20 da LGPD e ao texto do PL 2338/2023.</p></div>''')

# IA 2 — tempo
pg('IA · tempo', f'''<div class="c2" style="grid-template-columns:1.05fr 1fr"><div><p class="k">Impacto no tempo · estudos publicados</p><h2 style="margin-top:6px;font-size:34px">Quanto a IA reduz de tempo em trabalho de escritório</h2>
<div style="margin-top:18px">{hbars([("Programação (GitHub Copilot)", 55.8, ACC), ("Textos profissionais", 40, INK), ("Consultoria (BCG)", 25.1, TEAL), ("Atendimento: iniciantes", 34, OCHRE), ("Atendimento: média", 14, GREY)], 55.8, "%")}</div>
<ul class="b" style="margin-top:12px;font-size:12px">
<li style="font-size:12px">Programação: tarefa feita 55,8% mais rápido. Peng et al., 2023 (GitHub, MIT, Microsoft).</li>
<li style="font-size:12px">Textos: 40% menos tempo e 18% mais qualidade. Noy e Zhang, revista <i>Science</i>, 2023.</li>
<li style="font-size:12px">Consultores: 25,1% mais rápidos e 12,2% mais tarefas. Dell’Acqua et al., Harvard e BCG, 2023.</li>
<li style="font-size:12px">Atendimento: +14% de casos resolvidos por hora; +34% para iniciantes. Brynjolfsson, Li e Raymond, NBER, 2023.</li></ul></div>
<div><p class="k">No nosso trabalho · medido</p>
<table style="margin-top:10px"><tr><th>Etapa</th><th class="r">Antes</th><th class="r">Agora</th></tr>
<tr><td>Ler detalhes de 108 editais no PNCP</td><td class="r">≈ 36 min<br><span class="g">1 por vez, ≈ 20 s cada</span></td><td class="r">≈ 6 min<br><span class="g">6 em paralelo</span></td></tr>
<tr><td>Separar editais úteis</td><td class="r">950 lidos à mão</td><td class="r">221 separados por regra</td></tr>
<tr><td>Classificar forma de pagamento</td><td class="r">abrir item por item</td><td class="r">automático, pela unidade de medida</td></tr></table>
<div class="soft" style="margin-top:14px"><p><b>Cuidado que levamos a sério:</b> no mesmo estudo de Harvard e BCG, em tarefas fora do que a IA faz bem, quem usou IA acertou 19 pontos percentuais menos. Por isso toda saída passa por conferência humana.</p></div></div></div>''',
   'Peng et al. 2023 (arXiv 2302.06590); Noy & Zhang, Science 381, 2023; Dell’Acqua et al., HBS WP 24-013, 2023; Brynjolfsson et al., NBER w31161, 2023')

# IA 3 — segurança
pg('IA · segurança', f'''<div class="c2"><div><p class="k">Impacto na segurança · Brasil</p><h2 style="margin-top:6px;font-size:34px">Vazamento de dados custa caro. IA bem usada reduz o prejuízo.</h2>
<p class="k" style="margin-top:22px">Custo médio de uma violação de dados no Brasil · R$ milhões</p>
<div style="margin-top:6px">{hbars([("Sem uso de IA na defesa", 8.78, ACC), ("Média do Brasil (2025)", 7.19, INK), ("Com IA e automação amplas", 6.48, TEAL)], 8.78, "")}</div>
<p class="g" style="font-size:12px;margin-top:10px">Diferença: R$ 2,3 milhões a menos por incidente, cerca de 26%. No relatório de 2026 a média brasileira subiu para R$ 7,44 milhões.</p></div>
<div><div class="c2" style="gap:16px">{kpi("R$ 591 mil", "a mais no custo quando funcionários usam IA sem autorização (“IA na sombra”)", ACC)}{kpi("18%", "das violações no Brasil começaram por phishing, o principal caminho", INK)}</div>
<p class="k" style="margin-top:20px">O que fazemos</p><ul class="b" style="margin-top:4px">
<li>Só ferramentas de IA aprovadas, com contrato que proíbe treinar com dados do cliente.</li>
<li>Servidores no Brasil, dados criptografados e senha com segundo fator.</li>
<li>IA vigia acessos fora do padrão e avisa a equipe.</li>
<li>Registro de cada acesso, guardado por 5 anos.</li></ul></div></div>''',
   'IBM e Ponemon Institute, Cost of a Data Breach 2025 (Brasil, mar./2024–fev./2025) e 2026')

# IA 4 — LGPD
_lg = [("Art. 6º", "Usar só o dado necessário para a finalidade", "Trabalhamos com dados públicos e agregados; nada de dado sensível sem necessidade"),
       ("Art. 20", "Direito de revisão de decisão tomada só por máquina", "A IA sugere; quem decide é uma pessoa identificada"),
       ("Arts. 37 e 38", "Registrar o tratamento e fazer relatório de impacto (RIPD)", "Registro por projeto e RIPD entregue a cada órgão cliente"),
       ("Art. 46", "Medidas de segurança técnicas e administrativas", "Criptografia, controle de acesso, registro de acessos"),
       ("Art. 48 + Res. ANPD 15/2024", "Comunicar incidente à ANPD e aos titulares em 3 dias úteis", "Plano de resposta pronto e modelo de comunicação"),
       ("Art. 52", "Multa de até 2% do faturamento, limitada a R$ 50 mi por infração", "Conformidade é parte do produto, não custo extra"),
       ("LAI, art. 31", "Informação pessoal em dado público tem acesso restrito", "Tarja automática de CPF e nomes antes de publicar")]
pg('IA · LGPD', f'''<p class="k">Impacto na LGPD</p><h2 style="margin-top:6px;font-size:34px">A lei que já vale, e como cumprimos</h2>
<table style="margin-top:14px"><tr><th style="width:17%">Regra</th><th style="width:36%">O que exige</th><th>Como o Organizador de Dados atende</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in _lg)}</table>
<div class="soft" style="margin-top:12px"><p><b>Lei da IA (PL 2338/2023):</b> aprovado pelo Senado em dezembro de 2024 e em análise na Câmara, sem data de votação até agosto de 2026. Já adotamos o que o texto pede: avaliação de risco, transparência sobre o uso de IA e supervisão humana.</p></div>''',
   'Lei 13.709/2018 (LGPD); Lei 12.527/2011 (LAI); Resolução CD/ANPD nº 15/2024; Senado Federal, PL 2338/2023 — conferir tramitação atual')
