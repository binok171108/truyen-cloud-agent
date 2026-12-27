// node tools/qa/luot.mjs NN s1b3 [n] — n pictures (/tmp/luot) of the glide into that line, coming from the line before: what does the child see on the way?
import { open } from './lib.mjs'; import fs from 'node:fs'; const [, , n, id, k = 6] = process.argv, [, s, b] = id.match(/s(\d)b(\d+)/).map(Number); fs.mkdirSync('/tmp/luot', { recursive: true });
const { p, snap, close } = await open(n, { clock: true }); await p.clock.pauseAt(new Date(Date.now() + 60000));
await p.evaluate(([s, b]) => __story.goToScene(s, { instant: true, targetBeat: b }), [s - 1, b - 2]); await p.clock.runFor(2500); await p.evaluate(([s, b]) => __story.step(s, b), [s - 1, b - 1]);
for (let i = 1; i <= k; i++) { await p.clock.runFor(3400 / k); const d = await p.evaluate(() => { const a = pc.Application.getApplication(); a.render(); return a.graphicsDevice.canvas.toDataURL('image/jpeg', .85); }); fs.writeFileSync(`/tmp/luot/ch${n}-${id}-${i}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
await close();
