// @lucasgiordane · 02/12/2026 · Reels 1080x1920 "Cielo: de 50 para 12 dias arrumando o pedido antes"
// Modelo 5 · Raio-X. Fonte: TI Inside, 23/11/2026 (números informados pela Cielo, Carlos Alves, VP de Tecnologia e Negócios).
// https://tiinside.com.br/23/11/2026/cielo-reduz-em-76-o-tempo-de-desenvolvimento-de-novas-funcionalidades-com-agentes-de-ia/
// Regras: 1º quadro = cena 1 pronta (capa do Reels no grid). Área segura: conteúdo entre y=250 e y=1500.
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
const FONTE = 'Fonte: TI Inside, 23/11/2026 · números informados pela Cielo';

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

// ---------- peças comuns ----------
const Tag: React.FC<{ children: React.ReactNode; st?: React.CSSProperties; cor?: string }> = ({ children, st, cor }) => (
  <span style={{
    alignSelf: 'flex-start', fontFamily: F.texto, fontWeight: 700, fontSize: 28, letterSpacing: '.18em',
    color: C.preto, background: cor ?? C.ouro, borderRadius: 4, padding: '8px 16px', ...st,
  }}>{children}</span>
);
const Titulo: React.FC<{ children: React.ReactNode; st?: React.CSSProperties; tam?: number }> = ({ children, st, tam = 68 }) => (
  <p style={{ margin: 0, fontFamily: F.titulo, fontWeight: 800, fontSize: tam, lineHeight: 1.12, color: C.texto, ...st }}>{children}</p>
);
const Em: React.FC<{ children: React.ReactNode }> = ({ children }) => <span style={{ color: C.ouro }}>{children}</span>;

const Legenda: React.FC<{ cena: Cena; f: number }> = ({ cena, f }) => {
  // tempo de cada palavra: do alinhamento da voz (narrar.mjs) ou estimado pelo tamanho da palavra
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
  // blocos de até 5 palavras, quebrando depois de pontuação
  const blocos: number[][] = [];
  let atual: number[] = [];
  ps.forEach((w, n) => {
    atual.push(n);
    if (atual.length >= 5 || /[.,:?!]$/.test(w.p)) { blocos.push(atual); atual = []; }
  });
  if (atual.length) blocos.push(atual);
  const bloco = blocos.find((b) => b.includes(k)) ?? blocos[0];
  return (
    <div style={{
      position: 'absolute', left: 70, right: 70, top: 1318, height: 140, display: 'flex',
      alignItems: 'center', justifyContent: 'center', textAlign: 'center',
    }}>
      <p style={{ margin: 0, fontFamily: F.titulo, fontWeight: 800, fontSize: 50, lineHeight: 1.2, color: C.texto }}>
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

const Moldura: React.FC<{ cena: Cena; f: number; capa?: boolean; children: React.ReactNode; tag?: string }> = ({
  cena, f, capa, children, tag,
}) => (
  <AbsoluteFill style={{ background: C.fundo, fontFamily: F.texto, color: C.texto }}>
    <div style={{
      position: 'absolute', right: -120, top: -60, width: 520, height: 520,
      background: `repeating-linear-gradient(60deg,transparent 0 38px,${C.listra} 38px 40px)`,
    }} />
    <div style={{ position: 'absolute', left: 80, top: 250, display: 'flex', alignItems: 'center', gap: 18 }}>
      <Img src={staticFile('lucas-avatar.jpg')} style={{ width: 84, height: 84, borderRadius: '50%', objectFit: 'cover', border: `3px solid ${C.ouro}` }} />
      <div>
        <b style={{ display: 'block', fontFamily: F.titulo, fontWeight: 800, fontSize: 34 }}>Lucas Giordane</b>
        <span style={{ fontSize: 26, color: C.apagado }}>@lucasgiordane</span>
      </div>
    </div>
    {tag && <span style={{
      position: 'absolute', right: 80, top: 276, fontFamily: F.mono, fontWeight: 600, fontSize: 22,
      letterSpacing: '.1em', color: C.preto, background: C.ouro, borderRadius: 4, padding: '6px 12px',
    }}>{tag}</span>}
    <div style={{
      position: 'absolute', left: 80, right: 80, top: 380, height: 900, display: 'flex',
      flexDirection: 'column', justifyContent: 'center', gap: 34,
    }}>{children}</div>
    {!capa && <Legenda cena={cena} f={f} />}
    <div style={{ position: 'absolute', left: 80, right: 80, top: 1474, fontFamily: F.mono, fontSize: 22, color: C.apagado }}>{FONTE}</div>
  </AbsoluteFill>
);

// ---------- cenas ----------
type P = { f: number; d: number };

// 1 · gancho (também é a capa)
const Gancho: React.FC<P> = ({ f }) => (
  <>
    <div style={{ ...sobe(f, 0), alignSelf: 'flex-start', display: 'flex', gap: 14, alignItems: 'center',
      background: C.cartao, color: C.cartaoTexto, borderRadius: 12, padding: '14px 20px',
      fontFamily: F.mono, fontWeight: 600, fontSize: 24, letterSpacing: '.06em' }}>
      <span style={{ width: 14, height: 14, borderRadius: '50%', background: C.ouro }} />
      CIELO · TI INSIDE · 23/11/2026
    </div>
    <Titulo st={sobe(f, 6)}>De <Em>50 para 12 dias</Em> para lançar uma função nova.</Titulo>
    <div style={{ display: 'flex', gap: 22, alignItems: 'stretch' }}>
      <div style={{ ...sobe(f, 22), flex: 1, background: C.cartao, color: C.cartaoTexto, borderRadius: 18, padding: '26px 28px' }}>
        <small style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 22, color: C.vermelho, letterSpacing: '.1em' }}>ANTES</small>
        <div style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 92, lineHeight: 1.05 }}>50,5</div>
        <span style={{ fontSize: 28 }}>dias, em média</span>
      </div>
      <div style={{ ...pop(f, 34), alignSelf: 'center', fontSize: 64, color: C.ouro, fontWeight: 800 }}>→</div>
      <div style={{ ...sobe(f, 40), flex: 1, background: C.ouro, color: C.preto, borderRadius: 18, padding: '26px 28px' }}>
        <small style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 22, letterSpacing: '.1em' }}>AGORA</small>
        <div style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 92, lineHeight: 1.05 }}>12,3</div>
        <span style={{ fontSize: 28 }}>dias, em média</span>
      </div>
    </div>
    <p style={{ ...sobe(f, 60), margin: 0, fontSize: 40, lineHeight: 1.3, color: C.suave }}>
      E não foi o agente de IA <b style={{ color: C.texto }}>fazendo o trabalho.</b>
    </p>
  </>
);

