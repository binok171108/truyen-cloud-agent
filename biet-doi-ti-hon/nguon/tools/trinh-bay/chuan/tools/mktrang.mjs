// node tools/mktrang.mjs  — viết index.html (trang mục lục) từ khuôn tools/trinh-bay/muc-luc.html và trinh-bay.json. Đừng sửa tay index.html: muốn khác thì đổi trinh-bay.json.
// trinh-bay.json chỉ có những thứ được phép khác giữa các truyện: tên, mô tả, chữ thay ảnh bìa, chỗ canh ảnh bìa, biểu tượng, năm màu.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), hex = (a) => '#' + a.map((v) => Math.round(Math.min(255, Math.max(0, v))).toString(16).padStart(2, '0')).join('');
const pha = (a, b, k) => hex(rgb(a).map((v, i) => v + (rgb(b)[i] - v) * k)), dam = (a, k) => hex(rgb(a).map((v, i) => v * (1 - (1 - k) * [.6, .9, 1.6][i])));
const sang = (h) => { const [r, g, b] = rgb(h).map((v) => ((v /= 255), v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4)); return .2126 * r + .7152 * g + .0722 * b; }, tp = (a, b) => { const [x, y] = [sang(a), sang(b)].sort((p, q) => q - p); return (x + .05) / (y + .05); };
export function trang(T, khuon) {
  const M = T.mau, loi = []; for (const k of ['nen', 'the', 'chu', 'nhan', 'vien']) if (!/^#[0-9a-f]{6}$/i.test(M?.[k] || '')) throw new Error(`trinh-bay.json: thiếu màu ${k} dạng #rrggbb`);
  const B = { bg: M.nen, card: M.the, ink: M.chu, sun: M.nhan, line: M.vien, bong: dam(M.vien, .95), tam: pha(M.vien, M.nen, .3), phu: pha(M.chu, M.the, .25), mo: pha(M.nen, M.vien, .28), movien: pha(M.nen, M.vien, .55), moso: dam(M.vien, .92), mochu: pha(M.chu, M.nen, .2), khoa: dam(M.vien, .72) };
  for (const [ten, a, b, muc] of [['chữ trên nền', B.ink, B.bg, 7], ['chữ trên thẻ', B.ink, B.card, 7], ['số chương trắng trên màu nhấn', '#ffffff', B.sun, 4.5], ['dòng nhỏ trên thẻ', B.phu, B.card, 4.5], ['chữ thẻ mờ', B.mochu, B.mo, 4.5]]) if (tp(a, b) < muc) loi.push(`${ten}: tương phản ${tp(a, b).toFixed(1)}, cần từ ${muc}`);
  if (sang(B.bg) < .72) loi.push('nền mục lục phải sáng (kem, xanh nhạt, hồng nhạt…), không dùng nền tối');
  const an = (t) => String(t).replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`), v = { ma: T.ma, ten: an(T.ten), tenNgan: an(T.tenNgan || T.ten), moTa: an(T.moTa), altBia: an(T.altBia || T.ten), bia: T.bia || '50% 62%', bien: Object.entries(B).map(([k, c]) => `--${k}:${c}`).join(';') };
  return { html: khuon.replace(/\{\{(\w+)\}\}/g, (_, k) => { if (v[k] === undefined) throw new Error('trinh-bay.json thiếu ' + k); return v[k]; }), loi };
}
if (path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const { html, loi } = trang(JSON.parse(fs.readFileSync(`${R}/trinh-bay.json`)), fs.readFileSync(`${R}/tools/trinh-bay/muc-luc.html`, 'utf8')); for (const l of loi) console.log('LỖI màu mục lục:', l); if (loi.length) process.exit(1);
  fs.writeFileSync(`${R}/index.html`, html); console.log('index.html xong');
}
