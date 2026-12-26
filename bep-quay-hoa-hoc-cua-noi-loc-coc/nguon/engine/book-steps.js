// bephoahoc shared steps for every chapter (NOT part of the hash-locked kit v9 files; safe to edit).
// How a chapter uses this file: build9/SHARED-FIXES.md, section 3.
//
// createStepGate()    the story waits on a beat until the child has done its step. The kit shell goes to the next line on any
//                     tap, so an unfinished step used to be skipped by the first touch.
// createPageBook()    the notebook page: wrong picture over right picture, rubbed out through a mask on the real 3D page.
// openEraseStep()     the notebook flies up to the child, large and near the middle; a finger rubs the wrong picture away and the
//                     right one shows underneath; a moving hand shows how; one button does it for children who cannot swipe.

const CSS = `
@keyframes pmWiggle { 0%,100% { transform: none; } 20% { transform: translateX(-7px) rotate(-1.2deg); } 45% { transform: translateX(6px) rotate(1deg); } 70% { transform: translateX(-4px); } }
@keyframes pmPulse { 0%,100% { box-shadow: 0 4px 14px rgba(60,30,0,.28), 0 0 0 0 rgba(255,196,84,.75); } 55% { box-shadow: 0 4px 14px rgba(60,30,0,.28), 0 0 0 12px rgba(255,196,84,0); } }
@keyframes pmTap { 0%,100% { transform: translate(-50%,0) scale(1); } 45% { transform: translate(-50%,-9px) scale(.9); } }
#app-shell .action-pill:not(:disabled) { animation: pmPulse 1.5s ease-out infinite; }
#app-shell .pm-wiggle { animation: pmWiggle .5s ease 1 !important; }
.pm-hand { position: absolute; z-index: 45; width: 50px; height: 58px; pointer-events: none; opacity: 0; transition: opacity .25s; filter: drop-shadow(0 3px 4px rgba(40,24,10,.4)); }
.pm-hand.on { opacity: 1; }
.pm-hand.tap { left: 50%; top: 100%; animation: pmTap .8s ease-in-out infinite; }
.pm-erase-pad { position: absolute; z-index: 26; touch-action: none; cursor: grab; }
.pm-panel { width: max-content; box-sizing: border-box; display: flex; align-items: center; gap: 10px; min-height: 46px; padding: 4px 8px 4px 14px; border-radius: 16px; background: rgba(255,250,240,.97);
  border: 2px solid #d69576; box-shadow: 0 6px 20px rgba(42,28,14,.24); font-weight: 800; font-size: 14px; color: #523c3e; max-width: 94vw; }
.pm-panel .pm-bar { flex: 0 0 auto; width: clamp(54px, 13vw, 110px); height: 12px; border-radius: 9px; background: #efdcc0; overflow: hidden; }
.pm-panel .pm-bar b { display: block; width: 0; height: 100%; border-radius: 9px; background: linear-gradient(90deg,#ffc24d,#f28a3c); transition: width .15s; }
.pm-panel button { flex: 0 0 auto; min-width: 44px; min-height: 44px; padding: 6px 13px; border-radius: 999px; border: 2px solid #fff; background: linear-gradient(180deg,#8fd0f2,#4d9fd6); color: #0f2c40; font: inherit; font-size: 13px; white-space: nowrap; }
.pm-panel.done { background: #f2fbe6; border-color: #86b85c; color: #35591f; padding-right: 14px; }
.pm-crumb { position: absolute; z-index: 27; width: 7px; height: 5px; border-radius: 3px; background: #a8dcf2; pointer-events: none; }
.pm-spark { position: absolute; z-index: 46; pointer-events: none; font-size: 24px; }
@media (max-width: 560px) { .pm-panel { font-size: 13px; gap: 7px; } }
`;
// a small drawn hand (no emoji font needed), pointing up: its fingertip is at (18, 3) of the 50x58 box
const HAND = `<svg viewBox="0 0 50 58" width="50" height="58"><path d="M13 30V8a5.2 5.2 0 0 1 10.4 0v15.5c1-2 8-2.6 9 .9 1.500-1.700 7.200-1.500 8 1.700 1.800-1 5.800 0 5.800 4.300V41c0 9-5.600 15-14.400 15h-4c-5.400 0-8.600-2.300-11.200-6.300L5.300 37.500c-1.600-2.600-.700-5.300 1.400-6.300 2.200-1 4.600 0 6.300 2.600z" fill="#ffe3c8" stroke="#6b4632" stroke-width="2.600" stroke-linejoin="round"/><path d="M32.400 25v7M40.300 27v6" stroke="#6b4632" stroke-width="2.200" stroke-linecap="round"/></svg>`;

