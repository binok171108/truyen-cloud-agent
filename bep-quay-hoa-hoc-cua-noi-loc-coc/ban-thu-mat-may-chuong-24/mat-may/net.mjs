// node tools/qa/net.mjs NN OUT "query" [s2b1,…] — what the phone's own screen would show (3 dots per CSS dot): picture + words, and the time a software renderer needs per picture
import { ROOT } from './lib.mjs'; import './pwpatch.mjs'; import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { createRequire } from 'node:module';
const pw = createRequire('/opt/node-tools/node_modules/playwright/package.json')('playwright'), [, , n, out, query, list = 's2b1'] = process.argv; fs.mkdirSync(out, { recursive: true });
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp' };
const server = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream', 'Content-Length': fs.statSync(f).size }); fs.createReadStream(f).pipe(r); }); await new Promise((r) => server.listen(0, '127.0.0.1', r));
const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 3, screen: { width: 844, height: 390 } });
p.on('pageerror', (e) => console.log('!', e.message)); await p.addInitScript(() => { let s = 12345; Math.random = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; });
await p.clock.install({ time: 1e12 }); await p.clock.pauseAt(1e12 + 1000); await p.goto(`http://127.0.0.1:${server.address().port}/ch${n}/index.html?gpu=webgl&gop=0&${query}`, { waitUntil: 'load' });
for (let i = 0; i < 500; i++) { if (await p.evaluate(() => !!(window.__story && window.__propsReady))) break; await new Promise((r) => setTimeout(r, 100)); }
await p.evaluate(() => { pc.Application.getApplication().autoRender = false; });
for (const id of list.split(',')) {
  const [, s, k] = id.match(/s(\d)b(\d)/).map(Number); await p.evaluate(([s, k]) => __story.goToScene(s, { instant: true, targetBeat: k }), [s - 1, k - 1]); await p.clock.runFor(1600);
  const r = await p.evaluate(() => { const a = pc.Application.getApplication(), c = a.graphicsDevice.canvas, gl = a.graphicsDevice.gl, px = new Uint8Array(4), T = []; for (let i = 0; i < 1200; i++) a.fire('prerender'); const real = Performance.prototype.now;
    for (let i = 0; i < 1; i++) { a.render(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); a.graphicsDevice.activeFramebuffer = null; gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } const u = c.toDataURL; a.render(); window.__pic = c.toDataURL('image/png'); return [c.width, c.height]; });
  const t0 = process.hrtime.bigint(); await p.evaluate(() => { const a = pc.Application.getApplication(), gl = a.graphicsDevice.gl, px = new Uint8Array(4); for (let i = 0; i < 6; i++) { a.render(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); a.graphicsDevice.activeFramebuffer = null; gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } }); const ms = Number(process.hrtime.bigint() - t0) / 6e6;
  fs.writeFileSync(`${out}/${id}.png`, Buffer.from((await p.evaluate(() => window.__pic)).split(',')[1], 'base64')); console.log(id, query || '(hien tai)', r.join('x'), ms.toFixed(0) + ' ms/hinh'); }
await b.close(); server.close();
