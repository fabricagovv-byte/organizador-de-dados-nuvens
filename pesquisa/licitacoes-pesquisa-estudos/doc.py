import json, html as H, csv, os
src=open('pb_pe.py').read(); exec(src[:src.index('# ---------- CAPA')])
k=json.load(open('../pesq/det.json')); k.sort(key=lambda x:-x['valor'])
cat=lambda o: ('Estudo de viabilidade' if 'viabilidade' in o.lower() or 'EVTEA' in o else 'Censo / cadastro' if 'censo' in o.lower() or 'cadastral' in o.lower() or 'cadastro' in o.lower() else 'Plano diretor / plano municipal' if 'plano' in o.lower() else 'Estudo ambiental / florestal' if any(w in o.lower() for w in ['ambiental','florestal','carbono','socioambiental']) else 'Pesquisa / levantamento')
for x in k:
    c,a,s=x['item_url'].split('/')[2:5]; x['pncp']=f'https://pncp.gov.br/app/editais/{c}/{a}/{s}'; x['cat']=cat(x['obj'])
    x['dt']=f"{x['fim'][8:10]}/{x['fim'][5:7]}/{x['fim'][:4]}"; x['hr']=x['fim'][11:16]
V=lambda v: 'Não informado' if not v else ('R$ '+f(round(v/1e6,1))+' mi' if v>=1e6 else 'R$ '+f(round(v)))
tot=sum(x['valor'] for x in k); big=[x for x in k if x['valor']>=1e6]
N[0]+=1
P.append(f'''<section class="s" style="padding:0"><div style="position:absolute;left:52px;top:48px"><img src="{LOGO}" style="height:52px"></div>
<div style="position:absolute;left:52px;right:52px;top:300px;border-top:2px solid #111;padding-top:24px"><p class="k">Licitações abertas · PNCP · consulta de 04/12/2026</p>
<h1 style="font-size:58px;line-height:1.04;margin-top:14px">Pregões e licitações de pesquisa e estudos</h1>
<p style="font-family:'Source Serif 4';font-size:22px;line-height:1.35;margin-top:14px;color:#333">Contratações públicas abertas para pesquisas, censos, levantamentos, estudos técnicos e planos, em destaque as de maior valor</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:40px">{kpi(str(len(k)),"licitações abertas")}{kpi("R$ "+f(round(tot/1e6,1))+" mi","em valor estimado somado")}{kpi(str(len(big)),"acima de R$ 1 milhão")}</div></div>
<div class="ft"><span>Elaborado por DigitalGov</span><span>01</span></div></section>''')
SEC[0]='Resumo'
pg(f'''<h2>Resumo</h2><p class="lead">Foram buscados no PNCP editais com propostas abertas em 04/12/2026 para 20 termos (pesquisa de opinião, satisfação, mercado, domiciliar, socioeconômica, censo, levantamento de dados, estudos técnicos, de viabilidade e ambientais, inventário florestal, zoneamento, plano diretor e aerolevantamento). Depois da limpeza manual, restaram {len(k)} contratações.</p>
<p class="k" style="margin-top:30px">As 6 maiores, em valor estimado</p>{bars([(['VALEC (DF)','Agricultura PR','Codevasf (DF)','Metrô SP','IPREF Guarulhos','DMAE Uberlândia'][i],round(x['valor']/1e6,1),'#111' if i<3 else '#777') for i,x in enumerate(k[:6])],29,' mi')}
<div class="fill" style="margin-top:30px"><p><b>Leitura:</b> os valores altos estão em estudos de viabilidade, cadastro territorial e estudos ambientais de grandes órgãos (VALEC, Secretaria da Agricultura do Paraná, Codevasf, Metrô de São Paulo). Pesquisas de opinião e satisfação aparecem, mas são de valor pequeno.</p></div>''','PNCP')
SEC[0]='Em destaque'
for i,x in enumerate(big):
    pg(f'''<p class="k">Destaque {i+1} de {len(big)} · {x['cat']}</p>
<p class="big" style="font-size:76px;margin-top:14px">{V(x['valor'])}</p><p class="g" style="margin-top:4px">valor total estimado</p>
<h2 style="margin-top:26px;font-size:32px">{H.escape(x['orgao_nome'].title())}</h2><p class="g" style="margin-top:4px">{x['municipio_nome']} / {x['uf']} · {x['esfera_nome']}</p>
<div class="box" style="margin-top:24px"><p class="k">Objeto</p><p style="margin-top:8px;font-size:15px;line-height:1.6">{H.escape(x['obj'][:900])}</p></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:24px"><div class="box l"><p class="k">Modalidade</p><p style="margin-top:6px;font-size:15px"><b>{x['modalidade_licitacao_nome']}</b></p></div><div class="box l"><p class="k">Propostas até</p><p style="margin-top:6px;font-size:15px"><b>{x['dt']} às {x['hr']}</b></p></div></div>
<div class="fill" style="margin-top:24px"><p class="k">Onde acessar</p><p style="margin-top:6px;font-family:'IBM Plex Mono';font-size:11.5px;word-break:break-all">{x['pncp']}</p></div>''','PNCP')
SEC[0]='Lista completa'
for j in range(0,len(k),6):
    rows=''.join(f'<tr><td><b>{V(x["valor"])}</b><br><span class="g">{x["modalidade_licitacao_nome"].replace(" - "," ")}</span></td><td><b>{H.escape(x["orgao_nome"].title()[:60])}</b><br><span class="g">{x["municipio_nome"]} / {x["uf"]}</span><br>{H.escape(x["obj"][:170])}…</td><td>{x["dt"]}</td></tr>' for x in k[j:j+6])
    pg(f'''<h2 style="font-size:28px">Todas as licitações, por valor ({j//6+1}/{(len(k)+5)//6})</h2><table style="margin-top:14px"><tr><th style="width:22%">Valor</th><th>Órgão e objeto</th><th style="width:15%">Propostas até</th></tr>{rows}</table>''','PNCP')
