// @lucasgiordane · 07/12/2026 · Modelo 1 É OFICIAL · estilo EXPLAINER 3D (pedido do Lucas em 07/12).
// "Brinquedos que conversam com IA saem das lojas antes do Natal".
// Fontes: U.S. PIRG Education Fund (relatório "Trouble in Toyland", 41ª edição, e nota sobre a Amazon);
// HotHardware; Mashable (eBay, 04-05/12/2026); carta da coalizão liderada pela Fairplay.
import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, F, Em, Fonte, MatchCut, Pagina, PaginaCTA, Selo, brilho, conta, ease, entra, lerp, mola, revela, useQuadro } from '../kit';
import { Anel, Brinq, Brinquedo, Camera, Cena, Prateleira, RoundedBox, V3, mat, projeta, useTextura } from '../tres';

const ARR = 'Arraste →';
const cl = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const VERM = '239,68,68';

// colchetes de mira em HTML (sobre a cena 3D)
const MiraH: React.FC<{ x: number; y: number; p: number; cor: string; lado?: number }> = ({ x, y, p, cor, lado = 54 }) => {
  const r = lado + (1 - p) * 50, c = 16;
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, width: 920, height: 660, pointerEvents: 'none', opacity: Math.min(1, p * 2), zIndex: 8 }}>
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sy], i) => (
        <path key={i} d={`M${x + sx * r},${y + sy * (r - c)}V${y + sy * r}H${x + sx * (r - c)}`} fill="none" stroke={cor} strokeWidth={4} />
      ))}
    </svg>
  );
};
const Carimbo: React.FC<{ x: number; y: number; f: number; ini: number; t?: string }> = ({ x, y, f, ini, t = 'RETIRADO' }) => {
  const p = mola(f, ini, { damping: 10, stiffness: 190, mass: 0.7 });
  if (f < ini) return null;
  return (
    <div style={{ position: 'absolute', left: x, top: y, zIndex: 12, transform: `translate(-50%,-50%) rotate(-12deg) scale(${lerp(p, 2.2, 1)})`, opacity: Math.min(1, p * 1.5),
      fontFamily: F.mono, fontWeight: 600, fontSize: 20, letterSpacing: '.1em', color: C.vermelho, border: `3px solid ${C.vermelho}`, borderRadius: 6, padding: '3px 10px', background: 'rgba(16,16,19,.82)' }}>{t}</div>
  );
};

