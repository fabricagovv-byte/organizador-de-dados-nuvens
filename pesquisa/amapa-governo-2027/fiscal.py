import json
d=json.load(open('raw/siconfi.json'))
def v(k,conta,col,rot=None,first=True):
    xs=[x for x in d[k] if x['conta']==conta and x['coluna']==col and (rot is None or x['rotulo']==rot)]
    return xs[0]['valor'] if xs else None
F={}
for ano,per in [(2022,6),(2023,6),(2024,6),(2025,6),(2026,5)]:
    a=f'rreo{ano}_{per}_'
    r={}
    for c in ['RECEITAS (EXCETO INTRA-ORÇAMENTÁRIAS) (I)','RECEITAS CORRENTES','Impostos','TRANSFERÊNCIAS CORRENTES','RECEITAS DE CAPITAL','OPERAÇÕES DE CRÉDITO','TRANSFERÊNCIAS DE CAPITAL']:
        r['rec:'+c]=v(a+'01',c,'Até o Bimestre (c)'); r['prev:'+c]=v(a+'01',c,'PREVISÃO ATUALIZADA (a)')
    for c in ['DESPESAS (EXCETO INTRA-ORÇAMENTÁRIAS) (VIII)','PESSOAL E ENCARGOS SOCIAIS','JUROS E ENCARGOS DA DÍVIDA','OUTRAS DESPESAS CORRENTES','Transferências a Municípios','INVESTIMENTOS','AMORTIZAÇÃO DA DÍVIDA']:
        r['liq:'+c]=v(a+'01',c,'DESPESAS LIQUIDADAS ATÉ O BIMESTRE (h)'); r['dot:'+c]=v(a+'01',c,'DOTAÇÃO ATUALIZADA (e)'); r['emp:'+c]=v(a+'01',c,'DESPESAS EMPENHADAS ATÉ O BIMESTRE (f)')
    fun={}
    seen=set()
    for x in d[a+'02']:
        if x['coluna']=='DESPESAS LIQUIDADAS ATÉ O BIMESTRE (d)' and x['cod_conta'].startswith('RREO2TotalDespesa') is False:
            pass
    # funções: contas cujo cod_conta parece função (sem subfunção)
    cods=sorted(set((x['cod_conta'],x['conta']) for x in d[a+'02']))
    for cc,cn in cods:
        if cc.count('Funcao')==1 and 'Subfuncao' not in cc:
            val=[x['valor'] for x in d[a+'02'] if x['cod_conta']==cc and x['coluna']=='DESPESAS LIQUIDADAS ATÉ O BIMESTRE (d)']
            dot=[x['valor'] for x in d[a+'02'] if x['cod_conta']==cc and x['coluna']=='DOTAÇÃO ATUALIZADA (a)']
            if val: fun[cn]=(val[0],dot[0] if dot else None)
    r['funcoes']=fun
    for c in ['ICMS','IPVA','Cota-Parte do FPE','Transferências do FUNDEB','RECEITAS CORRENTES (I)','RECEITA CORRENTE LÍQUIDA (III) = (I - II)']:
        r['rcl:'+c]=v(a+'03',c,'TOTAL (ÚLTIMOS 12 MESES)')
    F[ano]=r
for ano,per in [(2022,3),(2023,3),(2024,3),(2025,3),(2026,2)]:
    a=f'rgf{ano}_{per}_'
    F[ano]['dtp']=v(a+'01','DESPESA TOTAL COM PESSOAL - DTP (VI) = (IIIa + IIIb)','% sobre a RCL Ajustada')
    F[ano]['dtp_val']=v(a+'01','DESPESA TOTAL COM PESSOAL - DTP (VI) = (IIIa + IIIb)','TOTAL (ÚLTIMOS 12 MESES) (a)') or v(a+'01','DESPESA TOTAL COM PESSOAL - DTP (VI) = (IIIa + IIIb)','Valor')
    col=f'Até o {per}º Quadrimestre'
    for c in ['DÍVIDA CONSOLIDADA - DC (I)','DÍVIDA CONSOLIDADA LÍQUIDA (DCL) (III) = (I - II)','% da DCL sobre a RCL AJUSTADA (III/VI)','Disponibilidade de Caixa Bruta','Precatórios Posteriores a 05/05/2000 (inclusive) Vencidos e Não Pagos']:
        F[ano]['rgf:'+c]=v(a+'02',c,col)
json.dump(F,open('fiscal.json','w'),ensure_ascii=False,indent=1)
for ano,r in F.items():
    print(ano,{k:(round(x/1e6,1) if isinstance(x,(int,float)) and abs(x)>1000 else x) for k,x in r.items() if k!='funcoes'})
    print('  func',sorted(((k,round(a/1e6)) for k,(a,b) in r['funcoes'].items() if a),key=lambda t:-t[1])[:14])
