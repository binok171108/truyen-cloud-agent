// Sky dome, clouds, stars, moon — built from vertex colours, blended between moods (no pictures, no extra lights).
// A mood = everything about the light of a moment. Scenes name one in `light`; script.moods can override single values.
export const MOODS = {
  day: { tint: [1, 1, 1], sun: '#fff4dc', k: 1.12, dir: [-5, 6.8, 9], ambient: [0.10, 0.14, 0.19], clear: [0.46, 0.79, 0.92], exposure: 0.95, fog: '#cdeaea', glow: 0, sky: ['#3f9edb', '#62b6e6', '#8bcfec', '#c6e8f0', '#eef7ec'], cloud: ['#ffffff', '#bad5e9', 0.95], stars: 0, orb: 0 },
  morning: { tint: [1, 0.99, 0.96], sun: '#ffeccb', k: 1.12, dir: [5.5, 6.4, 9], ambient: [0.11, 0.13, 0.17], clear: [0.5, 0.79, 0.92], exposure: 0.96, fog: '#dcecE4', glow: 0, sky: ['#4aa4de', '#72bfe8', '#a2d8ec', '#e0eede', '#fff2d2'], cloud: ['#fffdf6', '#c6d8ea', 0.95], stars: 0, orb: 0 },
  golden: { tint: [1.0, 0.985, 0.96], sun: '#ffeac4', k: 1.14, dir: [-7, 5.2, 8.4], ambient: [0.12, 0.13, 0.19], clear: [0.6, 0.77, 0.88], exposure: 0.95, fog: '#f2e2cc', glow: 0.55, sky: ['#4498da', '#66b4e6', '#98cfe8', '#e4dfc8', '#ffdca8'], cloud: ['#fff6e4', '#e2bcb4', 0.95], stars: 0, orb: 0 },
  dusk: { tint: [0.93, 0.87, 0.98], sun: '#ffd8c0', k: 1.05, dir: [-5, 5.8, 9], ambient: [0.18, 0.16, 0.23], clear: [0.6, 0.62, 0.9], exposure: 1.0, fog: '#d8cce4', glow: 1, sky: ['#5a7cc8', '#7c94d6', '#a8acdc', '#eebfcc', '#ffc9a4'], cloud: ['#ffe4dc', '#b09cc8', 0.95], stars: 0.35, orb: 0 },
  night: { tint: [0.64, 0.72, 1.0], sun: '#c8d4ff', k: 0.98, dir: [-4, 7.4, 8.6], ambient: [0.17, 0.19, 0.31], clear: [0.36, 0.42, 0.72], exposure: 1.02, fog: '#8c9ccc', glow: 0.95, sky: ['#2c4690', '#3c5cac', '#5676c2', '#8094d2', '#a4b0de'], cloud: ['#aebce6', '#5a70b0', 0.6], stars: 1, orb: 1 },
  dawn: { tint: [1.0, 0.92, 1.0], sun: '#ffdcc4', k: 1.06, dir: [7, 4.8, 8], ambient: [0.16, 0.14, 0.18], clear: [0.7, 0.76, 0.92], exposure: 0.97, fog: '#f0dce0', glow: 0.25, sky: ['#5c9cd8', '#8cb8e2', '#bccbe6', '#f8cfcc', '#ffe0bc'], cloud: ['#fff0ea', '#d4b4cc', 0.95], stars: 0.12, orb: 0 },
  cloudy: { tint: [0.94, 0.97, 1.0], sun: '#f2f4f6', k: 1.02, dir: [-4, 7.4, 9], ambient: [0.16, 0.19, 0.24], clear: [0.54, 0.76, 0.9], exposure: 0.95, fog: '#ccdde6', glow: 0.35, sky: ['#5aa4d4', '#7cb8de', '#a2cde4', '#cbe0ea', '#e6eef0'], cloud: ['#f4f7fa', '#9cb4cc', 1], stars: 0, orb: 0 },
  // under water: the `sky` is the light that falls through the surface; fog closes early (fs, fe = where it starts and ends)
  bien: { tint: [0.90, 0.98, 1.0], sun: '#f0fcff', k: 1.06, dir: [-4, 8, 7.5], ambient: [0.12, 0.19, 0.26], clear: [0.32, 0.72, 0.84], exposure: 0.98, fog: '#62bcd6', fs: 8, fe: 44, glow: 0.4, rays: 0.55, sky: ['#d4f8f2', '#a0e6ec', '#74cfe2', '#5cbcd8', '#56b4d2'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
  bienchieu: { tint: [0.95, 0.93, 0.98], sun: '#ffe6cc', k: 1.04, dir: [-6, 6.4, 7.5], ambient: [0.16, 0.18, 0.26], clear: [0.42, 0.62, 0.80], exposure: 0.98, fog: '#7aa6cc', fs: 8, fe: 42, glow: 0.6, rays: 0.5, sky: ['#ffe9cc', '#e6cfd4', '#a8b8d8', '#82a8d0', '#78a2ca'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
  biensau: { tint: [0.68, 0.82, 1.0], sun: '#cfe6ff', k: 1.0, dir: [-3, 8.4, 7], ambient: [0.14, 0.20, 0.33], clear: [0.16, 0.40, 0.66], exposure: 1.02, fog: '#3a7cb4', fs: 6, fe: 36, glow: 0.9, rays: 0.42, sky: ['#8ed0ea', '#5aa8d6', '#4488c0', '#3a7cb4', '#3676ae'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
  biendem: { tint: [0.60, 0.72, 1.0], sun: '#c4d4ff', k: 0.98, dir: [-3, 8.4, 7], ambient: [0.16, 0.20, 0.34], clear: [0.14, 0.28, 0.54], exposure: 1.02, fog: '#32589c', fs: 6, fe: 34, glow: 1, rays: 0.25, sky: ['#7ea4e0', '#4a74bc', '#3a62a8', '#32589c', '#2e5296'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
  rung: { tint: [0.94, 1.0, 0.95], sun: '#fff6d0', k: 1.08, dir: [-3.5, 8, 7.5], ambient: [0.11, 0.17, 0.18], clear: [0.5, 0.8, 0.78], exposure: 0.96, fog: '#bfe6d4', fs: 16, fe: 62, glow: 0.2, rays: 0.32, sky: ['#5cb8d0', '#84cfd4', '#ace0d4', '#d0eed8', '#e8f6dc'], cloud: ['#ffffff', '#c4e0e0', 0.9], stars: 0, orb: 0 },
  nang: { tint: [1, 0.985, 0.94], sun: '#fff0c8', k: 1.16, dir: [-6, 6.6, 8.4], ambient: [0.11, 0.13, 0.18], clear: [0.5, 0.78, 0.92], exposure: 0.96, fog: '#f6e6c0', fs: 26, fe: 84, glow: 0, sky: ['#3c9cdc', '#62b8e8', '#94d2ea', '#e4e8d0', '#fff0c4'], cloud: ['#fffdf4', '#d8d4dc', 0.95], stars: 0, orb: 0 },
  bang: { tint: [0.97, 0.99, 1.0], sun: '#fff2e0', k: 1.06, dir: [6, 5.4, 8.4], ambient: [0.15, 0.18, 0.25], clear: [0.6, 0.8, 0.93], exposure: 0.92, fog: '#dcebf6', fs: 24, fe: 78, glow: 0.2, sky: ['#4c98d6', '#76b6e4', '#a8d2ee', '#d8e8f2', '#fbeee0'], cloud: ['#ffffff', '#bcd0e8', 0.9], stars: 0, orb: 0 },
};
const rgb = (h) => { const c = new pc.Color().fromString(h); return [c.r, c.g, c.b]; };
const mix = (a, b, e) => a + (b - a) * e, mixA = (a, b, e) => a.map((v, i) => mix(v, b[i], e));

export function createSky(app, root, J) {
  const dev = app.graphicsDevice, sky = new pc.Entity('Sky'); root.addChild(sky);
  const unlit = (o = {}) => { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(1, 1, 1); Object.assign(m, o); m.__unlit = true; m.update(); return m; };
  const put = (name, mesh, mat, order) => { const mi = new pc.MeshInstance(mesh, mat); mi.cull = false; const e = new pc.Entity(name); e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); sky.addChild(e); return e; };
  const texOf = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new pc.Texture(dev, { width: w, height: h, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true }); t.setSource(c); return t; };

  // dome: rows of vertices whose colours are rewritten when the mood changes
  const R = 230, rows = 14, cols = 28, pos = [], idx = [], el = [];
  for (let j = 0; j <= rows; j++) for (let i = 0; i <= cols; i++) { const e = -0.12 + (j / rows) ** 1.4 * 1.62, a = i / cols * Math.PI * 2; pos.push(Math.cos(a) * Math.cos(e) * R, Math.sin(e) * R, Math.sin(a) * Math.cos(e) * R); el.push(e); }
  for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { const a = j * (cols + 1) + i, b = a + cols + 1; idx.push(a, b, a + 1, a + 1, b, b + 1); }
  const dome = new pc.Mesh(dev), col = new Float32Array(el.length * 4).fill(1); dome.clear(true, false); dome.setPositions(pos); dome.setColors(col); dome.setIndices(idx); dome.update();
  const domeEnt = put('SkyDome', dome, unlit({ emissiveVertexColor: true, cull: pc.CULLFACE_NONE, depthWrite: true }));
  const STOPS = [1.2, 0.62, 0.3, 0.1, -0.02];           // elevation (rad) of the five sky colours, zenith → horizon
  function paintDome(c5) {
    for (let v = 0; v < el.length; v++) {
      let k = 0; while (k < 3 && el[v] < STOPS[k + 1]) k++;
      const t = Math.max(0, Math.min(1, (STOPS[k] - el[v]) / (STOPS[k] - STOPS[k + 1]))), s = t * t * (3 - 2 * t), c = mixA(c5[k], c5[k + 1], s);
      col[v * 4] = c[0] ** 2.2; col[v * 4 + 1] = c[1] ** 2.2; col[v * 4 + 2] = c[2] ** 2.2;
    }
    dome.setColors(col); dome.update();
  }
  // painted cloud puffs on soft cards far behind the hills
  let sd = (J.zones ? Object.keys(J.zones).length : 3) * 97 + (J.name || '').charCodeAt(3) * 7 + (J.name || '').charCodeAt(4 % (J.name || 'xxxxx').length) * 31;
  const rand = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  const puff = (g, x, y, r, a, hex) => { const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, hex + 'ff'); gr.addColorStop(0.62, hex + 'e0'); gr.addColorStop(0.86, hex + '50'); gr.addColorStop(1, hex + '00'); g.globalAlpha = a; g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  const cloudTex = texOf(1024, 512, (g) => {     // 2×2 atlas; R = light amount, alpha = shape
    for (let k = 0; k < 4; k++) {
      const ox = (k % 2) * 512, oy = Math.floor(k / 2) * 256, blobs = []; const n = 7 + k * 2;
      for (let i = 0; i < n; i++) { const t = i / (n - 1), r = 26 + 44 * Math.sin(Math.PI * (0.12 + t * 0.76)) * (0.7 + rand() * 0.5); blobs.push([ox + 70 + t * 372, oy + 186 - r * 0.72 - rand() * 14, r]); }
      g.save(); g.beginPath(); g.rect(ox, oy, 512, 256); g.clip();
      for (const [x, y, r] of blobs) puff(g, x, y, r * 1.06, 1, '#bcc2d2'); for (let x = 60; x < 450; x += 26) puff(g, ox + x, oy + 188, 24, 1, '#bcc2d2');
      for (const [x, y, r] of blobs) { puff(g, x - r * 0.1, y - r * 0.18, r * 0.86, 0.95, '#e4e8f0'); puff(g, x - r * 0.2, y - r * 0.34, r * 0.56, 0.9, '#ffffff'); }
      g.restore();
    }
  });
  const cm = unlit({ emissiveMap: cloudTex, opacityMap: cloudTex, opacityMapChannel: 'a', blendType: pc.BLEND_NORMAL, depthWrite: false, cull: pc.CULLFACE_NONE, emissiveVertexColor: false });
  const cp = [], cu = [], ci = [], xs = Object.values(J.zones), mid = (Math.min(...xs) + Math.max(...xs)) / 2, span = Math.max(...xs) - Math.min(...xs) + 190;
  const N = Math.round(span / 15);
  for (let i = 0; i < N; i++) { const far = i % 2, z = far ? -170 : -128, x = mid - span / 2 + span * (i + 0.5) / N + (rand() - 0.5) * 9, w = 18 + rand() * 20, h = w * 0.42, y = (far ? 27 : 33) + rand() * 26, k = Math.floor(rand() * 4), b = cp.length / 3, fl = rand() < 0.5, u0 = (k % 2) * 0.5, v0 = k < 2 ? 0.5 : 0; cp.push(x - w, y, z, x + w, y, z, x + w, y + h * 2, z, x - w, y + h * 2, z); const a = fl ? u0 + 0.5 : u0, c = fl ? u0 : u0 + 0.5; cu.push(a, v0, c, v0, c, v0 + 0.5, a, v0 + 0.5); ci.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const clouds = put('Clouds', pc.createMesh(dev, cp, { uvs: cu, indices: ci }), cm);
  // stars + moon, faded in by mood
  const sm = unlit({ blendType: pc.BLEND_NORMAL, depthWrite: false, cull: pc.CULLFACE_NONE }), sp = [], si = [];
  for (let i = 0; i < 220; i++) { const x = mid - span / 2 + rand() * span, y = 24 + rand() * 84, s = 0.16 + rand() ** 3 * 0.42, b = sp.length / 3; sp.push(x - s, y, -200, x, y - s, -200, x + s, y, -200, x, y + s, -200); si.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const stars = put('Stars', pc.createMesh(dev, sp, { indices: si }), sm);
  const moonTex = texOf(256, 256, (g) => { const h = g.createRadialGradient(128, 128, 40, 128, 128, 128); h.addColorStop(0, 'rgba(255,250,224,.55)'); h.addColorStop(1, 'rgba(255,250,224,0)'); g.fillStyle = h; g.fillRect(0, 0, 256, 256); g.fillStyle = '#fff8e0'; g.beginPath(); g.arc(128, 128, 54, 0, 7); g.fill(); g.fillStyle = 'rgba(214,206,196,.55)'; for (const [x, y, r] of [[112, 112, 13], [146, 132, 17], [120, 154, 9], [150, 100, 7]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } });
  const mm = unlit({ emissiveMap: moonTex, opacityMap: moonTex, opacityMapChannel: 'a', blendType: pc.BLEND_NORMAL, depthWrite: false, cull: pc.CULLFACE_NONE });
  const moon = put('Moon', pc.createMesh(dev, [-9, -9, 0, 9, -9, 0, 9, 9, 0, -9, 9, 0], { uvs: [0, 0, 1, 0, 1, 1, 0, 1], indices: [0, 1, 2, 0, 2, 3] }), mm); moon.setLocalPosition(mid + 17, 47, -186);
  // shafts of light: slanted soft cards that travel with the camera, only in moods that have `rays`
  const rayTex = texOf(64, 256, (g) => { const a = g.createLinearGradient(0, 0, 64, 0); a.addColorStop(0, 'rgba(255,255,255,0)'); a.addColorStop(.35, 'rgba(255,255,255,.8)'); a.addColorStop(.6, 'rgba(255,255,255,.55)'); a.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = a; g.fillRect(0, 0, 64, 256); g.globalCompositeOperation = 'destination-in'; const b = g.createLinearGradient(0, 0, 0, 256); b.addColorStop(0, 'rgba(0,0,0,.9)'); b.addColorStop(.5, 'rgba(0,0,0,.45)'); b.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = b; g.fillRect(0, 0, 64, 256); });
  const ry = unlit({ emissive: new pc.Color(0.93, 1, 0.94), opacityMap: rayTex, opacityMapChannel: 'a', blendType: pc.BLEND_NORMAL, depthWrite: false, cull: pc.CULLFACE_NONE, opacity: 0 }), rp = [], ru = [], ri = [];
  for (let i = 0; i < 9; i++) { const x = (i - 4) * 2.7 + rand() * 1.6, w = .5 + rand() * 1.1, z = -4.4 - (i % 3) * 3.2, b = rp.length / 3, lean = 2.4; rp.push(x - w, -.2, z, x + w, -.2, z, x + w * .55 + lean, 8.5, z, x - w * .55 + lean, 8.5, z); ru.push(0, 0, 1, 0, 1, 1, 0, 1); ri.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const rays = put('LightShafts', pc.createMesh(dev, rp, { uvs: ru, indices: ri }), ry); let rayK = 0;
  let camX = mid;
  return {
    set(A, B, e) {
      paintDome(A.sky.map((h, i) => mixA(rgb(h), rgb(B.sky[i]), e)));
      const lit = mixA(rgb(A.cloud[0]), rgb(B.cloud[0]), e); cm.emissive = new pc.Color(lit[0], lit[1], lit[2]); cm.opacity = mix(A.cloud[2], B.cloud[2], e); cm.update();
      const s = mix(A.stars, B.stars, e), o = mix(A.orb, B.orb, e); stars.enabled = s > 0.02; sm.opacity = s; sm.update(); moon.enabled = o > 0.02; mm.opacity = o; mm.update();
      rayK = mix(A.rays || 0, B.rays || 0, e); rays.enabled = rayK > .01; clouds.enabled = cm.opacity > .02;
    },
    update(t) { if (rays.enabled) { rays.setLocalPosition(camX + Math.sin(t * .13) * .5, 0, 0); ry.opacity = rayK * (.5 + .12 * Math.sin(t * .7)); ry.update(); } const c = app.root.findByName('MainCamera'); if (c) camX = c.getPosition().x; domeEnt.setLocalPosition(camX, 0, 0); clouds.setLocalPosition((camX - mid) * 0.55 + Math.sin(t * 0.012) * 6, 0, 0); stars.setLocalPosition((camX - mid) * 0.8, 0, 0); moon.setLocalPosition(mid + 17 + (camX - mid) * 0.9, 47, -186); },
  };
}
