// Chương 21 · Tin Đồn Thất Thiệt.
// Ba khu liền mạch:
//   a: Khu tốc độ nhà Én, vạch kẻ ca-rô đen trắng (x -12)
//   b: Khúc cua nhỏ có chậu cây và xe kẹt (x 0)
//   c: Bãi cỏ làm quen Đậu, dù sọc xanh & góc Bếp nhà Én xa (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 21,
  id: 'thamtu-ch21',
  v: 1,
  icon: '🏁',
  lesson: 'Chưa thấy tận mắt thì không kể lại lời đồn — tự làm quen trước để hiểu bạn nhé!',
  cast: ['nhim', 'dau'],
  props: {
    // Zone a: Khu tốc độ
    xe_com: { zone: 'a', at: 'xe_com_a', rot: [0, 8, 0] },
    xe_nhim: { zone: 'a', at: 'xe_nhim_a', rot: [0, 12, 0] },
    xe_dau: { zone: 'a', at: 'xe_dau_a', rot: [0, -165, 0] },
    coctieu1: { zone: 'a', model: 'coctieu', at: 'coc1_a' },
    coctieu2: { zone: 'a', model: 'coctieu', at: 'coc2_a' },
    coctieu3: { zone: 'a', model: 'coctieu', at: 'coc3_a' },
    co_caro_a: { zone: 'a', model: 'co_caro', at: 'coc_caro_a', rot: [0, 12, 0] },

    // Zone b: Khúc cua nhỏ có chậu cây và xe kẹt
    xe_com_b: { zone: 'b', model: 'xe_com', at: 'start_b', rot: [0, 18, 0] },
    xe_dau_b: { zone: 'b', model: 'xe_dau', at: 'mid_b', rot: [0, 8, 0] },
    xe_nhim_b: { zone: 'b', model: 'xe_nhim', at: 'duaspot', rot: [0, -8, 0] },
    coctieu_b1: { zone: 'b', model: 'coctieu', at: 'coc1_b' },
    coctieu_b2: { zone: 'b', model: 'coctieu', at: 'coc2_b' },

    // Zone c: Bãi cỏ làm quen Đậu, dù sọc xanh
    xe_com_c: { zone: 'c', model: 'xe_com', at: 'xe_com_c', rot: [0, 10, 0] },
    xe_nhim_c: { zone: 'c', model: 'xe_nhim', at: 'xe_nhim_c', rot: [0, 6, 0] },
    xe_dau_c: { zone: 'c', model: 'xe_dau', at: 'xe_dau_c', rot: [0, -12, 0] },
    co_caro_c: { zone: 'c', model: 'co_caro', at: 'coc_caro_c', rot: [0, 14, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -14, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.9, -0.82, 10, 0.94],
    ['tulip', A + 4.0, -0.82, -6, 0.94],
    ['chauHoa', B - 3.85, -0.86, 8, 0.94],
    ['tulip', B + 4.05, -0.86, -6, 0.94],
    ['chauHoa', C - 3.9, -0.82, 10, 0.94],
    ['camTuCau', C + 3.95, -0.82, -10, 0.94],
  ],
  butterflies: [
    ['Vang', A - 2.2, 1.56, -0.82, 0.42, 0.85],
    ['Hong', B - 2.4, 1.58, -0.86, 0.44, 0.82],
    ['Xanh', C + 2.4, 1.62, -0.84, 0.42, 0.82],
  ],
  flocks: [{ model: 'chim', at: [0.0, 5.9, -9.4], r: [5.6, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Chiều ở Khu tốc độ (Trang 1, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Chiều ở Khu tốc độ',
      camera: { target: [A + 0.02, 1.06, -1.45], yaw: 0, pitch: 4, dist: 6.6, fov: 41 },
      close: { target: [A + 0.02, 0.72, -1.32], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      startActors: {
        com: { x: A - 1.48, z: -1.16, yaw: 26 },
        nhim: { x: A - 0.62, z: -1.20, yaw: 20 },
        dau: { x: A + 1.32, z: -1.28, yaw: -24 },
        sao: { x: A - 1.02, y: 1.36, z: -0.68, yaw: 18 },
      },
      cham: [
        { goc: 't1.c1', at: 'nhim', d: [0, 0.44, 0], tu: 0, den: 2 },
        { goc: 't1.c2', at: 'xe_dau', d: [0, 0.16, 0], tu: 3, den: 4 },
        { goc: 't1.c3', at: 'com', d: [0, 0.54, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['pose', 'com', 'wave', [A - 0.2, 2.4]],
            ['pose', 'nhim', 'idle', [A + 0.2, 2.4]],
            ['pose', 'dau', 'idle', [A + 0.8, 2.0]],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A + 0.96, 0.60, -1.58], yaw: -4, pitch: 7, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'dau', 'pointAt', 'xe_dau', true],
            ['emit', 'sparkle', 'xe_dau', { n: 8, area: [0.16, 0.08, 0.12] }],
          ],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.95, 0.72, -1.24], yaw: 4, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['pose', 'nhim', 'pointAt', 'dau', true],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A - 1.05, 0.72, -1.22], yaw: 3, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'com', 'idle', 'nhim', true],
            ['face', 'nhim', 'com'],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 0.78, 0.72, -1.22], yaw: -3, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['pose', 'nhim', 'idle', 'com', true],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.86, 0.82, -1.04], yaw: 2, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['fly', 'sao', [A - 0.96, 1.38, -0.66], [A - 0.62, 2.2], 1.3],
            ['pose', 'sao', 'pointAt', 'nhim', true],
            ['face', 'com', 'sao'],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A - 0.85, 0.74, -1.18], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'com', 'inspectGlasses', [A - 0.2, 2.6], true],
            ['pose', 'sao', 'cheer', [A - 0.2, 2.6]],
            ['pose', 'nhim', 'idle', 'com'],
          ],
        },
      ],
    },

    // ── Cảnh 2: Nghe nói chưa phải manh mối (Trang 2, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Nghe nói chưa phải manh mối',
      camera: { target: [A + 0.04, 1.04, -1.45], yaw: 0, pitch: 4, dist: 6.6, fov: 41 },
      close: { target: [A - 0.14, 0.72, -1.36], yaw: 0, pitch: 5, dist: 4.9, fov: 41 },
      travelMs: 2000,
      startActors: {
        com: { x: A - 1.34, z: -1.18, yaw: 24 },
        nhim: { x: A - 0.44, z: -1.20, yaw: -10 },
        dau: { x: A + 1.38, z: -1.36, yaw: -28 },
        sao: { x: A - 0.90, y: 1.36, z: -0.66, yaw: 16 },
        kinhlup: { x: A + 0.28, y: 1.16, z: -2.04, yaw: -14 },
      },
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 2 },
        { goc: 't2.c2', at: 'com', d: [0, 0.54, 0], tu: 4, den: 5 },
        { goc: 't2.c3', at: 'nhim', d: [0, 0.44, 0], tu: 6, den: 6 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A + 0.06, 0.80, -1.62], yaw: -2, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['appear', 'kinhlup', [A + 0.28, 1.16, -2.04], 'com'],
            ['emit', 'sparkle', [A + 0.28, 1.24, -1.92], { n: 14, area: [0.22, 0.20, 0.12] }],
            ['pose', 'kinhlup', 'wave', [A, 2.4], true],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 0.08, 0.80, -1.62], yaw: 2, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'pointAt', 'dau', true],
            ['face', 'nhim', 'kinhlup'],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 0.72, 0.72, -1.24], yaw: -3, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'nhim', 'pointAt', [A + 0.3, 2.2], true],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't2.l4',
          do: [
            ['pose', 'com', 'wave', 'nhim', true],
            ['face', 'nhim', 'com'],
          ],
          interactive: {
            type: 'pick',
            hint: '🤔 Chưa thấy tận mắt thì mình làm gì?',
            focus: { target: [A - 0.56, 0.76, -1.28], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
            options: [
              'Tự nhìn, tự hỏi trước',
              'Kể cho cả nhóm nghe',
              'Đoán đại rồi tránh bạn',
            ],
            answer: 0,
            wrong: '🤔 Chưa chắc mà kể đi thì dễ hiểu nhầm bạn lắm!',
            doneText: '✅ Đúng rồi! Kiểm chứng trước, chưa chắc không kể lại!',
            saiDo: [['pose', 'nhim', 'gasp', [A - 0.2, 2.2]], ['pose', 'com', 'wave', 'nhim']],
            onDone: [
              ['pose', 'com', 'cheer', [A - 0.4, 2.6]],
              ['pose', 'sao', 'cheer', [A - 0.2, 2.6]],
              ['pose', 'kinhlup', 'clap', [A, 2.6]],
              ['emit', 'sparkle', [A - 0.65, 1.05, -1.22], { n: 14, area: [0.45, 0.22, 0.14] }],
            ],
          },
        },
        {
          goc: 't2.l5',
          focus: { target: [A - 0.80, 0.84, -1.04], yaw: 2, pitch: 4, dist: 4.7, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [A - 0.4, 2.6], true],
            ['pose', 'com', 'idle', [A - 0.2, 2.4]],
          ],
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.35, 0.74, -1.26], yaw: -2, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'dau', true],
            ['face', 'nhim', 'dau'],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [A - 0.56, 0.72, -1.24], yaw: 0, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'nhim', 'idle', 'dau', true],
            ['pose', 'com', 'wave', 'dau'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Làm quen Đậu (Trang 3, khu b — khúc cua nhỏ có chậu cây và xe kẹt)
    {
      zone: 'b',
      light: 'golden',
      title: 'Làm quen Đậu',
      camera: { target: [B + 0.08, 1.06, -1.55], yaw: 0, pitch: 4, dist: 6.6, fov: 41 },
      close: { target: [B + 0.02, 0.72, -1.45], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      travelMs: 5300,
      startActors: {
        com: { x: B - 1.38, z: -1.16, yaw: 26 },
        nhim: { x: B - 0.52, z: -1.16, yaw: 20 },
        dau: { x: B + 1.10, z: -1.24, yaw: -24 },
        sao: { x: B - 0.94, y: 1.36, z: -0.64, yaw: 18 },
        kinhlup: { x: B + 0.22, y: 1.16, z: -2.06, yaw: -12 },
      },
      setup: [
        ['show', 'xe_com_b'],
        ['show', 'xe_dau_b'],
        ['show', 'xe_nhim_b'],
        ['put', 'xe_com_b', 'start_b', [0, 18, 0], 0, 0],
        ['put', 'xe_dau_b', 'mid_b', [0, 8, 0], 0, 0],
        ['put', 'xe_nhim_b', 'duaspot', [0, -8, 0], 0, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'xe_dau_b', d: [0, 0.16, 0], tu: 0, den: 2 },
        { goc: 't3.c2', at: 'dau', d: [0, 0.46, 0], tu: 3, den: 4 },
        { goc: 't3.c3', at: 'nhim', d: [0, 0.44, 0], tu: 6, den: 6 },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [
            ['pose', 'com', 'wave', 'dau', true],
            ['face', 'nhim', 'dau'],
            ['face', 'dau', 'com'],
          ],
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.88, 0.68, -1.28], yaw: -4, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'dau', 'cheer', [B + 0.4, 2.4], true],
            ['emit', 'sparkle', [B + 1.10, 0.96, -1.24], { n: 10, area: [0.22, 0.16, 0.12] }],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.18, 0.56, -2.02], yaw: 0, pitch: 12, dist: 4.6, fov: 41 },
          do: [
            ['put', 'xe_com_b', [B - 0.96, 0.024, -2.18], [0, 14, 0], 1100, 0.0],
            ['put', 'xe_dau_b', [B - 0.34, 0.024, -2.32], [0, 6, 0], 1100, 0.0],
            ['put', 'xe_nhim_b', [B + 0.86, 0.024, -2.14], [0, -18, 0], 1100, 0.0],
            ['pose', 'com', 'clap', 'xe_dau_b'],
            ['pose', 'dau', 'pointAt', 'xe_dau_b'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 0.42, 0.72, -1.24], yaw: 2, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'nhim', 'cheer', [B - 0.2, 2.4], true],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 0.78, 0.46, -1.96], yaw: -4, pitch: 14, dist: 3.4, fov: 41 },
          do: [
            ['put', 'xe_dau_b', [B - 0.48, 0.024, -2.30], [0, 6, 0], 0, 0],
            ['put', 'xe_nhim_b', { at: 'cuaspot', d: [0, 0.068, 0] }, [68, -22, 0], 650, 0.10],
            ['emit', 'sparkle', { at: 'cuaspot', d: [0, 0.14, 0] }, { n: 10, area: [0.16, 0.10, 0.12] }],
            ['pose', 'nhim', 'gasp', 'xe_nhim_b'],
            ['pose', 'dau', 'idle', 'xe_nhim_b'],
          ],
        },
        {
          goc: 't3.l6',
          do: [
            ['put', 'xe_dau_b', [B - 0.48, 0.024, -2.30], [0, 6, 0], 0, 0],
            ['put', 'xe_nhim_b', { at: 'cuaspot', d: [0, 0.068, 0] }, [68, -22, 0], 0, 0],
            ['pose', 'dau', 'pointAt', 'xe_nhim_b'],
            ['face', 'com', 'xe_nhim_b'],
            ['face', 'nhim', 'xe_nhim_b'],
          ],
          interactive: {
            type: 'drag',
            hint: '🚗 Kéo xe vàng của Nhím về lại vạch đường đua nhé!',
            doneText: '✨ Xe đã về đường đua ngay ngắn rồi!',
            focus: { target: [B + 0.56, 0.36, -2.02], yaw: 0, pitch: 19, dist: 3.35, fov: 42 },
            items: [{
              prop: 'xe_nhim_b',
              to: 'duaspot',
              rot: [0, -8, 0],
              size: 92,
              goalSize: 84,
              snap: 56,
              grab: [0, 0.12, 0],
            }],
            onDone: [
              ['emit', 'sparkle', 'duaspot', { n: 16, area: [0.22, 0.12, 0.16] }],
              ['pose', 'dau', 'cheer', [B + 0.6, 2.5]],
              ['pose', 'nhim', 'clap', 'dau'],
              ['pose', 'com', 'cheer', 'dau'],
            ],
          },
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.52, 0.68, -1.62], yaw: -3, pitch: 6, dist: 4.1, fov: 41 },
          do: [
            ['put', 'xe_nhim_b', 'duaspot', [0, -8, 0], 0, 0],
            ['put', 'xe_com_b', [B - 0.96, 0.024, -2.18], [0, 14, 0], 0, 0],
            ['put', 'xe_dau_b', [B - 0.48, 0.024, -2.30], [0, 6, 0], 0, 0],
            ['pose', 'dau', 'wave', [B + 0.2, 2.5], true],
            ['face', 'nhim', 'dau'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Hiểu nhầm thôi (Trang 4, khu b)
    {
      zone: 'b',
      light: 'golden',
      title: 'Hiểu nhầm thôi',
      camera: { target: [B + 0.04, 1.04, -1.55], yaw: 0, pitch: 4, dist: 6.5, fov: 41 },
      close: { target: [B + 0.04, 0.72, -1.45], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      travelMs: 2000,
      startActors: {
        com: { x: B - 1.24, z: -1.16, yaw: 24 },
        nhim: { x: B - 0.36, z: -1.16, yaw: 18 },
        dau: { x: B + 0.92, z: -1.24, yaw: -24 },
        sao: { x: B - 0.82, y: 1.38, z: -0.64, yaw: 16 },
        kinhlup: { x: B + 0.24, y: 1.18, z: -2.06, yaw: -14 },
      },
      setup: [
        ['show', 'xe_com_b'],
        ['show', 'xe_dau_b'],
        ['show', 'xe_nhim_b'],
        ['put', 'xe_com_b', [B - 0.96, 0.024, -2.18], [0, 14, 0], 0, 0],
        ['put', 'xe_dau_b', [B - 0.48, 0.024, -2.30], [0, 6, 0], 0, 0],
        ['put', 'xe_nhim_b', 'duaspot', [0, -8, 0], 0, 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 1 },
        { goc: 't4.c2', at: 'nhim', d: [0, 0.44, 0], tu: 2, den: 3 },
        { goc: 't4.c3', at: 'dau', d: [0, 0.46, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 0.04, 0.78, -1.62], yaw: -2, pitch: 5, dist: 4.8, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'pointAt', 'xe_nhim_b', true],
            ['emit', 'sparkle', 'duaspot', { n: 12, area: [0.22, 0.14, 0.16] }],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't4.l2',
          focus: { target: [B - 0.88, 0.72, -1.24], yaw: 3, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', 'dau', true],
            ['face', 'nhim', 'com'],
          ],
        },
        {
          goc: 't4.l3',
          focus: { target: [B - 0.36, 0.72, -1.22], yaw: -2, pitch: 5, dist: 4.0, fov: 41 },
          do: [
            ['pose', 'nhim', 'gasp', 'com', true],
            ['face', 'com', 'nhim'],
          ],
        },
        {
          goc: 't4.l4',
          focus: { target: [B - 0.62, 0.72, -1.24], yaw: 2, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'com', 'wave', 'dau', true],
            ['pose', 'nhim', 'idle', 'dau'],
          ],
        },
        {
          goc: 't4.l5',
          do: [
            ['pose', 'nhim', 'wave', 'dau', true],
            ['face', 'dau', 'nhim'],
          ],
          interactive: {
            type: 'pick',
            hint: '💛 Nhím nên nói gì với Đậu?',
            focus: { target: [B + 0.12, 0.76, -1.28], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
            options: [
              'Tớ chẳng sai gì đâu',
              'Đậu ơi, tớ xin lỗi cậu',
              'Mình nghỉ chơi đi',
            ],
            answer: 1,
            wrong: '🤔 Nhím đã tin lời nghe nói về Đậu, mình nói lời xin lỗi thật lòng nhé!',
            doneText: '💛 Đúng rồi! Nói thật và xin lỗi giúp hai bạn hiểu nhau hơn!',
            saiDo: [['pose', 'dau', 'gasp', 'nhim'], ['pose', 'com', 'wave', 'nhim']],
            onDone: [
              ['pose', 'nhim', 'wave', 'dau'],
              ['pose', 'dau', 'cheer', [B + 0.5, 2.5]],
              ['pose', 'com', 'clap', 'dau'],
              ['emit', 'sparkle', [B + 0.25, 1.02, -1.20], { n: 16, area: [0.45, 0.22, 0.14] }],
            ],
          },
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.56, 0.72, -1.26], yaw: -3, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'dau', 'wave', 'nhim', true],
            ['pose', 'nhim', 'idle', 'dau'],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B - 0.12, 0.80, -1.16], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [B - 0.2, 2.6], true],
            ['pose', 'com', 'cheer', [B - 0.5, 2.5]],
            ['pose', 'nhim', 'cheer', [B, 2.5]],
            ['pose', 'dau', 'cheer', [B + 0.5, 2.5]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Ai cũng là bạn (Trang 5, khu c — bãi cỏ dưới dù sọc xanh)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Ai cũng là bạn',
      camera: { target: [C + 0.16, 1.06, -1.55], yaw: 0, pitch: 4, dist: 6.7, fov: 41 },
      close: { target: [C - 0.22, 0.74, -1.35], yaw: 0, pitch: 5, dist: 4.9, fov: 41 },
      travelMs: 5300,
      startActors: {
        com: { x: C - 1.32, z: -1.16, yaw: 24 },
        nhim: { x: C - 0.48, z: -1.14, yaw: 14 },
        dau: { x: C + 0.36, z: -1.18, yaw: -16 },
        sao: { x: C - 0.88, y: 1.38, z: -0.66, yaw: 16 },
        kinhlup: { x: C - 0.04, y: 1.18, z: -2.06, yaw: -12 },
      },
      setup: [
        ['show', 'xe_com_c'],
        ['show', 'xe_nhim_c'],
        ['show', 'xe_dau_c'],
        ['show', 'co_caro_c'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'dau', d: [0, 0.46, 0], tu: 0, den: 1 },
        { goc: 't5.c2', at: 'nhim', d: [0, 0.44, 0], tu: 2, den: 2 },
        { goc: 't5.c3', at: 'kinhlup', d: [0, 0.42, 0], tu: 3, den: 4 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [
            ['pose', 'nhim', 'wave', 'com', true],
            ['face', 'com', 'nhim'],
            ['face', 'dau', 'nhim'],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C + 0.16, 0.72, -1.24], yaw: -3, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'dau', 'cheer', [C + 0.2, 2.4], true],
            ['face', 'nhim', 'dau'],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.65, 0.74, -1.24], yaw: 3, pitch: 5, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'com', 'wave', [C - 0.4, 2.5], true],
            ['pose', 'dau', 'clap', 'com'],
          ],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.18, 0.80, -1.62], yaw: 0, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'cheer', [C - 0.1, 2.6], true],
            ['pose', 'com', 'clap', 'kinhlup'],
          ],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 1.66, 0.66, -1.68], yaw: -8, pitch: 24, dist: 1.50, fov: 40 },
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
          goc: 't5.l6',
          focus: { target: [C + 1.66, 0.72, -1.68], yaw: -6, pitch: 20, dist: 1.78, fov: 40 },
          do: [
            ['show', 'sothamtu/viet1'],
            ['show', 'sothamtu/viet2'],
            ['show', 'sothamtu/dauan'],
            ['show', 'dauan'],
            ['put', 'dauan', { at: 'sothamtu', d: [0.04, 0.22, 0.02] }, [0, 0, 0], 0, 0],
            ['glow', 'dauan', 0.80, 600, 0.4],
            ['emit', 'sparkle', 'sothamtu', { ms: 1800, rate: 10, area: [0.24, 0.12, 0.14] }],
          ],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 1.15, 1.18, -1.55], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.05, 3.85, -4.35], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'nhim', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'dau', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.18, 0.96, -1.25], yaw: 0, pitch: 4, dist: 4.9, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C - 0.6, 2.6]],
            ['pose', 'nhim', 'cheer', [C - 0.2, 2.6]],
            ['pose', 'dau', 'wave', [C + 0.4, 2.6]],
            ['pose', 'kinhlup', 'cheer', [C, 2.6]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.16, 0.96, -1.25], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C - 0.6, 2.6]],
            ['pose', 'nhim', 'cheer', [C - 0.2, 2.6]],
            ['pose', 'dau', 'cheer', [C + 0.4, 2.6]],
            ['pose', 'sao', 'cheer', [C - 0.3, 2.6]],
            ['pose', 'kinhlup', 'cheer', [C, 2.6]],
            ['emit', 'confetti', [C - 0.2, 2.1, -0.8], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
