import json,collections as C
d=json.load(open('raw/ibge.json'))
def rows(k):
    r=d[k];h=r[0];return [{h[c]:x[c] for c in x} for x in r[1:]]
num=lambda s: float(s) if s not in ('...','-','X','..','') else None
M=C.defaultdict(dict)
for x in rows('pop22_mun'):M[x['Município (Código)']].update(nome=x['Município'].replace(' - AP',''),pop22=num(x['Valor']))
for x in rows('est_mun'):M[x['Município (Código)']]['pop26']=num(x['Valor']);est_ano=x['Ano']
vm={'37':'pib','513':'agro','517':'ind','6575':'serv','525':'adm'}
for x in rows('pib_mun'):M[x['Município (Código)']][vm[x['Variável (Código)']]]=num(x['Valor'])
for x in rows('alfab'):
    k=x['Unidade da Federação, Grande Região, Brasil e Município (Código)']
    if x['Nível Territorial']=='Município':M[k]['alfab']=num(x['Valor'])
ES=C.defaultdict(dict)
for x in rows('esgoto'):
    if x['Variável (Código)']=='381':
        k=x['Unidade da Federação e Município (Código)'];ES[k][x['Tipo de esgotamento sanitário (Código)']]=num(x['Valor']);ES[k]['nome']=x['Unidade da Federação e Município']
def esg(k):
    e=ES[k];t=e['46292'];return dict(rede=e['46290']/t*100,septica=e['72112']/t*100,precario=sum(e.get(c) or 0 for c in ['72113','92858','72114','92861'])/t*100,sem_banheiro=(e.get('92861') or 0)/t*100,dom=t)
for k in M:M[k].update(esg(k))
UF={}
for x in rows('pop22_uf'):
    if x['Variável (Código)']=='93':UF[x['Unidade da Federação']]={'pop22':num(x['Valor'])}
    if x['Variável (Código)']=='10605':UF[x['Unidade da Federação']]['cresc']=num(x['Valor'])
for x in rows('pib_uf'):
    n=x['Unidade da Federação e Brasil']
    if x['Variável (Código)']=='37':UF.setdefault(n,{})['pib']=num(x['Valor'])
for k,e in ES.items():
    if len(k)==2: UF[e['nome']].update(esg(k))
for n,u in UF.items():
    if u.get('pib') and u.get('pop22'):u['pibpc']=u['pib']*1000/u['pop22']
ser={x['Ano']:num(x['Valor']) for x in rows('pib_ap_serie')}
estuf={(x['Unidade da Federação e Brasil'],x['Ano']):num(x['Valor']) for x in rows('est_uf')}
def tri(k):
    o=C.defaultdict(dict)
    for x in rows(k):o[x['Unidade da Federação, Grande Região e Brasil']][x['Trimestre']]=num(x['Valor'])
    return o
alf={x['Unidade da Federação, Grande Região, Brasil e Município']:num(x['Valor']) for x in rows('alfab') if x['Nível Territorial']!='Município'}
out=dict(mun=M,uf=UF,pib_serie=ser,est_uf={f'{a}|{b}':v for (a,b),v in estuf.items()},desoc=tri('desoc'),renda=tri('renda'),alfab=alf,est_ano=est_ano)
json.dump(out,open('dados.json','w'),ensure_ascii=False,indent=1)
ap=UF['Amapá'];print('AP',ap)
rk=sorted([(n,u['pibpc']) for n,u in UF.items() if 'pibpc' in u and n!='Brasil'],key=lambda t:-t[1]);print([ (i+1,n,round(v)) for i,(n,v) in enumerate(rk)][-12:])
rk2=sorted([(n,u['rede']) for n,u in UF.items() if 'rede' in u],key=lambda t:t[1]);print([(n,round(v,1)) for n,v in rk2[:6]])
for k,m in sorted(M.items(),key=lambda t:-t[1]['pop22']):print(m['nome'],m['pop22'],m.get('pop26'),m.get('pib'),round(m['rede'],1),round(m['precario'],1),m.get('alfab'))
print(ser);print(out['desoc']);print(out['renda']);print(alf)
