// Models of a chapter arrive in one or two small pack files instead of many .glb files (tools/pack.mjs makes them).
// The engine asks for ./models/props/x.glb as usual and gets exactly the bytes of that file; nothing is lost and no decoder library is needed.
// Inside a pack each file is stored "filtered + deflated": vertex and index numbers are written as differences, byte by byte, which deflate shrinks far better.
//   <script src="../shared/pack.js" data-packs="./pack.bin|./models/world.glb=ch03/models/world.glb,… ./late.bin|…"></script>   (after playcanvas, before the story)
//   an entry that starts with ~ is fetched only when one of its models is asked for
//   each entry is  <path the page asks for>=<name inside the pack>; a pack whose file name starts with late- is fetched only when one of its models is asked for
// Pack formats: .bin = [uint32 header length][header JSON {files:[[name,start,length,plainLength,plan]…]}][data]; .json (web preview) = the same with data as base64.
(function () {
  var base = document.baseURI, abs = function (u) { return new URL(u, base).pathname; }, S = document.currentScript, wait = {};
  // small inflate for browsers without DecompressionStream (Safari before 16.4)
  function inflate(src, size) {
    var out = new Uint8Array(size), op = 0, ip = 0, bit = 0, buf = 0, LB = [3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258], LE = [0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0], DB = [1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577], DE = [0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13], ORD = [16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];
    function bits(n) { while (bit < n) { buf |= src[ip++] << bit; bit += 8; } var v = buf & ((1 << n) - 1); buf >>>= n; bit -= n; return v; }
    function tree(len) { var c = new Uint16Array(16), o = new Uint16Array(16), s = new Uint16Array(len.length), i; for (i = 0; i < len.length; i++) c[len[i]]++; c[0] = 0; for (i = 1; i < 16; i++) o[i] = o[i - 1] + c[i - 1]; for (i = 0; i < len.length; i++) if (len[i]) s[o[len[i]]++] = i; return { c: c, s: s }; }
    function sym(t) { var code = 0, first = 0, idx = 0; for (var l = 1; l < 16; l++) { code |= bits(1); var n = t.c[l]; if (code - n < first) return t.s[idx + code - first]; idx += n; first = (first + n) << 1; code <<= 1; } throw new Error('inflate'); }
    for (var last = 0; !last;) {
      last = bits(1); var type = bits(2), lt, dt, i;
      if (type === 0) { bit = buf = 0; var n = src[ip] | (src[ip + 1] << 8); ip += 4; out.set(src.subarray(ip, ip + n), op); op += n; ip += n; continue; }
      if (type === 1) { var L = new Uint8Array(288); for (i = 0; i < 288; i++) L[i] = i < 144 ? 8 : i < 256 ? 9 : i < 280 ? 7 : 8; lt = tree(L); dt = tree(new Uint8Array(30).fill(5)); }
      else { var hl = bits(5) + 257, hd = bits(5) + 1, hc = bits(4) + 4, cl = new Uint8Array(19), all = new Uint8Array(hl + hd); for (i = 0; i < hc; i++) cl[ORD[i]] = bits(3); var ct = tree(cl); for (i = 0; i < hl + hd;) { var s = sym(ct); if (s < 16) all[i++] = s; else { var p = s === 16 ? all[i - 1] : 0, r = s === 16 ? 3 + bits(2) : s === 17 ? 3 + bits(3) : 11 + bits(7); while (r--) all[i++] = p; } } lt = tree(all.subarray(0, hl)); dt = tree(all.subarray(hl)); }
      for (;;) { var q = sym(lt); if (q < 256) out[op++] = q; else if (q === 256) break; else { q -= 257; var len = LB[q] + bits(LE[q]), d = sym(dt), dist = DB[d] + bits(DE[d]); while (len--) { out[op] = out[op - dist]; op++; } } }
    }
    return out;
  }
  function unpack(z, size) { if (typeof DecompressionStream === 'function') { try { return new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer().then(function (b) { return new Uint8Array(b); }, function () { return inflate(z, size); }); } catch (e) { /* older browser */ } } return Promise.resolve(inflate(z, size)); }
  // plan: [offset, count, stride, [[column, bytes]…]] per vertex block; stride 0 = index block with `bytes` wide numbers
  function restore(b, plan) {
    plan.forEach(function (P) {
      var off = P[0], n = P[1], st = P[2], cols = P[3], len = n * (st || cols), src = b.slice(off, off + len), q = 0, i, x, p;
      if (!st) { p = 0; for (i = 0; i < n; i++) { x = src[i] | (src[n + i] << 8); if (cols === 4) x = (x | (src[2 * n + i] << 16) | (src[3 * n + i] << 24)) >>> 0; p = (p + ((x >>> 1) ^ -(x & 1))) | 0; var o = off + i * cols; b[o] = p; b[o + 1] = p >> 8; if (cols === 4) { b[o + 2] = p >> 16; b[o + 3] = p >> 24; } } return; }
      cols.forEach(function (c) {
        var o = off + c[0]; p = 0;
        if (c[1] === 2) { for (i = 0; i < n; i++, o += st) { x = src[q + i] | (src[q + n + i] << 8); p = (p + ((x >>> 1) ^ -(x & 1))) & 65535; b[o] = p; b[o + 1] = p >> 8; } q += 2 * n; }
        else if (c[1] === 1) { for (i = 0; i < n; i++, o += st) { x = src[q + i]; p = (p + ((x >>> 1) ^ -(x & 1))) & 255; b[o] = p; } q += n; }
        else { for (i = 0; i < n; i++, o += st) b[o] = src[q + i]; q += n; }
      });
    });
    return b.buffer;
  }
  function b64(s) { var t = atob(s), b = new Uint8Array(t.length); for (var i = 0; i < t.length; i++) b[i] = t.charCodeAt(i); return b; }
  S.dataset.packs.split(' ').forEach(function (p) {
    var cho = p.charAt(0) === '~'; if (cho) p = p.slice(1); var url = p.split('|')[0], J = null, done = {}, get = function () { return (J = J || fetch(url).then(function (r) { if (!r.ok) throw new Error('pack ' + r.status); return /\.json/.test(url) ? r.json().then(function (j) { j.data = b64(j.data); return j; }) : r.arrayBuffer().then(function (a) { var n = new DataView(a).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(a, 4, n))); h.data = new Uint8Array(a, 4 + n); return h; }); }).then(function (h) { h.by = {}; h.files.forEach(function (f) { h.by[f[0]] = f; }); return h; }).catch(function (e) { J = null; throw e; })); };
    p.split('|')[1].split(',').forEach(function (e) { var n = e.split('=')[1]; wait[abs(e.split('=')[0])] = function () { return (done[n] = done[n] || get().then(function (h) { var f = h.by[n]; return unpack(h.data.subarray(f[1], f[1] + f[2]), f[3]).then(function (b) { return restore(b, f[4]); }); }).catch(function (e) { delete done[n]; throw e; })).then(function (b) { return b.slice(0); }); }; });
    if (!cho && !/\/late-/.test(url)) get().catch(function () { /* asked again when a model is needed */ });
  });
  window.__packInflate = inflate;
  var F = pc.Asset.fetchArrayBuffer;
  pc.Asset.fetchArrayBuffer = function (url, cb, asset, tries) { var w = wait[abs(url)]; if (!w) return F.call(pc.Asset, url, cb, asset, tries); w().then(function (b) { cb(null, b); }, function (e) { cb(String(e)); }); };
  var G = window.fetch; window.fetch = function (u, o) { return typeof u === 'string' && /\.glb/.test(u) && wait[abs(u)] ? wait[abs(u)]().then(function (b) { return new Response(o && o.method === 'HEAD' ? null : b, { headers: { 'Content-Length': String(b.byteLength) } }); }) : G.apply(this, arguments); };
})();
