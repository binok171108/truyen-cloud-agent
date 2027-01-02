// Chương 5 · Chong chóng mắc trên cây.  a: phố Lịch Nhỏ, tháp đồng hồ quyển lịch (x -13) · b: cây phượng cao nhất, hàng rào trường (x 0) · c: trường làng hai lớp mái (x 11.5)
const A = -13, B = 0, C = 11.5, D2R = Math.PI / 180;
const khung = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
// ── chong chóng mắc ở chạc cành cao nhất, chiếc lông chim cạnh đó
const MAC = [-0.97, 3.13, -1.88], RMAC = [-6, 0, 13], LONG = [-0.40, 3.10, -2.02], RLONG = [0, 18, 52];
const mac = [['put', 'chongchong', MAC, RMAC, 0, 0], ['size', 'chongchong/canh', 1.4, 0], ['show', 'longchim']];      // trên cây xa máy: cánh to hơn một chút cho bé thấy
// ── thang, sào: lúc đầu dựa hàng rào, sau đặt dưới cành
const THANG0 = [3.02, 0.02, -3.30], THANG = [-0.28, 0.02, -1.36], SAO0 = [4.12, 0.66, -3.30], RSAO0 = [-9, 0, -4], BUC = 0.535;
const NAM = [-0.55, 1.52, -1.08];                       // chỗ tay cô nắm sào khi đứng trên thang
const KHEU = [-26.8, 0, 12.7], HA = [-6, 0, 64];         // cây sào lúc móc tới chong chóng, lúc còn hạ
const ROTAY = [-2.35, 0.42, -0.35], MAT = [-1.05];
// ── vòng tròn ở sân trường: bạn nhỏ đứng phía trước, người cao ở sau
const V0 = [11.9, -1.2], VR = 1.07, VONG = ['lichnho', 'nhim', 'bap', 'covi', 'com', 'may', 'ti'];
const GOC0 = 25.7;      // chừa khe phía máy quay cho thấy chong chóng ở giữa
const choVong = (i, goc = 0, r = VR) => { const a = (i * 360 / 7 + GOC0 + goc) * D2R; return [V0[0] + r * Math.sin(a), V0[1] + r * Math.cos(a)]; };
const vaoVong = (v = 1.6) => VONG.map((id, i) => ['walk', id, choVong(i), i ? [V0[0] * 0.55 + choVong(i)[0] * 0.45, V0[1] + 1.6] : [V0[0], 3], v]);
const gio = (v) => ['call', 'gio', v], khoc = (v) => ['call', 'khoc', v];

