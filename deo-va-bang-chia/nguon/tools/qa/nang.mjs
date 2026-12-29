// node tools/qa/nang.mjs NN [WxH] — how far the picture is lifted (px) for the subtitle bar in every beat when the story is played through, firing the frame events without drawing
import { open } from './lib.mjs'; const [, , n, size = '844x390'] = process.argv, [w, h] = size.split('x').map(Number);
const { p, snap, close } = await open(n, { w, h, log: false }); const S = await p.evaluate(() => window.__story.script.scenes.map((s) => s.beats.length)), out = [];
const fr = (n) => p.evaluate(async (n) => { const a = pc.Application.getApplication(); for (let i = 0; i < n; i++) { a.fire('prerender'); await new Promise((r) => setTimeout(r, 50)); } }, n);
const px = () => p.evaluate(() => { const c = pc.Application.getApplication().root.findByName('MainCamera').camera.camera; return Math.round(-c.projectionOffset.y * innerHeight / 2); });
for (let s = 0; s < S.length; s++) { await p.evaluate((s) => window.__story.goToScene(s, { instant: true }), s); await p.waitForTimeout(300); await fr(24); const L = [await px()];
  for (let b = 1; b < S[s]; b++) { await p.evaluate(([s, b]) => window.__story.step(s, b), [s, b]); await fr(30); L.push(await px()); } out.push(L.join(' ')); }
console.log(`ch${n} ${size} lift px: ${out.join(' | ')}`); await close();
