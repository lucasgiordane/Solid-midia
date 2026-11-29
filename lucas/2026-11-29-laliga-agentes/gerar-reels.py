#!/usr/bin/env python3
"""@lucasgiordane · 29/11/2026 · Reels (1080x1920) "Na prática: o agente montando o relatório da semana".
Pedido do Lucas (29/11): mostrar a coisa acontecendo na prática, em montagem, a partir do caso LaLiga.
Uso: python3 -I gerar-reels.py <saida> <blobs> <fontes> [png]
Sem áudio: a música entra pelo app/Edits. Primeiro quadro = cena 1 pronta (capa do Reels no perfil).
Área segura: conteúdo entre y=260 e y=1500.
Telas recriadas (SIMULAÇÃO), não são telas da LaLiga; tempos e números do relatório são EXEMPLO.
Dado real só na cena da LaLiga: comunicado oficial, 26/11/2026 (2.111 agentes, 75 mil tarefas em 180 dias, 92%, 9 mil horas)."""
import os, sys, base64, glob, subprocess, shutil
from playwright.sync_api import sync_playwright
OUT, BLOBS, FONTES = sys.argv[1:4]
MODO = sys.argv[4] if len(sys.argv) > 4 else ''
SOPNG = MODO in ('png', 'meiapng')
MEIA = MODO.startswith('meia')   # meia tela: montagem em cima (y 0-1000), o Lucas falando embaixo (y 1006-1920)
os.makedirs(OUT, exist_ok=True)
FPS = 30

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
faces = []
for fam, pat, ws in [('Manrope', 'manrope/files/manrope-latin-{w}-normal.woff2', [600, 700, 800]),
                     ('Inter', 'inter/files/inter-latin-{w}-normal.woff2', [400, 500, 600, 700]),
                     ('IBM Plex Mono', 'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', [500, 600])]:
    for w in ws:
        faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(FONTES, pat.format(w=w)))}) format('woff2');}}")
AV = 'data:image/jpeg;base64,' + b64(glob.glob(os.path.join(BLOBS, 'a0000000000000000000000000000004.*'))[0])

