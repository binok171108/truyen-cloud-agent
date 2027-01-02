// Preload: point Playwright's chromium at the system Chrome or bundled binary.
import fs from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire('/tmp/node-tools/node_modules/playwright/package.json');
const pw = require('playwright');
const CHROME = fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : '/tmp/chromium';
const orig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = (opts = {}) => orig({
  ...opts,
  executablePath: CHROME,
  env: CHROME === '/tmp/chromium' ? { ...process.env, LD_LIBRARY_PATH: '/tmp:/tmp/al2023/lib' } : process.env,
  args: [...(opts.args || []), '--no-sandbox', '--disable-dev-shm-usage', ...(CHROME === '/tmp/chromium' ? ['--no-zygote', '--in-process-gpu'] : [])],
});
pw.webkit.launch = async () => { throw new Error('webkit not installed'); };
{
  const L = pw.chromium.launch, slow = (p) => { const s = p.screenshot.bind(p); p.screenshot = (o = {}) => s({ timeout: 240000, ...o }); return p; };
  pw.chromium.launch = async (o) => {
    const b = await L(o), n = b.newPage.bind(b), c = b.newContext.bind(b);
    b.newPage = async (...a) => slow(await n(...a));
    b.newContext = async (...a) => { const x = await c(...a), np = x.newPage.bind(x); x.newPage = async () => slow(await np()); return x; };
    return b;
  };
}
