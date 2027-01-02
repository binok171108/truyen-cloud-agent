import './pwpatch.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { createRequire } from 'node:module';
const pw = createRequire('/opt/node-tools/node_modules/playwright/package.json')('playwright');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.glb': 'model/gltf-binary', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png', '.mp3': 'audio/mpeg' };
export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
export async function open(n, { w = 844, h = 390, query = 'gpu=webgl', log = true, clock = false } = {}) {
  const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html'); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream', 'Content-Length': fs.statSync(f).size }); if (q.method === 'HEAD') return r.end(); fs.createReadStream(f).pipe(r); });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] }), p = await b.newPage({ viewport: { width: w, height: h }, ...(process.env.DPR ? { deviceScaleFactor: +process.env.DPR } : {}) }), errs = [];
  const E = (s) => { if (/GPU stall|swiftshader|ReadPixels/i.test(s)) return; errs.push(s); if (log) console.log('  !', s.slice(0, 260)); };
  p.on('console', (m) => { if (m.type() === 'error' || (m.type() === 'warning' && !/preload/.test(m.text()))) E(`[${m.type()}] ${m.text()}`); }); p.on('pageerror', (e) => E('[pageerror] ' + e.message + ' ' + (e.stack || '').split('\n')[1])); p.on('response', (r) => { if (r.status() >= 400) E(`[http ${r.status()}] ${r.url()}`); });
  if (clock) await p.clock.install();   // the page's own clock can then be run forward faster than real time, in even steps (tools/qa/pairs.mjs)
  await p.goto(`http://127.0.0.1:${server.address().port}/${n ? 'ch' + n + '/index.html' : 'index.html'}?${query}`, { waitUntil: 'load' });
  if (n) await p.waitForFunction(() => window.__story && document.getElementById('loader')?.classList.contains('hide') && window.__propsReady !== false, { timeout: 60000 }).catch(() => E('BOOT_TIMEOUT'));
  if (n) await p.waitForFunction(() => window.__propsReady, { timeout: 30000 }).catch(() => E('PROPS_TIMEOUT'));
  // logic keeps running, pictures are drawn only when asked for (the cloud machine draws in software)
  await p.evaluate(() => { const a = window.pc?.Application.getApplication(); if (a) a.autoRender = false; });
  const snap = async (file) => { await p.evaluate(() => new Promise((r) => { const a = pc.Application.getApplication(); const n0 = a.graphicsDevice; a.renderNextFrame = true; a.once('frameend', () => { window.__draws = a.stats?.drawCalls?.total || a.stats?.frame?.dps || n0._drawCallsPerFrame; }); a.once('frameend', () => requestAnimationFrame(() => requestAnimationFrame(r))); })); if (file) await p.screenshot({ path: file, type: "jpeg", quality: 86, timeout: 240000 }); };
  return { p, snap, errs, close: async () => { await b.close(); server.close(); } };
}
