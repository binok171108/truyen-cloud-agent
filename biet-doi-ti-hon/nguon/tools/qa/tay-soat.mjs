// node tools/qa/tay-soat.mjs NN — the arms with elbows (shared/tay.js) through every line, on the page's own clock: does a forearm or a hand go through a thing (THROUGH), into somebody else (INTO), or before somebody's eyes on the screen (EYES)? also the fastest move of a hand (JERK over 9 m/s)
import { watchArms } from './quan-sat.mjs';
import { open } from './lib.mjs'; const n = process.argv[2], { p, errs, close } = await open(n, { clock: true, log: false }); await p.clock.pauseAt(new Date(Date.now() + 60000));
await watchArms(p);
const N = await p.evaluate(() => window.__story.script.scenes.map((s) => s.beats.length)); let first = true;
for (let s = 0; s < N.length; s++) for (let b = 0; b < N[s]; b++) { const id = `s${s + 1}b${b + 1}`; await p.evaluate(([s, b, f]) => (f ? window.__story.goToScene(0, { instant: true, targetBeat: 0 }) : window.__story.step(s, b)), [s, b, first]); first = false; const T = b ? 4200 : 8000;
  for (let t = 0; t < T; t += 100) { await p.clock.runFor(50); await p.evaluate(([i]) => window.__sample(i, 0), [id]); await p.clock.runFor(50); await p.evaluate(([i]) => window.__sample(i, .05), [id]); } }
const [o, vm, vk] = await p.evaluate(() => [window.__soat, window.__vm, window.__vk]); for (const [k, v] of Object.entries(o).sort()) if (v.n > +(process.env.TU || 2) || v.m) console.log(`ch${n} ${k} ${v.n}${v.m ? ' ' + v.m.toFixed(1) : ''}`); console.log(`ch${n} tay: fastest ${vm?.toFixed(1)} m/s ${vk}`, errs.length ? 'ERR ' + errs.length + ' ' + errs[0] : 'no errors'); await close();
