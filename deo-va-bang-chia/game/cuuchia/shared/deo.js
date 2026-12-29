// Gia đình Dẻo (deo, deoem, bedeo): mẫu gốc, không nặn lại. Mặt là một mảnh riêng có ảnh trong suốt nên khớp mouth, eyes không kéo được:
// nói, chớp mắt, cười, ngạc nhiên đều bằng cách thay ảnh. Tay chân giãn dài: lệnh ['gian', 'deo', { tay: 1.6, chan: 1.4 }], trả lại ['gian', 'deo'].
// shared/crowd.js gọi giaDinhDeo(all, elapsed, dt) mỗi khung hình, ngay sau bước của kit.
const NHA = new Set(['deo', 'deoem', 'bedeo']), MAT = ['cuoi', 'noi', 'cham-mat', 'vui', 'ngac-nhien'], kho = {};
const mauCua = (a) => String(a.spec.url || '').split('?')[0].split('/').pop().replace('.glb', '');      // bản sao của Dẻo dùng id khác nhưng cùng file
export function chonMat(a, elapsed, now) {
  if (a.pose === 'gasp') return 'ngac-nhien';
  if (a.speaking) return Math.sin(elapsed * 13.5) > 0 ? 'noi' : 'cuoi';
  if (now < a.waveUntil || a.pose === 'cheer' || a.pose === 'clap') return 'vui';
  return (elapsed + a.phase) % 4.1 > 3.96 ? 'cham-mat' : 'cuoi';
}
function taiMat(ma, url) {
  if (kho[ma]) return kho[ma]; const k = kho[ma] = {}, app = pc.Application.getApplication(), goc = url.split('?')[0].replace(/[^/]*$/, `mat-deo/${ma}-`);
  for (const m of MAT) app.assets.loadFromUrl(`${goc}${m}.webp?v=1`, 'texture', (err, t) => { if (!err && t) { k[m] = t.resource; k[m].addressU = k[m].addressV = pc.ADDRESS_CLAMP_TO_EDGE; } }); return k;
}
// ── dáng dẻo (mọi nhân vật đều dùng được, nhà Dẻo hay dùng nhất): cả người bật ra khỏi vở, trượt dẹp vào vở, bẹp dí, trải thảm, cuộn bóng
//   ['bat', id, từ đâu, [x,z], quay mặt, { ms: 900, cao: .7 }]   bật từ `từ đâu` (thường là 'vo') theo đường cong, to dần, đáp xuống [x,z], nhún một cái
//   ['vao', id, vào đâu, ms]                                      dẹp lép rồi trượt vào `vào đâu`, xong thì ẩn
//   ['dang', id, 'tham' | 'banh' | 'bong' | 'cao' | { s: [x,y,z], r: [x,y,z], y } , ms]     đổi dáng êm; ['dang', id] là trở lại. Sang cảnh mới tự trở lại.
//   ['nhun', id, cao, số lần, ms]                                 nhún lò xo tại chỗ
export const DANG = { tham: { s: [1.25, 1.3, .16], r: [-90, 0, 0], y: .05 }, banh: { s: [1.7, .1, 1.7], r: [0, 0, 0], y: .01 }, bong: { s: [1.25, .62, 1.25], r: [0, 0, 0], y: 0 }, cao: { s: [.86, 1.45, .86], r: [0, 0, 0], y: 0 } };
const THUONG = { s: [1, 1, 1], r: [0, 0, 0], y: 0 }, em = (t) => t < .5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2, tron = (A, B, e) => A.map((v, i) => v + (B[i] - v) * e);
export function dang(a, kieu, ms = 420, now = false) { const to = { ...THUONG, ...(typeof kieu === 'string' ? DANG[kieu] : kieu || {}) }; a.__dang = { from: a.__dangNow || THUONG, to, t0: now ? -1e9 : performance.now(), ms }; }
export function bat(a, tu, { ms = 900, cao = .7 } = {}) { a.__bay = { tu, t0: performance.now(), ms, cao, ra: true }; }
export function vao(a, den, ms, xong) { a.__bay = { tu: den, t0: performance.now(), ms, cao: .12, ra: false, xong }; }
export function nhun(a, cao = .25, n = 3, ms = 1200) { a.__nhun = { cao, n, ms, t0: performance.now() }; }
export function thoiDeo(a) { a.__bay = a.__nhun = a.__dang = a.__dangNow = null; a.gian = null; a.holder.setLocalScale(1, 1, 1); a.holder.setLocalPosition(0, 0, 0); a.shadow.enabled = true; }
const q0 = {}, qReo = new pc.Quat();
function hinhDeo(a) {
  if (!a.__dang && !a.__bay && !a.__nhun) { if (a.__deo) { a.__deo = false; a.holder.setLocalScale(1, 1, 1); a.holder.setLocalPosition(0, 0, 0); a.shadow.enabled = true; } return; } a.__deo = true; const t = performance.now(), H = a.holder; let s = [1, 1, 1], r = [0, 0, 0], p = [0, 0, 0];
  if (a.__dang) { const d = a.__dang, e = em(Math.min(1, (t - d.t0) / d.ms)), c = a.__dangNow = { s: tron(d.from.s, d.to.s, e), r: tron(d.from.r, d.to.r, e), y: d.from.y + (d.to.y - d.from.y) * e }; s = c.s; r = c.r; p[1] = c.y; if (e >= 1 && d.to.y === 0 && d.to.s.every((v) => v === 1) && d.to.r.every((v) => v === 0)) a.__dang = a.__dangNow = null; }
  if (a.__nhun) { const n = a.__nhun, u = (t - n.t0) / n.ms; if (u >= 1) a.__nhun = null; else { const k = u * n.n % 1, y = Math.sin(Math.PI * k), b = Math.pow(Math.abs(Math.cos(Math.PI * k)), 5) * .22; p[1] += y * n.cao; s = [s[0] * (1 + b * .5), s[1] * (1 - b + y * .08), s[2] * (1 + b * .5)]; } }
  if (a.__bay) {
    const b = a.__bay, u = Math.min(1, (t - b.t0) / b.ms), w = a.wrap.getPosition(), dx = b.tu[0] - w.x, dy = b.tu[1] - w.y, dz = b.tu[2] - w.z;
    if (b.ra) {   // 0 → .72 bay ra, .72 → 1 đáp xuống rồi nhún
      const f = Math.min(1, u / .72), e = 1 - (1 - f) ** 1.6, k = 1 - e, g = Math.max(0, (u - .72) / .28), n = Math.sin(g * Math.PI * 2) * (1 - g) * .2, big = Math.min(1, .12 + f * 1.15); p = [dx * k, p[1] + dy * k + Math.sin(Math.PI * f) * b.cao, dz * k]; s = s.map((v, i) => v * big * (i === 1 ? 1 - n + Math.sin(Math.PI * f) * .18 : 1 + n * .6)); r = [r[0], r[1] + (1 - f) * 360, r[2]];
      if (u >= 1) a.__bay = null;
    } else {      // 0 → .35 bẹp mỏng, .35 → 1 trượt vào và nhỏ lại
      const f = em(Math.min(1, u / .35)), e = em(Math.max(0, (u - .35) / .65)), z = 1 - e * e * .82; p = [dx * e, p[1] + dy * e + Math.sin(Math.PI * e) * b.cao, dz * e]; s = [s[0] * z * (1 + f * .15), s[1] * z, s[2] * z * (1 - f * .9)]; r = [r[0] - 78 * e, r[1], r[2]];
      if (u >= 1) { const x = b.xong; thoiDeo(a); x?.(); return; }
    }
  }
  // p tính theo thế giới, wrap không xoay nên đặt thẳng; bóng tròn dưới chân chỉ hiện khi còn đứng gần chỗ mình
  H.setLocalPosition(p[0], p[1], p[2]); H.setLocalScale(Math.max(.02, s[0]), Math.max(.02, s[1]), Math.max(.02, s[2])); if (r[0] || r[1] || r[2]) { q0.a ||= new pc.Quat(); H.setLocalRotation(H.getLocalRotation().clone().mul(q0.a.setFromEulerAngles(r[0], r[1], r[2]))); }
  a.shadow.enabled = Math.hypot(p[0], p[2]) < .35;
}
export function giaDinhDeo(all, elapsed, dt) {
  const now = performance.now() * .001;
  for (const a of all) {
    hinhDeo(a); if (a.spec.id === 'tien') { a.__canh ||= ['canhA', 'canhB'].map((n) => a.holder.findByName(n)).filter(Boolean).map((e) => ({ e, r: e.getLocalRotation().clone() })); a.__canh.forEach((c, i) => c.e.setLocalRotation(new pc.Quat().mul2(c.r, new pc.Quat().setFromEulerAngles(0, (i ? -1 : 1) * Math.sin(elapsed * 9) * 13, 0)))); }   // cánh Cô Tiên vỗ nhẹ
    const ma = mauCua(a); if (!NHA.has(ma)) continue;
    const anh = taiMat(ma, a.spec.url); a.__mat ||= a.holder.findComponents('render').flatMap((r) => r.meshInstances).map((i) => i.material).find((m) => m?.opacityMap);
    const m = a.__mat, t = m && anh[chonMat(a, elapsed, now)]; if (t && m.diffuseMap !== t) { m.diffuseMap = t; m.opacityMap = t; m.update(); }
    // dáng reo của kit đưa hai tay ra trước, che kín mặt (đầu nhà Dẻo to, tay dài): đổi thành giơ chữ V ngoài hai má
    if (!a._isMoving && !a.heldProp && (now < a.waveUntil || a.pose === 'cheer')) { const w = Math.sin(elapsed * 10.5 + a.phase) * 14; for (const [k, s, g] of [['armA', 1, w], ['armB', -1, -w]]) { const b = a.bones[k]; if (b) b.e.setLocalRotation(qReo.setFromEulerAngles(-14, 0, s * (128 + g)).clone().mul(b.bq)); } }
    // tay chân: kéo khớp theo trục Y, êm dần; chân dài ra thì nhấc cả người lên cho bàn chân vẫn chạm đất
    const g = a.gian || {}, d = a.__gian ||= { tay: 1, chan: 1 }, b = a.bones, e = Math.min(1, dt * 6); if (!a.gian && !d.lai && d.tay === 1 && d.chan === 1) continue; d.lai = 0;
    for (const k of ['tay', 'chan']) { d[k] += ((g[k] || 1) - d[k]) * e; if (Math.abs(d[k] - (g[k] || 1)) < .002) d[k] = g[k] || 1; }
    for (const [k, s] of [['armA', d.tay], ['armB', d.tay], ['legA', d.chan], ['legB', d.chan]]) b[k]?.e.setLocalScale(b[k].bs[0], b[k].bs[1] * s, b[k].bs[2]);
    if (b.root && b.legA) b.root.e.setLocalPosition(b.root.bp[0], b.root.bp[1] + b.legA.bp[1] * (d.chan - 1), b.root.bp[2]);
  }
}
