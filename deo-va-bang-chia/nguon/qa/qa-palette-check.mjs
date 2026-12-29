// Hard Automated Palette Lock QA Gate (INV-D5 — Story Kit v9)
// Usage: node qa-palette-check.mjs --palette <palette-lock.json> --images <a.png,b.png,...> [--lightmap <lm.webp>] [--crop-top <0..1>] [--crop-bot <0..1>]
// Exits 0 ONLY when EVERY image passes ALL activePreset qaBounds!

import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

function parseArgs(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i].startsWith('--') && i + 1 < argv.length) out[argv[i].slice(2)] = argv[++i];
  }
  return out;
}

const args = parseArgs(process.argv);
if (!args.palette || !args.images) {
  console.error('Usage: node qa-palette-check.mjs --palette <palette-lock.json> --images <a.png,b.png,...>');
  process.exit(2);
}

const pal = JSON.parse(fs.readFileSync(path.resolve(args.palette), 'utf8'));
const presetName = args.preset || pal.activePreset;
const preset = pal.presets[presetName];
if (!preset) { console.error(`Unknown preset: ${presetName}`); process.exit(2); }
const B = preset.qaBounds;
const cropTop = Number(args['crop-top'] ?? 0.0);
const cropBot = Number(args['crop-bot'] ?? 1.0);
const imgPaths = args.images.split(',').map((s) => path.resolve(s.trim()));

const browser = await chromium.launch({ headless: true });
let failCount = 0;

