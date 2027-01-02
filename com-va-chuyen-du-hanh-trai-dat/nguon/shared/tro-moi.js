// Năm trò chơi thêm cho mọi chương, cùng khung với shared/interact.js (bảng trên cùng, "✨ Giúp bé", lời start/wrong/hint/done). Cách gọi: TRO-CHOI.md
//   hung    đẩy cái rổ sang trái, phải, hứng đồ rơi        quay    xoay tròn: dừng đúng nấc (dich) hoặc đủ số vòng (vong)
//   nhip    gõ đủ N cái, cứ `nhom` cái là một nhóm          denpin  rọi vòng sáng tìm đồ trong màn tối mềm
//   noi     kéo dây nối hai tấm thẻ thành cặp
import { isMuted } from './tts.js';
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };
const kep = (v, a, b) => Math.min(b, Math.max(a, v)), muot = (k) => k * k * (3 - 2 * k), dsach = (l, i) => (!l ? [] : Array.isArray(l[0]) && Array.isArray(l[0][0]) || l.some((x) => Array.isArray(x) && !x.length) ? l[i] || [] : l);   // [[lệnh]…] = cho mọi lượt, [[[lệnh]…]…] = từng lượt một

// ── tiếng ngắn tự tạo, không tải file; tắt tiếng thì im. Chỉ mở khi bé đã chạm (trình duyệt đòi vậy)
let ac = null; const KIEU = { tach: [[1500, 700, .035, .10, 'square']], tung: [[170, 58, .26, .55, 'sine'], [420, 120, .05, .16, 'triangle']], cac: [[260, 120, .14, .34, 'sine']], bop: [[380, 760, .10, .20, 'sine']], phut: [[330, 130, .15, .16, 'triangle']], keng: [[880, 880, .22, .14, 'sine'], [1320, 1320, .34, .12, 'sine', .09]] };
export function moTieng() { if (isMuted()) return; try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (ac.state !== 'running') ac.resume().catch(() => {}); } catch (e) { ac = null; } }
export function tieng(ten) { if (!ac || ac.state !== 'running' || isMuted()) return; for (const [f0, f1, dai, to, dang, tre = 0] of KIEU[ten] || []) { const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + tre; o.type = dang; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dai); g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(to, t + .004); g.gain.exponentialRampToValueAtTime(.0008, t + dai); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + dai + .02); } }

// ── kết quả của một trò khi truyện nhảy qua nó (nút lùi, mục lục, bộ kiểm): choreo.js chạy các lệnh này ngay lập tức
const TRUC = { x: [1, 0, 0], y: [0, 1, 0], z: [0, 0, 1] };
const huong = (it) => TRUC[it.truc || 'y'].map((v) => v * (it.mat === -1 ? 1 : -1));      // theo chiều kim đồng hồ, nhìn từ máy quay
// hai bạn khiêng đứng vừa sát thành rổ, đo trên chính cái rổ
const rongRo = (it) => { if (it.khiengD) return it.khiengD; if (it.__kd) return it.__kd; const e = typeof window === 'undefined' ? null : window.__story?.world?.props?.[it.ro]; let w = 0; if (e?.__wrap) for (const c of e.__wrap.findComponents('render')) for (const m of c.meshInstances) { const b = m.mesh.aabb, s = m.node.getWorldTransform().getScale().x; w = Math.max(w, (Math.abs(b.center.x) + b.halfExtents.x) * s); } return w ? (it.__kd = kep(w + .17, .38, .75)) : .46; };
const choKhieng = (it, i, x) => { const L = it.khieng || [], d = rongRo(it); return L.length < 2 ? x : x + (i ? d : -d); };
export function xepXong(it) {
  const k = it?.kind || it?.type, L = [];
  if (k === 'drag') for (const m of it.items) if (!m.sai) L.push(['put', m.prop, m.to, m.rot, 0], ...(m.do || []));
  if (k === 'hung') { const c = it.__nha || it.tai; if (c) { L.push(['put', it.ro, c, it.rot, 0]); (it.khieng || []).forEach((id, i) => L.push(['enter', id, [choKhieng(it, i, c[0]), c[2] + khiengZ(it)], [choKhieng(it, i, c[0]), c[2] + 3]])); } it.roi.forEach((m, i) => L.push(['attach', m.prop, it.ro, it.o[i] || [0, .1, 0], m.rot || [0, 0, 0]], ...(m.do || []))); }
  if (k === 'quay') { if (it.dich !== undefined && it.prop) L.push(['turn', it.prop, huong(it).map((v) => v * 360 / it.nac * [].concat(it.dich)[0]), 0]); if (it.vong) for (let i = 0; i < it.vong; i++) if (dsach(it.eachVong, 0) !== it.eachVong) L.push(...dsach(it.eachVong, i)); }
  if (k === 'nhip' && dsach(it.eachNhom, 0) !== it.eachNhom) for (const l of it.eachNhom || []) L.push(...l);
  if (k === 'denpin') for (const m of it.dich) if (!m.sai) L.push(...(m.do || []));
  if (k === 'noi') for (const m of it.cap) L.push(...(m.do || []));
  return L;
}
const khiengZ = (it) => it.khiengZ ?? ((it.khieng || []).length < 2 ? -.34 : -.06);

