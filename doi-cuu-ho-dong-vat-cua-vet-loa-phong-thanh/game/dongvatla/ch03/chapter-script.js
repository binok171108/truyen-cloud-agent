// Chương 3 · Bạch tuộc ba trái tim, máu màu xanh (hai tim nhỏ đưa máu qua mang, tim lớn đưa máu đi khắp người; máu có đồng nên xanh). Nguồn: facts/ch03.md
// Ba khu trên một lối đi: a bãi đá, bến gỗ (x -12,5) · b đáy biển, hang đá và vườn vỏ sò (x 0) · c đáy biển, sân vỏ điệp khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 2.02, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const HANG = { target: [B - 1.5, 0.48, -1.5], yaw: 0, pitch: 9, dist: 2.35, fov: 40, up: 0.03 };
const HU = { target: [B + 0.98, 0.42, -1.4], yaw: 0, pitch: 7, dist: 1.75, fov: 40, up: 0.03 };
const S = 4.7, YAW = -84, GOC = [C, 0.21, -1.82];   // bạch tuộc khổng lồ: cỡ, hướng, chỗ ngồi
const L = (x, y, z) => { const t = YAW / 57.2958; return [GOC[0] + S * (x * Math.cos(t) + z * Math.sin(t)), GOC[1] + S * y, GOC[2] + S * (-x * Math.sin(t) + z * Math.cos(t))]; };   // điểm trong mình bạch tuộc -> thế giới
const TIM = { target: [C, 1.31, -1.55], yaw: 0, pitch: 4, dist: 1.95, fov: 40, up: 0.02 };
const TO = { target: [C, 1.02, -1.5], yaw: 0, pitch: 6, dist: 3.1, fov: 41, up: 0.02 };
const TAY = [22, 66, 113, 157, -157, -113, -66, -22];
const gap = (d, k) => { const p = TAY[k - 1] / 57.2958, x = -Math.sin(p), z = -Math.cos(p), a = d / 57.2958, c = Math.cos(a), s = Math.sin(a), u = 1 - c, D = 57.2958; return [Math.atan2(x * s, z * z * u + c) * D, Math.asin(-(z * x * u)) * D, Math.atan2(z * s, x * x * u + c) * D]; };   // gập tay thứ k xuống d độ (âm: nhấc lên)
const ve = (k, hz = 0.35, a = 5) => TAY.map((_, i) => ['flap', `${k}/u${i + 1}`, 'y', a, hz, i * 0.17]).concat([['bob', `${k}/tui`, [0, 0.0035, 0], 0.45], ['flap', `${k}/tui`, 'z', 2.5, 0.45, 0.2]]);   // tay đung đưa, túi thân phập phồng
const mo = (k) => ['size', `${k}/mi`, 0.05, 0], chop = (k, t) => [['delay', t, ['size', `${k}/mi`, 1, 90, 0.05]], ['delay', t + 190, ['size', `${k}/mi`, 0.05, 120, 1]]];
const VEN = (s) => [L(0.034, 0.176, s * 0.041), L(0.036, 0.190, s * 0.045), L(0.036, 0.206, s * 0.0465)], MANG = (s) => [L(0.028, 0.224, s * 0.056), L(0.024, 0.246, s * 0.061), L(0.022, 0.270, s * 0.056), L(0.026, 0.272, s * 0.034), L(0.038, 0.250, s * 0.012)], CHU = [L(0.044, 0.232, 0), L(0.038, 0.205, 0), L(0.036, 0.188, 0), L(0.032, 0.174, 0)];
const dap = (n, k = 1.3) => [['size', `to/${n}`, k, 150], ['delay', 160, ['size', `to/${n}`, 1, 280, k]]];
const nho = (c, s) => [...dap(`tim${c}`), ['sfx', 'beat', 0.6], ['path', `nhat${c}`, VEN(s), 600, { pitch: 0 }], ['delay', 600, ['hide', `nhat${c}`]], ['delay', 520, ['path', `xanh${c}`, MANG(s), 900, { pitch: 0 }]], ['delay', 1450, ['hide', `xanh${c}`]]];
const lon = [...dap('timG', 1.24), ['sfx', 'beat', 1], ['path', 'xanhG', CHU, 700, { pitch: 0 }], ['delay', 720, ['hide', 'xanhG']]];
const chay = [['path', 'nhatT', VEN(1), 1500, { loop: true, pitch: 0 }], ['path', 'nhatP', VEN(-1), 1500, { loop: true, pitch: 0 }], ['path', 'xanhT', MANG(1), 2600, { loop: true, pitch: 0 }], ['path', 'xanhP', MANG(-1), 2600, { loop: true, pitch: 0 }], ['path', 'xanhG', CHU, 1500, { loop: true, pitch: 0 }]];
const nhip = (n, to = true) => Array.from({ length: n }, (_, i) => [...['timT', 'timP'].flatMap((t) => dap(t, 1.22)), ...(to ? [['delay', 420, ['size', 'to/timG', 1.2, 150]], ['delay', 580, ['size', 'to/timG', 1, 280, 1.2]]] : [])].map((c) => ['delay', 300 + i * 1300 + (c[0] === 'delay' ? c[1] : 0), c[0] === 'delay' ? c[2] : c])).flat();
const dungchay = ['nhatT', 'nhatP', 'xanhT', 'xanhP', 'xanhG'].flatMap((p) => [['path', p], ['hide', p]]);
const CHO = [B + 0.80, 0.135, -1.40], CUA = [B - 1.55, 0.04, -2.05], LO = [B - 1.55, 0.05, -1.66];   // chỗ ngồi bên hũ · trong hang · ló ra cửa hang
const giot = (c) => ({ zone: 'c', model: c, scale: 1.0, at: [C, 1.2, -1.5], hidden: true });
export const CHAPTER_SCRIPT = {
  n: 3, id: 'dongvatla-ch03', v: 1, icon: '🐙', title: 'Bạch tuộc ba trái tim, máu màu xanh',
  lesson: 'Hai tim nhỏ đưa máu qua mang, tim lớn đưa máu đi khắp người. Máu bạch tuộc có đồng nên màu xanh.',
  cast: [['coranda', 'Cô Rạn Đá', 1.14]],
  props: {
    bta: { zone: 'a', model: 'bachtuoc', scale: 1.65, at: 'da', rot: [0, -38, 0] },
    lon: { zone: 'a', at: [A + 0.14, 0.02, 0.02], rot: [0, 24, 0], scale: 1.3, hidden: true },
    gio: { zone: 'a', at: [A + 0.60, 0.02, -0.18], scale: 1.25, hidden: true },
    kep: { zone: 'a', at: [A + 0.16, 0.02, 0.24], rot: [0, 8, 0], scale: 1.1, hidden: true },
    bt: { zone: 'b', model: 'bachtuoc', scale: 1.5, at: CUA, rot: [0, -84, 0] },
    hu: { zone: 'b', at: 'huda', scale: 1.35 },
    so: { zone: 'b', at: [B - 2.25, 0.03, -1.28], rot: [52, 12, 0], scale: 1.35 },
    oc: { zone: 'b', at: [B - 1.52, 0.02, -1.22], rot: [0, 160, 0], scale: 1.35 },
    mai: { zone: 'b', at: [B - 0.78, 0.02, -1.30], rot: [18, -14, 0], scale: 1.35 },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    to: { zone: 'c', model: 'btto', scale: S, at: GOC, rot: [0, YAW, 0], hidden: true },
    nhatT: giot('maunhat'), nhatP: giot('maunhat'), xanhT: giot('mauxanh'), xanhP: giot('mauxanh'), xanhG: giot('mauxanh'),
    giotbt: { zone: 'c', at: [C - 1.55, 0.02, -0.72], scale: 1.4, off: ['mau'] }, giotng: { zone: 'c', at: [C + 1.55, 0.02, -0.72], scale: 1.4, off: ['mau'] },
    dong: { zone: 'c', at: [C - 0.42, 0.215, -0.55], scale: 1.5, hidden: true }, sat: { zone: 'c', at: [C + 0.42, 0.215, -0.55], scale: 1.5, rot: [0, 12, 0], hidden: true },
    btb: { zone: 'c', model: 'bachtuoc', scale: 1.5, at: [C + 3.6, 1.6, -0.9], rot: [0, 0, 78], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A - 1, 5.2, -14], r: [9, 0.6, 2], n: 6, v: 0.7, s: 1.5, kind: 'fly' }, { model: 'ca1', at: [B + 1.2, 2.0, -3.9], r: [4.2, 0.35, 1.0], n: 12, v: 0.5, s: 1.2, kind: 'swim' }, { model: 'ca2', at: [B - 2.5, 2.35, -4.4], r: [3.4, 0.3, 0.9], n: 9, v: 0.4, s: 1.1, kind: 'swim', ph: 2 }, { model: 'ca3', at: [C + 1.5, 2.6, -5.2], r: [5.0, 0.35, 0.8], n: 12, v: 0.45, s: 1.2, kind: 'swim', ph: 1 }],
  dress: [['chauHoa', -7.35, -1.25, 20, 1.05], ['chauHoa', -16.75, -0.95, -15, 1.0], ['chauHoa', -18.6, 1.3, 10, 1.05]], butterflies: [['Vang', -16.4, 1.0, -0.7, 0.55, 0.8], ['Hong', -7.3, 1.05, -0.8, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Hòn đá biết mở mắt', zone: 'a', light: 'morning',
      camera: { target: [A + 0.35, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.2, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 1.05, z: 0.35, yaw: 20 }, vet: { x: A - 0.3, z: 0.15, yaw: 10 }, doozie: { x: A + 0.42, z: 0.0, yaw: -10 }, com: { x: A + 1.12, z: 0.1, yaw: -18 }, coranda: { x: A + 1.62, z: -0.95, yaw: -20 } },
      setup: [...ve('bta', 0.3, 3)],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Rì rào, rì rào! Xe Tin Nóng cập vào một bờ biển đá Việt Nam. Cô Rạn Đá, nhà thợ lặn, đang chờ cả đội bên cầu gỗ.',
          do: [['sfx', 'splash', 0.4], ['pose', 'coranda', 'wave', [A + 1.2, 3]], ['delay', 1400, ['pose', 'com', 'wave', [A + 1.0, 2]]], ['delay', 2100, ['bay', 1400]], ['delay', 2600, ['pose', 'cunkl', 'wave', [A - 0.6, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Các cậu ơi, lại đây! Hòn đá nâu cạnh mép nước vừa... mở mắt nhìn tớ!',
          focus: { target: [A - 1.15, 0.62, -0.95], yaw: 0, pitch: 7, dist: 2.7, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A - 2.5, -0.55], [A - 1.7, 0.4], 2.2], ['walk', 'vet', [A + 0.4, 0.3], [A - 0.6, 1], 2.0], ['walk', 'doozie', [A - 0.62, -0.55], [A - 1.2, 1.2], 2.4], ['delay', 1900, ['pose', 'doozie', 'pointAt', [A - 1.3, 0.8], true]], ['delay', 1500, ['size', 'bta/mi', 0.05, 380, 1]], ['delay', 1500, ['sfx', 'pop', 0.6]], ...chop('bta', 3900), ['delay', 2100, ['pose', 'com', 'gasp', [A + 0.1, 2]]]] },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Bạch tuộc đấy! Bạn ấy đổi màu da, nổi gai lên cho giống đá. Mà lạ hơn nữa, trong mình bạn ấy có tới ba trái tim.',
          focus: { target: [A - 1.05, 0.72, -0.8], yaw: 0, pitch: 6, dist: 3.1, fov: 41, up: 0.05 },
          do: [mo('bta'), ['walk', 'coranda', [A - 0.75, -0.95], [A - 0.9, 3], 2.0], ['walk', 'doozie', [A + 0.72, -0.1], [A - 0.6, 1], 2.0], ['walk', 'vet', [A - 0.02, -0.5], [A - 0.6, 1.2], 1.6], ['delay', 1900, ['pose', 'coranda', 'pointAt', [A - 1.1, 0.8], true]], ...chop('bta', 2600), ['delay', 4200, ['pose', 'vet', 'gasp', [A - 0.4, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ba trái tim? Tin nóng, tin nóng! Bạch tuộc ăn no quá nên mọc thêm tim! Lên bảng ngay kẻo nguội!',
          focus: BANG,
          do: [['path', 'bta', [[A - 1.72, 0.345, -1.42], [A - 2.1, 0.34, -1.9], [A - 2.5, -0.1, -2.5], [A - 2.9, -0.5, -3.0]], 2200], ['delay', 2200, ['hide', 'bta']], ['delay', 1500, ['sfx', 'splash', 0.4]], ['walk', 'vet', [A + 1.52, 0.05], [A + 1.8, 3], 2.6], ['walk', 'coranda', [A + 0.55, -0.75], [A + 1.1, 2], 1.6], ['walk', 'com', [A - 0.35, 0.05], [A + 1, 2], 1.7], ['walk', 'doozie', [A - 1.05, 0.0], [A + 1, 2], 1.7], ['walk', 'cunkl', [A - 0.55, 0.4], [A + 1.1, 3], 2.0], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 2.2, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 1.6, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu gâu! Cậu nghe mới có nửa câu mà! Người biết rõ đứng ngay đây, sao mình không hỏi cô cho hết đã?',
          do: [['walk', 'cunkl', [A + 0.72, 0.42], [A + 0.9, 4], 1.8], ['walk', 'vet', [A + 1.5, 0.42], [A + 1.3, 4], 1.4], ['walk', 'doozie', [A - 0.75, 0.05], [A, 3], 1.4], ['walk', 'com', [A - 0.05, 0.3], [A + 0.4, 3], 1.4], ['delay', 1200, ['pose', 'cunkl', 'pointAt', [A + 1.3, 2.2], true]], ['delay', 2400, ['xu', 1800]], ['delay', 2500, ['sfx', 'oops']], ['delay', 3600, ['pose', 'coranda', 'wave', [A + 0.6, 3]]]] },
      ] },
    { id: 's2', title: 'Vườn vỏ sò trước cửa hang', zone: 'b', light: 'bien',
      camera: { target: [B - 0.1, 1.1, -0.6], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [B - 0.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { coranda: { x: B - 2.75, z: -0.05, yaw: 25 }, com: { x: B - 0.62, z: 0.15, yaw: -12 }, doozie: { x: B + 0.12, z: 0.35, yaw: -15 }, vet: { x: B + 1.75, z: 0.3, yaw: -22 }, cunkl: { x: B + 2.45, z: 0.45, yaw: -30 } },
      setup: [['reset', 'bt'], ['size', 'bt/mi', 1, 0], ...ve('bt'), ['move', 'hu/nap', [0, 0.030, 0], 0], ['emit', 'bubbles', [B + 3.4, 0.4, -3.6], { loop: true, rate: 3, area: [1.4, 0.2, 0.6] }], ['emit', 'motes', [B, 1.4, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Đi sát cô, nói khẽ thôi nhé. Nhà bạn ấy ở khe đá kia. Mình đứng sau dây phao, không thò tay vào hang.',
          do: [['pose', 'coranda', 'pointAt', [B - 2.1, 1.6], true], ['sfx', 'bubble', 0.6], ['delay', 2400, ['pose', 'cunkl', 'cheer', [B + 2.0, 3]]], ['delay', 1500, ['pose', 'com', 'gasp', [B - 0.8, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Trước cửa có vỏ sò, vỏ ốc, cả mai cua rỗng nữa, như một mảnh vườn! Chắc bạn ấy ăn xong bỏ ra đây. Bé đếm cùng mình nào!',
          focus: HANG, do: [['walk', 'com', [B - 0.35, 0.1], [B - 0.6, 3], 1.4]],
          interactive: { type: 'tap', hint: '🐚 Chạm để đếm từng chiếc vỏ', focus: HANG, seq: true, targets: [{ at: { at: 'so', d: [0, 0.10, 0] }, do: [['put', 'so', [B - 2.25, 0.03, -1.28], [52, 12, 0], 420, 0.16], ['fx', 'so'], ['sfx', 'ding']] }, { at: { at: 'oc', d: [0, 0.08, 0] }, do: [['put', 'oc', [B - 1.52, 0.02, -1.22], [0, 160, 0], 420, 0.16], ['fx', 'oc'], ['sfx', 'ding']] }, { at: { at: 'mai', d: [0, 0.07, 0] }, do: [['put', 'mai', [B - 0.78, 0.02, -1.30], [18, -14, 0], 420, 0.16], ['fx', 'mai'], ['sfx', 'ding'], ['delay', 300, ['size', 'bt/mi', 0.05, 380, 1]], ['delay', 500, ['path', 'bt', [CUA, LO], 900, { face: false }]]] }], settleMs: 1500, doneText: '👀 Ba chiếc vỏ... và hai con mắt!', onDone: [mo('bt'), ...chop('bt', 900)] } },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Cô có chiếc hũ nắp vặn để đố bạn ấy đây. Bạn ấy còn ở xa, bé vặn hờ nắp hũ giúp cô nhé!',
          focus: HU, do: [mo('bt')],
          interactive: { type: 'spin', hint: '🫙 Xoay ngón tay để vặn nắp hũ', at: { at: 'huda', d: [0, 0.36, 0] }, size: 170, turns: 2.5, focus: HU, drive: [['turn', 'hu/nap', [0, -20, 0], [0, 520, 0]], ['move', 'hu/nap', [0, 0, 0], [0, 0.030, 0]]], during: [['sfx', 'click', 0.5]], duringMs: 320, doneText: '🫙 Nắp đậy hờ rồi, lùi ra thôi!', onDone: [['fx', { at: 'hu', d: [0, 0.4, 0] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn ấy bò ra rồi! Một, hai... tám cánh tay! Tay nào cũng sờ sờ, nếm nếm, cứ như tự biết tìm đường.',
          focus: { target: [B - 0.25, 0.60, -1.2], yaw: 0, pitch: 7, dist: 3.6, fov: 41, up: 0.04 },
          do: [mo('bt'), ...ve('bt', 0.9, 11), ['path', 'bt', [LO, [B - 1.35, 0.05, -1.62], [B - 0.75, 0.05, -1.58], [B - 0.15, 0.10, -1.50], [B + 0.35, 0.13, -1.43], CHO], 4600, { pitch: 0.3 }], ['walk', 'doozie', [B - 1.8, -0.05], [B - 1.1, 2], 1.7], ['walk', 'com', [B - 3.6, 0.5], [B - 1, 2], 2.0], ['walk', 'vet', [B + 3.25, 0.2], [B + 1, 2], 2.0], ['walk', 'coranda', [B - 2.95, 0.1], [B - 0.8, 2], 1.5], ['delay', 1800, ['pose', 'doozie', 'pointAt', [B - 0.7, 1.1], true]], ['delay', 3500, ['turn', 'bt/t1', gap(-46, 1), 700]], ['delay', 3500, ['turn', 'bt/t8', gap(-46, 8), 700]]] },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Ở bể nuôi, có bạn mở nắp lần đầu mất mười lăm phút, về sau chỉ chừng hai phút. Bé kéo cho thời gian trôi nhanh nhé!',
          focus: HU, do: [mo('bt'), ['put', 'bt', CHO, [0, 0, 0], 0], ['turn', 'bt/t1', gap(-46, 1), 0], ['turn', 'bt/t8', gap(-46, 8), 0]],
          interactive: { type: 'slider', hint: '⏩ Kéo cho thời gian trôi nhanh', from: '⏱️', to: '🫙', focus: HU, drive: [['turn', 'hu/nap', [0, 880, 0], [0, -20, 0]], ['move', 'hu/nap', [0, 0.060, 0], [0, 0, 0]], ['turn', 'bt/t1', gap(-58, 1), gap(-46, 1)], ['turn', 'bt/u1', [0, 26, 0], [0, -20, 0]]], steps: [{ at: 0.35, hint: '🐙 Tay bám, tay vặn...', do: [['sfx', 'click']] }, { at: 0.7, hint: '😮 Nắp lỏng dần rồi kìa', do: [['sfx', 'click']] }], doneText: '🎉 Mở được rồi!', onDone: [['sfx', 'pop'], ['move', 'hu/nap', [0.25, 0.075, 0.02], 500, [0, 0.060, 0]], ['delay', 520, ['move', 'hu/nap', [0.25, -0.232, 0.02], 480, [0.25, 0.075, 0.02]]], ['emit', 'bubbles', { at: 'hu', d: [0, 0.35, 0] }, { n: 10 }], ...chop('bt', 700)] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khéo tay thế! Hóa ra não ở đầu, mà tay nào cũng biết tự tìm tòi. Còn cái túi sau mắt cứ phập phồng... ba trái tim ở đó hả cô?',
          focus: { target: [B + 0.95, 0.74, -0.7], yaw: 0, pitch: 6, dist: 3.5, fov: 41, up: 0.05 },
          do: [mo('bt'), ['move', 'hu/nap', [0.25, -0.232, 0.02], 0], ['walk', 'vet', [B + 1.8, 0.05], [B + 1.4, 4], 1.4], ['delay', 1000, ['pose', 'vet', 'cheer', [B + 1.4, 4], true]], ['delay', 3600, ['pose', 'vet', 'pointAt', [B + 1.1, 1.2], true]], ['walk', 'coranda', [B - 0.42, -0.12], [B + 0.6, 2], 2.0], ['walk', 'doozie', [B - 1.9, 0.3], [B, 2], 1.4], ...chop('bt', 1800)] },
      ] },
    { id: 's3', title: 'Ba trái tim, một dòng máu xanh', zone: 'c', light: 'biensau',
      camera: { target: [C + 0.0, 1.2, -0.6], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.5, z: 0.2, yaw: 18 }, doozie: { x: C - 0.72, z: 0.45, yaw: 12 }, com: { x: C + 0.72, z: 0.4, yaw: -15 }, coranda: { x: C + 2.5, z: -0.35, yaw: -25 }, cunkl: { x: C + 3.2, z: 0.4, yaw: -32 } },
      setup: [mo('to'), ...ve('to', 0.25, 4), ['size', 'to/nap', 1, 0], ['emit', 'bubbles', [C - 3.6, 0.5, -3.2], { loop: true, rate: 3, area: [1.0, 0.2, 0.6] }], ['emit', 'motes', [C, 1.4, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, tới phiên cậu! Bạn bạch tuộc thật cứ về hang nghỉ nhé, bọn tớ soi mô hình thôi. To lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 2.0, 2]], ['delay', 900, ['loa', 2400, [C - 1.9, 3]]], ['delay', 2200, ['size', 'to', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.6, 0.4] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.6, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 0.6, 2]]], ...chop('to', 4600)] },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Cái túi tròn trên mắt là thân, không phải đầu đâu. Cô mở cửa sổ cho mình nhìn vào nhé. Bé rê ống nhòm tìm đủ ba trái tim nào!',
          focus: TIM, do: [['size', 'to', 1, 0], ['delay', 700, ['size', 'to/nap', 0.04, 900, 1]], ['delay', 700, ['sfx', 'whoosh', 0.5]]],
          interactive: { type: 'soi', hint: '🔍 Tìm đủ ba trái tim', focus: TIM, from: [C - 1.2, 0.95, -1.4], lens: 96, targets: [{ at: L(0.03, 0.210, 0.0465), label: 'Tim nhỏ', size: 44, do: [['size', 'to/nap', 0.04, 0], ...dap('timT'), ['sfx', 'beat']] }, { at: L(0.035, 0.236, 0), label: 'Tim lớn', size: 58, do: [...dap('timG'), ['sfx', 'beat']] }, { at: L(0.03, 0.210, -0.0465), label: 'Tim nhỏ', size: 44, do: [...dap('timP'), ['sfx', 'beat']] }], doneText: '❤️ Một lớn, hai nhỏ: đủ ba!', onDone: [['size', 'to/nap', 0.04, 0]] } },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Hai tim nhỏ đẩy máu qua mang để lấy ô-xy. Tim lớn đưa máu đi khắp người. Bé chạm cho ba tim đập lần lượt nhé!',
          focus: TIM, do: [['size', 'to/nap', 0.04, 0]],
          interactive: { type: 'tap', hint: '💓 Nhỏ, nhỏ, rồi lớn!', focus: TIM, seq: true, settleMs: 1300, targets: [[L(0.03, 0.210, 0.0465), nho('T', 1), 62], [L(0.03, 0.210, -0.0465), nho('P', -1), 62], [L(0.035, 0.236, 0), lon, 74], [L(0.03, 0.210, 0.0465), nho('T', 1), 62], [L(0.03, 0.210, -0.0465), nho('P', -1), 62], [L(0.035, 0.236, 0), lon, 74]].map(([at, d, size]) => ({ at, size, do: d })), doneText: '💙 Máu chảy khắp người rồi!', onDone: [...chay, ...nhip(4)] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Kìa, máu chui vào mang thì nhạt, lúc ra lại xanh biếc! Đi hết một vòng rồi nó lại nhạt dần. Sao không đỏ như máu tụi mình nhỉ?',
          focus: TIM, do: [['size', 'to/nap', 0.04, 0], ...chay, ...nhip(7)] },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Vì máu mình có sắt nên đỏ, còn máu bạch tuộc có đồng nên xanh. Bé thả miếng đồng và chiếc đinh sắt vào hai giọt máu mô hình nhé!',
          focus: { target: [C, 0.60, -0.8], yaw: 0, pitch: 10, dist: 3.0, fov: 41, up: 0.03 },
          do: [...dungchay, ['size', 'to/nap', 0.04, 0], ['show', 'dong'], ['show', 'sat'], ['leave', 'doozie', [C - 3.1, 0.5]], ['walk', 'com', [C + 3.6, 0.75], [C + 2, 2], 2.2], ['walk', 'vet', [C - 2.9, 0.1], [C - 1.8, 2], 1.6]],
          interactive: { type: 'drag', hint: '🧲 Đồng cho bạch tuộc, sắt cho mình', focus: { target: [C, 0.60, -0.8], yaw: 0, pitch: 10, dist: 3.0, fov: 41, up: 0.03 }, settleMs: 1300, items: [
            { prop: 'dong', to: { at: 'giotbt', d: [0, 0.60, 0.28] }, rot: [40, 0, 0], size: 84, do: [['hide', 'dong'], ['size', 'giotbt/mau', 1, 1000, [1, 0.03, 1]], ['fx', { at: 'giotbt', d: [0, 0.6, 0.3] }], ['sfx', 'pop']] },
            { prop: 'sat', to: { at: 'giotng', d: [0, 0.60, 0.28] }, rot: [40, 0, 0], size: 84, do: [['hide', 'sat'], ['size', 'giotng/mau', 1, 1000, [1, 0.03, 1]], ['fx', { at: 'giotng', d: [0, 0.6, 0.3] }], ['sfx', 'pop']] }], doneText: '💙❤️ Đồng thì xanh, sắt thì đỏ!' } },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Lúc vụt bơi đi, tim lớn tạm nghỉ nên bạn ấy mau mệt. Thế là bạn ấy thích thong thả bò hơn, y như lúc nãy.',
          focus: TO, do: [['hide', 'dong'], ['hide', 'sat'], ['size', 'giotbt/mau', 1, 0], ['size', 'giotng/mau', 1, 0], ['size', 'to/nap', 0.04, 0], mo('btb'), ...TAY.map((_, i) => ['turn', `btb/t${i + 1}`, gap(58, i + 1), 0]), ...ve('btb', 1.4, 7), ['path', 'btb', [[C + 3.4, 0.9, -0.75], [C + 1.6, 1.0, -0.65], [C + 0.2, 0.55, -0.55], [C - 1.4, 0.95, -0.65], [C - 3.6, 1.5, -1.0]], 7000, { face: false }], ['delay', 7000, ['hide', 'btb']], ['emit', 'bubbles', [C + 0.4, 0.7, -0.6], { ms: 5000, rate: 6, area: [1.6, 0.2, 0.2] }], ['emit', 'zzz', L(0.05, 0.262, 0.0), { ms: 4200, rate: 1.4, area: [0.05, 0.05, 0.02] }], ['sfx', 'whoosh', 0.4], ...nhip(5, false)] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy ra ba tim có sẵn trong mình, mỗi tim một việc, đâu phải tại ăn no! Đính chính, đính chính! Về sửa bảng thôi!',
          do: [['hide', 'btb'], ['enter', 'doozie', [C + 0.55, 0.5], [C - 0.2, 3]], ['walk', 'vet', [C - 2.42, 0.42], [C - 1.9, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 1.9, 4]]], ['delay', 2600, ['pose', 'doozie', 'clap', [C - 0.2, 3]]], ...nhip(4)] },
      ] },
    { id: 's4', title: 'Nghe cho hết câu', zone: 'a', light: 'golden',
      camera: { target: [A + 0.55, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.8, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 1.48, z: 0.15, yaw: 10 }, com: { x: A + 0.62, z: 0.3, yaw: 12 }, cunkl: { x: A - 0.2, z: 0.35, yaw: 20 }, doozie: { x: A - 0.98, z: 0.1, yaw: 22 }, coranda: { x: A + 0.95, z: -0.85, yaw: 5 } },
      setup: [['reset', 'bta'], ['show', 'bta'], mo('bta'), ...ve('bta', 0.3, 3)],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ nghe nửa câu mà viết cả bản tin, ngại ghê! Bé cầm miếng lau xóa hộ tớ chỗ nhầm nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 2.2, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin mới tinh đây!', onDone: [['pose', 'vet', 'cheer', [A + 1.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít vẫn còn một chỗ sai. Bé tìm ra rồi thay chữ khác giúp mình nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 0.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Bạch tuộc', 'có ba trái tim', 'do ăn quá no'], wrongPart: 2, options: ['để hát thật hay', 'để đưa máu đi'], answer: 1, wrong: '🤔 Nhớ lúc bé chạm cho tim đập nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'coranda', speaker: 'Cô Rạn Đá', text: 'Có loài bạch tuộc bé tí mà rất độc, hay nấp trong vỏ ốc, vỏ lon. Gặp con nào mình cũng chỉ ngắm, không chạm, và gọi người lớn nhé.',
          do: [['walk', 'coranda', [A + 0.06, -0.72], [A + 0.4, 3], 1.4], ['show', 'lon'], ['show', 'gio'], ['show', 'kep'], ['walk', 'com', [A + 1.18, 0.3], [A + 0.9, 3], 1.3], ['walk', 'doozie', [A - 1.25, 0.2], [A - 0.5, 3], 1.4], ['walk', 'cunkl', [A - 0.56, 0.4], [A, 3], 1.4], ['walk', 'vet', [A + 1.85, 0.3], [A + 1.5, 4], 1.4], ['delay', 1500, ['pose', 'coranda', 'wave', [A + 0.6, 3], true]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Trên bãi có vỏ lon ai bỏ quên kìa. Muốn dọn sạch chỗ ở cho bạch tuộc, mình nhặt thế nào đây?',
          do: [['show', 'lon'], ['show', 'gio'], ['show', 'kep'], ['walk', 'cunkl', [A - 0.54, 0.45], [A - 0.2, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A - 0.2, 4], true]]],
          interactive: { type: 'pick', hint: '🧤 Nhặt rác bãi biển thế nào?', options: ['Cùng người lớn, dùng kẹp', 'Một mình, bằng tay không'], answer: 0, wrong: '🤔 Trong lon có thể có bạn nào đang trốn đấy!', doneText: '🧤 Có người lớn, có găng và kẹp!', onDone: [['put', 'lon', { at: 'gio', d: [0, 0.24, 0] }, [0, 0, 80], 900, 0.5], ['delay', 900, ['sfx', 'pop']], ['pose', 'coranda', 'cheer', [A + 0.6, 4]], ['pose', 'cunkl', 'cheer', [A - 0.2, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Còn hai câu đố nữa thôi là Thẻ Siêu Lạ số ba về tay bé!',
          do: [['pose', 'com', 'cheer', [A + 1.0, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Hai trái tim nhỏ của bạch tuộc làm gì?', options: ['Đẩy máu qua mang', 'Giúp nghe nhạc', 'Chứa đồ ăn thừa'], answer: 0, praise: 'Đúng rồi! Máu qua mang để lấy ô-xy.', hint: 'Nhớ hai chiếc mang như lông vũ nhé!' },
            { q: 'Vì sao máu bạch tuộc màu xanh?', options: ['Vì uống nước biển', 'Vì ăn rong', 'Vì trong máu có đồng'], answer: 2, praise: 'Chính xác! Có đồng nên máu màu xanh.', hint: 'Bé đã thả miếng gì vào giọt máu xanh nhỉ?' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Quác! Thẻ số ba đây rồi! Mà nghe kìa, vo ve, vo ve... Trên đồi hoa có tổ ong nào vừa mở sàn nhảy! Lên xe, lên xe!',
          do: [['walk', 'vet', [A + 0.9, 0.55], [A + 1.0, 4], 2.0], ['walk', 'com', [A + 1.72, 0.3], [A + 1.2, 3], 1.5], ['sfx', 'buzz', 0.4], ['delay', 1300, ['loa', 3200, [A + 1.0, 4]]], ['delay', 3600, ['pose', 'doozie', 'cheer', [A - 0.6, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
