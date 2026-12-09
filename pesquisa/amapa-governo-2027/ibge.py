import json, urllib.request, time
B='https://apisidra.ibge.gov.br/values'
Q={
'pop22_mun':'/t/4709/n6/in%20n3%2016/v/93/p/2022',
'pop22_uf':'/t/4709/n3/all/v/93,5936,10605/p/2022',
'est_mun':'/t/6579/n6/in%20n3%2016/v/9324/p/last%201',
'est_uf':'/t/6579/n3/16/n1/1/v/9324/p/last%2016',
'pib_uf':'/t/5938/n3/all/n1/1/v/37,498,513,517,6575,525/p/2023',
'pib_ap_serie':'/t/5938/n3/16/v/37/p/2010-2023',
'pib_mun':'/t/5938/n6/in%20n3%2016/v/37,513,517,6575,525/p/2023',
'desoc':'/t/4099/n3/16/n2/1/n1/1/v/4099/p/last%2012',
'renda':'/t/5436/n3/16/n2/1/n1/1/v/5932/p/last%2012',
'alfab':'/t/9543/n3/16/n2/1/n1/1/n6/in%20n3%2016/v/2513/p/2022/c2/6794/c86/95251/c287/100362',
'esgoto':'/t/6805/n3/all/n6/in%20n3%2016/v/381,1000381/p/2022/c11558/46292,46290,72112,72113,92858,72114,92861',
}
out={}
for k,q in Q.items():
    for i in range(4):
        try:
            out[k]=json.load(urllib.request.urlopen(B+q,timeout=60));print(k,len(out[k]));break
        except Exception as e:
            print(k,'erro',e);time.sleep(3)
json.dump(out,open('raw/ibge.json','w'),ensure_ascii=False)
