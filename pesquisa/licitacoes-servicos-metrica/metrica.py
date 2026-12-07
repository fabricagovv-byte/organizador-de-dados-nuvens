import json, re, unicodedata, sys
D = sys.argv[1]
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
ops = json.load(open(f'{D}/cand.json'))
det = json.load(open(f'{D}/detalhes.json'))
MET = [
    ('UST', r'\bust\b|\busts\b|unidades? de servicos? tecnicos?'),
    ('Ponto de função', r'pontos? de funcao|\bpf\b|function point'),
    ('Sprint', r'\bsprints?\b'),
    ('Hora técnica', r'\bhoras?\b|\bhst\b|\bh/h\b|homem.hora'),
    ('Fixo mensal', r'\bmes(es)?\b|mensa(l|is|lidade)|\bmeses\b'),
    ('Por página / imagem', r'pagina|imagem|imagens|folhas?\b|\bfls\b|lauda|metro linear|\bml\b|caixa|milheiro'),
]
EXC = r'estacionamento|relogios? (de ponto|eletronico)|controle eletronico de frequencia|pragas|consignado|sonorizacao|claviculario|telecardiologia|seguranca eletronica|wi-fi|waas|engenharia,? para a execucao|jira|licencas oficiais|infraestrutura de tic|estudante'
seen = set()
out = []
for o in ops:
    d = det.get(o['link']) or {}
    dd = d.get('det') or {}
    its = d.get('itens') or []
    if dd:
        o['valor'] = dd.get('valorTotalEstimado') or o['valor'] or 0
        o['objeto'] = dd.get('objetoCompra') or o['objeto']
        o['fim'] = (dd.get('dataEncerramentoProposta') or o['fim'] or '')[:16]
        o['sistema'] = dd.get('linkSistemaOrigem') or ''
        o['srp'] = dd.get('srp')
    if o['fim'] and o['fim'][:10] < '2026-12-07':
        continue
    if re.search(EXC, norm(o['objeto'])) or 0 < (o['valor'] or 0) < 100: continue
    key = (o['cnpj'], norm(o['objeto'])[:60], round(o['valor'] or 0))
    if key in seen: continue
    seen.add(key)
    # métrica pelo que está nos itens (unidade + descrição); depois pelo objeto
    units = ' | '.join(norm((i.get('un') or '') + ' ' + (i.get('desc') or '')[:200]) for i in its)
    obj = norm(o['objeto'])
    mets = []
    for nome, rx in MET:
        if re.search(rx, units) or (nome in ('UST', 'Ponto de função', 'Sprint') and re.search(rx, obj)):
            mets.append(nome)
    def imet(i):
        t = norm(i.get('un') or ''); d = norm((i.get('desc') or '')[:200])
        for nome, rx in MET:
            if re.search(rx, t): return nome
        for nome, rx in MET[:4]:
            if re.search(rx, d): return nome
        return None
    agg = {}
    for i in its:
        m_ = imet(i)
        if m_: agg[m_] = agg.get(m_, 0) + (i.get('vt') or 0) + 1e-6
    if agg:
        top = max(agg, key=agg.get)
        mets = [top] + [m_ for m_ in mets if m_ != top]
    if not mets and re.search(r'mensal|mensais|por mes|12 \(doze\) meses|doze meses', obj):
        mets.append('Fixo mensal')
    if not mets:
        mets.append('Valor global / por serviço')
    # só serviço: descarta quando todos os itens são material
    if its and all((i.get('me') or '').lower().startswith('material') for i in its):
        continue
    o['mets'] = mets
    o['met'] = mets[0]
    o['itens'] = [dict(desc=(i.get('desc') or '')[:140], un=i.get('un'), qtd=i.get('qtd'), vu=i.get('vu'), vt=i.get('vt')) for i in its[:6]]
    out.append(o)
json.dump(out, open(f'{D}/final.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(o['met'] for o in out), Counter(o['cat'] for o in out))
print('valor total', sum(o['valor'] or 0 for o in out))
