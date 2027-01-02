// node tools/qa/thu.mjs NN [WxH] [tro,cham] [scene]  — uses the book's own steps by hand: the path (wander off, slip back, finish), drag (wrong ones, then right), swipe, tap/pick, touch lines; prints every spoken line
import { open } from './lib.mjs'; import fs from 'node:fs';
const [, , n, size = '844x390', what = 'tro,cham', only = ''] = process.argv, [w, h] = size.split('x').map(Number), out = `/tmp/thu/ch${n}-${size}`; fs.mkdirSync(out, { recursive: true });
const { p, snap, errs, close } = await open(n, { w, h }); await p.evaluate(() => { window.__said = []; addEventListener('thamtu:line', (e) => window.__said.push(e.detail.goc)); });
const go = async (s, b) => { await p.evaluate(([s, b]) => window.__story.goToScene(s, { instant: true, targetBeat: b }), [s, b]); await p.waitForTimeout(1500); await snap(); await p.waitForTimeout(250); };
const said = () => p.evaluate(() => window.__said.splice(0)), box = (q) => p.locator(q).boundingBox({ timeout: 4000 }), mid = (r) => [r.x + r.width / 2, r.y + r.height / 2];
const beats = await p.evaluate(() => window.__story.script.scenes.flatMap((s, i) => s.beats.map((b, j) => ({ i, j, k: b.interactive?.kind || b.interactive?.type, sai: (b.interactive?.items || []).some((x) => x.sai) })))), done = (b) => p.evaluate(([i, j]) => Boolean(window.__story.script.scenes[i].beats[j].interactive.__done), [b.i, b.j]);
if (what.includes('tro')) for (const b of beats) {
  if (b.k === 'path') {
    await go(b.i, b.j); const hud = await box('.kb-panel'); console.log('path panel bottom', Math.round(hud.y + hud.height)); const pts = async () => p.evaluate(([i, j]) => { const it = window.__story.script.scenes[i].beats[j].interactive, c = pc.Application.getApplication().root.findByName('MainCamera').camera, L = it.path, g = it.grab; return Array.from({ length: 41 }, (_, k) => { const x = k / 40 * (L.length - 1), a = Math.min(L.length - 2, Math.floor(x)), t = x - a, q = [0, 1, 2].map((d) => L[a][d] + (L[a + 1][d] - L[a][d]) * t + g[d]), s = c.worldToScreen(new pc.Vec3(...q)); return [s.x, s.y]; }); }, [b.i, b.j]);
    let P = await pts(); console.log('path on screen', P[0].map(Math.round), P[40].map(Math.round)); await snap(`${out}/path0.jpg`); await p.mouse.move(...P[0]); await p.mouse.down(); for (let k = 0; k <= 18; k++) await p.mouse.move(...P[k], { steps: 3 }); await snap(`${out}/path1.jpg`);
    await p.mouse.move(P[18][0] - 170, P[18][1] + 20, { steps: 8 }); await p.waitForTimeout(900); await p.mouse.up(); console.log('off the path: slipped?', await said(), 'done', await done(b)); await snap(`${out}/path2.jpg`);
    const r = mid(await box('.kb-pad:not(.kb-goal)')); let k0 = 0, best = 1e9; P.forEach((q, k) => { const d = Math.hypot(q[0] - r[0], q[1] - r[1]); if (d < best) { best = d; k0 = k; } }); console.log('frog waits at step', k0, 'of 40'); await p.mouse.move(...r); await p.mouse.down(); for (let k = k0; k <= 40; k++) await p.mouse.move(...P[k], { steps: 3 }); await p.waitForTimeout(700); await p.mouse.up(); console.log('path done', await done(b), await said()); await p.waitForTimeout(600); await snap(`${out}/path3.jpg`);
  }
  if (b.k === 'drag') {   // every wrong tile once, then every right one, by hand
    await go(b.i, b.j); await said(); await snap(`${out}/keo-${b.i + 1}${b.j + 1}-0.jpg`); const pads = p.locator('.kb-pad:not(.kb-goal)'), goals = p.locator('.kb-goal'), items = await p.evaluate(([i, j]) => window.__story.script.scenes[i].beats[j].interactive.items.map((x) => ({ sai: Boolean(x.sai), prop: x.prop, g: x.g })), [b.i, b.j]);
    const at = async (l, k) => mid(await l.nth(k).boundingBox({ timeout: 4000 })), drag = async (a, z) => { await p.mouse.move(...a); await p.mouse.down(); await p.mouse.move((a[0] + z[0]) / 2, (a[1] + z[1]) / 2 - 20, { steps: 6 }); await p.mouse.move(...z, { steps: 8 }); await p.waitForTimeout(150); await p.mouse.up(); await p.waitForTimeout(900); };
    for (const g of [...new Set(items.map((x) => x.g || 0))].sort()) { const I = items.filter((x) => (x.g || 0) === g), D = I.filter((x) => !x.sai), V = [], Z = []; await p.waitForTimeout(700); for (const k of I.keys()) V.push(await at(pads, k)); for (const k of D.keys()) Z.push(await at(goals, k));
      for (const [k, v] of V.entries()) if (v[0] < 22 || v[0] > w - 22 || v[1] < 50 || v[1] > h - 62) console.log('PAD_OUT', b.i + 1, b.j + 1, I[k].prop, v.map(Math.round));
      await snap(`${out}/keo-${b.i + 1}${b.j + 1}-g${g}.jpg`);
      for (const [k, x] of I.entries()) if (x.sai) { await drag(V[k], Z[0]); console.log('wrong', x.prop, 'done', await done(b), await said()); }
      for (const [q, x] of D.entries()) await drag(V[I.indexOf(x)], Z[q]); }
    await p.waitForTimeout(1200); const ok = await done(b); console.log(ok ? 'drag' : 'NOT_DONE drag', b.i + 1, b.j + 1, 'done', ok, await said()); await snap(`${out}/keo-${b.i + 1}${b.j + 1}-1.jpg`);
  }
  if (b.k === 'swipe') {   // back and forth under the finger; shows how far the bar is halfway
    await go(b.i, b.j); await said(); const r = await box('.kb-swipe'); await snap(`${out}/vuot-${b.i + 1}${b.j + 1}-0.jpg`); const [cx, cy] = mid(r), R = r.width * .38; await p.mouse.move(cx, cy); await p.mouse.down();
    for (let k = 0; k < 40 && !(await done(b)); k++) { await p.mouse.move(cx + (k % 2 ? R : -R), cy + (k % 4 < 2 ? 6 : -6), { steps: 5 }); if (k === 7) await snap(`${out}/vuot-${b.i + 1}${b.j + 1}-1.jpg`); }
    await p.mouse.up(); await p.waitForTimeout(1100); const ok = await done(b); console.log(ok ? 'swipe' : 'NOT_DONE swipe', b.i + 1, b.j + 1, 'done', ok, await said()); await snap(`${out}/vuot-${b.i + 1}${b.j + 1}-2.jpg`);
  }
  if (b.k === 'pick') {   // pick renders .kb-opt buttons (not .kb-pad)
    await go(b.i, b.j); await said(); await snap(`${out}/chon-${b.i + 1}${b.j + 1}-0.jpg`);
    const opts = p.locator('.kb-opt'); const N = await opts.count();
    for (let k = 0; k < N && !(await done(b)); k++) { const r = await opts.nth(k).boundingBox({ timeout: 2500 }).catch(() => null); if (!r) continue; await p.mouse.click(...mid(r)); await p.waitForTimeout(1100); console.log('pick', k, 'done', await done(b), await said()); }
    if (!(await done(b))) console.log('NOT_DONE pick', b.i + 1, b.j + 1); await snap(`${out}/chon-${b.i + 1}${b.j + 1}-1.jpg`);
  }
  if (b.k === 'tap') {   // the wrong or trial ones first, then the right ones
    await go(b.i, b.j); await said(); await snap(`${out}/cham-${b.i + 1}${b.j + 1}-0.jpg`); const pads = p.locator('.kb-pad'), sai = await p.evaluate(([i, j]) => window.__story.script.scenes[i].beats[j].interactive.items.map((x) => (x.sai ? 1 : 0)), [b.i, b.j]).catch(() => []), N = await pads.count();
    const ord = [...Array(N).keys()].sort((a, c) => (sai[c] || 0) - (sai[a] || 0)); const R0 = []; for (const k of ord) R0[k] = await pads.nth(k).boundingBox({ timeout: 2500 }).catch(() => null);   // boxes first: a pad that is done leaves the list
    for (const k of [...ord, ...ord.filter((k) => !sai[k]), ...ord.filter((k) => !sai[k])]) { if (await done(b)) break; const r = (await pads.count()) === N ? await pads.nth(k).boundingBox({ timeout: 2500 }).catch(() => null) : R0[k]; if (!r) continue; await p.mouse.click(...mid(r)); await p.waitForTimeout(1300); console.log('tap', k, 'done', await done(b), await said()); }
    if (!(await done(b))) console.log('NOT_DONE tap', b.i + 1, b.j + 1); await snap(`${out}/cham-${b.i + 1}${b.j + 1}-1.jpg`);
  }
}
// touch lines: every one must be reachable on some beat, at least 44 px, and not under the bars
if (!what.includes('cham')) { console.log(errs.length ? `ERRORS ${errs.length}` : 'no errors'); await close(); process.exit(0); }
const want = await p.evaluate(() => window.__story.script.scenes.map((s) => s.cham.map((c) => c.goc))), got = new Set();
for (let i = 0; i < want.length; i++) { if (only && +only !== i + 1) continue; const nb = beats.filter((b) => b.i === i && !b.k).map((b) => b.j); for (const j of nb) { if (want[i].every((g) => got.has(g))) break; await go(i, j); await p.waitForTimeout(500); await said(); const L = p.locator('.kb-cham-dot:not([hidden])'), c = await L.count(); for (let k = 0; k < c; k++) { const q = await L.nth(k).boundingBox().catch(() => null); if (!q) continue; await p.mouse.click(...mid(q)); await p.waitForTimeout(250); const g = await said(); for (const x of g) if (x) { if (!got.has(x.replace(/^[^.]+\./, '')) && got.size % 6 === 0) await snap(`${out}/cham-${got.size}.jpg`); got.add(x.replace(/^[^.]+\./, '')); } } const s = await p.evaluate(() => [window.__story.getSceneIdx(), window.__story.getBeatIdx()]); if (s[0] !== i || s[1] !== j) console.log('STORY MOVED ON BY A TOUCH LINE', i, j, s); } }
const miss = want.filter((_, i) => !only || +only === i + 1).flat().filter((g) => !got.has(g)); console.log('touch lines heard', got.size, 'of', want.filter((_, i) => !only || +only === i + 1).flat().length, miss.length ? 'MISSING ' + miss : ''); console.log(errs.length ? `ERRORS ${errs.length}` : 'no errors'); await close();
