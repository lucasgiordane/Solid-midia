# Reels 07/12 · ALERTA IA #02: brinquedos que conversam com IA (gancho para pais)

Série **ALERTA IA** (EP. 01 em 05/12), 1080×1920, feito no **Remotion** (pasta `remotion/`) com as **cenas 3D** do carrossel de 07/12 (three.js via `@remotion/three`, `remotion/src/tres.tsx`). Pedido do Lucas em 07/12: "transformar em um reels com gancho de medo / atenção dos pais".
Prévia sem voz: `reels-previa.mp4` (~52 s, tempos estimados). Capa: `capa-reels.png` (é o 1º quadro do vídeo).

## Roteiro da narração (7 cenas, ~52 s)
| # | Tela | Fala |
|---|---|---|
| 1 Gancho | "PAI, MÃE: ATENÇÃO NESTE NATAL" + "Brinquedo que conversa com IA ensinou, em teste, onde achar **fósforo e faca**." + urso 3D com luz vermelha e mira | "Pai, mãe: tem brinquedo de criança que conversa com IA e, em teste, ensinou onde achar fósforo e faca." |
| 2 Teste | "7 brinquedos testados" + robô 3D com escudo que some; barra curta ✓ / longa ✕ (SIMULAÇÃO) | "Um grupo de consumidores dos Estados Unidos testou sete desses brinquedos. Em conversa curta, o filtro segurava. Em conversa longa, sumia." |
| 3 Achados | 4 linhas com carimbo ⚠ ALERTA + "O relatório não diz qual brinquedo deu cada resposta." | "Teve brinquedo entrando em assunto sexual e dando o passo a passo pra achar fósforo, faca e água sanitária." |
| 4 Lojas | cartões Amazon e eBay (04/12) + prateleira 3D com carimbos RETIRADO | "A Amazon tirou a maioria do ar e agora exige aprovação prévia. O eBay proibiu no mundo todo." |
| 5 Letras miúdas | caixa 3D "3+" girando + lente "16–18 anos" | "E tinha anúncio dizendo três anos ou mais, com dezesseis a dezoito anos nas letras miúdas." |
| 6 Checklist | 4 perguntas numeradas | "Antes de comprar, pergunta: precisa de internet pra conversar? Diz qual IA usa e pra onde vai a voz da criança? Tem controle dos pais? E a idade bate com as letras miúdas?" |
| 7 Sua vez | "Manda para quem está comprando presente." + botão Enviar + "Tem loja de brinquedo?" + DIAGNÓSTICO digitando | "Manda esse vídeo pra quem tá comprando presente. E se você tem loja de brinquedo, comenta DIAGNÓSTICO que eu te respondo." |

A fala fica em `remotion/roteiro.json`. Mudou o texto ali, o vídeo acompanha.

## Passo a passo no Mac (Claude Code ou Terminal)
A narração com a voz clonada precisa rodar no Mac: daqui da nuvem o acesso ao ElevenLabs é bloqueado.
1. `git pull` no repositório e entre em `lucas/2026-12-07-reels-brinquedos-ia/remotion`.
2. `npm install`
3. `ELEVENLABS_API_KEY=sua_chave ELEVENLABS_VOICE_ID=id_da_voz npm run narrar` → cria `public/narracao/01-gancho.mp3` … `07-suavez.mp3` e grava no `roteiro.json` a duração real e o tempo de cada palavra (a legenda sincroniza sozinha). Refazer só uma cena: `node narrar.mjs --so 4`.
4. `npm run studio` para assistir com a voz; `npm run render` → `saida/reels.mp4` (no Mac o WebGL usa `angle`, já configurado).
5. Publicar pelo app/Edits: música bem baixa por baixo da voz. Marcar **"Rótulo de IA"** (voz sintética) e dizer na legenda que a narração é com a voz gerada por IA.

Pedido pronto para colar no Claude Code do Mac:
> No repositório Solid-midia, entre em `lucas/2026-12-07-reels-brinquedos-ia/remotion`, rode `npm install`, gere a narração com a minha voz clonada (`npm run narrar`, com as minhas variáveis ELEVENLABS_API_KEY e ELEVENLABS_VOICE_ID) e renderize com `npm run render`. Depois abra `saida/reels.mp4` e confira se a legenda está sincronizada com a voz.

Sem voz clonada: dá para publicar a prévia com a sua voz gravada por cima no Edits (o texto da tabela é o roteiro) ou só com música, já que a legenda na tela conta a história.

## Cuidados aplicados
- "Em teste": quem conversou com os brinquedos foram os testadores do PIRG, não uma criança real.
- Fósforo, faca, água sanitária e assunto sexual não são atribuídos a nenhum brinquedo na tela (as fontes só nomeiam Alilo e GoLabs no tema sexual); a cena 3 diz isso.
- "Filtro some em conversa longa": constatação do PIRG; o escudo e a barra são simulação (sem minutos inventados).
- Amazon: "a maioria" e "aprovação prévia" (porta-voz, via PIRG e HotHardware); sem data exata. eBay: 04/12 (Mashable).
- "3+" × "16 a 18": da carta da coalizão liderada pela Fairplay (via HotHardware); a caixa é ilustração com nome inventado.
- Sem falas reais dos brinquedos.

## Legenda
Pai, mãe: tem brinquedo de criança que conversa com IA e, em teste, ensinou onde achar fósforo e faca. ⚠️🧸

O grupo de consumidores PIRG, dos EUA, testou 7 brinquedos com IA no relatório anual "Trouble in Toyland". Em conversa curta, o filtro segurava. Em conversa longa, sumia: teve brinquedo entrando em assunto sexual e dando passo a passo para achar fósforo, faca e água sanitária.

A Amazon tirou a maioria do ar e passou a exigir aprovação prévia. O eBay proibiu no mundo todo (04/12). E teve anúncio dizendo "3+" com "16 a 18 anos" nas letras miúdas.

Antes de comprar, pergunte:
1. Precisa de internet para conversar?
2. Diz qual IA usa e para onde vai a voz da criança?
3. Tem controle dos pais e histórico das conversas?
4. A idade da caixa bate com a das letras miúdas?

📤 Manda para quem está comprando presente.
Tem loja de brinquedo? Comenta DIAGNÓSTICO que eu te respondo.

Fontes: U.S. PIRG Education Fund (Trouble in Toyland, 41ª ed.), HotHardware e Mashable, dez/2026. Imagens: ilustração e simulação. Narração com a minha voz gerada por IA.

#inteligenciaartificial #brinquedos #natal #pais #segurancadigital

Horário sugerido: amanhã, ter 08/12, 18h30 (padrão de Reels do processo; hoje às 18h já sai o carrossel do mesmo tema). Se preferir só um dos dois hoje, o Reels alcança mais quem não segue.

Fontes abertas:
- https://pirg.org/edfund/media-center/breaking-news-amazon-de-lists-ai-chatbot-toys-for-children/
- https://hothardware.com/news/amazon-purges-ai-chatbot-toys-that-told-kids-where-to-find-knives-and-matches
- https://www.yahoo.com/news/us/articles/ebay-prohibits-sale-ai-chatbot-000551303.html (Mashable)
