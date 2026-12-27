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
export function giaDinhDeo(all, elapsed, dt) {
  const now = performance.now() * .001;
  for (const a of all) {
    const ma = mauCua(a); if (!NHA.has(ma)) continue;
    const anh = taiMat(ma, a.spec.url); a.__mat ||= a.holder.findComponents('render').flatMap((r) => r.meshInstances).map((i) => i.material).find((m) => m?.opacityMap);
    const m = a.__mat, t = m && anh[chonMat(a, elapsed, now)]; if (t && m.diffuseMap !== t) { m.diffuseMap = t; m.opacityMap = t; m.update(); }
    // tay chân: kéo khớp theo trục Y, êm dần; chân dài ra thì nhấc cả người lên cho bàn chân vẫn chạm đất
    const g = a.gian || {}, d = a.__gian ||= { tay: 1, chan: 1 }, b = a.bones, e = Math.min(1, dt * 6); if (!a.gian && d.tay === 1 && d.chan === 1) continue;
    for (const k of ['tay', 'chan']) { d[k] += ((g[k] || 1) - d[k]) * e; if (Math.abs(d[k] - (g[k] || 1)) < .002) d[k] = g[k] || 1; }
    for (const [k, s] of [['armA', d.tay], ['armB', d.tay], ['legA', d.chan], ['legB', d.chan]]) b[k]?.e.setLocalScale(b[k].bs[0], b[k].bs[1] * s, b[k].bs[2]);
    if (b.root && b.legA) b.root.e.setLocalPosition(b.root.bp[0], b.root.bp[1] + b.legA.bp[1] * (d.chan - 1), b.root.bp[2]);
  }
}
