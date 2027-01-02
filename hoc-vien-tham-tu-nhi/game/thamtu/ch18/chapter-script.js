// Chương 18 · Lời Cảm Ơn Thầm Lặng (Vụ án Bến Sạch).
// Ba khu liền mạch:
//   a: Bến thuyền nhỏ sạch bong "Đảo Khởi Đầu", phao xanh trắng (x -12)
//   b: Đường lát có vệt bánh xe nhỏ dẫn tới nhà kho & Robot Bin cuối bến (x 0)
//   c: Bàn vẽ thiệp gỗ bên bờ biển lúc hoàng hôn (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 18,
  id: 'thamtu-ch18',
  v: 1,
  icon: '💌',
  lesson: 'Hãy để ý và nói lời cảm ơn những người giúp mình âm thầm mỗi ngày, và luôn bỏ rác đúng nơi quy định nhé!',
  cast: ['bong', 'bin'],
  props: {
    thungrac_a: { zone: 'a', model: 'thungrac', at: 'thungrac_a', rot: [0, -18, 0] },
    vetbanh_a1: { zone: 'a', model: 'vetbanh', at: 'vetbanh_a1', rot: [0, 0, 0] },
    vetbanh_a2: { zone: 'a', model: 'vetbanh', at: 'vetbanh_a2', rot: [0, 0, 0] },
    giaygoi: { zone: 'a', at: 'giaygoi_a', rot: [0, 14, 0], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.05, 0.18] } },
    somanhmoi: { zone: 'a', at: 'giaygoi_a', rot: [0, 10, 0], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.05, 0.18] } },
    vetbanh_b: { zone: 'b', model: 'vetbanh', at: 'vetbanh_b', rot: [0, 0, 0] },
    vochai: { zone: 'b', at: 'vochai_b', rot: [0, 22, 0] },
    maugay: { zone: 'b', at: 'maugay_b', rot: [0, -16, 0] },
    thungrac_b: { zone: 'b', model: 'thungrac', at: 'thungrac_b', rot: [0, -24, 0] },
    thiepcam: { zone: 'c', at: 'thiep_spot', rot: [0, 0, 0] },
    dan_mattroi: { zone: 'c', at: 'mat_troi_start', rot: [-14, 0, 0] },
    dan_bensach: { zone: 'c', at: 'ben_sach_start', rot: [-14, 0, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -14, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.9, -0.78, 10, 0.92],
    ['tulip', A + 4.1, -0.76, -8, 0.92],
    ['chauHoa', B - 3.9, -0.82, 8, 0.94],
    ['tulip', B + 4.1, -0.82, -6, 0.92],
    ['chauHoa', C - 3.9, -0.82, 10, 0.94],
    ['camTuCau', C + 4.1, -0.82, -10, 0.94],
  ],
  butterflies: [
    ['Vang', A - 2.3, 1.56, -0.92, 0.42, 0.85],
    ['Xanh', B + 2.5, 1.62, -0.96, 0.45, 0.82],
    ['Hong', C - 2.4, 1.58, -0.88, 0.42, 0.82],
  ],
  flocks: [{ model: 'chim', at: [0.0, 5.8, -9.2], r: [5.6, 0.4, 2.0], n: 6, v: 0.85, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Bến sạch bong (Trang 1, khu a, sáng sớm morning)
    {
      zone: 'a',
      light: 'morning',
      title: 'Bến sạch bong',
      camera: { target: [A + 0.05, 1.18, -1.95], yaw: 0, pitch: 5, dist: 6.4, fov: 41 },
      close: { target: [A + 0.05, 0.88, -1.92], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      startActors: {
        bong: { x: A - 1.12, z: -1.86, yaw: 26 },
        com: { x: A - 0.14, z: -1.82, yaw: 12 },
        sao: { x: A - 0.68, y: 1.26, z: -1.78, yaw: 20 },
      },
      setup: [
        ['show', 'thungrac_a'],
        ['turn', 'thungrac_a/nap', [0, 0, 0], 0],
        ['hide', 'giaygoi'],
        ['hide', 'somanhmoi'],
        ['hide', 'vetbanh_a1'],
        ['hide', 'vetbanh_a2'],
      ],
      cham: [
        { goc: 't1.c1', at: 'thungrac_a', d: [0, 0.56, 0], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'vetbanh_a1', d: [0, 0.16, 0], tu: 2, den: 2 },
        { goc: 't1.c3', at: 'com', d: [0, 0.58, 0], tu: 4, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [['pose', 'bong', 'wave', [A - 0.2, 2.4]], ['pose', 'com', 'wave', [A + 0.1, 2.4]]],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.56, 0.88, -1.90], yaw: 3, pitch: 5, dist: 4.5, fov: 41 },
          do: [['pose', 'bong', 'gasp', [A - 0.3, 2.4], true], ['face', 'com', 'bong']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A + 0.18, 0.84, -2.05], yaw: -2, pitch: 6, dist: 5.0, fov: 41 },
          do: [['pose', 'com', 'idle', [A + 0.2, -3.2]], ['pose', 'bong', 'idle', [A + 0.2, -3.2]]],
        },
        {
          goc: 't1.l4',
          do: [['pose', 'com', 'pointAt', 'thungrac_a'], ['face', 'bong', 'com']],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm kiểm tra bến gỗ sạch và thùng rác nhé!',
            doneText: '✨ Bến gỗ sạch bong, chẳng có mẩu rác nào!',
            focus: { target: [A + 0.52, 0.62, -2.18], yaw: 0, pitch: 9, dist: 5.2, fov: 42 },
            targets: [
              {
                at: { at: 'vetbanh_a1', d: [0, 0.08, 0] },
                size: 74,
                do: [['emit', 'sparkle', 'vetbanh_a1', { n: 10, area: [0.22, 0.06, 0.16] }]],
              },
              {
                at: { at: 'thungrac_a', d: [0, 0.28, 0] },
                size: 78,
                do: [
                  ['turn', 'thungrac_a/nap', [-68, 0, 0], 260, [0, 0, 0]],
                  ['delay', 650, ['turn', 'thungrac_a/nap', [0, 0, 0], 260, [-68, 0, 0]]],
                  ['emit', 'sparkle', { at: 'thungrac_a', d: [0, 0.42, 0] }, { n: 10, area: [0.14, 0.10, 0.14] }],
                ],
              },
            ],
            onDone: [
              ['pose', 'com', 'clap', [A + 0.5, 2.4]],
              ['pose', 'bong', 'clap', [A - 0.2, 2.6]],
            ],
          },
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 0.36, 0.98, -1.86], yaw: 2, pitch: 4, dist: 4.7, fov: 41 },
          do: [
            ['turn', 'thungrac_a/nap', [0, 0, 0], 0],
            ['pose', 'sao', 'cheer', [A - 0.2, 2.6], true],
            ['pose', 'com', 'idle', 'sao'],
            ['face', 'bong', 'sao'],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.78, 0.88, -1.86], yaw: 4, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['show', 'somanhmoi'],
            ['hold', 'bong', 'somanhmoi'],
            ['pose', 'bong', 'holdShow', [A - 0.6, 2.6], true],
            ['pose', 'com', 'idle', 'bong'],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.05, 0.92, -1.96], yaw: -2, pitch: 5, dist: 4.8, fov: 41 },
          do: [
            ['hide', 'somanhmoi'],
            ['pose', 'com', 'wave', [A + 0.3, 2.4], true],
            ['delay', 550, ['appear', 'kinhlup', [A + 0.48, 1.12, -2.62], [A, 2.8]]],
            ['delay', 550, ['emit', 'sparkle', [A + 0.48, 1.22, -2.48], { n: 14, area: [0.20, 0.20, 0.12] }]],
          ],
        },
      ],
    },

    // ── Cảnh 2: Vệt bánh xe nhỏ (Trang 2, khu a, ngày day)
    {
      zone: 'a',
      light: 'day',
      title: 'Vệt bánh xe nhỏ',
      camera: { target: [A + 0.18, 1.14, -1.98], yaw: 0, pitch: 6, dist: 6.2, fov: 41 },
      close: { target: [A + 0.25, 0.78, -2.05], yaw: 0, pitch: 8, dist: 4.7, fov: 41 },
      travelMs: 2000,
      startActors: {
        bong: { x: A - 1.12, z: -1.86, yaw: 26 },
        com: { x: A - 0.14, z: -1.82, yaw: 14 },
        sao: { x: A - 0.68, y: 1.26, z: -1.78, yaw: 20 },
        kinhlup: { x: A + 0.48, y: 1.12, z: -2.62, yaw: -16 },
      },
      setup: [
        ['show', 'thungrac_a'],
        ['turn', 'thungrac_a/nap', [0, 0, 0], 0],
        ['show', 'vetbanh_a1'],
        ['show', 'vetbanh_a2'],
        ['hide', 'giaygoi'],
        ['hide', 'somanhmoi'],
      ],
      cham: [
        { goc: 't2.c1', at: 'vetbanh_a1', d: [0, 0.16, 0], tu: 0, den: 0 },
        { goc: 't2.c2', at: 'thungrac_a', d: [0, 0.56, 0], tu: 6, den: 6 },
        { goc: 't2.c3', at: 'bong', d: [0, 0.52, 0], tu: 3, den: 3 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A + 0.18, 0.72, -2.35], yaw: 0, pitch: 10, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'pointAt', 'vetbanh_a1', true],
            ['emit', 'sparkle', 'vetbanh_a1', { n: 10, area: [0.22, 0.05, 0.14] }],
            ['face', 'com', 'vetbanh_a1'],
            ['face', 'bong', 'vetbanh_a1'],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 0.46, 0.88, -2.28], yaw: -3, pitch: 6, dist: 4.6, fov: 41 },
          do: [['pose', 'kinhlup', 'pointAt', 'vetbanh_a2', true], ['face', 'com', 'kinhlup']],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 0.68, 0.74, -1.86], yaw: 2, pitch: 7, dist: 4.7, fov: 41 },
          do: [
            ['show', 'giaygoi'],
            ['size', 'giaygoi', 1, 0],
            ['put', 'giaygoi', [A - 1.12, 0.52, -1.68], [0, 14, 0], 0, 0],
            ['delay', 350, ['put', 'giaygoi', 'giaygoi_a', [10, 48, 8], 900, 0.24]],
            ['emit', 'leaves', [A - 1.1, 0.9, -1.6], { n: 6, area: [0.4, 0.2, 0.2] }],
          ],
        },
        {
          goc: 't2.l4',
          focus: { target: [A - 0.86, 0.78, -1.86], yaw: 4, pitch: 7, dist: 4.6, fov: 41 },
          do: [
            ['put', 'giaygoi', 'giaygoi_a', [10, 48, 8], 0, 0],
            ['pose', 'bong', 'gasp', 'giaygoi', true],
            ['face', 'com', 'giaygoi'],
          ],
        },
        {
          goc: 't2.l5',
          focus: { target: [A + 0.35, 0.80, -1.96], yaw: -2, pitch: 6, dist: 5.0, fov: 41 },
          do: [
            ['hold', 'bong', 'giaygoi'],
            ['walk', 'bong', [A + 1.12, -1.88], 'thungrac_a', 1.45],
            ['delay', 850, ['pose', 'bong', 'holdShow', 'thungrac_a']],
            ['face', 'com', 'thungrac_a'],
          ],
        },
        {
          goc: 't2.l6',
          do: [
            ['show', 'giaygoi'],
            ['size', 'giaygoi', 1, 0],
            ['put', 'giaygoi', [A + 1.38, 0.34, -1.68], [0, 14, 0], 0, 0],
            ['turn', 'thungrac_a/nap', [-78, 0, 0], 260, [0, 0, 0]],
            ['pose', 'com', 'pointAt', 'thungrac_a', true],
          ],
          interactive: {
            type: 'drag',
            hint: '🗑️ Kéo tờ giấy gói bánh bỏ vào thùng rác có nắp nhé!',
            doneText: '✨ Bến gỗ lại sạch bong rồi!',
            focus: { target: [A + 1.44, 0.48, -1.86], yaw: 0, pitch: 11, dist: 2.85, fov: 41 },
            items: [{
              prop: 'giaygoi',
              to: { at: 'thungrac_a', d: [0, 0.36, 0.02] },
              rot: [0, 10, 0],
              size: 82,
              goalSize: 80,
              snap: 52,
              grab: [0, 0.06, 0],
            }],
            onDone: [
              ['size', 'giaygoi', 0.01, 220, 1],
              ['delay', 240, ['hide', 'giaygoi']],
              ['delay', 280, ['turn', 'thungrac_a/nap', [0, 0, 0], 260, [-78, 0, 0]]],
              ['emit', 'sparkle', { at: 'thungrac_a', d: [0, 0.46, 0] }, { n: 14, area: [0.14, 0.10, 0.14] }],
              ['pose', 'bong', 'cheer', [A + 0.6, 2.5]],
              ['pose', 'com', 'clap', [A + 0.6, 2.5]],
            ],
          },
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 1.18, 0.72, -1.96], yaw: -3, pitch: 7, dist: 4.5, fov: 41 },
          do: [
            ['hide', 'giaygoi'],
            ['turn', 'thungrac_a/nap', [0, 0, 0], 340, [-78, 0, 0]],
            ['pose', 'bong', 'clap', [A + 0.8, 2.5]],
            ['pose', 'com', 'wave', [A + 0.8, 2.5]],
          ],
        },
      ],
    },

    // ── Cảnh 3: Robot Bin lặng lẽ (Trang 3, khu b, ngày day)
    {
      zone: 'b',
      light: 'day',
      title: 'Robot Bin lặng lẽ',
      camera: { target: [B + 0.05, 1.14, -2.05], yaw: 0, pitch: 4, dist: 6.7, fov: 41 },
      close: { target: [B + 0.12, 0.90, -1.98], yaw: 0, pitch: 5, dist: 4.9, fov: 41 },
      travelMs: 5200,
      startActors: {
        bong: { x: B - 1.24, z: -1.82, yaw: 24 },
        com: { x: B - 0.24, z: -1.82, yaw: 14 },
        bin: { x: B + 0.88, z: -2.18, yaw: -22 },
        sao: { x: B - 0.78, y: 1.26, z: -1.78, yaw: 20 },
        kinhlup: { x: B + 0.28, y: 1.10, z: -2.72, yaw: -16 },
      },
      setup: [
        ['show', 'vetbanh_b'],
        ['show', 'vochai'],
        ['size', 'vochai', 1, 0],
        ['put', 'vochai', 'vochai_b', [0, 22, 0], 0, 0],
        ['show', 'maugay'],
        ['size', 'maugay', 1, 0],
        ['put', 'maugay', 'maugay_b', [0, -16, 0], 0, 0],
        ['show', 'thungrac_b'],
        ['turn', 'thungrac_b/nap', [0, 0, 0], 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'bin', d: [0, 0.56, 0], tu: 4, den: 4 },
        { goc: 't3.c2', at: 'com', d: [0, 0.58, 0], tu: 2, den: 3 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 5, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [['pose', 'bin', 'idle', 'com'], ['face', 'com', 'bin'], ['face', 'bong', 'bin']],
        },
        {
          goc: 't3.l2',
          do: [['pose', 'bin', 'bendPull', 'vochai']],
          interactive: {
            type: 'tap',
            hint: '🧹 Chạm nhặt vỏ chai và mẩu giấy cùng Robot Bin nhé!',
            doneText: '✨ Sạch bong! Bin bỏ rác gọn vào thùng rồi!',
            focus: { target: [B + 0.85, 0.52, -1.92], yaw: 0, pitch: 11, dist: 3.8, fov: 42 },
            targets: [
              {
                at: { at: 'vochai_b', d: [0, 0.09, 0] },
                size: 74,
                do: [
                  ['turn', 'thungrac_b/nap', [-72, 0, 0], 220, [0, 0, 0]],
                  ['put', 'vochai', { at: 'thungrac_b', d: [0, 0.36, 0] }, [0, 0, 0], 420, 0.24],
                  ['delay', 420, ['size', 'vochai', 0.01, 160, 1]],
                  ['emit', 'sparkle', 'vochai_b', { n: 10, area: [0.14, 0.08, 0.14] }],
                ],
              },
              {
                at: { at: 'maugay_b', d: [0, 0.05, 0] },
                size: 74,
                do: [
                  ['put', 'maugay', { at: 'thungrac_b', d: [0, 0.36, 0] }, [0, 0, 0], 420, 0.24],
                  ['delay', 420, ['size', 'maugay', 0.01, 160, 1]],
                  ['emit', 'sparkle', 'maugay_b', { n: 10, area: [0.14, 0.08, 0.14] }],
                ],
              },
            ],
            onDone: [
              ['delay', 580, ['turn', 'thungrac_b/nap', [0, 0, 0], 240, [-72, 0, 0]]],
              ['delay', 580, ['hide', 'vochai']],
              ['delay', 580, ['hide', 'maugay']],
              ['pose', 'bin', 'cheer', [B + 0.3, 2.5]],
              ['pose', 'com', 'clap', 'bin'],
            ],
          },
        },
        {
          goc: 't3.l3',
          focus: { target: [B + 0.28, 0.88, -1.96], yaw: -2, pitch: 5, dist: 4.8, fov: 41 },
          do: [
            ['hide', 'vochai'],
            ['hide', 'maugay'],
            ['turn', 'thungrac_b/nap', [0, 0, 0], 0],
            ['pose', 'com', 'wave', 'bin', true],
            ['face', 'bin', 'com'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.56, 0.88, -2.08], yaw: -3, pitch: 5, dist: 4.6, fov: 41 },
          do: [['pose', 'bin', 'wave', 'com', true], ['face', 'bong', 'bin']],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.52, 0.88, -1.86], yaw: 3, pitch: 5, dist: 4.7, fov: 41 },
          do: [['pose', 'bong', 'gasp', 'bin', true], ['face', 'com', 'bong']],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 0.34, 0.98, -1.88], yaw: 2, pitch: 4, dist: 4.9, fov: 41 },
          do: [['pose', 'sao', 'pointAt', 'bin', true], ['face', 'com', 'sao']],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.56, 0.88, -2.08], yaw: -3, pitch: 5, dist: 4.6, fov: 41 },
          do: [['pose', 'bin', 'idle', [B + 0.2, 2.5], true], ['face', 'com', 'bin'], ['face', 'bong', 'bin']],
        },
      ],
    },

    // ── Cảnh 4: Cảm ơn Bin! (Trang 4, khu b, nắng chiều golden)
    {
      zone: 'b',
      light: 'golden',
      title: 'Cảm ơn Bin!',
      camera: { target: [B + 0.08, 1.14, -2.05], yaw: 0, pitch: 4, dist: 6.6, fov: 41 },
      close: { target: [B + 0.16, 0.90, -1.98], yaw: 0, pitch: 5, dist: 4.9, fov: 41 },
      travelMs: 2000,
      startActors: {
        bong: { x: B - 1.24, z: -1.82, yaw: 26 },
        com: { x: B - 0.24, z: -1.82, yaw: 14 },
        bin: { x: B + 0.88, z: -2.18, yaw: -22 },
        sao: { x: B - 0.78, y: 1.26, z: -1.78, yaw: 20 },
        kinhlup: { x: B + 0.28, y: 1.10, z: -2.72, yaw: -16 },
      },
      setup: [
        ['show', 'vetbanh_b'],
        ['hide', 'vochai'],
        ['hide', 'maugay'],
        ['show', 'thungrac_b'],
        ['turn', 'thungrac_b/nap', [0, 0, 0], 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'bin', d: [0, 0.56, 0], tu: 6, den: 6 },
        { goc: 't4.c2', at: 'com', d: [0, 0.58, 0], tu: 2, den: 2 },
        { goc: 't4.c3', at: 'bong', d: [0, 0.52, 0], tu: 1, den: 1 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B - 0.18, 0.88, -1.88], yaw: 2, pitch: 5, dist: 4.8, fov: 41 },
          do: [['pose', 'com', 'idle', 'bong', true], ['face', 'bong', 'com']],
        },
        {
          goc: 't4.l2',
          focus: { target: [B - 0.52, 0.88, -1.86], yaw: 3, pitch: 5, dist: 4.8, fov: 41 },
          do: [['pose', 'bong', 'reachTouch', 'com', true], ['face', 'com', 'bong']],
        },
        {
          goc: 't4.l3',
          focus: { target: [B - 0.18, 0.88, -1.88], yaw: 0, pitch: 5, dist: 4.7, fov: 41 },
          do: [['pose', 'com', 'bendPull', [B - 0.2, 2.5], true]],
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 0.18, 0.94, -2.25], yaw: -2, pitch: 5, dist: 4.8, fov: 41 },
          do: [['pose', 'kinhlup', 'wave', 'com', true], ['face', 'com', 'kinhlup']],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 0.34, 0.86, -2.02], yaw: -2, pitch: 5, dist: 4.7, fov: 41 },
          do: [['walk', 'com', [B + 0.02, -1.96], 'bin', 1.25], ['face', 'bin', 'com']],
        },
        {
          goc: 't4.l6',
          do: [['walk', 'com', [B + 0.02, -1.96], 'bin', 1.4], ['pose', 'com', 'wave', 'bin', true]],
          interactive: {
            type: 'swipe',
            hint: '💛 Vuốt nhẹ gửi lời cảm ơn ấm áp tới Robot Bin nhé!',
            doneText: '✨ Đèn của Robot Bin sáng rực lên rồi!',
            at: [B + 0.88, 0.56, -1.96],
            size: 160,
            strokes: 4,
            focus: { target: [B + 0.42, 0.80, -2.02], yaw: -2, pitch: 5, dist: 4.2, fov: 42 },
            each: [
              ['emit', 'hearts', [B + 0.88, 0.88, -1.98], { n: 4, area: [0.22, 0.16, 0.14] }],
              ['emit', 'sparkle', [B + 0.88, 0.74, -1.96], { n: 6, area: [0.24, 0.22, 0.16] }],
            ],
            onDone: [
              ['emit', 'star', [B + 0.88, 0.96, -2.02], { n: 12, area: [0.35, 0.26, 0.22] }],
              ['emit', 'sparkle', [B + 0.88, 0.72, -2.02], { n: 16, area: [0.34, 0.30, 0.20] }],
              ['pose', 'bin', 'cheer', [B + 0.35, 2.5]],
              ['pose', 'com', 'cheer', [B - 0.15, 2.5]],
              ['pose', 'bong', 'clap', 'bin'],
            ],
          },
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.48, 0.88, -2.06], yaw: -2, pitch: 5, dist: 4.7, fov: 41 },
          do: [
            ['walk', 'com', [B + 0.02, -1.96], 'bin', 1.6],
            ['emit', 'star', [B + 0.88, 0.98, -2.04], { n: 10, area: [0.32, 0.24, 0.20] }],
            ['emit', 'sparkle', [B + 0.88, 0.72, -2.02], { ms: 1800, rate: 10, area: [0.32, 0.28, 0.18] }],
            ['pose', 'bin', 'cheer', [B + 0.3, 2.5], true],
            ['pose', 'com', 'clap', 'bin'],
          ],
        },
      ],
    },

    // ── Cảnh 5: Tấm thiệp cảm ơn (Trang 5, khu c, hoàng hôn dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Tấm thiệp cảm ơn',
      camera: { target: [C - 0.02, 1.16, -2.02], yaw: 0, pitch: 5, dist: 6.6, fov: 41 },
      close: { target: [C - 0.18, 0.82, -2.02], yaw: 0, pitch: 6, dist: 5.0, fov: 41 },
      travelMs: 5400,
      startActors: {
        bong: { x: C - 1.98, z: -1.94, yaw: 28 },
        com: { x: C - 0.22, z: -2.76, yaw: 10 },
        bin: { x: C + 0.86, z: -1.96, yaw: -24 },
        sao: { x: C - 0.68, y: 1.32, z: -2.32, yaw: 18 },
        kinhlup: { x: C + 0.28, y: 1.12, z: -2.84, yaw: -16 },
      },
      setup: [
        ['show', 'thiepcam'],
        ['show', 'dan_mattroi'],
        ['put', 'dan_mattroi', 'mat_troi_start', [-14, 0, 0], 0, 0],
        ['show', 'dan_bensach'],
        ['put', 'dan_bensach', 'ben_sach_start', [-14, 0, 0], 0, 0],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'thiepcam', d: [-0.20, 0.26, 0.04], tu: 1, den: 1 },
        { goc: 't5.c2', at: 'bin', d: [0, 0.56, 0], tu: 2, den: 2 },
        { goc: 't5.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 3, den: 3 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'bong', 'pointAt', 'thiepcam', true], ['face', 'bin', 'thiepcam']],
          interactive: {
            type: 'drag',
            hint: '🎨 Kéo 2 hình dán lên thiệp!',
            doneText: '💌 Tấm thiệp cảm ơn xinh quá!',
            focus: { target: [C - 0.58, 0.64, -1.96], yaw: 0, pitch: 4, dist: 2.35, fov: 44 },
            items: [
              {
                prop: 'dan_mattroi',
                to: { at: 'thiep_spot', d: [-0.044, 0.070, 0.014] },
                rot: [-14, 0, 0],
                size: 56,
                goalSize: 52,
                snap: 42,
                grab: [0, 0.05, 0],
              },
              {
                prop: 'dan_bensach',
                to: { at: 'thiep_spot', d: [0.036, 0.026, 0.022] },
                rot: [-14, 0, 0],
                size: 56,
                goalSize: 52,
                snap: 42,
                grab: [0, 0.04, 0],
              },
            ],
            onDone: [
              ['emit', 'sparkle', { at: 'thiep_spot', d: [0, 0.12, 0.04] }, { n: 16, area: [0.16, 0.12, 0.08] }],
              ['pose', 'bong', 'cheer', [C - 0.6, 2.6]],
              ['pose', 'bin', 'cheer', [C + 0.2, 2.6]],
            ],
          },
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.04, 0.84, -1.98], yaw: -2, pitch: 6, dist: 4.9, fov: 41 },
          do: [
            ['put', 'dan_mattroi', { at: 'thiep_spot', d: [-0.044, 0.070, 0.014] }, [-14, 0, 0], 0, 0],
            ['put', 'dan_bensach', { at: 'thiep_spot', d: [0.036, 0.026, 0.022] }, [-14, 0, 0], 0, 0],
            ['emit', 'hearts', [C + 0.86, 0.92, -1.94], { n: 6, area: [0.22, 0.16, 0.14] }],
            ['pose', 'bin', 'cheer', [C + 0.25, 2.6], true],
            ['face', 'bong', 'bin'],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.28, 0.86, -2.35], yaw: 2, pitch: 5, dist: 4.8, fov: 41 },
          do: [['pose', 'com', 'wave', [C - 0.2, 2.6], true], ['face', 'bin', 'com']],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 0.16, 0.96, -2.42], yaw: -2, pitch: 5, dist: 5.0, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', [C, 2.6], true], ['pose', 'com', 'clap', 'kinhlup']],
        },
        {
          goc: 't5.l5',
          focus: { target: [C - 0.98, 0.86, -1.98], yaw: 3, pitch: 5, dist: 5.0, fov: 41 },
          do: [['pose', 'bong', 'wave', [C - 0.6, 2.6], true], ['face', 'com', 'bong']],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 2.38, 0.68, -1.90], yaw: 18, pitch: 22, dist: 1.52, fov: 40 },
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
          focus: { target: [C + 1.02, 1.12, -1.65], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -4.4], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'bin', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.12, 0.96, -2.02], yaw: 0, pitch: 5, dist: 5.5, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C - 0.3, 3]],
            ['pose', 'bong', 'cheer', [C - 0.8, 3]],
            ['pose', 'bin', 'cheer', [C + 0.3, 3]],
            ['pose', 'sao', 'cheer', [C - 0.3, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.12, 0.96, -2.02], yaw: 0, pitch: 5, dist: 5.0, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C - 0.3, 3]],
            ['pose', 'bong', 'cheer', [C - 0.8, 3]],
            ['pose', 'bin', 'cheer', [C + 0.3, 3]],
            ['pose', 'sao', 'cheer', [C - 0.3, 3]],
            ['pose', 'kinhlup', 'cheer', [C, 3]],
            ['emit', 'confetti', [C - 0.12, 2.1, -1.6], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
