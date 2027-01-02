// Tay nghề chung: các hàm hay dùng trong `calls` của chương, gọi thẳng ['call', 'ten', …], không phải khai. Chương khai trùng tên trong `calls` thì bản của chương thắng.
// Danh sách và ví dụ: TRO-CHOI.md. Hàm nào cũng nhận ctx = { run, later, cast, world, now, script } ở đầu; now = true (nhảy tới câu) thì đặt ngay trạng thái cuối.
// Dùng trong mã của chương:  import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';   T.gan(ctx, 'mu', 'deo', 'head', [0, .2, 0])
import { lenXe, thaXe, chayXe } from './xe.js?v=1';
const D2R = Math.PI / 180, muot = (t) => t * t * (3 - 2 * t), Q = {};
const xz = (ctx, t) => (Array.isArray(t) ? (t.length === 3 ? [t[0], t[2]] : t) : ctx.cast.actors[t] ? [ctx.cast.actors[t].curX, ctx.cast.actors[t].curZ] : (() => { const p = t && ctx.world.pos(t); return p ? [p[0], p[2]] : null; })());
const huong = (a, f) => (f ? Math.atan2(f[0] - a.curX, f[1] - a.curZ) * 180 / Math.PI : a.curYaw);
const dangCung = (a, c) => { a.__dang = { from: c, to: c, t0: -1e9, ms: 1 }; };      // giữ người ở đúng một dáng ngay lúc này (shared/deo.js vẽ)
const nut = (ctx, ref) => { const e = ctx.world.P.node(ref); if (!e) console.error('TAY_NGHE_NO_PROP', ref); return e; };
const thaTay = (ctx, e) => { for (const o of Object.values(ctx.cast.actors)) if (o.heldProp?.ent === e) ctx.cast.releaseProp(o.spec.id); };
const banKinh = (e) => { let r = 0; for (const c of e.findComponents('render')) for (const m of c.meshInstances) { const h = m.aabb.halfExtents; r = Math.max(r, Math.min(h.x, h.y, h.z)); } return r || .06; };
// chỗ vành mũ nằm trên đầu từng bạn: [cao tính từ khớp đầu (m), cỡ vương miện], đo trên lưới của mẫu. Bạn không có tên ở đây thì ước theo chiều cao
const DAU = { com: [.350, 1.3], deo: [.196, .9], deoem: [.180, 1], bedeo: [.182, .85], nep: [.328, 1.15], khoai: [.382, 1.15], na: [.365, 1.1], ngo: [.366, 1], en: [.366, 1.1], dau: [.364, 1.1], ot: [.368, 1.2], mo: [.408, 1.15], mit: [.312, 1.05], op: [.400, 1.2], tien: [.336, 1.1], ongrua: [.428, 1.05], besao: [.160, .8], bin: [.283, 1.15], tanaka: [.408, 1.15], ba: [.300, .95], me: [.225, .95], du: [.165, .9] };
const dau = (a) => DAU[a.spec.id] || DAU[String(a.spec.url || '').split('?')[0].split('/').pop().replace('.glb', '')] || [(a.spec.height || .9) * .42, 1.1];

