#!/usr/bin/env python3
# Gera as peças da semana 06 a 12/12 no padrão do canvas Solid · Instagram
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

# ---------- DOMINGO 06/12 12h · Teste do WhatsApp (papel / Ivory) ----------
D = 's06-dom'
sl(f'{D}-w1.dc.html', 'Dom · 1 Capa', '', 'Teste rápido', '01/05',
   T('Você está atendendo no WhatsApp errado', '(e nem sabe).', 'margin-bottom: 24px;') + P('6 sinais. <b>Conte quantos acontecem aí.</b>'), 'Os sinais', gap=36)
sl(f'{D}-w2.dc.html', 'Dom · 2 Sinais 1 a 3', '', 'Sinais 1 a 3', '02/05',
   T('Marque os que', 'acontecem aí.', 'margin-bottom: 16px;') + CHK(['Quem chama fora do horário fica sem resposta, e ninguém retoma no dia seguinte', 'Você não sabe quantas pessoas pediram orçamento nesta semana', 'Orçamento enviado nunca é acompanhado']), 'Mais 3')
sl(f'{D}-w3.dc.html', 'Dom · 3 Sinais 4 a 6', '', 'Sinais 4 a 6', '03/05',
   T('Continue', 'contando.', 'margin-bottom: 16px;') + CHK(['As conversas dos clientes estão no celular de uma pessoa só', 'Você explica preço e prazo do zero, toda vez', 'Cliente antigo só volta quando lembra de você']), 'O resultado')
sl(f'{D}-w4.dc.html', 'Dom · 4 Resultado', '', 'O resultado', '04/05',
   T('Quantos', 'você marcou?', 'margin-bottom: 16px;') + '<div class="col" style="gap: 14px;">' + FAIXA('0–1', 'Siga assim e refaça o teste daqui a 3 meses', 130) + FAIXA('2–3', 'Comece pelas mensagens prontas: boas-vindas, ausência e preço', 130) + FAIXA('4–6', 'Organize o atendimento antes de pensar em robô', 130) + '</div>', 'Sua vez', gap=20)
sl(f'{D}-w5.dc.html', 'Dom · 5 CTA', '', 'Sua vez', '05/05',
   T('Comenta o seu número', 'de 0 a 6.', 'font-size: 84px;') + DV + P('Eu te digo por onde começar no seu WhatsApp.') + CTA('Salva para refazer depois'), gap=44)

# ---------- TERÇA 08/12 21h · As 3 mensagens prontas (noite / Black) ----------
D = 's06-ter'
sl(f'{D}-m1.dc.html', 'Ter · 1 Capa', 'n', 'WhatsApp Business', '01/06',
   T('A ferramenta mais subestimada do WhatsApp:', 'a mensagem pronta.', 'margin-bottom: 24px;') + P('3 mensagens que todo negócio deveria ter configuradas. <b>Arrasta.</b>'), 'Onde fica', gap=36)
sl(f'{D}-m2.dc.html', 'Ter · 2 Onde fica', 'n', 'Onde fica', '02/06',
   T('Já vem no', 'WhatsApp Business.', 'margin-bottom: 16px;') + P('Em Ferramentas comerciais estão a mensagem de saudação, a mensagem de ausência e as respostas rápidas.') + P('<b>Sem pagar nada a mais e sem robô.</b>'), 'Mensagem 1')
sl(f'{D}-m3.dc.html', 'Ter · 3 Saudação', 'n', 'Mensagem 1 · Saudação', '03/06',
   EXE + CHAT('Cliente novo', ('Oi, quanto custa?', False), ('Oi! Aqui é da Loja Exemplo 👋 Para te atender rápido: 1) o que você procura? 2) para quando precisa? 3) é retirada ou entrega?', True)) + P('<b>Pergunta certa na primeira mensagem poupa várias idas e vindas.</b>', 'text-align: center;'), 'Mensagem 2', gap=24)
sl(f'{D}-m4.dc.html', 'Ter · 4 Ausência', 'n', 'Mensagem 2 · Ausência', '04/06',
   EXE + CHAT('Fora do horário', ('Vocês fazem entrega hoje?', False), ('Recebemos sua mensagem! Atendemos de segunda a sábado, das 9h às 18h. Amanhã cedo a gente te responde.', True)) + P('<b>O cliente sabe que foi visto e quando vai ter resposta.</b>', 'text-align: center;'), 'Mensagem 3', gap=24)
sl(f'{D}-m5.dc.html', 'Ter · 5 Resposta rápida', 'n', 'Mensagem 3 · Resposta rápida', '05/06',
   EXE + CHAT('Pergunta de sempre', ('Qual o prazo e a forma de pagamento?', False), ('/prazo → Entregamos em até 2 dias úteis. Pagamento no Pix, cartão ou boleto.', True)) + P('<b>Digite / e a resposta de sempre aparece pronta.</b>', 'text-align: center;'), 'Sua vez', gap=24)
sl(f'{D}-m6.dc.html', 'Ter · 6 CTA', 's', 'Sua vez', '06/06',
   T('Qual pergunta você', 'mais responde por dia?', 'font-size: 80px;') + DV + P('Comenta aqui. Ela é a sua primeira resposta rápida.') + CTA('Salva para configurar hoje'), gap=44)

