# Estilo e funções comuns dos dois PDFs do Amapá (editorial, papel claro).
import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
INK, PAPER, ACC, RED, OCHRE, BLUE, GREY, RULE = '#15171c', '#f4f1ea', '#1d6b47', '#b23a26', '#b8862b', '#2b4f7a', '#8b8f98', '#d9d3c6'
RAMP = ['#e6ece3', '#bfd3c3', '#86b097', '#4a8768', '#1d6b47', '#0d3f29']

def f(v, d=0):
    s = f'{v:,.{d}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')
def bi(v, d=2): return 'R$ ' + f(v / 1e9, d) + ' bi'
def mi(v, d=0): return 'R$ ' + f(v / 1e6, d) + ' mi'

CSS = f"""<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,600;1,9..144,300&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>
@page{{size:1280px 720px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:{INK};background:{PAPER};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.s{{width:1280px;height:720px;position:relative;overflow:hidden;break-after:page;padding:72px 60px 54px 258px;background:{PAPER}}}
.side{{position:absolute;left:0;top:0;bottom:0;width:206px;border-right:1px solid {INK};padding:30px 24px;display:flex;flex-direction:column;justify-content:space-between}}
.side .num{{font-family:Fraunces;font-weight:300;font-size:108px;line-height:.8;letter-spacing:-.04em}}
.side .sec{{font-family:'IBM Plex Mono';font-size:10.5px;letter-spacing:.15em;text-transform:uppercase;margin-top:14px;display:block;color:{ACC};line-height:1.5}}
.hd{{position:absolute;left:258px;right:60px;top:28px;display:flex;justify-content:space-between;font-family:'IBM Plex Mono';font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:{GREY}}}
.ft{{position:absolute;left:258px;right:60px;bottom:18px;display:flex;justify-content:space-between;gap:20px;font-family:'IBM Plex Mono';font-size:9px;line-height:1.35;color:{GREY};border-top:1px solid {RULE};padding-top:7px}}
h1,h2{{font-family:Fraunces,serif;font-weight:400;letter-spacing:-.025em}}h3{{font-family:Inter;font-weight:700;font-size:15px;line-height:1.3}}
h2{{font-size:36px;line-height:1.08;max-width:930px}}
.k{{font-family:'IBM Plex Mono';font-size:10px;letter-spacing:.15em;text-transform:uppercase;color:{ACC}}}
.lead{{font-size:15px;line-height:1.55;color:#3d4048;max-width:900px;margin-top:10px}}
p{{font-size:13px;line-height:1.5}}.g{{color:{GREY}}}
.c2{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}.c3{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}.c4{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}}
.card{{border-top:3px solid {INK};padding:10px 0 0}}
.soft{{background:#ebe6da;padding:14px 16px}}
.dark{{background:{INK};color:{PAPER};padding:16px 20px}}.dark .k{{color:#8fd0ad}}
.big{{font-family:Fraunces;font-weight:300;font-size:40px;line-height:1;letter-spacing:-.03em;white-space:nowrap}}
table{{width:100%;border-collapse:collapse;font-size:12px}}th{{font-family:'IBM Plex Mono';font-weight:500;font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:{GREY};text-align:left;border-bottom:1px solid {INK};padding:5px 8px 5px 0}}
td{{padding:6px 8px 6px 0;border-bottom:1px solid {RULE};vertical-align:top;line-height:1.38}}td.r,th.r{{text-align:right}}
ul.b{{list-style:none}}ul.b li{{font-size:13px;line-height:1.45;padding:6px 0 6px 20px;position:relative;border-bottom:1px solid {RULE}}}ul.b li:before{{content:"—";position:absolute;left:0;top:6px;color:{ACC}}}
.dark ul.b li{{border-color:#3a3d44}}
.src{{font-family:'IBM Plex Mono';font-size:9px;color:{GREY};margin-top:8px;line-height:1.4}}
.tag{{display:inline-block;font-family:'IBM Plex Mono';font-size:9.5px;letter-spacing:.08em;padding:2px 7px;border:1px solid currentColor;text-transform:uppercase}}
</style>"""

def mark(h=30, dark=False):
    c = PAPER if dark else INK
    return f'<svg width="{h}" height="{h}" viewBox="0 0 30 30"><rect x="0" y="0" width="30" height="9" fill="{BLUE}"/><rect x="0" y="10.5" width="30" height="9" fill="{ACC}"/><rect x="0" y="21" width="30" height="9" fill="{OCHRE}"/></svg>'
