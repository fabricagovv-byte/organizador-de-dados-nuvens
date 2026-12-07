import base64, random, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo.png', 'rb').read()).decode()
PAL = ['#263053', '#1354b2', '#019be5', '#0abfec', '#0fb053', '#96ca39', '#ffa229', '#fe8439', '#d52d6b']
seg = [(PAL[0], 34), (PAL[1], 10), (PAL[2], 14), (PAL[3], 6), (PAL[5], 9), (PAL[6], 7), (PAL[7], 8), (PAL[8], 12)]


def bar(h):
    return f'<div style="display:flex;height:{h}px">' + ''.join(f'<i style="flex:{w};background:{c}"></i>' for c, w in seg) + '</div>'


random.seed(4)
pix = ''.join(
    f'<rect x="{x*13}" y="{y*13}" width="10" height="10" fill="{random.choice(PAL[1:])}" opacity="{random.choice([1, .85, .6])}"/>'
    for y in range(4) for x in range(7) if random.random() < (0.8 - (6 - x + y) * 0.08))
PIX = f'<svg width="92" height="52" viewBox="0 0 92 52">{pix}</svg>'

wm = ''
for y in range(22):
    for x in range(20):
        dy = y - 10.5
        inside = (3 <= x <= 6) or (x > 6 and ((x - 6) ** 2 / 169 + dy ** 2 / 121) <= 1 and ((x - 6) ** 2 / 49 + dy ** 2 / 64) >= 1)
        if inside:
            wm += f'<rect x="{x*22}" y="{y*22}" width="19" height="19" fill="{PAL[1+(x+y)%8]}"/>'
WM = f'<svg width="440" height="484" viewBox="0 0 440 484" style="opacity:.05">{wm}</svg>'

CSS = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500&display=swap"><style>
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:Inter,sans-serif;color:#263053;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:794px;height:1123px;position:relative;overflow:hidden;background:#fff;break-after:page}
.hd{position:absolute;left:57px;right:57px;top:40px;background:#fff}.hd .row{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:14px}
.hd img{height:54px;display:block}.hd .tx{text-align:right;font-family:'IBM Plex Mono';font-size:8.5px;letter-spacing:.14em;color:#6b7390;line-height:1.7;text-transform:uppercase}
.ft{position:absolute;left:57px;right:57px;bottom:34px;background:#fff}.ft p{font-size:8.6px;color:#6b7390;line-height:1.6;margin-top:9px;display:flex;justify-content:space-between}
.ft b{color:#263053;font-weight:600}
.wm{position:absolute;right:-60px;bottom:90px}
.body{position:absolute;left:57px;right:57px;top:150px;bottom:110px;font-size:12px;line-height:1.7;color:#2b2f3a}
</style>'''


def page(body=''):
    return f'''<div class="pg"><div class="wm">{WM}</div>
<div class="hd"><div class="row"><img src="{LOGO}" alt="DigitalGov"><div style="display:flex;align-items:flex-end;gap:16px"><div class="tx">Digitalização<br>Gestão documental<br>Governo digital</div>{PIX}</div></div>{bar(3)}</div>
<div class="body">{body}</div>
<div class="ft">{bar(2)}<p><span><b>DigitalGov</b> · CNPJ 24.361.188/0001-61</span><span>[Endereço completo] · [Cidade/UF] · [CEP]</span><span>[Telefone] · [e-mail] · [site]</span></p></div></div>'''


ex = '''<p style="text-align:right">[Cidade], ___ de __________ de 2026.</p><p style="margin-top:34px"><b>Ao(À)</b><br>[Nome do órgão ou empresa]<br>[Setor / A/C]</p>
<p style="margin-top:26px"><b>Assunto:</b> [assunto do documento]</p><p style="margin-top:22px">Prezados,</p>
<p style="margin-top:12px;text-align:justify">[Texto do documento.]</p>
<p style="margin-top:60px">Atenciosamente,</p><div style="margin-top:60px;width:260px;border-top:1px solid #263053;padding-top:6px"><b>[Nome]</b><br>[Cargo] · DigitalGov</div>'''
open('timbrado.html', 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Timbrado DigitalGov</title>' + CSS + '</head><body>' + page() + page(ex) + '</body></html>')