// 2 · o gargalo estava antes de começar
const Antes: React.FC<P> = ({ f, d }) => {
  const etapas = [
    { t: 'Pedido', s: 'chega a ideia' },
    { t: 'Preparação', s: 'mais da metade passava de 30 dias', g: true },
    { t: 'Desenvolvimento', s: 'a equipe faz' },
    { t: 'Entrega', s: 'chega ao cliente' },
  ];
  return (
    <>
      <Tag st={pop(f, 0)}>RAIO-X</Tag>
      <Titulo st={sobe(f, 4)} tam={62}>O gargalo estava <Em>antes de começar.</Em></Titulo>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 14, position: 'relative' }}>
        {etapas.map((e, n) => (
          <React.Fragment key={e.t}>
            <div style={{
              ...sobe(f, 14 + n * 9), display: 'flex', alignItems: 'center', gap: 20, borderRadius: 16, padding: '18px 24px',
              background: e.g ? C.vermelho : C.cartao, color: e.g ? '#FFFFFF' : C.cartaoTexto,
              marginRight: e.g ? 0 : 150,
            }}>
              <b style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 30, width: 44 }}>{n + 1}</b>
              <div>
                <b style={{ display: 'block', fontFamily: F.titulo, fontWeight: 800, fontSize: 38 }}>{e.t}</b>
                <span style={{ fontSize: 27 }}>{e.s}</span>
              </div>
            </div>
            {n < etapas.length - 1 && <div style={{ ...sobe(f, 18 + n * 9), marginLeft: 36, color: C.ouro, fontSize: 30, lineHeight: 0.6 }}>↓</div>}
          </React.Fragment>
        ))}
      </div>
      <div style={{ ...sobe(f, d * 0.55), display: 'flex', alignItems: 'center', gap: 16, fontSize: 36, color: C.suave }}>
        <span style={{ fontSize: 46, color: C.vermelho, fontWeight: 800 }}>↺</span>
        Faltava informação: <b style={{ color: C.texto }}>o pedido ia e voltava.</b>
      </div>
    </>
  );
};