def wordmark(t1, t2, h=30, dark=False):
    c = PAPER if dark else INK
    return f'<div style="display:flex;align-items:center;gap:10px">{mark(h*0.85)}<div style="font-family:Inter;font-weight:700;font-size:{h*0.37}px;line-height:1.1;letter-spacing:.15em;color:{c}">{t1}<br><span style="color:{ACC if not dark else "#8fd0ad"}">{t2}</span></div></div>'

class Doc:
    def __init__(s, t1, t2, head, foot):
        s.S = []; s.N = 0; s.t1, s.t2, s.head, s.foot = t1, t2, head, foot
    def pg(s, sec, inner, src=''):
        s.N += 1
        s.S.append(f'<section class="s"><div class="side">{wordmark(s.t1, s.t2, 30)}<div><span class="num">{s.N:02d}</span><span class="sec">{sec}</span></div></div><div class="hd"><span>{s.head}</span><span>Dezembro de 2026</span></div>{inner}<div class="ft"><span>{("Fonte: " + src) if src else s.foot}</span><span style="white-space:nowrap">{s.N:02d} / §TOT§</span></div></section>')
    def raw(s, html):
        s.N += 1; s.S.append(html.replace('§N§', f'{s.N:02d}'))
    def save(s, path, title):
        open(path, 'w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>' + title + '</title>' + CSS + '</head><body>' + ''.join(s.S).replace('§TOT§', str(len(s.S))) + '</body></html>')

def kpi(n, l, c=INK, size=40): return f'<div class="card" style="border-top-color:{c}"><p class="big" style="color:{c};font-size:{size}px">{n}</p><p style="margin-top:8px">{l}</p></div>'
def hbars(items, mx=None, suf='', lw=170, dec=None):
    mx = mx or max(v for _, v, _ in items)
    out = ''
    for l, v, c in items:
        d = dec if dec is not None else (1 if (v % 1 and abs(v) < 100) else 0)
        out += f'<div style="display:grid;grid-template-columns:{lw}px 1fr 74px;gap:10px;align-items:center;margin-top:7px"><span style="font-size:12px;line-height:1.2">{l}</span><div style="height:10px;border-bottom:1px solid {RULE}"><div style="height:100%;width:{max(v,0)/mx*100:.1f}%;background:{c}"></div></div><b style="text-align:right;font-size:12px;font-family:IBM Plex Mono;font-weight:500">{f(v, d)}{suf}</b></div>'
    return out
def lines(series, w=520, h=240, labels=None, ymin=None, ymax=None, fmt=lambda v: f(v, 1), every=1):
    # series: [(nome, cor, [(x_label, y)])]
    xs = [a for a, _ in series[0][2]]
    ys = [y for _, _, pts in series for _, y in pts if y is not None]
    lo = ymin if ymin is not None else min(ys) * 0.9; hi = ymax if ymax is not None else max(ys) * 1.08
    L, R, T, B = 44, 14, 16, 30
    X = lambda i: L + i * (w - L - R) / max(len(xs) - 1, 1)
    Y = lambda v: T + (hi - v) / (hi - lo) * (h - T - B)
    g = ''.join(f'<line x1="{L}" x2="{w-R}" y1="{Y(lo+(hi-lo)*k/4):.1f}" y2="{Y(lo+(hi-lo)*k/4):.1f}" stroke="{RULE}"/><text x="{L-6}" y="{Y(lo+(hi-lo)*k/4)+3:.1f}" font-size="9.5" text-anchor="end" font-family="IBM Plex Mono" fill="{GREY}">{fmt(lo+(hi-lo)*k/4)}</text>' for k in range(5))
    g += ''.join(f'<text x="{X(i):.1f}" y="{h-10}" font-size="9.5" text-anchor="middle" font-family="IBM Plex Mono" fill="{GREY}">{a}</text>' for i, a in enumerate(xs) if i % every == 0 or i == len(xs) - 1)
    for n, c, pts in series:
        pp = [(X(i), Y(y)) for i, (_, y) in enumerate(pts) if y is not None]
        g += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pp)}" fill="none" stroke="{c}" stroke-width="2.2"/>'
        x, y = pp[-1]; g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{c}"/>'
    leg = ''.join(f'<span style="display:inline-flex;align-items:center;gap:6px;margin-right:16px;font-size:11px"><i style="width:14px;height:3px;background:{c};display:inline-block"></i>{n} <b style="font-family:IBM Plex Mono;font-weight:500;color:{c}">{fmt(pts[-1][1])}</b></span>' for n, c, pts in series)
    return f'<div>{leg}</div><svg width="100%" viewBox="0 0 {w} {h}" style="display:block;margin-top:4px;max-width:{w}px">{g}</svg>'
