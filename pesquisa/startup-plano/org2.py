# Versão com design editorial: papel claro, serifa grande, coluna lateral numerada, paleta contida.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('org.py').read()
src = src[:src.index("open('org.html'")]

OVR = r'''
INK, PAPER, ACC, TEAL, OCHRE, GREY, RULE = '#15171c', '#f4f1ea', '#c8401c', '#24575c', '#a8742a', '#8b8f98', '#d9d3c6'
NAVY, BLUE, CYAN, GREEN, LIME, AMBER, ORANGE, MAG = INK, ACC, TEAL, INK, GREY, OCHRE, ACC, TEAL
PAL = [INK, ACC, TEAL, OCHRE, GREY, INK, ACC]
ICON = ''.join(f'<rect x="{x*9}" y="{y*9}" width="7" height="7" fill="{c}"/>' for x, y, c in [(0,0,INK),(1,0,INK),(2,0,ACC),(0,1,INK),(1,1,GREY),(2,1,INK),(0,2,GREY),(1,2,INK),(2,2,INK)])
def logo(h=34, dark=False):
    c = PAPER if dark else INK
    ic = ICON.replace(INK, PAPER) if dark else ICON
    return f'<div style="display:flex;align-items:center;gap:10px"><svg width="{h*0.8}" height="{h*0.8}" viewBox="0 0 25 25">{ic}</svg><div style="font-family:Inter;font-weight:700;font-size:{h*0.36}px;line-height:1.05;color:{c};letter-spacing:.16em">ORGANIZADOR<br>DE DADOS</div></div>'
CSS = f"""<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400;9..144,600&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>
@page{{size:1280px 720px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:{INK};background:{PAPER};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.s{{width:1280px;height:720px;position:relative;overflow:hidden;break-after:page;padding:74px 60px 56px 258px;background:{PAPER}}}
.side{{position:absolute;left:0;top:0;bottom:0;width:206px;border-right:1px solid {INK};padding:30px 24px;display:flex;flex-direction:column;justify-content:space-between}}
.side .num{{font-family:Fraunces;font-weight:300;font-size:112px;line-height:.8;letter-spacing:-.04em}}
.side .sec{{font-family:'IBM Plex Mono';font-size:11px;letter-spacing:.16em;text-transform:uppercase;margin-top:14px;display:block;color:{ACC}}}
.hd{{position:absolute;left:258px;right:60px;top:28px;display:flex;justify-content:space-between;font-family:'IBM Plex Mono';font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:{GREY}}}
.ft{{position:absolute;left:258px;right:60px;bottom:20px;display:flex;justify-content:space-between;font-family:'IBM Plex Mono';font-size:9.5px;color:{GREY};border-top:1px solid {RULE};padding-top:8px}}
.bar{{display:none}}
h1,h2{{font-family:Fraunces,serif;font-weight:400;letter-spacing:-.025em}}h3{{font-family:Inter;font-weight:700;font-size:16px;line-height:1.3;letter-spacing:-.005em}}
h2{{font-size:40px;line-height:1.08;max-width:930px}}
.k{{font-family:'IBM Plex Mono';font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:{ACC}}}
.lead{{font-size:16px;line-height:1.55;color:#3d4048;max-width:880px;margin-top:12px}}
p{{font-size:13.5px;line-height:1.55}}.g{{color:{GREY}}}
.c2{{display:grid;grid-template-columns:1fr 1fr;gap:30px}}.c3{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}.c4{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}}
.card{{border:0;border-top:1px solid {INK};border-radius:0;padding:12px 0 0;background:transparent}}
.card.top{{border-top-width:3px}}
.soft{{background:#ebe6da;border-radius:0;padding:16px 18px}}
.dark{{background:{INK};color:{PAPER};border-radius:0;padding:18px 22px}}.dark .g{{color:#b5b2aa}}.dark .k{{color:#f08a63!important}}
.big{{font-family:Fraunces;font-weight:300;font-size:46px;line-height:1;letter-spacing:-.03em}}
table{{width:100%;border-collapse:collapse;font-size:12.5px}}th{{font-family:'IBM Plex Mono';font-weight:500;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:{GREY};text-align:left;border-bottom:1px solid {INK};padding:6px 8px 6px 0}}
td{{padding:7px 8px 7px 0;border-bottom:1px solid {RULE};vertical-align:top;line-height:1.4}}td.r,th.r{{text-align:right}}
ul.b{{list-style:none}}ul.b li{{font-size:13.5px;line-height:1.5;padding:7px 0 7px 22px;position:relative;border-bottom:1px solid {RULE}}}ul.b li:before{{content:"—";position:absolute;left:0;top:7px;color:{ACC}}}
.dark ul.b li{{border-color:#3a3d44!important}}
.src{{font-family:'IBM Plex Mono';font-size:9.5px;color:{GREY};margin-top:10px}}
</style>"""
def pg(sec, inner, src=''):
    N[0] += 1
    S.append(f'<section class="s"><div class="side">{logo(34)}<div><span class="num">{N[0]:02d}</span><span class="sec">{sec}</span></div></div><div class="hd"><span>Plano de negócios 2027–2029</span><span>Concurso de startups · dez. 2026</span></div>{inner}<div class="ft"><span>{src or "Organizador de Dados"}</span><span>{N[0]:02d} / §TOT§</span></div></section>')
def kpi(n, l, c=INK): return f'<div class="card top" style="border-top-color:{c}"><p class="big" style="color:{c};font-size:40px;white-space:nowrap">{n}</p><p style="margin-top:10px">{l}</p></div>'
def hbars(items, mx, suf=''):
    return ''.join(f'<div style="display:grid;grid-template-columns:170px 1fr 70px;gap:12px;align-items:center;margin-top:8px"><span style="font-size:12.5px">{l}</span><div style="height:10px;border-bottom:1px solid {RULE}"><div style="height:100%;width:{v/mx*100:.1f}%;background:{c if c not in ("#c4cbe0",) else GREY}"></div></div><b style="text-align:right;font-size:13px;font-family:IBM Plex Mono;font-weight:500">{f(v, 1 if v % 1 and v < 100 else 0)}{suf}</b></div>' for l, v, c in items)
'''
src = src.replace("# 8 cruzamentos", "exec(open('ia.py').read())\n# 8 cruzamentos", 1)
src = src.replace("# ---------- modelo financeiro ----------", OVR + "\n# ---------- modelo financeiro ----------", 1)
exec(src)