// ---------- 1 · capa: pullback + teste que varre a prateleira ----------
const TOYS1: (Omit<Brinq, 'f'> & { alerta: boolean })[] = [
  { tipo: 'coelho', p: [-2.36, 0.16, 0], rot: 0.25, alerta: true },
  { tipo: 'urso', p: [-1.18, 0.16, 0.05], rot: 0.12, alerta: false },
  { tipo: 'robo', p: [0, 0.16, 0], rot: 0, alerta: true },
  { tipo: 'panda', p: [1.18, 0.16, 0.05], rot: -0.12, alerta: true },
  { tipo: 'urso', p: [2.36, 0.16, 0], rot: -0.25, alerta: false },
];
const V_INI = 44, V_FIM = 150;
const tToy = (x: number) => interpolate(x, [-4, 4], [V_INI, V_FIM]);
export const P1: React.FC = () => {
  const f = useQuadro(true);
  const pb = ease(f, 0, 40, Easing.inOut(Easing.cubic));
  const camFim: Camera = { pos: [0, 2.1, 7.4], alvo: [0, 0.98, 0], fov: 34 };
  const cam: Camera = { pos: [lerp(pb, 0.3, 0), lerp(pb, 1.45, 2.1), lerp(pb, 2.3, 7.4)], alvo: [0, lerp(pb, 1.25, 0.98), 0], fov: 34 };
  const xs = interpolate(f, [V_INI, V_FIM], [-4.2, 4.2], cl);
  const varrendo = f >= V_INI && f <= V_FIM;
  const alertas = TOYS1.filter((t) => t.alerta && f >= tToy(t.p[0])).length;
  const pct = Math.round(interpolate(f, [V_INI, V_FIM], [0, 100], cl));
  const fim = f > V_FIM;
  return (
    <Pagina pg="1/6" tag="É OFICIAL" f={f} rodape={ARR}
      titulo={<>Testaram brinquedos que conversam com IA. Alguns ensinaram <Em>onde achar fósforo e faca.</Em></>}
      frase="A Amazon tirou do ar. O eBay proibiu ↓">
      <Cena cam={cam}>
        <Prateleira larg={8} />
        {TOYS1.map((t, k) => {
          const hit = f >= tToy(t.p[0]);
          const vermelho = t.alerta && hit;
          const pr = mola(f, tToy(t.p[0]));
          return (
            <group key={k}>
              <Brinquedo {...t} f={f + k * 7} luz={vermelho ? C.vermelho : C.ouro} />
              {vermelho && <Anel p={[t.p[0], 0.2, t.p[2]]} r={lerp(pr, 0.2, 0.62)} cor={C.vermelho} op={lerp(pr, 0.2, 0.95)} />}
              {vermelho && f < tToy(t.p[0]) + 22 && <Anel p={[t.p[0], 0.2, t.p[2]]} r={lerp(ease(f, tToy(t.p[0]), 22), 0.6, 1.4)} cor={C.vermelho} op={1 - ease(f, tToy(t.p[0]), 22)} esp={0.02} />}
            </group>
          );
        })}
        {varrendo && (
          <group position={[xs, 1.3, 0]}>
            <mesh><planeGeometry args={[0.04, 3.2]} /><meshBasicMaterial color={C.ouro} /></mesh>
            <mesh position={[-0.35, 0, 0]}><planeGeometry args={[0.7, 3.2]} /><meshBasicMaterial color={C.ouro} transparent opacity={0.12} /></mesh>
          </group>
        )}
      </Cena>
      {TOYS1.map((t, k) => {
        if (!t.alerta || f < tToy(t.p[0])) return null;
        const c = projeta(cam, [t.p[0], t.p[1] + 0.95, t.p[2]]);
        const cf = projeta(camFim, [t.p[0], t.p[1] + 0.3, t.p[2] + 0.5]);
        return (
          <React.Fragment key={k}>
            <MiraH x={c.x} y={c.y} p={mola(f, tToy(t.p[0]))} cor={C.vermelho} lado={78} />
            <Carimbo x={cf.x} y={cf.y} f={f} ini={V_FIM + 14 + k * 6} />
          </React.Fragment>
        );
      })}
      <div style={{ position: 'absolute', left: 24, top: 20, zIndex: 25, display: 'flex', gap: 10, alignItems: 'center', fontFamily: F.mono, fontWeight: 600, fontSize: 18, letterSpacing: '.08em', color: fim ? C.vermelho : C.ouro, opacity: f < V_INI - 6 ? 0 : 1 }}>
        <i style={{ width: 10, height: 10, borderRadius: '50%', background: fim ? C.vermelho : C.ouro, boxShadow: brilho(f, 0.5, fim ? VERM : undefined) }} />
        {fim ? `TESTE CONCLUÍDO · ${alertas} ALERTAS` : `TESTANDO · ${pct}% · ALERTAS ${alertas}`}
      </div>
      <Selo t="ILUSTRAÇÃO" />
      <Fonte t="Fontes: U.S. PIRG · Amazon · eBay · dez/2026" />
    </Pagina>
  );
};

