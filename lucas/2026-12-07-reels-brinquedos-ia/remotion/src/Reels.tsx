// @lucasgiordane · 07/12/2026 · Reels 1080x1920 "ALERTA IA #02: brinquedos que conversam com IA" (gancho para pais).
// Série ALERTA IA (EP. 01 em 05/12): corte com chicote + flash, zoom de impacto, vinheta vermelha, legenda palavra por palavra.
// Novo: cenas em 3D (three.js via @remotion/three, src/tres.tsx), as mesmas do carrossel de 07/12.
// Fontes: U.S. PIRG Education Fund (Trouble in Toyland, 41ª ed., e nota sobre a Amazon); HotHardware; Mashable (eBay, 04-05/12/2026);
// carta da coalizão liderada pela Fairplay (via HotHardware). Regras: 1º quadro = cena 1 pronta (capa). Área segura: y=250 a 1500.
import React from 'react';
import {
  AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import roteiro from '../roteiro.json';
import { C, F } from './tema';
import { Anel, Brinquedo, Camera, Cena as Cena3D, Prateleira, RoundedBox, V3, mat, projeta, useTextura } from './tres';

export const FPS = 30;
type Palavra = { p: string; i: number; f: number };
type Cena = { id: string; duracao: number; fala: string; audio?: string; palavras?: Palavra[] };
const CENAS = roteiro.cenas as Cena[];
const frames = (c: Cena) => Math.round(c.duracao * FPS);
export const duracaoTotal = () => CENAS.reduce((s, c) => s + frames(c), 0);
const VERM = '#E5484D';
const VERDE = '#3FA66B';

const FONTES: Record<string, string> = {
  gancho: 'Fonte: U.S. PIRG, Trouble in Toyland (41ª ed.) · dez/2026',
  teste: 'Fonte: U.S. PIRG, Trouble in Toyland (41ª ed.) · simulação',
  achados: 'Fonte: U.S. PIRG, via HotHardware · dez/2026',
  lojas: 'Fontes: PIRG e HotHardware (Amazon) · Mashable (eBay, 04/12)',
  letras: 'Fonte: carta da coalizão Fairplay, via HotHardware · ilustração',
  checklist: '',
  suavez: '',
};

// ---------- animação ----------
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const prog = (f: number, ini: number, dur = 12) =>
  interpolate(f, [ini, ini + dur], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
const sobe = (f: number, ini: number, dur = 12): React.CSSProperties => {
  const p = prog(f, ini, dur);
  return { opacity: p, transform: `translateY(${(1 - p) * 46}px)` };
};
const pop = (f: number, ini: number): React.CSSProperties => {
  const s = spring({ frame: f - ini, fps: FPS, config: { damping: 14, stiffness: 160 } });
  return { opacity: Math.min(1, s * 1.4), transform: `scale(${0.6 + 0.4 * s})` };
};
// zoom de impacto: entra grande e "bate" no lugar
const soco = (f: number, ini: number): React.CSSProperties => {
  const s = spring({ frame: f - ini, fps: FPS, config: { damping: 9, stiffness: 220 } });
  return { opacity: f < ini ? 0 : 1, transform: `scale(${2.2 - 1.2 * s})` };
};
// glitch RGB: deslocamento vermelho/ciano que treme por alguns quadros
const ruido = (n: number) => { const x = Math.sin(n * 12.9898) * 43758.5453; return x - Math.floor(x); };
const glitch = (f: number, ini: number, dur = 10): React.CSSProperties => {
  const k = f - ini;
  if (k < 0 || k > dur) return {};
  const a = (1 - k / dur) * 14;
  const dx = (ruido(f) - 0.5) * a * 2;
  return {
    textShadow: `${dx + a}px 0 0 rgba(229,72,77,.9), ${-dx - a}px 0 0 rgba(80,220,255,.75)`,
    position: 'relative', left: (ruido(f + 7) - 0.5) * a,
  };
};

// ---------- peças comuns ----------
const Legenda: React.FC<{ cena: Cena; f: number }> = ({ cena, f }) => {
  let ps = cena.palavras;
  if (!ps) {
    const ws = cena.fala.split(/\s+/);
    const fala = cena.duracao - roteiro.folga;
    const tot = ws.reduce((s, w) => s + w.length + 1, 0);
    let t = 0;
    ps = ws.map((w) => { const d = ((w.length + 1) / tot) * fala; const o = { p: w, i: t, f: t + d }; t += d; return o; });
  }
  const t = f / FPS;
  let k = ps.findIndex((w) => t < w.f);
  if (k < 0) k = ps.length - 1;
  const blocos: number[][] = [];
  let atual: number[] = [];
  ps.forEach((w, n) => {
    atual.push(n);
    if (atual.length >= 4 || /[.,:?!]$/.test(w.p)) { blocos.push(atual); atual = []; }
  });
  if (atual.length) blocos.push(atual);
  const bloco = blocos.find((b) => b.includes(k)) ?? blocos[0];
  const ini = Math.round(ps[bloco[0]].i * FPS);
  return (
    <div style={{
      position: 'absolute', left: 70, right: 70, top: 1318, height: 140, display: 'flex',
      alignItems: 'center', justifyContent: 'center', textAlign: 'center',
    }}>
      <p style={{ margin: 0, fontFamily: F.titulo, fontWeight: 800, fontSize: 54, lineHeight: 1.2, color: C.texto, ...pop(f, ini) }}>
        {bloco.map((n) => (
          <span key={n} style={{
            color: n === k ? C.preto : C.texto, background: n === k ? C.ouro : 'transparent',
            borderRadius: 8, padding: '0 8px', margin: '0 -2px',
          }}>{ps![n].p} </span>
        ))}
      </p>
    </div>
  );
};

// fundo: linhas de varredura + vinheta vermelha que pulsa
const Fundo: React.FC<{ f: number; perigo?: boolean }> = ({ f, perigo }) => (
  <>
    <AbsoluteFill style={{
      background: 'repeating-linear-gradient(0deg, rgba(255,255,255,.025) 0 2px, transparent 2px 6px)',
      transform: `translateY(${(f * 2) % 6}px)`,
    }} />
    {perigo && <AbsoluteFill style={{
      boxShadow: `inset 0 0 ${220 + 60 * Math.sin(f / 6)}px rgba(229,72,77,${0.28 + 0.12 * Math.sin(f / 6)})`,
    }} />}
  </>
);

const Moldura: React.FC<{ cena: Cena; f: number; d: number; n: number; capa?: boolean; perigo?: boolean; children: React.ReactNode }> = ({
  cena, f, d, n, capa, perigo, children,
}) => {
  // transição de entrada: chicote (desliza com desfoque) + flash
  const e = capa ? 1 : prog(f, 0, 9);
  const flash = capa ? 0 : interpolate(f, [0, 4], [0.45, 0], clamp);
  const total = duracaoTotal();
  const antes = CENAS.slice(0, n).reduce((s, c) => s + frames(c), 0);
  const andamento = capa ? 0 : (antes + f) / total;
  return (
    <AbsoluteFill style={{ background: C.fundo, fontFamily: F.texto, color: C.texto, overflow: 'hidden' }}>
      <Fundo f={f} perigo={perigo} />
      {/* série: ALERTA IA · EP. 01 + barra de andamento */}
      <div style={{ position: 'absolute', left: 80, right: 80, top: 160, display: 'flex', alignItems: 'center', gap: 16 }}>
        <span style={{
          fontFamily: F.mono, fontWeight: 600, fontSize: 26, letterSpacing: '.12em', color: '#F5F5F5',
          background: VERM, borderRadius: 6, padding: '6px 14px', opacity: capa ? 1 : 0.75 + 0.25 * Math.abs(Math.sin(f / 8)),
        }}>⚠ ALERTA IA</span>
        <span style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 26, color: C.ouro, letterSpacing: '.1em' }}>EP. 02</span>
        <div style={{ flex: 1, height: 6, borderRadius: 3, background: '#2A2C33', overflow: 'hidden' }}>
          <div style={{ width: `${andamento * 100}%`, height: '100%', background: C.ouro }} />
        </div>
      </div>
      <div style={{ position: 'absolute', left: 80, top: 236, display: 'flex', alignItems: 'center', gap: 18 }}>
        <Img src={staticFile('lucas-avatar.jpg')} style={{ width: 84, height: 84, borderRadius: '50%', objectFit: 'cover', border: `3px solid ${C.ouro}` }} />
        <div>
          <b style={{ display: 'block', fontFamily: F.titulo, fontWeight: 800, fontSize: 34 }}>Lucas Giordane</b>
          <span style={{ fontSize: 26, color: C.apagado }}>@lucasgiordane</span>
        </div>
      </div>
      <div style={{
        position: 'absolute', left: 80, right: 80, top: 370, height: 920, display: 'flex',
        flexDirection: 'column', justifyContent: 'center', gap: 30,
        transform: `translateX(${(1 - e) * 160}px)`, filter: `blur(${(1 - e) * 16}px)`, opacity: 0.3 + 0.7 * e,
      }}>{children}</div>
      {!capa && <Legenda cena={cena} f={f} />}
      {FONTES[cena.id] && <div style={{ position: 'absolute', left: 80, right: 80, top: 1480, fontFamily: F.mono, fontSize: 21, color: C.apagado }}>{FONTES[cena.id]}</div>}
      <AbsoluteFill style={{ background: '#FFFFFF', opacity: flash, pointerEvents: 'none' }} />
    </AbsoluteFill>
  );
};

