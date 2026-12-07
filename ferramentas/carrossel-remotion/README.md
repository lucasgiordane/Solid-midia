# Carrossel animado do @lucasgiordane no Remotion

Decisão do Lucas em 06/12/2026: os carrosséis com vídeo passam a ser feitos no Remotion (antes: HTML + Playwright quadro a quadro, `ferramentas/post-card/`). Efeitos usados quando fazem sentido, não todos em toda página. **Carrossel sem som**: som (whoosh, impacto, batida) fica só para os Reels, porque a música que o Lucas põe no app cobre os detalhes.

O layout continua o do post-card aprovado (1080×1350, cabeçalho com foto, texto de cima parado, caixa preta 920×660 embaixo, rodapé). O que muda é o movimento dentro da caixa.

## Kit (`src/kit.tsx`)
| Peça | O que faz |
|---|---|
| `Pagina`, `PaginaCTA`, `Em` | página padrão e página final SUA VEZ/DIAGNÓSTICO |
| `useQuadro(true)` | regra da capa: no vídeo da página 1, o quadro 0 é a página pronta |
| `entra(f, ini, 'baixo'/'esq'/'dir'/'zoom')` | entrada com mola (easing) + motion blur proporcional à velocidade |
| `revela(f, ini, dur, 'x'/'y')` | mask reveal / wipe (o bloco aparece cortado) |
| `Palavras` | split text: palavras entram uma a uma |
| `conta(f, ini, alvo)` | número que conta até o valor (formato pt-BR) |
| `brilho(f)` | glow dourado pulsando |
| `MatchCut` | o ponto dourado do fim de uma página vira o 1º elemento da próxima |
| `Grao`, `Vinheta` | grão de filme e vinheta na caixa (automáticos) |
| pullback, paralaxe, track matte | exemplos em `src/posts/c20261206.tsx` (capa com câmera se afastando e bokeh em camadas; "olho da IA" revelando o exame) |

| `Mira` | colchetes de 4 cantos que se fecham em cima de um alvo (vermelho = achado/risco, dourado = destaque) |

Glitch: guardar para tema de golpe/hacker/risco; não usar em saúde ou tema sério de outro tipo.

## Catálogo de efeitos: quando usar
Usar o que fizer sentido para a história de cada página, não todos (pedido do Lucas em 06/12). Base de toda página: entradas com mola + motion blur, grão e vinheta.

| Efeito | Serve para | Exemplo |
|---|---|---|
| Easing com mola + motion blur | qualquer entrada de bloco, cartão, número | todas as páginas de 06/12 |
| Pullback (câmera se afasta) | abrir mostrando o detalhe e revelar a escala ("1 entre 4.000") | capa 06/12 |
| Paralaxe | dar profundidade ao fundo (bokeh, camadas andando em velocidades diferentes) | capa 06/12 |
| Varredura/busca | algo sendo analisado, procurado, lido: linha com glow, área varrida iluminada, HUD "ANALISANDO · %", contador que pula, etiqueta "ACHADO #NN", tremida curta a cada achado, "VARREDURA COMPLETA" no fim | capa 06/12 |
| Sinais vermelhos (`Mira`, anel que expande, ponto que brilha) | identificar alvo, risco, falha, achado; dourado para o destaque positivo | capa 06/12 (13 em vermelho, a massa de 2,3 cm em dourado) |
| Match cut | ligar uma página à próxima (o ponto dourado vira o 1º elemento) | páginas 2, 3 e 4 de 06/12 |
| Track matte / lente | "antes × depois", o que a IA vê e o olho não vê | página 3 de 06/12 |
| Mask reveal / wipe (`revela`) | cartões, citações, legendas de fonte | páginas 2, 4 e 5 |
| Split text (`Palavras`) | frase de impacto dentro da caixa | capa e página 2 |
| Número que conta (`conta`) | todo número grande | 13/13, 9 em 10, −44% |
| Glow (`brilho`) | 1 elemento por página, o principal | linha da varredura, 13/13, DIAGNÓSTICO |
| Glitch | só golpe, hacker, risco digital | Reels Alerta IA 05/12 |

## Estilo Explainer 3D (`src/tres.tsx`, pedido do Lucas em 07/12/2026)
Cenas em 3D de verdade (three.js via `@remotion/three`) dentro da caixa 920×660: objetos de formas simples e arredondadas, luz de estúdio suave, sombra, câmera que se move. Texto e marcações (mira, carimbo, cartões) ficam em HTML por cima.
| Peça | O que faz |
|---|---|
| `Cena` | palco 3D (luz, sombra, neblina, chão); recebe a câmera `{ pos, alvo, fov }` por quadro (pullback = interpolar a câmera) |
| `projeta(cam, [x,y,z])` | converte um ponto 3D em pixel da caixa, para pôr mira/carimbo/etiqueta HTML em cima do objeto |
| `Brinquedo` (urso, robô, coelho, panda), `Prateleira`, `Anel` | objetos prontos; `Anel` vermelho = alerta |
| `useTextura` | rótulo desenhado em canvas para colar numa face (ex.: caixa de produto) |
| `RoundedBox`, `mat` | caixa arredondada e material padrão |
Exemplo completo: `src/posts/c20261207.tsx` (brinquedos com IA: varredura numa prateleira 3D, esteira, escudo que some, caixa com lente, presente que abre). O `render.mjs` liga o WebGL sozinho (`swangle` na nuvem, `angle` no Mac; troque com `GL=`). Na nuvem, 6 páginas em 3D levam ~3,5 min.

Regras: o texto de cima fica parado; nada aparece antes da hora (conferir quadros no meio); nunca tom sobre tom; dado real com fonte e ilustração com selo; o vermelho é para achado/risco, não para decorar.

## Novo carrossel
1. Copie `src/posts/c20261206.tsx` para `src/posts/cAAAAMMDD.tsx`, troque o conteúdo e exporte `PAGINAS` (id, componente, segundos).
2. Registre em `src/Root.tsx`.
3. `npm install` (uma vez) e `node render.mjs cAAAAMMDD ../../lucas/AAAA-MM-DD-tema` → `slide-NN.mp4` (sem som) e `slide-NN.png` (último quadro). Só algumas páginas: `node render.mjs cAAAAMMDD <saida> 1,3`; só PNG: acrescente `--so-png`.
4. Conferir: PNG de cada página, 1º quadro do slide-01.mp4 (capa pronta) e alguns quadros no meio da animação (nada aparecendo antes da hora, texto legível, nunca tom sobre tom).
5. `npm run studio` abre o editor visual do Remotion (no Mac).

Na nuvem do Claude a Remotion não baixa o Chromium dela; o `render.mjs` usa o Chromium já instalado (`/opt/pw-browsers/...`) ou a variável `BROWSER`. A máquina tem 2 núcleos: 6 páginas levam ~2,5 min.