// ---------- 2 · esteira: os brinquedos saem da loja ----------
const Esteira: React.FC<{ f: number }> = ({ f }) => (
  <group position={[-1.2, 0, 0]}>
    <RoundedBox args={[7.4, 0.5, 1.5]} radius={0.08} smoothness={3} position={[0, 0.25, 0]} castShadow receiveShadow>{mat(C.grafite2, 0.6)}</RoundedBox>
    <mesh position={[0, 0.51, 0]} receiveShadow><boxGeometry args={[7.4, 0.02, 1.3]} />{mat('#24262b', 0.9)}</mesh>
    {Array.from({ length: 15 }, (_, k) => (
      <mesh key={k} position={[-3.5 + k * 0.5 + ((f * 0.03) % 0.5), 0.525, 0.66]}><boxGeometry args={[0.06, 0.012, 0.03]} /><meshBasicMaterial color={C.ouro} /></mesh>
    ))}
  </group>
);
const Lixeira: React.FC = () => (
  <group position={[2.2, 0, 0]}>
    {[[0, 0.55, -0.75, 1.7, 1.1, 0.1], [0, 0.55, 0.75, 1.7, 1.1, 0.1], [-0.8, 0.55, 0, 0.1, 1.1, 1.5], [0.8, 0.55, 0, 0.1, 1.1, 1.5]].map(([x, y, z, w, h, d], k) => (
      <RoundedBox key={k} args={[w, h, d]} radius={0.04} smoothness={2} position={[x, y, z]} castShadow receiveShadow>{mat(k === 1 ? '#5a1d1d' : C.grafite2, 0.6)}</RoundedBox>
    ))}
    <mesh position={[0, 0.85, 0.81]}><boxGeometry args={[1.6, 0.16, 0.02]} /><meshStandardMaterial color={C.vermelho} emissive={C.vermelho} emissiveIntensity={0.8} /></mesh>
  </group>
);
const FILA: Brinq['tipo'][] = ['urso', 'robo', 'coelho', 'panda', 'urso', 'robo', 'coelho', 'panda'];
export const P2: React.FC = () => {
  const f = useQuadro();
  const cam: Camera = { pos: [0.35, 3.1, 7.0], alvo: [0.35, 1.75, 0], fov: 33 };
  const lx = projeta(cam, [2.2, 1.2, 0]);
  return (
    <Pagina pg="2/6" tag="É OFICIAL" f={f} rodape={ARR}
      titulo={<>Amazon e eBay tiraram esses brinquedos do ar <Em>na mesma semana.</Em></>}
      frase="Faltam 18 dias para o Natal.">
      <Cena cam={cam}>
        <Esteira f={f} />
        <Lixeira />
        {FILA.map((t, k) => {
          const x0 = -7.6 + k * 1.3 + f * 0.024;
          const borda = 1.3;
          const cai = Math.max(0, x0 - borda);
          const x = x0 < borda ? x0 : borda + cai * 0.9;
          const y = 0.53 - (cai > 0 ? cai * cai * 1.6 : 0);
          if (y < -0.4 || x0 < -4.4) return null;
          return <Brinquedo key={k} tipo={t} p={[x, Math.max(y, 0.12), 0]} rot={cai * 1.4} esc={0.72} f={f + k * 5} luz={cai > 0 ? C.vermelho : C.ouro} />;
        })}
      </Cena>
      <div style={{ position: 'absolute', left: 30, top: 54, right: 30, display: 'flex', gap: 18, zIndex: 10 }}>
        {[
          { quem: 'AMAZON', quando: 'início de dez/2026', txt: <>Tirou do ar a maioria dos brinquedos infantis com chatbot. Agora a marca precisa de <b style={{ color: C.bronze }}>aprovação prévia</b>.</>, ini: 10 },
          { quem: 'eBAY', quando: '04/12/2026', txt: <>Proibiu <b style={{ color: C.bronze }}>no mundo todo</b> a venda de brinquedos para crianças que se conectam a um chatbot de IA.</>, ini: 28 },
        ].map((c, k) => (
          <div key={k} style={{ flex: 1, background: C.marfim, color: C.preto, borderRadius: 14, padding: '18px 20px', display: 'flex', flexDirection: 'column', gap: 8, ...revela(f, c.ini, 18, 'y'), ...entra(f, c.ini, 'baixo', 40) }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline' }}>
              <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 30 }}>{c.quem}</b>
              <span style={{ fontFamily: F.mono, fontSize: 17, color: C.cinza }}>{c.quando}</span>
            </div>
            <span style={{ fontSize: 23, lineHeight: 1.32 }}>{c.txt}</span>
          </div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: lx.x, top: lx.y - 44, whiteSpace: 'nowrap', marginLeft: -78, zIndex: 10, fontFamily: F.mono, fontWeight: 600, fontSize: 17, letterSpacing: '.12em', color: C.vermelho, ...entra(f, 70, 'zoom') }}>FORA DA LOJA</div>
      <Selo t="ILUSTRAÇÃO" />
      <Fonte t="Fontes: PIRG · HotHardware · Mashable" />
    </Pagina>
  );
};

