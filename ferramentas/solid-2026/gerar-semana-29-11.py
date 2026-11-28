#!/usr/bin/env python3
# Gera as peças da semana 29/11 a 05/12 no padrão do canvas Solid · Instagram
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

# ---------- TERÇA 01/12 18h · Reels de quadros (noite) ----------
D = 's29-ter'
reel(f'{D}-v1.dc.html', 'Ter · Reels 1', 'n', 'Faz a conta', '1/5',
     T('Quanto custa', 'uma tarefa repetida?') + P('Faz a conta comigo.'), 'Veja até o fim')
reel(f'{D}-v2.dc.html', 'Ter · Reels 2', 'n', 'O exemplo', '2/5',
     EXE + T('30 minutos', 'por dia.') + P('Conferir pagamento, copiar pedido, responder a mesma pergunta.'), 'A conta')
reel(f'{D}-v3.dc.html', 'Ter · Reels 3', 'n', 'A conta', '3/5',
     EXE + '<div class="col" style="gap: 20px;"><div class="tile"><span class="cs">30 min × 22 dias úteis</span><span class="v">11 h/mês</span></div><div class="tile bl"><span class="cs">11 h × 12 meses</span><span class="v">132 h/ano</span></div></div>' + P('<b>Mais de 3 semanas de trabalho de 40 horas.</b>'), 'A virada')
reel(f'{D}-v4.dc.html', 'Ter · Reels 4', 's', 'A virada', '4/5',
     T('E isso é', 'uma tarefa só.') + P('Quantas assim existem no seu negócio?'), 'Sua vez')
reel(f'{D}-v5.dc.html', 'Ter · Reels 5', 'n', 'Sua vez', '5/5',
     T('Anote as tarefas', 'que se repetem.') + P('A que mais toma tempo é a primeira candidata a sair das suas mãos.') + CTA('Comente DIAGNÓSTICO'))

# ---------- QUINTA 03/12 8h · Opinião do Lucas (collab, papel) ----------
D = 's29-qui'
sl(f'{D}-o1.dc.html', 'Qui · 1 Gancho', '', 'Opinião do Lucas', '01/03',
   T('Se eu fosse automatizar uma coisa só,', 'começaria pelo WhatsApp.', 'margin-bottom: 24px;') + P('Parece pequeno. <b>Mas é por lá que o cliente chama.</b>'), '3 motivos', gap=36)
sl(f'{D}-o2.dc.html', 'Qui · 2 Motivos', '', 'Por quê', '02/03',
   T('3 motivos.', None, 'margin-bottom: 8px;') + STEPS(('É onde o cliente chega', 'Pedido, dúvida e orçamento caem no mesmo lugar.'), ('Demora custa venda', 'Quem espera demais pergunta para outro.'), ('Nada fica registrado', 'Sem registro, não dá para chamar o cliente de volta.')), 'O primeiro passo', gap=24)
sl(f'{D}-o3.dc.html', 'Qui · 3 Primeiro passo', 'n', 'O primeiro passo', '03/03',
   T('Resposta na hora', 'e registro de quem chamou.', 'margin-bottom: 16px;') + P('Não precisa de robô que conversa sozinho. Uma mensagem de boas-vindas com as perguntas certas e uma lista de quem chamou já mudam a semana.') + P('<b>E você, começaria por onde? Comenta aqui.</b>'))

# ---------- SEXTA 04/12 21h · Agente de IA (graphite) ----------
D = 's29-sex'
sl(f'{D}-a1.dc.html', 'Sex · 1 Capa', 's', 'Agentes de IA', '01/06',
   T('O que quase todo mundo entende errado', 'sobre agente de IA.', 'margin-bottom: 24px;') + P('Nem robô que resolve tudo, nem coisa de empresa grande. <b>Arrasta.</b>'), 'Os dois erros')
sl(f'{D}-a2.dc.html', 'Sex · 2 Erros', 's', 'Os dois erros', '02/06',
   T('Dois jeitos de', 'travar.', 'margin-bottom: 24px;') + X('Achar que ele resolve tudo sozinho', 'Achar que é só para empresa grande') + P('Um compra demais. O outro não testa nada.'), 'O que é', gap=20)
sl(f'{D}-a3.dc.html', 'Sex · 3 O que é', 's', 'O que é', '03/06',
   T('Um assistente que segue', 'as regras que você escreveu.', 'margin-bottom: 16px;') + P('Ele usa as suas informações, como preços, prazos e perguntas frequentes, para fazer uma tarefa que se repete.') + P('<b>Sem regra escrita, não tem agente bom.</b>'), 'O que ele faz')
sl(f'{D}-a4.dc.html', 'Sex · 4 Faz', 's', 'O que ele faz bem', '04/06',
   T('Tarefa repetida,', 'com regra clara.', 'margin-bottom: 8px;') + N('Responde as perguntas de todo dia, com as suas respostas', 'Organiza pedido e orçamento numa planilha', 'Lembra o cliente do pagamento ou do retorno', 'Resume o dia para você numa mensagem'), 'O que fica com você', gap=20)
