// node tools/qa/cpu.mjs NN [s2b1,…] — script time of one frame's drawing (not the graphics chip), old way and grouped way on the same moment (needs shared/gop.js, ?gop=ab)
import { open } from './lib.mjs'; const [, , n, pick = 's1b1,s2b1,s3b6'] = process.argv, { p, close } = await open(n, { query: 'gpu=webgl&gop=ab', w: 320, h: 180 });
for (const id of pick.split(',')) {
  const [s, b] = id.match(/\d+/g).map((x) => x - 1); await p.evaluate(([s, b]) => window.__story.goToScene(s, { instant: true, targetBeat: b }), [s, b]); await p.waitForTimeout(1500);
  console.log(id, JSON.stringify(await p.evaluate(async () => {
    const a = pc.Application.getApplication(), gl = a.graphicsDevice.gl, res = { truoc: [], sau: [] }, sun = a.root.findByName('PrimarySun').light; while (gl.getError()) ;
    for (let r = 0; r < 5; r++) for (const on of [false, true]) { window.__gopAB(on); a.render(); gl.finish(); const t = performance.now(); for (let i = 0; i < 16; i++) a.render(); res[on ? 'sau' : 'truoc'].push((performance.now() - t) / 16); gl.finish(); await new Promise((q) => setTimeout(q, 5)); }
    const mid = (l) => +l.sort((x, y) => x - y)[l.length >> 1].toFixed(3); res.truoc = mid(res.truoc); res.sau = mid(res.sau); res.glError = gl.getError(); return res; })));
}
await close();