const calls = {
  // gió: chong chóng quay, gà gió xoay, quần áo, cờ, tờ lịch phất phơ. v = sức gió 0..1.5
  gio({ world, now }, v = 1) {
    world.__gio = v; if (now) world.__gioMem = v; if (world.__gioOn) return; world.__gioOn = true; world.__gioMem ??= v; const q = new pc.Quat(), nut = (r) => world.P.node(r), goc = (e) => e.__goc ||= e.getLocalRotation().clone(), quay = {};
    const CC = ['cc1', 'cc2', 'cc3', 'cc4'].flatMap((k) => ['c1', 'c2', 'c3'].map((n) => `${k}/${n}`)); let t0 = 0;
    world.tween(3e6, (k) => {
      const t = k * 3000, dt = Math.min(0.1, t - t0); t0 = t; const g = world.__gioMem += (world.__gio - world.__gioMem) * Math.min(1, dt * 1.6);
      const xoay = (r, toc) => { const e = nut(r); if (!e) return; const a = goc(e); quay[r] = ((quay[r] || 0) - toc * dt) % 360; e.setLocalRotation(q.setFromEulerAngles(0, 0, quay[r]).clone().mul2(a, q)); };
      CC.forEach((r, i) => xoay(r, (150 + i * 23 % 90) * (0.35 + g))); if (!world.__ccTay) xoay('chongchong/canh', (world.__ccToc ?? 60) * (0.3 + g));
      const nghieng = (r, a, b, c) => { const e = nut(r); if (!e) return; const o = goc(e); e.setLocalRotation(q.setFromEulerAngles(a, b, c).clone().mul2(o, q)); };
      for (let i = 1; i <= 4; i++) nghieng(`dayphoi/v${i}`, -8 - g * 16 + Math.sin(t * 4.1 + i * 1.3) * (6 + 9 * g), 0, Math.sin(t * 3.3 + i) * 4 * (1 + g)); nghieng('gagio/ga', 0, 28 + Math.sin(t * 0.9) * 30 + Math.sin(t * 2.7) * 9 * g, 0); nghieng('coto/vai', 0, Math.sin(t * 2.3) * 9 * (0.5 + g), Math.sin(t * 3.7) * 3.5);
    });
  },
  // một luồng gió lướt ngang: từ trái sang phải quanh điểm c
  thoi({ world, now }, c, rong = 3, ms = 1700, co = 1) {
    const e = world.props.gio; if (!e) return; if (now) { e.enabled = false; return; } const me = e.__anim = {}; e.enabled = true; e.__touched = true;
    world.tween(ms, (k) => { if (e.__anim !== me) return; const s = Math.sin(Math.PI * Math.min(1, k * 1.02)); e.setPosition(c[0] - rong / 2 + rong * k, c[1] + Math.sin(k * 5) * 0.06, c[2]); e.setEulerAngles(0, 0, 4); e.setLocalScale(co * (0.5 + 0.5 * s), co * (0.15 + 0.85 * s), co); if (k >= 1) { e.enabled = false; e.setLocalScale(1, 1, 1); } });
  },
  // ba tờ lịch bị gió cuốn đi
  lichbay({ world, now }, tu, di = [4.5, 1.2, 0.6], ms = 4200) {
    const e = world.props.tolich; if (!e) return; if (now) { e.enabled = false; return; } const me = e.__anim = {}; e.enabled = true; e.__touched = true; e.setPosition(0, 0, 0);
    world.tween(ms, (k) => { if (e.__anim !== me) return; for (let i = 0; i < 3; i++) { const n = world.P.node(`tolich/t${i + 1}`); if (!n) return; const g0 = n.__s0 ||= n.getLocalScale().clone(), u = Math.max(0, Math.min(1, k * 1.25 - i * 0.11)), f = u * (0.5 + 0.5 * u); n.setLocalPosition(tu[0] + i * 0.25 + di[0] * f, tu[1] - i * 0.1 + di[1] * f + Math.sin(u * 9 + i * 2) * 0.16, tu[2] + di[2] * f); n.setLocalEulerAngles(Math.sin(u * 11 + i) * 40, u * 420 + i * 60, Math.sin(u * 8 + i) * 26); const s = u <= 0 || u >= 1 ? 0.001 : Math.min(1, u * 8, (1 - u) * 6); n.setLocalScale(g0.x * s, g0.y * s, g0.z * s); } if (k >= 1) e.enabled = false; });
  },
  // chong chóng tuột tay, xoáy lên cao rồi bay khuất (b7); bay: điểm đi qua
  bay(ctx, diem, ms, xong = null) {
    const { world, run, now, cast } = ctx, e = world.props.chongchong; for (const o of Object.values(cast.actors)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id); if (e.parent !== world.root) { const p = e.getPosition().clone(); e.reparent(world.root); e.setPosition(p); } e.setLocalScale(1, 1, 1); e.enabled = true; e.__touched = true; const me = e.__anim = {}, cuoi = () => { if (xong) run(xong, true); };
    if (now) { e.setPosition(...diem.at(-1)); cuoi(); return; } world.__ccToc = 900; const p0 = e.getPosition(), P = [[p0.x, p0.y, p0.z], ...diem], N = P.length - 1, cr = (a, b, c, d, t) => 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
    world.tween(ms, (k) => { if (e.__anim !== me) return; const x = Math.min(N - 1e-6, k * (0.62 + 0.38 * k) * N), i = Math.floor(x), t = x - i, q = [P[Math.max(0, i - 1)], P[i], P[i + 1], P[Math.min(N, i + 2)]], v = [0, 1, 2].map((j) => cr(q[0][j], q[1][j], q[2][j], q[3][j], t)); e.setPosition(v[0], v[1], v[2]); e.setEulerAngles(0, Math.sin(k * 9) * 24, Math.sin(k * 7) * 34 - 12); if (k >= 1) { world.__ccToc = undefined; cuoi(); } });
  },
  // Tí vấp: chúi người, ngã sấp, ngồi dậy
  vap({ run, now, later }, buoc) {
    if (buoc === 1) { run(['dang', 'ti', { r: [26, 0, 8], y: 0.03 }, 260], now); if (!now) later(330, () => run(['dang', 'ti', { r: [14, 0, -12], y: 0.01 }, 300])); return; }
    if (buoc === 2) { const ngoi = ['dang', 'ti', { r: [-7, 0, 0], y: -0.03, s: [1.07, 0.80, 1.07] }, now ? 0 : 480]; if (now) { run(ngoi, true); return; } run(['dang', 'ti', { r: [70, 0, 0], y: 0.09, s: [1.04, 0.98, 1.04] }, 420]); later(1250, () => run(ngoi)); later(440, () => { run(['emit', 'dust', { at: 'ti', d: [0.1, -0.30, 0.2] }, { n: 8 }]); run(['rung', 'soi', 400]); }); return; }
    run(['dang', 'ti', null, now ? 0 : 700], now);
  },
  // hai giọt nước mắt rưng rưng ở khóe mắt Tí
  khoc(ctx, v = 1) {
    const { world, run, now } = ctx, e = world.props.lemat; if (!v) { e.__anim = null; e.enabled = false; return; } run(['call', 'gan', 'lemat', 'ti', 'head', LE[0], LE[1], LE[2]], now); const me = e.__anim = {}; if (e.__chay) return; e.__chay = true;
    world.tween(3e6, (k) => { if (!e.__anim || !e.enabled) return; const t = k * 3000; ['t', 'p'].forEach((n, i) => { const o = world.P.node(`lemat/${n}`); if (!o) return; const g = o.__g ||= o.getLocalPosition().clone(), g0 = o.__s0 ||= o.getLocalScale().clone(), u = (t * 0.42 + i * 0.47) % 1, f = Math.max(0, (u - 0.45) / 0.55), s = u < 0.45 ? u / 0.45 : 1 - Math.max(0, (u - 0.9) * 8); o.setLocalPosition(g.x * (1 + f * 0.16), g.y - f * f * 0.085 , g.z + f * 0.004); o.setLocalScale(g0.x * s, g0.y * s, g0.z * s); }); });
  },
  // bóng chim đeo kính vỗ cánh bay khỏi cành, nhỏ dần về phía trời xa
  cubay({ world, now }) {
    const e = world.props.chimcu, me = e.__anim = {}; if (now) { e.enabled = false; return; } e.enabled = true; e.__touched = true; const T = e.findByName('canhT'), P = e.findByName('canhP');
    world.tween(3900, (k) => { if (e.__anim !== me) return; const f = k * (0.45 + 0.55 * k), s = 1.5 - 0.95 * f; e.setPosition(-0.15 - 3.3 * f, 3.45 + 1.0 * f + Math.sin(k * 24) * 0.02, -2.2 - 2.6 * f); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, 205, 8); const v = Math.sin(k * 3.9 * 9) * 34; T?.setLocalEulerAngles(v, 0, 0); P?.setLocalEulerAngles(-v, 0, 0); if (k >= 1) e.enabled = false; });
  },
  // cô cầm sào: tay luôn nắm trên thân sào dù sào nghiêng tới đâu. nha = 1 là buông
  camsao({ world, cast }, on = 1) {
    const a = cast.actors.covi, n = world.P.node('sao/cay'), cau = () => `${window.__story?.getSceneIdx?.()}_${window.__story?.getBeatIdx?.()}`; if (!on) { a.__vin = null; world.__sao = null; return; } const me = world.__sao = {}, c0 = cau(), p = new pc.Vec3();
    world.tween(6e5, () => { if (world.__sao !== me || cau() !== c0) { if (world.__sao === me) { world.__sao = null; a.__vin = null; } return; } const M = n.getWorldTransform(), d = (y) => { M.transformPoint(new pc.Vec3(0, y, 0), p); return [p.x, p.y, p.z]; }; a.__vin = { A: d(-0.07), B: d(0.15), D: [-0.55, 0.15, 0.6], N: [-0.8, 0.1, 0.5], K: [0.6, -0.9, -0.2], ng: 62, cu: 70, cui: 0.01, dau: on === 2 ? -16 : -4, cau: c0 }; });
  },
  // cô bước lên bục thang (1) hay bước xuống (0), vòng ra sau lưng Lịch Nhỏ đang giữ thang
  lenthang({ cast, world, run, now }, on, to, face) {
    const a = cast.actors.covi, yaw = Math.atan2(face[0] - to[0], face[1] - to[1]) / D2R; a.waypoints = []; a.onArrive = null; run(['dang', 'covi', on ? { y: BUC } : null, now ? 0 : 900], now); const dat = (x, z, w) => cast.setActorImmediate('covi', { x, z, yaw: w, pose: 'idle', ignoreCollisions: true }); if (now) { dat(to[0], to[1], yaw); return; }
    const x0 = a.curX, z0 = a.curZ, y0 = a.curYaw, me = a.__hop = {}; world.tween(900, (k) => { if (a.__hop !== me) return; const s = k * k * (3 - 2 * k); dat(x0 + (to[0] - x0) * s, z0 + (to[1] - z0) * s - 0.36 * Math.sin(Math.PI * s), y0 + ((yaw - y0 + 540) % 360 - 180) * s); if (k >= 1) a.__hop = null; });
  },
  // nắm tay nhảy vòng tròn. 'vao' đứng vào vòng, số độ = xoay thêm, 'mai' = xoay đều, 'thoi' = dừng
  vong({ world, cast, now }, lenh, ms = 520) {
    const S = world.__vong ||= { goc: 0, dich: 0, on: false }; const dat = (v, t = 9) => VONG.forEach((id, i) => { const a = cast.actors[id]; if (v && t < 2.4 && !S.dich && a.waypoints?.length) return; const [x, z] = choVong(i, S.goc), k = v || 1, X = a.curX + (x - a.curX) * k, Z = a.curZ + (z - a.curZ) * k; let w = Math.atan2(V0[0] - X, V0[1] - Z) / D2R; w = Math.max(-104, Math.min(104, w)); a.waypoints = []; a.onArrive = null; const y = a.curYaw + ((w - a.curYaw + 540) % 360 - 180) * (v ? Math.min(1, k * 0.8) : 1); cast.setActorImmediate(id, { x: X, z: Z, yaw: y, pose: 'cheer', ignoreCollisions: true }); });
    if (lenh === 'thoi') { S.on = false; S.goc = S.dich = 0; return; } if (now) { S.goc = S.dich = 0; S.on = false; dat(0); return; }
    if (lenh === 'vao') { S.goc = S.dich = 0; S.mai = 0; } else if (lenh === 'mai') { S.mai = ms; S.dung = 360 * (Math.floor(S.dich / 360 + 0.5) + 1); } else S.dich += lenh; if (S.on) return; S.on = true; const cau = () => `${window.__story?.getSceneIdx?.()}_${window.__story?.getBeatIdx?.()}`, c0 = cau(); let t0 = 0;
    world.tween(6e5, (k) => { if (!S.on) return; if (cau() !== c0) { S.on = false; return; } const t = k * 600, dt = Math.min(0.05, t - t0); t0 = t; if (S.mai) { S.dich = Math.min(S.dung, S.dich + S.mai * dt); } S.goc += (S.dich - S.goc) * Math.min(1, dt * 5); dat(Math.min(1, dt * 11), t); });
  },
  dui({ world, now }) { if (now) return; const n = world.P.node('trong/dui'); if (!n) return; n.__g ||= n.getLocalRotation().clone(); const q = new pc.Quat(), me = n.__d = {}; world.tween(260, (k) => { if (n.__d !== me) return; const a = k < 0.35 ? -26 * k / 0.35 : -26 * (1 - (k - 0.35) / 0.65); n.setLocalRotation(q.setFromEulerAngles(0, 0, a).clone().mul2(n.__g, q)); }); },
};
const LE = [[0, 0.16, 0.20], [0, 0, 0], 1];

