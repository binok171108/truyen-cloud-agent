// node tools/qa/poster.mjs NN — clean still of scene 1 for the loading screen and the contents page (then tools/poster.py makes the webp)
import { open } from './lib.mjs'; const n = process.argv[2]; const { p, snap, errs, close } = await open(n, { w: +(process.argv[3] || 960), h: +(process.argv[4] || 520) });
await p.addStyleTag({ content: '.subtitle-dock,.kb-home,.kb-voice,.kb-cham,#mode-badge,#perf-pill,.action-zone{display:none!important}' }); await p.waitForTimeout(1200); await snap(`/tmp/poster-${n}.jpg`); console.log(n, errs.length ? 'ERR' : 'ok'); await close();
