#!/usr/bin/env python3
"""@lucasgiordane · 03/12/2026 · Modelo 4 FAZ A CONTA: "BMG: IA nas reclamações das redes, 12,2 mil horas".
Uso: python3 -I gerar.py <saida> <solid26.css> <blobs> <fontes> png|mp4|medir [páginas, ex.: 1,4]
Fonte: Mobile Time, 26/11/2026 (Karina Merli): 12,2 mil h economizadas (set/2025 a out/2026); ~70% menos respostas manuais/mês;
resposta humana de 1 h para 24 min (Gabriella Croce, BMG, Mobimeeting Finance + ID 2026); CSAT médio 92% no ano. Fornecedor: Elife.
Tempo em pessoas = CONTA MINHA; dinheiro = EXEMPLO (o BMG não divulgou)."""
import os, sys, base64, glob, subprocess, shutil
from playwright.sync_api import sync_playwright
OUT, CSSF, BLOBS, FONTES, MODO = sys.argv[1:6]
SO = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
os.makedirs(OUT, exist_ok=True)
FPS = 30

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
faces = []
for fam, pat, ws in [('Manrope', 'manrope/files/manrope-latin-{w}-normal.woff2', [500, 600, 700, 800]),
                     ('Inter', 'inter/files/inter-latin-{w}-normal.woff2', [400, 500, 600, 700]),
                     ('IBM Plex Mono', 'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', [400, 500, 600])]:
    for w in ws:
        faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(FONTES, pat.format(w=w)))}) format('woff2');}}")
AV = 'data:image/jpeg;base64,' + b64(glob.glob(os.path.join(BLOBS, 'a0000000000000000000000000000004.*'))[0])