try {
  const page = await browser.newPage();
  await page.setContent('<html><body></body></html>');

  if (args.lightmap) {
    const lmPath = path.resolve(args.lightmap);
    if (!fs.existsSync(lmPath)) {
      console.error(`FAIL [INV-D5] Missing lightmap: ${lmPath}`);
      failCount++;
    } else {
      const lmExt = path.extname(lmPath).toLowerCase();
      const lmMime = lmExt === '.png' ? 'image/png' : lmExt === '.jpg' || lmExt === '.jpeg' ? 'image/jpeg' : 'image/webp';
      const lmB64 = fs.readFileSync(lmPath).toString('base64');
      const lmRes = await page.evaluate(async (src) => {
        const el = new Image();
        await new Promise((res, rej) => { el.onload = res; el.onerror = rej; el.src = src; });
        const w = el.naturalWidth, h = el.naturalHeight;
        const c = document.createElement('canvas'); c.width = w; c.height = h;
        const ctx = c.getContext('2d'); ctx.drawImage(el, 0, 0, w, h);
        const d = ctx.getImageData(0, 0, w, h).data;
        let brSum = 0, n = 0;
        for (let i = 0; i < d.length; i += 4) {
          const r = d[i], g = d[i + 1], b = d[i + 2];
          const l = 0.299 * r + 0.587 * g + 0.114 * b;
          if (l >= 35 && l <= 190) { brSum += (b - r); n++; }
        }
        return {
          width: w,
          height: h,
          shadowSamples: n,
          lmCoolDelta: Number((n > 0 ? brSum / n : 0).toFixed(1)),
        };
      }, `data:${lmMime};base64,${lmB64}`);
      const lmErrs = [];
      if (lmRes.shadowSamples === 0) lmErrs.push('no lightmap shadow samples in luma [35, 190]');
      if (B.minLightmapCoolDelta !== undefined && lmRes.lmCoolDelta < B.minLightmapCoolDelta) {
        lmErrs.push(`lmCoolDelta=${lmRes.lmCoolDelta} < ${B.minLightmapCoolDelta}`);
      }
      const lmLabel = path.basename(lmPath);
      if (lmErrs.length > 0) {
        failCount++;
        console.error(`FAIL [INV-D5] lightmap ${lmLabel} ${JSON.stringify(lmRes)} -> ${lmErrs.join('; ')}`);
      } else {
        console.log(`PASS [INV-D5] lightmap ${lmLabel} ${JSON.stringify(lmRes)}`);
      }
    }
  }

  for (const ip of imgPaths) {
    if (!fs.existsSync(ip)) {
      console.error(`FAIL [INV-D5] Missing image: ${ip}`);
      failCount++;
      continue;
    }
    const ext = path.extname(ip).toLowerCase();
    const mime = ext === '.jpg' || ext === '.jpeg' ? 'image/jpeg' : ext === '.webp' ? 'image/webp' : 'image/png';
    const b64 = fs.readFileSync(ip).toString('base64');

    const m = await page.evaluate(async ({ src, ct, cb }) => {
      const el = new Image();
      await new Promise((res, rej) => { el.onload = res; el.onerror = rej; el.src = src; });
      const w = 422, h = Math.max(120, Math.round((el.naturalHeight / el.naturalWidth) * w));
      const c = document.createElement('canvas'); c.width = w; c.height = h;
      const ctx = c.getContext('2d'); ctx.drawImage(el, 0, 0, w, h);
      const yStart = Math.floor(h * ct);
      const yEnd = Math.floor(h * cb);
      const ch = Math.max(10, yEnd - yStart);
      const d = ctx.getImageData(0, yStart, w, ch).data;

      // Scene body (exclude top 14% HUD pills & bottom 18% subtitle dock)
      const sy0 = Math.floor(ch * 0.14);
      const sy1 = Math.floor(ch * 0.82);
      let lSum = 0, sSum = 0, muddy = 0, n = 0;
      let shBR = 0, shN = 0;
      for (let y = sy0; y < sy1; y++) {
        for (let x = 0; x < w; x++) {
          const i = (y * w + x) * 4;
          const r = d[i], g = d[i + 1], b = d[i + 2];
          const l = 0.299 * r + 0.587 * g + 0.114 * b;
          const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
          const sat = mx > 0 ? ((mx - mn) / mx) * 255 : 0;
          lSum += l; sSum += sat; n++;
          if (l < 36) muddy++;
          if (l >= 40 && l <= 118) { shBR += (b - r); shN++; }
        }
      }

      // Top sky strip (top 20% of cropped game frame)
      const skyY1 = Math.floor(ch * 0.22);
      let skyAz = 0, skyN = 0;
      for (let y = 0; y < skyY1; y++) {
        for (let x = 0; x < w; x++) {
          const i = (y * w + x) * 4;
          const r = d[i], b = d[i + 2];
          skyN++;
          if (b > r + 12) skyAz++;
        }
      }

      return {
        meanLuma: Number((lSum / Math.max(1, n)).toFixed(1)),
        muddyDarkPct: Number(((muddy / Math.max(1, n)) * 100).toFixed(2)),
        shadowCoolDelta: Number((shN > 0 ? shBR / shN : 0).toFixed(1)),
        skyAzurePct: Number(((skyAz / Math.max(1, skyN)) * 100).toFixed(1)),
        meanSat: Number((sSum / Math.max(1, n)).toFixed(1)),
      };
    }, { src: `data:${mime};base64,${b64}`, ct: cropTop, cb: cropBot });

    const errs = [];
    if (m.meanLuma < B.minMeanLuma || m.meanLuma > B.maxMeanLuma) errs.push(`meanLuma=${m.meanLuma} outside [${B.minMeanLuma}, ${B.maxMeanLuma}]`);
    if (m.muddyDarkPct > B.maxMuddyDarkPct) errs.push(`muddyDarkPct=${m.muddyDarkPct}% > ${B.maxMuddyDarkPct}%`);
    if (m.shadowCoolDelta < B.minShadowCoolDelta) errs.push(`shadowCoolDelta=${m.shadowCoolDelta} < ${B.minShadowCoolDelta}`);
    if (m.skyAzurePct < B.minSkyAzurePct) errs.push(`skyAzurePct=${m.skyAzurePct}% < ${B.minSkyAzurePct}%`);
    if (m.meanSat < B.minColorSatMean || m.meanSat > B.maxColorSatMean) errs.push(`meanSat=${m.meanSat} outside [${B.minColorSatMean}, ${B.maxColorSatMean}]`);

    const label = path.basename(ip);
    if (errs.length > 0) {
      failCount++;
      console.error(`FAIL [INV-D5] ${label} ${JSON.stringify(m)} -> ${errs.join('; ')}`);
    } else {
      console.log(`PASS [INV-D5] ${label} ${JSON.stringify(m)}`);
    }
  }
} finally {
  await browser.close();
}

if (failCount > 0) {
  console.error(`\nPALETTE_LOCK_FAIL (${failCount}/${imgPaths.length} failed preset "${presetName}")`);
  process.exit(1);
}
console.log(`\nPALETTE_LOCK_PASS (${imgPaths.length}/${imgPaths.length} matched preset "${presetName}")`);
