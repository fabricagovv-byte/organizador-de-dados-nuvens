import json, urllib.request, urllib.parse, time
B='https://apidatalake.tesouro.gov.br/ords/siconfi/tt/'
def get(ep,**p):
    url=B+ep+'?'+urllib.parse.urlencode(p); items=[]
    off=0
    while True:
        for i in range(4):
            try: d=json.load(urllib.request.urlopen(url+f'&offset={off}' if off else url,timeout=90));break
            except Exception as e: print('erro',e);time.sleep(3)
        else: return items
        items+=d['items']
        if not d.get('hasMore'): return items
        off+=len(d['items'])
out={}
for ano,per in [(2026,5),(2026,4),(2025,6),(2024,6),(2023,6),(2022,6)]:
    for an in ['RREO-Anexo 01','RREO-Anexo 02','RREO-Anexo 03']:
        k=f'rreo{ano}_{per}_{an[-2:]}'
        out[k]=get('rreo',an_exercicio=ano,nr_periodo=per,co_tipo_demonstrativo='RREO',id_ente=16,no_anexo=an);print(k,len(out[k]))
for ano,per in [(2026,2),(2025,3),(2024,3),(2023,3),(2022,3)]:
    for an in ['RGF-Anexo 01','RGF-Anexo 02']:
        k=f'rgf{ano}_{per}_{an[-2:]}'
        out[k]=get('rgf',an_exercicio=ano,in_periodicidade='Q',nr_periodo=per,co_tipo_demonstrativo='RGF',co_poder='E',id_ente=16,no_anexo=an);print(k,len(out[k]))
json.dump(out,open('raw/siconfi.json','w'),ensure_ascii=False)