CSS = open(CSSF).read() + """
.pc .av{width:116px;height:116px;border:0}
.pc .nm b{font-size:44px;letter-spacing:-0.01em}
.pc .nm span{font-size:32px;color:#5B6070}
.pc .pg{top:110px}
.pc .tx{margin-top:24px;gap:22px;flex:1;justify-content:center}
.pc .tp{font-size:36px;line-height:1.36;color:#1E2025}
.pc .tp b{color:#101013}
.pc .tb{font-size:46px}
/* caixa do vídeo com o mesmo tamanho e a mesma posição em todas as páginas (decisão do Lucas em 25/11/2026) */
.pc .mi{flex:none;height:660px;min-height:0;margin-top:24px;padding:0}
.fonte{position:absolute;left:26px;bottom:18px;font-family:'IBM Plex Mono',monospace;font-size:16px;color:#A5A8AE}
.il-l{position:absolute;right:20px;top:18px;font-family:'IBM Plex Mono',monospace;font-size:16px;letter-spacing:.12em;color:#101013;background:#DDA94F;border-radius:4px;padding:4px 10px}
.wrap{position:absolute;inset:0;padding:44px 44px 56px;display:flex;flex-direction:column;justify-content:center;gap:22px}
/* capa: cartão da notícia */
.news{background:#F4F1EA;color:#101013;border-radius:14px;padding:24px 28px;display:flex;flex-direction:column;gap:10px;border-left:10px solid #DDA94F}
.news small{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:19px;color:#A6752D;letter-spacing:.05em}
.news b{font-family:Manrope,sans-serif;font-weight:800;font-size:33px;line-height:1.2}
.news span{font-size:21px;color:#3C4149;line-height:1.3}
.bign{display:flex;align-items:center;gap:26px;padding:4px 4px 0}
.bign b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:108px;color:#DDA94F;line-height:1}
.bign span{font-size:25px;line-height:1.3;color:#F5F5F5}
.bign span em{font-style:normal;color:#DDA94F;font-weight:600}
/* linha do tempo */
.tl{display:flex;flex-direction:column;gap:18px;position:relative}
.tl .lnv{position:absolute;left:35px;top:30px;bottom:30px;width:4px;background:#A6752D;transform-origin:top center}
.ev{display:flex;gap:22px;align-items:center;position:relative}
.ev .dt{flex:none;width:74px;height:74px;border-radius:50%;background:#1E2025;border:4px solid #DDA94F;display:flex;align-items:center;justify-content:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;color:#DDA94F;box-sizing:border-box}
.ev .dt.ok{background:#DDA94F;color:#101013}
.ev .cd{flex:1;background:#F4F1EA;border-radius:12px;padding:14px 20px;color:#101013}
.ev .cd b{display:block;font-family:Manrope,sans-serif;font-weight:800;font-size:27px}
.ev .cd span{display:block;font-size:20px;color:#3C4149;margin-top:4px;line-height:1.3}
.cnt{align-self:flex-start;margin-left:96px;background:#DDA94F;color:#101013;border-radius:10px;padding:10px 18px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:24px}
/* barras */
.br .lb{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:12px}
.br .lb span{font-size:26px;color:#F5F5F5}
.br .lb b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:42px;color:#F4F1EA}
.br .tr{height:66px;border-radius:10px;background:#2A2D33;overflow:hidden}
.br .tr i{display:block;height:100%;border-radius:10px;background:#F4F1EA;transform-origin:left center}
.br.g .lb b{color:#DDA94F}
.br.g .tr i{background:#DDA94F}
.chips{display:flex;gap:14px}
.chip{flex:1;background:#F4F1EA;color:#101013;border-radius:12px;padding:16px 18px;display:flex;flex-direction:column;gap:4px}
.chip b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:36px;color:#101013}
.chip span{font-size:19px;color:#3C4149;line-height:1.3}
.chip.g{background:#DDA94F}
.chip.g span{color:#101013}
/* cartões do que muda */
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{background:#F4F1EA;color:#101013;border-radius:12px;padding:20px 20px 22px;display:flex;flex-direction:column;gap:10px;border-top:8px solid #DDA94F}
.card i{font-style:normal;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:18px;color:#A6752D;letter-spacing:.06em}
.card b{font-family:Manrope,sans-serif;font-weight:800;font-size:26px;line-height:1.22}
.card span{font-size:19px;color:#3C4149;line-height:1.3}
/* checklist do seu negócio */
.q{display:flex;gap:18px;align-items:center;background:#F4F1EA;color:#101013;border-radius:12px;padding:15px 20px}
.q .bx i{font-style:normal}
.q .bx{flex:none;width:44px;height:44px;border-radius:8px;border:4px solid #101013;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font-family:Manrope,sans-serif;font-weight:800;font-size:30px;color:#EF4444;line-height:1}
.q b{display:block;font-family:Manrope,sans-serif;font-weight:800;font-size:26px;line-height:1.22}
.q div{line-height:1.2}
.q span{display:block;font-size:19px;color:#3C4149;margin-top:2px}
.cap{font-size:24px;line-height:1.32;color:#F5F5F5;background:#2A2416;border:1px solid #A6752D;border-radius:12px;padding:16px 20px}
.cap b{color:#DDA94F}
/* CTA */
.ctaw{padding:36px 40px 0}
.kw{display:flex;flex-direction:column;align-items:center;gap:6px;margin-bottom:8px}
.kwl{font-family:Inter,sans-serif;font-weight:600;font-size:22px;letter-spacing:.24em;color:#A5A8AE;text-transform:uppercase}
.tw{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:72px;color:#DDA94F;letter-spacing:.02em;white-space:nowrap;overflow:hidden;border-right:5px solid #DDA94F;animation:type 1.1s .7s steps(11) both, caret .6s 1.8s 3 both}
@keyframes type{from{width:0}to{width:11.6ch}}
@keyframes caret{50%{border-color:transparent}}
.cm{margin-top:22px;display:flex;align-items:center;gap:16px;background:#1E2025;border:1px solid #3C4149;border-radius:14px;padding:14px 18px}
.cm img{width:52px;height:52px;border-radius:50%;object-fit:cover}
.cm div{display:flex;flex-direction:column;gap:2px;flex:1}
.cm b{font-family:Inter,sans-serif;font-weight:600;font-size:19px;color:#A5A8AE}
.cm span{font-size:24px;color:#F5F5F5}
.cm .ty{font-family:'IBM Plex Mono',monospace;font-weight:600;color:#DDA94F;font-size:28px}
.cm em{font-style:normal;color:#EF4444;font-size:28px}
.cm.me{margin-top:12px;margin-left:60px}
.cm .avg{flex:none;width:52px;height:52px;border-radius:50%;background:#3C4149;display:block}
.dm{margin-top:14px;margin-left:60px;background:#2A2416;border:1px solid #A6752D;border-radius:14px 14px 4px 14px;padding:14px 18px;display:flex;flex-direction:column;gap:4px}
.dm small{font-family:'IBM Plex Mono',monospace;font-size:15px;color:#DDA94F}
.dm span{font-size:23px;color:#F5F5F5;line-height:1.35}
@keyframes inL{from{opacity:0;transform:translateX(-50px)}to{opacity:1;transform:none}}
@keyframes inR{from{opacity:0;transform:translateX(50px)}to{opacity:1;transform:none}}
@keyframes inUp{from{opacity:0;transform:translateY(36px)}to{opacity:1;transform:none}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes growY{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{opacity:1;transform:scale(1.08)}100%{opacity:1;transform:scale(1)}}
"""
def A(name, dur, delay, ease='cubic-bezier(.2,.8,.2,1)'):
    return f'style="animation:{name} {dur}s {delay}s both {ease}"'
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
IL = '<span class="il-l" style="z-index:5">ILUSTRAÇÃO</span>'

