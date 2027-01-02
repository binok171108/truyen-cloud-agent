// Story Kit v9 Starter World Builder — Forced A Day Out Palette + WebGPU + Zone Culling + Mesh Merging
import { applyStorybookShader, setStorybookTime } from '../engine/storybook-shader.js';
import { buildInstancedMeadow } from '../engine/meadow-instanced.js';
import { buildWatercolorTreeBillboards } from '../engine/tree-billboards.js';
import {
  loadPalettePreset,
  loadGlbContainer,
  createZoneVisibilityController,
  startPerfMonitor,
} from '../engine/world-helpers-v9.js';

export async function buildWorldStage(app, script) {
  const root = new pc.Entity('Stage_V9World');
  app.root.addChild(root);

  const { key: palettePreset, preset, LT, SH } = await loadPalettePreset(
    '../engine/palette-lock.json',
    script.palettePreset || 'a-day-out-meadow'
  );

  app.scene.fog.type = pc.FOG_LINEAR;
  app.scene.fog.color = new pc.Color().fromString(LT.fogColor || '#c4e4e6');
  app.scene.fog.start = LT.fogStart ?? 30.0;
  app.scene.fog.end = LT.fogEnd ?? 82.0;

  // Replace with your chapter's unified 3D GLB (<= 1.8 MB, WebP textures, UV0+UV1):
  // const glbAsset = await loadGlbContainer(app, './models/chapter_world_stage.glb?v=v1');
  // const worldEnt = glbAsset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: false });
  // root.addChild(worldEnt);
  // Apply applyStorybookShader(mat, profile, SH, LT) + mi.cull = true on static meshes
  // Call buildInstancedMeadow(...) + buildWatercolorTreeBillboards(...) for outdoor scenes!

  const zone1Group = new pc.Entity('Zone1_DynamicGroup');
  const zone2Group = new pc.Entity('Zone2_DynamicGroup');
  root.addChild(zone1Group);
  root.addChild(zone2Group);

  const updateZoneVisibility = createZoneVisibilityController([
    { id: 'zone_1', centerX: 0.0, radius: 6.5, nodes: [zone1Group] },
    { id: 'zone_2', centerX: 18.0, radius: 6.5, nodes: [zone2Group] },
  ]);
  updateZoneVisibility(0, 0);

  startPerfMonitor(app, { stageBytes: 0, sceneCount: script.scenes.length, palettePreset });

  return {
    root,
    palette: { preset, SH, LT },
    heightFn: () => 0,
    obstacles: [],
    updateZoneVisibility,
    update(elapsed) { setStorybookTime(app, elapsed); },
  };
}
