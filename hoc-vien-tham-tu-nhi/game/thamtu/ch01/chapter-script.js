// Chương 1 · Lời Nói Dối Về Bình Nước.
// Ba khu liền mạch: a nhà Cốm sáng (x -12) · b sân Trường Học Viện Thám Tử Nhí (x 0) · c góc ăn & bàn học tối nhà Cốm (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 1,
  id: 'thamtu-ch01',
  v: 1,
  icon: '🔍',
  lesson: 'Dũng cảm nói thật khi lỡ làm sai và nhớ uống nước đều mỗi giờ ra chơi nhé!',
  cast: ['me', 'ba', 'lichnho', 'may', 'ti'],
  props: {
    binhnuoc: { zone: 'a', at: 'binhspot', hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    cap: { zone: 'a', at: 'capspot', rot: [0, -16, 0] },
    tuypkem: { zone: 'a', at: 'tuypkem', rot: [0, 12, 0] },
    dauchan: { zone: 'b', at: 'manhmoi1', rot: [0, 10, 0] },
    chiecla: { zone: 'b', at: 'manhmoi2', rot: [0, -24, 0] },
    viensoi: { zone: 'b', at: 'manhmoi3', rot: [0, 15, 0] },
    binhloc: { zone: 'c', at: 'binhlocspot', rot: [0, -20, 0] },
    cocnuoc: { zone: 'c', at: 'coc1', hold: { socket: 'FRONT', offset: [0, 0.06, 0.18] } },
    cocnuoc2: { zone: 'c', model: 'cocnuoc', at: 'coc2' },
    khantam: { zone: 'c', at: 'khanspot', rot: [0, 8, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.6, -0.75, 10, 0.95],
    ['tulip', A + 3.9, -0.75, 0, 0.95],
    ['chauHoa', B - 3.6, -1.9, 12, 1.0],
    ['tulip', B + 4.1, -0.7, 0, 0.95],
    ['chauHoa', C - 3.6, -0.8, 10, 0.95],
    ['camTuCau', C + 3.9, -0.85, -10, 0.95],
  ],
  butterflies: [
    ['Hong', B - 2.6, 1.5, -0.6, 0.45, 0.85],
    ['Vang', B + 2.8, 1.6, -0.7, 0.45, 0.8],
  ],
  flocks: [{ model: 'chim', at: [1.0, 5.8, -9], r: [5.0, 0.4, 2.0], n: 6, v: 0.85, s: 2.3, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Bình nước màu xanh (Trang 1, khu a)
    {
      zone: 'a',
      light: 'morning',
      title: 'Bình nước màu xanh',
      camera: { target: [A + 0.05, 1.24, -1.2], yaw: 0, pitch: 3, dist: 6.1, fov: 42 },
      close: { target: [A + 0.05, 0.88, -1.2], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: {
        com: { x: A - 0.52, z: -0.84, yaw: 24 },
        me: { x: A - 1.38, z: -1.36, yaw: 28 },
        ba: { x: A + 1.18, z: -1.36, yaw: -28 },
        sao: { x: A + 0.46, y: 1.26, z: -0.58, yaw: -16 },
      },
      setup: [['show', 'binhnuoc/nuoc'], ['size', 'binhnuoc/nuoc', 1, 0]],
      cham: [
        { goc: 't1.c1', at: 'ba', d: [0, 0.68, 0], tu: 0 },
        { goc: 't1.c2', at: 'me', d: [0, 0.66, 0], tu: 0 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        { goc: 't1.l1', do: [['pose', 'com', 'idle', [A - 0.1, 2.8]]] },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.85, 0.90, -1.12], yaw: 3, pitch: 5, dist: 3.1, fov: 40 },
          do: [['pose', 'me', 'holdShow', [A - 0.2, 2.4], true], ['face', 'com', 'me']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.68, 0.86, -1.04], yaw: -3, pitch: 6, dist: 2.85, fov: 40 },
          do: [['pose', 'com', 'cheer', [A - 0.4, 2.5], true], ['delay', 400, ['emit', 'sparkle', 'tuypkem', { n: 8, area: [0.06, 0.08, 0.06] }]]],
        },
        {
          goc: 't1.l4',
          do: [['pose', 'ba', 'pointAt', 'cap', true], ['face', 'com', 'bannha']],
          interactive: {
            type: 'drag',
            hint: '💧 Kéo bình nước xanh cài vào cặp Cốm nhé!',
            doneText: '🎒 Bình nước đã cài gọn vào cặp!',
            focus: { target: [A + 0.26, 0.72, -1.32], yaw: 0, pitch: 10, dist: 2.35, fov: 40 },
            items: [{
              prop: 'binhnuoc',
              to: { at: 'capspot', d: [0.165, 0.06, 0.045] },
              rot: [0, -16, 0],
              size: 86,
              goalSize: 78,
              snap: 52,
              grab: [0, 0.11, 0],
            }],
            onDone: [
              ['emit', 'sparkle', { at: 'capspot', d: [0.17, 0.14, 0.06] }, { n: 14, area: [0.1, 0.1, 0.06] }],
              ['pose', 'ba', 'clap', [A + 0.4, 2.2]],
              ['pose', 'com', 'cheer', [A + 0.4, 2.2]],
            ],
          },
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.78, 0.96, -1.25], yaw: -4, pitch: 5, dist: 3.1, fov: 40 },
          do: [['put', 'binhnuoc', { at: 'capspot', d: [0.165, 0.06, 0.045] }, [0, -16, 0], 0, 0], ['pose', 'ba', 'wave', [A + 0.2, 2.4], true], ['face', 'com', 'ba']],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.12, 0.90, -1.04], yaw: 0, pitch: 5, dist: 3.6, fov: 41 },
          do: [['pose', 'com', 'wave', [A - 0.1, 2.8], true], ['pose', 'me', 'wave', [A - 0.5, 2.5]], ['pose', 'ba', 'wave', [A + 0.5, 2.5]]],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.18, 1.08, -1.32], yaw: 2, pitch: 4, dist: 3.3, fov: 40 },
          do: [['fly', 'sao', [A + 0.52, 1.24, -0.52], [A + 0.1, 2.8], 1.4], ['pose', 'sao', 'cheer', [A + 0.2, 2.8], true], ['pose', 'com', 'clap', 'sao']],
        },
      ],
    },

    // ── Cảnh 2: Học Viện Thám Tử Nhí (Trang 2, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Học Viện Thám Tử Nhí',
      camera: { target: [B + 0.15, 1.18, -1.35], yaw: 0, pitch: 3, dist: 6.0, fov: 41 },
      close: { target: [B - 0.15, 0.90, -1.25], yaw: 0, pitch: 5, dist: 3.7, fov: 41 },
      travelMs: 5200,
      startActors: {
        com: { x: B - 0.62, z: -1.56, yaw: 22 },
        lichnho: { x: B - 1.38, z: -1.62, yaw: 26 },
        may: { x: B + 0.86, z: -1.38, yaw: -30 },
        sao: { x: B - 0.18, y: 1.22, z: -0.58, yaw: 12 },
      },
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 2 },
        { goc: 't2.c2', at: 'viensoi', d: [0, 0.16, 0], tu: 0 },
        { goc: 't2.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        { goc: 't2.l1', do: [['pose', 'lichnho', 'wave', 'com'], ['pose', 'may', 'wave', 'com'], ['pose', 'com', 'cheer', 'lichnho']] },
        {
          goc: 't2.l2',
          focus: { target: [B - 0.70, 0.90, -1.28], yaw: 4, pitch: 6, dist: 3.2, fov: 40 },
          do: [
            ['pose', 'lichnho', 'holdShow', [B - 0.5, 2.4], true],
            ['delay', 650, ['appear', 'kinhlup', [B - 0.15, 1.06, -2.14], [B - 0.3, 3.0]]],
            ['delay', 650, ['emit', 'sparkle', [B - 0.15, 1.24, -2.02], { n: 16, area: [0.22, 0.22, 0.12] }]],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [B - 0.15, 1.08, -2.02], yaw: 0, pitch: 5, dist: 2.8, fov: 40 },
          do: [['pose', 'kinhlup', 'wave', [B - 0.15, 3.0], true], ['pose', 'com', 'clap', 'kinhlup']],
        },
        {
          goc: 't2.l4',
          focus: { target: [B - 0.15, 1.06, -2.02], yaw: -4, pitch: 5, dist: 3.0, fov: 40 },
          do: [['pose', 'kinhlup', 'pointAt', 'dauchan', true], ['face', 'may', 'kinhlup']],
        },
        {
          goc: 't2.l5',
          focus: { target: [B - 0.85, 0.90, -1.35], yaw: 5, pitch: 6, dist: 3.2, fov: 40 },
          do: [['pose', 'lichnho', 'pointAt', [B - 0.4, 2.4], true], ['face', 'com', 'lichnho']],
        },
        {
          goc: 't2.l6',
          focus: { target: [B + 0.58, 0.86, -1.16], yaw: -5, pitch: 6, dist: 3.0, fov: 40 },
          do: [['pose', 'may', 'pointAt', 'viensoi', true], ['face', 'com', 'may']],
        },
        {
          goc: 't2.l7',
          focus: { target: [B + 0.05, 0.88, -1.15], yaw: 0, pitch: 5, dist: 3.7, fov: 41 },
          do: [['pose', 'com', 'cheer', 'may', true], ['pose', 'may', 'cheer', 'com'], ['pose', 'sao', 'cheer', [B, 2.8]]],
        },
      ],
    },

    // ── Cảnh 3: Mải chơi quên uống (Trang 3, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Mải chơi quên uống',
      camera: { target: [B + 0.42, 1.28, -1.25], yaw: 0, pitch: 3, dist: 6.3, fov: 41 },
      close: { target: [B + 0.46, 0.86, -1.18], yaw: 0, pitch: 7, dist: 3.8, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: B - 0.05, z: -1.56, yaw: 14 },
        ti: { x: B + 1.16, z: -2.28, yaw: -22 },
        may: { x: B - 1.18, z: -1.55, yaw: 32 },
        sao: { x: B - 0.62, y: 1.22, z: -0.58, yaw: 20 },
        kinhlup: { x: B + 0.62, y: 1.18, z: -2.76, yaw: -16 },
      },
      setup: [
        ['show', 'binhnuoc'],
        ['show', 'binhnuoc/nuoc'],
        ['size', 'binhnuoc/nuoc', 1, 0],
        ['put', 'binhnuoc', [B + 2.02, 0.0, -1.52], [0, -18, 0], 0, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'ti', d: [0, 0.46, 0], tu: 1 },
        { goc: 't3.c2', at: 'sao', d: [0, 0.30, 0], tu: 1, pose: 'wave' },
        { goc: 't3.c3', at: 'may', d: [0, 0.46, 0], tu: 1 },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [['pose', 'com', 'inspectGlasses', 'dauchan'], ['pose', 'ti', 'pointAt', 'dauchan']],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm soi đủ 3 manh mối trên sân trường!',
            doneText: '🔎 Đã soi đủ dấu chân, chiếc lá và viên sỏi!',
            focus: { target: [B + 0.46, 0.42, -1.08], yaw: 0, pitch: 18, dist: 3.35, fov: 42 },
            targets: [
              {
                at: { at: 'dauchan', d: [0, 0.04, 0] },
                size: 74,
                do: [['fly', 'kinhlup', [B + 0.46, 1.08, -2.76], 'dauchan', 2.2], ['emit', 'sparkle', 'dauchan', { n: 10, area: [0.16, 0.06, 0.14] }], ['fx', 'dauchan']],
              },
              {
                at: { at: 'chiecla', d: [0, 0.04, 0] },
                size: 74,
                do: [['fly', 'kinhlup', [B - 0.68, 1.08, -2.76], 'chiecla', 2.2], ['emit', 'sparkle', 'chiecla', { n: 10, area: [0.14, 0.06, 0.12] }], ['fx', 'chiecla']],
              },
              {
                at: { at: 'viensoi', d: [0, 0.05, 0] },
                size: 74,
                do: [['fly', 'kinhlup', [B + 1.56, 1.08, -2.76], 'viensoi', 2.2], ['emit', 'sparkle', 'viensoi', { n: 10, area: [0.14, 0.06, 0.12] }], ['fx', 'viensoi']],
              },
            ],
            onDone: [
              ['fly', 'kinhlup', [B + 0.62, 1.18, -2.76], 'com', 2.2],
              ['pose', 'com', 'cheer', [B + 0.2, 2.8]],
              ['pose', 'ti', 'clap', 'com'],
            ],
          },
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.65, 0.78, -1.25], yaw: -4, pitch: 8, dist: 3.0, fov: 40 },
          do: [['fly', 'kinhlup', [B + 0.62, 1.18, -2.76], 'com', 2.0], ['pose', 'ti', 'pointAt', 'dauchan', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.42, 1.08, -1.02], yaw: 4, pitch: 6, dist: 3.1, fov: 40 },
          do: [['fly', 'sao', [B - 0.42, 1.18, -0.58], 'com', 1.5], ['pose', 'sao', 'pointAt', 'binhnuoc', true]],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.05, 0.86, -1.3], yaw: 0, pitch: 6, dist: 2.9, fov: 40 },
          do: [['pose', 'com', 'wave', 'sao', true], ['delay', 700, ['pose', 'com', 'pointAt', 'dauchan', true]]],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 1.65, 0.74, -1.45], yaw: -4, pitch: 7, dist: 3.0, fov: 40 },
          do: [['walk', 'com', [B + 1.58, -1.58], 'binhnuoc', 1.6], ['delay', 900, ['pose', 'com', 'gasp', 'binhnuoc']]],
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 1.65, 0.80, -1.45], yaw: -6, pitch: 6, dist: 2.7, fov: 40 },
          do: [['hold', 'com', 'binhnuoc'], ['pose', 'com', 'holdShow', [B + 1.5, 2.5], true]],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 2.60, 0.72, -1.24], yaw: -6, pitch: 6, dist: 3.05, fov: 40 },
          do: [
            ['walk', 'com', [B + 2.48, -1.16], 'goccay', 1.5],
            ['delay', 650, ['put', 'binhnuoc', [B + 2.84, 0.56, -1.24], [0, 0, -118], 550, 0.12]],
            ['delay', 1000, ['emit', 'drops', [B + 3.00, 0.40, -1.32], { ms: 1600, rate: 16, area: [0.06, 0.05, 0.06] }]],
            ['delay', 1050, ['size', 'binhnuoc/nuoc', [1, 0.04, 1], 1400, [1, 1, 1]]],
          ],
        },
        {
          goc: 't3.l8',
          focus: { target: [B + 2.08, 0.76, -1.18], yaw: -2, pitch: 5, dist: 3.65, fov: 40 },
          do: [
            ['put', 'binhnuoc', [B + 2.82, 0.0, -1.54], [0, -15, 0], 300, 0.08],
            ['size', 'binhnuoc/nuoc', [1, 0.04, 1], 0],
            ['fly', 'sao', [B + 1.72, 1.14, -1.12], 'com', 2.4],
            ['pose', 'sao', 'gasp', 'com', true],
            ['face', 'com', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Lời nói dối (Trang 4, khu c)
    {
      zone: 'c',
      light: 'golden',
      title: 'Lời nói dối',
      camera: { target: [C - 0.18, 1.18, -1.25], yaw: 0, pitch: 3, dist: 5.8, fov: 41 },
      close: { target: [C - 0.40, 0.88, -1.2], yaw: 0, pitch: 6, dist: 3.5, fov: 41 },
      travelMs: 5400,
      startActors: {
        com: { x: C - 0.36, z: -0.88, yaw: 210 },
        ba: { x: C - 1.62, z: -0.86, yaw: 36 },
        me: { x: C + 0.48, z: -0.86, yaw: -28 },
        sao: { x: C - 0.92, y: 1.40, z: -0.32, yaw: 20 },
        kinhlup: { x: C + 0.28, y: 1.12, z: -2.14, yaw: -16 },
      },
      setup: [
        ['hide', 'binhnuoc'],
        ['show', 'cocnuoc'],
        ['show', 'cocnuoc2'],
        ['show', 'binhloc'],
        ['show', 'sothamtu'],
      ],
      cham: [
        { goc: 't4.c1', at: 'me', d: [0, 0.66, 0], tu: 0 },
        { goc: 't4.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 0 },
        { goc: 't4.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [
            ['walk', 'com', [C - 0.92, -0.96], 'bancom', 1.4],
            ['delay', 650, ['hold', 'com', 'cocnuoc']],
            ['delay', 850, ['pose', 'com', 'holdShow', 'bancom']],
          ],
        },
        {
          goc: 't4.l2',
          focus: { target: [C - 1.12, 0.96, -1.05], yaw: 5, pitch: 5, dist: 3.1, fov: 40 },
          do: [['put', 'cocnuoc', 'coc1', [0, 0, 0], 300, 0.06], ['pose', 'ba', 'pointAt', 'com', true], ['face', 'com', 'ba']],
        },
        {
          goc: 't4.l3',
          focus: { target: [C - 0.78, 0.88, -1.0], yaw: -3, pitch: 6, dist: 2.8, fov: 40 },
          do: [['pose', 'com', 'idle', 'ba', true]],
        },
        {
          goc: 't4.l4',
          focus: { target: [C - 0.78, 0.84, -0.98], yaw: 0, pitch: 7, dist: 2.6, fov: 40 },
          do: [['pose', 'com', 'bendPull', [C - 0.8, 2.0]]],
        },
        {
          goc: 't4.l5',
          focus: { target: [C - 0.12, 1.06, -1.45], yaw: -4, pitch: 5, dist: 3.2, fov: 40 },
          do: [['fly', 'kinhlup', [C + 0.05, 1.10, -2.06], 'com', 1.4], ['pose', 'kinhlup', 'pointAt', 'com', true], ['face', 'com', 'kinhlup']],
        },
        {
          goc: 't4.l6',
          focus: { target: [C - 0.62, 0.84, -0.98], yaw: 2, pitch: 8, dist: 2.8, fov: 40 },
          do: [['pose', 'com', 'bendPull', [C - 0.7, 2.2]], ['pose', 'sao', 'wave', 'com']],
        },
      ],
    },

    // ── Cảnh 5: Dũng cảm nói thật (Trang 5, khu c)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Dũng cảm nói thật',
      camera: { target: [C + 0.48, 1.18, -1.25], yaw: 0, pitch: 3, dist: 5.8, fov: 41 },
      close: { target: [C + 0.82, 0.88, -1.18], yaw: 0, pitch: 6, dist: 3.5, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: C + 0.42, z: -0.86, yaw: 34 },
        me: { x: C + 1.86, z: -0.84, yaw: -38 },
        sao: { x: C - 0.22, y: 1.24, z: -0.58, yaw: 24 },
        kinhlup: { x: C + 1.02, y: 1.12, z: -2.14, yaw: -16 },
      },
      setup: [
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
        ['show', 'tuypkem'],
        ['put', 'tuypkem', 'kemtoispot', [0, 14, 0], 0, 0],
        ['show', 'khantam'],
      ],
      cham: [
        { goc: 't5.c1', at: 'me', d: [0, 0.66, 0], tu: 0 },
        { goc: 't5.c2', at: 'me', d: [0, 0.66, 0], tu: 4 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 5, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'me', 'reachTouch', 'com'], ['face', 'com', 'me']],
        },
        {
          goc: 't5.l2',
          focus: { target: [C + 1.05, 0.94, -0.98], yaw: -4, pitch: 5, dist: 3.1, fov: 40 },
          do: [['pose', 'me', 'holdShow', 'com', true], ['face', 'com', 'me']],
        },
        {
          goc: 't5.l3',
          focus: { target: [C + 1.12, 0.96, -0.98], yaw: -5, pitch: 5, dist: 3.0, fov: 40 },
          do: [['pose', 'me', 'pointAt', 'com', true]],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 1.08, 0.95, -0.98], yaw: 2, pitch: 5, dist: 3.1, fov: 40 },
          do: [['pose', 'me', 'wave', 'com', true]],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.68, 0.88, -0.94], yaw: 4, pitch: 6, dist: 2.9, fov: 40 },
          do: [['pose', 'com', 'bendPull', 'me', true], ['delay', 1000, ['pose', 'com', 'idle', 'me', true]]],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.12, 0.94, -0.98], yaw: -3, pitch: 5, dist: 3.1, fov: 40 },
          do: [['pose', 'me', 'clap', 'com', true], ['delay', 900, ['pose', 'me', 'wave', 'com', true]], ['pose', 'com', 'cheer', 'me']],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 0.25, 0.96, -0.94], yaw: 3, pitch: 5, dist: 3.1, fov: 40 },
          do: [['pose', 'com', 'cheer', 'sao', true], ['pose', 'sao', 'cheer', 'com']],
        },
        {
          goc: 't5.l8',
          do: [['pose', 'me', 'pointAt', 'tuypkem', true]],
          interactive: {
            type: 'swipe',
            hint: '🧴 Xoa nhẹ kem dưỡng cho da tay Cốm mềm nhé!',
            doneText: '✨ Da tay mềm mại rồi!',
            at: { at: 'kemtoispot', d: [0, 0.08, 0.04] },
            size: 185,
            strokes: 6,
            focus: { target: [C + 0.86, 0.68, -1.36], yaw: 0, pitch: 15, dist: 2.05, fov: 40 },
            each: [
              ['emit', 'bubbles', { at: 'kemtoispot', d: [0, 0.14, 0.04] }, { n: 4, area: [0.08, 0.04, 0.06] }],
              ['move', 'tuypkem', [0.05, 0.04, 0], 110],
              ['delay', 120, ['move', 'tuypkem', [0, 0, 0], 110, [0.05, 0.04, 0]]],
            ],
            onDone: [
              ['emit', 'sparkle', { at: 'kemtoispot', d: [0, 0.12, 0.04] }, { n: 12, area: [0.12, 0.10, 0.08] }],
              ['pose', 'com', 'cheer', 'me'],
              ['pose', 'me', 'clap', 'com'],
            ],
          },
        },
        {
          goc: 't5.l9',
          focus: { target: [C + 1.36, 0.68, -1.48], yaw: -10, pitch: 26, dist: 1.52, fov: 40 },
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
          goc: 't5.l10',
          focus: { target: [C + 1.45, 1.35, -1.4], yaw: 0, pitch: 3, dist: 4.5, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.1, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'me', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C + 0.92, 1.0, -1.1], yaw: 0, pitch: 5, dist: 4.2, fov: 41 },
          do: [['hide', 'trangbay'], ['pose', 'com', 'cheer', [C + 0.8, 3]], ['pose', 'me', 'wave', [C + 1.2, 3]], ['pose', 'kinhlup', 'cheer', [C + 0.9, 3]]],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.95, 0.96, -1.12], yaw: 0, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C + 0.7, 3]],
            ['pose', 'me', 'cheer', [C + 1.2, 3]],
            ['pose', 'sao', 'cheer', [C + 0.3, 3]],
            ['pose', 'kinhlup', 'cheer', [C + 1.0, 3]],
            ['emit', 'confetti', [C + 0.95, 2.0, -0.7], { n: 28, area: [1.0, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