// 3 · o agente na porta confere 6 coisas
const Checklist: React.FC<P> = ({ f, d }) => {
  const itens = [
    'Qual é o problema', 'Que evidência existe', 'Quais são as regras',
    'Como saber se ficou pronto', 'Tem protótipo?', 'Que métrica vai medir',
  ];
  const t0 = d * 0.2, passo = (d * 0.55) / itens.length;
  const falta = prog(f, d * 0.8, 10);
  return (
    <>
      <Tag st={pop(f, 0)}>O AGENTE NA PORTA</Tag>
      <Titulo st={sobe(f, 4)} tam={60}>Antes de alguém começar, <Em>ele confere 6 coisas:</Em></Titulo>
      <div style={{ ...sobe(f, 10), background: C.cartao, color: C.cartaoTexto, borderRadius: 22, padding: '22px 28px', display: 'flex', flexDirection: 'column', gap: 6 }}>
        {itens.map((it, n) => {
          const ini = t0 + n * passo;
          const ok = prog(f, ini, 8);
          const ehFalta = n === 4 && falta > 0;
          return (
            <div key={it} style={{ display: 'flex', alignItems: 'center', gap: 20, padding: '12px 0', borderBottom: n < 5 ? `2px solid #E4DFD3` : 'none' }}>
              <span style={{
                width: 52, height: 52, borderRadius: 12, flexShrink: 0, display: 'flex', alignItems: 'center', justifyContent: 'center',
                border: `3px solid ${ehFalta ? C.vermelho : ok > 0 ? C.ouro : '#C9C3B6'}`,
                background: ehFalta ? C.vermelho : ok > 0.5 ? C.ouro : 'transparent',
                color: ehFalta ? '#FFFFFF' : C.preto, fontWeight: 800, fontSize: 32,
              }}>{ehFalta ? '✕' : ok > 0.5 ? '✓' : ''}</span>
              <span style={{ fontSize: 36, fontWeight: 600 }}>{it}</span>
            </div>
          );
        })}
      </div>
      <div style={{ opacity: falta, transform: `translateY(${(1 - falta) * 30}px)`, display: 'flex', alignItems: 'center', gap: 16 }}>
        <Tag cor={C.vermelho} st={{ color: '#FFFFFF' }}>FALTOU?</Tag>
        <span style={{ fontSize: 36, color: C.suave }}>Volta na hora, <b style={{ color: C.texto }}>antes de virar retrabalho.</b></span>
      </div>
    </>
  );
};