function css() {
  if (document.getElementById('book-steps-css')) return;
  const st = document.createElement('style'); st.id = 'book-steps-css'; st.textContent = CSS; document.head.appendChild(st);
}
const shellEl = () => document.getElementById('app-shell') || document.body;
const beatKey = () => { const s = window.__story; return `${s?.getSceneIdx?.()}_${s?.getBeatIdx?.()}`; };
const wiggle = (el) => { if (!el) return; el.classList.remove('pm-wiggle'); void el.offsetWidth; el.classList.add('pm-wiggle'); setTimeout(() => el.classList.remove('pm-wiggle'), 600); };

// ───────────────────────── the story waits ─────────────────────────
export function createStepGate() {
  css();
  const shell = shellEl();
  let step = null;
  const gate = {
    // call when a beat with an unfinished step starts; nudge() runs when the child taps past it
    wait(nudge) { step = { key: beatKey(), nudge }; },
    done() { step = null; },
    get waiting() { return Boolean(step && step.key === beatKey()); },
    setNudge(fn) { if (step) step.nudge = fn; },
  };
  function defaultNudge() {
    const z = document.getElementById('action-zone');
    const el = z?.querySelector('button:not(:disabled), input') || z?.firstElementChild;
    if (!el) return;                      // the panel is still on its way (friends are running over)
    wiggle(z.firstElementChild);
    if (z.querySelector('.pm-hand')) return;
    const h = document.createElement('div'); h.className = 'pm-hand tap on'; h.innerHTML = HAND; z.appendChild(h); setTimeout(() => h.remove(), 2400);
  }
  shell.addEventListener('pointerup', (e) => {
    if (!gate.waiting || e.target.closest?.('button, .action-zone, #quiz-overlay, .pm-erase-pad')) return;
    e.stopPropagation();                  // the kit shell never sees this tap, so the story stays on the beat
    e.target.dispatchEvent(new PointerEvent('pointercancel', { pointerId: e.pointerId, bubbles: false }));   // ends the shell's camera drag
    (step.nudge || defaultNudge)();
  }, true);
  window.__stepGate = gate;               // read by QA
  return gate;
}

