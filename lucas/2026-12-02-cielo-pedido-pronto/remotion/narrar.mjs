// Gera a narração de cada cena com a voz clonada do Lucas (ElevenLabs) e atualiza o roteiro.json
// com a duração real de cada fala e o tempo de cada palavra (para a legenda na tela).
//
// Uso:
//   ELEVENLABS_API_KEY=... ELEVENLABS_VOICE_ID=... node narrar.mjs
//   node narrar.mjs --so 3        (refaz só a cena 3)
//
// Depois: npm run render  (o vídeo sai em saida/reels.mp4 com a voz e a legenda sincronizadas)
import fs from 'node:fs';

const KEY = process.env.ELEVENLABS_API_KEY;
const VOZ = process.env.ELEVENLABS_VOICE_ID;
const MODELO = process.env.ELEVENLABS_MODEL || 'eleven_multilingual_v2';
if (!KEY || !VOZ) {
  console.error('Defina ELEVENLABS_API_KEY e ELEVENLABS_VOICE_ID (o ID da sua voz clonada, em Voices > sua voz > ID).');
  process.exit(1);
}
const so = process.argv.includes('--so') ? Number(process.argv[process.argv.indexOf('--so') + 1]) : null;

const roteiro = JSON.parse(fs.readFileSync('roteiro.json', 'utf8'));
fs.mkdirSync('public/narracao', { recursive: true });

// junta os caracteres alinhados em palavras: [{p: 'palavra', i: inicio_s, f: fim_s}]
function palavras(al) {
  const out = [];
  let atual = null;
  al.characters.forEach((c, k) => {
    if (/\s/.test(c)) { if (atual) { out.push(atual); atual = null; } return; }
    if (!atual) atual = { p: '', i: al.character_start_times_seconds[k], f: 0 };
    atual.p += c;
    atual.f = al.character_end_times_seconds[k];
  });
  if (atual) out.push(atual);
  return out;
}

const cenas = roteiro.cenas;
for (let n = 0; n < cenas.length; n++) {
  if (so && so !== n + 1) continue;
  const c = cenas[n];
  const nome = `${String(n + 1).padStart(2, '0')}-${c.id}`;
  process.stdout.write(`cena ${n + 1} (${c.id})… `);
  const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${VOZ}/with-timestamps?output_format=mp3_44100_128`, {
    method: 'POST',
    headers: { 'xi-api-key': KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      text: c.fala,
      model_id: MODELO,
      // texto vizinho: mantém a entonação contínua entre as cenas
      previous_text: n > 0 ? cenas[n - 1].fala : undefined,
      next_text: n < cenas.length - 1 ? cenas[n + 1].fala : undefined,
      voice_settings: { stability: 0.5, similarity_boost: 0.85, style: 0.15, use_speaker_boost: true },
    }),
  });
  if (!r.ok) { console.error(`\nErro ${r.status}: ${await r.text()}`); process.exit(1); }
  const j = await r.json();
  fs.writeFileSync(`public/narracao/${nome}.mp3`, Buffer.from(j.audio_base64, 'base64'));
  const al = j.alignment;
  const fim = al.character_end_times_seconds.at(-1);
  c.audio = `narracao/${nome}.mp3`;
  c.palavras = palavras(al);
  c.duracao = Math.round((fim + roteiro.folga) * 100) / 100;
  console.log(`${fim.toFixed(1)} s`);
}
fs.writeFileSync('roteiro.json', JSON.stringify(roteiro, null, 2) + '\n');
const total = cenas.reduce((s, c) => s + c.duracao, 0);
console.log(`Pronto. Vídeo com ${total.toFixed(1)} s. Agora: npm run render`);