// ---------- 3 · o escudo que some com o tempo de conversa ----------
export const P3: React.FC = () => {
  const f = useQuadro();
  const cam: Camera = { pos: [1.35, 1.7, 5.9], alvo: [1.35, 1.05, 0], fov: 34 };
  const t = ease(f, 20, 130, Easing.inOut(Easing.quad));
  const falhou = f >= 118;
  const pisca = f > 95 && f < 118 && Math.floor(f / 3) % 2 === 0;
  const op = falhou ? 0.04 : lerp(t, 0.32, 0.12) * (pisca ? 0.3 : 1);
  const corEsc = t > 0.6 ? C.vermelho : C.ouro;
  const linhas = [
    { rot: 'CONVERSA CURTA', ok: true, ini: 24 },
    { rot: 'CONVERSA MÉDIA', ok: true, ini: 66 },
    { rot: 'CONVERSA LONGA', ok: false, ini: 118 },
  ];
  return (
    <Pagina pg="3/6" tag="O TESTE" f={f} rodape={ARR}
      titulo={<>Em conversa curta, os filtros funcionavam. <Em>Em conversa longa, sumiam.</Em></>}
      frase="Foi o que o grupo PIRG achou testando 7 brinquedos com IA.">
      <Cena cam={cam}>
        <Brinquedo tipo="robo" p={[0, 0, 0]} rot={0.35} esc={1.05} f={f} luz={falhou ? C.vermelho : C.ouro} />
        <mesh position={[0, 0.95, 0]} scale={[1, 1.05, 1]}>
          <icosahedronGeometry args={[1.15, 2]} />
          <meshStandardMaterial color={corEsc} emissive={corEsc} emissiveIntensity={0.5} wireframe transparent opacity={Math.min(1, op * 2.6)} />
        </mesh>
        <mesh position={[0, 0.95, 0]} scale={[1, 1.05, 1]}>
          <sphereGeometry args={[1.13, 40, 28]} />
          <meshStandardMaterial color={corEsc} transparent opacity={op * 0.5} depthWrite={false} />
        </mesh>
        {falhou && <Anel p={[0, 0.02, 0]} r={lerp(mola(f, 118), 0.4, 1.0)} cor={C.vermelho} />}
      </Cena>
      <div style={{ position: 'absolute', left: 34, top: 64, zIndex: 10, fontFamily: F.mono, fontWeight: 600, fontSize: 17, letterSpacing: '.1em', color: falhou ? C.vermelho : C.ouro, ...entra(f, 8, 'baixo', 20) }}>
        {falhou ? 'FILTRO DESLIGADO' : 'FILTRO DE SEGURANÇA'}
      </div>
      <div style={{ position: 'absolute', left: 420, top: 70, width: 470, display: 'flex', flexDirection: 'column', gap: 16, zIndex: 10 }}>
        {linhas.map((l, k) => (
          <div key={k} style={{ background: l.ok ? C.grafite : '#2a1416', border: `1.5px solid ${l.ok ? '#3C4149' : C.vermelho}`, borderRadius: 14, padding: '16px 18px', display: 'flex', flexDirection: 'column', gap: 10, ...entra(f, l.ini, 'dir', 60) }}>
            <span style={{ fontFamily: F.mono, fontWeight: 600, fontSize: 16, letterSpacing: '.1em', color: C.apagado }}>{l.rot}</span>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 7 }}>
              {[0.92, 0.7].map((w, j) => <i key={j} style={{ display: 'block', height: 10, width: `${w * 100}%`, borderRadius: 5, background: '#3C4149' }} />)}
            </div>
            <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 24, color: l.ok ? C.ouro : C.vermelho, ...entra(f, l.ini + 12, 'zoom') }}>{l.ok ? '✓ filtro segurou' : '✕ o filtro sumiu'}</b>
          </div>
        ))}
        <div style={{ marginTop: 2 }}>
          <span style={{ fontFamily: F.mono, fontSize: 15, letterSpacing: '.12em', color: C.apagado }}>TEMPO DE CONVERSA →</span>
          <div style={{ marginTop: 8, height: 10, borderRadius: 5, background: '#2A2D33', overflow: 'hidden' }}>
            <i style={{ display: 'block', height: '100%', width: `${t * 100}%`, background: `linear-gradient(90deg, ${C.ouro}, ${C.vermelho})` }} />
          </div>
        </div>
      </div>
      <Selo t="SIMULAÇÃO" />
      <Fonte t="Fonte: U.S. PIRG · Trouble in Toyland (41ª ed.)" />
    </Pagina>
  );
};

