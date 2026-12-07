// Estilo "Explainer 3D" (pedido do Lucas em 07/12/2026): cenas em 3D de verdade (three.js via @remotion/three)
// dentro da caixa 920x660 do kit. Objetos de formas simples e arredondadas, luz suave, sombra, câmera que se move.
// Cores da identidade: marfim, dourado, grafite; vermelho só para risco/achado.
// Texto e marcações ficam em HTML por cima da cena; `projeta` converte um ponto 3D em pixel da caixa.
import React, { useLayoutEffect, useMemo } from 'react';
import * as THREE from 'three';
import { useThree } from '@react-three/fiber';
import { ThreeCanvas } from '@remotion/three';
import { RoundedBox } from '@react-three/drei';
// cópia de ferramentas/carrossel-remotion/src/tres.tsx com tamanho de cena configurável (Reels 1080x1920)
const C = { preto: '#101013', grafite: '#1E2025', grafite2: '#2A2D33', marfim: '#F4F1EA', ouro: '#DDA94F', bronze: '#A6752D', vermelho: '#EF4444' };

export const W3 = 920, H3 = 900;
export type V3 = [number, number, number];
export type Camera = { pos: V3; alvo: V3; fov?: number };

// câmera fixa por quadro (a cena é refeita a cada quadro)
const Cam: React.FC<Camera & { h: number }> = ({ pos, alvo, fov = 35, h }) => {
  const { camera } = useThree();
  useLayoutEffect(() => {
    const c = camera as THREE.PerspectiveCamera;
    c.fov = fov; c.aspect = W3 / h; c.near = 0.1; c.far = 100;
    c.position.set(...pos); c.lookAt(...alvo); c.updateProjectionMatrix(); c.updateMatrixWorld();
  });
  return null;
};

// ponto 3D -> pixel na caixa (mesma câmera da cena)
export const projeta = (cam: Camera, p: V3, h = H3) => {
  const c = new THREE.PerspectiveCamera(cam.fov ?? 35, W3 / h, 0.1, 100);
  c.position.set(...cam.pos); c.lookAt(...cam.alvo); c.updateProjectionMatrix(); c.updateMatrixWorld();
  const v = new THREE.Vector3(...p).project(c);
  return { x: ((v.x + 1) / 2) * W3, y: ((1 - v.y) / 2) * h };
};

// palco: luz de estúdio suave + chão que recebe sombra
export const Cena: React.FC<{ cam: Camera; children: React.ReactNode; chao?: boolean; luz?: number; h?: number }> = ({ cam, children, chao = true, luz = 1, h = H3 }) => (
  <div style={{ position: 'absolute', inset: 0 }}>
    <ThreeCanvas width={W3} height={h} shadows gl={{ antialias: true, alpha: true, preserveDrawingBuffer: true }} camera={{ fov: cam.fov ?? 35, position: cam.pos }}>
      <Cam {...cam} h={h} />
      <fog attach="fog" args={[C.preto, 9, 22]} />
      <hemisphereLight args={['#fff6e6', '#15161a', 0.9 * luz]} />
      <directionalLight position={[3.5, 6, 4]} intensity={1.6 * luz} castShadow shadow-mapSize={[1024, 1024]}
        shadow-camera-left={-6} shadow-camera-right={6} shadow-camera-top={6} shadow-camera-bottom={-6} shadow-bias={-0.0005} />
      <directionalLight position={[-4, 2.5, -3]} intensity={0.7 * luz} color={C.ouro} />
      {chao && (
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} receiveShadow>
          <planeGeometry args={[40, 40]} />
          <meshStandardMaterial color="#17181c" roughness={0.95} />
        </mesh>
      )}
      {children}
    </ThreeCanvas>
  </div>
);

const mat = (cor: string, r = 0.55, extra: Partial<THREE.MeshStandardMaterialParameters> = {}) => (
  <meshStandardMaterial color={cor} roughness={r} metalness={0.05} {...extra} />
);
const Esfera: React.FC<{ p: V3; r: number; cor: string; s?: V3; emis?: number }> = ({ p, r, cor, s = [1, 1, 1], emis = 0 }) => (
  <mesh position={p} scale={s} castShadow>
    <sphereGeometry args={[r, 40, 28]} />
    {mat(cor, 0.5, emis ? { emissive: cor, emissiveIntensity: emis } : {})}
  </mesh>
);

