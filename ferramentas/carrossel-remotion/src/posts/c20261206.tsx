// @lucasgiordane · 06/12/2026 · Modelo 3 CURIOSIDADE: "Uma IA achou todos os 13 cânceres de rim num rastreio".
// Fonte: Universidade de Cambridge (Early Cancer Institute), estudo RADAR na Nature Health, 04/12/2026
// (press release via EurekAlert e News-Medical); Yorkshire Kidney Screening Trial.
import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, F, Em, Fonte, MatchCut, Pagina, PaginaCTA, Palavras, Selo, brilho, conta, ease, entra, lerp, mola, revela, useQuadro } from '../kit';

const FONTE = 'Fonte: Universidade de Cambridge · Nature Health · 04/12/2026';
const ARR = 'Arraste →';
const cl = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// ---------- 1 · capa: pullback + varredura sobre 4.000 pontos ----------
const COLS = 100, ROWS = 40, SP = 8.4, GX = 39, GY = 52;
const W = 10 + (COLS - 1) * SP;
// 13 posições fixas (pseudoaleatórias, sem sobreposição)
const ALVOS = (() => {
  let s = 7; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const out: number[] = [];
  while (out.length < 13) {
    const k = Math.floor(r() * COLS * ROWS);
    const c = k % COLS, l = Math.floor(k / COLS);
    if (c < 4 || c > 95 || l < 2 || l > 37) continue;
    if (out.some((o) => Math.abs((o % COLS) - c) < 5 && Math.abs(Math.floor(o / COLS) - l) < 4)) continue;
    out.push(k);
  }
  return out.sort((a, b) => (a % COLS) - (b % COLS));
})();
const PONTOS = (() => {
  const a: string[] = [];
  for (let k = 0; k < COLS * ROWS; k++) {
    if (ALVOS.includes(k)) continue;
    a.push(`M${(5 + (k % COLS) * SP).toFixed(1)},${(5 + Math.floor(k / COLS) * SP).toFixed(1)}h0`);
  }
  return a.join('');
})();
const VARRE_INI = 34, VARRE_DUR = 80;
export const P1: React.FC = () => {
  const f = useQuadro(true);
  // pullback: começa colado num ponto e a câmera se afasta
  const foco = ALVOS[6];
  const fx = GX + 5 + (foco % COLS) * SP, fy = GY + 5 + Math.floor(foco / COLS) * SP;
  const pb = ease(f, 0, 34, Easing.inOut(Easing.cubic));
  const esc = lerp(pb, 3.2, 1);
  const vPb = Math.abs(ease(f, 0, 34, Easing.inOut(Easing.cubic)) - ease(f - 1, 0, 34, Easing.inOut(Easing.cubic)));
  const xScan = interpolate(f, [VARRE_INI, VARRE_INI + VARRE_DUR], [-14, W + 14], cl);
  const scanOn = f >= VARRE_INI && f <= VARRE_INI + VARRE_DUR + 6;
  const n13 = ALVOS.filter((k) => 5 + (k % COLS) * SP <= xScan).length;
  return (
    <Pagina pg="1/6" tag="CURIOSIDADE" f={f} rodape={ARR}
      titulo={<>Uma IA revisou quase 4 mil tomografias e achou <Em>todos os 13 cânceres de rim.</Em></>}
      frase="E ainda uma massa de 2,3 cm que tinha passado batido ↓">
      {/* paralaxe: bokeh dourado ao fundo, anda mais devagar que a grade */}
      {[[120, 90, 90], [760, 140, 120], [430, 520, 140], [860, 520, 80]].map(([x, y, r], k) => (
        <div key={k} style={{ position: 'absolute', left: x - r + Math.sin((f + k * 30) / 40) * 12, top: y - r - f * 0.08, width: 2 * r, height: 2 * r, borderRadius: '50%', background: 'radial-gradient(circle, rgba(221,169,79,.14), rgba(221,169,79,0) 70%)' }} />
      ))}
      <div style={{ position: 'absolute', left: 0, top: 0, width: 920, height: 660, transformOrigin: `${fx}px ${fy}px`, transform: `scale(${esc})`, filter: vPb > 0.004 ? `blur(${Math.min(2.5, vPb * 60).toFixed(1)}px)` : undefined }}>
        <svg style={{ position: 'absolute', left: GX, top: GY }} width={W} height={10 + (ROWS - 1) * SP}>
          <path d={PONTOS} stroke={C.ponto} strokeWidth={4.6} strokeLinecap="round" />
          {ALVOS.map((k) => {
            const x = 5 + (k % COLS) * SP, y = 5 + Math.floor(k / COLS) * SP;
            const t = VARRE_INI + (VARRE_DUR * (x + 14)) / (W + 28);
            const p = mola(f, t, { damping: 10, stiffness: 180, mass: 0.8 });
            const anel = ease(f, t, 22);
            return (
              <g key={k}>
                <circle cx={x} cy={y} r={2.3} fill={C.ponto} opacity={1 - p} />
                <circle cx={x} cy={y} r={8 + anel * 22} fill="none" stroke={C.ouro} strokeWidth={3} opacity={f < t ? 0 : (1 - anel) * 0.9} />
                <circle cx={x} cy={y} r={Math.max(0, 8 * p)} fill={C.ouro} style={{ filter: p > 0.1 ? 'drop-shadow(0 0 6px rgba(221,169,79,.9))' : undefined }} />
              </g>
            );
          })}
        </svg>
        {scanOn && (
          <div style={{ position: 'absolute', left: GX + xScan - 120, top: GY - 10, width: 126, height: 10 + (ROWS - 1) * SP + 20, background: 'linear-gradient(90deg, rgba(221,169,79,0), rgba(221,169,79,.22))' }}>
            <div style={{ position: 'absolute', right: 0, top: 0, bottom: 0, width: 6, borderRadius: 3, background: C.ouro, boxShadow: brilho(f, 1.3) }} />
          </div>
        )}
      </div>
      <div style={{ position: 'absolute', left: 44, right: 44, top: 422, display: 'flex', justifyContent: 'space-between', fontFamily: F.mono, fontSize: 19, color: C.apagado, opacity: ease(f, 30, 12) }}>
        <span>cada ponto = 1 pessoa · quase 4.000</span>
        <span><b style={{ color: C.ouro }}>●</b> câncer de rim confirmado <b style={{ color: C.ouro }}>{n13}</b></span>
      </div>
      <div style={{ position: 'absolute', left: 44, right: 44, top: 470, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 28 }}>
        <b style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 124, color: C.ouro, lineHeight: 1, textShadow: brilho(f, 0.45), ...entra(f, 116, 'zoom') }}>{conta(f, 116, 13, 18)}/13</b>
        <Palavras f={f} ini={126} passo={2} texto="a IA achou todos, em exames feitos para olhar o pulmão" destaque={['todos']} style={{ fontSize: 27, lineHeight: 1.3, maxWidth: 420 }} />
      </div>
      <Selo t="ILUSTRAÇÃO" />
      <Fonte t={FONTE} />
    </Pagina>
  );
};

