// Kit de carrossel @lucasgiordane no Remotion (aprovado pelo Lucas em 06/12/2026).
// Mesmo layout do post-card (1080x1350, cabeçalho, texto em cima parado, caixa 920x660 embaixo, rodapé);
// a caixa de baixo ganha motion de verdade: easing com mola, motion blur, pullback, paralaxe, match cut,
// máscara/track matte, wipe, split text, grão e brilho. Sem som no carrossel (som fica para os Reels).
// Regra da capa: no vídeo da página 1, o 1º quadro é a página pronta (Instagram usa como capa no grid).
import React from 'react';
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { loadFont } from '@remotion/fonts';

export const FPS = 30;
export const C = {
  fundo: '#F5F5F5', preto: '#101013', grafite: '#1E2025', grafite2: '#2A2D33', marfim: '#F4F1EA',
  ouro: '#DDA94F', bronze: '#A6752D', texto: '#1E2025', cinza: '#3C4149', apagado: '#A5A8AE',
  ponto: '#5B6070', vermelho: '#EF4444', rosa: '#FDECEC', ouroEsc: '#2A2416',
};
export const F = { titulo: 'Manrope', texto: 'Inter', mono: 'IBM Plex Mono' };
const fontes: [string, string, number][] = [
  ['Manrope', 'manrope-latin-700-normal.woff2', 700], ['Manrope', 'manrope-latin-800-normal.woff2', 800],
  ['Inter', 'inter-latin-400-normal.woff2', 400], ['Inter', 'inter-latin-500-normal.woff2', 500],
  ['Inter', 'inter-latin-600-normal.woff2', 600], ['Inter', 'inter-latin-700-normal.woff2', 700],
  ['IBM Plex Mono', 'ibm-plex-mono-latin-500-normal.woff2', 500], ['IBM Plex Mono', 'ibm-plex-mono-latin-600-normal.woff2', 600],
];
for (const [family, arq, weight] of fontes) loadFont({ family, url: staticFile(`fontes/${arq}`), weight: String(weight) });

// ---------- tempo ----------
// Quadro efetivo: na capa (pagina 1) o quadro 0 mostra o fim da animação.
export const useQuadro = (capa = false) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return capa && f === 0 ? durationInFrames - 1 : f;
};
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const ease = (f: number, ini: number, dur = 14, e = Easing.bezier(0.16, 1, 0.3, 1)) =>
  interpolate(f, [ini, ini + dur], [0, 1], { ...clamp, easing: e });
export const mola = (f: number, ini: number, cfg = { damping: 15, stiffness: 140, mass: 0.9 }) =>
  f < ini ? 0 : spring({ frame: f - ini, fps: FPS, config: cfg });
export const lerp = (p: number, a: number, b: number) => a + (b - a) * p;

// ---------- efeitos ----------
// Entrada com mola + motion blur (desfoque proporcional à velocidade, só enquanto se move).
export const entra = (f: number, ini: number, de: 'baixo' | 'esq' | 'dir' | 'zoom' = 'baixo', dist = 70): React.CSSProperties => {
  const p = mola(f, ini);
  const v = Math.abs(p - mola(f - 1, ini));
  const blur = Math.min(10, v * 120);
  const d = (1 - p) * dist;
  const t = de === 'baixo' ? `translateY(${d}px)` : de === 'esq' ? `translateX(${-d}px)` : de === 'dir' ? `translateX(${d}px)` : `scale(${0.7 + 0.3 * p})`;
  return { opacity: f < ini ? 0 : Math.min(1, p * 1.6), transform: t, filter: blur > 0.3 ? `blur(${blur.toFixed(1)}px)` : undefined };
};
// Revelação por máscara (wipe): o elemento aparece "cortado" da esquerda para a direita (ou de baixo para cima).
export const revela = (f: number, ini: number, dur = 16, dir: 'x' | 'y' = 'x'): React.CSSProperties => {
  const p = ease(f, ini, dur);
  return { clipPath: dir === 'x' ? `inset(0 ${(1 - p) * 100}% 0 0 round 12px)` : `inset(${(1 - p) * 100}% 0 0 0 round 12px)`, opacity: f < ini ? 0 : 1 };
};
// Número que conta até o valor, com easing.
export const conta = (f: number, ini: number, alvo: number, dur = 24, casas = 0) =>
  (alvo * ease(f, ini, dur, Easing.out(Easing.cubic))).toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas });
// Brilho dourado (glow) pulsando de leve.
export const brilho = (f: number, forca = 1, cor = '221,169,79') => {
  const a = (0.45 + 0.2 * Math.sin(f / 6)) * forca;
  return `0 0 ${18 * forca}px rgba(${cor},${a.toFixed(2)}), 0 0 ${44 * forca}px rgba(${cor},${(a * 0.45).toFixed(2)})`;
};

