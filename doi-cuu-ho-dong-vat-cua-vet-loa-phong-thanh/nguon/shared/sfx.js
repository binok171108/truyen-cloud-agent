// Small sounds made in code with WebAudio: no files. They start only after the child has touched the page and follow the voice button (muted = silent).
const isMuted = () => globalThis.dongvatlaVoice?.isMuted?.() ?? false;   // no import of tts.js: chapter scripts are also read by Node tools
let ac = null, out = null;
const wake = () => { try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); if (!out) { out = ac.createGain(); out.gain.value = .5; out.connect(ac.destination); } } catch (e) { ac = null; } };
if (typeof window !== 'undefined') window.addEventListener('pointerdown', wake, { capture: true }); if (typeof window !== 'undefined') window.addEventListener('pagehide', () => ac?.suspend?.());
const env = (g, t, a, d, v) => { g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + a + d); };
function tone(f, { at = 0, d = .2, a = .01, v = .2, type = 'sine', vib = 0, vr = 20 } = {}) {   // f: Hz or [[time 0..1, Hz], …]
  const t = ac.currentTime + at, o = ac.createOscillator(), g = ac.createGain(); o.type = type; const L = Array.isArray(f) ? f : [[0, f]]; o.frequency.setValueAtTime(L[0][1], t); for (const [k, h] of L.slice(1)) o.frequency.linearRampToValueAtTime(h, t + k * (a + d));
  if (vib) { const l = ac.createOscillator(), lg = ac.createGain(); l.frequency.value = vr; lg.gain.value = vib; l.connect(lg); lg.connect(o.frequency); l.start(t); l.stop(t + a + d); } env(g, t, a, d, v); o.connect(g); g.connect(out); o.start(t); o.stop(t + a + d + .05);
}
function hiss({ at = 0, d = .4, a = .02, v = .2, f = 1200, q = .8, to = null, type = 'bandpass' } = {}) {
  const t = ac.currentTime + at, n = Math.ceil(ac.sampleRate * (a + d + .05)), b = ac.createBuffer(1, n, ac.sampleRate), D = b.getChannelData(0); for (let i = 0; i < n; i++) D[i] = Math.random() * 2 - 1;
  const s = ac.createBufferSource(), w = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; w.type = type; w.Q.value = q; w.frequency.setValueAtTime(f, t); if (to) w.frequency.exponentialRampToValueAtTime(to, t + a + d); env(g, t, a, d, v); s.connect(w); w.connect(g); g.connect(out); s.start(t);
}
const K = {
  loa: () => { tone([[0, 520], [.25, 900], [.6, 620], [1, 420]], { d: .34, v: .13, type: 'sawtooth', vib: 60, vr: 34 }); tone([[0, 560], [.3, 980], [1, 460]], { at: .42, d: .3, v: .11, type: 'sawtooth', vib: 60, vr: 34 }); },   // quác, quác
  whistle: () => { tone([[0, 3200], [.3, 5200], [.6, 3600], [1, 4700]], { d: .55, v: .10 }); tone([[0, 4200], [.5, 6000], [1, 3900]], { at: .7, d: .4, v: .08 }); },
  whistle2: () => tone([[0, 5000], [.35, 3300], [.7, 5600], [1, 4100]], { d: .7, v: .10 }),
  click: () => { for (let i = 0; i < 9; i++) hiss({ at: i * .055, d: .012, a: .002, v: .3, f: 5200, q: 2 }); },
  buzz: () => tone(228, { d: 1.1, a: .12, v: .07, type: 'sawtooth', vib: 9, vr: 13 }), hum: () => tone(62, { d: 1.4, a: .2, v: .16, type: 'triangle', vib: 3, vr: 6 }),
  beat: () => { tone([[0, 74], [1, 46]], { d: .16, v: .5 }); tone([[0, 66], [1, 40]], { at: .24, d: .2, v: .4 }); },
  splash: () => { hiss({ d: .7, a: .015, v: .26, f: 1500, to: 420, q: .5 }); hiss({ at: .12, d: .5, v: .12, f: 3400, to: 1400, q: .7 }); },
  pop: () => tone([[0, 300], [1, 900]], { d: .07, v: .22 }), bubble: () => { for (let i = 0; i < 5; i++) tone([[0, 320 + i * 60], [1, 760 + i * 90]], { at: i * .09, d: .06, v: .13 }); },
  chalk: () => { for (let i = 0; i < 5; i++) hiss({ at: i * .16, d: .09, v: .07, f: 3400 + (i % 2) * 700, q: 3 }); },
  wind: () => hiss({ d: 1.6, a: .5, v: .13, f: 420, to: 760, q: .9 }), whoosh: () => hiss({ d: .5, a: .12, v: .2, f: 500, to: 1700, q: 1 }),
  ding: () => { tone(1046, { d: .5, v: .15 }); tone(1568, { at: .09, d: .6, v: .12 }); }, oops: () => tone([[0, 420], [1, 210]], { d: .4, v: .12, type: 'triangle' }),
  honk: () => { tone([[0, 380], [.3, 470], [1, 350]], { d: .22, v: .12, type: 'sawtooth' }); tone([[0, 400], [.3, 500], [1, 370]], { at: .34, d: .24, v: .12, type: 'sawtooth' }); },
  screech: () => hiss({ d: .8, a: .06, v: .14, f: 2600, to: 3300, q: 4 }), step: () => tone([[0, 120], [1, 60]], { d: .12, v: .3 }), rumble: () => tone(24, { d: 1.6, a: .3, v: .5, type: 'triangle', vib: 4, vr: 3 }),
  snore: () => { hiss({ d: .7, a: .5, v: .09, f: 300, to: 520, q: 2 }); hiss({ at: 1.4, d: .8, a: .2, v: .07, f: 520, to: 260, q: 2 }); }, sip: () => { for (let i = 0; i < 4; i++) hiss({ at: i * .2, d: .1, a: .03, v: .08, f: 1800, to: 2600, q: 5 }); },
};
export const SFX = Object.keys(K);
export function sfx(kind, vol = 1) { if (!K[kind]) { console.error('SFX?', kind); return; } if (isMuted() || !ac || ac.state !== 'running') return; out.gain.value = .5 * vol; try { K[kind](); } catch (e) { /* no sound is fine */ } }

// For chapters that need their own calls: tones(freqCurve, {at,d,a,v,type,vib,vr}) and hisses({...}) follow the mute button like every other sound.
export const tones = (f, o) => { if (ac && out && !isMuted()) try { tone(f, o); } catch (e) {} };
export const hisses = (o) => { if (ac && out && !isMuted()) try { hiss(o); } catch (e) {} };