CSS += """
.flow{display:flex;flex-direction:column;align-items:stretch;gap:0}
.nd{display:flex;align-items:center;gap:18px;background:#F4F1EA;color:#101013;border-radius:12px;padding:14px 20px}
.nd i{font-style:normal;flex:none;width:46px;height:46px;border-radius:50%;background:#101013;color:#DDA94F;display:flex;align-items:center;justify-content:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px}
.nd b{font-family:Manrope,sans-serif;font-weight:800;font-size:26px;line-height:1.2}
.nd.red{background:#FDECEC;border:4px solid #EF4444}
.nd.red i{background:#EF4444;color:#F5F5F5}
.ar{align-self:center;width:4px;height:26px;background:#DDA94F;position:relative;margin:4px 0 10px}
.ar:after{content:'';position:absolute;left:-8px;bottom:-10px;border:10px solid transparent;border-top:12px solid #DDA94F;border-bottom:0}
.brk{align-self:flex-end;margin-top:10px;background:#EF4444;color:#F5F5F5;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.08em;border-radius:6px;padding:6px 12px}
.ph{display:flex;justify-content:center;gap:26px}
.ph span{width:120px;height:206px;border-radius:18px;border:5px solid #5B6070;box-sizing:border-box;position:relative;display:block}
.ph span:after{content:'';position:absolute;left:38px;right:38px;bottom:12px;height:5px;border-radius:3px;background:#5B6070}
.ph span.on{border-color:#DDA94F;background:#2A2416}
.ph span.on:after{background:#DDA94F}
.ph span.on b{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);font-family:Manrope,sans-serif;font-weight:800;font-size:20px;line-height:1.2;color:#DDA94F;text-align:center}
.ring{position:absolute;inset:-14px;border-radius:26px;border:4px solid #DDA94F;opacity:0}
@keyframes ring{0%{opacity:.9;transform:scale(.9)}100%{opacity:0;transform:scale(1.25)}}
.hr{position:relative;height:84px;border-radius:10px;background:#2A2D33}
.hr .s{position:absolute;top:0;bottom:0;border-radius:10px;transform-origin:left center}
.ticks{display:flex;justify-content:space-between;font-family:'IBM Plex Mono',monospace;font-size:22px;color:#A5A8AE;margin-top:10px}
.lgd{display:flex;gap:16px;flex-wrap:wrap}
.lgd span{display:flex;align-items:center;gap:10px;font-size:22px;color:#F5F5F5}
.lgd span i{width:26px;height:26px;border-radius:6px;display:block}
"""
CSS += """
.alvos{display:flex;gap:14px}
.alv{flex:1;height:150px;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;box-sizing:border-box}
.alv b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.04em}
.alv span{font-family:Manrope,sans-serif;font-weight:800;font-size:44px;line-height:1}
.alv.x{background:#FDECEC;border:4px solid #EF4444;color:#101013}
.alv.x span{color:#EF4444}
.alv.ok{background:#F4F1EA;border:4px solid #DDA94F;color:#101013}
.alv.ok span{color:#A6752D}
.chip.rw{flex-direction:row;align-items:center;gap:26px;padding:20px 26px}
.chip.rw b{flex:none;width:190px;font-family:Manrope,sans-serif;font-weight:800}
.chip.rw span{font-size:27px;color:#1E2025;line-height:1.25}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.vs .card ul{margin:4px 0 0;padding-left:22px;font-size:21px;color:#1E2025;line-height:1.35}
.vs .card.dk{background:#2A2416;border:1px solid #A6752D;border-top:8px solid #DDA94F;color:#F5F5F5}
.vs .card.dk i{color:#DDA94F}
.vs .card.dk ul{color:#F5F5F5}
"""
CSS += """
.kpis{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.kpi{background:#F4F1EA;color:#101013;border-radius:12px;padding:16px 20px;display:flex;flex-direction:column;gap:4px}
.kpi b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:52px;line-height:1;color:#101013}
.kpi span{font-size:21px;color:#3C4149;line-height:1.25}
.kpi.g{background:#DDA94F}
.kpi.g span{color:#101013}
.tags{display:flex;flex-wrap:wrap;gap:10px}
.tags span{background:#1E2025;border:1px solid #A6752D;color:#F5F5F5;border-radius:999px;padding:8px 16px;font-size:21px}
.eq{display:flex;align-items:center;gap:16px}
.eq .bx2{flex:1;background:#F4F1EA;color:#101013;border-radius:12px;padding:14px 18px;display:flex;flex-direction:column;gap:2px}
.eq .bx2 b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:44px;line-height:1.05}
.eq .bx2 span{font-size:20px;color:#3C4149}
.eq .bx2.g{background:#DDA94F}
.eq .bx2.g span{color:#101013}
.eq .op{flex:none;width:120px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px;color:#DDA94F}
.mb{display:flex;flex-direction:column;gap:6px}
.mb .lb{display:flex;justify-content:space-between;align-items:baseline}
.mb .lb span{font-size:24px;color:#F5F5F5}
.mb .lb b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:38px;color:#F4F1EA}
.mb .tr{height:54px;border-radius:10px;background:#2A2D33;overflow:hidden}
.mb .tr i{display:block;height:100%;border-radius:10px;background:#F4F1EA;transform-origin:left center}
.mb.g .lb b{color:#DDA94F}
.mb.g .tr i{background:#DDA94F}
.vs .card .pz{margin-top:6px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:24px;border-radius:8px;padding:8px 12px;align-self:flex-start}
.vs .card .pz.r{background:#FDECEC;color:#B91C1C;border:3px solid #EF4444}
.vs .card .pz.o{background:#DDA94F;color:#101013}
"""
EX = '<span class="il-l" style="z-index:5">EXEMPLO</span>'
CN = '<span class="il-l" style="z-index:5">CONTA MINHA</span>'
CSS += """
.kpi{text-align:left;align-items:flex-start;padding:14px 20px}
.kpi b{font-size:46px;white-space:nowrap}
.kpi span{font-family:Inter,sans-serif;font-size:20px}
.eq .op{width:170px;font-size:20px;line-height:1.35}
.flow .nd{padding:12px 20px}
"""
FM = '<span class="fonte">Fonte: Mobile Time · 26/11/2026 (números do BMG e da Elife)</span>'
PAGS = []
# 1 · capa
ks = [('12,2 mil h', 'de trabalho humano economizadas (set/25 a out/26)', 'g'), ('~70%', 'menos respostas manuais por mês', ''),
      ('1h → 24min', 'tempo médio da resposta humana', ''), ('92%', 'de satisfação (CSAT) média no ano', 'g')]
