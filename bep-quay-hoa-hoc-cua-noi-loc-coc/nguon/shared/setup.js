// Fills in what every chapter script shares: the friends, line ids, action names, light theme.
const FRIENDS = [['com', 'Cốm', 0.95], ['doozie', 'Doozie', 0.86], ['noi', 'Nồi Lốc Cốc', 0.68], ['cunbo', 'Cún Bơ', 0.70]];
export function setup(S) {
  const v = S.v || 1, two = String(S.n).padStart(2, '0');
  S.palettePreset ||= 'a-day-out-meadow'; S.theme ||= { exposure: 0.95, sunColor: '#fff4dc', sunIntensity: 1.12, sunDir: [-6, 9, 7.5], clearColor: [0.46, 0.79, 0.92] };
  S.cast = [...FRIENDS.map(([id, label, height, o]) => ({ id, label, type: 'glb', url: `../shared/models/cast/v2/${id}.glb?v=${id === 'noi' || id === 'com' ? 3 : 2}`, height, ...o })), ...(S.cast || []).map(([id, label, height, o]) => ({ id, label, type: 'glb', url: `${o?.shared ? '../shared/models/cast/' + o.shared : './models/cast/' + id}.glb?v=${v}`, height, ...o }))];
  S.scenes.forEach((sc, s) => { sc.id ||= `s${s + 1}`; sc.beats.forEach((b, i) => { b.id = `bephoahoc-ch${two}-s${s + 1}-b${i + 1}`; b.action = `run_${s}_${i}`; b.interactive?.questions?.forEach((q, k) => { q.id = `bephoahoc-ch${two}-q${k + 1}`; }); }); });
  return S;
}
