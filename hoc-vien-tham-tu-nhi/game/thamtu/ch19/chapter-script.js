// Chương 19 · Khi Bé Bị Điểm Kém (Vụ án Bài Kiểm Tra).
// Ba khu liền mạch:
//   a: Sườn núi chiều mát, cỏ xanh, tảng đá lớn có góc giấy thò ra (x -12)
//   b: Chiếu gỗ soi bài cùng Kính Lúp, giá bảng bài kiểm tra Toán lớn (x 0)
//   c: Hiên nhà Tí có giàn hoa giấy & bàn Sổ Thám Tử lúc hoàng hôn (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 19,
  id: 'thamtu-ch19',
  v: 1,
  icon: '📝',
  lesson: 'Điểm kém chỉ cho mình chỗ cần học thêm — dũng cảm nói thật với ba mẹ để cùng ôn nhé!',
  cast: ['ti'],
  props: {
    baikiemtra: { zone: 'a', at: 'paper_hide', rot: [-56, -14, 8], hold: { socket: 'FRONT', offset: [0, 0.06, 0.21] } },
    cap_ti: { zone: 'a', at: 'cap_ti', rot: [0, 22, 0] },
    loi1: { zone: 'b', model: 'vong_soi', at: 'loi1', rot: [0, 0, 0], hidden: true },
    loi2: { zone: 'b', model: 'vong_soi', at: 'loi2', rot: [0, 0, 0], hidden: true },
    loi3: { zone: 'b', model: 'vong_soi', at: 'loi3', rot: [0, 0, 0], hidden: true },
    hopbut: { zone: 'b', at: 'hopbutspot', rot: [0, 14, 0] },
    bando_hoc: { zone: 'b', at: 'bandospot', rot: [0, -18, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -12, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.65, -0.78, 10, 0.94],
    ['tulip', A + 3.85, -0.78, -6, 0.92],
    ['chauHoa', B - 3.65, -0.82, 8, 0.94],
    ['camTuCau', B + 3.75, -0.82, -10, 0.94],
    ['tulip', C - 3.75, -0.82, 10, 0.94],
    ['chauHoa', C + 3.85, -0.82, -8, 0.94],
  ],
  butterflies: [
    ['Vang', A - 2.1, 1.56, -0.92, 0.42, 0.85],
    ['Hong', B + 2.3, 1.62, -0.88, 0.44, 0.82],
    ['Xanh', C - 2.1, 1.60, -0.85, 0.42, 0.82],
  ],
  flocks: [{ model: 'chim', at: [-1.5, 5.8, -10.0], r: [5.5, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Chiều trên Ngọn núi (Trang 1, khu a, golden)
    {
      zone: 'a',
      light: 'golden',
      title: 'Chiều trên Ngọn núi',
      camera: { target: [A + 0.06, 1.12, -1.58], yaw: 0, pitch: 4, dist: 6.4, fov: 41 },
      close: { target: [A + 0.02, 0.82, -1.28], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
      startActors: {
        ti: { x: A - 0.86, z: -1.16, yaw: 24 },
        com: { x: A + 1.02, z: -0.98, yaw: -32 },
        sao: { x: A - 0.16, y: 1.36, z: -0.68, yaw: 12 },
      },
      setup: [
        ['show', 'baikiemtra'],
        ['put', 'baikiemtra', 'paper_hide', [-56, -14, 8], 0, 0],
        ['size', 'baikiemtra', 1, 0],
        ['show', 'cap_ti'],
      ],
      cham: [
        { goc: 't1.c1', at: 'paper_hide', d: [0, 0.16, 0.08], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'ti', d: [0, 0.48, 0], tu: 2, den: 2 },
        { goc: 't1.c3', at: 'com', d: [0, 0.54, 0], tu: 4, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [['pose', 'com', 'wave', [A + 0.2, 2.4]], ['pose', 'sao', 'cheer', [A, 2.4]], ['pose', 'ti', 'idle', [A - 0.4, 2.2]]],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.28, 0.94, -1.12], yaw: 3, pitch: 5, dist: 4.6, fov: 41 },
          do: [['pose', 'sao', 'pointAt', 'ti', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.48, 0.82, -1.18], yaw: 3, pitch: 6, dist: 4.0, fov: 41 },
          do: [['pose', 'ti', 'idle', [A - 0.65, 2.2], true], ['face', 'com', 'ti']],
        },
        {
          goc: 't1.l4',
          do: [
            ['appear', 'kinhlup', [A + 0.54, 1.18, -1.32], 'paper_hide'],
            ['emit', 'sparkle', [A + 0.54, 1.24, -1.22], { n: 12, area: [0.16, 0.16, 0.10] }],
            ['pose', 'kinhlup', 'pointAt', 'paper_hide', true],
            ['face', 'com', 'paper_hide'],
          ],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm soi góc giấy thò ra dưới tảng đá nhé!',
            doneText: '📄 Tìm thấy một tờ giấy dưới tảng đá rồi!',
            focus: { target: [A - 0.04, 0.48, -1.58], yaw: 0, pitch: 9, dist: 2.65, fov: 41 },
            targets: [
              {
                at: { at: 'paper_hide', d: [0, 0.08, 0.04] },
                size: 86,
                do: [
                  ['fly', 'kinhlup', [A + 0.38, 1.14, -1.42], 'paper_hide', 2.0],
                  ['emit', 'sparkle', 'paper_hide', { n: 16, area: [0.16, 0.12, 0.12] }],
                  ['put', 'baikiemtra', { at: 'paper_hide', d: [0.06, 0.08, 0.14] }, [-46, -12, 6], 420, 0.06],
                ],
              },
            ],
            onDone: [
              ['pose', 'com', 'gasp', 'paper_hide'],
              ['pose', 'sao', 'cheer', 'paper_hide'],
            ],
          },
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.08, 0.84, -1.20], yaw: -1, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['put', 'baikiemtra', { at: 'paper_hide', d: [0.06, 0.08, 0.14] }, [-46, -12, 6], 0, 0],
            ['walk', 'com', [A + 0.44, -1.04], 'ti', 1.5],
            ['pose', 'com', 'reachTouch', 'ti'],
            ['face', 'ti', 'com'],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.32, 0.80, -1.18], yaw: 2, pitch: 5, dist: 4.2, fov: 41 },
          do: [['pose', 'ti', 'idle', [A - 0.7, 2.2], true], ['face', 'com', 'ti']],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.04, 0.98, -1.26], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'sao', 'cheer', [A, 2.5], true], ['pose', 'kinhlup', 'wave', 'paper_hide']],
        },
      ],
    },

    // ── Cảnh 2: Tờ giấy dưới tảng đá (Trang 2, khu a, golden)
    {
      zone: 'a',
      light: 'golden',
      title: 'Tờ giấy dưới tảng đá',
      camera: { target: [A + 0.06, 1.10, -1.52], yaw: 0, pitch: 4, dist: 6.3, fov: 41 },
      close: { target: [A + 0.02, 0.82, -1.22], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
      travelMs: 2000,
      startActors: {
        ti: { x: A - 0.86, z: -1.16, yaw: 24 },
        com: { x: A + 0.44, z: -1.04, yaw: -26 },
        sao: { x: A - 0.16, y: 1.36, z: -0.68, yaw: 14 },
        kinhlup: { x: A + 0.56, y: 1.18, z: -1.42, yaw: -22 },
      },
      setup: [
        ['show', 'baikiemtra'],
        ['put', 'baikiemtra', { at: 'paper_hide', d: [0.06, 0.08, 0.14] }, [-46, -12, 6], 0, 0],
        ['size', 'baikiemtra', 1, 0],
        ['show', 'cap_ti'],
      ],
      cham: [
        { goc: 't2.c1', at: 'ti', d: [0, 0.48, 0], tu: 1, den: 2 },
        { goc: 't2.c2', at: 'ti', d: [0, 0.48, 0], tu: 3, den: 4 },
        { goc: 't2.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't2.l1',
          do: [['pose', 'ti', 'bendPull', 'paper_hide'], ['face', 'com', 'paper_hide']],
          interactive: {
            type: 'drag',
            hint: '📄 Kéo tờ bài kiểm tra ra khỏi tảng đá đưa Tí nhé!',
            doneText: '📝 Tí đã cầm lấy tờ bài kiểm tra Toán rồi!',
            focus: { target: [A - 0.22, 0.62, -1.32], yaw: 0, pitch: 9, dist: 3.35, fov: 41 },
            items: [{
              prop: 'baikiemtra',
              to: 'paper_ti',
              rot: [0, 18, 0],
              size: 88,
              goalSize: 78,
              snap: 52,
              grab: [0, 0.08, 0],
            }],
            onDone: [
              ['emit', 'sparkle', 'paper_ti', { n: 12, area: [0.14, 0.12, 0.08] }],
              ['hold', 'ti', 'baikiemtra'],
              ['pose', 'ti', 'holdShow', [A - 0.3, 2.5]],
            ],
          },
        },
        {
          goc: 't2.l2',
          focus: { target: [A - 0.26, 0.80, -1.18], yaw: 2, pitch: 5, dist: 4.1, fov: 41 },
          do: [['hold', 'ti', 'baikiemtra'], ['pose', 'ti', 'holdShow', [A - 0.4, 2.5], true], ['face', 'com', 'ti']],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 0.12, 0.82, -1.20], yaw: 2, pitch: 5, dist: 4.3, fov: 41 },
          do: [['pose', 'ti', 'pointAt', 'paper_hide', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't2.l4',
          focus: { target: [A + 0.12, 0.82, -1.16], yaw: -2, pitch: 5, dist: 4.3, fov: 41 },
          do: [['pose', 'com', 'wave', 'ti', true], ['face', 'ti', 'com']],
        },
        {
          goc: 't2.l5',
          focus: { target: [A - 0.28, 0.80, -1.18], yaw: 2, pitch: 5, dist: 4.2, fov: 41 },
          do: [['pose', 'ti', 'idle', 'com', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't2.l6',
          focus: { target: [A + 0.02, 1.00, -1.12], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'sao', 'pointAt', 'ti', true], ['face', 'ti', 'sao']],
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 0.08, 0.84, -1.18], yaw: -1, pitch: 5, dist: 4.4, fov: 41 },
          do: [['pose', 'com', 'wave', 'ti', true], ['pose', 'kinhlup', 'wave', 'ti']],
        },
      ],
    },

    // ── Cảnh 3: Kính Lúp soi bài (Trang 3, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Kính Lúp soi bài',
      camera: { target: [B + 0.02, 1.04, -1.78], yaw: 0, pitch: 4, dist: 6.1, fov: 41 },
      close: { target: [B + 0.02, 0.84, -1.68], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
      travelMs: 5200,
      carry: ['baikiemtra'],
      startActors: {
        com: { x: B - 1.18, z: -1.18, yaw: 34 },
        ti: { x: B + 1.18, z: -1.18, yaw: -34 },
        sao: { x: B - 1.04, y: 1.34, z: -0.82, yaw: 24 },
        kinhlup: { x: B + 0.86, y: 1.24, z: -1.52, yaw: -12 },
      },
      setup: [
        ['hide', 'baikiemtra'],
        ['hide', 'loi1'],
        ['hide', 'loi2'],
        ['hide', 'loi3'],
        ['show', 'hopbut'],
        ['show', 'bando_hoc'],
      ],
      cham: [
        { goc: 't3.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 0 },
        { goc: 't3.c2', at: 'com', d: [0, 0.54, 0], tu: 2, den: 2 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 3, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B - 0.02, 0.86, -1.85], yaw: 0, pitch: 3, dist: 4.4, fov: 41 },
          do: [
            ['fly', 'kinhlup', [B + 0.88, 1.24, -1.52], [B + 0.45, 2.2], 1.5],
            ['pose', 'kinhlup', 'pointAt', 'loi1', true],
            ['face', 'com', [B - 0.35, -2.14]],
            ['face', 'ti', [B - 0.35, -2.14]],
          ],
        },
        {
          goc: 't3.l2',
          do: [['pose', 'kinhlup', 'pointAt', 'loi1'], ['face', 'ti', 'loi1']],
          interactive: {
            type: 'tap',
            hint: '🔎 Chạm soi đủ 3 phép trừ có nhớ bị sai nhé!',
            doneText: '✨ Rõ rồi! Cả 3 câu sai đều là phép trừ có nhớ!',
            focus: { target: [B + 0.14, 0.93, -2.08], yaw: 0, pitch: 3, dist: 2.55, fov: 41 },
            targets: [
              {
                at: { at: 'loi1', d: [0, 0, 0.02] },
                size: 48,
                do: [
                  ['show', 'loi1'],
                  ['size', 'loi1', 1, 240, 0.1],
                  ['glow', 'loi1', 0.7, 260, 0],
                  ['fly', 'kinhlup', [B + 0.92, 1.26, -1.56], [B + 0.55, 2.2], 2.2],
                  ['emit', 'sparkle', 'loi1', { n: 12, area: [0.16, 0.08, 0.08] }],
                ],
              },
              {
                at: { at: 'loi2', d: [0, 0, 0.02] },
                size: 48,
                do: [
                  ['show', 'loi2'],
                  ['size', 'loi2', 1, 240, 0.1],
                  ['glow', 'loi2', 0.7, 260, 0],
                  ['fly', 'kinhlup', [B + 0.92, 1.18, -1.56], [B + 0.55, 2.2], 2.2],
                  ['emit', 'sparkle', 'loi2', { n: 12, area: [0.16, 0.08, 0.08] }],
                ],
              },
              {
                at: { at: 'loi3', d: [0, 0, 0.02] },
                size: 48,
                do: [
                  ['show', 'loi3'],
                  ['size', 'loi3', 1, 240, 0.1],
                  ['glow', 'loi3', 0.7, 260, 0],
                  ['fly', 'kinhlup', [B + 0.92, 1.10, -1.56], [B + 0.55, 2.2], 2.2],
                  ['emit', 'sparkle', 'loi3', { n: 12, area: [0.16, 0.08, 0.08] }],
                ],
              },
            ],
            onDone: [
              ['fly', 'kinhlup', [B + 0.86, 1.24, -1.52], [B + 0.45, 2.2], 1.8],
              ['pose', 'com', 'cheer', [B - 0.3, 2.5]],
              ['pose', 'ti', 'clap', [B + 0.3, 2.5]],
            ],
          },
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.18, 0.86, -1.62], yaw: 2, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['show', 'loi1'], ['show', 'loi2'], ['show', 'loi3'],
            ['size', 'loi1', 1, 0], ['size', 'loi2', 1, 0], ['size', 'loi3', 1, 0],
            ['pose', 'com', 'pointAt', 'loi2', true],
            ['face', 'ti', 'com'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 0.14, 0.96, -1.54], yaw: 2, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'sao', 'pointAt', 'bando_hoc', true], ['face', 'ti', 'sao']],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.04, 0.88, -1.62], yaw: -1, pitch: 4, dist: 4.8, fov: 41 },
          do: [['pose', 'ti', 'wave', 'com', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 0.16, 0.86, -1.52], yaw: 2, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'com', 'wave', 'ti', true], ['face', 'ti', 'com']],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.04, 0.88, -1.54], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [['pose', 'ti', 'cheer', [B + 0.4, 2.5], true], ['pose', 'com', 'cheer', [B - 0.4, 2.5]], ['pose', 'sao', 'cheer', [B, 2.5]]],
        },
      ],
    },

    // ── Cảnh 4: Trước cửa nhà Tí (Trang 4, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Trước cửa nhà Tí',
      camera: { target: [C - 0.08, 1.18, -1.62], yaw: 0, pitch: 3, dist: 6.3, fov: 41 },
      close: { target: [C - 0.16, 0.86, -1.48], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
      travelMs: 5200,
      startActors: {
        com: { x: C - 1.12, z: -1.26, yaw: 32 },
        ti: { x: C - 0.14, z: -1.68, yaw: 18 },
        sao: { x: C - 0.68, y: 1.38, z: -0.84, yaw: 24 },
        kinhlup: { x: C + 0.68, y: 1.24, z: -1.46, yaw: -10 },
      },
      setup: [
        ['show', 'baikiemtra'],
        ['hold', 'ti', 'baikiemtra'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't4.c1', at: 'ti', d: [0, 0.48, 0], tu: 0, den: 0 },
        { goc: 't4.c2', at: 'com', d: [0, 0.54, 0], tu: 2, den: 3 },
        { goc: 't4.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 4, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [['pose', 'ti', 'idle', [C - 0.25, 2.2]], ['face', 'com', 'ti'], ['face', 'kinhlup', [C + 0.35, 2.2]]],
        },
        {
          goc: 't4.l2',
          do: [['pose', 'ti', 'holdShow', [C - 0.14, 2.5], true]],
          interactive: {
            type: 'pick',
            hint: '💛 Tí nên làm gì trước cửa nhà?',
            focus: { target: [C - 0.18, 0.88, -1.52], yaw: 0, pitch: 4, dist: 4.3, fov: 41 },
            options: [
              'Giấu thêm một hôm nữa',
              'Xé bài kiểm tra đi',
              'Dũng cảm nói thật với mẹ',
            ],
            answer: 2,
            wrong: '🤔 Giấu đi hay xé bài thì Tí càng lo hơn! Chọn lại nhé!',
            doneText: '✨ Đúng rồi! Dũng cảm nói thật để mẹ cùng giúp!',
            saiDo: [['pose', 'com', 'wave', 'ti'], ['pose', 'ti', 'idle', 'com']],
            onDone: [
              ['pose', 'com', 'cheer', [C - 0.3, 2.5]],
              ['pose', 'ti', 'cheer', [C + 0.1, 2.5]],
              ['pose', 'sao', 'cheer', [C - 0.2, 2.5]],
              ['emit', 'sparkle', [C - 0.14, 1.05, -1.58], { n: 14, area: [0.45, 0.22, 0.15] }],
            ],
          },
        },
        {
          goc: 't4.l3',
          focus: { target: [C - 0.52, 0.84, -1.36], yaw: 3, pitch: 4, dist: 4.1, fov: 41 },
          do: [['pose', 'com', 'wave', 'ti', true], ['face', 'ti', 'com']],
        },
        {
          goc: 't4.l4',
          focus: { target: [C - 0.36, 1.02, -1.18], yaw: 2, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'sao', 'cheer', 'ti', true], ['face', 'ti', 'sao']],
        },
        {
          goc: 't4.l5',
          focus: { target: [C + 0.28, 0.96, -1.48], yaw: -3, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'kinhlup', 'wave', 'ti', true], ['face', 'ti', 'kinhlup']],
        },
        {
          goc: 't4.l6',
          focus: { target: [C - 0.16, 0.84, -1.52], yaw: 0, pitch: 4, dist: 4.0, fov: 41 },
          do: [['pose', 'ti', 'cheer', [C - 0.1, 2.5], true], ['pose', 'com', 'clap', 'ti']],
        },
        {
          goc: 't4.l7',
          focus: { target: [C - 0.16, 0.92, -1.98], yaw: 0, pitch: 3, dist: 4.8, fov: 41 },
          do: [
            ['hold', 'ti', 'baikiemtra'],
            ['walk', 'ti', [C - 0.16, -2.42], [C - 0.16, -3.5], 1.15],
            ['pose', 'com', 'wave', [C - 0.16, -2.85]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Nói thật rồi! (Trang 5, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Nói thật rồi!',
      camera: { target: [C - 0.02, 1.18, -1.58], yaw: 0, pitch: 3, dist: 6.3, fov: 41 },
      close: { target: [C - 0.12, 0.86, -1.36], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
      travelMs: 2000,
      startActors: {
        com: { x: C - 1.12, z: -1.26, yaw: 30 },
        ti: { x: C - 0.16, z: -2.35, yaw: 0 },
        sao: { x: C - 0.68, y: 1.38, z: -0.84, yaw: 20 },
        kinhlup: { x: C + 0.68, y: 1.24, z: -1.46, yaw: -22 },
      },
      setup: [
        ['hide', 'baikiemtra'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'ti', d: [0, 0.48, 0], tu: 0, den: 2 },
        { goc: 't5.c2', at: 'com', d: [0, 0.54, 0], tu: 3, den: 3 },
        { goc: 't5.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 4, den: 4 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [
            ['walk', 'ti', [C - 0.14, -1.28], [C - 0.14, 2.5], 1.7],
            ['delay', 650, ['pose', 'ti', 'cheer', [C - 0.1, 2.5]]],
            ['emit', 'sparkle', [C - 0.14, 0.96, -1.35], { n: 12, area: [0.32, 0.20, 0.14] }],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.14, 0.84, -1.32], yaw: 2, pitch: 4, dist: 3.9, fov: 41 },
          do: [['pose', 'ti', 'cheer', [C - 0.1, 2.5], true], ['pose', 'com', 'clap', 'ti']],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.04, 0.84, -1.32], yaw: -2, pitch: 4, dist: 4.1, fov: 41 },
          do: [['pose', 'ti', 'wave', [C + 0.2, 2.5], true], ['face', 'com', 'ti']],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.58, 0.86, -1.28], yaw: 3, pitch: 4, dist: 4.0, fov: 41 },
          do: [['pose', 'com', 'cheer', [C - 0.2, 2.5], true], ['face', 'ti', 'com']],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.22, 0.98, -1.44], yaw: -2, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', [C + 0.1, 2.5], true], ['pose', 'sao', 'cheer', [C, 2.5]], ['pose', 'com', 'clap', 'kinhlup']],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.62, 0.65, -1.58], yaw: 0, pitch: 24, dist: 1.50, fov: 40 },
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
          focus: { target: [C + 1.15, 1.12, -1.45], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.6, 3.8, -4.3], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'ti', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.12, 0.96, -1.28], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C - 0.1, 2.6]],
            ['pose', 'ti', 'cheer', [C + 0.1, 2.6]],
            ['pose', 'sao', 'cheer', [C - 0.2, 2.6]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.12, 0.96, -1.28], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C - 0.1, 2.6]],
            ['pose', 'ti', 'cheer', [C + 0.1, 2.6]],
            ['pose', 'sao', 'cheer', [C - 0.2, 2.6]],
            ['pose', 'kinhlup', 'cheer', [C + 0.1, 2.6]],
            ['emit', 'confetti', [C - 0.1, 2.1, -0.8], { n: 28, area: [1.1, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