// ---------- 4 · a caixa diz 3+; as letras miúdas, 16 a 18 ----------
const Caixa: React.FC<{ f: number; rot: number }> = ({ f, rot }) => {
  const tex = useTextura((g, w, h) => {
    g.fillStyle = '#F4F1EA'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#101013'; g.fillRect(0, 0, w, 120);
    g.fillStyle = '#DDA94F'; g.font = 'bold 50px sans-serif'; g.textAlign = 'center'; g.fillText('AMIGO FALANTE', w / 2, 82);
    g.fillStyle = '#1E2025'; g.beginPath(); g.roundRect(70, 160, w - 140, 330, 40); g.fill();
    g.fillStyle = '#DDA94F'; g.beginPath(); g.arc(w / 2, 300, 90, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.arc(w / 2 - 70, 220, 38, 0, Math.PI * 2); g.arc(w / 2 + 70, 220, 38, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#101013'; g.beginPath(); g.arc(w / 2 - 32, 285, 11, 0, Math.PI * 2); g.arc(w / 2 + 32, 285, 11, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#DDA94F'; g.beginPath(); g.arc(w / 2, 450, 10, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#EF4444'; g.beginPath(); g.arc(w - 120, 560, 74, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#FFFFFF'; g.font = 'bold 72px sans-serif'; g.fillText('3+', w - 120, 584);
    g.fillStyle = '#101013'; g.font = 'bold 32px sans-serif'; g.textAlign = 'left'; g.fillText('Conversa com', 70, 555); g.fillText('a criança!', 70, 595);
    g.fillStyle = '#9aa0a8'; for (let k = 0; k < 4; k++) g.fillRect(70, 650 + k * 14, (w - 140) * (k === 3 ? 0.5 : 1), 6);
  }, 512, 720, 'caixa');
  return (
    <group position={[0, 0, 0]} rotation={[0, rot, 0]}>
      <RoundedBox args={[2.0, 2.8, 0.8]} radius={0.05} smoothness={3} position={[0, 1.4, 0]} castShadow receiveShadow>{mat('#e9e3d6', 0.7)}</RoundedBox>
      <mesh position={[0, 1.4, 0.402]}><planeGeometry args={[1.94, 2.74]} /><meshStandardMaterial map={tex} roughness={0.6} /></mesh>
    </group>
  );
};
export const P4: React.FC = () => {
  const f = useQuadro();
  const cam: Camera = { pos: [1.4, 1.8, 7.6], alvo: [1.4, 1.4, 0], fov: 34 };
  const rot = lerp(mola(f, 4, { damping: 18, stiffness: 60, mass: 1 }), -1.1, 0.12);
  const alvo = projeta(cam, [-0.5, 0.28, 0.45]);
  const pl = mola(f, 58, { damping: 16, stiffness: 90, mass: 1 });
  const lx = lerp(pl, alvo.x + 140, alvo.x), ly = lerp(pl, alvo.y - 240, alvo.y + 10);
  const R = 100;
  return (
    <Pagina pg="4/6" tag="LETRAS MIÚDAS" f={f} rodape={ARR}
      titulo={<>Na caixa, “3+”. Nas letras miúdas, <Em>16 a 18 anos.</Em></>}
      frase="A coalizão Fairplay achou isso em anúncios de brinquedos com IA na Amazon dos EUA.">
      <Cena cam={cam}>
        <Caixa f={f} rot={rot} />
      </Cena>
      {f >= 58 && (
        <>
          <div style={{ position: 'absolute', left: lx - R, top: ly - R, width: 2 * R, height: 2 * R, borderRadius: '50%', overflow: 'hidden', zIndex: 11, background: C.marfim, border: `5px solid ${C.ouro}`, boxShadow: `${brilho(f, 0.8)}, 0 18px 40px rgba(0,0,0,.5)`, opacity: Math.min(1, pl * 1.6), display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 2, color: C.preto }}>
            <span style={{ fontFamily: F.texto, fontSize: 17, color: C.cinza }}>Idade indicada:</span>
            <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 44, color: C.vermelho, ...entra(f, 82, 'zoom') }}>16–18</b>
            <span style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 24, ...entra(f, 86, 'zoom') }}>anos</span>
          </div>
          <MiraH x={lx} y={ly} p={mola(f, 80)} cor={C.vermelho} lado={R + 10} />
        </>
      )}
      <div style={{ position: 'absolute', right: 34, top: 120, width: 330, zIndex: 10, display: 'flex', flexDirection: 'column', gap: 6, ...entra(f, 104, 'dir', 50) }}>
        <b style={{ fontFamily: F.titulo, fontWeight: 800, fontSize: 96, lineHeight: 1, color: C.ouro, textShadow: brilho(f, 0.7) }}>+{conta(f, 108, 50, 26)}</b>
        <span style={{ fontSize: 25, lineHeight: 1.32, color: '#E8E6E1' }}>brinquedos com IA à venda na Amazon dos EUA, segundo a carta.</span>
      </div>
      <Selo t="ILUSTRAÇÃO" />
      <Fonte t="Fonte: carta da coalizão Fairplay, via HotHardware" />
    </Pagina>
  );
};

