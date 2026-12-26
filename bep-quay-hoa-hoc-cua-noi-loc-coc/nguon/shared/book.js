// Book frame around every chapter: contents button, voice switch, end card (next chapter / read again / contents), quiz voice lines.
import { say, setMuted, isMuted, stopVoice, emitGame } from './tts.js';
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
export async function installBook(script) {
  const shell = document.getElementById('app-shell'), n = script.n, idx = await fetch('../book-index.json').then((r) => r.json()).catch(() => null), next = idx?.chapters?.find((c) => c.ready && c.n === n + 1), me = idx?.chapters?.find((c) => c.n === n);
  const home = el('a', 'kb-home', '☰'); home.href = '../index.html'; home.setAttribute('aria-label', 'Về mục lục'); shell.append(home);
  const v = el('button', 'kb-voice', isMuted() ? '🔇' : '🔊'); v.type = 'button'; v.setAttribute('aria-label', 'Bật tắt giọng đọc'); v.addEventListener('click', () => { setMuted(!isMuted()); v.textContent = isMuted() ? '🔇' : '🔊'; }); shell.append(v);
  // inside the contents page the chapter is a frame: ask that page to switch instead of loading a page inside the frame
  const framed = window.parent !== window && window.name === 'bephoahoc-chapter';
  const go = (a, to) => { if (framed) a.addEventListener('click', (e) => { e.preventDefault(); e.stopPropagation(); stopVoice(); window.parent.postMessage({ source: 'bephoahoc', type: 'go', to }, '*'); }); };
  go(home, 0);
  emitGame('chapter-start', { n });
  const last = () => { const s = window.__story; return s && s.getSceneIdx() === script.scenes.length - 1 && s.getBeatIdx() === script.scenes[script.scenes.length - 1].beats.length - 1; };
  let card = null, sx = 0, sy = 0;
  const show = () => {
    if (card) return; stopVoice(); emitGame('chapter-complete', { n, reward: me?.reward || null, minigame: me?.minigame || null }); try { const d = JSON.parse(localStorage.getItem('bephoahoc-read') || '[]'); if (!d.includes(n)) { d.push(n); localStorage.setItem('bephoahoc-read', JSON.stringify(d)); } } catch (e) { /* */ }
    card = el('div', 'kb-end'); const box = el('div', 'kb-end-box'); box.append(el('div', 'kb-end-k', `Hết chương ${n}`), el('div', 'kb-end-t', script.lesson || 'Trang sổ đã đúng rồi!')); if (me?.reward) box.append(el('div', 'kb-end-r', `🎁 Quà của chặng này: ${me.reward.name}`));
    const row = el('div', 'kb-end-row'), again = el('button', 'kb-btn', '↺ Đọc lại'), toc = el('a', 'kb-btn', '☰ Mục lục'); again.type = 'button'; toc.href = '../index.html'; go(toc, 0); again.addEventListener('click', (e) => { e.stopPropagation(); card.remove(); card = null; (window.__story.replay || (() => window.__story.goToScene(0, { instant: true })))(); }); row.append(again, toc);
    if (next) { const nx = el('a', 'kb-btn kb-next', `Chương ${next.n} ›`); nx.href = `../${next.dir}/index.html`; go(nx, next.n); row.append(nx); } box.append(row); card.append(box); for (const t of ['pointerdown', 'pointerup']) card.addEventListener(t, (e) => e.stopPropagation()); shell.append(card);
  };
  shell.addEventListener('pointerdown', (e) => { sx = e.clientX; sy = e.clientY; }, true);
  shell.addEventListener('pointerup', (e) => { if (!last() || e.target.closest('button, a, .action-zone, #quiz-overlay')) return; if (Math.hypot(e.clientX - sx, e.clientY - sy) < 12) { e.stopPropagation(); show(); } }, true);
  // quiz lines: question, praise and hint speak when the kit shell writes them
  const qs = {}; script.scenes.forEach((s) => s.beats.forEach((b) => b.interactive?.questions?.forEach((q) => { qs[q.q] = q; })));
  const qEl = document.getElementById('quiz-q'), fEl = document.getElementById('quiz-feedback'); let cur = null;
  new MutationObserver(() => { const q = qs[qEl.textContent.replace(/^Câu \d+\/\d+: /, '')]; if (q && q !== cur) { cur = q; say({ id: q.id, voice: 'ke', text: q.q }, 300); } }).observe(qEl, { childList: true, characterData: true, subtree: true });
  new MutationObserver(() => { const x = fEl.textContent; if (!cur || !x) return; if (x === cur.praise) say({ id: `${cur.id}-khen`, voice: 'ke', text: x }); else if (x === cur.hint) say({ id: `${cur.id}-goi-y`, voice: 'ke', text: x }); }).observe(fEl, { childList: true, characterData: true, subtree: true });
}
