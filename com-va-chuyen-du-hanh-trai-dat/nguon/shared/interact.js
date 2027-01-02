// The things a child does by hand, all on the real 3D objects. Every one has a "✨ Giúp bé" button and never blocks the story.
//   action_btn  press → do[] → doneText                       tap      touch the ringed object(s) N times
//   drag        carry real pieces to their place               slider   pull a slider, parts move with it
//   swipe       rub / crank / stir over an object              erase    rub the wrong picture off the 3D notebook
//   pick        choose between 2–3 buttons (with a kind hint)
//   path        lead a prop along a glowing trail with the finger; off the trail it slips back a little
//   tap: a target with `sai: true` is a wrong one (says `wrong`, stays); `thu: [cmds]` = the first tap tries it out, the second tap chooses it
//   drag: dropped on somebody else's place = wrong too; `g: 0,1,2` = groups that come one after another (the next group pops up when one is done)
//   swipe: `strokes: 12` counts rubs back and forth (`each: [cmds]` at every rub) instead of a distance;   any step: `next: { type, … }` = another step right after it
//   A drag item with `sai: true` is a wrong piece: it hops back to where it lay.   `goc: 't3.v1'` = the old story's own words for the step
//   (start / wrong / hint / done), shown in the panel and spoken by the same friend as before
//   hung, quay, nhip, denpin, noi: shared/tro-moi.js, how to call them: TRO-CHOI.md
import { ease } from './stage.js';
import { say } from './tts.js';
import { troMoi } from './tro-moi.js?v=1';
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
    const panel = el('div', 'sort-panel kb-panel'), hint = el('span', 'sort-prompt', it.say?.start ? it.say.start.text : it.hint || ''), who = el('b', 'kb-who', it.say?.start?.speaker || ''); if (it.say?.start) panel.append(who); panel.append(hint); if (extra) panel.append(extra);
    const cleaners = [], F = { panel, hint, done: false, pads: [], addClean: (f) => cleaners.push(f) };
    const btn = help ? el('button', 'kb-help', '✨ Giúp bé') : null; if (btn) { btn.type = 'button'; panel.append(btn); btn.addEventListener('click', () => { if (F.done) return; btn.disabled = true; F.help?.(); }); }
    panel.__it = it; ctx.actionZone.append(panel); const clean = () => { clearInterval(watch); cleaners.splice(0).forEach((f) => f()); F.pads.forEach((p) => p.remove()); F.pads.length = 0; }, watch = setInterval(() => { if (!panel.isConnected) { clean(); if (api.pending === F) api.setPending(null); } }, 150);
    F.beat = beat; F.clean = () => { clean(); if (api.pending === F) api.setPending(null); }; F.nudge = () => { panel.classList.remove('kb-wiggle'); void panel.offsetWidth; panel.classList.add('kb-wiggle'); };
    F.finish = () => { if (F.done) return; F.done = true; if (it.next) { const nx = it.next; cleaners.splice(0).forEach((f) => f()); F.pads.forEach((p) => p.remove()); F.pads.length = 0; for (const c of it.onDone || []) run(c); btn?.remove(); extra?.remove(); panel.dataset.k = 'done'; if (it.say?.done) { hint.textContent = it.say.done.text; who.textContent = it.say.done.speaker; say(it.say.done); } const key = beatKey(); setTimeout(() => { if (beatKey() !== key || !panel.isConnected) return; clean(); panel.remove(); if (nx.focus) world.camera.focus(nx.focus); nx.root = it.root || it; R[nx.kind](ctx, beat, nx); }, it.say?.done ? 2100 : 700); return; } (it.root || it).__done = true; api.setPending(null); api.gate.done(); cleaners.splice(0).forEach((f) => f()); F.pads.forEach((p) => p.remove()); F.pads.length = 0; for (const c of it.onDone || []) run(c); panel.dataset.k = 'done'; hint.textContent = it.say?.done ? it.say.done.text : `${it.doneText || '✅ Xong rồi!'} ${TAP}`; if (it.say?.done) { who.textContent = it.say.done.speaker; panel.append(el('span', 'kb-next-hint', TAP)); } hint.classList.add('kb-done'); extra?.remove(); btn?.remove(); panel.querySelector('.kb-bar')?.remove(); if (it.say?.done) say(it.say.done); };
    // a round touch target that follows a 3D point on screen
    // trong = true: vật nằm thấp hay cao quá thì vòng chạm vẫn ở trong khoảng trống giữa bảng trò chơi và khung phụ đề, ngón tay luôn với tới
    F.pad = (where, { size = 74, ring = true, cls = '', trong = false } = {}) => {
      const p = el('div', `pm-erase-pad kb-pad ${ring ? 'kb-ring' : ''} ${cls}`); p.style.width = p.style.height = `${size}px`; shell.append(p); F.pads.push(p);
      const at = typeof where === 'function' ? where : () => world.pos(where);
      const tick = () => { if (!p.isConnected) return; const w = at(); if (w) { let [x, y] = scr(w); const c = canvas.getBoundingClientRect(), s = shell.getBoundingClientRect(); if (trong) { const d = document.querySelector('.subtitle-dock')?.getBoundingClientRect().top ?? s.bottom, u = Math.max(56, panel.getBoundingClientRect().bottom), m = Math.min(size * (trong === true ? .34 : trong), (d - u) / 2); y = Math.max(u - c.top + m, Math.min(d - c.top - m, y)); x = Math.max(m, Math.min(c.width - m, x)); } p.style.transform = `translate(${x + c.left - s.left - size / 2}px, ${y + c.top - s.top - size / 2}px)`; } requestAnimationFrame(tick); }; tick(); return p;
    };
    // the step's own lines: first the beat's line is heard out, then `start`; `hint` after a quiet while; `wrong` when something slips
    let quiet = 0; const line = (k) => { const l = it.say?.[k]; if (!l || F.done) return; hint.textContent = l.text; who.textContent = l.speaker; panel.dataset.k = k; say(l); };
    F.touch = () => { clearTimeout(quiet); quiet = setTimeout(() => { if (panel.isConnected) { line('hint'); F.nudge(); } }, it.quietMs || 12000); }; F.addClean(() => clearTimeout(quiet));
    F.wrong = () => { line('wrong'); F.nudge(); F.touch(); };
    if (it.say) { const t = setTimeout(() => { if (panel.isConnected && !F.done && !F.busy) line('start'); }, beat.silent ? 200 : 900 + beat.text.length * 62); F.addClean(() => clearTimeout(t)); F.touch(); panel.addEventListener('pointerdown', F.touch); }
    api.setPending(F); api.gate.setNudge(F.nudge); return F;
  }
  const stopEv = (e) => { e.stopPropagation(); };

  const R = {
    tap(ctx, b, it) {
      const F = frame(ctx, b, it), targets = it.targets.map((t) => ({ times: 1, ...t, n: 0 }));
      const hit = (t) => { if (t.over || F.done) return; F.touch(); F.busy = true; if (t.thu && !t.tried) { t.tried = true; t.pad?.classList.add('kb-tried'); for (const c of t.thu) run(c); return; } if (t.sai) { for (const c of t.do || []) run(c); F.wrong(); return; } t.n++; for (const c of t.each || []) run(c); if (it.drive) it.__drv(++it.__c / total); if (t.n >= t.times) { t.over = true; t.pad?.remove(); for (const c of t.do || []) run(c); if (targets.every((q) => q.over || q.sai)) { for (const q of targets) q.pad?.remove(); later(it.settleMs ?? 700, F.finish); } else if (it.seq) arm(); } };
      const total = targets.reduce((n, t) => n + (t.sai ? 0 : t.times), 0); it.__c = 0; it.__drv = driver(it.drive);
      const arm = () => { for (const t of targets) { if (t.over || t.pad) continue; t.pad = F.pad(t.at, { size: t.size || 78 }); t.pad.addEventListener('pointerdown', (e) => { stopEv(e); hit(t); }); t.pad.addEventListener('pointerup', stopEv); if (it.seq) break; } }; arm();
      const giu = world.camera.giu = () => { const t = F.done ? null : targets.find((q) => !q.over && !q.sai && q.pad); return t ? (typeof t.at === 'function' ? t.at() : world.pos(t.at)) : null; }; F.addClean(() => { if (world.camera.giu === giu) world.camera.giu = null; });
      F.help = () => { let k = 0; for (const t of targets) if (!t.sai) { if (t.thu && !t.tried) later(k++ * 900, () => hit(t)); for (let i = t.n; i < t.times; i++) later(k++ * (t.thu ? 900 : 420), () => hit(t)); } };
    },
    drag(ctx, b, it) {
      const F = frame(ctx, b, it), items = it.items.map((q) => ({ ...q, ent: world.props[q.prop] })); const G = [...new Set(items.map((q) => q.g || 0))].sort((a, b_) => a - b_); let gi = 0; const cua = (q) => (q.g || 0) === G[gi]; let left = items.filter((q) => !q.sai).length;
      const back = (q, home) => { run(['put', q.prop, home, q.rot0 || world.P.rec[q.prop].home.rot, 420, 0.12]); F.wrong(); for (const c of q.do || []) run(c); };
      const seat = (q, ms = 420) => { if (q.over || F.done) return; F.busy = true; q.over = true; q.pad?.remove(); q.goal?.remove(); run(['put', q.prop, q.to, q.rot, ms, 0.1]); later(ms, () => { for (const c of q.do || []) run(c); if (--left <= 0) { later(it.settleMs ?? 500, F.finish); return; } if (gi < G.length - 1 && !items.some((x) => cua(x) && !x.sai && !x.over)) { for (const x of items) if (cua(x) && x.sai) { x.pad?.remove(); x.over = true; run(['size', x.prop, 0.02, 260, 1]); later(280, () => run(['hide', x.prop])); } gi++; for (const x of items) if (cua(x)) { run(['show', x.prop]); run(['size', x.prop, 1, 420, 0.05]); } later(430, arm); } else if (it.seq) arm(); }); };
      const c = cam(), ray = (sx, sy, dist) => { const o = c.entity.getPosition(), far = c.screenToWorld(sx, sy, 10), d = far.sub(o).normalize(), f = c.entity.forward; const t = dist / Math.max(.05, d.dot(f)); return [o.x + d.x * t, o.y + d.y * t, o.z + d.z * t]; };
      const depth = (p) => { const o = c.entity.getPosition(), f = c.entity.forward; return (p[0] - o.x) * f.x + (p[1] - o.y) * f.y + (p[2] - o.z) * f.z; };
      const bind = (q) => {
        const home = q.ent.getPosition().clone(), g = world.pos(q.to), lift = q.grab || [0, 0, 0];
        if (!q.sai) q.goal = F.pad(() => [g[0] + lift[0], g[1] + lift[1], g[2] + lift[2]], { size: q.goalSize || 64, cls: 'kb-goal' }); if (q.goal) q.goal.style.pointerEvents = 'none';
        q.pad = F.pad(() => { const p = q.ent.getPosition(); return [p.x + lift[0], p.y + lift[1], p.z + lift[2]]; }, { size: q.size || 84 }); let on = false, moved = 0, sx = 0, sy = 0;
        const at = (e) => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
        q.pad.addEventListener('pointerdown', (e) => { stopEv(e); if (F.done) return; on = true; F.busy = true; F.touch(); moved = 0; [sx, sy] = at(e); q.ent.__anim = null; try { q.pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } q.pad.classList.add('kb-hold'); for (const x of q.pick || []) run(x); });
        q.pad.addEventListener('pointermove', (e) => { if (!on || q.over) return; stopEv(e); const [x, y] = at(e); moved = Math.max(moved, Math.hypot(x - sx, y - sy)); const [gx, gy] = scr(g), [hx, hy] = scr([home.x, home.y, home.z]), k = Math.max(0, Math.min(1, 1 - Math.hypot(x - gx, y - gy) / Math.max(30, Math.hypot(hx - gx, hy - gy)))); const p = ray(x, y, depth([home.x, home.y, home.z]) * (1 - k) + depth(g) * k); q.ent.setPosition(p[0] - lift[0], p[1] - lift[1], p[2] - lift[2]); if (Math.hypot(x - gx, y - gy - 0) < (q.snap || 46)) { on = false; q.pad.classList.remove('kb-hold'); if (q.sai) back(q, [home.x, home.y, home.z]); else seat(q, 240); return; } if (it.strict !== false) for (const o of items) { if (o === q || o.sai || o.over || !o.goal) continue; const [ox, oy] = scr(world.pos(o.to)); if (Math.hypot(ox - gx, oy - gy) > (q.snap || 46) * 1.3 && Math.hypot(x - ox, y - oy) < (q.snap || 46) * .8 && Math.hypot(ox - hx, oy - hy) > (q.snap || 46)) { on = false; q.pad.classList.remove('kb-hold'); back(q, [home.x, home.y, home.z]); return; } } });
        const up = (e) => { stopEv(e); if (!on || q.over) return; on = false; q.pad.classList.remove('kb-hold'); if (moved < 9) q.sai ? back(q, [home.x, home.y, home.z]) : seat(q, 650); else run(['put', q.prop, [home.x, home.y, home.z], q.rot0 || world.P.rec[q.prop].home.rot, 380, 0.05]); };
        q.pad.addEventListener('pointerup', up); q.pad.addEventListener('pointercancel', up);
      };
      const arm = () => { for (const q of items) { if (q.over || q.pad || !cua(q)) continue; bind(q); if (it.seq) break; } }; arm();
      F.help = () => { let k = 0, t = 0; for (const g of G.slice(gi)) { for (const q of items) if ((q.g || 0) === g && !q.over && !q.sai) later(t + k++ * 700, () => seat(q, 650)); t += 900; } };
    },
    // the finger leads `prop` along `path` (world points). It keeps to the trail; a finger that wanders off makes it slip back to the last resting place
    path(ctx, b, it) {
      const F = frame(ctx, b, it), ent = world.props[it.prop], P = it.path.map((q) => new pc.Vec3(...world.pos(q))), N = P.length - 1, drv = driver(it.drive), rest = it.rest || [0, .34, .67], lift = it.grab || [0, .12, 0]; let k = 0, on = false, slip = false, raf = 0, wig = 0, lastDuring = 0;
      const cr = (a, b_, c, d, t) => .5 * (2 * b_ + (c - a) * t + (2 * a - 5 * b_ + 4 * c - d) * t * t + (3 * b_ - a - 3 * c + d) * t * t * t), v = new pc.Vec3();
      const at = (u) => { const x = Math.max(0, Math.min(1, u)) * N, i = Math.min(N - 1, Math.floor(x)), t = x - i, A = P[Math.max(0, i - 1)], B = P[i], C = P[i + 1], D = P[Math.min(N, i + 2)]; return v.set(cr(A.x, B.x, C.x, D.x, t), cr(A.y, B.y, C.y, D.y, t), cr(A.z, B.z, C.z, D.z, t)); };
      const rots = it.rots || null, q0 = new pc.Quat(), q1 = new pc.Quat(), turnTo = (u) => { if (!rots) return; let i = 0; while (i < rots.length - 2 && u > rots[i + 1][0]) i++; const [a, ra] = rots[i], [c, rc] = rots[i + 1]; q0.setFromEulerAngles(...ra); q1.setFromEulerAngles(...rc); q0.slerp(q0, q1, Math.max(0, Math.min(1, (u - a) / (c - a)))); ent.setRotation(q0); };
      const set = (u) => { k = u; const p = at(u); ent.setPosition(p.x, p.y, p.z); turnTo(u); drv(u); it.onK?.(u, api); for (let i = 0; i < (it.beads || []).length; i++) { const e = world.P.node(it.beads[i]); if (e) e.enabled = (i + .5) / it.beads.length > u + .02; } };
      ent.__anim = null; if (ent.parent !== world.root) ent.reparent(world.root); set(0); const S = Array.from({ length: 81 }, (_, i) => i / 80);
      const pad = F.pad(() => { const p = ent.getPosition(); return [p.x + lift[0], p.y + lift[1], p.z + lift[2]]; }, { size: it.size || 96 }), goal = F.pad(() => { const p = P[N]; return [p.x + lift[0], p.y + lift[1], p.z + lift[2]]; }, { size: 70, cls: 'kb-goal' }); goal.style.pointerEvents = 'none';
      const go = (u) => { if (u <= k) return; set(u); if (it.during && performance.now() - lastDuring > (it.duringMs || 300)) { lastDuring = performance.now(); for (const c of it.during) run(c); } if (k >= .985) { set(1); on = false; F.finish(); } };
      const fall = () => { on = false; slip = true; pad.classList.remove('kb-hold'); const from = k, to = Math.max(0, ...rest.filter((r) => r < k - .02)); F.wrong(); for (const c of it.slipDo || []) run(c); world.tween(620, (t) => { set(from + (to - from) * t * t); if (t >= 1) slip = false; }); };
      const xy = (e) => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
      pad.addEventListener('pointerdown', (e) => { stopEv(e); if (slip || F.done) return; on = true; F.busy = true; F.touch(); try { pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } pad.classList.add('kb-hold'); });
      pad.addEventListener('pointermove', (e) => { if (!on || F.done) return; stopEv(e); F.touch(); const [x, y] = xy(e); let best = 1e9, bu = k, all = 1e9; for (const u of S) { const p = at(u), q = scr([p.x + lift[0], p.y + lift[1], p.z + lift[2]]), d = Math.hypot(q[0] - x, q[1] - y); all = Math.min(all, d); if (u >= k - .02 && u <= k + (it.reach || .16) && d < best) { best = d; bu = u; } } if (all > (it.tol || 74)) { fall(); return; } if (best < (it.tol || 74)) go(bu); });
      const up = (e) => { stopEv(e); on = false; pad.classList.remove('kb-hold'); }; pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
      F.help = () => { F.busy = true; const from = k; slip = true; world.tween((1 - from) * (it.helpMs || 3400), (t) => { if (!F.done) go(from + (1 - from) * t + (t >= 1 ? .001 : 0)); }); };
    },
    slider(ctx, b, it) {
      const inp = el('input', 'kb-range'); inp.type = 'range'; inp.min = '0'; inp.max = '100'; inp.value = '0'; inp.setAttribute('aria-label', it.hint || ''); const ex = el('span', 'kb-row'); ex.append(it.from || '', inp, it.to || '');
      const F = frame(ctx, b, it, { extra: ex }), drv = driver(it.drive), goal = it.goal ?? 0.95; drv(0); let stage = 0;
      const set = () => { const k = Number(inp.value) / 100; drv(k); for (const s of it.steps || []) if (k >= s.at && stage < s.at) { stage = s.at; for (const c of s.do || []) run(c); if (s.hint) F.hint.textContent = s.hint; } if (k >= goal && !F.done && !cho) { drv(1); if (it.settleMs) { cho = true; inp.disabled = true; F.busy = true; F.hint.textContent = it.xem || '👀 Nhìn kìa!'; later(it.settleMs, F.finish); } else F.finish(); } }; let cho = false; inp.addEventListener('input', set);
      F.help = () => world.tween(1500, (k) => { if (F.done && k < 1) return; inp.value = String(Math.round(ease(k) * 100)); set(); });
    },
    swipe(ctx, b, it) {
      const F = frame(ctx, b, it), drv = driver(it.drive), bar = el('i', 'kb-bar'), fill = el('b'); bar.append(fill); F.panel.insertBefore(bar, F.hint.nextSibling); drv(0);
      let k = 0, on = false, lx = 0, ly = 0, lastDuring = 0, dirv = 0, run_ = 0, n = 0; const need = it.need || 900, pad = F.pad(it.at, { size: it.size || 150, cls: 'kb-swipe' });
      const add = (d) => { if (F.done) return; k = Math.min(1, k + d); drv(k); fill.style.width = `${k * 100}%`; if (it.during && performance.now() - lastDuring > (it.duringMs || 260)) { lastDuring = performance.now(); for (const c of it.during) run(c); } for (const s of it.steps || []) if (k >= s.at && !s.__hit) { s.__hit = true; for (const c of s.do || []) run(c); if (s.hint) F.hint.textContent = s.hint; } if (k >= 1) F.finish(); }; for (const s of it.steps || []) s.__hit = false;
      const nhat = () => { if (F.done || n >= it.strokes) return; n++; for (const c of it.each || []) run(c); it.onStroke?.(n, api); add(1 / it.strokes + 1e-6); };
      pad.addEventListener('pointerdown', (e) => { stopEv(e); on = true; F.busy = true; F.touch(); dirv = 0; run_ = 0; lx = e.clientX; ly = e.clientY; try { pad.setPointerCapture(e.pointerId); } catch (_) { /* synthetic */ } });
      pad.addEventListener('pointermove', (e) => { if (!on) return; stopEv(e); if (it.strokes) { const dx = e.clientX - lx; if (Math.abs(dx) > .5) { const d = Math.sign(dx); if (d !== dirv) { dirv = d; run_ = 0; } const was = run_; run_ += Math.abs(dx); if (was < (it.minStroke || 26) && run_ >= (it.minStroke || 26)) nhat(); } F.touch(); } else add(Math.min(80, Math.hypot(e.clientX - lx, e.clientY - ly)) / need); lx = e.clientX; ly = e.clientY; }); const up = (e) => { stopEv(e); on = false; }; pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
      F.help = () => { if (it.strokes) { for (let i = n; i < it.strokes; i++) later((i - n) * 200, nhat); return; } let p = 0; world.tween(it.helpMs || 1900, (q) => { add((q - p) * (1 - 0) + 0.0005); p = q; }); };
    },
    pick(ctx, b, it) {
      const row = el('span', 'sort-btn-row'), F = frame(ctx, b, it, { help: false, extra: row });
      it.options.forEach((o, i) => { const x = el('button', 'sort-btn kb-opt', o); x.type = 'button'; row.append(x); x.addEventListener('click', () => { if (F.done) return; if (it.answer === undefined || i === it.answer) F.finish(); else { x.disabled = true; for (const c of it.saiDo || []) run(c); if (it.say?.wrong) F.wrong(); else F.hint.textContent = it.wrong || '🤔 Thử chọn lại nhé!'; } }); });
    },
    button(ctx, b, it) {
      const x = el('button', 'action-pill', it.label); x.type = 'button'; ctx.actionZone.append(x); const F = { beat: b, nudge() { x.classList.remove('kb-wiggle'); void x.offsetWidth; x.classList.add('kb-wiggle'); } }; api.setPending(F); api.gate.setNudge(F.nudge);
      x.addEventListener('click', () => { x.disabled = true; api.setPending(null); x.textContent = it.runningText || it.label; for (const c of it.do || []) run(c); later(it.ms || 2200, () => { for (const c of it.onDone || []) run(c); it.__done = true; api.gate.done(); x.textContent = `${it.doneText || '✅ Xong rồi!'} ${TAP}`; }); });
    },
  };
  Object.assign(R, troMoi({ api, frame, scr, driver, canvas, shell }));
  for (const sc of script.scenes) for (const b of sc.beats) {
    const it = b.interactive; if (!it || it.type === 'quiz') continue;
    const kind = it.type === 'action_btn' ? 'button' : it.type; if (!R[kind]) { console.error('UNKNOWN_INTERACTIVE', it.type); continue; }
    for (let q = it.next; q; q = q.next) q.kind = q.type; it.kind = kind; it.type = 'custom'; it.render = (ctx) => whenArrived(() => { if (it.focus) world.camera.focus(it.focus); R[kind](ctx, b, it); });
  }
}