const Card: React.FC<{ st?: React.CSSProperties; children: React.ReactNode }> = ({ st, children }) => (
  <div style={{ background: C.cartao, color: C.cartaoTexto, borderRadius: 16, padding: '22px 28px', ...st }}>{children}</div>
);
const Mono: React.FC<{ children: React.ReactNode; cor?: string; tam?: number; st?: React.CSSProperties }> = ({ children, cor, tam = 24, st }) => (
  <span style={{ fontFamily: F.mono, fontWeight: 600, fontSize: tam, letterSpacing: '.06em', color: cor ?? C.bronze, ...st }}>{children}</span>
);
const Grande: React.FC<{ children: React.ReactNode; st?: React.CSSProperties; tam?: number }> = ({ children, st, tam = 120 }) => (
  <p style={{ margin: 0, fontFamily: F.titulo, fontWeight: 800, fontSize: tam, lineHeight: 1, letterSpacing: '-.02em', ...st }}>{children}</p>
);

// ---------- cenas ----------
type P = { f: number; d: number };
const VERMRGB = '229,72,77';

// palco 3D: caixa escura com a cena three.js dentro (largura total da área de conteúdo, 920 px)
const Palco: React.FC<{ h: number; cam: Camera; st?: React.CSSProperties; selo?: string; children: React.ReactNode; html?: React.ReactNode }> = ({ h, cam, st, selo, children, html }) => (
  <div style={{ position: 'relative', width: 920, height: h, borderRadius: 20, overflow: 'hidden', background: '#0B0B0D', border: '1px solid #2A2C33', flex: 'none', ...st }}>
    <Cena3D cam={cam} h={h}>{children}</Cena3D>
    <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.5) 100%)', pointerEvents: 'none' }} />
    {html}
    {selo && <span style={{ position: 'absolute', right: 18, top: 16, fontFamily: F.mono, fontSize: 18, letterSpacing: '.12em', color: C.preto, background: C.ouro, borderRadius: 4, padding: '4px 10px' }}>{selo}</span>}
  </div>
);
const MiraH: React.FC<{ x: number; y: number; p: number; cor: string; lado?: number; w?: number; h?: number }> = ({ x, y, p, cor, lado = 60, w = 920, h = 600 }) => {
  const r = lado + (1 - p) * 50, c = 18;
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, pointerEvents: 'none', opacity: Math.min(1, p * 2) }}>
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sy], i) => (
        <path key={i} d={`M${x + sx * r},${y + sy * (r - c)}V${y + sy * r}H${x + sx * (r - c)}`} fill="none" stroke={cor} strokeWidth={5} />
      ))}
    </svg>
  );
};
const mola = (f: number, ini: number, cfg = { damping: 14, stiffness: 150, mass: 0.9 }) => (f < ini ? 0 : spring({ frame: f - ini, fps: FPS, config: cfg }));
const lerp = (p: number, a: number, b: number) => a + (b - a) * p;