// Split text: palavras entram uma a uma, de baixo, com mola e blur.
export const Palavras: React.FC<{ texto: string; f: number; ini: number; passo?: number; destaque?: string[]; corDestaque?: string; style?: React.CSSProperties }> =
  ({ texto, f, ini, passo = 3, destaque = [], corDestaque = C.ouro, style }) => (
    <span style={style}>
      {texto.split(' ').map((w, k) => (
        <span key={k} style={{ display: 'inline-block', marginRight: '0.26em', ...entra(f, ini + k * passo, 'baixo', 30), color: destaque.includes(w.replace(/[.,!?]/g, '')) ? corDestaque : undefined }}>{w}</span>
      ))}
    </span>
  );

// Grão de filme sobre a caixa (muda a cada quadro, bem sutil).
export const Grao: React.FC<{ f: number; opacidade?: number }> = ({ f, opacidade = 0.09 }) => (
  <svg style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', pointerEvents: 'none', mixBlendMode: 'overlay', opacity: opacidade, zIndex: 20 }}>
    <filter id={`g${f % 8}`}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 8} stitchTiles="stitch" /><feColorMatrix type="saturate" values="0" /></filter>
    <rect width="100%" height="100%" filter={`url(#g${f % 8})`} />
  </svg>
);
// Vinheta: escurece as bordas da caixa, dá profundidade.
export const Vinheta = () => <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)', pointerEvents: 'none' }} />;

// Match cut: um círculo dourado no centro da caixa que vira o primeiro elemento da página
// (a página anterior termina num ponto dourado; esta começa nele).
export const MatchCut: React.FC<{ f: number; para: { x: number; y: number; r: number }; dur?: number }> = ({ f, para, dur = 16 }) => {
  const p = ease(f, 0, dur, Easing.inOut(Easing.cubic));
  if (p >= 1) return null;
  const x = lerp(p, 460, para.x), y = lerp(p, 330, para.y), r = lerp(p, 26, para.r);
  return <div style={{ position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: '50%', background: C.ouro, boxShadow: brilho(f, 1.2), zIndex: 15, opacity: 1 - ease(f, dur - 4, 4) }} />;
};

// colchetes de mira (4 cantos) que "fecham" em cima do ponto
export const Mira: React.FC<{ x: number; y: number; p: number; cor: string; lado?: number }> = ({ x, y, p, cor, lado = 13 }) => {
  const r = lado + (1 - p) * 34, c = 7;
  const cantos = [[-1, -1], [1, -1], [-1, 1], [1, 1]];
  return (
    <g opacity={Math.min(1, p * 2)}>
      {cantos.map(([sx, sy], i) => (
        <path key={i} d={`M${x + sx * r},${y + sy * (r - c)}V${y + sy * r}H${x + sx * (r - c)}`} fill="none" stroke={cor} strokeWidth={3} />
      ))}
    </g>
  );
};

export const Selo: React.FC<{ t: string; claro?: boolean }> = ({ t, claro }) => (
  <span style={{ position: 'absolute', right: 20, top: 18, zIndex: 25, fontFamily: F.mono, fontSize: 16, letterSpacing: '.12em', color: C.preto, background: claro ? C.marfim : C.ouro, borderRadius: 4, padding: '4px 10px' }}>{t}</span>
);
export const Fonte: React.FC<{ t: string }> = ({ t }) => (
  <span style={{ position: 'absolute', left: 26, bottom: 18, zIndex: 25, fontFamily: F.mono, fontSize: 16, color: C.apagado }}>{t}</span>
);

