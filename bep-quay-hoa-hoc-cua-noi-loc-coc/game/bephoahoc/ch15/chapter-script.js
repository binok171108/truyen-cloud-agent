// Chương 15 · Nho khô nhảy múa trong nước có ga (bọt khí các-bô-níc là chiếc phao nhỏ). Nguồn: facts/ch15.md
// Ba khu trên một lối cát: a quầy nước chanh cô Sủi (x -12,5) · b suối sủi bọt của bác Khe (x 0) · c chai nước khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), chai = (x, y, z) => ({ at: 'chai', d: [x, y, z] });
const all = (ids, f) => ids.map(f);
// ── hạt nho trong cốc: mỗi hạt có một cột riêng nên không bao giờ chạm nhau
const COT = [[-0.066, 0.034], [0.066, 0.034], [0, -0.066]], DAY = 0.054, MAT = 0.238;
const LAP = {};   // các chuyển động lặp đang chạy
const lap = (id, fn) => { if (LAP[id]) return; const o = LAP[id] = {}, t0 = performance.now(); const tick = () => { if (LAP[id] !== o) return; fn((performance.now() - t0) / 1000); requestAnimationFrame(tick); }; tick(); };
const goc = (n) => (n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() });   // tư thế gốc, dùng chung với bộ kể chuyện
const em = (k) => k * k * (3 - 2 * k), kep = (x) => Math.max(0, Math.min(1, x));
// một vòng nhảy: nằm đáy cho bọt lớn dần → nổi lên → tới mặt, bọt vỡ → chìm xuống. Trả về [độ cao 0..1, cỡ bọt 0..1]
const vong = (t, chu) => { const p = (t % chu) / chu; return p < 0.34 ? [0, em(p / 0.34)] : p < 0.60 ? [em((p - 0.34) / 0.26), 1] : p < 0.70 ? [1, 1 - em((p - 0.60) / 0.10)] : [1 - em((p - 0.70) / 0.30), 0]; };
const calls = {
  // các hạt nho `ten` nhảy trong cốc đặt tại `cho`
  nhay: ({ world }, ten, cho) => ten.forEach((k, i) => lap(`nhay-${k}`, (t) => {
    const e = world.props[k], g = world.pos(cho); if (!e || !g) return; const [h, b] = vong(t + i * 1.7, 4.6 + i * 0.55); e.__anim = null;
    e.setPosition(g[0] + COT[i][0], g[1] + DAY + (MAT - DAY) * h, g[2] + COT[i][1]); e.setEulerAngles(0, 20 + i * 70, 16 * Math.sin(t * 1.6 + i) * h);
    for (const n of ['bot1', 'bot2']) { const q = world.P.node(`${k}/${n}`); if (q) { q.enabled = b > (n === 'bot1' ? 0.12 : 0.55); } }
  })),
  // dây bọt li ti trôi lên không ngừng: node `ref` có các bọt cách đều `d`
  sui: ({ world }, ref, d, v) => lap(`sui-${ref}`, (t) => { const n = world.P.node(ref); if (!n) return; const p = goc(n).p; n.setLocalPosition(p.x, p.y + (t * v) % d, p.z); }),
  // viên nho khổng lồ tự lặp lại điệu nhảy
  nhayto: ({ world }) => lap('nhayto', (t) => {
    const e = world.props.nhoto, g = world.pos('chai'); if (!e || !g) return; const [h, b] = vong(t + 1.2, 7); e.__anim = null; e.setPosition(g[0], g[1] + NAM + (NOI - NAM) * h, g[2] + 0.12); e.setEulerAngles(0, 0, 0);
    for (const n of B5) { const q = world.P.node(`nhoto/${n}`); if (q) { q.enabled = b > 0.03; const s = Math.max(0.05, b), o = goc(q).s; q.setLocalScale(o.x * s, o.y * s, o.z * s); } }
  }),
  // đi vòng qua mé bên để vào sau bàn (bộ tìm đường chung không vòng qua bàn dài)
  dira: ({ cast, now }, id, duong, face) => { const [x, z] = duong[duong.length - 1]; if (now) { cast.setActorImmediate(id, { x, z, yaw: Math.atan2(face[0] - x, face[1] - z) * 180 / Math.PI, pose: 'idle' }); return; }
    const di = (i) => { const [a, b] = duong[i]; cast.walkTo(id, a, b, { speed: 1.9, ignoreCollisions: true, poseOnArrive: 'idle', facePos: i === duong.length - 1 ? face : null, onArrive: () => { if (i < duong.length - 1) di(i + 1); } }); }; di(0); },
  nghi: (_, ten) => { for (const k of Object.keys(LAP)) if (!ten || k.startsWith(ten)) delete LAP[k]; },
};
const N1 = ['a1', 'a2', 'a3'], N2 = ['t1', 't2', 't3'], N3 = ['g1', 'g2', 'g3'], B5 = ['b1', 'b2', 'b3', 'b4', 'b5'];
const NAM = 0.198, NOI = 0.955 - 0.31 - 0.006;   // độ cao tâm viên nho khổng lồ khi nằm đáy / khi bọt trên cùng chạm mặt nước
const cham = (cho, i, y) => ({ at: cho.at, d: [cho.d[0] + COT[i][0], cho.d[1] + y, cho.d[2] + COT[i][1]] });
const roi = (ten, cho, t0) => ten.flatMap((k, i) => [['delay', t0 + i * 260, ['show', k]], ['delay', t0 + i * 260, ['put', k, cham(cho, i, 0.44), [0, 20 + i * 70, 0], i ? 260 : 200, 0.05]], ['delay', t0 + 300 + i * 260, ['put', k, cham(cho, i, DAY), [0, 20 + i * 70, 0], 620, 0]], ['delay', t0 + 520 + i * 260, ['emit', 'drops', cham(cho, i, 0.30), { n: 5 }]]]);
const nam = (ten, cho) => ten.flatMap((k, i) => [['show', k], ['put', k, cham(cho, i, DAY), [0, 20 + i * 70, 0], 0]]);
const CA = ban(0.24, 0, 0.04), CT = thu(-0.45, 0, 0.06), CG = thu(0.45, 0, 0.06), CC = ban(0.16, 0, 0.04);
const KINH = { target: [A + 2.45, 0.70, -0.6], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const QUAY = { target: [A - 0.36, 0.86, -1.25], yaw: 0, pitch: 12, dist: 2.1, fov: 40 };
const COC = { target: [B + 1.55, 0.78, -1.05], yaw: 0, pitch: 12, dist: 2.0, fov: 40 };
const TO = { target: [C, 0.98, -1.4], yaw: 0, pitch: 6, dist: 3.9, fov: 41 }, GAN = { target: [C, 0.82, -1.4], yaw: 0, pitch: 6, dist: 2.75, fov: 41 };
const HK = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], DICH = [[-0.2, 0.2], [-0.16, 0.26], [-0.1, 0.3], [-0.05, 0.3], [0, 0.32], [0.04, 0.32], [0.05, 0.3], [0.2, 0.2], [0.16, 0.26], [0.1, 0.3]], GOC = [[-0.44, 0.24, -0.27], [-0.42, 0.52, -0.30], [-0.40, 0.79, -0.31], [-0.17, 0.40, -0.44], [-0.14, 0.70, -0.45], [0.12, 0.82, -0.45], [0.15, 0.52, -0.44], [0.40, 0.26, -0.30], [0.42, 0.54, -0.30], [0.38, 0.80, -0.31]];
// hạt khí rời đám giọt nước, lướt tới lưng viên nho rồi nhập vào bọt
const tuKhi = [...all(HK, (i) => ['move', `chaito/k${i}`, [DICH[i - 1][0] - GOC[i - 1][0], DICH[i - 1][1] - GOC[i - 1][1], 0.02], [0, 0, 0]]), ...all(HK, (i) => ['size', `chaito/k${i}`, 0.34, 1])];
const daMo = [...all(HK, (i) => ['hide', `chaito/k${i}`]), ['show', 'chaito/sui'], ['put', 'napto', chai(0.86, 0.005, 0.42), [0, 30, 0], 0]];
const bot = (k, ms = 0, from) => all(B5, (b) => ['size', `nhoto/${b}`, k, ms, from ?? k]);

