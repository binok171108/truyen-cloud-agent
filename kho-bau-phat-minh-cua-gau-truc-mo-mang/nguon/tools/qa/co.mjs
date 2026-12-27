// node tools/qa/co.mjs NN [OUT] — the lawn in every beat: a small picture, how much of the people and of the story's things the grass covers, triangles now and with the old culling (?),
// and (by geometry) tufts that stand on a floor, in the water or inside something solid. The page's clock is under control, so the pictures of one beat show the same moment.
import { open } from './lib.mjs'; import fs from 'node:fs'; import path from 'node:path';
const [, , n, out = `/tmp/co/ch${process.argv[2]}`] = process.argv; fs.mkdirSync(out, { recursive: true }); process.env.DPR ||= '.6';
const { p, errs, close } = await open(n, { clock: true }), bad = [];
const geo = await p.evaluate(() => {
  const a = pc.Application.getApplication(), J = __story.world.J, g = a.root.findByName('InstancedGrassCarpet').render.meshInstances, T = []; let i = 0;
  for (const m of g) { const vb = m.instancingData.vertexBuffer, d = new Float32Array(vb.storage || vb.lock()); for (let k = 0; k < m.instancingCount; k++) T.push([d[k * 16 + 12], d[k * 16 + 13], d[k * 16 + 14]]); }
  const inB = (o, x, z) => { const X = x - o.x, Z = z - o.z; if (o.kind === 'circle' || o.r) return Math.hypot(X, Z) < (o.r || 0) - 0.05; const t = (o.yawDeg || 0) * Math.PI / 180, u = X * Math.cos(t) - Z * Math.sin(t), v = X * Math.sin(t) + Z * Math.cos(t); return Math.abs(u) < o.hx - 0.05 && Math.abs(v) < o.hz - 0.05; };
  const R = { bui: T.length, san: 0, nuoc: 0, vat: {}, cho: [] };
  for (const [x, y, z] of T) { if (J.decks.some((d) => x > d[0] && x < d[1] && z > d[2] && z < d[3] && d[4] > y - .02)) { R.san++; if (R.cho.length < 5) R.cho.push(['san', x.toFixed(1), z.toFixed(1)]); }
    if (J.water.some((w) => x > w[0] && x < w[1] && z > w[2] && z < w[3] && y < w[4] - .05)) R.nuoc++;
    for (const o of J.obstacles) if (inB(o, x, z)) { R.vat[o.id] = (R.vat[o.id] || 0) + 1; if (R.cho.length < 5) R.cho.push([o.id, x.toFixed(1), z.toFixed(1)]); break; } }
  return R; });
console.log(`ch${n} khom co ${geo.bui} | tren san ${geo.san} | duoi nuoc ${geo.nuoc} | trong vat can ${JSON.stringify(geo.vat)} ${JSON.stringify(geo.cho)}`);
const beats = await p.evaluate(() => __story.script.scenes.flatMap((s, i) => s.beats.map((b, j) => [i, j]))); const rows = []; let maxN = [0], maxO = [0];
for (const [s, b] of beats) {
  const id = `s${s + 1}b${b + 1}`; await p.evaluate(([s, b]) => __story.goToScene(s, { instant: true, targetBeat: b }), [s, b]); await p.clock.runFor(1700);
  const r = await p.evaluate(() => {
    const T0 = performance.now(), a = pc.Application.getApplication(), cam = a.root.findByName('MainCamera').camera, hh = innerHeight, dk = document.querySelector('.subtitle-dock').getBoundingClientRect().top, dev = a.graphicsDevice, gl = dev.gl, c = dev.canvas, W = c.width, H = c.height, g = a.root.findByName('InstancedGrassCarpet'), R = a.renderer; { const pn = performance.now; let t = performance.now(); performance.now = () => t; for (let i = 0; i < 40; i++) { t += 50; a.fire('prerender'); } performance.now = pn; } a.root.syncHierarchy(); const lift = -cam.camera.projectionOffset.y / 2, ppl = Object.values(__story.cast.actors).filter((x) => x.wrap.enabled && !x.spec.hover).map((x) => { const q = x.wrap.getPosition(), f = cam.worldToScreen(q), t = cam.worldToScreen(new pc.Vec3(q.x, q.y + x.spec.height, q.z)); return [x.spec.id, Math.round(f.x), Math.round(t.y), Math.round(f.y)]; });
    const shot = (count) => { let t = 0; const F = R.renderForwardInternal; R.renderForwardInternal = function (cam, L, ...x) { for (const m of L.drawCalls) t += m.mesh.primitive[0].count / 3 * (m.instancingCount || 1); return F.call(this, cam, L, ...x); }; a.render(); R.renderForwardInternal = F; if (count) return [0, Math.round(t)]; const d = new Uint8Array(W * H * 4); gl.bindFramebuffer(gl.FRAMEBUFFER, null); dev.activeFramebuffer = null; gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, d); return [d, Math.round(t)]; };
    const [C, tris] = shot(), pic = c.toDataURL('image/jpeg', .85), M = g.render.meshInstances, box = M.map((m) => m._customAabb); M.forEach((m) => m.setCustomAabb(null)); const wide = !__story.world.camera.focused, old = wide ? shot(1)[1] : 0; M.forEach((m, i) => m.setCustomAabb(box[i]));
    g.enabled = false; const [A] = shot(), on = Object.values(__story.cast.actors).map((x) => x.wrap).filter((e) => e.enabled); on.forEach((e) => { e.enabled = false; }); const [B] = shot(); on.forEach((e) => { e.enabled = true; });
    const pr = Object.values(__story.world.props).filter((e) => e.enabled); let D = A; if (wide) { pr.forEach((e) => { e.enabled = false; }); [D] = shot(); pr.forEach((e) => { e.enabled = true; }); } g.enabled = true;   // the story's things: wide pictures only, they are the slow ones
    const df = (X, Y, i) => Math.abs(X[i] - Y[i]) + Math.abs(X[i + 1] - Y[i + 1]) + Math.abs(X[i + 2] - Y[i + 2]) > 24; let co = 0, ng = 0, ngc = 0, vat = 0, vatc = 0; for (let i = 0; i < W * H * 4; i += 4) { const k = df(C, A, i); if (k) co++; if (df(A, B, i)) { ng++; if (k) ngc++; } if (df(A, D, i)) { vat++; if (k) vatc++; } }
    return { tris, old, lift, dock: dk, hh, ppl, near: !!__story.world.camera.focused, co: co / W / H, ng: ng ? ngc / ng : 0, vat: vat ? vatc / vat : 0, pic }; });
  fs.writeFileSync(`${out}/${id}.jpg`, Buffer.from(r.pic.split(',')[1], 'base64')); if (r.tris > maxN[0]) maxN = [r.tris, id]; if (r.old > maxO[0]) maxO = [r.old, id];
  rows.push({ id, ...r, pic: undefined }); if (r.ng > .02 || r.vat > .03) bad.push(`${id} nguoi ${(r.ng * 100).toFixed(1)}% vat ${(r.vat * 100).toFixed(1)}%`);
}
fs.writeFileSync(`${out}/so.json`, JSON.stringify(rows)); console.log(`ch${n} nang nhat truoc ${maxO.join(' ')} sau ${maxN.join(' ')} | co che: ${bad.join(' ; ') || 'khong'} | loi ${errs.length}`); await close();