// ───────────────────────── notebook page ─────────────────────────
// Page coordinates are always 640 x 440 (left page: x 28..316); the textures may be larger.
export function createPageBook(app, { bookEnt, eraserEnt, wrongUrl, rightUrl, plainUrl, SH, LT, wrongBox = [46, 46, 250, 310], scale = 1.5, flat = null }) {
  const W = 640, H = 440, S = scale;
  const mk2d = (o) => { const c = document.createElement('canvas'); c.width = W * S; c.height = H * S; const x = c.getContext('2d', o); x.setTransform(S, 0, 0, S, 0, 0); return [c, x]; };
  const [canvas, cx] = mk2d(), [mask, mk] = mk2d({ willReadFrequently: true }), [top, tx] = mk2d();
  const tex = new pc.Texture(app.graphicsDevice, {
    width: canvas.width, height: canvas.height, format: pc.PIXELFORMAT_RGBA8, mipmaps: true, minFilter: pc.FILTER_LINEAR_MIPMAP_LINEAR, magFilter: pc.FILTER_LINEAR,
    addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE, anisotropy: 4,
  });
  const st = { mode: plainUrl ? 'trang' : 'sai', plain: null, wrong: null, right: null, dirty: false };
  function paint() {
    st.dirty = false;
    cx.clearRect(0, 0, W, H);
    if (st.right) cx.drawImage(st.right, 0, 0, W, H);
    if (st.mode === 'trang' && st.plain) cx.drawImage(st.plain, 0, 0, W, H);   // nothing drawn on the steam yet
    else if (st.mode !== 'dung' && st.wrong) {
      tx.globalCompositeOperation = 'source-over'; tx.clearRect(0, 0, W, H); tx.drawImage(st.wrong, 0, 0, W, H);
      tx.globalCompositeOperation = 'destination-out'; tx.drawImage(mask, 0, 0, W, H);
      cx.drawImage(top, 0, 0, W, H);
    }
    tex.setSource(canvas);
  }
  app.on('prerender', () => { if (st.dirty) paint(); });    // many strokes, one texture upload per frame
  const img = (url) => new Promise((r) => { const im = new Image(); im.onload = () => r(im); im.onerror = () => { console.warn('missing page', url); r(null); }; im.src = url; });
  const ready = Promise.all([img(wrongUrl), img(rightUrl), bookEnt.__ready, plainUrl ? img(plainUrl) : null]).then(([a, b, , c]) => {
    st.plain = c;
    st.wrong = a; st.right = b;
    for (const rc of bookEnt.findByName('page')?.findComponents('render') || []) for (const mi of rc.meshInstances) {
      // unlit paper: the drawing keeps its painted colours in any light (night, dusk, held up to the camera)
      const pm = new pc.StandardMaterial();
      pm.useLighting = false; pm.useFog = false; pm.diffuse = new pc.Color(0, 0, 0); pm.emissive = new pc.Color(0.93, 0.92, 0.90); pm.emissiveMap = tex;
      pm.update(); mi.material = pm;
    }
    paint();
  });
  // page px -> point on the sculpted page, in the book's own space (the spread spans x ±0.228, y ±0.151)
  const local = (px, py) => { const x = -0.228 + (px - 28) / 583 * 0.456, y = 0.151 - (py - 20) / 387 * 0.302; return new pc.Vec3(x, y, flat !== null ? flat : 0.012 + 0.06 * Math.pow(Math.min(1, Math.abs(x) / 0.23), 0.7)); };
  const s = new pc.Vec3(), w = new pc.Vec3();
  const book = {
    ready, bookEnt, eraserEnt, local, wrongBox, previewCanvas: canvas,
    get mode() { return st.mode; },
    setMode(m) { st.mode = m; if (m !== 'dung') mk.clearRect(0, 0, W, H); paint(); },
    // rub from (x0, y0) to (x1, y1); the 3D eraser goes to the end point
    eraseLine(x0, y0, x1, y1, r = 44) {
      mk.strokeStyle = '#000'; mk.lineCap = 'round'; mk.lineWidth = r * 2; mk.beginPath(); mk.moveTo(x0, y0); mk.lineTo(x1 + 0.01, y1); mk.stroke(); st.dirty = true;
      if (!eraserEnt) return;
      bookEnt.getWorldTransform().transformPoint(local(x1, y1).add(new pc.Vec3(0, 0, 0.014)), w);
      eraserEnt.enabled = true; eraserEnt.setPosition(w);
      const wag = new pc.Quat().setFromEulerAngles(0, 0, 18 + Math.sin(performance.now() * 0.02) * 12);
      eraserEnt.setRotation(new pc.Quat().mul2(bookEnt.getRotation(), new pc.Quat().mul2(new pc.Quat().setFromEulerAngles(90, 0, 0), wag)));
    },
    eraseAt(px, py, r) { book.eraseLine(px, py, px, py, r); },
    erasedFraction() {
      const [bx, by, bw, bh] = wrongBox, d = mk.getImageData(bx * S, by * S, bw * S, bh * S).data; let n = 0, tot = 0;
      for (let i = 3; i < d.length; i += 4 * 37) { tot++; if (d[i] > 100) n++; }
      return n / Math.max(1, tot);
    },
    // CSS px on the canvas -> page px (nearest point of the page)
    pick(cam, sx, sy, maxPx = 60) {
      const wt = bookEnt.getWorldTransform(); let best = null, bd = 1e9;
      for (let py = 20; py <= 407; py += 9) for (let px = 28; px <= 611; px += 9) { wt.transformPoint(local(px, py), w); cam.worldToScreen(w, s); const d = (s.x - sx) ** 2 + (s.y - sy) ** 2; if (d < bd) { bd = d; best = [px, py]; } }
      return bd < maxPx * maxPx ? best : null;
    },
    screenRect(cam, box = [28, 20, 583, 387]) {
      const wt = bookEnt.getWorldTransform(), [bx, by, bw, bh] = box; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (const [px, py] of [[bx, by], [bx + bw, by], [bx + bw, by + bh], [bx, by + bh]]) { wt.transformPoint(local(px, py), w); cam.worldToScreen(w, s); x0 = Math.min(x0, s.x); y0 = Math.min(y0, s.y); x1 = Math.max(x1, s.x); y1 = Math.max(y1, s.y); }
      return { x0, y0, x1, y1 };
    },
    update() {},
  };
  return book;
}