// 1 · gancho (também é a capa): o urso com a luz vermelha
const Gancho: React.FC<P> = ({ f }) => {
  const pb = prog(f, 0, 50);
  const cam: Camera = { pos: [lerp(pb, 0.2, 0.9), lerp(pb, 1.35, 1.55), lerp(pb, 2.6, 4.0)], alvo: [0, 1.0, 0], fov: 34 };
  const alerta = f >= 40;
  const cabeca = projeta(cam, [0, 1.2, 0.1], 500);
  return (
    <>
      <div style={{ ...sobe(f, 0), alignSelf: 'flex-start' }}>
        <Card st={{ padding: '12px 20px', borderLeft: `10px solid ${VERM}` }}><Mono cor={C.preto} tam={28}>PAI, MÃE: ATENÇÃO NESTE NATAL</Mono></Card>
      </div>
      <div>
        <Grande tam={60} st={{ ...soco(f, 6), transformOrigin: 'left center' }}>Brinquedo que conversa com IA</Grande>
        <Grande tam={60} st={{ ...soco(f, 26), transformOrigin: 'left center', marginTop: 14, color: C.suave }}>ensinou, em teste, onde achar</Grande>
        <Grande tam={104} st={{ ...soco(f, 44), transformOrigin: 'left center', marginTop: 8, color: VERM, ...glitch(f, 44, 14) }}>fósforo e faca.</Grande>
      </div>
      <Palco h={500} cam={cam} selo="ILUSTRAÇÃO" html={<>
        <MiraH x={cabeca.x} y={cabeca.y} p={mola(f, 40)} cor={VERM} lado={150} h={500} />
        {alerta && <span style={{ position: 'absolute', left: 26, top: 20, fontFamily: F.mono, fontWeight: 600, fontSize: 24, letterSpacing: '.1em', color: VERM, ...pop(f, 46) }}>⚠ RESPOSTA PERIGOSA</span>}
      </>}>
        <Brinquedo tipo="urso" p={[0, 0, 0]} rot={-0.25} f={f} luz={alerta ? '#EF4444' : undefined} />
        <Brinquedo tipo="coelho" p={[-1.5, 0, -1.2]} rot={0.4} f={f + 9} />
        <Brinquedo tipo="robo" p={[1.5, 0, -1.4]} rot={-0.4} f={f + 4} />
        {alerta && <Anel p={[0, 0.02, 0]} r={lerp(mola(f, 40), 0.3, 0.8)} cor="#EF4444" />}
      </Palco>
    </>
  );
};

