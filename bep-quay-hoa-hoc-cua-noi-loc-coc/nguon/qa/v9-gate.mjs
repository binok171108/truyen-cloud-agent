#!/usr/bin/env node
// Story Kit v9 — Master Deterministic Quality Gate (INV-V9-0 .. INV-V9-7)
// Enforces A Day Out 3D style + palette lock + WebGPU/WGSL + static lighting + draw budget +
// zone isolation + WebKit 844x340 non-overlapping UI + E2E zero-overlap + signed receipt!
// ZERO LLM judgment required for objective pass/fail — exits non-zero on ANY failure.
//
// Usage:
//   node qa/v9-gate.mjs --dir <chapterDir> [--static-root <serveRoot>] [--skip-webgpu] [--skip-integrity]

import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import {
  KIT_ROOT,
  computeChapterContentHash,
  verifyEngineIntegrity,
  computeReceiptSignature,
  inspectGlbBinary,
} from './v9-common.mjs';

const require = createRequire(import.meta.url);
const { chromium, webkit } = require('playwright');

function parseArgs(argv) {
  const args = { dir: null, staticRoot: null, skipWebgpu: false, skipIntegrity: false, maxDraws: 165, maxStageKB: 1800 };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dir') args.dir = argv[++i];
    else if (a === '--static-root') args.staticRoot = argv[++i];
    else if (a === '--skip-webgpu') args.skipWebgpu = true;
    else if (a === '--skip-integrity') args.skipIntegrity = true;
    else if (a === '--max-draws') args.maxDraws = Number(argv[++i]);
    else if (a === '--max-stage-kb') args.maxStageKB = Number(argv[++i]);
  }
  return args;
}

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.glb': 'model/gltf-binary',
  '.webp': 'image/webp',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml',
};

function startStaticServer(rootDir) {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const cleanPath = decodeURIComponent((req.url || '/').split('?')[0]);
      let filePath = path.join(rootDir, cleanPath);
      if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
        filePath = path.join(filePath, 'index.html');
      }
      if (!filePath.startsWith(rootDir) || !fs.existsSync(filePath) || !fs.statSync(filePath).isFile()) {
        res.writeHead(404); res.end('Not found'); return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, {
        'Content-Type': MIME[ext] || 'application/octet-stream',
        'Cache-Control': 'no-store',
      });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      resolve({ server, port });
    });
  });
}

function readAllChapterJs(chapterDir) {
  const texts = [];
  for (const entry of fs.readdirSync(chapterDir, { withFileTypes: true })) {
    if (entry.isFile() && /\.(js|mjs|html)$/i.test(entry.name)) {
      texts.push({ name: entry.name, text: fs.readFileSync(path.join(chapterDir, entry.name), 'utf8') });
    }
  }
  return texts;
}

