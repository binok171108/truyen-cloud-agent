// Chương 10 · Bị Trêu Chọc Ở Sân Chơi.
// Ba khu liền mạch:
//   a: Sân chơi cầu trượt đỏ xanh, xích đu Chủ nhật (x -12)
//   b: Băng ghế dưới tán cây bàng (x 0)
//   c: Góc gặp Ba gần cổng sân chơi (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 10,
  id: 'thamtu-ch10',
  v: 1,
  icon: '🛝',
  lesson: 'Khi bị trêu chọc, không đánh trả: nói rõ "Dừng lại!", đi cùng bạn và kể với người lớn. Chơi chung ai cũng có lượt!',
  cast: ['ti', 'nhim', 'bap', 'may', 'ba'],
  props: {
    quabong: { zone: 'a', at: 'ball_a', hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    tobao: { zone: 'a', at: 'bench_a', rot: [0, -18, 0], hold: { socket: 'FRONT', offset: [0, 0.05, 0.22], euler: [65, 0, 0] } },
    maytreu1: { zone: 'a', model: 'maytreu', at: [A + 0.16, 1.14, -1.42], hidden: true },
    maytreu2: { zone: 'a', model: 'maytreu', at: [A + 0.96, 1.28, -1.36], hidden: true },
    maytreu3: { zone: 'a', model: 'maytreu', at: [A + 1.88, 1.18, -1.42], hidden: true },
    vongluot: { zone: 'c', at: 'luotti', rot: [0, 0, 0], hidden: true },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.6, -0.78, 10, 0.94],
    ['tulip', A + 3.85, -0.82, 0, 0.92],
    ['chauHoa', B - 3.6, -0.84, 12, 0.94],
    ['tulip', B + 3.8, -0.80, -8, 0.92],
    ['chauHoa', C - 3.6, -0.82, 10, 0.94],
    ['camTuCau', C + 3.8, -0.80, -12, 0.94],
  ],
  butterflies: [
    ['Hong', A - 2.4, 1.5, -0.9, 0.42, 0.85],
    ['Vang', B + 0.4, 1.5, -1.1, 0.46, 0.82],
    ['Xanh', C - 1.8, 1.4, -0.9, 0.44, 0.8],
  ],
  flocks: [{ model: 'chim', at: [0.5, 5.8, -9.2], r: [5.5, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Sân chơi chiều Chủ nhật (Trang 1, khu a, golden)
    {
      zone: 'a',
      light: 'golden',
      title: 'Sân chơi chiều Chủ nhật',
      camera: { target: [A + 0.25, 1.18, -1.48], yaw: 0, pitch: 4, dist: 7.2, fov: 42 },
      close: { target: [A - 0.15, 0.84, -1.25], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      startActors: {
        ti: { x: A - 2.28, z: -1.16, yaw: 28 },
        com: { x: A - 1.24, z: -0.92, yaw: 20 },
        sao: { x: A - 0.42, y: 1.46, z: -1.92, yaw: 8 },
        nhim: { x: A + 0.56, z: -1.26, yaw: -22 },
        bap: { x: A + 1.54, z: -1.24, yaw: -28 },
        ba: { x: A + 2.86, z: -1.42, yaw: -24 },
      },
      setup: [
        ['show', 'quabong'],
        ['put', 'quabong', [A + 1.05, 0.015, -2.38], [0, 0, 0], 0, 0],
        ['show', 'tobao'],
        ['hold', 'ba', 'tobao'],
        ['hide', 'maytreu1'],
        ['hide', 'maytreu2'],
        ['hide', 'maytreu3'],
        ['hide', 'vongluot'],
      ],
      cham: [
        { goc: 't1.c1', at: 'bap', d: [0, 0.56, 0], tu: 1, den: 1 },
        { goc: 't1.c3', at: 'ti', d: [0, 0.52, 0], tu: 2, den: 2 },
        { goc: 't1.c2', at: [A + 2.12, 0.92, -3.58], tu: 3, den: 3 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['pose', 'com', 'cheer', [A - 0.8, 2.6]],
            ['pose', 'ba', 'idle', [A + 2.4, 2.4]],
            ['pose', 'ti', 'idle', [A - 1.8, 2.4]],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A + 1.18, 0.86, -1.48], yaw: -3, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['hold', 'nhim', 'quabong'],
            ['pose', 'nhim', 'holdShow', 'bap'],
            ['delay', 650, ['put', 'quabong', [A + 1.48, 0.58, -1.24], [0, 0, 0], 450, 0.24]],
            ['delay', 1120, ['hold', 'bap', 'quabong']],
            ['pose', 'bap', 'cheer', 'nhim'],
          ],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 1.42, 0.78, -1.12], yaw: 5, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['walk', 'ti', [A - 1.98, -1.12], 'nhim', 1.4],
            ['pose', 'ti', 'wave', 'nhim', true],
            ['face', 'com', 'ti'],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.88, 0.94, -1.32], yaw: -4, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['drop', 'bap'],
            ['put', 'quabong', [A + 1.05, 0.015, -2.38], [0, 0, 0], 260, 0.08],
            ['pose', 'nhim', 'pointAt', 'ti', true],
            ['show', 'maytreu1'],
            ['size', 'maytreu1', 1, 360, 0.05],
            ['show', 'maytreu2'],
            ['size', 'maytreu2', 1, 420, 0.05],
            ['show', 'maytreu3'],
            ['size', 'maytreu3', 1, 480, 0.05],
          ],
        },
        {
          goc: 't1.l5',
          do: [
            ['pose', 'bap', 'pointAt', 'ti', true],
            ['show', 'maytreu1'],
            ['size', 'maytreu1', 1, 0],
            ['show', 'maytreu2'],
            ['size', 'maytreu2', 1, 0],
            ['show', 'maytreu3'],
            ['size', 'maytreu3', 1, 0],
          ],
          interactive: {
            type: 'tap',
            hint: '💬 Chạm xua tan 3 đám mây lời trêu nhé!',
            doneText: '✨ Đã xua tan mây lời trêu rồi!',
            focus: { target: [A + 0.88, 1.02, -1.38], yaw: 0, pitch: 5, dist: 5.0, fov: 42 },
            targets: [
              {
                at: [A + 0.16, 1.30, -1.42],
                size: 72,
                do: [['emit', 'sparkle', [A + 0.16, 1.30, -1.42], { n: 10, area: [0.16, 0.12, 0.08] }], ['size', 'maytreu1', 0.01, 280, 1], ['delay', 300, ['hide', 'maytreu1']]],
              },
              {
                at: [A + 0.96, 1.44, -1.36],
                size: 72,
                do: [['emit', 'sparkle', [A + 0.96, 1.44, -1.36], { n: 10, area: [0.16, 0.12, 0.08] }], ['size', 'maytreu2', 0.01, 280, 1], ['delay', 300, ['hide', 'maytreu2']]],
              },
              {
                at: [A + 1.88, 1.34, -1.42],
                size: 72,
                do: [['emit', 'sparkle', [A + 1.88, 1.34, -1.42], { n: 10, area: [0.16, 0.12, 0.08] }], ['size', 'maytreu3', 0.01, 280, 1], ['delay', 300, ['hide', 'maytreu3']]],
              },
            ],
            onDone: [
              ['pose', 'com', 'pointAt', 'ti'],
              ['pose', 'sao', 'gasp', 'ti'],
            ],
          },
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 1.55, 0.72, -1.16], yaw: 5, pitch: 5, dist: 3.8, fov: 41 },
          do: [
            ['drop', 'bap'],
            ['put', 'quabong', [A + 1.05, 0.015, -2.38], [0, 0, 0], 0, 0],
            ['hide', 'maytreu1'],
            ['hide', 'maytreu2'],
            ['hide', 'maytreu3'],
            ['pose', 'nhim', 'cheer', 'bap'],
            ['pose', 'bap', 'cheer', 'nhim'],
            ['pose', 'ti', 'bendPull', [A - 2.0, 1.8]],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A - 0.85, 0.92, -0.96], yaw: 2, pitch: 4, dist: 4.1, fov: 41 },
          do: [
            ['fly', 'sao', [A - 0.56, 1.44, -1.88], 'ti', 1.4],
            ['pose', 'sao', 'gasp', 'ti', true],
            ['face', 'com', 'ti'],
          ],
        },
      ],
    },

    // ── Cảnh 2: Vì sao Tí buồn? (Trang 2, khu a, golden)
    {
      zone: 'a',
      light: 'golden',
      title: 'Vì sao Tí buồn?',
      camera: { target: [A - 0.35, 1.12, -1.42], yaw: 0, pitch: 4, dist: 6.9, fov: 42 },
      close: { target: [A - 0.86, 0.82, -1.16], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      travelMs: 2200,
      startActors: {
        ti: { x: A - 1.94, z: -1.16, yaw: 28 },
        com: { x: A - 1.06, z: -0.94, yaw: -16 },
        may: { x: A - 0.16, z: -1.04, yaw: -22 },
        sao: { x: A + 0.48, y: 1.48, z: -1.92, yaw: -18 },
        kinhlup: { x: A - 1.48, y: 1.08, z: -2.04, yaw: 14 },
        nhim: { x: A + 1.24, z: -1.62, yaw: -16 },
        bap: { x: A + 2.16, z: -1.62, yaw: -24 },
        ba: { x: A + 3.04, z: -1.42, yaw: -20 },
      },
      setup: [
        ['show', 'quabong'],
        ['put', 'quabong', [A + 1.05, 0.015, -2.38], [0, 0, 0], 0, 0],
        ['show', 'tobao'],
        ['hold', 'ba', 'tobao'],
        ['hide', 'maytreu1'],
        ['hide', 'maytreu2'],
        ['hide', 'maytreu3'],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 1, den: 2 },
        { goc: 't2.c3', at: 'may', d: [0, 0.52, 0], tu: 3, den: 3 },
        { goc: 't2.c2', at: 'ti', d: [0, 0.52, 0], tu: 4, den: 4 },
      ],
      beats: [
        {
          goc: 't2.l1',
          do: [
            ['face', 'com', 'ti'],
            ['face', 'may', 'ti'],
            ['pose', 'ti', 'bendPull', 'com'],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [A - 1.25, 0.80, -1.42], yaw: 3, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['fly', 'kinhlup', [A - 1.56, 0.96, -1.86], 'ti', 1.4],
            ['pose', 'kinhlup', 'pointAt', 'ti', true],
            ['emit', 'drops', [A - 1.88, 0.72, -1.04], { n: 8, area: [0.10, 0.06, 0.06] }],
            ['emit', 'sparkle', [A - 1.88, 0.72, -1.04], { n: 8, area: [0.12, 0.08, 0.06] }],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 1.15, 0.84, -1.56], yaw: -2, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'wave', 'com', true],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l4',
          focus: { target: [A - 1.32, 0.78, -1.08], yaw: 3, pitch: 5, dist: 3.8, fov: 41 },
          do: [
            ['pose', 'may', 'reachTouch', 'ti', true],
            ['pose', 'ti', 'idle', 'may'],
          ],
        },
        {
          goc: 't2.l5',
          focus: { target: [A - 1.54, 0.78, -1.14], yaw: 5, pitch: 5, dist: 3.6, fov: 41 },
          do: [
            ['pose', 'ti', 'pointAt', 'nhim', true],
            ['face', 'may', 'ti'],
            ['face', 'com', 'ti'],
          ],
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.56, 0.80, -1.02], yaw: -3, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'ti', true],
            ['pose', 'may', 'idle', 'com'],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [A - 0.18, 0.92, -0.88], yaw: 0, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'sao', 'wave', 'com', true],
            ['face', 'com', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Nói “Dừng lại” (Trang 3, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Nói “Dừng lại”',
      camera: { target: [B + 0.05, 1.18, -1.48], yaw: 0, pitch: 4, dist: 7.2, fov: 42 },
      close: { target: [B - 0.35, 0.84, -1.24], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      travelMs: 5300,
      startActors: {
        ti: { x: B - 1.72, z: -1.16, yaw: 26 },
        com: { x: B - 0.82, z: -0.92, yaw: 20 },
        may: { x: B + 0.06, z: -1.02, yaw: 16 },
        sao: { x: B - 0.34, y: 1.48, z: -1.92, yaw: 10 },
        kinhlup: { x: B - 1.24, y: 1.12, z: -2.04, yaw: 10 },
        nhim: { x: B + 1.28, z: -1.44, yaw: -28 },
        bap: { x: B + 2.08, z: -1.18, yaw: -28 },
        ba: { x: B + 2.92, z: -1.44, yaw: -22 },
      },
      setup: [
        ['hide', 'quabong'],
        ['show', 'tobao'],
        ['hold', 'ba', 'tobao'],
      ],
      cham: [
        { goc: 't3.c1', at: 'ti', d: [0, 0.52, 0], tu: 3, den: 3 },
        { goc: 't3.c2', at: 'may', d: [0, 0.52, 0], tu: 4, den: 4 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 6, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [
            ['walk', 'nhim', [B + 0.88, -1.48], 'ti', 1.7],
            ['pose', 'nhim', 'gasp', 'ti'],
            ['face', 'ti', 'nhim'],
          ],
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.58, 0.84, -1.32], yaw: -3, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'nhim', 'pointAt', 'ti', true],
            ['face', 'may', 'nhim'],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't3.l3',
          do: [
            ['pose', 'com', 'pointAt', 'ti', true],
            ['pose', 'ti', 'idle', 'nhim'],
          ],
          interactive: {
            type: 'pick',
            hint: '💬 Khi bị bạn trêu, Tí nên nói câu nào?',
            focus: { target: [B - 0.52, 0.84, -1.16], yaw: 2, pitch: 5, dist: 4.5, fov: 41 },
            options: [
              'Dừng lại! Tớ không thích',
              'Trêu lại bạn ngay',
              'Đánh bạn cho bõ ghét',
            ],
            answer: 0,
            wrong: '🤔 Mình không cãi lại hay đánh nhau nhé. Nói rõ ràng để bạn dừng!',
            doneText: '✅ Đúng rồi! Nói thật rõ: "Dừng lại!" rồi bình tĩnh đi chỗ khác.',
            saiDo: [['pose', 'com', 'gasp', 'ti'], ['pose', 'sao', 'gasp', 'ti']],
            onDone: [
              ['pose', 'ti', 'cheer', 'nhim'],
              ['pose', 'may', 'clap', 'ti'],
              ['pose', 'com', 'clap', 'ti'],
              ['emit', 'sparkle', [B - 1.72, 1.05, -1.16], { n: 12, area: [0.20, 0.16, 0.12] }],
            ],
          },
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 1.24, 0.80, -1.14], yaw: 4, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'ti', 'pointAt', 'nhim', true],
            ['pose', 'nhim', 'gasp', 'ti'],
          ],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.55, 0.82, -1.08], yaw: 2, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'may', 'wave', 'ti', true],
            ['pose', 'com', 'clap', 'ti'],
          ],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 0.72, 0.84, -1.12], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['face', 'ti', [B - 2.6, -1.8]],
            ['face', 'may', [B - 2.6, -1.8]],
            ['face', 'com', [B - 2.6, -1.8]],
            ['pose', 'nhim', 'idle', [B + 1.0, 2.2]],
          ],
        },
        {
          goc: 't3.l7',
          focus: { target: [B - 0.42, 0.96, -1.18], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['fly', 'sao', [B - 0.34, 1.48, -1.92], 'com', 1.4],
            ['pose', 'sao', 'cheer', 'com', true],
            ['pose', 'com', 'cheer', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Kể với Ba (Trang 4, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Kể với Ba',
      camera: { target: [B + 0.55, 1.18, -1.46], yaw: 0, pitch: 4, dist: 7.0, fov: 42 },
      close: { target: [B + 0.85, 0.86, -1.24], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      travelMs: 2200,
      startActors: {
        ti: { x: B - 1.56, z: -1.06, yaw: 24 },
        com: { x: B - 0.68, z: -0.92, yaw: 22 },
        may: { x: B + 0.16, z: -1.80, yaw: 18 },
        sao: { x: B - 0.28, y: 1.48, z: -1.92, yaw: 14 },
        bap: { x: B + 1.68, z: -1.14, yaw: -28 },
        ba: { x: B + 2.65, z: -1.46, yaw: -24 },
      },
      setup: [
        ['show', 'tobao'],
        ['hold', 'ba', 'tobao'],
        ['hide', 'quabong'],
      ],
      cham: [
        { goc: 't4.c3', at: 'com', d: [0, 0.52, 0], tu: 2, den: 2 },
        { goc: 't4.c1', at: 'ba', d: [0, 0.68, 0], tu: 5, den: 5 },
        { goc: 't4.c2', at: 'bap', d: [0, 0.56, 0], tu: 7, den: 7 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 1.02, 0.86, -1.16], yaw: -3, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'bap', 'wave', 'com', true],
            ['face', 'com', 'bap'],
          ],
        },
        {
          goc: 't4.l2',
          focus: { target: [B - 0.56, 0.82, -1.06], yaw: 3, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['face', 'com', 'ti'],
            ['pose', 'ti', 'idle', 'com'],
          ],
        },
        {
          goc: 't4.l3',
          focus: { target: [B - 0.36, 0.82, -1.02], yaw: 2, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'com', 'wave', 'bap', true],
            ['pose', 'may', 'clap', 'com'],
          ],
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 0.55, 0.86, -1.12], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'ba', true],
            ['face', 'ti', 'ba'],
          ],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 1.56, 0.90, -1.28], yaw: -2, pitch: 5, dist: 4.6, fov: 41 },
          do: [
            ['walk', 'ti', [B + 0.02, -1.04], 'ba', 1.4],
            ['walk', 'com', [B + 0.86, -1.04], 'ba', 1.4],
            ['delay', 650, ['drop', 'ba']],
            ['delay', 680, ['put', 'tobao', 'ba_paper_spot', [0, -14, 0], 420, 0.14]],
            ['delay', 900, ['face', 'ba', 'com']],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 1.88, 0.92, -1.32], yaw: -4, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['drop', 'ba'],
            ['put', 'tobao', 'ba_paper_spot', [0, -14, 0], 0, 0],
            ['pose', 'ba', 'wave', 'com', true],
            ['face', 'ti', 'ba'],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 2.02, 0.92, -1.32], yaw: -4, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'ba', 'pointAt', 'bap', true],
            ['face', 'bap', 'ba'],
          ],
        },
        {
          goc: 't4.l8',
          focus: { target: [B + 1.72, 0.84, -1.20], yaw: 2, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'bap', 'bendPull', 'ti', true],
            ['delay', 1000, ['pose', 'bap', 'idle', 'ti']],
          ],
        },
      ],
    },

    // ── Cảnh 5: Ai cũng có lượt (Trang 5, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Ai cũng có lượt',
      camera: { target: [C + 0.42, 1.18, -1.48], yaw: 0, pitch: 3, dist: 7.2, fov: 42 },
      close: { target: [C + 0.25, 0.84, -1.22], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      travelMs: 5300,
      startActors: {
        ti: { x: C - 1.56, z: -1.16, yaw: 28 },
        com: { x: C - 0.68, z: -1.56, yaw: 14 },
        may: { x: C + 0.18, z: -1.54, yaw: -12 },
        nhim: { x: C + 1.04, z: -1.32, yaw: -26 },
        bap: { x: C + 1.80, z: -1.12, yaw: -28 },
        ba: { x: C + 3.25, z: -1.12, yaw: -24 },
        sao: { x: C - 0.32, y: 1.48, z: -1.92, yaw: 10 },
        kinhlup: { x: C + 1.44, y: 1.12, z: -2.14, yaw: -18 },
      },
      setup: [
        ['hide', 'tobao'],
        ['show', 'quabong'],
        ['put', 'quabong', [C + 2.02, 0.54, -1.96], [0, 0, 0], 0, 0],
        ['hide', 'vongluot'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'ti', d: [0, 0.52, 0], tu: 0, den: 0 },
        { goc: 't5.c2', at: 'nhim', d: [0, 0.44, 0], tu: 1, den: 2 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 4, den: 4, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [
            ['walk', 'nhim', [C + 0.96, -1.26], 'ti', 1.3],
            ['walk', 'bap', [C + 1.72, -1.08], 'ti', 1.3],
            ['face', 'ti', 'nhim'],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C + 0.05, 0.84, -1.20], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'nhim', 'wave', 'ti', true],
            ['face', 'ti', 'nhim'],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C + 0.65, 0.84, -1.20], yaw: -3, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'nhim', 'clap', 'ti', true],
            ['pose', 'bap', 'wave', 'ti'],
          ],
        },
        {
          goc: 't5.l4',
          do: [
            ['show', 'vongluot'],
            ['put', 'vongluot', 'luotti', [0, 0, 0], 0, 0],
            ['show', 'quabong'],
            ['put', 'quabong', 'ball_c', [0, 0, 0], 0, 0],
            ['pose', 'com', 'cheer', 'ti', true],
            ['pose', 'ti', 'cheer', 'com'],
          ],
          interactive: {
            type: 'drag',
            hint: '⚽ Kéo bóng vào vòng lượt của Tí nhé!',
            doneText: '🌟 Ai cũng có lượt chơi thật vui!',
            focus: { target: [C - 0.30, 0.50, -1.04], yaw: 0, pitch: 14, dist: 3.7, fov: 42 },
            items: [{
              prop: 'quabong',
              to: { at: 'luotti', d: [0, 0.03, 0] },
              rot: [0, 0, 0],
              size: 86,
              goalSize: 84,
              snap: 56,
              grab: [0, 0.14, 0],
            }],
            onDone: [
              ['emit', 'sparkle', 'luotti', { n: 16, area: [0.22, 0.16, 0.22] }],
              ['pose', 'ti', 'cheer', 'com'],
              ['pose', 'com', 'clap', 'ti'],
              ['pose', 'nhim', 'clap', 'ti'],
              ['pose', 'bap', 'cheer', 'ti'],
            ],
          },
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.55, 0.88, -1.42], yaw: -2, pitch: 4, dist: 5.4, fov: 41 },
          do: [
            ['show', 'vongluot'],
            ['put', 'vongluot', 'luotti', [0, 0, 0], 0, 0],
            ['show', 'quabong'],
            ['put', 'quabong', { at: 'luotti', d: [0, 0.03, 0] }, [0, 0, 0], 0, 0],
            ['fly', 'kinhlup', [C + 1.44, 1.12, -2.02], 'com', 1.2],
            ['pose', 'kinhlup', 'cheer', 'com', true],
            ['pose', 'ba', 'clap', 'com'],
          ],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 2.42, 0.60, -1.94], yaw: 0, pitch: 36, dist: 1.52, fov: 40 },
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
          focus: { target: [C + 1.45, 1.28, -1.52], yaw: 0, pitch: 2, dist: 6.2, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.72, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -6.2], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 3.2, -3.5]]],
            ['delay', 1200, ['pose', 'ti', 'wave', [C + 3.2, -3.5]]],
            ['delay', 1200, ['pose', 'ba', 'wave', [C + 3.2, -3.5]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C + 0.35, 0.96, -1.24], yaw: 0, pitch: 4, dist: 5.6, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C + 0.3, 3]],
            ['pose', 'ti', 'cheer', [C - 1.0, 3]],
            ['pose', 'nhim', 'wave', [C + 1.0, 3]],
            ['pose', 'ba', 'cheer', [C + 2.4, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.35, 0.96, -1.24], yaw: 0, pitch: 4, dist: 5.4, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C + 0.3, 3]],
            ['pose', 'ti', 'cheer', [C - 1.0, 3]],
            ['pose', 'may', 'cheer', [C - 0.6, 3]],
            ['pose', 'nhim', 'cheer', [C + 1.0, 3]],
            ['pose', 'bap', 'cheer', [C + 1.8, 3]],
            ['pose', 'ba', 'cheer', [C + 2.6, 3]],
            ['pose', 'sao', 'cheer', [C - 0.2, 3]],
            ['emit', 'confetti', [C + 0.35, 2.0, -0.7], { n: 30, area: [1.4, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