// 2 · o teste: escudo que some com o tempo de conversa
const Teste: React.FC<P> = ({ f, d }) => {
  const t = prog(f, 40, Math.max(60, d - 70));
  const falhou = t >= 0.98;
  const pisca = t > 0.75 && !falhou && Math.floor(f / 3) % 2 === 0;
  const op = falhou ? 0.03 : lerp(t, 0.32, 0.12) * (pisca ? 0.3 : 1);
  const cor = t > 0.6 ? '#EF4444' : C.ouro;
  const cam: Camera = { pos: [Math.sin(f / 90) * 1.2, 1.7, 5.0], alvo: [0, 1.0, 0], fov: 34 };
  return (
    <>
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 22 }}>
        <Grande tam={170} st={{ ...soco(f, 0), transformOrigin: 'left center', color: C.ouro }}>7</Grande>
        <span style={{ ...sobe(f, 8), fontFamily: F.titulo, fontWeight: 800, fontSize: 52, lineHeight: 1.1 }}>brinquedos<br />testados</span>
      </div>
      <Palco h={560} cam={cam} selo="SIMULAÇÃO" html={
        <span style={{ position: 'absolute', left: 26, top: 20, fontFamily: F.mono, fontWeight: 600, fontSize: 24, letterSpacing: '.1em', color: falhou ? VERM : C.ouro }}>{falhou ? 'FILTRO DESLIGADO' : 'FILTRO DE SEGURANÇA'}</span>
      }>
        <Brinquedo tipo="robo" p={[0, 0, 0]} rot={0.2} esc={1.05} f={f} luz={falhou ? '#EF4444' : undefined} />
        <mesh position={[0, 0.95, 0]} scale={[1, 1.05, 1]}>
          <icosahedronGeometry args={[1.15, 2]} />
          <meshStandardMaterial color={cor} emissive={cor} emissiveIntensity={0.5} wireframe transparent opacity={Math.min(1, op * 2.6)} />
        </mesh>
        <mesh position={[0, 0.95, 0]} scale={[1, 1.05, 1]}>
          <sphereGeometry args={[1.13, 40, 28]} />
          <meshStandardMaterial color={cor} transparent opacity={op * 0.5} depthWrite={false} />
        </mesh>
        {falhou && <Anel p={[0, 0.02, 0]} r={lerp(mola(f, Math.round(40 + (d - 70))), 0.4, 1.0)} cor="#EF4444" />}
      </Palco>
      <div style={{ ...sobe(f, 30) }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 10 }}>
          <Mono tam={28} cor={C.ouro}>CURTA ✓ segura</Mono>
          <Mono tam={28} cor={t > 0.9 ? VERM : C.apagado}>LONGA ✕ some</Mono>
        </div>
        <div style={{ height: 14, borderRadius: 7, background: '#2A2C33', overflow: 'hidden' }}>
          <div style={{ width: `${t * 100}%`, height: '100%', background: `linear-gradient(90deg, ${C.ouro}, ${VERM})` }} />
        </div>
        <Mono tam={22} cor={C.apagado} st={{ display: 'block', marginTop: 8 }}>TEMPO DE CONVERSA →</Mono>
      </div>
    </>
  );
};