// ---------- 2 · silencioso: 10 pessoas, 9 sem sintoma ----------
const Pessoa: React.FC<{ on?: boolean; f: number }> = ({ on, f }) => (
  <div style={{ width: 62, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 4 }}>
    <i style={{ width: 34, height: 34, borderRadius: '50%', background: on ? C.ouro : C.ponto, display: 'block', boxShadow: on ? brilho(f, 0.9) : undefined }} />
    <u style={{ width: 56, height: 54, borderRadius: '28px 28px 8px 8px', background: on ? C.ouro : C.ponto, display: 'block' }} />
  </div>
);
export const P2: React.FC = () => {
  const f = useQuadro();
  return (
    <Pagina pg="2/6" f={f} rodape={ARR}
      titulo={<>1. O câncer de rim é silencioso. <Em>Não existe "mamografia" para ele.</Em></>}
      frase="Quando dá sinal, muitas vezes já está avançado.">
      <MatchCut f={f} para={{ x: 96 + 9 * 74 + 31, y: 147, r: 17 }} />
      <div style={{ position: 'absolute', left: 96, top: 130, display: 'flex', gap: 12 }}>
        {Array.from({ length: 10 }, (_, j) => (
          <div key={j} style={j === 9 ? { opacity: f >= 14 ? 1 : 0 } : entra(f, 8 + j * 4, 'baixo', 60)}><Pessoa on={j === 9} f={f} /></div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: 44, right: 44, top: 270, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 26 }}>
        <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 104, color: C.ouro, lineHeight: 1, whiteSpace: 'nowrap', ...entra(f, 56, 'zoom') }}>{conta(f, 56, 9, 16)} em 10</b>
        <Palavras f={f} ini={66} passo={2} texto="cânceres de rim em fase inicial não dão nenhum sintoma" destaque={['nenhum', 'sintoma', 'dão', 'não']} style={{ fontSize: 27, lineHeight: 1.3, maxWidth: 400, fontWeight: 500 }} />
      </div>
      <div style={{ position: 'absolute', left: 44, right: 44, top: 440, display: 'flex', gap: 16 }}>
        {[['Sem exame simples', 'não há teste de sangue ou urina para rastrear', false, 96], ['Achado por acaso', 'costuma aparecer em exame feito por outro motivo', true, 110]].map(([t, s, g, ini]) => (
          <div key={t as string} style={{ flex: 1, background: g ? C.ouro : C.marfim, color: C.preto, borderRadius: 12, padding: '18px 20px', display: 'flex', flexDirection: 'column', gap: 6, ...revela(f, ini as number, 16) }}>
            <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 27 }}>{t}</b>
            <span style={{ fontSize: 20, color: g ? C.preto : C.cinza, lineHeight: 1.3 }}>{s}</span>
          </div>
        ))}
      </div>
      <Fonte t={FONTE} />
    </Pagina>
  );
};