CSS = """
body{background:#101013}
.rl{width:1080px;height:1920px;box-sizing:border-box;position:relative;overflow:hidden;background:#101013;color:#F5F5F5;font-family:Inter,sans-serif}
.rl:before{content:'';position:absolute;right:-120px;top:-60px;width:520px;height:520px;background:repeating-linear-gradient(60deg,transparent 0 38px,rgba(221,169,79,.10) 38px 40px)}
.hd{position:absolute;left:80px;top:250px;display:flex;align-items:center;gap:18px}
.hd img{width:84px;height:84px;border-radius:50%;object-fit:cover;border:3px solid #DDA94F}
.hd b{display:block;font-family:Manrope,sans-serif;font-weight:800;font-size:34px}
.hd span{font-size:26px;color:#A5A8AE}
.sim{position:absolute;right:80px;top:272px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px;letter-spacing:.1em;color:#101013;background:#DDA94F;border-radius:4px;padding:6px 12px}
.ct{position:absolute;left:80px;right:80px;top:390px;bottom:500px;display:flex;flex-direction:column;justify-content:center;gap:34px}
.tg{align-self:flex-start;font-weight:700;font-size:28px;letter-spacing:.18em;color:#101013;background:#DDA94F;border-radius:4px;padding:8px 16px}
.tt{margin:0;font-family:Manrope,sans-serif;font-weight:800;font-size:70px;line-height:1.12}
.tt.s{font-size:56px}
.tt em{font-style:normal;color:#DDA94F}
.st{margin:0;font-size:40px;line-height:1.35;color:#D9DBDF}
.fonte{position:absolute;left:80px;right:80px;bottom:440px;font-family:'IBM Plex Mono',monospace;font-size:22px;color:#7C808A}
.lg{position:absolute;left:80px;bottom:380px;font-weight:600;letter-spacing:.24em;font-size:22px;color:#5B6070}
.chips{display:flex;gap:18px}
.chips div{flex:1;background:#F4F1EA;color:#101013;border-radius:16px;padding:22px 24px;display:flex;flex-direction:column;gap:6px}
.chips div.g{background:#DDA94F}
.chips b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:64px;line-height:1}
.chips span{font-size:26px;line-height:1.25}
/* relógio da cena */
.hr{align-self:flex-start;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:34px;color:#DDA94F;border:2px solid #A6752D;border-radius:999px;padding:8px 22px}
/* janela recriada */
.win{background:#F4F1EA;color:#101013;border-radius:22px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5)}
.win .bar{display:flex;align-items:center;gap:10px;background:#E4DFD3;padding:16px 22px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px;color:#3C4149}
.win .bar i{width:16px;height:16px;border-radius:50%;background:#C9C3B6;display:block}
.win .bar span{margin-left:10px}
.win .bd{padding:26px 26px 30px;display:flex;flex-direction:column;gap:18px}
.msg{max-width:84%;border-radius:22px;padding:20px 24px;font-size:34px;line-height:1.35}
.msg.me{align-self:flex-end;background:#101013;color:#F5F5F5;border-bottom-right-radius:6px}
.msg.ag{align-self:flex-start;background:#FFFFFF;border:2px solid #DDA94F;border-bottom-left-radius:6px}
.msg.ag small{display:block;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;color:#A6752D;margin-bottom:6px}
.ty{display:inline-block;overflow:hidden;white-space:nowrap;vertical-align:bottom}
/* passos do agente */
.step{display:flex;align-items:center;gap:18px;background:#FFFFFF;border-radius:14px;padding:16px 20px}
.step .ic{flex:none;width:52px;height:52px;border-radius:12px;background:#101013;color:#DDA94F;display:flex;align-items:center;justify-content:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px}
.step div{flex:1}
.step b{display:block;font-family:Manrope,sans-serif;font-weight:800;font-size:30px;line-height:1.2}
.step span{display:block;font-size:23px;color:#3C4149}
.step .ok{flex:none;width:48px;height:48px;border-radius:50%;background:#DDA94F;color:#101013;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:28px}
.step em{font-style:normal;font-family:'IBM Plex Mono',monospace;font-size:20px;color:#7C808A}
/* documento */
.win h3{margin:0;font-family:Manrope,sans-serif;font-weight:800;font-size:42px}
.win .sub{font-family:'IBM Plex Mono',monospace;font-size:20px;color:#7C808A;margin-top:-8px}
.kp{display:flex;gap:14px}
.kp div{flex:1;background:#FFFFFF;border-radius:12px;padding:14px 16px;border-top:6px solid #DDA94F}
.kp b{display:block;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:48px}
.kp span{font-size:20px;color:#3C4149}
.ch{display:flex;align-items:flex-end;gap:16px;height:190px;background:#FFFFFF;border-radius:12px;padding:18px 20px 14px}
.ch i{flex:1;background:#C9C3B6;border-radius:6px 6px 0 0;transform-origin:bottom center;display:block}
.ch i.g{background:#DDA94F}
.ln{height:20px;border-radius:6px;background:#D9D3C6;transform-origin:left center}
.hl{background:#FFF3D6;border:3px dashed #DDA94F;border-radius:10px;padding:10px 14px;font-size:26px;line-height:1.3}
.hl s{color:#B91C1C}
.btn{align-self:flex-end;background:#101013;color:#DDA94F;font-family:Manrope,sans-serif;font-weight:800;font-size:32px;border-radius:14px;padding:18px 30px}
.sent{align-self:flex-end;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:26px;color:#101013;background:#DDA94F;border-radius:10px;padding:10px 18px}
.ntf{display:flex;align-items:center;gap:18px;background:#1E2025;border:1px solid #3C4149;border-radius:20px;padding:20px 24px}
.ntf i{flex:none;width:60px;height:60px;border-radius:14px;background:#DDA94F;color:#101013;font-style:normal;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center}
.ntf b{display:block;color:#F5F5F5;font-family:Manrope,sans-serif;font-weight:800;font-size:30px}
.ntf span{font-size:24px;color:#A5A8AE}
/* antes x agora */
.cb{display:flex;flex-direction:column;gap:12px}
.cb .cl{display:flex;justify-content:space-between;align-items:baseline;gap:20px}
.cb .cl span{font-size:36px;line-height:1.2}
.cb .cl b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:58px;color:#F4F1EA}
.cb .tr{height:56px;border-radius:10px;background:#2A2D33;overflow:hidden}
.cb .tr i{display:block;height:100%;border-radius:10px;transform-origin:left center}
.cb.r .cl b{color:#EF4444}
.cb.r .tr i{background:#EF4444}
.cb.g .cl b{color:#DDA94F}
.cb.g .tr i{background:#DDA94F}
.kw{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:110px;color:#DDA94F;white-space:nowrap;overflow:hidden;border-right:6px solid #DDA94F;animation:type 1.1s 1.2s steps(11) both, caret .6s 2.3s 3 both;align-self:flex-start}
@keyframes type{from{width:0}to{width:11.6ch}}
@keyframes caret{50%{border-color:transparent}}
.dm{background:#2A2416;border:1px solid #A6752D;border-radius:18px;padding:26px 30px;font-size:36px;line-height:1.35}
.dm small{display:block;font-family:'IBM Plex Mono',monospace;font-size:22px;color:#DDA94F;margin-bottom:6px}
@keyframes inL{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:none}}
@keyframes inR{from{opacity:0;transform:translateX(60px)}to{opacity:1;transform:none}}
@keyframes inUp{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes growY{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes out{from{opacity:1}to{opacity:0}}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{opacity:1;transform:scale(1.08)}100%{opacity:1;transform:scale(1)}}
@keyframes press{0%{transform:scale(1)}50%{transform:scale(.92);background:#DDA94F;color:#101013}100%{transform:scale(1);background:#DDA94F;color:#101013}}
@keyframes typew{from{max-width:0}to{max-width:100%}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
"""
CSS_MEIA = """
.hd,.lg{display:none}
.sim{top:150px}
.ct{left:-60px;right:-60px;top:196px;bottom:auto;height:1030px;transform:scale(.74);transform-origin:top center}
.fonte{bottom:auto;top:966px;font-size:17px;left:60px;right:60px}
.rl:after{content:'';position:absolute;left:0;right:0;top:1000px;height:6px;background:#DDA94F}
.eu{position:absolute;left:0;right:0;top:1006px;bottom:0;background:#1E2025;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;padding:0 90px;text-align:center}
.eu i{width:190px;height:190px;border-radius:50%;border:4px dashed #5B6070;display:block}
.eu b{font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:24px;letter-spacing:.14em;color:#7C808A}
.eu p{margin:0;font-size:34px;line-height:1.4;color:#D9DBDF;font-style:italic}
"""
# fala de cada cena (roteiro da narração; mesma ordem das cenas)
FALAS = ['A LaLiga tirou 9 mil horas de tarefa da equipe com agentes de IA. Olha como isso acontece na prática.',
         'Segunda, oito da manhã: alguém pede o relatório da semana, em português, no chat.',
         'O agente abre a planilha, lê os e-mails dos clubes, puxa a audiência e compara com a semana passada.',
         'Seis minutos depois, o relatório tá montado.',
         'A pessoa revisa, corrige o que precisa e aprova. Oito e doze, enviado.',
         'O que levava dois dias vira minutos.',
         'Na LaLiga foram 75 mil tarefas em seis meses, 92% feitas pelos agentes.',
         'Qual relatório a sua equipe monta toda semana do mesmo jeito? Comenta DIAGNÓSTICO.']