// luzinha de "estou falando com a IA": disco dourado que pulsa
const LuzIA: React.FC<{ p: V3; f: number; cor?: string; forca?: number }> = ({ p, f, cor = C.ouro, forca = 1 }) => (
  <mesh position={p}>
    <sphereGeometry args={[0.075, 20, 14]} />
    <meshStandardMaterial color={cor} emissive={cor} emissiveIntensity={(1.2 + Math.sin(f / 5) * 0.8) * forca} />
  </mesh>
);

export type Brinq = { tipo: 'urso' | 'robo' | 'coelho' | 'panda'; p: V3; rot?: number; esc?: number; f: number; luz?: string };

export const Brinquedo: React.FC<Brinq> = ({ tipo, p, rot = 0, esc = 1, f, luz }) => (
  <group position={p} rotation={[0, rot, 0]} scale={esc}>
    {tipo === 'urso' && (<>
      <Esfera p={[0, 0.5, 0]} r={0.48} s={[1, 1.05, 0.9]} cor={C.ouro} />
      <Esfera p={[0, 1.18, 0.02]} r={0.38} cor={C.ouro} />
      <Esfera p={[-0.28, 1.5, 0]} r={0.13} cor={C.ouro} /><Esfera p={[0.28, 1.5, 0]} r={0.13} cor={C.ouro} />
      <Esfera p={[0, 1.1, 0.33]} r={0.15} s={[1.2, 0.9, 0.8]} cor={C.marfim} />
      <Esfera p={[0, 1.15, 0.45]} r={0.045} cor={C.preto} />
      <Esfera p={[-0.13, 1.27, 0.32]} r={0.045} cor={C.preto} /><Esfera p={[0.13, 1.27, 0.32]} r={0.045} cor={C.preto} />
      <Esfera p={[-0.42, 0.62, 0.1]} r={0.15} s={[1, 1.4, 1]} cor={C.ouro} /><Esfera p={[0.42, 0.62, 0.1]} r={0.15} s={[1, 1.4, 1]} cor={C.ouro} />
      <Esfera p={[-0.2, 0.1, 0.2]} r={0.16} cor={C.ouro} /><Esfera p={[0.2, 0.1, 0.2]} r={0.16} cor={C.ouro} />
      <LuzIA p={[0, 0.6, 0.43]} f={f} cor={luz} />
    </>)}
    {tipo === 'robo' && (<>
      <RoundedBox args={[0.8, 0.72, 0.56]} radius={0.12} smoothness={4} position={[0, 0.46, 0]} castShadow>{mat(C.marfim, 0.4)}</RoundedBox>
      <RoundedBox args={[0.7, 0.52, 0.5]} radius={0.14} smoothness={4} position={[0, 1.14, 0]} castShadow>{mat(C.marfim, 0.4)}</RoundedBox>
      <RoundedBox args={[0.54, 0.24, 0.06]} radius={0.06} smoothness={3} position={[0, 1.16, 0.24]}>{mat('#1b1c21', 0.25)}</RoundedBox>
      <Esfera p={[-0.12, 1.16, 0.28]} r={0.045} cor={C.ouro} emis={1.4} /><Esfera p={[0.12, 1.16, 0.28]} r={0.045} cor={C.ouro} emis={1.4} />
      <mesh position={[0, 1.5, 0]} castShadow><cylinderGeometry args={[0.02, 0.02, 0.22]} />{mat(C.grafite2)}</mesh>
      <LuzIA p={[0, 1.63, 0]} f={f} cor={luz} />
      <Esfera p={[-0.5, 0.5, 0]} r={0.12} s={[1, 1.6, 1]} cor={C.ouro} /><Esfera p={[0.5, 0.5, 0]} r={0.12} s={[1, 1.6, 1]} cor={C.ouro} />
      <RoundedBox args={[0.3, 0.1, 0.05]} radius={0.03} smoothness={3} position={[0, 0.5, 0.29]}>{mat(C.grafite2)}</RoundedBox>
    </>)}
    {tipo === 'coelho' && (<>
      <Esfera p={[0, 0.48, 0]} r={0.44} s={[1, 1.08, 0.92]} cor={C.marfim} />
      <Esfera p={[0, 1.12, 0.02]} r={0.33} cor={C.marfim} />
      <Esfera p={[-0.14, 1.62, 0]} r={0.1} s={[1, 3.2, 0.7]} cor={C.marfim} /><Esfera p={[0.14, 1.62, 0]} r={0.1} s={[1, 3.2, 0.7]} cor={C.marfim} />
      <Esfera p={[-0.14, 1.62, 0.05]} r={0.06} s={[1, 3.4, 0.4]} cor={C.ouro} /><Esfera p={[0.14, 1.62, 0.05]} r={0.06} s={[1, 3.4, 0.4]} cor={C.ouro} />
      <Esfera p={[-0.11, 1.18, 0.28]} r={0.042} cor={C.preto} /><Esfera p={[0.11, 1.18, 0.28]} r={0.042} cor={C.preto} />
      <Esfera p={[0, 1.07, 0.32]} r={0.04} cor={C.bronze} />
      <LuzIA p={[0, 0.55, 0.42]} f={f} cor={luz} />
    </>)}
    {tipo === 'panda' && (<>
      <Esfera p={[0, 0.5, 0]} r={0.46} s={[1.05, 1, 0.92]} cor={C.marfim} />
      <Esfera p={[0, 1.14, 0.02]} r={0.37} cor={C.marfim} />
      <Esfera p={[-0.27, 1.44, 0]} r={0.12} cor={C.grafite} /><Esfera p={[0.27, 1.44, 0]} r={0.12} cor={C.grafite} />
      <Esfera p={[-0.13, 1.2, 0.33]} r={0.08} s={[1, 1.3, 0.6]} cor={C.grafite} /><Esfera p={[0.13, 1.2, 0.33]} r={0.08} s={[1, 1.3, 0.6]} cor={C.grafite} />
      <Esfera p={[-0.13, 1.21, 0.37]} r={0.03} cor={C.marfim} /><Esfera p={[0.13, 1.21, 0.37]} r={0.03} cor={C.marfim} />
      <Esfera p={[0, 1.06, 0.36]} r={0.04} cor={C.preto} />
      <Esfera p={[-0.42, 0.6, 0.08]} r={0.15} s={[1, 1.4, 1]} cor={C.grafite} /><Esfera p={[0.42, 0.6, 0.08]} r={0.15} s={[1, 1.4, 1]} cor={C.grafite} />
      <LuzIA p={[0, 0.6, 0.42]} f={f} cor={luz} />
    </>)}
  </group>
);

