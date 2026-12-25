// Chapters 1 and 2 were built by themselves; this gives them the book frame (contents button, end card, voice hook) without changing their files.
import { say } from './tts.js';
export function adopt(S, o) {
  Object.assign(S, o); const two = String(o.n).padStart(2, '0');
  S.scenes.forEach((sc, s) => sc.beats.forEach((b, i) => { b.id ||= `phatminh-ch${two}-s${s + 1}-b${i + 1}`; b.voice ||= { 'Dẫn truyện': 'ke', Cốm: 'com', Doozie: 'doozie', 'Gấu Trúc Mơ Màng': 'gautruc', 'Sao Ước': 'sao', Frank: 'frank' }[b.speaker] || 'ke'; b.interactive?.questions?.forEach((q, k) => { q.id ||= `phatminh-ch${two}-q${k + 1}`; }); }));
  return S;
}
export const withVoice = (make) => (ctx) => { const a = make(ctx); for (const sc of ctx.script.scenes) for (const b of sc.beats) { const f = a[b.action]; if (f) a[b.action] = (...x) => { const r = f(...x); say(b, 0); return r; }; } return a; };
