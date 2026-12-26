// Chương 26 · Chai nước phồng bụng trong ngăn đá (nước đông thành đá thì nở ra). Nguồn: facts/ch26.md
// Ba khu trên một lối ván phủ tuyết: a Quán Ấm Bên Hồ (x -12,5) · b bờ kính nhìn vào lòng hồ (x 0) · c Lâu Đài Băng, chai nước khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), to = (x, y, z) => ({ at: 'chaida', d: [x, y, z] }), vong = (x, y, z) => ({ at: 'vongda', d: [x, y, z] });
// 24 hạt nước (tính trong src/hat.py): LONG lúc lỏng, KHUAY các chỗ trượt qua, BANG lúc đông thành tổ ong
const LONG = [[-0.439,0.442],[-0.453,0.248],[-0.3,0.17],[-0.342,0.7],[-0.346,0.0],[-0.293,0.533],[-0.143,0.252],[-0.174,0.0],[-0.17,0.7],[-0.16,0.423],[-0.002,0.0],[-0.022,0.525],[0.012,0.177],[0.002,0.7],[0.157,0.27],[0.17,0.0],[0.174,0.7],[0.131,0.447],[0.342,0.0],[0.3,0.508],[0.298,0.172],[0.346,0.7],[0.447,0.261],[0.455,0.433]];
const KHUAY = [[[-0.378,0.094],[-0.242,0.0],[-0.141,0.13],[-0.455,0.405],[-0.04,0.0],[-0.357,0.272],[-0.006,0.225],[0.123,0.024],[-0.304,0.47],[-0.171,0.293],[0.269,0.1],[-0.139,0.455],[0.159,0.223],[-0.251,0.627],[0.159,0.397],[0.392,0.211],[-0.103,0.699],[0.012,0.521],[0.455,0.363],[0.17,0.569],[0.315,0.451],[0.062,0.7],[0.397,0.594],[0.27,0.7]],[[-0.411,0.194],[-0.309,0.017],[-0.195,0.152],[-0.455,0.516],[-0.131,0.0],[-0.375,0.357],[-0.036,0.215],[0.034,0.0],[-0.296,0.559],[-0.179,0.325],[0.196,0.034],[-0.103,0.471],[0.127,0.187],[-0.169,0.664],[0.167,0.391],[0.333,0.126],[-0.008,0.7],[0.056,0.515],[0.455,0.237],[0.22,0.547],[0.338,0.358],[0.157,0.7],[0.449,0.48],[0.349,0.654]],[[-0.442,0.326],[-0.394,0.111],[-0.238,0.165],[-0.415,0.623],[-0.228,0.0],[-0.35,0.463],[-0.085,0.226],[-0.063,0.0],[-0.238,0.627],[-0.167,0.369],[0.101,0.009],[-0.073,0.507],[0.074,0.172],[-0.085,0.69],[0.173,0.32],[0.26,0.054],[0.082,0.7],[0.091,0.498],[0.426,0.107],[0.252,0.536],[0.33,0.268],[0.271,0.7],[0.455,0.375],[0.417,0.536]],[[-0.455,0.389],[-0.434,0.197],[-0.264,0.163],[-0.368,0.674],[-0.29,0.0],[-0.305,0.501],[-0.117,0.237],[-0.123,0.003],[-0.203,0.674],[-0.15,0.398],[0.042,0.003],[-0.034,0.525],[0.035,0.171],[-0.035,0.7],[0.167,0.284],[0.206,0.019],[0.13,0.7],[0.124,0.476],[0.37,0.033],[0.286,0.542],[0.317,0.215],[0.333,0.7],[0.455,0.306],[0.434,0.47]]];
const BANG = [[-0.559,0.645],[-0.559,0.43],[-0.372,0.322],[-0.372,0.968],[-0.372,0.107],[-0.372,0.752],[-0.186,0.43],[-0.186,0.0],[-0.186,1.075],[-0.186,0.645],[-0.0,0.107],[-0.0,0.752],[0.0,0.322],[0.0,0.968],[0.186,0.43],[0.186,0.0],[0.186,1.075],[0.186,0.645],[0.372,0.107],[0.372,0.752],[0.372,0.322],[0.372,0.968],[0.559,0.43],[0.559,0.645]];
const lech = (P, k) => [+(P[k][0] - LONG[k][0]).toFixed(3), +(P[k][1] - LONG[k][1]).toFixed(3), 0];
const TRUOT = [...KHUAY.slice(1), LONG].flatMap((P, s) => LONG.map((_, k) => ['delay', 300 + s * 900, ['move', `chaito/h${k}`, lech(P, k), 860, lech(KHUAY[s], k)]]));   // chen chúc, trượt qua nhau
const KX = 1.2, KY = 1.16, UP = 0.199, CO = ['co', 'khan'];
const DONG = [...LONG.map((_, k) => ['move', `chaito/h${k}`, lech(BANG, k), [0, 0, 0]]), ['size', 'chaito/than', [KX, KY, 1.05], [1, 1, 1]], ['size', 'chaito/vien', [KX, KY, 1.05], [1, 1, 1]], ['size', 'chaito/nuoc', [KX, 1.33, 1], [1, 1, 1]], ['move', 'chaito/co', [0, UP, 0], [0, 0, 0]], ['move', 'chaito/khan', [0, UP, 0], [0, 0, 0]], ['move', 'chaito/nap', [0, UP + 0.03, 0], [0, 0, 0]], ['size', 'nkto/cot', [1, 0.5, 1], [1, 1.8, 1]]];
const NAMTAY = [['show', 'chaito/tay'], ['show', 'chaito/bang'], ['size', 'chaito/bang', [KX, KY, 1], 0], ['hide', 'chaito/nuoc']];
const DADONG = [...DONG.map(([op, ref, v]) => [op, ref, v, 0]), ...NAMTAY];   // trạng thái đã đông, cho các lời sau
const H6 = [['h1', 0, 1.2], ['h2', -0.2598, 0.75], ['h3', 0.2598, 0.75]];
const DUVONG = [...H6.map(([h, x, y]) => ['put', h, vong(x, y, 0.125), [0, 0, 0], 0]), ['show', 'vongsau/tay'], ['show', 'vongsau/trong']];
const S = 1.15, HY = 0.160 * S, HX = 0.5, YA = 0.086, YL = 0.077, FZ = 0.11 * S + 0.006;   // hai hộp thử trên lò sưởi và trên khay tuyết
const DAN = [['put', 'mt1', thu(-HX, YA + HY, FZ), [0, 0, 0], 0], ['put', 'mt2', thu(HX, YL + HY, FZ), [0, 0, 0], 0]];
const QUADEM = [['show', 'hoplanh/da'], ['show', 'hoplanh/u'], ['turn', 'dongho/kim', [0, 0, -180], 0]];
export const CHAPTER_SCRIPT = {
  n: 26, id: 'bephoahoc-ch26', v: 1, icon: '🧊', title: 'Chai nước phồng bụng trong ngăn đá',
  lesson: 'Nước đông thành đá thì nở ra một chút. Rót vào hộp nhựa nhớ chừa chỗ trống, và không để chai thủy tinh trong ngăn đá nhé!',
  cast: [['bactunglam', 'Bác Tùng Lam', 1.15]],
  props: {
    chai: { zone: 'a', at: ban(-0.05, 0, 0.04), scale: 1.12, glass: ['vo'] }, chaithuong: { zone: 'a', at: ban(0.42, 0, -0.06), scale: 1.12, glass: ['vo'] },
    hopto: { zone: 'a', at: ban(-0.05, 0, 0.04), scale: 1.35, glass: ['vo'], off: ['nap'], hidden: true }, binh: { zone: 'a', at: ban(0.52, 0, 0.0), scale: 1.25, hidden: true },
    khaytra: { zone: 'a', at: ban(-0.42, 0, 0.12), scale: 1.2, hidden: true }, banhbo: { zone: 'a', at: ban(0.62, 0, 0.12), scale: 1.25, hidden: true }, batcun: { zone: 'a', at: [A - 1.55, 0.05, -0.42], scale: 1.2, hidden: true },
    lo: { zone: 'b', at: thu(-HX, 0, 0) }, tuyetkhay: { zone: 'b', at: thu(HX, 0, 0) }, dongho: { zone: 'b', at: thu(0, 0, -0.10), scale: 1.15 },
    hopam: { zone: 'b', scale: S, at: thu(-HX, YA, 0), glass: ['vo'] }, hoplanh: { zone: 'b', scale: S, at: thu(HX, YL, 0), glass: ['vo'], off: ['da', 'u'] },
    mt1: { zone: 'b', model: 'muiten', scale: 1.25, at: thu(-0.17, 0.006, 0.25), rot: [-90, 0, 0] }, mt2: { zone: 'b', model: 'muiten', scale: 1.25, at: thu(0.15, 0.006, 0.25), rot: [-90, 0, 0] },
    ca1: { zone: 'b', at: [B + 0.98, 0.36, -2.0], scale: 1.25 }, ca2: { zone: 'b', at: [B + 2.05, 0.30, -2.12], scale: 1.15 }, ca3: { zone: 'b', at: [B + 3.12, 0.40, -1.98], scale: 1.3 },
    hatden: { zone: 'b', at: [B - 0.7, 0.8, 0.2], hidden: true },
    chaito: { zone: 'c', at: 'chaida', hidden: true, glass: ['than'], off: ['tay', 'bang'] }, nkto: { zone: 'c', at: 'nkto' },
    vongsau: { zone: 'c', at: 'vongda', off: ['tay', 'trong'] },
    h1: { zone: 'c', model: 'hatnuoc', at: vong(0, 0.382, 0.31) }, h2: { zone: 'c', model: 'hatnuoc', at: vong(-0.28, 0.382, 0.31) }, h3: { zone: 'c', model: 'hatnuoc', at: vong(0.28, 0.382, 0.31) },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['xeTruot', -16.28, 1.35, -29, 0.98], ['buiQuaDo', -8.92, 1.21, 39, 1], ['cuiTuyet', -17.32, -0.35, -38, 0.98], ['chimNho', -17.74, -2.61, 10, 1.07], ['nguoituyet', -9.59, -2.54, -18, 0.94], ['buiQuaDo', -17.03, -1.52, -1, 1.16], ['cuiTuyet', -2.56, 1.31, 19, 1.1], ['xeTruot', 2.56, 1.39, -11, 0.95], ['cayThong', -5.23, -0.65, 16, 1.12], ['chimNho', 2.34, -0.75, -12, 1.05], ['nguoituyet', 5.95, -0.75, -14, 1.05], ['buiQuaDo', -5.06, -2.7, 4, 1.13], ['cuiTuyet', 9.04, 1.25, 28, 0.99], ['xeTruot', 16.21, 1.27, -36, 0.93], ['buiQuaDo', 17.83, -0.59, -19, 0.93], ['cuiTuyet', 14.69, -2.21, 5, 1.12], ['chimNho', 17.8, -2.4, 21, 0.96], ['nguoituyet', 8.76, -1.4, 11, 1.12]],
  scenes: [
    { id: 's1', title: 'Chai nước ăn no quá', zone: 'a', light: 'day',
      camera: { target: [A + 0.45, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.1, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { com: { x: A - 1.6, z: -0.3, yaw: 35 }, bactunglam: { x: A - 1.0, z: -1.9, yaw: 10 }, noi: { x: A + 0.95, z: -0.2, yaw: -10 }, doozie: { x: A + 1.75, z: 0.0, yaw: -35 }, cunbo: { x: A - 2.35, z: 0.2, yaw: 45 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mùa đông tuyết trắng, mặt hồ đông cứng lại. Cả nhóm ghé Quán Ấm Bên Hồ của bác Tùng Lam, chờ uống trà táo nóng hổi.',
          do: [['emit', 'snow', [A + 0.4, 3.4, 0.2], { loop: true, rate: 9, area: [4.2, 0.2, 1.6] }], ['delay', 700, ['pose', 'bactunglam', 'wave', [A - 0.4, 3]]], ['delay', 1500, ['rattle', 1100]], ['delay', 1700, ['pose', 'com', 'wave', [A - 1, 3]]], ['delay', 2600, ['pose', 'doozie', 'wave', [A + 1, 3]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tối qua tớ rót nước đầy tràn một chai nhựa, vặn nắp thật chặt rồi cất vào ngăn đá. Ơ, sáng nay lấy ra sao phủ trắng xóa thế này?',
          do: [['pose', 'noi', 'pointAt', [A + 0.3, 0.7], true], ['delay', 2200, ['pose', 'doozie', 'gasp', [A + 0.6, 1.2]]], ['delay', 3200, ['rattle', 900]]] },
        { voice: 'bactunglam', speaker: 'Bác Tùng Lam', text: 'Chai này lạnh buốt, đừng sờ tay trần nhé. Bác đeo găng giữ chai, bé vuốt cho lớp sương rơi xuống, xem chai thế nào!',
          do: [['pose', 'bactunglam', 'reachTouch', [A - 0.3, 1], true]],
          interactive: { type: 'swipe', hint: '❄️ Vuốt qua lại để phủi sương', at: { at: 'chai', d: [0, 0.18, 0] }, size: 210, need: 1000, focus: { target: [A - 0.32, 0.86, -1.1], yaw: 0, pitch: 9, dist: 1.95, fov: 41 },
            drive: [1, 2, 3, 4, 5, 6].map((k) => ['size', `chai/k${k}`, 0, 1]), during: [['emit', 'snow', { at: 'chai', d: [0, 0.16, 0.14] }, { n: 3, area: [0.1, 0.08, 0.02] }]], duringMs: 260,
            onDone: [['emit', 'sparkle', { at: 'chai', d: [0, 0.2, 0.12] }, { n: 10 }], ['pose', 'bactunglam', 'gasp', [A - 0.3, 1]]], doneText: '😮 Bụng chai phồng to tròn vo!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bụng chai phình ra, nắp cũng bị đội lên. Đặt xuống bàn là chai lắc qua lắc lại, y như con lật đật!',
          focus: { target: [A - 0.55, 0.78, -0.7], yaw: 0, pitch: 7, dist: 3.0, fov: 41, up: 0.05 },
          do: [...[1, 2, 3, 4, 5, 6].map((k) => ['hide', `chai/k${k}`]), ['walk', 'cunbo', [A - 1.0, -0.25], [A - 0.6, 3], 1.7], ['delay', 1300, ['pose', 'cunbo', 'pointAt', [A - 0.3, 0.7], true]], ['walk', 'com', [A - 1.75, -0.35], [A - 0.8, 2], 1.4],
            ['delay', 2600, ['turn', 'chai', [0, 0, 9], 260]], ['delay', 2880, ['turn', 'chai', [0, 0, -8], 420, [0, 0, 9]]], ['delay', 3320, ['turn', 'chai', [0, 0, 6], 420, [0, 0, -8]]], ['delay', 3760, ['turn', 'chai', [0, 0, -4], 380, [0, 0, 6]]], ['delay', 4160, ['turn', 'chai', [0, 0, 0], 360, [0, 0, -4]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi! Đêm qua có ai lén rót thêm nước, chai ăn no quá nên phình bụng. Tớ vẽ ngay lên Kính Mờ Bếp đây!',
          focus: { target: [A + 2.95, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 },
          do: [['walk', 'doozie', [A + 3.85, 0.0], [A + 3.0, 2], 2.0], ['walk', 'noi', [A + 2.15, -0.1], [A + 2.5, 3], 1.7], ['delay', 1300, ['pose', 'noi', 'pointAt', [A + 2.9, 0.8], true]], ['delay', 1500, ['kinh', 've']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Nắp vẫn vặn chặt mà, ai rót thêm được nhỉ? Mình thử cho công bằng nhé: hai hộp nước y như nhau, một hộp để ấm, một hộp để lạnh!',
          do: [['walk', 'com', [A + 0.25, 0.2], [A + 0.4, 3], 2.6], ['delay', 1500, ['pose', 'com', 'cheer', [A + 0.4, 3], true]], ['walk', 'noi', [A + 1.35, 0.15], [A + 1.0, 3], 1.5], ['delay', 1500, ['rattle', 900]], ['walk', 'cunbo', [A - 0.75, 0.25], [A - 0.4, 3], 1.4]] },
      ] },
    { id: 's2', title: 'Hộp ấm, hộp lạnh', zone: 'b', light: 'cloudy',
      camera: { target: [B + 0.35, 1.12, -0.6], yaw: 0, pitch: 6, dist: 6.5, fov: 41 }, close: { target: [B - 0.4, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bactunglam: { x: B - 1.03, z: -1.12, yaw: -15 }, com: { x: B - 3.38, z: -1.0, yaw: 20 }, noi: { x: B - 0.55, z: 0.0, yaw: 0 }, doozie: { x: B + 0.35, z: 0.1, yaw: -15 }, cunbo: { x: B + 4.3, z: 0.1, yaw: -30 } },
      setup: [['stop', 'snow'], ['emit', 'snow', [B + 0.4, 3.4, 0.2], { loop: true, rate: 7, area: [4.4, 0.2, 1.6] }]],
      beats: [
        { voice: 'bactunglam', speaker: 'Bác Tùng Lam', text: 'Bác giữ hồ ở đây. Muốn ngắm hồ thì đứng trên bờ, hoặc trên cầu có lan can. Đừng bao giờ tự bước lên băng, dù trông nó dày lắm nhé!',
          focus: null, do: [['pose', 'bactunglam', 'wave', [B - 2, 3], true], ['delay', 2600, ['pose', 'bactunglam', 'pointAt', [B - 0.4, 0.4], true]], ['delay', 1200, ['face', 'doozie', [B + 1.2, 1.6]]], ['delay', 4200, ['pose', 'cunbo', 'cheer', [B + 3.8, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hai hộp nhựa giống nhau, nước cũng cao bằng nhau. Bé dán mũi tên đỏ vào đúng mặt nước của từng hộp để lát nữa mình so nhé!',
          do: [['pose', 'com', 'pointAt', [B - 2.8, -0.2], true]],
          interactive: { type: 'drag', hint: '👆 Dán mũi tên vào đúng mặt nước', focus: { target: [B - 2.2, 0.80, -1.1], yaw: 0, pitch: 12, dist: 2.35, fov: 41 }, settleMs: 700,
            items: [{ prop: 'mt1', to: thu(-HX, YA + HY, FZ), rot: [0, 0, 0], size: 84 }, { prop: 'mt2', to: thu(HX, YL + HY, FZ), rot: [0, 0, 0], size: 84 }], onDone: [['pose', 'bactunglam', 'clap', [B - 2.2, 2]]], doneText: '📍 Hai hộp có vạch bằng nhau rồi!' } },
        { voice: 'bactunglam', speaker: 'Bác Tùng Lam', text: 'Hộp cam để trên lò sưởi, hộp xanh để trong khay tuyết. Chờ nước đông lâu lắm, có khi cả đêm. Bé xoay kim đồng hồ cho đêm trôi qua nhé!',
          do: [...DAN, ['pose', 'bactunglam', 'pointAt', [B - 1.7, -0.2], true]],
          interactive: { type: 'spin', hint: '🕗 Xoay tròn cho kim đồng hồ chạy', at: { at: 'dongho', d: [0, 0.22, 0] }, size: 190, turns: 3, focus: { target: [B - 2.2, 0.80, -1.1], yaw: 0, pitch: 12, dist: 2.35, fov: 41 },
            drive: [['turn', 'dongho/kim', [0, 0, -180], [0, 0, 120]], ['turn', 'dongho/kimp', [0, 0, -3600], [0, 0, 0]], ['size', 'hoplanh/da', [1, 1, 1], [1, 0.03, 1]], ['size', 'hoplanh/u', [1, 1, 1], [1, 0.03, 1]]],
            steps: [{ at: 0.2, do: [['light', 'night', 900]] }, { at: 0.8, do: [['light', 'cloudy', 900]] }], onDone: [['emit', 'sparkle', { at: 'hoplanh', d: [0, 0.2, 0.14] }, { n: 10 }], ['pose', 'com', 'gasp', [B - 2.8, 0]]], doneText: '🧊 Hộp xanh đông cứng rồi!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ơ, hộp ấm nước vẫn ngang mũi tên, còn đá ở hộp lạnh nhô cao hơn mũi tên kìa! Mà hai hộp đậy kín, có ai rót thêm giọt nào đâu!',
          focus: { target: [B - 2.1, 0.72, -0.9], yaw: 0, pitch: 11, dist: 2.95, fov: 41, up: 0.05 }, do: [...DAN, ...QUADEM, ['walk', 'noi', [B - 2.2, -0.42], [B - 2.1, 3], 1.9], ['delay', 1900, ['pose', 'noi', 'pointAt', [B - 1.8, 0.8], true]], ['delay', 3000, ['glow', 'hoplanh/u', 0.5, 500]], ['delay', 3900, ['glow', 'hoplanh/u', 0, 600, 0.5]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Nồi quay đi, che khăn, hắt-xì-cốc! Tớ thấy một hạt đen đen ló ra dưới vành nắp, rồi lăn tọt vào lại. Lạ ghê!',
          focus: { target: [B - 0.35, 0.74, -0.2], yaw: 0, pitch: 6, dist: 3.2, fov: 41, up: 0.04 },
          do: [...DAN, ...QUADEM, ['walk', 'cunbo', [B + 0.55, 0.15], [B + 0.2, 3], 3.6], ['walk', 'doozie', [B + 1.3, -0.3], [B + 0.5, 2], 2.2], ['walk', 'noi', [B - 0.75, -0.05], [B - 0.7, 3], 1.4], ['delay', 1000, ['sneeze', [B - 1.6, 2.2]]], ['delay', 1900, ['emit', 'snow', [B - 0.7, 1.9, 0.1], { n: 22, area: [0.5, 0.1, 0.3] }]],
            ['delay', 3300, ['show', 'hatden']], ['delay', 3300, ['put', 'hatden', { at: 'noi/top', d: [0.10, -0.06, 0.27] }, [0, 0, 0], 0]], ['delay', 3350, ['pose', 'cunbo', 'pointAt', [B - 0.3, 1.2], true]], ['delay', 4300, ['put', 'hatden', { at: 'noi/top', d: [0.02, -0.08, 0.1] }, [0, 0, 0], 350, 0.02]], ['delay', 4680, ['hide', 'hatden']]] },
        { voice: 'bactunglam', speaker: 'Bác Tùng Lam', text: 'Hồ cũng đông từ trên xuống. Băng nhẹ hơn nước nên nổi thành chiếc nắp, che gió lạnh cho nước bên dưới. Bé chạm ba bạn cá đang nằm yên nhé!',
          do: [...DAN, ...QUADEM, ['hide', 'hatden'], ['walk', 'bactunglam', [B + 0.0, -0.95], [B + 0.8, 1.2], 2.2], ['walk', 'noi', [B - 1.5, 0.15], [B + 0.5, 1.5], 1.6], ['walk', 'cunbo', [B - 0.75, 0.4], [B + 0.5, 1.5], 1.6], ['walk', 'doozie', [B + 4.45, 0.3], [B + 3.4, 1.4], 2.6], ['delay', 1900, ['pose', 'bactunglam', 'pointAt', [B + 0.9, 0.2], true]]],
          interactive: { type: 'tap', hint: '🐟 Chạm ba bạn cá dưới băng', settleMs: 1500, focus: { target: [B + 2.1, 0.68, -1.7], yaw: 0, pitch: 4, dist: 3.65, fov: 41 }, doneText: '🐟 Dưới băng vẫn là nước, cá nằm yên!',
            targets: [1, 2, 3].map((k) => ({ at: `ca${k}`, size: 100, do: [['glow', `ca${k}`, 0.35, 300], ['delay', 900, ['glow', `ca${k}`, 0, 500, 0.35]], ['turn', `ca${k}/duoi`, [0, 28, 0], 260], ['delay', 270, ['turn', `ca${k}/duoi`, [0, -24, 0], 380, [0, 28, 0]]], ['delay', 660, ['turn', `ca${k}/duoi`, [0, 0, 0], 320, [0, -24, 0]]], ['move', `ca${k}/than`, [0, 0, 0], 10], ['emit', 'bubbles', { at: `ca${k}`, d: [0.2, 0.04, 0.05] }, { n: 5 }]] })) } },
      ] },
    { id: 's3', title: 'Hạt nước nắm tay nhau', zone: 'c', light: 'dusk',
      camera: { target: [C + 0.25, 1.16, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [C + 0.2, 0.92, -0.6], yaw: 0, pitch: 6, dist: 4.7, fov: 41 },
      startActors: { noi: { x: C + 0.35, z: 0.3, yaw: 0 }, com: { x: C - 2.85, z: -0.35, yaw: 45 }, doozie: { x: C - 1.05, z: -0.95, yaw: 25 }, cunbo: { x: C - 3.3, z: 0.5, yaw: 40 }, bactunglam: { x: C + 4.65, z: -0.75, yaw: -35 } },
      setup: [['stop', 'snow'], ['emit', 'snow', [C + 0.4, 3.4, 0.2], { loop: true, rate: 7, area: [4.4, 0.2, 1.6] }], ['size', 'nkto/cot', [1, 1.8, 1], 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Không ai rót trộm, vậy cái gì làm chai phình bụng? Hơi nước ơi, phóng to chai nước giúp tớ! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C + 0.3, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', to(0, 0.5, 0.3), { ms: 1500, rate: 26, area: [0.6, 0.3, 0.2] }]],
            ['size', 'chaito', 0.05, 0], ['delay', 1900, ['show', 'chaito']], ['delay', 1950, ['size', 'chaito', 1, 1100, 0.05]], ['delay', 3300, ['fx', to(0, 1.3, 0.5)]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.6, 1]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C - 0.4, 1]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nước là vô số hạt bé tí, mắt không thấy được. Ở đây mình chỉ vẽ hai mươi tư hạt thôi. Khi còn lỏng, chúng chen sát nhau, trượt qua trượt lại.',
          focus: { target: [C + 0.25, 0.98, -1.3], yaw: 0, pitch: 4, dist: 3.2, fov: 41 }, do: [['walk', 'noi', [C + 2.1, 0.1], [C + 1.4, 2], 2.4], ['delay', 500, ['pose', 'doozie', 'pointAt', [C - 0.5, -0.1], true]], ...TRUOT] },
        { voice: 'com', speaker: 'Cốm', text: 'Trời thật lạnh thì hạt nước nắm tay nhau, cứ sáu bạn thành một vòng. Còn thiếu ba bạn, bé kéo các bạn vào vòng nhé!',
          do: [['pose', 'doozie', 'clap', [C - 1.2, 1]], ['pose', 'com', 'pointAt', [C - 2.3, 0.7], true]],
          interactive: { type: 'drag', hint: '💧 Kéo ba hạt nước vào vòng', focus: { target: [C - 1.95, 0.80, -0.9], yaw: 0, pitch: 7, dist: 2.75, fov: 41 }, settleMs: 1700,
            items: H6.map(([h, x, y]) => ({ prop: h, to: vong(x, y, 0.125), rot: [0, 0, 0], size: 76 })), onDone: [['show', 'vongsau/tay'], ['delay', 500, ['show', 'vongsau/trong']], ['delay', 550, ['size', 'vongsau/trong', 1, 500, 0.3]], ['delay', 600, ['emit', 'sparkle', vong(0, 0.9, 0.2), { n: 10 }]], ['pose', 'com', 'cheer', [C - 2.4, 2]]], doneText: '🤝 Nắm tay rồi, giữa vòng có chỗ trống!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Giờ bé kéo cho cả chai lạnh dần nhé! Từng hạt không hề to ra. Chúng nắm tay xếp vòng, giữa vòng trống nên cần rộng chỗ hơn.',
          do: [...DUVONG, ['delay', 900, ['pose', 'doozie', 'pointAt', [C - 0.5, -0.1], true]]],
          interactive: { type: 'slider', hint: '🌡️ Kéo cho chai lạnh dần', from: '💧', to: '❄️', goal: 0.96, focus: { target: [C + 0.35, 1.06, -1.3], yaw: 0, pitch: 4, dist: 3.35, fov: 41 }, drive: DONG,
            steps: [{ at: 0.5, do: [['pose', 'doozie', 'gasp', [C - 0.2, 1]]] }], onDone: [...DADONG, ['fx', to(0, 1.75, 0.3)], ['emit', 'sparkle', to(0, 0.8, 0.4), { n: 18, area: [0.5, 0.4, 0.1] }], ['rattle', 700]], doneText: '🎈 Phụp! Vẫn 24 hạt mà chai phồng bụng!' } },
        { voice: 'bactunglam', speaker: 'Bác Tùng Lam', text: 'Rót mười một cốc nước, đông lại được chừng mười hai cốc đá. Đá không nặng thêm đâu, vẫn từng ấy nước, chỉ chiếm chỗ rộng hơn thôi.',
          focus: { target: [C + 3.45, 0.80, -1.2], yaw: 0, pitch: 5, dist: 3.0, fov: 41 }, do: [...DUVONG, ...DADONG, ['walk', 'noi', [C + 1.55, 0.25], [C + 1.4, 3], 1.6], ['pose', 'bactunglam', 'pointAt', [C + 4.0, 0.4], true]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng ai rót trộm cả! Nước đông lại thì đứng rộng chỗ hơn, nên đẩy phồng bụng chai. Tớ đoán chưa trúng rồi, về sửa hình thôi!',
          focus: { target: [C + 0.55, 0.96, -0.9], yaw: 0, pitch: 5, dist: 4.1, fov: 41, up: 0.03 },
          do: [...DUVONG, ...DADONG, ['walk', 'noi', [C + 1.55, 0.05], [C + 1.4, 3], 1.6], ['delay', 900, ['pose', 'noi', 'cheer', [C + 1.4, 3], true]], ['delay', 800, ['rattle', 1000]], ['pose', 'doozie', 'cheer', [C - 0.7, 3]], ['pose', 'com', 'clap', [C - 2, 3]]] },
      ] },
    { id: 's4', title: 'Nhớ chừa chỗ cho đá', zone: 'a', light: 'morning',
      camera: { target: [A + 0.45, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.1, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { noi: { x: A + 2.15, z: -0.1, yaw: 15 }, doozie: { x: A + 3.85, z: 0.0, yaw: -30 }, com: { x: A - 1.7, z: -0.3, yaw: 40 }, bactunglam: { x: A - 1.0, z: -1.9, yaw: 10 }, cunbo: { x: A - 0.75, z: 0.25, yaw: 20 } },
      setup: [['stop', 'snow'], ['hide', 'chai'], ['hide', 'chaithuong'], ['show', 'hopto'], ['size', 'hopto/nuoc', [1, 0.04, 1], 0], ['show', 'binh']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem vì sao chai nước phồng bụng nhé!',
          focus: { target: [A + 2.95, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 }, do: [['pose', 'noi', 'pointAt', [A + 2.9, 0.8], true], ['face', 'doozie', [A + 3.0, 1.5]]],
          interactive: { type: 'erase', doneText: '🧊 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: nước đông thành đá thì nở ra một chút. Vẫn từng ấy hạt nước, chỉ là các bạn ấy đứng xa nhau hơn.',
          focus: { target: [A + 3.0, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.7, fov: 40, up: 0.05 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.95, 1.0], true], ['pose', 'noi', 'clap', [A + 2.3, 3]]] },
        { voice: 'bactunglam', speaker: 'Bác Tùng Lam', text: 'Làm lại cho khéo nào! Mình dùng hộp nhựa hợp với ngăn đá. Bé rót nước tới vạch xanh thôi, chừa chỗ trống cho đá nở ra nhé!',
          do: [['kinh', 'ro'], ['walk', 'noi', [A + 1.25, 0.15], [A + 0.9, 3], 1.5], ['walk', 'doozie', [A + 2.3, 0.2], [A + 1.6, 3], 1.7], ['walk', 'cunbo', [A - 0.95, 0.4], [A - 0.5, 3], 1.3], ['pose', 'bactunglam', 'reachTouch', [A - 0.2, 1], true], ['put', 'binh', ban(0.35, 0.60, 0.02), [0, 0, 44], 700, 0.1]],
          interactive: { type: 'hold', label: '👇 Giữ để rót', hint: '💧 Rót tới vạch xanh rồi buông tay', window: [0.60, 0.76], ms: 3600, focus: { target: [A - 0.28, 0.88, -1.1], yaw: 0, pitch: 10, dist: 2.1, fov: 41 },
            drive: [['size', 'hopto/nuoc', [1, 1, 1], [1, 0.04, 1]]], during: [['emit', 'pour', ban(-0.03, 0.62, 0.04), { n: 5 }]], duringMs: 110, early: '🙂 Chưa tới vạch xanh, rót thêm chút nữa nhé!', late: '😮 Đầy quá, đá nở ra sẽ đội nắp. Rót lại nhé!',
            onDone: [['put', 'binh', ban(0.52, 0, 0), [0, 0, 0], 700, 0.1], ['delay', 700, ['show', 'hopto/nap']], ['delay', 720, ['move', 'hopto/nap', [0, 0, 0], 500, [0, 0.16, 0]]], ['delay', 1250, ['emit', 'sparkle', 'hopto', { n: 10 }]]], doneText: '👍 Vừa tới vạch, còn chỗ cho đá nở!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Nước đông lại đẩy khỏe lắm, chai thủy tinh có thể nứt vỡ, dù chỉ đựng vơi. Nếu có bạn định cất chai thủy tinh vào ngăn đá thì sao?',
          do: [['show', 'hopto/nap'], ['size', 'hopto/nuoc', [1, 0.67, 1], 0], ['put', 'binh', ban(0.52, 0, 0), [0, 0, 0], 0], ['walk', 'cunbo', [A - 0.2, 0.3], [A, 3], 1.5], ['delay', 900, ['pose', 'cunbo', 'wave', [A, 3], true]], ['pose', 'bactunglam', 'idle', [A - 0.3, 3]]],
          interactive: { type: 'pick', hint: '🍾 Chai thủy tinh thì...', options: ['Cất vào cho mau lạnh', 'Không cất, nhờ người lớn'], answer: 1, wrong: '🤔 Nước nở ra làm vỡ thủy tinh đấy. Chọn lại nhé!', doneText: '🧤 Đúng rồi! Lỡ vỡ thì đứng xa, gọi người lớn.' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trà táo đã nguội bớt, vừa ấm. Bác Tùng Lam bưng ra kèm đĩa bánh bơ. Bé trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp Nước Đá nhé!',
          do: [['hide', 'hopto'], ['hide', 'binh'], ['show', 'khaytra'], ['show', 'banhbo'], ['show', 'batcun'], ['emit', 'steam', { at: 'khaytra', d: [0, 0.12, 0] }, { ms: 5000, rate: 6, area: [0.2, 0.01, 0.02] }], ['pose', 'com', 'cheer', [A - 0.8, 4]], ['pose', 'doozie', 'cheer', [A + 1.6, 4]], ['pose', 'noi', 'cheer', [A + 1, 4]], ['pose', 'bactunglam', 'wave', [A - 0.3, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao chai nước phồng bụng trong ngăn đá?', options: ['Có ai lén rót thêm nước', 'Chai ăn no quá', 'Nước đông lại thì nở ra'], answer: 2, praise: '🎉 Đúng rồi! Đá chiếm nhiều chỗ hơn nước!', hint: 'Nhớ hộp trong khay tuyết: đá nhô cao hơn mũi tên nhé!' },
            { q: 'Khi nước đông thành đá, các hạt nước thế nào?', options: ['Mỗi hạt phình to ra', 'Nắm tay, đứng xa nhau hơn', 'Có thêm nhiều hạt mới'], answer: 1, praise: '🎉 Giỏi lắm! Vẫn từng ấy hạt, chỉ đứng rộng hơn!', hint: 'Nhớ vòng sáu bạn có chỗ trống ở giữa nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ăn bánh bơ xong tay tớ nhờn quá, rửa nước lã mãi chẳng sạch! Hẹn bé chương sau: gặp những chiếc đuôi tí hon rất thích dầu nhé!',
          do: [['hide', 'hopto'], ['hide', 'binh'], ['show', 'khaytra'], ['show', 'banhbo'], ['show', 'batcun'], ['walk', 'noi', [A + 0.75, 0.2], [A + 0.7, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 0.7, 3], true]], ['pose', 'com', 'clap', [A - 0.8, 3]], ['pose', 'cunbo', 'cheer', [A - 0.2, 3]], ['delay', 1500, ['fx', [A + 0.4, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.4, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