// prateleira de loja
export const Prateleira: React.FC<{ p?: V3; larg?: number }> = ({ p = [0, 0, 0], larg = 7 }) => (
  <group position={p}>
    <RoundedBox args={[larg, 0.16, 1.3]} radius={0.05} smoothness={3} position={[0, 0.08, 0]} receiveShadow castShadow>{mat(C.grafite2, 0.7)}</RoundedBox>
    <RoundedBox args={[larg, 0.06, 0.06]} radius={0.02} smoothness={2} position={[0, 0.17, 0.66]}>{mat(C.ouro, 0.35, { metalness: 0.6 })}</RoundedBox>
    <mesh position={[0, 1.5, -0.7]} receiveShadow><boxGeometry args={[larg, 3.2, 0.1]} />{mat('#1d1f24', 0.9)}</mesh>
  </group>
);

// anel no chão (vermelho = risco; dourado = destaque)
export const Anel: React.FC<{ p: V3; r: number; cor: string; op?: number; esp?: number }> = ({ p, r, cor, op = 1, esp = 0.035 }) => (
  <mesh position={p} rotation={[-Math.PI / 2, 0, 0]}>
    <torusGeometry args={[r, esp, 12, 64]} />
    <meshStandardMaterial color={cor} emissive={cor} emissiveIntensity={1.6} transparent opacity={op} />
  </mesh>
);

// textura com texto (rótulos de caixa); fonte genérica para não variar entre quadros
export const useTextura = (desenha: (g: CanvasRenderingContext2D, w: number, h: number) => void, w = 512, h = 512, chave = '') =>
  useMemo(() => {
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
    const g = cv.getContext('2d')!; desenha(g, w, h);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [chave]);

export { RoundedBox, mat };
