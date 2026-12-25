// node tools/tts.mjs  — lists every line the book can speak: chNN/tts-lines.json per chapter, tts/manifest.json and tts/tts-lines.csv for the whole book.
// After recordings are put in tts/audio/chNN/<id>.mp3 run it again: tts/available.json is rewritten from the files that are really there, and the player starts using them.
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
globalThis.innerWidth = 844; globalThis.innerHeight = 390; globalThis.location = { search: '', pathname: '/' }; globalThis.window = globalThis; globalThis.document = { documentElement: { classList: { toggle() {}, add() {} } } }; globalThis.addEventListener = () => {}; globalThis.localStorage = { getItem: () => null, setItem() {} }; const F = globalThis.fetch; globalThis.fetch = () => Promise.reject(new Error('offline'));
const { setup } = await import('../shared/setup.js'), { adopt } = await import('../shared/adopt.js'), idx = JSON.parse(fs.readFileSync('book-index.json')), all = [], problems = [];
const clean = (t) => t.replace(/[\p{Extended_Pictographic}\uFE0F\u200D\u20E3]/gu, '').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim(), VOICES = {};
for (const c of idx.chapters) {
  const f = `${c.dir}/chapter-script.js`; if (!fs.existsSync(f)) continue; let { CHAPTER_SCRIPT: S } = await import(pathToFileURL(path.resolve(f))); S = c.n < 3 ? adopt(S, { n: c.n }) : setup(S); const L = [], add = (o) => { o.text = clean(o.text); if (!o.text) return; L.push(o); };
  for (const sc of S.scenes) for (const b of sc.beats) {
    add({ id: b.id, scene: sc.id, voice: b.voice, speaker: b.speaker, text: b.text }); const it = b.interactive; if (it?.doneSay) add({ id: `${b.id}-xong`, scene: sc.id, voice: 'ke', speaker: 'Dẫn truyện', text: it.doneSay });
    for (const q of it?.questions || []) { add({ id: q.id, scene: sc.id, voice: 'ke', speaker: 'Dẫn truyện', text: q.q }); if (q.praise) add({ id: `${q.id}-khen`, scene: sc.id, voice: 'ke', speaker: 'Dẫn truyện', text: q.praise }); if (q.hint) add({ id: `${q.id}-goi-y`, scene: sc.id, voice: 'ke', speaker: 'Dẫn truyện', text: q.hint }); }
  }
  for (const l of L) { (VOICES[l.voice] ||= { speaker: l.speaker, lines: 0, chapters: [] }).lines++; if (!VOICES[l.voice].chapters.includes(c.n)) VOICES[l.voice].chapters.push(c.n); if (l.text.split(' ').length > 40) problems.push(`${l.id}: ${l.text.split(' ').length} chữ`); }
  fs.writeFileSync(`${c.dir}/tts-lines.json`, JSON.stringify({ chapter: `phatminh-${c.dir}`, title: `Chương ${c.n}: ${c.title}`, lines: L }, null, 1)); all.push({ chapter: c.dir, title: c.title, lines: L });
}
const ids = all.flatMap((c) => c.lines.map((l) => l.id)), dup = ids.filter((x, i) => ids.indexOf(x) !== i); if (dup.length) throw new Error('same id twice: ' + dup);
fs.writeFileSync('tts/manifest.json', JSON.stringify({ book: 'phatminh', language: 'vi-VN', audio: 'tts/audio/<chương>/<id>.mp3', chapters: all.length, lines: ids.length, voices: VOICES, list: all }, null, 1));
const q = (s) => `"${String(s).replace(/"/g, '""')}"`; fs.writeFileSync('tts/tts-lines.csv', '\ufeff' + ['chapter,scene,id,voice,speaker,text,file', ...all.flatMap((c) => c.lines.map((l) => [c.chapter, l.scene, l.id, l.voice, l.speaker, l.text, `tts/audio/${c.chapter}/${l.id}.mp3`].map(q).join(',')))].join('\n'));
const have = ids.filter((i) => fs.existsSync(`tts/audio/${i.slice(9, 13)}/${i}.mp3`)); fs.writeFileSync('tts/available.json', JSON.stringify({ base: '../tts/audio/', ext: 'mp3', all: ids.length > 0 && have.length === ids.length, lines: have.length === ids.length ? [] : have }));
console.log(all.length, 'chapters', ids.length, 'lines', ids.length && all.reduce((a, c) => a + c.lines.reduce((x, l) => x + l.text.length, 0), 0), 'characters', Object.keys(VOICES).length, 'voices; recordings found:', have.length); if (problems.length) console.log('long:', problems.join('; '));
