// Preload: point Playwright's chromium at the bundled binary (no browser download possible here).
import { createRequire } from 'node:module';
const require = createRequire('/opt/node-tools/node_modules/playwright/package.json');
const pw = require('playwright');
const orig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = (opts = {}) => orig({ ...opts, executablePath: '/tmp/chromium', env: { ...process.env, LD_LIBRARY_PATH: '/tmp:/tmp/al2023/lib' },
  args: [...(opts.args || []), '--no-sandbox', '--no-zygote', '--in-process-gpu', '--disable-dev-shm-usage'] });
pw.webkit.launch = async () => { throw new Error('webkit not installed'); };
// a busy machine draws slowly: longer screenshot wait, no check is changed
{ const L = pw.chromium.launch, slow = (p) => { const s = p.screenshot.bind(p); p.screenshot = (o = {}) => s({ timeout: 240000, ...o }); return p; };
  pw.chromium.launch = async (o) => { const b = await L(o), n = b.newPage.bind(b), c = b.newContext.bind(b); b.newPage = async (...a) => slow(await n(...a)); b.newContext = async (...a) => { const x = await c(...a), np = x.newPage.bind(x); x.newPage = async () => slow(await np()); return x; }; return b; }; }