// ---------- 3 · o truque: lente da IA (track matte) sobre o exame sem contraste ----------
const CX = 460, CY = 230, RX = 300, RY = 170; // corte de tomografia (elipse)
const Tomo: React.FC<{ ia?: boolean }> = ({ ia }) => (
  <svg width={920} height={660} style={{ position: 'absolute', left: 0, top: 0 }}>
    <defs>
      <radialGradient id={ia ? 'ga' : 'gb'} cx="50%" cy="50%" r="60%"><stop offset="0%" stopColor={ia ? '#5A5F6A' : '#43474F'} /><stop offset="75%" stopColor="#24262C" /><stop offset="100%" stopColor="#101013" /></radialGradient>
    </defs>
    <ellipse cx={CX} cy={CY} rx={RX} ry={RY} fill={`url(#${ia ? 'ga' : 'gb'})`} />
    <ellipse cx={CX} cy={CY + 40} rx={36} ry={36} fill={ia ? '#B9BEC7' : '#7D828B'} />
    <ellipse cx={CX - 150} cy={CY} rx={50} ry={78} fill={ia ? '#C9CDD4' : '#868B94'} />
    <ellipse cx={CX + 150} cy={CY} rx={50} ry={78} fill={ia ? '#C9CDD4' : '#868B94'} />
    <circle cx={CX + 166} cy={CY + 28} r={22} fill={ia ? C.marfim : '#8F949D'} stroke={ia ? C.ouro : 'none'} strokeWidth={5} />
  </svg>
);
export const P3: React.FC = () => {
  const f = useQuadro();
  // trajeto da lente: rim esquerdo → coluna → rim direito, para no tumor
  const p = ease(f, 26, 70, Easing.inOut(Easing.cubic));
  const lx = interpolate(p, [0, 0.45, 1], [CX - 150, CX, CX + 166]);
  const ly = interpolate(p, [0, 0.45, 1], [CY - 20, CY + 60, CY + 28]);
  const lr = interpolate(f, [16, 30], [0, 92], cl);
  const trava = mola(f, 100, { damping: 9, stiffness: 200, mass: 0.7 });
  return (
    <Pagina pg="3/6" f={f} rodape={ARR}
      titulo={<>2. O truque: <Em>achar o tumor no exame mais simples.</Em></>}
      frase="Os exames eram de fumantes e ex-fumantes no rastreio de pulmão.">
      <MatchCut f={f} para={{ x: lx, y: ly, r: 40 }} dur={16} />
      <div style={{ position: 'absolute', inset: 0, ...entra(f, 0, 'zoom', 0) }}>
        <Tomo />
        {/* track matte: dentro da lente aparece a "visão da IA" */}
        <div style={{ position: 'absolute', inset: 0, clipPath: `circle(${lr}px at ${lx}px ${ly}px)` }}><Tomo ia /></div>
        <div style={{ position: 'absolute', left: lx - lr, top: ly - lr, width: 2 * lr, height: 2 * lr, borderRadius: '50%', border: `4px solid ${C.ouro}`, boxShadow: brilho(f, 1), boxSizing: 'border-box', opacity: lr > 2 ? 1 : 0 }} />
        <span style={{ position: 'absolute', left: lx + lr * 0.72, top: ly - lr - 6, fontFamily: F.mono, fontSize: 18, color: C.preto, background: C.ouro, borderRadius: 4, padding: '3px 8px', opacity: ease(f, 30, 10) }}>olho da IA</span>
        <div style={{ position: 'absolute', left: CX + 166 - 40, top: CY + 28 - 40, width: 80, height: 80, borderRadius: '50%', border: `6px solid ${C.vermelho}`, boxSizing: 'border-box', opacity: f >= 100 ? 1 : 0, transform: `scale(${2 - trava})` }} />
        <span style={{ position: 'absolute', left: CX + 196, top: CY + 120, fontFamily: F.titulo, fontWeight: 800, fontSize: 26, color: '#F5F5F5', background: C.vermelho, borderRadius: 8, padding: '6px 12px', ...entra(f, 108, 'esq', 30) }}>A IA marca</span>
      </div>
      <div style={{ position: 'absolute', left: 44, top: 60, display: 'flex', flexDirection: 'column', gap: 4, ...entra(f, 8, 'esq', 40) }}>
        <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 25 }}>Sem contraste</b>
        <span style={{ fontSize: 19, color: C.apagado, maxWidth: 190, lineHeight: 1.3 }}>exame comum, sem tinta na veia: o tumor quase some</span>
      </div>
      <p style={{ position: 'absolute', left: 44, right: 44, top: 452, margin: 0, fontSize: 24, lineHeight: 1.32, color: '#F5F5F5', background: C.ouroEsc, border: `1px solid ${C.bronze}`, borderRadius: 12, padding: '16px 20px', ...revela(f, 124, 18) }}>
        Treino: <b style={{ color: C.ouro }}>{conta(f, 128, 1300, 20)} pares de tomografias</b>, com e sem contraste. Assim a IA aprendeu a ver o que o olho quase não vê.
      </p>
      <Selo t="ILUSTRAÇÃO" />
      <Fonte t={FONTE} />
    </Pagina>
  );
};

