// Bespoke A Day Out Canvas Textures for Foreground Zone 1/2/3 Set Pieces (runtime only, 0 KB GLB!)
// Warm honey-maple planks, terracotta garden soil, illustrated soil-strata cross-section, golden wicker, pastel iron.

function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function makeCanvasTexture(app, canvas, { clamp = false, flipY = false } = {}) {
  const tex = new pc.Texture(app.graphicsDevice, {
    width: canvas.width,
    height: canvas.height,
    format: pc.PIXELFORMAT_RGBA8,
    mipmaps: true,
    minFilter: pc.FILTER_LINEAR_MIPMAP_LINEAR,
    magFilter: pc.FILTER_LINEAR,
    addressU: clamp ? pc.ADDRESS_CLAMP_TO_EDGE : pc.ADDRESS_REPEAT,
    addressV: clamp ? pc.ADDRESS_CLAMP_TO_EDGE : pc.ADDRESS_REPEAT,
    flipY,
  });
  tex.setSource(canvas);
  tex.anisotropy = 8;
  return tex;
}

function buildPlankTexture(app) {
  const S = 256;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const ctx = c.getContext('2d');
  const rand = mulberry32(10841);

  ctx.fillStyle = '#e6b880';
  ctx.fillRect(0, 0, S, S);

  const nPlanks = 4;
  const ph = S / nPlanks;
  for (let p = 0; p < nPlanks; p++) {
    const y0 = p * ph;
    // Slight warm variation per plank
    ctx.fillStyle = p % 2 === 0 ? '#e6b880' : '#dfb078';
    ctx.fillRect(0, y0, S, ph);

    // Subtle flowing wood-grain ribbons (seamlessly wrapped horizontally)
    for (let g = 0; g < 6; g++) {
      const gy = y0 + 9 + g * 8.5 + (rand() - 0.5) * 3;
      const amp = 1.6 + rand() * 1.8;
      const freq = 1 + Math.floor(rand() * 2);
      const phase = rand() * Math.PI * 2;
      ctx.strokeStyle = g % 2 === 0 ? 'rgba(213, 161, 106, 0.55)' : 'rgba(240, 201, 146, 0.52)';
      ctx.lineWidth = 2.0 + rand() * 1.4;
      ctx.beginPath();
      for (let x = 0; x <= S; x += 8) {
        const y = gy + Math.sin((x / S) * Math.PI * 2 * freq + phase) * amp;
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }

    // Soft small wood knot on selected planks
    if (p === 1 || p === 3) {
      const kx = p === 1 ? 74 : 186;
      const ky = y0 + ph * (0.48 + (rand() - 0.5) * 0.16);
      ctx.fillStyle = 'rgba(188, 134, 92, 0.34)';
      ctx.beginPath();
      ctx.ellipse(kx, ky, 10, 4.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = 'rgba(213, 161, 106, 0.45)';
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      ctx.ellipse(kx, ky, 15, 6.8, 0, 0, Math.PI * 2);
      ctx.stroke();
    }

    // Upper warm bevel highlight + clean plank seam groove
    ctx.fillStyle = '#f7d8a8';
    ctx.fillRect(0, y0 + 2.5, S, 3.5);
    ctx.fillStyle = '#bc865c';
    ctx.fillRect(0, y0, S, 3);
    ctx.fillStyle = 'rgba(188, 134, 92, 0.25)';
    ctx.fillRect(0, y0 + ph - 3, S, 3);
  }
  return makeCanvasTexture(app, c, { clamp: false, flipY: false });
}

function buildGardenSoilTexture(app) {
  const S = 256;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const ctx = c.getContext('2d');
  const rand = mulberry32(20419);

  ctx.fillStyle = '#b87c54';
  ctx.fillRect(0, 0, S, S);

  // Soft painterly tilled furrow waves (seamlessly tiled)
  for (let row = 0; row < 6; row++) {
    const ry = (row + 0.5) * (S / 6);
    ctx.strokeStyle = 'rgba(158, 101, 70, 0.52)';
    ctx.lineWidth = 11;
    ctx.beginPath();
    for (let x = 0; x <= S; x += 8) {
      const y = ry + Math.sin((x / S) * Math.PI * 2 + row * 1.1) * 4.5;
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();

    ctx.strokeStyle = 'rgba(204, 146, 104, 0.48)';
    ctx.lineWidth = 7;
    ctx.beginPath();
    for (let x = 0; x <= S; x += 8) {
      const y = ry - 8 + Math.sin((x / S) * Math.PI * 2 + row * 1.1) * 4.5;
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }

  // Scattered soft cocoa crumbs
  for (let i = 0; i < 150; i++) {
    const x = rand() * S, y = rand() * S;
    const rx = 2.0 + rand() * 4.8;
    const ry = 1.6 + rand() * 3.2;
    ctx.fillStyle = i % 3 === 0 ? 'rgba(204, 146, 104, 0.60)' : 'rgba(158, 101, 70, 0.55)';
    for (const ox of [-S, 0, S]) {
      for (const oy of [-S, 0, S]) {
        if (x + ox < -10 || x + ox > S + 10 || y + oy < -10 || y + oy > S + 10) continue;
        ctx.beginPath();
        ctx.ellipse(x + ox, y + oy, rx, ry, rand() * Math.PI, 0, Math.PI * 2);
        ctx.fill();
      }
    }
  }

  // Tiny warm cream-oatmeal pebbles
  for (let i = 0; i < 26; i++) {
    const x = rand() * S, y = rand() * S;
    const r = 1.8 + rand() * 2.8;
    ctx.fillStyle = '#e4d2ba';
    ctx.beginPath();
    ctx.ellipse(x, y, r * 1.2, r * 0.85, rand() * Math.PI, 0, Math.PI * 2);
    ctx.fill();
  }

  return makeCanvasTexture(app, c, { clamp: false, flipY: false });
}

function buildCutawayStrataTexture(app) {
  // 512x512 illustrated soil cross-section: flipY=false maps canvas y=0 -> UV v=0 (TOP y=1.40)!
  const S = 512;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const ctx = c.getContext('2d');
  const rand = mulberry32(31907);

  const waveY = (base, amp, freq, phase) => (x) =>
    base + Math.sin((x / S) * Math.PI * 2 * freq + phase) * amp + Math.cos((x / S) * Math.PI * 2 * (freq + 1) + phase * 1.7) * (amp * 0.45);

  const fillBandBelow = (topFn, gradTop, gradBot, y0, y1) => {
    const g = ctx.createLinearGradient(0, y0, 0, y1);
    g.addColorStop(0.0, gradTop);
    g.addColorStop(1.0, gradBot);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(0, S);
    for (let x = 0; x <= S; x += 6) ctx.lineTo(x, topFn(x));
    ctx.lineTo(S, S);
    ctx.closePath();
    ctx.fill();
  };

  // Layer 4 (deep clay 75-100%)
  ctx.fillStyle = '#aa7258';
  ctx.fillRect(0, 0, S, S);

  // Layer 2 (terracotta topsoil 13-44%) & Layer 3 (honey-ochre loam 44-75%) & Layer 4 (clay)
  const wTop = waveY(66, 6.5, 2, 0.4);
  const wMid = waveY(226, 10.0, 2, 1.8);
  const wDeep = waveY(384, 9.5, 2, 3.1);

  // Fill topsoil (warm terracotta-chocolate)
  fillBandBelow(wTop, '#b47750', '#a26846', 58, 240);
  // Fill middle loam (warm sunlit honey-ochre)
  fillBandBelow(wMid, '#d8a472', '#c89464', 214, 400);
  // Fill deep clay (warm cinnamon-clay)
  fillBandBelow(wDeep, '#aa7258', '#96624e', 372, S);

  // Soft painterly highlight line along each wavy strata border
  const drawRim = (fn, col, w) => {
    ctx.strokeStyle = col;
    ctx.lineWidth = w;
    ctx.beginPath();
    for (let x = 0; x <= S; x += 6) {
      const y = fn(x);
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  };
  drawRim(wMid, 'rgba(242, 200, 152, 0.42)', 5);
  drawRim(wDeep, 'rgba(202, 146, 114, 0.34)', 4);

  // Painterly soil dots & smooth rounded pebbles per stratum
  const scatterPebbles = (count, yMin, yMax, rMin, rMax, colors) => {
    for (let i = 0; i < count; i++) {
      const x = 14 + rand() * (S - 28);
      const y = yMin + rand() * (yMax - yMin);
      const rx = rMin + rand() * (rMax - rMin);
      const ry = rx * (0.62 + rand() * 0.25);
      ctx.fillStyle = colors[Math.floor(rand() * colors.length)];
      ctx.beginPath();
      ctx.ellipse(x, y, rx, ry, (rand() - 0.5) * 0.6, 0, Math.PI * 2);
      ctx.fill();
      if (rx >= 6.5) {
        ctx.fillStyle = 'rgba(255, 248, 236, 0.32)';
        ctx.beginPath();
        ctx.ellipse(x - rx * 0.22, y - ry * 0.24, rx * 0.42, ry * 0.32, 0, 0, Math.PI * 2);
        ctx.fill();
      }
    }
  };

  scatterPebbles(70, 82, 212, 2.2, 5.2, ['rgba(130, 80, 56, 0.48)', 'rgba(202, 146, 108, 0.48)', '#e2ccb4']);
  scatterPebbles(22, 86, 208, 5.0, 9.0, ['#e4d2bc', '#d4a27c', '#c88c68']);
  scatterPebbles(80, 242, 368, 2.2, 5.0, ['rgba(176, 124, 78, 0.40)', 'rgba(244, 210, 162, 0.46)', '#ecdcc6']);
  scatterPebbles(24, 246, 366, 5.5, 10.5, ['#efe0cc', '#e4c290', '#d8b48c']);
  scatterPebbles(40, 400, 496, 2.5, 5.5, ['rgba(120, 78, 66, 0.44)', '#cec2cc']);
  scatterPebbles(22, 404, 494, 7.5, 14.0, ['#ded6cc', '#c6bcc8', '#d2c2be']);

  // Subtle vertical dashed cream divider separating Rễ Cọc (left) vs Rễ Chùm (right)
  ctx.save();
  ctx.strokeStyle = 'rgba(255, 248, 232, 0.34)';
  ctx.lineWidth = 3;
  ctx.setLineDash([10, 10]);
  ctx.beginPath();
  ctx.moveTo(S / 2, 78);
  ctx.lineTo(S / 2, 495);
  ctx.stroke();
  ctx.restore();

  // Layer 1 (top 0-13%): scalloped pastel A Day Out grass turf cap!
  const gTurf = ctx.createLinearGradient(0, 0, 0, 76);
  gTurf.addColorStop(0.0, '#b0dc6a');
  gTurf.addColorStop(0.45, '#90ca56');
  gTurf.addColorStop(1.0, '#72b04e');
  ctx.fillStyle = gTurf;
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(S, 0);
  for (let x = S; x >= 0; x -= 6) {
    const scallop = Math.abs(Math.sin((x / S) * Math.PI * 10)) * 8.5;
    ctx.lineTo(x, wTop(x) + scallop * 0.55 - 2);
  }
  ctx.closePath();
  ctx.fill();

  // Soft shadow lip right beneath grass turf overhang
  drawRim((x) => wTop(x) + Math.abs(Math.sin((x / S) * Math.PI * 10)) * 4.5 + 1.5, 'rgba(92, 54, 40, 0.24)', 5);

  // Cute tiny clover & daisy tufts along the grass band
  for (let i = 0; i < 16; i++) {
    const x = 18 + i * 31 + (rand() - 0.5) * 10;
    const y = 16 + rand() * 34;
    if (i % 4 === 0) {
      ctx.fillStyle = '#fff9ea';
      ctx.beginPath(); ctx.arc(x, y, 4.2, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fae07a';
      ctx.beginPath(); ctx.arc(x, y, 2.0, 0, Math.PI * 2); ctx.fill();
    } else {
      ctx.fillStyle = i % 2 === 0 ? '#c4e87e' : '#74b450';
      ctx.beginPath(); ctx.ellipse(x, y, 5.5, 2.8, (rand() - 0.5) * 0.6, 0, Math.PI * 2); ctx.fill();
    }
  }

  return makeCanvasTexture(app, c, { clamp: true, flipY: false });
}

function buildWickerTexture(app) {
  const S = 256;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const ctx = c.getContext('2d');

  ctx.fillStyle = '#cfa966';
  ctx.fillRect(0, 0, S, S);

  const cols = 8, rows = 8;
  const cw = S / cols, rh = S / rows;
  for (let r = 0; r < rows; r++) {
    for (let col = 0; col < cols; col++) {
      const x = col * cw, y = r * rh;
      const horizOver = (r + col) % 2 === 0;
      if (horizOver) {
        ctx.fillStyle = '#f0d48e';
        ctx.fillRect(x + 1, y + 3, cw - 2, rh - 6);
        ctx.fillStyle = '#fbe6ac';
        ctx.fillRect(x + 2, y + 4.5, cw - 4, 4.5);
        ctx.fillStyle = '#c99f5e';
        ctx.fillRect(x + 1, y + rh - 5.5, cw - 2, 2.5);
      } else {
        ctx.fillStyle = '#e6c67e';
        ctx.fillRect(x + 3, y + 1, cw - 6, rh - 2);
        ctx.fillStyle = '#f9e2a4';
        ctx.fillRect(x + 4.5, y + 2, 4.5, rh - 4);
        ctx.fillStyle = '#c49858';
        ctx.fillRect(x + cw - 5.5, y + 1, 2.5, rh - 2);
      }
    }
  }
  return makeCanvasTexture(app, c, { clamp: false, flipY: false });
}

function buildIronTexture(app) {
  const S = 128;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const ctx = c.getContext('2d');

  const g = ctx.createLinearGradient(0, 0, 0, S);
  g.addColorStop(0.0, '#9ea8c2');
  g.addColorStop(0.5, '#929cb6');
  g.addColorStop(1.0, '#78829e');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, S, S);

  // Soft forged edges
  ctx.fillStyle = 'rgba(194, 202, 224, 0.45)';
  ctx.fillRect(0, 4, S, 4);
  ctx.fillStyle = 'rgba(90, 98, 126, 0.42)';
  ctx.fillRect(0, S - 6, S, 4);

  // Cute subtle rivet dots
  for (const [rx, ry] of [[24, 28], [104, 28], [24, 100], [104, 100]]) {
    ctx.fillStyle = '#6f7996';
    ctx.beginPath(); ctx.arc(rx, ry + 1.5, 5.5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#c2cae0';
    ctx.beginPath(); ctx.arc(rx, ry, 4.8, 0, Math.PI * 2); ctx.fill();
  }
  return makeCanvasTexture(app, c, { clamp: false, flipY: false });
}

export function createAdayOutPropTextures(app) {
  return {
    plankTex: buildPlankTexture(app),
    gardenSoilTex: buildGardenSoilTexture(app),
    cutawayStrataTex: buildCutawayStrataTexture(app),
    wickerTex: buildWickerTexture(app),
    ironTex: buildIronTexture(app),
  };
}
