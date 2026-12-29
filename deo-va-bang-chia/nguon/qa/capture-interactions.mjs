// Pipeline v6 — Narrative Interaction Moment Capture (INV-7)
// Captures BEFORE / MID-ACTION / INTERACTION MOMENT / CLOSE-UP focus crop for EVERY entry in
// <chapterDir>/qa-interactions/interaction-manifest.json and writes cryptographically hashed capture-proof.json.
// Usage:
//   node qa/capture-interactions.mjs --dir <chapterDir> [--url <liveUrl>] [--browser auto|webkit]
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const STORY_KIT_ROOT = path.resolve(__dirname, '..');

const require = createRequire(process.cwd() + '/package.json');
let pw;
try {
  pw = require('playwright');
} catch {
  pw = await import('playwright');
}

function sha256Buf(buf) {
  return crypto.createHash('sha256').update(buf).digest('hex');
}

function sha256File(filePath) {
  return sha256Buf(fs.readFileSync(filePath));
}

const STAMP_ALPHA = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';
function generateVisualStamp() {
  const bytes = crypto.randomBytes(6);
  let code = 'QA-';
  for (let i = 0; i < 6; i++) code += STAMP_ALPHA[bytes[i] % STAMP_ALPHA.length];
  const salt = crypto.randomBytes(8).toString('hex');
  const hash = crypto.createHash('sha256').update(`${salt}:${code}`).digest('hex');
  return { code, salt, hash };
}

function findChapterScript(chapterDir) {
  const exact = path.join(chapterDir, 'chapter-script.js');
  if (fs.existsSync(exact)) return exact;
  const entries = fs.readdirSync(chapterDir).filter((n) => n.endsWith('.js'));
  const chMatch = entries.find((n) => /^ch\d+-script\.js$/i.test(n));
  if (chMatch) return path.join(chapterDir, chMatch);
  const anyScript = entries.find((n) => /script\.js$/i.test(n));
  if (anyScript) return path.join(chapterDir, anyScript);
  return null;
}

function parseArgs(argv) {
  const args = { browser: 'auto' };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k === '--dir') args.dir = argv[++i];
    else if (k === '--url') args.url = argv[++i];
    else if (k === '--browser') args.browser = argv[++i];
  }
  return args;
}

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.glb': 'model/gltf-binary',
};

function startStaticServer(rootDir) {
  const absRoot = path.resolve(rootDir);
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const cleanPath = decodeURIComponent((req.url || '/').split('?')[0]);
      const rel = cleanPath === '/' ? 'index.html' : cleanPath.replace(/^\/+/, '');
      let full = path.resolve(absRoot, rel);
      const inRoot = full === absRoot || full.startsWith(absRoot + path.sep);
      if (inRoot && fs.existsSync(full) && fs.statSync(full).isDirectory()) {
        full = path.join(full, 'index.html');
      }
      if (!(full === absRoot || full.startsWith(absRoot + path.sep)) || !fs.existsSync(full) || fs.statSync(full).isDirectory()) {
        res.writeHead(404);
        res.end('Not found');
        return;
      }
      const ext = path.extname(full).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(full).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      resolve({ server, port: server.address().port });
    });
  });
}

async function launchBrowser(mode) {
  if (mode === 'webkit' || mode === 'auto') {
    try {
      return { browser: await pw.webkit.launch(), kind: 'webkit' };
    } catch (e) {
      if (mode === 'webkit') throw e;
      console.warn('WebKit unavailable, falling back to Chromium SwiftShader:', e.message);
    }
  }
  const b = await pw.chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
  });
  return { browser: b, kind: 'chromium-swiftshader' };
}

async function computeCanvasDiffPct(browser, beforeBuf, afterBuf) {
  const sCtx = await browser.newContext({ viewport: { width: 320, height: 180 } });
  const p = await sCtx.newPage();
  const u1 = 'data:image/png;base64,' + beforeBuf.toString('base64');
  const u2 = 'data:image/png;base64,' + afterBuf.toString('base64');
  try {
    return await p.evaluate(async ({ u1, u2 }) => {
      const load = (u) => new Promise((r) => {
        const im = new Image();
        im.onload = () => r(im);
        im.onerror = () => r(null);
        im.src = u;
      });
      const [i1, i2] = await Promise.all([load(u1), load(u2)]);
      if (!i1 || !i2) return 0;
      const w = 320, h = 140;
      const c1 = document.createElement('canvas'); c1.width = w; c1.height = 180;
      const c2 = document.createElement('canvas'); c2.width = w; c2.height = 180;
      const x1 = c1.getContext('2d'); x1.drawImage(i1, 0, 0, w, 180);
      const x2 = c2.getContext('2d'); x2.drawImage(i2, 0, 0, w, 180);
      const d1 = x1.getImageData(0, 0, w, h).data;
      const d2 = x2.getImageData(0, 0, w, h).data;
      let changed = 0;
      const total = w * h;
      for (let i = 0; i < total * 4; i += 4) {
        if (Math.abs(d1[i] - d2[i]) + Math.abs(d1[i + 1] - d2[i + 1]) + Math.abs(d1[i + 2] - d2[i + 2]) > 24) changed++;
      }
      return Number(((changed / total) * 100).toFixed(2));
    }, { u1, u2 });
  } finally {
    await sCtx.close();
  }
}