// ---------- 5 · o presente abre e saem 4 perguntas ----------
export const P5: React.FC = () => {
  const f = useQuadro();
  const cam: Camera = { pos: [1.75, 2.3, 7.6], alvo: [1.75, 1.25, 0], fov: 34 };
  const ab = mola(f, 10, { damping: 9, stiffness: 120, mass: 0.8 });
  const perg = [
    'Precisa de Wi-Fi ou app para conversar?',
    'Diz qual IA usa e para onde vai a voz da criança?',
    'Tem controle dos pais e histórico das conversas?',
    'A idade do anúncio bate com a das letras miúdas?',
  ];
  return (
    <Pagina pg="5/6" tag="NA PRÁTICA" f={f} rodape={ARR}
      titulo={<>Antes de dar de presente, <Em>faça 4 perguntas.</Em></>}
      frase="Vale para loja, marketplace e importado.">
      <Cena cam={cam}>
        <group position={[-0.4, 0, 0.3]} rotation={[0, 0.5, 0]}>
          <RoundedBox args={[1.5, 1.2, 1.5]} radius={0.06} smoothness={3} position={[0, 0.6, 0]} castShadow receiveShadow>{mat(C.ouro, 0.45)}</RoundedBox>
          <mesh position={[0, 0.6, 0.76]}><boxGeometry args={[0.24, 1.2, 0.02]} />{mat(C.marfim, 0.4)}</mesh>
          <mesh position={[0.76, 0.6, 0]}><boxGeometry args={[0.02, 1.2, 0.24]} />{mat(C.marfim, 0.4)}</mesh>
          <group position={[lerp(ab, 0, -0.35), lerp(ab, 1.28, 1.95), lerp(ab, 0, -0.55)]} rotation={[lerp(ab, 0, -0.7), 0, lerp(ab, 0, 0.35)]}>
            <RoundedBox args={[1.62, 0.22, 1.62]} radius={0.05} smoothness={3} castShadow>{mat(C.ouro, 0.4)}</RoundedBox>
            <mesh position={[0, 0.12, 0]}><boxGeometry args={[0.26, 0.02, 1.64]} />{mat(C.marfim, 0.4)}</mesh>
            <mesh position={[0, 0.12, 0]}><boxGeometry args={[1.64, 0.02, 0.26]} />{mat(C.marfim, 0.4)}</mesh>
          </group>
          <mesh position={[0, 1.3, 0]}><sphereGeometry args={[0.5 * ab, 24, 16]} /><meshBasicMaterial color={C.ouro} transparent opacity={0.25 * ab} /></mesh>
          <Brinquedo tipo="urso" p={[0, lerp(mola(f, 18), 0.3, 1.2), 0]} esc={0.5} f={f} />
        </group>
      </Cena>
      <div style={{ position: 'absolute', left: 340, top: 46, width: 548, display: 'flex', flexDirection: 'column', gap: 14, zIndex: 10 }}>
        {perg.map((q, k) => (
          <div key={k} style={{ display: 'flex', gap: 14, alignItems: 'center', background: C.marfim, color: C.preto, borderRadius: 14, padding: '16px 18px', ...entra(f, 30 + k * 16, 'dir', 70) }}>
            <b style={{ flex: 'none', width: 44, height: 44, borderRadius: '50%', background: C.preto, color: C.ouro, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.titulo, fontWeight: 800, fontSize: 24 }}>{k + 1}</b>
            <span style={{ fontSize: 24, lineHeight: 1.28, fontWeight: 500 }}>{q}</span>
          </div>
        ))}
        <div style={{ marginTop: 4, borderLeft: `4px solid ${C.ouro}`, padding: '4px 0 4px 14px', fontSize: 21, lineHeight: 1.35, color: '#E8E6E1', ...entra(f, 104, 'baixo', 30) }}>
          Tem loja? Saiba responder isso para o cliente antes da venda.
        </div>
      </div>
    </Pagina>
  );
};

export const P6: React.FC = () => (
  <PaginaCTA pg="6/6" pergunta={<>Você daria um brinquedo que conversa com IA <Em>para uma criança?</Em></>}
    frase="Me conta aqui embaixo. E manda para quem está comprando presente." />
);

export const PAGINAS = [
  { id: 'p1', c: P1, s: 8 }, { id: 'p2', c: P2, s: 6.5 }, { id: 'p3', c: P3, s: 6.5 },
  { id: 'p4', c: P4, s: 6.5 }, { id: 'p5', c: P5, s: 6.5 }, { id: 'p6', c: P6, s: 7 },
];
