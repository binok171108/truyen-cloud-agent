// Clean Direct Per-Part A Day Out Character Re-Palette (runtime only — never modifies shared GLBs)
// Directly repaints dark hair/fur/clothes into clean warm A Day Out tones while keeping eyes/glasses crisp dark.
// ZERO silvery veil, ZERO additive pastelLift!

function clamp255(v) {
  return Math.max(0, Math.min(255, v));
}

function linToSrgb(x) {
  return Math.pow(Math.max(0, Math.min(1, x)), 1 / 2.2) * 255;
}

function srgbToLin(v) {
  return Math.pow(Math.max(0, Math.min(255, v)) / 255, 2.2);
}

function scaleToward(r, g, b, srcR, srcG, srcB, dstR, dstG, dstB) {
  const lSrc = Math.max(1, 0.299 * srcR + 0.587 * srcG + 0.114 * srcB);
  const lCur = 0.299 * r + 0.587 * g + 0.114 * b;
  const k = Math.max(0.72, Math.min(1.28, lCur / lSrc));
  return [clamp255(dstR * k), clamp255(dstG * k), clamp255(dstB * k)];
}

function mixRgb(r, g, b, dstR, dstG, dstB, t) {
  return [
    clamp255(r + (dstR - r) * t),
    clamp255(g + (dstG - g) * t),
    clamp255(b + (dstB - b) * t),
  ];
}

function remapDoozieColor(r, g, b) {
  // Eyes: keep crisp dark espresso/indigo cluster (47, 40, 54)
  if (r < 62 && g < 55 && b < 68 && b > r + 2) return null;
  // Hair: warm chestnut-cinnamon (A Day Out Girl hair #cd7e54)
  if (r < 155 && g < 105 && r > b + 10) return scaleToward(r, g, b, 80, 48, 32, 205, 126, 84);
  // Overalls: pastel sky-denim (#7ab4ec)
  if (b > r + 24 && b > g + 14) return scaleToward(r, g, b, 64, 80, 160, 122, 180, 236);
  // Shirt: warm peach-apricot (#f6a278)
  if (r > 180 && g >= 72 && g <= 158 && b < 95) return scaleToward(r, g, b, 240, 112, 48, 246, 162, 120);
  // Hair ribbons / pink shoes: blush-rose (#f29eb6)
  if (r > 160 && b > 95 && g < 100) return scaleToward(r, g, b, 224, 48, 144, 242, 158, 182);
  // Skin: gentle warm brighten
  if (r > 175 && g > 125 && b > 95 && r > g && g > b && (r - b) < 115) {
    return mixRgb(r, g, b, 248, 206, 180, 0.45);
  }
  return null;
}

function remapComColor(r, g, b) {
  // Eyes/brows: keep crisp dark cluster (47, 40, 54)
  if (r < 58 && g < 52 && b < 66 && b > r + 3) return null;
  // Hair: clean rich warm cocoa-plum (#72585c — dark brunette with ZERO grey/silver film!)
  if (r < 95 && g < 85 && b < 95 && !(b > r + 3)) {
    return scaleToward(r, g, b, 51, 42, 51, 114, 88, 92);
  }
  // Hot-pink ribbons: warm blush-berry (#f29ab4)
  if (r > 190 && g >= 75 && g <= 145 && b > 115 && (r - g) > 75) {
    return scaleToward(r, g, b, 240, 112, 160, 242, 154, 180);
  }
  // Dress: clean creamy marshmallow pink
  if (r > 205 && g > 140 && b > 165) {
    return mixRgb(r, g, b, 246, 184, 204, 0.35);
  }
  return null;
}

function remapChuotChuiColor(r, g, b) {
  // Eyes, glasses & UV background: keep strictly untouched
  if (Math.max(r, g, b) < 42) return null;
  // Dark muddy fur -> cozy warm caramel-cocoa plush (#b88668)
  const luma = 0.299 * r + 0.587 * g + 0.114 * b;
  if (r >= g && r >= b && luma < 130 && (r - b) < 46 && !(g > r + 8)) {
    return scaleToward(r, g, b, 96, 72, 72, 184, 134, 104);
  }
  // Dark forest-green vest -> soft meadow-sage (#82c086)
  if (g > r + 10 && g > b + 6) {
    return scaleToward(r, g, b, 72, 144, 96, 130, 192, 134);
  }
  // Straw hat -> warm butter-straw (#f6da8e)
  if (r > 155 && g > 105 && b < 120 && (r - b) > 60) {
    return mixRgb(r, g, b, 246, 218, 142, 0.55);
  }
  return null;
}

