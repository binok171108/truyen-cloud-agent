// node tools/qa/draws.mjs NN [out.json] [s1b1,…|all] — draw calls and triangles of every beat, split by what is drawn (steady frame), plus the shadow map pass (only on frames that re-bake it)
import { open } from './lib.mjs'; import fs from 'node:fs';
const [, , n, out = `/tmp/draws-${process.argv[2]}.json`, pick = 'all'] = process.argv;
const { p, errs, close } = await open(n, { query: process.env.Q || 'gpu=webgl' });
await p.evaluate(() => {
  const app = pc.Application.getApplication(), R = app.renderer, SR = R.shadowRenderer || R._shadowRenderer, F = R.renderForwardInternal, S = SR.submitCasters; window.__f = []; window.__s = [];
  R.renderForwardInternal = function (c, L, ...a) { for (const m of L.drawCalls) window.__f.push(m); return F.call(this, c, L, ...a); };
  SR.submitCasters = function (L, ...a) { for (const m of L) window.__s.push(m); return S.call(this, L, ...a); };
  const path = (e) => { const a = []; while (e) { a.push(e.name); e = e.parent; } return a; };
  const kind = (m) => { const a = path(m.node); const has = (r) => a.find((x) => r.test(x)); if (has(/^Gop_/)) return ['gộp', has(/^Gop_/)]; if (has(/^Prop_/)) return ['đồ vật', has(/^Prop_/).slice(5) + '/' + m.node.name]; if (has(/^Butterfl/)) return ['bướm', a[0]]; if (has(/^Dress_/)) return ['trang trí', a[0]]; if (has(/^(Z_|Terrain_World)/)) return ['bối cảnh', has(/^(Z_|Terrain_World)/)]; if (has(/^Sky$/)) return ['trời', a[0]]; if (has(/Instanced|TreeBill|Water/)) return ['cây cỏ nước', a[0]]; if (has(/^(shadow_|ContactShadows)/)) return ['bóng chân', a[0]]; if (has(/^Stage_/)) return ['khác', a.slice(0, 3).join('<')]; return ['nhân vật', a.slice(0, 4).join('<')]; };
  const tri = (m) => (m.mesh.primitive[0].count / 3) * (m.instancingCount || 1);
  window.__one = () => new Promise((r) => { window.__f = []; window.__s = []; const d = app.graphicsDevice; app.renderNextFrame = true; app.once('postrender', () => { const total = d._drawCallsPerFrame, by = {}, list = []; let t = 0; for (const m of window.__f) { const [k, nm] = kind(m); by[k] = (by[k] || 0) + 1; t += tri(m); list.push(k + ':' + nm); } let st = 0; for (const m of window.__s) st += tri(m); r({ total, fwd: window.__f.length, sh: window.__s.length, tris: Math.round(t), shTris: Math.round(st), by, list }); }); });
  window.__bake = () => { app.root.findByName('PrimarySun').light.shadowUpdateMode = pc.SHADOWUPDATE_THISFRAME; };
});
const beats = await p.evaluate(() => window.__story.script.scenes.flatMap((s, i) => s.beats.map((b, j) => [i, j]))), want = pick === 'all' ? null : new Set(pick.split(',')), res = {};
for (const [s, b] of beats) {
  const id = `s${s + 1}b${b + 1}`; if (want && !want.has(id)) continue;
  await p.evaluate(([s, b]) => window.__story.goToScene(s, { instant: true, targetBeat: b }), [s, b]); await p.waitForTimeout(1500);
  const r = await p.evaluate(async () => { const first = await window.__one(), steady = await window.__one(); window.__bake(); const bake = await window.__one(); return { first: first.total, ...steady, bake: bake.total, shadow: bake.sh, shadowTris: bake.shTris }; }); res[id] = r;
  console.log(id.padEnd(5), 'kit đếm', r.first, '| khung thường', r.total, '| lượt bóng', r.shadow, '| tam giác', r.tris, '+ bóng', r.shadowTris, '|', Object.entries(r.by).map(([k, v]) => `${k} ${v}`).join(', '));
}
fs.writeFileSync(out, JSON.stringify(res)); console.log(errs.length ? `ERRORS ${errs.length}` : 'no errors'); await close();