# ---------- QUINTA 10/12 12h · Opinião do Lucas (collab; noite, meio em papel) ----------
D = 's06-qui'
sl(f'{D}-o1.dc.html', 'Qui · 1 Gancho', 'n fio', 'Opinião do Lucas', '01/03',
   T('A coisa que ninguém admite sobre atendimento:', 'o cliente não quer robô. Quer resposta.', 'margin-bottom: 24px;') + P('E muita empresa compra o robô antes de resolver isso.'), 'O que ele quer', gap=36)
sl(f'{D}-o2.dc.html', 'Qui · 2 O que ele quer', 'fio', 'O que o cliente quer', '02/03',
   T('3 coisas.', 'Nenhuma exige robô.', 'margin-bottom: 8px;') + STEPS(('Saber que foi visto', 'Um "recebemos, já te respondo" já muda tudo.'), ('Saber quando vai ter resposta', 'Prazo claro vale mais que resposta instantânea errada.'), ('Não repetir a história', 'Quem atende sabe o que ele já pediu antes.')), 'Por onde começar', gap=24)
sl(f'{D}-o3.dc.html', 'Qui · 3 Começo', 'n fio', 'Por onde começar', '03/03',
   T('Robô que enrola', 'irrita mais que demora.', 'margin-bottom: 16px;') + P('Comece pelo simples: aviso de recebido, prazo de resposta e uma pessoa que assume a conversa. A automação vem depois, em cima disso.') + P('<b>Você prefere falar com robô ou esperar uma pessoa? Comenta aqui.</b>'))

# ---------- SEXTA 11/12 8h · Acompanhar orçamento (graphite) ----------
D = 's06-sex'
sl(f'{D}-q1.dc.html', 'Sex · 1 Capa', 's', 'Orçamento no WhatsApp', '01/06',
   T('O método simples para acompanhar orçamento', 'sem parecer chato.', 'margin-bottom: 24px;') + P('3 toques e uma lista. <b>Arrasta.</b>'), 'O problema', gap=36)
sl(f'{D}-q2.dc.html', 'Sex · 2 Problema', 's', 'O problema', '02/06',
   T('Mandou o orçamento', 'e esperou.', 'margin-bottom: 24px;') + X('O cliente esqueceu ou ficou com dúvida', 'Você não lembra para quem mandou', 'O concorrente chamou de volta primeiro') + P('<b>Orçamento sem acompanhamento é venda deixada na mesa.</b>'), 'Os 3 toques', gap=20)
sl(f'{D}-q3.dc.html', 'Sex · 3 Os 3 toques', 's', 'Os 3 toques', '03/06',
   T('Um ritmo', 'combinado.', 'margin-bottom: 8px;') + STEPS(('Dia 0 · envie com validade', '"Este valor vale até sexta."'), ('Dia 2 · pergunte da dúvida', '"Ficou alguma dúvida no orçamento?"'), ('Dia 7 · último contato', '"Vence hoje. Quer que eu reserve?"')), 'A lista', gap=24)
sl(f'{D}-q4.dc.html', 'Sex · 4 A lista', 's', 'A lista', '04/06',
   T('Etiqueta em', 'cada conversa.', 'margin-bottom: 16px;') + P('O WhatsApp Business tem etiquetas. Crie três e marque cada cliente:') + '<div class="col" style="gap: 14px;">' + FAIXA('1', 'Orçamento enviado', 90) + FAIXA('2', 'Aguardando resposta', 90) + FAIXA('3', 'Fechou ou não fechou', 90) + '</div>', 'A virada', gap=20)
sl(f'{D}-q5.dc.html', 'Sex · 5 Virada', 'n', 'A virada', '05/06',
   T('Não é insistir.', 'É lembrar.', 'margin-bottom: 16px;') + P('Quem pediu orçamento estava interessado. Uma mensagem educada no dia certo ajuda o cliente a decidir.') + P('<b>E o "não" também é resposta: libera a sua lista.</b>'), 'Sua vez')
sl(f'{D}-q6.dc.html', 'Sex · 6 CTA', 's', 'Sua vez', '06/06',
   T('Quantos orçamentos', 'estão parados aí?', 'font-size: 84px;') + DV + P('Comenta aqui. E hoje mesmo manda o toque do dia 2.') + CTA('Salva para usar na segunda'), gap=44)

# ---------- STORIES ----------
story('s06-st-dom.dc.html', 'Story dom 06/12 13h', 'n', 'Teste rápido',
      T('Quantos dos 6 sinais', 'acontecem no seu WhatsApp?') + P('O teste completo está no post de hoje.') + '<div style="height: 380px;"></div>')
story('s06-st-sex.dc.html', 'Story sex 11/12 9h', 's', 'Post novo no feed',
      T('Quantos orçamentos', 'estão parados aí?') + P('3 toques e uma lista para acompanhar orçamento sem parecer chato.') + CTA('Veja no feed de hoje'))

print(len(FILES))
open(os.path.join(OUT, '_lista.txt'), 'w').write('\n'.join(FILES))
