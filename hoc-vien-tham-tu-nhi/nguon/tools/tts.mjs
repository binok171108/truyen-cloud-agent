// node tools/tts.mjs  — lists every line the book can speak: chNN/tts-lines.json per chapter, tts/manifest.json and tts/tts-lines.csv for the whole book.
// After recordings are put in tts/audio/chNN/<id>.mp3 run it again: tts/available.json is rewritten from the files that are really there, and the player starts using them.
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
globalThis.innerWidth = 844; globalThis.innerHeight = 390; globalThis.location = { search: '', pathname: '/' }; globalThis.window = globalThis; globalThis.document = { documentElement: { classList: { toggle() {}, add() {} } } }; globalThis.addEventListener = () => {}; globalThis.localStorage = { getItem: () => null, setItem() {} }; const F = globalThis.fetch; globalThis.fetch = () => Promise.reject(new Error('offline'));
const ONLY = process.argv[2];   // one chapter: writes that chapter's list only
const { setup } = await import('../shared/setup.js'), idx = JSON.parse(fs.readFileSync('book-index.json')), all = [], problems = [], VOICES = {};
// every string of the old book the chapter shows or speaks, each with its code in the locked list (goc); the answers (lc) are shown, not spoken
for (const c of idx.chapters) {
  if (ONLY && c.dir !== `ch${ONLY}`) continue;
  const f = `${c.dir}/chapter-script.js`; if (!fs.existsSync(f)) continue; let { CHAPTER_SCRIPT: S } = await import(pathToFileURL(path.resolve(f))); const { LOI } = await import(pathToFileURL(path.resolve(`${c.dir}/loi.js`))); S = setup(S, LOI); const L = [], add = (sc, l) => { if (l) L.push({ id: l.id, goc: l.goc, scene: sc.id, voice: l.voice, speaker: l.speaker, text: l.text }); };
  for (const sc of S.scenes) {
    for (const b of sc.beats) { if (b.goc) add(sc, b); const it = b.interactive; for (let q = it; q; q = q.next) for (const l of Object.values(q.say || {})) add(sc, l);
      (it?.questions || []).forEach((q, k) => { for (const l of Object.values(q.lines)) add(sc, l); for (const m of [1, 2, 3, 4]) if (LOI.chu[`q${k + 1}.lc${m}`] && q.options.includes(LOI.chu[`q${k + 1}.lc${m}`][2])) add(sc, S.line(`q${k + 1}.lc${m}`)); }); }
    for (const t of sc.cham) add(sc, t.line);
  }
  for (const l of L) { (VOICES[l.voice] ||= { speaker: l.speaker, lines: 0, chapters: [] }).lines++; if (!VOICES[l.voice].chapters.includes(c.n)) VOICES[l.voice].chapters.push(c.n); if (l.text.split(' ').length > 40) problems.push(`${l.id}: ${l.text.split(' ').length} chữ`); }
  fs.writeFileSync(`${c.dir}/tts-lines.json`, JSON.stringify({ chapter: `thamtu-${c.dir}`, title: `Chương ${c.n}: ${S.title}`, lines: L }, null, 1)); all.push({ chapter: c.dir, title: c.title, lines: L });
}
const ids = all.flatMap((c) => c.lines.map((l) => l.id)), dup = ids.filter((x, i) => ids.indexOf(x) !== i); if (dup.length) throw new Error('same id twice: ' + dup);
if (ONLY) process.exit(0);
fs.writeFileSync('tts/manifest.json', JSON.stringify({ book: 'thamtu', language: 'vi-VN', audio: 'tts/audio/<chương>/<id>.mp3', chapters: all.length, lines: ids.length, voices: VOICES, list: all }, null, 1));
const q = (s) => `"${String(s).replace(/"/g, '""')}"`; fs.writeFileSync('tts/tts-lines.csv', '\ufeff' + ['chapter,scene,id,goc,voice,speaker,text,file', ...all.flatMap((c) => c.lines.map((l) => [c.chapter, l.scene, l.id, l.goc, l.voice, l.speaker, l.text, `tts/audio/${c.chapter}/${l.id}.mp3`].map(q).join(',')))].join('\n'));
const have = ids.filter((i) => fs.existsSync(`tts/audio/${i.match(/ch\d\d/)?.[0]}/${i}.mp3`)); fs.writeFileSync('tts/available.json', JSON.stringify({ base: '../tts/audio/', ext: 'mp3', all: ids.length > 0 && have.length === ids.length, lines: have.length === ids.length ? [] : have }));
console.log(all.length, 'chapters', ids.length, 'lines', ids.length && all.reduce((a, c) => a + c.lines.reduce((x, l) => x + l.text.length, 0), 0), 'characters', Object.keys(VOICES).length, 'voices; recordings found:', have.length); if (problems.length) console.log('long:', problems.join('; '));
