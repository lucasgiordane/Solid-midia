import { loadFont } from '@remotion/fonts';
import { staticFile } from 'remotion';

// Troque para 'claro' se quiser o fundo Warm Ivory (pedido de 30/11: "sem fundo preto").
export const TEMA: 'escuro' | 'claro' = 'escuro';

const escuro = {
  fundo: '#101013', texto: '#F5F5F5', suave: '#C9CCD2', apagado: '#7C808A',
  cartao: '#F4F1EA', cartaoTexto: '#101013', linha: '#2A2C33', listra: 'rgba(221,169,79,.10)',
};
const claro = {
  fundo: '#F4F1EA', texto: '#101013', suave: '#3C4149', apagado: '#6B6F78',
  cartao: '#FFFFFF', cartaoTexto: '#101013', linha: '#D6CDBA', listra: 'rgba(166,117,45,.12)',
};
export const C = {
  ...(TEMA === 'escuro' ? escuro : claro),
  ouro: '#DDA94F', bronze: '#A6752D', vermelho: '#D9483B', verde: '#3FA66B', preto: '#101013',
};

export const F = { titulo: 'Manrope', texto: 'Inter', mono: 'IBM Plex Mono' };

const fontes: [string, string, number][] = [
  ['Manrope', 'manrope-latin-700-normal.woff2', 700],
  ['Manrope', 'manrope-latin-800-normal.woff2', 800],
  ['Inter', 'inter-latin-400-normal.woff2', 400],
  ['Inter', 'inter-latin-500-normal.woff2', 500],
  ['Inter', 'inter-latin-600-normal.woff2', 600],
  ['Inter', 'inter-latin-700-normal.woff2', 700],
  ['IBM Plex Mono', 'ibm-plex-mono-latin-500-normal.woff2', 500],
  ['IBM Plex Mono', 'ibm-plex-mono-latin-600-normal.woff2', 600],
];
for (const [family, arq, weight] of fontes) {
  loadFont({ family, url: staticFile(`fontes/${arq}`), weight: String(weight) });
}