// ───────────────────────── the erase step ─────────────────────────
// it: { hint, helpLabel, doneText, threshold }  onStart(): first rub or help pressed  onDone(): the right picture is there
export function openEraseStep({ app, book, actionZone, it = {}, gate, onStart, onDone }) {
  css();
  const shell = shellEl(), canvas = app.graphicsDevice.canvas, cam = app.root.findByName('MainCamera'), cc = cam.camera;
  const bookEnt = book.bookEnt, need = it.threshold ?? it.eraseThreshold ?? 0.6;
  const box = book.wrongBox;
  // panel
  const panel = document.createElement('div'); panel.className = 'pm-panel';
  const hint = document.createElement('span'); hint.textContent = it.hint || it.swipeHint || '💨 Vuốt ngón tay lau hơi nước nhé!';
  const bar = document.createElement('span'); bar.className = 'pm-bar'; const fill = document.createElement('b'); bar.append(fill);
  const help = document.createElement('button'); help.type = 'button'; help.textContent = it.helpLabel || '✨ Lau giúp bé';
  panel.append(hint, bar, help); actionZone.append(panel);
  const pad = document.createElement('div'); pad.className = 'pm-erase-pad';
  const hand = document.createElement('div'); hand.className = 'pm-hand'; hand.innerHTML = HAND;
  shell.append(pad, hand);
  // a soft shade behind the notebook, so the page stands out from the scene
  const shade = new pc.Entity('EraseShade');
  { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 6, 32, 32, 46); r.addColorStop(0, 'rgba(34,30,58,.30)'); r.addColorStop(1, 'rgba(24,22,46,.66)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64);
    const t = new pc.Texture(app.graphicsDevice, { width: 64, height: 64, format: pc.PIXELFORMAT_RGBA8, mipmaps: false, addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE }); t.setSource(c);
    const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(0.10, 0.09, 0.18); m.opacityMap = t; m.opacityMapChannel = 'a'; m.opacity = 0; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.update();
    shade.addComponent('render', { type: 'plane', material: m, castShadows: false, receiveShadows: false }); shade.__m = m; shade.__t = t; app.root.addChild(shade); }

  let k = 0, goal = 1, state = book.mode === 'dung' ? 'done' : 'rub', last = performance.now(), idleFrom = last + 500, closed = false;
  const ease = (t) => 1 - Math.pow(1 - t, 3);
  const P = new pc.Vec3(), Q = new pc.Quat(), tilt = new pc.Quat().setFromEulerAngles(-7, 0, 0), keepP = new pc.Vec3(), keepQ = new pc.Quat(), sm = new pc.Vec3();
  // where the notebook hangs in front of the camera: as large as fits between the panel and the subtitles
  function goalPose() {
    const r = canvas.getBoundingClientRect(), H = r.height, dock = document.querySelector('.subtitle-dock')?.getBoundingClientRect().top ?? r.bottom;
    const topY = panel.isConnected ? panel.getBoundingClientRect().bottom - r.top + 6 : 58, botY = dock - r.top - 8;
    const hPx = Math.max(120, botY - topY), wPx = r.width * 0.94, tan = Math.tan(cc.fov * Math.PI / 360);
    const ppm = Math.min(hPx / 0.40, wPx / 0.56), d = H / (2 * tan * ppm);         // px per metre at the notebook -> distance
    const lens = -cc.camera.projectionOffset.y * H / 2;                              // the subtitle fix may have moved the picture up
    const y = (H / 2 - (topY + botY) / 2 - lens) / ppm;
    const cp = cam.getPosition(), f = cam.forward, u = cam.up;
    P.set(cp.x + f.x * d + u.x * y, cp.y + f.y * d + u.y * y, cp.z + f.z * d + u.z * y); Q.mul2(cam.getRotation(), tilt);
    const D = d + 0.34, s2 = 2 * D * tan * 1.5; shade.setPosition(cp.x + f.x * D, cp.y + f.y * D, cp.z + f.z * D); shade.setRotation(cam.getRotation()); shade.rotateLocal(90, 0, 0); shade.setLocalScale(s2 * r.width / H, 1, s2);
  }
  // draw with the notebook in front of the child, then hand it back to whoever holds it: nothing else in the story notices
  let shown = false;
  function present() {
    if (shown) return; shown = true;
    keepP.copy(bookEnt.getPosition()); keepQ.copy(bookEnt.getRotation()); goalPose();
    const e = ease(k); sm.lerp(keepP, P, e); sm.y += Math.sin(Math.PI * e) * 0.12; bookEnt.setPosition(sm); bookEnt.setRotation(new pc.Quat().slerp(keepQ, Q, e));
  }
  function restore() { if (!shown) return; shown = false; bookEnt.setPosition(keepP); bookEnt.setRotation(keepQ); }
  const inFront = (fn) => { if (shown) return fn(); present(); const v = fn(); restore(); return v; };
  const handPath = (t) => { const row = t * 3.2, i = Math.floor(row), f = row - i; return [box[0] + 30 + (i % 2 ? 1 - f : f) * (box[2] - 60), box[1] + 55 + row / 3.2 * (box[3] - 110)]; };
  const toScreen = (px, py) => { bookEnt.getWorldTransform().transformPoint(book.local(px, py), sm); const o = new pc.Vec3(); cc.worldToScreen(sm, o); return [o.x, o.y]; };
  const place = (el, x, y) => { const c = canvas.getBoundingClientRect(), s = shell.getBoundingClientRect(); el.style.left = `${c.left - s.left + x}px`; el.style.top = `${c.top - s.top + y}px`; };
  let auto = null;
  function onPre() {
    const now = performance.now(), dt = Math.min(goal ? 0.1 : 0.5, (now - last) / 1000); last = now;
    k = Math.max(0, Math.min(1, k + (goal > k ? dt / 0.65 : -dt / 0.45))); if (Math.abs(goal - k) < 1e-3) k = goal;
    if (goal === 0 && k === 0) { dispose(); return; }
    present();
    shade.__m.opacity = ease(k); shade.__m.update();
    if (auto) { const t = Math.min(1, (now - auto.t0) / auto.ms), q = handPathFull(t); rubTo(q[0], q[1], (it.rub || 46) + 8); if (t >= 1) { auto = null; finish(); } }
    if (goal === 1) {
      const r = book.screenRect(cc); place(pad, r.x0 - 14, r.y0 - 14); pad.style.width = `${r.x1 - r.x0 + 28}px`; pad.style.height = `${r.y1 - r.y0 + 28}px`;
      const show = state === 'rub' && !down && !auto && k > 0.95 && now > idleFrom; hand.classList.toggle('on', show);
      if (show) { const t = ((now - idleFrom) % 2900) / 2300, [x, y] = toScreen(...handPath(Math.min(0.999, t))); place(hand, x - 18, y - 3); if (t > 1) hand.classList.remove('on'); }
    }
  }
  const onPost = () => restore();
  app.on('prerender', onPre); app.on('postrender', onPost);
  const handPathFull = (t) => { const rows = 6, row = Math.min(rows - 1e-6, t * rows), i = Math.floor(row), f = row - i; return [box[0] + 8 + (i % 2 ? 1 - f : f) * (box[2] - 16), box[1] + 20 + row / rows * (box[3] - 20)]; };

  let down = false, prev = null, started = false, crumbs = 0;
  const start = () => { if (started) return; started = true; onStart?.(); };
  function rubTo(px, py, r = it.rub || 46) { const q = prev || [px, py]; inFront(() => book.eraseLine(q[0], q[1], px, py, r)); prev = [px, py]; const f = Math.min(1, book.erasedFraction() / need); fill.style.width = `${Math.round(f * 100)}%`; return f; }
  function crumb(x, y) {
    if (crumbs > 12) return; crumbs++; const c = document.createElement('i'); c.className = 'pm-crumb'; place(c, x, y); shell.append(c);
    c.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${Math.random() * 60 - 30}px, ${36 + Math.random() * 40}px) rotate(200deg)`, opacity: 0 }], { duration: 620, easing: 'ease-in' }).onfinish = () => { c.remove(); crumbs--; };
  }
  const rub = (e) => {
    if (!down || state !== 'rub' || auto) return;
    const c = canvas.getBoundingClientRect(), x = e.clientX - c.left, y = e.clientY - c.top, h = inFront(() => book.pick(cc, x, y));
    if (!h) { prev = null; return; }
    if (rubTo(h[0], h[1]) >= 1) finish(); else if (Math.random() < 0.3) crumb(x, y);
  };
  pad.addEventListener('pointerdown', (e) => { e.stopPropagation(); if (state !== 'rub') return; down = true; prev = null; try { pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } hand.classList.remove('on'); start(); rub(e); });
  pad.addEventListener('pointermove', (e) => { e.stopPropagation(); for (const q of (e.getCoalescedEvents?.() || []).slice(-6).concat(e)) rub(q); });
  const up = (e) => { if (state === 'rub') e.stopPropagation(); down = false; prev = null; idleFrom = performance.now() + 2600; if (book.eraserEnt && !auto) book.eraserEnt.enabled = false; };
  pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
  help.addEventListener('click', () => { if (state !== 'rub' || auto) return; help.disabled = true; hand.classList.remove('on'); start(); prev = null; auto = { t0: performance.now() + 300, ms: it.helpMs || 2400 }; });
  gate?.setNudge(() => { wiggle(panel); idleFrom = performance.now(); });

  function sparkle() {
    const r = inFront(() => book.screenRect(cc, box));
    for (let i = 0; i < 9; i++) { const s = document.createElement('span'); s.className = 'pm-spark'; s.textContent = i % 3 ? '⭐' : '✨'; place(s, r.x0 + (r.x1 - r.x0) * Math.random(), r.y0 + (r.y1 - r.y0) * Math.random()); shell.append(s); s.animate([{ transform: 'scale(0)', opacity: 0 }, { transform: 'translateY(-14px) scale(1.15)', opacity: 1, offset: 0.4 }, { transform: 'translateY(-48px) scale(.5)', opacity: 0 }], { duration: 900 + i * 90, easing: 'ease-out' }).onfinish = () => s.remove(); }
  }
  function showDone() { hint.textContent = it.doneText || '🎉 Kính sáng rồi! Chạm màn hình để tiếp tục'; panel.classList.add('done'); bar.remove(); help.remove(); hand.remove(); pad.remove(); }
  function finish() {
    if (state !== 'rub') return; state = 'done'; down = false; auto = null;
    if (book.eraserEnt) book.eraserEnt.enabled = false;
    // whatever is left of the wrong picture fades away in a few quick wipes
    const t0 = performance.now(); const wipe = () => { if (closed) return; const t = Math.min(1, (performance.now() - t0) / 420); for (let y = 0; y < 440; y += 60) inFront(() => book.eraseLine(20, y, 20 + t * 600, y, 40)); if (book.eraserEnt) book.eraserEnt.enabled = false; if (t < 1) requestAnimationFrame(wipe); else { book.setMode('dung'); onDone?.(); sparkle(); showDone(); gate?.done(); } }; wipe();
  }
  if (state === 'done') { showDone(); gate?.done(); }

  // the beat changed (next line or back): the notebook flies home
  function close() { if (closed) return; closed = true; goal = 0; hand.remove(); pad.remove(); if (state === 'rub' && book.eraserEnt) book.eraserEnt.enabled = false; }
  const watch = setInterval(() => { if (!panel.isConnected) { clearInterval(watch); close(); } }, 60);
  function dispose() { app.off('prerender', onPre); app.off('postrender', onPost); shade.render.meshInstances = []; shade.destroy(); shade.__t.destroy(); shade.__m.destroy(); }
  window.__eraseStep = { get state() { return state; }, get k() { return k; }, finish };
  return { close };
}
