// node tools/mkbook.mjs 1 2 3 …   — writes book-index.json (all 36, ready = the numbers given). A chapter that is not in the list stays dimmed in the contents and cannot be opened.
import fs from 'node:fs'; import { meta, COUNT, TITLE } from './meta.mjs';
const ready = new Set(process.argv.slice(2).map(Number)); if (!ready.size) throw new Error('give the finished chapter numbers');
fs.writeFileSync('book-index.json', JSON.stringify({ book: 'dongvatla', title: TITLE, count: COUNT, note: 'map / minigame: tên theo bản thiết kế; phần thưởng theo danh sách chốt 26/12/2026; id trong game để trống, cần kiểm local', chapters: Array.from({ length: COUNT }, (_, i) => ({ ...meta(i + 1), ready: ready.has(i + 1) })) }, null, 1));
console.log('ready', [...ready].join(' '));
