// Chương 2 · Vụ Án Cơn Giận Bùng Nổ.
// Ba khu liền mạch: a sân bóng chày (x -12) · b lối đất & Mây Giận sau hàng rào xanh (x 0) · c góc hòa giải dưới cây phượng (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 2,
  id: 'thamtu-ch02',
  v: 1,
  icon: '😤',
  lesson: 'Khi giận, hãy hít thật sâu, đếm chậm đến mười, rồi nói cảm xúc của mình bằng lời nhé!',
  cast: ['ti', 'bong', 'bap'],
  props: {
    mubong: { zone: 'a', at: 'mubongspot', rot: [0, 18, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    bongchay: { zone: 'a', at: 'bongspot', rot: [0, -14, 0] },
    gaybong: { zone: 'a', at: 'gayspot', rot: [0, 26, 0] },
    daugiay1: { zone: 'a', model: 'daugiay', at: 'giay1', rot: [0, -16, 0] },
    daugiay2: { zone: 'a', model: 'daugiay', at: 'giay2', rot: [0, -12, 0] },
    daugiay3: { zone: 'a', model: 'daugiay', at: 'giay3', rot: [0, -10, 0] },
    corap1: { zone: 'a', model: 'corap', at: 'corap1', rot: [0, -8, 0] },
    corap2: { zone: 'a', model: 'corap', at: 'corap2', rot: [0, -4, 0] },
    corap3: { zone: 'b', model: 'corap', at: 'corap3', rot: [0, -6, 0] },
    daugiay4: { zone: 'b', model: 'daugiay', at: 'giay4', rot: [0, -6, 0] },
    maygian: { zone: 'b', at: 'maygianspot', rot: [0, -16, 0], hidden: true },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -12, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.8, -0.78, 12, 0.92],
    ['tulip', A + 3.85, -0.74, -8, 0.95],
    ['chauHoa', B - 3.7, -1.75, 10, 0.95],
    ['tulip', B + 3.9, -0.82, 0, 0.95],
    ['chauHoa', C - 3.55, -0.82, 12, 0.95],
    ['camTuCau', C + 3.85, -0.85, -10, 0.92],
  ],
  butterflies: [
    ['Vang', A + 2.4, 1.55, -1.2, 0.48, 0.8],
    ['Hong', C - 1.2, 1.9, -1.6, 0.52, 0.78],
  ],
  flocks: [{ model: 'chim', at: [1.5, 5.9, -9], r: [5.2, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Sân bóng chày (Trang 1, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Sân bóng chày',
      camera: { target: [A + 0.1, 1.05, -1.35], yaw: 0, pitch: 4, dist: 6.3, fov: 41 },
      close: { target: [A - 0.52, 0.84, -1.30], yaw: 0, pitch: 5, dist: 3.9, fov: 41 },
      startActors: {
        bong: { x: A - 2.38, z: -0.96, yaw: 42 },
        ti: { x: A - 1.24, z: -1.68, yaw: 24 },
        com: { x: A + 0.18, z: -1.04, yaw: -42 },
        sao: { x: A + 0.56, y: 1.24, z: -0.52, yaw: -22 },
      },
      setup: [
        ['show', 'mubong'],
        ['show', 'mubong/bui'],
        ['size', 'mubong/than', [1.18, 0.44, 1.18], 0],
        ['show', 'bongchay'],
        ['show', 'gaybong'],
        ['hide', 'maygian'],
      ],
      cham: [
        { goc: 't1.c1', at: 'ti', d: [0, 0.48, 0], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'bongchay', d: [0, 0.18, 0], tu: 2, den: 3 },
        { goc: 't1.c3', at: 'bong', d: [0, 0.46, 0], tu: 4, den: 6, pose: 'wave' },
      ],
      beats: [
        { goc: 't1.l1', do: [['pose', 'com', 'wave', [A - 0.3, 2.5]], ['pose', 'sao', 'cheer', 'com']] },
        {
          goc: 't1.l2',
          focus: { target: [A - 1.12, 0.68, -1.62], yaw: 4, pitch: 5, dist: 3.55, fov: 41 },
          do: [['pose', 'ti', 'bendPull', [A - 0.9, 2.5]], ['face', 'com', 'ti']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.68, 0.72, -1.32], yaw: -3, pitch: 5, dist: 3.65, fov: 41 },
          do: [['pose', 'ti', 'pointAt', 'bongchay', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't1.l4',
          focus: { target: [A - 0.62, 0.20, -1.92], yaw: 2, pitch: 20, dist: 1.75, fov: 40 },
          do: [['emit', 'chalk', 'mubong', { n: 6, area: [0.16, 0.04, 0.14] }], ['pose', 'ti', 'bendPull', 'mubong']],
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 1.48, 0.72, -1.04], yaw: 5, pitch: 4, dist: 3.85, fov: 41 },
          do: [['walk', 'bong', [A - 1.82, -0.88], 'com', 1.45, 'wave'], ['delay', 450, ['pose', 'bong', 'wave', 'com', true]], ['face', 'com', 'bong']],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.68, 0.72, -1.14], yaw: 0, pitch: 4, dist: 4.15, fov: 41 },
          do: [['pose', 'com', 'cheer', [A - 1.05, 1.5], true], ['pose', 'bong', 'clap', 'com'], ['face', 'ti', 'com']],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.05, 0.88, -0.96], yaw: -4, pitch: 4, dist: 3.85, fov: 41 },
          do: [['fly', 'sao', [A + 0.44, 1.24, -0.48], 'com', 1.4], ['pose', 'sao', 'cheer', 'com', true], ['pose', 'com', 'pointAt', 'daugiay1']],
        },
      ],
    },

    // ── Cảnh 2: Dấu giày to (Trang 2, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Dấu giày to',
      camera: { target: [A + 1.05, 0.92, -1.25], yaw: 0, pitch: 5, dist: 6.4, fov: 41 },
      close: { target: [A + 0.95, 0.74, -1.10], yaw: 0, pitch: 6, dist: 3.9, fov: 41 },
      travelMs: 2200,
      startActors: {
        bong: { x: A - 1.62, z: -1.02, yaw: 52 },
        ti: { x: A - 1.18, z: -1.66, yaw: 34 },
        com: { x: A + 0.16, z: -1.24, yaw: 52 },
        sao: { x: A - 0.36, y: 1.32, z: -0.45, yaw: 28 },
      },
      setup: [
        ['show', 'mubong'],
        ['show', 'mubong/bui'],
        ['size', 'mubong/than', [1.18, 0.44, 1.18], 0],
        ['show', 'daugiay1'],
        ['show', 'daugiay2'],
        ['show', 'daugiay3'],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 2, den: 3 },
        { goc: 't2.c2', at: 'daugiay2', d: [0, 0.14, 0], tu: 4, den: 4 },
        { goc: 't2.c3', at: 'sao', d: [0, 0.30, 0], tu: 5, den: 6, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A + 0.56, 0.74, -1.28], yaw: -3, pitch: 6, dist: 3.7, fov: 41 },
          do: [
            ['pose', 'com', 'inspectGlasses', 'daugiay1'],
            ['delay', 500, ['appear', 'kinhlup', [A + 0.86, 1.06, -1.96], 'daugiay1']],
            ['delay', 500, ['emit', 'sparkle', [A + 0.86, 1.16, -1.92], { n: 14, area: [0.22, 0.22, 0.12] }]],
          ],
        },
        {
          goc: 't2.l2',
          do: [['pose', 'kinhlup', 'pointAt', 'daugiay1', true], ['face', 'com', 'daugiay1']],
          interactive: {
            type: 'tap',
            seq: true,
            hint: '👟 Chạm lần theo đúng 3 dấu giày to nhé!',
            doneText: '🔎 Đã lần ra cả 3 dấu giày dẫn sang hàng rào!',
            focus: { target: [A + 2.02, 0.36, -1.04], yaw: 0, pitch: 18, dist: 4.15, fov: 42 },
            targets: [
              {
                at: { at: 'daugiay1', d: [0, 0.05, 0] },
                size: 78,
                do: [['fly', 'kinhlup', [A + 0.92, 0.84, -1.52], 'daugiay1', 2.4], ['emit', 'sparkle', 'daugiay1', { n: 10, area: [0.18, 0.06, 0.12] }], ['fx', 'daugiay1']],
              },
              {
                at: { at: 'daugiay2', d: [0, 0.05, 0] },
                size: 78,
                do: [['fly', 'kinhlup', [A + 2.08, 0.84, -1.78], 'daugiay2', 2.4], ['emit', 'sparkle', 'daugiay2', { n: 10, area: [0.18, 0.06, 0.12] }], ['fx', 'daugiay2']],
              },
              {
                at: { at: 'daugiay3', d: [0, 0.05, 0] },
                size: 78,
                do: [['fly', 'kinhlup', [A + 3.24, 0.84, -2.06], 'daugiay3', 2.4], ['emit', 'sparkle', 'daugiay3', { n: 12, area: [0.18, 0.06, 0.12] }], ['fx', 'daugiay3']],
              },
            ],
            onDone: [
              ['pose', 'com', 'cheer', 'daugiay3'],
              ['pose', 'bong', 'clap', 'daugiay3'],
            ],
          },
        },
        {
          goc: 't2.l3',
          focus: { target: [A + 0.45, 0.72, -1.16], yaw: -4, pitch: 6, dist: 3.65, fov: 41 },
          do: [['fly', 'kinhlup', [A + 1.18, 1.06, -1.96], 'com', 2.2], ['pose', 'com', 'pointAt', 'daugiay2', true]],
        },
        {
          goc: 't2.l4',
          focus: { target: [A + 0.88, 0.88, -1.62], yaw: 0, pitch: 5, dist: 3.6, fov: 41 },
          do: [['pose', 'kinhlup', 'wave', 'com', true], ['face', 'bong', 'kinhlup']],
        },
        {
          goc: 't2.l5',
          focus: { target: [A + 3.25, 0.64, -1.42], yaw: -4, pitch: 8, dist: 3.85, fov: 41 },
          do: [['pose', 'bong', 'pointAt', 'corap1', true], ['emit', 'sparkle', 'corap1', { n: 8, area: [0.22, 0.06, 0.14] }], ['face', 'com', 'corap1']],
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.12, 0.76, -1.42], yaw: 4, pitch: 5, dist: 3.85, fov: 41 },
          do: [['pose', 'ti', 'pointAt', 'corap2', true], ['face', 'bong', 'ti']],
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 0.92, 0.78, -1.25], yaw: 0, pitch: 4, dist: 4.85, fov: 41 },
          do: [['pose', 'bong', 'wave', [A + 5.0, -1.2]], ['pose', 'com', 'idle', [A + 5.0, -1.2]], ['pose', 'ti', 'idle', [A + 5.0, -1.2]], ['pose', 'sao', 'cheer', [A + 5.0, -1.2]]],
        },
      ],
    },

    // ── Cảnh 3: Mây Giận (Trang 3, khu b)
    {
      zone: 'b',
      light: 'golden',
      title: 'Mây Giận',
      camera: { target: [B - 0.18, 0.96, -1.45], yaw: 0, pitch: 4, dist: 6.3, fov: 41 },
      close: { target: [B + 0.05, 0.76, -1.45], yaw: 0, pitch: 5, dist: 3.9, fov: 41 },
      travelMs: 5200,
      startActors: {
        bong: { x: B - 2.32, z: -1.12, yaw: 48 },
        ti: { x: B - 1.56, z: -2.06, yaw: 36 },
        com: { x: B - 0.88, z: -1.08, yaw: 52 },
        bap: { x: B + 0.22, z: -1.72, yaw: -24 },
        sao: { x: B - 1.24, y: 1.30, z: -0.52, yaw: 30 },
        kinhlup: { x: B + 1.48, y: 1.34, z: -2.26, yaw: -26 },
      },
      setup: [
        ['show', 'daugiay4'],
        ['show', 'corap3'],
        ['hide', 'maygian'],
      ],
      cham: [
        { goc: 't3.c1', at: 'maygian', d: [0, 0.68, 0], tu: 1, den: 2 },
        { goc: 't3.c2', at: 'bap', d: [0, 0.54, 0], tu: 0, den: 0 },
        { goc: 't3.c3', at: 'bong', d: [0, 0.46, 0], tu: 3, den: 6 },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B + 0.12, 0.68, -1.62], yaw: -4, pitch: 5, dist: 3.45, fov: 41 },
          do: [['pose', 'bap', 'bendPull', [B - 0.4, 2.2]], ['face', 'com', 'bap'], ['face', 'bong', 'bap']],
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.66, 0.82, -1.64], yaw: -3, pitch: 4, dist: 3.6, fov: 41 },
          do: [
            ['show', 'maygian'],
            ['size', 'maygian', [0.96, 0.96, 0.96], 850, [0.16, 0.16, 0.16]],
            ['emit', 'dust', 'maygian', { n: 10, area: [0.35, 0.25, 0.20] }],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B + 0.66, 0.94, -1.86], yaw: -4, pitch: 4, dist: 3.8, fov: 41 },
          do: [['show', 'maygian'], ['size', 'maygian', 0.96, 0], ['pose', 'kinhlup', 'pointAt', 'maygian', true]],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.14, 0.72, -1.52], yaw: 2, pitch: 5, dist: 3.5, fov: 41 },
          do: [['pose', 'bap', 'pointAt', 'com', true], ['face', 'sao', 'bap']],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 1.56, 0.72, -1.24], yaw: 5, pitch: 5, dist: 3.65, fov: 41 },
          do: [['pose', 'bong', 'reachTouch', 'bap', true], ['face', 'bap', 'bong']],
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 0.34, 0.74, -1.58], yaw: -3, pitch: 5, dist: 3.6, fov: 41 },
          do: [['pose', 'bap', 'bendPull', 'bong', true]],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.72, 0.86, -1.58], yaw: -2, pitch: 4, dist: 3.7, fov: 41 },
          do: [
            ['size', 'maygian', [1.14, 1.14, 1.14], 800, [0.96, 0.96, 0.96]],
            ['emit', 'sparks', 'maygian', { n: 10, area: [0.35, 0.30, 0.20] }],
            ['pose', 'sao', 'gasp', 'maygian'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Đếm đến mười (Trang 4, khu b)
    {
      zone: 'b',
      light: 'golden',
      title: 'Đếm đến mười',
      camera: { target: [B - 0.10, 0.96, -1.48], yaw: 0, pitch: 4, dist: 6.1, fov: 41 },
      close: { target: [B + 0.18, 0.76, -1.48], yaw: 0, pitch: 5, dist: 3.85, fov: 41 },
      travelMs: 2200,
      startActors: {
        bong: { x: B - 2.24, z: -1.14, yaw: 44 },
        ti: { x: B - 1.52, z: -2.06, yaw: 36 },
        com: { x: B - 0.78, z: -1.08, yaw: 48 },
        bap: { x: B + 0.22, z: -1.68, yaw: -20 },
        sao: { x: B - 1.18, y: 1.30, z: -0.52, yaw: 28 },
        kinhlup: { x: B + 1.48, y: 1.34, z: -2.28, yaw: -24 },
      },
      setup: [
        ['show', 'maygian'],
        ['size', 'maygian', [1.14, 1.14, 1.14], 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'maygian', d: [0, 0.65, 0], tu: 0, den: 1 },
        { goc: 't4.c2', at: 'com', d: [0, 0.46, 0], tu: 2, den: 3 },
        { goc: 't4.c3', at: 'bap', d: [0, 0.54, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B - 0.28, 0.76, -1.32], yaw: 4, pitch: 4, dist: 3.65, fov: 41 },
          do: [['pose', 'com', 'reachTouch', 'bap', true], ['face', 'bap', 'com']],
        },
        {
          goc: 't4.l2',
          focus: { target: [B + 0.22, 0.72, -1.58], yaw: -3, pitch: 5, dist: 3.45, fov: 41 },
          do: [['pose', 'bap', 'bendPull', 'com', true]],
        },
        {
          goc: 't4.l3',
          focus: { target: [B - 0.92, 0.94, -0.82], yaw: 4, pitch: 4, dist: 3.65, fov: 41 },
          do: [['fly', 'sao', [B - 0.88, 1.24, -0.56], 'bap', 1.4], ['pose', 'sao', 'pointAt', 'maygian', true]],
        },
        {
          goc: 't4.l4',
          focus: { target: [B - 0.28, 0.76, -1.36], yaw: 0, pitch: 4, dist: 3.85, fov: 41 },
          do: [['pose', 'com', 'wave', 'bap', true], ['pose', 'bap', 'idle', 'com']],
        },
        {
          goc: 't4.l5',
          do: [['pose', 'com', 'idle', 'maygian'], ['pose', 'bap', 'idle', 'maygian']],
          interactive: {
            type: 'tap',
            hint: '🌬️ Chạm Mây Giận 3 nhịp thở sâu (1… 10) để hạ nhiệt nhé!',
            doneText: '✨ Hít sâu, đếm đến 10! Mây Giận nhỏ xíu lại!',
            focus: { target: [B + 0.82, 0.86, -1.62], yaw: 0, pitch: 5, dist: 3.25, fov: 41 },
            drive: [['size', 'maygian', [0.28, 0.28, 0.28], [1.14, 1.14, 1.14]]],
            targets: [
              {
                at: { at: 'maygian', d: [0, 0.34, 0.08] },
                times: 3,
                size: 112,
                each: [['emit', 'bubbles', { at: 'maygian', d: [0, 0.36, 0.08] }, { n: 8, area: [0.22, 0.16, 0.14] }]],
              },
            ],
            onDone: [
              ['emit', 'sparkle', { at: 'maygian', d: [0, 0.32, 0.08] }, { n: 12, area: [0.24, 0.20, 0.14] }],
              ['pose', 'bap', 'wave', 'com'],
              ['pose', 'com', 'clap', 'bap'],
            ],
          },
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.28, 0.78, -1.56], yaw: -3, pitch: 5, dist: 3.55, fov: 41 },
          do: [['show', 'maygian'], ['size', 'maygian', [0.28, 0.28, 0.28], 0], ['pose', 'bap', 'wave', 'com', true]],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.56, 0.86, -1.56], yaw: 0, pitch: 4, dist: 3.85, fov: 41 },
          do: [
            ['size', 'maygian', [0.02, 0.02, 0.02], 1100, [0.28, 0.28, 0.28]],
            ['emit', 'sparkle', { at: 'maygian', d: [0, 0.28, 0.06] }, { ms: 1800, rate: 14, area: [0.32, 0.28, 0.20] }],
            ['emit', 'motes', { at: 'maygian', d: [0, 0.34, 0.06] }, { ms: 2000, rate: 12, area: [0.36, 0.30, 0.20] }],
            ['delay', 1150, ['hide', 'maygian']],
            ['pose', 'sao', 'cheer', 'bap'],
          ],
        },
      ],
    },

    // ── Cảnh 5: Bắp xin lỗi (Trang 5, khu c)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Bắp xin lỗi',
      camera: { target: [C - 0.12, 1.28, -1.45], yaw: 0, pitch: 3, dist: 6.85, fov: 44 },
      close: { target: [C + 0.05, 0.84, -1.25], yaw: 0, pitch: 4, dist: 4.15, fov: 41 },
      travelMs: 5300,
      startActors: {
        bong: { x: C - 2.02, z: -1.02, yaw: 38 },
        ti: { x: C - 1.18, z: -1.18, yaw: 34 },
        com: { x: C - 0.22, z: -0.94, yaw: 24 },
        bap: { x: C + 0.80, z: -0.98, yaw: -38 },
        sao: { x: C - 0.08, y: 1.24, z: -0.52, yaw: 18 },
        kinhlup: { x: C + 1.02, y: 1.26, z: -2.28, yaw: -22 },
      },
      setup: [
        ['hide', 'maygian'],
        ['show', 'mubong'],
        ['show', 'mubong/bui'],
        ['size', 'mubong/than', [1.18, 0.44, 1.18], 0],
        ['put', 'mubong', [C + 0.26, 0.016, -1.36], [0, 14, 0], 0, 0],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'mubong', d: [0, 0.24, 0], tu: 1, den: 1 },
        { goc: 't5.c2', at: 'ti', d: [0, 0.48, 0], tu: 2, den: 2 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 3, den: 5, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'bap', 'reachTouch', 'mubong']],
          interactive: {
            type: 'drag',
            hint: '🧢 Kéo mũ bóng chày trả cho Bắp để phủi sạch nhé!',
            doneText: '✨ Bắp phủi sạch chiếc mũ rồi!',
            focus: { target: [C + 0.58, 0.56, -1.16], yaw: 0, pitch: 8, dist: 3.15, fov: 41 },
            items: [{
              prop: 'mubong',
              to: { at: [C + 0.78, 0.56, -0.76] },
              rot: [0, -28, 0],
              size: 92,
              goalSize: 78,
              snap: 56,
              grab: [0, 0.08, 0],
            }],
            onDone: [
              ['size', 'mubong/than', [1.0, 1.0, 1.0], 350, [1.18, 0.44, 1.18]],
              ['hide', 'mubong/bui'],
              ['emit', 'dust', [C + 0.78, 0.62, -0.76], { n: 8, area: [0.16, 0.10, 0.12] }],
              ['emit', 'sparkle', [C + 0.78, 0.64, -0.76], { n: 12, area: [0.16, 0.12, 0.12] }],
              ['delay', 350, ['put', 'mubong', 'muhoagiaispot', [0, -16, 0], 550, 0.18]],
              ['pose', 'bap', 'cheer', 'ti'],
            ],
          },
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.18, 0.80, -1.06], yaw: 0, pitch: 3, dist: 4.35, fov: 41 },
          do: [
            ['show', 'mubong'],
            ['hide', 'mubong/bui'],
            ['size', 'mubong/than', [1.0, 1.0, 1.0], 0],
            ['put', 'mubong', 'muhoagiaispot', [0, -16, 0], 0, 0],
            ['pose', 'bap', 'wave', 'ti', true],
            ['face', 'ti', 'bap'],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.85, 0.78, -1.14], yaw: 3, pitch: 3, dist: 4.05, fov: 41 },
          do: [['pose', 'ti', 'cheer', 'bap', true], ['pose', 'bong', 'clap', 'ti']],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.15, 0.90, -0.96], yaw: 2, pitch: 3, dist: 4.15, fov: 41 },
          do: [['pose', 'sao', 'wave', 'bap', true], ['face', 'com', 'sao']],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.52, 0.92, -1.52], yaw: -4, pitch: 3, dist: 4.15, fov: 41 },
          do: [['pose', 'kinhlup', 'clap', 'com', true], ['pose', 'com', 'cheer', 'kinhlup'], ['pose', 'bap', 'clap', 'kinhlup']],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.56, 0.72, -1.64], yaw: -8, pitch: 22, dist: 1.78, fov: 40 },
          do: [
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
          focus: { target: [C + 1.35, 1.24, -1.55], yaw: 0, pitch: 3, dist: 5.15, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.72, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.65, 3.8, -5.2], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.5, 2.4]]],
            ['delay', 1200, ['pose', 'bap', 'wave', [C + 2.5, 2.4]]],
            ['delay', 1200, ['pose', 'ti', 'wave', [C + 2.5, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.12, 0.88, -1.25], yaw: 0, pitch: 3, dist: 4.95, fov: 41 },
          do: [['hide', 'trangbay'], ['pose', 'com', 'cheer', [C, 3]], ['pose', 'bap', 'wave', [C, 3]], ['pose', 'ti', 'wave', [C, 3]], ['pose', 'bong', 'cheer', [C, 3]]],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.12, 0.84, -1.28], yaw: 0, pitch: 3, dist: 4.95, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C, 3]],
            ['pose', 'bap', 'cheer', [C, 3]],
            ['pose', 'ti', 'cheer', [C, 3]],
            ['pose', 'bong', 'cheer', [C, 3]],
            ['pose', 'sao', 'cheer', [C, 3]],
            ['pose', 'kinhlup', 'cheer', [C, 3]],
            ['emit', 'confetti', [C + 0.18, 2.1, -0.8], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
