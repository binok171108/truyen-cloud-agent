// Chương 4 · Lạc Đường Trong Siêu Thị.
// Ba khu liền mạch: a quầy sữa pastel & đồ chơi (x -12) · b quầy thu ngân xanh ngọc & bảng số (x 0) · c lối ra siêu thị & chậu cây lớn (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 4,
  id: 'thamtu-ch04',
  v: 1,
  icon: '🛒',
  lesson: 'Bị lạc thì đứng yên, nhờ cô thu ngân mặc đồng phục, không ra bãi xe và nhớ học thuộc số điện thoại ba mẹ nhé!',
  cast: ['me', 'ngo', 'nhanvien'],
  props: {
    bongkhunglong: { zone: 'a', at: [A + 0.72, 1.12, -1.48], rot: [0, -14, 0] },
    giosua: { zone: 'a', at: [A - 1.85, 0.56, -1.23], hold: { socket: 'FRONT', offset: [0, 0.03, 0.22] } },
    khaybong: { zone: 'a', at: 'khaybongspot', rot: [0, -10, 0] },
    dienthoai: { zone: 'b', at: 'dienthoaispot', rot: [0, -16, 0] },
    bangso: { zone: 'b', at: 'bangsospot', rot: [0, 0, 0] },
    theso0: { zone: 'b', at: 'so0_home', rot: [-18, 0, 0] },
    theso9: { zone: 'b', at: 'so9_home', rot: [-18, 0, 0] },
    theso5: { zone: 'b', at: 'so5_home', rot: [-18, 0, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['chauHoa', A - 3.65, -0.78, 12, 0.96],
    ['tulip', A + 3.65, -0.82, -10, 0.94],
    ['camTuCau', B - 3.65, -0.80, 14, 0.92],
    ['chauHoa', B + 3.65, -0.78, -12, 0.96],
    ['tulip', C - 3.60, -0.78, 10, 0.95],
    ['camTuCau', C + 3.60, -0.82, -10, 0.94],
  ],
  butterflies: [
    ['Hong', A - 5.2, 1.55, -0.85, 0.45, 0.85],
    ['Vang', C + 4.8, 1.58, -0.95, 0.48, 0.82],
  ],
  flocks: [{ model: 'chim', at: [1.5, 6.2, -10], r: [5.5, 0.4, 2.2], n: 5, v: 0.8, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Bóng bay khủng long (Trang 1, khu a — quầy sữa pastel)
    {
      zone: 'a',
      light: 'day',
      title: 'Bóng bay khủng long',
      camera: { target: [A - 0.18, 1.24, -1.30], yaw: 0, pitch: 4, dist: 6.4, fov: 42 },
      close: { target: [A - 0.82, 0.82, -1.24], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      startActors: {
        me: { x: A - 1.85, z: -1.42, yaw: 24 },
        com: { x: A - 0.92, z: -1.25, yaw: 16 },
        ngo: { x: A - 0.12, z: -1.18, yaw: -16 },
        sao: { x: A - 2.42, y: 1.34, z: -0.76, yaw: 24 },
      },
      setup: [
        ['show', 'bongkhunglong'],
        ['put', 'bongkhunglong', [A + 0.72, 1.12, -1.48], [0, -14, 0], 0, 0],
        ['show', 'giosua'],
        ['hold', 'me', 'giosua'],
      ],
      cham: [
        { goc: 't1.c1', at: 'bongkhunglong', d: [0, 0.42, 0], tu: 2, den: 4 },
        { goc: 't1.c2', at: 'me', d: [0, 0.62, 0], tu: 0, den: 1 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.20, 0], tu: 5, pose: 'wave' },
      ],
      beats: [
        { goc: 't1.l1', do: [['pose', 'com', 'idle', [A - 0.6, 2.5]], ['pose', 'ngo', 'cheer', 'com']] },
        {
          goc: 't1.l2',
          focus: { target: [A - 1.26, 0.80, -1.32], yaw: 4, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'me', 'holdShow', 'com', true], ['face', 'com', 'me'], ['face', 'ngo', 'me']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.18, 0.84, -1.32], yaw: -4, pitch: 5, dist: 4.1, fov: 41 },
          do: [['pose', 'ngo', 'pointAt', 'bongkhunglong', true], ['face', 'com', 'bongkhunglong']],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.85, 1.06, -1.48], yaw: -6, pitch: 4, dist: 3.8, fov: 41 },
          do: [
            ['put', 'bongkhunglong', [A + 1.62, 1.08, -1.50], [0, -22, 0], 1800, 0.14],
            ['emit', 'sparkle', 'bongkhunglong', { n: 10, area: [0.18, 0.18, 0.12] }],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.72, 0.86, -1.30], yaw: -4, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['walk', 'ngo', [A + 1.26, -1.26], 'bongkhunglong', 1.65],
            ['delay', 250, ['walk', 'com', [A + 0.44, -1.26], 'ngo', 1.6]],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.78, 0.82, -1.26], yaw: 2, pitch: 6, dist: 3.7, fov: 41 },
          do: [['pose', 'com', 'wave', 'ngo', true], ['face', 'ngo', 'com']],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.25, 0.96, -1.16], yaw: 4, pitch: 5, dist: 4.0, fov: 41 },
          do: [['fly', 'sao', [A - 0.18, 1.38, -0.70], 'com', 1.6], ['pose', 'sao', 'gasp', 'com', true]],
        },
      ],
    },

    // ── Cảnh 2: Mẹ đâu rồi? (Trang 2, khu a — quầy đồ chơi & khay bóng khủng long)
    {
      zone: 'a',
      light: 'day',
      title: 'Mẹ đâu rồi?',
      camera: { target: [A + 0.82, 1.18, -1.36], yaw: 0, pitch: 4, dist: 5.9, fov: 41 },
      close: { target: [A + 0.92, 0.82, -1.26], yaw: 0, pitch: 6, dist: 3.9, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: A + 0.42, z: -1.25, yaw: 20 },
        ngo: { x: A + 1.34, z: -1.22, yaw: -16 },
        sao: { x: A - 0.56, y: 1.48, z: -0.74, yaw: 24 },
      },
      setup: [
        ['show', 'bongkhunglong'],
        ['put', 'bongkhunglong', [A + 1.72, 0.64, -1.16], [0, -18, 0], 0, 0],
        ['show', 'khaybong'],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 4 },
        { goc: 't2.c2', at: 'bongkhunglong', d: [0, 0.46, 0], tu: 0 },
        { goc: 't2.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't2.l1',
          do: [['pose', 'ngo', 'cheer', 'bongkhunglong'], ['pose', 'com', 'clap', 'ngo']],
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 1.02, 0.80, -1.24], yaw: 4, pitch: 6, dist: 3.6, fov: 41 },
          do: [['pose', 'ngo', 'gasp', [A - 1.2, 1.0], true], ['face', 'com', [A - 1.5, 1.0]]],
        },
        {
          goc: 't2.l3',
          focus: { target: [A + 0.56, 1.24, -1.62], yaw: 0, pitch: 4, dist: 5.8, fov: 42 },
          do: [['face', 'com', [A - 0.9, -2.5]], ['face', 'ngo', [A + 2.4, -1.8]]],
        },
        {
          goc: 't2.l4',
          focus: { target: [A + 1.08, 0.78, -1.22], yaw: -4, pitch: 6, dist: 3.6, fov: 41 },
          do: [['pose', 'ngo', 'gasp', 'com', true], ['face', 'com', 'ngo']],
        },
        {
          goc: 't2.l5',
          focus: { target: [A + 0.88, 0.96, -1.56], yaw: 0, pitch: 5, dist: 3.85, fov: 41 },
          do: [
            ['appear', 'kinhlup', [A + 0.92, 1.38, -2.08], 'ngo'],
            ['emit', 'sparkle', [A + 0.92, 1.52, -2.02], { n: 14, area: [0.22, 0.22, 0.12] }],
            ['pose', 'kinhlup', 'wave', 'ngo'],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l6',
          do: [
            ['fly', 'sao', [A - 2.65, 1.52, -0.78], 'com', 1.4],
            ['fly', 'kinhlup', [A + 0.98, 1.44, -2.08], 'com', 1.4],
            ['pose', 'com', 'inspectGlasses', 'kinhlup'],
            ['pose', 'ngo', 'idle', 'com'],
          ],
          interactive: {
            type: 'tap',
            hint: '👀 Chạm 3 hướng để đứng yên nhìn quanh tìm mẹ nhé!',
            doneText: '✅ Hai bạn đã đứng yên và quan sát rất kỹ!',
            focus: { target: [A + 0.42, 1.12, -1.68], yaw: 0, pitch: 5, dist: 5.5, fov: 42 },
            targets: [
              {
                at: 'nhin_trai',
                size: 76,
                do: [
                  ['face', 'com', 'nhin_trai'],
                  ['face', 'ngo', 'nhin_trai'],
                  ['fly', 'kinhlup', [A - 0.85, 1.40, -2.18], 'nhin_trai', 2.0],
                  ['emit', 'sparkle', 'nhin_trai', { n: 10, area: [0.16, 0.16, 0.1] }],
                ],
              },
              {
                at: 'nhin_giua',
                size: 76,
                do: [
                  ['face', 'com', 'nhin_giua'],
                  ['face', 'ngo', 'nhin_giua'],
                  ['fly', 'kinhlup', [A + 0.05, 1.42, -2.25], 'nhin_giua', 2.0],
                  ['emit', 'sparkle', 'nhin_giua', { n: 10, area: [0.16, 0.16, 0.1] }],
                ],
              },
              {
                at: 'nhin_phai',
                size: 76,
                do: [
                  ['face', 'com', 'nhin_phai'],
                  ['face', 'ngo', 'nhin_phai'],
                  ['fly', 'kinhlup', [A + 1.55, 1.38, -2.05], 'nhin_phai', 2.0],
                  ['emit', 'sparkle', 'nhin_phai', { n: 10, area: [0.16, 0.16, 0.1] }],
                ],
              },
            ],
            onDone: [
              ['fly', 'kinhlup', [A + 0.92, 1.38, -2.08], 'com', 2.0],
              ['pose', 'com', 'cheer', 'kinhlup'],
              ['pose', 'ngo', 'clap', 'com'],
            ],
          },
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 0.72, 0.92, -1.16], yaw: 2, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['fly', 'kinhlup', [A + 0.92, 1.38, -2.08], 'com', 1.8],
            ['fly', 'sao', [A - 0.12, 1.38, -0.70], 'com', 1.5],
            ['pose', 'sao', 'cheer', 'com', true],
            ['pose', 'com', 'idle', 'ngo'],
            ['face', 'ngo', 'com'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Quầy thu ngân (Trang 3, khu b — quầy thu ngân xanh ngọc)
    {
      zone: 'b',
      light: 'day',
      title: 'Quầy thu ngân',
      camera: { target: [B - 0.12, 1.24, -1.52], yaw: 0, pitch: 4, dist: 6.4, fov: 42 },
      close: { target: [B - 0.28, 0.92, -1.48], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      travelMs: 5300,
      startActors: {
        com: { x: B - 1.58, z: -0.92, yaw: 34 },
        ngo: { x: B - 0.78, z: -0.95, yaw: 28 },
        nhanvien: { x: B + 0.55, z: -2.52, yaw: -12 },
        sao: { x: B - 1.25, y: 1.48, z: -0.58, yaw: 26 },
        kinhlup: { x: B - 0.92, y: 1.24, z: -2.02, yaw: 22 },
      },
      setup: [
        ['show', 'bongkhunglong'],
        ['put', 'bongkhunglong', [B - 0.44, 0.62, -1.00], [0, -14, 0], 0, 0],
        ['show', 'dienthoai'],
        ['show', 'bangso'],
        ['show', 'theso0'],
        ['show', 'theso9'],
        ['show', 'theso5'],
        ['put', 'theso0', 'so0_home', [-18, 0, 0], 0, 0],
        ['put', 'theso9', 'so9_home', [-18, 0, 0], 0, 0],
        ['put', 'theso5', 'so5_home', [-18, 0, 0], 0, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'chon_co', d: [0, 0.85, 0], tu: 2 },
        { goc: 't3.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 0 },
        { goc: 't3.c3', at: 'ngo', d: [0, 0.46, 0], tu: 0 },
      ],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'idle', 'ngo'], ['pose', 'ngo', 'idle', 'com']] },
        {
          goc: 't3.l2',
          focus: { target: [B - 0.96, 0.88, -1.25], yaw: 4, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'com', 'pointAt', 'kinhlup', true], ['face', 'kinhlup', 'com']],
        },
        {
          goc: 't3.l3',
          focus: { target: [B + 0.08, 1.08, -1.85], yaw: -4, pitch: 5, dist: 4.8, fov: 41 },
          do: [['fly', 'kinhlup', [B - 0.82, 1.26, -2.02], 'nhanvien', 1.8], ['pose', 'kinhlup', 'pointAt', 'nhanvien', true], ['face', 'com', 'nhanvien']],
        },
        {
          goc: 't3.l4',
          do: [['pose', 'kinhlup', 'pointAt', 'chon_co', true]],
          interactive: {
            type: 'tap',
            hint: '👩‍💼 Chạm chọn cô thu ngân mặc áo đồng phục sau quầy nhé!',
            doneText: '✅ Đúng rồi! Cô thu ngân mặc đồng phục đứng sau quầy!',
            focus: { target: [B - 0.52, 1.12, -2.02], yaw: 0, pitch: 5, dist: 5.4, fov: 42 },
            targets: [
              {
                at: 'chon_co',
                size: 86,
                do: [
                  ['emit', 'sparkle', 'chon_co', { n: 16, area: [0.22, 0.24, 0.14] }],
                  ['pose', 'nhanvien', 'wave', 'com'],
                  ['pose', 'com', 'cheer', 'nhanvien'],
                ],
              },
              {
                at: 'chon_sai_ke',
                size: 76,
                sai: true,
                do: [
                  ['pose', 'kinhlup', 'pointAt', 'chon_co'],
                  ['emit', 'sparkle', 'chon_co', { n: 8, area: [0.16, 0.18, 0.10] }],
                ],
              },
            ],
            onDone: [
              ['pose', 'nhanvien', 'wave', 'com'],
              ['pose', 'ngo', 'clap', 'nhanvien'],
            ],
          },
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.92, 0.84, -1.10], yaw: -4, pitch: 5, dist: 3.7, fov: 41 },
          do: [['pose', 'ngo', 'pointAt', [B + 3.8, 0.9, -1.0], true], ['face', 'com', 'ngo']],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 0.92, 0.86, -1.16], yaw: 2, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'com', 'pointAt', 'nhanvien', true], ['face', 'ngo', 'com']],
        },
        {
          goc: 't3.l7',
          focus: { target: [B - 0.45, 1.06, -1.16], yaw: 0, pitch: 5, dist: 4.3, fov: 41 },
          do: [['fly', 'sao', [B - 0.72, 1.44, -0.58], 'nhanvien', 1.5], ['pose', 'sao', 'pointAt', 'nhanvien', true]],
        },
      ],
    },

    // ── Cảnh 4: Nhờ cô thu ngân (Trang 4, khu b — trước quầy thu ngân & bảng số)
    {
      zone: 'b',
      light: 'day',
      title: 'Nhờ cô thu ngân',
      camera: { target: [B + 0.16, 1.16, -1.62], yaw: 0, pitch: 4, dist: 5.8, fov: 41 },
      close: { target: [B + 0.08, 0.96, -1.62], yaw: 0, pitch: 5, dist: 4.2, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: B - 0.36, z: -0.98, yaw: 44 },
        ngo: { x: B - 1.18, z: -0.96, yaw: 38 },
        nhanvien: { x: B + 0.55, z: -2.52, yaw: -16 },
        sao: { x: B - 0.85, y: 1.44, z: -0.58, yaw: 28 },
        kinhlup: { x: B + 2.18, y: 1.38, z: -2.18, yaw: -28 },
      },
      setup: [
        ['show', 'bongkhunglong'],
        ['put', 'bongkhunglong', [B - 0.82, 0.62, -1.00], [0, -14, 0], 0, 0],
        ['show', 'dienthoai'],
        ['show', 'bangso'],
        ['show', 'theso0'],
        ['show', 'theso9'],
        ['show', 'theso5'],
        ['put', 'theso0', 'so0_home', [-18, 0, 0], 0, 0],
        ['put', 'theso9', 'so9_home', [-18, 0, 0], 0, 0],
        ['put', 'theso5', 'so5_home', [-18, 0, 0], 0, 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'dienthoai', d: [0, 0.24, 0], tu: 5 },
        { goc: 't4.c2', at: 'nhanvien', d: [0, 0.68, 0], tu: 0 },
        { goc: 't4.c3', at: 'sao', d: [0, 0.30, 0], tu: 4, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [['pose', 'com', 'wave', 'nhanvien', true], ['face', 'nhanvien', 'com']],
        },
        {
          goc: 't4.l2',
          focus: { target: [B + 0.52, 1.12, -2.06], yaw: -3, pitch: 4, dist: 3.9, fov: 41 },
          do: [['pose', 'nhanvien', 'wave', 'com', true]],
        },
        {
          goc: 't4.l3',
          focus: { target: [B + 0.52, 1.12, -2.06], yaw: 2, pitch: 4, dist: 3.85, fov: 41 },
          do: [['pose', 'nhanvien', 'pointAt', 'bangso', true]],
        },
        {
          goc: 't4.l4',
          focus: { target: [B - 0.88, 0.82, -1.04], yaw: 4, pitch: 6, dist: 3.6, fov: 41 },
          do: [['pose', 'ngo', 'bendPull', 'nhanvien', true]],
        },
        {
          goc: 't4.l5',
          do: [['pose', 'com', 'pointAt', 'bangso', true]],
          interactive: {
            type: 'drag',
            hint: '📞 Kéo 3 thẻ số giả định 0 · 9 · 5 lên bảng số cho cô gọi mẹ nhé!',
            doneText: '✨ Cốm đọc và xếp đủ số điện thoại giả định rồi!',
            focus: { target: [B + 1.04, 0.86, -1.70], yaw: 0, pitch: 25, dist: 1.72, fov: 40 },
            items: [
              { prop: 'theso0', to: 'so0_goal', rot: [-18, 0, 0], size: 74, goalSize: 66, snap: 32, grab: [0, 0.07, 0] },
              { prop: 'theso9', to: 'so9_goal', rot: [-18, 0, 0], size: 74, goalSize: 66, snap: 32, grab: [0, 0.07, 0] },
              { prop: 'theso5', to: 'so5_goal', rot: [-18, 0, 0], size: 74, goalSize: 66, snap: 32, grab: [0, 0.07, 0] },
            ],
            onDone: [
              ['emit', 'sparkle', 'bangso', { n: 16, area: [0.30, 0.14, 0.08] }],
              ['emit', 'sparkle', 'dienthoai', { n: 10, area: [0.10, 0.10, 0.08] }],
              ['pose', 'nhanvien', 'clap', 'com'],
              ['pose', 'com', 'cheer', 'nhanvien'],
            ],
          },
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.48, 1.08, -1.96], yaw: -2, pitch: 5, dist: 3.8, fov: 41 },
          do: [
            ['put', 'theso0', 'so0_goal', [-18, 0, 0], 0, 0],
            ['put', 'theso9', 'so9_goal', [-18, 0, 0], 0, 0],
            ['put', 'theso5', 'so5_goal', [-18, 0, 0], 0, 0],
            ['pose', 'nhanvien', 'pointAt', 'dienthoai', true],
            ['emit', 'sparkle', 'dienthoai', { n: 12, area: [0.10, 0.12, 0.08] }],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B - 0.56, 0.84, -1.04], yaw: 2, pitch: 5, dist: 3.8, fov: 41 },
          do: [['pose', 'com', 'wave', 'nhanvien', true], ['pose', 'ngo', 'wave', 'nhanvien']],
        },
        {
          goc: 't4.l8',
          focus: { target: [B + 0.38, 1.06, -1.25], yaw: 0, pitch: 4, dist: 5.2, fov: 41 },
          do: [
            ['enter', 'me', [B + 2.15, -0.82], 'com'],
            ['delay', 650, ['pose', 'me', 'wave', 'com']],
            ['pose', 'com', 'cheer', 'me'],
            ['pose', 'ngo', 'cheer', 'me'],
          ],
        },
      ],
    },

    // ── Cảnh 5: Tìm thấy mẹ (Trang 5, khu c — lối ra siêu thị & chậu cây lớn, nắng chiều vàng)
    {
      zone: 'c',
      light: 'golden',
      title: 'Tìm thấy mẹ',
      camera: { target: [C + 0.12, 1.24, -1.35], yaw: 0, pitch: 4, dist: 6.4, fov: 42 },
      close: { target: [C - 0.25, 0.90, -1.16], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      travelMs: 5300,
      startActors: {
        me: { x: C - 1.28, z: -1.16, yaw: 28 },
        com: { x: C - 0.42, z: -1.06, yaw: -16 },
        ngo: { x: C + 0.42, z: -1.08, yaw: -24 },
        sao: { x: C - 0.92, y: 1.48, z: -0.58, yaw: 18 },
        kinhlup: { x: C + 0.95, y: 1.38, z: -2.18, yaw: -22 },
      },
      setup: [
        ['show', 'bongkhunglong'],
        ['put', 'bongkhunglong', [C + 0.78, 0.64, -1.08], [0, -18, 0], 0, 0],
        ['show', 'giosua'],
        ['hold', 'me', 'giosua'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'bongkhunglong', d: [0, 0.46, 0], tu: 0 },
        { goc: 't5.c2', at: 'me', d: [0, 0.70, 0], tu: 0 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 3, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'me', 'holdShow', 'com', true], ['pose', 'com', 'cheer', 'me'], ['pose', 'ngo', 'cheer', 'me']],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.75, 0.84, -1.16], yaw: 4, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'com', 'bendPull', 'me', true], ['delay', 1000, ['pose', 'com', 'idle', 'me', true]]],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.85, 0.90, -1.16], yaw: 5, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'me', 'pointAt', 'com', true]],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 0.35, 0.84, -1.10], yaw: -4, pitch: 6, dist: 3.6, fov: 41 },
          do: [['pose', 'ngo', 'cheer', 'me', true]],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.48, 1.04, -1.60], yaw: -4, pitch: 5, dist: 4.1, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', 'com', true], ['pose', 'com', 'clap', 'kinhlup']],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.56, 0.68, -1.62], yaw: -4, pitch: 24, dist: 1.52, fov: 40 },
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
          focus: { target: [C + 1.42, 1.32, -1.45], yaw: 0, pitch: 3, dist: 4.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.1, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'me', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'ngo', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ nào!',
          focus: { target: [C + 0.08, 1.02, -1.2], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
          do: [['hide', 'trangbay'], ['pose', 'com', 'cheer', [C, 3]], ['pose', 'me', 'wave', [C - 0.5, 3]], ['pose', 'ngo', 'cheer', [C + 0.5, 3]]],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.12, 1.00, -1.2], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C, 3]],
            ['pose', 'me', 'cheer', [C - 0.4, 3]],
            ['pose', 'ngo', 'cheer', [C + 0.4, 3]],
            ['pose', 'sao', 'cheer', [C - 0.2, 3]],
            ['pose', 'kinhlup', 'cheer', [C + 0.6, 3]],
            ['emit', 'confetti', [C + 0.12, 2.0, -0.7], { n: 28, area: [1.0, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