export const TAY_NGHE = {
  // ['call','gan', prop, ai, khớp, [x,y,z], [rx,ry,rz], cỡ]   gắn đồ vào khớp người (head, spine, armA, armB, legA…), đi theo mọi cử động. Đo bằng mét, tính từ khớp
  gan(ctx, key, id, khop = 'head', d = [0, 0, 0], r = [0, 0, 0], co = 1) {
    const { world, cast } = ctx, e = nut(ctx, key), a = cast.actors[id], h = a?.bones?.[khop]?.e; if (!e || !h) { if (e) console.error('GAN?', id, khop); return null; }
    thaTay(ctx, e); const k = 1 / a.normScale; e.enabled = true; e.__touched = true; e.__anim = null; world.unfade?.(e); if (e.parent !== h) e.reparent(h); e.setLocalScale(k * co, k * co, k * co); e.setLocalPosition(d[0] * k, d[1] * k, d[2] * k); e.setLocalEulerAngles(...r); return e;
  },
  // ['call','doi', prop, ai, { lech, cao, d, co }]   đội đồ lên đầu, chỗ và cỡ có sẵn cho từng bạn. lech = độ lệch sang bên, cao = nhích lên (m)
  doi(ctx, key = 'vuongmien', id = 'deoem', o = {}) {
    const a = ctx.cast.actors[id]; if (!a) return; const m = dau(a), lech = o.lech || 0, model = ctx.world.defs[key]?.model || key, co = o.co ?? m[1], d = o.d || [-lech * .0036 * co, m[0] - Math.abs(lech) * .0008 + (o.cao || 0), .004];
    const e = TAY_NGHE.gan(ctx, key, id, 'head', d, [lech ? 4 : 0, 0, lech], co); if (e && model === 'vuongmien') for (const n of ['to', 'gap', 'mu']) { const q = e.findByName(n); if (q) q.enabled = n === 'mu'; }
  },
  // ['call','phong', ai, k, ms, { prop: 'bung', d, co, mau }]   bụng phồng: k = 0 xẹp … 1 tròn như bóng
  phong(ctx, id, k, ms = 420, o = {}) {
    const { world, cast, now } = ctx, a = cast.actors[id], key = o.prop || 'bung', H = (a?.spec.height || .5) / .5, d = o.d || [0, .035 * H, .022 * H], e = TAY_NGHE.gan(ctx, key, id, 'spine', d); if (!e) return; const s0 = now ? k : (a.__no || 0), S = H * (o.co || 1) / a.normScale, n = 1 / a.normScale, me = a.__noT = {}; a.__no = k;
    if (o.mau) for (const c of e.findComponents('render')) for (const m of c.meshInstances) { m.material.diffuseVertexColor = false; m.material.diffuse = new pc.Color().fromString(o.mau); m.material.__d0 = null; m.material.update(); }
    const dat = (v, w = 0) => { const s = S * (.62 + .74 * v); e.enabled = v > .02; e.setLocalScale(s * (1 + w), s * (1 - w), s * (1 + w)); e.setLocalPosition(d[0] * n, (d[1] - (.005 + .026 * v) * H) * n, (d[2] + (.038 * v - .010) * H) * n); };
    if (now || !ms) { dat(k); return; } world.tween(ms, (t) => { if (a.__noT !== me) return; const q = 1 + Math.sin(t * Math.PI * 3) * (1 - t) * .1; dat((s0 + (k - s0) * muot(t)) * q, Math.sin(t * Math.PI * 4) * (1 - t) * .1); });
  },
  // ['call','lac', ai, { deg, hz, ms, tho, s, r, y }]   nghiêng ngả tại chỗ; tho = phập phồng; s, r, y = dáng nền (như 'dang')
  lac({ cast, world, now }, id, o = {}) {
    const a = cast.actors[id]; if (!a) return; const { deg = 8, hz = 2, ms = 1500, tho = 0 } = o, s = o.s || [1, 1, 1], r = o.r || [0, 0, 0], y = o.y || 0; if (now) { if (o.s) dangCung(a, { s, r, y }); return; } const me = a.__lac = {}; let mine = null;
    world.tween(ms, (k) => { if (a.__lac !== me || a.__bay || (mine && a.__dang !== mine)) return; const t = k * ms / 1000, f = Math.min(1, t * 5, (1 - k) * 5), w = Math.sin(t * hz * 2 * Math.PI) * f, h = w * tho; dangCung(a, { s: [s[0] * (1 - h * .5), s[1] * (1 + h), s[2] * (1 - h * .5)], r: [r[0], r[1], r[2] + (r[0] ? 0 : w * deg)], y: y + (r[0] ? Math.abs(w) * deg * .0016 : 0) }); mine = a.__dang; });
  },
  // ['call','lan', ai, ms, số vòng]   lộn vòng như quả bóng; đặt cạnh ['walk', ai, …] thì vừa đi vừa lăn
  lan({ cast, world, now }, id, ms = 1500, vong = 2) {
    const a = cast.actors[id]; if (!a || now) return; const me = a.__lac = {}, h = (a.spec.height || .5) * .42; let mine = null;
    world.tween(ms, (k) => { if (a.__lac !== me || a.__bay || (mine && a.__dang !== mine)) return; const b = k >= 1 ? 0 : 1, t = vong * 360 * (k < .5 ? k * k + k * .5 : 1 - (1 - k) * (1 - k) - (1 - k) * .5); dangCung(a, { s: [1 + .1 * b, 1 - .14 * b, 1 + .1 * b], r: [b ? t % 360 : 0, 0, 0], y: h * (1 - Math.cos(t * D2R)) * b }); mine = a.__dang; });
  },
  // ['call','nhay', ai, [x,z], quay mặt, ms, cao, [lệnh khi đáp]]   nhảy phốc một cái theo đường cong (lên bục, xuống thuyền, qua khay)
  nhay(ctx, id, to, face, ms = 620, cao = .42, xong = null) {
    const { world, cast, now, run } = ctx, a = cast.actors[id]; if (!a) return; a.__lac = null; a.__dang = a.__dangNow = null; const dat = (x, z, yaw) => cast.setActorImmediate(id, { x, z, yaw, pose: 'idle', ignoreCollisions: true }), dap = () => { if (typeof xong === 'function') xong(); else for (const c of xong || []) run(c, now); };
    if (now) { dat(to[0], to[1], 0); a.goalYaw = a.curYaw = huong(a, xz(ctx, face)); a.holder.setLocalPosition(0, 0, 0); if (typeof xong !== 'function') dap(); return; }
    const x0 = a.curX, z0 = a.curZ, y0 = world.heightFn(x0, z0), y1 = world.heightFn(to[0], to[1]), yaw = Math.atan2(to[0] - x0, to[1] - z0) / D2R, me = a.__hop = {};
    world.tween(ms, (k) => { if (a.__hop !== me) return; const x = x0 + (to[0] - x0) * k, z = z0 + (to[1] - z0) * k; dat(x, z, yaw); a.holder.setLocalPosition(0, k >= 1 ? 0 : y0 + (y1 - y0) * k + Math.sin(Math.PI * k) * cao - world.heightFn(x, z), 0); if (k >= 1) { a.goalYaw = huong(a, xz(ctx, face)); a.__hop = null; dap(); } });
  },
  // ['call','tung', prop, [[x,y,z],…], { ms, cao, co }]   đồ nảy tưng tưng mãi qua các điểm, tới khi có lệnh khác (put, an, gom, hide, keu…)
  tung(ctx, key, diem, o = {}) {
    const { world, now, run } = ctx, e = nut(ctx, key), S = diem?.map((p) => world.pos(p)), { ms = 760, cao = .42, co = 1 } = o; if (!e || !S?.length) return; thaTay(ctx, e); if (e.parent !== world.root) { const q = e.getPosition().clone(); e.reparent(world.root); e.setPosition(q); } e.enabled = true; e.__touched = true; const me = e.__anim = {}; if (now) e.setPosition(...S[0]); const p = e.getPosition(), P0 = [p.x, p.y, p.z];
    world.tween(3e5, (k) => { if (e.__anim !== me) return; if (!e.enabled) { e.__anim = null; return; } const t = k * 3e5 / ms, i = Math.floor(t), u = t - i, f = i ? S[(i - 1) % S.length] : P0, g = S[i % S.length], q = Math.pow(Math.abs(Math.cos(Math.PI * u)), 6) * .2, h = Math.max(cao, cao + (g[1] - f[1]) * .5); e.setPosition(f[0] + (g[0] - f[0]) * u, f[1] + (g[1] - f[1]) * u + Math.sin(Math.PI * u) * h, f[2] + (g[2] - f[2]) * u); e.setLocalScale(co * (1 + q), co * (1 - q), co * (1 + q)); e.setLocalEulerAngles(0, t * 70, Math.sin(Math.PI * 2 * u) * 13); });
  },
  // ['call','an', prop, ai, { ms, no, then }]   đồ bay cong vào miệng rồi biến mất; no = bụng phồng tới đâu (như 'phong'); then = lệnh chạy khi nuốt xong
  an(ctx, key, id, o = {}) {
    const { world, cast, now, run } = ctx, e = nut(ctx, key), a = cast.actors[id], ms = o.ms || 620; if (!e || !a) return; const phong = () => { if (o.no !== undefined) run(['call', 'phong', id, o.no], now); }, het = () => { e.enabled = false; e.__anim = null; e.setLocalScale(1, 1, 1); phong(); for (const c of o.then || []) run(c, now); }; if (now) { het(); return; }
    thaTay(ctx, e); if (e.parent !== world.root) { const q = e.getPosition().clone(); e.reparent(world.root); e.setPosition(q); e.setLocalScale(1, 1, 1); } e.enabled = true; const me = e.__anim = {}, p = e.getPosition().clone(), s0 = e.getLocalScale().x, m = () => (a.bones?.mouth?.e || a.bones?.head?.e || a.wrap).getPosition(); run(['pose', id, 'gasp']);
    world.tween(ms, (k) => { if (e.__anim !== me) return; const q = m(), f = k * k * (2 - k), s = s0 * (k < .72 ? 1 : 1 - (k - .72) * 2.2); e.setPosition(p.x + (q.x - p.x) * f, p.y + (q.y - .03 - p.y) * f + Math.sin(Math.PI * k) * .42, p.z + (q.z + .05 - p.z) * f); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, 0, -300 * k); if (k >= 1) { het(); run(['emit', 'star', { at: id, d: [0, .02, .12] }, { n: 5 }]); run(['nhun', id, .07, 1, 380]); run(['pose', id, 'idle']); } });
  },
  // ['call','tan', ['bi1','bi2',… hoặc 'bi/b1'…], từ đâu, [[x,z],…], { nem, tre, ms, r }]   đồ bắn ra, rơi, lăn về chỗ riêng của từng món. nem = bắn cao (m)
  tan(ctx, keys, tu, den, o = {}) {
    const { world, now } = ctx, { nem = .5, tre = 45 } = o, c = tu ? world.pos(tu) : null; Q.a ||= new pc.Quat(); Q.b ||= new pc.Quat(); Q.v ||= new pc.Vec3();
    keys.forEach((key, i) => {
      const e = nut(ctx, key), g = den[i]; if (!e) return; if (!g) { e.enabled = false; return; } const x = g[0], z = g[g.length - 1]; if (!String(key).includes('/')) { thaTay(ctx, e); if (e.parent !== world.root) { e.reparent(world.root); e.setLocalScale(1, 1, 1); } } e.enabled = true; e.__touched = true; const r = o.r ?? banKinh(e), dat = (X, Z) => world.heightFn(X, Z) + r, me = e.__anim = {}; if (now) { e.setPosition(x, dat(x, z), z); return; }
      const O = c || (() => { const p = e.getPosition(); return [p.x, p.y, p.z]; })(), ms = (o.ms || 1500) + (i * 137) % 500, cho = i * tre / ms, T = nem > .2 ? .42 : .16; let lx = O[0], lz = O[2]; if (cho) e.enabled = false;
      world.tween(ms * (1 + cho), (q) => { if (e.__anim !== me) return; const k = q * (1 + cho) - cho; if (k <= 0) return; e.enabled = true; const f = 1 - (1 - k) ** 2.2, X = O[0] + (x - O[0]) * f, Z = O[2] + (z - O[2]) * f, y1 = dat(X, Z); let Y = y1; if (k < T) { const u = k / T; Y = O[1] + (y1 - O[1]) * u * u + Math.sin(Math.PI * u) * nem * (.6 + (i % 4) * .18); } else if (k < T + .22) Y = y1 + Math.sin(Math.PI * (k - T) / .22) * nem * .22; e.setPosition(X, Math.max(y1, Y), Z); const dx = X - lx, dz = Z - lz, d = Math.hypot(dx, dz); if (d > 1e-5) { Q.v.set(dz / d, 0, -dx / d); Q.b.setFromAxisAngle(Q.v, d / r / D2R); e.setRotation(Q.a.mul2(Q.b, e.getRotation())); } lx = X; lz = Z; });
    });
  },
  // ['call','gom', prop hay [prop…], vào đâu, { ms, tre, cao }]   từng món bay vào một chỗ (rổ, túi, miệng hũ) rồi ẩn
  gom(ctx, keys, vao, o = {}) {
    const { world, now, run } = ctx, { ms = 360, tre = 90, cao = .3 } = o; [].concat(keys).forEach((key, i) => { const e = nut(ctx, key); if (!e || !e.enabled) return; if (now) { e.enabled = false; e.__anim = null; return; } if (!String(key).includes('/')) thaTay(ctx, e); const me = e.__anim = {}, cho = i * tre / ms; let p = null; world.tween(ms * (1 + cho), (q) => { if (e.__anim !== me) return; const k = q * (1 + cho) - cho; if (k < 0) return; p ||= e.getPosition().clone(); const c = world.pos(vao); e.setPosition(p.x + (c[0] - p.x) * k, p.y + (c[1] - p.y) * k + Math.sin(Math.PI * k) * cao, p.z + (c[2] - p.z) * k); if (k >= 1) { e.enabled = false; e.__anim = null; run(['emit', 'sparkle', vao, { n: 5 }]); } }); });
  },
  // ['call','om', ai, ms, { tay: 'armB', goc: -66, vo: 1 }]   đưa một tay vòng qua vai bạn, vỗ vỗ. Tay dài ra thì thêm ['gian', ai, { tay: 3 }]. ms = 0: buông
  om({ cast, world, now }, id, ms = 2400, o = {}) {
    const a = cast.actors[id], k0 = o.tay || 'armB', b = a?.bones?.[k0]; if (!b) return; const g = b.__bq0 ||= b.bq.clone(), me = a.__om = {}, q = new pc.Quat(), goc = o.goc ?? -66, dau_ = k0 === 'armA' ? -1 : 1; b.bq = g.clone(); if (now || !ms) return;
    world.tween(ms, (k) => { if (a.__om !== me) return; if (k >= 1) { b.bq = g.clone(); return; } const t = k * ms / 1000, f = Math.min(1, t * 3, (1 - k) * 6); q.setFromEulerAngles(4 * f, 0, dau_ * (goc + Math.max(0, Math.sin(t * 7)) * 6 * (o.vo ?? 1)) * f); b.bq = q.clone().mul(g); });
  },
  // ['call','keu', prop hay prop/nút, { co, cao, sang }]   vật nhún nhảy, sáng nhấp nháy gọi bé tới. Mỗi lúc một vật; ['call','keu', 0] là thôi
  keu(ctx, ref, o = {}) {
    const { world, now, run } = ctx, cu = world.__keuChung; if (cu) { world.__keuChung = null; cu.dep(); } if (!ref || now) return; const e = nut(ctx, ref); if (!e) return; const p = e.getLocalPosition().clone(), s = e.getLocalScale().clone(), { co = .10, cao = .05, sang = .45 } = o, me = world.__keuChung = { dep() { if (e.__anim && e.__anim !== me && !String(ref).includes('/')) return; e.setLocalPosition(p); e.setLocalScale(s); if (sang) run(['glow', ref, 0, 0]); } }; if (!String(ref).includes('/')) e.__anim = me; let l = -1;
    world.tween(3e5, (k) => { if (world.__keuChung !== me) return; if (!e.enabled || (!String(ref).includes('/') && e.__anim !== me)) { world.__keuChung = null; if (sang) run(['glow', ref, 0, 0]); return; } const t = k * 300, h = Math.abs(Math.sin(t * 5.4)), q = Math.pow(1 - h, 3); e.setLocalPosition(p.x, p.y + h * cao, p.z); e.setLocalScale(s.x * (1 + co * q), s.y * (1 - co * q), s.z * (1 + co * q)); const n = Math.floor(t * 12); if (sang && n !== l) { l = n; run(['glow', ref, h * sang, 0]); } });
  },
  // ['call','chop', prop, 1]   hai con mắt (matdu, hay đồ nào có nút `mo` và `nham`) hiện ra rồi chớp chớp mãi; ['call','chop', prop, 0] là tắt
  chop(ctx, key, on = 1) {
    const { world, now, run } = ctx, e = nut(ctx, key), m = e?.findByName('mo'), n = e?.findByName('nham'), me = e ? (e.__chop = {}) : null; if (!e) return; if (!on) { e.enabled = false; return; } const moi = !e.enabled; e.enabled = true; e.__touched = true; if (m) m.enabled = true; if (n) n.enabled = false; if (now || !m || !n) return; if (moi) run(['size', key, 1, 260, .2]);
    const pha = String(key).split('').reduce((t, c) => t + c.charCodeAt(0), 0) % 17 / 7; world.tween(3e5, (k) => { if (e.__chop !== me) return; const t = (k * 300 + pha) % 2.6, nh = (t > 1.05 && t < 1.18) || (t > 1.36 && t < 1.48); m.enabled = !nh; n.enabled = nh; });
  },
  // xe cộ, thuyền, giỏ bay: xem đầu shared/xe.js
  ngoi({ world, cast }, key, ai = {}) { const e = world.P.node(key); if (!e) { console.error('NGOI?', key); return; } for (const [id, cho] of Object.entries(ai)) { const a = cast.actors[id]; if (a) lenXe(e, world.defs[key]?.model || key, a, cho); } },
  xe(ctx, key, pts, ms = 2000, o = {}) { chayXe(ctx, key, pts, ms, o); },
  xuong(ctx, id, to, face, xong = null) { const a = ctx.cast.actors[id]; if (!a) return; thaXe(a); TAY_NGHE.nhay(ctx, id, to, face, 560, .3, xong); },
  // ['call','bando', NN, ai, { moi }]   mở Tấm Bản Đồ Kỳ Thú: ai đó cầm trước ngực (bỏ trống thì chỉ đổi hình), các nơi của chương trước đã vẽ sẵn, nơi thứ NN chưa có. Rồi ['call','ve', NN] cho nét mực tự vẽ
  bando(ctx, n, ai = 'com', o = {}) { const { world, run, now } = ctx, e = nut(ctx, 'bando'); if (!e) return; for (let k = 1; k <= 11; k++) { const q = e.findByName(`d${String(k).padStart(2, '0')}`); if (q) q.enabled = k < n || (k === n && Boolean(o.moi)); } e.enabled = true; e.__touched = true; if (ai) { run(['hold', ai, 'bando']); if (!now) run(['pose', ai, 'holdShow', o.mat || [ctx.cast.actors[ai].curX, 3]]); } },
  ve(ctx, n, ms = 1500) { const { run, now, world } = ctx, k = `bando/d${String(n).padStart(2, '0')}`, e = nut(ctx, k); if (!e) return; e.enabled = true; if (now) { run(['size', k, 1, 0], true); return; } run(['size', k, 1, ms, .02]); run(['emit', 'sparkle', k, { ms, rate: 16, area: [.09, .08, .02] }]); run(['delay', ms, ['emit', 'star', k, { n: 8 }]]); },
};

