// Chương 12 · Lời Hứa Bị Bỏ Quên.
// Ba khu liền mạch: a Nhà sách lớn hai gian (x -12) · b Góc kẹp sách cá heo xanh (x 0) · c Phòng Nhím cạnh nhà sách (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 12,
  id: 'thamtu-ch12',
  v: 1,
  icon: '📖',
  lesson: 'Giữ đúng lời hứa nhé! Lỡ quên thì xin lỗi, sửa ngay và ghi vào giấy nhớ dán chỗ dễ thấy.',
  cast: ['may', 'nhim'],
  props: {
    sachcaheo: { zone: 'c', at: 'sachcaheo_c', rot: [0, -8, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    sachmoi: { zone: 'a', at: 'sachmoi_a', rot: [0, 12, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] }, hidden: true },
    kepsach: { zone: 'b', at: 'kepsach_b', rot: [0, -14, 0] },
    khoigo: { zone: 'c', at: 'khoigo_c', rot: [0, 8, 0] },
    vitcon: { zone: 'c', at: 'vitcon_c', rot: [0, -24, 0] },
    giocdo: { zone: 'c', at: 'giocdo_c', rot: [0, 0, 0] },
    capnhim: { zone: 'a', at: 'capnhim_spot', rot: [0, -14, 0] },
    giaynho: { zone: 'a', at: 'giaynho_start', rot: [0, 10, 0], hidden: true },
    sothamtu: { zone: 'a', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'a', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'a', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.9, -0.78, 12, 0.92],
    ['tulip', A + 4.1, -0.75, -8, 0.90],
    ['chauHoa', B - 3.7, -0.82, 10, 0.90],
    ['camTuCau', B + 3.8, -0.80, -12, 0.92],
    ['tulip', C - 3.9, -0.78, 10, 0.92],
    ['chauHoa', C + 3.8, -0.82, -10, 0.90],
  ],
  butterflies: [
    ['Xanh', B - 2.3, 1.5, -0.65, 0.42, 0.8],
    ['Vang', A + 2.8, 1.6, -0.68, 0.40, 0.78],
  ],
  flocks: [{ model: 'chim', at: [0.0, 6.2, -10], r: [5.5, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Góc đọc Nhà sách lớn (Trang 1, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Góc đọc Nhà sách lớn',
      camera: { target: [A + 0.05, 1.28, -1.25], yaw: 0, pitch: 4, dist: 6.7, fov: 42 },
      close: { target: [A - 0.15, 0.82, -1.16], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      startActors: {
        may: { x: A - 1.48, z: -1.06, yaw: 24 },
        com: { x: A - 0.68, z: -1.02, yaw: 18 },
        sao: { x: A + 0.36, y: 1.28, z: -0.62, yaw: -16 },
      },
      setup: [
        ['show', 'capnhim'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
        ['hide', 'giaynho'],
        ['hide', 'sachmoi'],
        ['put', 'sachcaheo', 'sachcaheo_c', [0, -8, 0], 0, 0],
        ['show', 'sachcaheo'],
      ],
      cham: [
        { goc: 't1.c1', at: 'nhim', d: [0, 0.46, 0], tu: 4, den: 4 },
        { goc: 't1.c2', at: 'may', d: [0, 0.46, 0], tu: 1, den: 2 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.30, 0], tu: 6, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['pose', 'com', 'idle', [A, 2.4]],
            ['pose', 'may', 'wave', 'com'],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 1.08, 0.80, -1.08], yaw: 4, pitch: 5, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'may', 'pointAt', 'bannhasach', true],
            ['face', 'com', 'may'],
          ],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 1.02, 0.80, -1.08], yaw: 2, pitch: 5, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'may', 'bendPull', 'com', true],
            ['delay', 900, ['pose', 'may', 'idle', 'com', true]],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.15, 0.88, -1.10], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['show', 'sachmoi'],
            ['put', 'sachmoi', 'sachmoi_a', [0, 12, 0], 0, 0],
            ['enter', 'nhim', [A + 1.08, -1.04], 'com'],
            ['delay', 800, ['hold', 'nhim', 'sachmoi']],
            ['face', 'com', 'nhim'],
            ['face', 'may', 'nhim'],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.92, 0.78, -1.08], yaw: -4, pitch: 5, dist: 3.25, fov: 41 },
          do: [
            ['hold', 'nhim', 'sachmoi'],
            ['pose', 'nhim', 'holdShow', 'com', true],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.18, 0.80, -1.08], yaw: 2, pitch: 5, dist: 4.25, fov: 41 },
          do: [
            ['pose', 'may', 'pointAt', 'nhim', true],
            ['pose', 'nhim', 'idle', 'may'],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.12, 1.04, -0.96], yaw: 0, pitch: 4, dist: 3.85, fov: 41 },
          do: [
            ['fly', 'sao', [A + 0.28, 1.24, -0.60], [A, 2.8], 1.4],
            ['pose', 'sao', 'cheer', [A, 2.8], true],
            ['pose', 'com', 'clap', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 2: Kẹp sách cá heo (Trang 2, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Kẹp sách cá heo',
      camera: { target: [B + 0.02, 1.32, -1.25], yaw: 0, pitch: 4, dist: 6.7, fov: 42 },
      close: { target: [B + 0.02, 0.80, -1.16], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      travelMs: 5200,
      startActors: {
        may: { x: B - 1.38, z: -1.06, yaw: 26 },
        com: { x: B - 0.52, z: -0.96, yaw: 16 },
        nhim: { x: B + 1.12, z: -1.06, yaw: -24 },
        sao: { x: B + 0.62, y: 1.24, z: -0.60, yaw: -16 },
        kinhlup: { x: B + 0.38, y: 1.04, z: -2.04, yaw: -8 },
      },
      setup: [
        ['show', 'sachmoi'],
        ['put', 'sachmoi', 'sachmoi_b', [0, 10, 0], 0, 0],
        ['show', 'kepsach'],
        ['put', 'kepsach', 'kepsach_b', [12, -18, 0], 0, 0],
        ['show', 'sachcaheo'],
        ['put', 'sachcaheo', 'sachcaheo_c', [0, -8, 0], 0, 0],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 3, den: 3 },
        { goc: 't2.c2', at: 'may', d: [0, 0.46, 0], tu: 2, den: 2 },
        { goc: 't2.c3', at: 'nhim', d: [0, 0.46, 0], tu: 5, den: 5 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [B - 0.40, 0.80, -1.04], yaw: 2, pitch: 5, dist: 3.7, fov: 41 },
          do: [
            ['pose', 'com', 'wave', 'may', true],
            ['face', 'may', 'com'],
          ],
        },
        {
          goc: 't2.l2',
          do: [
            ['fly', 'kinhlup', [B + 0.24, 0.96, -1.86], 'kepsach', 1.8],
            ['pose', 'kinhlup', 'pointAt', 'kepsach', true],
          ],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm 2 lần soi kẹp sách cá heo!',
            doneText: '🐬 Tìm thấy kẹp sách cá heo xanh rồi!',
            focus: { target: [B + 0.04, 0.72, -1.62], yaw: 0, pitch: 14, dist: 2.35, fov: 40 },
            targets: [{
              at: { at: 'kepsach_b', d: [0, 0.16, 0.02] },
              size: 86,
              times: 2,
              each: [
                ['emit', 'sparkle', { at: 'kepsach_b', d: [0, 0.18, 0.02] }, { n: 12, area: [0.16, 0.14, 0.08] }],
                ['move', 'kepsach', [0, 0.05, 0], 180],
                ['delay', 200, ['move', 'kepsach', [0, 0, 0], 180, [0, 0.05, 0]]],
              ],
            }],
            onDone: [
              ['emit', 'sparkle', { at: 'kepsach_b', d: [0, 0.20, 0.02] }, { n: 16, area: [0.18, 0.16, 0.10] }],
              ['pose', 'kinhlup', 'cheer', 'may'],
              ['pose', 'may', 'gasp', 'kepsach'],
            ],
          },
        },
        {
          goc: 't2.l3',
          focus: { target: [B - 0.56, 0.80, -1.16], yaw: 4, pitch: 6, dist: 4.1, fov: 41 },
          do: [
            ['put', 'kepsach', 'kepsach_b', [12, -18, 0], 0, 0],
            ['pose', 'may', 'pointAt', 'kepsach', true],
            ['face', 'com', 'may'],
          ],
        },
        {
          goc: 't2.l4',
          focus: { target: [B + 0.18, 0.92, -1.78], yaw: 0, pitch: 6, dist: 3.45, fov: 41 },
          do: [
            ['fly', 'kinhlup', [B + 0.34, 1.04, -2.02], 'nhim', 1.6],
            ['pose', 'kinhlup', 'wave', 'nhim', true],
          ],
        },
        {
          goc: 't2.l5',
          focus: { target: [B - 0.12, 0.80, -1.04], yaw: 2, pitch: 5, dist: 3.85, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'nhim', true],
            ['face', 'nhim', 'com'],
          ],
        },
        {
          goc: 't2.l6',
          focus: { target: [B + 0.92, 0.78, -1.08], yaw: -4, pitch: 5, dist: 3.35, fov: 41 },
          do: [
            ['pose', 'nhim', 'gasp', 'com', true],
            ['delay', 900, ['pose', 'nhim', 'idle', 'com', true]],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [B + 0.24, 1.02, -0.98], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [B, 2.8], true],
            ['pose', 'com', 'idle', 'sao'],
            ['pose', 'nhim', 'bendPull', 'may'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Quên lời hứa (Trang 3, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Quên lời hứa',
      camera: { target: [B - 0.05, 1.24, -1.24], yaw: 0, pitch: 4, dist: 6.4, fov: 41 },
      close: { target: [B - 0.08, 0.78, -1.14], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      travelMs: 2200,
      startActors: {
        may: { x: B - 1.30, z: -1.04, yaw: 28 },
        com: { x: B - 0.22, z: -0.92, yaw: 12 },
        nhim: { x: B + 0.98, z: -1.04, yaw: -26 },
        sao: { x: B + 0.58, y: 1.24, z: -0.58, yaw: -16 },
        kinhlup: { x: B + 0.36, y: 1.04, z: -2.04, yaw: -8 },
      },
      setup: [
        ['show', 'sachmoi'],
        ['put', 'sachmoi', 'sachmoi_b', [0, 10, 0], 0, 0],
        ['show', 'kepsach'],
        ['put', 'kepsach', 'kepsach_b', [12, -18, 0], 0, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'nhim', d: [0, 0.46, 0], tu: 4, den: 4 },
        { goc: 't3.c2', at: 'may', d: [0, 0.46, 0], tu: 0, den: 0 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 3, den: 3, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B - 0.92, 0.78, -1.06], yaw: 4, pitch: 5, dist: 3.65, fov: 41 },
          do: [
            ['pose', 'may', 'bendPull', 'nhim', true],
            ['pose', 'nhim', 'idle', 'may'],
          ],
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.78, 0.78, -1.06], yaw: -4, pitch: 5, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'may', 'idle', 'nhim'],
            ['pose', 'nhim', 'wave', 'may', true],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.18, 0.80, -0.96], yaw: 0, pitch: 5, dist: 3.55, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'sao', true],
            ['face', 'nhim', 'com'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.28, 1.04, -0.90], yaw: 0, pitch: 4, dist: 3.7, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [B, 2.8], true],
            ['pose', 'com', 'clap', 'sao'],
          ],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 0.16, 0.78, -1.06], yaw: -2, pitch: 5, dist: 4.15, fov: 41 },
          do: [
            ['pose', 'nhim', 'bendPull', 'may', true],
            ['delay', 900, ['pose', 'nhim', 'wave', 'may', true]],
          ],
        },
        {
          goc: 't3.l6',
          do: [
            ['pose', 'nhim', 'idle', 'may', true],
            ['pose', 'may', 'idle', 'nhim'],
          ],
          interactive: {
            type: 'pick',
            hint: '💬 Nhím nên nói thế nào cho đúng?',
            focus: { target: [B - 0.08, 0.78, -1.10], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
            options: [
              'Để tuần sau trả nhé!',
              'Tớ xin lỗi, tớ lấy trả ngay!',
              'Thôi khỏi trả luôn!',
            ],
            answer: 1,
            wrong: '🤔 Mây chờ lâu rồi, mình xin lỗi và sửa ngay nhé!',
            doneText: '✅ Đúng rồi! Xin lỗi và sửa ngay cho bạn vui!',
            saiDo: [['pose', 'may', 'bendPull', 'nhim']],
            onDone: [
              ['pose', 'nhim', 'cheer', 'may'],
              ['pose', 'may', 'clap', 'nhim'],
              ['pose', 'com', 'cheer', 'nhim'],
              ['emit', 'sparkle', [B + 0.10, 1.05, -0.90], { n: 12, area: [0.3, 0.15, 0.1] }],
            ],
          },
        },
        {
          goc: 't3.l7',
          focus: { target: [B - 0.62, 0.76, -1.08], yaw: 3, pitch: 6, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'may', 'bendPull', 'nhim'],
            ['pose', 'nhim', 'idle', 'may'],
            ['pose', 'com', 'idle', 'may'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Trong phòng Nhím (Trang 4, khu c)
    {
      zone: 'c',
      light: 'golden',
      title: 'Trong phòng Nhím',
      camera: { target: [C + 0.12, 1.30, -1.25], yaw: 0, pitch: 4, dist: 6.7, fov: 42 },
      close: { target: [C + 0.18, 0.78, -1.18], yaw: 0, pitch: 5, dist: 4.2, fov: 41 },
      travelMs: 5300,
      startActors: {
        may: { x: C - 1.44, z: -0.98, yaw: 24 },
        com: { x: C - 0.42, z: -0.98, yaw: 18 },
        nhim: { x: C + 1.38, z: -1.02, yaw: -24 },
        sao: { x: C - 0.12, y: 1.30, z: -0.56, yaw: 12 },
      },
      setup: [
        ['show', 'sachcaheo'],
        ['put', 'sachcaheo', 'sachcaheo_c', [0, -8, 0], 0, 0],
        ['show', 'khoigo'],
        ['put', 'khoigo', 'khoigo_c', [0, 8, 0], 0, 0],
        ['show', 'vitcon'],
        ['put', 'vitcon', 'vitcon_c', [0, -24, 0], 0, 0],
        ['show', 'giocdo'],
        ['put', 'giocdo', 'giocdo_c', [0, 0, 0], 0, 0],
        ['hide', 'giaynho'],
      ],
      cham: [
        { goc: 't4.c1', at: 'nhim', d: [0, 0.46, 0], tu: 4, den: 4 },
        { goc: 't4.c2', at: 'nhim', d: [0, 0.46, 0], tu: 1, den: 1 },
        { goc: 't4.c3', at: 'sao', d: [0, 0.30, 0], tu: 5, den: 5, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [C - 0.18, 0.80, -1.02], yaw: 2, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'nhim', true],
            ['pose', 'may', 'idle', 'com'],
          ],
        },
        {
          goc: 't4.l2',
          focus: { target: [C + 1.05, 0.78, -1.06], yaw: -4, pitch: 5, dist: 3.6, fov: 41 },
          do: [
            ['pose', 'nhim', 'cheer', 'com', true],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't4.l3',
          focus: { target: [C + 0.12, 1.18, -1.32], yaw: 0, pitch: 5, dist: 6.2, fov: 42 },
          do: [
            ['pose', 'nhim', 'pointAt', 'bannhim'],
            ['pose', 'com', 'idle', 'bannhim'],
            ['pose', 'may', 'idle', 'bannhim'],
          ],
        },
        {
          goc: 't4.l4',
          do: [['pose', 'nhim', 'pointAt', 'sachcaheo']],
          interactive: {
            type: 'drag',
            strict: false,
            hint: '🧸 Kéo khối gỗ và vịt con vào giỏ!',
            doneText: '📖 Cuốn Cá Heo Nhỏ nằm ngay đây rồi!',
            focus: { target: [C + 0.66, 0.72, -1.58], yaw: 0, pitch: 15, dist: 2.35, fov: 40 },
            items: [
              {
                prop: 'khoigo',
                to: { at: 'giocdo_c', d: [-0.04, 0.04, 0.02] },
                rot: [0, 14, 0],
                size: 74,
                goalSize: 70,
                snap: 46,
                grab: [0, 0.08, 0],
              },
              {
                prop: 'vitcon',
                to: { at: 'giocdo_c', d: [0.05, 0.04, -0.02] },
                rot: [0, -28, 0],
                size: 74,
                goalSize: 70,
                snap: 46,
                grab: [0, 0.08, 0],
              },
            ],
            onDone: [
              ['emit', 'sparkle', { at: 'sachcaheo_c', d: [0, 0.08, 0] }, { n: 16, area: [0.22, 0.10, 0.18] }],
              ['pose', 'nhim', 'cheer', 'sachcaheo'],
              ['pose', 'com', 'clap', 'sachcaheo'],
            ],
          },
        },
        {
          goc: 't4.l5',
          focus: { target: [C + 0.85, 0.76, -1.32], yaw: -3, pitch: 6, dist: 3.65, fov: 41 },
          do: [
            ['put', 'khoigo', { at: 'giocdo_c', d: [-0.04, 0.04, 0.02] }, [0, 14, 0], 0, 0],
            ['put', 'vitcon', { at: 'giocdo_c', d: [0.05, 0.04, -0.02] }, [0, -28, 0], 0, 0],
            ['pose', 'nhim', 'cheer', 'sachcaheo', true],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [C + 0.05, 1.04, -0.96], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
          do: [
            ['fly', 'sao', [C - 0.06, 1.24, -0.58], [C, 2.8], 1.4],
            ['pose', 'sao', 'pointAt', 'bannhim', true],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [C + 0.08, 0.80, -1.10], yaw: 2, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['show', 'giaynho'],
            ['put', 'giaynho', 'giaynho_c', [0, 8, 0], 0, 0],
            ['pose', 'com', 'wave', 'nhim', true],
            ['hold', 'nhim', 'sachcaheo'],
            ['pose', 'nhim', 'clap', 'com'],
          ],
        },
      ],
    },

    // ── Cảnh 5: Trả truyện (Trang 5, khu a, hoàng hôn)
    {
      zone: 'a',
      light: 'dusk',
      title: 'Trả truyện',
      camera: { target: [A + 0.05, 1.28, -1.25], yaw: 0, pitch: 4, dist: 6.7, fov: 42 },
      close: { target: [A + 0.02, 0.80, -1.18], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      travelMs: 5800,
      carry: ['sachcaheo'],
      startActors: {
        may: { x: A - 1.56, z: -1.04, yaw: 26 },
        com: { x: A - 0.72, z: -0.98, yaw: 18 },
        nhim: { x: A + 1.04, z: -1.02, yaw: -26 },
        sao: { x: A + 0.14, y: 1.30, z: -0.60, yaw: -12 },
        kinhlup: { x: A + 0.42, y: 1.12, z: -2.14, yaw: -14 },
      },
      setup: [
        ['show', 'capnhim'],
        ['show', 'sachcaheo'],
        ['put', 'sachcaheo', 'sachcaheo_a', [0, -8, 0], 0, 0],
        ['show', 'kepsach'],
        ['put', 'kepsach', { at: 'sachcaheo_a', d: [0.06, 0.04, -0.10] }, [-42, 16, -8], 0, 0],
        ['hide', 'giaynho'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'may', d: [0, 0.46, 0], tu: 0, den: 0 },
        { goc: 't5.c2', at: 'nhim', d: [0, 0.46, 0], tu: 2, den: 2 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 4, den: 4, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          focus: { target: [A - 0.18, 0.80, -1.26], yaw: 0, pitch: 6, dist: 4.5, fov: 42 },
          do: [
            ['put', 'sachcaheo', 'sachcaheo_a', [0, -8, 0], 0, 0],
            ['put', 'kepsach', { at: 'sachcaheo_a', d: [0.06, 0.04, -0.10] }, [-42, 16, -8], 0, 0],
            ['pose', 'nhim', 'pointAt', 'sachcaheo'],
            ['face', 'may', 'nhim'],
          ],
        },
        {
          goc: 't5.l2',
          do: [['pose', 'may', 'wave', 'nhim', true]],
          interactive: {
            type: 'drag',
            hint: '📖 Kéo Cá Heo Nhỏ trả bên Mây!',
            doneText: '💖 Trả truyện kèm kẹp sách cá heo rồi!',
            focus: { target: [A - 0.10, 0.68, -1.60], yaw: 0, pitch: 15, dist: 2.35, fov: 40 },
            items: [{
              prop: 'sachcaheo',
              to: 'caheo_may',
              rot: [0, 14, 0],
              size: 86,
              goalSize: 76,
              snap: 50,
              grab: [0, 0.06, 0],
            }],
            onDone: [
              ['put', 'kepsach', { at: 'caheo_may', d: [0.08, 0.04, -0.10] }, [-42, 16, -8], 420, 0.08],
              ['emit', 'sparkle', { at: 'caheo_may', d: [0, 0.12, 0] }, { n: 16, area: [0.22, 0.14, 0.12] }],
              ['pose', 'may', 'cheer', 'nhim'],
              ['pose', 'nhim', 'clap', 'may'],
            ],
          },
        },
        {
          goc: 't5.l3',
          focus: { target: [A + 0.34, 0.80, -1.28], yaw: -3, pitch: 5, dist: 3.7, fov: 41 },
          do: [
            ['put', 'sachcaheo', 'caheo_may', [0, 14, 0], 0, 0],
            ['put', 'kepsach', { at: 'caheo_may', d: [0.08, 0.04, -0.10] }, [-42, 16, -8], 0, 0],
            ['show', 'giaynho'],
            ['put', 'giaynho', { at: 'capnhim_spot', d: [0.02, 0.14, 0.12] }, [0, 0, 0], 0, 0],
            ['pose', 'nhim', 'pointAt', 'capnhim', true],
          ],
        },
        {
          goc: 't5.l4',
          do: [['pose', 'sao', 'pointAt', 'capnhim', true]],
          interactive: {
            type: 'swipe',
            hint: '📝 Miết dán giấy nhớ lên cặp Nhím!',
            doneText: '✨ Dán chặt giấy nhớ lên cặp rồi!',
            at: { at: 'capnhim_spot', d: [0.02, 0.14, 0.12] },
            size: 148,
            strokes: 4,
            focus: { target: [A - 0.44, 0.72, -1.66], yaw: 0, pitch: 12, dist: 2.38, fov: 40 },
            each: [
              ['emit', 'sparkle', { at: 'capnhim_spot', d: [0.02, 0.16, 0.12] }, { n: 6, area: [0.10, 0.10, 0.06] }],
              ['move', 'giaynho', [0, 0.02, -0.02], 120],
              ['delay', 130, ['move', 'giaynho', [0, 0, 0], 120, [0, 0.02, -0.02]]],
            ],
            onDone: [
              ['put', 'giaynho', { at: 'capnhim_spot', d: [0.0, 0.08, 0.105] }, [-8, -14, 0], 260, 0],
              ['emit', 'sparkle', { at: 'capnhim_spot', d: [0, 0.16, 0.11] }, { n: 14, area: [0.16, 0.14, 0.08] }],
              ['pose', 'sao', 'cheer', 'capnhim'],
              ['pose', 'nhim', 'cheer', 'capnhim'],
            ],
          },
        },
        {
          goc: 't5.l5',
          focus: { target: [A + 0.18, 0.96, -1.26], yaw: 0, pitch: 5, dist: 4.5, fov: 42 },
          do: [
            ['show', 'giaynho'],
            ['put', 'giaynho', { at: 'capnhim_spot', d: [0.0, 0.08, 0.105] }, [-8, -14, 0], 0, 0],
            ['pose', 'kinhlup', 'cheer', 'com', true],
            ['pose', 'com', 'clap', 'kinhlup'],
          ],
        },
        {
          goc: 't5.l6',
          focus: { target: [A + 0.42, 0.72, -1.68], yaw: -6, pitch: 20, dist: 2.08, fov: 40 },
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
          focus: { target: [A + 0.34, 1.32, -1.48], yaw: 0, pitch: 3, dist: 5.9, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [A + 4.8, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [A + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'may', 'wave', [A + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'nhim', 'wave', [A + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [A - 0.10, 0.96, -1.16], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [A, 3]],
            ['pose', 'may', 'wave', [A, 3]],
            ['pose', 'nhim', 'cheer', [A, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [A - 0.06, 0.96, -1.14], yaw: 0, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [A, 3]],
            ['pose', 'may', 'cheer', [A, 3]],
            ['pose', 'nhim', 'cheer', [A, 3]],
            ['pose', 'sao', 'cheer', [A, 3]],
            ['pose', 'kinhlup', 'cheer', [A, 3]],
            ['emit', 'confetti', [A, 2.0, -0.7], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