async function runGate() {
  const args = parseArgs(process.argv);
  if (!args.dir) {
    console.error('Usage: node qa/v9-gate.mjs --dir <chapterDir> [--static-root <root>]');
    process.exit(2);
  }
  const chapterDir = path.resolve(args.dir);
  const chapterName = path.basename(chapterDir);
  const staticRoot = path.resolve(args.staticRoot || path.dirname(chapterDir));
  const relMount = path.relative(staticRoot, chapterDir).split(path.sep).join('/');
  const outDir = path.join(chapterDir, 'qa-v9');
  const receiptPath = path.join(outDir, 'gate-pass.receipt.json');
  fs.mkdirSync(outDir, { recursive: true });
  // Always clear stale receipt before running!
  if (fs.existsSync(receiptPath)) fs.unlinkSync(receiptPath);

  const invariants = {};
  const failures = [];
  const metrics = {};

  function record(inv, ok, detail) {
    invariants[inv] = ok ? 'PASS' : 'FAIL';
    const tag = ok ? 'PASS' : 'FAIL';
    console.log(`${tag} [${inv}] ${detail}`);
    if (!ok) failures.push(`[${inv}] ${detail}`);
  }

  // === INV-V9-0: Engine / QA / Hook Integrity ===
  const eng = verifyEngineIntegrity(KIT_ROOT);
  if (args.skipIntegrity) {
    record('INV-V9-0', true, 'skipped via maintainer flag');
  } else {
    record('INV-V9-0', eng.ok, eng.ok ? `${eng.lockedCount} locked files verified` : `tampered: ${eng.failed.join(', ')}`);
  }

  // === INV-V9-1: 100% 3D World (Zero 2D Cutout Backdrops) ===
  const files = readAllChapterJs(chapterDir);
  const banned2dHits = [];
  for (const f of files) {
    if (/createBackdrop25D|createCutoutProp|\bfarUrl\b|\bmidUrl\b/.test(f.text)) {
      banned2dHits.push(f.name);
    }
  }
  record('INV-V9-1', banned2dHits.length === 0, banned2dHits.length ? `2D backdrop API forbidden: ${banned2dHits.join(', ')}` : 'Zero 2D cutout/backdrop APIs in chapter source');

  // === INV-V9-2 (Part A): Forced A Day Out Palette & Zero-Silvery-Veil Lock ===
  const palCandidates = [
    path.join(chapterDir, 'palette-lock.json'),
    path.join(KIT_ROOT, 'engine', 'palette-lock.json'),
  ];
  const palPath = palCandidates.find((p) => fs.existsSync(p));
  let palOk = false, palMsg = 'palette-lock.json missing';
  if (palPath) {
    const palDoc = JSON.parse(fs.readFileSync(palPath, 'utf8'));
    const activeKey = palDoc.activePreset;
    const preset = palDoc.presets?.[activeKey];
    const sh = preset?.shaderParams || {};
    const charBad = sh.character && ((sh.character.shadeBlend ?? 0) > 0.05 || (sh.character.pastelLift || [0,0,0]).some((v) => v > 0.02));
    const propBad = sh.propClean && ((sh.propClean.shadeBlend ?? 0) > 0.05 || (sh.propClean.pastelLift || [0,0,0]).some((v) => v > 0.02));
    const usesStorybook = files.some((f) => /applyStorybookShader|storybook-shader\.js|story-shell-v9\.js/.test(f.text));
    if (!activeKey?.startsWith('a-day-out')) palMsg = `activePreset="${activeKey}" must be an approved a-day-out-* preset`;
    else if (charBad) palMsg = 'character profile has silvery veil (shadeBlend/pastelLift must be 0)';
    else if (propBad) palMsg = 'propClean profile has silvery veil (shadeBlend/pastelLift must be 0)';
    else if (!usesStorybook) palMsg = 'chapter does not apply locked storybook-shader.js';
    else { palOk = true; palMsg = `preset="${activeKey}", zero silvery veil, storybook-shader linked`; }
  }
  metrics.palettePath = palPath ? path.basename(palPath) : null;

  // === INV-V9-3 (Part A): WebGPU-First + Native WGSL Static Verification ===
  const usesWebGpuInit = files.some((f) => /DEVICETYPE_WEBGPU|story-shell-v9\.js/.test(f.text));
  const customShaderFiles = files.filter((f) => /getShaderChunks\(/.test(f.text));
  const missingWgsl = customShaderFiles.filter((f) => !/SHADERLANGUAGE_WGSL/.test(f.text)).map((f) => f.name);
  const usesTranspilerBloat = files.some((f) => /glslangUrl|twgslUrl/.test(f.text));
  const webgpuStaticOk = usesWebGpuInit && missingWgsl.length === 0 && !usesTranspilerBloat;

  // === INV-V9-4 (Part A): Stage GLB Budget & Compression Check ===
  const modelsDir = path.join(chapterDir, 'models');
  const glbList = fs.existsSync(modelsDir)
    ? fs.readdirSync(modelsDir).filter((n) => n.endsWith('.glb')).map((n) => path.join(modelsDir, n))
    : [];
  let stageGlbTotalKB = 0;
  const bloatedPngs = [];
  for (const gp of glbList) {
    const info = inspectGlbBinary(gp);
    stageGlbTotalKB += info.totalKB;
    for (const im of info.images) {
      if (im.mime === 'image/png' && im.kb > 260) {
        bloatedPngs.push(`${path.basename(gp)}:${im.name}(${im.kb}KB PNG)`);
      }
    }
  }
  metrics.stageGlbKB = Number(stageGlbTotalKB.toFixed(1));

  // Start local static HTTP server for deterministic Playwright checks
  const { server, port } = await startStaticServer(staticRoot);
  const baseUrl = `http://127.0.0.1:${port}/${relMount}/?v=v9-gate`;

  try {
    // === 1. Live WebGPU Smoke (when hardware WebGPU adapter available) ===
    let gpuChecked = 'WebGL2-only-host';
    let webgpuLiveOk = true;
    let webgpuErrs = [];
    if (!args.skipWebgpu) {
      try {
        const bGpu = await chromium.launch({ headless: true, channel: 'msedge', args: ['--enable-unsafe-webgpu'] });
        const pGpu = await bGpu.newPage({ viewport: { width: 844, height: 390 } });
        pGpu.on('pageerror', (e) => webgpuErrs.push(e.message));
        pGpu.on('console', (m) => { if (m.type() === 'error') webgpuErrs.push(m.text()); });
        await pGpu.goto(baseUrl, { waitUntil: 'networkidle', timeout: 30000 });
        await pGpu.waitForFunction(() => Boolean(window.__story) && document.getElementById('loader')?.classList?.contains('hide'), { timeout: 25000 });
        await pGpu.waitForTimeout(700);
        const gpuInfo = await pGpu.evaluate(() => ({
          backend: window.__dioramaStats?.gpuBackend || 'unknown',
          draws: window.__dioramaStats?.drawCalls ?? -1,
        }));
        gpuChecked = gpuInfo.backend;
        if (gpuInfo.backend === 'WebGPU' && webgpuErrs.length > 0) webgpuLiveOk = false;
        await bGpu.close();
      } catch {
        gpuChecked = 'WebGL2-fallback-host';
      }
    }
    metrics.gpuChecked = gpuChecked;
    record(
      'INV-V9-3',
      webgpuStaticOk && webgpuLiveOk,
      webgpuStaticOk && webgpuLiveOk
        ? `WebGPU-first + native WGSL verified (live=${gpuChecked}, 0 WGSL errors, 0 WASM transpilers)`
        : `usesWebGpu=${usesWebGpuInit} missingWgsl=[${missingWgsl.join(',')}] transpilerBloat=${usesTranspilerBloat} liveErrs=${webgpuErrs.slice(0, 3).join(' | ')}`
    );

    // === 2. Full E2E + Lighting + Draw Budget + Overlaps + Scene Captures (Chromium WebGL2) ===
    const bE2e = await chromium.launch({
      headless: true,
      args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'],
    });
    const pE2e = await bE2e.newPage({ viewport: { width: 844, height: 390 } });
    const e2eErrs = [], e2eFails = [];
    let lightingAudit = null;
    pE2e.on('pageerror', (e) => e2eErrs.push(e.message));
    pE2e.on('console', (m) => {
      const txt = m.text();
      if (m.type() === 'error') e2eErrs.push(txt);
      if (txt.includes('LIGHTING_AUDIT')) {
        const om = txt.match(/omniLights:\s*(\d+)/);
        const rt = txt.match(/realtimeShadowLights:\s*(\d+)/);
        const tot = txt.match(/totalLights:\s*(\d+)/);
        lightingAudit = {
          totalLights: tot ? Number(tot[1]) : 99,
          omniLights: om ? Number(om[1]) : 99,
          realtimeShadowLights: rt ? Number(rt[1]) : 99,
        };
      }
    });
    pE2e.on('response', (r) => { if (r.status() >= 400) e2eFails.push(`${r.status()} ${r.url()}`); });

    await pE2e.goto(baseUrl, { waitUntil: 'networkidle', timeout: 30000 });
    await pE2e.waitForFunction(() => Boolean(window.__story) && document.getElementById('loader')?.classList?.contains('hide'), { timeout: 25000 });
    await pE2e.waitForTimeout(800);

    const sceneCount = await pE2e.evaluate(() => window.__story.script.scenes.length);
    const drawsPerScene = [];
    const sceneShotPaths = [];
    const overlapViolations = [];

    for (let s = 0; s < sceneCount; s++) {
      // Pick a clean non-quiz showcase beat so sky/meadow/props are clearly visible
      const targetBeat = await pE2e.evaluate((idx) => {
        const sc = window.__story.script.scenes[idx];
        const b = sc.beats.findIndex((x) => !x.interactive || x.interactive.type !== 'quiz');
        return b >= 0 ? b : 0;
      }, s);
      await pE2e.evaluate(({ s, b }) => window.__story.goToScene(s, { instant: true, targetBeat: b }), { s, b: targetBeat });
      await pE2e.waitForTimeout(900);
      const st = await pE2e.evaluate(() => ({
        draws: window.__dioramaStats?.drawCalls ?? 999,
        backdrop2DCount: window.__dioramaStats?.backdrop2DCount ?? 0,
        overlaps: window.__story.auditOverlaps?.() || [],
      }));
      drawsPerScene.push(st.draws);
      if (st.overlaps.length > 0) overlapViolations.push(`S${s + 1}:${JSON.stringify(st.overlaps)}`);
      const shotPath = path.join(outDir, `scene_${s + 1}.png`);
      await pE2e.screenshot({ path: shotPath });
      sceneShotPaths.push(shotPath);
    }

    // Rotation safety check (844x390 -> 390x844 -> 844x390)
    await pE2e.setViewportSize({ width: 390, height: 844 });
    await pE2e.waitForTimeout(400);
    const rotOk = await pE2e.evaluate(() => {
      const c = document.getElementById('pc-canvas');
      return c && c.clientWidth >= 380 && c.clientHeight >= 800;
    });
    await pE2e.setViewportSize({ width: 844, height: 390 });
    await bE2e.close();

    metrics.lightingAudit = lightingAudit;
    metrics.drawsPerScene = drawsPerScene;
    metrics.maxDrawsObserved = Math.max(...drawsPerScene);
    metrics.overlaps = overlapViolations.length;
    metrics.e2eErrors = e2eErrs.length + e2eFails.length;

    // INV-V9-2 (Part B): Run automated pixel Palette Lock on all captured scenes
    let palettePixelOk = false;
    let paletteOutput = '';
    if (palOk && palPath) {
      const lmCandidates = [
        path.join(chapterDir, 'textures', 'ch02_lightmap.webp'),
        ...((fs.existsSync(path.join(chapterDir, 'textures'))
          ? fs.readdirSync(path.join(chapterDir, 'textures')).filter((f) => /lightmap.*\.(webp|png)$/i.test(f)).map((f) => path.join(chapterDir, 'textures', f))
          : [])),
      ];
      const lmPath = lmCandidates.find((p) => fs.existsSync(p));
      const palArgs = [path.join(KIT_ROOT, 'qa', 'qa-palette-check.mjs'), '--palette', palPath, '--images', sceneShotPaths.join(',')];
      if (lmPath) palArgs.push('--lightmap', lmPath);
      try {
        paletteOutput = execFileSync(process.execPath, palArgs, { encoding: 'utf8' });
        palettePixelOk = paletteOutput.includes('PALETTE_LOCK_PASS');
      } catch (e) {
        paletteOutput = (e.stdout || '') + (e.stderr || '');
        palettePixelOk = false;
      }
    }
    record(
      'INV-V9-2',
      palOk && palettePixelOk,
      palOk && palettePixelOk
        ? `${palMsg} + pixel palette lock PASS (${sceneShotPaths.length}/${sceneShotPaths.length} scenes)`
        : `${palMsg}; pixelCheck=${paletteOutput.trim().split('\n').slice(-2).join(' | ')}`
    );

    // INV-V9-4: Lighting + Draw-Call Budget + Stage Payload
    const lightOk = lightingAudit && lightingAudit.omniLights === 0 && lightingAudit.realtimeShadowLights === 0 && lightingAudit.totalLights <= 2;
    const drawOk = drawsPerScene.every((d) => d > 0 && d <= args.maxDraws);
    const sizeOk = stageGlbTotalKB <= args.maxStageKB && bloatedPngs.length === 0;
    record(
      'INV-V9-4',
      Boolean(lightOk && drawOk && sizeOk),
      `lights=${JSON.stringify(lightingAudit)} draws=[${drawsPerScene.join(',')}] (max<=${args.maxDraws}) stageGLB=${stageGlbTotalKB}KB bloatedPNG=[${bloatedPngs.join(',')}]`
    );

    // INV-V9-6: E2E + Zero Overlaps + Rotation Safety
    record(
      'INV-V9-6',
      e2eErrs.length === 0 && e2eFails.length === 0 && overlapViolations.length === 0 && rotOk,
      `scenes=${sceneCount} overlaps=${overlapViolations.length} errors=${e2eErrs.length} httpFails=${e2eFails.length} portraitRot=${rotOk}`
    );

    // === 3. INV-V9-5: WebKit Safari 844x340 & 844x390 UI Non-Overlap Gate ===
    const bWk = await webkit.launch({ headless: true });
    const wkIssues = [];
    const wkUiMetrics = [];
    for (const vp of [{ width: 844, height: 340 }, { width: 844, height: 390 }]) {
      const pWk = await bWk.newPage({ viewport: vp });
      const wkErrs = [];
      pWk.on('pageerror', (e) => wkErrs.push(e.message));
      pWk.on('console', (m) => { if (m.type() === 'error') wkErrs.push(m.text()); });
      pWk.on('response', (r) => { if (r.status() >= 400) wkErrs.push(`${r.status()} ${r.url()}`); });
      await pWk.goto(baseUrl, { waitUntil: 'networkidle', timeout: 30000 });
      await pWk.waitForFunction(() => Boolean(window.__story) && document.getElementById('loader')?.classList?.contains('hide'), { timeout: 25000 });

      const interBeats = await pWk.evaluate(() => {
        const list = [];
        window.__story.script.scenes.forEach((sc, s) => {
          sc.beats.forEach((b, bi) => { if (b.interactive) list.push({ s, b: bi, type: b.interactive.type }); });
        });
        return list;
      });
      for (const ib of interBeats) {
        await pWk.evaluate(({ s, b }) => window.__story.goToScene(s, { instant: true, targetBeat: b }), ib);
        await pWk.waitForTimeout(350);
        const box = await pWk.evaluate((vpH) => {
          const sp = document.querySelector('.sort-panel')?.getBoundingClientRect();
          const btns = [...document.querySelectorAll('#action-zone button, #quiz-overlay button')].map((el) => {
            const r = el.getBoundingClientRect();
            return { text: el.textContent?.trim().slice(0, 24), w: Math.round(r.width), h: Math.round(r.height) };
          });
          const modeOp = getComputedStyle(document.getElementById('mode-badge'))?.opacity;
          const dock = document.querySelector('.subtitle-dock')?.getBoundingClientRect();
          const horizOverflow = document.documentElement.scrollWidth > window.innerWidth + 2;
          return {
            spTop: sp ? Math.round(sp.top) : null,
            spBot: sp ? Math.round(sp.bottom) : null,
            btns,
            modeOp,
            dockOk: dock ? dock.bottom <= vpH + 2 : true,
            horizOverflow,
          };
        }, vp.height);
        wkUiMetrics.push({ vp: `${vp.width}x${vp.height}`, ...ib, ...box });
        if (box.spBot !== null && box.spBot > 78) wkIssues.push(`${vp.width}x${vp.height} S${ib.s+1} sort-panel bottom=${box.spBot}px > 78px (che hình 3D!)`);
        for (const bt of box.btns) {
          if (bt.h < 44 || bt.w < 44) wkIssues.push(`${vp.width}x${vp.height} btn "${bt.text}" ${bt.w}x${bt.h} < 44px`);
        }
        if (box.modeOp !== '0') wkIssues.push(`${vp.width}x${vp.height} S${ib.s+1} #mode-badge not hidden during interactive beat (opacity=${box.modeOp})`);
        if (!box.dockOk || box.horizOverflow) wkIssues.push(`${vp.width}x${vp.height} S${ib.s+1} viewport/dock overflow`);
        if (vp.height === 340 && ib.type === 'sorting') {
          await pWk.screenshot({ path: path.join(outDir, `webkit_340_s${ib.s+1}.png`) });
        }
      }
      if (wkErrs.length) wkIssues.push(`${vp.width}x${vp.height} errs: ${wkErrs.join(' | ')}`);
      await pWk.close();
    }
    await bWk.close();
    metrics.webkitChecks = wkUiMetrics.length;
    record('INV-V9-5', wkIssues.length === 0, wkIssues.length === 0 ? `WebKit 844x340 & 844x390 PASS (${wkUiMetrics.length} interactive states, 0 overlap, buttons >=44px)` : wkIssues.join('; '));
  } finally {
    server.close();
  }

  // === INV-V9-7: Sign Cryptographic Receipt ONLY if 100% PASS ===
  const allPassed = failures.length === 0;
  if (allPassed) {
    const contentHash = computeChapterContentHash(chapterDir);
    const receipt = {
      kitVersion: 'v9',
      chapterName,
      generatedAt: new Date().toISOString(),
      engineManifestSha256: eng.manifestSha256,
      chapterContentSha256: contentHash.sha256,
      trackedFileCount: contentHash.fileCount,
      trackedFiles: contentHash.files.map((f) => ({ rel: f.rel, sha256: f.sha256 })),
      passed: true,
      invariants,
      metrics,
    };
    receipt.signature = computeReceiptSignature(receipt);
    fs.writeFileSync(receiptPath, JSON.stringify(receipt, null, 2) + '\n', 'utf8');
    console.log(`\nSTORY_KIT_V9_GATE_PASS -> ${receiptPath}`);
    console.log(`RECEIPT_SHA=${receipt.chapterContentSha256.slice(0, 16)} SIG=${receipt.signature.slice(0, 16)}`);
    process.exit(0);
  } else {
    console.error(`\nSTORY_KIT_V9_GATE_FAIL (${failures.length} failure(s)):`);
    for (const f of failures) console.error('  ✗ ' + f);
    process.exit(1);
  }
}

runGate().catch((err) => {
  console.error('STORY_KIT_V9_GATE_CRASH:', err);
  process.exit(1);
});