def A(name, dur, delay, extra=''): return f'style="animation:{name} {dur}s {delay}s both cubic-bezier(.2,.8,.2,1);{extra}"'
HD = f'<div class="hd"><img src="{AV}" alt=""><div><b>Lucas Giordane</b><span>@lucasgiordane</span></div></div>'
SIM = '<span class="sim">SIMULAÇÃO</span>'
FL = '<span class="fonte">Fonte: comunicado da LaLiga · 26/11/2026 (números da própria empresa)</span>'
FS = '<span class="fonte">Telas recriadas para mostrar o fluxo; não são da LaLiga. Tempos e números: exemplo.</span>'
def cena(conteudo, fonte='', sim=False):
    return f'<div class="rl">{HD}{SIM if sim else ""}<div class="ct">{conteudo}</div>{fonte}<span class="lg">SOLID BUSINESS</span></div>'
def WIN(titulo, corpo, st=''): return f'<div class="win" {st}><div class="bar"><i></i><i></i><i></i><span>{titulo}</span></div><div class="bd">{corpo}</div></div>'

C = []
# 1 · gancho (também é a capa)
ch = (f'<div class="chips"><div {A("pop", .45, 1.0)}><b>2.111</b><span>agentes de IA</span></div>'
      f'<div class="g" {A("pop", .45, 1.4)}><b>9 mil h</b><span>de tarefa fora da mão da equipe</span></div></div>')