# capa nova
rows = [("VALEC", "estudo de viabilidade", "28.900.000"), ("SEAB · PR", "estudo ambiental e florestal", "28.000.000"), ("CODEVASF", "censo e cadastro", "21.000.000"), ("METRÔ · SP", "estudo ambiental", "14.300.000"),
        ("IPREF · GUARULHOS", "censo e cadastro", "2.100.000"), ("DMAE · UBERLÂNDIA", "plano diretor", "1.800.000"), ("ARAÇUAÍ · MG", "digitalização · ata", "10.980.650"), ("IBIÁ · MG", "solução integrada", "1.179.000"),
        ("PCA 2027", "digitalização planejada", "6.570.800"), ("NASA FIRMS", "focos de calor · PA", "semana 47"), ("IBGE", "municípios do Brasil", "5.570"), ("PNCP", "editais lidos", "950")]
tab = ''.join(f'<div style="display:grid;grid-template-columns:170px 1fr 120px;gap:10px;padding:9px 0;border-bottom:1px solid {RULE};font-family:IBM Plex Mono;font-size:11.5px;opacity:{1-i*0.055:.2f}"><span>{a}</span><span style="color:{GREY}">{b}</span><span style="text-align:right;color:{ACC if i<4 else INK}">{c}</span></div>' for i, (a, b, c) in enumerate(rows))
S[0] = f'''<section class="s" style="padding:0">
<div style="position:absolute;left:60px;top:40px;right:60px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {INK};padding-bottom:16px">{logo(40)}<span class="k" style="color:{GREY}">Plano de negócios · Concurso de startups · Dezembro 2026</span></div>
<div style="position:absolute;left:60px;top:150px;width:600px">
<h1 style="font-size:92px;line-height:.92;font-weight:300">Dado solto<br>não decide<br><i style="color:{ACC}">nada.</i></h1>
<p style="font-size:17px;line-height:1.55;margin-top:30px;max-width:520px">Coletamos dados oficiais espalhados em dezenas de portais, organizamos, cruzamos e entregamos pesquisa pronta para empresas, governos e organizações sociais.</p></div>
<div style="position:absolute;left:720px;right:60px;top:150px"><p class="k">Amostra do que já organizamos · R$</p><div style="border-top:1px solid {INK};margin-top:10px">{tab}</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-family:IBM Plex Mono;font-size:10px;color:{GREY};border-top:1px solid {RULE};padding-top:8px"><span>Fontes: PNCP, IBGE, INPE, NASA FIRMS, Sespa</span><span>01 / §TOT§</span></div></section>'''

# fechamento novo
S[-2] = f'''<section class="s" style="padding:0;background:{INK};color:{PAPER}">
<div style="position:absolute;left:60px;top:40px;right:60px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #3a3d44;padding-bottom:16px">{logo(40, True)}<span class="k" style="color:#f08a63">Por que agora</span></div>
<div style="position:absolute;left:60px;top:140px;width:820px"><h1 style="font-size:66px;line-height:1.02;font-weight:300">Todo o governo já publica no mesmo lugar. <i style="color:#f08a63">Falta alguém organizar.</i></h1>
<p style="font-size:17px;line-height:1.6;margin-top:26px;color:#cfccc4;max-width:700px">Lei 14.133, PNCP obrigatório e milhares de editais por mês. Já provamos o método com 32 relatórios e 605 páginas. Falta virar produto.</p></div>
<div style="position:absolute;left:60px;right:60px;bottom:96px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px">{"".join(f'<div style="border-top:1px solid {PAPER};padding-top:12px"><p style="font-family:Fraunces;font-weight:300;font-size:52px;line-height:1">{a}</p><p class="k" style="color:#cfccc4;margin-top:8px">{b}</p></div>' for a, b in [("R$ 1 mi", "investimento pedido"), (f(F3["assin"]), "assinantes em 2029"), (mi(F3["rec"]), "receita em 2029")])}</div>
<div style="position:absolute;left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-family:IBM Plex Mono;font-size:10px;color:#8b8f98;border-top:1px solid #3a3d44;padding-top:8px"><span>Contato: [nome] · [telefone] · [e-mail] · [site]</span><span>{len(S)-1:02d} / §TOT§</span></div></section>'''

open('org2.html', 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Organizador de Dados · Plano de negócios</title>' + CSS + '</head><body>' + ''.join(S).replace('§TOT§', str(len(S))) + '</body></html>')
print(len(S))