// ---------- 4 · placar ----------
const Barra: React.FC<{ f: number; ini: number; rot: string; n: number; tot: number; ouro?: boolean; nota?: string }> = ({ f, ini, rot, n, tot, ouro, nota }) => (
  <div style={{ opacity: ease(f, ini - 4, 8) }}>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 10 }}>
      <span style={{ fontSize: 26 }}>{rot}</span>
      <b style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 40, color: ouro ? C.ouro : C.marfim, textShadow: ouro ? brilho(f, 0.6) : undefined }}>{conta(f, ini, n, tot * 3)} de {tot}</b>
    </div>
    <div style={{ height: 52, borderRadius: 10, background: C.grafite2, display: 'flex', gap: 4, padding: 4, boxSizing: 'border-box' }}>
      {Array.from({ length: tot }, (_, j) => {
        const p = j < n ? mola(f, ini + j * 3, { damping: 12, stiffness: 200, mass: 0.6 }) : 0;
        return <i key={j} style={{ flex: 1, borderRadius: 6, display: 'block', background: '#3C4149', position: 'relative', overflow: 'hidden' }}>
          <span style={{ position: 'absolute', inset: 0, background: ouro ? C.ouro : C.marfim, transform: `scaleY(${p})`, transformOrigin: 'bottom', borderRadius: 6 }} />
        </i>;
      })}
    </div>
    {nota && <p style={{ margin: '8px 0 0', fontSize: 21, color: C.apagado, opacity: ease(f, ini + tot * 3, 10) }}>{nota}</p>}
  </div>
);
export const P4: React.FC = () => {
  const f = useQuadro();
  return (
    <Pagina pg="4/6" f={f} rodape={ARR}
      titulo={<>3. O placar. <Em>Nenhum câncer confirmado ficou para trás.</Em></>}
      frase="Teste com exames reais de quase 4.000 pessoas no Reino Unido.">
      <MatchCut f={f} para={{ x: 44 + 30, y: 120, r: 22 }} dur={14} />
      <div style={{ position: 'absolute', left: 44, right: 44, top: 46, display: 'flex', flexDirection: 'column', gap: 22 }}>
        <Barra f={f} ini={14} rot="Cânceres de rim confirmados" n={13} tot={13} ouro />
        <Barra f={f} ini={60} rot="Tumores benignos" n={5} tot={5} />
        <Barra f={f} ini={84} rot="Lesões para investigar" n={4} tot={8} nota="As 4 que escaparam tinham até 18 mm." />
      </div>
      <p style={{ position: 'absolute', left: 44, right: 44, top: 486, margin: 0, fontSize: 24, lineHeight: 1.32, color: '#F5F5F5', background: C.ouroEsc, border: `1px solid ${C.bronze}`, borderRadius: 12, padding: '16px 20px', ...revela(f, 128, 18) }}>
        <b style={{ color: C.ouro }}>Bônus:</b> marcou uma massa de 2,3 cm que o rastreio original não tinha visto. A pessoa está em acompanhamento.
      </p>
      <Fonte t={FONTE} />
    </Pagina>
  );
};

