// node tools/qa/bia.mjs NN cảnh câu [rộng cao] — ảnh bìa truyện từ một câu bất kỳ (không nút, không chữ) -> /tmp/bia-NN.jpg
import { open } from './lib.mjs'; const [, , n, s, b, w = 1600, h = 640] = process.argv; const { p, snap, close } = await open(n, { w: +w, h: +h });
await p.addStyleTag({ content: '.subtitle-dock,.kb-home,.kb-voice,#mode-badge,#perf-pill,.action-zone,.kb-so,.kb-cham{display:none!important}' }); await p.evaluate(([s, b]) => window.__story.goToBeat(s, b), [s - 1, b - 1]); await p.waitForTimeout(3500); await snap(`/tmp/bia-${n}.jpg`); await close();
