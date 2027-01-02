// Chạy trong thư mục truyện:  node tts/cap-nhat-tieng.mjs
// Quét tts/audio/chNN/<id>.mp3 rồi ghi lại tts/available.json. Câu nào có tệp thì truyện phát tiếng, câu nào chưa có thì im lặng.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url)), m = JSON.parse(fs.readFileSync(path.join(dir, 'manifest.json'), 'utf8')), ids = m.list.flatMap((c) => c.lines.map((l) => l.id));
const file = (i) => path.join(dir, 'audio', i.match(/ch\d\d/)?.[0], `${i}.mp3`), have = ids.filter((i) => fs.existsSync(file(i)) && fs.statSync(file(i)).size > 0), all = have.length === ids.length;
fs.writeFileSync(path.join(dir, 'available.json'), JSON.stringify({ base: '../tts/audio/', ext: 'mp3', all, lines: all ? [] : have }));
const extra = fs.existsSync(path.join(dir, 'audio')) ? fs.readdirSync(path.join(dir, 'audio'), { recursive: true }).filter((f) => /\.mp3$/.test(f) && !ids.includes(path.basename(f, '.mp3'))) : [];
console.log(`Có tiếng ${have.length}/${ids.length} câu.`); for (const c of m.list) { const n = c.lines.filter((l) => !have.includes(l.id)).length; if (n && n < c.lines.length) console.log(`${c.chapter}: còn thiếu ${n} câu`); } if (extra.length) console.log('Tên tệp không khớp câu nào:', extra.join(', '));