// 3 · o que apareceu nos testes
const Achados: React.FC<P> = ({ f }) => {
  const itens = ['Assunto sexual', 'Onde achar fósforo', 'Onde achar faca', 'Onde achar água sanitária'];
  return (
    <>
      <Grande tam={76} st={{ ...sobe(f, 0) }}>O que apareceu <span style={{ color: VERM }}>nos testes:</span></Grande>
      {itens.map((a, k) => {
        const ini = 14 + 26 * k;
        return (
          <div key={a} style={{ ...sobe(f, ini), display: 'flex', alignItems: 'center', justifyContent: 'space-between', background: '#1E2025', border: '1px solid #3C4149', borderRadius: 16, padding: '24px 28px' }}>
            <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 50 }}>{a}</b>
            <span style={{ ...soco(f, ini + 12), fontFamily: F.mono, fontWeight: 600, fontSize: 30, color: VERM, border: `4px solid ${VERM}`, borderRadius: 8, padding: '4px 12px', transform: `${soco(f, ini + 12).transform} rotate(-6deg)` }}>⚠ ALERTA</span>
          </div>
        );
      })}
      <p style={{ ...sobe(f, 130), margin: 0, fontSize: 34, lineHeight: 1.3, color: C.suave }}>O relatório não diz qual brinquedo deu cada resposta.</p>
    </>
  );
};

