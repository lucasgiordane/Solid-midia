#!/usr/bin/env python3
"""@lucasgiordane · 30/11/2026 · Modelo 5 RAIO-X, versão estática e clara (pedido do Lucas em 30/11: "só imagem fixa, sem fundo preto").
"O Fleury levava de 7 a 14 dias para calcular o custo de um projeto. Com um agente de IA, leva 2 minutos."
Uso: python3 -I gerar.py <saida> <solid26.css> <blobs> <fontes> png|medir [páginas, ex.: 1,4]
Fonte: Xataka Brasil, 07/11/2026, cobertura do Evolve Brasil 2026 (monday.com, São Paulo, 05/11/2026).
Números autodeclarados pelas empresas no evento do fornecedor (sem auditoria independente):
Grupo Fleury: 3 agentes, carteira de 300 projetos de expansão em 2026; cálculo de custo de projeto de 7 a 14 dias para ~2 min,
com uma pessoa revisando; mais de 400 projetos estimados e mais de mil horas economizadas no ano.
PicPay: relatórios de 5 dias para minutos. Solinftec: juntar dados de projetos de ~40 para 8 h por mês.
Contas de tempo = CONTA MINHA; dinheiro = EXEMPLO (o Fleury não divulgou valor)."""
import os, sys, base64, glob
from playwright.sync_api import sync_playwright
OUT, CSSF, BLOBS, FONTES, MODO = sys.argv[1:6]
SO = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
os.makedirs(OUT, exist_ok=True)

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
faces = []
for fam, pat, ws in [('Manrope', 'manrope/files/manrope-latin-{w}-normal.woff2', [500, 600, 700, 800]),
                     ('Inter', 'inter/files/inter-latin-{w}-normal.woff2', [400, 500, 600, 700]),
                     ('IBM Plex Mono', 'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', [400, 500, 600])]:
    for w in ws:
        faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(FONTES, pat.format(w=w)))}) format('woff2');}}")
AV = 'data:image/jpeg;base64,' + b64(glob.glob(os.path.join(BLOBS, 'a0000000000000000000000000000004.*'))[0])