kp = ''.join(f'<div class="kpi {c}" {A("pop", .5, 1.3 + .55 * i)}><b>{n}</b><span>{t}</span></div>' for i, (n, t, c) in enumerate(ks))
capa = (f'<div class="wrap" style="padding-top:40px;padding-bottom:64px;gap:16px">'
        f'<div class="news" {A("inL", .6, .3)}><small>BANCO BMG · MOBILE TIME · 26/11/2026</small><b>IA reduz mais de 12 mil horas de trabalho humano no BMG</b><span>Agente responde reclamação nas redes sociais em segundos.</span></div>'
        f'<div class="kpis">{kp}</div></div>')
PAGS.append((6.0, page('1/6', 'FAZ A CONTA', TB('O BMG pôs IA para responder reclamação nas redes. <em>Economizou 12 mil horas de gente.</em>') + TP('Fiz a conta do que isso devolveu ↓'), capa + FM, 'Arraste →')))
# 2 · como funciona
nds = [('1', 'Cliente reclama em público nas redes', ''), ('2', 'IA responde em segundos e pede detalhes', ''),
       ('3', 'No Instagram, chama o cliente no Direct', ''), ('4', 'Não resolveu? Passa para um especialista', '')]
fl = ''
for i, (n, t, c) in enumerate(nds):
    fl += f'<div class="nd {c}" {A("inL", .5, .4 + 1.0 * i)}><i>{n}</i><b>{t}</b></div>'
    if i < 3: fl += f'<span class="ar" {A("fade", .3, .9 + 1.0 * i)}></span>'
