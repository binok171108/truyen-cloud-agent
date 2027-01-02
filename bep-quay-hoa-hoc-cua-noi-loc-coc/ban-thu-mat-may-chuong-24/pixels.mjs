// GPU=1 = WebGPU drawn in software (slow; proves the WGSL)   node tools/qa/pixels.mjs NN OUT [query] [s1b1,…|all] [WxH] [phase ms list] — still pictures of every beat with the page clock and Math.random under control, so two builds can be compared dot by dot (tools/qa/pixdiff.py A B)
import './pwpatch.mjs'; import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { createRequire } from 'node:module';
import { ROOT } from './lib.mjs'; const pw = createRequire('/opt/node-tools/node_modules/playwright/package.json')('playwright');
const [, , n, out, query = '', pick = 'all', size = '844x390', ph = '1600'] = process.argv, [w, h] = size.split('x').map(Number), MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp' };
fs.mkdirSync(out, { recursive: true });
const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream', 'Content-Length': fs.statSync(f).size }); fs.createReadStream(f).pipe(r); }); await new Promise((r) => server.listen(0, '127.0.0.1', r));
const b = await pw.chromium.launch({ args: process.env.GPU ? ['--enable-unsafe-webgpu', '--use-webgpu-adapter=swiftshader', '--enable-features=Vulkan', '--use-vulkan=swiftshader'] : ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 }), errs = [];
p.on('pageerror', (e) => { errs.push(e.message); console.log('!', e.message, (e.stack || '').split('\n')[1]); }); p.on('console', (m) => { if (m.type() === 'error') { errs.push(m.text()); console.log('!', m.text().slice(0, 600)); } if (/GOP_/.test(m.text())) console.log(m.text().slice(0, 200)); });
await p.addInitScript(() => { let s = 12345; Math.random = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; window.__reseed = () => { s = 12345; }; });
await p.clock.install({ time: 1e12 }); await p.clock.pauseAt(1e12 + 1000);
await p.goto(`http://127.0.0.1:${server.address().port}/ch${n}/index.html?${process.env.GPU ? 'x=1' : 'gpu=webgl'}${query}`, { waitUntil: 'load' });
for (let i = 0; i < 400; i++) { if (await p.evaluate(() => !!(window.__story && window.__propsReady))) break; await new Promise((r) => setTimeout(r, 100)); if (i === 399) console.log('NOT READY'); }
await p.evaluate(() => { pc.Application.getApplication().autoRender = false; });
if (process.env.TRAVEL) await p.evaluate(() => { window.__travel = true; });   // TRAVEL=1: photograph the glide into the scene
const beats = await p.evaluate(() => window.__story.script.scenes.flatMap((s, i) => s.beats.map((b, j) => [i, j]))), want = pick === 'all' ? null : new Set(pick.split(','));
for (const [s, k] of beats) {
  const id = `s${s + 1}b${k + 1}`; if (want && !want.has(id)) continue;
  await p.evaluate(([s, b]) => { window.__reseed(); const S = window.__story; if (window.__travel && s) S.goToScene(s - 1, { instant: true, targetBeat: S.script.scenes[s - 1].beats.length - 1 }); else S.goToScene(s, { instant: true, targetBeat: b }); }, [s, k]); if (process.env.TRAVEL && s) { await p.clock.runFor(1200); await p.evaluate((s) => window.__story.goToScene(s, { targetBeat: 0 }), s); } let at = 0;
  for (const t of ph.split(',').map(Number)) { await p.clock.runFor(t - at); at = t; await p.evaluate(() => { const a = pc.Application.getApplication(); for (let i = 0; i < 1500; i++) a.fire('prerender'); });   // the picture's slow shift above the subtitles comes to rest
    const shot = (on) => p.evaluate((on) => { window.__gopAB?.(on); const a = pc.Application.getApplication(), c = a.graphicsDevice.canvas; a.render(); if (a.graphicsDevice.isWebGPU) return ''; return c.toDataURL('image/png'); }, on), save = async (d, u) => { fs.mkdirSync(d, { recursive: true }); if (!u) { await new Promise((r) => setTimeout(r, 2500)); return p.screenshot({ path: `${d}/${id}-${t}.png` }); } fs.writeFileSync(`${d}/${id}-${t}.png`, Buffer.from(u.split(',')[1], 'base64')); };
    if (/gop=ab/.test(query)) { await save(out + '/truoc', await shot(false)); await save(out + '/sau', await shot(true)); } else await save(out, await shot(true)); }
}
console.log(out, await p.evaluate(() => pc.Application.getApplication().graphicsDevice.deviceType), 'errors', errs.length); await b.close(); server.close();
