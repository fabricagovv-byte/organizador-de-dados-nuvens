import json
d=json.load(open('raw/siconfi.json'));F=json.load(open('fiscal.json'))
FN=['Legislativa','Judiciária','Essencial à Justiça','Administração','Defesa Nacional','Segurança Pública','Relações Exteriores','Assistência Social','Previdência Social','Saúde','Trabalho','Educação','Cultura','Direitos da Cidadania','Urbanismo','Habitação','Saneamento','Gestão Ambiental','Ciência e Tecnologia','Agricultura','Organização Agrária','Indústria','Comércio e Serviços','Comunicações','Energia','Transporte','Desporto e Lazer','Encargos Especiais']
for ano,per in [(2022,6),(2023,6),(2024,6),(2025,6),(2026,5)]:
    k=f'rreo{ano}_{per}_02';fun={}
    for x in d[k]:
        if x['conta'] in FN and x['cod_conta'].find('Intra')<0:
            fun.setdefault(x['conta'],{})[x['coluna']]=x['valor']
    F[str(ano)]['funcoes']={n:(c.get('DESPESAS LIQUIDADAS ATÉ O BIMESTRE (d)'),c.get('DOTAÇÃO ATUALIZADA (a)'),c.get('DESPESAS EMPENHADAS ATÉ O BIMESTRE (b)')) for n,c in fun.items()}
    print(ano,sorted(((n,round((v[0] or 0)/1e6)) for n,v in F[str(ano)]['funcoes'].items()),key=lambda t:-t[1]))
json.dump(F,open('fiscal.json','w'),ensure_ascii=False,indent=1)