C.append((4.5, cena(f'<span class="tg" {A("pop", .4, .1)}>NA PRÁTICA</span><p class="tt" {A("inUp", .5, .2)}>A LaLiga tirou 9 mil horas de tarefa da equipe. <em>Olha isso acontecendo.</em></p>{ch}', FL)))
# 2 · o pedido
pedido = 'Monta o relatório semanal de patrocínio e me manda para revisar.'
pw_ = ' '.join(f'<span style="animation:fade .05s {.9 + .2 * k:.2f}s both">{w}</span>' for k, w in enumerate(pedido.split()))
chat = (f'<div class="msg me" {A("inR", .4, .6)}>{pw_}</div>'
        f'<div class="msg ag" {A("inL", .5, 3.5)}><small>agente</small>Certo. Vou juntar Comercial, Transmissão e Clubes e te aviso.</div>')
C.append((6.0, cena(f'<span class="hr" {A("fade", .3, .1)}>segunda · 8h00</span>{WIN("chat · agente de relatórios", chat, A("inUp", .5, .2))}<p class="st" {A("fade", .5, 4.6)}>Um pedido, em português. Só isso.</p>', FS, True)))
# 3 · o agente trabalhando
ps = [('XLS', 'Abriu a planilha do Comercial', '38 contratos lidos', '8h00'), ('@', 'Leu os e-mails dos clubes', '14 respostas separadas', '8h01'),
      ('TV', 'Puxou a audiência das transmissões', 'jogos da rodada', '8h03'), ('↔', 'Comparou com a semana passada', 'o que subiu, o que caiu', '8h04')]
st = ''.join(f'<div class="step" {A("inL", .45, .6 + 1.15 * k)}><span class="ic">{ic}</span><div><b>{b}</b><span>{s} <em>· {h}</em></span></div><span class="ok" {A("pop", .35, 1.2 + 1.15 * k)}>✓</span></div>' for k, (ic, b, s, h) in enumerate(ps))
C.append((6.5, cena(f'<span class="hr" {A("fade", .3, .1)}>8h00 → 8h04</span>{WIN("agente · trabalhando", st, A("inUp", .5, .2))}<p class="st" {A("fade", .5, 5.4)}>Ninguém abriu planilha. Ninguém cobrou ninguém.</p>', FS, True)))
# 4 · o documento se montando
kp = ''.join(f'<div {A("pop", .4, .8 + .35 * k)}><b>{n}</b><span>{t}</span></div>' for k, (n, t) in enumerate([('12', 'ativações'), ('3', 'contratos a renovar'), ('2', 'pendências')]))
hs = [55, 70, 48, 82, 64, 90]
bars = ''.join(f'<i class="{"g" if k == 5 else ""}" style="height:{h}%;animation:growY .6s {2.0 + .15 * k}s both cubic-bezier(.2,.8,.2,1)"></i>' for k, h in enumerate(hs))
lns = ''.join(f'<div class="ln" style="width:{w}%;animation:grow .5s {3.4 + .3 * k}s both"></div>' for k, w in enumerate([96, 88, 70]))
doc = f'<h3 {A("fade", .3, .3)}>Relatório semanal · patrocínio</h3><div class="sub" {A("fade", .3, .5)}>gerado às 8h06 · 3 fontes</div><div class="kp">{kp}</div><div class="ch">{bars}</div>{lns}'
C.append((5.5, cena(f'<span class="hr" {A("fade", .3, .1)}>8h06</span>{WIN("relatório · rascunho do agente", doc, A("inUp", .5, .2))}', FS, True)))
# 5 · revisão humana e envio
rev = (f'<div class="ntf" {A("inUp", .45, .2)}><i>✓</i><div><b>Relatório pronto para revisão</b><span>agente · 8h07</span></div></div>'
       f'<div class="hl" {A("fade", .4, 1.2)}>Renovação do patrocinador B: <s {A("fade", .3, 2.0)}>dezembro</s> <b {A("pop", .35, 2.5)}>janeiro</b></div>'
       f'<span class="btn" style="animation:fade .3s 3.0s both, press .5s 3.6s both">Aprovar e enviar</span>'
       f'<span class="sent" {A("pop", .4, 4.3)}>Enviado para 6 pessoas · 8h12</span>')
