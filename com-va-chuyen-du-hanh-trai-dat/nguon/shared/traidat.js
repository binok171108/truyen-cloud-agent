// Đồ và động tác chung của truyện Du Hành Trái Đất. Cách dùng: loi/DO-CHUNG.md
export const LAM = '#9fe6ff';
/** khai trong props: { ...doChung({ mtg: [x, 0, z], zone: 'a' }), …đồ của chương } */
export const doChung = ({ mtg, zone = 'a', yaw = 12, vo = true } = {}) => ({
  ...(mtg ? { mtg: { zone, at: mtg, rot: [0, yaw, 0] } } : {}),
  bong: { at: [0, 0, 0], hidden: true, thoang: true }, cong: { at: [0, 0, 0], hidden: true, thoang: true }, bando: { at: [0, 0, 0], hidden: true, off: ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'e1', 'e2', 'e3', 'e4'] },
  ...(vo ? { vo: { at: [0, 0, 0], hidden: true, off: ['dong1', 'dong2', 'dong3'], hold: { socket: 'FRONT', offset: [0, 0.015, 0.15], euler: [38, 0, 0] } }, but: { at: [0, 0, 0], hidden: true } } : {}),
});
const CO = [1.75, 1.32, 1.15];
/** bong bóng bảo vệ quanh nhóm. `co` = [nửa rộng, nửa cao, nửa sâu]. bongMo: phồng lên; bongDat: đặt sẵn (dùng trong setup); bongThu: thu lại trước khi chạy (ghi vào leave của cảnh SAU) */
export const bongDat = (x, z, co = CO) => [['show', 'bong'], ['put', 'bong', [x, 0, z], [0, 0, 0], 0, 0], ['size', 'bong', co, 0]];
export const bongMo = (x, z, co = CO, ms = 700) => [['show', 'bong'], ['put', 'bong', [x, 0, z], [0, 0, 0], 0, 0], ['size', 'bong', co, ms, 0.05], ['delay', ms, ['emit', 'sparkle', [x, 1.3, z + 0.2], { n: 12, area: [1.2, 0.8, 0.1] }]]];
export const bongThu = (co = CO) => [['size', 'bong', 0.02, 380, co], ['delay', 400, ['hide', 'bong']]];
/** cánh cổng thời gian mở ở (x, z); đóng lại bằng congDong */
export const congMo = (x, z, yaw = 0, ms = 900) => [['show', 'cong'], ['put', 'cong', [x, 0, z], [0, yaw, 0], 0, 0], ['size', 'cong', 1, ms, 0.04], ['glow', 'cong', 0.5, ms, 0, LAM], ['spin', 'cong/glassyMang', 'z', -90], ['emit', 'sparkle', [x, 1.05, z + 0.1], { ms: ms + 900, rate: 16, area: [0.8, 0.8, 0.05] }]];
export const congDong = (ms = 600) => [['size', 'cong', 0.03, ms, 1], ['delay', ms + 20, ['spin', 'cong/glassyMang', 'z', 0]], ['delay', ms + 20, ['hide', 'cong']]];
/** kim đồng hồ trên máy quay `vong` vòng rồi dừng, vành đèn sáng lên */
export const kimQuay = (vong = 3, ms = 2200) => [['turn', 'mtg/kim', [0, 0, 360 * vong + 40], ms, [0, 0, 0]], ['glow', 'mtg/vanh', 0.7, 500, 0], ['glow', 'mtg/mat', 0.25, 600, 0], ['delay', ms, ['fx', 'mtg/kim']]];
/** máy sáng lên, sẵn sàng đi tiếp */
export const maySang = () => [['glow', 'mtg/vanh', 0.8, 700, 0], ['glow', 'mtg/mam', 0.8, 700, 0, LAM], ['emit', 'light', { at: 'mtg', d: [0, 0.35, 0.3] }, { ms: 2400, rate: 10, area: [0.8, 0.05, 0.5] }]];
/** "Tí ghi vào vở": Tí mở vở trước ngực, chữ hiện từng dòng. `x3` = điểm Tí quay mặt tới */
export const ghiVo = (nhin, t0 = 0) => [['delay', t0, ['hold', 'ti', 'vo']], ['delay', t0, ['pose', 'ti', 'holdShow', nhin, false]], ...[1, 2, 3].flatMap((k) => [['delay', t0 + 700 + (k - 1) * 800, ['size', `vo/dong${k}`, [1, 1, 1], 700, [0.04, 1, 1]]]])];
export const catVo = () => [['drop', 'ti'], ['hide', 'vo']];
/** câu kết: bản đồ hành trình mở ra ở (x, y, z), các ô đã đi sáng màu, hình dán `tem` của chương bay vào ô thứ n */
export function banDo(n, [x, y, z], { yaw = 0, k = 1 } = {}) {
  const hang = Math.floor((n - 1) / 5), le = (n - 1) % 5, o = [-0.52 + 0.26 * (hang % 2 ? 4 - le : le), 1.03 - 0.15 * hang, 0.05], c = Math.cos(yaw * Math.PI / 180), s = Math.sin(yaw * Math.PI / 180), W = (p) => [x + (p[0] * c + p[2] * s) * k, y + p[1] * k, z + (-p[0] * s + p[2] * c) * k];
  const L = [['put', 'bando', [x, y, z], [0, yaw, 0], 0, 0], ['show', 'bando'], ['size', 'bando', k, 700, 0.04]];
  for (let i = 1; i <= hang; i++) L.push(['delay', 500, ['show', `bando/h${i}`]]);
  for (let i = 1; i <= le; i++) { const e = hang % 2 ? 0 : i; if (e) L.push(['move', `bando/e${i}`, [0, -0.15 * hang, 0], 0], ['delay', 650, ['show', `bando/e${i}`]]); else L.push(['move', `bando/e${i}`, [0.26 * (5 - 2 * i + 1), -0.15 * hang, 0], 0], ['delay', 650, ['show', `bando/e${i}`]]); }
  L.push(['put', 'tem', W([0, 0.62, 0.55]), [0, yaw, 0], 0, 0], ['delay', 300, ['show', 'tem']], ['delay', 300, ['size', 'tem', 2.6 * k, 420, 0.05]], ['delay', 1350, ['put', 'tem', W(o), [0, yaw, 0], 800, 0.12]], ['delay', 1350, ['size', 'tem', k, 800, 2.6 * k]], ['delay', 2150, ['fx', W(o)]]);
  return L;
}
/** khung nhìn gần mà chân người đứng ở z = `za` vẫn nằm trên phụ đề: tự tính độ cao điểm nhìn từ khoảng cách và góc cúi */
export function khungChan(x, dist, { pitch = 4, yaw = 0, za = -0.3, zt = za - 0.3, fov = 41, up = 0.06 } = {}) {
  const p = pitch * Math.PI / 180, s = Math.sin(p), c = Math.cos(p), t = Math.tan(fov * Math.PI / 360) * (0.67 + 2 * up), dz = zt + dist * c - za;
  const Cy = dz * (t * c + s) / (c - t * s);
  return { target: [x, Cy - dist * s, zt], yaw, pitch, dist, fov, up };
}
