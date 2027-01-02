// Fills in what every chapter script shares: the friends, the locked story lines (./loi.js), line ids, action names, light theme.
export const FRIENDS = [['com', 'Cốm', 0.95], ['sao', 'Sao Ước', 0.42, { hover: true, yHover: 1.5 }]];
// the other friends and people of the book: write their id in `cast` ('ti') and the rest is filled in. [label, height in the world]
export const BAN = { ti: ['Tí', 0.88], may: ['Mây', 0.86], bap: ['Bắp', 0.98], nhim: ['Nhím', 0.8], en: ['Én', 0.86], khoai: ['Khoai', 0.86], nep: ['Nếp', 0.98], dau: ['Đậu', 0.82], na: ['Na', 0.87], ngo: ['Ngô', 0.66], lichnho: ['Lịch Nhỏ', 0.78], ot: ['Ớt', 0.88], mo: ['Mơ', 0.86], mit: ['Mít', 0.8], op: ['DJ Ộp', 0.84], tien: ['Cô Tiên', 1.05], bin: ['Robot Bin', 0.86], baccu: ['Bác Cú', 0.98], ongrua: ['Ông Rùa', 0.92], besao: ['Bé Sao', 0.52], ba: ['Ba', 1.28], me: ['Mẹ', 1.24], tanaka: ['Bác Tanaka', 1.2], covi: ['Cô giáo', 1.24] };
// props that live in shared/models/props (props table: { kien1: { model: 'kien', … } } works too)
const CHUNG = ['bando', 'longchim', 'laban', 'thiavang', 'densao', 'matcu', 'chimcu', 'khunglong', 'haidang', 'xedau'];
// chỗ cầm có sẵn của đồ chung; chương ghi khác thì bản của chương thắng
const CAM = { bando: { hidden: true, scale: 0.84, hold: { socket: 'FRONT', offset: [0, 0.01, 0.27], euler: [-14, 0, 0] } }, longchim: { hold: { socket: 'FRONT', offset: [0, 0.03, 0.2] } }, laban: { hold: { socket: 'FRONT', offset: [0, 0, 0.2] } }, thiavang: { hold: { socket: 'FRONT', offset: [0, 0.06, 0.2] } }, densao: { hold: { socket: 'FRONT', offset: [0, -0.06, 0.2] } }, khunglong: { hold: { socket: 'FRONT', offset: [0, -0.04, 0.2] } }, haidang: { hold: { socket: 'FRONT', offset: [0, -0.08, 0.2] } }, matcu: { hidden: true, off: ['nham'] }, chimcu: { hidden: true } };
export function setup(S, LOI) {
  const v = S.v || 1, two = String(S.n).padStart(2, '0'), pre = `com-ch${two}-`;
  // a story line by its code in the locked list; `goc` is what the gate (tools/kiem-loi.mjs) and the game's voice table go by
  const line = (ma) => { const t = LOI.chu[ma]; if (!t) throw new Error(`no line ${ma} in chapter ${S.n}`); return { id: pre + ma.replace(/\./g, '-'), goc: `ch${two}.${ma}`, voice: t[0], speaker: t[1], text: t[2] }; };
  S.line = line; S.title ||= LOI.ten; S.palettePreset ||= 'a-day-out-meadow'; S.theme ||= { exposure: 0.95, sunColor: '#fff4dc', sunIntensity: 1.12, sunDir: [-6, 9, 7.5], clearColor: [0.46, 0.79, 0.92] };
  const guests = (S.cast || []).map((c) => { if (typeof c === 'string') c = [c]; const b = BAN[c[0]]; return c.length < 3 && b ? [c[0], b[0], b[1], { shared: true, ...(b[2] || {}), ...(c[1] || {}) }] : c; }).map(([id, label, height, o]) => ({ id, label, type: 'glb', url: `${o?.shared ? '../shared/models/cast/v2/' : './models/cast/'}${id}.glb?v=${v}.2`, height, ...o }));
  for (const k of Object.keys(S.props || {})) { const m = S.props[k].model || k; if (CAM[m] && !(S.rieng || []).includes(k)) S.props[k] = { ...CAM[m], ...S.props[k] }; }
  S.sharedProps = [...new Set([...(S.sharedProps || []), ...Object.keys(S.props || {}).map((k) => S.props[k].model || k).filter((k) => CHUNG.includes(k) && !(S.rieng || []).includes(k))])];
  S.cast = [...FRIENDS.filter(([id]) => !(S.away || []).includes(id)).map(([id, label, height, o]) => ({ id, label, type: 'glb', url: `../shared/models/cast/v2/${S.mau?.[id] || id}.glb?v=5`, height, ...o })), ...guests];
  S.scenes.forEach((sc, s) => {
    sc.id ||= `s${s + 1}`; sc.cham = (sc.cham || []).map((c) => ({ ...c, line: line(c.goc) }));
    sc.beats.forEach((b, i) => {
      if (b.goc) Object.assign(b, line(b.goc)); else { b.id = `${pre}s${s + 1}-b${i + 1}`; b.silent = true; b.speaker ||= 'Bé ơi'; }
      b.action = `run_${s}_${i}`; const it = b.interactive; if (!it) return; for (let q = it.next; q; q = q.next) if (q.goc) q.say = Object.fromEntries(['start', 'wrong', 'hint', 'done'].filter((k) => LOI.chu[`${q.goc}.${k}`]).map((k) => [k, line(`${q.goc}.${k}`)]));
      if (it.goc) it.say = Object.fromEntries(['start', 'wrong', 'hint', 'done'].filter((k) => LOI.chu[`${it.goc}.${k}`]).map((k) => [k, line(`${it.goc}.${k}`)]));
      // the two questions of the old chapter; the answers stand in another order each time, the words are the old ones
      if (it.type === 'quiz') it.questions = LOI.dung.map((dung, k) => {
        const q = `q${k + 1}`, so = Object.keys(LOI.chu).filter((m) => m.startsWith(`${q}.lc`)).length, order = so === 3 ? [[1, 0, 2], [2, 1, 0], [0, 2, 1], [1, 2, 0]][(S.n * 3 + k * 5) % 4] : Array.from({ length: so }, (_, i) => (i + S.n + k) % so), ask = line(`${q}.cauHoi`), good = line(`${q}.khen`), hint = line(`${q}.goiY`);
        return { id: ask.id, q: ask.text, options: order.map((j) => LOI.chu[`${q}.lc${j + 1}`][2]), answer: order.indexOf(dung), praise: good.text, hint: hint.text, lines: { ask, good, hint } };
      });
    });
  });
  return S;
}