async function stitchLabeledGrid(browser, tiles, cols, rows, cellW, cellH, outPath, stampCode = null) {
  const sCtx = await browser.newContext({ viewport: { width: cols * cellW, height: rows * cellH } });
  const page = await sCtx.newPage();
  const payload = tiles.map((t) => ({
    url: 'data:image/png;base64,' + t.buf.toString('base64'),
    crop: t.crop || null,
    label: t.label || '',
  }));
  try {
    const info = await page.evaluate(async ({ payload, cols, rows, cellW, cellH, stampCode }) => {
      document.body.style.margin = '0';
      document.body.style.padding = '0';
      document.body.style.overflow = 'hidden';
      document.body.style.background = '#141812';
      const c = document.createElement('canvas');
      c.width = cols * cellW;
      c.height = rows * cellH;
      c.style.display = 'block';
      document.body.appendChild(c);
      const ctx = c.getContext('2d');
      ctx.fillStyle = '#141812';
      ctx.fillRect(0, 0, c.width, c.height);
      const barH = 26;
      let drawn = 0;
      for (let i = 0; i < payload.length; i++) {
        const it = payload[i];
        const img = new Image();
        await new Promise((r) => { img.onload = r; img.onerror = r; img.src = it.url; });
        if (!img.width || !img.height) continue;
        const dx = (i % cols) * cellW;
        const dy = Math.floor(i / cols) * cellH;
        const drawH = cellH - barH;
        if (it.crop) {
          ctx.drawImage(img, it.crop.left, it.crop.top, it.crop.width, it.crop.height, dx, dy + barH, cellW, drawH);
        } else {
          const sc = Math.min(cellW / img.width, drawH / img.height);
          const dw = img.width * sc;
          const dh = img.height * sc;
          ctx.drawImage(img, dx + (cellW - dw) * 0.5, dy + barH + (drawH - dh) * 0.5, dw, dh);
        }
        ctx.fillStyle = 'rgba(20, 24, 18, 0.94)';
        ctx.fillRect(dx, dy, cellW, barH);
        ctx.fillStyle = '#f6ecd2';
        ctx.font = 'bold 12px sans-serif';
        ctx.textBaseline = 'middle';
        ctx.fillText(it.label.slice(0, 62), dx + 8, dy + barH * 0.5);
        drawn++;
      }
      if (stampCode) {
        const bw = 132, bh = 22, bx = c.width - bw - 4, by = 2;
        ctx.fillStyle = '#ffe680';
        ctx.fillRect(bx, by, bw, bh);
        ctx.strokeStyle = '#141812';
        ctx.lineWidth = 2;
        ctx.strokeRect(bx, by, bw, bh);
        ctx.fillStyle = '#141812';
        ctx.font = 'bold 15px monospace';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(stampCode, bx + bw * 0.5, by + bh * 0.5 + 0.5);
        ctx.textAlign = 'left';
      }
      return { drawn, dataUrl: c.toDataURL('image/png') };
    }, { payload, cols, rows, cellW, cellH, stampCode });
    let outBuf = null;
    if (info?.dataUrl && info.dataUrl.startsWith('data:image/png;base64,') && info.dataUrl.length > 16000) {
      outBuf = Buffer.from(info.dataUrl.split(',')[1], 'base64');
    } else {
      outBuf = await page.screenshot({ clip: { x: 0, y: 0, width: cols * cellW, height: rows * cellH } });
    }
    if (!outBuf || outBuf.length <= 15000) {
      throw new Error(`Stitched strip too small (${outBuf ? outBuf.length : 0} bytes): ${outPath}`);
    }
    fs.writeFileSync(outPath, outBuf);
    return outBuf;
  } finally {
    await sCtx.close();
  }
}

