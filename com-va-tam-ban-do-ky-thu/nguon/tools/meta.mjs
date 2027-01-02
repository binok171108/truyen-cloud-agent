// The 30 chapters of the word-treasure book: titles and old places come from the old story's data (loi/muc-luc-cu.json). In-game ids are not invented: "cần kiểm local".
import fs from 'node:fs'; const M = JSON.parse(fs.readFileSync(new URL('../loi/muc-luc-cu.json', import.meta.url)));
export const COUNT = 10;
export const meta = (n) => { const m = M[`ch${String(n).padStart(2, '0')}`]; return { n, dir: `ch${String(n).padStart(2, '0')}`, old: `ch${String(n).padStart(2, '0')}`, title: m.ten, map: null, minigame: null, reward: null }; };
