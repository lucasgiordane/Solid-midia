#!/usr/bin/env python3
"""@lucasgiordane · 05/12/2026 · Modelo 5 RAIO-X: "A IA achou falhas no cadeado da internet (alerta da NSA)".
Uso: python3 -I gerar.py <saida> <solid26.css> <blobs> <fontes> png|mp4 [páginas, ex.: 1,4]
Uso também: modo medir (altura da caixa e fim do texto de cada página).
Fontes: Reuters (Raphael Satter), 02/12/2026, atualizada 03/12, via Spokesman-Review (alerta da NSA, declaração conjunta, 6 empresas,
ações); SpaceMoney, 04/12/2026 (bitcoin: CoinMetrics, Glassnode, Coinglass); guia da NSA "Immediate Actions to Push Toward Post-Quantum", via Nacionale."""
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
.emp{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.emp span{background:#F4F1EA;color:#101013;border-radius:10px;padding:14px 8px;text-align:center;font-family:Manrope,sans-serif;font-weight:800;font-size:25px}
.emp span.n{background:#DDA94F}
.lk{display:flex;align-items:center;justify-content:space-between;gap:10px}
.lk .bx2{flex:1;background:#F4F1EA;color:#101013;border-radius:12px;padding:16px 10px;text-align:center;display:flex;flex-direction:column;gap:6px;min-height:118px;justify-content:center}
.lk .bx2 b{font-family:Manrope,sans-serif;font-weight:800;font-size:25px;line-height:1.15}
.lk .bx2 span{font-family:'IBM Plex Mono',monospace;font-size:17px;color:#3C4149;line-height:1.25}
.lk .bx2.dk{background:#2A2416;border:3px solid #DDA94F;color:#F5F5F5}
.lk .bx2.dk b{color:#DDA94F}
.lk .bx2.dk span{color:#F4F1EA}
.lk .ah{flex:none;font-size:34px;color:#DDA94F;font-weight:800}
.scr{font-family:'IBM Plex Mono',monospace;font-size:22px;color:#DDA94F;letter-spacing:.05em;text-align:center;background:#1E2025;border:1px dashed #A6752D;border-radius:10px;padding:10px}
.risk{display:flex;gap:16px;align-items:center;background:#FDECEC;border:4px solid #EF4444;border-radius:12px;padding:14px 20px;color:#101013}
.risk i{font-style:normal;flex:none;width:46px;height:46px;border-radius:50%;background:#EF4444;color:#F5F5F5;display:flex;align-items:center;justify-content:center;font-family:Manrope,sans-serif;font-weight:800;font-size:28px}
.risk b{font-family:Manrope,sans-serif;font-weight:800;font-size:25px;line-height:1.2}
.risk span{display:block;font-size:19px;color:#3C4149;margin-top:3px}
.cols{display:flex;align-items:flex-end;gap:30px;justify-content:center;height:340px;padding:0 10px}
.col{display:flex;flex-direction:column;align-items:center;gap:10px;width:270px}
.col b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:32px;color:#F4F1EA;white-space:nowrap}
.col i{display:block;width:150px;border-radius:10px 10px 0 0;background:#F4F1EA;transform-origin:bottom center}
.col span{font-size:21px;color:#A5A8AE;text-align:center;line-height:1.25}
.col.g b{color:#DDA94F}
.col.g i{background:#DDA94F}
.dlt{align-self:center;margin-bottom:40px;white-space:nowrap;background:#EF4444;color:#F5F5F5;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:30px;border-radius:10px;padding:8px 16px}
"""
CSS += """
.dos{position:relative;background:#F4F1EA;border-radius:14px;padding:22px 28px;display:flex;flex-direction:column;gap:14px;border-left:10px solid #DDA94F}
.rd{display:flex;flex-direction:column;gap:6px}
.rd small{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:19px;color:#A6752D;letter-spacing:.06em}
.rd i{display:block;height:34px;background:#101013;border-radius:4px}
.stp{position:absolute;right:26px;top:50%;transform:translateY(-50%) rotate(-8deg);border:5px solid #EF4444;color:#EF4444;background:#F4F1EA;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:30px;letter-spacing:.08em;padding:8px 16px;border-radius:8px}
.emp span{font-size:22px;padding:11px 6px}
"""
DIC = '<span class="il-l" style="z-index:5">CHECKLIST</span>'
FRT = '<span class="fonte">Fonte: Reuters · 02/12/2026</span>'
PAGS = []
# 1 · capa (gancho refeito em 05/12: curiosidade, pedido do Lucas)
emp = ''.join(f'<span {A("pop", .4, 3.0 + .2 * k)}>{e}</span>' for k, e in enumerate(['OpenAI', 'Anthropic', 'Apple', 'Google', 'Oracle', 'Cloudflare']))
red = [('O QUE A IA ACHOU', 300), ('QUEM DESCOBRIU', 240), ('QUAL CADEADO TEM A FALHA', 200)]
rl = ''.join(f'<div class="rd" {A("inL", .45, .4 + .45 * k)}><small>{t}</small><i style="width:{w}px"></i></div>' for k, (t, w) in enumerate(red))
capa = (f'<div class="wrap" style="padding-top:56px;gap:18px">'
        f'<div class="dos">{rl}<span class="stp" {A("pop", .5, 1.9)}>NÃO REVELADO</span></div>'
        f'<p class="cap" {A("inUp", .5, 2.5)}>O que se sabe: <b>a NSA mandou acelerar a troca.</b> E estas 6 apoiaram:</p>'
        f'<div class="emp">{emp}</div></div>')
PAGS.append((6.0, page('1/6', 'RAIO-X', TB('Uma IA descobriu algo tão sério que a NSA mandou correr. <em>E ninguém pode contar o que é.</em>') + TP('Tem a ver com o que protege o seu Pix ↓'), capa + FRT, 'Arraste →')))
# 2 · linha do tempo
evs = [('30/11', '', 'Anthropic anuncia uma descoberta', 'Possível impacto na criptografia nova; ela diz que o efeito prático é pequeno.'),
       ('02/12', '', 'NSA: "acelerem a troca"', 'OpenAI, Anthropic, Apple, Google, Oracle e Cloudflare apoiam.'),
       ('03/12', '', 'Bitcoin: maior dia de perdas da história', 'Cerca de US$ 4 bi. Ações de cibersegurança sobem 13%.'),
       ('04/12', 'ok', 'Bitcoin abaixo de US$ 50 mil', 'Mínima de US$ 47,5 mil na sexta.')]
tl = f'<span class="lnv" {A("growY", 3.2, .3, "linear")}></span>' + ''.join(f'<div class="ev" {A("inL", .5, .4 + .9 * k)}><span class="dt {c}">{d}</span><div class="cd"><b>{t}</b><span>{x}</span></div></div>' for k, (d, c, t, x) in enumerate(evs))
PAGS.append((6.0, page('2/6', None, TB('1. Em 5 dias, <em>de um alerta a um tombo no mercado.</em>') + TP('O que aconteceu, dia por dia.'),
                       f'<div class="wrap" style="padding:40px 44px 56px"><div class="tl">{tl}</div></div><span class="fonte">Fontes: Reuters (02-03/12) · SpaceMoney, com Glassnode e CoinMetrics (04/12)</span>', 'Arraste →')))
# 3 · o raio-x: onde está o cadeado
lk = (f'<div class="lk">'
      f'<div class="bx2" {A("inL", .5, .4)}><b>Você aperta "pagar"</b><span>Pix, WhatsApp, login</span></div><span class="ah" {A("fade", .3, .9)}>→</span>'
      f'<div class="bx2 dk" {A("pop", .5, 1.2)}><b>🔒 Cadeado</b><span>embaralha a mensagem</span></div><span class="ah" {A("fade", .3, 1.8)}>→</span>'
      f'<div class="bx2" {A("inR", .5, 2.1)}><b>Banco abre com a chave</b><span>só ele consegue</span></div></div>')
p3 = (f'<div class="wrap" style="padding-top:62px;gap:20px">{lk}'
      f'<div class="scr" {A("fade", .6, 2.7)}>no caminho, quem espia vê só: 9f#Kq2!vX7&amp;mZ0@rT4</div>'
      f'<div class="risk" {A("inUp", .5, 3.5)}><i>!</i><div><b>O risco que a NSA aponta: guardar hoje e abrir depois</b><span>Quem copia a mensagem embaralhada espera um jeito de abrir.</span></div></div>'
      f'<p class="cap" {A("inUp", .5, 4.4)}>A IA não abriu o cadeado. <b>Achou pontos fracos que ainda não foram revelados.</b></p></div>')
PAGS.append((6.5, page('3/6', None, TB('2. Onde fica o cadeado. <em>Ninguém vê, todo mundo usa.</em>') + TP('Tudo o que sai do seu celular vai embaralhado.'),
                       IL + p3 + '<span class="fonte">Risco citado pela NSA, via Nacionale · 02/12/2026</span>', 'Arraste →')))
# 4 · o mercado
cols = (f'<div class="cols">'
        f'<div class="col"><b {A("fade", .4, 1.5)}>US$ 126 mil</b><i style="height:240px;animation:growY 1s .4s both cubic-bezier(.2,.8,.2,1)"></i><span>pico<br>out/2025</span></div>'
        f'<span class="dlt" {A("pop", .5, 2.9)}>−60%+</span>'
        f'<div class="col g"><b {A("fade", .4, 2.6)}>US$ 47,5 mil</b><i style="height:90px;animation:growY 1s 1.8s both cubic-bezier(.2,.8,.2,1)"></i><span>mínima<br>04/12/2026</span></div></div>')
p4 = (f'<div class="wrap" style="padding-top:40px;gap:22px;position:absolute">{cols}'
      f'<div class="chips"><div class="chip" {A("pop", .5, 3.4)}><b>US$ 4 bi</b><span>em perdas na quinta, recorde (antes: US$ 3,2 bi, 2022)</span></div>'
      f'<div class="chip g" {A("pop", .5, 4.0)}><b>+13%</b><span>CrowdStrike e Palo Alto, empresas de cibersegurança</span></div></div></div>'
      '')
PAGS.append((6.5, page('4/6', None, TB('3. O mercado não esperou os detalhes. <em>Bitcoin abaixo de US$ 50 mil.</em>') + TP('Quem vende segurança subiu na bolsa.'),
                       p4 + '<span class="fonte">Fontes: SpaceMoney (CoinMetrics, Glassnode) · Reuters · 03-04/12/2026</span>', 'Arraste →')))
# 5 · checklist
qs = [('Não adie atualização', 'Sistema, site, app e roteador: é por ela que o cadeado novo chega.'),
      ('Pergunte ao fornecedor', '"Vocês já têm plano para a criptografia pós-quântica?"'),
      ('Site e servidor em TLS 1.3', 'É o primeiro passo do guia da NSA.'),
      ('Na próxima troca de equipamento', 'Peça suporte aos algoritmos novos.')]
ql = ''.join(f'<div class="q" {A("inL", .5, .5 + .8 * i)}><span class="bx"><i {A("pop", .3, .9 + .8 * i)}>✓</i></span><div><b>{a}</b><span>{b}</span></div></div>' for i, (a, b) in enumerate(qs))
PAGS.append((6.5, page('5/6', None, TB('4. No seu negócio: <em>trocar o cadeado antes, não correr depois.</em>') + TP('Adaptado do guia da NSA para empresas.'),
                       DIC + f'<div class="wrap" style="padding:58px 44px 52px;gap:14px">{ql}</div><span class="fonte">Base: guia da NSA "Immediate Actions to Push Toward Post-Quantum", via Nacionale</span>', 'Arraste: falta uma pergunta →')))
# 6 · CTA
cm = (f'<div class="ctaw"><div class="kw" {A("pop", .6, .4)}><span class="kwl">comente</span><b class="tw">DIAGNÓSTICO</b></div>'
      f'<div class="cm" {A("inUp", .6, 2.0)}><i class="avg"></i><div><b>seguidor</b><span class="ty">DIAGNÓSTICO</span></div><em {A("pop", .4, 2.6)}>♥</em></div>'
      f'<div class="cm me" {A("inUp", .6, 3.1)}><img src="{AV}" alt=""><div><b>lucasgiordane</b><span>Te chamei no direct! 📩</span></div></div>'
      f'<div class="dm" {A("inUp", .6, 4.2)}><small>direct · lucasgiordane</small><span>Oi! Me conta: qual é o seu negócio e o que mais trava hoje?</span></div></div>')
PAGS.append((7.0, page('6/6', 'SUA VEZ', TB('Você sabe quem cuida do cadeado <em>dos dados dos seus clientes?</em>') + TP('<b>Comenta DIAGNÓSTICO</b> que eu te chamo no direct e a gente olha o seu caso. E salva para não perder.'),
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