C.append((6.0, cena(f'<p class="tt s" {A("inUp", .5, .1)}>A pessoa <em>revisa, corrige e decide.</em></p>{WIN("revisão", rev, A("fade", .3, .1))}', FS, True)))
# 6 · antes x agora
cb = (f'<div class="cb r" {A("fade", .4, .7)}><div class="cl"><span>Antes: juntar, montar, cobrar</span><b>2 dias</b></div><div class="tr"><i style="width:100%;animation:grow 1.1s .9s both cubic-bezier(.2,.8,.2,1)"></i></div></div>'
      f'<div class="cb g" {A("fade", .4, 2.2)}><div class="cl"><span>Agora: agente + revisão</span><b>12 min</b></div><div class="tr"><i style="width:6%;animation:grow .5s 2.4s both cubic-bezier(.2,.8,.2,1)"></i></div></div>')
C.append((5.0, cena(f'<span class="tg" {A("pop", .4, .1)}>EXEMPLO</span><p class="tt" {A("inUp", .5, .2)}>O mesmo relatório, <em>de 2 dias para 12 minutos.</em></p>{cb}', FS)))
# 7 · os números reais da LaLiga
ch2 = (f'<div class="chips"><div {A("pop", .45, .9)}><b>75 mil</b><span>tarefas em 180 dias</span></div><div class="g" {A("pop", .45, 1.3)}><b>92%</b><span>feitas pelos agentes</span></div></div>'
       f'<div class="chips"><div {A("pop", .45, 1.7)}><b>628</b><span>pessoas na equipe (aprox.)</span></div><div class="g" {A("pop", .45, 2.1)}><b>9 mil h</b><span>economizadas</span></div></div>')
C.append((5.0, cena(f'<p class="tt s" {A("inUp", .5, .2)}>Na LaLiga, esse tipo de tarefa <em>virou rotina dos agentes.</em></p>{ch2}<p class="st" {A("fade", .5, 3.0)}>E o comunicado não fala em corte: fala em tempo para decidir.</p>', FL)))
# 8 · CTA
C.append((5.5, cena(f'<p class="tt" {A("inUp", .5, .2)}>Qual relatório a sua equipe monta toda semana <em>do mesmo jeito?</em></p><span class="st" {A("fade", .4, .9)}>Comenta</span><b class="kw">DIAGNÓSTICO</b><div class="dm" {A("inUp", .5, 3.0)}><small>direct · lucasgiordane</small>Te chamo no direct e a gente olha o seu caso.</div>')))

fr = os.path.join(OUT, 'quadros-reels'); shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
n = 0
with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={'width': 1080, 'height': 1920})
    for i, (dur, body) in enumerate(C, 1):
        if MEIA: body = body.replace('<span class="lg">SOLID BUSINESS</span>', f'<div class="eu"><i></i><b>VOCÊ AQUI, FALANDO</b><p>"{FALAS[i - 1]}"</p></div>')
        pg.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{"".join(faces)}{CSS}{CSS_MEIA if MEIA else ""}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden}}</style></head><body>{body}</body></html>')
        pg.evaluate('document.fonts.ready')
        if SOPNG:
            pg.evaluate(f'document.getAnimations().forEach(a => {{ a.pause(); a.currentTime = {dur * 1000 - 1}; }})')
            pg.screenshot(path=os.path.join(OUT, (f'reels-meia-cena-{i:02d}.png' if MEIA else f'reels-cena-{i:02d}.png')))
            continue
        for f in range(int(FPS * dur)):
            t = dur * 1000 - 1 if (i == 1 and f == 0) else f * 1000 / FPS   # capa: 1º quadro = cena 1 pronta
            pg.evaluate(f'document.getAnimations().forEach(a => {{ a.pause(); a.currentTime = {t}; }})')
            pg.screenshot(path=os.path.join(fr, f'{n:05d}.png')); n += 1
    br.close()
if not SOPNG:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(fr, '%05d.png'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', os.path.join(OUT, 'reels-meia-tela-previa.mp4' if MEIA else 'reels.mp4')], check=True)
shutil.rmtree(fr)
print('ok', n / FPS, 's')
