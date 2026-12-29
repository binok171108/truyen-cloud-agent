// node tools/mkbook.mjs 1 2 3 …   — writes book-index.json (all 30, ready = the numbers given). A chapter that is not in the list stays dimmed in the contents.
import fs from 'node:fs'; import { meta, COUNT } from './meta.mjs';
const ready = new Set(process.argv.slice(2).map(Number)); if (!ready.size) throw new Error('give the finished chapter numbers');
fs.writeFileSync('book-index.json', JSON.stringify({ book: 'cuuchia', title: 'Cốm và Dẻo: Bảng Chia Cười Lăn Lộn', count: COUNT, note: 'map, minigame, reward: đã có trong game, để trống, cần kiểm local', chapters: Array.from({ length: COUNT }, (_, i) => ({ ...meta(i + 1), ready: ready.has(i + 1) })) }, null, 1));
console.log('ready', [...ready].join(' '));