SEC[0]='Por tipo'
from collections import defaultdict
g=defaultdict(list)
for x in k: g[x['cat']].append(x)
pg(f'''<h2>Por tipo de contratação</h2><table style="margin-top:18px"><tr><th>Tipo</th><th>Quantidade</th><th>Valor somado</th><th>Maior</th></tr>{"".join(f'<tr><td><b>{c}</b></td><td>{len(v)}</td><td>{V(sum(y["valor"] for y in v))}</td><td>{V(max(y["valor"] for y in v))}</td></tr>' for c,v in sorted(g.items(),key=lambda t:-sum(y["valor"] for y in t[1])))}</table>
<div class="box l" style="margin-top:30px"><h3>Pregões em sentido estrito</h3><p style="margin-top:8px">{len([x for x in k if 'Pregão' in x['modalidade_licitacao_nome']])} das {len(k)} contratações são pregão eletrônico. O maior é o da Codevasf, de R$ 21 milhões, para levantamento cadastral multifinalitário. Estudos de natureza intelectual costumam ir para concorrência, por isso aparecem nesta lista.</p></div>
<div class="box l" style="margin-top:20px"><h3>Observações</h3><p style="margin-top:8px">Licitações com valor “Não informado” têm orçamento sigiloso ou não divulgado no PNCP. Confira o edital antes de participar: prazos podem ser alterados.</p></div>''','PNCP')
open('../pesq/pesquisa.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Licitações de pesquisa</title>'+CSS+'</head><body>'+''.join(P)+'<script>document.querySelectorAll(".s").forEach(s=>{[...s.children].forEach(e=>{const g=e.style.gridTemplateColumns;if(!g)return;if(/repeat\\(4/.test(g))e.style.gridTemplateColumns="repeat(2,1fr)";else if(!/repeat\\(5|repeat\\(3|1fr 1fr/.test(g))e.style.gridTemplateColumns="1fr"})});</script></body></html>')
w=csv.writer(open('../pesq/Licitacoes-Pesquisa-Estudos.csv','w',newline='',encoding='utf-8-sig'),delimiter=';')
w.writerow(['valor_estimado','orgao','municipio','uf','modalidade','tipo','propostas_ate','objeto','link_pncp'])
for x in k: w.writerow([f"{x['valor']:.2f}".replace('.',','),x['orgao_nome'],x['municipio_nome'],x['uf'],x['modalidade_licitacao_nome'],x['cat'],x['dt']+' '+x['hr'],x['obj'],x['pncp']])
print(len(P))
