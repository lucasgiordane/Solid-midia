#!/usr/bin/env python3
# Gera as peças da semana 13 a 19/12 no padrão do canvas Solid · Instagram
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

# ---------- TERÇA 15/12 8h · Antes do recesso (noite / Black em todos) ----------
D = 's13-ter'
sl(f'{D}-r1.dc.html', 'Ter · 1 Capa', 'n', 'Fim de ano', '01/06',
   T('Antes de fechar para o recesso,', 'configure estas 4 coisas.', 'margin-bottom: 24px;') + P('Senão o cliente chama, ninguém responde e ele compra de outro. <b>Arrasta.</b>'), 'O problema', gap=36)
sl(f'{D}-r2.dc.html', 'Ter · 2 Problema', 'n', 'O problema', '02/06',
   T('Recesso sem aviso', 'parece empresa fechada de vez.', 'margin-bottom: 24px;') + X('O cliente manda mensagem e fica sem resposta', 'O Google mostra "aberto" e ele bate na porta fechada', 'O pedido que chegou no dia 23 some até janeiro') + P('<b>Dá para evitar tudo isso em 20 minutos.</b>'), 'Passos 1 e 2', gap=20)
sl(f'{D}-r3.dc.html', 'Ter · 3 Passos 1 e 2', 'n', 'Passos 1 e 2', '03/06',
   T('Avise quem', 'chamar.', 'margin-bottom: 8px;') + STEPS(('Mensagem de ausência programada', 'WhatsApp Business › Ferramentas comerciais › Mensagem de ausência. Programe para as datas do recesso.'), ('Horário especial no Google', 'No Perfil da Empresa no Google, cadastre o horário de funcionamento especial dos dias fechados.')), 'Passos 3 e 4', gap=24)
sl(f'{D}-r4.dc.html', 'Ter · 4 Passos 3 e 4', 'n', 'Passos 3 e 4', '04/06',
   T('Avise antes', 'e retome depois.', 'margin-bottom: 8px;') + STEPS(('Aviso uma semana antes', 'Story, status e um post com as datas. Quem precisa compra antes.'), ('Lista de quem chamou', 'Etiqueta "responder em janeiro" em cada conversa do recesso. No primeiro dia, você chama todo mundo.')), 'Um exemplo', gap=24)
sl(f'{D}-r5.dc.html', 'Ter · 5 Exemplo', 'n', 'Um exemplo', '05/06',
   EXE + CHAT('Durante o recesso', ('Oi, vocês estão abertos?', False), ('Oi! A Loja Exemplo está em recesso de 24/12 a 04/01. Sua mensagem ficou registrada e a gente te responde no dia 05/01. Boas festas!', True)) + P('<b>Data de volta + "ficou registrada" = cliente que espera.</b>', 'text-align: center;'), 'Sua vez', gap=24)
sl(f'{D}-r6.dc.html', 'Ter · 6 CTA', 'n', 'Sua vez', '06/06',
   T('Você vai fechar', 'no fim de ano?', 'font-size: 84px;') + DV + P('Comenta as datas do seu recesso. E configura ainda esta semana.') + CTA('Salva para configurar hoje'), gap=44)

# ---------- QUINTA 17/12 18h · Opinião do Lucas (collab; papel, fecho noite) ----------
D = 's13-qui'
sl(f'{D}-o1.dc.html', 'Qui · 1 Gancho', '', 'Opinião do Lucas', '01/03',
   T('A verdade brutal sobre o plano de 2027:', 'lista de 20 metas não sai do papel.', 'margin-bottom: 24px;') + P('Todo dezembro é igual: a lista nasce cheia e em fevereiro ninguém lembra dela.'), 'O que eu faria', gap=36)
sl(f'{D}-o2.dc.html', 'Qui · 2 O que eu faria', '', 'O que eu faria', '02/03',
   T('Uma coisa só.', 'Com número e dia.', 'margin-bottom: 8px;') + STEPS(('Escolha o que mais trava', 'O gargalo que hoje mais tira tempo ou dinheiro.'), ('Dê um número para ele', 'Por exemplo: responder todo orçamento em até 2 horas.'), ('Olhe toda segunda', '5 minutos para ver se o número andou.')), 'A virada', gap=24)
sl(f'{D}-o3.dc.html', 'Qui · 3 Virada', 'n', 'A virada', '03/03',
   T('Uma coisa resolvida', 'vale mais que 20 começadas.', 'margin-bottom: 16px;') + P('Quando ela estiver de pé, aí sim escolha a próxima.') + P('<b>Qual seria a sua uma coisa de 2027? Comenta aqui.</b>'))

# ---------- SEXTA 18/12 12h · Revisão do ano (graphite em todos) ----------
D = 's13-sex'
sl(f'{D}-v1.dc.html', 'Sex · 1 Capa', 's', 'Revisão do ano', '01/06',
   T('Como parar de complicar a revisão do ano:', '5 perguntas, 30 minutos.', 'margin-bottom: 24px;') + P('Abra um caderno, o extrato e o WhatsApp. <b>Arrasta.</b>'), 'O dinheiro', gap=36)