export function troMoi({ api, frame, scr, driver, canvas, shell }) {
  const { world, cast, run, later, app, DRIVE } = api, chan = (e) => e.stopPropagation();
  const q0 = new pc.Quat();
  // vòng lặp của trò: mỗi khung hình một lần, tự dừng và dọn sạch NGAY khung hình đầu tiên sau khi câu truyện đổi
  const chay = (F, fn) => { let t = 0; const h = (dt) => { if (!F.panel.isConnected) { F.clean(); return; } if (F.done) return; dt = Math.min(.1, dt); t += dt; fn(dt, t); }; app.on('update', h); F.addClean(() => app.off('update', h)); };
  const giu = (F, fn) => { world.camera.giu = fn; F.addClean(() => { if (world.camera.giu === fn) world.camera.giu = null; }); };
  const xy = (e) => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  // khoảng màn hình còn trống giữa bảng trò chơi và khung phụ đề (theo app-shell)
  const khoang = (F) => { const s = shell.getBoundingClientRect(), p = F.panel.getBoundingClientRect(), d = document.querySelector('.subtitle-dock')?.getBoundingClientRect(); return { w: s.width, h: s.height, tren: Math.max(56, p.bottom - s.top), duoi: (d ? d.top : s.bottom) - s.top, sx: s.left, sy: s.top }; };
  // mặt chạm trải khắp khoảng trống: bé đặt tay ở đâu cũng được
  const matCham = (F, cls) => { const m = el('div', `pm-erase-pad kb-san ${cls}`), xep = () => { const k = khoang(F); m.style.top = `${k.tren + 2}px`; m.style.height = `${Math.max(60, k.duoi - k.tren - 4)}px`; }; shell.append(m); xep(); addEventListener('resize', xep); const iv = setInterval(xep, 500); F.addClean(() => { removeEventListener('resize', xep); clearInterval(iv); m.remove(); }); return m; };
  // một ngón tay duy nhất: ngón thứ hai chạm vào thì bỏ qua cho tới khi ngón đầu nhấc lên
  const motNgon = (n, { xuong, di, len }) => { let id = null; n.addEventListener('pointerdown', (e) => { chan(e); moTieng(); if (id !== null) return; id = e.pointerId; try { n.setPointerCapture(id); } catch (_) { /* synthetic */ } xuong?.(e); }); n.addEventListener('pointermove', (e) => { if (e.pointerId !== id) return; chan(e); di?.(e); }); const up = (e) => { chan(e); if (e.pointerId !== id) return; id = null; moTieng(); len?.(e); }; n.addEventListener('pointerup', up); n.addEventListener('pointercancel', up); return { get dang() { return id !== null; } }; };
  const giup = (F, fn) => { F.help = () => { moTieng(); F.busy = true; fn(); }; };

  const R = {
    // ───────── hứng đồ rơi
    hung(ctx, b, it) {
      const N = it.roi.length, dem = el('span', 'kb-count', `0/${N}`), F = frame(ctx, b, it, { extra: dem }), ro = world.props[it.ro]; if (!ro || (it.o || []).length < N) console.error('HUNG?', it.ro, 'cần', N, 'ô trong `o`');
      const c0 = it.tai ? world.pos(it.tai) : [ro.getPosition().x, ro.getPosition().y, ro.getPosition().z]; it.__nha = [...c0]; run(['put', it.ro, c0, it.rot, 0, 0]);
      const [X0, X1] = it.x[0] < it.x[1] ? it.x : [it.x[1], it.x[0]], mieng = it.mieng ?? .26, roiMs = it.roiMs || 1700, nhip = it.nhip || 2600; let rong = it.rong ?? .42, x = c0[0], v = 0, dich = x, ngon = null, n = 0, truot = 0, cham = 1, lun = 0, vl = 0, tuDong = false, dung = false, xong = 0, choNua = .5, ts = 1;
      const Q = it.roi.map((m, i) => { const e = world.props[m.prop], tu = world.pos(m.tu), p = e.getPosition(); return { ...m, i, e, tu, x: kep(tu[0], X0, X1), sanCho: e.enabled && Math.hypot(p.x - tu[0], p.y - tu[1], p.z - tu[2]) < .3, gd: 'cho', t: 0 }; }), hang = [...Q]; for (const q of Q) if (!q.sanCho) run(['hide', q.prop]);
      const san = matCham(F, 'kb-san-hung'), vien = F.pad(() => { const p = ro.getPosition(); return [p.x, p.y + mieng * .6, p.z]; }, { size: it.size || 112, cls: 'kb-ro' }), bong = F.pad(() => { const q = Q.find((s) => s.gd === 'lac' || s.gd === 'roi'); return q ? [q.x, c0[1] + .01, c0[2]] : null; }, { size: 70, ring: false, cls: 'kb-bong' }); vien.append(el('i', '', '›')); vien.style.pointerEvents = bong.style.pointerEvents = 'none';
      motNgon(san, { xuong: (e) => { F.busy = true; F.touch(); vien.classList.add('kb-hold'); ngon = xy(e)[0]; }, di: (e) => { ngon = xy(e)[0]; }, len: () => { ngon = null; vien.classList.remove('kb-hold'); F.touch(); } });
      giu(F, () => { const q = Q.find((s) => s.gd === 'lac' || s.gd === 'roi'); return q ? [(q.x + x) / 2, c0[1], c0[2]] : [x, c0[1], c0[2]]; });
      const khieng = (it.khieng || []).filter((id) => cast.actors[id]);
      const theoRo = (dt, t) => { ro.setPosition(x, c0[1] - lun, c0[2]); const r = it.rot || world.P.rec[it.ro].home.rot || [0, 0, 0]; ro.setEulerAngles(r[0], r[1], r[2] - kep(v * 3.2, -9, 9));
        khieng.forEach((id, i) => { const a = cast.actors[id], hai = khieng.length > 1, yaw = hai ? (i ? -1 : 1) * 58 : kep(v * 14, -40, 40), s = Math.sin(t * 15 + i * 1.6) * kep(Math.abs(v) * 26, 0, 38); cast.setActorImmediate(id, { x: choKhieng(it, i, x), z: c0[2] + khiengZ(it), yaw, pose: 'holdShow', ignoreCollisions: true }); for (const [k, g] of [['legA', s], ['legB', -s]]) { const j = a.bones?.[k]; if (j) j.e.setLocalRotation(q0.setFromEulerAngles(g, 0, 0).clone().mul(j.bq)); } a.holder.setLocalPosition(0, Math.abs(s) * .0011, 0); }); };
      const vaoO = (q) => { const p = q.e.getPosition().clone(); q.gd = 'xong'; q.t = 0; q.o = it.o[n]; if (q.e.parent !== ro) q.e.reparent(ro); q.e.setPosition(p); q.p0 = q.e.getLocalPosition().clone(); q.e.setLocalScale(1, 1, 1); n++; dem.textContent = `${n}/${N}`; vl += 1.1; tieng('bop'); F.touch(); F.busy = true; for (const c of [...(it.each || []), ...(q.do || [])]) run(c); it.onHung?.(n, api); hang.splice(hang.indexOf(q), 1); if (n >= N) { xong = .001; vien.remove(); } };
      const buoc = (q, dt) => {
        q.t += dt; const e = q.e, y1 = world.heightFn(q.x, c0[2]) + (it.ban ?? .07);
        if (q.gd === 'lac') { const k = Math.min(1, q.t / .28), s = q.sanCho ? 1 : k < 1 ? k * (1.9 - .9 * k) : 1; if (e.parent !== world.root) e.reparent(world.root); e.setLocalScale(s, s, s); e.setPosition(...q.tu); e.setEulerAngles(0, 0, Math.sin(q.t * 22) * 13 * Math.min(1, q.t * 2)); if (q.t > .95) { q.gd = 'roi'; q.t = 0; } return; }
        if (q.gd === 'roi') { const u = q.t * 1000 / (roiMs * cham), g = muot(Math.min(1, u / .5)), y0 = q.y ?? q.tu[1], y = q.tu[1] + (y1 - q.tu[1]) * Math.min(1, u) ** 1.75, X = q.tu[0] + (q.x - q.tu[0]) * g, mep = ro.getPosition().y + mieng, d = Math.abs(X - x); e.setPosition(X, y, q.tu[2] + (c0[2] - q.tu[2]) * g); e.setEulerAngles(0, 0, u * (q.i % 2 ? 210 : -210)); q.y = y; if ((y0 >= mep && y <= mep && (d < rong || tuDong)) || (y < mep && d < rong * .7)) { q.y = undefined; vaoO(q); return; } if (u >= 1) { q.gd = 'nay'; q.t = 0; q.y = undefined; q.ben = X - (X0 + X1) / 2 >= 0 ? 1 : -1; tieng('phut'); truot++; if (truot >= 3) { cham = 1.25; rong = Math.max(rong, .56); } for (const c of it.truot || []) run(c); if (truot % 3 === 1) F.wrong(); } return; }
        if (q.gd === 'nay') { const u = q.t / 1.5, X = q.x + ((q.ben > 0 ? X1 : X0) + q.ben * .55 - q.x) * (1 - (1 - Math.min(1, u)) ** 1.7), nay = Math.abs(Math.sin(Math.min(1, u * 1.25) * Math.PI * 3)) * .34 * Math.max(0, 1 - u * 1.25), s = u > .84 ? Math.max(.02, 1 - (u - .84) / .16) : 1; e.setPosition(X, world.heightFn(X, c0[2]) + (it.ban ?? .07) * s + nay, c0[2] + .10 * Math.min(1, u * 2)); e.rotate(0, 0, -q.ben * 330 * dt); e.setLocalScale(s, s, s); if (u >= 1) { e.enabled = false; e.setLocalScale(1, 1, 1); q.gd = 'cho'; q.sanCho = false; q.t = 0; hang.splice(hang.indexOf(q), 1); hang.push(q); } }
      };
      const vaoCho = (q, dt) => { if (q.t > .42) return; q.t += dt; const k = Math.min(1, q.t / .4), p = q.p0, o = q.o, r = q.rot || [0, 0, 0]; q.e.setLocalPosition(p.x + (o[0] - p.x) * k, p.y + (o[1] - p.y) * k + Math.sin(Math.PI * k) * .16, p.z + (o[2] - p.z) * k); q.e.setLocalEulerAngles(r[0], r[1], r[2] + (1 - k) * 160); };
      chay(F, (dt0, t) => {
        if (dung) return; const buocNho = Math.max(1, Math.ceil(dt0 * ts / .02)), dt = dt0 * ts / buocNho;
        for (let i = 0; i < buocNho; i++) {
          if (xong) dich = c0[0]; else if (tuDong) { const q = Q.find((s) => s.gd === 'roi') || Q.find((s) => s.gd === 'lac'); if (q) dich = q.x; } else if (ngon !== null) { const p = ro.getPosition(), [ax] = scr([p.x, p.y, p.z]), [bx] = scr([p.x + 1, p.y, p.z]); if (Math.abs(bx - ax) > 1) dich = p.x + (ngon - ax) / (bx - ax); }
          dich = kep(dich, X0, X1); v += ((dich - x) * 95 - v * 16.5) * dt; x += v * dt; if (x < X0 - .04) { x = X0 - .04; v = 0; } if (x > X1 + .04) { x = X1 + .04; v = 0; } vl += (-lun * 260 - vl * 17) * dt; lun += vl * dt;
          for (const q of Q) if (q.gd === 'lac' || q.gd === 'roi' || q.gd === 'nay') buoc(q, dt);
          choNua -= dt; if (!xong && choNua <= 0 && Q.filter((s) => s.gd === 'lac' || s.gd === 'roi').length < (it.cungLuc || 1)) { const q = hang.find((s) => s.gd === 'cho'); if (q) { q.gd = 'lac'; q.t = 0; q.e.__anim = null; if (!q.sanCho) { run(['show', q.prop]); q.e.setLocalScale(.02, .02, .02); q.e.setPosition(...q.tu); } choNua = nhip / 1000; } }
        }
        for (const q of Q) if (q.gd === 'xong') vaoCho(q, dt0 * ts); theoRo(dt0, t); if (xong) { xong += dt0; if (xong > .5 && Math.abs(x - c0[0]) < .012 && Math.abs(v) < .06 || xong > 2.4) { x = c0[0]; v = 0; lun = 0; for (const q of Q) { q.t = .3; vaoCho(q, .2); } theoRo(0, 0); for (const id of khieng) run(['pose', id, 'idle', [cast.actors[id].curX, cast.actors[id].curZ + 3]]); F.finish(); } }
      });
      giup(F, () => { tuDong = true; ts = 1.9; choNua = 0; });
      window.__drive = (k) => { dung = true; const m = Math.round(k * N); x = k < 1 ? X0 + (X1 - X0) * k : c0[0]; v = 0; lun = 0; theoRo(0, 0); Q.forEach((q, i) => { if (i < m) run(['attach', q.prop, it.ro, it.o[i], q.rot || [0, 0, 0]]); else run(['put', q.prop, q.tu, null, 0]); }); };
    },

    // ───────── xoay tròn quanh một điểm
    quay(ctx, b, it) {
      const nac = it.nac || 0, buoc = nac ? 360 / nac : 0, V = it.vong || 0, D = it.dich === undefined ? null : [].concat(it.dich), dem = V ? el('span', 'kb-count', `0/${V}`) : null, F = frame(ctx, b, it, dem ? { extra: dem } : {}), xoay = it.prop ? DRIVE.turn(it.prop, huong(it).map((v) => v * 360)) : () => {}, drv = driver(it.drive), at = it.at || it.prop; if (!V && !D) console.error('QUAY? cần `dich` hoặc `vong`');
      const bar = V ? el('i', 'kb-bar') : null, day = el('b'); if (bar) { bar.append(day); F.panel.insertBefore(bar, F.hint.nextSibling); }
      const pad = F.pad(at, { size: it.size || 170, cls: 'kb-quay', trong: .44 }); let th = (it.tu || 0) * buoc, v = 0, giuTay = false, goc0 = 0, chieu = it.chieu || 0, p = 0, lui = 0, vong = 0, ni = Math.round(buoc ? th / buoc : 0), phanXu = ni, yen = 0, giupMe = false, coi = false; if (it.chieu === -1) pad.classList.add('kb-nguoc');
      const tam = () => { const r = pad.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, goc = (e) => { const [cx, cy] = tam(), dx = e.clientX - cx, dy = e.clientY - cy; return Math.hypot(dx, dy) < 14 ? null : Math.atan2(dy, dx) * 180 / Math.PI; };
      const mod = (i) => ((i % nac) + nac) % nac, hien = () => { let s = th; if (buoc) { const u = th / buoc, i = Math.round(u), f = u - i; s = (i + Math.sign(f) * Math.pow(Math.abs(f) * 2, 2.1) / 2) * buoc; } xoay(s / 360); drv(V ? Math.min(1, p / V) : (((s / 360) % 1) + 1) % 1); if (bar) day.style.width = `${Math.min(1, p / V) * 100}%`; };
      const them = (d) => {      // xoay thêm d độ (dương = theo chiều kim đồng hồ)
        if (V) { if (!chieu && Math.abs(d) > .01) chieu = Math.sign(d); const tien = d * chieu; if (tien < 0) { if (it.chieu) d = Math.max(tien, -(38 - lui)) * chieu; lui += Math.abs(d); if (!it.chieu && lui > 42) { chieu = -chieu; lui = 0; } } else { const bu = Math.min(lui, tien); lui -= bu; p += (tien - bu) / 360; } }
        th += d; if (buoc) { const i = Math.round(th / buoc); if (i !== ni) { const s = Math.sign(i - ni); while (ni !== i) { ni += s; tieng('tach'); navigator.vibrate?.(6); for (const c of it.eachNac || []) run(c); it.onNac?.(mod(ni), api); } pad.dataset.nac = mod(ni); } } else if (V) { const i = Math.floor(th / 30); if (i !== ni) { ni = i; tieng('tach'); } }
        while (V && vong < V && p >= vong + 1 - 1e-6) { for (const c of dsach(it.eachVong, vong)) run(c); vong++; dem.textContent = `${vong}/${V}`; tieng('bop'); it.onVong?.(vong, api); } hien();
      };
      pad.dataset.nac = nac ? mod(ni) : 0; hien(); giu(F, () => world.pos(at));
      const tay = motNgon(pad, { xuong: (e) => { F.busy = true; F.touch(); giuTay = true; v = 0; goc0 = goc(e); yen = 0; coi = false; pad.classList.add('kb-hold'); }, di: (e) => { if (F.done || giupMe) return; const g = goc(e); if (g === null) return; if (goc0 === null) { goc0 = g; return; } const d = ((g - goc0) % 360 + 540) % 360 - 180; goc0 = g; if (Math.abs(d) > .4) yen = 0; v = v * .6 + d * 60 * .4; them(d); F.touch(); }, len: () => { giuTay = false; pad.classList.remove('kb-hold'); v = kep(v, -420, 420); if (yen > .12) v = 0; } });
      chay(F, (dt) => {
        if (giupMe) return; yen += dt; if (!giuTay && !coi) { if (Math.abs(v) > (buoc ? 60 : 8)) { them(v * dt); v *= Math.exp(-(buoc ? 5 : 3) * dt); yen = 0; } else { v = 0; if (buoc) { const g = ni * buoc, d = g - th; if (Math.abs(d) > .2) them(d * Math.min(1, dt * 12)); else if (d) { th = g; hien(); } } } }
        if (V && vong >= V && !coi) { ve(); return; }
        if (D && ni !== phanXu) { if (D.includes(mod(ni))) { if (yen > (giuTay ? .7 : .4)) { th = ni * buoc; hien(); phanXu = ni; dung(); } } else if (!giuTay && yen > 1.1) { phanXu = ni; tieng('phut'); for (const c of it.saiDo || []) run(c); F.wrong(); } }
      });
      const dung = () => { coi = true; tieng('keng'); pad.remove(); later(it.settleMs ?? 450, F.finish); };
      const ve = () => { coi = true; giuTay = false; pad.remove(); const a = th, z = chieu < 0 ? Math.floor(th / 360 + .02) * 360 : Math.ceil(th / 360 - .02) * 360, gan = Math.round(th / 360) * 360, dich = Math.abs(gan - a) < 60 ? gan : z; world.tween(Math.max(120, Math.abs(dich - a) * 2.2), (k) => { if (!F.panel.isConnected) return; th = a + (dich - a) * (1 - (1 - k) ** 2); hien(); if (k >= 1) { xoay(0); later(it.settleMs ?? 350, F.finish); } }); };      // quay trọn vòng thì đồ trở về đúng thế lúc đầu
      giup(F, () => { giupMe = true; let t0 = 0; const s = V ? (chieu || it.chieu || 1) : 1, con = V ? (V - p) * 360 + lui : (() => { const l = D.map((d) => { const c = ((d * buoc - th) % 360 + 360) % 360; return c > 180 ? c - 360 : c; }); return l.sort((x, y) => Math.abs(x) - Math.abs(y))[0]; })(), ms = V ? (V - p) * (it.vongMs || 1100) + 300 : 500 + Math.abs(con) * 5; if (V && !chieu) chieu = s; const muc = V ? con * s : con; world.tween(ms, (k) => { if (!F.panel.isConnected || F.done || coi) return; const u = V ? k : muot(k); them(muc * (u - t0) + (V && k >= 1 ? s * .01 : 0)); t0 = u; if (k >= 1 && !coi) { giupMe = false; if (V) { if (vong >= V) ve(); } else { th = ni * buoc; hien(); dung(); } } }); });
      window.__drive = (k) => { giupMe = true; const g = V ? k * V * 360 : k * D[0] * buoc; xoay(g / 360); drv(k); };
    },

    // ───────── gõ theo nhóm
    nhip(ctx, b, it) {
      const N = it.so, M = it.nhom || N, hang = el('span', 'kb-nhip'), F = frame(ctx, b, it, { extra: hang }), cham = []; let nh = null; for (let i = 0; i < N; i++) { if (i % M === 0) { nh = el('span'); hang.append(nh); } const c = el('i', i % M === 0 ? 'dau' : ''); nh.append(c); cham.push(c); } if (N > 16) hang.classList.add('nho'); cham[0].classList.add('toi');
      const vat = it.vat || (typeof it.at === 'string' ? it.at.split('/')[0] : null), w = vat && world.props[vat]?.__wrap, s0 = w ? (w.__s0 ||= w.getLocalScale().x) : 1; let n = 0, lan = 0, im = 0, nen = 0, vn = 0, tuNhun = 0;
      const pad = F.pad(it.at, { size: it.size || 124, cls: 'kb-go', trong: true }); giu(F, () => world.pos(it.at)); if (w) F.addClean(() => w.setLocalScale(s0, s0, s0));
      const go = () => { if (F.done || n >= N) return; const dau = n % M === 0; cham[n].classList.remove('toi'); cham[n].classList.add('on'); n++; cham[n]?.classList.add('toi'); im = 0; vn += dau ? 5.2 : 3.4; tieng(dau ? 'tung' : 'cac'); pad.classList.remove('kb-nay'); void pad.offsetWidth; pad.classList.add('kb-nay'); for (const c of it.each || []) run(c); it.onGo?.(n, api); if (n % M === 0) { hang.children[n / M - 1].classList.add('du'); for (const c of dsach(it.eachNhom, n / M - 1)) run(c); } if (n >= N) { pad.remove(); later(it.settleMs ?? 900, F.finish); } };
      motNgon(pad, { xuong: () => { F.busy = true; F.touch(); const t = performance.now(); if (t - lan < 70) return; lan = t; go(); } });
      chay(F, (dt, t) => { im += dt; if (im > 4.5 && n < N && t - tuNhun > 1.5) { tuNhun = t; vn += 2.6; pad.classList.remove('kb-nay'); void pad.offsetWidth; pad.classList.add('kb-nay'); } const k = Math.max(1, Math.ceil(dt / .016)); for (let i = 0; i < k; i++) { vn += (-nen * 420 - vn * 15) * dt / k; nen += vn * dt / k; } if (w) { const q = kep(nen, -.12, .24); w.setLocalScale(s0 * (1 + q * .55), s0 * (1 - q), s0 * (1 + q * .55)); } });
      giup(F, () => { for (let i = n; i < N; i++) later((i - n) * (it.giupMs || 330) + Math.floor((i - n) / M) * 220, go); });
    },

    // ───────── đèn pin trong màn tối
    denpin(ctx, b, it) {
      const T = it.dich.map((m) => ({ ...m, t: 0, xong: false })), can = T.filter((m) => !m.sai).length, dem = el('span', 'kb-count', `0/${can}`), F = frame(ctx, b, it, { extra: dem }), toi = document.createElement('canvas'), g = toi.getContext('2d'), r = it.r || 92, ms = it.giuMs || 400, NHO = 3; toi.className = 'kb-toi'; shell.append(toi);
      let k = khoang(F), lx = k.w * .5, ly = (k.tren + k.duoi) / 2 + (k.h > k.w ? k.h * .19 : 0), gx = lx, gy = ly, cham = false, n = 0, tu = null, xongHet = false, cu = '';
      // màn tối là một tấm ảnh nhỏ bằng một phần ba màn hình rồi phóng ra, viền sáng vốn mềm nên không thấy vỡ: vẽ lại mỗi khung hình vẫn nhẹ tênh. Chỗ đã tìm thấy thì sáng luôn
      const lo = (x, y, R, a) => { const G = g.createRadialGradient(x, y, 0, x, y, R * 1.4); G.addColorStop(0, `rgba(0,0,0,${a})`); G.addColorStop(.5, `rgba(0,0,0,${a * .97})`); G.addColorStop(.66, `rgba(0,0,0,${a * .72})`); G.addColorStop(.84, `rgba(0,0,0,${a * .22})`); G.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = G; g.fillRect(x - R * 1.5, y - R * 1.5, R * 3, R * 3); };
      const ve = () => {
        const L = T.filter((m) => m.xong && !m.sai).map((m) => [man(m), m.no = Math.min(1, (m.no || 0) + .08)]).filter(([q]) => q), kh = [lx, ly, k.w, k.h, ...L.flatMap(([q, o]) => [...q, o])].map((v) => v.toFixed(1)).join(); if (kh === cu) return; cu = kh; const W = Math.ceil(k.w / NHO), H = Math.ceil(k.h / NHO); if (toi.width !== W || toi.height !== H) { toi.width = W; toi.height = H; }
        g.globalCompositeOperation = 'copy'; g.fillStyle = `rgba(24,20,56,${it.toi ?? .74})`; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'destination-out'; lo(lx / NHO, ly / NHO, r / NHO, 1); for (const [q, o] of L) lo(q[0] / NHO, q[1] / NHO, r * .62 / NHO, .92 * o);
        g.globalCompositeOperation = 'source-over'; const G = g.createRadialGradient(lx / NHO, ly / NHO, 0, lx / NHO, ly / NHO, r / NHO); G.addColorStop(0, 'rgba(255,228,150,.24)'); G.addColorStop(.7, 'rgba(255,228,150,.13)'); G.addColorStop(1, 'rgba(255,228,150,0)'); g.fillStyle = G; g.fillRect(0, 0, W, H); toi.dataset.x = lx.toFixed(1); toi.dataset.y = ly.toFixed(1);
      }, doi = () => { k = khoang(F); cu = ''; }; addEventListener('resize', doi);
      F.addClean(() => { removeEventListener('resize', doi); if (F.done && F.panel.isConnected) { toi.classList.add('tat'); setTimeout(() => toi.remove(), 650); } else toi.remove(); });
      const san = matCham(F, 'kb-san-den'), toiTay = (e) => { const s = shell.getBoundingClientRect(), h = khoang(F); gx = kep(e.clientX - s.left, 0, h.w); gy = kep(e.clientY - s.top - (e.pointerType === 'touch' ? 30 : 0), h.tren - 10, h.duoi + 6); cham = true; };
      motNgon(san, { xuong: (e) => { F.busy = true; F.touch(); toiTay(e); }, di: (e) => { toiTay(e); F.touch(); } });
      const cho = (m) => world.pos(m.d ? { at: m.at, d: m.d } : m.at), man = (m) => { const q = cho(m); if (!q) return null; const [x, y, z] = scr(q), c = canvas.getBoundingClientRect(), s = shell.getBoundingClientRect(); return z > 0 ? [x + c.left - s.left, y + c.top - s.top] : null; };
      T.forEach((m) => { m.pad = F.pad(() => cho(m), { size: m.size || 84, ring: false, cls: 'kb-soi' }); m.pad.style.pointerEvents = 'none'; m.pad.append(el('i')); if (m.sai) m.pad.dataset.sai = 1; }); ve(); giu(F, () => { const m = T.find((q) => !q.xong && !q.sai); return m ? cho(m) : null; });
      const thay = (m) => { m.xong = true; m.pad.classList.remove('sang'); if (m.sai) { for (const c of m.do || []) run(c); F.wrong(); return; } n++; dem.textContent = `${n}/${can}`; m.pad.classList.add('kb-thay'); tieng('keng'); F.touch(); for (const c of m.do || []) run(c); it.onThay?.(n, api); if (n >= can) { xongHet = true; later(it.settleMs ?? 1100, F.finish); } };
      chay(F, (dt, t) => {
        if (tu) { gx = tu[0]; gy = tu[1]; } else if (!cham) { gx = k.w * (.5 + Math.sin(t * .8) * .13); gy = (k.tren + k.duoi) / 2 + Math.sin(t * 1.6) * 16; } const e = 1 - Math.exp(-dt * 16); lx += (gx - lx) * e; ly += (gy - ly) * e; ve(); if (!cham && !tu) return;
        for (const m of T) { if (m.xong) continue; const q = man(m), trong = q && Math.hypot(q[0] - lx, q[1] - ly) < Math.max(46, r * .62); if (trong && !m.t) { for (const c of m.loe || []) run(c); } m.t = trong ? m.t + dt * 1000 : 0; m.pad.classList.toggle('sang', trong); if (m.t >= ms) thay(m); }
      });
      giup(F, () => { const di = () => { if (!F.panel.isConnected || xongHet) return; const m = T.find((q) => !q.xong && !q.sai); if (!m) return; const q = man(m); if (q) tu = q; later(m.t > 0 ? 160 : 260, di); }; di(); });
      window.__drive = null;
    },

    // ───────── nối dây thành cặp
    noi(ctx, b, it) {
      const N = it.cap.length, dem = el('span', 'kb-count', `0/${N}`), F = frame(ctx, b, it, { extra: dem }), NS = 'http://www.w3.org/2000/svg', svg = document.createElementNS(NS, 'svg'), thuTu = it.thuTu || (N < 2 ? [0] : N === 2 ? [1, 0] : it.cap.map((_, i) => (i * (N % 2 ? 2 : N - 1) + 1) % N)); svg.setAttribute('class', 'kb-day'); shell.append(svg); let n = 0, chon = null, soi = null;
      const the = (o, i, ben) => { const c = { ...o, i, ben, dap: it.cap[i].dap ?? `#${i}`, xong: false }; c.n = c.prop && !c.chu ? F.pad(c.d ? { at: c.prop, d: c.d } : c.prop, { size: c.size || 88, cls: 'kb-the3', trong: true }) : el('div', `pm-erase-pad kb-the ${ben ? 'kb-den' : 'kb-tu'}`, c.chu); if (c.chu) { shell.append(c.n); F.pads.push(c.n); } c.n.dataset.dap = c.dap; c.n.dataset.ben = ben; return c; }, A = it.cap.map((m, i) => the(m.tu, i, 0)), B = thuTu.map((i) => the(it.cap[i].den, i, 1)), all = [...A, ...B];
      F.addClean(() => svg.remove());
      // thẻ chữ không ghi `at` thì tự xếp: cầm ngang hai hàng trên dưới, cầm dọc hai cột; chừa bảng số góc trên phải
      const xep = () => {
        const k = khoang(F), so = document.querySelector('.kb-so:not([hidden])')?.getBoundingClientRect(), doc = k.h > k.w; let tren = k.tren + 8, phai = k.w - 12; const duoi = k.duoi - 8; if (so && so.width && so.bottom - k.sy > tren) { if (doc) tren = Math.max(tren, so.bottom - k.sy + 8); else phai = so.left - k.sx - 10; }
        for (const L of [A, B]) { const M = L.filter((c) => c.chu && !c.at); M.forEach((c, i) => { const w = c.n.offsetWidth, h = c.n.offsetHeight; if (doc) { c.x = L === A ? Math.max(w / 2 + 10, k.w * .23) : Math.min(k.w - w / 2 - 10, k.w * .77); c.y = tren + (duoi - tren) * (i + .5) / M.length; } else { const r = L === A ? phai : k.w - 12, bk = Math.min((r - 12) / M.length, 190), x0 = Math.max(12, Math.min(r - bk * M.length, k.w / 2 - bk * M.length / 2)); c.x = x0 + bk * (i + .5); c.y = L === A ? tren + h / 2 : duoi - h / 2; } }); }
        for (const c of all) if (c.chu && c.at) { const q = world.pos(c.at); if (!q) continue; const [x, y] = scr(q), v = canvas.getBoundingClientRect(), w = c.n.offsetWidth / 2 + 8, h = c.n.offsetHeight / 2; c.x = kep(x + v.left - k.sx, w, k.w - w); c.y = kep(y + v.top - k.sy, tren + h, duoi - h); }
        for (const c of all) if (c.chu) c.n.style.transform = `translate(${(c.x - c.n.offsetWidth / 2).toFixed(1)}px,${(c.y - c.n.offsetHeight / 2).toFixed(1)}px)`;
      };
      const tam = (c) => { const r = c.n.getBoundingClientRect(), s = shell.getBoundingClientRect(); return [r.left + r.width / 2 - s.left, r.top + r.height / 2 - s.top]; };
      const day = () => { const g = document.createElementNS(NS, 'g'); g.P = [0, 1, 2].map((i) => { const p = document.createElementNS(NS, 'path'); p.setAttribute('class', `d${i}`); g.append(p); return p; }); g.C = [0, 1].map(() => { const c = document.createElementNS(NS, 'circle'); c.setAttribute('r', 9); g.append(c); return c; }); svg.append(g); return g; };
      const veDay = (g, a, z, lac = 0) => { const L = Math.hypot(z[0] - a[0], z[1] - a[1]), v = Math.min(46, 12 + L * .13), nx = L ? -(z[1] - a[1]) / L : 0, d = `M${a[0].toFixed(1)} ${a[1].toFixed(1)}Q${((a[0] + z[0]) / 2 + nx * lac).toFixed(1)} ${((a[1] + z[1]) / 2 + v + lac).toFixed(1)} ${z[0].toFixed(1)} ${z[1].toFixed(1)}`; g.P.forEach((p) => p.setAttribute('d', d)); [a, z].forEach((q, i) => { g.C[i].setAttribute('cx', q[0].toFixed(1)); g.C[i].setAttribute('cy', q[1].toFixed(1)); }); };
      const Day = [], bat = (g, c, z) => { g.setAttribute('class', 'sai'); tieng('phut'); const a = tam(c), t0 = performance.now(), f = () => { if (!g.isConnected) return; const k = Math.min(1, (performance.now() - t0) / 420), e = 1 - k, o = Math.cos(k * 9) * e * e; veDay(g, a, [a[0] + (z[0] - a[0]) * Math.max(0, o), a[1] + (z[1] - a[1]) * Math.max(0, o)], Math.sin(k * 26) * 26 * e); if (k < 1) requestAnimationFrame(f); else g.remove(); }; f(); };
      const lacThe = (c) => { const x = c.chu ? c.n : null; if (x) { x.classList.remove('lac'); void x.offsetWidth; x.classList.add('lac'); } };
      const noiVao = (a, z, g) => {      // a, z: hai thẻ khác bên
        if (a.dap !== z.dap) { bat(g, a, tam(z)); lacThe(z); for (const c of it.saiDo || []) run(c); F.wrong(); return; }
        a.xong = z.xong = true; for (const c of [a, z]) c.n.classList.add('kb-xong'); g.setAttribute('class', 'dung'); Day.push([g, a, z]); veDay(g, tam(a), tam(z)); tieng('keng'); n++; dem.textContent = `${n}/${N}`; F.touch(); const t = a.ben ? z : a; for (const c of it.cap[t.i].do || []) run(c); it.onNoi?.(n, api); if (n >= N) later(it.settleMs ?? 1300, F.finish);
      };
      const bo = () => { chon?.n.classList.remove('kb-chon'); chon = null; }, gan = (x, y, c0) => { let r = null, m = 1e9; for (const c of all) { if (c.xong || c.ben === c0.ben) continue; const q = c.n.getBoundingClientRect(), dx = Math.max(q.left - x, 0, x - q.right), dy = Math.max(q.top - y, 0, y - q.bottom), d = Math.hypot(dx, dy); if (d < (it.hut || 26) && d < m) { m = d; r = c; } } return r; };
      for (const c of all) { let g = null, x0 = 0, y0 = 0, xa = 0; motNgon(c.n, {
        xuong: (e) => { if (c.xong || F.done || soi) return; F.busy = true; F.touch(); x0 = e.clientX; y0 = e.clientY; xa = 0; if (chon && chon.ben !== c.ben) { const a = chon; bo(); const d = day(); veDay(d, tam(a), tam(c)); noiVao(a, c, d); return; } bo(); chon = c; c.n.classList.add('kb-chon'); g = day(); soi = c; veDay(g, tam(c), tam(c)); },
        di: (e) => { if (!g) return; xa = Math.max(xa, Math.hypot(e.clientX - x0, e.clientY - y0)); const s = shell.getBoundingClientRect(), z = gan(e.clientX, e.clientY, c); for (const o of all) o.n.classList.toggle('kb-gan', o === z); veDay(g, tam(c), z ? tam(z) : [e.clientX - s.left, e.clientY - s.top]); F.touch(); },
        len: (e) => { if (!g) return; const d = g, z = xa < 10 ? null : gan(e.clientX, e.clientY, c), s = shell.getBoundingClientRect(); g = null; soi = null; for (const o of all) o.n.classList.remove('kb-gan'); if (z) { bo(); noiVao(c, z, d); } else if (xa < 10) d.remove(); else { bo(); bat(d, c, [e.clientX - s.left, e.clientY - s.top]); } } }); }      // chạm nhẹ một thẻ rồi chạm thẻ kia cũng nối được
      giu(F, () => { const L = all.filter((c) => !c.xong && (c.prop || c.at)).map((c) => world.pos(c.at || c.prop)).filter(Boolean); return L.length ? [0, 1, 2].map((i) => L.reduce((t, q) => t + q[i], 0) / L.length) : null; });
      xep(); requestAnimationFrame(xep); chay(F, () => { if (all.some((c) => !c.chu || c.at) || Day.length) { xep(); for (const [g, a, z] of Day) veDay(g, tam(a), tam(z)); } }); const iv = setInterval(xep, 400); F.addClean(() => clearInterval(iv));
      giup(F, () => { bo(); const L = A.filter((c) => !c.xong); L.forEach((c, i) => later(i * 1000, () => { if (c.xong) return; const z = B.find((o) => !o.xong && o.dap === c.dap); if (!z) return; const g = day(), a = tam(c), e = tam(z); world.tween(520, (k) => { if (!F.panel.isConnected) return; veDay(g, a, [a[0] + (e[0] - a[0]) * muot(k), a[1] + (e[1] - a[1]) * muot(k)]); if (k >= 1) noiVao(c, z, g); }); })); });
      window.__drive = null;
    },
  };
  return R;
}
