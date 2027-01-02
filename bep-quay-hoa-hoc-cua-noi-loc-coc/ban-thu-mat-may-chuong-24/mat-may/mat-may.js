// "Bản mát máy": the same story with less drawing work, so a phone stays cooler. Everything here is off unless the address asks for it.
//   ?mat=1        everything together
//   ?nhip=30      frame rate while nothing on screen really moves (someone talks, the child reads); full rate the moment anything moves or is touched
//   ?net=1.5      sharpness of the 3D picture: canvas dots per CSS dot (the kit uses up to 2); words and buttons are HTML and stay sharp
//   ?co=0.5       share of the grass tufts that is kept behind the path; the ones left are a little wider, so the lawn stays full; none of the flowers go
//   ?va=1         puts back the grass that is missing in the outer zones, and skips the strips outside the picture
//   ?nhan=1       small label: which build this is, pictures drawn per second, minutes running
//   ?chay=1       plays by itself, round and round (for a long, equal run of two builds)
const Q = new URLSearchParams(location.search), all = Q.get('mat') === '1', num = (k, d) => (Q.has(k) ? Number(Q.get(k)) || 0 : all ? d : 0);
export const MAT = { nhip: num('nhip', 30), net: num('net', 1.5), co: num('co', 0.5), va: num('va', 1) };   // va: the lawn is drawn strip by strip where the camera looks. Without it the grass is missing in every zone away from the middle, and in the middle all of it is drawn
export const matOn = () => MAT.nhip > 0 || MAT.net > 0 || MAT.co > 0;

let fullUntil = 0;
export const bump = (ms = 700) => { const t = performance.now() + ms; if (t > fullUntil) fullUntil = t; };

export function installMat(app) {
  const G = window.__mat = { ...MAT, bump, ticks: 0, drawn: 0, calm: 0, full: 0, why: {} };
  if (MAT.net) {   // the kit's own resize code reads maxPixelRatio, so this holds after turning the phone too
    app.graphicsDevice.maxPixelRatio = Math.min(window.devicePixelRatio || 2, MAT.net);
    const vv = window.visualViewport; app.resizeCanvas(Math.round(vv ? vv.width : innerWidth), Math.round(vv ? vv.height : innerHeight));
  }
  if (MAT.nhip) governor(app, G); else app.on('framerender', () => { G.ticks++; if (app.autoRender || app.renderNextFrame) G.drawn++; });
  if (Q.has('nhan')) label(app, G);
  if (Q.has('chay')) autoplay();
  return G;
}

// The story itself (update) still runs at every screen refresh with real time, so nothing changes speed; only drawing is skipped.
// A frame therefore always shows where things are right now: changing between the two rates can't make anything jump.
function governor(app, G) {
  let on = true, last = 0, lastFull = true, cam = null, px = 0, py = 0, pz = 0, qx = 0, qy = 0, qz = 0, fov = 0, tPrev = 0;
  Object.defineProperty(app, 'autoRender', { configurable: true, get: () => false, set: (v) => { on = Boolean(v); } });   // the test tools switch drawing off this way
  const touch = (e) => { if (e.type !== 'pointermove' || e.buttons || e.pointerType === 'touch') bump(700); };
  for (const t of ['pointerdown', 'pointermove', 'pointerup', 'pointercancel']) window.addEventListener(t, touch, { capture: true, passive: true });
  window.addEventListener('click', (e) => { if (e.target?.closest?.('button')) bump(4000); }, true);     // "Giúp bé" and friends play a few seconds by themselves
  window.addEventListener('resize', () => bump(1000)); document.addEventListener('visibilitychange', () => bump(1000));
  const began = performance.now();
  function moving(now) {
    const S = window.__story, w = S?.world; if (!S || !w?.allReady || now - began < 4000) return 'mo';
    if (now < fullUntil) return 'lenh';
    if (w.traveling) return 'luot'; if (w.busy) return 'do';
    const E = window.__eraseStep; if (E && E.k > 0.001 && E.k < 0.999) return 'tay';
    const s = performance.now() * 0.001; for (const a of Object.values(S.cast.actors)) if (a.wrap?.enabled !== false && (a.waypoints?.length || s < a.jumpUntil)) return 'chay';
    return '';
  }
  function camMoves(dt) {   // any camera move at all: gliding, coming nearer, easing back after a swipe
    cam ||= app.root.findByName('MainCamera'); if (!cam) return false;
    const p = cam.getPosition(), q = cam.getRotation(), f = cam.camera.fov, k = 1 / Math.max(0.004, dt);
    const v = Math.hypot(p.x - px, p.y - py, p.z - pz) * k, r = Math.hypot(q.x - qx, q.y - qy, q.z - qz) * k * 114.6, z = Math.abs(f - fov) * k;
    px = p.x; py = p.y; pz = p.z; qx = q.x; qy = q.y; qz = q.z; fov = f; return v > 0.015 || r > 0.25 || z > 0.12;
  }
  app.on('framerender', () => {   // after every update, just before the engine decides whether to draw
    const now = performance.now(), dt = (now - tPrev) / 1000; tPrev = now; G.ticks++;
    const why = camMoves(dt) ? 'may' : moving(now); if (why && why !== 'lenh') bump(250);           // the soft end of a move is still drawn at the full rate
    const full = Boolean(why), gap = full ? 1000 / 60 : 1000 / MAT.nhip, due = now - last >= gap - 5;   // 5 ms: a refresh that comes a little early still counts
    if (full) { G.full++; G.why[why] = (G.why[why] || 0) + 1; } else G.calm++;
    lastFull = full; G.now = full ? 60 : MAT.nhip;
    if (on && due) app.renderNextFrame = true;
    app.__noDraw = !app.renderNextFrame; if (app.renderNextFrame) { G.drawn++; last = now; G.onDraw?.(now, full, why); }
  });
}

