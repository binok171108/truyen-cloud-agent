// Chương 16 · Khói Bốc Lên Từ Bếp.
// Ba khu liền mạch:
//   a: Quán mì Bác Tanaka mái ngói cong, rèm vải xanh (x -12)
//   b: Vỉa hè rộng có ghế đá và cây xanh bên ngoài (x 0)
//   c: Góc vỉa hè an toàn có trụ nước cứu hỏa xa & bàn Sổ Thám Tử (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 16,
  id: 'thamtu-ch16',
  v: 1,
  icon: '🍜',
  lesson: 'Thấy khói thì báo người lớn ngay, không tự dập, cúi thấp đi ra ngoài và không bao giờ quay vào lấy đồ!',
  cast: ['tanaka', 'ti'],
  props: {
    chao: { zone: 'a', at: 'chaospot', rot: [0, -16, 0] },
    truyen: { zone: 'a', at: 'truyenspot', rot: [0, 14, 0] },
    cocnuoc: { zone: 'a', at: 'cocspot', rot: [0, 0, 0] },
    muiten: { zone: 'a', at: [A + 0.12, 0.08, -1.42], rot: [0, -24, 0], hidden: true },
    dienthoai: { zone: 'b', at: [B - 0.98, 0.65, -1.10], hold: { socket: 'FRONT', offset: [0, 0.04, 0.18] }, hidden: true },
    xecuuhoa: { zone: 'b', at: [B - 4.4, 0.015, -3.55], rot: [0, 0, 0], hidden: true },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -12, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.85, -0.82, 10, 0.94],
    ['tulip', A + 3.95, -0.82, -6, 0.94],
    ['chauHoa', B - 3.65, -0.85, 10, 0.95],
    ['tulip', B + 3.75, -0.85, -8, 0.94],
    ['chauHoa', C - 3.75, -0.82, 10, 0.95],
    ['camTuCau', C + 3.85, -0.82, -10, 0.94],
  ],
  butterflies: [
    ['Vang', A - 2.6, 1.56, -0.82, 0.42, 0.85],
    ['Hong', B - 2.4, 1.62, -0.92, 0.45, 0.82],
    ['Xanh', C + 2.4, 1.58, -0.86, 0.42, 0.82],
  ],
  flocks: [{ model: 'chim', at: [0.0, 5.9, -9.4], r: [5.6, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Trưa ở Quán mì (Trang 1, khu a, day)
    {
      zone: 'a',
      light: 'day',
      title: 'Trưa ở Quán mì',
      camera: { target: [A + 0.08, 1.30, -1.52], yaw: 0, pitch: 3, dist: 7.2, fov: 41 },
      close: { target: [A + 0.18, 0.88, -1.62], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      startActors: {
        tanaka: { x: A - 0.36, z: -1.78, yaw: 20 },
        com: { x: A + 1.08, z: -2.62, yaw: -16, taban: 0.48 },
        ti: { x: A + 1.98, z: -2.62, yaw: -22, taban: 0.48 },
        sao: { x: A + 0.28, y: 1.38, z: -0.92, yaw: -12 },
      },
      setup: [
        ['stop', 'smoke'],
        ['show', 'chao'],
        ['put', 'chao', 'chaospot', [0, -16, 0], 0, 0],
        ['show', 'truyen'],
        ['put', 'truyen', 'truyenspot', [0, 14, 0], 0, 0],
        ['show', 'cocnuoc'],
        ['put', 'cocnuoc', 'cocspot', [0, 0, 0], 0, 0],
        ['hide', 'muiten'],
      ],
      cham: [
        { goc: 't1.c2', at: 'tanaka', d: [0, 0.72, 0], tu: 1, den: 2 },
        { goc: 't1.c1', at: 'chaospot', d: [0, 0.28, 0], tu: 4, den: 4 },
        { goc: 't1.c3', at: 'com', d: [0, 0.56, 0], tu: 5, den: 5 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['pose', 'tanaka', 'wave', [A - 0.1, 2.4]],
            ['pose', 'com', 'idle', [A + 0.4, 2.4]],
            ['pose', 'ti', 'idle', [A + 0.8, 2.4]],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.22, 0.90, -1.78], yaw: 3, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['pose', 'tanaka', 'wave', [A + 0.2, 2.4], true],
            ['face', 'com', 'tanaka'],
            ['face', 'ti', 'tanaka'],
          ],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.36, 0.94, -1.96], yaw: 2, pitch: 4, dist: 5.2, fov: 41 },
          do: [
            ['pose', 'tanaka', 'reachTouch', [A - 1.15, -0.35]],
            ['emit', 'steam', { at: 'chaospot', d: [0, 0.14, 0] }, { n: 8, area: [0.14, 0.08, 0.14] }],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 1.48, 0.86, -2.25], yaw: -4, pitch: 5, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'ti', 'cheer', [A + 1.3, 2.4], true],
            ['face', 'com', 'ti'],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 0.92, 1.00, -2.08], yaw: 2, pitch: 4, dist: 5.3, fov: 41 },
          do: [
            ['emit', 'smoke', { at: 'chaospot', d: [0, 0.16, 0] }, { loop: true, rate: 10, area: [0.16, 0.08, 0.16], id: 'khoi_bep', zone: 'a' }],
            ['pose', 'tanaka', 'gasp', [A - 0.4, 2.4]],
            ['face', 'com', 'chao'],
            ['face', 'ti', 'chao'],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.18, 0.94, -1.58], yaw: 2, pitch: 5, dist: 4.8, fov: 41 },
          do: [
            ['fly', 'sao', [A + 0.28, 1.38, -0.92], [A - 0.2, 2.4], 1.2],
            ['pose', 'sao', 'pointAt', 'chao', true],
            ['face', 'com', 'sao'],
          ],
        },
        {
          goc: 't1.l7',
          do: [
            ['pose', 'com', 'pointAt', 'tanaka', true],
            ['pose', 'ti', 'gasp', [A + 1.2, 2.4]],
          ],
          interactive: {
            type: 'tap',
            hint: '📣 Chạm vào Bác Tanaka để báo chảo bốc khói nhé!',
            doneText: '✅ Giỏi lắm! Thấy khói là báo người lớn ngay!',
            focus: { target: [A + 0.18, 0.94, -1.78], yaw: 2, pitch: 4, dist: 5.2, fov: 41 },
            targets: [
              {
                at: { at: 'tanaka', d: [0, 0.72, 0.14] },
                size: 92,
                do: [
                  ['emit', 'sparkle', { at: 'tanaka', d: [0, 1.18, 0.10] }, { n: 14, area: [0.18, 0.12, 0.12] }],
                  ['pose', 'tanaka', 'gasp', [A + 0.1, 2.4]],
                ],
              },
            ],
            onDone: [
              ['pose', 'com', 'wave', 'tanaka'],
              ['pose', 'tanaka', 'wave', [A + 0.2, 2.4]],
            ],
          },
        },
      ],
    },

    // ── Cảnh 2: Không tự dập (Trang 2, khu a, golden)
    {
      zone: 'a',
      light: 'golden',
      title: 'Không tự dập',
      camera: { target: [A + 0.08, 1.30, -1.52], yaw: 0, pitch: 3, dist: 7.2, fov: 41 },
      close: { target: [A + 0.18, 0.88, -1.62], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
      travelMs: 2200,
      startActors: {
        tanaka: { x: A - 0.36, z: -1.78, yaw: 20 },
        com: { x: A + 1.08, z: -2.62, yaw: -16, taban: 0.48 },
        ti: { x: A + 1.98, z: -2.62, yaw: -22, taban: 0.48 },
        sao: { x: A + 0.28, y: 1.38, z: -0.92, yaw: -12 },
        kinhlup: { x: A - 1.38, y: 1.24, z: -1.86, yaw: 14 },
      },
      setup: [
        ['stop', 'smoke'],
        ['show', 'chao'],
        ['show', 'truyen'],
        ['put', 'truyen', 'truyenspot', [0, 14, 0], 0, 0],
        ['show', 'cocnuoc'],
        ['put', 'cocnuoc', 'cocspot', [0, 0, 0], 0, 0],
        ['hide', 'muiten'],
        ['emit', 'smoke', { at: 'chaospot', d: [0, 0.20, 0] }, { loop: true, rate: 12, area: [0.24, 0.12, 0.20], id: 'khoi_bep2', zone: 'a' }],
      ],
      cham: [
        { goc: 't2.c1', at: 'chaospot', d: [0, 0.44, 0], tu: 0, den: 0 },
        { goc: 't2.c2', at: 'com', d: [0, 0.56, 0], tu: 1, den: 1 },
        { goc: 't2.c3', at: 'kinhlup', d: [0, 0.40, 0], tu: 3, den: 3 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A - 0.18, 0.92, -1.78], yaw: 3, pitch: 4, dist: 5.0, fov: 41 },
          do: [['pose', 'tanaka', 'wave', [A + 0.2, 2.4], true], ['face', 'com', 'tanaka']],
        },
        {
          goc: 't2.l2',
          focus: { target: [A + 1.48, 0.84, -2.20], yaw: -4, pitch: 5, dist: 4.2, fov: 41 },
          do: [['pose', 'ti', 'pointAt', 'cocnuoc', true], ['face', 'com', 'ti']],
        },
        {
          goc: 't2.l3',
          do: [['pose', 'com', 'wave', 'ti', true], ['face', 'ti', 'com']],
          interactive: {
            type: 'pick',
            hint: '🤔 Thấy khói trong bếp, hai bạn nên làm gì?',
            focus: { target: [A + 1.25, 0.92, -2.18], yaw: -2, pitch: 5, dist: 4.9, fov: 41 },
            options: ['Lấy cốc nước tự dập', 'Không tự dập, ra ngoài', 'Đứng lại gần xem'],
            answer: 1,
            wrong: 'Khói lửa là việc của người lớn, mình không tự dập nhé!',
            doneText: '✅ Đúng rồi! Không tự dập, mình đi ra ngoài thôi!',
            saiDo: [['pose', 'ti', 'gasp', [A + 1.2, 2.4]], ['pose', 'com', 'wave', 'ti']],
            onDone: [
              ['pose', 'com', 'cheer', [A + 0.6, 2.4]],
              ['pose', 'ti', 'idle', 'com'],
              ['pose', 'tanaka', 'clap', [A + 0.2, 2.4]],
            ],
          },
        },
        {
          goc: 't2.l4',
          focus: { target: [A - 0.92, 1.06, -1.96], yaw: 2, pitch: 4, dist: 5.0, fov: 41 },
          do: [
            ['appear', 'kinhlup', [A - 1.38, 1.24, -1.86], [A - 0.6, 2.4]],
            ['emit', 'sparkle', [A - 1.38, 1.30, -1.76], { n: 12, area: [0.18, 0.14, 0.10] }],
            ['pose', 'kinhlup', 'pointAt', [A - 1.4, -0.5], true],
            ['emit', 'smoke', { at: 'chaospot', d: [0, 0.85, 0.20] }, { loop: true, rate: 10, area: [0.65, 0.16, 0.35], id: 'khoi_cao', zone: 'a' }],
          ],
        },
        {
          goc: 't2.l5',
          do: [
            ['show', 'muiten'],
            ['pose', 'com', 'bendPull', [A + 0.4, 2.4]],
            ['pose', 'ti', 'bendPull', [A + 1.2, 2.4]],
          ],
          interactive: {
            type: 'path',
            hint: '➡️ Kéo mũi tên xanh dẫn hai bạn cúi thấp ra cửa nhé!',
            doneText: '🌟 Giỏi lắm! Cả hai đã ra sát cửa an toàn!',
            prop: 'muiten',
            path: [
              [A + 0.15, 0.10, -1.32],
              [A + 0.72, 0.10, -0.96],
              [A + 1.45, 0.10, -0.62],
              [A + 2.15, 0.10, -0.35],
            ],
            rest: [0, 0.5],
            grab: [0, 0.10, 0],
            tol: 86,
            size: 92,
            focus: { target: [A + 1.05, 0.58, -0.95], yaw: -2, pitch: 10, dist: 4.5, fov: 41 },
            onDone: [
              ['emit', 'sparkle', [A + 2.15, 0.36, -0.35], { n: 14, area: [0.24, 0.18, 0.18] }],
              ['walk', 'com', [A + 0.35, -0.58], [A + 3.0, -0.2], 1.7],
              ['walk', 'ti', [A + 1.25, -0.58], [A + 3.2, -0.2], 1.7],
            ],
          },
        },
        {
          goc: 't2.l6',
          focus: { target: [A + 0.18, 0.94, -1.48], yaw: 0, pitch: 4, dist: 6.2, fov: 41 },
          do: [
            ['hide', 'muiten'],
            ['pose', 'tanaka', 'pointAt', [A + 2.8, 0.0], true],
            ['walk', 'com', [A + 0.35, -0.58], [A + 2.8, 0.0], 1.8],
            ['walk', 'ti', [A + 1.25, -0.58], [A + 3.2, 0.0], 1.8],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 0.18, 0.94, -1.48], yaw: 0, pitch: 4, dist: 6.2, fov: 41 },
          do: [
            ['hide', 'muiten'],
            ['fly', 'sao', [A + 0.85, 1.38, -0.55], [A + 2.6, 0.2], 1.4],
            ['pose', 'sao', 'cheer', [A + 1.6, 1.8], true],
            ['face', 'com', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Đứng ngoài vỉa hè (Trang 3, khu b, golden)
    {
      zone: 'b',
      light: 'golden',
      title: 'Đứng ngoài vỉa hè',
      camera: { target: [B + 0.05, 1.24, -1.55], yaw: 0, pitch: 3, dist: 6.7, fov: 41 },
      close: { target: [B + 0.05, 0.86, -1.35], yaw: 0, pitch: 4, dist: 4.7, fov: 41 },
      travelMs: 5300,
      startActors: {
        tanaka: { x: B - 1.02, z: -1.32, yaw: 20 },
        com: { x: B + 0.04, z: -1.12, yaw: -8 },
        ti: { x: B + 1.04, z: -1.32, yaw: -22 },
        sao: { x: B - 0.50, y: 1.38, z: -0.70, yaw: 16 },
        kinhlup: { x: B + 0.58, y: 1.16, z: -2.02, yaw: -14 },
      },
      setup: [
        ['stop', 'smoke'],
        ['hide', 'muiten'],
        ['hide', 'xecuuhoa'],
        ['hide', 'dienthoai'],
        ['emit', 'smoke', 'khoixa', { loop: true, rate: 5, area: [0.32, 0.14, 0.24], id: 'khoi_xa', zone: 'b' }],
      ],
      cham: [
        { goc: 't3.c1', at: 'tanaka', d: [0, 0.72, 0], tu: 1, den: 2 },
        { goc: 't3.c2', at: 'kinhlup', d: [0, 0.40, 0], tu: 3, den: 4 },
        { goc: 't3.c3', at: 'ti', d: [0, 0.52, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [
            ['pose', 'tanaka', 'idle', [B - 0.2, 2.4]],
            ['pose', 'com', 'idle', [B, 2.4]],
            ['pose', 'ti', 'idle', [B + 0.2, 2.4]],
          ],
        },
        {
          goc: 't3.l2',
          focus: { target: [B - 0.62, 0.92, -1.28], yaw: 4, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['show', 'dienthoai'],
            ['hold', 'tanaka', 'dienthoai'],
            ['pose', 'tanaka', 'holdShow', [B - 0.4, 2.4], true],
            ['face', 'com', 'tanaka'],
            ['face', 'ti', 'tanaka'],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.78, 0.94, -1.28], yaw: 5, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['show', 'dienthoai'],
            ['hold', 'tanaka', 'dienthoai'],
            ['pose', 'tanaka', 'holdShow', [B - 0.6, 2.4], true],
            ['emit', 'sparkle', { at: 'tanaka', d: [0.12, 0.74, 0.24] }, { n: 8, area: [0.12, 0.12, 0.10] }],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 0.28, 1.08, -1.12], yaw: 2, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'sao', 'cheer', [B - 0.2, 2.4], true],
            ['pose', 'tanaka', 'idle', [B - 0.2, 2.4]],
          ],
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.22, 1.04, -1.85], yaw: 4, pitch: 4, dist: 5.4, fov: 41 },
          do: [
            ['pose', 'kinhlup', 'pointAt', 'khoixa', true],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 0.46, 0.86, -1.24], yaw: -2, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['drop', 'tanaka'],
            ['hide', 'dienthoai'],
            ['pose', 'com', 'wave', 'ti', true],
            ['face', 'ti', 'com'],
          ],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.15, 0.88, -1.28], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'ti', 'idle', 'tanaka', true],
            ['pose', 'tanaka', 'reachTouch', [B - 0.4, 2.0]],
          ],
        },
      ],
    },

    // ── Cảnh 4: Không quay vào lấy đồ (Trang 4, khu b, golden)
    {
      zone: 'b',
      light: 'golden',
      title: 'Không quay vào lấy đồ',
      camera: { target: [B + 0.05, 1.24, -1.55], yaw: 0, pitch: 3, dist: 6.7, fov: 41 },
      close: { target: [B + 0.05, 0.86, -1.35], yaw: 0, pitch: 4, dist: 4.7, fov: 41 },
      travelMs: 2000,
      startActors: {
        tanaka: { x: B - 1.02, z: -1.32, yaw: 20 },
        com: { x: B + 0.04, z: -1.12, yaw: -8 },
        ti: { x: B + 1.04, z: -1.32, yaw: -22 },
        sao: { x: B - 0.50, y: 1.38, z: -0.70, yaw: 16 },
        kinhlup: { x: B + 0.58, y: 1.16, z: -2.02, yaw: -14 },
      },
      setup: [
        ['stop', 'smoke'],
        ['hide', 'dienthoai'],
        ['hide', 'xecuuhoa'],
        ['put', 'xecuuhoa', [B - 5.4, 0.015, -3.62], [0, 14, 0], 0, 0],
        ['glow', 'xecuuhoa/denxe', 0.0, 0],
        ['emit', 'smoke', 'khoixa', { loop: true, rate: 4, area: [0.28, 0.14, 0.22], id: 'khoi_xa4', zone: 'b' }],
      ],
      cham: [
        { goc: 't4.c1', at: 'com', d: [0, 0.56, 0], tu: 0, den: 1 },
        { goc: 't4.c2', at: 'tanaka', d: [0, 0.72, 0], tu: 3, den: 4 },
        { goc: 't4.c3', at: 'xecuuhoa', d: [0, 0.76, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          focus: { target: [B + 0.65, 0.86, -1.28], yaw: -3, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'ti', 'gasp', [B + 0.5, 2.4], true], ['face', 'com', 'ti']],
        },
        {
          goc: 't4.l2',
          focus: { target: [B + 0.55, 0.86, -1.28], yaw: -2, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'ti', 'pointAt', 'khoixa', true], ['face', 'com', 'ti'], ['face', 'tanaka', 'ti']],
        },
        {
          goc: 't4.l3',
          do: [['pose', 'com', 'wave', 'ti', true], ['face', 'ti', 'com']],
          interactive: {
            type: 'pick',
            hint: '📖 Tí quên truyện tranh trong quán. Làm sao đây?',
            focus: { target: [B + 0.12, 0.88, -1.28], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
            options: ['Chạy vào lấy truyện', 'Bỏ lại, đứng ngoài yên', 'Nhờ bạn chạy vào'],
            answer: 1,
            wrong: 'Đừng quay vào! Truyện mất mua lại được, người mới quý nhất.',
            doneText: '✅ Đúng rồi! Đã ra ngoài rồi thì không quay vào lấy đồ!',
            saiDo: [['pose', 'com', 'wave', 'ti'], ['pose', 'ti', 'gasp', [B + 0.5, 2.4]]],
            onDone: [
              ['pose', 'com', 'cheer', [B + 0.1, 2.4]],
              ['pose', 'tanaka', 'clap', 'com'],
              ['pose', 'ti', 'idle', 'com'],
            ],
          },
        },
        {
          goc: 't4.l4',
          focus: { target: [B - 0.52, 0.90, -1.30], yaw: 3, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'tanaka', 'wave', 'ti', true], ['face', 'ti', 'tanaka']],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 0.42, 0.86, -1.28], yaw: -2, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'ti', 'idle', [B + 0.2, 2.4], true], ['pose', 'com', 'clap', 'ti']],
        },
        {
          goc: 't4.l6',
          focus: { target: [B - 1.15, 0.98, -2.25], yaw: 6, pitch: 4, dist: 6.2, fov: 41 },
          do: [
            ['show', 'xecuuhoa'],
            ['put', 'xecuuhoa', 'xecuuhoaspot', [0, 14, 0], 1200, 0],
            ['glow', 'xecuuhoa/denxe', 0.90, 500, 0.2, '#ffe066'],
            ['emit', 'sparkle', { at: 'xecuuhoaspot', d: [0.40, 0.88, 0] }, { n: 12, area: [0.22, 0.14, 0.18] }],
            ['face', 'com', [B - 0.8, 2.4]],
            ['face', 'tanaka', [B - 1.5, 1.4]],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B - 0.65, 0.96, -1.95], yaw: 3, pitch: 4, dist: 6.2, fov: 41 },
          do: [
            ['stop', 'smoke'],
            ['show', 'xecuuhoa'],
            ['put', 'xecuuhoa', 'xecuuhoaspot', [0, 14, 0], 0, 0],
            ['glow', 'xecuuhoa/denxe', 0.55, 0],
            ['pose', 'tanaka', 'cheer', [B - 0.5, 2.4]],
            ['pose', 'com', 'cheer', [B + 0.2, 2.4]],
            ['pose', 'ti', 'cheer', [B + 0.6, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Mọi người an toàn (Trang 5, khu c, dusk)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Mọi người an toàn',
      camera: { target: [C - 0.05, 1.24, -1.55], yaw: 0, pitch: 3, dist: 6.9, fov: 41 },
      close: { target: [C + 0.05, 0.88, -1.35], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
      travelMs: 5400,
      startActors: {
        tanaka: { x: C - 1.05, z: -1.26, yaw: 24 },
        com: { x: C - 0.02, z: -1.14, yaw: 12 },
        ti: { x: C + 0.94, z: -1.26, yaw: -18 },
        sao: { x: C - 0.52, y: 1.38, z: -0.70, yaw: 16 },
        kinhlup: { x: C + 0.48, y: 1.16, z: -2.04, yaw: -14 },
      },
      setup: [
        ['stop', 'smoke'],
        ['hide', 'xecuuhoa'],
        ['show', 'truyen'],
        ['put', 'truyen', 'truyenspot_c', [0, 14, 0], 0, 0],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'tanaka', d: [0, 0.72, 0], tu: 0, den: 1 },
        { goc: 't5.c2', at: 'ti', d: [0, 0.52, 0], tu: 2, den: 2 },
        { goc: 't5.c3', at: 'kinhlup', d: [0, 0.40, 0], tu: 3, den: 4 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [
            ['pose', 'tanaka', 'wave', [C - 0.3, 2.4]],
            ['pose', 'com', 'idle', [C + 0.1, 2.4]],
            ['pose', 'ti', 'idle', [C + 0.5, 2.4]],
          ],
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.45, 0.90, -1.26], yaw: 3, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'tanaka', 'clap', [C - 0.2, 2.4], true], ['pose', 'com', 'wave', [C + 0.1, 2.4]]],
        },
        {
          goc: 't5.l3',
          focus: { target: [C + 1.15, 0.86, -1.55], yaw: -4, pitch: 5, dist: 4.6, fov: 41 },
          do: [
            ['pose', 'ti', 'cheer', [C + 0.9, 2.4], true],
            ['emit', 'sparkle', 'truyenspot_c', { n: 10, area: [0.16, 0.12, 0.14] }],
            ['face', 'tanaka', [C - 0.3, 2.4]],
          ],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 0.18, 1.00, -1.68], yaw: -2, pitch: 4, dist: 4.7, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', [C + 0.1, 2.4], true], ['pose', 'com', 'clap', 'kinhlup']],
        },
        {
          goc: 't5.l5',
          focus: { target: [C - 0.08, 0.88, -1.24], yaw: 2, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'com', 'wave', [C, 2.4], true], ['pose', 'sao', 'cheer', [C, 2.4]]],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 2.04, 0.68, -1.88], yaw: -8, pitch: 22, dist: 1.56, fov: 40 },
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
          focus: { target: [C + 1.05, 1.12, -1.45], yaw: 0, pitch: 2, dist: 5.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -4.4], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'ti', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'tanaka', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Mấy câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C - 0.05, 0.96, -1.24], yaw: 0, pitch: 4, dist: 5.2, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C - 0.1, 3]],
            ['pose', 'tanaka', 'wave', [C - 0.5, 3]],
            ['pose', 'ti', 'cheer', [C + 0.5, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C - 0.05, 0.96, -1.24], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C - 0.1, 3]],
            ['pose', 'tanaka', 'cheer', [C - 0.5, 3]],
            ['pose', 'ti', 'cheer', [C + 0.5, 3]],
            ['pose', 'sao', 'cheer', [C - 0.2, 3]],
            ['pose', 'kinhlup', 'cheer', [C + 0.2, 3]],
            ['emit', 'confetti', [C - 0.05, 2.1, -0.8], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
