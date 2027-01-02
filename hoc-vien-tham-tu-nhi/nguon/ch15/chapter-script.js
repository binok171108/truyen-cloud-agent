// Chương 15 · Chiếc Thang Máy Đột Ngột Dừng.
// Ba khu liền mạch:
//   a: Sảnh thang máy sáng thoáng "Nhà Bông" (x -12)
//   b: Bên trong thang máy mô hình cắt mặt trước sáng dịu, nút chuông vàng & loa (x 0)
//   c: Hành lang tầng trên "Đảo Âm Nhạc" cửa mở an toàn gặp chú trực (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 15,
  id: 'thamtu-ch15',
  v: 1,
  icon: '🛗',
  lesson: 'Thang máy đột ngột dừng thì bình tĩnh, bấm nút chuông vàng, nói vào loa và đứng yên chờ — không cạy cửa, không nhảy!',
  cast: ['bong', 'en', 'loa'],
  props: {
    cuathang_a: { zone: 'a', at: 'cuaspot_a', rot: [0, 0, 0] },
    bangnut_a: { zone: 'a', at: 'bangnut_a', rot: [0, 0, 0] },
    bangnut: { zone: 'b', at: 'bangnut', rot: [0, 0, 0] },
    cuathang_c: { zone: 'c', model: 'cuathang_a', at: 'cuaspot_c', rot: [0, 0, 0] },
    notnhac: { zone: 'c', at: 'notnhacspot', rot: [0, 14, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -14, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.7, -0.82, 10, 0.94],
    ['tulip', A + 3.85, -0.82, 0, 0.94],
    ['chauHoa', B - 3.6, -0.88, 8, 0.96],
    ['tulip', B + 3.7, -0.88, -6, 0.94],
    ['chauHoa', C - 3.8, -0.82, 10, 0.95],
    ['camTuCau', C + 3.9, -0.82, -10, 0.95],
  ],
  butterflies: [
    ['Vang', A - 2.4, 1.56, -0.78, 0.42, 0.85],
    ['Hong', C - 2.4, 1.62, -0.82, 0.45, 0.82],
    ['Xanh', C + 2.5, 1.58, -0.84, 0.42, 0.82],
  ],
  flocks: [{ model: 'chim', at: [0.0, 5.9, -9.4], r: [5.6, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Thang máy khựng lại (Trang 1, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Thang máy khựng lại',
      camera: { target: [A + 0.02, 1.24, -1.35], yaw: 0, pitch: 3, dist: 6.7, fov: 41 },
      close: { target: [A + 0.02, 0.84, -1.25], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
      startActors: {
        bong: { x: A - 1.24, z: -1.30, yaw: 24 },
        com: { x: A - 0.34, z: -1.16, yaw: 10 },
        en: { x: A + 0.44, z: -1.38, yaw: -18 },
        sao: { x: A - 0.78, y: 1.36, z: -0.82, yaw: 18 },
      },
      setup: [
        ['show', 'cuathang_a'],
        ['move', 'cuathang_a/canhT', [-0.46, 0, 0], 0],
        ['move', 'cuathang_a/canhP', [0.46, 0, 0], 0],
        ['show', 'bangnut_a'],
        ['glow', 'bangnut_a/nutnhac', 0.0, 0],
      ],
      cham: [
        { goc: 't1.c1', at: 'bangnut_a', d: [0, 0.21, 0.06], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'en', d: [0, 0.48, 0], tu: 3, den: 4 },
        { goc: 't1.c3', at: 'com', d: [0, 0.56, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [['pose', 'bong', 'wave', [A - 0.2, 2.4]], ['pose', 'com', 'idle', [A - 0.1, 2.6]], ['pose', 'en', 'wave', [A + 0.2, 2.4]]],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.15, 0.90, -1.25], yaw: 2, pitch: 4, dist: 4.9, fov: 41 },
          do: [['pose', 'bong', 'pointAt', 'bangnut_a', true], ['face', 'com', 'bong']],
        },
        {
          goc: 't1.l3',
          do: [['pose', 'bong', 'pointAt', 'bangnut_a'], ['face', 'com', 'bangnut_a'], ['face', 'en', 'bangnut_a']],
          interactive: {
            type: 'tap',
            hint: '🎵 Chạm nút hình nốt nhạc gọi thang máy nhé!',
            doneText: '🛗 Cửa khép êm, thang máy bắt đầu đi lên!',
            focus: { target: [A + 1.18, 0.94, -2.76], yaw: 10, pitch: 4, dist: 1.55, fov: 41 },
            drive: [
              ['move', 'cuathang_a/canhT', [0, 0, 0], [-0.46, 0, 0]],
              ['move', 'cuathang_a/canhP', [0, 0, 0], [0.46, 0, 0]],
            ],
            targets: [
              {
                at: { at: 'bangnut_a', d: [0, 0.21, 0.06] },
                size: 88,
                do: [
                  ['glow', 'bangnut_a/nutnhac', 0.85, 320, 0],
                  ['emit', 'sparkle', { at: 'bangnut_a', d: [0, 0.21, 0.08] }, { n: 14, area: [0.10, 0.10, 0.06] }],
                ],
              },
            ],
            onDone: [
              ['pose', 'bong', 'cheer', [A, 2.4]],
              ['pose', 'com', 'clap', [A, 2.4]],
            ],
          },
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.02, 0.96, -1.45], yaw: 0, pitch: 3, dist: 5.2, fov: 41 },
          do: [
            ['move', 'cuathang_a/canhT', [0, 0, 0], 0],
            ['move', 'cuathang_a/canhP', [0, 0, 0], 0],
            ['glow', 'bangnut_a/nutnhac', 0.75, 0],
            ['pose', 'en', 'gasp', [A + 0.2, 2.4]],
            ['pose', 'bong', 'gasp', [A - 0.2, 2.4]],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.20, 0.88, -1.25], yaw: -3, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'en', 'gasp', [A + 0.2, 2.4], true], ['face', 'com', 'en']],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.12, 1.06, -1.16], yaw: 2, pitch: 3, dist: 4.8, fov: 41 },
          do: [
            ['fly', 'sao', [A - 0.72, 1.36, -0.82], [A, 2.4], 1.4],
            ['pose', 'sao', 'pointAt', 'com', true],
            ['face', 'com', 'sao'],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A - 0.16, 0.90, -1.22], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['pose', 'com', 'wave', [A - 0.1, 2.6], true],
            ['pose', 'bong', 'idle', 'com'],
            ['pose', 'en', 'idle', 'com'],
          ],
        },
      ],
    },

    // ── Cảnh 2: Nút chuông vàng (Trang 2, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Nút chuông vàng',
      camera: { target: [B + 0.08, 1.24, -1.45], yaw: 0, pitch: 3, dist: 6.1, fov: 41 },
      close: { target: [B + 0.12, 0.86, -1.40], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
      travelMs: 5200,
      startActors: {
        bong: { x: B - 1.24, z: -1.30, yaw: 22 },
        com: { x: B - 0.34, z: -1.16, yaw: 14 },
        en: { x: B + 0.44, z: -1.42, yaw: -16 },
        sao: { x: B - 0.78, y: 1.36, z: -0.82, yaw: 18 },
        kinhlup: { x: B + 0.56, y: 1.16, z: -2.28, yaw: -14 },
      },
      setup: [
        ['show', 'bangnut'],
        ['move', 'bangnut/nutchuong', [0, 0, 0], 0],
        ['glow', 'bangnut/nutchuong', 0.15, 0],
        ['glow', 'bangnut/denloa', 0.0, 0],
      ],
      cham: [
        { goc: 't2.c1', at: 'bangnut', d: [0, 0.14, 0.08], tu: 4, den: 6 },
        { goc: 't2.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 1 },
        { goc: 't2.c3', at: 'bong', d: [0, 0.46, 0], tu: 2, den: 2 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [B + 0.34, 0.90, -1.85], yaw: -2, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['appear', 'kinhlup', [B + 0.56, 1.16, -2.28], 'bangnut'],
            ['emit', 'sparkle', [B + 0.56, 1.24, -2.18], { n: 12, area: [0.18, 0.16, 0.10] }],
            ['pose', 'kinhlup', 'pointAt', 'bangnut', true],
            ['face', 'com', 'bangnut'],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [B + 0.34, 0.90, -1.85], yaw: 2, pitch: 4, dist: 4.7, fov: 41 },
          do: [['pose', 'kinhlup', 'wave', 'bong', true], ['face', 'bong', 'kinhlup']],
        },
        {
          goc: 't2.l3',
          focus: { target: [B - 0.18, 0.86, -1.42], yaw: 3, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'bong', 'pointAt', 'bangnut', true], ['face', 'com', 'bong'], ['face', 'en', 'bong']],
        },
        {
          goc: 't2.l4',
          do: [['pose', 'bong', 'pointAt', 'bangnut'], ['face', 'com', 'bangnut']],
          interactive: {
            type: 'tap',
            hint: '🔔 Chạm vào nút chuông vàng gọi chú trực nhé!',
            doneText: '✨ Reng reng! Đèn nhỏ cạnh loa đã sáng lên!',
            focus: { target: [B + 1.12, 0.99, -2.75], yaw: 10, pitch: 3, dist: 1.55, fov: 41 },
            drive: [
              ['move', 'bangnut/nutchuong', [0, 0, -0.018], [0, 0, 0]],
              ['glow', 'bangnut/denloa', 0.95, 0.0, '#a8f8a4'],
            ],
            targets: [
              {
                at: { at: 'bangnut', d: [0, 0.12, 0.07] },
                size: 88,
                do: [
                  ['glow', 'bangnut/nutchuong', 0.85, 280, 0.15, '#ffe066'],
                  ['emit', 'sparkle', { at: 'bangnut', d: [0.12, 0.58, 0.08] }, { n: 16, area: [0.12, 0.12, 0.08] }],
                ],
              },
            ],
            onDone: [
              ['glow', 'bangnut/denloa', 0.95, 320, 0.0, '#a8f8a4'],
              ['pose', 'bong', 'cheer', 'bangnut'],
              ['pose', 'com', 'clap', 'bangnut'],
            ],
          },
        },
        {
          goc: 't2.l5',
          focus: { target: [B + 0.30, 0.86, -1.78], yaw: -2, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['glow', 'bangnut/denloa', 0.95, 0, 0.95, '#a8f8a4'],
            ['glow', 'bangnut/nutchuong', 0.55, 0, 0.55, '#ffe066'],
            ['emit', 'sparkle', { at: 'bangnut', d: [-0.04, 0.58, 0.08] }, { n: 12, area: [0.14, 0.12, 0.08] }],
            ['face', 'com', 'bangnut'],
            ['face', 'en', 'bangnut'],
            ['face', 'bong', 'bangnut'],
          ],
        },
        {
          goc: 't2.l6',
          focus: { target: [B + 0.06, 0.86, -1.42], yaw: 2, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'com', 'wave', 'bangnut', true]],
        },
        {
          goc: 't2.l7',
          focus: { target: [B + 0.22, 0.88, -1.65], yaw: -2, pitch: 4, dist: 4.9, fov: 41 },
          do: [
            ['emit', 'sparkle', { at: 'bangnut', d: [-0.04, 0.58, 0.08] }, { n: 10, area: [0.12, 0.10, 0.08] }],
            ['pose', 'com', 'idle', [B + 0.2, 2.4]],
            ['pose', 'bong', 'idle', [B - 0.1, 2.4]],
            ['pose', 'en', 'idle', [B + 0.4, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 3: Nói vào loa (Trang 3, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Nói vào loa',
      camera: { target: [B + 0.08, 1.24, -1.48], yaw: 0, pitch: 3, dist: 6.0, fov: 41 },
      close: { target: [B + 0.08, 0.88, -1.48], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
      travelMs: 2000,
      startActors: {
        bong: { x: B - 1.24, z: -1.30, yaw: 24 },
        com: { x: B - 0.34, z: -1.16, yaw: 14 },
        en: { x: B + 0.44, z: -1.42, yaw: -16 },
        sao: { x: B - 0.78, y: 1.36, z: -0.82, yaw: 18 },
        kinhlup: { x: B + 0.54, y: 1.16, z: -2.28, yaw: -14 },
      },
      setup: [
        ['show', 'bangnut'],
        ['glow', 'bangnut/denloa', 0.95, 0, 0.95, '#a8f8a4'],
        ['glow', 'bangnut/nutchuong', 0.55, 0, 0.55, '#ffe066'],
      ],
      cham: [
        { goc: 't3.c1', at: 'bangnut', d: [-0.04, 0.58, 0.08], tu: 0, den: 1 },
        { goc: 't3.c2', at: 'en', d: [0, 0.48, 0], tu: 2, den: 3 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 4, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B + 0.38, 0.86, -1.68], yaw: -3, pitch: 4, dist: 4.8, fov: 41 },
          do: [['pose', 'en', 'gasp', 'bangnut', true], ['face', 'com', 'en']],
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.38, 0.86, -1.78], yaw: -2, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['emit', 'sparkle', { at: 'bangnut', d: [-0.04, 0.58, 0.08] }, { n: 12, area: [0.14, 0.12, 0.08] }],
            ['face', 'en', 'bangnut'],
            ['face', 'com', 'bangnut'],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.18, 0.86, -1.42], yaw: 3, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'bong', 'wave', 'en', true], ['face', 'en', 'bong']],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.18, 0.86, -1.35], yaw: -2, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'en', 'idle', 'com', true], ['pose', 'com', 'reachTouch', 'en']],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.06, 0.88, -1.65], yaw: 0, pitch: 4, dist: 4.7, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', [B - 0.2, -2.5], true],
            ['walk', 'bong', [B - 1.18, -1.96], [B - 0.4, 2.4], 1.3],
            ['walk', 'com', [B - 0.24, -1.98], [B - 0.1, 2.4], 1.3],
            ['walk', 'en', [B + 0.64, -1.96], [B + 0.2, 2.4], 1.3],
          ],
        },
        {
          goc: 't3.l6',
          do: [['pose', 'com', 'idle', [B - 0.2, 2.5]], ['pose', 'bong', 'idle', [B - 0.2, 2.5]], ['pose', 'en', 'idle', [B, 2.5]]],
          interactive: {
            type: 'swipe',
            hint: '🌬️ Vuốt nhẹ cùng hít thở chậm nào!',
            doneText: '💛 Ba bạn bình tĩnh rồi, giỏi lắm!',
            at: [B - 0.22, 0.78, -1.72],
            size: 165,
            strokes: 4,
            focus: { target: [B - 0.18, 0.88, -1.65], yaw: 0, pitch: 4, dist: 4.2, fov: 41 },
            each: [
              ['emit', 'bubbles', [B - 0.24, 1.05, -1.78], { n: 5, area: [0.65, 0.18, 0.12] }],
            ],
            onDone: [
              ['emit', 'sparkle', [B - 0.24, 1.12, -1.72], { n: 14, area: [0.65, 0.20, 0.15] }],
              ['pose', 'com', 'cheer', [B - 0.1, 2.5]],
              ['pose', 'bong', 'clap', [B - 0.1, 2.5]],
              ['pose', 'en', 'cheer', [B + 0.1, 2.5]],
            ],
          },
        },
        {
          goc: 't3.l7',
          focus: { target: [B - 0.16, 0.98, -1.45], yaw: 0, pitch: 3, dist: 4.8, fov: 41 },
          do: [
            ['walk', 'bong', [B - 1.18, -1.96], [B - 0.2, 2.5], 1.5],
            ['walk', 'com', [B - 0.24, -1.98], [B - 0.1, 2.5], 1.5],
            ['walk', 'en', [B + 0.64, -1.96], [B + 0.1, 2.5], 1.5],
            ['pose', 'sao', 'cheer', [B, 2.5], true],
            ['pose', 'com', 'clap', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Không cạy cửa, không nhảy (Trang 4, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Không cạy cửa, không nhảy',
      camera: { target: [B + 0.06, 1.24, -1.48], yaw: 0, pitch: 3, dist: 6.0, fov: 41 },
      close: { target: [B + 0.02, 0.88, -1.62], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
      travelMs: 2000,
      startActors: {
        bong: { x: B - 1.18, z: -1.94, yaw: 20 },
        com: { x: B - 0.24, z: -1.96, yaw: 12 },
        en: { x: B + 0.64, z: -1.94, yaw: -16 },
        sao: { x: B - 0.68, y: 1.36, z: -0.78, yaw: 18 },
        kinhlup: { x: B + 0.56, y: 1.16, z: -2.28, yaw: -14 },
      },
      setup: [
        ['show', 'bangnut'],
        ['glow', 'bangnut/denloa', 0.95, 0, 0.95, '#a8f8a4'],
        ['glow', 'bangnut/nutchuong', 0.55, 0, 0.55, '#ffe066'],
      ],
      cham: [
        { goc: 't4.c1', at: 'com', d: [0, 0.56, 0], tu: 0, den: 1 },
        { goc: 't4.c2', at: 'bong', d: [0, 0.46, 0], tu: 2, den: 3 },
        { goc: 't4.c3', at: 'bangnut', d: [-0.04, 0.58, 0.08], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 0.22, 0.86, -1.75], yaw: -2, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'en', 'pointAt', [B + 0.6, -0.45], true], ['face', 'com', 'en']],
        },
        {
          goc: 't4.l2',
          focus: { target: [B - 0.08, 0.88, -1.68], yaw: 2, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'com', 'wave', 'en', true], ['face', 'en', 'com']],
        },
        {
          goc: 't4.l3',
          focus: { target: [B + 0.18, 0.88, -1.75], yaw: -2, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'en', 'cheer', 'bong', true], ['face', 'bong', 'en']],
        },
        {
          goc: 't4.l4',
          focus: { target: [B - 0.34, 0.88, -1.68], yaw: 3, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'bong', 'wave', 'en', true], ['face', 'com', 'bong']],
        },
        {
          goc: 't4.l5',
          do: [['pose', 'en', 'idle', [B + 0.1, 2.5]], ['pose', 'com', 'idle', [B - 0.1, 2.5]]],
          interactive: {
            type: 'pick',
            hint: '🤔 Nên làm gì khi chờ thợ?',
            focus: { target: [B - 0.10, 0.90, -1.65], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
            options: [
              'Cạy cửa ra',
              'Nhảy thật mạnh',
              'Đứng yên chờ',
            ],
            answer: 2,
            wrong: '🤔 Nguy hiểm lắm! Thang có thể chạy lại bất cứ lúc nào.',
            doneText: '✅ Đúng rồi! Không cạy cửa, không nhảy — đứng yên chờ!',
            saiDo: [['pose', 'en', 'gasp', [B, 2.5]], ['pose', 'com', 'wave', 'en']],
            onDone: [
              ['pose', 'com', 'cheer', [B - 0.1, 2.5]],
              ['pose', 'bong', 'clap', [B - 0.2, 2.5]],
              ['pose', 'en', 'cheer', [B + 0.1, 2.5]],
              ['emit', 'sparkle', [B - 0.22, 1.18, -1.72], { n: 14, area: [0.65, 0.20, 0.12] }],
            ],
          },
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.42, 0.94, -1.92], yaw: -2, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['emit', 'sparkle', { at: 'bangnut', d: [-0.04, 0.58, 0.08] }, { n: 12, area: [0.14, 0.12, 0.08] }],
            ['pose', 'com', 'idle', 'bangnut'],
            ['pose', 'bong', 'idle', 'bangnut'],
            ['pose', 'en', 'idle', 'bangnut'],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.04, 0.92, -1.68], yaw: 0, pitch: 4, dist: 4.7, fov: 41 },
          do: [['pose', 'en', 'gasp', [B, 2.5]], ['pose', 'sao', 'cheer', [B, 2.5]]],
        },
      ],
    },

    // ── Cảnh 5: Cửa mở rồi! (Trang 5, khu c)
    {
      zone: 'c',
      light: 'golden',
      title: 'Cửa mở rồi!',
      camera: { target: [C - 0.12, 1.24, -1.35], yaw: 0, pitch: 3, dist: 6.7, fov: 41 },
      close: { target: [C - 0.18, 0.88, -1.25], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
      travelMs: 5400,
      startActors: {
        bong: { x: C - 1.88, z: -1.26, yaw: 24 },
        com: { x: C - 1.05, z: -1.16, yaw: 16 },
        en: { x: C - 0.18, z: -1.24, yaw: -8 },
        loa: { x: C + 0.78, z: -1.26, yaw: -24 },
        sao: { x: C - 0.62, y: 1.38, z: -0.78, yaw: 16 },
        kinhlup: { x: C + 0.22, y: 1.18, z: -2.26, yaw: -14 },
      },
      setup: [
        ['show', 'cuathang_c'],
        ['move', 'cuathang_c/canhT', [0, 0, 0], 0],
        ['move', 'cuathang_c/canhP', [0, 0, 0], 0],
        ['show', 'notnhac'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'en', d: [0, 0.48, 0], tu: 0, den: 1 },
        { goc: 't5.c2', at: 'bong', d: [0, 0.46, 0], tu: 4, den: 4 },
        { goc: 't5.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 2, den: 3 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [
            ['move', 'cuathang_c/canhT', [-0.46, 0, 0], 900, [0, 0, 0]],
            ['move', 'cuathang_c/canhP', [0.46, 0, 0], 900, [0, 0, 0]],
            ['emit', 'sparkle', { at: 'cuaspot_c', d: [0, 0.95, 0.16] }, { n: 14, area: [0.65, 0.55, 0.12] }],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.18, 0.92, -1.25], yaw: 0, pitch: 4, dist: 5.1, fov: 41 },
          do: [
            ['move', 'cuathang_c/canhT', [-0.46, 0, 0], 0],
            ['move', 'cuathang_c/canhP', [0.46, 0, 0], 0],
            ['pose', 'loa', 'wave', 'com'],
            ['pose', 'com', 'wave', 'loa'],
            ['pose', 'bong', 'wave', 'loa'],
            ['pose', 'en', 'wave', 'loa'],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.18, 0.90, -1.25], yaw: -2, pitch: 4, dist: 4.8, fov: 41 },
          do: [['pose', 'en', 'cheer', [C - 0.2, 2.5], true], ['pose', 'loa', 'clap', 'en']],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 0.08, 1.00, -1.65], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', [C, 2.5], true], ['pose', 'com', 'clap', 'kinhlup']],
        },
        {
          goc: 't5.l5',
          focus: { target: [C - 1.08, 0.88, -1.24], yaw: 4, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'bong', 'wave', [C - 0.6, 2.5], true], ['face', 'com', 'bong']],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.88, 0.66, -1.86], yaw: -8, pitch: 22, dist: 1.52, fov: 40 },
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
          focus: { target: [C + 0.95, 1.06, -1.45], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -4.4], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'loa', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.18, 0.96, -1.20], yaw: 0, pitch: 4, dist: 5.2, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C - 0.2, 3]],
            ['pose', 'bong', 'cheer', [C - 0.4, 3]],
            ['pose', 'en', 'wave', [C, 3]],
            ['pose', 'loa', 'wave', [C + 0.4, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.18, 0.96, -1.20], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C - 0.2, 3]],
            ['pose', 'bong', 'cheer', [C - 0.4, 3]],
            ['pose', 'en', 'cheer', [C, 3]],
            ['pose', 'loa', 'cheer', [C + 0.4, 3]],
            ['pose', 'sao', 'cheer', [C - 0.2, 3]],
            ['emit', 'confetti', [C - 0.2, 2.1, -0.8], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
