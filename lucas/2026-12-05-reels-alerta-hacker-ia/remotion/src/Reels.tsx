// @lucasgiordane · 05/12/2026 · Reels 1080x1920 "ALERTA IA #01: a ferramenta de segurança que virou arma de hacker"
// Modelo novo "ALERTA IA" (série numerada): corte com chicote + flash, glitch RGB no título, zoom de impacto, vinheta vermelha.
// Fontes: CISA, alerta de 30/11/2026 (via TechTimes 02/12 e Forbes 03/12); origem do Artex: Cisco Talos, via TechTimes;
// análise dos 5 frameworks: Elastic, via TechTimes; recomendações: CISA (via Forbes) e Cyber Centre do Canadá (via TechTimes).
// Regras: 1º quadro = cena 1 pronta (capa). Área segura: conteúdo entre y=250 e y=1500.
import React from 'react';
import {
  AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import roteiro from '../roteiro.json';
import { C, F } from './tema';

export const FPS = 30;
type Palavra = { p: string; i: number; f: number };
type Cena = { id: string; duracao: number; fala: string; audio?: string; palavras?: Palavra[] };
const CENAS = roteiro.cenas as Cena[];
const frames = (c: Cena) => Math.round(c.duracao * FPS);
export const duracaoTotal = () => CENAS.reduce((s, c) => s + frames(c), 0);
const VERM = '#E5484D';
const VERDE = '#3FA66B';

const FONTES: Record<string, string> = {
  gancho: 'Fonte: CISA (governo dos EUA), alerta de 30/11/2026, via TechTimes e Forbes',
  origem: 'Fonte: Cisco Talos, via TechTimes · 02/12/2026',
  alerta: 'Fonte: CISA, alerta de 30/11/2026, via TechTimes e Forbes',
  detalhe: 'Fonte: análise da Elastic, via TechTimes · 02/12/2026',
  proteger: 'Fonte: CISA (via Forbes) e Cyber Centre do Canadá (via TechTimes)',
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
        <span style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 26, color: C.ouro, letterSpacing: '.1em' }}>EP. 01</span>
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

// 1 · gancho (também é a capa)
const Gancho: React.FC<P> = ({ f }) => (
  <>
    <div style={{ ...sobe(f, 0), alignSelf: 'flex-start' }}>
      <Card st={{ padding: '12px 20px', borderLeft: `10px solid ${VERM}` }}><Mono cor={C.preto}>GOVERNO DOS EUA · ALERTA DE 30/11/2026</Mono></Card>
    </div>
    <div>
      <Grande tam={92} st={{ ...soco(f, 6), transformOrigin: 'left center' }}>FEITA PARA</Grande>
      <Grande tam={136} st={{ ...soco(f, 14), transformOrigin: 'left center', color: C.ouro }}>PROTEGER</Grande>
    </div>
    <div>
      <Grande tam={92} st={{ ...soco(f, 34), transformOrigin: 'left center' }}>VIROU</Grande>
      <Grande tam={190} st={{ ...soco(f, 42), transformOrigin: 'left center', color: VERM, ...glitch(f, 42, 18) }}>ARMA.</Grande>
    </div>
    <p style={{ ...sobe(f, 70), margin: 0, fontSize: 40, lineHeight: 1.3, color: C.suave }}>
      E com IA, ela <b style={{ color: C.texto }}>invade quase sozinha.</b>
    </p>
  </>
);

