// Small 3D particle bursts and loops (one instanced draw per kind): steam, smoke, bubbles, drops, sparkle, star, notes, paper, petals, leaves, snow, rain, confetti, dust, sparks, hearts, light.
const K = {   // shape, size [min,max], life s, velocity [x±,y,z±], gravity, sway, colour list, spin, grow, opacity
  steam: { sh: 'puff', s: [.05, .1], life: 1.9, v: [.05, .32, .05], g: .02, sway: .1, c: ['#ffffff', '#eef4fa'], grow: 2.4, o: .5 },
  smoke: { sh: 'puff', s: [.07, .13], life: 2.4, v: [.06, .42, .06], g: .02, sway: .14, c: ['#d8d8e4', '#c4c8d8'], grow: 2.6, o: .5 },
  dust: { sh: 'puff', s: [.05, .1], life: 1.1, v: [.35, .16, .2], g: 0, sway: 0, c: ['#f0dcb8', '#e4cca4'], grow: 1.8, o: .6 },
  bubbles: { sh: 'ball', s: [.018, .04], life: 1.5, v: [.05, .3, .05], g: 0, sway: .07, c: ['#d8f4ff', '#ffffff', '#b4e4fa'], grow: 1.1, o: .75 },
  drops: { sh: 'ball', s: [.014, .026], life: .8, v: [.12, .5, .12], g: -3.2, sway: 0, c: ['#7cc8f0', '#a8e0fa'], grow: 1, o: .95 },
  pour: { sh: 'ball', s: [.016, .026], life: .5, v: [.015, -.5, .015], g: -2.4, sway: 0, c: ['#7cc8f0', '#a8e0fa'], grow: 1, o: .95 },
  sparkle: { sh: 'star', s: [.03, .06], life: .9, v: [.5, .5, .4], g: -.3, sway: 0, c: ['#ffe066', '#fff6c8', '#ffd040'], grow: .3, o: 1, spin: 180 },
  star: { sh: 'star', s: [.05, .09], life: 1.2, v: [.7, .8, .5], g: -.6, sway: 0, c: ['#ffd84a', '#fff2b0', '#ffc46a'], grow: .4, o: 1, spin: 160 },
  sparks: { sh: 'ball', s: [.01, .02], life: .55, v: [.9, .9, .7], g: -2.6, sway: 0, c: ['#fff0a0', '#ffb84a', '#ff9040'], grow: .4, o: 1 },
  notes: { sh: 'note', s: [.09, .13], life: 2.4, v: [.18, .36, .1], g: 0, sway: .22, c: ['#e0794f', '#5f9fc4', '#8a68c8', '#4fa06a', '#e8a83c'], grow: 1.1, o: 1, spin: 0 },
  hearts: { sh: 'heart', s: [.06, .1], life: 1.9, v: [.2, .4, .1], g: 0, sway: .12, c: ['#f27a8a', '#f8a4b4'], grow: 1.1, o: 1 },
  scraps: { sh: 'card', s: [.012, .022], life: 1.7, v: [.42, .55, .4], g: -1.3, sway: .12, c: ['#fffdf4', '#f6ecd4', '#5cb2bc'], grow: 1, o: 1, spin: 260 },
  paper: { sh: 'card', s: [.07, .1], life: 2.6, v: [.6, .7, .4], g: -.75, sway: .3, c: ['#fffdf4', '#f6f0e0', '#fff6cc'], grow: 1, o: 1, spin: 220 },
  petals: { sh: 'card', s: [.03, .05], life: 4.5, v: [.3, -.32, .1], g: 0, sway: .35, c: ['#ffc4d6', '#ffe0ea', '#f8a8c0'], grow: 1, o: 1, spin: 120 },
  leaves: { sh: 'card', s: [.045, .07], life: 4.5, v: [.3, -.36, .1], g: 0, sway: .4, c: ['#f0a24a', '#e0744a', '#f6cc5c'], grow: 1, o: 1, spin: 120 },
  snow: { sh: 'ball', s: [.014, .03], life: 6.5, v: [.1, -.55, .05], g: 0, sway: .25, c: ['#ffffff', '#f0f6ff'], grow: 1, o: .95 },
  rain: { sh: 'streak', s: [.05, .08], life: .9, v: [0, -5.6, 0], g: 0, sway: 0, c: ['#b8dcf4', '#d4ecfa'], grow: 1, o: .65 },
  confetti: { sh: 'card', s: [.03, .05], life: 2.6, v: [.8, 1.2, .5], g: -1.3, sway: .2, c: ['#f27a6a', '#ffd85a', '#7ab4ec', '#82c086', '#f29eb6'], grow: 1, o: 1, spin: 300 },
  ring: { sh: 'ring', s: [.045, .05], life: 1.15, v: [0, .05, 0], g: 0, sway: 0, c: ['#ffffff', '#fff0b0'], grow: 5, o: .7, flat: true },
  chalk: { sh: 'puff', s: [.012, .026], life: 1.0, v: [.16, .05, .1], g: -.5, sway: .02, c: ['#ffffff', '#ffe9a0', '#ffc4b4'], grow: 1.4, o: .85 },
  feathers: { sh: 'leaf', s: [.035, .06], life: 2.2, v: [.35, .5, .2], g: -.65, sway: .3, c: ['#ee4a3e', '#ffd048', '#2f8fd8'], grow: 1, o: 1, spin: 90 },
  splash: { sh: 'ball', s: [.018, .045], life: .95, v: [.9, 1.7, .6], g: -4.4, sway: 0, c: ['#e8fbff', '#a8e0fa', '#ffffff'], grow: .8, o: .95 },
  spray: { sh: 'puff', s: [.05, .1], life: 1.4, v: [.25, 1.3, .2], g: -1.2, sway: .05, c: ['#ffffff', '#e4f6ff'], grow: 2.6, o: .55 },
  sand: { sh: 'ball', s: [.01, .022], life: .9, v: [.5, .55, .35], g: -2.4, sway: 0, c: ['#f4d9a0', '#e2bf84', '#fbe9c0'], grow: 1, o: 1 },
  motes: { sh: 'ball', s: [.006, .013], life: 6, v: [.05, .03, .05], g: 0, sway: .12, c: ['#e8fbff', '#fff8d8'], grow: 1, o: .7 },
  firefly: { sh: 'ball', s: [.014, .024], life: 3.6, v: [.14, .08, .1], g: 0, sway: .3, c: ['#f8ff9a', '#d8ff7a'], grow: .8, o: .95 },
  pollen: { sh: 'ball', s: [.008, .016], life: 2.6, v: [.18, .06, .12], g: -.08, sway: .1, c: ['#ffd84a', '#ffec9a'], grow: 1, o: 1 },
  zzz: { sh: 'zed', s: [.05, .09], life: 2.6, v: [.05, .22, .02], g: 0, sway: .14, c: ['#ffffff', '#cfe0ff'], grow: 1.5, o: .95, flat: true },
  light: { sh: 'ball', s: [.02, .035], life: 1.2, v: [.12, -.5, .1], g: 0, sway: .04, c: ['#fff2a8', '#ffe070'], grow: .7, o: .95 },
};
export function createEmitters(app, root, { pos }) {
  const dev = app.graphicsDevice, MAX = 160, pools = {};
  function shape(sh) {
    const P = [], I = [], poly = (pts) => { const b = P.length / 3; pts.forEach(([x, y]) => P.push(x, y, 0)); for (let i = 1; i < pts.length - 1; i++) I.push(b, b + i, b + i + 1); };
    const circ = (cx, cy, r, n = 12) => poly(Array.from({ length: n }, (_, i) => [cx + Math.cos(i / n * 6.2832) * r, cy + Math.sin(i / n * 6.2832) * r]));
    if (sh === 'star') { const c = P.length / 3; P.push(0, 0, 0); for (let i = 0; i < 10; i++) { const r = i % 2 ? .45 : 1, a = i / 10 * 6.2832 + Math.PI / 2; P.push(Math.cos(a) * r, Math.sin(a) * r, 0); } for (let i = 0; i < 10; i++) I.push(c, c + 1 + i, c + 1 + (i + 1) % 10); }
    else if (sh === 'note') { circ(-.35, -.6, .34); poly([[-.12, -.6], [.02, -.6], [.02, .8], [-.12, .8]]); poly([[.02, .8], [.6, .42], [.6, .12], [.02, .46]]); }
    else if (sh === 'ring') { for (let i = 0; i <= 28; i++) { const a = i / 28 * 6.2832; P.push(Math.cos(a), Math.sin(a), 0, Math.cos(a) * .92, Math.sin(a) * .92, 0); } for (let i = 0; i < 28; i++) { const b = i * 2; I.push(b, b + 2, b + 1, b + 1, b + 2, b + 3); } }
    else if (sh === 'leaf') poly([[-1, 0], [-.5, -.3], [.4, -.28], [1, 0], [.4, .28], [-.5, .3]]);
    else if (sh === 'zed') { poly([[-.6, .7], [-.6, .46], [.6, .46], [.6, .7]]); poly([[.6, .5], [.26, .5], [-.6, -.5], [-.26, -.5]]); poly([[-.6, -.46], [-.6, -.7], [.6, -.7], [.6, -.46]]); }
    else if (sh === 'heart') { circ(-.4, .25, .48); circ(.4, .25, .48); poly([[-.84, .08], [0, -.95], [.84, .08], [0, .4]]); }
    else if (sh === 'card') poly([[-1, -.7], [1, -.7], [1, .7], [-1, .7]]);
    else if (sh === 'streak') poly([[-.05, -1], [.05, -1], [.05, 1], [-.05, 1]]);
    else circ(0, 0, 1, 16);
    return pc.createMesh(dev, P, { normals: P.map((_, i) => (i % 3 === 2 ? 1 : 0)), indices: I });
  }
  const meshes = {};
  function pool(kind, colorI) {
    const id = kind + colorI, d = K[kind]; if (pools[id]) return pools[id];
    const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color().fromString(d.c[colorI]); m.cull = pc.CULLFACE_NONE; m.__unlit = true;
    if (d.o < 1) { m.opacity = d.o; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; } m.update();
    const vb = new pc.VertexBuffer(dev, pc.VertexFormat.getDefaultInstancingFormat(dev), MAX, { usage: pc.BUFFER_DYNAMIC });
    const mi = new pc.MeshInstance(meshes[d.sh] ||= shape(d.sh), m); mi.setInstancing(vb, false); mi.instancingCount = 0; mi.cull = false;
    const e = new pc.Entity('Fx_' + id); e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); root.addChild(e); e.enabled = false;
    return (pools[id] = { e, mi, vb, list: [], data: new Float32Array(MAX * 16) });
  }
  const loops = [], r = Math.random;
  function spawn(kind, at, area, tint, co = 1) {
    const d = K[kind], p = pool(kind, tint ?? Math.floor(r() * d.c.length)); if (p.list.length >= MAX) return;
    const a = area || [0.02, 0.02, 0.02];
    p.list.push({ x: at[0] + (r() - .5) * a[0] * 2, y: at[1] + (r() - .5) * a[1] * 2, z: at[2] + (r() - .5) * a[2] * 2, vx: (r() - .5) * 2 * d.v[0], vy: d.v[1] * (.7 + r() * .6), vz: (r() - .5) * 2 * d.v[2], t: 0, life: d.life * (.75 + r() * .5), s: (d.s[0] + r() * (d.s[1] - d.s[0])) * co, ph: r() * 6.28, rz: d.flat ? 0 : d.spin ? r() * 360 : (r() - .5) * 24, rx: d.spin ? r() * 360 : 0, d });
  }
  const M = new pc.Mat4(), Q = new pc.Quat(), V = new pc.Vec3(), S = new pc.Vec3();
  return {
    kinds: Object.keys(K),
    // burst: emit(kind, place, {n, co: size factor}); loop: {loop:true, rate:per second, area:[hx,hy,hz], ms}
    emit(kind, at, o = {}) {
      if (!K[kind]) { console.warn('unknown emitter', kind); return; }
      if (o.loop || o.ms) { const id = o.id || kind + JSON.stringify(at); if (loops.some((l) => l.id === id)) return; loops.push({ id, kind, at, area: o.area, rate: o.rate || 8, acc: 0, left: o.loop ? Infinity : o.ms / 1000, zone: o.zone, color: o.color, co: o.co }); }
      else { const p = pos(at); if (p) for (let i = 0; i < (o.n || 12); i++) spawn(kind, p, o.area, o.color, o.co); }
    },
    stop(id) { for (let i = loops.length - 1; i >= 0; i--) if (!id || loops[i].id === id || loops[i].kind === id) loops.splice(i, 1); },
    clear(zone) { for (let i = loops.length - 1; i >= 0; i--) if (!zone || !loops[i].zone || loops[i].zone === zone) loops.splice(i, 1); if (!zone) for (const p of Object.values(pools)) p.list.length = 0; },
    update(t, dt) {
      for (let i = loops.length - 1; i >= 0; i--) { const l = loops[i]; l.left -= dt; if (l.left <= 0) { loops.splice(i, 1); continue; } l.acc += dt * l.rate; const p = pos(l.at); while (l.acc >= 1) { l.acc -= 1; if (p) spawn(l.kind, p, l.area, l.color, l.co); } }
      for (const p of Object.values(pools)) {
        let n = 0; for (const q of p.list) { q.t += dt; if (q.t < q.life) p.list[n++] = q; } p.list.length = n; p.e.enabled = n > 0; p.mi.instancingCount = n; if (!n) continue;
        p.list.forEach((q, i) => { const d = q.d, k = q.t / q.life; q.vy += d.g * dt; q.x += q.vx * dt; q.y += q.vy * dt; q.z += q.vz * dt; const fade = Math.min(1, k * 6) * Math.min(1, (1 - k) * 3.2), s = q.s * (1 + (d.grow - 1) * k) * fade; Q.setFromEulerAngles(q.rx + (d.spin || 0) * q.t, 0, q.rz + (d.spin || 0) * .6 * q.t); M.setTRS(V.set(q.x + Math.sin(q.ph + q.t * 2.2) * d.sway, q.y, q.z), Q, S.set(s, s, s)); p.data.set(M.data, i * 16); });
        new Float32Array(p.vb.lock()).set(p.data.subarray(0, n * 16)); p.vb.unlock();
      }
    },
  };
}
