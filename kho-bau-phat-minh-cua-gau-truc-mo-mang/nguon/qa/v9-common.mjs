// Story Kit v9 — Shared Cryptographic Receipt & Engine Integrity Helpers (LOCKED INV-V9-0)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
export const KIT_ROOT = path.resolve(__dirname, '..');

const TRACKED_EXTS = new Set(['.html', '.js', '.mjs', '.css', '.json', '.glb', '.webp', '.png', '.jpg', '.jpeg']);
const IGNORED_DIRS = new Set(['qa-v9', 'qa-e2e', 'qa-interactions', '.tmp', '.qa-out', 'source', 'node_modules', '.git']);

export function sha256Buffer(buf) {
  return crypto.createHash('sha256').update(buf).digest('hex');
}

export function sha256File(filePath) {
  return sha256Buffer(fs.readFileSync(filePath));
}

export function computeChapterContentHash(chapterDir) {
  const absRoot = path.resolve(chapterDir);
  const files = [];
  function walk(cur) {
    for (const entry of fs.readdirSync(cur, { withFileTypes: true })) {
      if (entry.isDirectory()) {
        if (IGNORED_DIRS.has(entry.name)) continue;
        walk(path.join(cur, entry.name));
      } else if (entry.isFile()) {
        const ext = path.extname(entry.name).toLowerCase();
        if (!TRACKED_EXTS.has(ext)) continue;
        const full = path.join(cur, entry.name);
        const rel = path.relative(absRoot, full).split(path.sep).join('/');
        files.push({ rel, sha256: sha256File(full), bytes: fs.statSync(full).size });
      }
    }
  }
  walk(absRoot);
  files.sort((a, b) => (a.rel < b.rel ? -1 : a.rel > b.rel ? 1 : 0));
  const canonical = files.map((f) => `${f.rel}:${f.sha256}:${f.bytes}`).join('\n');
  return {
    sha256: sha256Buffer(Buffer.from(canonical, 'utf8')),
    fileCount: files.length,
    files,
  };
}

export function verifyEngineIntegrity(kitRoot = KIT_ROOT) {
  const manifestPath = path.join(kitRoot, 'qa', 'engine-hashes.json');
  if (!fs.existsSync(manifestPath)) {
    return { ok: false, reason: `Missing locked manifest: ${manifestPath}`, failed: ['qa/engine-hashes.json'], manifestSha256: null };
  }
  const raw = fs.readFileSync(manifestPath, 'utf8');
  const manifest = JSON.parse(raw);
  const manifestSha256 = sha256Buffer(Buffer.from(raw, 'utf8'));
  const failed = [];
  for (const [rel, expected] of Object.entries(manifest.files || {})) {
    const full = path.join(kitRoot, rel);
    if (!fs.existsSync(full)) {
      failed.push(`${rel} (MISSING)`);
      continue;
    }
    const actual = sha256File(full);
    if (actual !== expected) {
      failed.push(`${rel} (MODIFIED)`);
    }
  }
  return {
    ok: failed.length === 0,
    version: manifest.version,
    lockedCount: Object.keys(manifest.files || {}).length,
    failed,
    manifestSha256,
  };
}

export function computeReceiptSignature(receipt) {
  const core = {
    kitVersion: receipt.kitVersion,
    chapterName: receipt.chapterName,
    engineManifestSha256: receipt.engineManifestSha256,
    chapterContentSha256: receipt.chapterContentSha256,
    passed: receipt.passed,
    invariants: receipt.invariants,
    metrics: receipt.metrics,
  };
  const salt = 'comworld-story-kit-v9-adayout-webgpu-hook-v1';
  return sha256Buffer(Buffer.from(`${salt}\n${JSON.stringify(core)}`, 'utf8'));
}

export function inspectGlbBinary(glbPath) {
  const buf = fs.readFileSync(glbPath);
  if (buf.length < 20 || buf.toString('ascii', 0, 4) !== 'glTF') {
    throw new Error(`Invalid GLB header: ${glbPath}`);
  }
  const jLen = buf.readUInt32LE(12);
  const gltf = JSON.parse(buf.slice(20, 20 + jLen).toString('utf8'));
  let verts = 0, tris = 0;
  for (const m of gltf.meshes || []) {
    for (const p of m.primitives || []) {
      const posAcc = gltf.accessors?.[p.attributes?.POSITION];
      if (posAcc) verts += posAcc.count;
      const idxAcc = p.indices != null ? gltf.accessors?.[p.indices] : null;
      if (idxAcc) tris += Math.round(idxAcc.count / 3);
    }
  }
  const images = (gltf.images || []).map((im) => {
    const bv = im.bufferView != null ? gltf.bufferViews[im.bufferView] : null;
    return { name: im.name || 'img', mime: im.mimeType || 'unknown', kb: bv ? Number((bv.byteLength / 1024).toFixed(1)) : 0 };
  });
  return {
    totalKB: Number((buf.length / 1024).toFixed(1)),
    verts,
    tris,
    extensions: gltf.extensionsUsed || [],
    images,
  };
}