// 2 · origem: o terminal que vira
const Origem: React.FC<P> = ({ f }) => {
  const virou = f >= 105;
  const linhas: [string, string, number][] = [
    ['> ferramenta: ARTEX', C.suave, 10],
    ['> lançada: julho/2026', C.suave, 24],
    ['> uso: teste de segurança', C.suave, 38],
    ['> autorização: SIM ✓', VERDE, 52],
  ];
  return (
    <>
      <Grande tam={84} st={{ ...sobe(f, 0), color: C.texto }}>Ela se chama <span style={{ color: C.ouro }}>Artex.</span></Grande>
      <div style={{
        ...pop(f, 4), background: '#0A0A0C', border: `3px solid ${virou ? VERM : '#3C4149'}`, borderRadius: 16,
        padding: '26px 30px', display: 'flex', flexDirection: 'column', gap: 14, ...(virou ? glitch(f, 105, 14) : {}),
      }}>
        {linhas.map(([t, cor, ini], k) => (
          <Mono key={k} tam={36} cor={k === 3 && virou ? VERM : cor} st={{ opacity: f >= ini ? 1 : 0 }}>
            {k === 3 && virou ? '> autorização: NENHUMA ✕' : t.slice(0, Math.max(0, Math.round((f - ini) * 2.2)))}
          </Mono>
        ))}
        {virou && <Mono tam={36} cor={VERM} st={{ ...pop(f, 112) }}>&gt; uso: CRIMINOSOS</Mono>}
      </div>
      <div style={{ ...sobe(f, 80), display: 'flex', alignItems: 'center', gap: 18 }}>
        <Mono tam={30} cor={C.ouro}>JUL</Mono>
        <div style={{ flex: 1, height: 6, background: '#2A2C33', borderRadius: 3, overflow: 'hidden' }}>
          <div style={{ width: `${prog(f, 84, 24) * 100}%`, height: '100%', background: `linear-gradient(90deg, ${C.ouro}, ${VERM})` }} />
        </div>
        <Mono tam={30} cor={VERM}>POUCAS SEMANAS</Mono>
      </div>
    </>
  );
};

// 3 · o alerta do governo
const Alerta: React.FC<P> = ({ f }) => {
  const alvos = ['Órgãos federais', 'Governos estaduais e locais', 'Serviços essenciais'];
  return (
    <>
      <Card st={{ ...sobe(f, 0), borderLeft: `12px solid ${VERM}`, display: 'flex', flexDirection: 'column', gap: 10 }}>
        <Mono>CISA · AGÊNCIA DE CIBERSEGURANÇA DOS EUA · 30/11</Mono>
        <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 52, lineHeight: 1.12 }}>"Várias" invasões já feitas com agentes de IA</b>
        <span style={{ fontSize: 28, color: '#3C4149' }}>A agência não disse quantas nem quais órgãos.</span>
      </Card>
      <Mono tam={28} cor={C.apagado} st={{ ...sobe(f, 40) }}>ALVOS CITADOS</Mono>
      {alvos.map((a, k) => (
        <div key={a} style={{
          ...sobe(f, 52 + 22 * k), display: 'flex', alignItems: 'center', justifyContent: 'space-between',
          background: '#1E2025', border: '1px solid #3C4149', borderRadius: 14, padding: '20px 26px',
        }}>
          <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 44 }}>{a}</b>
          <span style={{
            ...soco(f, 64 + 22 * k), fontFamily: F.mono, fontWeight: 600, fontSize: 28, color: VERM,
            border: `4px solid ${VERM}`, borderRadius: 8, padding: '4px 12px', transform: `${soco(f, 64 + 22 * k).transform} rotate(-6deg)`,
          }}>INVADIDO</span>
        </div>
      ))}
    </>
  );
};

// 4 · o detalhe: nenhuma confere permissão
const Detalhe: React.FC<P> = ({ f }) => {
  const fw = ['ARTEX', 'Cairn', 'PentAGI', 'HexStrike', 'CyberStrikeAI'];
  return (
    <>
      <p style={{ ...sobe(f, 0), margin: 0, fontFamily: F.titulo, fontWeight: 800, fontSize: 56, lineHeight: 1.15 }}>
        Confere se quem usa <span style={{ color: C.ouro }}>tem permissão para atacar?</span>
      </p>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
        {fw.map((n, k) => (
          <div key={n} style={{ ...sobe(f, 20 + 10 * k), display: 'flex', alignItems: 'center', justifyContent: 'space-between',
            background: C.cartao, color: C.cartaoTexto, borderRadius: 12, padding: '16px 26px' }}>
            <Mono tam={36} cor={C.preto}>{n}</Mono>
            <span style={{ ...soco(f, 80 + 14 * k), fontFamily: F.titulo, fontWeight: 800, fontSize: 36, color: '#F5F5F5',
              background: VERM, borderRadius: 8, padding: '4px 16px' }}>NÃO ✕</span>
          </div>
        ))}
      </div>
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 24 }}>
        <Grande tam={170} st={{ ...soco(f, 160), transformOrigin: 'left center', color: VERM, ...glitch(f, 160, 14) }}>0 de 5</Grande>
        <span style={{ ...sobe(f, 172), fontSize: 32, color: C.suave, lineHeight: 1.25 }}>checam no código.<br />A regra é só um texto.</span>
      </div>
    </>
  );
};

