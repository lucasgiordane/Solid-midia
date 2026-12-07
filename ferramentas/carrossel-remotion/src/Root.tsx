import React from 'react';
import { Composition } from 'remotion';
import { FPS } from './kit';
import * as c20261206 from './posts/c20261206';
import * as c20261207 from './posts/c20261207';

// Cada carrossel novo: criar src/posts/cAAAAMMDD.tsx (exporta PAGINAS) e registrar aqui.
const POSTS: Record<string, { id: string; c: React.FC; s: number }[]> = {
  c20261206: c20261206.PAGINAS,
  c20261207: c20261207.PAGINAS,
};

export const Root: React.FC = () => (
  <>
    {Object.entries(POSTS).flatMap(([post, pags]) =>
      pags.map((p) => (
        <Composition key={`${post}-${p.id}`} id={`${post}-${p.id}`} component={p.c}
          durationInFrames={Math.round(p.s * FPS)} fps={FPS} width={1080} height={1350} />
      )),
    )}
  </>
);
