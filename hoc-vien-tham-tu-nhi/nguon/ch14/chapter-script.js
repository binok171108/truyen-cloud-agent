// Chương 14 · Nỗi Sợ Thuyết Trình.
// Ba khu liền mạch:
//   a: Phòng nhạc nhà Én (x -12) — đàn gỗ, rèm tím nhạt, micro, dấu chân dính bột trắng
//   b: Bếp nhà Nếp hồng đào (x 0) — tủ bánh cupcake, bàn xếp 3 thẻ hình, góc tập thở
//   c: Sân khấu gỗ nhỏ có đèn dây vàng (x 12) — kể chuyện, nhìn thẻ, vỗ tay, Sổ Thám Tử
import { vo } from '../shared/khuon.js';

const A = -12, B = 0, C = 12;

export const CHAPTER_SCRIPT = {
  n: 14,
  id: 'thamtu-ch14',
  v: 1,
  icon: '🎤',
  lesson: 'Hồi hộp trước khi kể chuyện là bình thường — tập trước nhiều lần, hít thở chậm, quên thì nhìn thẻ và nói tiếp nhé!',
  cast: ['bong', 'nep'],
  props: {
    micro_a: { zone: 'a', model: 'micro', at: 'microspot_a', rot: [0, -14, 0] },
    gianhac_a: { zone: 'a', model: 'gianhac', at: 'gianhac_a', rot: [0, 12, 0] },
    dauchan1: { zone: 'a', model: 'dauchanbot', at: 'dauchan1', rot: [0, -10, 0] },
    dauchan2: { zone: 'a', model: 'dauchanbot', at: 'dauchan2', rot: [0, 8, 0] },
    dauchan3: { zone: 'a', model: 'dauchanbot', at: 'dauchan3', rot: [0, -6, 0] },
    the1: { zone: 'b', at: 'card_s1', rot: [0, 0, 0], hold: { socket: 'FRONT', offset: [0, 0.04, 0.22] } },
    the2: { zone: 'b', at: 'card_s2', rot: [0, 0, 0] },
    the3: { zone: 'b', at: 'card_s3', rot: [0, 0, 0] },
    khaybanh_b: { zone: 'b', model: 'khaybanh', at: 'khaybanh_b', rot: [0, 8, 0] },
    bongtho_b: { zone: 'b', model: 'bongtho', at: 'bongtho_b', hidden: true },
    micro_c: { zone: 'c', model: 'micro', at: 'microspot_c', rot: [0, -12, 0] },
    gianhac_c: { zone: 'c', model: 'gianhac', at: 'gianhac_c', rot: [0, 10, 0] },
    the1_c: { zone: 'c', model: 'the1', at: 'the1_c_spot', rot: [0, 10, 0], scale: 0.72 },
    the2_c: { zone: 'c', model: 'the2', at: 'the2_c_spot', rot: [0, 10, 0], scale: 0.72 },
    the3_c: { zone: 'c', model: 'the3', at: 'the3_c_spot', rot: [0, 10, 0], scale: 0.72 },
    khaybanh_c: { zone: 'c', model: 'khaybanh', at: 'khaybanh_c', rot: [0, 14, 0] },
    bongtho_c: { zone: 'c', model: 'bongtho', at: 'bongtho_c', hidden: true },
    sothamtu: { zone: 'c', at: 'sothamtu', rot: [0, -10, 0], off: ['viet1', 'viet2', 'dauan'] },
    dauan: { zone: 'c', at: { at: 'sothamtu', d: [0, 0.10, 0] }, hidden: true },
    trangbay: { zone: 'c', at: { at: 'sothamtu', d: [0.06, 0.20, 0.06] }, rot: [-14, 0, 0], hidden: true },
  },
  dress: [
    ['camTuCau', A - 3.6, -0.78, 10, 0.92],
    ['tulip', A + 3.85, -0.80, 0, 0.92],
    ['chauHoa', B - 3.7, -0.84, 12, 0.94],
    ['tulip', B + 3.9, -0.80, -8, 0.92],
    ['camTuCau', C - 3.55, -0.82, 10, 0.92],
    ['tulip', C + 3.9, -0.82, -10, 0.92],
  ],
  butterflies: [
    ['Hong', A - 2.4, 1.55, -0.85, 0.42, 0.85],
    ['Vang', C + 2.4, 1.62, -0.90, 0.45, 0.82],
  ],
  flocks: [{ model: 'chim', at: [1.0, 5.8, -9.2], r: [5.5, 0.4, 2.0], n: 6, v: 0.82, s: 2.2, kind: 'fly' }],
  scenes: [
    // ── Cảnh 1: Nếp đâu rồi? (Trang 1, khu a — Phòng nhạc nhà Én)
    {
      zone: 'a',
      light: 'day',
      title: 'Nếp đâu rồi?',
      camera: { target: [A + 0.12, 1.24, -1.35], yaw: 0, pitch: 3, dist: 6.4, fov: 42 },
      close: { target: [A + 0.05, 0.78, -1.22], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      startActors: {
        bong: { x: A - 0.98, z: -1.08, yaw: 26 },
        com: { x: A - 0.08, z: -1.12, yaw: -16 },
        sao: { x: A - 0.56, y: 1.38, z: -1.08, yaw: 10 },
      },
      setup: [
        ['show', 'micro_a'],
        ['show', 'gianhac_a'],
        ['show', 'dauchan1'],
        ['show', 'dauchan2'],
        ['show', 'dauchan3'],
      ],
      cham: [
        { goc: 't1.c1', at: 'bong', d: [0, 0.46, 0], tu: 0, den: 1 },
        { goc: 't1.c2', at: 'dauchan1', d: [0, 0.12, 0], tu: 2, den: 3 },
        { goc: 't1.c3', at: 'kinhlup', d: [0, 0.40, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't1.l1',
          do: [['pose', 'bong', 'wave', [A - 0.4, 2.6]], ['pose', 'com', 'idle', [A + 0.1, 2.6]]],
        },
        {
          goc: 't1.l2',
          focus: { target: [A - 0.62, 0.74, -1.08], yaw: 3, pitch: 5, dist: 3.4, fov: 41 },
          do: [['pose', 'bong', 'cheer', [A - 0.4, 2.4], true], ['face', 'com', 'bong']],
        },
        {
          goc: 't1.l3',
          focus: { target: [A + 0.72, 0.62, -1.68], yaw: -4, pitch: 7, dist: 3.3, fov: 41 },
          do: [['pose', 'com', 'pointAt', 'micro_a'], ['pose', 'bong', 'idle', 'micro_a']],
        },
        {
          goc: 't1.l4',
          focus: { target: [A + 0.02, 0.80, -1.16], yaw: -2, pitch: 5, dist: 3.2, fov: 41 },
          do: [['pose', 'com', 'gasp', [A + 0.1, 2.4], true], ['face', 'bong', 'com']],
        },
        {
          goc: 't1.l5',
          do: [
            ['appear', 'kinhlup', [A + 0.78, 1.14, -2.18], 'dauchan1'],
            ['emit', 'sparkle', [A + 0.78, 1.24, -2.06], { n: 12, area: [0.18, 0.18, 0.10] }],
            ['pose', 'com', 'inspectGlasses', 'dauchan1'],
          ],
          interactive: {
            type: 'tap',
            hint: '🔍 Chạm soi đủ 3 dấu chân mèo dính bột trắng nhé!',
            doneText: '🐾 Dấu chân bột trắng dẫn về phía Bếp!',
            focus: { target: [A + 1.04, 0.24, -1.18], yaw: 0, pitch: 24, dist: 3.20, fov: 42 },
            targets: [
              {
                at: { at: 'dauchan1', d: [0, 0.04, 0] },
                size: 76,
                do: [['fly', 'kinhlup', [A + 0.56, 1.10, -2.16], 'dauchan1', 2.4], ['emit', 'sparkle', 'dauchan1', { n: 10, area: [0.14, 0.06, 0.12] }]],
              },
              {
                at: { at: 'dauchan2', d: [0, 0.04, 0] },
                size: 76,
                do: [['fly', 'kinhlup', [A + 1.04, 1.10, -2.16], 'dauchan2', 2.4], ['emit', 'sparkle', 'dauchan2', { n: 10, area: [0.14, 0.06, 0.12] }]],
              },
              {
                at: { at: 'dauchan3', d: [0, 0.04, 0] },
                size: 76,
                do: [['fly', 'kinhlup', [A + 1.62, 1.10, -2.16], 'dauchan3', 2.4], ['emit', 'sparkle', 'dauchan3', { n: 10, area: [0.14, 0.06, 0.12] }]],
              },
            ],
            onDone: [
              ['fly', 'kinhlup', [A + 0.78, 1.14, -2.18], 'com', 2.2],
              ['pose', 'com', 'cheer', [A + 0.6, 2.6]],
              ['pose', 'bong', 'clap', 'com'],
            ],
          },
        },
        {
          goc: 't1.l6',
          focus: { target: [A + 0.66, 1.02, -1.96], yaw: -4, pitch: 5, dist: 3.1, fov: 41 },
          do: [
            ['fly', 'kinhlup', [A + 0.78, 1.14, -2.18], [A + 0.6, 2.6], 1.6],
            ['pose', 'kinhlup', 'wave', [A + 0.5, 2.6], true],
            ['face', 'com', 'kinhlup'],
          ],
        },
        {
          goc: 't1.l7',
          focus: { target: [A + 0.14, 0.94, -1.04], yaw: -4, pitch: 4, dist: 3.8, fov: 41 },
          do: [
            ['fly', 'sao', [A - 0.18, 1.38, -1.02], [A + 0.8, 2.0], 1.4],
            ['pose', 'sao', 'pointAt', 'dauchan3', true],
            ['pose', 'com', 'cheer', [A + 0.5, 2.4]],
            ['pose', 'bong', 'cheer', [A + 0.4, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 2: Nếp trong Bếp (Trang 2, khu b — Bếp nhà Nếp hồng đào)
    {
      zone: 'b',
      light: 'day',
      title: 'Nếp trong Bếp',
      camera: { target: [B + 0.12, 1.34, -1.42], yaw: 0, pitch: 3, dist: 7.0, fov: 42 },
      close: { target: [B + 0.20, 0.76, -1.36], yaw: 0, pitch: 5, dist: 4.1, fov: 41 },
      travelMs: 5300,
      startActors: {
        bong: { x: B - 1.38, z: -1.00, yaw: 32 },
        com: { x: B + 0.42, z: -0.78, yaw: 26 },
        nep: { x: B + 1.56, z: -1.86, yaw: -24 },
        sao: { x: B - 0.62, y: 1.40, z: -1.08, yaw: 18 },
        kinhlup: { x: B + 1.02, y: 1.14, z: -2.26, yaw: -16 },
      },
      setup: [
        ['show', 'khaybanh_b'],
        ['hide', 'bongtho_b'],
        ['show', 'the1'],
        ['show', 'the2'],
        ['show', 'the3'],
        ['put', 'the2', 'stool_card2', [0, -14, 0], 0, 0],
        ['put', 'the3', 'stool_card3', [0, -18, 0], 0, 0],
        ['hold', 'nep', 'the1'],
      ],
      cham: [
        { goc: 't2.c1', at: 'nep', d: [0, 0.56, 0], tu: 0, den: 2 },
        { goc: 't2.c2', at: 'the2', d: [0, 0.20, 0], tu: 3, den: 4 },
        { goc: 't2.c3', at: 'com', d: [0, 0.54, 0], tu: 5, den: 6 },
      ],
      beats: [
        {
          goc: 't2.l1',
          do: [
            ['pose', 'nep', 'bendPull', [B + 1.0, 2.2]],
            ['face', 'bong', 'nep'],
            ['face', 'com', 'nep'],
          ],
        },
        {
          goc: 't2.l2',
          focus: { target: [B - 0.86, 0.74, -1.08], yaw: 4, pitch: 5, dist: 3.4, fov: 41 },
          do: [['pose', 'bong', 'reachTouch', 'nep', true]],
        },
        {
          goc: 't2.l3',
          focus: { target: [B + 1.44, 0.72, -1.86], yaw: -6, pitch: 5, dist: 2.95, fov: 41 },
          do: [['pose', 'nep', 'gasp', [B + 0.8, 2.4], true]],
        },
        {
          goc: 't2.l4',
          focus: { target: [B + 0.72, 0.78, -1.36], yaw: -2, pitch: 5, dist: 3.6, fov: 41 },
          do: [['pose', 'com', 'wave', 'nep', true], ['pose', 'nep', 'idle', 'com']],
        },
        {
          goc: 't2.l5',
          focus: { target: [B - 0.14, 0.76, -1.34], yaw: 3, pitch: 5, dist: 3.9, fov: 41 },
          do: [['pose', 'bong', 'clap', 'nep', true], ['face', 'com', 'bong']],
        },
        {
          goc: 't2.l6',
          focus: { target: [B + 0.96, 0.78, -1.48], yaw: -4, pitch: 5, dist: 3.6, fov: 41 },
          do: [['pose', 'nep', 'holdShow', 'com', true], ['face', 'com', 'nep']],
        },
        {
          goc: 't2.l7',
          focus: { target: [B + 0.16, 0.94, -1.16], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
          do: [
            ['fly', 'sao', [B - 0.36, 1.40, -1.04], 'nep', 1.4],
            ['pose', 'sao', 'cheer', 'nep', true],
            ['pose', 'com', 'cheer', 'nep'],
          ],
        },
      ],
    },

    // ── Cảnh 3: Tập trước (Trang 3, khu b — Xếp 3 thẻ & tập thở đều)
    {
      zone: 'b',
      light: 'golden',
      title: 'Tập trước',
      camera: { target: [B - 0.08, 1.38, -1.46], yaw: 0, pitch: 3, dist: 7.2, fov: 42 },
      close: { target: [B - 0.12, 0.76, -1.52], yaw: 0, pitch: 8, dist: 3.8, fov: 41 },
      travelMs: 2200,
      startActors: {
        bong: { x: B - 1.48, z: -1.16, yaw: 28 },
        nep: { x: B - 0.16, z: -2.18, yaw: 12 },
        com: { x: B + 1.16, z: -1.16, yaw: -28 },
        sao: { x: B - 0.86, y: 1.40, z: -1.12, yaw: 20 },
        kinhlup: { x: B + 1.12, y: 1.14, z: -2.26, yaw: -16 },
      },
      setup: [
        ['drop', 'nep'],
        ['show', 'khaybanh_b'],
        ['hide', 'bongtho_b'],
        ['show', 'the1'],
        ['show', 'the2'],
        ['show', 'the3'],
        ['size', 'the1', 1, 0],
        ['size', 'the2', 1, 0],
        ['size', 'the3', 1, 0],
        ['put', 'the1', [B + 0.27, 0.504, -1.22], [0, 0, 0], 0, 0],
        ['put', 'the2', [B - 0.63, 0.504, -1.22], [0, 0, 0], 0, 0],
        ['put', 'the3', [B - 0.18, 0.504, -1.22], [0, 0, 0], 0, 0],
      ],
      cham: [
        { goc: 't3.c1', at: 'the2', d: [0, 0.20, 0], tu: 0, den: 0 },
        { goc: 't3.c2', at: 'nep', d: [0, 0.56, 0], tu: 2, den: 2 },
        { goc: 't3.c3', at: 'bong', d: [0, 0.46, 0], tu: 4, den: 6 },
      ],
      beats: [
        {
          goc: 't3.l1',
          do: [['pose', 'com', 'pointAt', 'the2', true], ['face', 'nep', 'com']],
        },
        {
          goc: 't3.l2',
          do: [['pose', 'nep', 'holdShow', [B - 0.16, 2.2], true]],
          interactive: {
            type: 'drag',
            strict: false,
            hint: '🧁 Kéo 3 thẻ hình lên đúng ô thứ tự 1 → 2 → 3 nhé!',
            doneText: '✨ Ba thẻ đã xếp đúng: bột và trứng, khuấy đều, nướng bánh!',
            focus: { target: [B - 0.18, 0.58, -1.46], yaw: 0, pitch: 34, dist: 2.65, fov: 40 },
            items: [
              { prop: 'the1', to: 'slot1', rot: [0, 0, 0], size: 78, goalSize: 68, snap: 44, grab: [0, 0.10, 0] },
              { prop: 'the2', to: 'slot2', rot: [0, 0, 0], size: 78, goalSize: 68, snap: 44, grab: [0, 0.10, 0] },
              { prop: 'the3', to: 'slot3', rot: [0, 0, 0], size: 78, goalSize: 68, snap: 44, grab: [0, 0.10, 0] },
            ],
            onDone: [
              ['emit', 'sparkle', 'slot2', { n: 16, area: [0.55, 0.16, 0.12] }],
              ['pose', 'nep', 'cheer', [B - 0.16, 2.4]],
              ['pose', 'com', 'clap', 'nep'],
              ['pose', 'bong', 'clap', 'nep'],
            ],
          },
        },
        {
          goc: 't3.l3',
          focus: { target: [B - 0.10, 0.80, -1.56], yaw: 0, pitch: 6, dist: 3.9, fov: 41 },
          do: [
            ['put', 'the1', 'slot1', [0, 0, 0], 0, 0],
            ['put', 'the2', 'slot2', [0, 0, 0], 0, 0],
            ['put', 'the3', 'slot3', [0, 0, 0], 0, 0],
            ['pose', 'nep', 'wave', 'com'],
            ['pose', 'com', 'clap', 'nep'],
            ['pose', 'bong', 'clap', 'nep'],
            ['pose', 'sao', 'cheer', 'nep'],
          ],
        },
        {
          goc: 't3.l4',
          do: [
            ['show', 'bongtho_b'],
            ['size', 'bongtho_b', 0.88, 0],
            ['pose', 'bong', 'reachTouch', 'nep', true],
          ],
          interactive: {
            type: 'tap',
            hint: '🌬️ Chạm vòng thở 3 lần cùng Nếp hít vào, thở ra thật chậm!',
            doneText: '😌 Nếp thở đều, tay hết run rồi!',
            focus: { target: [B + 0.04, 0.96, -1.96], yaw: 0, pitch: 5, dist: 2.85, fov: 41 },
            targets: [
              {
                at: { at: 'bongtho_b', d: [0, 0.13, 0] },
                times: 3,
                size: 92,
                each: [
                  ['size', 'bongtho_b', 1.28, 360, 0.88],
                  ['delay', 380, ['size', 'bongtho_b', 0.88, 360, 1.28]],
                  ['emit', 'bubbles', 'bongtho_b', { n: 6, area: [0.14, 0.14, 0.08] }],
                ],
                do: [['emit', 'sparkle', 'bongtho_b', { n: 12, area: [0.18, 0.18, 0.10] }]],
              },
            ],
            onDone: [
              ['pose', 'nep', 'cheer', [B - 0.16, 2.4]],
              ['pose', 'bong', 'clap', 'nep'],
            ],
          },
        },
        {
          goc: 't3.l5',
          focus: { target: [B - 0.12, 0.86, -2.02], yaw: -2, pitch: 5, dist: 3.1, fov: 41 },
          do: [
            ['hide', 'bongtho_b'],
            ['size', 'bongtho_b', 1, 0],
            ['pose', 'nep', 'idle', [B - 0.16, 2.4]],
          ],
        },
        {
          goc: 't3.l6',
          focus: { target: [B - 0.16, 0.88, -2.08], yaw: 2, pitch: 4, dist: 2.8, fov: 41 },
          do: [['pose', 'nep', 'cheer', [B - 0.16, 2.4], true]],
        },
        {
          goc: 't3.l7',
          focus: { target: [B - 0.24, 0.96, -1.32], yaw: 0, pitch: 4, dist: 3.9, fov: 41 },
          do: [
            ['fly', 'sao', [B - 0.62, 1.38, -0.82], 'nep', 1.4],
            ['pose', 'sao', 'cheer', [B, 2.4], true],
            ['pose', 'com', 'clap', 'sao'],
          ],
        },
      ],
    },

    // ── Cảnh 4: Quên mất rồi! (Trang 4, khu c — Sân khấu gỗ nhỏ)
    {
      zone: 'c',
      light: 'golden',
      title: 'Quên mất rồi!',
      camera: { target: [C + 0.02, 1.32, -1.68], yaw: 0, pitch: 3, dist: 6.5, fov: 42 },
      close: { target: [C + 0.0, 0.96, -1.86], yaw: 0, pitch: 4, dist: 4.1, fov: 41 },
      travelMs: 5300,
      startActors: {
        bong: { x: C - 1.16, z: -0.92, yaw: 26 },
        nep: { x: C - 0.02, z: -2.36, yaw: 10 },
        com: { x: C + 1.16, z: -0.92, yaw: -26 },
        sao: { x: C - 0.92, y: 1.42, z: -1.16, yaw: 20 },
        kinhlup: { x: C + 1.14, y: 1.14, z: -2.32, yaw: -16 },
      },
      setup: [
        ['show', 'micro_c'],
        ['show', 'gianhac_c'],
        ['show', 'the1_c'],
        ['show', 'the2_c'],
        ['show', 'the3_c'],
        ['show', 'khaybanh_c'],
        ['hide', 'bongtho_c'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't4.c1', at: 'nep', d: [0, 0.56, 0], tu: 0, den: 2 },
        { goc: 't4.c2', at: 'the2_c', d: [0, 0.18, 0], tu: 4, den: 5 },
        { goc: 't4.c3', at: 'bong', d: [0, 0.46, 0], tu: 6, den: 6 },
      ],
      beats: [
        {
          goc: 't4.l1',
          do: [['pose', 'nep', 'idle', [C, 2.4]], ['face', 'bong', 'nep'], ['face', 'com', 'nep']],
        },
        {
          goc: 't4.l2',
          focus: { target: [C - 0.06, 0.92, -2.32], yaw: -3, pitch: 4, dist: 2.85, fov: 41 },
          do: [['pose', 'nep', 'wave', [C, 2.4], true]],
        },
        {
          goc: 't4.l3',
          focus: { target: [C - 0.04, 0.92, -2.32], yaw: 2, pitch: 4, dist: 2.75, fov: 41 },
          do: [['pose', 'nep', 'gasp', [C, 2.4]]],
        },
        {
          goc: 't4.l4',
          focus: { target: [C - 0.18, 1.04, -1.92], yaw: 0, pitch: 4, dist: 3.6, fov: 41 },
          do: [['pose', 'sao', 'gasp', 'nep', true]],
          interactive: {
            type: 'pick',
            hint: '💛 Nếp quên mất bước hai rồi! Mình nên làm gì?',
            options: ['Hít thở, nhìn thẻ hình', 'Cười trêu bạn ấy', 'Bảo bạn ấy đi về'],
            answer: 0,
            wrong: 'Không đâu! Cười trêu hay bỏ về sẽ làm bạn ấy sợ thêm. Thử chọn cách dịu dàng nhé!',
            doneText: '✨ Đúng rồi! Hít thở thật chậm rồi nhìn thẻ hình để nói tiếp.',
            saiDo: [['pose', 'nep', 'gasp', [C, 2.4]], ['pose', 'bong', 'pointAt', 'nep']],
            onDone: [
              ['pose', 'bong', 'clap', 'nep'],
              ['pose', 'com', 'clap', 'nep'],
              ['pose', 'sao', 'cheer', 'nep'],
            ],
          },
        },
        {
          goc: 't4.l5',
          focus: { target: [C - 0.34, 0.88, -2.26], yaw: 4, pitch: 5, dist: 2.85, fov: 41 },
          do: [
            ['show', 'bongtho_c'],
            ['size', 'bongtho_c', 1.15, 420, 0.72],
            ['delay', 440, ['size', 'bongtho_c', 0.80, 420, 1.15]],
            ['delay', 900, ['hide', 'bongtho_c']],
            ['face', 'nep', 'the2_c'],
            ['emit', 'sparkle', 'the2_c', { n: 10, area: [0.14, 0.14, 0.08] }],
          ],
        },
        {
          goc: 't4.l6',
          focus: { target: [C - 0.24, 0.90, -2.26], yaw: -2, pitch: 4, dist: 2.95, fov: 41 },
          do: [['hide', 'bongtho_c'], ['pose', 'nep', 'pointAt', 'the2_c', true]],
        },
        {
          goc: 't4.l7',
          focus: { target: [C + 0.0, 0.90, -1.36], yaw: 0, pitch: 4, dist: 4.3, fov: 41 },
          do: [
            ['pose', 'bong', 'cheer', [C - 0.6, 2.4]],
            ['pose', 'com', 'cheer', [C + 0.6, 2.4]],
            ['pose', 'nep', 'cheer', [C, 2.4]],
          ],
        },
      ],
    },

    // ── Cảnh 5: Nếp kể xong rồi! (Trang 5, khu c — Đèn vàng hoàng hôn & Sổ Thám Tử)
    {
      zone: 'c',
      light: 'dusk',
      title: 'Nếp kể xong rồi!',
      camera: { target: [C + 0.16, 1.32, -1.68], yaw: 0, pitch: 3, dist: 6.5, fov: 42 },
      close: { target: [C + 0.06, 0.96, -1.78], yaw: 0, pitch: 4, dist: 4.1, fov: 41 },
      travelMs: 2200,
      startActors: {
        bong: { x: C - 1.16, z: -0.92, yaw: 26 },
        nep: { x: C - 0.02, z: -2.36, yaw: 10 },
        com: { x: C + 1.16, z: -0.92, yaw: -26 },
        sao: { x: C - 0.92, y: 1.42, z: -1.16, yaw: 20 },
        kinhlup: { x: C + 1.14, y: 1.14, z: -2.32, yaw: -16 },
      },
      setup: [
        ['show', 'micro_c'],
        ['show', 'gianhac_c'],
        ['show', 'the1_c'],
        ['show', 'the2_c'],
        ['show', 'the3_c'],
        ['show', 'khaybanh_c'],
        ['hide', 'bongtho_c'],
        ['show', 'sothamtu'],
        ['hide', 'sothamtu/viet1'],
        ['hide', 'sothamtu/viet2'],
        ['hide', 'sothamtu/dauan'],
        ['hide', 'dauan'],
        ['hide', 'trangbay'],
      ],
      cham: [
        { goc: 't5.c1', at: 'nep', d: [0, 0.56, 0], tu: 0, den: 2 },
        { goc: 't5.c2', at: 'bong', d: [0, 0.46, 0], tu: 3, den: 4 },
        { goc: 't5.c3', at: 'sao', d: [0, 0.30, 0], tu: 6, den: 8 },
      ],
      beats: [
        {
          goc: 't5.l1',
          do: [['pose', 'nep', 'cheer', [C, 2.4], true]],
        },
        {
          goc: 't5.l2',
          focus: { target: [C + 0.0, 0.94, -1.52], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
          do: [
            ['pose', 'bong', 'clap', 'nep'],
            ['pose', 'com', 'clap', 'nep'],
            ['pose', 'nep', 'wave', [C, 2.4]],
            ['emit', 'confetti', [C, 2.2, -1.8], { n: 22, area: [1.1, 0.1, 0.3] }],
          ],
        },
        {
          goc: 't5.l3',
          focus: { target: [C + 0.86, 0.84, -1.04], yaw: -4, pitch: 4, dist: 3.2, fov: 41 },
          do: [['pose', 'com', 'wave', [C + 0.6, 2.4], true], ['face', 'nep', 'com']],
        },
        {
          goc: 't5.l4',
          focus: { target: [C - 0.02, 0.96, -2.26], yaw: 2, pitch: 4, dist: 3.1, fov: 41 },
          do: [['pose', 'nep', 'cheer', [C, 2.4], true]],
        },
        {
          goc: 't5.l5',
          focus: { target: [C + 0.88, 1.08, -2.20], yaw: -3, pitch: 4, dist: 3.15, fov: 41 },
          do: [['pose', 'kinhlup', 'cheer', [C + 0.5, 2.4], true]],
        },
        {
          goc: 't5.l6',
          focus: { target: [C + 2.04, 0.62, -1.28], yaw: -10, pitch: 26, dist: 1.52, fov: 40 },
          do: [
            ['show', 'sothamtu/viet1'],
            ['show', 'sothamtu/viet2'],
            ['show', 'sothamtu/dauan'],
            ['glow', 'sothamtu/viet1', 0.65, 600, 0],
            ['glow', 'sothamtu/viet2', 0.65, 900, 0],
            ['glow', 'sothamtu/dauan', 0.75, 700, 0],
            ['show', 'dauan'],
            ['put', 'dauan', { at: 'sothamtu', d: [0.04, 0.18, 0.02] }, [0, 0, 0], 700, 0.08],
            ['emit', 'sparkle', 'sothamtu', { ms: 2000, rate: 10, area: [0.20, 0.10, 0.12] }],
          ],
        },
        {
          goc: 't5.l7',
          focus: { target: [C + 1.35, 1.32, -1.45], yaw: 0, pitch: 3, dist: 4.8, fov: 42 },
          do: [
            ['show', 'trangbay'],
            ['put', 'trangbay', { at: 'sothamtu', d: [0.08, 0.70, 0.35] }, [-6, 0, 6], 1100, 0.12],
            ...vo(9),
            ['delay', 1400, ['put', 'trangbay', [C + 5.1, 4.1, -5.8], [-10, -28, 12], 2600, 0.45]],
            ['delay', 300, ['emit', 'sparkle', 'trangbay', { ms: 1600, rate: 8, area: [0.16, 0.10, 0.06] }]],
            ['delay', 1200, ['pose', 'com', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'bong', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'nep', 'wave', [C + 2.0, 2.4]]],
            ['delay', 1200, ['pose', 'kinhlup', 'wave', [C + 2.0, 2.4]]],
            ['delay', 4100, ['hide', 'trangbay']],
          ],
        },
        {
          text: 'Hai câu hỏi nhỏ cho thám tử nhí nào!',
          focus: { target: [C + 0.04, 1.04, -1.45], yaw: 0, pitch: 5, dist: 4.8, fov: 41 },
          do: [
            ['hide', 'trangbay'],
            ['pose', 'com', 'cheer', [C + 0.6, 3.0]],
            ['pose', 'bong', 'wave', [C - 0.6, 3.0]],
            ['pose', 'nep', 'cheer', [C, 3.0]],
          ],
          interactive: { type: 'quiz' },
        },
        {
          goc: 'ket',
          focus: { target: [C + 0.06, 1.02, -1.45], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
          do: [
            ['show', 'dauan'],
            ['glow', 'dauan', 0.65, 800, 0],
            ['pose', 'com', 'clap', [C + 0.6, 3.0]],
            ['pose', 'bong', 'cheer', [C - 0.6, 3.0]],
            ['pose', 'nep', 'cheer', [C, 3.0]],
            ['pose', 'sao', 'cheer', [C, 3.0]],
            ['pose', 'kinhlup', 'cheer', [C + 0.4, 3.0]],
            ['emit', 'confetti', [C + 0.0, 2.2, -1.2], { n: 28, area: [1.2, 0.1, 0.3] }],
          ],
        },
      ],
    },
  ],
};
