// Chương 6 · Chiếc Bút Mất Tích.
// Ba khu liền mạch: a lớp học mở mái ngói xanh (x -12) · b bảng treo tranh vẽ dở & ghế đá áo khoác (x 0) · c sân sau lớp học, băng ghế xin lỗi (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 6,
  id: 'thamtu-ch06',
  v: 1,
  icon: '✏️',
  lesson: 'Chưa có bằng chứng thì chưa trách bạn; dùng đồ xong nhớ cất đúng chỗ nhé!',
  cast: ['nhim', 'ti', 'may', 'bong'],
  props: {
    // Zone A props
    capnhim_a: { zone: 'a', model: 'capnhim', at: 'cap_a', rot: [0, 14, 0] },
    hopbut_a: { zone: 'a', model: 'hopbut', at: 'hopbut_a', rot: [0, -10, 0] },
    sachve_a: { zone: 'a', model: 'sachve', at: 'sachve_a', rot: [0, -18, 0] },
    tranhve_a: { zone: 'a', model: 'tranhve', at: 'tranhve_a', rot: [0, -8, 0] },
    aokhoac_a: { zone: 'a', model: 'aokhoac', at: 'aokhoac_a_spot', rot: [0, -18, 0], off: ['chammuc'] },
    // Zone B props
    tranhve_b: { zone: 'b', model: 'tranhve', at: 'tranh_b_spot', rot: [90, 0, 0] },
    capnhim_b: { zone: 'b', model: 'capnhim', at: 'cap_b_spot', rot: [0, 18, 0] },
    sachve_b: { zone: 'b', model: 'sachve', at: 'sach_mess', rot: [0, 26, 0] },
    quyenvo_b: { zone: 'b', model: 'quyenvo', at: 'vo_mess', rot: [0, -24, 0] },
    aokhoac: { zone: 'b', at: 'aokhoac_spot', rot: [0, 0, 0] },
    butsao: { zone: 'b', at: 'butsao_pocket', rot: [0, 0, -12], hidden: true },
    // Zone C props
    hopbut_c: { zone: 'c', model: 'hopbut', at: 'hopbut_c_spot', rot: [0, -4, 0] },
    butsao_c: { zone: 'c', model: 'butsao', at: { at: 'butsao_c_spot', d: [-0.08, 0.04, 0] }, rot: [0, 0, -84] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.9, -0.75, 10, 0.92],
    ['tulip', A + 3.9, -0.75, 0, 0.92],
    ['chauHoa', B - 3.8, -1.9, 12, 0.96],
    ['tulip', B + 4.1, -0.75, 0, 0.92],
    ['chauHoa', C - 3.8, -0.82, 10, 0.94],
    ['camTuCau', C + 3.9, -0.85, -10, 0.92],
  ],
  butterflies: [
    ['Hong', B - 2.4, 1.55, -0.75, 0.42, 0.85],
    ['Vang', B + 2.6, 1.62, -0.80, 0.42, 0.80],
  ],
  flocks: [{ model: 'chim', at: [1.5, 5.6, -9.2], r: [5.0, 0.4, 2.0], n: 6, v: 0.85, s: 2.3, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Bút sao mất tích (Trang 1, khu a, morning)
    {
      zone: 'a',
      light: 'morning',
      title: 'Bút sao mất tích',
      camera: { target: [A - 0.10, 1.24, -1.35], yaw: 0, pitch: 4, dist: 6.1, fov: 41 },
      close: { target: [A - 0.22, 0.88, -1.20], yaw: 0, pitch: 6, dist: 3.6, fov: 41 },
      startActors: {
        nhim: { x: A - 1.38, z: -1.04, yaw: 24 },
        com: { x: A - 0.42, z: -0.96, yaw: 14 },
        sao: { x: A + 0.14, y: 1.28, z: -0.44, yaw: -12 },
        ti: { x: A + 1.56, z: -0.96, yaw: -28 },
      },
      setup: [
        ['hide', 'aokhoac_a/chammuc'],
        ['show', 'capnhim_a'],
        ['show', 'hopbut_a'],
        ['show', 'sachve_a'],
        ['show', 'tranhve_a'],
      ],
      cham: [
        { goc: 't1.c1', at: 'nhim', d: [0, 0.44, 0], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'sao', d: [0, 0.30, 0], tu: 2, den: 3, pose: 'wave' },
        { goc: 't1.c3', at: 'ti', d: [0, 0.46, 0], tu: 4, den: 6 },
      ],
      beats: [
        { goc: 't1.l1', do: [['pose', 'nhim', 'bendPull', 'capnhim_a'], ['face', 'com', 'nhim']] },
        {
          goc: 't1.l2',
          focus: { target: [A - 1.08, 0.84, -1.22], yaw: 4, pitch: 7, dist: 3.0, fov: 40 },
          do: [['pose', 'nhim', 'gasp', [A - 0.9, 2.5], true], ['face', 'com', 'nhim']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.56, 0.86, -1.08], yaw: 0, pitch: 6, dist: 3.3, fov: 40 },
          do: [['pose', 'nhim', 'pointAt', 'ti', true], ['face', 'ti', 'nhim']],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 1.18, 0.84, -1.06], yaw: -4, pitch: 6, dist: 3.1, fov: 40 },
          do: [['pose', 'ti', 'wave', 'nhim', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't1.l5',
          focus: { target: [A + 1.48, 0.80, -1.04], yaw: -5, pitch: 8, dist: 2.7, fov: 40 },
          do: [['pose', 'ti', 'idle', [A + 1.56, 2.0], true]],
        },
        {
          goc: 't1.l6',
          focus: { target: [A - 0.68, 0.86, -1.06], yaw: 3, pitch: 6, dist: 3.1, fov: 40 },
          do: [['pose', 'com', 'wave', 'nhim', true], ['face', 'nhim', 'com']],
        },
        {
          goc: 't1.l7',
          focus: { target: [A - 0.08, 1.04, -1.16], yaw: 0, pitch: 5, dist: 3.6, fov: 41 },
          do: [['fly', 'sao', [A + 0.14, 1.28, -0.44], [A, 2.6], 1.3], ['pose', 'sao', 'cheer', [A, 2.6], true], ['pose', 'com', 'cheer', 'sao']],
        },
      ],
    },

    // ── Cảnh 2: Tờ tranh vẽ dở (Trang 2, khu a, day)
    {
      zone: 'a',
      light: 'day',
      title: 'Tờ tranh vẽ dở',
      camera: { target: [A + 0.05, 1.22, -1.35], yaw: 0, pitch: 4, dist: 6.2, fov: 41 },
      close: { target: [A + 0.42, 0.86, -1.32], yaw: 0, pitch: 6, dist: 3.8, fov: 41 },
      travelMs: 2200,
      startActors: {
        nhim: { x: A - 1.72, z: -1.10, yaw: 24 },
        may: { x: A - 0.96, z: -1.06, yaw: 20 },
        com: { x: A - 0.16, z: -1.02, yaw: 16 },
        sao: { x: A + 0.12, y: 1.28, z: -0.44, yaw: -10 },
        bong: { x: A + 0.64, z: -1.12, yaw: -18 },
        kinhlup: { x: A + 1.28, y: 1.06, z: -1.56, yaw: -16 },
        ti: { x: A + 1.94, z: -0.98, yaw: -28 },
      },
      setup: [
        ['hide', 'aokhoac_a/chammuc'],
        ['show', 'tranhve_a'],
        ['show', 'hopbut_a'],
        ['show', 'capnhim_a'],
      ],
      cham: [
        { goc: 't2.c1', at: 'bong', d: [0, 0.46, 0], tu: 0, den: 1 },
        { goc: 't2.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 2, den: 3 },
        { goc: 't2.c3', at: 'may', d: [0, 0.46, 0], tu: 4, den: 6 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A - 0.42, 0.86, -1.12], yaw: 4, pitch: 6, dist: 3.3, fov: 40 },
          do: [['pose', 'may', 'pointAt', 'tranhve_a', true], ['face', 'com', 'may']],
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 0.92, 0.78, -1.48], yaw: -4, pitch: 10, dist: 2.9, fov: 40 },
          do: [['pose', 'bong', 'pointAt', 'tranhve_a', true], ['face', 'com', 'bong'], ['emit', 'sparkle', 'tranhve_a', { n: 10, area: [0.16, 0.06, 0.12] }]],
        },
        {
          goc: 't2.l3',
          focus: { target: [A + 1.24, 0.88, -1.66], yaw: -6, pitch: 8, dist: 2.95, fov: 40 },
          do: [['fly', 'kinhlup', [A + 1.24, 0.96, -1.56], 'tranhve_a', 1.4], ['pose', 'kinhlup', 'wave', [A + 1.0, 2.2], true], ['emit', 'sparkle', 'tranhve_a', { n: 12, area: [0.14, 0.08, 0.12] }]],
        },
        {
          goc: 't2.l4',
          focus: { target: [A + 1.08, 0.96, -1.52], yaw: -3, pitch: 6, dist: 2.9, fov: 40 },
          do: [['pose', 'kinhlup', 'pointAt', 'tranhve_a', true], ['face', 'bong', 'kinhlup']],
        },
        {
          goc: 't2.l5',
          focus: { target: [A + 0.56, 0.86, -1.16], yaw: -3, pitch: 6, dist: 3.0, fov: 40 },
          do: [['pose', 'bong', 'holdShow', [A + 0.5, 2.4], true], ['face', 'com', 'bong']],
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.12, 0.86, -1.12], yaw: 2, pitch: 6, dist: 3.2, fov: 40 },
          do: [['pose', 'com', 'pointAt', 'tranhve_a', true], ['face', 'nhim', 'com']],
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 0.10, 1.02, -1.14], yaw: 0, pitch: 5, dist: 3.7, fov: 41 },
          do: [['pose', 'sao', 'cheer', [A, 2.6], true], ['pose', 'com', 'cheer', 'sao'], ['pose', 'may', 'wave', 'sao']],
        },
      ],
    },

    // ── Cảnh 3: Tìm bình tĩnh (Trang 3, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Tìm bình tĩnh',
      camera: { target: [B + 0.15, 1.18, -1.65], yaw: 0, pitch: 4, dist: 6.7, fov: 41 },
      close: { target: [B + 0.12, 0.86, -1.60], yaw: 0, pitch: 6, dist: 3.9, fov: 41 },
      travelMs: 5300,
      startActors: {
        nhim: { x: B - 2.68, z: -1.16, yaw: 26 },
        may: { x: B - 2.02, z: -1.08, yaw: 20 },
        com: { x: B - 1.38, z: -1.18, yaw: 18 },
        sao: { x: B - 0.10, y: 1.44, z: -1.12, yaw: -10 },
        bong: { x: B + 2.02, z: -1.16, yaw: -22 },
        kinhlup: { x: B + 0.86, y: 1.28, z: -2.02, yaw: -16 },
        ti: { x: B + 2.68, z: -1.08, yaw: -26 },
      },
      setup: [
        ['show', 'tranhve_b'],
        ['show', 'capnhim_b'],
        ['show', 'sachve_b'],
        ['show', 'quyenvo_b'],
        ['put', 'sachve_b', 'sach_mess', [0, 26, 0], 0, 0],
        ['put', 'quyenvo_b', 'vo_mess', [0, -24, 0], 0, 0],
        ['show', 'aokhoac'],
        ['hide', 'aokhoac/chammuc'],
        ['hide', 'butsao'],
        ['size', 'butsao', 0.05, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'com', d: [0, 0.44, 0], tu: 0, den: 0 },
        { goc: 't3.c2', at: 'bong', d: [0, 0.46, 0], tu: 2, den: 3 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 4, den: 6, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [['pose', 'nhim', 'bendPull', 'sachve_b'], ['face', 'may', 'nhim']],
        },
        {
          goc: 't3.l2',
          do: [['pose', 'com', 'wave', 'nhim', true]],
          interactive: {
            type: 'drag',
            strict: false,
            hint: '📚 Kéo sách vẽ và quyển vở xếp gọn lên ghế đá nhé!',
            doneText: '✨ Sách vở gọn gàng rồi, mình tìm bình tĩnh nha!',
            focus: { target: [B + 0.32, 0.48, -1.94], yaw: 0, pitch: 15, dist: 3.10, fov: 42 },
            items: [
              {
                prop: 'sachve_b',
                to: 'sach_ok',
                rot: [0, 0, 0],
                size: 86,
                goalSize: 72,
                snap: 52,
                grab: [0, 0.04, 0],
              },
              {
                prop: 'quyenvo_b',
                to: 'vo_ok',
                rot: [0, 0, 0],
                size: 86,
                goalSize: 72,
                snap: 52,
                grab: [0, 0.04, 0],
              },
            ],
            onDone: [
              ['emit', 'sparkle', { at: 'sach_ok', d: [0.31, 0.14, 0] }, { n: 14, area: [0.35, 0.10, 0.12] }],
              ['pose', 'com', 'clap', 'sach_ok'],
              ['pose', 'bong', 'cheer', 'vo_ok'],
            ],
          },
        },
        {
          goc: 't3.l3',
          focus: { target: [B + 0.35, 0.72, -1.85], yaw: 0, pitch: 8, dist: 4.1, fov: 41 },
          do: [
            ['put', 'sachve_b', 'sach_ok', [0, 0, 0], 0, 0],
            ['put', 'quyenvo_b', 'vo_ok', [0, 0, 0], 0, 0],
            ['pose', 'may', 'bendPull', 'capnhim_b'],
            ['pose', 'bong', 'pointAt', 'aokhoac'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 2.05, 0.86, -1.16], yaw: 4, pitch: 6, dist: 3.3, fov: 40 },
          do: [['pose', 'nhim', 'pointAt', 'ti', true], ['face', 'com', 'nhim']],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 0.35, 0.86, -1.30], yaw: 0, pitch: 5, dist: 5.4, fov: 41 },
          do: [['pose', 'bong', 'wave', 'nhim', true], ['face', 'nhim', 'bong']],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 2.15, 0.84, -1.18], yaw: 4, pitch: 6, dist: 3.2, fov: 40 },
          do: [['pose', 'nhim', 'gasp', 'bong', true]],
        },
        {
          goc: 't3.l7',
          focus: { target: [B - 0.12, 1.06, -1.32], yaw: 0, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'sao', 'cheer', [B, 2.6], true], ['emit', 'sparkle', 'sao', { n: 10, area: [0.18, 0.18, 0.12] }]],
        },
      ],
    },

    // ── Cảnh 4: Chấm mực xanh (Trang 4, khu b, day)
    {
      zone: 'b',
      light: 'day',
      title: 'Chấm mực xanh',
      camera: { target: [B + 0.30, 1.18, -1.68], yaw: 0, pitch: 4, dist: 6.4, fov: 41 },
      close: { target: [B + 0.65, 0.86, -1.56], yaw: 0, pitch: 6, dist: 3.8, fov: 41 },
      travelMs: 2200,
      startActors: {
        nhim: { x: B - 2.48, z: -1.16, yaw: 24 },
        may: { x: B - 1.82, z: -1.08, yaw: 20 },
        com: { x: B - 1.12, z: -1.18, yaw: 22 },
        sao: { x: B - 0.16, y: 1.44, z: -1.12, yaw: -10 },
        kinhlup: { x: B + 0.48, y: 1.16, z: -1.96, yaw: -10 },
        bong: { x: B + 1.56, z: -1.16, yaw: -18 },
        ti: { x: B + 2.34, z: -1.06, yaw: -22 },
      },
      setup: [
        ['show', 'tranhve_b'],
        ['show', 'capnhim_b'],
        ['show', 'sachve_b'],
        ['show', 'quyenvo_b'],
        ['put', 'sachve_b', 'sach_ok', [0, 0, 0], 0, 0],
        ['put', 'quyenvo_b', 'vo_ok', [0, 0, 0], 0, 0],
        ['show', 'aokhoac'],
        ['show', 'aokhoac/chammuc'],
        ['size', 'aokhoac/chammuc', 1, 0],
        ['hide', 'butsao'],
        ['size', 'butsao', 0.05, 0],
      ],
      cham: [
        { goc: 't4.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 1 },
        { goc: 't4.c3', at: 'ti', d: [0, 0.46, 0], tu: 2, den: 3 },
        { goc: 't4.c1', at: 'bong', d: [0, 0.46, 0], tu: 6, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 2.08, 0.80, -1.12], yaw: -6, pitch: 7, dist: 3.1, fov: 40 },
          do: [['pose', 'ti', 'idle', [B + 2.4, 1.8], true]],
        },
        {
          goc: 't4.l2',
          focus: { target: [B + 1.88, 0.86, -1.12], yaw: -4, pitch: 6, dist: 3.1, fov: 40 },
          do: [['pose', 'bong', 'reachTouch', 'ti', true], ['face', 'ti', 'bong']],
        },
        {
          goc: 't4.l3',
          focus: { target: [B + 2.18, 0.84, -1.10], yaw: -4, pitch: 6, dist: 2.9, fov: 40 },
          do: [['pose', 'ti', 'wave', 'bong', true]],
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 0.50, 0.88, -1.24], yaw: 0, pitch: 6, dist: 4.1, fov: 41 },
          do: [['pose', 'com', 'wave', 'ti', true], ['face', 'ti', 'com']],
        },
        {
          goc: 't4.l5',
          do: [['fly', 'kinhlup', [B + 0.36, 1.04, -1.92], 'aokhoac', 1.4], ['pose', 'kinhlup', 'pointAt', 'chammuc_spot', true]],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm soi tờ tranh ngôi sao và chấm mực xanh trên túi áo nhé!',
            doneText: '✨ Soi rõ chấm mực xanh trên túi áo khoác rồi!',
            focus: { target: [B - 0.24, 0.68, -2.06], yaw: 0, pitch: 12, dist: 3.30, fov: 42 },
            targets: [
              {
                at: { at: 'tranh_b_spot', d: [0, 0, 0.05] },
                size: 76,
                do: [
                  ['emit', 'sparkle', { at: 'tranh_b_spot', d: [0, 0, 0.08] }, { n: 12, area: [0.16, 0.16, 0.08] }],
                  ['fly', 'kinhlup', [B - 1.02, 1.18, -1.86], 'tranh_b_spot', 1.8],
                ],
              },
              {
                at: { at: 'chammuc_spot', d: [0, 0.01, 0.04] },
                size: 76,
                do: [
                  ['fly', 'kinhlup', [B + 0.38, 0.98, -1.92], 'chammuc_spot', 1.8],
                  ['glow', 'aokhoac/chammuc', 0.85, 700, 0],
                  ['emit', 'sparkle', 'chammuc_spot', { n: 14, area: [0.10, 0.10, 0.06] }],
                ],
              },
            ],
            onDone: [
              ['pose', 'bong', 'gasp', 'aokhoac'],
              ['pose', 'com', 'cheer', 'aokhoac'],
            ],
          },
        },
        {
          goc: 't4.l6',
          do: [['show', 'aokhoac/chammuc'], ['size', 'aokhoac/chammuc', 1, 0], ['fly', 'kinhlup', [B + 0.10, 1.18, -1.96], 'aokhoac', 1.2], ['pose', 'bong', 'reachTouch', 'aokhoac']],
          interactive: {
            type: 'swipe',
            hint: '✨ Gạt nhẹ miệng túi áo khoác để xem có gì bên trong nhé!',
            doneText: '🌟 Đầu bút ngôi sao xanh thò ra rồi!',
            at: { at: 'chammuc_spot', d: [0, 0.05, 0.04] },
            size: 165,
            strokes: 4,
            focus: { target: [B + 0.85, 0.78, -2.06], yaw: 0, pitch: 8, dist: 1.82, fov: 40 },
            each: [
              ['emit', 'sparkle', { at: 'butsao_pocket', d: [0, 0.06, 0.04] }, { n: 6, area: [0.08, 0.06, 0.06] }],
            ],
            onDone: [
              ['show', 'butsao'],
              ['put', 'butsao', { at: 'butsao_pocket', d: [0, 0.08, 0.015] }, [0, 0, -14], 450, 0.04],
              ['size', 'butsao', 1, 450, 0.08],
              ['emit', 'sparkle', { at: 'butsao_pocket', d: [0, 0.24, 0.04] }, { n: 16, area: [0.12, 0.12, 0.08] }],
              ['pose', 'bong', 'cheer', 'butsao'],
            ],
          },
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.92, 0.82, -1.78], yaw: -4, pitch: 6, dist: 2.8, fov: 40 },
          do: [
            ['show', 'aokhoac/chammuc'],
            ['show', 'butsao'],
            ['size', 'butsao', 1, 0],
            ['put', 'butsao', { at: 'butsao_pocket', d: [0, 0.08, 0.015] }, [0, 0, -14], 0, 0],
            ['pose', 'bong', 'cheer', 'butsao', true],
            ['pose', 'com', 'clap', 'butsao'],
            ['face', 'ti', 'butsao'],
          ],
        },
      ],
    },

    // ── Cảnh 5: Lời xin lỗi (Trang 5, khu c, golden)
    {
      zone: 'c',
      light: 'golden',
      title: 'Lời xin lỗi',
      camera: { target: [C - 0.05, 1.22, -1.52], yaw: 0, pitch: 4, dist: 6.2, fov: 41 },
      close: { target: [C - 0.05, 0.88, -1.42], yaw: 0, pitch: 6, dist: 3.8, fov: 41 },
      travelMs: 5300,
      startActors: {
        nhim: { x: C - 1.62, z: -1.10, yaw: 24 },
        com: { x: C - 0.82, z: -1.06, yaw: 14 },
        sao: { x: C - 0.34, y: 1.36, z: -0.44, yaw: -12 },
        ti: { x: C - 0.04, z: -1.08, yaw: -22 },
        kinhlup: { x: C + 1.48, y: 1.24, z: -1.78, yaw: -16 },
      },
      setup: [
        ['show', 'hopbut_c'],
        ['show', 'butsao_c'],
        ['put', 'butsao_c', { at: 'butsao_c_spot', d: [-0.08, 0.04, 0] }, [0, 0, -84], 0, 0],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c2', at: 'kinhlup', d: [0, 0.42, 0], tu: 0, den: 1 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 2, den: 3, pose: 'cheer' },
        { goc: 't5.c1', at: 'nhim', d: [0, 0.44, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'com', 'holdShow', 'nhim'], ['face', 'nhim', 'com']],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 1.38, 0.84, -1.16], yaw: 5, pitch: 6, dist: 3.1, fov: 40 },
          do: [['pose', 'nhim', 'gasp', [C - 1.1, 2.2], true], ['face', 'com', 'nhim']],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.82, 0.86, -1.12], yaw: 0, pitch: 6, dist: 3.6, fov: 40 },
          do: [['pose', 'nhim', 'reachTouch', 'ti', true], ['face', 'ti', 'nhim']],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.24, 0.86, -1.12], yaw: -4, pitch: 6, dist: 3.2, fov: 40 },
          do: [['pose', 'ti', 'wave', 'nhim', true], ['pose', 'nhim', 'cheer', 'ti']],
        },
        {
          goc: 't5.l5',
          do: [['pose', 'com', 'pointAt', 'hopbut_c', true]],
          interactive: {
            type: 'drag',
            hint: '✏️ Kéo chiếc bút sao xanh cất gọn vào hộp bút nhé!',
            doneText: '🎉 Bút sao xanh đã nằm gọn trong hộp rồi!',
            focus: { target: [C + 0.92, 0.66, -1.78], yaw: -6, pitch: 19, dist: 1.92, fov: 40 },
            items: [{
              prop: 'butsao_c',
              to: { at: 'hopbut_c_spot', d: [-0.10, 0.048, 0.01] },
              rot: [0, 0, -88],
              size: 86,
              goalSize: 78,
              snap: 52,
              grab: [0.08, 0.02, 0],
            }],
            onDone: [
              ['emit', 'sparkle', { at: 'hopbut_c_spot', d: [0, 0.12, 0.04] }, { n: 14, area: [0.14, 0.10, 0.08] }],
              ['pose', 'nhim', 'cheer', 'hopbut_c'],
              ['pose', 'com', 'clap', 'hopbut_c'],
            ],
          },
        },
        {
          goc: 't5.l6',
          focus: { target: [C - 0.98, 0.84, -1.16], yaw: 4, pitch: 6, dist: 3.4, fov: 40 },
          do: [
            ['put', 'butsao_c', { at: 'hopbut_c_spot', d: [-0.10, 0.048, 0.01] }, [0, 0, -88], 0, 0],
            ['pose', 'nhim', 'cheer', 'hopbut_c', true],
            ['pose', 'ti', 'clap', 'nhim'],
          ],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 1.12, 1.06, -1.66], yaw: -4, pitch: 5, dist: 3.2, fov: 40 },
          do: [['pose', 'kinhlup', 'cheer', [C + 0.5, 2.5], true], ['pose', 'com', 'cheer', 'kinhlup']],
        },
        {
          goc: 't5.l8',
          focus: { target: [C + 1.24, 0.64, -1.76], yaw: -6, pitch: 24, dist: 1.65, fov: 40 },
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
          goc: 't5.l9',
          focus: { target: [C + 0.95, 1.34, -1.52], yaw: 0, pitch: 2, dist: 5.5, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'nhim', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'ti', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C + 0.05, 0.98, -1.20], yaw: 0, pitch: 5, dist: 4.3, fov: 41 },
          do: [['hide', 'trangbay'], ['pose', 'nhim', 'cheer', [C, 3]], ['pose', 'com', 'cheer', [C, 3]], ['pose', 'ti', 'wave', [C, 3]], ['pose', 'kinhlup', 'cheer', [C, 3]]],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.05, 0.96, -1.20], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'nhim', 'clap', [C, 3]],
            ['pose', 'com', 'cheer', [C, 3]],
            ['pose', 'ti', 'cheer', [C, 3]],
            ['pose', 'sao', 'cheer', [C, 3]],
            ['pose', 'kinhlup', 'cheer', [C, 3]],
            ['emit', 'confetti', [C + 0.10, 2.0, -0.8], { n: 28, area: [1.0, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
