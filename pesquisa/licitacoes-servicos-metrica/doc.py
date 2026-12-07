import json, html as H, csv, os, sys
from collections import Counter, defaultdict
BASE = os.path.dirname(os.path.abspath(__file__))
AM2 = os.path.join(BASE, '..', 'am2')
os.chdir(AM2)
src = open('pb_pe.py').read()
src = src.replace('Estudo Amazonas 2026 · Documento de trabalho', 'Licitações de serviços · DigitalGov')
exec(src[:src.index('# ---------- CAPA')])
os.chdir(BASE)
k = json.load(open('final.json'))
k.sort(key=lambda x: -(x['valor'] or 0))
CATN = {'dig': 'Digitalização e indexação', 'loc': 'Locação / licença de sistema', 'hora': 'Hora técnica', 'ust': 'UST', 'pf': 'Ponto de função',
        'sprint': 'Desenvolvimento de software', 'sust': 'Manutenção e sustentação'}
ORD = ['Fixo mensal', 'UST', 'Ponto de função', 'Sprint', 'Hora técnica', 'Por página / imagem', 'Valor global / por serviço']
EXPL = {
    'Fixo mensal': 'Paga-se um valor fixo por mês, normalmente por 12 meses: locação de sistema, suporte e sustentação contínua.',
    'UST': 'Unidade de Serviço Técnico. Cada tarefa vale um número de USTs definido num catálogo; o órgão paga pelas USTs consumidas.',
    'Ponto de função': 'Mede o tamanho funcional do software entregue. Paga-se por ponto de função desenvolvido ou mantido.',
    'Sprint': 'Paga-se por ciclo de desenvolvimento (sprint), com entregas a cada 2 a 4 semanas.',
    'Hora técnica': 'Paga-se pelas horas de profissional efetivamente trabalhadas, dentro de um banco de horas contratado.',
    'Por página / imagem': 'Digitalização paga por página, imagem, documento, caixa ou metro linear de arquivo tratado.',
    'Valor global / por serviço': 'Preço fechado pelo serviço inteiro ou por unidade de serviço, sem métrica de consumo explícita no PNCP.'}


def V(v):
    if not v: return 'Sigiloso / n.i.'
    return 'R$ ' + f(round(v / 1e6, 2)) + ' mi' if v >= 1e6 else 'R$ ' + f(round(v))


def dt(s):
    return f'{s[8:10]}/{s[5:7]}' if s else '-'


def un(o):
    out = []
    for i in o.get('itens', [])[:2]:
        if i.get('un'):
            q = i.get('qtd')
            qs = f(q) if isinstance(q, (int, float)) else ''
            vu = i.get('vu')
            out.append(f"{qs} {i['un']}" + (f" × {V(vu)}" if vu else ''))
    return '<br>'.join(H.escape(x) for x in out)


tot = sum(o['valor'] or 0 for o in k)
bym = defaultdict(list)
for o in k: bym[o['met']].append(o)
byc = defaultdict(list)
for o in k: byc[o['cat']].append(o)
ufs = Counter(o['uf'] for o in k)

N[0] += 1
P.append(f'''<section class="s" style="padding:0"><div style="position:absolute;left:52px;top:48px"><img src="{LOGO}" style="height:52px"></div>
<div style="position:absolute;left:52px;right:52px;top:280px;border-top:2px solid #111;padding-top:24px"><p class="k">Licitações abertas · PNCP · consulta de 07/12/2026</p>
<h1 style="font-size:50px;line-height:1.05;margin-top:14px">Serviços de digitalização e software, por métrica de contratação</h1>
<p style="font-family:'Source Serif 4';font-size:20px;line-height:1.4;margin-top:14px;color:#333">Digitalização, indexação, desenvolvimento, manutenção e sustentação de software: fixo mensal, UST, ponto de função, sprint, hora técnica e por página</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:40px">{kpi(str(len(k)), "licitações abertas")}{kpi("R$ " + f(round(tot / 1e6, 1)) + " mi", "valor estimado somado")}{kpi(str(len(ufs)), "estados")}</div></div>
<div class="ft"><span>Elaborado por DigitalGov</span><span>01</span></div></section>''')