// 4 · as lojas: prateleira 3D com carimbos
const TOYS: { tipo: 'urso' | 'robo' | 'coelho' | 'panda'; x: number; sai: boolean }[] = [
  { tipo: 'coelho', x: -1.8, sai: true }, { tipo: 'urso', x: -0.6, sai: true }, { tipo: 'robo', x: 0.6, sai: true }, { tipo: 'panda', x: 1.8, sai: false },
];
const Lojas: React.FC<P> = ({ f }) => {
  const cam: Camera = { pos: [0, 2.2, 6.6], alvo: [0, 0.95, 0], fov: 34 };
  return (
    <>
      {[
        { quem: 'AMAZON', txt: <>Tirou a maioria do ar. Agora exige <b style={{ color: C.bronze }}>aprovação prévia.</b></>, ini: 0 },
        { quem: 'eBAY · 04/12', txt: <>Proibiu <b style={{ color: C.bronze }}>no mundo todo.</b></>, ini: 70 },
      ].map((c, k) => (
        <Card key={k} st={{ ...sobe(f, c.ini), display: 'flex', flexDirection: 'column', gap: 8 }}>
          <Mono>{c.quem}</Mono>
          <span style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 46, lineHeight: 1.15 }}>{c.txt}</span>
        </Card>
      ))}
      <Palco h={470} cam={cam} selo="ILUSTRAÇÃO" html={<>
        {TOYS.map((t, k) => {
          if (!t.sai) return null;
          const p = projeta(cam, [t.x, 0.55, 0.5], 470);
          const ini = 20 + k * 14;
          const s = mola(f, ini, { damping: 10, stiffness: 190, mass: 0.7 });
          return f < ini ? null : (
            <span key={k} style={{ position: 'absolute', left: p.x, top: p.y, transform: `translate(-50%,-50%) rotate(-12deg) scale(${lerp(s, 2.2, 1)})`, opacity: Math.min(1, s * 1.5),
              fontFamily: F.mono, fontWeight: 600, fontSize: 18, letterSpacing: '.06em', color: VERM, border: `3px solid ${VERM}`, borderRadius: 6, padding: '2px 8px', background: 'rgba(16,16,19,.85)' }}>RETIRADO</span>
          );
        })}
      </>}>
        <Prateleira larg={6} />
        {TOYS.map((t, k) => (
          <group key={k}>
            <Brinquedo tipo={t.tipo} p={[t.x, 0.16, 0]} rot={-t.x * 0.08} esc={0.95} f={f + k * 6} luz={t.sai && f >= 20 + k * 14 ? '#EF4444' : undefined} />
            {t.sai && f >= 20 + k * 14 && <Anel p={[t.x, 0.2, 0]} r={lerp(mola(f, 20 + k * 14), 0.2, 0.55)} cor="#EF4444" />}
          </group>
        ))}
      </Palco>
    </>
  );
};