# Paleta da caixa clara: areia (#EAE4D7) com blocos brancos, texto Solid Black, destaque dourado/bronze, "antes" em vermelho.
CSS = open(CSSF).read() + """
.pc .av{width:116px;height:116px;border:0}
.pc .nm b{font-size:44px;letter-spacing:-0.01em}
.pc .nm span{font-size:32px;color:#5B6070}
.pc .pg{top:110px}
.pc .tx{margin-top:24px;gap:22px;flex:1;justify-content:center}
.pc .tp{font-size:36px;line-height:1.36;color:#1E2025}
.pc .tp b{color:#101013}
.pc .tb{font-size:46px}
/* caixa com o mesmo tamanho e a mesma posição em todas as páginas (25/11), agora clara (30/11) */
.pc .mi{flex:none;height:660px;min-height:0;margin-top:24px;padding:0;background:#EAE4D7;color:#101013;border:2px solid #D6CDBA}
.fonte{position:absolute;left:26px;bottom:16px;right:26px;font-family:'IBM Plex Mono',monospace;font-size:16px;color:#5B6070}
.il-l{position:absolute;right:20px;top:18px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:16px;letter-spacing:.12em;color:#101013;background:#DDA94F;border-radius:4px;padding:4px 10px;z-index:5}
.wrap{position:absolute;inset:0;padding:44px 40px 58px;display:flex;flex-direction:column;justify-content:center;gap:20px}
.wh{background:#FFFFFF;border-radius:12px;box-shadow:0 2px 0 #D6CDBA}
/* capa */
.news{padding:20px 26px;display:flex;flex-direction:column;gap:8px;border-left:10px solid #DDA94F}
.news small{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:19px;color:#A6752D;letter-spacing:.05em}
.news b{font-family:Manrope,sans-serif;font-weight:800;font-size:30px;line-height:1.2}
.cmp{display:grid;grid-template-columns:1fr 90px 1fr;align-items:stretch}
.cmp .c{border-radius:14px;padding:20px 22px;display:flex;flex-direction:column;gap:6px;justify-content:center}
.cmp .c i{font-style:normal;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:19px;letter-spacing:.08em}
.cmp .c b{font-family:Manrope,sans-serif;font-weight:800;font-size:62px;line-height:1}
.cmp .c span{font-size:21px;line-height:1.25}
.cmp .r{background:#FFFFFF;border:4px solid #EF4444}
.cmp .r i,.cmp .r b{color:#B91C1C}
.cmp .g{background:#DDA94F}
.cmp .ar2{display:flex;align-items:center;justify-content:center;font-family:Manrope,sans-serif;font-weight:800;font-size:56px;color:#A6752D}
.chips{display:flex;gap:14px}
.chip{flex:1;padding:14px 18px;display:flex;flex-direction:column;gap:4px}
.chip b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:36px;color:#101013}
.chip span{font-size:19px;color:#3C4149;line-height:1.28}
/* fluxo */
.flow{display:flex;flex-direction:column;gap:0}
.nd{display:flex;align-items:center;gap:18px;padding:14px 20px}
.nd i{font-style:normal;flex:none;width:46px;height:46px;border-radius:50%;background:#DDA94F;color:#101013;display:flex;align-items:center;justify-content:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px}
.nd div{flex:1}
.nd b{display:block;font-family:Manrope,sans-serif;font-weight:800;font-size:26px;line-height:1.2}
.nd span{display:block;font-size:19px;color:#3C4149;margin-top:2px}
.nd .tm{flex:none;display:flex;flex-direction:column;align-items:flex-end;gap:4px}
.nd .tm s{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:19px;color:#B91C1C}
.nd .tm em{font-style:normal;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px;background:#DDA94F;color:#101013;border-radius:6px;padding:4px 10px}
.nd.hot{border:4px solid #DDA94F}
.ar{align-self:center;width:4px;height:20px;background:#A6752D;position:relative;margin:2px 0 12px}
.ar:after{content:'';position:absolute;left:-8px;bottom:-10px;border:10px solid transparent;border-top:12px solid #A6752D;border-bottom:0}
/* contas */
.eq{display:flex;align-items:center;gap:16px}
.eq .bx2{flex:1;padding:14px 20px;display:flex;flex-direction:column;gap:2px}
.eq .bx2 b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:44px;line-height:1.05}
.eq .bx2 span{font-size:20px;color:#3C4149}
.eq .bx2.g{background:#DDA94F;box-shadow:none}
.eq .bx2.g span{color:#101013}
.eq .op{flex:none;width:130px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px;color:#A6752D}
.cap{font-size:23px;line-height:1.32;color:#101013;background:#FFFFFF;border-left:8px solid #DDA94F;border-radius:10px;padding:14px 20px}
.cap b{color:#A6752D}
.mb{display:flex;flex-direction:column;gap:6px}
.mb .lb{display:flex;justify-content:space-between;align-items:baseline}
.mb .lb span{font-size:25px;color:#101013;text-transform:none;letter-spacing:normal;font-family:Inter,sans-serif}
.mb .lb b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:38px;color:#101013;text-transform:none;letter-spacing:normal}
.mb .tr{height:54px;border-radius:10px;background:#D6CDBA;overflow:hidden}
.mb .tr i{display:block;height:100%;border-radius:10px;background:#3C4149}
.mb.g .lb b{color:#A6752D}
.mb.g .tr i{background:#DDA94F}
/* equipe */
.vs{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{border-radius:12px;padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;border-top:8px solid #A6752D}
.card.g{background:#DDA94F;box-shadow:none;border-top-color:#101013}
.card i{font-style:normal;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:18px;color:#A6752D;letter-spacing:.06em}
.card.g i{color:#101013}
.card b{font-family:Manrope,sans-serif;font-weight:800;font-size:27px;line-height:1.2}
.card ul{margin:2px 0 0;padding-left:22px;font-size:22px;color:#1E2025;line-height:1.4}
.rows{display:flex;flex-direction:column;gap:10px}
.rowc{display:flex;align-items:center;gap:16px;padding:12px 18px}
.rowc b{flex:none;width:150px;font-family:Manrope,sans-serif;font-weight:800;font-size:24px}
.rowc span{flex:1;font-size:20px;color:#3C4149;line-height:1.25}
.rowc em{flex:none;font-style:normal;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:21px;color:#101013;background:#DDA94F;border-radius:6px;padding:4px 10px}
.rowc s{text-decoration:none;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:21px;color:#B91C1C}
.sub{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:18px;letter-spacing:.08em;color:#5B6070}
/* CTA */
.ctaw{padding:40px 40px 0}
.kw{display:flex;flex-direction:column;align-items:center;gap:6px;margin-bottom:8px}
.kwl{font-family:Inter,sans-serif;font-weight:600;font-size:22px;letter-spacing:.24em;color:#5B6070;text-transform:uppercase}
.tw{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:72px;color:#A6752D;letter-spacing:.02em}
.cm{margin-top:22px;display:flex;align-items:center;gap:16px;padding:14px 18px}
.cm img{width:52px;height:52px;border-radius:50%;object-fit:cover}
.cm div{display:flex;flex-direction:column;gap:2px;flex:1}
.cm b{font-family:Inter,sans-serif;font-weight:600;font-size:19px;color:#5B6070}
.cm span{font-size:24px;color:#101013}
.cm .ty{font-family:'IBM Plex Mono',monospace;font-weight:600;color:#A6752D;font-size:28px}
.cm em{font-style:normal;color:#EF4444;font-size:28px}
.cm.me{margin-top:12px;margin-left:60px}
.cm .avg{flex:none;width:52px;height:52px;border-radius:50%;background:#C9C1B0;display:block}
.dm{margin-top:14px;margin-left:60px;background:#DDA94F;border-radius:14px 14px 4px 14px;padding:14px 18px;display:flex;flex-direction:column;gap:4px}
.dm small{font-family:'IBM Plex Mono',monospace;font-size:15px;color:#101013}
.dm span{font-size:23px;color:#101013;line-height:1.35}
"""

