// Touch lines: while a line is on screen, some friends and things carry a small round button. A tap shows what they say in a bubble (and speaks it);
// the story does not move on.   scene.cham: [{ goc: 't1.c1', at: <place>, d?: [dx,dy,dz], tu?: first beat, den?: last beat }]
import { say } from './tts.js?b=c27456d6';
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
const DOT = '<svg viewBox="0 0 44 44" aria-hidden="true"><path d="M22 7.500c8.300 0 15 5.400 15 12.200s-6.700 12.200-15 12.200c-1.500 0-3-.2-4.400-.5L9.600 36l1.700-7.300C8.600 26.500 7 23.300 7 19.700 7 12.900 13.700 7.500 22 7.500z"/><circle cx="15.500" cy="19.800" r="2.200"/><circle cx="22" cy="19.800" r="2.200"/><circle cx="28.500" cy="19.800" r="2.200"/></svg>';
export function attachTouchLines(api) {
  const { script, world, app } = api, shell = document.getElementById('app-shell'), layer = el('div', 'kb-cham'); shell.append(layer);
  const cam = () => app.root.findByName('MainCamera')?.camera, canvas = app.graphicsDevice.canvas, v = new pc.Vec3(), p3 = new pc.Vec3(), heard = new Set();
  const list = script.scenes.flatMap((sc, s) => sc.cham.map((c) => { const b = el('button', 'kb-cham-dot'); b.type = 'button'; b.innerHTML = DOT; b.setAttribute('aria-label', `${c.line.speaker} nói`); b.hidden = true; layer.append(b); const o = { ...c, s, b }; for (const t of ['pointerdown', 'pointerup']) b.addEventListener(t, (e) => e.stopPropagation()); b.addEventListener('click', (e) => { e.stopPropagation(); open(o); }); return o; }));
  let bub = null, on = null, timer = 0;
  const shut = () => { clearTimeout(timer); bub?.remove(); bub = null; on = null; };
  function open(o) {
    shut(); heard.add(o.goc); o.b.classList.add('kb-heard'); on = o; bub = el('div', 'kb-bubble'); bub.append(el('b', '', o.line.speaker), el('span', '', o.line.text)); layer.append(bub); say(o.line); place(o, true);
    const a = window.__story?.cast?.actors?.[o.line.voice]; if (a && a.wrap?.enabled) api.run(['pose', o.line.voice, o.pose || 'wave', null, true]);
    timer = setTimeout(shut, 1800 + o.line.text.length * 75);
  }
  const spot = (o) => { const q = world.pos(o.d ? { at: o.at, d: o.d } : o.at); if (!q) return null; cam().worldToScreen(p3.set(...q), v); if (v.z <= 0) return null; const c = canvas.getBoundingClientRect(), r = shell.getBoundingClientRect(); return [v.x + c.left - r.left, v.y + c.top - r.top, r.width, r.height]; };
  function place(o, bubble) { const q = spot(o); if (!q) return false; let [x, y, w, h] = q; const dock = (document.querySelector('.subtitle-dock')?.getBoundingClientRect().top || h) - 26; if ((x < -20 || x > w + 20 || y < -110 || y > dock + 40) && !bubble) return false; if (y < 76) x += x > w - 100 ? -46 : 46; x = Math.max(30, Math.min(w - 30, x)); y = Math.max(76, Math.min(dock, y));   // a friend half out of the picture keeps the button at the edge; near the top it moves beside the head, not over the face
    o.b.style.transform = `translate(${x - 23}px, ${y - 23}px)`; if (bub && on === o) { const bw = bub.offsetWidth, bh = bub.offsetHeight; bub.style.transform = `translate(${Math.max(8, Math.min(w - bw - 8, x - bw / 2))}px, ${Math.max(56, y - bh - 26)}px)`; } return true; }
  let key = '', calm = 0;
  world.chamTick = (dt) => {
    const st = window.__story, s = st?.getSceneIdx?.(), i = st?.getBeatIdx?.(); if (s === undefined || !cam()) return; const k = `${s}_${i}`; if (k !== key) { key = k; calm = 0; shut(); }
    const it = script.scenes[s].beats[i].interactive, free = !world.camera.traveling && (!it || (it.__done && it.type !== 'quiz')); calm = free ? calm + dt : 0; let shown = null;
    for (const o of list) { const want = calm > 1.1 && o.s === s && i >= (o.tu ?? 0) && i <= (o.den ?? 99) && !(on && on !== o); const ok = want && place(o, on === o); if (o.b.hidden === Boolean(ok)) o.b.hidden = !ok; if (ok) { const q = o.b.style.transform; shown ||= q; } }
    if (on && !free) shut();
  };
  api.touch = { list, open };
}
