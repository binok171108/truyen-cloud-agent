// WebGPU watch for every chapter. Replaces the old installGpuWatchdog, whose 6-second timer started while the models were
// still downloading: on a phone network it reported "no frame drawn in 6 s (0)" with nothing wrong, and reloaded the story.
//
// The story leaves WebGPU only when something is really broken, and only after the story has started:
//   • the picture is one flat colour twice in a row (read back from the GPU, so a slow phone or a slow network can't fake it)
//   • no frame at all for 15 s of visible time after the app has started
//   • the GPU device is lost and the engine can't bring the picture back, or it is lost 3 times in a minute
// A GPU error by itself is only written down (window.__gpu): the picture check decides whether it matters.
// The switch is the address (?gpu=webgl), so it needs no storage. ?gpu=webgpu means "never switch" (test page).
const KEY = 'thamtu-gpu2';
const strict = /[?&]gpu=webgpu\b/.test(location.search);

export function installGpuWatchdog(app) {
  const dev = app.graphicsDevice;
  const G = (window.__gpu ||= {});
  Object.assign(G, { type: dev.isWebGPU ? 'WebGPU' : 'WebGL2', frames: 0, visible: 0, errors: [], errorCount: 0, lost: [], blank: 0, checks: 0, left: null });
  app.on('frameend', () => { G.frames++; });
  if (!dev.isWebGPU) return G;

  // The kit shell hides the loader before the GPU has built its shaders, which can leave an empty screen for seconds the first time a phone
  // opens a chapter. Keep the poster up until the first frame is really finished (25 s at most).
  const loader = document.getElementById('loader');
  if (loader) {
    if (!document.getElementById('gpu-wait-css')) {
      const css = document.createElement('style'); css.id = 'gpu-wait-css';
      css.textContent = '#loader.gpu-wait{opacity:1!important;visibility:visible!important;pointer-events:auto!important}'; document.head.appendChild(css);
    }
    loader.classList.add('gpu-wait');
    const show = () => { if (loader.classList.contains('gpu-wait')) { loader.classList.remove('gpu-wait'); G.firstPicture = Math.round(performance.now()); } };
    app.once('frameend', () => {
      G.firstFrame = Math.round(performance.now()); setTimeout(show, 12000);
      app.once('frameend', () => { const q = dev.wgpu?.queue; q?.onSubmittedWorkDone ? q.onSubmittedWorkDone().then(show, show) : show(); });
    });
  }

  let leaving = false;
  function leave(why) {
    if (leaving) return;
    leaving = true; G.left = why;
    console.warn('WEBGPU_GIVEN_UP', why, G.errors);
    if (strict) return;
    try { sessionStorage.setItem(KEY, 'webgl'); } catch (e) { /* storage blocked: the address is enough */ }
    const u = new URL(location.href); u.searchParams.set('gpu', 'webgl'); location.replace(u.href);
  }

  // errors are kept for the report, never acted on directly
  const note = (m) => { G.errorCount++; if (G.errors.length < 12 && !G.errors.includes(m)) G.errors.push(m); };
  let lostAt = 0;
  function listen() {
    const gpu = dev.wgpu;
    if (!gpu || gpu.__watched) return;
    gpu.__watched = true;
    if (typeof gpu.createShaderModule === 'function') {
      const origCreateShaderModule = gpu.createShaderModule.bind(gpu);
      const smCache = new Map();
      G.smTotal = G.smTotal || 0;
      G.smUnique = G.smUnique || 0;
      gpu.createShaderModule = (desc) => {
        G.smTotal++;
        const code = desc?.code;
        if (typeof code === 'string') {
          const hit = smCache.get(code);
          if (hit) return hit;
          const mod = origCreateShaderModule(desc);
          smCache.set(code, mod);
          G.smUnique = smCache.size;
          return mod;
        }
        return origCreateShaderModule(desc);
      };
    }
    gpu.addEventListener?.('uncapturederror', (e) => note(`${e?.error?.constructor?.name || 'GPUError'}: ${e?.error?.message || ''}`.slice(0, 400)));
    gpu.lost?.then?.((info) => {
      if (info?.reason === 'destroyed') return;          // closed by the engine itself
      G.lost.push({ t: Math.round(performance.now()), hidden: document.hidden, why: info?.message || info?.reason || '' });
      lostAt = G.visible; nextLook = G.visible + 3;        // the engine makes a new device; look at the picture again after that
      const now = performance.now();
      if (G.lost.filter((l) => !l.hidden && now - l.t < 60000).length >= 3) leave('device lost 3 times');
    });
  }
  listen();
  app.graphicsDevice.on?.('devicerestored', () => { listen(); });

  // is there a picture? four thin rows of the finished frame, copied on the GPU
  let busy = false, flatInRow = 0, nextLook = 2;
  function look() {
    const gpu = dev.wgpu, tex = dev.gpuContext?.getCurrentTexture?.();
    if (!gpu || !tex || busy || !/8unorm/.test(tex.format)) return;
    busy = true;
    const w = tex.width, h = tex.height, bpr = Math.ceil(w * 4 / 256) * 256, rows = [0.12, 0.35, 0.55, 0.75].map((f) => Math.floor(h * f));
    gpu.pushErrorScope('validation');
    const buf = gpu.createBuffer({ label: 'gpu-watch', size: bpr * rows.length, usage: 1 | 8 });          // MAP_READ | COPY_DST
    const enc = gpu.createCommandEncoder();
    rows.forEach((y, i) => enc.copyTextureToBuffer({ texture: tex, origin: { x: 0, y } }, { buffer: buf, offset: i * bpr, bytesPerRow: bpr }, { width: w, height: 1 }));
    gpu.queue.submit([enc.finish()]);
    const bad = gpu.popErrorScope();
    buf.mapAsync(1).then(async () => {
      if (await bad) throw new Error('copy refused');
      const d = new Uint8Array(buf.getMappedRange()), lo = [255, 255, 255], hi = [0, 0, 0];
      for (let r = 0; r < rows.length; r++) for (let x = 0; x < w; x += 3) for (let c = 0; c < 3; c++) { const v = d[r * bpr + x * 4 + c]; if (v < lo[c]) lo[c] = v; if (v > hi[c]) hi[c] = v; }
      buf.unmap(); buf.destroy();
      G.checks++; G.range = hi.map((v, i) => v - lo[i]);
      const flat = Math.max(...G.range) < 6;
      G.blank = flatInRow = flat ? flatInRow + 1 : 0;
      nextLook = G.visible + (flat ? 2 : 20);
      if (flatInRow >= 2) leave(`flat picture${G.errors[0] ? ': ' + G.errors[0] : ''}`);
    }).catch(() => { nextLook = G.visible + 20; }).finally(() => { busy = false; });   // can't look = no verdict
  }

  G.look = () => { nextLook = 0; };      // ask for a check at the next frame (test page)

  // everything below counts only time in which the page is on screen and the app is running
  let started = false, last = 0, frames0 = 0, still = 0;
  const begin = () => { started = true; last = performance.now(); frames0 = G.frames; };
  app.once('start', begin);
  app.on('frameend', () => {
    if (!started || leaving || !window.__story) return;
    if (G.visible >= nextLook && G.frames > 12) look();          // 2 s in, then every 20 s
  });
  const timer = setInterval(() => {
    if (leaving) { clearInterval(timer); return; }
    if (!started) return;
    const now = performance.now(), dt = Math.min(2, (now - last) / 1000);
    last = now;
    if (document.hidden || dev.contextLost && G.visible - lostAt < 10) { if (!document.hidden) G.visible += dt; return; }
    G.visible += dt;
    still = G.frames > frames0 ? 0 : still + dt;
    frames0 = G.frames;
    if (still > 15) leave(`no frame for 15 s (${G.frames} drawn)`);
  }, 500);
  return G;
}
