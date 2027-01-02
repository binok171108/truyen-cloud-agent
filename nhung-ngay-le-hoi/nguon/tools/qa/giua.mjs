// node tools/qa/giua.mjs NN OUT sX bY … — pictures in the middle of the glide INTO the given beats (pairs like 3 3 3 4 = s3b3 s3b4), at 1/4, 1/2, 3/4 of the way
import { open } from './lib.mjs'; import fs from 'node:fs'; process.env.DPR ||= '.5'; const [, , n, out, ...q] = process.argv; fs.mkdirSync(out, { recursive: true }); const { p, errs, close } = await open(n, { clock: true });
for (let i = 0; i < q.length; i += 2) { const s = q[i] - 1, b = q[i + 1] - 1; const P = await p.evaluate(([s, b]) => { const S = __story.script.scenes; return b ? [s, b - 1] : [s - 1, S[s - 1].beats.length - 1]; }, [s, b]);
  await p.evaluate(([s, b]) => __story.goToScene(s, { instant: true, targetBeat: b }), P); await p.clock.runFor(1800); await p.evaluate(([s, b]) => __story.step(s, b), [s, b]);
  for (const k of [1, 2, 3]) { await p.clock.runFor(b ? 275 : 950); const d = await p.evaluate(() => { const a = pc.Application.getApplication(); a.render(); return a.graphicsDevice.canvas.toDataURL('image/jpeg', .85); }); fs.writeFileSync(`${out}/s${s + 1}b${b + 1}-${k}.jpg`, Buffer.from(d.split(',')[1], 'base64')); } }
console.log(errs.length, 'errors'); await close();