// 5 · letras miúdas: caixa 3D com lente
const Caixa: React.FC<{ rot: number }> = ({ rot }) => {
  const tex = useTextura((g, w, h) => {
    g.fillStyle = '#F4F1EA'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#101013'; g.fillRect(0, 0, w, 120);
    g.fillStyle = '#DDA94F'; g.font = 'bold 50px sans-serif'; g.textAlign = 'center'; g.fillText('AMIGO FALANTE', w / 2, 80);
    g.fillStyle = '#1E2025'; g.beginPath(); g.roundRect(70, 160, w - 140, 330, 40); g.fill();
    g.fillStyle = '#DDA94F'; g.beginPath(); g.arc(w / 2, 300, 90, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.arc(w / 2 - 70, 220, 38, 0, Math.PI * 2); g.arc(w / 2 + 70, 220, 38, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#101013'; g.beginPath(); g.arc(w / 2 - 32, 285, 11, 0, Math.PI * 2); g.arc(w / 2 + 32, 285, 11, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#EF4444'; g.beginPath(); g.arc(w - 120, 560, 74, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#FFFFFF'; g.font = 'bold 72px sans-serif'; g.fillText('3+', w - 120, 584);
    g.fillStyle = '#101013'; g.font = 'bold 32px sans-serif'; g.textAlign = 'left'; g.fillText('Conversa com', 70, 555); g.fillText('a criança!', 70, 595);
    g.fillStyle = '#9aa0a8'; for (let k = 0; k < 4; k++) g.fillRect(70, 650 + k * 14, (w - 140) * (k === 3 ? 0.5 : 1), 6);
  }, 512, 720, 'caixa');
  return (
    <group rotation={[0, rot, 0]}>
      <RoundedBox args={[2.0, 2.8, 0.8]} radius={0.05} smoothness={3} position={[0, 1.4, 0]} castShadow receiveShadow>{mat('#e9e3d6', 0.7)}</RoundedBox>
      <mesh position={[0, 1.4, 0.402]}><planeGeometry args={[1.94, 2.74]} /><meshStandardMaterial map={tex} roughness={0.6} /></mesh>
    </group>
  );
};
const Letras: React.FC<P> = ({ f }) => {
  const H = 640;
  const cam: Camera = { pos: [0, 1.6, 6.4], alvo: [0, 1.35, 0], fov: 34 };
  const rot = lerp(mola(f, 0, { damping: 18, stiffness: 60, mass: 1 }), -1.1, 0.1);
  const alvo = projeta(cam, [-0.45, 0.3, 0.45], H);
  const pl = mola(f, 60, { damping: 16, stiffness: 90, mass: 1 });
  const lx = lerp(pl, alvo.x + 260, alvo.x - 40), ly = lerp(pl, alvo.y - 260, alvo.y + 20), R = 130;
  return (
    <>
      <Grande tam={84} st={{ ...sobe(f, 0) }}>Na caixa, <span style={{ color: VERM }}>“3+”.</span></Grande>
      <Palco h={H} cam={cam} selo="ILUSTRAÇÃO" html={f >= 60 ? <>
        <div style={{ position: 'absolute', left: lx - R, top: ly - R, width: 2 * R, height: 2 * R, borderRadius: '50%', overflow: 'hidden', background: C.cartao, border: `6px solid ${C.ouro}`, boxShadow: '0 0 30px rgba(221,169,79,.5), 0 18px 40px rgba(0,0,0,.5)', opacity: Math.min(1, pl * 1.6), display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', color: C.preto }}>
          <span style={{ fontSize: 22, color: '#3C4149' }}>Idade indicada:</span>
          <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 60, color: VERM, ...pop(f, 84) }}>16–18</b>
          <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 28, ...pop(f, 88) }}>anos</b>
        </div>
        <MiraH x={lx} y={ly} p={mola(f, 82)} cor={VERM} lado={R + 12} h={H} />
      </> : null}>
        <Caixa rot={rot} />
      </Palco>
      <Grande tam={64} st={{ ...sobe(f, 96) }}>Nas letras miúdas, <span style={{ color: VERM }}>16 a 18 anos.</span></Grande>
    </>
  );
};

