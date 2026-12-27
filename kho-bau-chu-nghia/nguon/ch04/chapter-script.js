// Chương 4 · Đẽo Cày Giữa Đường.  a: sân quán mì (x -12) · b: vườn chuối cạnh quán (x 0) · c: sân phơi lúa (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, GO = 'khucgo', HOC = 'hoc', GOC = { at: 'goc', d: [0.02, 0.1, 0] }, HATR = { at: 'hoc', d: [0.12, -0.075, 0.3] };
const dau = (y = 0.3, x = 0) => ({ at: GO, d: [x, y, 0.05] });
const bui = (n, ms, t0 = 0) => Array.from({ length: n }, (_, i) => ['delay', t0 + i * ms, ['emit', 'dust', dau(0.06, 0.2 - 0.25 * (i % 3)), { n: 2 }]]);
const deo = (n, ms, t0 = 0) => [['hold', 'tanaka', 'riu'], ['pose', 'tanaka', 'bendPull', [A - 0.95, 0.2]], ...bui(n, ms, t0)];
const cat = [['put', 'riu', GOC, [0, 20, 200], 500, 0.15]];
// bốn bong bóng: 1 bào nhẵn cán, 2 gọt vừa tay (hợp lý) · 3 đôi đũa, 4 cái bút (lạ)
const BO = { 1: [A - 2.12, 0.98, -0.8], 3: [A - 1.66, 1.42, -1.1], 4: [A - 0.32, 1.42, -1.1], 2: [A + 0.08, 0.98, -0.8] };
const hien = (t0 = 0) => [1, 3, 4, 2].flatMap((k, i) => [['put', `bong${k}`, BO[k], [0, 0, 0], 0, 0], ['delay', t0 + i * 330, ['show', `bong${k}`]], ['delay', t0 + i * 330, ['size', `bong${k}`, 1, 520, 0.05]], ['delay', t0 + i * 330, ['emit', 'bubbles', BO[k], { n: 4 }]]]);
const lac = (k) => [['turn', `bong${k}`, [0, 0, 14], 110], ['delay', 120, ['turn', `bong${k}`, [0, 0, -14], 170, [0, 0, 14]]], ['delay', 300, ['turn', `bong${k}`, [0, 0, 0], 150, [0, 0, -14]]]];
const sang = (k) => [['glow', `bong${k}`, 0.28, 400, 0], ['size', `bong${k}`, 1.16, 400, 1], ['fx', BO[k]]];
const cayLa = (n, ms = 0) => [...['than', 'can', 'meo', 'dep'].map((k) => [n.includes(k) ? 'show' : 'hide', `caygo/${k}`]), ...(ms ? n.map((k) => ['size', `caygo/${k}`, 1, ms, 0.8]) : [])];
const DAI = [1.05, 1.95, 1.05], NGAN = [1.05, 0.62, 1.05];
const khoi = [['emit', 'steam', 'noi', { loop: true, rate: 5, area: [0.12, 0.02, 0.1] }], ['emit', 'steam', 'noi2', { loop: true, rate: 3, area: [0.1, 0.02, 0.08] }]];
export const CHAPTER_SCRIPT = {
  n: 4, id: 'chunghia-ch04', v: 1, icon: '🪵',
  cast: ['tanaka', 'bap', 'nhim', 'may'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    caygo: { zone: 'a', at: GO, off: ['meo', 'dep'] },
    riu: { zone: 'a', at: GOC, rot: [0, 20, 200], hold: { socket: 'R', offset: [0, -0.03, 0.02] } },
    hat: { at: HOC, rot: [0, 0, -30], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    bong1: { zone: 'a', at: BO[1], hidden: true }, bong2: { zone: 'a', at: BO[2], hidden: true }, bong3: { zone: 'a', at: BO[3], hidden: true }, bong4: { zone: 'a', at: BO[4], hidden: true },
    dieu: { zone: 'b', at: [B - 1.8, 1.45, -2.2], rot: [-4, 0, 8], scale: 1.12 },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Sân quán mì Bác Tanaka',
      camera: { target: [A + 0.25, 1.16, -1.3], yaw: 0, pitch: 5, dist: 5.7, fov: 41 }, close: { target: [A - 0.9, 0.86, -1.1], yaw: 0, pitch: 6, dist: 3.2, fov: 41 },
      startActors: { tanaka: { x: A - 0.98, z: -1.62, yaw: 5 }, com: { x: A + 0.32, z: -0.88, yaw: 225 }, bap: { x: A - 2.35, z: -1.2, yaw: 40 }, sao: { x: A - 0.2, y: 1.42, z: -1.5, yaw: -15 }, butlong: { x: A - 1.72, y: 1.2, z: -1.95, yaw: 20 } },
      setup: [...khoi, ['size', 'caygo/can', 1, 0]],
      cham: [{ goc: 't1.c1', at: GO, d: [-0.55, 0.52, 0.05], tu: 1 }, { goc: 't1.c2', at: 'tanaka', d: [0, 0.62, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 1.7, 3.5, -1.2], [0, 0, 0], 0, 0], ['size', 'hat', 1, 0], ['delay', 400, ['put', 'hat', { at: HOC, d: [0, 0, 0.05] }, [0, 0, -30], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', { at: HOC, d: [0, 0.03, 0.08] }]], ['delay', 2900, ['size', 'hat', 0.03, 500, 1]], ['delay', 3450, ['hide', 'hat']], ['pose', 'com', 'gasp', [A - 0.6, 0.4]], ['pose', 'tanaka', 'idle', [A - 0.9, 1]]] },
        { goc: 't1.l2', focus: { target: [A - 0.95, 0.82, -1.1], yaw: 2, pitch: 7, dist: 2.9, fov: 40 }, do: [['hide', 'hat'], ...deo(5, 520, 300)] },
        { goc: 't1.l3', focus: { target: [A - 1.2, 0.84, -1.1], yaw: 3, pitch: 6, dist: 2.9, fov: 40 }, do: [...cat, ['pose', 'bap', 'pointAt', [A - 1.2, 0.6], true], ['delay', 1700, ['pose', 'bap', 'cheer', [A - 1.6, 1.6], true]], ['pose', 'tanaka', 'idle', [A - 1.5, 0.4]]] },
        { goc: 't1.l4', focus: { target: [A - 0.85, 0.98, -1.1], yaw: -2, pitch: 5, dist: 3.1, fov: 40 }, do: [['pose', 'tanaka', 'wave', [A - 1.1, 1.2], true], ['delay', 900, ['pose', 'tanaka', 'bendPull', [A - 0.7, 0.4], true]], ...bui(3, 420, 900), ['delay', 1000, ['size', 'caygo/can', DAI, 1500, 1]], ['delay', 2500, ['fx', dau(1.0, 0.48)]], ['pose', 'bap', 'cheer', [A - 1.6, 1.4]]] },
        { goc: 't1.l5', focus: { target: [A - 0.55, 1.02, -1.15], yaw: 0, pitch: 5, dist: 3.2, fov: 40 }, do: [['size', 'caygo/can', DAI, 0], ['pose', 'sao', 'pointAt', [A - 0.5, 0.4], true], ['turn', 'caygo/can', [0, 0, 5], 300], ['delay', 320, ['turn', 'caygo/can', [0, 0, -5], 420, [0, 0, 5]]], ['delay', 760, ['turn', 'caygo/can', [0, 0, 0], 320, [0, 0, -5]]], ['pose', 'com', 'idle', [A - 0.5, 0.6]]] },
        { goc: 't1.l6', focus: { target: [A - 0.25, 0.82, -1.0], yaw: -3, pitch: 6, dist: 2.6, fov: 40 }, do: [['pose', 'com', 'holdShow', [A + 0.1, 1.8], true], ['delay', 1100, ['pose', 'com', 'pointAt', [A - 0.5, 0.2], true]], ['pose', 'tanaka', 'idle', [A - 0.7, 0.8]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Cái cày méo xệch',
      camera: { target: [A - 0.5, 1.06, -1.2], yaw: 0, pitch: 5, dist: 4.7, fov: 41 }, close: { target: [A - 0.7, 0.86, -1.1], yaw: 0, pitch: 6, dist: 3.1, fov: 41 }, travelMs: 1600,
      startActors: { tanaka: { x: A - 0.98, z: -1.62, yaw: 5 }, com: { x: A + 0.32, z: -0.88, yaw: 235 }, bap: { x: A - 2.35, z: -1.2, yaw: 40 }, nhim: { x: A + 3.1, z: -0.3, yaw: 270 }, sao: { x: A - 0.2, y: 1.42, z: -1.5, yaw: -15 }, butlong: { x: A - 1.72, y: 1.2, z: -1.95, yaw: 20 } },
      setup: [...khoi, ['hide', 'hat'], ...cayLa(['than', 'can']), ['size', 'caygo/can', DAI, 0], ['put', 'riu', GOC, [0, 20, 200], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0] }, { goc: 't2.c2', at: 'nhim', d: [0, 0.4, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', do: [['walk', 'com', [A + 0.1, -1.55], [A - 0.2, 0.4], 1.2], ['walk', 'nhim', [A + 0.42, -0.72], [A - 0.4, -0.3], 1.9, 'gasp']] },
        { goc: 't2.l2', focus: { target: [A - 0.2, 0.86, -1.0], yaw: -3, pitch: 6, dist: 2.7, fov: 40 }, do: [['walk', 'nhim', [A + 0.42, -0.72], [A - 0.2, 0.6], 2], ['pose', 'nhim', 'pointAt', [A - 0.3, 0.4], true], ['delay', 1700, ['pose', 'nhim', 'gasp', [A + 0.1, 1.2], true]], ['face', 'tanaka', [A, 0.6]]] },
        { goc: 't2.l3', focus: { target: [A - 0.85, 0.9, -1.1], yaw: -2, pitch: 6, dist: 2.9, fov: 40 }, do: [['pose', 'tanaka', 'holdShow', [A - 0.7, 1.2], true], ['delay', 900, ['pose', 'tanaka', 'bendPull', [A - 0.7, 0.4], true]], ...bui(4, 380, 900), ['delay', 1000, ['size', 'caygo/can', NGAN, 1500, DAI]]] },
        { goc: 't2.l4', focus: { target: [A - 0.9, 0.78, -1.05], yaw: 0, pitch: 8, dist: 2.7, fov: 40 }, do: [['size', 'caygo/can', NGAN, 0], ['pose', 'bap', 'pointAt', [A - 1.3, 0.3]], ['pose', 'nhim', 'pointAt', [A - 0.4, 0.2]], ['pose', 'tanaka', 'bendPull', [A - 0.95, 0.2]], ...bui(4, 380), ['delay', 1650, ['emit', 'smoke', dau(0.2), { n: 8, area: [0.4, 0.1, 0.05] }]], ['delay', 1750, ['hide', 'caygo/than']], ['delay', 1750, ['hide', 'caygo/can']], ['delay', 1750, ['show', 'caygo/meo']], ['delay', 1750, ['size', 'caygo/meo', 1, 500, 0.7]], ['delay', 2100, ['pose', 'tanaka', 'gasp', [A - 0.9, 1]]]] },
        { goc: 't2.l5', focus: { target: [A - 1.1, 0.92, -1.15], yaw: 2, pitch: 6, dist: 2.9, fov: 40 }, do: [...cayLa(['meo']), ['size', 'caygo/meo', 1, 0], ['fly', 'butlong', [A - 1.66, 1.02, -1.35], [A - 1.4, 1.6], 1.6], ['delay', 1100, ['pose', 'butlong', 'pointAt', [A - 1.1, 0.6], true]], ['pose', 'tanaka', 'idle', [A - 0.5, 1.0]]] },
        { goc: 't2.l6', focus: { target: [A - 0.35, 0.86, -1.2], yaw: -2, pitch: 6, dist: 2.7, fov: 40 }, do: [['fly', 'butlong', [A - 1.72, 0.98, -1.95], [A - 1.2, 1.4]], ['walk', 'nhim', [A + 1.0, -1.05], [A + 0.1, 0.4], 1.1], ['pose', 'com', 'holdShow', [A - 0.1, 1.6], true], ['delay', 1500, ['pose', 'com', 'cheer', [A - 0.2, 1.4], true]], ['pose', 'tanaka', 'idle', [A - 0.2, 0.2]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Chọn ý hợp lý',
      camera: { target: [A - 0.6, 1.24, -1.1], yaw: 0, pitch: 2.5, dist: 4.7, fov: 41 }, close: { target: [A - 0.9, 0.86, -1.1], yaw: 0, pitch: 6, dist: 3.1, fov: 41 }, travelMs: 1600,
      startActors: { tanaka: { x: A - 0.98, z: -1.62, yaw: 5 }, com: { x: A + 0.72, z: -0.9, yaw: -50 }, may: { x: A + 1.5, z: -1.25, yaw: -30 }, bap: { x: A - 2.85, z: -1.25, yaw: 40 }, nhim: { x: A + 2.3, z: -0.72, yaw: -35 }, sao: { x: A + 1.9, y: 1.42, z: -1.7, yaw: -15 }, butlong: { x: A - 3.5, y: 1.15, z: -1.6, yaw: 25 } },
      setup: [...khoi, ['hide', 'hat'], ...cayLa(['meo']), ['size', 'caygo/meo', 1, 0], ['put', 'riu', GOC, [0, 20, 200], 0, 0]],
      cham: [{ goc: 't3.c1', at: 'may', d: [0, 0.42, 0], tu: 1, den: 3 }, { goc: 't3.c2', at: 'tanaka', d: [0, 0.62, 0], tu: 4 }],
      beats: [
        { goc: 't3.l1', do: [...hien(300), ['pose', 'com', 'gasp', [A + 0.1, 1.2]], ['pose', 'tanaka', 'gasp', [A - 0.9, 1.2]]] },
        { goc: 't3.l2', focus: { target: [A + 0.35, 0.92, -1.1], yaw: -2, pitch: 5, dist: 3.0, fov: 40 }, do: [...[1, 2, 3, 4].flatMap((k) => [['show', `bong${k}`], ['size', `bong${k}`, 1, 0]]), ['pose', 'may', 'pointAt', [A + 0.9, 0.7], true], ['delay', 1700, ['pose', 'may', 'holdShow', [A + 1.2, 1.4], true]], ['pose', 'com', 'idle', [A + 0.2, 1.0]], ['pose', 'tanaka', 'idle', [A - 0.7, 1.4]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: { target: [A - 1.0, 1.0, -1.0], yaw: 0, pitch: 4, dist: 3.4, fov: 40 }, targets: [{ at: 'bong1', size: 88, do: sang(1) }, { at: 'bong3', size: 88, sai: true, do: lac(3) }, { at: 'bong4', size: 88, sai: true, do: lac(4) }, { at: 'bong2', size: 88, do: sang(2) }],
            onDone: [['pose', 'com', 'cheer', [A + 0.4, 1.8]], ['pose', 'tanaka', 'clap', [A - 0.9, 1.4]]] } },
        { goc: 't3.l3', focus: { target: [A - 0.95, 0.92, -1.0], yaw: 0, pitch: 5, dist: 3.1, fov: 40 }, do: [...[1, 2].flatMap((k) => [['show', `bong${k}`], ['size', `bong${k}`, 1.16, 0], ['glow', `bong${k}`, 0.28, 500, 0.05], ['emit', 'sparkle', BO[k], { ms: 2400, rate: 8, area: [0.2, 0.18, 0.03] }]]), ...[3, 4].flatMap((k) => [['delay', 300, ['size', `bong${k}`, 0.03, 600, 1]], ['delay', 950, ['hide', `bong${k}`]]]), ['pose', 'com', 'cheer', [A + 0.4, 1.8]]] },
        { goc: 't3.l4', focus: { target: [A - 0.95, 0.86, -1.1], yaw: 0, pitch: 6, dist: 2.75, fov: 40 }, do: [['hide', 'bong3'], ['hide', 'bong4'], ['pose', 'tanaka', 'clap', [A - 0.9, 1.4], true], ...[1, 2].flatMap((k) => [['delay', 700, ['put', `bong${k}`, dau(0.35, k === 1 ? 0.1 : 0.35), [0, 0, 0], 900, 0.15]], ['delay', 900, ['size', `bong${k}`, 0.05, 700, 1.16]], ['delay', 1620, ['hide', `bong${k}`]]]), ['delay', 1500, ['pose', 'tanaka', 'bendPull', [A - 0.95, 0.2], true]], ...bui(3, 300, 1500), ['delay', 1700, ['emit', 'light', dau(0.3), { n: 10, area: [0.4, 0.2, 0.04] }]], ['delay', 1800, ['hide', 'caygo/meo']], ['delay', 1800, ['show', 'caygo/dep']], ['delay', 1800, ['size', 'caygo/dep', 1, 500, 0.75]], ['delay', 2800, ['pose', 'tanaka', 'cheer', [A - 0.9, 1.4], true]]] },
        { goc: 't3.l5', focus: { target: [A - 0.85, 0.52, -0.9], yaw: 0, pitch: 11, dist: 2.2, fov: 40 }, do: [['hide', 'bong1'], ['hide', 'bong2'], ...cayLa(['dep']), ['size', 'caygo/dep', 1, 0], ['glow', 'caygo/dep', 0.14, 700, 0], ['delay', 900, ['glow', 'caygo/dep', 0, 700, 0.14]], ['pose', 'tanaka', 'cheer', [A - 0.9, 1.4]], ['put', 'hat', { at: HOC, d: [0, 0, 0.02] }, [0, 0, -30], 0, 0], ['show', 'hat'], ['size', 'hat', 1, 400, 0.1], ['delay', 1300, ['put', 'hat', { at: HOC, d: [0.03, -0.09, 0.2] }, [0, 0, -150], 550, 0.03]], ['delay', 1900, ['put', 'hat', HATR, [0, 0, -270], 700, 0.02]], ['delay', 2600, ['fx', HATR]], ['delay', 2600, ['glow', 'hat', 0.6, 500, 0]], ['fly', 'butlong', [A - 2.5, 1.45, -2.1], [A - 1.6, 1.4]]] },
        { goc: 't3.l6', focus: { target: [A + 0.1, 1.0, -1.1], yaw: 0, pitch: 5, dist: 2.8, fov: 40 }, do: [['show', 'hat'], ['size', 'hat', 1, 0], ['fly', 'sao', [A + 0.05, 1.3, -1.3], [A + 0.1, 1.8], 2.2], ['delay', 900, ['pose', 'sao', 'cheer', [A + 0.1, 2.2], true]], ['pose', 'com', 'cheer', [A + 0.4, 1.8]], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.25], ['delay', 950, ['hold', 'com', 'hat']], ['delay', 960, ['pose', 'com', 'holdShow', [A + 0.4, 1.8]]], ['pose', 'tanaka', 'clap', [A - 0.6, 1.4]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Nghe bạn nói hết',
      camera: { target: [B + 0.1, 1.12, -1.5], yaw: 0, pitch: 5, dist: 5.2, fov: 41 }, close: { target: [B + 0.05, 0.9, -1.5], yaw: 0, pitch: 6, dist: 3.3, fov: 41 }, travelMs: 5400,
      startActors: { bap: { x: B - 0.95, z: -1.95, yaw: 25 }, may: { x: B + 0.12, z: -2.25, yaw: 0 }, com: { x: B + 1.12, z: -1.75, yaw: -35 }, sao: { x: B - 2.65, y: 1.02, z: -1.0, yaw: 25 }, butlong: { x: B + 1.9, y: 1.1, z: -1.75, yaw: -25 } },
      setup: [['hide', 'hat'], ...cayLa(['dep']), ['stop', 'steam']],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0] }, { goc: 't4.c2', at: 'bap', d: [0, 0.5, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'may', 'holdShow', [B + 0.1, 1.4], true], ['delay', 1700, ['pose', 'may', 'pointAt', [B - 0.4, 0.4], true]]] },
        { goc: 't4.l2', focus: { target: [B - 1.05, 1.08, -1.7], yaw: 2, pitch: 4, dist: 3.1, fov: 40 }, do: [['put', 'dieu', [B - 1.72, 1.74, -1.6], [-2, 0, 8], 1100, 0.1], ['pose', 'bap', 'holdShow', [B - 0.5, 1.2], true], ['delay', 1600, ['pose', 'bap', 'cheer', [B - 0.5, 1.2], true]], ...[0, 1, 2].flatMap((i) => [['delay', 1100 + i * 700, ['turn', 'dieu/duoi', [0, 0, 8], 340, [0, 0, -8]]], ['delay', 1450 + i * 700, ['turn', 'dieu/duoi', [0, 0, -8], 340, [0, 0, 8]]]]), ['face', 'may', 'bap'], ['face', 'com', 'bap']] },
        { goc: 't4.l3', focus: { target: [B + 0.75, 0.86, -1.7], yaw: -3, pitch: 6, dist: 2.6, fov: 40 }, do: [['pose', 'com', 'holdShow', [B + 0.7, 1.4], true], ['delay', 1700, ['pose', 'com', 'clap', [B + 0.5, 1.2], true]], ['pose', 'may', 'idle', [B + 0.6, 0.6]]] },
        { goc: 't4.l4', focus: { target: [B - 0.65, 1.06, -1.75], yaw: 2, pitch: 4, dist: 3.1, fov: 40 }, do: [['pose', 'bap', 'cheer', [B - 0.3, 1.0], true], ['delay', 1500, ['pose', 'bap', 'clap', [B, 0.6], true]], ['pose', 'may', 'clap', [B - 0.2, 0.6]]] },
        { goc: 't4.l5', focus: { target: [B + 1.1, 1.0, -1.5], yaw: -4, pitch: 5, dist: 2.8, fov: 40 }, do: [['pose', 'butlong', 'pointAt', [B + 1.3, 0.8], true], ['delay', 1700, ['pose', 'butlong', 'cheer', [B + 1.6, 1.4], true]], ['pose', 'com', 'idle', [B + 1.4, 0.8]]] },
        { goc: 't4.l6', focus: { target: [B - 0.95, 1.0, -1.6], yaw: 2, pitch: 5, dist: 3.5, fov: 40 }, do: [['pose', 'sao', 'cheer', [B - 1.7, 1.6], true], ['pose', 'bap', 'cheer', [B - 0.7, 1.4]], ['pose', 'may', 'cheer', [B, 1.4]], ['pose', 'com', 'cheer', [B + 0.6, 1.4]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, focusChu: { target: [C + 1.2, 0.80, -1.15], pitch: 4.8, dist: 3.1 }, ban: { bap: { x: -1.78, z: -1.25, yaw: 35 }, may: { x: -2.45, z: -1.0, yaw: 40 } }, sao: { x: -2.15, y: 1.32, z: -1.5 } }),
  ],
};