def vbars(items, w=520, h=240, fmt=lambda v: f(v), colors=None):
    n = len(items); L, B, T = 10, 28, 22; bw = (w - L * 2) / n
    mx = max(v for _, v, _ in items)
    g = ''
    for i, (a, v, c) in enumerate(items):
        bh = v / mx * (h - B - T); x = L + i * bw + bw * 0.18
        g += f'<rect x="{x:.1f}" y="{h-B-bh:.1f}" width="{bw*0.64:.1f}" height="{bh:.1f}" fill="{c}"/><text x="{x+bw*0.32:.1f}" y="{h-B-bh-6:.1f}" text-anchor="middle" font-size="10" font-family="IBM Plex Mono" fill="{INK}">{fmt(v)}</text><text x="{x+bw*0.32:.1f}" y="{h-10}" text-anchor="middle" font-size="9.5" font-family="IBM Plex Mono" fill="{GREY}">{a}</text>'
    return f'<svg width="100%" viewBox="0 0 {w} {h}" style="display:block;max-width:{w}px">{g}</svg>'

# ---------- mapa dos municípios ----------
G = json.load(open('raw/malha.json'))
D = json.load(open('dados.json'))
def _rings(geom):
    return [geom['coordinates'][0]] if geom['type'] == 'Polygon' else [p[0] for p in geom['coordinates']]
_all = [pt for ft in G['features'] for r in _rings(ft['geometry']) for pt in r]
_x0, _x1 = min(p[0] for p in _all), max(p[0] for p in _all); _y0, _y1 = min(p[1] for p in _all), max(p[1] for p in _all)
def mapa(val, w=360, h=430, breaks=None, fmtv=lambda v: f(v), labels=('Macapá', 'Santana', 'Oiapoque', 'Laranjal do Jari'), title='', rev=False):
    k = min(w / (_x1 - _x0), h / (_y1 - _y0)); ox = (w - (_x1 - _x0) * k) / 2; oy = (h - (_y1 - _y0) * k) / 2
    P = lambda p: (ox + (p[0] - _x0) * k, oy + (_y1 - p[1]) * k)
    vals = [v for v in val.values() if v is not None]
    if breaks is None:
        s = sorted(vals); breaks = [s[int(len(s) * q / 5)] for q in range(1, 5)]
    def col(v):
        if v is None: return '#ddd'
        i = sum(v >= b for b in breaks); i = min(i, 4)
        return RAMP[i + 1] if not rev else RAMP[5 - i]
    paths = ''; lab = ''
    for ft in G['features']:
        cod = ft['properties']['codarea']; v = val.get(cod)
        for r in _rings(ft['geometry']):
            pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (P(p) for p in r[::2]))
            paths += f'<polygon points="{pts}" fill="{col(v)}" stroke="{PAPER}" stroke-width="0.8"/>'
        nome = D['mun'][cod]['nome']
        if nome in labels:
            r = max(_rings(ft['geometry']), key=len); cx = sum(p[0] for p in r) / len(r); cy = sum(p[1] for p in r) / len(r)
            x, y = P((cx, cy))
            lab += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{INK}"/><text x="{x+5:.1f}" y="{y+3:.1f}" font-size="10" font-family="Inter" font-weight="600" fill="{INK}" paint-order="stroke" stroke="{PAPER}" stroke-width="3">{nome}</text>'
    edges = [min(vals)] + breaks + [max(vals)]
    leg = ''.join(f'<div style="display:flex;align-items:center;gap:6px;font-family:IBM Plex Mono;font-size:9.5px;margin-top:3px"><i style="width:14px;height:10px;display:inline-block;background:{RAMP[i+1] if not rev else RAMP[5-i]}"></i>{fmtv(edges[i])} – {fmtv(edges[i+1])}</div>' for i in range(5))
    return f'<div style="display:flex;gap:10px;align-items:flex-end"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{paths}{lab}</svg><div style="padding-bottom:6px"><p class="k" style="color:{GREY};margin-bottom:4px">{title}</p>{leg}</div></div>'

F = json.load(open('fiscal.json'))
MUN = D['mun']; UF = D['uf']
POP26 = sum(m['pop26'] for m in MUN.values()); POP22 = UF['Amapá']['pop22']