p2 = (f'<div class="wrap" style="gap:16px;padding-top:70px"><div class="flow">{fl}</div>'
      f'<p class="cap" {A("inUp", .5, 4.4)}>Para a equipe sobra o nível 2: <b>análise de conta e protocolo interno.</b></p></div>')
PAGS.append((6.5, page('2/6', None, TB('1. A IA responde na hora. <em>Gente só entra no caso difícil.</em>') + TP('O caminho de uma reclamação, segundo a reportagem:'), IL + p2 + FM, 'Arraste →')))
# 3 · tempo (CONTA MINHA)
rows = [('12.200 h', 'economizadas', '', '÷ 14 meses'), ('871 h', 'por mês', '', '÷ 176 h (8 h × 22 dias)'), ('~5 pessoas', 'em tempo integral, todo mês', 'g', None)]
eq = ''
for i, (n, t, c, op) in enumerate(rows):
    eq += f'<div class="eq" {A("inL", .5, .4 + 1.0 * i)}><div class="bx2 {c}"><b>{n}</b><span>{t}</span></div><span class="op">{op or ""}</span></div>'
p3 = (f'<div class="wrap" style="gap:16px;padding-top:58px">{eq}'
      f'<p class="cap" {A("inUp", .5, 3.4)}>O BMG não disse o tamanho da equipe <b>nem falou em corte.</b> As pessoas ficaram com os casos complexos.</p></div>')
PAGS.append((6.0, page('3/6', None, TB('2. Tempo: 12,2 mil horas em 14 meses. <em>Quase 5 pessoas só respondendo reclamação.</em>') + TP('Conta minha com os números do BMG.'), CN + p3 + FM, 'Arraste →')))
# 4 · velocidade
p4 = (f'<div class="wrap" style="gap:20px;padding-top:58px">'
      f'<div class="mb"><div class="lb"><span>Resposta humana, antes</span><b>1 hora</b></div><div class="tr"><i style="width:100%;animation:grow 1s .4s both cubic-bezier(.2,.8,.2,1)"></i></div></div>'
      f'<div class="mb g"><div class="lb"><span>Resposta humana, agora</span><b>24 min</b></div><div class="tr"><i style="width:40%;animation:grow .8s 1.4s both cubic-bezier(.2,.8,.2,1)"></i></div></div>'
      f'<div class="chips" {A("inUp", .5, 2.5)}><div class="chip g"><b>segundos</b><span>primeira resposta da IA</span></div><div class="chip"><b>~70%</b><span>menos respostas manuais por mês</span></div></div>'
      f'<p class="cap" {A("inUp", .5, 3.5)}>Segundo o BMG, responder rápido <b>evita que a reclamação vá para a ouvidoria ou o Banco Central.</b></p></div>')