export const CHAPTER_SCRIPT = {
  n: 5, id: 'com-ch05', v: 1, icon: '🌬️', lesson: 'Đồ chơi mắc trên cây cao thì đừng trèo. Nhờ người lớn giúp, mỗi bạn một việc là xong ngay!',
  cast: ['ti', 'lichnho', 'may', 'bap', 'nhim', 'covi'], calls,
  props: {
    chongchong: { first: true, at: [-14, 0.5, 0], hold: { socket: 'FRONT', offset: [0.27, -0.05, 0.10], euler: [0, 0, -12] } }, longchim: { at: LONG, rot: RLONG, scale: 1.05 }, chimcu: { at: [0, -3, 0] },
    gio: { first: true, at: [0, -3, 0], hidden: true }, tolich: { at: [0, -3, 0], hidden: true }, soi: { zone: 'a', at: [-12.62, 0.015, -0.28] }, lemat: { at: [0, -3, 0], hidden: true },
    cc1: { model: 'cccon', at: [A - 0.35, 0.22, -2.74] }, cc2: { model: 'cccon', at: [A + 2.2, 0.22, -2.74] }, cc3: { model: 'cccon', at: [C - 1.6, 0.24, -2.26], scale: 0.9 }, cc4: { model: 'cccon', at: [C + 3.1, 0.24, -2.26], scale: 0.9 },
    gagio: { at: 'noc' }, dayphoi: { at: 'phoi' }, coto: { at: 'cot' },
    thang: { at: THANG0, rot: [0, 8, 0], hold: { socket: 'FRONT', offset: [0, -0.16, 0.34], euler: [0, 0, 0] } }, sao: { at: SAO0, rot: RSAO0, hold: { socket: 'FRONT', offset: [0.02, 0.06, 0.22], euler: [64, 0, 0] } },
    ro: { at: [-1.72, 0.458, -2.58], hold: { socket: 'FRONT', offset: [0, -0.06, 0.26] } }, vi: { at: [0, -3, 0], hidden: true, hold: { socket: 'FRONT', offset: [0, 0, 0.19] } }, chau: { at: [0, -3, 0], hidden: true },
    trong: { at: [14.05, 0.012, -1.75], rot: [0, -14, 0] }, bando: { at: [0, -3, 0] },
  },
  dress: [],
  scenes: [
    // ═════ trang 1 · phố Lịch Nhỏ, sáng lộng gió
    { zone: 'a', light: 'morning', title: 'Phố Lịch Nhỏ',
      camera: khung(A + 0.1, 2.16, -2.2, 9.3, 0, 3), close: khung(A + 0.2, 0.7, -0.6, 3.4, 0, 6),
      startActors: { ti: { x: A - 3.5, z: -0.35, yaw: 80 }, com: { x: A - 3.35, z: -1.20, yaw: 50 }, lichnho: { x: A + 1.55, z: -1.35, yaw: -20 }, sao: { x: A - 1.7, y: 1.5, z: -1.3, yaw: 20 } },
      setup: [gio(0.5), ['hold', 'ti', 'chongchong']],
      cham: [{ goc: 't1.c1', at: 'com', d: [0, 0.42, 0], tu: 2, den: 3 }, { goc: 't1.c2', at: 'ti', d: [0, 0.35, 0], tu: 5 }, { goc: 't1.c3', at: 'lichnho', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't1.l1', do: [gio(1.2), ['call', 'thoi', [A - 0.4, 2.3, -1.4], 7, 3000, 1.5], ['call', 'lichbay', [A - 4.6, 1.0, -1.5], [7.6, 1.5, 1.0], 5200], ['walk', 'ti', [A - 2.15, -0.35], [A - 1.6, 1.2], 1.1], ['emit', 'petals', [A - 3, 2.4, -1.2], { ms: 4200, rate: 7, area: [2.4, 0.4, 0.5] }], im('lichnho', [A - 1, 0]), im('com', [A - 2, 0])] },
        { goc: 't1.l2', focus: khung(A - 2.0, 0.55, -0.35, 2.3, 0, 4), do: [gio(0.35), ['walk', 'ti', [A - 2.15, -0.35], [A - 2.05, 1.6], 1.4], ['delay', 500, noi('ti', [A - 2.05, 1.6], 'holdShow')], im('com', 'ti')],
          interactive: { type: 'swipe', hint: '🌬️ Vuốt qua lại cho gió thổi nào!', at: [A - 1.89, 0.57, -0.14], size: 168, need: 900, focus: khung(A - 1.95, 0.52, -0.35, 2.05, 0, 4), during: [['call', 'giothem'], ['emit', 'petals', { at: 'ti', d: [-0.5, 0.5, 0.1] }, { n: 2 }]], duringMs: 420, doneText: '🎉 Chong chóng quay tít rồi!', onDone: [gio(1.4), ['call', 'toc', 760], im('ti', [A - 2.05, 1.6], 'cheer')] } },
        { goc: 't1.l3', focus: khung(A - 2.45, 0.62, -0.45, 2.7, -10, 6), do: [gio(1.3), ['call', 'toc', 760], ['walk', 'com', [A - 2.95, -0.45], [A - 2.3, 0.6], 1.9], ['delay', 500, noi('com', [A - 2.3, 0.6], 'cheer')], im('ti', [A - 2.6, 0.9], 'holdShow'), ['fly', 'sao', [A - 1.55, 1.12, -1.05], [A - 2, 1], 1.4]] },
        { goc: 't1.l4', focus: khung(A + 0.75, 0.74, -0.9, 3.3, 14, 4), do: [['walk', 'ti', [A - 0.55, -0.30], [A + 0.6, -0.25], 1.5], ['walk', 'com', [A - 1.35, -0.55], [A, -0.4], 1.5], ['walk', 'lichnho', [A + 1.35, -0.95], [A + 0.2, 0.6], 1.2], ['delay', 500, noi('lichnho', [A + 0.3, 0.5], 'wave')], ['delay', 1700, noi('lichnho', [A + 0.3, 0.5], 'pointAt')]] },
        { goc: 't1.l5', focus: khung(A + 0.15, 0.56, -0.35, 2.5, -6, 6), do: [['enter', 'ti', [A - 0.25, -0.30], [A + 1, -0.05]], noi('ti', [A + 0.9, 0.5], 'gasp'), ['call', 'vap', 1], ['emit', 'dust', [A + 0.05, 0.08, -0.25], { n: 4 }], im('com', 'ti', 'gasp'), im('lichnho', 'ti', 'gasp')] },
        { goc: 't1.l6', focus: khung(A + 0.42, 0.66, -0.45, 3.0, -4, 6), do: [['delay', 400, ['walk', 'ti', [A + 0.0, -0.30], [A + 1, 0.15], 1.4]], ['call', 'vap', 2], ['put', 'soi', [-12.42, 0.015, -1.02], [0, 160, 0], 700, 0.06], ['call', 'bay', [[A + 0.55, 0.85, -0.25], [A + 0.95, 1.05, -0.45], [A + 0.85, 1.25, -0.7]], 1700], im('com', 'ti', 'gasp'), ['delay', 1200, im('lichnho', [A + 0.9, 0.2], 'reachTouch')]] },
        { goc: 't1.l7', focus: khung(A + 1.2, 1.50, -1.04, 6.4, -8, -7), do: [['call', 'vap', 0], gio(1.6), ['call', 'thoi', [A + 1.6, 1.7, -0.9], 5, 2200, 1.3], ['call', 'bay', [[A + 0.3, 1.6, -0.6], [A + 1.5, 2.1, -0.5], [A + 1.9, 2.9, -1.1], [A + 0.9, 3.1, -1.5], [A + 2.6, 3.5, -1.4], [A + 7.5, 4.6, -2.2]], 4600, ['put', 'chongchong', MAC, RMAC, 0, 0]], ['call', 'lichbay', [A - 1.5, 1.0, -0.8], [6, 3.0, -0.4], 3800], im('com', [A + 2.4, 1.0], 'gasp'), im('lichnho', [A + 2.6, 0.8], 'gasp'), ['delay', 800, im('ti', [A + 2.4, 1.2], 'reachTouch')], ['delay', 1900, im('com', [A + 3, 0.9], 'pointAt')]] },
      ] },
    // ═════ trang 2 · gốc cây phượng cao nhất
    { zone: 'b', light: 'day', title: 'Cây cao cạnh trường', travelMs: 5000,
      camera: khung(0.1, 1.42, -2.4, 7.3, 0, 3), close: khung(-0.6, 0.8, -0.8, 3.6, 0, 5),
      startActors: { ti: { x: -0.85, z: -0.75, yaw: 10 }, com: { x: -1.9, z: -0.95, yaw: 30 }, lichnho: { x: -2.75, z: -0.55, yaw: 40 }, may: { x: 0.55, z: -1.05, yaw: -20 }, sao: { x: -2.3, y: 1.55, z: -1.5, yaw: 20 } },
      setup: [gio(0.5), ['call', 'toc', 60], ...mac],
      cham: [{ goc: 't2.c1', at: 'lichnho', d: [0, 0.42, 0], tu: 5 }, { goc: 't2.c2', at: 'ti', d: [0, 0.4, 0], tu: 1 }, { goc: 't2.c3', at: 'longchim', d: [0, 0.05, 0.05], tu: 0 }, { goc: 't2.c4', at: 'may', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't2.l1', focus: khung(0.0, 1.28, -0.57, 5.6, 0, -6), do: [im('ti', [-0.9, -2], 'gasp'), im('com', [-1.2, -2]), im('lichnho', [-1.5, -2]), im('may', [-0.4, -2]), ['emit', 'petals', [0.6, 3.6, -1.6], { ms: 4200, rate: 5, area: [1.6, 0.3, 0.3] }], ['rung', 'chongchong', 1600], ['delay', 2300, ['focus', khung(-0.86, 3.30, -1.9, 2.5, 6, -9)]]] },
        { goc: 't2.l2', focus: khung(-0.95, 0.50, -0.6, 2.1, 4, 4), do: [noi('ti', [-0.9, 1.6], 'reachTouch'), khoc(1), ['delay', 700, ['dang', 'ti', { r: [7, 0, 0], s: [1.03, 0.95, 1.03] }, 600]], im('com', 'ti', 'gasp'), ['emit', 'drops', { at: 'ti', d: [0.10, 0.10, 0.26] }, { ms: 2200, rate: 4 }]] },
        { goc: 't2.l3', focus: khung(-0.35, 1.27, -0.57, 5.4, 0, -6), do: [['dang', 'ti', null, 400], ['walk', 'may', [0.05, -0.40], [-0.3, 1.2], 1.5], ['delay', 1000, noi('may', [-0.45, 1.2], 'cheer')], im('ti', [-0.2, 0.6], 'reachTouch'), im('com', [-0.4, 0.3])] },
        { goc: 't2.l4', focus: khung(4.7, 1.50, 0, 6.3, 0, -4), do: [['walk', 'com', [2.35, 0.45], [1.6, 2.0], 2.4], ['delay', 1300, noi('com', [1.3, 1.8], 'pointAt')], im('may', [1.8, 0]), im('ti', [0.5, 0.6])] },
        { goc: 't2.l5', focus: khung(-0.95, 1.29, -0.57, 5.5, 0, -6), do: [['call', 'cubay'], ['walk', 'may', [0.05, -0.40], [-0.9, 0.7], 1.5], im('ti', [-1.6, 0.4]), ['delay', 250, noi('may', [-1.0, 0.9], 'pointAt')], im('com', [-1, 0.2]), im('lichnho', [-2.9, 0.4], 'gasp'), ['emit', 'leaves', [-0.5, 3.3, -1.9], { n: 7 }], ['rung', 'longchim', 900]] },
        { goc: 't2.l6', focus: khung(-1.1, 0.52, -0.55, 2.2, -2, 5), do: [['walk', 'lichnho', [-1.50, -0.70], [-0.9, 0.1], 1.8], ['delay', 1000, noi('lichnho', [-0.95, 0.5])], ['delay', 1100, ['call', 'om', 'lichnho', 2600, { tay: 'armA' }]], im('ti', [-1.15, 0.8]), ['delay', 1500, khoc(0)], ['emit', 'hearts', { at: 'ti', d: [-0.2, 0.5, 0.1] }, { n: 3 }]] },
      ] },
    // ═════ trang 3 · hai bạn cãi nhau
    { zone: 'b', light: 'day', title: 'Trèo hay mua?', travelMs: 2600,
      camera: khung(0.55, 0.98, -1.2, 4.9, 0, 5.5), close: khung(0.85, 0.72, -0.8, 3.3, 0, 5),
      startActors: { ti: { x: 0.85, z: -1.30, yaw: 0 }, com: { x: -1.75, z: -0.95, yaw: 40 }, lichnho: { x: -2.75, z: -0.85, yaw: 50 }, may: { x: -0.75, z: -0.35, yaw: 50 }, sao: { x: -1.1, y: 1.6, z: -1.7, yaw: 20 } },
      setup: [gio(0.4), ...mac, khoc(0)],
      cham: [{ goc: 't3.c1', at: 'bap', d: [0, 0.45, 0], tu: 1, den: 4 }, { goc: 't3.c2', at: 'nhim', d: [0, 0.4, 0], tu: 2, den: 5 }, { goc: 't3.c3', at: 'may', d: [0, 0.42, 0], tu: 6 }, { goc: 't3.c4', at: 'ti', d: [0, 0.4, 0], tu: 4, den: 5 }],
      beats: [
        { goc: 't3.l1', do: [['enter', 'bap', [6.3, -0.35], [0, -0.35]], ['enter', 'nhim', [7.1, -0.75], [0, -0.75]], ['walk', 'bap', [0.12, -0.68], [0.9, 0.6], 2.9], ['delay', 200, ['walk', 'nhim', [1.58, -0.66], [0.9, 0.5], 2.9]], im('ti', [1.6, 0.6]), im('may', [2, -0.4]), im('com', [2, -0.5], 'wave')] },
        { goc: 't3.l2', focus: khung(0.25, 0.60, -0.6, 2.4, 4, 3), do: [['walk', 'bap', [0.12, -0.68], [0.5, 1.2], 2.6], ['delay', 300, noi('bap', [0.4, 1.4], 'cheer')], ['delay', 1600, noi('bap', [-0.3, 1.0], 'pointAt')], im('nhim', 'bap'), im('ti', [0.3, 0.2])] },
        { goc: 't3.l3', focus: khung(1.45, 0.50, -0.6, 2.1, -6, 5), do: [['walk', 'nhim', [1.58, -0.66], [1.2, 1.2], 2.6], ['hold', 'nhim', 'vi'], ['delay', 200, noi('nhim', [1.3, 1.3], 'holdShow')], ['delay', 900, ['emit', 'star', 'vi', { n: 5 }]], im('bap', 'nhim'), im('ti', [1.4, 0.2])] },
        { goc: 't3.l4', focus: khung(0.45, 0.62, -0.9, 2.6, 10, 4), do: [['walk', 'bap', [0.22, -1.42], [0.75, 0.4], 2.0], ['delay', 500, noi('bap', [1.0, 0.2], 'bendPull')], ['delay', 1500, noi('bap', [0.9, 0.2], 'cheer')], im('nhim', 'bap', 'gasp'), im('ti', [0.2, -0.2], 'gasp')] },
        { goc: 't3.l5', focus: khung(1.25, 0.54, -0.8, 2.3, -12, 5), do: [['hold', 'nhim', 'vi'], ['walk', 'nhim', [1.48, -0.62], [0.7, 0.4], 1.6], ['delay', 200, noi('nhim', [0.9, 0.7], 'holdShow')], ['delay', 1000, ['call', 'lac', 'nhim', { deg: 5, hz: 2.6, ms: 1500 }]], im('bap', 'nhim'), im('ti', [1.5, -0.3])] },
        { goc: 't3.l6', focus: khung(0.85, 0.60, -0.8, 2.6, 0, 5), do: [['walk', 'bap', [0.12, -0.68], [1.4, -0.2], 2.0], ['delay', 500, noi('bap', [1.3, 0.1], 'gasp')], ['delay', 500, noi('nhim', [0.4, 0.1], 'gasp')], ['delay', 500, ['call', 'lac', 'bap', { deg: 6, hz: 3.2, ms: 3200 }]], ['delay', 700, ['call', 'lac', 'nhim', { deg: 6, hz: 3.6, ms: 3000 }]], im('ti', [0.85, 1.5], 'reachTouch'), khoc(1), ['delay', 600, ['dang', 'ti', { r: [6, 0, 0], s: [1.02, 0.95, 1.02] }, 700]]] },
        { goc: 't3.l7', focus: khung(0.55, 0.66, -0.5, 2.8, 0, 5), do: [['dang', 'ti', null, 300], ['drop', 'nhim'], ['hide', 'vi'], ['walk', 'may', [0.84, -0.22], [0.9, 1.6], 2.4], ['delay', 500, noi('may', [0.9, 1.6], 'cheer')], ['delay', 1500, noi('may', [0.5, 1.4], 'holdShow')], im('bap', [0.9, 0.6]), im('nhim', [0.8, 0.6]), ['walk', 'ti', [-0.95, -1.25], [-0.2, 0.3], 1.4]] },
        { goc: 't3.l8', focus: khung(0.85, 0.50, -0.2, 1.95, -6, 3), do: [khoc(0), ['walk', 'may', [0.84, -0.22], [0.9, 1.6], 1.6], noi('may', [0.9, 1.8], 'clap'), ['delay', 1500, noi('may', [1.1, 1.6], 'holdShow')], im('bap', 'may'), im('nhim', 'may')] },
        { goc: 't3.l9', focus: khung(-1.52, 0.52, -0.8, 1.95, 4, 4), do: [['walk', 'com', [-1.60, -0.72], [-1.1, 0.8], 1.4], ['delay', 200, noi('com', [-1.0, 0.9], 'holdShow')], ['delay', 1900, noi('com', [-1.2, 1.2], 'cheer')], im('ti', [-1.3, -0.1]), im('may', [-0.6, 0.2])] },
        { goc: 't3.l10', focus: khung(-0.1, 0.74, -0.4, 3.4, 0, 7), do: [['walk', 'lichnho', [-0.30, 0.02], [0.1, 1.6], 2.0], ['delay', 1100, noi('lichnho', [0.0, 1.6], 'cheer')], ['delay', 2100, noi('lichnho', [0.6, 1.0], 'pointAt')], im('com', [-0.5, 0.6]), im('ti', [-0.4, 0.6]), im('bap', [0, 0.6]), im('nhim', [0.2, 0.6]), im('may', [0, 1])] },
      ] },
    // ═════ trang 4 · mỗi bạn một việc
    { zone: 'b', light: 'day', title: 'Mỗi bạn một việc', travelMs: 2600,
      camera: khung(4.0, 1.02, -1.3, 5.5, -12, 5.5), close: khung(0.6, 0.8, -0.8, 3.6, 0, 5),
      startActors: { lichnho: { x: 2.70, z: -0.25, yaw: 20 }, may: { x: 1.15, z: -1.00, yaw: 30 }, com: { x: 1.98, z: -0.98, yaw: 20 }, bap: { x: 3.42, z: -1.25, yaw: -20 }, nhim: { x: 4.66, z: -1.05, yaw: -30 }, ti: { x: -0.55, z: -0.85, yaw: 40 }, covi: { x: 7.0, z: -1.45, yaw: -30 }, sao: { x: 1.1, y: 1.65, z: -1.9, yaw: 10 } },
      setup: [gio(0.4), ...mac],
      cham: [{ goc: 't4.c1', at: 'covi', d: [0, 0.45, 0], tu: 6, den: 7 }, { goc: 't4.c2', at: 'covi', d: [0, 0.45, 0], tu: 5, den: 5 }, { goc: 't4.c3', at: 'ti', d: [0, 0.4, 0], tu: 8 }],
      beats: [
        { goc: 't4.l1', do: [noi('lichnho', [3.5, 1.3], 'pointAt'), im('may', [4.5, 0.4]), ['delay', 1300, im('may', [5, 0.6], 'wave')], im('com', [5, 0.4]), ['delay', 1500, im('com', [5, 0.4], 'cheer')], im('covi', [5, 0.5]), ['delay', 1700, im('covi', [5, 0.5], 'wave')]] },
        { goc: 't4.l2', focus: khung(3.15, 0.92, -1.7, 4.75, 0, 4), do: [['walk', 'lichnho', [2.62, -0.72], [3.2, 0.3], 2.0], ['delay', 1000, noi('lichnho', [3.2, 0.1], 'pointAt')], im('com', [2.9, 0.3]), im('may', [2.3, 0.2]), im('bap', [3.3, 0.4], 'cheer'), ['delay', 1000, ['call', 'keu', 'thang', { sang: 0.25 }]], ['delay', 2400, ['call', 'keu', 'sao', { sang: 0.25 }]], ['delay', 2400, im('nhim', [4.4, 0.6], 'cheer')], ['delay', 1800, im('bap', [3.2, -0.5], 'cheer')]] },
        { goc: 't4.l3', focus: khung(0.7, 1.42, -1.6, 6.6, 0, 2), do: [['call', 'keu', 0], ['walk', 'lichnho', [0.10, -0.45], [-0.5, 0.5], 2.4], ['delay', 1000, noi('lichnho', [-0.6, 0.5], 'pointAt')], ['delay', 600, im('ti', [-0.9, 0.4], 'pointAt')], im('bap', [2.4, 0.8]), im('nhim', [3.2, 0.8])],
          interactive: { type: 'noi', hint: '🧵 Nối mỗi bạn với việc của mình', focus: khung(1.35, 1.0, -1.2, 5.6, 0, 7), doneText: '🤝 Mỗi bạn một việc!',
            cap: [{ tu: { chu: 'Mây, Cốm' }, den: { chu: '👩‍🏫 Mời cô' }, do: [im('may', [3, 1], 'cheer'), im('com', [3, 1], 'cheer'), ['emit', 'star', { at: 'com', d: [0, 0.5, 0] }, { n: 5 }]] }, { tu: { chu: '🐻 Bắp' }, den: { chu: '🪜 Thang' }, do: [['walk', 'bap', [3.05, -2.62], [3.2, 0.5], 2.2], ['delay', 1200, ['hold', 'bap', 'thang']]] }, { tu: { chu: '🦔 Nhím' }, den: { chu: '🎋 Sào' }, do: [['walk', 'nhim', [4.15, -2.50], [3.8, 0.5], 2.2], ['delay', 1200, ['hold', 'nhim', 'sao']]] }, { tu: { chu: '🐿️ Tí' }, den: { chu: '👉 Chỉ chỗ' }, do: [im('ti', [-1.0, 0.3], 'pointAt'), ['rung', 'chongchong', 900]] }], thuTu: [2, 0, 3, 1], settleMs: 900,
            onDone: [['walk', 'may', [6.6, -0.55], [8, -1], 2.9], ['walk', 'com', [6.1, 0.0], [8, -0.8], 2.7]] } },
        { goc: 't4.l4', focus: khung(1.15, 1.25, -1.1, 5.7, 0, 5), do: [['hold', 'bap', 'thang'], ['hold', 'nhim', 'sao'], ['walk', 'covi', [1.35, -1.05], [0.9, 1.0], 3.1], ['walk', 'com', [2.15, -0.25], [1.4, 0.6], 2.2], ['walk', 'may', [2.85, -0.65], [1.6, 0.6], 2.2], ['delay', 250, ['walk', 'bap', [-0.20, -0.62], [-0.2, 1.4], 2.1]], ['delay', 2500, ['call', 'datthang']], ['delay', 400, ['walk', 'nhim', [3.55, -0.5], [2.4, 0.8], 1.3]], ['walk', 'lichnho', [0.62, -0.55], [0.2, 0.8], 1.2], ['walk', 'ti', [-1.45, -0.55], [-0.9, 0.5], 1.4], ['delay', 1200, im('ti', [-1.0, 0.6], 'pointAt')], ['fly', 'sao', [-2.1, 1.7, -1.7], [-1.6, 2], 1.6]] },
        { goc: 't4.l5', focus: khung(-0.45, 1.27, -0.57, 5.4, 0, -6), do: [['call', 'datthang'], ['walk', 'ti', [-1.25, -0.35], [-1.1, 1.2], 1.6], ['delay', 500, noi('ti', [-1.1, 1.1], 'pointAt')], ['delay', 750, ['walk', 'bap', [2.02, -0.55], [0.6, 0.6], 2.2]], ['rung', 'chongchong', 1500], ['emit', 'sparkle', 'chongchong/canh', { ms: 2200, rate: 9, area: [0.2, 0.2, 0.05] }], ['walk', 'com', [-0.22, -0.30], [-0.9, 0.9], 2.2]] },
        { goc: 't4.l6', focus: khung(0.95, 0.84, -0.85, 2.9, -6, 4), do: [['call', 'datthang'], noi('covi', [0.9, 1.8], 'holdShow'), ['delay', 1900, noi('covi', [1.0, 1.9], 'clap')], ...['com', 'may', 'bap', 'nhim', 'ti'].map((id) => im(id, 'covi')), ['delay', 900, ['call', 'xa']]] },
        { goc: 't4.l7', focus: khung(0.25, 0.74, -1.15, 2.9, -4, 7), do: [['call', 'xa'], ['drop', 'nhim'], ['put', 'sao', [0.98, 0.78, -1.12], [-3, 0, -3], 500], ['walk', 'covi', [1.12, -1.38], [0.4, 0.2], 1.4], ['delay', 750, ['call', 'camsao', 1]], ['walk', 'lichnho', [0.27, -1.10], [-0.25, -0.2], 1.6], ['delay', 1000, noi('lichnho', [-0.25, -0.35], 'reachTouch')], ['delay', 1500, ['rung', 'thang', 500]]] },
        { goc: 't4.l8', focus: khung(-0.75, 1.50, -0.61, 6.65, 0, -9), do: [['call', 'xa', 1], ['call', 'lenthang', 1, [-0.28, -1.38], [-0.62, 0.2]], ['put', 'sao', NAM, [0, 0, 0], 850, 0.1], ['turn', 'sao/cay', HA, 850], ['call', 'camsao', 2], ['walk', 'lichnho', [0.27, -1.10], [-0.25, -0.2], 1.6], im('lichnho', [-0.25, -0.35], 'reachTouch'), im('ti', [-1.9, 0.3], 'gasp')],
          interactive: { type: 'slider', hint: '🎋 Kéo để cô đưa sào lên cao', from: '⬇️', to: '⬆️', drive: [['turn', 'sao/cay', KHEU, HA]], goal: 0.97, focus: khung(-0.75, 1.52, -0.61, 6.7, 0, -9), steps: [{ at: 0.5, hint: '👏 Chậm thôi, sắp tới rồi!', do: [im('com', [-1.6, 0.6], 'clap')] }, { at: 0.85, do: [['rung', 'longchim', 600], ['emit', 'leaves', [-0.9, 3.2, -1.8], { n: 4 }]] }], doneText: '🪝 Móc sào chạm tới rồi!', onDone: [['rung', 'chongchong', 900], ['emit', 'star', MAC, { n: 6 }]] } },
        { goc: 't4.l9', focus: khung(-0.9, 1.52, -0.61, 6.7, 0, -9), do: [['call', 'xa', 1], ['call', 'lenthang', 1, [-0.28, -1.38], [-0.62, 0.2]], ['put', 'sao', NAM, [0, 0, 0], 0, 0], ['turn', 'sao/cay', KHEU, 0], ['call', 'camsao', 2], ['call', 'toc', 420], ['emit', 'petals', [-0.9, 3.2, -1.7], { n: 8 }], im('lichnho', [-0.25, -0.35], 'reachTouch')],
          interactive: { type: 'hung', hint: '🧺 Đẩy rổ hứng chong chóng rơi nhé!', ro: 'ro', tai: ROTAY, x: [-2.75, -1.35], khieng: ['com'], khiengZ: -0.54, roiMs: 3000, nhip: 3600, mieng: 0.14, rong: 0.46, o: [[0.02, 0.10, 0]], roi: [{ prop: 'chongchong', tu: MAC, rot: [-8, 0, 20] }], focus: khung(-0.9, 1.52, -0.61, 6.7, 0, -9), doneText: '🎉 Chong chóng về rồi!', onDone: [['emit', 'star', 'ro', { n: 8 }], im('ti', 'com', 'cheer'), im('may', 'com', 'clap')] } },
        { goc: 't4.l10', focus: khung(-2.5, 0.54, -0.55, 2.3, 2, 5), do: [['call', 'camsao', 0], ['call', 'lenthang', 0, [0.88, -1.52], [-1, 0.8]], ['put', 'sao', [0.20, 0.66, -2.02], [-10, 0, -6], 900, 0.1], ['turn', 'sao/cay', [0, 0, 0], 700], ['put', 'ro', [-1.45, 0.02, -1.25], [0, 0, 0], 500, 0.1], ['hold', 'com', 'chongchong'], ['size', 'chongchong/canh', 1, 500, 1.4], noi('com', [-2.5, 1.2], 'holdShow'), ['walk', 'ti', [-3.0, -0.52], [-2.5, 0.5], 1.6], ['delay', 1900, noi('com', 'ti', 'reachTouch')], ['delay', 2400, ['hold', 'ti', 'chongchong']], ['delay', 2500, im('ti', [-2.7, 1.2], 'cheer')], ['delay', 2700, noi('com', [-2.5, 1.2], 'clap')], im('lichnho', [-1.5, 0.3], 'cheer')] },
      ] },
    // ═════ trang 5 · sân trường
    { zone: 'c', light: 'golden', title: 'Sân trường', travelMs: 5200,
      camera: khung(12.1, 1.52, -2.4, 7.6, 0, 4), close: khung(11.9, 0.8, -1.0, 3.6, 0, 6), carry: ['chongchong'],
      startActors: { ti: { x: 11.45, z: -0.45, yaw: 20 }, covi: { x: 12.32, z: -1.52, yaw: -20 }, com: { x: 10.72, z: -1.20, yaw: 30 }, may: { x: 11.75, z: -1.75, yaw: 5 }, lichnho: { x: 12.55, z: -0.42, yaw: -15 }, bap: { x: 13.35, z: -0.60, yaw: -30 }, nhim: { x: 14.05, z: -0.95, yaw: -35 }, sao: { x: 11.0, y: 1.7, z: -1.9, yaw: 15 } },
      setup: [gio(0.35), ['size', 'chongchong/canh', 1, 0], ['hold', 'ti', 'chongchong'], ['call', 'toc', 90], ['call', 'vong', 'thoi'], ['put', 'thang', [9.55, 0.02, -2.2], [0, 20, 0], 0, 0], ['put', 'sao', [9.15, 0.66, -2.42], [-6, 0, 5], 0, 0]],
      cham: [{ goc: 't5.c1', at: 'chongchong', d: [-0.34, 0.52, 0.05], tu: 4, den: 5 }, { goc: 't5.c2', at: 'lichnho', d: [0, 0.42, 0], tu: 3, den: 3 }, { goc: 't5.c3', at: 'covi', d: [0, 0.45, 0], tu: 1, den: 3 }],
      beats: [
        { goc: 't5.l1', do: [noi('ti', [11.5, 1.4], 'holdShow'), ['delay', 1700, noi('ti', 'covi', 'holdShow')], ['delay', 2100, ['dang', 'ti', { r: [14, 0, 0], y: 0 }, 400]], ['delay', 2900, ['dang', 'ti', null, 400]], im('covi', 'ti'), ['delay', 2400, im('covi', [11.8, 0.3], 'clap')], im('com', [11.6, 0.4], 'clap'), im('may', [11.6, 0.4], 'clap')] },
        { goc: 't5.l2', focus: khung(13.72, 0.55, -0.7, 2.4, 4, 6), do: [['dang', 'ti', null, 200], noi('bap', [13.2, 1.6], 'reachTouch'), ['delay', 1500, noi('bap', [13.3, 1.7], 'cheer')], im('nhim', 'bap'), im('covi', [13.2, 0.2])] },
        { goc: 't5.l3', focus: khung(13.75, 0.54, -0.75, 2.2, -8, 4), do: [noi('nhim', [13.5, 1.4], 'holdShow'), ['delay', 1400, noi('nhim', [13.6, 1.4], 'clap')], im('bap', [13.7, 0.5], 'clap')] },
        { goc: 't5.l4', focus: khung(11.75, 0.74, -0.7, 3.3, 0, 7), do: [['walk', 'may', [11.85, -0.42], [11.9, 1.6], 1.7], ['delay', 900, noi('may', [11.9, 1.6], 'holdShow')], ['delay', 2000, noi('may', [12, 1.6], 'cheer')], ['walk', 'ti', [11.10, -0.66], [11.7, 0.4], 1.3], im('covi', [12.0, 0.4]), im('com', [11.4, 0.5]), ['fly', 'sao', [12.0, 1.62, -2.35], [12, 1], 1.5]] },
        { goc: 't5.l5', focus: khung(11.9, 0.60, -1.0, 3.5, 0, 15), do: [gio(1.5), ['call', 'toc', 820], ['call', 'trongchau'], ['call', 'thoi', [11.9, 1.25, -0.6], 5.5, 2600, 1.25], ...vaoVong(1.7).map((c) => ['delay', c[1] === 'covi' ? 60 : c[1] === 'bap' ? 760 : 420, c]), ['emit', 'petals', [10.4, 1.8, -0.9], { ms: 3400, rate: 8, area: [1.4, 0.4, 0.5] }]] },
        { goc: 't5.l6', focus: khung(12.4, 1.02, -1.2, 4.8, 0, 13), do: [gio(1.2), ['call', 'toc', 620], ['call', 'trongchau', 1], ['call', 'vong', 'vao']],
          interactive: { type: 'nhip', hint: '🥁 Gõ trống cho cả nhóm nhảy nào!', at: { at: 'trong/mat', d: [0, 0, 0.05] }, vat: 'trong', so: 8, nhom: 4, size: 118, focus: khung(12.5, 1.02, -1.2, 4.8, 0, 13), each: [['call', 'vong', 45], ['call', 'dui'], ['emit', 'notes', { at: 'trong', d: [0, 0.9, 0.2] }, { n: 2 }]], settleMs: 1300, doneText: '💃 Vui quá là vui!', onDone: [['call', 'vong', 'mai', 60], ['emit', 'confetti', [11.9, 2.1, -1.0], { ms: 3200, rate: 14, area: [1.6, 0.2, 0.6] }]] } },
        { goc: 't5.l7', focus: khung(11.9, 0.43, 0.0, 1.72, -2, 4), do: [['call', 'vong', 'thoi'], ['call', 'vehang'], ['call', 'bando', 5], ['delay', 1300, ['call', 've', 5]], ['fly', 'sao', [11.12, 1.06, -0.62], [11.8, 1], 1.8]] },
        { goc: 't5.l8', focus: khung(11.95, 0.48, -0.05, 2.0, 2, 5), do: [['call', 'vehang', 1], ['call', 'bando', 5, 'com', { moi: 1 }], noi('com', [11.8, 3], 'holdShow'), im('ti', [11.7, 1.4], 'clap'), im('lichnho', [12.0, 1.4], 'cheer')] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(11.95, 0.72, -0.5, 3.1, 0, 6), do: [['call', 'vehang', 1], ['call', 'bando', 5, 'com', { moi: 1 }]], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(11.95, 0.72, -0.5, 3.15, 0, 6), do: [['call', 'vehang', 1], ['call', 'bando', 5, 'com', { moi: 1 }], ...['ti', 'lichnho', 'bap', 'nhim', 'may'].map((id) => im(id, [11.9, 2.4], 'cheer')), im('covi', [11.9, 2.4], 'clap'), ['fly', 'sao', [10.95, 1.15, -0.5], [11.6, 1.6], 1.4], ['emit', 'confetti', [11.9, 2.1, -0.4], { ms: 3200, rate: 14, area: [1.5, 0.2, 0.4] }]] },
      ] },
  ],
};
calls.toc = ({ world }, v) => { world.__ccToc = v; };      // chong chóng của Tí quay nhanh chậm (độ mỗi giây)
calls.giothem = ({ world, run }) => { world.__ccToc = Math.min(900, (world.__ccToc ?? 60) + 120); world.__gio = Math.min(1.5, (world.__gio || 0) + 0.16); const p = world.props.chongchong.getPosition(); run(['call', 'thoi', [p.x, p.y + 0.25, p.z + 0.12], 1.5, 700, 0.55]); };
calls.datthang = ({ run, now, world, cast }) => { const e = world.props.thang; if (!now && e.__dat) { return; } e.__dat = !now; cast.releaseProp('bap'); run(['put', 'thang', THANG, [0, 0, 0], now ? 0 : 520, 0.08], now); if (!now) setTimeout(() => { e.__dat = false; }, 600); };
calls.xa = ({ run, now }, ngay) => { for (const [id, p, f] of [['com', [-2.35, -0.72], [-1.6, 0.6]], ['ti', [-3.25, -0.62], [-2.3, 0.4]], ['bap', [2.28, -0.72], [0.9, 0.3]], ['may', [2.98, -0.90], [1.2, 0.2]], ['nhim', [3.64, -0.62], [1.8, 0.4]]]) run(['walk', id, p, f, 1.8], now); run(['hold', 'com', 'ro'], now); };
calls.trongchau = ({ run, now }, ngay) => { const T = [V0[0], 0.40, V0[1]]; run(['put', 'chau', [V0[0], 0.012, V0[1]], [0, 0, 0], 0, 0], true); if (now || ngay) { run(['put', 'chongchong', T, [0, 0, 0], 0, 0], true); return; } run(['size', 'chau', 1, 420, 0.1]); run(['put', 'chongchong', T, [0, 0, 0], 900, 0.3]); };
const HANG = { com: [11.9, -0.20], ti: [11.15, -0.55], lichnho: [12.62, -0.50], bap: [13.02, -1.78], nhim: [13.24, -0.92], covi: [12.40, -1.62], may: [10.28, -0.88] };
calls.vehang = ({ run, now }) => { for (const [id, [x, z]] of Object.entries(HANG)) run(['walk', id, [x, z], [11.9 + (x - 11.9) * 0.4, 3], 1.5], now); };
