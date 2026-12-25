// Preload: point Playwright's chromium at the bundled binary (no browser download possible here).
import { createRequire } from 'node:module';
const require = createRequire('/opt/node-tools/node_modules/playwright/package.json');
const pw = require('playwright');
const orig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = (opts = {}) => orig({ ...opts, executablePath: '/tmp/chromium',
  args: [...(opts.args || []), '--no-sandbox', '--no-zygote', '--in-process-gpu', '--disable-dev-shm-usage'] });
pw.webkit.launch = async () => { throw new Error('webkit not installed'); };
