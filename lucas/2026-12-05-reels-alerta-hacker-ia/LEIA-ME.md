# Reels 05/12 · ALERTA IA #01: a ferramenta de segurança que virou arma de hacker

Modelo novo **"ALERTA IA"** (série numerada), 1080×1920, feito no **Remotion** (pasta `remotion/`), para narrar com a **voz clonada do Lucas**.
Prévia sem voz: `reels-previa.mp4` (42,5 s, tempos estimados). Capa: `capa-reels.png` (é o 1º quadro do vídeo).

## O que tem de novo neste modelo (pesquisa de tendências, 05/12)
- Série numerada com a mesma abertura ("⚠ ALERTA IA · EP. 01" + barra de andamento no topo): séries numeradas com abertura reconhecível estão entre os formatos que mais crescem (Newengen, Revid, Anijam).
- Gancho legível no 1º quadro e em até 3 s; o 1º quadro já é a capa pronta.
- Pouca coisa escrita por cena, a ideia-chave grande na tela, legível sem som (Revid: vídeos com a frase principal na tela e menos fala corrida performam melhor).
- Motion: corte em "chicote" (desliza com desfoque) + flash em cada troca de cena, glitch RGB nas palavras de perigo, zoom de impacto ("soco") nos números e palavras-chave, vinheta vermelha pulsando nas cenas de risco, terminal que "vira" de autorizado para criminoso, carimbos NÃO ✕ entrando um a um, legenda palavra por palavra com pulo.
- Emoção forte (medo/indignação) performa melhor que conteúdo "agradável" (Revid, dados do TikTok).

## Roteiro da narração (6 cenas, ~42 s)
| # | Tela | Fala |
|---|---|---|
| 1 Gancho | "FEITA PARA PROTEGER / VIROU ARMA." com glitch + selo "GOVERNO DOS EUA · ALERTA DE 30/11/2026" | "Uma ferramenta feita pra proteger empresas virou arma de hacker. E com IA, ela invade quase sozinha." |
| 2 Origem | Terminal: ferramenta ARTEX, julho/2026, teste de segurança, autorização SIM → vira NENHUMA / CRIMINOSOS | "Ela se chama Artex. Foi lançada em julho pra testar a segurança de sistemas, com autorização. Em poucas semanas, criminosos já estavam usando." |
| 3 Alerta | Cartão CISA 30/11 + alvos: órgãos federais, governos estaduais e locais, serviços essenciais | "No dia trinta de novembro, a agência de cibersegurança dos Estados Unidos avisou: já respondeu a várias invasões feitas com agentes de IA como esse, contra órgãos do governo e serviços essenciais." |
| 4 Detalhe | 5 ferramentas, cada uma com "NÃO ✕" + "0 de 5 checam no código" | "E o detalhe mais assustador: uma análise mostrou que nenhuma das cinco ferramentas desse tipo confere, no código, se quem está usando tem permissão pra atacar." |
| 5 Proteger | Checklist: atualizar rápido, senha + segundo fator, acesso mínimo, backup fora da rede testado | "O básico que as agências recomendam: atualizar rápido, senha com segundo fator, cada pessoa só com o acesso que precisa, e backup fora da rede, testado." |
| 6 Sua vez | "Se um agente desses batesse na sua porta hoje, aguentaria?" + DIAGNÓSTICO digitando | "Se um agente desses batesse na porta da sua empresa hoje, ela aguentaria? Comenta DIAGNÓSTICO que eu te respondo." |

A fala fica em `remotion/roteiro.json`. Mudou o texto ali, o vídeo acompanha.