function label(app, G) {
  const e = document.createElement('div'); e.id = 'mat-nhan'; e.setAttribute('aria-hidden', 'true');
  e.style.cssText = `position:absolute;right:max(12px,env(safe-area-inset-right));top:calc(${innerHeight > innerWidth ? 60 : 12}px + env(safe-area-inset-top));z-index:60;pointer-events:none;white-space:nowrap;font:700 14px/1.3 system-ui,sans-serif;padding:3px 12px;border-radius:99px;color:#fff;background:${matOn() ? '#0b6b78' : '#8a3b12'}`;
  document.getElementById('app-shell').append(e);
  const name = matOn() ? 'Bản mát máy' : 'Bản hiện tại', dev = app.graphicsDevice; let d0 = 0, base = 0, sec = 0, tick = performance.now();
  setInterval(() => {
    const now = performance.now(), dt = now - tick; tick = now; if (document.hidden || !window.__story) { d0 = G.drawn; if (!sec) base = d0; return; }
    if (dt < 2500) sec += dt / 1000; const fps = Math.round((G.drawn - d0) * 1000 / dt); d0 = G.drawn; const s = Math.floor(sec);
    e.textContent = `${name} · ${fps} hình/giây · ${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    if (window.parent !== window && s % 5 === 0) window.parent.postMessage({ source: 'bephoahoc', type: 'do', ban: matOn() ? 'mat' : 'cu', giay: s, hinh: G.drawn - base, gpu: dev.isWebGPU ? 'WebGPU' : 'WebGL2' }, '*');
  }, 1000);
}

// one line after another like a child tapping, 7 s each; activities are finished by the story itself; after the last line it starts again
function autoplay() {
  let next = performance.now() + 9000, lock = null;
  window.addEventListener('pointerdown', () => { next = performance.now() + 7000; ask(); }, true);
  const ask = () => { if (!lock && navigator.wakeLock) navigator.wakeLock.request('screen').then((l) => { lock = l; l.addEventListener('release', () => { lock = null; }); }).catch(() => {}); };
  ask(); document.addEventListener('visibilitychange', () => { if (!document.hidden) ask(); });
  setInterval(() => {
    const S = window.__story, now = performance.now(); if (!S?.world?.allReady || document.hidden || now < next) return;
    if (S.world.traveling) { next = now + 1500; return; }
    next = now + 7000; let s = S.getSceneIdx(), b = S.getBeatIdx() + 1; if (b >= S.script.scenes[s].beats.length) { s++; b = 0; }
    if (s >= S.script.scenes.length) S.replay(); else S.step(s, b);
  }, 250);
}

// thinner grass: which tufts stay is spread evenly over the lawn. The front row, big and close to the eye, loses only a quarter; far tufts are a few dots high, so most can go
let gi = 0;
export function thinGrass(z) { if (!MAT.co) return 1; const keep = z > 1.4 ? (1 + MAT.co) / 2 : z < -7 ? MAT.co * 0.7 : MAT.co; gi = (gi + 0.6180339887) % 1; return gi < keep ? Math.min(1.6, Math.pow(1 / keep, 0.55)) : 0; }
