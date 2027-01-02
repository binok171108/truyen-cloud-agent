// Chương 13 · Khi Bạn Bè Cãi Nhau.
// Ba khu liền mạch:
//   a: Phòng khách nhà Én, thảm dệt xanh kem & tháp gỗ đổ (x -12)
//   b: Góc lắng nghe từng bạn, bàn gỗ & tách trà (x 0)
//   c: Bàn xếp tháp mới vững chắc & Sổ Thám Tử (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 13,
  id: 'thamtu-ch13',
  v: 1,
  icon: '🧱',
  lesson: 'Khi bạn bè cãi nhau, hãy nghe từng bạn nói, hỏi bạn thấy thế nào rồi cùng tìm cách thật công bằng nhé!',
  cast: ['en', 'khoai', 'bong'],
  props: {
    // Zone a: precarious tall wooden tower (tiny block at bottom!)
    khoibe: { zone: 'a', at: 'thap_a', rot: [0, 6, 0] },
    khoixanh_a: { zone: 'a', model: 'khoixanh', at: { at: 'thap_a', d: [0, 0.09, 0] }, rot: [0, -8, 0] },
    khoicam_a: { zone: 'a', model: 'khoicam', at: { at: 'thap_a', d: [0, 0.21, 0] }, rot: [0, 12, 0] },
    khoivang_a: { zone: 'a', model: 'khoivang', at: { at: 'thap_a', d: [0, 0.32, 0] }, rot: [0, -5, 0] },
    khoito_a: { zone: 'a', model: 'khoito', at: 'khoito_a', rot: [0, -24, 0] },
    khoitop_a: { zone: 'a', model: 'khoitop', at: { at: 'thap_a', d: [0, 0.44, 0] }, rot: [0, 4, 0], hidden: true },

    // Zone b: listening table tea set + tiny block clue
    amtra: { zone: 'b', at: 'amtraspot', rot: [0, -18, 0] },
    tachtra: { zone: 'b', at: 'tach1', rot: [0, 12, 0] },
    tachtra2: { zone: 'b', model: 'tachtra', at: 'tach2', rot: [0, -10, 0] },
    tachtra3: { zone: 'b', model: 'tachtra', at: 'tach3', rot: [0, 22, 0] },
    khoibe_b: { zone: 'b', model: 'khoibe', at: 'khoibe_b', rot: [0, -14, 0] },
    somanhmoi: { zone: 'a', at: 'so_b', rot: [0, -16, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.20] }, hidden: true },

    // Zone c: sturdy new wooden tower (double-wide base!) + Sổ Thám Tử
    khoito1: { zone: 'c', model: 'khoito', at: 'thap_base_l', rot: [0, 0, 0] },
    khoito2: { zone: 'c', model: 'khoito', at: 'stage_to', rot: [0, -14, 0] },
    khoixanh_c: { zone: 'c', model: 'khoixanh', at: 'thap_mid_l', rot: [0, 0, 0], hidden: true },
    khoivang_c: { zone: 'c', model: 'khoivang', at: 'thap_mid_r', rot: [0, 0, 0], hidden: true },
    khoicam_c: { zone: 'c', model: 'khoicam', at: 'thap_upper', rot: [0, 0, 0], hidden: true },
    khoitop_c: { zone: 'c', model: 'khoitop', at: 'stage_nho', rot: [0, 12, 0] },

    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.7, -0.78, 10, 0.94],
    ['tulip', A + 3.9, -0.80, 0, 0.94],
    ['chauHoa', B - 3.6, -0.86, 12, 0.94],
    ['tulip', B + 3.8, -0.84, -8, 0.94],
    ['chauHoa', C - 3.7, -0.82, 10, 0.94],
    ['camTuCau', C + 3.9, -0.86, -10, 0.94],
  ],
  butterflies: [
    ['Hong', A - 2.6, 1.50, -0.85, 0.42, 0.85],
    ['Vang', B + 2.4, 1.56, -0.85, 0.45, 0.82],
    ['Xanh', C - 2.4, 1.50, -0.75, 0.42, 0.80],
  ],
  flocks: [{ model: 'chim', at: [-1.0, 5.8, -9.2], r: [5.5, 0.4, 2.0], n: 6, v: 0.84, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Tháp khối đổ rồi! (Trang 1, khu a)
    {
      zone: 'a',
      light: 'morning',
      title: 'Tháp khối đổ rồi!',
      camera: { target: [A + 0.0, 1.18, -1.32], yaw: 0, pitch: 4, dist: 6.2, fov: 42 },
      close: { target: [A + 0.0, 0.72, -1.24], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      startActors: {
        com: { x: A - 1.66, z: -0.94, yaw: 30 },
        en: { x: A - 0.78, z: -1.24, yaw: 24 },
        khoai: { x: A + 0.80, z: -1.24, yaw: -24 },
        sao: { x: A + 0.36, y: 1.36, z: -0.46, yaw: -16 },
      },
      setup: [
        ['show', 'khoibe'],
        ['put', 'khoibe', 'thap_a', [0, 6, 0], 0, 0],
        ['show', 'khoixanh_a'],
        ['put', 'khoixanh_a', { at: 'thap_a', d: [0, 0.09, 0] }, [0, -8, 0], 0, 0],
        ['show', 'khoicam_a'],
        ['put', 'khoicam_a', { at: 'thap_a', d: [0, 0.21, 0] }, [0, 12, 0], 0, 0],
        ['show', 'khoivang_a'],
        ['put', 'khoivang_a', { at: 'thap_a', d: [0, 0.32, 0] }, [0, -5, 0], 0, 0],
        ['show', 'khoito_a'],
        ['put', 'khoito_a', 'khoito_a', [0, -24, 0], 0, 0],
        ['hide', 'khoitop_a'],
        ['hide', 'somanhmoi'],
      ],
      cham: [
        { goc: 't1.c1', at: 'thap_a', d: [-0.42, 0.18, -0.44], tu: 3, den: 3 },
        { goc: 't1.c2', at: 'en', d: [0, 0.56, 0], tu: 4, den: 4 },
        { goc: 't1.c3', at: 'khoai', d: [0, 0.56, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['pose', 'com', 'wave', [A - 0.6, 2.4]],
            ['pose', 'en', 'cheer', 'thap_a'],
            ['pose', 'khoai', 'clap', 'thap_a'],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.32, 0.72, -1.28], yaw: 4, pitch: 5, dist: 3.6, fov: 41 },
          do: [
            ['pose', 'en', 'pointAt', 'thap_a', true],
            ['face', 'khoai', 'en'],
          ],
        },
        {
          goc: 't1.l3',
          do: [
            ['pose', 'en', 'reachTouch', 'thap_a', true],
            ['face', 'com', 'thap_a'],
          ],
          interactive: {
            type: 'tap',
            hint: '🧱 Chạm đặt khối cuối lên đỉnh tháp gỗ nhé!',
            doneText: '😮 Ôi! Tháp lắc lư rồi đổ tung xuống thảm!',
            focus: { target: [A + 0.0, 0.64, -1.28], yaw: 0, pitch: 8, dist: 3.65, fov: 41 },
            targets: [{
              at: { at: 'thap_a', d: [0, 0.52, 0] },
              size: 82,
              do: [
                ['show', 'khoitop_a'],
                ['put', 'khoitop_a', { at: 'thap_a', d: [0, 0.44, 0] }, [0, 4, 0], 0, 0],
                ['turn', 'khoibe', [0, 6, 8], 180, [0, 6, 0]],
                ['turn', 'khoixanh_a', [0, -8, -10], 200, [0, -8, 0]],
                ['turn', 'khoicam_a', [0, 12, 12], 220, [0, 12, 0]],
                ['turn', 'khoivang_a', [0, -5, -14], 240, [0, -5, 0]],
                ['delay', 240, ['put', 'khoibe', { at: 'thap_a', d: [-0.04, 0, -0.42] }, [0, 32, 0], 380, 0.10]],
                ['delay', 250, ['put', 'khoixanh_a', { at: 'thap_a', d: [-0.42, 0, -0.44] }, [0, -42, 0], 420, 0.14]],
                ['delay', 260, ['put', 'khoicam_a', { at: 'thap_a', d: [0.34, 0, -0.40] }, [0, 28, 0], 440, 0.16]],
                ['delay', 270, ['put', 'khoivang_a', { at: 'thap_a', d: [0.06, 0, -0.66] }, [0, -54, 0], 460, 0.18]],
                ['delay', 280, ['put', 'khoitop_a', { at: 'thap_a', d: [0.64, 0, -0.42] }, [0, 38, 0], 480, 0.22]],
                ['delay', 320, ['pose', 'en', 'gasp', 'thap_a']],
                ['delay', 320, ['pose', 'khoai', 'gasp', 'thap_a']],
              ],
            }],
            onDone: [
              ['pose', 'com', 'gasp', 'thap_a'],
              ['emit', 'sparkle', 'thap_a', { n: 10, area: [0.35, 0.18, 0.28] }],
            ],
          },
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.14, 0.60, -1.24], yaw: -3, pitch: 8, dist: 4.1, fov: 41 },
          do: [
            ['show', 'khoitop_a'],
            ['put', 'khoibe', { at: 'thap_a', d: [-0.04, 0, -0.42] }, [0, 32, 0], 0, 0],
            ['put', 'khoixanh_a', { at: 'thap_a', d: [-0.42, 0, -0.44] }, [0, -42, 0], 0, 0],
            ['put', 'khoicam_a', { at: 'thap_a', d: [0.34, 0, -0.40] }, [0, 28, 0], 0, 0],
            ['put', 'khoivang_a', { at: 'thap_a', d: [0.06, 0, -0.66] }, [0, -54, 0], 0, 0],
            ['put', 'khoitop_a', { at: 'thap_a', d: [0.64, 0, -0.42] }, [0, 38, 0], 0, 0],
            ['pose', 'khoai', 'pointAt', 'en', true],
            ['face', 'com', 'khoai'],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 0.18, 0.66, -1.22], yaw: 3, pitch: 6, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'en', 'pointAt', 'khoai', true],
            ['face', 'com', 'en'],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.0, 0.68, -1.20], yaw: 0, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'en', 'bendPull', [A - 2.4, -1.2], true],
            ['pose', 'khoai', 'bendPull', [A + 2.4, -1.2], true],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.12, 0.88, -1.04], yaw: 0, pitch: 3, dist: 4.4, fov: 41 },
          do: [
            ['fly', 'sao', [A + 0.28, 1.38, -0.44], [A + 0.0, 2.8], 1.4],
            ['pose', 'sao', 'wave', [A + 0.0, 2.8], true],
            ['pose', 'com', 'idle', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 2: Nghe từng bạn một (Trang 2, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Nghe từng bạn một',
      camera: { target: [A + 0.0, 1.18, -1.32], yaw: 0, pitch: 4, dist: 6.2, fov: 42 },
      close: { target: [A + 0.0, 0.72, -1.20], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: A - 1.66, z: -0.94, yaw: 28 },
        en: { x: A - 0.78, z: -1.24, yaw: 18 },
        khoai: { x: A + 0.80, z: -1.24, yaw: -22 },
        sao: { x: A + 0.36, y: 1.36, z: -0.48, yaw: -16 },
      },
      setup: [
        ['show', 'khoibe'],
        ['put', 'khoibe', { at: 'thap_a', d: [-0.04, 0, -0.42] }, [0, 32, 0], 0, 0],
        ['show', 'khoixanh_a'],
        ['put', 'khoixanh_a', { at: 'thap_a', d: [-0.42, 0, -0.44] }, [0, -42, 0], 0, 0],
        ['show', 'khoicam_a'],
        ['put', 'khoicam_a', { at: 'thap_a', d: [0.34, 0, -0.40] }, [0, 28, 0], 0, 0],
        ['show', 'khoivang_a'],
        ['put', 'khoivang_a', { at: 'thap_a', d: [0.06, 0, -0.66] }, [0, -54, 0], 0, 0],
        ['show', 'khoito_a'],
        ['put', 'khoito_a', 'khoito_a', [0, -24, 0], 0, 0],
        ['show', 'khoitop_a'],
        ['put', 'khoitop_a', { at: 'thap_a', d: [0.64, 0, -0.42] }, [0, 38, 0], 0, 0],
        ['hide', 'somanhmoi'],
      ],
      cham: [
        { goc: 't2.c1', at: 'bong', d: [0, 0.56, 0], tu: 1, den: 1 },
        { goc: 't2.c2', at: 'en', d: [0, 0.56, 0], tu: 3, den: 4 },
        { goc: 't2.c3', at: 'thap_a', d: [0.34, 0.18, -0.40], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't2.l1',
          do: [
            ['show', 'somanhmoi'],
            ['enter', 'bong', [A + 1.58, -0.92], [A + 0.4, 2.2]],
            ['delay', 650, ['hold', 'bong', 'somanhmoi']],
            ['delay', 750, ['pose', 'bong', 'holdShow', [A + 0.4, 2.2], true]],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [A - 0.12, 0.72, -1.14], yaw: 2, pitch: 4, dist: 4.9, fov: 41 },
          do: [
            ['pose', 'com', 'wave', [A - 0.2, 2.6], true],
            ['face', 'en', [A - 0.6, 2.4]],
            ['face', 'khoai', [A + 0.2, 2.4]],
          ],
        },
        {
          goc: 't2.l3',
          do: [
            ['pose', 'bong', 'pointAt', 'en', true],
            ['face', 'com', 'en'],
          ],
          interactive: {
            type: 'tap',
            hint: '👂 Chạm bạn Én để lắng nghe Én nói trước nhé!',
            doneText: '💛 Mình cùng chăm chú nghe Én chia sẻ nào!',
            focus: { target: [A - 0.36, 0.68, -1.20], yaw: 2, pitch: 4, dist: 4.4, fov: 41 },
            targets: [{
              at: { at: 'en', d: [0, 0.46, 0] },
              size: 86,
              do: [
                ['emit', 'sparkle', { at: 'en', d: [0, 0.56, 0] }, { n: 12, area: [0.16, 0.16, 0.12] }],
                ['pose', 'en', 'wave', [A - 0.4, 2.6], true],
              ],
            }],
            onDone: [
              ['pose', 'com', 'clap', 'en'],
              ['pose', 'bong', 'clap', 'en'],
            ],
          },
        },
        {
          goc: 't2.l4',
          focus: { target: [A - 0.86, 0.68, -1.20], yaw: 4, pitch: 5, dist: 3.7, fov: 41 },
          do: [
            ['pose', 'en', 'bendPull', [A - 0.4, 2.6], true],
            ['delay', 900, ['pose', 'en', 'idle', [A - 0.4, 2.6], true]],
          ],
        },
        {
          goc: 't2.l5',
          focus: { target: [A - 0.18, 0.72, -1.16], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'khoai', 'wave', 'en'],
            ['pose', 'com', 'pointAt', [A - 0.4, 2.4], true],
          ],
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 0.46, 0.72, -1.12], yaw: 3, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'com', 'wave', 'en', true],
            ['face', 'en', 'com'],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [A - 0.22, 0.70, -1.18], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'en', 'cheer', [A - 0.2, 2.6], true],
            ['pose', 'com', 'clap', 'en'],
            ['pose', 'sao', 'cheer', 'en'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Đến lượt Khoai (Trang 3, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Đến lượt Khoai',
      camera: { target: [B + 0.0, 1.18, -1.36], yaw: 0, pitch: 4, dist: 6.2, fov: 42 },
      close: { target: [B + 0.0, 0.72, -1.26], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      travelMs: 5300,
      carry: ['somanhmoi'],
      startActors: {
        com: { x: B - 1.56, z: -0.84, yaw: 26 },
        en: { x: B - 0.74, z: -0.96, yaw: 20 },
        khoai: { x: B + 0.68, z: -0.98, yaw: -22 },
        bong: { x: B + 1.54, z: -0.84, yaw: -26 },
        sao: { x: B - 0.38, y: 1.36, z: -0.44, yaw: 14 },
      },
      setup: [
        ['show', 'amtra'],
        ['show', 'tachtra'],
        ['show', 'tachtra2'],
        ['show', 'tachtra3'],
        ['show', 'khoibe_b'],
        ['put', 'khoibe_b', 'khoibe_b', [0, -14, 0], 0, 0],
        ['show', 'somanhmoi'],
        ['hold', 'bong', 'somanhmoi'],
      ],
      cham: [
        { goc: 't3.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 5, den: 6 },
        { goc: 't3.c2', at: 'khoai', d: [0, 0.56, 0], tu: 1, den: 2 },
        { goc: 't3.c3', at: 'khoibe_b', d: [0, 0.14, 0], tu: 3, den: 4 },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [
            ['pose', 'bong', 'pointAt', 'khoai', true],
            ['face', 'com', 'khoai'],
          ],
          interactive: {
            type: 'tap',
            hint: '👂 Giờ chạm bạn Khoai để nghe Khoai chia sẻ nhé!',
            doneText: '💙 Hai bạn đều được lắng nghe công bằng!',
            focus: { target: [B + 0.42, 0.68, -1.16], yaw: -2, pitch: 4, dist: 4.3, fov: 41 },
            targets: [{
              at: { at: 'khoai', d: [0, 0.46, 0] },
              size: 86,
              do: [
                ['emit', 'sparkle', { at: 'khoai', d: [0, 0.56, 0] }, { n: 12, area: [0.16, 0.16, 0.12] }],
                ['pose', 'khoai', 'wave', [B + 0.2, 2.6], true],
              ],
            }],
            onDone: [
              ['pose', 'com', 'clap', 'khoai'],
              ['pose', 'en', 'idle', 'khoai'],
            ],
          },
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.46, 0.68, -1.18], yaw: -3, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['pose', 'khoai', 'bendPull', [B + 0.1, 2.4], true],
            ['delay', 900, ['pose', 'khoai', 'idle', [B + 0.1, 2.4], true]],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.18, 0.72, -1.12], yaw: 2, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'com', 'wave', 'khoai', true],
            ['face', 'khoai', 'com'],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.34, 0.68, -1.32], yaw: -2, pitch: 6, dist: 4.1, fov: 41 },
          do: [
            ['pose', 'khoai', 'cheer', [B + 0.1, 2.6], true],
            ['face', 'en', 'khoai'],
          ],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 0.04, 0.72, -1.56], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['appear', 'kinhlup', [B + 0.04, 1.14, -2.18], 'khoibe_b'],
            ['emit', 'sparkle', 'khoibe_b', { n: 14, area: [0.16, 0.14, 0.14] }],
            ['pose', 'kinhlup', 'pointAt', 'khoibe_b', true],
          ],
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 0.04, 0.80, -1.48], yaw: 0, pitch: 3, dist: 4.9, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'wave', [B + 0.0, 2.8], true],
            ['face', 'en', 'kinhlup'],
            ['face', 'khoai', 'kinhlup'],
          ],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.0, 0.88, -1.24], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['fly', 'sao', [B - 0.30, 1.38, -0.44], [B, 2.8], 1.4],
            ['pose', 'sao', 'cheer', [B, 2.8], true],
          ],
        },
      ],
    },

    // ── Cảnh 4: Ai thắng, ai thua? (Trang 4, khu b)
    {
      zone: 'b',
      light: 'golden',
      title: 'Ai thắng, ai thua?',
      camera: { target: [B + 0.0, 1.18, -1.36], yaw: 0, pitch: 4, dist: 6.2, fov: 42 },
      close: { target: [B + 0.0, 0.72, -1.26], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      travelMs: 2200,
      carry: ['somanhmoi'],
      startActors: {
        com: { x: B - 1.56, z: -0.84, yaw: 26 },
        en: { x: B - 0.74, z: -0.96, yaw: 20 },
        khoai: { x: B + 0.68, z: -0.98, yaw: -22 },
        bong: { x: B + 1.54, z: -0.84, yaw: -26 },
        sao: { x: B - 0.32, y: 1.38, z: -0.44, yaw: 14 },
        kinhlup: { x: B + 0.08, y: 1.14, z: -2.18, yaw: -12 },
      },
      setup: [
        ['show', 'amtra'],
        ['show', 'tachtra'],
        ['show', 'tachtra2'],
        ['show', 'tachtra3'],
        ['show', 'khoibe_b'],
        ['show', 'somanhmoi'],
        ['hold', 'bong', 'somanhmoi'],
      ],
      cham: [
        { goc: 't4.c1', at: 'en', d: [0, 0.56, 0], tu: 4, den: 4 },
        { goc: 't4.c2', at: 'khoai', d: [0, 0.56, 0], tu: 5, den: 5 },
        { goc: 't4.c3', at: 'bong', d: [0, 0.56, 0], tu: 6, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B - 0.42, 0.68, -1.16], yaw: 3, pitch: 5, dist: 4.0, fov: 41 },
          do: [['pose', 'en', 'gasp', [B - 0.6, 2.4], true]],
        },
        {
          goc: 't4.l2',
          focus: { target: [B + 0.0, 0.68, -1.16], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'en', 'bendPull', [B - 2.6, -1.0], true],
            ['pose', 'khoai', 'bendPull', [B + 2.6, -1.0], true],
          ],
        },
        {
          goc: 't4.l3',
          focus: { target: [B - 0.36, 0.72, -1.12], yaw: 2, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['pose', 'com', 'wave', [B + 0.0, 2.6], true],
            ['face', 'en', 'com'],
            ['face', 'khoai', 'com'],
          ],
        },
        {
          goc: 't4.l4',
          do: [
            ['pose', 'bong', 'holdShow', [B + 0.4, 2.6], true],
            ['face', 'en', 'bong'],
            ['face', 'khoai', 'bong'],
          ],
          interactive: {
            type: 'pick',
            hint: '🤝 Kết hợp ý của Én và Khoai thế nào cho vừa cao vừa chắc?',
            focus: { target: [B + 0.0, 0.74, -1.24], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
            options: [
              'Chỉ xếp thật cao thôi',
              'Khối to dưới, nhỏ trên',
              'Nghỉ chơi luôn nhé',
            ],
            answer: 1,
            wrong: '🤔 Mình chọn cách vừa cao vừa chắc để cả hai bạn cùng vui nhé!',
            doneText: '✨ Tuyệt vời! Khối to ở dưới thật chắc, khối nhỏ ở trên thật cao!',
            onDone: [
              ['pose', 'bong', 'cheer', [B + 0.2, 2.6]],
              ['pose', 'com', 'clap', [B, 2.6]],
              ['pose', 'sao', 'cheer', [B, 2.6]],
              ['emit', 'sparkle', [B + 0.0, 1.05, -0.95], { n: 14, area: [0.28, 0.16, 0.12] }],
            ],
          },
        },
        {
          goc: 't4.l5',
          focus: { target: [B - 0.12, 0.70, -1.14], yaw: 2, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'en', 'wave', 'khoai', true],
            ['face', 'khoai', 'en'],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.12, 0.70, -1.14], yaw: -2, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'khoai', 'wave', 'en', true],
            ['pose', 'en', 'idle', 'khoai'],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.0, 0.80, -1.10], yaw: 0, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [B, 2.8], true],
            ['pose', 'en', 'cheer', [B, 2.8]],
            ['pose', 'khoai', 'cheer', [B, 2.8]],
            ['pose', 'com', 'clap', [B, 2.8]],
            ['pose', 'bong', 'clap', [B, 2.8]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Tháp vừa cao vừa chắc (Trang 5, khu c)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Tháp vừa cao vừa chắc',
      camera: { target: [C - 0.10, 1.18, -1.42], yaw: 0, pitch: 3, dist: 6.4, fov: 42 },
      close: { target: [C - 0.62, 0.72, -1.48], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      travelMs: 5400,
      carry: ['somanhmoi'],
      startActors: {
        com: { x: C - 1.96, z: -0.86, yaw: 28 },
        en: { x: C - 1.32, z: -2.28, yaw: 22 },
        khoai: { x: C - 0.44, z: -2.28, yaw: -20 },
        bong: { x: C + 0.42, z: -0.84, yaw: -24 },
        sao: { x: C - 1.48, y: 1.38, z: -0.52, yaw: 22 },
        kinhlup: { x: C + 0.08, y: 1.18, z: -2.18, yaw: -14 },
      },
      setup: [
        ['show', 'khoito1'],
        ['put', 'khoito1', 'thap_base_l', [0, 0, 0], 0, 0],
        ['show', 'khoito2'],
        ['size', 'khoito2', 1, 0],
        ['put', 'khoito2', 'stage_to', [0, -14, 0], 0, 0],
        ['hide', 'khoixanh_c'],
        ['hide', 'khoivang_c'],
        ['hide', 'khoicam_c'],
        ['show', 'khoitop_c'],
        ['size', 'khoitop_c', 1, 0],
        ['put', 'khoitop_c', 'stage_nho', [0, 12, 0], 0, 0],
        ['show', 'somanhmoi'],
        ['hold', 'bong', 'somanhmoi'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'en', d: [0, 0.56, 0], tu: 1, den: 2 },
        { goc: 't5.c2', at: 'khoai', d: [0, 0.56, 0], tu: 3, den: 4 },
        { goc: 't5.c3', at: 'sao', d: [0.28, -0.18, 0], tu: 6, den: 8 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [
            ['face', 'en', 'banthap'],
            ['face', 'khoai', 'banthap'],
          ],
          interactive: {
            type: 'drag',
            hint: '🧱 Kéo khối to xuống đáy trước, rồi kéo khối đỉnh lên trên nhé!',
            doneText: '🎉 Tháp mới vừa cao vừa vững chắc rồi!',
            focus: { target: [C - 0.92, 0.56, -1.56], yaw: 0, pitch: 9, dist: 2.35, fov: 42 },
            items: [
              {
                prop: 'khoito2',
                g: 0,
                to: 'thap_base_r',
                rot: [0, 0, 0],
                size: 68,
                goalSize: 64,
                snap: 52,
                grab: [0, 0.07, 0],
                do: [
                  ['emit', 'sparkle', 'thap_base_r', { n: 10, area: [0.18, 0.10, 0.14] }],
                  ['show', 'khoixanh_c'],
                  ['put', 'khoixanh_c', 'thap_mid_l', [0, 0, 0], 260, 0.10],
                  ['show', 'khoivang_c'],
                  ['put', 'khoivang_c', 'thap_mid_r', [0, 0, 0], 340, 0.12],
                  ['show', 'khoicam_c'],
                  ['put', 'khoicam_c', 'thap_upper', [0, 0, 0], 420, 0.14],
                ],
              },
              {
                prop: 'khoitop_c',
                g: 1,
                to: 'thap_peak',
                rot: [0, 0, 0],
                size: 68,
                goalSize: 64,
                snap: 52,
                grab: [0, 0.07, 0],
                do: [
                  ['emit', 'sparkle', 'thap_peak', { n: 14, area: [0.18, 0.14, 0.14] }],
                ],
              },
            ],
            onDone: [
              ['pose', 'en', 'cheer', 'banthap'],
              ['pose', 'khoai', 'cheer', 'banthap'],
              ['pose', 'com', 'clap', 'banthap'],
            ],
          },
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.88, 0.68, -1.78], yaw: 0, pitch: 5, dist: 3.9, fov: 41 },
          do: [
            ['put', 'khoito2', 'thap_base_r', [0, 0, 0], 0, 0],
            ['show', 'khoixanh_c'],
            ['put', 'khoixanh_c', 'thap_mid_l', [0, 0, 0], 0, 0],
            ['show', 'khoivang_c'],
            ['put', 'khoivang_c', 'thap_mid_r', [0, 0, 0], 0, 0],
            ['show', 'khoicam_c'],
            ['put', 'khoicam_c', 'thap_upper', [0, 0, 0], 0, 0],
            ['put', 'khoitop_c', 'thap_peak', [0, 0, 0], 0, 0],
            ['pose', 'en', 'cheer', [C - 0.9, 2.2], true],
            ['pose', 'khoai', 'cheer', [C - 0.9, 2.2], true],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.68, 0.70, -1.56], yaw: 2, pitch: 3, dist: 4.9, fov: 41 },
          do: [
            ['pose', 'en', 'wave', [C - 0.8, 2.4], true],
            ['face', 'khoai', 'en'],
          ],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.36, 0.80, -1.56], yaw: -2, pitch: 3, dist: 5.1, fov: 41 },
          do: [
            ['fly', 'kinhlup', [C + 0.06, 1.18, -2.14], [C - 0.2, 2.6], 1.2],
            ['pose', 'kinhlup', 'cheer', [C - 0.2, 2.6], true],
          ],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.36, 0.74, -1.32], yaw: -4, pitch: 4, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'bong', 'holdShow', [C + 0.8, 2.4], true],
            ['delay', 520, ['drop', 'bong']],
            ['delay', 560, ['put', 'somanhmoi', 'somanhmoi_c', [0, -16, 0], 450, 0.10]],
            ['delay', 1020, ['pose', 'bong', 'clap', 'somanhmoi_c']],
          ],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 1.44, 0.73, -1.58], yaw: -10, pitch: 24, dist: 1.56, fov: 40 },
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
          focus: { target: [C + 0.35, 1.32, -1.42], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.72, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.6, 3.9, -5.0], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.5, 2.5]]],
            ['delay', 1200, ['pose', 'en', 'wave', [C + 2.5, 2.5]]],
            ['delay', 1200, ['pose', 'khoai', 'wave', [C + 2.5, 2.5]]],
            ['delay', 1200, ['pose', 'bong', 'wave', [C + 2.5, 2.5]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.56, 0.88, -1.36], yaw: 0, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C - 0.6, 3]],
            ['pose', 'en', 'cheer', [C - 0.6, 3]],
            ['pose', 'khoai', 'cheer', [C - 0.6, 3]],
            ['pose', 'bong', 'wave', [C - 0.6, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.48, 0.86, -1.36], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C - 0.6, 3]],
            ['pose', 'en', 'cheer', [C - 0.6, 3]],
            ['pose', 'khoai', 'cheer', [C - 0.6, 3]],
            ['pose', 'bong', 'cheer', [C - 0.6, 3]],
            ['pose', 'sao', 'cheer', [C - 0.6, 3]],
            ['pose', 'kinhlup', 'cheer', [C - 0.6, 3]],
            ['emit', 'confetti', [C - 0.48, 2.0, -0.7], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
