// Makes the pack files read by shared/pack.js. Lossless: every packed file is unpacked again here and compared byte by byte.
import fs from 'node:fs'; import zlib from 'node:zlib'; import vm from 'node:vm';
const CT = { 5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4 }, NC = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 };
function filter(src) {
  const b = Buffer.from(src), plan = []; if (b.readUInt32LE(0) !== 0x46546c67) return { b, plan };
  const l = b.readUInt32LE(12), J = JSON.parse(b.subarray(20, 20 + l)), base = 20 + l + 8, V = new Map();
  J.accessors.forEach((a) => { const v = J.bufferViews[a.bufferView]; if (!v) return; const w = CT[a.componentType], st = v.byteStride || w * NC[a.type]; if (!V.has(a.bufferView)) V.set(a.bufferView, { off: base + (v.byteOffset || 0), len: v.byteLength, st, w, idx: a.type === 'SCALAR' && w > 1 && a.componentType !== 5126 && !v.byteStride, cols: [] }); V.get(a.bufferView).cols.push([(a.byteOffset || 0) % st, w, NC[a.type]]); });
  for (const u of V.values()) {
    const s = Buffer.from(b.subarray(u.off, u.off + u.len));
    if (u.idx) { const n = Math.floor(u.len / u.w); let p = 0; for (let i = 0; i < n; i++) { const x = u.w === 2 ? s.readUInt16LE(i * 2) : s.readInt32LE(i * 4), q = (x - p) | 0; let d = u.w === 2 ? (((q << 16) >> 16) << 1) ^ ((q << 16) >> 31) : (q << 1) ^ (q >> 31); p = x; for (let k = 0; k < u.w; k++) b[u.off + k * n + i] = (d >>> (8 * k)) & 255; } plan.push([u.off, n, 0, u.w]); continue; }
    const n = Math.floor(u.len / u.st), cov = new Set(), cols = []; for (const [c0, w, nc] of u.cols) for (let c = 0; c < nc; c++) { const o = c0 + c * w; if (cov.has(o)) continue; for (let k = 0; k < w; k++) cov.add(o + k); if (w <= 2) cols.push([o, w]); else for (let k = 0; k < w; k++) cols.push([o + k, 0]); } for (let c = 0; c < u.st; c++) if (!cov.has(c)) cols.push([c, 0]);
    let q = u.off; for (const [c, w] of cols) { let p = 0; for (let i = 0; i < n; i++) { const o = i * u.st + c; if (w === 2) { const x = s.readUInt16LE(o), d = ((x - p) << 16) >> 16, z = ((d << 1) ^ (d >> 15)) & 65535; p = x; b[q + i] = z; b[q + n + i] = z >> 8; } else if (w === 1) { const x = s[o], d = ((x - p) << 24) >> 24; p = x; b[q + i] = (d << 1) ^ (d >> 7); } else b[q + i] = s[o]; } q += w === 2 ? 2 * n : n; }
    plan.push([u.off, n, u.st, cols]);
  }
  return { b, plan };
}
// the same restore code the page runs
const code = fs.readFileSync(new URL('../shared/pack.js', import.meta.url), 'utf8'), cut = (a, z) => code.slice(code.indexOf(a), code.indexOf(z)); const { restore, inflate } = vm.runInThisContext(`(function(){${cut('  function inflate', '  function unpack')}${cut('  function restore', '  function b64')} return { restore, inflate }; })()`);
export function makePack(out, list, name) {   // list = files on disk, name = path as the page asks for it
  const files = [], data = []; let at = 0, plain = 0;
  for (const f of list) {
    const src = fs.readFileSync(f), { b, plan } = filter(src), z = zlib.deflateRawSync(b, { level: 9 }); const back = Buffer.from(restore(new Uint8Array(zlib.inflateRawSync(z)), plan)); if (!back.equals(src)) throw new Error('pack is not lossless: ' + f);
    if (process.env.CHECK_INFLATE && !Buffer.from(inflate(z, b.length)).equals(b)) throw new Error('small inflate differs: ' + f);
    files.push([name(f), at, z.length, src.length, plan]); data.push(z); at += z.length; plain += src.length;
  }
  const D = Buffer.concat(data); if (out.endsWith('.json')) fs.writeFileSync(out, JSON.stringify({ files, data: D.toString('base64') })); else { const h = Buffer.from(JSON.stringify({ files })), n = Buffer.alloc(4); n.writeUInt32LE(h.length); fs.writeFileSync(out, Buffer.concat([n, h, D])); }
  return { plain, packed: fs.statSync(out).size };
}
if (/pack\.mjs$/.test(process.argv[1])) console.log(makePack('/tmp/t.bin', process.argv.slice(2), (f) => f));
