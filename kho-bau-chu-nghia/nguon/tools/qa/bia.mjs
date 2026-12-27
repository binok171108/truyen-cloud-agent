// node tools/qa/bia.mjs — cover still for the contents page, taken in chapter 1's last place (all the friends round the old book)
import { open } from './lib.mjs'; const { p, snap, errs, close } = await open('01', { w: 1600, h: 640 });
await p.addStyleTag({ content: '#app-shell>*:not(canvas):not(:has(canvas)),.kb-cham{opacity:0!important}' });
await p.evaluate(() => window.__story.goToScene(4, { instant: true, targetBeat: 6 })); await p.waitForTimeout(900);
await p.evaluate(() => { const r = window.__story.world.run, C = 12; r(['fly', 'sao', [C - 0.75, 1.35, -0.9], [C, 3], 0.4]); r(['focus', { target: [C + 1.1, 1.02, -1.1], yaw: 0, pitch: 5, dist: 3.7, fov: 40 }]); r(['pose', 'com', 'cheer', [C + 0.3, 3]]); r(['pose', 'baccu', 'wave', [C + 2.0, 3]]); });
await p.waitForTimeout(1900); await snap('/tmp/bia.jpg'); console.log(errs.length ? 'ERR' : 'ok'); await close();
