// The 30 chapters of Cốm và Học Viện Thám Tử Nhí: titles and old places come from loi/muc-luc-cu.json. In-game ids are left blank.
import fs from 'node:fs';
const M = JSON.parse(fs.readFileSync(new URL('../loi/muc-luc-cu.json', import.meta.url)));
export const COUNT = 30;
export const meta = (n) => {
  const k = `tn${String(n).padStart(2, '0')}`, m = M[k];
  return { n, dir: `ch${String(n).padStart(2, '0')}`, old: k, title: m.ten, map: null, minigame: null, reward: null };
};