## Passo a passo no Mac (Claude Code ou Terminal)
A narração com a voz clonada precisa rodar no Mac: daqui da nuvem o acesso ao ElevenLabs é bloqueado.
1. `git pull` no repositório e entre em `lucas/2026-12-05-reels-alerta-hacker-ia/remotion`.
2. `npm install`
3. `ELEVENLABS_API_KEY=sua_chave ELEVENLABS_VOICE_ID=id_da_voz npm run narrar` → cria `public/narracao/01-gancho.mp3` … `06-suavez.mp3` e grava no `roteiro.json` a duração real e o tempo de cada palavra (a legenda sincroniza sozinha). Refazer só uma cena: `node narrar.mjs --so 4`.
4. `npm run studio` para assistir com a voz; `npm run render` → `saida/reels.mp4`.
5. Publicar pelo app/Edits: música bem baixa por baixo da voz (áudio original ou biblioteca comercial). Marcar **"Rótulo de IA"** (voz sintética) e dizer na legenda que a narração é com a voz gerada por IA.

Pedido pronto para colar no Claude Code do Mac:
> No repositório Solid-midia, entre em `lucas/2026-12-05-reels-alerta-hacker-ia/remotion`, rode `npm install`, gere a narração com a minha voz clonada (`npm run narrar`, com as minhas variáveis ELEVENLABS_API_KEY e ELEVENLABS_VOICE_ID) e renderize com `npm run render`. Depois abra `saida/reels.mp4` e confira se a legenda está sincronizada com a voz.

## Cuidados aplicados
- Fatos: alerta da CISA de 30/11/2026 (via TechTimes 02/12 e Forbes 03/12): "numerosas" invasões com frameworks de agentes de IA contra agências federais, governos estaduais e locais e infraestrutura crítica; a CISA não disse quantas nem quais órgãos e não atribuiu autoria.
- Artex: lançado em julho como ferramenta de teste de segurança autorizado; uso criminoso em semanas (Cisco Talos, via TechTimes).
- "0 de 5 checam permissão no código": análise da Elastic (via TechTimes), não da CISA; dito na fala como "uma análise".
- Fora do vídeo de propósito: atribuição à China (feita por Microsoft/Google/Amazon, a China nega), invasão à CIA/FBI (relatada pelo NYT), "12 mil cópias" e "menos de 3 horas" (fontes lidas só em parte).
- Sem tutorial de ataque: nenhum comando, nenhum passo de invasão; o terminal é ilustrativo.
- "Quase sozinha": os frameworks rodam como agentes e alguns vêm com a aprovação humana desligada (Elastic).

## Legenda
Uma ferramenta feita para proteger empresas virou arma de hacker. E com IA, ela invade quase sozinha. ⚠️

O nome é Artex. Foi lançada em julho para testar a segurança de sistemas, com autorização. Em poucas semanas, criminosos já estavam usando.

No dia 30/11, a agência de cibersegurança dos EUA (CISA) avisou que já respondeu a várias invasões feitas com agentes de IA como esse, contra órgãos do governo e serviços essenciais.

O detalhe que mais me assustou: segundo uma análise da Elastic, nenhuma das 5 ferramentas desse tipo confere no código se quem está usando tem permissão para atacar. A regra é só um texto.

O básico que segura: atualizar rápido, senha com segundo fator, cada pessoa só com o acesso de que precisa e backup fora da rede, testado.

Se um agente desses batesse na porta da sua empresa hoje, ela aguentaria?

💬 Comenta DIAGNÓSTICO que eu te respondo e a gente olha o seu caso.

Fontes: CISA, alerta de 30/11/2026 (via TechTimes e Forbes); Cisco Talos e Elastic (via TechTimes). Narração com a minha voz gerada por IA.

#inteligenciaartificial #ciberseguranca #hacker #agentesdeia #segurancadigital

Horário sugerido: amanhã, dom 06/12, 18h30 (padrão de Reels do processo). Hoje já sai o carrossel do Raio-X às 18h.

Fontes abertas:
- https://www.techtimes.com/articles/331988/20261202/ai-hacking-tools-fuel-attacks-us-governments-cisa-says-five-frameworks-skip-permission-checks.htm
- https://www.forbes.com/sites/larsdaniel/2026/12/03/cisa-warns-of-ai-agent-attacks-on-government-critical-infrastructure/