SEC[0] = 'Resumo'
rows = ''.join(f'<tr><td><b>{m}</b></td><td>{len(bym[m])}</td><td>{V(sum(o["valor"] or 0 for o in bym[m]))}</td></tr>' for m in ORD if bym[m])
rows2 = ''.join(f'<tr><td><b>{CATN[c]}</b></td><td>{len(v)}</td><td>{V(sum(o["valor"] or 0 for o in v))}</td></tr>' for c, v in sorted(byc.items(), key=lambda t: -len(t[1])))
pg(f'''<h2>Resumo</h2>
<p class="k" style="margin-top:22px">Por métrica de pagamento</p><table style="margin-top:6px"><tr><th>Métrica</th><th>Licitações</th><th>Valor somado</th></tr>{rows}</table>
<p class="k" style="margin-top:30px">Por tipo de serviço</p><table style="margin-top:6px"><tr><th>Serviço</th><th>Licitações</th><th>Valor somado</th></tr>{rows2}</table>
<p class="k" style="margin-top:30px">Estados com mais licitações</p><p style="margin-top:6px">{" · ".join(f"<b>{u}</b> {n}" for u, n in ufs.most_common(12))}</p>''', 'PNCP')
pg(f'''<h2>Como cada métrica funciona</h2><table style="margin-top:20px"><tr><th style="width:26%">Métrica</th><th>Como se paga</th></tr>{"".join(f"<tr><td><b>{m}</b></td><td>{EXPL[m]}</td></tr>" for m in ORD)}</table>
<div class="fill" style="margin-top:24px"><p>A métrica foi identificada pelos itens publicados no PNCP (unidade de medida e descrição). Quando o edital tem mais de uma métrica, ele aparece pela principal e as demais são indicadas na linha.</p></div>''')

PER = 5
for m in ORD:
    L = bym[m]
    if not L: continue
    SEC[0] = m
    for j in range(0, len(L), PER):
        r = ''.join(f'''<tr><td><b>{V(o["valor"])}</b><br><span class="g">{H.escape((o["modalidade"] or "").replace(" - ", " "))}</span></td>
<td><b>{H.escape(o["orgao"].title()[:62])}</b><br><span class="g">{H.escape(o["cidade"] or "")} / {o["uf"]} · {CATN[o["cat"]]}</span><br>{H.escape(o["objeto"][:150])}…
{"<br><span class='g'>Itens: " + un(o) + "</span>" if un(o) else ""}{"<br><span class='g'>Também: " + ", ".join(o["mets"][1:]) + "</span>" if len(o["mets"]) > 1 else ""}</td><td>{dt(o["fim"])}</td></tr>''' for o in L[j:j + PER])
        hd = f'<h2 style="font-size:30px">{m}</h2><p class="g" style="margin-top:4px">{EXPL[m]}</p>' if j == 0 else f'<h2 style="font-size:24px">{m} (continuação)</h2>'
        pg(f'''{hd}<table style="margin-top:14px"><tr><th style="width:20%">Valor</th><th>Órgão, objeto e itens</th><th style="width:11%">Até</th></tr>{r}</table>''', 'PNCP')
SEC[0] = 'Observações'
pg(f'''<h2>Observações</h2><ul class="b" style="margin-top:20px">
<li>Busca no PNCP em 07/12/2026, editais com propostas abertas, para 28 termos (digitalização, indexação, gestão documental, UST, ponto de função, sprint, fábrica de software, hora técnica, locação de software, sistemas de gestão, manutenção, sustentação e desenvolvimento).</li>
<li>Foram lidos 1.611 editais. Ficaram só serviços: compra de equipamentos, licenças de fabricantes (Microsoft, Oracle etc.), impressão e telefonia foram retirados.</li>
<li>Algumas páginas da busca falharam no PNCP por instabilidade; pode haver editais que não apareceram.</li>
<li>Valor “Sigiloso / n.i.” significa orçamento sigiloso ou não informado no PNCP.</li>
<li>Prazos podem ser alterados. Confira sempre o edital no link da planilha antes de participar.</li></ul>''')
open('servicos.html', 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Serviços por métrica</title>' + CSS + '</head><body>' + ''.join(P) + '<script>document.querySelectorAll(".s").forEach(s=>{[...s.children].forEach(e=>{const g=e.style.gridTemplateColumns;if(!g)return;if(/repeat\\(4/.test(g))e.style.gridTemplateColumns="repeat(2,1fr)";else if(!/repeat\\(5|repeat\\(3|1fr 1fr/.test(g))e.style.gridTemplateColumns="1fr"})});</script></body></html>')
w = csv.writer(open('Licitacoes-Servicos-por-Metrica.csv', 'w', newline='', encoding='utf-8-sig'), delimiter=';')
w.writerow(['metrica_principal', 'outras_metricas', 'servico', 'valor_estimado', 'orgao', 'municipio', 'uf', 'modalidade', 'propostas_ate', 'objeto', 'itens', 'link_pncp', 'sistema_disputa'])
for m in ORD:
    for o in bym[m]:
        w.writerow([m, ', '.join(o['mets'][1:]), CATN[o['cat']], f"{(o['valor'] or 0):.2f}".replace('.', ','), o['orgao'], o['cidade'], o['uf'], o['modalidade'], o['fim'].replace('T', ' '), o['objeto'],
                    ' | '.join(f"{i.get('qtd')} {i.get('un')} - {i.get('desc')}" for i in o.get('itens', [])), o['link'], o.get('sistema', '')])
print(len(P))
