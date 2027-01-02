// node tools/mkbook.mjs 1 2 3 …   — writes book-index.json (all 30, ready = the numbers given).
import fs from 'node:fs';
import { meta, COUNT } from './meta.mjs';
const ready = new Set(process.argv.slice(2).map(Number));
if (!ready.size) throw new Error('give the finished chapter numbers');
fs.writeFileSync('book-index.json', JSON.stringify({
  book: 'thamtu',
  title: 'Cốm và Học Viện Thám Tử Nhí',
  count: COUNT,
  note: 'map, minigame, reward: đã có trong game, để trống, cần kiểm local',
  chapters: Array.from({ length: COUNT }, (_, i) => ({ ...meta(i + 1), ready: ready.has(i + 1) })),
}, null, 1) + '\n');
console.log('ready', [...ready].join(' '));