// ---------- a página ----------
// Texto de cima parado (regra do modelo); só a caixa anima.
export const Pagina: React.FC<{ pg: string; tag?: string; titulo: React.ReactNode; frase: React.ReactNode; rodape: string; f: number; children: React.ReactNode; grao?: boolean }> =
  ({ pg, tag, titulo, frase, rodape, f, children, grao = true }) => (
    <AbsoluteFill style={{ background: C.fundo, padding: '72px 80px 56px', boxSizing: 'border-box', display: 'flex', flexDirection: 'column', fontFamily: F.texto, color: C.preto }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 22 }}>
        <Img src={staticFile('lucas-avatar.jpg')} style={{ width: 116, height: 116, borderRadius: '50%', objectFit: 'cover' }} />
        <div style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
          <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 44, letterSpacing: '-0.01em' }}>Lucas Giordane</b>
          <span style={{ fontSize: 32, color: '#5B6070' }}>@lucasgiordane</span>
        </div>
      </div>
      <span style={{ position: 'absolute', top: 110, right: 80, fontFamily: F.mono, fontWeight: 500, fontSize: 26, color: C.cinza }}>{pg}</span>
      <div style={{ marginTop: 24, flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 22 }}>
        {tag && <span style={{ alignSelf: 'flex-start', fontWeight: 700, fontSize: 26, letterSpacing: '.18em', background: C.ouro, borderRadius: 4, padding: '8px 16px' }}>{tag}</span>}
        <p style={{ margin: 0, fontFamily: F.titulo, fontWeight: 800, fontSize: 46, lineHeight: 1.24 }}>{titulo}</p>
        <p style={{ margin: 0, fontSize: 36, lineHeight: 1.36, color: C.texto }}>{frase}</p>
      </div>
      <div style={{ marginTop: 24, height: 660, flex: 'none', borderRadius: 16, background: C.preto, position: 'relative', overflow: 'hidden', color: '#F5F5F5' }}>
        <Vinheta />
        {children}
        {grao && <Grao f={f} />}
      </div>
      <div style={{ marginTop: 14, display: 'flex', justifyContent: 'space-between', fontSize: 22, color: C.cinza }}>
        <span>{rodape}</span><i style={{ fontStyle: 'normal', fontWeight: 600, letterSpacing: '.24em', fontSize: 20 }}>SOLID BUSINESS</i>
      </div>
    </AbsoluteFill>
  );
export const Em: React.FC<{ children: React.ReactNode }> = ({ children }) => <span style={{ color: C.bronze }}>{children}</span>;

// Página final padrão (SUA VEZ + DIAGNÓSTICO digitando + comentário + direct).
export const PaginaCTA: React.FC<{ pg: string; pergunta: React.ReactNode; frase: React.ReactNode }> = ({ pg, pergunta, frase }) => {
  const f = useQuadro();
  const palavra = 'DIAGNÓSTICO';
  const n = Math.round(interpolate(f, [20, 52], [0, palavra.length], clamp));
  const cursor = f < 90 && Math.floor(f / 9) % 2 === 0;
  const cm = (ini: number, st: React.CSSProperties, ch: React.ReactNode) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16, background: C.grafite, border: '1px solid #3C4149', borderRadius: 14, padding: '14px 18px', ...st, ...entra(f, ini, 'baixo', 50) }}>{ch}</div>
  );
  return (
    <Pagina pg={pg} tag="SUA VEZ" titulo={pergunta} frase={frase} rodape="Comenta DIAGNÓSTICO ↓" f={f}>
      <div style={{ padding: '70px 40px 0', display: 'flex', flexDirection: 'column' }}>
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6, marginBottom: 14, ...entra(f, 6, 'zoom') }}>
          <span style={{ fontWeight: 600, fontSize: 22, letterSpacing: '.24em', color: C.apagado }}>COMENTE</span>
          <b style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 72, color: C.ouro, textShadow: brilho(f, 0.8), borderRight: `5px solid ${cursor ? C.ouro : 'transparent'}`, paddingRight: 4, minHeight: 90 }}>{palavra.slice(0, n)}</b>
        </div>
        {cm(60, { marginTop: 12 }, <><i style={{ width: 52, height: 52, borderRadius: '50%', background: '#3C4149', display: 'block' }} /><div style={{ display: 'flex', flexDirection: 'column', flex: 1 }}><b style={{ fontWeight: 600, fontSize: 19, color: C.apagado }}>seguidor</b><span style={{ fontFamily: F.mono, fontWeight: 600, color: C.ouro, fontSize: 28 }}>DIAGNÓSTICO</span></div><em style={{ fontStyle: 'normal', color: C.vermelho, fontSize: 30, ...entra(f, 78, 'zoom') }}>♥</em></>)}
        {cm(92, { marginTop: 12, marginLeft: 60 }, <><Img src={staticFile('lucas-avatar.jpg')} style={{ width: 52, height: 52, borderRadius: '50%', objectFit: 'cover' }} /><div style={{ display: 'flex', flexDirection: 'column' }}><b style={{ fontWeight: 600, fontSize: 19, color: C.apagado }}>lucasgiordane</b><span style={{ fontSize: 24 }}>Te chamei no direct! 📩</span></div></>)}
        <div style={{ marginTop: 14, marginLeft: 60, background: C.ouroEsc, border: `1px solid ${C.bronze}`, borderRadius: '14px 14px 4px 14px', padding: '14px 18px', display: 'flex', flexDirection: 'column', gap: 4, ...entra(f, 124, 'baixo', 50) }}>
          <small style={{ fontFamily: F.mono, fontSize: 15, color: C.ouro }}>direct · lucasgiordane</small>
          <span style={{ fontSize: 23, lineHeight: 1.35 }}>Oi! Me conta: qual é o seu negócio e o que mais trava hoje?</span>
        </div>
      </div>
    </Pagina>
  );
};
