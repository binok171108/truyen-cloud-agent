// node tools/qa/play.mjs NN [outDir] — plays the whole chapter like a child would (tap on, use every activity), logs errors, unfinished activities, overlaps
import { open } from './lib.mjs'; import { watch, report } from './watch.mjs'; import fs from 'node:fs';
const [, , n, out = `/tmp/play/ch${process.argv[2]}`, size = '844x390', part = ''] = process.argv, [from, to] = part.split('-').map(Number), [w, h] = size.split('x').map(Number); const { p, snap, errs, close } = await open(n, { w, h }); fs.mkdirSync(out, { recursive: true }); await watch(p);
const cur = () => p.evaluate(() => { const s = window.__story, si = s.getSceneIdx(), bi = s.getBeatIdx(), b = s.script.scenes[si].beats[bi]; return { si, bi, n: s.script.scenes[si].beats.length, S: s.script.scenes.length, it: b.interactive?.kind || b.interactive?.type || null, tr: s.world.traveling, done: b.interactive?.__done }; });
const tap = () => p.mouse.click(w / 2, h * 0.42); let k = 0;
if (from > 1) await p.evaluate((i) => window.__story.goToScene(i, { instant: true, targetBeat: 0 }), from - 1);
for (;;) {
  let c = await cur(); if (to && c.si >= to) { console.log('part done'); break; } if (++k > 60) { console.log('STUCK', c); break; }
  if (c.tr && c.bi === 0) { await p.waitForTimeout(1300); await snap(`${out}/s${c.si + 1}-travel.jpg`); }
  await p.waitForFunction(() => !window.__story.world.traveling, { timeout: 40000 }).catch(() => console.log('TRAVEL_TIMEOUT')); await p.waitForTimeout(c.it ? 1500 : 700);
  if (c.it && c.it !== 'quiz') {
    for (let i = 0; i < 3; i++) { await tap(); await p.waitForTimeout(120); } { const q = await cur(); if (q.si !== c.si || q.bi !== c.bi) console.log('SKIPPED_BY_TAP', c); }
    await snap(`${out}/s${c.si + 1}b${c.bi + 1}-before.jpg`);
    if (c.it === 'button') await p.click('.action-pill', { timeout: 5000 }).catch((e) => console.log('NO_BUTTON', c)); else if (c.it === 'pick') { const a = await p.evaluate(() => { const s = window.__story; return s.script.scenes[s.getSceneIdx()].beats[s.getBeatIdx()].interactive.answer ?? 0; }); await p.click(`.sort-btn >> nth=${a}`, { timeout: 5000 }).catch(() => console.log('NO_PICK', c)); }
    else if (c.it === 'erase' || c.it === 'swipe') {   // by hand
      if (c.it === 'erase') { await p.evaluate(() => { const a = pc.Application.getApplication(); window.__tick = setInterval(() => { a.renderNextFrame = true; }, 600); }); await p.waitForFunction(() => window.__eraseStep?.k >= 1, null, { timeout: 30000 }).catch(() => console.log('ERASE_NOT_UP')); await p.waitForTimeout(300); await p.screenshot({ path: `${out}/s${c.si + 1}b${c.bi + 1}-before.jpg`, type: 'jpeg', quality: 86, timeout: 240000 }); }
      const bx = await p.locator(c.it === 'erase' ? '.pm-erase-pad' : '.kb-pad.kb-swipe').boundingBox({ timeout: 5000 }).catch(() => null); if (!bx) console.log('NO_PAD', c); else { await p.mouse.move(bx.x + bx.width * .5, bx.y + bx.height * .5); await p.mouse.down(); const R = 9; for (let i = 0; i <= R; i++) { const y = bx.y + bx.height * (.08 + .84 * i / R); await p.mouse.move(bx.x + (i % 2 ? .06 : .94) * bx.width, y, { steps: 2 }); await p.mouse.move(bx.x + (i % 2 ? .94 : .06) * bx.width, y, { steps: 2 }); } await p.mouse.up(); }
    } else await p.click('.kb-help', { timeout: 5000 }).catch(() => console.log('NO_HELP', c));
    const ok = await p.waitForFunction(() => { const s = window.__story; return s.script.scenes[s.getSceneIdx()].beats[s.getBeatIdx()].interactive.__done; }, { timeout: 40000 }).then(() => 1).catch(() => 0); await p.waitForFunction(() => !window.__stepGate?.waiting, null, { timeout: 40000 }).catch(() => console.log('GATE_STAYS', c)); await p.waitForTimeout(900); await p.evaluate(() => { clearInterval(window.__tick); }); await snap(`${out}/s${c.si + 1}b${c.bi + 1}-after.jpg`); const pb = await p.evaluate(() => document.querySelector('.action-zone > *')?.getBoundingClientRect().bottom); console.log(`s${c.si + 1}b${c.bi + 1}`, c.it, ok ? 'done' : 'NOT_DONE', pb > 78 ? `PANEL_TALL ${pb}` : '');
  }
  if (c.it === 'quiz') { await snap(`${out}/quiz.jpg`); for (const a of await p.evaluate(() => { const s = window.__story; return s.script.scenes[s.getSceneIdx()].beats[s.getBeatIdx()].interactive.questions.map((q) => q.answer); })) { await p.click(`.quiz-opt >> nth=${a}`); await p.waitForTimeout(1200); } console.log('quiz done'); continue; }
  const ov = await p.evaluate(() => window.__story.auditOverlaps()); if (ov?.length) console.log(`s${c.si + 1}b${c.bi + 1}`, 'OVERLAP', JSON.stringify(ov));
  if (c.si === c.S - 1 && c.bi === c.n - 1) { await tap(); await p.waitForTimeout(500); const e = await p.locator('.kb-end').count(); await snap(`${out}/end.jpg`); console.log(e ? 'end card ok' : 'NO_END_CARD'); break; }
  await tap(); await p.waitForTimeout(250); const c2 = await cur(); if (c2.si === c.si && c2.bi === c.bi) { await tap(); await p.waitForTimeout(250); }
}
console.log(errs.length ? `ERRORS ${errs.length}` : 'no errors'); await report(p, n, 'play' + (part && ' ' + part), errs); await close();
