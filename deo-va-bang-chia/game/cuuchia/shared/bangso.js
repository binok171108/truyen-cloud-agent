// Bảng số chung của truyện: phép tính của câu đang đọc (loi/bo-sung.json → `bo` trong chNN/loi.js) hiện to ở góc trên phải, cùng lúc với câu.
// Câu hỏi "15 : 5 = ?" còn treo cho tới khi có đáp số; dấu ? thành số thì ô đó nảy lên. Câu đố có `hinh` thì vẽ các nhóm ngay trong bảng câu đố.
// Chương không phải viết gì. Ẩn riêng một câu: `bangSo: false` trong beat. Cách nhau bằng đúng chữ của phép tính cũ, không tự tính lại.
const TACH = /\d+|\?|[^\s\d?]+/g;
// phép tính phải hiện ở câu thứ b của cảnh s: của chính câu đó, hoặc dấu ? còn chờ đáp số của câu trước trong cùng cảnh
export function phepCua(S, s, b) {
  const B = S.scenes[s]?.beats || [], x = B[b]; if (!x || x.bangSo === false || x.interactive?.type === 'quiz') return null; if (x.phepTinh) return { chu: x.phepTinh, moi: true };
  for (let i = b - 1; i >= 0; i--) if (B[i].phepTinh) return B[i].phepTinh.includes('?') && B[i].bangSo !== false ? { chu: B[i].phepTinh, moi: false } : null; return null;
}
export function installBangSo(S) {
  if (typeof document === 'undefined' || typeof document.getElementById !== 'function') return; const shell = document.getElementById('app-shell'), dem = document.getElementById('beat-counter'), zone = document.getElementById('action-zone'), qEl = document.getElementById('quiz-q'), qBox = document.getElementById('quiz-choices'); if (!shell || !dem) return;
  const el = document.createElement('div'); el.className = 'kb-so'; el.hidden = true; el.setAttribute('role', 'img'); shell.appendChild(el); let cu = '', truoc = '';
  const dat = () => { const r = zone?.getBoundingClientRect(), p = zone?.firstElementChild?.getBoundingClientRect(); el.style.top = p && r && p.height > 0 && p.top < 120 ? `${Math.round(p.bottom + 8)}px` : ''; };
  const ve = () => {
    const m = /^(\d+)\/\d+·(\d+)\//.exec(dem.textContent || ''), g = m && phepCua(S, m[1] - 1, m[2] - 1), chu = g?.chu || ''; dat(); if (chu === cu) return;
    if (!chu) { el.hidden = true; cu = ''; return; } const A = chu.match(TACH), B = (cu.includes('?') ? cu : '').match(TACH) || [], giai = B.length === A.length && A.every((t, i) => t === B[i] || B[i] === '?');
    el.replaceChildren(...A.map((t, i) => { const s = document.createElement('span'); s.textContent = t; if (t === '?') s.className = 'hoi'; else if (/\d/.test(t)) s.className = giai && B[i] === '?' ? 'dap' : 'so'; return s; }));
    el.setAttribute('aria-label', chu); el.hidden = false; if (!giai) { el.classList.remove('vao'); void el.offsetWidth; el.classList.add('vao'); } truoc = cu; cu = chu;
  };
  new MutationObserver(ve).observe(dem, { childList: true, characterData: true, subtree: true }); if (zone) new MutationObserver(dat).observe(zone, { childList: true, subtree: true }); addEventListener('resize', dat); ve();
  // hình của câu đố: `nhom` nhóm, mỗi nhóm `moi` món
  const quiz = S.scenes.flatMap((c) => c.beats).find((b) => b.interactive?.type === 'quiz')?.interactive.questions || []; let hinh = null;
  if (qEl && qBox) new MutationObserver(() => {
    const m = /^Câu (\d+)\//.exec(qEl.textContent || ''), h = m && quiz[m[1] - 1]?.hinh; hinh?.remove(); hinh = null; if (!h) return;
    hinh = document.createElement('div'); hinh.className = h.groups * h.each <= 12 ? 'kb-nhom to' : 'kb-nhom'; for (let g = 0; g < h.groups; g++) { const o = document.createElement('span'); for (let i = 0; i < h.each; i++) { const x = document.createElement('i'); x.textContent = h.item; o.appendChild(x); } hinh.appendChild(o); } qBox.before(hinh);
  }).observe(qEl, { childList: true, characterData: true, subtree: true });
}