async function run() {
  const args = parseArgs(process.argv);
  if (!args.dir) throw new Error('Usage: node qa/capture-interactions.mjs --dir <chapterDir> [--url <liveUrl>] [--browser auto|webkit]');
  const chapterDir = path.resolve(args.dir);
  const qaDir = path.join(chapterDir, 'qa-interactions');
  const manifestPath = path.join(qaDir, 'interaction-manifest.json');
  const framesDir = path.join(qaDir, 'frames');
  if (!fs.existsSync(manifestPath)) {
    throw new Error(`Missing interaction manifest: ${manifestPath}`);
  }
  const scriptPath = findChapterScript(chapterDir);
  if (!scriptPath) {
    throw new Error(`Could not locate chapter script (chapter-script.js / ch*-script.js) inside ${chapterDir}`);
  }

  fs.mkdirSync(framesDir, { recursive: true });
  const manifestBuf = fs.readFileSync(manifestPath);
  const manifest = JSON.parse(manifestBuf.toString('utf8'));
  const interactions = Array.isArray(manifest.interactions) ? manifest.interactions : [];
  if (interactions.length === 0) throw new Error('interaction-manifest.json has 0 interactions');

  const scriptSha256 = sha256File(scriptPath);
  const manifestSha256 = sha256Buf(manifestBuf);

  let srv = null;
  let targetUrl = args.url;
  if (!targetUrl) {
    const insideKit = chapterDir.startsWith(STORY_KIT_ROOT + path.sep);
    if (insideKit) {
      const rel = path.relative(STORY_KIT_ROOT, chapterDir).split(path.sep).join('/');
      srv = await startStaticServer(STORY_KIT_ROOT);
      targetUrl = `http://127.0.0.1:${srv.port}/${rel}/`;
    } else {
      srv = await startStaticServer(chapterDir);
      targetUrl = `http://127.0.0.1:${srv.port}/`;
    }
  }

  const { browser, kind } = await launchBrowser(args.browser);
  console.log(`CAPTURE_INTERACTIONS_LAUNCHED kit=v8 browser=${kind} url=${targetUrl} count=${interactions.length}`);

  const proofFrames = [];
  const overviewTiles = [];

  try {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => console.warn('PAGEERROR:', e.message));
    await page.goto(targetUrl, { waitUntil: 'networkidle', timeout: 30000 });
    await page.waitForSelector('#loader.hide', { state: 'attached', timeout: 30000 });
    await page.waitForTimeout(700);

    for (const item of interactions) {
      const id = String(item.id || `INT-${proofFrames.length + 1}`);
      const sIdx = Number(item.sceneIdx || 0);
      const bIdx = Number(item.beatIdx || 0);
      const trigger = String(item.trigger || 'beat');
      const totalDelay = Math.max(550, Number(item.captureDelayMs || 900));
      const d1 = Math.max(250, Math.round(totalDelay * 0.45));
      const d2 = Math.max(300, Math.round(totalDelay * 0.55));

      let beforeBuf;
      if (trigger === 'action_btn' || trigger === 'custom_btn') {
        await page.evaluate(({ s, b }) => window.__story.goToBeat(s, b, { instant: true }), { s: sIdx, b: bIdx });
        await page.waitForTimeout(550);
        beforeBuf = await page.screenshot();
        const sel = item.buttonSelector || '#action-zone .action-pill';
        const cnt = await page.locator(sel).count();
        if (cnt === 0) throw new Error(`Interaction ${id}: button "${sel}" not found at scene ${sIdx}, beat ${bIdx}`);
        await page.locator(sel).first().click();
      } else {
        if (bIdx > 0) {
          await page.evaluate(({ s, b }) => window.__story.goToBeat(s, b - 1, { instant: true }), { s: sIdx, b: bIdx });
          await page.waitForTimeout(300);
          beforeBuf = await page.screenshot();
          await page.evaluate(({ s, b }) => window.__story.goToBeat(s, b, { instant: false }), { s: sIdx, b: bIdx });
        } else {
          await page.evaluate((s) => window.__story.goToScene(s, { instant: true }), sIdx);
          await page.waitForTimeout(180);
          beforeBuf = await page.screenshot();
        }
      }

      await page.waitForTimeout(d1);
      const midBuf = await page.screenshot();
      await page.waitForTimeout(d2);
      const momentBuf = await page.screenshot();

      const focusInfo = await page.evaluate(({ subject, target }) => {
        const h = window.__story;
        const stage = h.director.getActiveStage();
        const cam = pc.Application.getApplication().root.findByName('MainCamera').camera;
        function resolvePos(key) {
          if (Array.isArray(key) && key.length >= 2) {
            return key.length >= 3 ? new pc.Vec3(key[0], key[1], key[2]) : new pc.Vec3(key[0], 0.45, key[1]);
          }
          if (typeof key !== 'string') return null;
          const act = h.cast.actors[key];
          if (act) return new pc.Vec3(act.curX, act.curY + (act.spec.height || 0.82) * 0.52, act.curZ);
          const prop = stage?.props?.[key];
          if (prop?.getPosition) {
            const p = prop.getPosition();
            return new pc.Vec3(p.x, p.y + 0.16, p.z);
          }
          const found = stage?.root?.findByName?.(key);
          if (found?.getPosition) {
            const p = found.getPosition();
            return new pc.Vec3(p.x, p.y + 0.16, p.z);
          }
          return null;
        }
        const pSub = resolvePos(subject);
        const pTgt = resolvePos(target);
        let mid;
        if (pSub && pTgt) mid = new pc.Vec3((pSub.x + pTgt.x) * 0.5, (pSub.y + pTgt.y) * 0.5, (pSub.z + pTgt.z) * 0.5);
        else mid = pSub || pTgt || new pc.Vec3(0, 0.45, 0);
        const sp = new pc.Vec3();
        cam.worldToScreen(mid, sp);
        const cropW = 480, cropH = 270;
        const left = Math.max(0, Math.min(1280 - cropW, Math.round(sp.x - cropW * 0.5)));
        const top = Math.max(0, Math.min(720 - cropH, Math.round(sp.y - cropH * 0.5)));
        const actorStates = {};
        for (const [aid, a] of Object.entries(h.cast.actors || {})) {
          if (!a.wrap.enabled) continue;
          actorStates[aid] = {
            x: Number(a.curX.toFixed(2)),
            z: Number(a.curZ.toFixed(2)),
            yaw: Number(a.curYaw.toFixed(1)),
            pose: a.pose,
            holding: a.heldProp?.ent?.name || null,
          };
        }
        return { crop: { left, top, width: cropW, height: cropH }, actorStates };
      }, { subject: item.subject, target: item.target });

      const diffPct = await computeCanvasDiffPct(browser, beforeBuf, momentBuf);
      const header = `${id} · ${item.kind} · ${item.subject} -> ${item.target}`;
      const stripName = `${id}.png`;
      const stripPath = path.join(framesDir, stripName);
      // Random pixel-only QA-STAMP (never printed to stdout or stored plaintext in JSON!)
      const visualStamp = generateVisualStamp();
      const stripBuf = await stitchLabeledGrid(
        browser,
        [
          { buf: beforeBuf, label: `${header} · BEFORE` },
          { buf: midBuf, label: `${header} · MID-ACTION (${d1}ms)` },
          { buf: momentBuf, label: `${header} · MOMENT (+${d2}ms, diff=${diffPct}%)` },
          { buf: momentBuf, crop: focusInfo.crop, label: `${header} · CLOSE-UP` },
        ],
        2,
        2,
        512,
        288,
        stripPath,
        visualStamp.code
      );

      overviewTiles.push({ buf: momentBuf, label: `${header} · MOMENT (diff=${diffPct}%)` });
      overviewTiles.push({ buf: momentBuf, crop: focusInfo.crop, label: `${header} · CLOSE-UP` });

      proofFrames.push({
        id,
        kind: item.kind,
        sceneIdx: sIdx,
        beatIdx: bIdx,
        trigger,
        imageFile: `frames/${stripName}`,
        bytes: stripBuf.length,
        imageSha256: sha256Buf(stripBuf),
        visualStampSalt: visualStamp.salt,
        visualStampHash: visualStamp.hash,
        diffPct,
        crop: focusInfo.crop,
        actorStates: focusInfo.actorStates,
      });
      console.log(`CAPTURED ${id} (${item.kind}) diff=${diffPct}% bytes=${stripBuf.length}`);
    }

    await ctx.close();

    const sheetPath = path.join(qaDir, 'interaction-frames-sheet.png');
    await stitchLabeledGrid(browser, overviewTiles, 2, Math.max(1, interactions.length), 512, 288, sheetPath);

    const proof = {
      version: 'v8',
      capturedAt: new Date().toISOString(),
      chapterId: manifest.chapterId || path.basename(chapterDir),
      scriptFile: path.basename(scriptPath),
      scriptSha256,
      manifestSha256,
      browser: kind,
      frames: proofFrames,
    };
    const proofPath = path.join(qaDir, 'capture-proof.json');
    fs.writeFileSync(proofPath, JSON.stringify(proof, null, 2) + '\n', 'utf8');
    console.log(`INTERACTION_CAPTURE_OK frames=${proofFrames.length} proof=${proofPath}`);
  } finally {
    await browser.close();
    if (srv) srv.server.close();
  }
}

run().catch((err) => {
  console.error('INTERACTION_CAPTURE_FAIL:', err.message);
  process.exit(1);
});
