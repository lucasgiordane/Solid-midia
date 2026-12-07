// Uso: node render.mjs <post> <pasta-saida> [paginas, ex.: 1,3] [--so-png]
// Gera slide-NN.mp4 (sem som) e slide-NN.png (último quadro = página pronta) de cada página do carrossel.
import { bundle } from '@remotion/bundler';
import { getCompositions, renderMedia, renderStill } from '@remotion/renderer';
import path from 'node:path';
import fs from 'node:fs';
const [post, saida, so, flag] = process.argv.slice(2);
if (!post || !saida) { console.error('uso: node render.mjs <post> <pasta-saida> [paginas] [--so-png]'); process.exit(1); }
const soPng = [so, flag].includes('--so-png');
const sel = so && so !== '--so-png' ? so.split(',').map(Number) : null;
fs.mkdirSync(saida, { recursive: true });
// Na nuvem do Claude: Chromium já instalado (a Remotion não consegue baixar o dela). No Mac: deixe vazio.
const local = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const browserExecutable = process.env.BROWSER || (fs.existsSync(local) ? local : undefined);
// WebGL (páginas em 3D com @remotion/three): 'angle' no Mac; na nuvem sem GPU, GL=swangle (padrão aqui).
const chromiumOptions = { gl: process.env.GL || (fs.existsSync(local) ? 'swangle' : 'angle') };
const serveUrl = await bundle({ entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public') });
const comps = (await getCompositions(serveUrl, { browserExecutable, chromiumOptions })).filter((c) => c.id.startsWith(post + '-'));
for (const [i, comp] of comps.entries()) {
  const n = i + 1;
  if (sel && !sel.includes(n)) continue;
  const nome = path.join(saida, `slide-${String(n).padStart(2, '0')}`);
  await renderStill({ composition: comp, serveUrl, output: nome + '.png', frame: comp.durationInFrames - 1, browserExecutable, chromiumOptions });
  if (!soPng) await renderMedia({ composition: comp, serveUrl, codec: 'h264', crf: 18, muted: true, outputLocation: nome + '.mp4', browserExecutable, chromiumOptions });
  console.log('ok', nome);
}