sl(f'{D}-v2.dc.html', 'Sex · 2 Dinheiro', 's', 'Perguntas 1 e 2', '02/06',
   T('Olhe o', 'dinheiro.', 'margin-bottom: 16px;') + NN(1, 'O que mais vendeu? E o que mais deixou margem? Nem sempre é o mesmo.', 'Em que mês o caixa apertou, e por quê?'), 'O cliente', gap=24)
sl(f'{D}-v3.dc.html', 'Sex · 3 Cliente', 's', 'Perguntas 3 e 4', '03/06',
   T('Olhe o', 'cliente.', 'margin-bottom: 16px;') + NN(3, 'Onde o cliente mais esperou ou reclamou?', 'Quem comprava e sumiu? Você sabe o motivo?'), 'O seu tempo', gap=24)
sl(f'{D}-v4.dc.html', 'Sex · 4 Tempo', 's', 'Pergunta 5', '04/06',
   T('Olhe o', 'seu tempo.', 'margin-bottom: 16px;') + NN(5, 'Que tarefa repetida mais tomou o seu tempo neste ano?') + P('<b>É forte candidata a sair das suas mãos em 2027.</b>'), 'A virada', gap=24)
sl(f'{D}-v5.dc.html', 'Sex · 5 Virada', 's', 'A virada', '05/06',
   T('5 respostas.', '1 decisão.', 'margin-bottom: 16px;') + P('Das cinco, escolha a que mais incomodou. Ela é a primeira coisa a arrumar em janeiro.') + P('<b>Revisão que não vira decisão é só lembrança.</b>'), 'Sua vez')
sl(f'{D}-v6.dc.html', 'Sex · 6 CTA', 's', 'Sua vez', '06/06',
   T('Qual resposta', 'mais te incomodou?', 'font-size: 84px;') + DV + P('Comenta aqui. E reserva 30 minutos ainda este mês.') + CTA('Salva para fazer no fim de semana'), gap=44)

# ---------- SÁBADO 19/12 18h · Teste "sem você" (noite em todos) ----------
D = 's13-sab'
sl(f'{D}-t1.dc.html', 'Sáb · 1 Capa', 'n', 'Teste rápido', '01/05',
   T('Ninguém te prepara para essa parte de ter empresa:', 'tirar férias.', 'margin-bottom: 24px;') + P('Sua empresa aguenta uma semana sem você? <b>Conte quantos destes sinais acontecem aí.</b>'), 'Os sinais', gap=36)
sl(f'{D}-t2.dc.html', 'Sáb · 2 Sinais 1 a 3', 'n', 'Sinais 1 a 3', '02/05',
   T('Marque os que', 'acontecem aí.', 'margin-bottom: 16px;') + CHK(['Só você sabe passar preço e orçamento', 'O WhatsApp da empresa é o seu celular pessoal', 'Ninguém mais sabe pagar fornecedor ou conferir o Pix']), 'Mais 3')
sl(f'{D}-t3.dc.html', 'Sáb · 3 Sinais 4 a 6', 'n', 'Sinais 4 a 6', '03/05',
   T('Continue', 'contando.', 'margin-bottom: 16px;') + CHK(['O passo a passo do pedido à entrega não está escrito em lugar nenhum', 'A equipe te liga para decidir coisa pequena', 'Você só sabe quanto entrou e saiu abrindo o banco']), 'O resultado')
sl(f'{D}-t4.dc.html', 'Sáb · 4 Resultado', 'n', 'O resultado', '04/05',
   T('Quantos', 'você marcou?', 'margin-bottom: 16px;') + '<div class="col" style="gap: 14px;">' + FAIXA('0–1', 'Pode descansar. A empresa anda sem você', 130) + FAIXA('2–3', 'Antes de sair, escreva o passo a passo do que só você faz', 130) + FAIXA('4–6', 'Hoje a empresa é você. Em janeiro, tire 1 tarefa das suas mãos', 130) + '</div>', 'Sua vez', gap=20)
sl(f'{D}-t5.dc.html', 'Sáb · 5 CTA', 'n', 'Sua vez', '05/05',
   T('Comenta o seu número', 'de 0 a 6.', 'font-size: 84px;') + DV + P('Eu te digo qual tarefa tirar das suas mãos primeiro.') + CTA('Envia para quem não tira férias'), gap=44)

# ---------- STORIES (sugestão) ----------
story('s13-st-ter.dc.html', 'Story ter 15/12 9h', 'n', 'Post novo no feed',
      T('Vai fechar', 'no fim de ano?') + P('4 coisas para configurar antes do recesso, para o cliente não ficar sem resposta.') + CTA('Veja no feed de hoje'))
story('s13-st-sab.dc.html', 'Story sáb 19/12 18h30', 'n', 'Teste rápido',
      T('Sua empresa aguenta', 'uma semana sem você?') + P('O teste completo está no post de hoje.') + '<div style="height: 380px;"></div>')

print(len(FILES))
open(os.path.join(OUT, '_lista.txt'), 'w').write('\n'.join(FILES))
