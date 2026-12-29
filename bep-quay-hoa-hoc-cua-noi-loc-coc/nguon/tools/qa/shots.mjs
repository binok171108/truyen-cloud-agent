// node tools/qa/shots.mjs NN [outDir] [s1b1,s2b3|all] [WxH] — one still per beat (state as after a jump), with feet/overlap/draw checks
import { open } from './lib.mjs'; import fs from 'node:fs';
const [, , n, out = `/tmp/shots/ch${process.argv[2]}`, pick = 'all', size = '844x390'] = process.argv, [w, h] = size.split('x').map(Number);
const { p, snap, errs, close } = await open(n, { w, h }); fs.mkdirSync(out, { recursive: true });
const beats = await p.evaluate(() => window.__story.script.scenes.flatMap((s, i) => s.beats.map((b, j) => [i, j]))); const want = pick === 'all' ? null : new Set(pick.split(','));
for (const [s, b] of beats) {
  const id = `s${s + 1}b${b + 1}`; if (want && !want.has(id)) continue;
  await p.evaluate(([s, b]) => window.__story.goToScene(s, { instant: true, targetBeat: b }), [s, b]); await p.waitForTimeout(1500);
  await snap(`${out}/${id}.jpg`);
  const r = await p.evaluate(() => {
    const st = window.__story, cam = pc.Application.getApplication().root.findByName('MainCamera').camera, H = innerHeight, dock = document.querySelector('.subtitle-dock').getBoundingClientRect().top, o = { ov: st.auditOverlaps(), draws: window.__draws ?? 0, low: [], out: [] };
    for (const a of Object.values(st.cast.actors)) { if (!a.wrap.enabled || a.visible === false || a.spec.hover) continue; const q = a.wrap.getPosition(), f = cam.worldToScreen(q), t = cam.worldToScreen(new pc.Vec3(q.x, q.y + a.spec.height, q.z)); if (f.y > dock + 2 && f.x > 0 && f.x < innerWidth) o.low.push(a.spec.id); if (!st.world.camera?.focused && (f.x < 12 || f.x > innerWidth - 12 || t.y < 0)) o.out.push(a.spec.id); } return o; });
  const v = await p.evaluate(() => { const st = window.__story, a = st.cast.actors.com, cam = pc.Application.getApplication().root.findByName('MainCamera').camera; if (!a || !a.wrap.enabled || a.visible === false) return null; const q = a.wrap.getPosition(), f = cam.worldToScreen(q), t = cam.worldToScreen(new pc.Vec3(q.x, q.y + a.spec.height, q.z)); return [f.x, f.y, t.y].map(Math.round); }); if (v) console.log('COM', id, ...v);
  console.log(id, 'draws', r.draws, r.ov?.length ? 'OVERLAP ' + JSON.stringify(r.ov) : '', r.low.length ? 'UNDER_SUBTITLE ' + r.low : '', r.out.length ? 'off-frame ' + r.out : '');
}
console.log(errs.length ? `ERRORS ${errs.length}` : 'no errors'); await close();