// 4 · resultado em barras
const Barra: React.FC<{ rot: string; val: number; max: number; txt: string; cor: string; f: number; ini: number }> = ({ rot, val, max, txt, cor, f, ini }) => {
  const p = prog(f, ini, 22);
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
      <span style={{ width: 150, fontSize: 28, color: C.cartaoTexto, fontWeight: 600 }}>{rot}</span>
      <div style={{ flex: 1, height: 64, position: 'relative' }}>
        <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${Math.max(1.5, (val / max) * 100 * p)}%`, background: cor, borderRadius: 10 }} />
      </div>
      <b style={{ width: 170, textAlign: 'right', fontFamily: F.mono, fontWeight: 600, fontSize: 40, color: C.cartaoTexto, opacity: p }}>{txt}</b>
    </div>
  );
};
const Resultado: React.FC<P> = ({ f, d }) => (
  <>
    <Tag st={pop(f, 0)}>RESULTADO</Tag>
    <Titulo st={sobe(f, 4)} tam={60}>Nenhum pedido passou de <Em>30 dias</Em> na preparação.</Titulo>
    <div style={{ ...sobe(f, 12), background: C.cartao, borderRadius: 22, padding: '26px 28px', display: 'flex', flexDirection: 'column', gap: 18 }}>
      <small style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 22, color: C.bronze, letterSpacing: '.08em' }}>PEDIDOS ACIMA DE 30 DIAS NA PREPARAÇÃO</small>
      <Barra rot="antes" val={51.2} max={51.2} txt="51,2%" cor={C.vermelho} f={f} ini={20} />
      <Barra rot="depois" val={0} max={51.2} txt="0%" cor={C.ouro} f={f} ini={34} />
    </div>
    <div style={{ ...sobe(f, d * 0.45), background: C.cartao, borderRadius: 22, padding: '26px 28px', display: 'flex', flexDirection: 'column', gap: 18 }}>
      <small style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 22, color: C.bronze, letterSpacing: '.08em' }}>TEMPO MÉDIO PARA LANÇAR UMA FUNÇÃO</small>
      <Barra rot="antes" val={50.5} max={50.5} txt="50,5 d" cor={C.vermelho} f={f} ini={d * 0.45 + 8} />
      <Barra rot="depois" val={12.3} max={50.5} txt="12,3 d" cor={C.ouro} f={f} ini={d * 0.45 + 22} />
    </div>
    <p style={{ ...sobe(f, d * 0.75), margin: 0, fontSize: 30, color: C.apagado }}>Mediana: de 39 para 12 dias. Mais de 20 iniciativas desde julho.</p>
  </>
);

// 5 · a frase
const Frase: React.FC<P> = ({ f, d }) => (
  <>
    <div style={{ ...pop(f, 0), fontFamily: F.titulo, fontWeight: 800, fontSize: 180, lineHeight: 0.6, color: C.ouro, height: 90 }}>“</div>
    <Titulo st={sobe(f, 6)} tam={66}>O ganho não veio de criar agentes.</Titulo>
    <Titulo st={sobe(f, d * 0.4)} tam={66}><Em>Veio de redesenhar como uma decisão de produto é preparada.</Em></Titulo>
    <div style={{ ...sobe(f, d * 0.6), borderLeft: `6px solid ${C.ouro}`, paddingLeft: 22 }}>
      <b style={{ display: 'block', fontFamily: F.titulo, fontWeight: 800, fontSize: 34 }}>Carlos Alves</b>
      <span style={{ fontSize: 28, color: C.suave }}>VP de Tecnologia e Negócios da Cielo</span>
    </div>
  </>
);

// 6 · sua vez + DIAGNÓSTICO
const SuaVez: React.FC<P> = ({ f, d }) => (
  <>
    <Tag st={pop(f, 0)}>SUA VEZ</Tag>
    <Titulo st={sobe(f, 4)} tam={64}>Quantas vezes um orçamento ou uma ordem de serviço <Em>volta porque faltou informação?</Em></Titulo>
    <div style={{ ...sobe(f, d * 0.55), display: 'flex', flexDirection: 'column', gap: 12 }}>
      <span style={{ fontSize: 40, color: C.suave }}>Comenta</span>
      <b style={{
        alignSelf: 'flex-start', fontFamily: F.titulo, fontWeight: 800, fontSize: 92, letterSpacing: '.04em',
        background: C.ouro, color: C.preto, borderRadius: 18, padding: '10px 30px', ...pop(f, d * 0.6),
      }}>DIAGNÓSTICO</b>
    </div>
    <div style={{
      ...sobe(f, d * 0.72), alignSelf: 'flex-start', maxWidth: '86%', background: C.cartao, color: C.cartaoTexto,
      border: `2px solid ${C.ouro}`, borderRadius: 22, borderBottomLeftRadius: 6, padding: '18px 24px', fontSize: 34, lineHeight: 1.35,
    }}>
      <small style={{ display: 'block', fontFamily: F.mono, fontWeight: 600, fontSize: 20, color: C.bronze }}>direct · lucasgiordane</small>
      Te chamo no direct e a gente olha o seu caso.
    </div>
  </>
);

const COMP: Record<string, React.FC<P>> = { gancho: Gancho, antes: Antes, checklist: Checklist, resultado: Resultado, frase: Frase, suavez: SuaVez };
const TAGS: Record<string, string | undefined> = { antes: 'ILUSTRAÇÃO' };

const CenaComFrame: React.FC<{ cena: Cena }> = ({ cena }) => {
  const f = useCurrentFrame();
  const d = frames(cena);
  const Comp = COMP[cena.id];
  return <Moldura cena={cena} f={f} tag={TAGS[cena.id]}><Comp f={f} d={d} /></Moldura>;
};

export const Reels: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  let ini = 0;
  return (
    <AbsoluteFill>
      {CENAS.map((c) => {
        const de = ini;
        ini += frames(c);
        return (
          <Sequence key={c.id} from={de} durationInFrames={frames(c)}>
            <CenaComFrame cena={c} />
            {c.audio && <Audio src={staticFile(c.audio)} />}
          </Sequence>
        );
      })}
      {/* capa: o 1º quadro mostra a cena 1 pronta (o Instagram usa como capa no grid) */}
      {frame === 0 && (
        <AbsoluteFill>
          <Moldura cena={CENAS[0]} f={4 * fps} capa><Gancho f={4 * fps} d={frames(CENAS[0])} /></Moldura>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
