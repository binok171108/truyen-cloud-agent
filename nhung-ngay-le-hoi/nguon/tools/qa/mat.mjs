// node tools/qa/tay.mjs OUT "pose[:opt],…" "yaw,yaw" [who=com,ba,me] [frames=1] [stepMs=0] [ch=05] — the figures alone on a plain ground, any pose, any side; many frames = how it moves
// pose options: walk run (going), +noi (speaking), +cam=<prop> (holding), a>b = start in a, picture the change to b; PHIM:pose/ms/yaw;… = a film, 15 pictures a second
import fs from 'node:fs'; import { open } from './lib.mjs';
const [, , OUT, poses, yaws = '0', who = 'com,ba,me', nf = '1', stepMs = '60', ch = '05'] = process.argv; fs.mkdirSync(OUT, { recursive: true });
const { p, errs, close } = await open(ch, { w: +(process.env.W || 1200), h: +(process.env.H || 640), clock: true }); await p.clock.pauseAt(new Date(Date.now() + 60000));
await p.evaluate((who) => {
  const st = window.__story, app = pc.Application.getApplication(), A = st.cast.actors, cam = app.root.findByName('MainCamera'), X = { com: 0, ba: .95, me: -.95, covi: 0 };
  for (const e of document.querySelectorAll('#app-shell *')) if (!e.querySelector('canvas') && e.tagName !== 'CANVAS') e.style.setProperty('visibility', 'hidden', 'important');
  const keep = (n) => n === cam || n.light || n.findComponents('light').length || n === st.cast.root || st.cast.root.isDescendantOf?.(n) || n.findByName('MainCamera'); for (const n of [...app.root.children]) if (!keep(n)) n.enabled = false;
  for (const r of app.root.findComponents('render')) { let q = r.entity, ok = false; for (; q; q = q.parent) if (q === st.cast.root) ok = true; if (!ok) r.enabled = false; }
  cam.camera.clearColor = new pc.Color(.86, .90, .93); app.scene.fog && (app.scene.fog.type = 'none'); app.scene.skybox = null; window.__T = { yaw: 0, who, set: {}, X, n: 0 };
  for (const id of who) { const a = A[id]; a.wrap.enabled = true; a.visible = true; a.curZ = 60; a.curX = X[id] * 6; }
  st.cast.setObstacles([]);
  app.on('prerender', () => { const T = window.__T; for (const k in A) { const a = A[k]; if (!who.includes(k)) { a.wrap.enabled = false; continue; } const y = a.wrap.getPosition().y; a.wrap.setPosition(X[k], y - a.curY, 0); a.holder.setLocalEulerAngles(0, T.yaw, 0); const h = a.heldProp; if (h) { const p = h.ent.getPosition(); if (!h.__seen || Math.abs(p.z) > 20) { h.ent.setPosition(p.x - a.curX + X[k], p.y - a.curY, p.z - a.curZ); } } }
    const C = T.cam || { x: 0, y: .66, d: 6.2, h: .25, fov: 17 }; cam.setPosition(C.x, C.y + C.h, C.d); cam.lookAt(C.x, C.y, 0); cam.camera.fov = C.fov; });
}, who.split(','));
const snap = async (file) => { const d = await p.evaluate(() => { const a = pc.Application.getApplication(); a.render(); return a.graphicsDevice.canvas.toDataURL('image/jpeg', .88); }); fs.writeFileSync(file, Buffer.from(d.split(',')[1], 'base64')); };
const run = async (ms) => { if (ms) await p.clock.runFor(ms); };
const put = (s) => p.evaluate(([s, who]) => { const st = window.__story, A = st.cast.actors; window.__hold && clearInterval(window.__hold); const [pose, ...o] = s.split('+'), go = pose === 'walk' || pose === 'run', cam = o.find((x) => x.startsWith('cam='))?.slice(4);
  for (const id of who) { const a = A[id]; a.waypoints = []; a.waveUntil = a.jumpUntil = -1; a.goalYaw = a.curYaw = window.__T.yaw; if (cam && !a.heldProp) { const e = st.world.props[cam], c = e.__copy?.[id] || (e.__copy = e.__copy || {}, e.__copy[id] = e.clone()); c.enabled = true; for (const r of c.findComponents('render')) r.enabled = true; const h = st.world.defs?.[cam]?.hold || {}; st.cast.holdProp(id, c, 'FRONT', h.offset || [0, .05, .2], h.euler || [0, 0, 0], [1, 1, 1]); } if (!cam && a.heldProp) { a.heldProp.ent.enabled = false; st.cast.releaseProp(id); }
    if (go) { const f = () => { a.goalYaw = a.curYaw = window.__T.yaw; a.curX = window.__T.X[id] * 6; a.curZ = 60; a.waypoints = [[a.curX + Math.sin(window.__T.yaw * Math.PI / 180) * 5, 60 + Math.cos(window.__T.yaw * Math.PI / 180) * 5]]; a.walkSpeed = pose === 'run' ? 3.6 : 1.5; a.stuckTime = 0; a.lastDist = 1e9; a.poseOnArrive = 'idle'; }; f(); (window.__go ||= {})[id] = f; } else { delete (window.__go ||= {})[id]; st.cast.setPose(id, pose, { speaking: o.includes('noi') }); a.speaking = o.includes('noi'); } } if (!window.__goT) window.__goT = setInterval(() => { for (const f of Object.values(window.__go || {})) f(); }, 100); }, [s, who.split(',')]);
// close pictures of the faces: at rest, eyes shut, speaking.  node tools/qa/mat.mjs OUT x 0,35 ba,me
const cam = (id, h, d) => p.evaluate(([id, h, d]) => { const T = window.__T; T.cam = { x: T.X[id], y: h, d, h: 0, fov: 10 }; }, [id, h, d]);
const xoay = (y) => p.evaluate((y) => { window.__T.yaw = y; for (const a of Object.values(window.__story.cast.actors)) a.curYaw = a.goalYaw = y; }, y);
const toi = async (f) => { for (let i = 0; i < 260; i++) { if (await p.evaluate(f)) return true; await run(33); } console.log('never', f); };
for (const id of who.split(',')) { const H = { ba: 1.085, me: 1.06, com: .74 }[id]; await cam(id, H, 3.0);
  for (const y of yaws.split(',')) { await xoay(+y); await put('idle'); await run(500); await toi(`window.__story.cast.actors.${id}.bones.eyes.e.getLocalScale().y > .9`); await snap(`${OUT}/${id}_${y}_1nghi.jpg`);
    await toi(`window.__story.cast.actors.${id}.bones.eyes.e.getLocalScale().y < .5`); await snap(`${OUT}/${id}_${y}_2chop.jpg`); await run(300);
    await put('idle+noi'); await toi(`window.__story.cast.actors.${id}.bones.mouth.e.getLocalScale().y > 1.8 && window.__story.cast.actors.${id}.bones.eyes.e.getLocalScale().y > .9`); await snap(`${OUT}/${id}_${y}_3noi.jpg`); } }
console.log('errs', errs.length, errs.slice(0, 3)); await close();