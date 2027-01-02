// Chương 5 · Vụ Án Chai Nước Lạ.
// Ba khu liền mạch: a Công viên 1 - góc sân chơi ghế đá (x -12) · b luống cây quả đỏ cảnh báo & ghế đá vườn (x 0) · c bếp nhà Cốm & bàn Sổ Thám Tử (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 5,
  id: 'thamtu-ch05',
  v: 1,
  icon: '🧴',
  lesson: 'Đồ ăn, nước uống lạ hay quả ngoài vườn tuyệt đối không nếm — hãy hỏi người lớn trước nhé!',
  cast: ['ti', 'dau', 'me'],
  props: {
    chaila: { zone: 'a', at: 'chailaspot', rot: [0, -14, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    sach: { zone: 'a', at: 'sachspot_a', rot: [0, 14, 0], hold: { socket: 'FRONT', offset: [0, 0.06, 0.24] } },
    quado: { zone: 'b', at: 'quadospot', rot: [0, 6, 0] },
    hopsua: { zone: 'b', at: 'hopsuaspot', rot: [0, 10, 0] },
    quachuoi: { zone: 'b', at: 'quachuoispot', rot: [0, -8, 0] },
    tuime: { zone: 'b', at: 'tuimespot', rot: [0, -16, 0] },
    binhloc: { zone: 'c', at: 'binhlocspot', rot: [0, -12, 0] },
    cocnuoc: { zone: 'c', at: 'coc1' },
    cocnuoc2: { zone: 'c', model: 'cocnuoc', at: 'coc2' },
    cocnuoc3: { zone: 'c', model: 'cocnuoc', at: 'coc3' },
    hopthuoc: { zone: 'c', at: 'hopthuocspot', rot: [0, 0, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['tulip', A - 3.6, -0.78, 0, 0.92],
    ['camTuCau', A + 3.8, -0.82, -10, 0.95],
    ['chauHoa', B - 3.6, -1.85, 10, 0.95],
    ['tulip', B + 4.2, -0.78, 0, 0.92],
    ['chauHoa', C - 3.5, -0.78, 10, 0.92],
    ['camTuCau', C + 3.8, -0.82, -12, 0.95],
  ],
  butterflies: [
    ['Hong', A - 2.4, 1.4, -0.9, 0.42, 0.85],
    ['Vang', B - 0.8, 1.4, -1.2, 0.48, 0.8],
  ],
  flocks: [{ model: 'chim', at: [-2.0, 5.8, -9], r: [5.5, 0.4, 2.0], n: 6, v: 0.85, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Chai nước không nhãn (Trang 1, khu a)
    {
      zone: 'a',
      light: 'morning',
      title: 'Chai nước không nhãn',
      camera: { target: [A + 0.22, 1.24, -1.38], yaw: 0, pitch: 2, dist: 6.5, fov: 42 },
      close: { target: [A + 0.10, 0.68, -1.22], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
      startActors: {
        dau: { x: A - 1.66, z: -0.68, yaw: 24 },
        ti: { x: A - 0.44, z: -1.04, yaw: 10 },
        com: { x: A + 0.52, z: -0.84, yaw: -16 },
        me: { x: A + 2.06, z: -1.56, yaw: -22 },
        sao: { x: A + 0.04, y: 1.24, z: -0.34, yaw: -8 },
      },
      setup: [
        ['show', 'chaila'],
        ['put', 'chaila', 'chailaspot', [0, -14, 0], 0, 0],
        ['show', 'sach'],
        ['put', 'sach', 'sachspot_a', [0, 14, 0], 0, 0],
      ],
      cham: [
        { goc: 't1.c1', at: 'com', d: [0, 0.46, 0], tu: 0 },
        { goc: 't1.c2', at: 'dau', d: [0, 0.46, 0], tu: 0 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [
            ['pose', 'dau', 'cheer', [A - 1.2, 2.4]],
            ['pose', 'ti', 'wave', [A - 0.2, 2.5]],
            ['pose', 'com', 'idle', [A + 0.4, 2.5]],
          ],
        },
        {
          goc: 't1.l2',
          focus: { target: [A + 1.88, 0.86, -1.68], yaw: -5, pitch: 2, dist: 3.45, fov: 41 },
          do: [
            ['hold', 'me', 'sach'],
            ['pose', 'me', 'holdShow', [A + 1.6, 2.4], true],
            ['face', 'com', [A + 0.8, 2.4]],
          ],
        },
        {
          goc: 't1.l3',
          focus: { target: [A - 0.56, 0.62, -1.32], yaw: 4, pitch: 5, dist: 3.6, fov: 41 },
          do: [
            ['walk', 'ti', [A - 0.52, -1.46], [A - 0.3, 2.2], 1.4],
            ['pose', 'ti', 'pointAt', 'chaila', true],
            ['delay', 650, ['face', 'ti', [A - 0.2, 2.2]]],
            ['face', 'dau', [A - 1.2, 2.2]],
            ['face', 'com', [A + 0.3, 2.2]],
          ],
        },
        {
          goc: 't1.l4',
          focus: { target: [A - 0.92, 0.32, -1.62], yaw: 5, pitch: 10, dist: 1.98, fov: 40 },
          do: [
            ['emit', 'sparkle', 'chaila', { n: 8, area: [0.08, 0.14, 0.08] }],
          ],
        },
        {
          goc: 't1.l5',
          focus: { target: [A - 0.48, 0.64, -1.36], yaw: 4, pitch: 4, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'ti', 'cheer', [A - 0.2, 2.4], true],
            ['face', 'com', [A + 0.2, 2.4]],
          ],
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.02, 0.64, -1.16], yaw: -3, pitch: 4, dist: 3.5, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', [A - 0.1, 2.4], true],
            ['pose', 'ti', 'gasp', [A - 0.2, 2.4]],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.02, 0.88, -0.82], yaw: 0, pitch: 3, dist: 3.65, fov: 41 },
          do: [
            ['fly', 'sao', [A + 0.02, 1.18, -0.36], [A, 2.6], 1.4],
            ['pose', 'sao', 'wave', [A, 2.6], true],
            ['face', 'ti', [A - 0.2, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 2: Chai của ai? (Trang 2, khu a)
    {
      zone: 'a',
      light: 'day',
      title: 'Chai của ai?',
      camera: { target: [A - 0.06, 1.14, -1.38], yaw: 0, pitch: 3, dist: 6.2, fov: 41 },
      close: { target: [A - 0.30, 0.68, -1.28], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
      travelMs: 2200,
      startActors: {
        dau: { x: A - 1.68, z: -0.68, yaw: 24 },
        ti: { x: A - 0.52, z: -1.46, yaw: 14 },
        com: { x: A + 0.44, z: -0.86, yaw: -16 },
        me: { x: A + 2.06, z: -1.56, yaw: -22 },
        sao: { x: A + 0.06, y: 1.24, z: -0.30, yaw: -12 },
        kinhlup: { x: A - 0.96, y: 0.96, z: -2.04, yaw: 10 },
      },
      setup: [
        ['show', 'chaila'],
        ['put', 'chaila', 'chailaspot', [0, -14, 0], 0, 0],
        ['show', 'sach'],
        ['put', 'sach', 'sachspot_a', [0, 14, 0], 0, 0],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.40, 0], tu: 0 },
        { goc: 't2.c2', at: 'dau', d: [0, 0.46, 0], tu: 0 },
        { goc: 't2.c3', at: 'ti', d: [0, 0.46, 0], tu: 0 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [A - 0.88, 0.66, -1.78], yaw: 3, pitch: 5, dist: 3.45, fov: 41 },
          do: [
            ['fly', 'kinhlup', [A - 0.96, 0.62, -1.96], [A - 0.6, 2.5], 1.4],
            ['pose', 'kinhlup', 'wave', [A - 0.6, 2.5], true],
            ['face', 'com', [A + 0.1, 2.4]],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [A - 0.88, 0.68, -1.78], yaw: -2, pitch: 5, dist: 3.45, fov: 41 },
          do: [
            ['fly', 'kinhlup', [A - 0.96, 0.88, -2.02], [A - 0.6, 2.5], 1.3],
            ['pose', 'kinhlup', 'pointAt', [A - 0.5, 2.4], true],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [A - 1.18, 0.64, -0.96], yaw: 5, pitch: 4, dist: 3.55, fov: 41 },
          do: [
            ['pose', 'dau', 'pointAt', [A - 1.1, 2.4], true],
            ['face', 'ti', [A - 0.6, 2.4]],
          ],
        },
        {
          goc: 't2.l4',
          focus: { target: [A - 0.52, 0.64, -1.36], yaw: 2, pitch: 5, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'ti', 'cheer', [A - 0.3, 2.4], true],
            ['face', 'com', [A + 0.2, 2.4]],
          ],
        },
        {
          goc: 't2.l5',
          focus: { target: [A - 0.08, 0.68, -1.16], yaw: -3, pitch: 5, dist: 3.65, fov: 41 },
          do: [
            ['pose', 'com', 'pointAt', [A + 0.1, 2.4], true],
            ['pose', 'ti', 'idle', [A - 0.4, 2.4]],
          ],
          interactive: {
            type: 'pick',
            hint: '🤔 Thám tử thấy chai nước lạ không nhãn thì làm gì?',
            options: ['Không uống, hỏi mẹ', 'Nếm thử một chút', 'Uống hết luôn'],
            answer: 0,
            wrong: 'Không đâu! Thám tử không nếm đồ lạ để điều tra đâu nhé!',
            doneText: '✅ Đúng rồi! Không biết là gì thì tuyệt đối không uống.',
            saiDo: [['pose', 'ti', 'gasp', [A - 0.4, 2.4]], ['pose', 'com', 'pointAt', [A + 0.1, 2.4], true]],
            onDone: [
              ['pose', 'com', 'cheer', [A + 0.2, 2.4]],
              ['pose', 'dau', 'clap', [A - 1.2, 2.4]],
              ['pose', 'sao', 'cheer', [A, 2.6]],
            ],
          },
        },
        {
          goc: 't2.l6',
          focus: { target: [A - 1.12, 0.64, -0.96], yaw: 3, pitch: 4, dist: 3.55, fov: 41 },
          do: [
            ['pose', 'dau', 'clap', [A - 1.1, 2.4], true],
            ['pose', 'ti', 'idle', [A - 0.5, 2.4]],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [A + 0.08, 0.86, -0.98], yaw: -2, pitch: 3, dist: 3.65, fov: 41 },
          do: [
            ['fly', 'sao', [A + 0.12, 1.20, -0.32], [A + 0.2, 2.6], 1.4],
            ['pose', 'sao', 'pointAt', [A + 0.8, 2.4], true],
            ['hold', 'com', 'chaila'],
            ['face', 'com', [A + 0.5, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 3: Quả đỏ lạ (Trang 3, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Quả đỏ lạ',
      camera: { target: [B - 0.18, 1.06, -1.52], yaw: 0, pitch: 4, dist: 6.4, fov: 41 },
      close: { target: [B - 0.16, 0.66, -1.42], yaw: 0, pitch: 6, dist: 4.1, fov: 41 },
      travelMs: 5300,
      carry: ['chaila'],
      startActors: {
        dau: { x: B - 2.24, z: -1.08, yaw: 26 },
        ti: { x: B - 0.16, z: -1.08, yaw: -10 },
        com: { x: B + 1.72, z: -1.04, yaw: -24 },
        me: { x: B + 2.74, z: -1.52, yaw: -22 },
        sao: { x: B - 0.02, y: 1.28, z: -0.28, yaw: -10 },
        kinhlup: { x: B - 1.22, y: 1.08, z: -2.14, yaw: 8 },
      },
      setup: [
        ['show', 'quado'],
        ['show', 'hopsua'],
        ['show', 'quachuoi'],
        ['show', 'tuime'],
        ['show', 'sach'],
        ['put', 'sach', 'sachspot_b', [0, 12, 0], 0, 0],
        ['show', 'chaila'],
        ['hold', 'com', 'chaila'],
      ],
      cham: [
        { goc: 't3.c1', at: 'dau', d: [0, 0.46, 0], tu: 0 },
        { goc: 't3.c2', at: 'kinhlup', d: [0, 0.40, 0], tu: 0 },
        { goc: 't3.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [
            ['face', 'ti', [B - 0.5, 2.2]],
            ['face', 'dau', [B - 1.6, 2.2]],
            ['face', 'com', [B + 1.2, 2.2]],
            ['emit', 'sparkle', 'quado', { n: 8, area: [0.16, 0.14, 0.14] }],
          ],
        },
        {
          goc: 't3.l2',
          focus: { target: [B - 0.68, 0.64, -1.48], yaw: 3, pitch: 6, dist: 3.5, fov: 41 },
          do: [
            ['pose', 'ti', 'cheer', [B - 0.4, 2.4], true],
            ['face', 'dau', [B - 1.5, 2.4]],
          ],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 1.12, 0.72, -1.86], yaw: 3, pitch: 6, dist: 3.35, fov: 41 },
          do: [
            ['fly', 'kinhlup', [B - 1.22, 0.88, -2.02], [B - 0.8, 2.5], 1.4],
            ['pose', 'kinhlup', 'pointAt', [B - 0.8, 2.4], true],
            ['pose', 'ti', 'idle', [B - 0.2, 2.4]],
          ],
        },
        {
          goc: 't3.l4',
          focus: { target: [B - 1.48, 0.64, -1.32], yaw: 4, pitch: 5, dist: 3.7, fov: 41 },
          do: [
            ['pose', 'dau', 'pointAt', [B - 1.4, 2.4], true],
            ['face', 'ti', [B - 0.4, 2.4]],
          ],
        },
        {
          goc: 't3.l5',
          do: [
            ['walk', 'ti', [B - 0.16, -1.28], [B - 0.1, 2.4], 1.4],
            ['put', 'chaila', 'chailabspot', [0, -14, 0], 400, 0.08],
            ['pose', 'com', 'pointAt', [B + 1.1, 2.4], true],
            ['face', 'dau', [B - 1.6, 2.4]],
          ],
          interactive: {
            type: 'tap',
            hint: '✅ Chạm chọn 2 món AN TOÀN của nhà (đừng chạm đồ lạ nhé!)',
            doneText: '🌟 Giỏi lắm! Chỉ chọn hộp sữa có nhãn và chuối sạch của nhà thôi!',
            focus: { target: [B + 0.08, 0.56, -1.96], yaw: 0, pitch: 12, dist: 3.75, fov: 42 },
            targets: [
              {
                at: { at: 'quado', d: [0, 0.10, 0.06] },
                size: 62,
                sai: true,
                do: [['pose', 'ti', 'gasp', [B - 0.2, 2.4]], ['pose', 'kinhlup', 'pointAt', [B - 0.9, 2.4], true]],
              },
              {
                at: { at: 'hopsuaspot', d: [0, 0.11, 0] },
                size: 62,
                do: [['emit', 'sparkle', 'hopsua', { n: 12, area: [0.10, 0.12, 0.08] }], ['pose', 'com', 'cheer', [B + 1.3, 2.4]]],
              },
              {
                at: { at: 'quachuoispot', d: [0, 0.08, 0] },
                size: 62,
                do: [['emit', 'sparkle', 'quachuoi', { n: 12, area: [0.14, 0.10, 0.10] }], ['pose', 'dau', 'clap', [B - 1.6, 2.4]]],
              },
              {
                at: { at: 'chailabspot', d: [0, 0.11, 0] },
                size: 62,
                sai: true,
                do: [['pose', 'com', 'gasp', [B + 1.3, 2.4]], ['pose', 'dau', 'pointAt', [B - 1.4, 2.4], true]],
              },
            ],
            onDone: [
              ['pose', 'com', 'cheer', [B + 1.2, 2.4]],
              ['pose', 'ti', 'clap', [B - 0.1, 2.4]],
              ['pose', 'dau', 'cheer', [B - 1.6, 2.4]],
            ],
          },
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 0.18, 0.68, -1.28], yaw: -3, pitch: 5, dist: 3.85, fov: 41 },
          do: [
            ['hold', 'com', 'chaila'],
            ['pose', 'ti', 'wave', [B + 0.2, 2.4], true],
            ['face', 'dau', [B - 1.3, 2.4]],
            ['face', 'com', [B + 1.2, 2.4]],
          ],
        },
        {
          goc: 't3.l7',
          focus: { target: [B + 0.10, 0.88, -0.82], yaw: -2, pitch: 3, dist: 3.85, fov: 41 },
          do: [
            ['fly', 'sao', [B + 0.18, 1.22, -0.28], [B + 0.2, 2.6], 1.4],
            ['pose', 'sao', 'cheer', [B + 0.2, 2.6], true],
            ['face', 'com', [B + 1.2, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 4: Hỏi mẹ Cốm (Trang 4, khu b)
    {
      zone: 'b',
      light: 'golden',
      title: 'Hỏi mẹ Cốm',
      camera: { target: [B + 1.68, 1.08, -1.48], yaw: 0, pitch: 3, dist: 6.1, fov: 41 },
      close: { target: [B + 1.72, 0.72, -1.35], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
      travelMs: 2200,
      carry: ['chaila'],
      startActors: {
        dau: { x: B + 0.16, z: -0.82, yaw: 26 },
        ti: { x: B + 1.02, z: -0.96, yaw: 20 },
        com: { x: B + 1.88, z: -0.88, yaw: 14 },
        me: { x: B + 2.82, z: -1.52, yaw: -24 },
        sao: { x: B + 1.48, y: 1.18, z: -0.32, yaw: 12 },
        kinhlup: { x: B + 2.34, y: 1.04, z: -2.18, yaw: -16 },
      },
      setup: [
        ['show', 'quado'],
        ['show', 'hopsua'],
        ['show', 'quachuoi'],
        ['show', 'tuime'],
        ['show', 'sach'],
        ['put', 'sach', 'sachspot_b', [0, 12, 0], 0, 0],
        ['show', 'chaila'],
        ['size', 'chaila', 1, 0],
        ['hold', 'com', 'chaila'],
      ],
      cham: [
        { goc: 't4.c1', at: 'me', d: [0, 0.66, 0], tu: 0 },
        { goc: 't4.c2', at: 'me', d: [0, 0.66, 0], tu: 7 },
        { goc: 't4.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [
            ['pose', 'com', 'holdShow', [B + 1.9, 2.4]],
            ['face', 'me', [B + 2.2, 2.4]],
            ['face', 'ti', [B + 1.4, 2.4]],
            ['face', 'dau', [B + 0.6, 2.4]],
          ],
        },
        {
          goc: 't4.l2',
          focus: { target: [B + 2.02, 0.72, -1.16], yaw: -3, pitch: 4, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'com', 'holdShow', [B + 1.9, 2.4], true],
            ['face', 'me', [B + 2.3, 2.4]],
          ],
        },
        {
          goc: 't4.l3',
          focus: { target: [B + 2.36, 0.80, -1.32], yaw: -4, pitch: 4, dist: 3.4, fov: 41 },
          do: [
            ['pose', 'me', 'pointAt', [B + 2.2, 2.4], true],
            ['face', 'com', [B + 1.9, 2.4]],
          ],
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 2.32, 0.80, -1.32], yaw: 2, pitch: 4, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'me', 'wave', [B + 2.2, 2.4], true],
            ['pose', 'ti', 'gasp', [B + 1.4, 2.4]],
          ],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 0.66, 0.66, -0.96], yaw: 4, pitch: 5, dist: 3.55, fov: 41 },
          do: [
            ['pose', 'dau', 'pointAt', [B + 0.6, 2.4], true],
            ['face', 'me', [B + 2.2, 2.4]],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 2.30, 0.80, -1.32], yaw: -3, pitch: 4, dist: 3.4, fov: 41 },
          do: [
            ['pose', 'me', 'pointAt', [B + 2.1, 2.4], true],
            ['face', 'dau', [B + 0.6, 2.4]],
          ],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 2.32, 0.80, -1.32], yaw: -2, pitch: 4, dist: 3.45, fov: 41 },
          do: [
            ['pose', 'me', 'wave', [B + 2.2, 2.4], true],
            ['face', 'ti', [B + 1.4, 2.4]],
          ],
        },
        {
          goc: 't4.l8',
          focus: { target: [B + 2.84, 0.72, -1.86], yaw: -5, pitch: 6, dist: 3.15, fov: 41 },
          do: [
            ['put', 'chaila', { at: 'tuimespot', d: [0, 0.22, 0] }, [0, 0, 0], 650, 0.14],
            ['delay', 650, ['size', 'chaila', 0.02, 360, 1]],
            ['delay', 1020, ['hide', 'chaila']],
            ['pose', 'me', 'clap', [B + 2.4, 2.4]],
            ['pose', 'com', 'cheer', [B + 1.9, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Nước lọc của nhà (Trang 5, khu c)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Nước lọc của nhà',
      camera: { target: [C + 0.02, 1.44, -1.35], yaw: 0, pitch: 1, dist: 6.8, fov: 42 },
      close: { target: [C - 0.10, 0.76, -1.32], yaw: 0, pitch: 4, dist: 4.1, fov: 41 },
      travelMs: 5300,
      startActors: {
        dau: { x: C - 1.88, z: -1.04, yaw: 26 },
        ti: { x: C + 0.62, z: -0.98, yaw: -16 },
        com: { x: C + 1.54, z: -0.86, yaw: -22 },
        me: { x: C - 0.58, z: -2.42, yaw: 6 },
        sao: { x: C + 1.02, y: 1.38, z: -1.16, yaw: -16 },
        kinhlup: { x: C + 0.96, y: 1.08, z: -2.24, yaw: -14 },
      },
      setup: [
        ['hide', 'chaila'],
        ['show', 'binhloc'],
        ['put', 'binhloc', 'binhlocspot', [0, -12, 0], 0, 0],
        ['show', 'cocnuoc'],
        ['show', 'cocnuoc2'],
        ['show', 'cocnuoc3'],
        ['show', 'cocnuoc/nuoc'],
        ['show', 'cocnuoc2/nuoc'],
        ['show', 'cocnuoc3/nuoc'],
        ['size', 'cocnuoc/nuoc', [1, 0.08, 1], 0],
        ['size', 'cocnuoc2/nuoc', [1, 0.08, 1], 0],
        ['size', 'cocnuoc3/nuoc', [1, 0.08, 1], 0],
        ['show', 'hopthuoc'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'me', d: [0, 0.66, 0], tu: 0 },
        { goc: 't5.c2', at: 'me', d: [0, 0.66, 0], tu: 3 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'me', 'wave', [C - 0.3, 2.4]]],
          interactive: {
            type: 'drag',
            hint: '💧 Kéo bình nước lọc sạch tới cạnh 3 cốc để rót nước nhé!',
            doneText: '✨ Ba cốc nước lọc mát lành đã đầy rồi!',
            focus: { target: [C - 0.56, 0.86, -1.62], yaw: 0, pitch: 6, dist: 3.35, fov: 41 },
            items: [{
              prop: 'binhloc',
              to: { at: 'pourspot', d: [0, 0.02, 0] },
              rot: [0, -12, -24],
              size: 68,
              goalSize: 60,
              snap: 52,
              grab: [0, 0.12, 0],
            }],
            onDone: [
              ['emit', 'drops', { at: 'coc1', d: [0, 0.18, 0] }, { n: 10, area: [0.06, 0.04, 0.06] }],
              ['emit', 'drops', { at: 'coc2', d: [0, 0.18, 0] }, { n: 10, area: [0.06, 0.04, 0.06] }],
              ['emit', 'drops', { at: 'coc3', d: [0, 0.18, 0] }, { n: 10, area: [0.06, 0.04, 0.06] }],
              ['size', 'cocnuoc/nuoc', [1, 1, 1], 900, [1, 0.08, 1]],
              ['size', 'cocnuoc2/nuoc', [1, 1, 1], 900, [1, 0.08, 1]],
              ['size', 'cocnuoc3/nuoc', [1, 1, 1], 900, [1, 0.08, 1]],
              ['delay', 900, ['put', 'binhloc', 'pourspot', [0, -12, 0], 350, 0.04]],
              ['pose', 'me', 'clap', [C - 0.3, 2.4]],
              ['pose', 'ti', 'cheer', [C + 0.2, 2.4]],
            ],
          },
        },
        {
          goc: 't5.l2',
          focus: { target: [C - 0.12, 0.72, -1.24], yaw: 2, pitch: 4, dist: 3.65, fov: 41 },
          do: [
            ['put', 'binhloc', 'pourspot', [0, -12, 0], 0, 0],
            ['size', 'cocnuoc/nuoc', [1, 1, 1], 0],
            ['size', 'cocnuoc2/nuoc', [1, 1, 1], 0],
            ['size', 'cocnuoc3/nuoc', [1, 1, 1], 0],
            ['pose', 'ti', 'cheer', [C + 0.3, 2.4], true],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C - 0.06, 1.06, -2.32], yaw: 0, pitch: 3, dist: 3.7, fov: 41 },
          do: [
            ['pose', 'me', 'pointAt', 'hopthuoc', true],
            ['emit', 'sparkle', 'hopthuoc', { n: 8, area: [0.14, 0.12, 0.10] }],
            ['face', 'ti', [C + 0.2, 2.4]],
            ['face', 'com', [C + 1.0, 2.4]],
          ],
        },
        {
          goc: 't5.l4',
          focus: { target: [C + 0.42, 0.68, -1.04], yaw: 3, pitch: 4, dist: 3.45, fov: 41 },
          do: [['pose', 'ti', 'wave', [C + 0.3, 2.4], true]],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 1.38, 0.68, -0.96], yaw: -3, pitch: 4, dist: 3.45, fov: 41 },
          do: [['pose', 'com', 'wave', [C + 1.2, 2.4], true], ['face', 'dau', [C - 1.3, 2.4]]],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 0.88, 0.94, -1.96], yaw: -3, pitch: 4, dist: 3.45, fov: 41 },
          do: [
            ['fly', 'kinhlup', [C + 0.88, 1.06, -2.14], [C + 0.6, 2.4], 1.2],
            ['pose', 'kinhlup', 'cheer', [C + 0.6, 2.4], true],
            ['pose', 'dau', 'clap', [C - 1.3, 2.4]],
          ],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 1.66, 0.68, -1.64], yaw: -8, pitch: 24, dist: 1.56, fov: 40 },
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
          goc: 't5.l8',
          focus: { target: [C + 1.68, 1.38, -1.55], yaw: 0, pitch: 2, dist: 4.7, fov: 41 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.72, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.5, 2.5]]],
            ['delay', 1200, ['pose', 'ti', 'wave', [C + 2.5, 2.5]]],
            ['delay', 1200, ['pose', 'me', 'wave', [C + 2.5, 2.5]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C + 0.02, 0.96, -1.2], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [['hide', 'trangbay'], ['pose', 'com', 'cheer', [C + 1.2, 3]], ['pose', 'ti', 'cheer', [C + 0.4, 3]], ['pose', 'me', 'wave', [C - 0.3, 3]]],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.02, 0.92, -1.2], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C + 1.2, 3]],
            ['pose', 'ti', 'cheer', [C + 0.4, 3]],
            ['pose', 'dau', 'cheer', [C - 1.2, 3]],
            ['pose', 'me', 'cheer', [C - 0.3, 3]],
            ['pose', 'sao', 'cheer', [C + 0.8, 3]],
            ['pose', 'kinhlup', 'cheer', [C + 0.8, 3]],
            ['emit', 'confetti', [C + 0.05, 2.0, -0.7], { n: 28, area: [1.2, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