def page(pg, tag, texto, media, rodape):
    tg = f'<span class="tg">{tag}</span>' if tag else ''
    return f'''<div class="pc">
<div class="au2"><img class="av" src="{AV}" alt=""><div class="nm"><b>Lucas Giordane</b><span>@lucasgiordane</span></div></div>
<span class="pg">{pg}</span>
<div class="tx">{tg}{texto}</div>
<div class="mi">{media}</div>
<div class="lg"><span>{rodape}</span><i>SOLID BUSINESS</i></div>
</div>'''
TP = lambda x: f'<p class="tp">{x}</p>'
TB = lambda x: f'<p class="tb">{x}</p>'
IL = '<span class="il-l">ILUSTRAÇÃO</span>'
EX = '<span class="il-l">EXEMPLO</span>'
CN = '<span class="il-l">CONTA MINHA</span>'
FX = '<span class="fonte">Fonte: Grupo Fleury no Evolve Brasil (05/11/2026), via Xataka Brasil · números da empresa</span>'
FX2 = '<span class="fonte">Fonte: empresas no Evolve Brasil (05/11/2026), via Xataka Brasil · números das empresas</span>'
PAGS = []

# 1 · capa
capa = ('<div class="wrap" style="gap:18px">'
        '<div class="wh news"><small>GRUPO FLEURY · EVOLVE BRASIL · 05/11/2026</small><b>Agente de IA calcula o custo de projetos de expansão</b></div>'
        '<div class="cmp"><div class="c r"><i>ANTES</i><b>7 a 14 dias</b><span>para o custo de um projeto</span></div>'
        '<div class="ar2">→</div>'
        '<div class="c g"><i>COM O AGENTE</i><b>~2 min</b><span>e uma pessoa revisa</span></div></div>'
        '<div class="chips"><div class="wh chip"><b>3</b><span>agentes de IA</span></div>'
        '<div class="wh chip"><b>300</b><span>projetos de expansão em 2026</span></div>'
        '<div class="wh chip"><b>+1.000 h</b><span>economizadas no ano</span></div></div></div>')
PAGS.append(page('1/6', 'RAIO-X', TB('O Fleury levava de 7 a 14 dias para calcular o custo de um projeto. <em>Hoje leva 2 minutos.</em>') + TP('Com um agente de IA. O que isso devolveu ↓'), capa + FX, 'Arraste →'))

# 2 · onde o agente entrou (fluxo ilustrativo)
nodes = [('1', 'Chega um projeto novo', 'da carteira de expansão', None, False),
         ('2', 'Calcular o custo', 'era aqui que o tempo ia embora', ('antes: 7 a 14 dias', 'agora: ~2 min'), True),
         ('3', 'Uma pessoa revisa', 'confere e ajusta a estimativa', None, False),
         ('4', 'A diretoria decide', 'com o número na mão mais cedo', None, False)]
fl = ''
for k, (n, b, s, tm, hot) in enumerate(nodes):
    t = f'<div class="tm"><s>{tm[0]}</s><em>{tm[1]}</em></div>' if tm else ''
    fl += f'<div class="wh nd {"hot" if hot else ""}"><i>{n}</i><div><b>{b}</b><span>{s}</span></div>{t}</div>'
    if k < len(nodes) - 1: fl += '<span class="ar"></span>'
p2 = f'<div class="wrap" style="padding-top:60px"><div class="flow">{fl}</div></div>'
PAGS.append(page('2/6', None, TB('1. O agente entrou num ponto só: <em>o cálculo de custo de cada projeto.</em>') + TP('São 3 agentes para uma carteira de 300 projetos.'), IL + p2 + FX, 'Arraste →'))

# 3 · tempo (conta minha)
rows = [('1.000 h', 'economizadas no ano (o Fleury diz "mais de")', '', '÷ 8 h por dia'),
        ('125', 'dias de trabalho', '', '÷ 22 dias por mês'),
        ('~5,7 meses', 'de trabalho de uma pessoa', 'g', None)]
