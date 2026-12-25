// node tools/mkbook.mjs 1 2 3 …   — writes book-index.json (all 41, ready = the numbers given) and copies posters for the contents page.
// A chapter that is not in the list stays dimmed in the contents and cannot be opened.
import fs from 'node:fs'; import { meta } from './meta.mjs';
const ready = new Set(process.argv.slice(2).map(Number)); if (!ready.size) throw new Error('give the finished chapter numbers');
fs.writeFileSync('book-index.json', JSON.stringify({ book: 'phatminh', title: 'Kho Báu Phát Minh Của Gấu Trúc Mơ Màng', count: 41, note: 'map / minigame / reward: tên bản đồ và trò chơi theo bản thiết kế, phần thưởng theo danh sách chốt 24/12/2026, id trong game để trống, cần kiểm local', chapters: Array.from({ length: 41 }, (_, i) => ({ ...meta(i + 1), ready: ready.has(i + 1) })) }, null, 1));
console.log('ready', [...ready].join(' '));
