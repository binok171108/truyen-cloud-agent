// Ảnh bìa chương 8 chụp câu s3b7 (Sao Ước, Cốm, Đậu, con cá to), không dùng khung mở trang 1.
// cd /home/user/book && node ch08/src/anh-bia.mjs && bpy311 tools/poster.py 08
import { open } from '../../tools/qa/lib.mjs';
const { p, snap, close } = await open('08', { w: 960, h: 520 });
await p.addStyleTag({ content: '.subtitle-dock,.kb-home,.kb-voice,#mode-badge,#perf-pill,.action-zone,.kb-cham,[class*=cham],.kb-panel,.chapter-pill,.kb-title{display:none!important}' });
await p.evaluate(() => window.__story.goToScene(2, { instant: true, targetBeat: 6 })); await p.waitForTimeout(1700); await snap('/tmp/poster-08.jpg'); await close();
