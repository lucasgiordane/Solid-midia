#!/usr/bin/env python3
# Gera as peças da semana 27/12 a 02/01 no padrão do canvas Solid · Instagram
import os, sys, shutil
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SG = '<span class="sb">SOLID BUSINESS</span>'
SIMB = {'n': 'a0000000000000000000000000000001', 's': 'a0000000000000000000000000000001', 'p': 'a0000000000000000000000000000002'}
def simb(cls):
    k = 'n' if 'n' in cls.split() else ('s' if 's' in cls.split() else 'p')
    return f'<img class="simb" src="/_blob/{SIMB[k]}" alt="Símbolo Solid Business">'
DG = '<svg class="dg" aria-hidden="true" viewBox="0 0 420 440"><line x1="360" y1="440" x2="420" y2="336.1"></line><line x1="280" y1="440" x2="420" y2="197.5"></line><line x1="200" y1="440" x2="420" y2="58.9"></line></svg>'
AT = '<span class="at">@solidbusiness_</span>'
HEAD = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="solid26.css">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&amp;family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap">
<style>body{{margin:0}}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":{h}}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>
'''
FILES = []
def w(name, title, body, h=1350):
    open(os.path.join(OUT, name), 'w').write(HEAD.format(title=title, body=body, h=h))
    FILES.append(name)

def T(a, b=None, st=''):
    s = f' style="{st}"' if st else ''
    return f'<h1 class="t"{s}>{a}' + (f' <span class="a">{b}</span>' if b else '') + '</h1>'
def P(x, st=''):
    s = f' style="{st}"' if st else ''
    return f'<p class="p"{s}>{x}</p>'
def X(*items):  # cartões com ✕
    return ''.join(f'<div class="cd row"><span class="num">✕</span><span class="ct">{i}</span></div>' for i in items)
def N(*items):  # cartões numerados
    return '<div class="col" style="gap: 14px;">' + ''.join(f'<div class="cd row"><span class="num">{k+1:02d}</span><span class="ct">{i}</span></div>' for k, i in enumerate(items)) + '</div>'
def STEPS(*items):
    return '<div class="steps">' + ''.join(f'<div class="r"><i>{k+1}</i><div class="col" style="gap: 6px;"><span class="ct">{a}</span><span class="cs">{b}</span></div></div>' for k, (a, b) in enumerate(items)) + '</div>'
CTA = lambda x: f'<span class="cta">{x}</span>'
DV = '<div class="dv"></div>'
STK = lambda x: f'<div class="stk">{x}</div>'

def sl(name, title, cls, lb, pg, inner, nx=None, ent=None, gap=28, foot=None):
    e = f'<div class="ent {ent}"></div>\n' if ent else ''
    pgs = f'<span class="pg">{pg}</span>' if pg else ''
    if foot is None:
        foot = SG + (f'<span class="nx">{nx}</span>' if nx else AT)
    body = f'''<div class="sl {cls}">
{DG}
{e}<div class="hd"><div class="hdl">{simb(cls)}</div>{pgs}</div>
<div class="md" style="gap: {gap}px;">
<span class="lb">{lb}</span>
{inner}
</div>
<div class="ft">{foot}</div>
</div>'''
    w(name, title, body)

def reel(name, title, cls, lb, pg, inner, nx=None, gap=48):
    foot = SG + (f'<span class="nx">{nx}</span>' if nx else AT)
    body = f'''<div class="sl r {cls}">
{DG}
<div class="hd"><div class="hdl">{simb(cls)}</div>{f'<span class="pg">{pg}</span>' if pg else ''}</div>
<div class="md" style="gap: {gap}px;">
<span class="lb">{lb}</span>
{inner}
</div>
<div class="ft">{foot}</div>
</div>'''
    w(name, title, body, 1920)

def story(name, title, cls, lb, inner):
    body = f'''<div class="sl r st {cls}">
{DG}
<div class="hd"><div class="hdl">{simb(cls)}</div></div>
<div class="md" style="gap: 40px;">
<span class="lb">{lb}</span>
{inner}
</div>
<div class="ft">{SG}{AT}</div>
</div>'''
    w(name, title, body, 1920)

FR_FOOT = f'<span class="nx" style="font-weight: 600; font-size: 24px;">Envia para quem precisa ler isso</span>{AT}'
EXE = '<span class="tag" style="font-size: 24px; padding: 8px 16px;">EXEMPLO</span>'
def FAIXA(a, b, w=170):
    return f'<div class="cd row"><span class="num" style="width: {w}px;">{a}</span><span class="ct">{b}</span></div>'

def CHK(items, cor=None):
    st = f' style="border-color: {cor};"' if cor else ''
    return '<div class="col" style="gap: 30px;">' + ''.join(f'<div class="row"><span class="chk"{st}></span><span class="ct">{i}</span></div>' for i in items) + '</div>'
def CHAT(nome, *msgs):  # msgs: (texto, me?)
    h = f'<div class="chat"><div class="hd2"><i></i>{nome}</div>'
    for t, me in msgs:
        h += f'<div class="m{" me" if me else ""}">{t}</div>'
    return h + '</div>'

def NN(start, *items):  # cartões numerados a partir de start
    return '<div class="col" style="gap: 14px;">' + ''.join(f'<div class="cd row"><span class="num">{start+k:02d}</span><span class="ct">{i}</span></div>' for k, i in enumerate(items)) + '</div>'

TAG = lambda x, b='': f'<span class="tag{" b" if b else ""}" style="font-size: 28px; padding: 10px 20px;">{x}</span>'

# ---------- SEGUNDA 28/12 18h · Mito × verdade "janeiro parado" (papel / Ivory, fecho noite) ----------
D = 's27-seg'
sl(f'{D}-m1.dc.html', 'Seg · 1 Capa', '', 'Mito × verdade', '01/04',
   T('O equívoco mais comum sobre janeiro:', 'achar que é mês perdido.', 'margin-bottom: 24px;') + P('Muito dono de negócio pensa assim. <b>Arrasta.</b>'), 'O mito', gap=36)
sl(f'{D}-m2.dc.html', 'Seg · 2 Mito', '', 'Mito', '02/04',
   TAG('MITO') + T('“Janeiro é parado.', 'Depois do Carnaval eu vejo isso.”', 'margin-bottom: 8px;') + P('Aí o ano começa de verdade em março, com os mesmos problemas de dezembro.'), 'A verdade', gap=32)
sl(f'{D}-m3.dc.html', 'Seg · 3 Verdade', '', 'Verdade', '03/04',
   TAG('VERDADE', 1) + T('Mês calmo é o melhor mês', 'para arrumar a casa.', 'margin-bottom: 8px;') + STEPS(('Menos pedido, mais tempo', 'O que não dá para arrumar com a loja cheia, dá agora.'), ('O problema ainda está fresco', 'Você acabou de ver onde dezembro travou.'), ('Seu janeiro é cheio?', 'Então use a primeira semana calma que aparecer.')), 'O que fazer', gap=24)
sl(f'{D}-m4.dc.html', 'Seg · 4 O que fazer', 'n', 'O que fazer', '04/04',
   T('Escolha 1 coisa', 'para arrumar em janeiro.', 'font-size: 84px;') + DV + P('A que mais travou em dezembro. Uma só. Qual seria a sua? Comenta aqui.') + CTA('Salva para lembrar em janeiro'), gap=44)

# ---------- QUARTA 30/12 18h · Primeiro dia de volta (graphite, slide 5 noite) ----------
D = 's27-qua'
sl(f'{D}-v1.dc.html', 'Qua · 1 Capa', 's', 'Volta do recesso', '01/06',
   T('O passo a passo para o seu primeiro dia de volta:', '5 tarefas, nesta ordem.', 'margin-bottom: 24px;') + P('Antes de abrir o e-mail e se perder no dia. <b>Arrasta.</b>'), 'Primeiro, o cliente', gap=36)
sl(f'{D}-v2.dc.html', 'Qua · 2 Cliente', 's', 'Tarefas 1 e 2', '02/06',
   T('Primeiro,', 'o cliente.', 'margin-bottom: 16px;') + NN(1, 'Responda quem chamou no recesso. Comece pela etiqueta "responder em janeiro".', 'Retome os orçamentos parados com um toque: "ainda faz sentido para você?"'), 'Depois, o dinheiro', gap=24)
sl(f'{D}-v3.dc.html', 'Qua · 3 Dinheiro', 's', 'Tarefa 3', '03/06',
   T('Depois,', 'o dinheiro.', 'margin-bottom: 16px;') + NN(3, 'Confira o caixa de janeiro: o que entra e o que vence no mês.') + P('<b>Conta de começo de ano não avisa. Melhor ver no primeiro dia do que no vencimento.</b>'), 'O que mudou', gap=24)
sl(f'{D}-v4.dc.html', 'Qua · 4 O que mudou', 's', 'Tarefa 4', '04/06',
   T('Depois,', 'o que mudou.', 'margin-bottom: 16px;') + NN(4, 'Tire a mensagem de ausência do recesso e atualize as respostas prontas.') + P('<b>Se o preço mudou, a resposta rápida muda junto.</b>'), 'A sua uma coisa', gap=24)
sl(f'{D}-v5.dc.html', 'Qua · 5 Uma coisa', 'n', 'Tarefa 5', '05/06',
   T('Por último,', 'a sua uma coisa.', 'margin-bottom: 16px;') + NN(5, 'Ponha na agenda a uma coisa de 2027 e o dia da semana de olhar o número.') + P('<b>O primeiro dia define o ritmo. Comece pelo que traz cliente.</b>'), 'Sua vez', gap=24)
sl(f'{D}-v6.dc.html', 'Qua · 6 CTA', 's', 'Sua vez', '06/06',
   T('Qual tarefa', 'você faria primeiro?', 'font-size: 84px;') + DV + P('Comenta aqui. E deixa salvo para abrir no primeiro dia de volta.') + CTA('Salva para o primeiro dia'), gap=44)

# ---------- TERÇA 29/12 18h · Opinião do Lucas (collab; noite, slide 2 papel) ----------
D = 's27-ter'
sl(f'{D}-o1.dc.html', 'Ter · 1 Gancho', 'n', 'Opinião do Lucas', '01/03',
   T('Pare de perder tempo procurando', 'o sistema perfeito para 2027.', 'margin-bottom: 24px;') + P('Janeiro é quando todo mundo quer contratar sistema, app e IA. Eu faria diferente.'), 'O que eu faria', gap=36)
sl(f'{D}-o2.dc.html', 'Ter · 2 O que eu faria', '', 'O que eu faria', '02/03',
   T('Antes de comprar,', 'anote 2 semanas.', 'margin-bottom: 8px;') + STEPS(('O que se repete', 'Toda tarefa que você fez mais de 2 vezes.'), ('Onde trava', 'Onde o pedido para, o cliente espera ou alguém pergunta "e aí?".'), ('Quanto tempo leva', 'Mesmo que seja no chute.')), 'A virada', gap=24)
sl(f'{D}-o3.dc.html', 'Ter · 3 Virada', 'n', 'A virada', '03/03',
   T('Aí você sabe o que comprar.', 'Ou se precisa comprar.', 'margin-bottom: 16px;') + P('Às vezes resolve uma planilha e uma regra. Às vezes, automação. Quem decide é a anotação, não a propaganda.') + P('<b>O que você pensa em contratar em 2027? Comenta aqui.</b>'))

# ---------- STORY (sugestão, manual com enquete) ----------
story('s27-st-seg.dc.html', 'Story seg 28/12 18h30', 'n', 'Enquete',
      T('O seu janeiro', 'é parado ou cheio?') + P('O post de hoje fala disso.') + '<div style="height: 380px;"></div>')

print(len(FILES))
open(os.path.join(OUT, '_lista.txt'), 'w').write('\n'.join(FILES))
