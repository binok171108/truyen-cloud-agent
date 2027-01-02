// Chương 3 · Vụ Án Chiếc Áo Mưa.
// Ba khu liền mạch:
//   a: Cổng nhà Én có giàn hoa leo, hộp thư xanh (x -12)
//   b: Con đường gạch ướt mưa phùn, mái hiên cổng trường, dù màu (x 0)
//   c: Hiên nhà Cốm ấm áp, giá treo áo mưa (x 12)
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 3,
  id: 'thamtu-ch03',
  v: 3,
  icon: '🧥',
  lesson: 'Khi chưa đồng ý với ba mẹ, hãy hỏi lễ phép: "Vì sao ạ?" — và nhớ mặc áo mưa sáng màu trời mưa nhé!',
  cast: ['me', 'ba', 'bong'],
  props: {
    cap: { zone: 'a', at: 'capspot', rot: [0, -14, 0] },
    aomua: { zone: 'a', at: 'aomuaspot', rot: [0, 10, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    coccafe: { zone: 'a', at: 'cafespot_a', rot: [0, -25, 0] },
    maugiay: { zone: 'b', at: 'giayspot', rot: [0, -8, 0], hidden: true },
    duhong: { zone: 'b', at: 'duhongspot', rot: [0, -24, 0], hidden: true },
    duxanh: { zone: 'b', at: 'duxanhspot', rot: [0, 22, 0], hidden: true },
    aomua_treo: { zone: 'c', at: 'treospot', rot: [0, 8, 0] },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.12, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.6, -0.78, 10, 0.95],
    ['tulip', A + 3.8, -0.82, 0, 0.95],
    ['binhTuoi', A - 2.45, -1.26, 22, 0.95],
    ['chauHoa', B - 3.8, -1.35, 12, 0.98],
    ['camTuCau', B + 3.9, -1.35, -10, 0.96],
    ['chauHoa', C - 3.6, -0.92, 10, 0.95],
    ['tulip', C + 3.95, -0.96, -8, 0.95],
  ],
  butterflies: [
    ['Hong', A - 2.2, 1.55, -0.85, 0.42, 0.85],
    ['Vang', A + 2.4, 1.62, -0.95, 0.45, 0.82],
    ['Xanh', C - 2.4, 1.52, -0.75, 0.42, 0.80],
  ],
  flocks: [{ model: 'chim', at: [-2.0, 5.6, -9.2], r: [5.5, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Cổng nhà Én (Trang 1, khu a)
    {
      zone: 'a',
      light: 'cloudy',
      title: 'Cổng nhà Én',
      camera: { target: [A + 0.08, 1.24, -1.35], yaw: 0, pitch: 4, dist: 6.1, fov: 42 },
      close: { target: [A + 0.06, 0.72, -1.16], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
      startActors: {
        me: { x: A - 1.44, z: -1.16, yaw: 28 },
        com: { x: A - 0.62, z: -0.88, yaw: 20 },
        sao: { x: A + 0.56, y: 1.32, z: -0.62, yaw: -16 },
        ba: { x: A + 1.32, z: -1.16, yaw: -28 },
      },
      setup: [
        ['show', 'cap'],
        ['put', 'cap', 'capspot', [0, -14, 0], 0, 0],
        ['show', 'aomua'],
        ['size', 'aomua', 1, 0],
        ['put', 'aomua', 'aomuaspot', [0, 10, 0], 0, 0],
        ['show', 'coccafe'],
        ['put', 'coccafe', 'cafespot_a', [0, -25, 0], 0, 0],
        ['hide', 'maugiay'],
        ['hide', 'duhong'],
        ['hide', 'duxanh'],
      ],
      cham: [
        { goc: 't1.c1', at: 'ba', d: [0, 0.68, 0], tu: 0 },
        { goc: 't1.c2', at: 'me', d: [0, 0.66, 0], tu: 0 },
        { goc: 't1.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [['pose', 'com', 'cheer', [A - 0.4, 2.8], true], ['pose', 'me', 'wave', [A - 0.8, 2.4]]],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.92, 0.72, -1.04], yaw: 3, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'me', 'clap', [A - 0.7, 2.5], true], ['face', 'com', [A - 0.9, 2.2]]],
        },
        {
          goc: 't1.l3',
          focus: { target: [A + 0.38, 0.72, -1.16], yaw: -3, pitch: 4, dist: 4.4, fov: 41 },
          do: [['pose', 'ba', 'pointAt', 'aomua', true], ['face', 'com', [A + 0.3, 2.0]]],
        },
        {
          goc: 't1.l4',
          focus: { target: [A - 0.16, 0.70, -1.02], yaw: 2, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'com', 'gasp', [A + 0.2, 2.2], true], ['face', 'ba', [A + 0.2, 2.2]]],
        },
        {
          goc: 't1.l5',
          do: [
            ['walk', 'com', [A - 0.78, -0.52], [A + 0.4, 2.6], 1.7],
            ['pose', 'ba', 'pointAt', 'aomua', true],
          ],
          interactive: {
            type: 'drag',
            hint: '🧥 Kéo áo mưa vàng cất vào cặp giúp ba nhé!',
            doneText: '🎒 Áo mưa vàng nằm gọn trong cặp rồi!',
            focus: { target: [A + 0.18, 0.68, -1.62], yaw: 0, pitch: 10, dist: 2.10, fov: 40 },
            items: [{
              prop: 'aomua',
              to: { at: 'capspot', d: [-0.02, 0.16, 0.06] },
              rot: [0, -14, 0],
              size: 86,
              goalSize: 82,
              snap: 52,
              grab: [0, 0.08, 0],
            }],
            onDone: [
              ['emit', 'sparkle', { at: 'capspot', d: [0, 0.20, 0.06] }, { n: 14, area: [0.12, 0.10, 0.08] }],
              ['size', 'aomua', 0.01, 260, 1],
              ['pose', 'ba', 'clap', 'cap'],
            ],
          },
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.08, 0.78, -0.84], yaw: -2, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['size', 'aomua', 0.01, 0],
            ['hide', 'aomua'],
            ['fly', 'sao', [A + 0.28, 1.24, -0.46], [A, 2.6], 1.4],
            ['pose', 'sao', 'pointAt', 'ba', true],
            ['face', 'com', [A + 0.2, 2.4]],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.02, 0.74, -1.04], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['size', 'aomua', 0.01, 0],
            ['hide', 'aomua'],
            ['pose', 'com', 'wave', [A + 0.0, 2.8], true],
            ['pose', 'me', 'wave', [A - 0.5, 2.6]],
            ['pose', 'ba', 'wave', [A + 0.5, 2.6]],
          ],
        },
      ],
    },

    // ── Cảnh 2: Áo mưa trong cặp (Trang 2, khu b — giờ ra chơi trước cổng trường)
    {
      zone: 'b',
      light: 'cloudy',
      title: 'Áo mưa trong cặp',
      camera: { target: [B - 0.12, 1.18, -1.42], yaw: 0, pitch: 4, dist: 6.0, fov: 42 },
      close: { target: [B - 0.22, 0.72, -1.26], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
      travelMs: 5200,
      startActors: {
        com: { x: B - 0.68, z: -1.04, yaw: 24 },
        sao: { x: B + 0.92, y: 1.30, z: -1.48, yaw: -22 },
        bong: { x: B + 0.72, z: -1.04, yaw: -28 },
      },
      setup: [
        ['show', 'cap'],
        ['put', 'cap', 'capspot_b', [0, -10, 0], 0, 0],
        ['show', 'aomua'],
        ['size', 'aomua', 0.01, 0],
        ['put', 'aomua', 'aomuaspot_b', [0, 8, 0], 0, 0],
        ['hide', 'maugiay'],
        ['size', 'maugiay', 0.01, 0],
        ['hide', 'duhong'],
        ['hide', 'duxanh'],
      ],
      cham: [
        { goc: 't2.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 2 },
        { goc: 't2.c2', at: 'aomua', d: [0, 0.24, 0], tu: 0 },
        { goc: 't2.c3', at: 'bong', d: [0, 0.46, 0], tu: 0 },
      ],
      beats: [
        {
          goc: 't2.l1',
          focus: { target: [B - 0.56, 0.70, -1.46], yaw: 3, pitch: 6, dist: 4.1, fov: 41 },
          do: [
            ['show', 'aomua'],
            ['size', 'aomua', 1, 520, 0.01],
            ['emit', 'sparkle', 'aomuaspot_b', { n: 12, area: [0.14, 0.10, 0.10] }],
            ['pose', 'com', 'gasp', [B - 0.3, 2.2], true],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [B - 0.18, 0.72, -1.24], yaw: 0, pitch: 4, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'com', 'inspectGlasses', [B - 0.2, 2.4], true],
            ['face', 'bong', [B + 0.1, 2.4]],
          ],
        },
        {
          goc: 't2.l3',
          focus: { target: [B - 0.28, 0.74, -1.62], yaw: -2, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['walk', 'com', [B - 1.32, -1.04], [B - 0.4, 2.4], 1.5],
            ['appear', 'kinhlup', [B + 0.04, 1.08, -2.26], [B + 0.0, 2.4]],
            ['emit', 'sparkle', [B + 0.04, 1.24, -2.14], { n: 14, area: [0.22, 0.20, 0.12] }],
            ['show', 'maugiay'],
            ['put', 'maugiay', 'giayspot', [0, -8, 0], 0, 0],
            ['size', 'maugiay', 1, 480, 0.01],
            ['pose', 'kinhlup', 'pointAt', 'maugiay', true],
          ],
        },
        {
          goc: 't2.l4',
          // Unobstructed crisp close-up of the clue note drawing (Cốm stands aside left at B - 1.32!)
          focus: { target: [B - 0.38, 0.56, -1.78], yaw: -6, pitch: 7, dist: 1.05, fov: 40 },
          do: [
            ['show', 'maugiay'],
            ['size', 'maugiay', 1, 0],
            ['pose', 'kinhlup', 'inspectGlasses', 'maugiay', true],
            ['emit', 'sparkle', 'giayspot', { n: 8, area: [0.10, 0.08, 0.06] }],
          ],
        },
        {
          goc: 't2.l5',
          focus: { target: [B + 0.06, 0.72, -1.28], yaw: -3, pitch: 4, dist: 4.2, fov: 41 },
          do: [
            ['pose', 'bong', 'pointAt', 'maugiay', true],
            ['face', 'com', [B - 0.4, 2.4]],
          ],
        },
        {
          goc: 't2.l6',
          focus: { target: [B - 0.32, 0.72, -1.16], yaw: 2, pitch: 4, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'com', 'cheer', [B - 0.4, 2.6], true],
            ['pose', 'bong', 'clap', [B + 0.3, 2.6]],
          ],
        },
        {
          goc: 't2.l7',
          focus: { target: [B + 0.04, 0.78, -1.04], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['pose', 'sao', 'wave', [B, 2.6], true],
            ['face', 'com', [B - 0.4, 2.6]],
          ],
        },
      ],
    },

    // ── Cảnh 3: Cốm hơi bực (Trang 3, khu b)
    {
      zone: 'b',
      light: 'cloudy',
      title: 'Cốm hơi bực',
      camera: { target: [B + 0.04, 1.18, -1.38], yaw: 0, pitch: 4, dist: 5.8, fov: 41 },
      close: { target: [B + 0.04, 0.72, -1.24], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
      travelMs: 2000,
      startActors: {
        com: { x: B - 0.56, z: -1.04, yaw: 24 },
        sao: { x: B - 0.24, y: 1.24, z: -0.58, yaw: 14 },
        bong: { x: B + 0.72, z: -1.08, yaw: -28 },
        kinhlup: { x: B + 0.34, y: 1.12, z: -2.26, yaw: -16 },
      },
      setup: [
        ['show', 'cap'],
        ['show', 'aomua'],
        ['size', 'aomua', 1, 0],
        ['show', 'maugiay'],
        ['size', 'maugiay', 1, 0],
        ['hide', 'duhong'],
        ['hide', 'duxanh'],
      ],
      cham: [
        { goc: 't3.c1', at: 'kinhlup', d: [0, 0.42, 0], tu: 0 },
        { goc: 't3.c2', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'wave' },
        { goc: 't3.c3', at: 'bong', d: [0, 0.46, 0], tu: 0 },
      ],
      beats: [
        {
          goc: 't3.l1',
          focus: { target: [B - 0.24, 0.72, -1.14], yaw: 2, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'com', 'bendPull', [B - 0.3, 2.2], true], ['face', 'bong', [B + 0.2, 2.4]]],
        },
        {
          goc: 't3.l2',
          focus: { target: [B + 0.24, 0.72, -1.14], yaw: -3, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'bong', 'reachTouch', [B + 0.2, 2.4], true], ['face', 'com', [B - 0.2, 2.4]]],
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.18, 0.72, -1.12], yaw: 2, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'com', 'idle', [B - 0.2, 2.5], true]],
        },
        {
          goc: 't3.l4',
          focus: { target: [B + 0.08, 0.80, -1.86], yaw: -2, pitch: 4, dist: 4.0, fov: 41 },
          do: [['pose', 'kinhlup', 'pointAt', 'maugiay', true], ['face', 'com', [B - 0.2, 2.4]]],
        },
        {
          goc: 't3.l5',
          focus: { target: [B + 0.28, 0.72, -1.14], yaw: -2, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'bong', 'wave', [B + 0.2, 2.6], true], ['face', 'com', [B - 0.2, 2.6]]],
        },
        {
          goc: 't3.l6',
          focus: { target: [B + 0.04, 0.76, -1.04], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
          do: [['pose', 'sao', 'cheer', [B, 2.6], true]],
        },
        {
          goc: 't3.l7',
          do: [['pose', 'com', 'idle', [B, 2.8], true]],
          interactive: {
            type: 'pick',
            hint: '💬 Cốm nên hỏi ba câu nào thật lễ phép?',
            focus: { target: [B + 0.06, 0.74, -1.24], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
            options: [
              'Con không thích ba đâu!',
              'Ba ơi, vì sao ạ?',
              'Sao ba chẳng hỏi con!',
            ],
            answer: 1,
            wrong: '🤔 Mình hỏi nhẹ nhàng, lễ phép để ba giải thích nhé!',
            doneText: '✅ Đúng rồi! Hỏi lễ phép: "Ba ơi, vì sao ạ?"',
            onDone: [
              ['pose', 'com', 'cheer', [B, 2.8]],
              ['pose', 'bong', 'clap', 'com'],
              ['pose', 'sao', 'cheer', 'com'],
              ['emit', 'sparkle', [B - 0.52, 1.12, -0.96], { n: 12, area: [0.18, 0.14, 0.10] }],
            ],
          },
        },
      ],
    },

    // ── Cảnh 4: Cơn mưa buổi chiều (Trang 4, khu b)
    {
      zone: 'b',
      light: 'day',
      title: 'Cơn mưa buổi chiều',
      camera: { target: [B + 0.08, 1.20, -1.32], yaw: 0, pitch: 4, dist: 6.2, fov: 42 },
      close: { target: [B + 0.08, 0.74, -1.16], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
      travelMs: 2200,
      startActors: {
        com: { x: B - 1.16, z: -0.92, yaw: 24 },
        sao: { x: B + 0.24, y: 1.32, z: -0.58, yaw: -16 },
      },
      setup: [
        ['show', 'cap'],
        ['show', 'aomua'],
        ['size', 'aomua', 1, 0],
        ['put', 'aomua', 'aomuaspot_b', [0, 8, 0], 0, 0],
        ['hide', 'maugiay'],
        ['show', 'duhong'],
        ['put', 'duhong', 'duhongspot', [0, -24, 0], 0, 0],
        ['show', 'duxanh'],
        ['put', 'duxanh', 'duxanhspot', [0, 22, 0], 0, 0],
      ],
      cham: [
        { goc: 't4.c1', at: 'com', d: [0, 0.46, 0], tu: 2 },
        { goc: 't4.c2', at: 'me', d: [0, 0.66, 0], tu: 3 },
        { goc: 't4.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'wave' },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [
            ['light', 'cloudy', 1800],
            ['emit', 'rain', [B + 0.1, 3.8, -1.2], { loop: true, rate: 36, area: [4.6, 0.4, 1.9], id: 'muanhe', zone: 'b' }],
            ['pose', 'com', 'gasp', [B, 2.6]],
          ],
        },
        {
          goc: 't4.l2',
          do: [['pose', 'com', 'wave', [B - 0.3, 2.6], true]],
          interactive: {
            type: 'tap',
            hint: '☔ Chạm tìm đủ 2 chiếc dù màu và áo mưa vàng!',
            doneText: '✨ Tìm đủ áo mưa vàng và dù sắc màu rồi!',
            focus: { target: [B + 0.08, 0.72, -1.28], yaw: 0, pitch: 8, dist: 5.2, fov: 42 },
            targets: [
              {
                at: { at: 'duxanhspot', d: [0, 0.48, 0] },
                size: 82,
                do: [['emit', 'sparkle', { at: 'duxanhspot', d: [0, 0.50, 0] }, { n: 10, area: [0.22, 0.14, 0.18] }], ['fx', 'duxanh']],
              },
              {
                at: { at: 'aomuaspot_b', d: [0, 0.10, 0] },
                size: 76,
                do: [['emit', 'sparkle', 'aomuaspot_b', { n: 10, area: [0.14, 0.10, 0.10] }], ['fx', 'aomua']],
              },
              {
                at: { at: 'duhongspot', d: [0, 0.48, 0] },
                size: 82,
                do: [['emit', 'sparkle', { at: 'duhongspot', d: [0, 0.50, 0] }, { n: 10, area: [0.22, 0.14, 0.18] }], ['fx', 'duhong']],
              },
            ],
            onDone: [
              ['pose', 'com', 'cheer', [B, 2.8]],
              ['pose', 'sao', 'clap', 'com'],
            ],
          },
        },
        {
          goc: 't4.l3',
          focus: { target: [B - 0.56, 0.72, -1.04], yaw: 2, pitch: 4, dist: 4.1, fov: 41 },
          do: [
            ['walk', 'com', [B - 0.56, -0.96], [B - 0.2, 2.8], 1.4],
            ['size', 'aomua', 1, 0],
            ['hold', 'com', 'aomua'],
            ['pose', 'com', 'holdShow', [B - 0.2, 2.8], true],
            ['emit', 'sparkle', 'com', { n: 10, area: [0.18, 0.16, 0.12] }],
          ],
        },
        {
          goc: 't4.l4',
          focus: { target: [B + 0.18, 0.76, -1.06], yaw: -2, pitch: 4, dist: 4.4, fov: 41 },
          do: [
            ['enter', 'me', [B + 1.06, -1.00], [B + 0.6, 2.5]],
            ['delay', 650, ['pose', 'me', 'wave', [B + 0.4, 2.5], true]],
            ['face', 'com', [B - 0.1, 2.4]],
          ],
        },
        {
          goc: 't4.l5',
          focus: { target: [B + 0.28, 0.76, -1.04], yaw: -2, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'me', 'pointAt', 'com', true], ['face', 'com', [B, 2.4]]],
        },
        {
          goc: 't4.l6',
          focus: { target: [B + 0.12, 0.74, -1.02], yaw: 2, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'com', 'cheer', [B - 0.1, 2.6], true], ['pose', 'me', 'clap', [B + 0.5, 2.6]]],
        },
        {
          goc: 't4.l7',
          focus: { target: [B + 0.58, 0.90, -0.78], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['walk', 'com', [B + 0.42, -0.62], [B + 2.4, -0.4], 1.1],
            ['walk', 'me', [B + 1.24, -0.62], [B + 2.8, -0.4], 1.1],
            ['fly', 'sao', [B + 0.82, 1.32, -0.32], [B + 1.4, 2.0], 1.4],
          ],
        },
      ],
    },

    // ── Cảnh 5: Vì sao ạ? (Trang 5, khu c — hiên nhà Cốm ấm áp)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Vì sao ạ?',
      // Pulled slightly back so wide dusk sky shines clearly above the shed roof
      camera: { target: [C + 0.08, 1.08, -1.36], yaw: 0, pitch: 1, dist: 7.0, fov: 42 },
      close: { target: [C + 0.24, 0.76, -1.16], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
      travelMs: 5400,
      startActors: {
        com: { x: C - 0.62, z: -0.90, yaw: 24 },
        sao: { x: C - 0.08, y: 1.32, z: -0.52, yaw: 14 },
        me: { x: C + 0.26, z: -0.84, yaw: -12 },
        ba: { x: C + 1.88, z: -0.96, yaw: -24 },
      },
      setup: [
        ['stop', 'rain'],
        ['drop', 'com'],
        ['hide', 'aomua'],
        ['hide', 'duhong'],
        ['hide', 'duxanh'],
        ['hide', 'maugiay'],
        ['show', 'aomua_treo'],
        ['put', 'aomua_treo', 'treospot', [0, 8, 0], 0, 0],
        ['show', 'coccafe'],
        ['put', 'coccafe', 'cafespot_c', [0, -22, 0], 0, 0],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'aomua_treo', d: [0, 0.34, 0.14], tu: 0 },
        { goc: 't5.c2', at: 'ba', d: [0, 0.68, 0], tu: 0 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 0, pose: 'cheer' },
      ],
      beats: [
        {
          goc: 't5.l1',
          focus: { target: [C + 0.14, 0.78, -0.98], yaw: 2, pitch: 4, dist: 4.5, fov: 41 },
          do: [['pose', 'com', 'idle', [C + 0.2, 2.4], true], ['face', 'ba', [C + 1.2, 2.4]]],
        },
        {
          goc: 't5.l2',
          focus: { target: [C + 1.18, 0.78, -1.04], yaw: -4, pitch: 4, dist: 4.4, fov: 41 },
          do: [['pose', 'ba', 'wave', [C + 1.0, 2.4], true], ['face', 'com', [C - 0.1, 2.5]]],
        },
        {
          goc: 't5.l3',
          focus: { target: [C + 1.18, 0.78, -1.02], yaw: -4, pitch: 4, dist: 4.3, fov: 41 },
          do: [['pose', 'ba', 'reachTouch', [C + 1.0, 2.4], true]],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.26, 0.74, -0.94], yaw: 2, pitch: 4, dist: 4.2, fov: 41 },
          do: [['pose', 'com', 'bendPull', [C - 0.2, 2.4], true], ['delay', 1000, ['pose', 'com', 'idle', [C - 0.2, 2.4], true]]],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.22, 0.78, -0.92], yaw: -2, pitch: 4, dist: 4.4, fov: 41 },
          do: [['pose', 'me', 'wave', [C - 0.1, 2.6], true], ['face', 'com', [C - 0.2, 2.5]]],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 0.88, 0.78, -1.02], yaw: -2, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'ba', 'pointAt', 'aomua_treo', true], ['face', 'com', [C - 0.1, 2.5]]],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 0.28, 0.78, -0.94], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [['pose', 'me', 'clap', [C + 0.1, 2.6], true], ['pose', 'ba', 'wave', [C + 1.2, 2.6]], ['pose', 'com', 'cheer', [C - 0.2, 2.6]]],
        },
        {
          goc: 't5.l8',
          focus: { target: [C + 1.00, 0.58, -1.68], yaw: 8, pitch: 22, dist: 1.32, fov: 40 },
          do: [
            ['show', 'sothamtu/viet1'],
            ['show', 'sothamtu/viet2'],
            ['show', 'sothamtu/dauan'],
            ['glow', 'sothamtu/viet1', 0.65, 600, 0],
            ['glow', 'sothamtu/viet2', 0.65, 900, 0],
            ['glow', 'sothamtu/dauan', 0.75, 700, 0],
            ['show', 'dauan'],
            ['put', 'dauan', { at: 'sothamtu', d: [0.04, 0.20, 0.02] }, [0, 0, 0], 700, 0.08],
            ['emit', 'sparkle', 'sothamtu', { ms: 2200, rate: 10, area: [0.20, 0.10, 0.12] }],
          ],
        },
        {
          goc: 't5.l9',
          focus: { target: [C + 1.05, 1.24, -1.45], yaw: 0, pitch: 2, dist: 5.4, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.2, 3.8, -4.6], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.4, 2.2]]],
            ['delay', 1200, ['pose', 'me', 'wave', [C + 2.4, 2.2]]],
            ['delay', 1200, ['pose', 'ba', 'wave', [C + 2.4, 2.2]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C + 0.56, 0.86, -1.12], yaw: 0, pitch: 4, dist: 4.8, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C + 0.4, 3]],
            ['pose', 'me', 'wave', [C + 0.6, 3]],
            ['pose', 'ba', 'cheer', [C + 0.8, 3]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.56, 0.86, -1.12], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C + 0.4, 3]],
            ['pose', 'me', 'cheer', [C + 0.6, 3]],
            ['pose', 'ba', 'cheer', [C + 0.8, 3]],
            ['pose', 'sao', 'cheer', [C + 0.2, 3]],
            ['emit', 'confetti', [C + 0.56, 2.0, -0.7], { n: 28, area: [1.0, 0.1, 0.2] }],
          ],
        },
      ],
    },
  ],
};
