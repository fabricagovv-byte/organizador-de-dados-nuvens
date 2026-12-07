import json, subprocess, sys, time, os, threading
from concurrent.futures import ThreadPoolExecutor
D = sys.argv[1]
lock = threading.Lock()


def get(url):
    for k in range(5):
        r = subprocess.run(['curl', '-sS', '-m', '40', '-A', 'Mozilla/5.0', '-w', '\n%{http_code}', url], capture_output=True, text=True)
        body, _, code = r.stdout.rpartition('\n')
        if code in ('404', '400'): return None
        if code == '200' and body.strip():
            try: return json.loads(body)
            except Exception: pass
        time.sleep(2 + k * 3)
    return None


ops = json.load(open(f'{D}/cand.json'))
cache_f = f'{D}/detalhes.json'
cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
todo = [o for o in ops if o['link'] not in cache or not cache[o['link']].get('det')]
print('faltam', len(todo), flush=True)
done = [0]


def work(o):
    base = f"{o['cnpj']}/compras/{o['ano']}/{o['seq']}"
    det = get(f'https://pncp.gov.br/api/consulta/v1/orgaos/{base}')
    its = get(f'https://pncp.gov.br/api/pncp/v1/orgaos/{base}/itens?pagina=1&tamanhoPagina=30') or []
    rec = dict(det=det, itens=[dict(n=i.get('numeroItem'), desc=i.get('descricao'), qtd=i.get('quantidade'), un=i.get('unidadeMedida'), vt=i.get('valorTotal'),
                                    vu=i.get('valorUnitarioEstimado'), me=i.get('materialOuServicoNome')) for i in its])
    with lock:
        cache[o['link']] = rec
        done[0] += 1
        if done[0] % 10 == 0:
            json.dump(cache, open(cache_f, 'w'), ensure_ascii=False)
            print(done[0], flush=True)


with ThreadPoolExecutor(6) as ex:
    list(ex.map(work, todo))
json.dump(cache, open(cache_f, 'w'), ensure_ascii=False)
print('feito', len(cache), flush=True)