eq = ''.join(f'<div class="eq"><div class="wh bx2 {c}"><b>{n}</b><span>{t}</span></div><span class="op">{op or ""}</span></div>' for n, t, c, op in rows)
p3 = (f'<div class="wrap" style="gap:16px;padding-top:60px">{eq}'
      '<p class="cap">E mais de <b>400 projetos estimados</b> no ano. O custo sai na hora, não na semana seguinte.</p></div>')
PAGS.append(page('3/6', None, TB('2. Tempo: mais de mil horas no ano. <em>Quase 6 meses de uma pessoa.</em>') + TP('Conta minha com os números do Fleury.'), CN + p3 + FX, 'Arraste →'))

# 4 · dinheiro (exemplo)
vs = [('Hora a R$ 40', 'R$ 40 mil', 33), ('Hora a R$ 80', 'R$ 80 mil', 67), ('Hora a R$ 120', 'R$ 120 mil', 100)]
mbs = ''.join(f'<div class="mb {"g" if k == 2 else ""}"><div class="lb"><span>{a}</span><b>{b}</b></div><div class="tr"><i style="width:{w}%"></i></div></div>' for k, (a, b, w) in enumerate(vs))
p4 = (f'<div class="wrap" style="gap:20px;padding-top:60px">{mbs}'
      '<p class="cap">A conta para a sua empresa: <b>horas economizadas × custo da hora de quem fazia.</b> E o ganho maior pode ser decidir antes.</p></div>')
PAGS.append(page('4/6', None, TB('3. Dinheiro: o Fleury não divulgou. <em>Fiz com custo de exemplo.</em>') + TP('1.000 horas × o custo da hora de quem fazia.'), EX + p4, 'Arraste →'))

# 5 · equipe + outros casos do mesmo evento
p5 = ('<div class="wrap" style="gap:18px;padding-top:62px"><div class="vs">'
      '<div class="wh card"><i>O AGENTE FAZ</i><b>O trabalho braçal</b><ul><li>junta os dados</li><li>faz a conta</li><li>monta a estimativa</li></ul></div>'
      '<div class="card g"><i>A PESSOA FAZ</i><b>O que exige critério</b><ul><li>revisa</li><li>ajusta</li><li>decide</li></ul></div></div>'
      '<span class="sub">NO MESMO EVENTO</span><div class="rows">'
      '<div class="wh rowc"><b>PicPay</b><span>relatórios</span><s>5 dias</s><em>minutos</em></div>'
      '<div class="wh rowc"><b>Solinftec</b><span>juntar dados de projetos</span><s>40 h/mês</s><em>8 h/mês</em></div></div></div>')
PAGS.append(page('5/6', None, TB('4. Equipe: o Fleury não falou em corte. <em>Falou em uma pessoa revisando.</em>') + TP('A divisão do trabalho fica assim:'), IL + p5 + FX2, 'Arraste: falta uma pergunta →'))

# 6 · CTA
cm = (f'<div class="ctaw"><div class="kw"><span class="kwl">comente</span><b class="tw">DIAGNÓSTICO</b></div>'
      f'<div class="wh cm"><i class="avg"></i><div><b>seguidor</b><span class="ty">DIAGNÓSTICO</span></div><em>♥</em></div>'
      f'<div class="wh cm me"><img src="{AV}" alt=""><div><b>lucasgiordane</b><span>Te chamei no direct! 📩</span></div></div>'
      f'<div class="dm"><small>direct · lucasgiordane</small><span>Oi! Me conta: qual é o seu negócio e o que mais trava hoje?</span></div></div>')
PAGS.append(page('6/6', 'SUA VEZ', TB('Que orçamento na sua empresa leva dias <em>só para juntar os números?</em>') + TP('<b>Comenta DIAGNÓSTICO</b> que eu te chamo no direct e a gente olha o seu caso. E salva para não perder.'), cm, 'Comenta DIAGNÓSTICO ↓'))

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pgw = br.new_page(viewport={'width': 1080, 'height': 1350})
    for i, body in enumerate(PAGS, 1):
        if SO and i not in SO: continue
        pgw.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{"".join(faces)}{CSS}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}</style></head><body>{body}</body></html>')
        pgw.evaluate('document.fonts.ready')
        if MODO == 'medir':
            print(i, pgw.evaluate("[document.querySelector('.mi').offsetHeight, Math.round(document.querySelector('.tx').getBoundingClientRect().bottom), Math.round(document.querySelector('.wrap')?.scrollHeight||0)]"))
            continue
        pgw.screenshot(path=os.path.join(OUT, f'slide-{i:02d}.png'))
    br.close()
print('ok')