sl(f'{D}-a5.dc.html', 'Sex · 5 Não faz', 's', 'O que fica com você', '05/06',
   T('Decisão', 'continua sendo sua.', 'margin-bottom: 24px;') + X('Decidir preço e desconto', 'Resolver reclamação séria', 'Responder o que ninguém ensinou a ele') + P('<b>Alguém da equipe confere. Sempre.</b>'), 'Sua vez', gap=20)
sl(f'{D}-a6.dc.html', 'Sex · 6 CTA', 's', 'Sua vez', '06/06',
   T('Que tarefa você', 'daria para um agente?', 'font-size: 84px;') + DV + P('Comenta aqui. Eu te digo se ela já está pronta ou se precisa de processo antes.') + CTA('Salva para mostrar à equipe'), gap=44)

# ---------- SÁBADO 05/12 8h · Exercício de 15 minutos (noite, fio) ----------
D = 's29-sab'
sl(f'{D}-b1.dc.html', 'Sáb · 1 Capa', 'n fio', 'Exercício de 15 minutos', '01/04',
   T('A maneira mais fácil de descobrir', 'o que automatizar.', 'margin-bottom: 24px;') + P('Um caderno e 15 minutos. <b>Arrasta.</b>'), 'Os 3 passos', gap=36)
sl(f'{D}-b2.dc.html', 'Sáb · 2 Passos', 'n fio', 'Os 3 passos', '02/04',
   T('Pegue a semana', 'que passou.', 'margin-bottom: 8px;') + STEPS(('Liste o que você repetiu', 'Tudo que fez mais de 2 vezes.'), ('Anote o tempo de cada um', 'Mesmo que seja no chute.'), ('Circule o que mais toma tempo', 'É a sua candidata número 1.')), 'Um exemplo', gap=24)
sl(f'{D}-b3.dc.html', 'Sáb · 3 Exemplo', 'fio', 'Um exemplo', '03/04',
   EXE + T('A lista de', 'uma semana.', 'margin-bottom: 8px;') + '<div class="col" style="gap: 14px;">' + FAIXA('40 min', 'Responder preço no WhatsApp') + FAIXA('20 min', 'Conferir Pix no extrato') + FAIXA('15 min', 'Copiar pedido para a planilha') + '</div>' + P('Por dia. <b>Candidata nº 1: responder preço.</b>'), 'Sua vez', gap=22)
sl(f'{D}-b4.dc.html', 'Sáb · 4 CTA', 'n fio', 'Sua vez', '04/04',
   T('Qual é a sua', 'candidata nº 1?', 'font-size: 84px;') + DV + P('Comenta aqui. Se quiser olhar com calma, comenta DIAGNÓSTICO.') + CTA('Salva para fazer hoje'), gap=44)

# ---------- DOMINGO 29/11 20h · Processo antes da ferramenta (extra, formato C) ----------
D = 's29-dom'
sl(f'{D}-c1.dc.html', 'Dom · 1 Capa', 'n fio', 'Processo', '01/06',
   T('Não caia nessa armadilha:', 'automatizar antes de ter processo.', 'margin-bottom: 24px;') + P('Acontece muito. <b>Arrasta.</b>'), 'O erro')
sl(f'{D}-c2.dc.html', 'Dom · 2 O erro', 'n fio', 'O erro', '02/06',
   T('Comprar a ferramenta', 'antes de olhar o processo.', 'margin-bottom: 24px;') + X('Assina 3 ferramentas e usa uma', 'Ninguém sabe quem faz o quê', 'O sistema repete a bagunça, só que mais rápido'), 'O custo', gap=20)
sl(f'{D}-c3.dc.html', 'Dom · 3 O custo', 'n fio', 'O custo', '03/06',
   T('Automatizar bagunça', 'só acelera a bagunça.', 'margin-bottom: 16px;') + P('Se o pedido chega pelo WhatsApp, vai para o caderno e some no meio do caminho, nenhuma ferramenta resolve.') + P('<b>Ela só faz o erro chegar mais rápido.</b>'), 'A ordem certa')
sl(f'{D}-c4.dc.html', 'Dom · 4 A ordem certa', 'fio', 'A ordem certa', '04/06',
   T('Primeiro o processo.', 'Depois a ferramenta.', 'margin-bottom: 8px;') + STEPS(('Desenhe', 'Do pedido à entrega, passo a passo.'), ('Corte', 'O que ninguém usa sai antes de automatizar.'), ('Automatize', 'Só o passo que se repete toda semana.'), ('Meça', 'Um número para saber se melhorou.')), 'O que é processo', gap=24)
sl(f'{D}-c5.dc.html', 'Dom · 5 Virada', 'fio', 'O que é processo', '05/06',
   T('Processo é o passo a passo', 'que qualquer um da equipe segue.', 'margin-bottom: 16px;') + P('Se só você sabe fazer, ainda não é processo. É costume.') + P('<b>E costume não se automatiza.</b>'), 'Sua vez')
sl(f'{D}-c6.dc.html', 'Dom · 6 CTA', 's fio', 'Sua vez', '06/06',
   T('Qual processo da sua empresa', 'só existe na sua cabeça?', 'font-size: 80px;') + DV + P('Comenta aqui. É por ele que a gente começa.') + CTA('Salva para olhar com a equipe'), gap=44)

print(len(FILES))
open(os.path.join(OUT, '_lista.txt'), 'w').write('\n'.join(FILES))
