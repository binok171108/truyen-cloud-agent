// node tools/qa/pairs.mjs NN [calm|fast] — nobody runs into or through somebody else. The story plays by itself on the page's own clock, run forward in even steps (60 pictures a second like a phone, much faster than real time):
// every pair of friends is measured in every single step: "INSIDE" = middles nearer than 46 cm (bodies are 50 to 60 cm wide). Also: walls and things (watch.mjs), and jumps (somebody moving faster than a run can be)
// calm = every walk is let finish; fast = a child in a hurry goes on to the next line half a second later
import { watchPairs } from './quan-sat.mjs';
import { open } from './lib.mjs'; import { watch, report } from './watch.mjs';
const [, , n, mode = 'calm'] = process.argv, { p, errs, close } = await open(n, { clock: true });
await p.clock.pauseAt(new Date(Date.now() + 60000)); await watch(p);
await watchPairs(p);
const run = (ms) => p.clock.runFor(Math.round(ms)), busy = () => p.evaluate(() => Object.values(window.__story.cast.actors).some((a) => a.wrap.enabled && a.waypoints?.length) || window.__story.world.traveling), calm = async (cap) => { for (let t = 0; t < cap && await busy(); t += 250) await run(250); };
const N = await p.evaluate(() => window.__story.script.scenes.map((s) => s.beats.length)); const fast = mode === 'fast';
for (let s = 0; s < N.length; s++) for (let b = 0; b < N[s]; b++) {
  if (!s && !b) { await p.evaluate(() => window.__story.goToScene(0, { instant: true, targetBeat: 0 })); await run(500); continue; }
  await p.evaluate(([s, b]) => window.__story.step(s, b), [s, b]); await run(fast ? 500 : 700); if (b === 0) { for (let t = 0; t < 9000 && await p.evaluate(() => Boolean(window.__story.world.traveling)); t += 250) await run(250); } if (!fast) { await calm(9000); await run(600); await calm(3500); }
  const parts = await p.evaluate(() => { const st = window.__story, it = st.script.scenes[st.getSceneIdx()].beats[st.getBeatIdx()].interactive; if (!it || ['quiz', 'pick', 'erase'].includes(it.kind || it.type)) return 0; const old = !st.world.J, W = (l) => (old ? l.filter((c) => ['walk', 'interact', 'leave'].includes(c[0])) : l), T = (n, l = []) => Array.from({ length: n || 1 }, () => l).flat();
    window.__parts = old ? [W([...(it.do || []), ...(it.onDone || [])])] : [it.do || [], ...(it.targets || []).map((t) => [...T(t.times, t.each), ...(t.do || [])]), ...(it.items || []).map((t) => [['put', t.prop, t.to, t.rot || null, 0], ...(t.do || [])]), ...(it.steps || []).map((t) => t.do || []), 'drive', it.onDone || []].filter((l) => l === 'drive' ? it.drive?.length : l.length); it.__done = true; return window.__parts.length; });
  for (let k = 0; k < parts; k++) { await p.evaluate((k) => { const l = window.__parts[k]; if (l === 'drive') window.__drive?.(1); else for (const c of l) window.__story.world.run(c); }, k); await run(k < parts - 1 ? 420 : 700); if (!fast) await calm(4000); }
  if (!fast) await calm(4000);
}
const [P, J] = await p.evaluate(() => [[...window.__pairs, ...Object.values(window.__openPairs)], window.__jumps]); for (const o of P) console.log(`ch${n} ${o.key} ${o.k} INSIDE ${o.m.toFixed(2)} m for ${(o.t1 - o.t0).toFixed(2)} s at ${o.at} ${o.how}`); for (const j of J.slice(0, 12)) console.log(`ch${n} ${j} JUMP`);
console.log(`ch${n} pairs ${mode}: ${P.length} inside, worst ${Math.min(9, ...P.map((o) => o.m)).toFixed(2)}, ${J.length} jumps, nearer than 56 cm for ${(await p.evaluate(() => window.__tight || 0)).toFixed(1)} s`); { const G = Object.entries(await p.evaluate(() => window.__gait)); for (const [k, g] of G) if (g.slow > .5 || g.turns > 5 || g.time > 9) console.log(`ch${n} ${k} GAIT waits ${g.slow.toFixed(1)} s, ${g.turns} sharp turns, ${g.time.toFixed(1)} s${process.env.LOG ? '\n   ' + (g.log || []).slice(0, 14).join('\n   ') : ''}`); console.log(`ch${n} gait: waits ${G.reduce((s, [, g]) => s + g.slow, 0).toFixed(1)} s, turns ${G.reduce((s, [, g]) => s + g.turns, 0)}, walking ${G.reduce((s, [, g]) => s + g.time, 0).toFixed(0)} s`); }
await report(p, n, mode, errs); await close();
