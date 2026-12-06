#!/usr/bin/env python3
"""@lucasgiordane · 06/12/2026 · Modelo 3 CURIOSIDADE: "Uma IA achou todos os 13 cânceres de rim num rastreio".
Uso: python3 -I gerar.py <saida> <solid26.css> <blobs> <fontes> png|mp4|medir [páginas, ex.: 1,4]
Fonte: Universidade de Cambridge (Early Cancer Institute), estudo RADAR na Nature Health, 04/12/2026, via EurekAlert e News-Medical;
Yorkshire Kidney Screening Trial (Cambridge, 2024)."""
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
.il-l.sim{background:#F4F1EA}
.lk{display:flex;align-items:center;justify-content:space-between;gap:10px}
.lk .bx2{flex:1;background:#F4F1EA;color:#101013;border-radius:12px;padding:16px 10px;text-align:center;display:flex;flex-direction:column;gap:6px;min-height:118px;justify-content:center}
.lk .bx2 b{font-family:Manrope,sans-serif;font-weight:800;font-size:25px;line-height:1.15}
.lk .bx2 span{font-family:'IBM Plex Mono',monospace;font-size:17px;color:#3C4149;line-height:1.25}
.lk .bx2.dk{background:#2A2416;border:3px solid #DDA94F;color:#F5F5F5}
.lk .bx2.dk b{color:#DDA94F}
.lk .bx2.dk span{color:#F4F1EA}
.lk .ah{flex:none;font-size:34px;color:#DDA94F;font-weight:800}
.risk{display:flex;gap:16px;align-items:center;background:#FDECEC;border:4px solid #EF4444;border-radius:12px;padding:14px 20px;color:#101013}
.risk i{font-style:normal;flex:none;width:46px;height:46px;border-radius:50%;background:#EF4444;color:#F5F5F5;display:flex;align-items:center;justify-content:center;font-family:Manrope,sans-serif;font-weight:800;font-size:28px}
.risk b{font-family:Manrope,sans-serif;font-weight:800;font-size:25px;line-height:1.2}
.risk span{display:block;font-size:19px;color:#3C4149;margin-top:3px}
.big b{white-space:nowrap;letter-spacing:0}
.big b.mn{font-family:Manrope,sans-serif;font-weight:800}
.big{display:flex;align-items:center;justify-content:center;gap:24px}
.big b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:120px;color:#DDA94F;line-height:1}
.big span{font-family:Inter,sans-serif;letter-spacing:0;word-spacing:0;font-size:26px;line-height:1.3;color:#F5F5F5;max-width:430px}
.big span em{font-style:normal;color:#DDA94F;font-weight:600}
.dots{position:relative;align-self:center}
.dots svg{display:block}
.scan{position:absolute;top:-8px;bottom:-8px;left:0;width:6px;background:#DDA94F;box-shadow:0 0 24px 6px rgba(221,169,79,.6);border-radius:3px}
@keyframes scan{from{left:-6px}to{left:100%}}
@keyframes popd{0%{r:0px}60%{r:11px}100%{r:8px}}
.lgd2{display:flex;justify-content:space-between;font-family:'IBM Plex Mono',monospace;font-size:19px;color:#A5A8AE}
.lgd2 b{color:#DDA94F;font-weight:600}
/* pessoas */
.ppl{display:flex;gap:12px;justify-content:center}
.pp{width:62px;display:flex;flex-direction:column;align-items:center;gap:4px}
.pp i{width:34px;height:34px;border-radius:50%;background:#5B6070;display:block}
.pp u{width:56px;height:54px;border-radius:28px 28px 8px 8px;background:#5B6070;display:block}
.pp.on i,.pp.on u{background:#DDA94F}
/* comparação de exames */
.ct{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.scanbox{background:#F4F1EA;border-radius:12px;padding:16px;display:flex;flex-direction:column;align-items:center;gap:10px;color:#101013}
.scanbox b{font-family:Manrope,sans-serif;font-weight:800;font-size:25px}
.scanbox span{font-size:19px;color:#3C4149;text-align:center;line-height:1.3}
.ctimg{width:230px;height:170px;border-radius:50%;background:radial-gradient(ellipse at center,#4A4E57 0%,#2A2D33 70%,#101013 100%);position:relative}
.kid{position:absolute;width:52px;height:78px;border-radius:50% 40% 40% 50%;background:#8A8F98;top:46px}
.kid.l{left:46px}.kid.r{right:46px;border-radius:40% 50% 50% 40%}
.tum{position:absolute;width:26px;height:26px;border-radius:50%;right:58px;top:76px}
.tum.on{background:#F4F1EA;box-shadow:0 0 0 4px #DDA94F}
.tum.off{background:#9A9FA8}
.tum.ai{background:transparent;border:5px solid #EF4444;width:44px;height:44px;right:49px;top:67px;box-sizing:border-box}
/* placar */
.sc{display:flex;flex-direction:column;gap:22px}
.sc .hd{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}
.sc .hd span{font-size:26px;color:#F5F5F5}
.sc .hd b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:40px;color:#DDA94F}
.sc .tr{height:52px;border-radius:10px;background:#2A2D33;display:flex;gap:4px;padding:4px;box-sizing:border-box}
.sc .tr i{flex:1;border-radius:6px;background:#3C4149;display:block}
.sc .tr i.on{background:#DDA94F}
.sc .hd.w b{color:#F4F1EA}
.sc .tr i.w{background:#F4F1EA}
.note{font-size:21px;color:#A5A8AE;margin-top:6px}
"""
FRT = '<span class="fonte">Fonte: Universidade de Cambridge · Nature Health · 04/12/2026</span>'
PAGS = []
# 1 · capa: 4.000 pontos (1 ponto = 1 pessoa), a varredura acende 13
import random
random.seed(7)
COLS, ROWS, SP = 100, 40, 8.4
alvos = sorted(random.sample(range(COLS * ROWS), 13), key=lambda k: k % COLS)
circ = []
for k in range(COLS * ROWS):
    x, y = 5 + (k % COLS) * SP, 5 + (k // COLS) * SP
    if k in alvos:
        continue
    circ.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.3" fill="#5B6070"/>')
W, H = 10 + (COLS - 1) * SP, 10 + (ROWS - 1) * SP
hot = ''
for k in alvos:
    x, y = 5 + (k % COLS) * SP, 5 + (k // COLS) * SP
    d = .3 + 2.6 * (x / W)
    hot += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#DDA94F" stroke="#101013" stroke-width="2" style="animation:popd .5s {d + .15:.2f}s both"/>'
svg = f'<svg width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">{"".join(circ)}{hot}</svg>'
capa = (f'<div class="wrap" style="padding:52px 44px 60px;gap:24px">'
        f'<div class="dots">{svg}<span class="scan" style="animation:scan 2.8s .3s both linear, fade .4s 3.1s reverse both"></span></div>'
        f'<div class="lgd2" {A("fade", .4, .2)}><span>cada ponto = 1 pessoa · quase 4.000</span><span><b>●</b> câncer de rim confirmado</span></div>'
        f'<div class="big" {A("pop", .6, 3.4)}><b>13/13</b><span>a IA achou <em>todos</em>, em exames feitos para olhar o pulmão</span></div></div>')
PAGS.append((6.0, page('1/6', 'CURIOSIDADE', TB('Uma IA revisou quase 4 mil tomografias e achou <em>todos os 13 cânceres de rim.</em>') + TP('E ainda uma massa de 2,3 cm que tinha passado batido ↓'), capa + IL + FRT, 'Arraste →')))
# 2 · silencioso
ppl = ''.join(f'<div class="pp{" on" if j == 9 else ""}" {A("pop", .4, .3 + .18 * j)}><i></i><u></u></div>' for j in range(10))
p2 = (f'<div class="wrap" style="padding:56px 44px 60px;gap:24px"><div class="ppl">{ppl}</div>'
      f'<div class="big" {A("inUp", .5, 2.2)}><b class="mn" style="font-size:100px">9 em 10</b><span>cânceres de rim em fase inicial <em>não dão nenhum sintoma</em></span></div>'
      f'<div class="chips"><div class="chip" {A("pop", .5, 3.2)}><b style="font-size:26px;font-family:Manrope,sans-serif;font-weight:800">Sem exame simples</b><span>não há teste de sangue ou urina para rastrear</span></div>'
      f'<div class="chip g" {A("pop", .5, 3.8)}><b style="font-size:26px;font-family:Manrope,sans-serif;font-weight:800">Achado por acaso</b><span>costuma aparecer em exame feito por outro motivo</span></div></div></div>')
PAGS.append((6.0, page('2/6', None, TB('1. O câncer de rim é silencioso. <em>Não existe "mamografia" para ele.</em>') + TP('Quando dá sinal, muitas vezes já está avançado.'), p2 + FRT, 'Arraste →')))
# 3 · o truque
p3 = (f'<div class="wrap" style="padding:56px 44px 60px;gap:22px"><div class="ct">'
      f'<div class="scanbox" {A("inL", .5, .3)}><b>Com contraste</b><div class="ctimg"><span class="kid l"></span><span class="kid r"></span><span class="tum on"></span></div><span>tinta na veia: o tumor aparece, mas é mais caro e demorado</span></div>'
      f'<div class="scanbox" {A("inR", .5, 1.0)}><b>Sem contraste</b><div class="ctimg"><span class="kid l"></span><span class="kid r"></span><span class="tum off"></span><span class="tum ai" {A("pop", .5, 2.6)}></span></div><span>exame comum: o tumor quase some. <b style="font-size:19px;color:#EF4444">A IA marca.</b></span></div></div>'
      f'<p class="cap" {A("inUp", .5, 3.4)}>Treino: <b>1.300 pares de tomografias</b>, com e sem contraste. Assim a IA aprendeu a ver o que o olho quase não vê.</p></div>')
PAGS.append((6.5, page('3/6', None, TB('2. O truque: <em>achar o tumor no exame mais simples.</em>') + TP('Os exames eram de fumantes e ex-fumantes no rastreio de pulmão.'), IL + p3 + FRT, 'Arraste →')))
# 4 · placar
def barra(n, tot, cls, d):
    return ''.join(f'<i class="{cls if j < n else ""}" {A("pop", .25, d + .08 * j)}></i>' for j in range(tot))
p4 = (f'<div class="wrap" style="padding:50px 44px 60px;gap:20px"><div class="sc">'
      f'<div {A("fade", .3, .2)}><div class="hd"><span>Cânceres de rim confirmados</span><b>13 de 13</b></div><div class="tr">{barra(13, 13, "on", .3)}</div></div>'
      f'<div {A("fade", .3, 1.6)}><div class="hd w"><span>Tumores benignos</span><b>5 de 5</b></div><div class="tr">{barra(5, 5, "w", 1.7)}</div></div>'
      f'<div {A("fade", .3, 2.4)}><div class="hd w"><span>Lesões para investigar</span><b>4 de 8</b></div><div class="tr">{barra(4, 8, "w", 2.5)}</div><p class="note">As 4 que escaparam tinham até 18 mm.</p></div></div>'
      f'<p class="cap" {A("inUp", .5, 3.6)}><b>Bônus:</b> marcou uma massa de 2,3 cm que o rastreio original não tinha visto. A pessoa está em acompanhamento.</p></div>')
PAGS.append((6.5, page('4/6', None, TB('3. O placar. <em>Nenhum câncer confirmado ficou para trás.</em>') + TP('Teste com exames reais de quase 4.000 pessoas no Reino Unido.'), p4 + FRT, 'Arraste →')))
# 5 · por que importa + cuidado
cols = (f'<div class="chips">'
        f'<div class="chip g" {A("pop", .5, .4)}><b style="font-size:64px">−44%</b><span>no custo do rastreio, se a IA fizer a triagem</span></div>'
        f'<div class="chip" {A("pop", .5, 1.1)}><b style="font-size:64px">−29%</b><span>na radiação de exames extras</span></div></div>')
flow = (f'<div class="lk"><div class="bx2" {A("inL", .5, 1.8)}><b>IA olha todos</b><span>e marca os suspeitos</span></div><span class="ah" {A("fade", .3, 2.3)}>→</span>'
        f'<div class="bx2 dk" {A("pop", .5, 2.6)}><b>Médico decide</b><span>foca no que foi marcado</span></div></div>')
p5 = (f'<div class="wrap" style="padding:58px 44px 60px;gap:20px">{cols}{flow}'
      f'<div class="risk" {A("inUp", .5, 3.4)}><i>!</i><div><b>"Precisamos de mais validação antes de usar no dia a dia."</b><span>Dr. Zeyu Gao, Universidade de Cambridge</span></div></div></div>')
PAGS.append((6.5, page('5/6', None, TB('4. A IA não substitui o médico. <em>Ela diz onde ele deve olhar primeiro.</em>') + TP('Os números de custo vêm de simulação, não do hospital.'),
                       '<span class="il-l sim" style="z-index:5">SIMULAÇÃO</span>' + p5 + FRT, 'Arraste: falta uma pergunta →')))
# 6 · CTA
cm = (f'<div class="ctaw"><div class="kw" {A("pop", .6, .4)}><span class="kwl">comente</span><b class="tw">DIAGNÓSTICO</b></div>'
      f'<div class="cm" {A("inUp", .6, 2.0)}><i class="avg"></i><div><b>seguidor</b><span class="ty">DIAGNÓSTICO</span></div><em {A("pop", .4, 2.6)}>♥</em></div>'
      f'<div class="cm me" {A("inUp", .6, 3.1)}><img src="{AV}" alt=""><div><b>lucasgiordane</b><span>Te chamei no direct! 📩</span></div></div>'
      f'<div class="dm" {A("inUp", .6, 4.2)}><small>direct · lucasgiordane</small><span>Oi! Me conta: qual é o seu negócio e o que mais trava hoje?</span></div></div>')
PAGS.append((7.0, page('6/6', 'SUA VEZ', TB('Você deixaria uma IA dar <em>a primeira olhada nos seus exames?</em>') + TP('<b>Comenta DIAGNÓSTICO</b> que eu te chamo no direct e a gente vê onde a IA faz triagem no seu negócio. Salva para não perder.'),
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