function remapVertexColors(holderEntity, remapFn) {
  const seenVbs = new Set();
  let count = 0;
  let changed = 0;

  const rcs = holderEntity?.findComponents?.('render') || [];
  for (const rc of rcs) {
    for (const mi of rc.meshInstances) {
      const m = mi.material;
      if (!m || (m.name || '').includes('Outline')) continue;
      const vb = mi.mesh?.vertexBuffer;
      if (!vb || seenVbs.has(vb)) continue;
      const el = vb.format?.elements?.find((e) => e.name === pc.SEMANTIC_COLOR);
      if (!el) continue;
      seenVbs.add(vb);

      const raw = vb.lock();
      if (!raw) continue;
      const dv = raw instanceof ArrayBuffer
        ? new DataView(raw)
        : new DataView(raw.buffer, raw.byteOffset, raw.byteLength);
      const stride = vb.format.size;
      const numVerts = vb.numVertices;
      const baseOff = el.offset;
      const dt = el.dataType;

      for (let i = 0; i < numVerts; i++) {
        const off = i * stride + baseOff;
        let rl, gl, bl;
        if (dt === pc.TYPE_FLOAT32) {
          rl = dv.getFloat32(off, true);
          gl = dv.getFloat32(off + 4, true);
          bl = dv.getFloat32(off + 8, true);
        } else if (dt === pc.TYPE_UINT16) {
          rl = dv.getUint16(off, true) / 65535;
          gl = dv.getUint16(off + 2, true) / 65535;
          bl = dv.getUint16(off + 4, true) / 65535;
        } else if (dt === pc.TYPE_UINT8) {
          rl = dv.getUint8(off) / 255;
          gl = dv.getUint8(off + 1) / 255;
          bl = dv.getUint8(off + 2) / 255;
        } else {
          continue;
        }

        count++;
        const next = remapFn(linToSrgb(rl), linToSrgb(gl), linToSrgb(bl));
        if (!next) continue;
        changed++;

        const nr = srgbToLin(next[0]);
        const ng = srgbToLin(next[1]);
        const nb = srgbToLin(next[2]);
        if (dt === pc.TYPE_FLOAT32) {
          dv.setFloat32(off, nr, true);
          dv.setFloat32(off + 4, ng, true);
          dv.setFloat32(off + 8, nb, true);
        } else if (dt === pc.TYPE_UINT16) {
          dv.setUint16(off, Math.round(nr * 65535), true);
          dv.setUint16(off + 2, Math.round(ng * 65535), true);
          dv.setUint16(off + 4, Math.round(nb * 65535), true);
        } else if (dt === pc.TYPE_UINT8) {
          dv.setUint8(off, Math.round(nr * 255));
          dv.setUint8(off + 1, Math.round(ng * 255));
          dv.setUint8(off + 2, Math.round(nb * 255));
        }
      }
      vb.unlock();
    }
  }
  return { mode: 'COLOR_0', count, changed };
}

function remapDiffuseTexture(app, holderEntity, remapFn) {
  const seenMats = new Set();
  let count = 0;
  let changed = 0;

  const rcs = holderEntity?.findComponents?.('render') || [];
  for (const rc of rcs) {
    for (const mi of rc.meshInstances) {
      const m = mi.material;
      if (!m || (m.name || '').includes('Outline') || seenMats.has(m)) continue;
      const tex = m.diffuseMap;
      if (!tex) continue;
      const src = tex.getSource?.() || tex._levels?.[0];
      if (!src) continue;
      const w = src.naturalWidth || src.width || 0;
      const h = src.naturalHeight || src.height || 0;
      if (w <= 0 || h <= 0) continue;
      seenMats.add(m);

      const c = document.createElement('canvas');
      c.width = w;
      c.height = h;
      const ctx = c.getContext('2d');
      ctx.drawImage(src, 0, 0, w, h);
      const id = ctx.getImageData(0, 0, w, h);
      const d = id.data;
      for (let i = 0; i < d.length; i += 4) {
        count++;
        const next = remapFn(d[i], d[i + 1], d[i + 2]);
        if (!next) continue;
        changed++;
        d[i] = Math.round(next[0]);
        d[i + 1] = Math.round(next[1]);
        d[i + 2] = Math.round(next[2]);
      }
      ctx.putImageData(id, 0, 0);

      const newTex = new pc.Texture(app.graphicsDevice, {
        width: w,
        height: h,
        format: pc.PIXELFORMAT_RGBA8,
        mipmaps: true,
        minFilter: pc.FILTER_LINEAR_MIPMAP_LINEAR,
        magFilter: pc.FILTER_LINEAR,
        addressU: tex.addressU,
        addressV: tex.addressV,
        flipY: Boolean(tex.flipY),
      });
      newTex.setSource(c);
      newTex.anisotropy = 8;
      m.diffuseMap = newTex;
      m.update();
    }
  }
  return { mode: 'diffuseMap', count, changed };
}

export function remapActorPalette(app, actorId, holderEntity) {
  let stats = { mode: 'keep', count: 0, changed: 0 };
  if (actorId === 'doozie') {
    stats = remapVertexColors(holderEntity, remapDoozieColor);
  } else if (actorId === 'com') {
    stats = remapVertexColors(holderEntity, remapComColor);
  } else if (actorId === 'chuotchui') {
    stats = remapDiffuseTexture(app, holderEntity, remapChuotChuiColor);
  }
  console.info('CHAR_PALETTE_REMAPPED', { id: actorId, ...stats });
  return stats;
}
