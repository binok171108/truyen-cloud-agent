// Ảnh bìa chương 9 chụp trên Thuyền Cầu Vồng (câu s2b2, lùi máy), không dùng khung mở trang 1.
// cd /home/user/book && node ch09/src/anh-bia.mjs && bpy311 tools/poster.py 09
import { open } from '../../tools/qa/lib.mjs';
const { p, snap, close } = await open('09', { w: 960, h: 520 });
await p.addStyleTag({ content: '.subtitle-dock,.kb-home,.kb-voice,#mode-badge,#perf-pill,.action-zone,.kb-cham,[class*=cham],.kb-panel,.chapter-pill,.kb-title{display:none!important}' });
await p.evaluate(() => window.__story.goToScene(1, { instant: true, targetBeat: 1 })); await p.waitForTimeout(900);
await p.evaluate(() => { const w = window.__story.world; w.run(['focus', { target: [-4.95, 0.58, 0.3], yaw: -8, pitch: 7, dist: 3.95, fov: 40 }], true); }); await p.waitForTimeout(1500); await snap('/tmp/poster-09.jpg'); await close();