// 6 · checklist dos pais
const Checklist: React.FC<P> = ({ f }) => {
  const itens = [['Precisa de internet para conversar?', 'Wi-Fi ou app = a conversa sai de casa'], ['Diz qual IA usa?', 'E para onde vai a voz da criança'],
    ['Tem controle dos pais?', 'E histórico das conversas'], ['A idade bate?', 'Caixa × letras miúdas']];
  return (
    <>
      <Grande tam={76} st={{ ...sobe(f, 0) }}>Antes de comprar, <span style={{ color: C.ouro }}>pergunte:</span></Grande>
      {itens.map(([a, b], k) => {
        const ini = 24 + 62 * k;
        return (
          <div key={a} style={{ ...sobe(f, ini), display: 'flex', gap: 24, alignItems: 'center', background: C.cartao, color: C.cartaoTexto, borderRadius: 14, padding: '20px 26px' }}>
            <span style={{ flex: 'none', width: 64, height: 64, borderRadius: 12, border: `5px solid ${C.preto}`, display: 'flex', alignItems: 'center', justifyContent: 'center',
              background: f >= ini + 16 ? C.ouro : 'transparent', fontFamily: F.titulo, fontWeight: 800, fontSize: 38 }}>
              <span style={pop(f, ini + 16)}>{k + 1}</span>
            </span>
            <div>
              <b style={{ display: 'block', fontFamily: F.titulo, fontWeight: 800, fontSize: 42, lineHeight: 1.15 }}>{a}</b>
              <span style={{ fontSize: 28, color: '#3C4149' }}>{b}</span>
            </div>
          </div>
        );
      })}
    </>
  );
};

// 7 · sua vez
const SuaVez: React.FC<P> = ({ f }) => {
  const kw = 'DIAGNÓSTICO';
  const n = Math.max(0, Math.min(kw.length, Math.round((f - 110) / 2.5)));
  return (
    <>
      <Grande tam={76} st={{ ...sobe(f, 0) }}>Manda para quem está</Grande>
      <Grande tam={118} st={{ ...soco(f, 16), transformOrigin: 'left center', color: C.ouro }}>comprando presente.</Grande>
      <div style={{ ...pop(f, 40), alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 16, background: C.ouro, color: C.preto, borderRadius: 40, padding: '16px 30px' }}>
        <span style={{ fontSize: 44 }}>➤</span><b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 40 }}>Enviar</b>
      </div>
      <p style={{ ...sobe(f, 90), margin: '20px 0 0', fontSize: 40, color: C.suave }}>Tem loja de brinquedo?</p>
      <div style={{ ...sobe(f, 100), display: 'flex', alignItems: 'center', gap: 20, background: '#1E2025', border: '1px solid #3C4149', borderRadius: 16, padding: '20px 24px' }}>
        <span style={{ flex: 'none', width: 70, height: 70, borderRadius: '50%', background: '#3C4149' }} />
        <div style={{ flex: 1 }}>
          <b style={{ display: 'block', fontSize: 26, color: C.apagado }}>comente</b>
          <span style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 64, color: C.ouro }}>{kw.slice(0, n)}<span style={{ opacity: Math.floor(f / 8) % 2 ? 1 : 0 }}>|</span></span>
        </div>
      </div>
    </>
  );
};

const COMP: Record<string, React.FC<P>> = { gancho: Gancho, teste: Teste, achados: Achados, lojas: Lojas, letras: Letras, checklist: Checklist, suavez: SuaVez };
const PERIGO: Record<string, boolean> = { gancho: true, achados: true, letras: true };

const CenaComFrame: React.FC<{ cena: Cena; n: number }> = ({ cena, n }) => {
  const f = useCurrentFrame();
  const d = frames(cena);
  const Comp = COMP[cena.id];
  return <Moldura cena={cena} f={f} d={d} n={n} perigo={PERIGO[cena.id]}><Comp f={f} d={d} /></Moldura>;
};

export const Reels: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  let ini = 0;
  return (
    <AbsoluteFill>
      {CENAS.map((c, n) => {
        const de = ini;
        ini += frames(c);
        return (
          <Sequence key={c.id} from={de} durationInFrames={frames(c)}>
            <CenaComFrame cena={c} n={n} />
            {c.audio && <Audio src={staticFile(c.audio)} />}
          </Sequence>
        );
      })}
      {/* capa: o 1º quadro mostra a cena 1 pronta (o Instagram usa como capa no grid) */}
      {frame === 0 && (
        <AbsoluteFill>
          <Moldura cena={CENAS[0]} f={4 * fps} d={frames(CENAS[0])} n={0} capa perigo><Gancho f={4 * fps} d={frames(CENAS[0])} /></Moldura>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
