// Chương 8 · Quy Tắc Đồ Bơi An Toàn.
// Ba khu liền mạch: a Phòng Cốm có giá phơi đồ bơi xanh cam (x -12) · b hiên nhà trưng bày poster quy tắc (x 0) · c phòng khách sáng, sofa xanh biển (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 8,
  id: 'thamtu-ch08',
  v: 1,
  icon: '🛟',
  lesson: 'Chỗ đồ bơi che và cái miệng là vùng riêng tư; khó chịu thì nói Không và kể ba mẹ ngay nhé!',
  cast: ['en', 'me'],
  props: {
    doboi_ao: { zone: 'a', at: 'ao_rack', rot: [0, 0, 0] },
    doboi_quan: { zone: 'a', at: 'quan_rack', rot: [0, 0, 0] },
    mu_boi: { zone: 'a', at: 'mu_spot', rot: [0, -14, 0], scale: 1.2 },
    sao_mieng: { zone: 'a', at: 'mieng_board', hidden: true },
    ban_tay: { zone: 'b', at: [B + 0.20, 0.88, -0.58], hidden: true },
    trai_tim: { zone: 'c', at: [C + 1.00, 1.32, -0.80], hidden: true },
    coc_tra: { zone: 'c', at: 'cocspot', rot: [0, -18, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.22, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['chauHoa', A - 3.6, -0.78, 12, 0.95],
    ['tulip', A + 3.8, -0.82, 0, 0.95],
    ['camTuCau', B - 3.8, -0.82, 10, 0.95],
    ['huongDuong', B + 3.9, -0.86, -12, 0.95],
    ['chauHoa', C - 3.7, -0.82, 10, 0.95],
    ['camTuCau', C + 4.1, -0.88, -10, 0.95],
  ],
  butterflies: [
    ['Vang', B - 2.4, 1.50, -0.62, 0.42, 0.85],
    ['Hong', B + 2.6, 1.56, -0.66, 0.42, 0.80],
  ],
  flocks: [{ model: 'chim', at: [1.0, 5.6, -9], r: [5.0, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Bộ đồ bơi (Trang 1, khu a, morning)
    {
      zone: 'a',
      light: 'morning',
      title: 'Bộ đồ bơi',
      camera: { target: [A + 0.10, 1.24, -1.28], yaw: 0, pitch: 3, dist: 6.7, fov: 41 },
      close: { target: [A + 0.14, 0.74, -1.22], yaw: 0, pitch: 4, dist: 4.1, fov: 41 },
      startActors: {
        en: { x: A - 0.86, z: -0.96, yaw: 16 },
        com: { x: A + 0.04, z: -0.84, yaw: 8 },
        me: { x: A + 1.26, z: -0.94, yaw: -16 },
        sao: { x: A - 0.46, y: 1.38, z: -0.58, yaw: 14 },
        kinhlup: { x: A + 0.48, y: 1.08, z: -1.52, yaw: -12 },
      },
      setup: [
        ['show', 'doboi_ao'],
        ['put', 'doboi_ao', 'ao_rack', [0, 0, 0], 0, 0],
        ['show', 'doboi_quan'],
        ['put', 'doboi_quan', 'quan_rack', [0, 0, 0], 0, 0],
        ['show', 'mu_boi'],
        ['hide', 'sao_mieng'],
      ],
      cham: [
        { goc: 't1.c1', at: 'en', d: [0, 0.48, 0], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 2, den: 3 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.28, 0], tu: 4, den: 5, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [['pose', 'com', 'idle', [A, 2.5]], ['pose', 'me', 'wave', [A + 0.8, 2.5]], ['pose', 'en', 'idle', [A - 0.5, 2.5]]],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.42, 0.72, -1.16], yaw: 2, pitch: 4, dist: 3.75, fov: 41 },
          do: [['pose', 'en', 'wave', [A - 0.3, 2.4], true], ['pose', 'com', 'idle', [A + 0.1, 2.5]]],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.02, 0.72, -1.08], yaw: -1, pitch: 4, dist: 3.65, fov: 41 },
          do: [['pose', 'com', 'cheer', [A, 2.5], true], ['face', 'sao', [A - 0.2, 2.5]]],
        },
        {
          goc: 't1.l4',
          do: [
            ['walk', 'com', [A + 0.44, -0.88], [A, 2.5], 1.8],
            ['fly', 'sao', [A - 1.32, 1.38, -0.58], [A, 2.5], 2.2],
            ['fly', 'kinhlup', [A + 0.34, 0.88, -1.62], [A - 0.24, 2.0], 2.0],
            ['pose', 'kinhlup', 'wave', [A - 0.2, 2.5], true],
          ],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm soi áo bơi xanh và quần bơi cam nhé!',
            doneText: '✨ Đã soi gọn bộ đồ bơi trên giá!',
            focus: { target: [A - 0.24, 0.96, -1.92], yaw: 0, pitch: 3, dist: 1.78, fov: 46 },
            targets: [
              {
                at: { at: 'ao_rack', d: [0, 0.14, 0.04] },
                size: 80,
                do: [['fly', 'kinhlup', [A - 0.52, 0.90, -1.58], [A - 0.5, 2.0], 2.0], ['emit', 'sparkle', 'ao_rack', { n: 10, area: [0.16, 0.14, 0.06] }], ['fx', 'doboi_ao']],
              },
              {
                at: { at: 'quan_rack', d: [0, 0.10, 0.04] },
                size: 80,
                do: [['fly', 'kinhlup', [A + 0.04, 0.90, -1.58], [A, 2.0], 2.0], ['emit', 'sparkle', 'quan_rack', { n: 10, area: [0.14, 0.12, 0.06] }], ['fx', 'doboi_quan']],
              },
            ],
            onDone: [
              ['fly', 'kinhlup', [A + 0.48, 1.08, -1.52], [A + 0.3, 2.5], 2.0],
              ['pose', 'com', 'cheer', [A, 2.5]],
              ['pose', 'en', 'clap', [A - 0.4, 2.5]],
            ],
          },
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.24, 0.78, -1.24], yaw: -2, pitch: 4, dist: 3.85, fov: 41 },
          do: [
            ['walk', 'com', [A + 0.04, -0.84], [A + 0.2, 2.5], 1.8],
            ['fly', 'sao', [A - 0.46, 1.38, -0.58], [A, 2.5], 2.0],
            ['fly', 'kinhlup', [A + 0.48, 1.08, -1.52], [A + 0.3, 2.5], 1.8],
            ['pose', 'kinhlup', 'wave', [A + 0.3, 2.5], true],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.14, 0.76, -1.08], yaw: 0, pitch: 4, dist: 4.15, fov: 41 },
          do: [['pose', 'sao', 'cheer', [A, 2.5], true], ['pose', 'com', 'wave', [A + 0.2, 2.5]], ['pose', 'en', 'wave', [A - 0.2, 2.5]]],
        },
      ],
    },

    // ── Cảnh 2: Vùng riêng tư (Trang 2, khu a, day)
    {
      zone: 'a',
      light: 'day',
      title: 'Vùng riêng tư',
      camera: { target: [A + 0.22, 1.18, -1.28], yaw: 0, pitch: 3, dist: 6.4, fov: 41 },
      close: { target: [A + 0.26, 0.74, -1.24], yaw: 0, pitch: 4, dist: 4.05, fov: 41 },
      travelMs: 2200,
      startActors: {
        en: { x: A - 0.86, z: -0.96, yaw: 16 },
        com: { x: A + 0.04, z: -0.84, yaw: 8 },
        me: { x: A + 1.26, z: -0.94, yaw: -16 },
        sao: { x: A - 0.46, y: 1.38, z: -0.58, yaw: 14 },
        kinhlup: { x: A + 0.48, y: 0.98, z: -1.52, yaw: -12 },
      },
      setup: [
        ['show', 'doboi_ao'],
        ['put', 'doboi_ao', 'ao_rack', [0, 0, 0], 0, 0],
        ['show', 'doboi_quan'],
        ['put', 'doboi_quan', 'quan_rack', [0, 0, 0], 0, 0],
        ['hide', 'sao_mieng'],
        ['size', 'sao_mieng', 0.02, 0],
      ],
      cham: [
        { goc: 't2.c1', at: 'me', d: [0, 0.66, 0], tu: 0, den: 1 },
        { goc: 't2.c2', at: 'me', d: [0, 0.66, 0], tu: 2, den: 3 },
        { goc: 't2.c3', at: 'sao', d: [0, 0.28, 0], tu: 4, den: 5, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't2.l1',
          do: [['pose', 'me', 'wave', [A + 0.8, 2.5], true], ['pose', 'com', 'idle', [A + 0.2, 2.5]], ['pose', 'en', 'idle', [A - 0.4, 2.5]]],
          interactive: {
            type: 'drag',
            strict: false,
            hint: '👕 Kéo áo bơi xanh và quần bơi cam đặt lên bảng minh họa nhé!',
            doneText: '🌟 Chỗ đồ bơi che, và cả miệng, là vùng riêng tư!',
            focus: { target: [A + 0.40, 0.96, -1.80], yaw: 0, pitch: 4, dist: 3.45, fov: 42 },
            items: [
              {
                prop: 'doboi_ao',
                to: 'ao_board',
                rot: [0, 0, 0],
                size: 80,
                goalSize: 70,
                snap: 42,
                grab: [0, 0.14, 0],
              },
              {
                prop: 'doboi_quan',
                to: 'quan_board',
                rot: [0, 0, 0],
                size: 76,
                goalSize: 68,
                snap: 42,
                grab: [0, 0.10, 0],
              },
            ],
            onDone: [
              ['show', 'sao_mieng'],
              ['size', 'sao_mieng', 1, 420, 0.05],
              ['emit', 'sparkle', 'mieng_board', { n: 12, area: [0.12, 0.12, 0.06] }],
              ['pose', 'me', 'clap', [A + 0.7, 2.5]],
              ['pose', 'com', 'cheer', [A, 2.5]],
            ],
          },
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 0.56, 0.76, -1.32], yaw: -2, pitch: 4, dist: 3.9, fov: 41 },
          do: [
            ['put', 'doboi_ao', 'ao_board', [0, 0, 0], 0, 0],
            ['put', 'doboi_quan', 'quan_board', [0, 0, 0], 0, 0],
            ['show', 'sao_mieng'],
            ['size', 'sao_mieng', 1, 0],
            ['pose', 'me', 'holdShow', [A + 0.7, 2.5], true],
            ['pose', 'com', 'idle', [A + 0.1, 2.5]],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 0.36, 0.72, -1.14], yaw: 2, pitch: 4, dist: 3.75, fov: 41 },
          do: [['pose', 'en', 'wave', [A - 0.4, 2.5], true], ['pose', 'me', 'idle', [A + 0.8, 2.5]]],
        },
        {
          goc: 't2.l4',
          focus: { target: [A + 0.52, 0.76, -1.18], yaw: -2, pitch: 4, dist: 3.9, fov: 41 },
          do: [['pose', 'me', 'wave', [A + 0.7, 2.5], true], ['pose', 'com', 'idle', [A, 2.5]]],
        },
        {
          goc: 't2.l5',
          focus: { target: [A + 0.08, 0.72, -1.08], yaw: 2, pitch: 4, dist: 3.65, fov: 41 },
          do: [['pose', 'com', 'wave', [A + 0.1, 2.5], true], ['pose', 'me', 'idle', [A + 0.8, 2.5]]],
        },
        {
          goc: 't2.l6',
          focus: { target: [A + 0.22, 0.76, -1.12], yaw: 0, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'me', 'clap', [A + 0.8, 2.5], true], ['pose', 'com', 'cheer', [A, 2.5]], ['pose', 'sao', 'cheer', [A - 0.3, 2.5]]],
        },
      ],
    },

    // ── Cảnh 3: Được nói không (Trang 3, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Được nói không',
      camera: { target: [B + 0.04, 1.12, -1.36], yaw: 0, pitch: 3, dist: 5.75, fov: 41 },
      close: { target: [B + 0.06, 0.76, -1.24], yaw: 0, pitch: 4, dist: 4.15, fov: 41 },
      travelMs: 5200,
      startActors: {
        en: { x: B - 0.98, z: -0.94, yaw: 16 },
        com: { x: B - 0.04, z: -0.82, yaw: 8 },
        me: { x: B + 1.06, z: -0.92, yaw: -16 },
        sao: { x: B - 0.52, y: 1.38, z: -0.58, yaw: 14 },
        kinhlup: { x: B + 0.72, y: 0.98, z: -1.48, yaw: -14 },
      },
      setup: [
        ['hide', 'ban_tay'],
        ['size', 'ban_tay', 0.02, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'com', d: [0, 0.48, 0], tu: 0, den: 1 },
        { goc: 't3.c2', at: 'me', d: [0, 0.66, 0], tu: 2, den: 3 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.28, 0], tu: 4, den: 5, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [['pose', 'en', 'wave', [B - 0.5, 2.5], true], ['pose', 'com', 'idle', [B, 2.5]], ['pose', 'me', 'idle', [B + 0.6, 2.5]]],
        },
        {
          goc: 't3.l2',
          do: [['pose', 'me', 'wave', [B + 0.6, 2.5], true], ['pose', 'com', 'idle', [B, 2.5]]],
          interactive: {
            type: 'pick',
            hint: '✋ Có ai chạm làm con khó chịu, con nói gì nào?',
            doneText: '👏 Đúng rồi! Không! Dừng lại!',
            focus: { target: [B + 0.04, 0.88, -1.24], yaw: 0, pitch: 2, dist: 5.3, fov: 41 },
            options: ['Không! Dừng lại!', 'Im lặng thôi', 'Cười cho qua'],
            answer: 0,
            wrong: 'Con luôn được nói thật to: Không! Dừng lại! Thử lại nhé!',
            onDone: [
              ['show', 'ban_tay'],
              ['size', 'ban_tay', 0.92, 380, 0.05],
              ['emit', 'sparkle', [B + 0.20, 1.04, -0.58], { n: 12, area: [0.16, 0.16, 0.06] }],
              ['pose', 'me', 'clap', [B + 0.6, 2.5]],
              ['pose', 'com', 'cheer', [B, 2.5]],
            ],
          },
        },
        {
          goc: 't3.l3',
          focus: { target: [B + 0.42, 0.76, -1.16], yaw: -2, pitch: 4, dist: 3.9, fov: 41 },
          do: [
            ['size', 'ban_tay', 0.02, 0],
            ['hide', 'ban_tay'],
            ['pose', 'me', 'wave', [B + 0.7, 2.5], true],
            ['pose', 'com', 'idle', [B, 2.5]],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 0.06, 0.72, -1.08], yaw: 2, pitch: 4, dist: 3.65, fov: 41 },
          do: [['pose', 'com', 'wave', [B, 2.5], true], ['pose', 'en', 'idle', [B - 0.6, 2.5]]],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 0.24, 0.72, -1.18], yaw: 0, pitch: 4, dist: 4.55, fov: 41 },
          do: [['pose', 'me', 'holdShow', [B + 0.7, 2.5], true], ['pose', 'en', 'idle', [B - 0.6, 2.5]]],
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 0.02, 0.76, -1.12], yaw: 0, pitch: 4, dist: 4.25, fov: 41 },
          do: [['pose', 'sao', 'cheer', [B - 0.2, 2.5], true], ['pose', 'com', 'cheer', [B, 2.5]], ['pose', 'en', 'clap', [B - 0.6, 2.5]]],
        },
      ],
    },

    // ── Cảnh 4: Tập nói Không (Trang 4, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Tập nói Không',
      camera: { target: [B + 0.04, 1.12, -1.36], yaw: 0, pitch: 3, dist: 5.75, fov: 41 },
      close: { target: [B + 0.06, 0.76, -1.24], yaw: 0, pitch: 4, dist: 4.1, fov: 41 },
      travelMs: 2200,
      startActors: {
        en: { x: B - 0.98, z: -0.94, yaw: 16 },
        com: { x: B - 0.04, z: -0.82, yaw: 8 },
        me: { x: B + 1.06, z: -0.92, yaw: -16 },
        sao: { x: B - 0.52, y: 1.38, z: -0.58, yaw: 14 },
        kinhlup: { x: B + 0.72, y: 0.98, z: -1.48, yaw: -14 },
      },
      setup: [
        ['hide', 'ban_tay'],
        ['size', 'ban_tay', 0.02, 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'en', d: [0, 0.48, 0], tu: 0, den: 1 },
        { goc: 't4.c2', at: 'com', d: [0, 0.48, 0], tu: 2, den: 3 },
        { goc: 't4.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 4, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [['pose', 'en', 'cheer', [B - 0.6, 2.5]], ['pose', 'com', 'idle', [B, 2.5]], ['pose', 'me', 'clap', [B + 0.6, 2.5]]],
        },
        {
          goc: 't4.l2',
          focus: { target: [B - 0.04, 0.72, -1.08], yaw: 2, pitch: 4, dist: 3.65, fov: 41 },
          do: [['pose', 'com', 'wave', [B, 2.5], true], ['pose', 'me', 'idle', [B + 0.7, 2.5]]],
        },
        {
          goc: 't4.l3',
          focus: { target: [B + 0.46, 0.76, -1.18], yaw: -2, pitch: 4, dist: 3.9, fov: 41 },
          do: [['pose', 'me', 'wave', [B + 0.7, 2.5], true], ['pose', 'com', 'idle', [B, 2.5]]],
        },
        {
          goc: 't4.l4',
          focus: { target: [B - 0.44, 0.72, -1.14], yaw: 2, pitch: 4, dist: 3.75, fov: 41 },
          do: [['pose', 'en', 'wave', [B - 0.6, 2.5], true], ['pose', 'me', 'idle', [B + 0.7, 2.5]]],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 0.42, 0.76, -1.18], yaw: -2, pitch: 4, dist: 3.95, fov: 41 },
          do: [['pose', 'me', 'holdShow', [B + 0.7, 2.5], true], ['pose', 'en', 'idle', [B - 0.6, 2.5]]],
        },
        {
          goc: 't4.l6',
          do: [['show', 'ban_tay'], ['size', 'ban_tay', 0.72, 320, 0.05], ['pose', 'com', 'wave', [B, 2.5]]],
          interactive: {
            type: 'tap',
            hint: '✋ Chạm 3 lần giúp Cốm giơ tay nói thật to: Không!',
            doneText: '🌟 Giọng Cốm to và rõ lắm!',
            focus: { target: [B + 0.06, 0.80, -0.82], yaw: 0, pitch: 3, dist: 3.55, fov: 41 },
            targets: [
              {
                at: [B + 0.20, 1.04, -0.58],
                times: 3,
                size: 86,
                each: [
                  ['emit', 'sparkle', [B + 0.20, 1.04, -0.58], { n: 10, area: [0.16, 0.16, 0.06] }],
                  ['size', 'ban_tay', 1.02, 180, 0.72],
                  ['pose', 'com', 'cheer', [B, 2.5]],
                ],
                do: [['size', 'ban_tay', 0.96, 200, 1.02]],
              },
            ],
            onDone: [
              ['pose', 'com', 'cheer', [B, 2.5]],
              ['pose', 'en', 'clap', [B - 0.6, 2.5]],
              ['pose', 'me', 'clap', [B + 0.7, 2.5]],
            ],
          },
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.02, 0.76, -1.12], yaw: 0, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['size', 'ban_tay', 0.02, 0],
            ['hide', 'ban_tay'],
            ['pose', 'sao', 'cheer', [B - 0.2, 2.5], true],
            ['pose', 'com', 'clap', [B, 2.5]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Kể ba mẹ ngay (Trang 5, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Kể ba mẹ ngay',
      camera: { target: [C + 0.16, 1.38, -1.25], yaw: 0, pitch: 3, dist: 7.0, fov: 41 },
      close: { target: [C + 0.12, 0.76, -1.16], yaw: 0, pitch: 4, dist: 4.15, fov: 41 },
      travelMs: 5400,
      startActors: {
        en: { x: C - 1.14, z: -1.02, yaw: 16 },
        com: { x: C - 0.14, z: -0.94, yaw: 8 },
        me: { x: C + 0.96, z: -0.90, yaw: -16 },
        sao: { x: C - 0.64, y: 1.38, z: -0.56, yaw: 14 },
        kinhlup: { x: C + 0.44, y: 0.98, z: -1.48, yaw: -14 },
      },
      setup: [
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
        ['hide', 'trai_tim'],
        ['size', 'trai_tim', 0.02, 0],
        ['show', 'coc_tra'],
      ],
      cham: [
        { goc: 't5.c1', at: 'me', d: [0, 0.66, 0], tu: 0, den: 1 },
        { goc: 't5.c2', at: 'com', d: [0, 0.48, 0], tu: 2, den: 3 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.28, 0], tu: 4, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'me', 'wave', [C + 0.6, 2.5], true], ['pose', 'com', 'idle', [C, 2.5]], ['pose', 'en', 'idle', [C - 0.7, 2.5]]],
          interactive: {
            type: 'tap',
            hint: '💛 Chạm vào người lớn tin cậy mà con sẽ kể ngay nhé!',
            doneText: '🤗 Mẹ luôn lắng nghe và tin con!',
            focus: { target: [C + 0.46, 0.76, -1.04], yaw: -2, pitch: 4, dist: 3.9, fov: 41 },
            targets: [
              {
                at: { at: 'me', d: [0, 0.42, 0.06] },
                size: 88,
                do: [
                  ['show', 'trai_tim'],
                  ['size', 'trai_tim', 0.92, 380, 0.05],
                  ['emit', 'sparkle', [C + 1.00, 1.42, -0.80], { n: 14, area: [0.22, 0.22, 0.08] }],
                  ['pose', 'me', 'clap', [C + 0.6, 2.5]],
                  ['pose', 'com', 'cheer', [C, 2.5]],
                ],
              },
            ],
            onDone: [['pose', 'en', 'cheer', [C - 0.6, 2.5]]],
          },
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.46, 0.74, -1.10], yaw: 2, pitch: 4, dist: 3.85, fov: 41 },
          do: [
            ['size', 'trai_tim', 0.02, 0],
            ['hide', 'trai_tim'],
            ['pose', 'en', 'cheer', [C - 0.6, 2.5], true],
            ['pose', 'me', 'idle', [C + 0.7, 2.5]],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C + 0.34, 0.78, -1.36], yaw: -2, pitch: 4, dist: 3.85, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', [C + 0.3, 2.5], true], ['pose', 'com', 'clap', [C, 2.5]]],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 1.66, 0.62, -1.78], yaw: 24, pitch: 28, dist: 1.54, fov: 40 },
          do: [
            ['show', 'sothamtu/viet1'],
            ['show', 'sothamtu/viet2'],
            ['show', 'sothamtu/dauan'],
            ['glow', 'sothamtu/viet1', 0.65, 600, 0],
            ['glow', 'sothamtu/viet2', 0.65, 900, 0],
            ['glow', 'sothamtu/dauan', 0.75, 700, 0],
            ['show', 'dauan'],
            ['put', 'dauan', { at: 'sothamtu', d: [0.04, 0.16, 0.02] }, [0, 0, 0], 700, 0.08],
            ['emit', 'sparkle', 'sothamtu', { ms: 2000, rate: 10, area: [0.20, 0.10, 0.12] }],
          ],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 1.45, 1.18, -1.60], yaw: 0, pitch: 2, dist: 4.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.5, 2.4]]],
            ['delay', 1200, ['pose', 'en', 'wave', [C + 2.5, 2.4]]],
            ['delay', 1200, ['pose', 'me', 'wave', [C + 2.5, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ nào!',
          focus: { target: [C + 0.12, 0.96, -1.10], yaw: 0, pitch: 4, dist: 4.65, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C + 0.2, 3]],
            ['pose', 'en', 'wave', [C + 0.2, 3]],
            ['pose', 'me', 'wave', [C + 0.2, 3]],
            ['pose', 'kinhlup', 'cheer', [C + 0.2, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.16, 0.86, -1.12], yaw: 0, pitch: 4, dist: 4.35, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C + 0.2, 3]],
            ['pose', 'en', 'cheer', [C + 0.2, 3]],
            ['pose', 'me', 'cheer', [C + 0.2, 3]],
            ['pose', 'sao', 'cheer', [C + 0.2, 3]],
            ['pose', 'kinhlup', 'cheer', [C + 0.2, 3]],
            ['emit', 'confetti', [C + 0.20, 2.0, -0.7], { n: 28, area: [1.0, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