export const CHAPTER_SCRIPT = {
  n: 15, id: 'bephoahoc-ch15', v: 1, icon: '🫧', title: 'Nho khô nhảy múa trong nước có ga',
  lesson: 'Bọt khí bám vào vỏ nhăn, nâng nho lên như chiếc phao. Lên tới mặt nước bọt vỡ, nho lại chìm. Chai có ga nhờ người lớn mở nhé!',
  cast: [['cosui', 'Cô Sủi', 1.14], ['bakhe', 'Bác Khe', 1.15]],
  calls,
  props: {
    loa1: { zone: 'a', model: 'loa', at: ban(-0.72, 0, -0.10), rot: [0, 16, 0] },
    dianho: { zone: 'a', at: ban(0.62, 0, 0.10) },
    cocto: { zone: 'a', model: 'cocga', at: CA, glass: ['vo'], off: ['nuoc', 'sui'] },
    chai1: { zone: 'a', model: 'chai', at: ban(-0.34, 0, 0.06), off: ['trao'] },
    a1: { zone: 'a', model: 'nhokho', at: cham(CA, 0, DAY), off: ['bot1', 'bot2'], hidden: true }, a2: { zone: 'a', model: 'nhokho', at: cham(CA, 1, DAY), off: ['bot1', 'bot2'], hidden: true }, a3: { zone: 'a', model: 'nhokho', at: cham(CA, 2, DAY), off: ['bot1', 'bot2'], hidden: true },
    coclemon: { zone: 'a', at: CC, glass: ['vo'], off: ['sui'], hidden: true }, chai4: { zone: 'a', model: 'chai', at: ban(0.60, 0, 0.0), off: ['trao', 'nap'], hidden: true },
    diada: { zone: 'a', scale: 1.25, at: ban(-0.42, 0, 0.12), hidden: true },
    da1: { zone: 'a', model: 'davien', at: ban(-0.50, 0.062, 0.12), rot: [0, 12, 0], hidden: true }, da2: { zone: 'a', model: 'davien', at: ban(-0.385, 0.062, 0.16), rot: [0, -20, 0], hidden: true }, latchanh: { zone: 'a', at: ban(-0.10, 0, 0.23), rot: [0, 0, 0], hidden: true },
    khaycoc: { zone: 'a', scale: 1.25, at: ban(-0.05, 0, 0.06), hidden: true }, batnuoc: { zone: 'a', scale: 1.15, at: [A - 2.25, 0.012, 0.42], hidden: true },
    loa2: { zone: 'b', model: 'loa', at: thu(0, 0, -0.06) },
    coctrang: { zone: 'b', at: CT, glass: ['vo'] }, cocga: { zone: 'b', at: CG, glass: ['vo'] },
    thia1: { zone: 'b', model: 'thianho', at: thu(-0.17, 0.030, 0.22), rot: [0, 8, 0] }, thia2: { zone: 'b', model: 'thianho', at: thu(0.17, 0.030, 0.22), rot: [0, 172, 0] },
    ...Object.fromEntries([...N2.map((k, i) => [k, { zone: 'b', model: 'nhokho', at: cham(CT, i, DAY), off: ['bot1', 'bot2'], hidden: true }]), ...N3.map((k, i) => [k, { zone: 'b', model: 'nhokho', at: cham(CG, i, DAY), off: ['bot1', 'bot2'], hidden: true }])]),
    chaito: { zone: 'c', at: 'chai', glass: ['vo'], off: ['sui'], hidden: true },
    napto: { zone: 'c', at: chai(0, 1.455, 0), hidden: true },
    nhoto: { zone: 'c', at: chai(0, NAM, 0.12), off: B5, hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -2.82, 1.39, 3, 1.13], ['chauHoa', 3.16, 1.3, 35, 1], ['haiAu', -4.57, -1.22, 38, 1], ['duongXi', 4.32, -2.37, 15, 0.99], ['haiAu', 4.65, -0.54, 3, 0.93]],
  butterflies: [['Vang', -16.3, 1.15, -0.6, 0.5, 0.8], ['Hong', -8.9, 1.0, -0.7, 0.5, 0.8], ['Hong', -5.2, 1.3, -1.0, 0.5, 0.9], ['Vang', 4.9, 1.0, -0.9, 0.5, 0.8], ['Vang', 8.9, 1.3, -0.9, 0.5, 0.7], ['Xanh', 16.4, 1.35, -0.9, 0.5, 0.7]],
  scenes: [
    { id: 's1', title: 'Quầy nước chanh biết hát', zone: 'a', light: 'morning',
      camera: { target: [A + 0.2, 1.30, -0.5], yaw: 0, pitch: 5, dist: 6.4, fov: 41 }, close: { target: [A + 0.1, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cosui: { x: A - 0.62, z: -1.92, yaw: 5 }, com: { x: A - 1.75, z: -0.42, yaw: 40 }, noi: { x: A + 0.78, z: -0.5, yaw: -8 }, doozie: { x: A + 1.95, z: -0.05, yaw: -35 }, cunbo: { x: A - 2.5, z: 0.15, yaw: 45 } },
      setup: [['call', 'nghi'], ['emit', 'notes', { at: 'loa1', d: [0, 0.32, 0.05] }, { loop: true, rate: 1.4, area: [0.12, 0.03, 0.03] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bên bờ biển có quầy nước chanh của cô Sủi. Chiếc loa nhỏ mở nhạc tưng bừng, Nồi Lốc Cốc gõ nắp theo nhịp: lốc cốc, lốc cốc!',
          do: [['pose', 'cosui', 'wave', [A - 0.5, 3]], ['delay', 900, ['pose', 'com', 'wave', [A - 1.4, 3]]], ['delay', 1500, ['pose', 'noi', 'cheer', [A + 0.8, 3]]], ['delay', 1700, ['rattle', 900]], ['delay', 3300, ['rattle', 900]], ['delay', 2600, ['pose', 'doozie', 'clap', [A + 1.6, 3]]]] },
        { voice: 'cosui', speaker: 'Cô Sủi', text: 'Chai nước có ga thì để cô mở. Nắp phải nới thật từ từ, miệng chai quay ra xa mặt. Bé giữ nút giúp cô canh tay nhé!',
          do: [['pose', 'cosui', 'pointAt', [A - 0.7, -0.6], true], ['pose', 'com', 'inspectGlasses', [A - 1.0, 0.4]]],
          interactive: { type: 'hold', label: '🍾 Nới', hint: '👇 Giữ rồi thả ở vạch xanh', window: [0.48, 0.76], ms: 3400, focus: QUAY,
            drive: [['turn', 'chai1/nap', [0, 900, 0], [0, 0, 0]], ['move', 'chai1/nap', [0, 0.02, 0], [0, 0, 0]]], during: [['emit', 'bubbles', ban(-0.34, 0.41, 0.09), { n: 2, area: [0.03, 0.01, 0.01] }]], duringMs: 240,
            early: '🙂 Nắp còn chặt, nới thêm chút nữa nhé!', late: '😮 Nhanh quá, bọt trào mất rồi! Thử lại nhé!', lateDo: [['show', 'chai1/trao'], ['delay', 1400, ['hide', 'chai1/trao']]],
            onDone: [['hide', 'chai1/trao'], ['emit', 'steam', ban(-0.34, 0.42, 0.08), { n: 5 }], ['move', 'chai1/nap', [0, 0.16, 0], 500, [0, 0.02, 0]], ['delay', 520, ['hide', 'chai1/nap']],
              ['delay', 700, ['put', 'chai1', ban(0.67, 0.54, 0.04), [0, 0, 0], 700, 0.1]], ['delay', 1420, ['put', 'chai1', ban(0.67, 0.54, 0.04), [0, 0, 104], 520, 0]], ['delay', 1900, ['emit', 'pour', ban(0.26, 0.42, 0.05), { ms: 1500, rate: 46, area: [0.006, 0.004, 0.006] }]],
              ['delay', 2000, ['size', 'cocto/nuoc', [1, 1, 1], 1600, [1, 0.04, 1]]], ['delay', 2000, ['size', 'chai1/nuoc', [1, 0.42, 1], 1600, [1, 1, 1]]], ['delay', 3650, ['put', 'chai1', ban(0.67, 0.54, 0.04), [0, 0, 0], 420, 0]], ['delay', 4100, ['put', 'chai1', ban(-0.34, 0, 0.06), [0, 0, 0], 700, 0.1]], ['delay', 3300, ['show', 'cocto/sui']], ['delay', 3300, ['call', 'sui', 'cocto/sui', 0.046, 0.06]], ['pose', 'cosui', 'clap', [A - 0.5, 3]]], doneText: '💨 Xì... bọt li ti chạy lên kìa!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Để tớ rắc nho khô lên bánh... hắt... Hắt-xì-cốc! Tớ quay đi, che khăn rồi, mà tay vung trúng bát, nho rơi tõm vào cốc!',
          focus: { target: [A + 0.12, 0.76, -0.9], yaw: 0, pitch: 9, dist: 2.95, fov: 40 },
          do: [['show', 'cocto/nuoc'], ['size', 'cocto/nuoc', 1, 0], ['show', 'cocto/sui'], ['call', 'sui', 'cocto/sui', 0.046, 0.06], ['delay', 900, ['sneeze', [A + 2.6, 0.9]]], ['delay', 1850, ['turn', 'dianho', [0, 0, 24], 200]], ['delay', 2100, ['turn', 'dianho', [0, 0, 0], 420, [0, 0, 24]]],
            ...all(N1, (k, i) => ['delay', 1840, ['put', k, ban(0.54 + 0.05 * i, 0.10, 0.10), [0, 30 * i, 0], 0]]), ...roi(N1, CA, 1900), ['delay', 1900, ['pose', 'com', 'gasp', [A - 0.8, 1]]], ['delay', 1900, ['pose', 'doozie', 'gasp', [A + 1.2, 1]]], ['delay', 2100, ['pose', 'cosui', 'gasp', [A - 0.4, 1]]], ['delay', 3600, ['pose', 'noi', 'gasp', [A + 0.6, 3], true]], ['delay', 5200, ['call', 'nhay', N1, CA]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Nho chìm, rồi nổi, rồi lại chìm! Nho khô có hại cho chó nên Bơ không nếm đâu. Bơ chấm điểm điệu nhảy thôi: mười điểm!',
          focus: { target: [A - 0.42, 0.72, -0.8], yaw: 0, pitch: 8, dist: 2.7, fov: 40 },
          do: [...nam(N1, CA), ['call', 'nhay', N1, CA], ['walk', 'cunbo', [A - 0.95, -0.38], [A - 0.6, 3], 2.0], ['delay', 1100, ['pose', 'cunbo', 'cheer', [A - 0.7, 3], true]], ['walk', 'com', [A - 1.95, -0.2], [A - 0.4, 1.2], 1.4], ['pose', 'cosui', 'clap', [A - 0.3, 3]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ hiểu rồi! Nho khô nghe nhạc vui quá nên nhún nhảy theo. Tớ vẽ ngay lên Kính Mờ Bếp: viên nho đeo tai nghe!',
          focus: KINH, do: [['call', 'nhay', N1, CA], ['walk', 'noi', [A + 1.72, -0.22], [A + 2.0, 3], 1.7], ['walk', 'doozie', [A + 3.28, -0.22], [A + 2.6, 2], 1.9], ['delay', 1200, ['pose', 'noi', 'pointAt', [A + 2.45, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['walk', 'com', [A - 0.8, -0.35], [A + 0.6, 2], 1.3]] },
        { voice: 'com', speaker: 'Cốm', text: 'Có phải nhờ nhạc không, mình thử cho công bằng nhé! Bác Khe trông một con suối sủi bọt, cả nhóm mang loa với nho sang đó đi!',
          do: [['call', 'nhay', N1, CA], ['walk', 'com', [A + 0.25, 0.3], [A + 0.3, 3], 1.5], ['delay', 1000, ['pose', 'com', 'cheer', [A + 0.3, 3], true]], ['walk', 'noi', [A + 1.25, 0.3], [A + 1.0, 3], 1.5], ['delay', 1300, ['pose', 'noi', 'cheer', [A + 1.0, 3]]], ['delay', 1400, ['rattle', 900]], ['walk', 'cunbo', [A - 0.75, 0.35], [A - 0.4, 3], 1.6, 'cheer'], ['pose', 'cosui', 'wave', [A - 0.4, 3]]] },
      ] },
    { id: 's2', title: 'Suối sủi bọt của bác Khe', zone: 'b', light: 'day',
      camera: { target: [B - 0.45, 1.16, -0.7], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [B + 0.3, 0.86, -0.4], yaw: 0, pitch: 7, dist: 4.5, fov: 41 },
      startActors: { bakhe: { x: B - 0.75, z: -0.62, yaw: 0 }, com: { x: B - 2.1, z: 0.05, yaw: 25 }, noi: { x: B + 0.3, z: 0.1, yaw: -15 }, doozie: { x: B + 2.75, z: -0.2, yaw: -40 }, cunbo: { x: B - 2.95, z: 0.25, yaw: 35 } },
      setup: [['call', 'nghi'], ['emit', 'bubbles', { at: 'suoi', d: [0, 0.02, 0] }, { loop: true, id: 'suoi1', rate: 16, area: [0.5, 0.01, 0.25] }], ['emit', 'notes', { at: 'loa2', d: [0, 0.32, 0.05] }, { loop: true, rate: 1.4, area: [0.12, 0.03, 0.03] }]],
      beats: [
        { voice: 'bakhe', speaker: 'Bác Khe', text: 'Chào các cháu! Suối này sủi bọt lăn tăn mà nước vẫn lạnh, không phải nước sôi đâu. Khí từ lòng đất sâu đã tan vào nước đấy.',
          do: [['pose', 'bakhe', 'wave', [B - 0.7, 3], true], ['delay', 2600, ['pose', 'bakhe', 'pointAt', [B - 1.9, 0.6], true]], ['delay', 900, ['pose', 'com', 'wave', [B - 1.6, 3]]], ['delay', 3000, ['pose', 'noi', 'gasp', [B + 0.2, 3]]]] },
        { voice: 'bakhe', speaker: 'Bác Khe', text: 'Xem suối thì đứng ngoài dây, không cúi sát, không tự uống nhé. Thử nho thì ta dùng nước trong chai cô Sủi gửi sang.',
          focus: { target: [B - 2.0, 0.86, -0.9], yaw: 0, pitch: 10, dist: 3.75, fov: 41 },
          do: [['pose', 'bakhe', 'pointAt', [B - 1.7, 0.5], true], ['walk', 'com', [B - 1.75, 0.05], [B - 1.7, 2], 1.3], ['walk', 'cunbo', [B - 2.6, 0.12], [B - 2.3, 2], 1.3], ['delay', 4200, ['pose', 'bakhe', 'wave', [B - 0.9, 3], true]], ['walk', 'noi', [B + 0.35, 0.3], [B - 0.6, 2], 1.3]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hai cốc giống nhau, nho giống nhau, cùng nghe một bài nhạc. Chỉ khác một cốc nước thường, một cốc nước có ga. Bé thả nho vào nhé!',
          do: [['call', 'dira', 'bakhe', [[B - 0.25, -1.22], [B + 0.42, -1.56], [B + 0.8, -1.88], [B + 1.55, -1.92]], [B + 1.5, 3]], ['walk', 'com', [B + 0.0, -0.3], [B + 0.7, 1.0], 2.0], ['walk', 'noi', [B + 3.05, 0.0], [B + 2.2, 1.4], 2.2], ['walk', 'doozie', [B + 3.75, -0.05], [B + 2.6, 1.4], 1.6], ['show', 'cocga/sui'], ['call', 'sui', 'cocga/sui', 0.046, 0.06], ['delay', 1500, ['pose', 'com', 'pointAt', [B + 0.8, 0.4], true]]],
          interactive: { type: 'drag', hint: '👆 Kéo mỗi thìa nho tới một cốc', focus: COC, settleMs: 3600,
            items: [{ prop: 'thia1', to: thu(-0.42, 0.47, 0.09), rot: [0, 8, 0], size: 84, goalSize: 76, snap: 60, do: [['hide', 'thia1/nho'], ...all(N2, (k, i) => ['put', k, thu(-0.45 + COT[i][0], 0.49, 0.08 + COT[i][1]), [0, 20 + i * 70, 0], 0]), ...roi(N2, CT, 0), ['delay', 1200, ['put', 'thia1', thu(-0.17, 0.030, 0.22), [0, 8, 0], 600, 0.08]]] },
              { prop: 'thia2', to: thu(0.42, 0.47, 0.09), rot: [0, 172, 0], size: 84, goalSize: 76, snap: 60, do: [['hide', 'thia2/nho'], ...all(N3, (k, i) => ['put', k, thu(0.45 + COT[i][0], 0.49, 0.08 + COT[i][1]), [0, 20 + i * 70, 0], 0]), ...roi(N3, CG, 0), ['delay', 1200, ['put', 'thia2', thu(0.17, 0.030, 0.22), [0, 172, 0], 600, 0.08]], ['delay', 1900, ['call', 'nhay', N3, CG]]] }],
            onDone: [['hide', 'thia1/nho'], ['hide', 'thia2/nho'], ['put', 'thia1', thu(-0.17, 0.030, 0.22), [0, 8, 0], 0], ['put', 'thia2', thu(0.17, 0.030, 0.22), [0, 172, 0], 0], ...nam(N2, CT), ...all(N3, (k) => ['show', k]), ['call', 'nhay', N3, CG], ['pose', 'com', 'gasp', [B + 0.7, 1.4]], ['pose', 'bakhe', 'clap', [B + 0.9, 2]]], doneText: '💃 Chỉ nho trong nước có ga nhảy!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, hai cốc cùng nghe nhạc mà cốc nước thường nằm im re! Giờ bé vặn loa cho tắt hẳn, xem nho bên kia có đứng lại không?',
          do: [['walk', 'doozie', [B + 2.95, -0.15], [B + 2.0, 1.2], 1.8], ['walk', 'noi', [B + 3.85, 0.1], [B + 2.6, 1.6], 1.8], ['delay', 900, ['pose', 'doozie', 'pointAt', [B + 2.2, 0.6], true]]],
          interactive: { type: 'slider', hint: '👆 Kéo để vặn nhỏ loa', from: '🔊', to: '🔇', focus: COC, drive: [['turn', 'loa2/num', [0, 0, 250], [0, 0, 0]]], steps: [{ at: 0.4, hint: '🔉 Nhỏ dần, nhỏ dần...' }, { at: 0.86, do: [['stop', 'notes']] }],
            onDone: [['stop', 'notes'], ['turn', 'loa2/num', [0, 0, 250], 0], ['emit', 'sparkle', thu(0.45, 0.36, 0.1), { n: 12 }], ['pose', 'doozie', 'gasp', [B + 2.2, 2]], ['pose', 'com', 'gasp', [B + 0.7, 1.4]]], doneText: '🤫 Nhạc tắt mà nho vẫn nhảy!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Loa im rồi mà nho vẫn nhảy tưng tưng! Vậy là không phải nhờ nhạc. Ơ kìa, có hạt gì tròn tròn bám quanh viên nho!',
          focus: { target: [B + 2.38, 0.76, -0.75], yaw: 0, pitch: 8, dist: 3.15, fov: 40, up: 0.05 },
          do: [['stop', 'notes'], ['walk', 'noi', [B + 2.62, -0.12], [B + 2.3, 3], 1.8], ['walk', 'doozie', [B + 3.4, -0.1], [B + 2.6, 2], 1.6], ['delay', 1300, ['pose', 'noi', 'pointAt', [B + 2.0, 0.6], true]], ['delay', 2600, ['rattle', 1100]]] },
        { voice: 'bakhe', speaker: 'Bác Khe', text: 'Cháu tinh mắt lắm! Đó là bọt khí các-bô-níc, trong suối có, trong chai cũng có. Muốn xem bọt làm gì, mình phải phóng thật to lên!',
          focus: { target: [B + 1.55, 0.86, -0.9], yaw: 0, pitch: 7, dist: 3.8, fov: 41, up: 0.05 }, do: [['stop', 'notes'], ['pose', 'bakhe', 'clap', [B + 1.5, 3], true], ['delay', 2800, ['pose', 'bakhe', 'pointAt', [B + 0.9, -0.4], true]], ['walk', 'noi', [B + 2.75, 0.0], [B + 2.2, 3], 1.6], ['walk', 'com', [B + 0.25, -0.25], [B + 0.6, 2], 1.4], ['delay', 1900, ['pose', 'noi', 'cheer', [B + 2.4, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc phao tí hon', zone: 'c', light: 'day',
      camera: { target: [C, 1.26, -0.8], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C, 1.0, -0.8], yaw: 0, pitch: 6, dist: 4.9, fov: 41 },
      startActors: { noi: { x: C, z: 0.15, yaw: 0 }, com: { x: C - 1.62, z: -1.0, yaw: 30 }, doozie: { x: C + 1.72, z: -0.45, yaw: -35 }, cunbo: { x: C - 2.95, z: 0.3, yaw: 40 }, cosui: { x: C + 2.75, z: -0.7, yaw: -25 } },
      setup: [['call', 'nghi']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Phóng to là nghề của tớ! Chai nước ơi, nho khô ơi... Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', chai(0, 0.6, 0.3), { ms: 1600, rate: 34, area: [0.5, 0.35, 0.2] }]],
            ...all(['chaito', 'napto', 'nhoto'], (p) => ['size', p, 0.05, 0]), ...all(['chaito', 'napto', 'nhoto'], (p) => ['hide', p]), ['delay', 1900, ['show', 'chaito']], ['delay', 1950, ['size', 'chaito', 1, 1100, 0.05]], ['delay', 2750, ['show', 'napto']], ['delay', 2750, ['size', 'napto', 1, 420, 0.05]], ['delay', 2950, ['show', 'nhoto']], ['delay', 2950, ['size', 'nhoto', 1, 420, 0.05]],
            ['delay', 3300, ['fx', chai(0, 1.2, 0.7)]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.0, 1.2]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C + 1.0, 1.2]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'cosui', speaker: 'Cô Sủi', text: 'Nắp đóng kín thì khí bị nén, tan hẳn vào nước. Mấy hạt trắng kia là khí, được giọt nước ôm quanh. Mắt mình chẳng thấy bọt đâu!',
          focus: TO, do: [['walk', 'noi', [C - 2.72, 0.35], [C - 1.6, 2], 2.4], ['walk', 'doozie', [C + 2.75, -0.05], [C + 1.9, 2], 1.8], ['delay', 500, ['walk', 'cosui', [C + 1.34, -0.72], [C + 1.0, 2], 1.8]], ['delay', 1400, ['pose', 'cosui', 'pointAt', [C + 0.9, 0.6], true]], ...all(HK, (i) => ['delay', 3000 + 130 * i, ['size', `chaito/k${i}`, 1.3, 260, 1]]), ...all(HK, (i) => ['delay', 3300 + 130 * i, ['size', `chaito/k${i}`, 1, 260, 1.3]])] },
        { voice: 'com', speaker: 'Cốm', text: 'Chai thật thì để người lớn mở, còn chai mô hình này bé xoay được. Xoay nắp từng chút một, nghe xì một tiếng rồi nhìn viên nho nhé!',
          focus: TO, do: [['pose', 'com', 'pointAt', [C - 0.9, 0.9], true]],
          interactive: { type: 'spin', hint: '👆 Xoay ngón tay để mở nắp', at: chai(0, 1.5, 0), size: 150, turns: 3, helpMs: 3000, focus: { ...TO, target: [C, 1.12, -1.4] },
            drive: [['turn', 'napto', [0, 1080, 0], [0, 0, 0]], ['move', 'napto', [0, 0.10, 0], [0, 0, 0]], ...tuKhi],
            during: [['emit', 'steam', chai(0, 1.52, 0.1), { n: 1, area: [0.2, 0.02, 0.02] }]], duringMs: 420, steps: [{ at: 0.02, do: bot(0.12) }, { at: 0.35, do: bot(0.2, 500, 0.12), hint: '💨 Xì... khí đang thoát ra!' }, { at: 0.72, do: bot(0.34, 500, 0.2) }],
            onDone: [...bot(0.38, 300, 0.34), ...all(HK, (i) => ['hide', `chaito/k${i}`]), ['show', 'chaito/sui'], ['call', 'sui', 'chaito/sui', 0.125, 0.16], ['put', 'napto', chai(0.86, 1.60, 0.42), [0, 30, 0], 700, 0.12], ['delay', 720, ['put', 'napto', chai(0.86, 0.005, 0.42), [0, 30, 0], 800, 0]], ['pose', 'com', 'cheer', [C - 1.4, 3]]], doneText: '🫧 Khí tụ thành bọt, bám vào nếp nhăn!' } },
        { voice: 'cosui', speaker: 'Cô Sủi', text: 'Vỏ nho nhăn nheo nên bọt dễ bám. Nho nặng hơn nước nên nằm đáy. Mỗi bọt khí là một chiếc phao nhỏ, bé chạm cho phao lớn lên!',
          focus: GAN, do: [...daMo, ['call', 'sui', 'chaito/sui', 0.125, 0.16], ...bot(0.38), ['pose', 'cosui', 'pointAt', [C + 0.9, 0.6], true]],
          interactive: { type: 'tap', hint: '👆 Chạm từng chiếc phao cho lớn', focus: GAN, settleMs: 2600,
            targets: [['b1', -0.285, 0], ['b2', -0.18, 0.172], ['b3', 0, 0.222], ['b4', 0.18, 0.172], ['b5', 0.285, 0]].map(([b, x, y], i) => ({ at: chai(x, NAM + y, 0.15), size: 56, do: [['size', `nhoto/${b}`, 1, 420, 0.38], ['emit', 'sparkle', chai(x, NAM + y, 0.25), { n: 4 }], ['turn', 'nhoto/nho', [0, 0, i % 2 ? 5 : -5], 160], ['delay', 180, ['turn', 'nhoto/nho', [0, 0, 0], 260, [0, 0, i % 2 ? 5 : -5]]]] })),
            onDone: [...bot(1), ['turn', 'nhoto/nho', [0, 0, 0], 0], ['put', 'nhoto', chai(0, NOI, 0.12), [0, 0, 0], 2000, 0], ['pose', 'doozie', 'gasp', [C + 1.6, 2]], ['pose', 'com', 'clap', [C - 1.2, 2]]], doneText: '🎈 Đủ phao rồi, nho nổi lên!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Nho lên tới mặt nước rồi, bọt sắp vỡ đấy! Bé chạm cho mấy chiếc phao vỡ ra. Đố bé, viên nho sẽ làm gì tiếp theo?',
          focus: TO, do: [...daMo, ['call', 'sui', 'chaito/sui', 0.125, 0.16], ...bot(1), ['put', 'nhoto', chai(0, NOI, 0.12), [0, 0, 0], 500, 0], ['pose', 'com', 'pointAt', [C - 0.9, 0.8], true], ['face', 'cosui', [C + 0.8, 1.6]]],
          interactive: { type: 'tap', hint: '👆 Chạm ba chiếc phao trên cùng', focus: { ...GAN, target: [C, 0.92, -1.4] }, settleMs: 2600,
            targets: [['b3', 0, 0.222], ['b2', -0.18, 0.172], ['b4', 0.18, 0.172]].map(([b, x, y], i) => ({ at: chai(x, NOI + y, 0.15), size: 62, do: [['hide', `nhoto/${b}`], ['emit', 'drops', chai(x, NOI + y + 0.08, 0.2), { n: 10 }], ['emit', 'bubbles', chai(x, 0.98, 0.15), { n: 5 }], ...(i === 2 ? [['size', 'nhoto/b1', 0.3, 700, 1], ['size', 'nhoto/b5', 0.3, 700, 1], ['delay', 350, ['put', 'nhoto', chai(0, NAM, 0.12), [0, 0, 0], 1700, 0]]] : [])] })),
            onDone: [['put', 'nhoto', chai(0, NAM, 0.12), [0, 0, 0], 0], ...all(['b2', 'b3', 'b4'], (b) => ['hide', `nhoto/${b}`]), ['size', 'nhoto/b1', 0.3, 0, 0.3], ['size', 'nhoto/b5', 0.3, 0, 0.3], ['pose', 'com', 'cheer', [C - 1.2, 3]]], doneText: '💦 Hết phao, nho lại chìm xuống!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, nho chẳng nghe nhạc! Bọt bám thì nho lên, bọt vỡ thì nho xuống, lặp đi lặp lại thành điệu nhảy. Về sửa hình thôi!',
          focus: { target: [C - 0.3, 1.02, -1.0], yaw: 0, pitch: 6, dist: 4.95, fov: 41, up: 0.04 },
          do: [...daMo, ['call', 'sui', 'chaito/sui', 0.125, 0.16], ['call', 'nhayto'], ['walk', 'noi', [C - 1.3, 0.12], [C - 1.1, 3], 2.6], ['walk', 'com', [C - 2.1, -0.5], [C - 1.6, 2], 1.6], ['delay', 1500, ['pose', 'noi', 'cheer', [C - 1.1, 3], true]], ['delay', 900, ['rattle', 1000]], ['delay', 1400, ['pose', 'com', 'clap', [C - 1.6, 3]]], ['pose', 'doozie', 'cheer', [C + 2.1, 3]], ['pose', 'cosui', 'clap', [C + 1.4, 3]]] },
      ] },
    { id: 's4', title: 'Cốc nước chanh sủi tăm', zone: 'a', light: 'golden',
      camera: { target: [A + 0.35, 1.08, -0.4], yaw: 0, pitch: 6, dist: 5.9, fov: 41 }, close: { target: [A + 0.2, 0.84, -0.3], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { cosui: { x: A - 0.80, z: -1.92, yaw: 5 }, com: { x: A - 1.75, z: -0.4, yaw: 40 }, doozie: { x: A + 3.28, z: -0.22, yaw: -35 }, noi: { x: A + 1.72, z: -0.22, yaw: 15 }, cunbo: { x: A - 2.55, z: 0.1, yaw: 45 } },
      setup: [['call', 'nghi'], ['stop', 'notes'], ...all(['cocto', 'chai1', 'dianho', ...N1], (p) => ['hide', p]), ...all(['coclemon', 'chai4', 'diada', 'da1', 'da2', 'latchanh', 'batnuoc'], (p) => ['show', p]), ['size', 'coclemon/nuoc', [1, 0.14, 1], 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình đây! Bé lau lớp hơi nước giúp tớ, xem ai đưa viên nho lên nào!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A + 2.3, 0.8], true], ['face', 'doozie', [A + 2.4, 1.5]]],
          interactive: { type: 'erase', doneText: '🫧 Kính sáng rồi, hóa ra là bọt khí!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé! Bọt khí bám vào vỏ nhăn, nâng nho lên như chiếc phao. Tới mặt nước bọt vỡ, nho nặng nên lại chìm.',
          focus: { ...KINH, dist: 2.85 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.4, 1.0], true], ['pose', 'noi', 'clap', [A + 1.8, 3]]] },
        { voice: 'cosui', speaker: 'Cô Sủi', text: 'Nước lạnh giữ ga lâu hơn nước ấm đấy. Bé thả đá viên và lát chanh vào cốc, rồi cô rót nước có ga thật chậm nhé!',
          do: [['kinh', 'ro'], ['pose', 'cosui', 'pointAt', [A - 0.7, -0.6], true], ['walk', 'noi', [A + 1.5, 0.05], [A + 0.8, 3], 1.4], ['walk', 'com', [A - 1.95, -0.3], [A - 0.6, 0.9], 1.3]],
          interactive: { type: 'drag', seq: true, hint: '👆 Thả đá viên, rồi lát chanh vào cốc', focus: { target: [A - 0.42, 0.86, -1.25], yaw: 0, pitch: 12, dist: 2.05, fov: 40 }, settleMs: 400,
            items: [{ prop: 'da1', to: ban(0.112, 0.44, 0.04), rot: [0, 0, 0], size: 70, goalSize: 74, do: [['put', 'da1', ban(0.112, 0.092, 0.04), [0, 0, 0], 420, 0]] },
              { prop: 'da2', to: ban(0.206, 0.44, 0.04), rot: [0, 0, 0], size: 70, goalSize: 74, do: [['put', 'da2', ban(0.206, 0.092, 0.04), [0, 0, 0], 420, 0]] },
              { prop: 'latchanh', to: ban(0.16, 0.44, 0.04), rot: [0, 0, 0], size: 74, goalSize: 74, do: [['put', 'latchanh', ban(0.16, 0.142, 0.04), [0, 0, 0], 480, 0]] }],
            onDone: [['put', 'da1', ban(0.112, 0.092, 0.04), [0, 0, 0], 0], ['put', 'da2', ban(0.206, 0.092, 0.04), [0, 0, 0], 0], ['put', 'latchanh', ban(0.16, 0.142, 0.04), [0, 0, 0], 0], ['delay', 200, ['put', 'chai4', ban(0.60, 0.54, 0.04), [0, 0, 0], 600, 0]], ['delay', 820, ['put', 'chai4', ban(0.60, 0.54, 0.04), [0, 0, 104], 520, 0]], ['delay', 1300, ['emit', 'pour', ban(0.195, 0.42, 0.05), { ms: 1900, rate: 46, area: [0.006, 0.004, 0.006] }]],
              ['delay', 1400, ['size', 'coclemon/nuoc', [1, 1, 1], 2000, [1, 0.14, 1]]], ['delay', 1400, ['size', 'chai4/nuoc', [1, 0.4, 1], 2000, [1, 1, 1]]], ...all([['da1', 0.112], ['da2', 0.206]], ([k, x]) => ['delay', 1750, ['put', k, ban(x, 0.246, 0.04), [0, 0, 0], 1650, 0]]), ['delay', 1750, ['put', 'latchanh', ban(0.16, 0.296, 0.04), [0, 0, 0], 1650, 0]],
              ['delay', 2600, ['show', 'coclemon/sui']], ['delay', 2600, ['call', 'sui', 'coclemon/sui', 0.046, 0.06]], ['delay', 3450, ['put', 'chai4', ban(0.60, 0.54, 0.04), [0, 0, 0], 420, 0]], ['delay', 3900, ['put', 'chai4', ban(0.60, 0, 0), [0, 0, 0], 600, 0]], ['pose', 'cosui', 'clap', [A - 0.5, 3]]], doneText: '🍋 Mát lạnh, sủi tăm lách tách!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ có bát nước mát riêng rồi. Đố các bạn, muốn mở chai nước có ga thì mình nên làm gì nhỉ?',
          do: [['size', 'coclemon/nuoc', 1, 0], ['show', 'coclemon/sui'], ['call', 'sui', 'coclemon/sui', 0.046, 0.06], ['walk', 'cunbo', [A - 1.55, 0.2], [A - 1.4, 3], 1.5], ['walk', 'com', [A + 0.62, -0.05], [A + 0.4, 2], 1.8], ['delay', 900, ['pose', 'cunbo', 'wave', [A - 1.4, 3], true]]],
          interactive: { type: 'pick', hint: '🍾 Muốn mở chai nước có ga thì...', options: ['Lắc thật mạnh rồi mở', 'Nhờ người lớn mở từ từ'], answer: 1, wrong: '🤔 Lắc mạnh thì bọt trào tung tóe đấy. Chọn lại nhé!', doneText: '👍 Người lớn mở từ từ, chai không trào!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Cô Sủi bưng khay nước chanh, dặn cả nhóm ngồi ngay ngắn, nhai nho thật kỹ. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp bọt khí nhé!',
          do: [...all(['diada', 'coclemon', 'da1', 'da2', 'latchanh'], (p) => ['hide', p]), ['show', 'khaycoc'], ['pose', 'com', 'cheer', [A + 0.4, 4]], ['pose', 'doozie', 'cheer', [A + 2.4, 4]], ['pose', 'noi', 'cheer', [A + 1.2, 4]], ['pose', 'cosui', 'wave', [A - 0.6, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Trong cốc nào thì nho khô nhảy múa?', options: ['Cốc có nhạc thật hay', 'Cốc nước thường', 'Cốc nước có ga'], answer: 2, praise: '🎉 Đúng rồi! Tắt nhạc nho vẫn nhảy trong nước có ga!', hint: 'Nhớ hai cốc nước trên bàn bác Khe nhé!' },
            { q: 'Vì sao nho nổi lên rồi lại chìm xuống?', options: ['Vì bọt bám vào rồi bọt vỡ', 'Vì nho tập bơi', 'Vì nho nghe nhạc'], answer: 0, praise: '🎉 Giỏi lắm! Bọt là phao, phao vỡ thì nho chìm!', hint: 'Nhớ mấy chiếc phao trong chai khổng lồ nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ nhảy một điệu tiễn bé đây, lốc cốc! Hẹn chương sau nhé: có mấy cọng rau nằm bẹp dí, gọi mãi chẳng chịu ngồi dậy!',
          do: [...all(['diada', 'coclemon', 'da1', 'da2', 'latchanh'], (p) => ['hide', p]), ['show', 'khaycoc'], ['walk', 'noi', [A + 1.3, 0.3], [A + 1.0, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 1.0, 3], true]], ['pose', 'com', 'clap', [A + 0.3, 3]], ['walk', 'cunbo', [A - 0.1, 0.32], [A, 3], 1.6, 'cheer'], ['delay', 1500, ['fx', [A + 0.4, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.4, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
