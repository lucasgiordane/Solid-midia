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

Glitch: guardar para tema de golpe/hacker/risco; não usar em saúde ou tema sério de outro tipo.

## Novo carrossel
1. Copie `src/posts/c20261206.tsx` para `src/posts/cAAAAMMDD.tsx`, troque o conteúdo e exporte `PAGINAS` (id, componente, segundos).
2. Registre em `src/Root.tsx`.
3. `npm install` (uma vez) e `node render.mjs cAAAAMMDD ../../lucas/AAAA-MM-DD-tema` → `slide-NN.mp4` (sem som) e `slide-NN.png` (último quadro). Só algumas páginas: `node render.mjs cAAAAMMDD <saida> 1,3`; só PNG: acrescente `--so-png`.
4. Conferir: PNG de cada página, 1º quadro do slide-01.mp4 (capa pronta) e alguns quadros no meio da animação (nada aparecendo antes da hora, texto legível, nunca tom sobre tom).
5. `npm run studio` abre o editor visual do Remotion (no Mac).

Na nuvem do Claude a Remotion não baixa o Chromium dela; o `render.mjs` usa o Chromium já instalado (`/opt/pw-browsers/...`) ou a variável `BROWSER`. A máquina tem 2 núcleos: 6 páginas levam ~2,5 min.
