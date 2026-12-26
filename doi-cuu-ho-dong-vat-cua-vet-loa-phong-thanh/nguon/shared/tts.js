// Voice hook. Every spoken line has a fixed id (see ../tts/manifest.json). When ../tts/available.json lists an id, its file is played;
// otherwise the story runs silently. The game can also listen to `dongvatla:line` events (or window messages) and speak by itself.
let cfg = null, cur = null, muted = false, t = null, unlocked = false, waiting = null;
const chap = ((globalThis.location?.pathname || '').match(/ch\d\d/) || ['ch'])[0];
try { muted = localStorage.getItem('dongvatla-mute') === '1'; } catch (e) { /* storage blocked */ }
const ready = fetch('../tts/available.json').then((r) => (r.ok ? r.json() : null)).catch(() => null).then((j) => { cfg = j || { lines: [] }; cfg.set = new Set(cfg.lines || []); cfg.on = Boolean(cfg.all || cfg.set.size); document.documentElement.classList.toggle('has-voice', cfg.on); return cfg; });
export function emitGame(type, detail) { const d = { source: 'dongvatla', type, chapter: chap, ...detail }; window.dispatchEvent(new CustomEvent(`dongvatla:${type}`, { detail: d })); if (window.parent !== window) try { window.parent.postMessage(d, '*'); } catch (e) { /* closed */ } }
function start(id) { const a = new Audio(`${cfg.base || '../tts/audio/'}${id.slice(10, 14)}/${id}.${cfg.ext || 'mp3'}`); cur = a; a.addEventListener('ended', () => emitGame('voice-end', { id })); a.play().then(() => emitGame('voice-start', { id })).catch(() => { if (!unlocked) waiting = id; }); }
export function stopVoice() { clearTimeout(t); waiting = null; if (cur) { cur.pause(); cur = null; } }
export function say(line, delay = 0) { if (!line?.id || !line.text) return; stopVoice(); emitGame('line', { id: line.id, voice: line.voice, speaker: line.speaker, text: line.text }); ready.then(() => { if (muted || !cfg.on || !(cfg.all || cfg.set.has(line.id))) return; t = setTimeout(() => start(line.id), delay); }); }
export function setMuted(m) { muted = m; try { localStorage.setItem('dongvatla-mute', m ? '1' : '0'); } catch (e) { /* */ } if (m) stopVoice(); }
export const isMuted = () => muted;
window.addEventListener('pointerdown', () => { if (unlocked) return; unlocked = true; if (waiting && !muted) { const w = waiting; waiting = null; start(w); } }, true);
window.addEventListener('pagehide', stopVoice);
window.dongvatlaVoice = { say, stop: stopVoice, setMuted, isMuted, ready };
