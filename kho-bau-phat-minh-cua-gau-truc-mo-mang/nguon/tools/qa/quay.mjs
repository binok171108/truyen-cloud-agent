// node tools/qa/quay.mjs NN — the camera through the whole chapter, line after line, on a fake clock (no pictures): any jump between two frames? does a glide pass too near a face or through a thing?
import { ROOT } from './lib.mjs'; import './pwpatch.mjs'; import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { createRequire } from 'node:module';
const pw = createRequire('/opt/node-tools/node_modules/playwright/package.json')('playwright'), n = process.argv[2], MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp' };
const server = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream', 'Content-Length': fs.statSync(f).size }); fs.createReadStream(f).pipe(r); }); await new Promise((r) => server.listen(0, '127.0.0.1', r));
const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 0.25 }); let errs = 0;
p.on('pageerror', (e) => { errs++; console.log('!', e.message); }); p.on('console', (m) => { if (m.type() === 'error') { errs++; console.log('!', m.text().slice(0, 300)); } });
await p.addInitScript(() => { const f = () => { const a = window.pc?.Application?.getApplication?.(); if (a) a.render = function () { this.fire('prerender'); this.fire('postrender'); }; else setTimeout(f, 5); }; f(); });
await p.clock.install({ time: 1e12 }); await p.goto(`http://127.0.0.1:${server.address().port}/ch${n}/index.html?gpu=webgl`, { waitUntil: 'load' });
await p.waitForFunction((k) => window.__story && (window.__propsReady || k), +n < 3, { timeout: 90000 }); await p.clock.pauseAt(1e12 + 300000); await p.clock.runFor(1500);
await p.evaluate(() => {
  const app = pc.Application.getApplication(), S = __story, C = S.world.camera || Object.assign(S.world, { focused: 1 }), cam = app.root.findByName('MainCamera'), L = window.__L = { nhay: [], gan: [], doi: 0, max: 0 }; let P = null, last = null; const f0 = C.focus.bind(C);
  C.focus = (cfg, inst) => { if (cfg && !inst && C.focused > 0 && last && cfg !== last) L.doi++; if (cfg) last = cfg; return f0(cfg, inst); };
  app.on('prerender', () => {
    const q = cam.getPosition(), r = cam.getRotation(), id = `s${S.getSceneIdx() + 1}b${S.getBeatIdx() + 1}`; if (P) { const d = Math.hypot(q.x - P[0], q.y - P[1], q.z - P[2]), a = 2 * Math.acos(Math.min(1, Math.abs(r.x * P[3] + r.y * P[4] + r.z * P[5] + r.w * P[6]))) * 57.3, z = Math.abs(cam.camera.fov - P[7]); L.max = Math.max(L.max, d); if (d > .45 || a > 4 || z > 2) L.nhay.push(`${id} ${d.toFixed(2)}m ${a.toFixed(1)}do fov${z.toFixed(1)}`); } P = [q.x, q.y, q.z, r.x, r.y, r.z, r.w, cam.camera.fov];
    for (const a of Object.values(S.cast.actors)) if (a.wrap.enabled) { const h = a.spec.height || .9, w = a.wrap.getPosition(), d = Math.hypot(q.x - w.x, q.z - w.z); if (d < .75 && q.y < w.y + h + .2) L.gan.push([id, a.spec.id, +d.toFixed(2), C.traveling ? 'luot' : 'can']); }
    for (const o of (S.world.J || S.world).obstacles) if (q.y < 1.3 && o.hx) { const X = q.x - o.x, Z = q.z - o.z, t = (o.yawDeg || 0) / 57.3; if (Math.abs(X * Math.cos(t) - Z * Math.sin(t)) < o.hx && Math.abs(X * Math.sin(t) + Z * Math.cos(t)) < o.hz) L.gan.push([id, o.id, 0, C.traveling ? 'luot' : 'can']); }
  });
});
const sc = await p.evaluate(() => __story.script.scenes.map((s) => s.beats.length));
for (let s = 0; s < sc.length; s++) for (let k = 0; k < sc[s]; k++) { if (s || k) await p.evaluate(([s, k]) => __story.step(s, k), [s, k]); await p.clock.runFor(k ? 2000 : 6500); }
const L = await p.evaluate(() => __L), g = {}; for (const [id, w, d, m] of L.gan) { const k = `${id}/${w}/${m}`; g[k] = Math.min(g[k] ?? 9, d); }
console.log(`ch${n} doi can canh ${L.doi} | nhay ${L.nhay.length} ${L.nhay.slice(0, 6).join(' ; ')} | nhanh nhat ${L.max.toFixed(2)} m/hinh | qua gan: ${Object.entries(g).map(([k, d]) => k + ' ' + d).slice(0, 8).join(' ; ') || 'khong'} | loi ${errs}`); await b.close(); server.close();