// 5 · como se proteger
const Proteger: React.FC<P> = ({ f }) => {
  const itens = [['Atualizar rápido', 'Correção de segurança instalada logo'], ['Senha + segundo fator', 'Principalmente em quem é administrador'],
    ['Acesso mínimo', 'Cada pessoa só com o que precisa'], ['Backup fora da rede', 'E testado: precisa voltar de verdade']];
  return (
    <>
      <Grande tam={78} st={{ ...sobe(f, 0) }}>O básico <span style={{ color: C.ouro }}>que segura.</span></Grande>
      {itens.map(([a, b], k) => {
        const ini = 18 + 42 * k;
        return (
          <div key={a} style={{ ...sobe(f, ini), display: 'flex', gap: 24, alignItems: 'center', background: C.cartao, color: C.cartaoTexto, borderRadius: 14, padding: '20px 26px' }}>
            <span style={{ flex: 'none', width: 64, height: 64, borderRadius: 12, border: `5px solid ${C.preto}`, display: 'flex', alignItems: 'center', justifyContent: 'center',
              background: f >= ini + 14 ? C.ouro : 'transparent', fontFamily: F.titulo, fontWeight: 800, fontSize: 42 }}>
              <span style={pop(f, ini + 14)}>✓</span>
            </span>
            <div>
              <b style={{ display: 'block', fontFamily: F.titulo, fontWeight: 800, fontSize: 44 }}>{a}</b>
              <span style={{ fontSize: 28, color: '#3C4149' }}>{b}</span>
            </div>
          </div>
        );
      })}
    </>
  );
};

// 6 · sua vez
const SuaVez: React.FC<P> = ({ f }) => {
  const kw = 'DIAGNÓSTICO';
  const n = Math.max(0, Math.min(kw.length, Math.round((f - 60) / 2.5)));
  return (
    <>
      <Grande tam={72} st={{ ...sobe(f, 0) }}>Se um agente desses batesse na sua porta hoje,</Grande>
      <Grande tam={150} st={{ ...soco(f, 22), transformOrigin: 'left center', color: C.ouro, ...glitch(f, 22, 12) }}>aguentaria?</Grande>
      <div style={{ ...sobe(f, 50), display: 'flex', alignItems: 'center', gap: 20, background: '#1E2025', border: '1px solid #3C4149', borderRadius: 16, padding: '20px 24px' }}>
        <span style={{ flex: 'none', width: 70, height: 70, borderRadius: '50%', background: '#3C4149' }} />
        <div style={{ flex: 1 }}>
          <b style={{ display: 'block', fontSize: 26, color: C.apagado }}>comente</b>
          <span style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 64, color: C.ouro }}>{kw.slice(0, n)}<span style={{ opacity: Math.floor(f / 8) % 2 ? 1 : 0 }}>|</span></span>
        </div>
      </div>
      <p style={{ ...sobe(f, 100), margin: 0, fontSize: 34, color: C.suave }}>Eu te chamo no direct e a gente olha o seu caso.</p>
    </>
  );
};

const COMP: Record<string, React.FC<P>> = { gancho: Gancho, origem: Origem, alerta: Alerta, detalhe: Detalhe, proteger: Proteger, suavez: SuaVez };
const PERIGO: Record<string, boolean> = { gancho: true, alerta: true, detalhe: true };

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