PAGS.append((6.0, page('4/6', None, TB('3. Velocidade: a pessoa passou a responder <em>2,5 vezes mais rápido.</em>') + TP('De 1 hora para 24 minutos (2,5×, conta minha). E a IA abre em segundos.'), p4 + FM, 'Arraste →')))
# 5 · dinheiro (EXEMPLO)
vs = [('Hora a R$ 30', 'R$ 366 mil', 30), ('Hora a R$ 60', 'R$ 732 mil', 60), ('Hora a R$ 100', 'R$ 1,22 mi', 100)]
mbs = ''.join(f'<div class="mb {"g" if k == 2 else ""}"><div class="lb"><span>{a}</span><b>{b}</b></div><div class="tr"><i style="width:{w}%;animation:grow 1s {.5 + .9 * k}s both cubic-bezier(.2,.8,.2,1)"></i></div></div>' for k, (a, b, w) in enumerate(vs))
p5 = (f'<div class="wrap" style="gap:20px;padding-top:60px">{mbs}'
      f'<p class="cap" {A("inUp", .5, 3.4)}>A conta para a sua empresa: <b>horas respondendo a mesma coisa × custo da hora.</b></p></div>')
PAGS.append((6.0, page('5/6', None, TB('4. Dinheiro: o BMG não divulgou. <em>Fiz com custo de exemplo.</em>') + TP('12,2 mil horas × custo da hora de quem respondia.'), EX + p5, 'Arraste: falta uma pergunta →')))
# 6 · CTA
cm = (f'<div class="ctaw"><div class="kw" {A("pop", .6, .4)}><span class="kwl">comente</span><b class="tw">DIAGNÓSTICO</b></div>'
      f'<div class="cm" {A("inUp", .6, 2.0)}><i class="avg"></i><div><b>seguidor</b><span class="ty">DIAGNÓSTICO</span></div><em {A("pop", .4, 2.6)}>♥</em></div>'
      f'<div class="cm me" {A("inUp", .6, 3.1)}><img src="{AV}" alt=""><div><b>lucasgiordane</b><span>Te chamei no direct! 📩</span></div></div>'
      f'<div class="dm" {A("inUp", .6, 4.2)}><small>direct · lucasgiordane</small><span>Oi! Me conta: qual é o seu negócio e o que mais trava hoje?</span></div></div>')
PAGS.append((7.0, page('6/6', 'SUA VEZ', TB('Quanto tempo a sua equipe gasta respondendo <em>a mesma reclamação?</em>') + TP('<b>Comenta DIAGNÓSTICO</b> que eu te chamo no direct e a gente olha o seu caso. E salva para não perder.'),
                       cm, 'Comenta DIAGNÓSTICO ↓')))

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pgw = br.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (dur, body) in enumerate(PAGS, 1):
        if SO and i not in SO: continue
        pgw.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{"".join(faces)}{CSS}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}</style></head><body>{body}</body></html>')
        pgw.evaluate('document.fonts.ready')
        if MODO == 'medir':
            print(i, pgw.evaluate("[document.querySelector('.mi').offsetHeight, Math.round(document.querySelector('.tx').getBoundingClientRect().bottom)]"))
            continue
        if MODO == 'png':
            pgw.evaluate(f'document.getAnimations().forEach(a => {{ a.pause(); a.currentTime = {dur * 1000 - 1}; }})')
            pgw.screenshot(path=os.path.join(OUT, f'slide-{i:02d}.png'))
            continue
        fr = os.path.join(OUT, f'f{i}'); shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
        n = int(FPS * dur)
        for f in range(n):
            # capa: na página 1 o primeiro quadro é a página pronta, para o Instagram usar como capa no perfil
            t = dur * 1000 - 1 if (i == 1 and f == 0) else f * 1000 / FPS
            pgw.evaluate(f'document.getAnimations().forEach(a => {{ a.pause(); a.currentTime = {t}; }})')
            pgw.screenshot(path=os.path.join(fr, f'{f:04d}.png'))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(fr, '%04d.png'),
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', os.path.join(OUT, f'slide-{i:02d}.mp4')], check=True)
        shutil.rmtree(fr)
    br.close()
print('ok')