// ---------- 5 · por que importa + cuidado ----------
export const P5: React.FC = () => {
  const f = useQuadro();
  const chip = (g: boolean, ini: number, n: number, t: string, de: 'esq' | 'dir') => (
    <div style={{ flex: 1, background: g ? C.ouro : C.marfim, color: C.preto, borderRadius: 12, padding: '18px 22px', display: 'flex', flexDirection: 'column', gap: 4, ...entra(f, ini, de, 120) }}>
      <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 68, lineHeight: 1.05 }}>−{conta(f, ini + 4, n, 22)}%</b>
      <span style={{ fontSize: 20, color: g ? C.preto : C.cinza, lineHeight: 1.3 }}>{t}</span>
    </div>
  );
  const caixa = (dk: boolean, ini: number, t: string, s: string) => (
    <div style={{ flex: 1, background: dk ? C.ouroEsc : C.marfim, border: dk ? `3px solid ${C.ouro}` : 'none', color: dk ? C.ouro : C.preto, borderRadius: 12, padding: '18px 10px', textAlign: 'center', display: 'flex', flexDirection: 'column', gap: 6, boxShadow: dk ? brilho(f, 0.5) : undefined, ...revela(f, ini, 14) }}>
      <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 27 }}>{t}</b>
      <span style={{ fontSize: 19, color: dk ? C.marfim : C.cinza }}>{s}</span>
    </div>
  );
  return (
    <Pagina pg="5/6" f={f} rodape="Arraste: falta uma pergunta →"
      titulo={<>4. A IA não substitui o médico. <Em>Ela diz onde ele deve olhar primeiro.</Em></>}
      frase="Os números de custo vêm de simulação, não do hospital.">
      <div style={{ position: 'absolute', left: 44, right: 44, top: 0, bottom: 56, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 24 }}>
        <div style={{ display: 'flex', gap: 16 }}>{chip(true, 6, 44, 'no custo do rastreio, se a IA fizer a triagem', 'esq')}{chip(false, 18, 29, 'na radiação de exames extras', 'dir')}</div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          {caixa(false, 58, 'IA olha todos', 'e marca os suspeitos')}
          <span style={{ fontSize: 40, fontWeight: 800, color: C.ouro, opacity: ease(f, 72, 8), transform: `translateX(${(1 - ease(f, 72, 12)) * -20}px)` }}>→</span>
          {caixa(true, 80, 'Médico decide', 'foca no que foi marcado')}
        </div>
        <div style={{ display: 'flex', gap: 16, alignItems: 'center', background: C.rosa, border: `4px solid ${C.vermelho}`, borderRadius: 12, padding: '14px 20px', color: C.preto, ...revela(f, 116, 18, 'y') }}>
          <i style={{ fontStyle: 'normal', flex: 'none', width: 46, height: 46, borderRadius: '50%', background: C.vermelho, color: '#F5F5F5', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.titulo, fontWeight: 800, fontSize: 28 }}>!</i>
          <div><b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 25, lineHeight: 1.2, display: 'block' }}>"Precisamos de mais validação antes de usar no dia a dia."</b>
            <span style={{ fontSize: 19, color: C.cinza }}>Dr. Zeyu Gao, Universidade de Cambridge</span></div>
        </div>
      </div>
      <Selo t="SIMULAÇÃO" claro />
      <Fonte t={FONTE} />
    </Pagina>
  );
};

export const P6: React.FC = () => (
  <PaginaCTA pg="6/6" pergunta={<>Você deixaria uma IA dar <Em>a primeira olhada nos seus exames?</Em></>}
    frase={<><b>Comenta DIAGNÓSTICO</b> que eu te chamo no direct e a gente vê onde a IA faz triagem no seu negócio. Salva para não perder.</>} />
);

export const PAGINAS = [
  { id: 'p1', c: P1, s: 6.5 }, { id: 'p2', c: P2, s: 6 }, { id: 'p3', c: P3, s: 6.5 },
  { id: 'p4', c: P4, s: 6.5 }, { id: 'p5', c: P5, s: 6.5 }, { id: 'p6', c: P6, s: 7 },
];
