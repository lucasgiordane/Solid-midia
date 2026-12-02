# Reels 02/12 · Cielo: de 50 para 12 dias arrumando o pedido antes

Modelo 5 · Raio-X, vídeo 1080×1920 feito no **Remotion** (pasta `remotion/`), narrado com a **voz clonada do Lucas**.
Prévia sem voz: `reels-previa.mp4` (43,5 s, tempos estimados). Capa: `capa-reels.png` (é o 1º quadro do vídeo).

Fonte: TI Inside, 23/11/2026 (números informados pela Cielo; Carlos Alves, VP de Tecnologia e Negócios):
https://tiinside.com.br/23/11/2026/cielo-reduz-em-76-o-tempo-de-desenvolvimento-de-novas-funcionalidades-com-agentes-de-ia/

## Roteiro da narração (6 cenas, ~40 s)
| # | Tela | Fala |
|---|---|---|
| 1 | Cartão CIELO · TI INSIDE · 23/11 + 50,5 → 12,3 dias | "A Cielo cortou de cinquenta para doze dias o tempo de lançar uma função nova. E o segredo não foi o agente de IA fazer o trabalho." |
| 2 | Raio-X do fluxo (ILUSTRAÇÃO): preparação em vermelho, "ia e voltava" | "Antes, mais da metade dos pedidos passava de trinta dias só na preparação. Faltava informação, e o pedido ia e voltava." |
| 3 | Checklist do agente: 6 itens sendo marcados; um falta e volta | "Aí eles puseram um agente na porta. Antes de alguém começar, ele confere: qual é o problema, que evidência tem, quais são as regras, como saber se ficou pronto, se tem protótipo e qual métrica vai medir. Faltou alguma coisa? Volta na hora, antes de virar retrabalho." |
| 4 | Barras: 51,2% → 0% acima de 30 dias; 50,5 → 12,3 dias | "Resultado: nenhum pedido passou de trinta dias nessa fase. E o tempo médio caiu de cinquenta vírgula cinco para doze vírgula três dias." |
| 5 | A frase, com nome e cargo | "O vice-presidente da Cielo resumiu assim: o ganho não veio de criar agentes. Veio de redesenhar como uma decisão de produto é preparada." |
| 6 | SUA VEZ + DIAGNÓSTICO | "E no seu negócio? Quantas vezes um orçamento ou uma ordem de serviço volta porque faltou informação? Comenta DIAGNÓSTICO que eu te respondo." |

A fala fica em `remotion/roteiro.json` (números por extenso, para a voz sintética ler certo). Mudou o texto ali, o vídeo acompanha.

## Passo a passo
1. **Clonar a voz (uma vez só)** no ElevenLabs: Voices → Add voice → Instant Voice Clone. Suba 1 a 2 minutos de você falando natural, sem música nem eco (pode ser um áudio de WhatsApp longo, gravado em lugar quieto). A clonagem não está no plano gratuito. Copie o **Voice ID** da voz criada e gere uma **API key** (Settings → API Keys).
2. **Gerar a narração:** na pasta `remotion/`:
   ```
   npm install
   ELEVENLABS_API_KEY=sua_chave ELEVENLABS_VOICE_ID=id_da_voz npm run narrar
   ```
   Cria `public/narracao/01-gancho.mp3` … `06-suavez.mp3`, mede cada fala e grava no `roteiro.json` a duração e o tempo de cada palavra. Não gostou de uma cena? `node narrar.mjs --so 3` refaz só a 3.
3. **Conferir e ajustar:** `npm run studio` abre o vídeo no navegador com a voz, para assistir e mexer.
4. **Exportar:** `npm run render` → `saida/reels.mp4` com a voz, a legenda palavra por palavra sincronizada e a capa no 1º quadro.
   Se preferir gravar a narração você mesmo ou usar outro clonador: salve os 6 MP3 com esses nomes em `public/narracao/`, ponha `"audio": "narracao/01-gancho.mp3"` e a duração em segundos em cada cena do `roteiro.json`.
5. **Publicar pelo app:** música bem baixa por baixo da voz. Como a voz é sintética, marque **"Rótulo de IA"** nas configurações avançadas do post (o Instagram pede isso para áudio realista feito com IA).

Fundo escuro por padrão. Para Warm Ivory, troque `TEMA` para `'claro'` em `remotion/src/tema.ts`.

## Cuidados aplicados
- Todos os números são da Cielo (autodeclarados), citados com fonte em todas as cenas. Período exato da comparação e tamanho da amostra não foram divulgados.
- O fluxo de 4 etapas da cena 2 é ilustração (selo ILUSTRAÇÃO); a Cielo não publicou o fluxo.
- A frase da cena 5 é a citação literal publicada pela TI Inside.

## Legenda
De 50 para 12 dias para lançar uma função nova. E não foi a IA fazendo o trabalho. 👇

A Cielo contou (TI Inside, 23/11) que o tempo médio para lançar uma funcionalidade caiu de 50,5 para 12,3 dias.

O gargalo estava antes de começar: mais da metade dos pedidos passava de 30 dias só na preparação. Faltava informação, e o pedido ia e voltava.

O que eles fizeram: um agente na porta. Antes de alguém pôr a mão, ele confere se o pedido diz qual é o problema, que evidência existe, quais são as regras, como saber se ficou pronto, se tem protótipo e qual métrica vai medir. Faltou? Volta na hora.

Depois disso, nenhum pedido passou de 30 dias nessa fase.

"O ganho não veio de criar agentes, veio de redesenhar como uma decisão de produto é preparada." (Carlos Alves, VP de Tecnologia e Negócios da Cielo)

Na sua empresa, quantas vezes um orçamento ou uma ordem de serviço volta porque faltou informação?

💬 Comenta DIAGNÓSTICO que eu te respondo e a gente olha o seu caso.

Números informados pela Cielo à TI Inside (23/11/2026). Narração com a minha voz gerada por IA.

#agentesdeia #inteligenciaartificial #processos #gestão #automação

Horário sugerido: hoje, qua 02/12, 21h (teste de horários, semana 2).
