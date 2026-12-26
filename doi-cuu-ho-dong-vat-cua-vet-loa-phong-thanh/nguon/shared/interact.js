// The things a child does by hand, all on the real 3D objects. Every one has a "✨ Giúp bé" button and never blocks the story.
//   action_btn  press → do[] → doneText                       tap      touch the ringed object(s) N times
//   drag        carry real pieces to their place               slider   pull a slider, parts move with it
//   spin        turn the finger round and round (stir, spin)   hold     press, let go inside the green window
//   swipe       rub / crank over an object              erase    wipe the wrong headline off the news board: the checked news shows underneath
//   soi         slide a round lens over the scene until every hidden spot is found      tin   strike the wrong part of a headline, then choose the right words
//   pick        choose between 2–3 buttons (with a kind hint)
import { ease } from './stage.js';
import { say } from './tts.js';
import { openEraseStep } from '../engine/book-steps.js?v=2';
const TAP = 'Chạm màn hình để tiếp tục';
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };

export function attachInteractive(api) {
  const { script, world, cast, run, later, app, DRIVE, actions } = api, shell = document.getElementById('app-shell');
  const cam = () => app.root.findByName('MainCamera').camera, canvas = app.graphicsDevice.canvas;
  const scr = (p) => { const s = new pc.Vec3(); cam().worldToScreen(new pc.Vec3(p[0], p[1], p[2]), s); return [s.x, s.y, s.z]; };
  const beatKey = () => `${window.__story?.getSceneIdx?.()}_${window.__story?.getBeatIdx?.()}`;
  function whenArrived(fn) { const key = beatKey(), tick = () => { if (beatKey() !== key) return; if (world.camera.traveling) { setTimeout(tick, 120); return; } fn(); }; setTimeout(tick, 60); }
  const driver = (list = []) => { const fs = list.map(([op, ref, to, from, x]) => DRIVE[op](ref, to, from, x)); const d = (k) => fs.forEach((f) => f(k)); if (list.length) window.__drive = d; return d; };

  // common frame: a panel at the top (hint, optional extra control, help button), pads over objects, one finish()
  function frame(ctx, beat, it, { help = true, extra } = {}) {
    const panel = el('div', 'sort-panel kb-panel'), hint = el('span', 'sort-prompt', it.hint || ''); panel.append(hint); if (extra) panel.append(extra);
    const cleaners = [], F = { panel, hint, done: false, pads: [], addClean: (f) => cleaners.push(f) };
    const btn = help ? el('button', 'kb-help', '✨ Giúp bé') : null; if (btn) { btn.type = 'button'; panel.append(btn); btn.addEventListener('click', () => { if (F.done) return; btn.disabled = true; F.help?.(); }); }
    ctx.actionZone.append(panel); const clean = () => { clearInterval(watch); cleaners.splice(0).forEach((f) => f()); F.pads.forEach((p) => p.remove()); F.pads.length = 0; }, watch = setInterval(() => { if (!panel.isConnected) { clean(); if (api.pending === F) api.setPending(null); } }, 150);
    F.beat = beat; F.nudge = () => { panel.classList.remove('kb-wiggle'); void panel.offsetWidth; panel.classList.add('kb-wiggle'); };
    F.finish = () => { if (F.done) return; F.done = true; it.__done = true; api.setPending(null); api.gate.done(); cleaners.splice(0).forEach((f) => f()); F.pads.forEach((p) => p.remove()); F.pads.length = 0; for (const c of it.onDone || []) run(c); hint.textContent = `${it.doneText || '✅ Xong rồi!'} ${TAP}`; hint.classList.add('kb-done'); extra?.remove(); btn?.remove(); panel.querySelector('.kb-bar')?.remove(); say({ id: `${beat.id}-xong`, voice: 'ke', text: it.doneSay }, 0); };
    // a round touch target that follows a 3D point on screen
    F.pad = (where, { size = 74, ring = true, cls = '' } = {}) => {
      const p = el('div', `pm-erase-pad kb-pad ${ring ? 'kb-ring' : ''} ${cls}`); p.style.width = p.style.height = `${size}px`; shell.append(p); F.pads.push(p);
      const at = typeof where === 'function' ? where : () => world.pos(where);
      const tick = () => { if (!p.isConnected) return; const w = at(); if (w) { const [x, y] = scr(w), c = canvas.getBoundingClientRect(), s = shell.getBoundingClientRect(); p.style.transform = `translate(${x + c.left - s.left - size / 2}px, ${y + c.top - s.top - size / 2}px)`; } requestAnimationFrame(tick); }; tick(); return p;
    };
    api.setPending(F); api.gate.setNudge(F.nudge); return F;
  }
  const stopEv = (e) => { e.stopPropagation(); };

  const R = {
    tap(ctx, b, it) {
      const F = frame(ctx, b, it), targets = it.targets.map((t) => ({ times: 1, ...t, n: 0 }));
      const hit = (t) => { if (t.over) return; t.n++; for (const c of t.each || []) run(c); if (it.drive) it.__drv(++it.__c / total); if (t.n >= t.times) { t.over = true; t.pad?.remove(); for (const c of t.do || []) run(c); if (targets.every((q) => q.over)) later(it.settleMs ?? 700, F.finish); else if (it.seq) arm(); } };
      const total = targets.reduce((n, t) => n + t.times, 0); it.__c = 0; it.__drv = driver(it.drive);
      const arm = () => { for (const t of targets) { if (t.over || t.pad) continue; t.pad = F.pad(t.at, { size: t.size || 78 }); t.pad.addEventListener('pointerdown', (e) => { stopEv(e); hit(t); }); t.pad.addEventListener('pointerup', stopEv); if (it.seq) break; } }; arm();
      F.help = () => { let k = 0; for (const t of targets) for (let i = t.n; i < t.times; i++) later(k++ * 420, () => hit(t)); };
    },
    drag(ctx, b, it) {
      const F = frame(ctx, b, it), items = it.items.map((q) => ({ ...q, ent: world.props[q.prop] })); let left = items.length;
      const seat = (q, ms = 420) => { if (q.over) return; q.over = true; q.pad?.remove(); q.goal?.remove(); run(['put', q.prop, q.to, q.rot, ms, 0.1]); later(ms, () => { for (const c of q.do || []) run(c); if (--left <= 0) later(it.settleMs ?? 500, F.finish); else if (it.seq) arm(); }); };
      const c = cam(), ray = (sx, sy, dist) => { const o = c.entity.getPosition(), far = c.screenToWorld(sx, sy, 10), d = far.sub(o).normalize(), f = c.entity.forward; const t = dist / Math.max(.05, d.dot(f)); return [o.x + d.x * t, o.y + d.y * t, o.z + d.z * t]; };
      const depth = (p) => { const o = c.entity.getPosition(), f = c.entity.forward; return (p[0] - o.x) * f.x + (p[1] - o.y) * f.y + (p[2] - o.z) * f.z; };
      const bind = (q) => {
        const home = q.ent.getPosition().clone(), g = world.pos(q.to), lift = q.grab || [0, 0, 0];
        q.goal = F.pad(() => [g[0] + lift[0], g[1] + lift[1], g[2] + lift[2]], { size: q.goalSize || 64, cls: 'kb-goal' }); q.goal.style.pointerEvents = 'none';
        q.pad = F.pad(() => { const p = q.ent.getPosition(); return [p.x + lift[0], p.y + lift[1], p.z + lift[2]]; }, { size: q.size || 84 }); let on = false, moved = 0, sx = 0, sy = 0;
        const at = (e) => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
        q.pad.addEventListener('pointerdown', (e) => { stopEv(e); on = true; moved = 0; [sx, sy] = at(e); q.ent.__anim = null; try { q.pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } q.pad.classList.add('kb-hold'); for (const x of q.pick || []) run(x); });
        q.pad.addEventListener('pointermove', (e) => { if (!on || q.over) return; stopEv(e); const [x, y] = at(e); moved = Math.max(moved, Math.hypot(x - sx, y - sy)); const [gx, gy] = scr(g), [hx, hy] = scr([home.x, home.y, home.z]), k = Math.max(0, Math.min(1, 1 - Math.hypot(x - gx, y - gy) / Math.max(30, Math.hypot(hx - gx, hy - gy)))); const p = ray(x, y, depth([home.x, home.y, home.z]) * (1 - k) + depth(g) * k); q.ent.setPosition(p[0] - lift[0], p[1] - lift[1], p[2] - lift[2]); if (Math.hypot(x - gx, y - gy - 0) < (q.snap || 46)) { on = false; seat(q, 240); } });
        const up = (e) => { stopEv(e); if (!on || q.over) return; on = false; q.pad.classList.remove('kb-hold'); if (moved < 9) seat(q, 650); else run(['put', q.prop, [home.x, home.y, home.z], q.rot0 || world.P.rec[q.prop].home.rot, 380, 0.05]); };
        q.pad.addEventListener('pointerup', up); q.pad.addEventListener('pointercancel', up);
      };
      const arm = () => { for (const q of items) { if (q.over || q.pad) continue; bind(q); if (it.seq) break; } }; arm();
      F.help = () => items.filter((q) => !q.over).forEach((q, k) => later(k * 700, () => seat(q, 650)));
    },
    slider(ctx, b, it) {
      const inp = el('input', 'kb-range'); inp.type = 'range'; inp.min = '0'; inp.max = '100'; inp.value = '0'; inp.setAttribute('aria-label', it.hint || ''); const ex = el('span', 'kb-row'); ex.append(it.from || '', inp, it.to || '');
      const F = frame(ctx, b, it, { extra: ex }), drv = driver(it.drive), goal = it.goal ?? 0.95; drv(0); let stage = 0;
      const set = () => { const k = Number(inp.value) / 100; drv(k); for (const s of it.steps || []) if (k >= s.at && stage < s.at) { stage = s.at; for (const c of s.do || []) run(c); if (s.hint) F.hint.textContent = s.hint; } if (k >= goal && !F.done) { drv(1); F.finish(); } }; inp.addEventListener('input', set);
      F.help = () => world.tween(1500, (k) => { if (F.done && k < 1) return; inp.value = String(Math.round(ease(k) * 100)); set(); });
    },
    swipe(ctx, b, it) {
      const F = frame(ctx, b, it), drv = driver(it.drive), bar = el('i', 'kb-bar'), fill = el('b'); bar.append(fill); F.panel.insertBefore(bar, F.hint.nextSibling); drv(0);
      let k = 0, on = false, lx = 0, ly = 0, lastDuring = 0; const need = it.need || 900, pad = F.pad(it.at, { size: it.size || 150, cls: 'kb-swipe' });
      const add = (d) => { if (F.done) return; k = Math.min(1, k + d); drv(k); fill.style.width = `${k * 100}%`; if (it.during && performance.now() - lastDuring > (it.duringMs || 260)) { lastDuring = performance.now(); for (const c of it.during) run(c); } for (const s of it.steps || []) if (k >= s.at && !s.__hit) { s.__hit = true; for (const c of s.do || []) run(c); if (s.hint) F.hint.textContent = s.hint; } if (k >= 1) F.finish(); }; for (const s of it.steps || []) s.__hit = false;
      pad.addEventListener('pointerdown', (e) => { stopEv(e); on = true; lx = e.clientX; ly = e.clientY; try { pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } });
      pad.addEventListener('pointermove', (e) => { if (!on) return; stopEv(e); add(Math.min(80, Math.hypot(e.clientX - lx, e.clientY - ly)) / need); lx = e.clientX; ly = e.clientY; }); const up = (e) => { stopEv(e); on = false; }; pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
      F.help = () => { let p = 0; world.tween(it.helpMs || 1900, (q) => { add((q - p) * (1 - 0) + 0.0005); p = q; }); };
    },
    // stir / spin: the finger goes round the object; `turns` full circles fill the bar. drive/during/steps as in swipe
    spin(ctx, b, it) {
      const F = frame(ctx, b, it), drv = driver(it.drive), bar = el('i', 'kb-bar'), fill = el('b'); bar.append(fill); F.panel.insertBefore(bar, F.hint.nextSibling); drv(0);
      let k = 0, on = false, last = null, lastDuring = 0; const need = (it.turns || 3) * Math.PI * 2, pad = F.pad(it.at, { size: it.size || 190, cls: 'kb-swipe kb-spin' }); for (const s of it.steps || []) s.__hit = false;
      const add = (d) => { if (F.done) return; k = Math.min(1, k + d); drv(k); fill.style.width = `${k * 100}%`; if (it.during && performance.now() - lastDuring > (it.duringMs || 260)) { lastDuring = performance.now(); for (const c of it.during) run(c); } for (const s of it.steps || []) if (k >= s.at && !s.__hit) { s.__hit = true; for (const c of s.do || []) run(c); if (s.hint) F.hint.textContent = s.hint; } if (k >= 1) F.finish(); };
      const ang = (e) => { const r = pad.getBoundingClientRect(); return Math.atan2(e.clientY - r.top - r.height / 2, e.clientX - r.left - r.width / 2); };
      pad.addEventListener('pointerdown', (e) => { stopEv(e); on = true; last = ang(e); try { pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } });
      pad.addEventListener('pointermove', (e) => { if (!on) return; stopEv(e); const a = ang(e); let d = a - last; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; last = a; add(Math.min(.9, Math.abs(d)) / need); }); const up = (e) => { stopEv(e); on = false; }; pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
      F.help = () => { let p = 0; world.tween(it.helpMs || 1900, (q) => { add(q - p + .0005); p = q; }); };
    },
    // hold: press and hold, the bar runs; let go inside the green window [a, b] (0..1). Too early or too late: `early` / `late` words, it runs back and the child tries again
    hold(ctx, b, it) {
      const btn = el('button', 'kb-holdbtn', it.label || '👇 Giữ'), bar = el('i', 'kb-bar kb-wide'), fill = el('b'), [w0, w1] = it.window || [.55, .8], win = el('u'); btn.type = 'button'; win.style.left = `${w0 * 100}%`; win.style.width = `${(w1 - w0) * 100}%`; bar.append(win, fill); const ex = el('span', 'kb-row'); ex.append(bar, btn);
      const F = frame(ctx, b, it, { extra: ex }), drv = driver(it.drive), ms = it.ms || 3200; let k = 0, on = false, auto = false, t0 = 0, raf = 0, lastDuring = 0; drv(0); for (const s of it.steps || []) s.__hit = false;
      const show = () => { fill.style.width = `${k * 100}%`; bar.classList.toggle('kb-ok', k >= w0 && k <= w1); };
      const ok = () => { on = false; cancelAnimationFrame(raf); F.finish(); };
      const tick = (t) => { if (F.done) return; const d = Math.min(80, t - t0); t0 = t;
        if (on || auto) { k = Math.min(1, k + d / ms); if (it.during && t - lastDuring > (it.duringMs || 260)) { lastDuring = t; for (const c of it.during) run(c); } for (const s of it.steps || []) if (k >= s.at && !s.__hit) { s.__hit = true; for (const c of s.do || []) run(c); } if (auto && k >= (w0 + w1) / 2) { drv(k); show(); ok(); return; } } else k = Math.max(0, k - d / 900);
        drv(k); show(); if (on || auto || k > 0) raf = requestAnimationFrame(tick); };
      const start = () => { cancelAnimationFrame(raf); t0 = performance.now(); raf = requestAnimationFrame(tick); };
      btn.addEventListener('pointerdown', (e) => { stopEv(e); if (F.done || auto) return; on = true; try { btn.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } start(); });
      const up = (e) => { stopEv(e); if (!on || F.done) return; on = false; if (k >= w0 && k <= w1) return ok(); F.hint.textContent = k < w0 ? it.early || '🙂 Chưa tới vạch xanh, giữ lâu thêm chút nhé!' : it.late || '😮 Quá vạch xanh rồi, thử lại nhé!'; for (const c of (k < w0 ? it.earlyDo : it.lateDo) || []) run(c); for (const s of it.steps || []) s.__hit = false; start(); };
      btn.addEventListener('pointerup', up); btn.addEventListener('pointercancel', up); btn.addEventListener('contextmenu', (e) => e.preventDefault());
      F.help = () => { auto = true; start(); };
    },
    erase(ctx, b, it) {   // the news board flies up large in front of the child (engine/book-steps.js)
      openEraseStep({ app, book: world.book, actionZone: ctx.actionZone, gate: api.gate, it: { hint: it.hint || '🧽 Vuốt ngón tay lau tin sai trên bảng nhé!', helpLabel: '✨ Lau giúp bé', doneText: `${it.doneText || '🎉 Bảng sạch rồi!'} ${TAP}`, threshold: it.threshold || 0.55, rub: 62 },
        onDone: () => { it.__done = true; run(['kinh', 'ro']); run(['fx', 'kinh']); for (const c of it.onDone || []) run(c); say({ id: `${b.id}-xong`, voice: 'ke', text: it.doneSay }, 0); } });
    },
    // a round lens the child slides over the model; a spot shows itself when the lens comes over it.  targets: [{at, label, do, size?}], from?: place where the lens starts
    soi(ctx, b, it) {
      const F = frame(ctx, b, it), R0 = it.lens || 104, lens = el('div', 'kb-lens pm-erase-pad'), left = new Set(it.targets); let at = null, on = false, raf = 0; lens.style.width = lens.style.height = `${R0}px`; lens.append(el('i')); shell.append(lens); F.addClean(() => { cancelAnimationFrame(raf); lens.classList.add('kb-off'); setTimeout(() => lens.remove(), 400); setTimeout(() => tags.forEach((t) => t.remove()), it.keep || 1600); });
      const rect = () => { const c = canvas.getBoundingClientRect(), s = shell.getBoundingClientRect(); return [c.left - s.left, c.top - s.top, c.width, c.height, s]; }, tags = [], count = el('b', 'kb-count', `0/${it.targets.length}`); F.panel.insertBefore(count, F.hint.nextSibling);
      const where = (t) => { const w = world.pos(t.at); if (!w) return null; const [x, y] = scr(w), [cx, cy] = rect(); return [x + cx, y + cy]; };
      const place = () => { lens.style.transform = `translate(${at[0] - R0 / 2}px, ${at[1] - R0 / 2}px)`; };
      const found = (t) => { if (!left.has(t)) return; left.delete(t); const p = F.pad(t.at, { size: t.size || 46, cls: 'kb-found' }); p.style.pointerEvents = 'none'; if (t.label) { const g = el('div', 'kb-tag', t.label), q = where(t) || at, [, , W] = rect(); g.style.left = `${Math.max(70, Math.min(W - 70, q[0]))}px`; g.style.top = `${Math.max(74, q[1] - (t.size || 46) / 2 - 30)}px`; shell.append(g); const hit = () => { const r = g.getBoundingClientRect(); return tags.some((o) => { const q = o.getBoundingClientRect(); return r.left < q.right + 4 && r.right > q.left - 4 && r.top < q.bottom + 3 && r.bottom > q.top - 3; }); }; for (let i = 0; i < 6 && hit(); i++) g.style.top = `${parseFloat(g.style.top) + (i < 3 ? 32 : -32 * (i + 1))}px`; tags.push(g); } count.textContent = `${it.targets.length - left.size}/${it.targets.length}`; for (const c of t.do || []) run(c); run(['fx', t.at]); if (!left.size) later(it.settleMs ?? 900, F.finish); };
      const look = () => { for (const t of [...left]) { const q = where(t); if (q && Math.hypot(q[0] - at[0], q[1] - at[1]) < (t.near || R0 * .34)) found(t); } };
      const s0 = it.from ? where({ at: it.from }) : null, [, , W0, H0] = rect(); at = s0 || [W0 * .2, H0 * .55]; place();
      const go = (e) => { const s = shell.getBoundingClientRect(); at = [e.clientX - s.left, e.clientY - s.top]; place(); look(); };
      lens.addEventListener('pointerdown', (e) => { stopEv(e); on = true; lens.classList.add('on'); try { lens.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } });
      lens.addEventListener('pointermove', (e) => { if (!on || F.done) return; stopEv(e); go(e); }); const up = (e) => { stopEv(e); on = false; }; lens.addEventListener('pointerup', up); lens.addEventListener('pointercancel', up);
      F.help = () => { lens.classList.add('on'); let list = [...left]; const next = () => { if (F.done || !list.length) return; const t = list.shift(), q = where(t); if (!q) { found(t); next(); return; } const a = [...at]; world.tween(650, (k) => { if (F.done) return; const e = ease(k); at = [a[0] + (q[0] - a[0]) * e, a[1] + (q[1] - a[1]) * e]; place(); }, () => { look(); found(t); setTimeout(next, 420); }); }; next(); };
    },
    // the headline on the board: words[] with one wrong part; the child taps it, it is struck out, then the right words are chosen
    tin(ctx, b, it) {
      const row = el('span', 'sort-btn-row kb-tin'), F = frame(ctx, b, it, { extra: row }); let step = 0; F.addClean(() => {});
      const mk = (t, cls, fn) => { const x = el('button', `sort-btn kb-opt ${cls}`, t); x.type = 'button'; row.append(x); x.addEventListener('click', () => { if (!F.done) fn(x); }); return x; };
      const choose = () => { step = 1; row.replaceChildren(); F.hint.textContent = it.hint2 || '🖍️ Thay bằng chữ nào mới đúng?'; it.options.forEach((o, i) => mk(o, '', (x) => { if (i === it.answer) { it.doneText ||= `📰 ${it.words.map((w, j) => (j === it.wrongPart ? o : w)).join(' ')}!`; F.finish(); } else { x.disabled = true; F.hint.textContent = it.wrong || '🤔 Nhớ lại điều mình vừa thấy nhé!'; say({ id: `${b.id}-goi-y`, voice: 'ke', text: it.wrong }, 0); } })); };
      it.words.forEach((w, i) => mk(w, 'kb-word', (x) => { if (step) return; if (i === it.wrongPart) { x.classList.add('kb-strike'); step = .5; later(650, choose); } else { x.classList.add('kb-right'); F.hint.textContent = '✅ Chữ này đúng rồi, tìm chữ sai nhé!'; } }));
      F.help = () => { const w = row.children[it.wrongPart]; if (!step) { w.classList.add('kb-strike'); step = .5; } later(700, () => { if (step < 1) choose(); later(700, () => row.children[it.answer]?.click()); }); };
    },
    pick(ctx, b, it) {
      const row = el('span', 'sort-btn-row'), F = frame(ctx, b, it, { help: false, extra: row });
      it.options.forEach((o, i) => { const x = el('button', 'sort-btn kb-opt', o); x.type = 'button'; row.append(x); x.addEventListener('click', () => { if (F.done) return; if (it.answer === undefined || i === it.answer) F.finish(); else { x.disabled = true; F.hint.textContent = it.wrong || '🤔 Thử chọn lại nhé!'; say({ id: `${b.id}-goi-y`, voice: 'ke', text: it.wrong }, 0); } }); });
    },
    button(ctx, b, it) {
      const x = el('button', 'action-pill', it.label); x.type = 'button'; ctx.actionZone.append(x); const F = { beat: b, nudge() { x.classList.remove('kb-wiggle'); void x.offsetWidth; x.classList.add('kb-wiggle'); } }; api.setPending(F); api.gate.setNudge(F.nudge);
      x.addEventListener('click', () => { x.disabled = true; api.setPending(null); x.textContent = it.runningText || it.label; for (const c of it.do || []) run(c); later(it.ms || 2200, () => { for (const c of it.onDone || []) run(c); it.__done = true; api.gate.done(); x.textContent = `${it.doneText || '✅ Xong rồi!'} ${TAP}`; }); });
    },
  };
  for (const sc of script.scenes) for (const b of sc.beats) {
    const it = b.interactive; if (!it || it.type === 'quiz') continue;
    const kind = it.type === 'action_btn' ? 'button' : it.type; if (!R[kind]) { console.error('UNKNOWN_INTERACTIVE', it.type); continue; }
    it.kind = kind; it.type = 'custom'; it.render = (ctx) => whenArrived(() => { if (it.focus) world.camera.focus(it.focus); R[kind](ctx, b, it); });
  }
}
