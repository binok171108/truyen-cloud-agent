// Chương 17 · Lời Mời Rủ Rê Nguy Hiểm (Vụ án Thuyền Giấy).
// Ba khu liền mạch:
//   a: Bờ Hồ sao ước có cầu gỗ thấp, thuyền giấy màu, ghế đá (x -12)
//   b: Biển báo nước sâu xanh đỏ, lan can gỗ, ghế đá bên bờ (x 0)
//   c: Bàn Ba dưới tán dừa gấp ba thuyền giấy mới lúc hoàng hôn (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 17,
  id: 'thamtu-ch17',
  v: 1,
  icon: '⛵',
  lesson: 'Không xuống nước sâu hay hồ lạ khi không có người lớn trông — dũng cảm nói "Không" và gọi người lớn nhé!',
  cast: ['bap', 'ti', 'ba'],
  props: {
    bienbao_a: { zone: 'a', model: 'bienbao', at: 'bienbao_a', rot: [0, 16, 0] },
    bienbao_b: { zone: 'b', model: 'bienbao', at: 'bienbao_b', rot: [0, 10, 0] },
    thuyengay: { zone: 'a', model: 'thuyengiay_do', at: 'boat_a1', rot: [0, -18, 0], scale: 1.18 },
    thuyenvang: { zone: 'a', model: 'thuyengiay_vang', at: 'boat_a2', rot: [0, 22, 0], scale: 1.18 },
    thuyenxanh: { zone: 'a', model: 'thuyengiay_xanh', at: 'boat_a3', rot: [0, -12, 0], scale: 1.18 },
    thuyengay_b: { zone: 'b', model: 'thuyengiay_do', at: 'boat_b1', rot: [0, -24, 0], scale: 1.18 },
    thuyenmoi1: { zone: 'c', model: 'thuyengiay_do', at: 'boatstart1', rot: [0, -14, 0], scale: 0.92 },
    thuyenmoi2: { zone: 'c', model: 'thuyengiay_vang', at: 'boatstart2', rot: [0, 10, 0], scale: 0.92 },
    thuyenmoi3: { zone: 'c', model: 'thuyengiay_xanh', at: 'boatstart3', rot: [0, -12, 0], scale: 0.92 },
    giaygap: { zone: 'c', at: 'giaygapspot', rot: [0, 14, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -14, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.9, -0.78, 12, 0.94],
    ['tulip', A + 4.3, -0.78, -6, 0.94],
    ['chauHoa', B - 3.85, -0.82, 10, 0.94],
    ['camTuCau', B + 4.25, -0.80, -10, 0.94],
    ['tulip', C - 3.85, -0.82, 8, 0.94],
    ['camTuCau', C + 3.95, -0.82, -10, 0.95],
  ],
  butterflies: [
    ['Hong', A - 2.2, 1.56, -1.05, 0.42, 0.82],
    ['Vang', B + 1.8, 1.58, -1.10, 0.45, 0.84],
    ['Xanh', C - 1.8, 1.62, -1.02, 0.42, 0.80],
  ],
  flocks: [{ model: 'chim', at: [-2.0, 5.8, -10.5], r: [6.0, 0.4, 2.2], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Thả thuyền giấy (Trang 1, khu a, morning)
    {
      zone: 'a',
      light: 'morning',
      title: 'Thả thuyền giấy',
      camera: { target: [A + 0.15, 1.18, -1.65], yaw: 0, pitch: 4, dist: 6.7, fov: 41 },
      close: { target: [A + 0.15, 0.82, -1.35], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      startActors: {
        com: { x: A - 0.86, z: -1.06, yaw: 20 },
        ti: { x: A + 0.08, z: -1.24, yaw: -6 },
        bap: { x: A + 1.06, z: -1.12, yaw: -22 },
        ba: { x: A + 2.52, z: -1.14, yaw: -32 },
        sao: { x: A - 0.56, y: 1.44, z: -0.78, yaw: 14 },
      },
      setup: [
        ['show', 'bienbao_a'],
        ['show', 'thuyengay'],
        ['put', 'thuyengay', 'boat_a1', [0, -18, 0], 0, 0],
        ['show', 'thuyenvang'],
        ['show', 'thuyenxanh'],
      ],
      cham: [
        { goc: 't1.c1', at: 'thuyenvang', d: [0, 0.22, 0], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'bap', d: [0, 0.50, 0], tu: 2, den: 3 },
        { goc: 't1.c3', at: 'com', d: [0, 0.50, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['put', 'thuyengay', 'boat_a1', [0, -18, 0], 0, 0],
            ['pose', 'com', 'wave', [A - 0.1, 2.4]],
            ['pose', 'ti', 'cheer', [A + 0.1, 2.4]],
            ['pose', 'bap', 'wave', [A + 0.4, 2.4]],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A + 2.38, 0.90, -1.28], yaw: -4, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'ba', 'wave', [A + 0.6, 2.4], true],
            ['face', 'com', [A + 1.8, 2.2]],
          ],
        },
        {
          goc: 't1.l3',
          focus: { target: [A + 0.96, 0.72, -1.68], yaw: -3, pitch: 6, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'bap', 'cheer', [A + 0.4, 2.4], true],
            ['put', 'thuyengay', [A + 1.56, -0.155, -4.65], [0, -28, 0], 1100, 0.04],
            ['emit', 'sparkle', [A + 1.58, 0.04, -4.42], { n: 10, area: [0.18, 0.06, 0.18] }],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.15, 0.72, -2.45], yaw: 0, pitch: 6, dist: 6.2, fov: 42 },
          do: [
            ['put', 'thuyengay', [A + 0.15, -0.155, -5.85], [0, -40, 0], 2200, 0.05],
            ['emit', 'bubbles', [A + 0.75, 0.0, -4.6], { n: 12, area: [0.85, 0.08, 0.85] }],
            ['pose', 'bap', 'gasp', [A + 0.2, -5.8]],
            ['pose', 'ti', 'gasp', [A + 0.2, -5.8]],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 0.92, 0.84, -1.35], yaw: -3, pitch: 4, dist: 4.1, fov: 41 },
          do: [
            ['put', 'thuyengay', [A + 0.15, -0.155, -5.85], [0, -40, 0], 0, 0],
            ['pose', 'bap', 'pointAt', 'thuyengay', true],
            ['face', 'com', 'bap'],
            ['face', 'ti', 'bap'],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.15, 1.06, -1.12], yaw: 2, pitch: 3, dist: 4.6, fov: 41 },
          do: [
            ['fly', 'sao', [A - 0.36, 1.36, -0.68], [A, 2.5], 1.4],
            ['pose', 'sao', 'pointAt', 'com', true],
            ['face', 'com', 'sao'],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A - 0.30, 0.84, -1.16], yaw: 2, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'com', 'wave', [A - 0.2, 2.6], true],
            ['pose', 'ti', 'idle', 'com'],
            ['pose', 'bap', 'idle', 'com'],
          ],
        },
      ],
    },

    // ── Cảnh 2: Không thấy đáy hồ (Trang 2, khu a, day)
    {
      zone: 'a',
      light: 'day',
      title: 'Không thấy đáy hồ',
      camera: { target: [A - 0.15, 1.16, -1.68], yaw: 0, pitch: 4, dist: 6.6, fov: 41 },
      close: { target: [A - 0.18, 0.82, -1.42], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: A - 0.86, z: -1.06, yaw: 20 },
        ti: { x: A + 0.08, z: -1.24, yaw: -6 },
        bap: { x: A + 1.06, z: -1.12, yaw: -22 },
        ba: { x: A + 2.52, z: -1.14, yaw: -32 },
        sao: { x: A - 0.56, y: 1.44, z: -0.78, yaw: 14 },
        kinhlup: { x: A + 0.56, y: 1.14, z: -2.02, yaw: -16 },
      },
      setup: [
        ['show', 'bienbao_a'],
        ['show', 'thuyengay'],
        ['put', 'thuyengay', [A + 0.15, -0.155, -5.85], [0, -40, 0], 0, 0],
        ['show', 'thuyenvang'],
        ['show', 'thuyenxanh'],
      ],
      cham: [
        { goc: 't2.c1', at: 'bienbao_a', d: [0.22, 0.96, 0.08], tu: 3, den: 3 },
        { goc: 't2.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 1 },
        { goc: 't2.c3', at: 'com', d: [0, 0.50, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A + 0.25, 0.86, -1.58], yaw: -2, pitch: 3, dist: 5.1, fov: 41 },
          do: [
            ['appear', 'kinhlup', [A + 0.56, 1.14, -2.02], [A + 0.2, 2.4]],
            ['emit', 'sparkle', [A + 0.56, 1.24, -1.94], { n: 12, area: [0.18, 0.16, 0.10] }],
            ['pose', 'kinhlup', 'pointAt', 'thuyengay', true],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 0.28, 0.86, -1.58], yaw: 2, pitch: 3, dist: 5.0, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'wave', [A + 0.2, 2.5], true],
            ['face', 'ti', 'kinhlup'],
            ['face', 'bap', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 1.94, 0.78, -1.98], yaw: -12, pitch: 2, dist: 1.52, fov: 40 },
          do: [
            ['emit', 'sparkle', { at: 'bienbao_a', d: [0, 0.78, 0.08] }, { n: 8, area: [0.22, 0.22, 0.08] }],
            ['face', 'ti', 'bienbao_a'],
            ['face', 'com', 'bienbao_a'],
          ],
        },
        {
          goc: 't2.l4',
          focus: { target: [A - 0.82, 0.82, -1.55], yaw: 6, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'ti', 'pointAt', 'bienbao_a', true],
            ['face', 'bap', 'bienbao_a'],
          ],
        },
        {
          goc: 't2.l5',
          do: [
            ['pose', 'bap', 'pointAt', 'thuyengay', true],
            ['face', 'com', 'bap'],
            ['face', 'ti', 'bap'],
          ],
          interactive: {
            type: 'pick',
            hint: '💬 Bắp rủ lội ra hồ lấy thuyền, con chọn câu nào?',
            focus: { target: [A + 0.15, 0.86, -1.24], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
            options: [
              'Đi cùng Bắp',
              'Lội một chút thôi',
              'Không! Chờ người lớn',
            ],
            answer: 2,
            wrong: '🤔 Hồ sâu không thấy đáy đâu! Mình nhớ biển báo nhé!',
            doneText: '✅ Đúng rồi! Dũng cảm nói "Không" khi nguy hiểm!',
            saiDo: [['pose', 'ti', 'gasp', [A, 2.5]], ['pose', 'com', 'wave', 'bap']],
            onDone: [
              ['pose', 'com', 'cheer', [A - 0.2, 2.5]],
              ['pose', 'ti', 'clap', [A, 2.5]],
              ['pose', 'sao', 'cheer', [A - 0.1, 2.5]],
              ['emit', 'sparkle', [A - 0.72, 1.12, -0.96], { n: 12, area: [0.22, 0.14, 0.12] }],
            ],
          },
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.56, 0.84, -1.24], yaw: 4, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'com', 'wave', [A - 0.2, 2.6], true],
            ['face', 'bap', 'com'],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [A - 0.36, 1.06, -1.06], yaw: 2, pitch: 3, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [A - 0.2, 2.6], true],
            ['pose', 'com', 'clap', 'sao'],
            ['pose', 'ti', 'clap', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Nói không là dũng cảm (Trang 3, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Nói không là dũng cảm',
      camera: { target: [B - 0.08, 1.16, -1.58], yaw: 0, pitch: 4, dist: 6.7, fov: 41 },
      close: { target: [B - 0.12, 0.82, -1.32], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      travelMs: 5300,
      startActors: {
        com: { x: B - 1.06, z: -1.15, yaw: 24 },
        ti: { x: B - 0.10, z: -1.12, yaw: 4 },
        bap: { x: B + 0.88, z: -1.18, yaw: -22 },
        ba: { x: B + 2.72, z: -1.08, yaw: -30 },
        sao: { x: B - 0.62, y: 1.36, z: -0.68, yaw: 14 },
        kinhlup: { x: B + 0.36, y: 1.14, z: -1.78, yaw: -14 },
      },
      setup: [
        ['show', 'bienbao_b'],
        ['show', 'thuyengay_b'],
      ],
      cham: [
        { goc: 't3.c1', at: 'ti', d: [0, 0.48, 0], tu: 1, den: 3 },
        { goc: 't3.c2', at: 'com', d: [0, 0.50, 0], tu: 4, den: 5 },
        { goc: 't3.c3', at: 'bap', d: [0, 0.50, 0], tu: 6, den: 6 },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B + 0.36, 0.82, -1.25], yaw: -3, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'bap', 'pointAt', 'ti', true],
            ['face', 'ti', 'bap'],
          ],
        },
        {
          goc: 't3.l2',
          focus: { target: [B - 0.12, 0.82, -1.22], yaw: 2, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'ti', 'idle', [B - 0.1, 2.4], true],
            ['face', 'com', 'ti'],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.56, 0.84, -1.18], yaw: 4, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'com', 'reachTouch', 'ti', true],
            ['face', 'ti', 'com'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 0.14, 0.82, -1.22], yaw: 2, pitch: 4, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'ti', 'cheer', [B - 0.1, 2.6], true],
            ['pose', 'com', 'clap', 'ti'],
          ],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.58, 0.84, -0.82], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
          do: [
            ['walk', 'com', [B - 1.18, -0.35], [B - 0.3, 2.4], 1.3],
            ['walk', 'ti', [B - 0.18, -0.32], [B - 0.1, 2.4], 1.3],
            ['pose', 'sao', 'cheer', [B - 0.2, 2.4]],
          ],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 0.55, 0.84, -0.88], yaw: 3, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'ba', true],
            ['face', 'bap', 'com'],
          ],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.55, 0.78, -1.42], yaw: -3, pitch: 6, dist: 4.8, fov: 41 },
          do: [
            ['pose', 'bap', 'idle', [B + 0.1, -4.4], true],
            ['face', 'com', 'bap'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Gọi người lớn (Trang 4, khu b, golden)
    {
      zone: 'b',
      light: 'golden',
      title: 'Gọi người lớn',
      camera: { target: [B + 0.65, 1.16, -1.48], yaw: 0, pitch: 4, dist: 7.0, fov: 41 },
      close: { target: [B + 0.72, 0.84, -1.25], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: B - 1.18, z: -0.35, yaw: 24 },
        ti: { x: B - 0.18, z: -0.32, yaw: 12 },
        bap: { x: B + 0.78, z: -1.25, yaw: -16 },
        ba: { x: B + 2.72, z: -1.08, yaw: -30 },
        sao: { x: B - 0.68, y: 1.36, z: -0.25, yaw: 16 },
        kinhlup: { x: B + 0.35, y: 1.14, z: -1.75, yaw: -14 },
      },
      setup: [
        ['show', 'bienbao_b'],
        ['show', 'thuyengay_b'],
      ],
      cham: [
        { goc: 't4.c1', at: 'ba', d: [0, 0.68, 0], tu: 4, den: 4 },
        { goc: 't4.c2', at: 'com', d: [0, 0.50, 0], tu: 0, den: 1 },
        { goc: 't4.c3', at: 'bap', d: [0, 0.50, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 0.72, 0.82, -1.28], yaw: -3, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'bap', 'pointAt', 'thuyengay_b', true],
            ['face', 'com', 'bap'],
            ['face', 'ti', 'bap'],
          ],
        },
        {
          goc: 't4.l2',
          focus: { target: [B - 0.35, 0.84, -0.78], yaw: 4, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'com', 'gasp', 'bap', true],
            ['pose', 'ti', 'gasp', 'bap'],
          ],
        },
        {
          goc: 't4.l3',
          do: [
            ['pose', 'ti', 'wave', 'ba', true],
            ['face', 'com', 'ba'],
          ],
          interactive: {
            type: 'tap',
            hint: '📣 Chạm vào Ba Cốm để gọi bác ra bờ hồ nhé!',
            doneText: '👏 Đúng rồi! Gọi người lớn giúp ngay!',
            focus: { target: [B + 1.55, 0.92, -0.95], yaw: -4, pitch: 4, dist: 5.2, fov: 41 },
            targets: [
              {
                at: { at: 'ba', d: [0, 0.72, 0] },
                times: 2,
                size: 86,
                each: [
                  ['emit', 'sparkle', { at: 'ba', d: [0, 0.82, 0.12] }, { n: 10, area: [0.18, 0.18, 0.12] }],
                  ['pose', 'ba', 'wave', 'ti'],
                ],
              },
            ],
            onDone: [
              ['pose', 'ba', 'cheer', [B + 1.4, 2.4]],
              ['pose', 'ti', 'cheer', 'ba'],
            ],
          },
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 1.45, 0.88, -0.92], yaw: -2, pitch: 4, dist: 5.4, fov: 41 },
          do: [
            ['walk', 'ti', [B + 2.12, -0.25], [B + 1.4, 1.8], 1.7],
            ['delay', 550, ['walk', 'ba', [B + 1.56, -0.90], 'bap', 1.8]],
            ['face', 'bap', 'ba'],
          ],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 1.18, 0.92, -1.06], yaw: -3, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['walk', 'ba', [B + 1.56, -0.90], 'bap', 2.0],
            ['walk', 'ti', [B + 2.12, -0.25], 'ba', 2.0],
            ['pose', 'ba', 'wave', 'bap', true],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.98, 0.84, -1.08], yaw: 2, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'bap', 'idle', [B + 0.4, 2.5], true],
            ['pose', 'com', 'clap', 'bap'],
            ['pose', 'ti', 'clap', 'bap'],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 1.15, 0.92, -1.02], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['pose', 'ba', 'reachTouch', 'bap', true],
            ['pose', 'com', 'idle', 'ba'],
          ],
        },
      ],
    },

    // ── Cảnh 5: Thuyền giấy mới (Trang 5, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Thuyền giấy mới',
      camera: { target: [C + 0.05, 1.18, -1.72], yaw: 0, pitch: 3, dist: 7.2, fov: 41 },
      close: { target: [C + 0.02, 0.86, -1.62], yaw: 0, pitch: 4, dist: 5.1, fov: 41 },
      travelMs: 5400,
      startActors: {
        bap: { x: C - 1.92, z: -1.32, yaw: 30, taban: 0.50 },
        ti: { x: C - 0.98, z: -1.06, yaw: 20 },
        ba: { x: C - 0.25, z: -2.72, yaw: 0, taban: 0.50 },
        com: { x: C + 1.16, z: -1.24, yaw: -28, taban: 0.50 },
        sao: { x: C - 0.98, y: 1.44, z: -1.12, yaw: 20 },
        kinhlup: { x: C + 0.82, y: 1.18, z: -2.38, yaw: -16 },
      },
      setup: [
        ['show', 'thuyenmoi1'],
        ['put', 'thuyenmoi1', 'boatstart1', [0, -14, 0], 0, 0],
        ['show', 'thuyenmoi2'],
        ['put', 'thuyenmoi2', 'boatstart2', [0, 10, 0], 0, 0],
        ['show', 'thuyenmoi3'],
        ['put', 'thuyenmoi3', 'boatstart3', [0, -12, 0], 0, 0],
        ['show', 'giaygap'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'ba', d: [0, 0.68, 0], tu: 1, den: 2 },
        { goc: 't5.c2', at: 'bap', d: [0, 0.50, 0], tu: 0, den: 0 },
        { goc: 't5.c3', at: 'thuyenmoi2', d: [0, 0.16, 0], tu: 4, den: 4 },
      ],
      beats: [
        {
          goc: 't5.l1',
          focus: { target: [C - 1.25, 0.82, -1.55], yaw: 4, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['pose', 'bap', 'bendPull', 'ba', true],
            ['delay', 1000, ['pose', 'bap', 'idle', 'ba', true]],
            ['face', 'ba', 'bap'],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.18, 0.86, -1.68], yaw: 0, pitch: 3, dist: 5.4, fov: 41 },
          do: [
            ['pose', 'ba', 'clap', [C - 0.2, 2.5], true],
            ['pose', 'com', 'cheer', [C + 0.2, 2.5]],
            ['pose', 'ti', 'cheer', [C - 0.3, 2.5]],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.20, 0.86, -1.68], yaw: -2, pitch: 3, dist: 5.5, fov: 41 },
          do: [
            ['pose', 'ba', 'wave', [C - 0.2, 2.5], true],
            ['face', 'bap', 'ba'],
            ['face', 'com', 'ba'],
            ['face', 'ti', 'ba'],
          ],
        },
        {
          goc: 't5.l4',
          do: [
            ['pose', 'ba', 'pointAt', 'thuyenmoi2', true],
            ['pose', 'bap', 'idle', 'banba'],
            ['pose', 'com', 'idle', 'banba'],
          ],
          interactive: {
            type: 'drag',
            hint: '⛵ Kéo 3 chiếc thuyền giấy mới lên giữa bàn Ba nhé!',
            doneText: '✨ Ba chiếc thuyền giấy xinh xắn đã xếp gọn trên bàn!',
            focus: { target: [C - 0.25, 0.48, -1.94], yaw: 0, pitch: 46, dist: 2.35, fov: 42 },
            items: [
              { prop: 'thuyenmoi1', to: 'boatspot1', rot: [0, -14, 0], size: 64, goalSize: 56, snap: 48, grab: [0, 0.08, 0] },
              { prop: 'thuyenmoi2', to: 'boatspot2', rot: [0, 10, 0], size: 64, goalSize: 56, snap: 48, grab: [0, 0.08, 0] },
              { prop: 'thuyenmoi3', to: 'boatspot3', rot: [0, -12, 0], size: 64, goalSize: 56, snap: 48, grab: [0, 0.08, 0] },
            ],
            onDone: [
              ['emit', 'sparkle', 'boatspot1', { n: 10, area: [0.14, 0.10, 0.12] }],
              ['emit', 'sparkle', 'boatspot2', { n: 10, area: [0.14, 0.10, 0.12] }],
              ['emit', 'sparkle', 'boatspot3', { n: 10, area: [0.14, 0.10, 0.12] }],
              ['pose', 'ba', 'clap', [C - 0.2, 2.5]],
              ['pose', 'com', 'cheer', [C + 0.2, 2.5]],
              ['pose', 'bap', 'cheer', [C - 0.4, 2.5]],
            ],
          },
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.18, 0.86, -1.68], yaw: -2, pitch: 4, dist: 5.5, fov: 41 },
          do: [
            ['put', 'thuyenmoi1', 'boatspot1', [0, -14, 0], 0, 0],
            ['put', 'thuyenmoi2', 'boatspot2', [0, 10, 0], 0, 0],
            ['put', 'thuyenmoi3', 'boatspot3', [0, -12, 0], 0, 0],
            ['pose', 'kinhlup', 'cheer', [C + 0.2, 2.5], true],
            ['pose', 'com', 'clap', 'kinhlup'],
          ],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 2.15, 0.62, -1.84], yaw: 0, pitch: 28, dist: 1.52, fov: 40 },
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
          focus: { target: [C + 1.05, 1.08, -1.45], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -4.4], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'ba', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.10, 0.94, -1.35], yaw: 0, pitch: 4, dist: 5.2, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C, 3]],
            ['pose', 'bap', 'cheer', [C - 0.2, 3]],
            ['pose', 'ti', 'wave', [C - 0.1, 3]],
            ['pose', 'ba', 'wave', [C + 0.1, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.10, 0.94, -1.35], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C, 3]],
            ['pose', 'bap', 'cheer', [C - 0.2, 3]],
            ['pose', 'ti', 'cheer', [C - 0.1, 3]],
            ['pose', 'ba', 'cheer', [C + 0.1, 3]],
            ['pose', 'sao', 'cheer', [C - 0.2, 3]],
            ['emit', 'confetti', [C - 0.15, 2.1, -0.9], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
