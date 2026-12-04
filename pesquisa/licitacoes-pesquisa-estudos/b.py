import json, subprocess, sys, time, urllib.parse
QS=['pesquisa de opinião','pesquisa de satisfação','pesquisa de mercado','pesquisa domiciliar','pesquisa socioeconômica','diagnóstico socioeconômico','estudo de viabilidade','estudos técnicos','levantamento de dados','pesquisa científica','pesquisa e desenvolvimento','consultoria diagnóstico','censo','cadastro socioeconômico','avaliação de impacto','estudo ambiental','inventário florestal','zoneamento ecológico','plano diretor','levantamento aerofotogramétrico']
def get(url):
    for k in range(4):
        r=subprocess.run(['curl','-sS','-m','30','-A','Mozilla/5.0',url],capture_output=True,text=True)
        if r.returncode==0 and r.stdout.strip():
            try: return json.loads(r.stdout)
            except Exception: pass
        time.sleep(3+k*3)
A={}
for q in QS:
    for p in range(1,4):
        d=get(f'https://pncp.gov.br/api/search/?q={urllib.parse.quote(q)}&tipos_documento=edital&ordenacao=-data&status=recebendo_proposta&pagina={p}&tam_pagina=50')
        if not d: print('falhou',q,p,flush=True); continue
        its=d.get('items',[])
        for i in its: i['_q']=q; A.setdefault(i['item_url'],i)
        json.dump(list(A.values()),open('busca.json','w'),ensure_ascii=False)
        print(q,p,d.get('total'),len(its),len(A),flush=True)
        if len(its)<50: break
print('fim',len(A),flush=True)
