import { Config } from '@remotion/cli/config';
Config.setEntryPoint('src/index.ts');
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(92);
Config.setCodec('h264');
Config.setCrf(18);
// cenas 3D (three.js): WebGL. No Mac 'angle'; na nuvem sem GPU use --gl=swangle no render.
Config.setChromiumOpenGlRenderer('angle');
