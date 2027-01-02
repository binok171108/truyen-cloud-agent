// node tools/qa/runs.mjs NN [1-2|3-4] [nopic] — lets the story run by itself (no touch, no pictures but one in the middle of each scene change) and watches every step of every friend:
// who comes closer than 10 cm (middle of the body) to a wall, table, tree, or walks into a thing standing on the floor. "THROUGH" = the middle of the body was inside it. Pictures /tmp/runs/chNN
import { open } from './lib.mjs'; import { watch, report } from './watch.mjs'; import fs from 'node:fs'; const [, , n, part = '1-9', nopic] = process.argv, [f, t] = part.split('-').map(Number), O = `/tmp/runs/ch${n}`; fs.mkdirSync(O, { recursive: true }); const { p, snap, errs, close } = await open(n);
await watch(p);
const calm = (cap) => p.waitForFunction(() => !Object.values(window.__story.cast.actors).some((a) => a.wrap.enabled && a.waypoints?.length) && !window.__story.world.traveling, null, { timeout: cap, polling: 80 }).catch(() => {});
const N = await p.evaluate(() => window.__story.script.scenes.map((s) => s.beats.length));
for (let s = f - 1; s < Math.min(t, N.length); s++) for (let b = 0; b < N[s]; b++) {
  if (s === f - 1 && b === 0) { await p.evaluate(([s, l]) => (s ? window.__story.goToScene(s - 1, { instant: true, targetBeat: l }) : window.__story.goToScene(0, { instant: true, targetBeat: 0 })), [s, s ? N[s - 1] - 1 : 0]); await p.waitForTimeout(500); if (!s) continue; }
  await p.evaluate(([s, b]) => window.__story.step(s, b), [s, b]);
  if (b === 0) { await p.waitForTimeout(1500); if (!nopic) await snap(`${O}/s${s}-${s + 1}a.jpg`); await p.waitForTimeout(500); if (!nopic) await snap(`${O}/s${s}-${s + 1}b.jpg`); }
  await p.waitForTimeout(700); await calm(9000); await p.waitForTimeout(600); await calm(3500);
  // the child's step is played too, one touch after the other, with all that it moves (chapters 1 and 2: the walks only)
  const parts = await p.evaluate(async () => { const { xepXong } = await import(new URL('../shared/tro-moi.js?v=1', location.href).href), st = window.__story, it = st.script.scenes[st.getSceneIdx()].beats[st.getBeatIdx()].interactive; if (!it || ['quiz', 'pick', 'erase'].includes(it.kind || it.type)) return 0; const old = !st.world.J, W = (l) => (old ? l.filter((c) => ['walk', 'interact', 'leave'].includes(c[0])) : l), T = (n, l = []) => Array.from({ length: n || 1 }, () => l).flat();
    window.__parts = old ? [W([...(it.do || []), ...(it.onDone || [])])] : [it.do || [], ...(it.targets || []).map((t) => [...T(t.times, t.each), ...(t.do || [])]), ...(it.items || []).map((t) => [['put', t.prop, t.to, t.rot || null, 0], ...(t.do || [])]), ...(it.steps || []).map((t) => t.do || []), ...(['hung', 'quay'].includes(it.kind) ? [0, .25, .5, .75, 1] : ['nhip', 'denpin', 'noi'].includes(it.kind) ? [xepXong(it)] : []), 'drive', it.onDone || []].filter((l) => typeof l === 'number' || (l === 'drive' ? it.drive?.length : l.length)); it.__done = true; return window.__parts.length; });
  for (let k = 0; k < parts; k++) { await p.evaluate((k) => { const l = window.__parts[k]; if (l === 'drive') window.__drive?.(1); else if (typeof l === 'number') window.__drive?.(l); else for (const c of l) window.__story.world.run(c); }, k); await p.waitForTimeout(k < parts - 1 ? 420 : 700); await calm(4000); }
  await calm(4000);
}
await report(p, n, part, errs); await close();
