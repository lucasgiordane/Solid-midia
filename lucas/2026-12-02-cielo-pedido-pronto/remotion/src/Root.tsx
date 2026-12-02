import React from 'react';
import { Composition } from 'remotion';
import { Reels, FPS, duracaoTotal } from './Reels';

export const Root: React.FC = () => (
  <Composition
    id="Reels"
    component={Reels}
    durationInFrames={duracaoTotal()}
    fps={FPS}
    width={1080}
    height={1920}
  />
);
