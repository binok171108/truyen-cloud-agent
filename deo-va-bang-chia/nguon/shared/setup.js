// Fills in what every chapter script shares: the friends, the locked story lines (./loi.js), line ids, action names, light theme.
import { installBangSo } from './bangso.js';
export const FRIENDS = [['com', 'Cốm', 0.95], ['sao', 'Sao Ước', 0.42, { hover: true, yHover: 1.5 }], ['deoem', 'Dẻo em', 0.5], ['bedeo', 'Bé Dẻo', 0.7], ['deo', 'Dẻo', 0.84]];
// the other friends and people of the book: write their id in `cast` ('ti') and the rest is filled in. [label, height in the world]
export const BAN = { nep: ['Nếp', 0.98], khoai: ['Khoai', 0.86], na: ['Na', 0.87], ngo: ['Ngô', 0.66], en: ['Én', 0.86], dau: ['Đậu', 0.82], ot: ['Ớt', 0.88], mo: ['Mơ', 0.86], mit: ['Mít', 0.8], op: ['DJ Ộp', 0.84], tien: ['Cô Tiên', 1.05], ongrua: ['Ông Rùa', 0.92], besao: ['Bé Sao', 0.52], bin: ['Robot Bin', 0.86], du: ['Bé Dư', 0.46], tanaka: ['Bác Tanaka', 1.2], ba: ['Ba', 1.28], me: ['Mẹ', 1.24] };
// props that live in shared/models/props (props table: { kien1: { model: 'kien', … } } works too)
// vuongmien: vương miện giấy (nút to, gap, mu) · bung: cái bụng phồng · matdu: hai con mắt Bé Dư trong bóng tối (nút toi, mo, nham)
const CHUNG = ['vo', 'goi', 'gay', 'kien', 'vuongmien', 'bung', 'matdu'];
export function setup(S, LOI) {
  const v = S.v || 1, two = String(S.n).padStart(2, '0'), pre = `cuuchia-ch${two}-`;
  // a story line by its code in the locked list; `goc` is what the gate (tools/kiem-loi.mjs) and the game's voice table go by
  const line = (ma) => { const t = LOI.chu[ma]; if (!t) throw new Error(`no line ${ma} in chapter ${S.n}`); return { id: pre + ma.replace(/\./g, '-'), goc: `${LOI.moi ? 'moi' : 'cd'}${two}.${ma}`, voice: t[0], speaker: t[1], text: t[2], ...(LOI.bo?.[`${ma}.phepTinh`] ? { phepTinh: LOI.bo[`${ma}.phepTinh`] } : {}) }; };
  S.line = line; S.title ||= LOI.ten; S.palettePreset ||= 'a-day-out-meadow'; S.theme ||= { exposure: 0.95, sunColor: '#fff4dc', sunIntensity: 1.12, sunDir: [-6, 9, 7.5], clearColor: [0.46, 0.79, 0.92] };
  const guests = (S.cast || []).map((c) => { if (typeof c === 'string') c = [c]; const b = BAN[c[0]]; return c.length < 3 && b ? [c[0], b[0], b[1], { shared: true, ...(b[2] || {}), ...(c[1] || {}) }] : c; }).map(([id, label, height, o]) => ({ id, label, type: 'glb', url: `${o?.shared ? '../shared/models/cast/v2/' : './models/cast/'}${id}.glb?v=${v}`, height, ...o }));
  for (const [k, d] of Object.entries(S.props || {})) if ((d.model || k) === 'matdu') d.off ||= ['nham'];      // mắt mở sẵn; chớp mắt: ['call','chop', prop]
  S.sharedProps = [...new Set([...(S.sharedProps || []), ...Object.keys(S.props || {}).map((k) => S.props[k].model || k).filter((k) => CHUNG.includes(k) && !(S.rieng || []).includes(k))])];
  S.cast = [...FRIENDS.filter(([id]) => !(S.away || []).includes(id)).map(([id, label, height, o]) => ({ id, label, type: 'glb', url: `../shared/models/cast/v2/${id}.glb?v=5`, height, ...o })), ...guests];
  S.scenes.forEach((sc, s) => {
    sc.id ||= `s${s + 1}`; sc.cham = (sc.cham || []).map((c) => ({ ...c, line: line(c.goc) }));
    sc.beats.forEach((b, i) => {
      if (b.goc) Object.assign(b, line(b.goc)); else { b.id = `${pre}s${s + 1}-b${i + 1}`; b.silent = true; b.speaker ||= 'Bé ơi'; }
      b.action = `run_${s}_${i}`; const it = b.interactive; if (!it) return; for (let q = it.next; q; q = q.next) if (q.goc) q.say = Object.fromEntries(['start', 'wrong', 'hint', 'done'].filter((k) => LOI.chu[`${q.goc}.${k}`]).map((k) => [k, line(`${q.goc}.${k}`)]));
      if (it.goc) it.say = Object.fromEntries(['start', 'wrong', 'hint', 'done'].filter((k) => LOI.chu[`${it.goc}.${k}`]).map((k) => [k, line(`${it.goc}.${k}`)]));
      // the two questions of the old chapter; the answers stand in another order each time, the words are the old ones
      if (it.type === 'quiz') it.questions = LOI.dung.map((dung, k) => {
        const q = `q${k + 1}`, so = Object.keys(LOI.chu).filter((m) => m.startsWith(`${q}.lc`)).length, order = so === 3 ? [[1, 0, 2], [2, 1, 0], [0, 2, 1], [1, 2, 0]][(S.n * 3 + k * 5) % 4] : Array.from({ length: so }, (_, i) => (i + S.n + k) % so), ask = line(`${q}.cauHoi`), good = line(`${q}.khen`), hint = line(`${q}.goiY`);
        return { id: ask.id, q: ask.text, options: order.map((j) => LOI.chu[`${q}.lc${j + 1}`][2]), answer: order.indexOf(dung), praise: good.text, hint: hint.text, hinh: LOI.bo?.[`${q}.hinh`], lines: { ask, good, hint } };
      });
    });
  });
  installBangSo(S);
  return S;
}
