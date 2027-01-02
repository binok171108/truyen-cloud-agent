// 22 phim có sẵn của truyện cũ. Nút "🎬 Phim" hiện ở góc phải trên từ câu cuối của đúng trang, bé bấm mới mở; đóng thì về đúng câu đang đọc.
// Phim không nằm trong gói (khoảng 378 MB): để thư mục `phim` cạnh các chương (../phim/), hoặc đặt window.TRAIDAT_PHIM_BASE = 'https://…/phim/' trước khi mở chương.
const P = {   // số chương: { trang: [tên file, tên phim] }
  4: { 5: ['ep01-hoa-thanh', 'Trái Đất và Mặt Trăng ra đời'] }, 7: { 4: ['ep02-su-song-dau-tien', 'Sự sống đầu tiên và lần đóng băng đầu tiên'] }, 8: { 5: ['ep04-te-bao-co-nhan', 'Tế bào có nhân và tảo biển đầu tiên'] },
  9: { 5: ['ep05-qua-cau-tuyet', 'Trái Đất quả cầu tuyết và những sinh vật lớn đầu tiên'] }, 10: { 5: ['ep06-bung-no-su-song', 'Cuộc bùng nổ của các loài vật'] }, 11: { 5: ['ep07-dai-duong-dong-duc', 'Đại dương đông đúc'] },
  12: { 2: ['ep08-ca-co-ham-cay-len-bo', 'Cá có hàm, cây lên bờ'], 4: ['ep09-thoi-dai-cua-ca', 'Thời đại của cá'] }, 13: { 5: ['ep10-rung-than-da', 'Rừng than đá'] }, 14: { 6: ['ep11-sieu-luc-dia-pangaea', 'Siêu lục địa Pangaea'] },
  15: { 5: ['ep12-khung-long-dau-tien', 'Khủng long đầu tiên'] }, 16: { 5: ['ep13-khung-long-khong-lo', 'Thời của khủng long khổng lồ'] }, 18: { 5: ['ep14-khung-long-cuoi-cung', 'Những con khủng long cuối cùng'] },
  19: { 2: ['ep15-thu-len-ngoi', 'Thú lên ngôi'], 5: ['ep16-an-do-dam-vao-chau-a', 'Ấn Độ đâm vào châu Á'] }, 20: { 2: ['ep17-nam-cuc-dong-bang', 'Nam Cực đóng băng'], 5: ['ep18-dong-co-va-gio-mua', 'Đồng cỏ và gió mùa'] },
  21: { 5: ['ep19-hai-chau-my-noi-lien', 'Hai châu Mỹ nối liền'] }, 22: { 3: ['ep20-ky-bang-ha-bat-dau', 'Kỷ băng hà bắt đầu'], 5: ['ep21-bang-ha-cuoi-cung', 'Thời băng hà cuối cùng'] },
  24: { 5: ['ep22-bang-tan-bien-dang', 'Băng tan, biển dâng và làng lúa'] }, 28: { 5: ['ep23-trai-dat-hom-nay-va-mai-sau', 'Trái Đất hôm nay và mai sau'] },
};
/** gắn phim vào câu: mã trang đọc từ mã lời (t5.l9 là trang 5), nên trang tách thành hai cảnh vẫn đúng. Câu cuối của trang và mọi câu không lời sau nó trong cùng cảnh */
export function ganPhim(S) {
  const M = P[S.n]; if (!M) return S; const trang = (b) => Number(/\.t(\d+)\./.exec(b.goc || '')?.[1] || 0);
  for (const [t, [file, ten]] of Object.entries(M)) { const all = S.scenes.flatMap((s) => s.beats.map((b) => [s, b])).filter(([, b]) => trang(b) === Number(t)); if (!all.length) { console.error('NO_PHIM_PAGE', S.n, t); continue; } const [s, b] = all.at(-1); for (const x of s.beats.slice(s.beats.indexOf(b))) if (x.interactive?.type !== 'quiz') x.phim = { file: `${file}.mp4`, ten }; }
  return S;
}
const goc = () => window.TRAIDAT_PHIM_BASE || '../phim/';
let nut, lop, vd, cho, dang = null, app = null;
const chan = (e) => e.stopPropagation(), el = (t, c, h) => { const e = document.createElement(t); e.className = c; if (h) e.innerHTML = h; return e; };
function dung() {
  if (nut) return; nut = el('button', 'kb-phim', '<span aria-hidden="true">🎬</span> Phim'); nut.type = 'button'; nut.hidden = true;
  lop = el('div', 'kb-phim-lop'); lop.hidden = true; lop.setAttribute('role', 'dialog'); lop.setAttribute('aria-modal', 'true'); const dau = el('div', 'kb-phim-dau'), ten = el('p', 'kb-phim-ten'), x = el('button', 'kb-phim-dong', '✕ Đóng phim'); x.type = 'button';
  vd = el('video', 'kb-phim-hinh'); vd.controls = true; vd.playsInline = true; vd.preload = 'none'; vd.setAttribute('controlsList', 'nodownload'); cho = el('p', 'kb-phim-cho'); dau.append(ten, x); lop.append(dau, vd, cho); (document.getElementById('app-shell') || document.body).append(nut, lop);
  for (const e of [nut, lop]) for (const t of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'click', 'keydown']) e.addEventListener(t, chan);
  nut.addEventListener('click', () => mo()); x.addEventListener('click', dong); vd.addEventListener('ended', dong); vd.addEventListener('playing', () => { cho.textContent = ''; }); vd.addEventListener('waiting', () => { cho.textContent = 'Phim đang tải…'; });
  vd.addEventListener('error', () => { if (vd.getAttribute('src')) cho.textContent = 'Phim chưa mở được. Bé đóng phim rồi đọc tiếp nhé.'; });
  addEventListener('keydown', (e) => { if (!lop.hidden && e.key === 'Escape') { e.stopPropagation(); dong(); } }, true);
}
function mo() { if (!dang) return; lop.querySelector('.kb-phim-ten').textContent = dang.ten; cho.textContent = 'Phim đang tải…'; lop.hidden = false; nut.hidden = true; if (app) app.autoRender = false; vd.src = goc() + dang.file; vd.play().catch(() => {}); dispatchEvent(new CustomEvent('traidat:phim', { detail: { mo: true, ...dang } })); }   // vẽ 3D nghỉ lúc xem phim, máy đỡ nóng
function dong() { if (lop.hidden) return; vd.pause(); vd.removeAttribute('src'); vd.load(); lop.hidden = true; nut.hidden = !dang; if (app) app.autoRender = true; dispatchEvent(new CustomEvent('traidat:phim', { detail: { mo: false } })); }
/** gọi mỗi khi sang câu */
export function syncPhim(p, a) { app = a || app; if (!p && !nut) return; dung(); if (!lop.hidden) dong(); dang = p || null; nut.hidden = !dang; if (dang) nut.setAttribute('aria-label', `Xem phim: ${dang.ten}`); }
