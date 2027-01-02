// Chương 7 · Bóng Ma Trong Phòng Tối.
// Ba khu liền mạch: a Phòng Gối Ôm đèn tắt (x -12) · b Góc ghế trứng tai mèo & công tắc đèn (x 0) · c Góc đèn ngủ vàng ấm, kệ sách nhỏ (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 7,
  id: 'thamtu-ch07',
  v: 1,
  icon: '🌙',
  lesson: 'Khi sợ tối, bé nhớ gọi ba mẹ và bật một chiếc đèn ngủ dịu ấm nhé!',
  cast: ['khoai', 'ba'],
  props: {
    // Zone A
    bongma_a: { zone: 'a', model: 'bongma', at: 'bong_a', hidden: true },
    mayso_a: { zone: 'a', model: 'mayso', at: [A - 0.86, 1.02, -0.96], hidden: true },
    goibong_a: { zone: 'a', model: 'goibong', at: 'goi_a', rot: [0, 12, 0] },
    denngu_a: { zone: 'a', model: 'denngu', at: 'den_a', rot: [0, -14, 0] },
    // Zone B
    bongma_b: { zone: 'b', model: 'bongma', at: 'bong_b' },
    mayso_b: { zone: 'b', model: 'mayso', at: [B - 1.18, 1.02, -1.00], hidden: true },
    ghetrung: { zone: 'b', model: 'ghetrung', at: 'ghetrung', rot: [0, -22, 0] },
    chantrang: { zone: 'b', model: 'chantrang', at: 'chan_tren_ghe', rot: [0, -18, 0] },
    aokhoac: { zone: 'b', model: 'aokhoac', at: 'ao_tren_ghe', rot: [0, -22, 0] },
    congtac: { zone: 'b', model: 'congtac', at: 'congtac' },
    denphong: { zone: 'b', model: 'denphong', at: 'denphong' },
    denngu_b: { zone: 'b', model: 'denngu', at: 'den_b', rot: [0, 10, 0] },
    cuaso: { zone: 'b', model: 'cuaso', at: 'cuaso' },
    // Zone C
    mayso_c: { zone: 'c', model: 'mayso', at: [C - 0.72, 1.02, -0.94] },
    goibong_c: { zone: 'c', model: 'goibong', at: 'goi_c', rot: [0, 14, 0], hold: { socket: 'FRONT', offset: [0, -0.09, 0.17] } },
    denngu_c: { zone: 'c', model: 'denngu', at: 'den_c', rot: [0, -12, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.9, -0.78, 12, 0.95],
    ['tulip', A + 4.1, -0.78, 0, 0.92],
    ['chauHoa', B - 3.9, -0.78, 8, 0.95],
    ['camTuCau', B + 4.1, -0.78, -10, 0.95],
    ['chauHoa', C - 3.9, -0.78, 10, 0.95],
    ['tulip', C + 4.1, -0.78, -6, 0.92],
  ],
  scenes: [
    // ── Cảnh 1: Bóng lạ trên tường (Trang 1, khu a, dusk)
    {
      zone: 'a',
      light: 'dusk',
      title: 'Bóng lạ trên tường',
      camera: { target: [A - 0.05, 1.06, -1.35], yaw: 0, pitch: 5, dist: 6.2, fov: 41 },
      close: { target: [A - 0.08, 0.72, -1.20], yaw: 0, pitch: 6, dist: 4.1, fov: 41 },
      startActors: {
        khoai: { x: A - 0.85, z: -0.95, yaw: 24 },
        com: { x: A + 0.02, z: -0.92, yaw: -16 },
        sao: { x: A + 0.78, y: 1.12, z: -1.04, yaw: -22 },
      },
      setup: [
        ['hide', 'bongma_a'],
        ['hide', 'mayso_a'],
        ['glow', 'denngu_a/chup', 0.45, 0, '#ffe89c'],
      ],
      cham: [
        { goc: 't1.c1', at: 'khoai', d: [0, 0.48, 0], tu: 0, den: 2 },
        { goc: 't1.c2', at: 'mayso_a', d: [0, 0.22, 0], tu: 5, den: 5 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.26, 0], tu: 6, den: 6, pose: 'cheer' },
      ],
      beats: [
        { goc: 't1.l1', do: [['pose', 'khoai', 'cheer', 'com'], ['pose', 'com', 'wave', 'khoai']] },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.42, 0.68, -1.05], yaw: 2, pitch: 6, dist: 3.7, fov: 41 },
          do: [['pose', 'khoai', 'wave', [A - 0.2, 2.2], true], ['face', 'com', [A - 0.4, 2.0]]],
        },
        {
          goc: 't1.l3',
          focus: { target: [A + 0.16, 0.78, -1.70], yaw: -3, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['glow', 'denngu_a/chup', 0.04, 300, 0.45, '#ffe89c'],
            ['show', 'bongma_a'],
            ['size', 'bongma_a', 1.0, 500, 0.15],
            ['pose', 'khoai', 'gasp', [A - 0.3, 2.2]],
            ['pose', 'com', 'gasp', [A + 0.2, 2.2]],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.36, 0.72, -1.85], yaw: -3, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['turn', 'bongma_a', [0, 0, 7], 450, [0, 0, -6]],
            ['delay', 460, ['turn', 'bongma_a', [0, 0, -7], 450, [0, 0, 7]]],
            ['delay', 920, ['turn', 'bongma_a', [0, 0, 5], 450, [0, 0, -7]]],
            ['delay', 1380, ['turn', 'bongma_a', [0, 0, 0], 400, [0, 0, 5]]],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 0.38, 0.68, -1.05], yaw: 3, pitch: 6, dist: 3.7, fov: 41 },
          do: [['pose', 'khoai', 'gasp', [A - 0.2, 2.4], true], ['face', 'com', [A - 0.6, 2.0]]],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.56, 0.78, -1.05], yaw: 2, pitch: 5, dist: 3.8, fov: 41 },
          do: [
            ['show', 'mayso_a'],
            ['size', 'mayso_a', 0.85, 550, 0.12],
            ['pose', 'khoai', 'gasp', [A - 0.3, 2.2]],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.04, 0.76, -1.02], yaw: -2, pitch: 5, dist: 4.1, fov: 41 },
          do: [['fly', 'sao', [A + 0.66, 1.12, -1.04], 'khoai', 1.5], ['pose', 'sao', 'wave', [A + 0.2, 2.4], true], ['face', 'khoai', [A + 0.1, 2.2]]],
        },
      ],
    },

    // ── Cảnh 2: Mây Sợ (Trang 2, khu a, dusk)
    {
      zone: 'a',
      light: 'dusk',
      title: 'Mây Sợ',
      camera: { target: [A - 0.02, 1.06, -1.35], yaw: 0, pitch: 5, dist: 6.1, fov: 41 },
      close: { target: [A - 0.08, 0.72, -1.20], yaw: 0, pitch: 6, dist: 4.1, fov: 41 },
      travelMs: 1800,
      startActors: {
        khoai: { x: A - 0.92, z: -0.98, yaw: 26 },
        com: { x: A - 0.06, z: -0.95, yaw: 14 },
        sao: { x: A + 0.82, y: 1.12, z: -1.04, yaw: -28 },
      },
      setup: [
        ['show', 'bongma_a'],
        ['size', 'bongma_a', 1, 0],
        ['turn', 'bongma_a', [0, 0, 0], 0],
        ['show', 'mayso_a'],
        ['put', 'mayso_a', [A - 0.92, 1.02, -0.98], [0, 0, 0], 0, 0],
        ['size', 'mayso_a', 0.88, 0],
        ['glow', 'denngu_a/chup', 0.04, 0, '#ffe89c'],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.34, 0], tu: 2, den: 3 },
        { goc: 't2.c2', at: 'mayso_a', d: [0, 0.22, 0], tu: 4, den: 5 },
        { goc: 't2.c3', at: 'khoai', d: [0, 0.48, 0], tu: 0, den: 1 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A - 0.52, 0.66, -1.05], yaw: 3, pitch: 6, dist: 3.7, fov: 41 },
          do: [['pose', 'khoai', 'bendPull', [A - 0.4, 2.2], true]],
        },
        {
          goc: 't2.l2',
          focus: { target: [A - 0.28, 0.70, -1.05], yaw: -2, pitch: 6, dist: 3.8, fov: 41 },
          do: [['pose', 'com', 'wave', [A - 0.1, 2.4], true], ['face', 'khoai', [A - 0.4, 2.2]]],
        },
        {
          goc: 't2.l3',
          focus: { target: [A + 0.18, 0.78, -1.55], yaw: -2, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['appear', 'kinhlup', [A + 0.42, 0.98, -1.78], [A + 0.2, 2.2]],
            ['emit', 'sparkle', [A + 0.56, 1.08, -2.35], { n: 10, area: [0.18, 0.18, 0.10] }],
            ['face', 'com', [A + 0.2, 2.4]],
          ],
        },
        {
          goc: 't2.l4',
          focus: { target: [A + 0.14, 0.78, -1.52], yaw: -3, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'kinhlup', 'wave', [A + 0.2, 2.6], true], ['pose', 'com', 'idle', [A + 0.1, 2.4]]],
        },
        {
          goc: 't2.l5',
          focus: { target: [A + 0.22, 0.80, -1.08], yaw: -3, pitch: 5, dist: 4.0, fov: 41 },
          do: [['pose', 'sao', 'pointAt', 'bongma_a', true], ['face', 'com', [A + 0.3, 2.4]]],
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.24, 0.70, -1.05], yaw: 2, pitch: 6, dist: 3.8, fov: 41 },
          do: [['pose', 'com', 'wave', [A - 0.3, 2.4], true], ['pose', 'khoai', 'idle', [A - 0.3, 2.2]]],
        },
        {
          goc: 't2.l7',
          focus: { target: [A - 0.62, 0.80, -1.05], yaw: 2, pitch: 5, dist: 3.8, fov: 41 },
          do: [
            ['size', 'mayso_a', 1.04, 520, 0.86],
            ['delay', 540, ['size', 'mayso_a', 0.94, 420, 1.04]],
            ['delay', 980, ['size', 'mayso_a', 1.06, 480, 0.94]],
          ],
        },
      ],
    },

    // ── Cảnh 3: Gọi Ba (Trang 3, khu b, dusk)
    {
      zone: 'b',
      light: 'dusk',
      title: 'Gọi Ba',
      camera: { target: [B - 0.08, 1.06, -1.45], yaw: 0, pitch: 5, dist: 6.2, fov: 41 },
      close: { target: [B - 0.78, 0.74, -1.22], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      travelMs: 5200,
      startActors: {
        khoai: { x: B - 1.18, z: -0.98, yaw: 28 },
        com: { x: B - 0.42, z: -0.95, yaw: -8 },
        kinhlup: { x: B + 0.16, y: 1.00, z: -1.72, yaw: -16 },
        sao: { x: B + 0.72, y: 1.14, z: -1.08, yaw: -22 },
      },
      setup: [
        ['show', 'bongma_b'],
        ['size', 'bongma_b', 1, 0],
        ['show', 'mayso_b'],
        ['put', 'mayso_b', [B - 1.18, 1.02, -0.98], [0, 0, 0], 0, 0],
        ['size', 'mayso_b', 0.92, 0],
        ['show', 'chantrang'],
        ['put', 'chantrang', 'chan_tren_ghe', [0, -18, 0], 0, 0],
        ['show', 'aokhoac'],
        ['put', 'aokhoac', 'ao_tren_ghe', [0, -22, 0], 0, 0],
        ['turn', 'cuaso/canhT', [0, 62, 0], 0],
        ['turn', 'cuaso/canhP', [0, -62, 0], 0],
        ['glow', 'denphong/chup', 0.04, 0, '#ffe89c'],
        ['glow', 'denngu_b/chup', 0.04, 0, '#ffe89c'],
        ['turn', 'congtac/nut', [-12, 0, 0], 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'ba', d: [0, 0.68, 0], tu: 1, den: 2 },
        { goc: 't3.c2', at: 'ba', d: [0, 0.68, 0], tu: 3, den: 4 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.26, 0], tu: 5, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B - 0.72, 0.72, -1.10], yaw: 2, pitch: 6, dist: 3.9, fov: 41 },
          do: [['pose', 'com', 'wave', [B - 1.6, 1.6], true], ['face', 'khoai', [B - 0.8, 2.0]]],
        },
        {
          goc: 't3.l2',
          focus: { target: [B - 1.24, 0.78, -1.24], yaw: 4, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['appear', 'ba', [B - 1.94, 0.05, -1.08], [B - 1.1, 1.8]],
            ['pose', 'ba', 'wave', [B - 1.1, 2.0], true],
            ['face', 'com', [B - 1.2, 2.0]],
            ['face', 'khoai', [B - 1.3, 2.2]],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.92, 0.74, -1.18], yaw: 2, pitch: 6, dist: 4.1, fov: 41 },
          do: [['pose', 'khoai', 'pointAt', [B + 0.6, 1.2], true], ['face', 'ba', [B - 1.0, 2.0]]],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 1.30, 0.78, -1.10], yaw: 4, pitch: 5, dist: 4.0, fov: 41 },
          do: [['pose', 'ba', 'reachTouch', 'khoai', true], ['pose', 'khoai', 'idle', [B - 1.2, 2.2]]],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 1.22, 0.80, -1.32], yaw: 3, pitch: 5, dist: 4.2, fov: 41 },
          do: [['pose', 'ba', 'pointAt', 'congtac', true], ['face', 'com', [B - 1.0, 2.0]]],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 1.22, 0.74, -1.10], yaw: 3, pitch: 6, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'khoai', 'reachTouch', 'ba'],
            ['pose', 'ba', 'idle', [B - 1.2, 2.2]],
            ['pose', 'com', 'idle', [B - 0.6, 2.2]],
          ],
        },
        {
          goc: 't3.l7',
          do: [['pose', 'sao', 'cheer', 'congtac', true], ['pose', 'ba', 'pointAt', 'congtac']],
          interactive: {
            type: 'tap',
            hint: '💡 Chạm công tắc 3 lần bật đèn cùng Ba!',
            doneText: '✨ Bật đèn sáng ấm rồi!',
            focus: { target: [B - 1.42, 0.98, -2.86], yaw: 0, pitch: 6, dist: 2.55, fov: 41 },
            targets: [
              {
                at: { at: 'congtac', d: [0, 0.17, 0.06] },
                times: 3,
                size: 86,
                each: [
                  ['emit', 'sparkle', { at: 'congtac', d: [0, 0.17, 0.08] }, { n: 8, area: [0.12, 0.12, 0.06] }],
                ],
                do: [
                  ['turn', 'congtac/nut', [12, 0, 0], 260, [-12, 0, 0]],
                  ['glow', 'denphong/chup', 0.95, 420, 0.04, '#ffeaa0'],
                  ['glow', 'denngu_b/chup', 0.85, 420, 0.04, '#ffeaa0'],
                  ['emit', 'sparkle', 'denphong', { n: 16, area: [0.22, 0.22, 0.14] }],
                ],
              },
            ],
            onDone: [
              ['pose', 'ba', 'clap', 'khoai'],
              ['pose', 'com', 'cheer', 'ba'],
              ['pose', 'khoai', 'cheer', 'ba'],
            ],
          },
        },
      ],
    },

    // ── Cảnh 4: Bóng ma là gì? (Trang 4, khu b, night)
    {
      zone: 'b',
      light: 'night',
      title: 'Bóng ma là gì?',
      camera: { target: [B + 0.30, 0.92, -1.55], yaw: 0, pitch: 5, dist: 6.4, fov: 41 },
      close: { target: [B + 0.55, 0.74, -1.50], yaw: -2, pitch: 6, dist: 4.3, fov: 41 },
      travelMs: 1800,
      startActors: {
        ba: { x: B - 1.92, z: -1.08, yaw: 30 },
        khoai: { x: B - 1.18, z: -1.00, yaw: 24 },
        com: { x: B - 0.36, z: -0.94, yaw: 18 },
        kinhlup: { x: B + 0.18, y: 1.02, z: -1.72, yaw: -16 },
        sao: { x: B + 0.76, y: 1.24, z: -1.06, yaw: -22 },
      },
      setup: [
        ['show', 'bongma_b'],
        ['size', 'bongma_b', 0.88, 0],
        ['show', 'mayso_b'],
        ['put', 'mayso_b', [B - 1.18, 1.02, -1.00], [0, 0, 0], 0, 0],
        ['size', 'mayso_b', 0.82, 0],
        ['show', 'chantrang'],
        ['put', 'chantrang', 'chan_tren_ghe', [0, -18, 0], 0, 0],
        ['show', 'aokhoac'],
        ['put', 'aokhoac', 'ao_tren_ghe', [0, -22, 0], 0, 0],
        ['turn', 'cuaso/canhT', [0, 62, 0], 0],
        ['turn', 'cuaso/canhP', [0, -62, 0], 0],
        ['turn', 'congtac/nut', [12, 0, 0], 0],
        ['glow', 'denphong/chup', 0.95, 0, '#ffeaa0'],
        ['glow', 'denngu_b/chup', 0.90, 0, '#ffeaa0'],
        ['turn', 'ghetrung/ghe', [0, 0, 0], 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'khoai', d: [0, 0.48, 0], tu: 4, den: 5 },
        { goc: 't4.c2', at: 'com', d: [0, 0.48, 0], tu: 2, den: 2 },
        { goc: 't4.c3', at: 'ba', d: [0, 0.68, 0], tu: 3, den: 3 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 1.48, 0.70, -1.96], yaw: -5, pitch: 5, dist: 3.3, fov: 41 },
          do: [
            ['emit', 'sparkle', 'ghetrung', { n: 12, area: [0.35, 0.35, 0.25] }],
            ['face', 'com', [B + 0.8, 1.8]],
            ['face', 'khoai', [B + 0.2, 2.0]],
          ],
        },
        {
          goc: 't4.l2',
          do: [['pose', 'com', 'pointAt', 'chantrang']],
          interactive: {
            type: 'drag',
            strict: false,
            hint: '🧺 Kéo chăn trắng và áo khoác sang ghế gỗ!',
            doneText: '🪑 À ha! Chiếc ghế trứng tai mèo đây rồi!',
            focus: { target: [B + 1.44, 0.56, -1.96], yaw: -3, pitch: 8, dist: 3.65, fov: 42 },
            items: [
              {
                prop: 'chantrang',
                to: 'ro_chan',
                rot: [0, 6, 0],
                size: 86,
                goalSize: 74,
                snap: 44,
                grab: [0, 0.10, 0],
                do: [['size', 'bongma_b', 0.72, 350, 0.88]],
              },
              {
                prop: 'aokhoac',
                to: 'ro_ao',
                rot: [0, -8, 0],
                size: 86,
                goalSize: 74,
                snap: 44,
                grab: [0, 0.10, 0],
                do: [['size', 'bongma_b', 0.56, 350, 0.72]],
              },
            ],
            onDone: [
              ['emit', 'sparkle', 'ghetrung', { n: 16, area: [0.32, 0.42, 0.22] }],
              ['pose', 'com', 'cheer', [B + 0.4, 2.2]],
              ['pose', 'khoai', 'clap', [B, 2.2]],
            ],
          },
        },
        {
          goc: 't4.l3',
          focus: { target: [B + 0.46, 0.74, -1.52], yaw: -2, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['put', 'chantrang', 'ro_chan', [0, 6, 0], 0, 0],
            ['put', 'aokhoac', 'ro_ao', [0, -8, 0], 0, 0],
            ['size', 'bongma_b', 0.56, 0],
            ['pose', 'com', 'wave', [B + 0.2, 2.4], true],
            ['face', 'khoai', [B - 0.3, 2.2]],
          ],
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 0.15, 0.82, -1.68], yaw: -2, pitch: 5, dist: 4.6, fov: 41 },
          do: [['pose', 'ba', 'pointAt', 'cuaso', true], ['face', 'com', [B + 0.1, 2.2]], ['face', 'khoai', [B - 0.3, 2.2]]],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 1.56, 0.74, -1.96], yaw: -4, pitch: 5, dist: 3.1, fov: 41 },
          do: [
            ['turn', 'ghetrung/ghe', [0, 0, 6], 450, [0, 0, -5]],
            ['delay', 460, ['turn', 'ghetrung/ghe', [0, 0, -6], 450, [0, 0, 6]]],
            ['delay', 920, ['turn', 'ghetrung/ghe', [0, 0, 4], 420, [0, 0, -6]]],
            ['delay', 1350, ['turn', 'ghetrung/ghe', [0, 0, 0], 380, [0, 0, 4]]],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [B - 0.72, 0.74, -1.16], yaw: 2, pitch: 6, dist: 4.1, fov: 41 },
          do: [['pose', 'khoai', 'cheer', [B - 0.6, 2.4], true], ['face', 'com', [B - 0.6, 2.2]]],
        },
        {
          goc: 't4.l7',
          focus: { target: [B - 0.15, 0.82, -1.65], yaw: 2, pitch: 5, dist: 4.6, fov: 41 },
          do: [
            ['walk', 'ba', [B - 0.76, -1.78], 'cuaso', 1.5],
            ['delay', 550, ['pose', 'ba', 'reachTouch', 'cuaso', true]],
            ['delay', 650, ['turn', 'cuaso/canhT', [0, 0, 0], 700, [0, 62, 0]]],
            ['delay', 650, ['turn', 'cuaso/canhP', [0, 0, 0], 700, [0, -62, 0]]],
            ['delay', 750, ['turn', 'ghetrung/ghe', [0, 0, 0], 300]],
          ],
        },
        {
          goc: 't4.l8',
          focus: { target: [B - 0.90, 0.76, -1.10], yaw: 2, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['turn', 'cuaso/canhT', [0, 0, 0], 0],
            ['turn', 'cuaso/canhP', [0, 0, 0], 0],
            ['size', 'mayso_b', 0.36, 950, 0.82],
            ['pose', 'khoai', 'wave', [B - 0.9, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Đèn ngủ nhỏ (Trang 5, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Đèn ngủ nhỏ',
      camera: { target: [C - 0.02, 1.06, -1.42], yaw: 0, pitch: 5, dist: 6.2, fov: 41 },
      close: { target: [C - 0.25, 0.72, -1.20], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      travelMs: 5200,
      startActors: {
        ba: { x: C - 1.56, z: -0.96, yaw: 30 },
        khoai: { x: C - 0.72, z: -0.94, yaw: 20 },
        com: { x: C + 0.24, z: -0.96, yaw: 26 },
        kinhlup: { x: C + 0.78, y: 1.02, z: -1.72, yaw: -16 },
        sao: { x: C + 0.98, y: 1.14, z: -1.04, yaw: -22 },
      },
      setup: [
        ['show', 'mayso_c'],
        ['put', 'mayso_c', [C - 0.72, 1.02, -0.94], [0, 0, 0], 0, 0],
        ['size', 'mayso_c', 0.40, 0],
        ['show', 'goibong_c'],
        ['put', 'goibong_c', 'goi_c', [0, 14, 0], 0, 0],
        ['glow', 'denngu_c/chup', 0.95, 0, '#ffeaa0'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'ba', d: [0, 0.68, 0], tu: 0, den: 1 },
        { goc: 't5.c2', at: 'khoai', d: [0, 0.48, 0], tu: 2, den: 4 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.26, 0], tu: 5, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          focus: { target: [C - 0.22, 0.76, -1.45], yaw: -1, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['glow', 'denngu_c/chup', 1.05, 500, 0.55, '#ffeaa0'],
            ['emit', 'sparkle', 'denngu_c', { n: 12, area: [0.22, 0.22, 0.14] }],
            ['pose', 'ba', 'pointAt', 'denngu_c', true],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.62, 0.72, -1.06], yaw: 2, pitch: 6, dist: 4.0, fov: 41 },
          do: [
            ['hold', 'khoai', 'goibong_c'],
            ['pose', 'khoai', 'holdShow', [C - 0.6, 2.4], true],
            ['face', 'ba', [C - 0.7, 2.0]],
          ],
        },
        {
          goc: 't5.l3',
          do: [['pose', 'ba', 'wave', [C - 0.8, 2.2], true]],
          interactive: {
            type: 'pick',
            hint: '🌟 Lần sau sợ tối, con chọn cách nào?',
            doneText: '💛 Đúng rồi! Gọi ba mẹ và bật đèn ngủ nhỏ.',
            wrong: '🤔 Cách đó vẫn còn sợ lắm, thử chọn cách an toàn nhé!',
            options: ['Gọi ba mẹ & bật đèn ngủ', 'Trùm chăn kín mít', 'Chạy ra ngoài'],
            answer: 0,
            focus: { target: [C - 0.58, 0.80, -1.12], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
            onDone: [
              ['size', 'mayso_c', 0.20, 650, 0.40],
              ['emit', 'sparkle', 'mayso_c', { n: 14, area: [0.20, 0.16, 0.12] }],
              ['pose', 'ba', 'clap', [C - 0.7, 2.4]],
              ['pose', 'khoai', 'cheer', [C - 0.7, 2.4]],
            ],
          },
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 0.08, 0.78, -1.35], yaw: -2, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['size', 'mayso_c', 0.20, 0],
            ['pose', 'kinhlup', 'cheer', [C + 0.2, 2.6], true],
            ['face', 'com', [C + 0.2, 2.4]],
          ],
        },
        {
          goc: 't5.l5',
          focus: { target: [C - 0.58, 0.78, -1.08], yaw: 2, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['emit', 'sparkle', 'mayso_c', { n: 22, area: [0.30, 0.24, 0.18] }],
            ['size', 'mayso_c', 0.02, 700, 0.22],
            ['delay', 740, ['hide', 'mayso_c']],
            ['pose', 'khoai', 'cheer', [C - 0.6, 2.4]],
          ],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.68, 0.64, -1.68], yaw: -8, pitch: 24, dist: 1.40, fov: 40 },
          do: [
            ['hide', 'mayso_c'],
            ['show', 'sothamtu/viet1'],
            ['show', 'sothamtu/viet2'],
            ['show', 'sothamtu/dauan'],
            ['glow', 'sothamtu/viet1', 0.65, 600, 0],
            ['glow', 'sothamtu/viet2', 0.65, 900, 0],
            ['glow', 'sothamtu/dauan', 0.75, 700, 0],
            ['show', 'dauan'],
            ['put', 'dauan', { at: 'sothamtu', d: [0.04, 0.18, 0.02] }, [0, 0, 0], 700, 0.08],
            ['emit', 'sparkle', 'sothamtu', { ms: 2200, rate: 10, area: [0.20, 0.10, 0.12] }],
          ],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 1.15, 0.96, -1.45], yaw: 0, pitch: 4, dist: 5.2, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -5.6], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 1.8, 2.4]]],
            ['delay', 1200, ['pose', 'khoai', 'wave', [C + 1.8, 2.4]]],
            ['delay', 1200, ['pose', 'ba', 'wave', [C + 1.8, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ nào!',
          focus: { target: [C - 0.18, 0.80, -1.16], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
          do: [['hide', 'trangbay'], ['pose', 'ba', 'wave', [C - 0.2, 3]], ['pose', 'khoai', 'cheer', [C - 0.2, 3]], ['pose', 'com', 'cheer', [C - 0.2, 3]]],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.15, 0.78, -1.16], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'ba', 'clap', [C - 0.2, 3]],
            ['pose', 'khoai', 'cheer', [C - 0.2, 3]],
            ['pose', 'com', 'cheer', [C - 0.2, 3]],
            ['pose', 'sao', 'cheer', [C - 0.2, 3]],
            ['pose', 'kinhlup', 'cheer', [C - 0.2, 3]],
            ['emit', 'confetti', [C - 0.10, 2.0, -0.8], { n: 28, area: [1.1, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
