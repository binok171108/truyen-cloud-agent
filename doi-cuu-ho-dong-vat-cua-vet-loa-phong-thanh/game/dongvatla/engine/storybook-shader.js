// True 2-Tone Painterly Storybook NPR Shader for PlayCanvas v2 (A Day Out architecture)
// paint(shadeCol, litCol, lightT): sharp-yet-soft transition from cool emerald-teal/periwinkle shadow
// to warm golden sunlit color, with zero lightmap wash-out! Supports GPU instancing & UV0-pinned breeze.

function hexToLinearVec3(hex) {
  const h = (hex || '#c8e8ea').replace('#', '');
  const toLin = (c) => {
    const s = parseInt(c, 16) / 255.0;
    return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  };
  return [
    toLin(h.slice(0, 2)).toFixed(4),
    toLin(h.slice(2, 4)).toFixed(4),
    toLin(h.slice(4, 6)).toFixed(4),
  ];
}

function f(n, d = 3) {
  return Number(n).toFixed(d);
}

export function setStorybookTime(app, elapsed) {
  const scope = app?.graphicsDevice?.scope;
  if (scope) scope.resolve('uStoryTime').setValue(elapsed);
}

export function applyStorybookShader(mat, profileName, shaderParams, lighting) {
  if (!mat || !shaderParams) return mat;
  const p = shaderParams[profileName] || shaderParams.prop;
  if (!p) return mat;

  mat.shaderChunksVersion = pc.CHUNKAPI_2_8 || '2.8';
  const chunks = mat.getShaderChunks(pc.SHADERLANGUAGE_GLSL);
  const wChunks = pc.SHADERLANGUAGE_WGSL ? mat.getShaderChunks(pc.SHADERLANGUAGE_WGSL) : null;

  const isGrass = profileName === 'grass';
  const pinUvY = isGrass || Boolean(p.windPinUvY);
  const hasWind = Boolean(p.windAmp && p.windAmp > 0);

  // 1. Soft velvety watercolor cel ramp (gentle A Day Out transition!)
  chunks.set(
    'lightDiffuseLambertPS',
    `
float getLightDiffuse(vec3 worldNormal, vec3 viewDir, vec3 lightDirNorm) {
  float ndl = dot(worldNormal, -lightDirNorm);
  return smoothstep(-0.22, 0.45, ndl);
}
`
  );

  // 2. Soft pastel paint(shadeCol, litCol, lightT) + airy pastelLift + whisper wind sheen
  const [fR, fG, fB] = hexToLinearVec3(lighting?.fogColor || '#cdeaea');
  const fStart = f(lighting?.fogStart ?? 16.0, 2);
  const fEnd = f(lighting?.fogEnd ?? 48.0, 2);
  const litMult = p.litMult || [0.92, 0.92, 0.86];
  const shadeCol = p.shadeCol || [0.22, 0.30, 0.42];
  const shadeBlend = p.shadeBlend ?? 0.56;
  const pastelLift = p.pastelLift || [0.04, 0.04, 0.04];
  const albedoGamma = p.albedoGamma ?? 1.0;
  const satScale = p.satScale ?? 1.0;
  const pastelMix = p.pastelMix ?? 0.0;
  const darkTint = p.darkTint || [0.16, 0.11, 0.12];
  const darkTintAmt = p.darkTintAmt ?? 0.0;
  const shadeTintMul = p.shadeTintMul || [0.50, 0.64, 0.74];
  const lightMin = p.lightMin ?? 0.0;
  const camFill = p.camFill ?? 0.0;

  const camFillBlock = camFill > 0.0
    ? `  float sbCamFillTerm = 0.0;
  #ifdef LIT_NEEDS_NORMAL
    sbCamFillTerm = max(0.0, dot(normalize(dVertexNormalW), normalize(dViewDirW))) * ${f(camFill)};
  #endif
  float sbLightT = mix(${f(lightMin)}, 1.0, clamp(smoothstep(${f(p.rampA)}, ${f(p.rampB)}, sbLightLuma) + sbCamFillTerm, 0.0, 1.0));\n`
    : `  float sbLightT = mix(${f(lightMin)}, 1.0, smoothstep(${f(p.rampA)}, ${f(p.rampB)}, sbLightLuma));\n`;

  const albedoGammaLine = albedoGamma !== 1.0
    ? `  sbAlbedo = pow(max(sbAlbedo, vec3(0.002)), vec3(${f(albedoGamma)}));\n`
    : '';
  const darkTintBlock = darkTintAmt > 0.0
    ? `  float sbDarkLuma = dot(sbAlbedo, vec3(0.299, 0.587, 0.114));
  float sbDarkMask = (1.0 - smoothstep(0.030, 0.280, sbDarkLuma)) * smoothstep(0.006, 0.028, sbDarkLuma);
  sbAlbedo = mix(sbAlbedo, vec3(${f(darkTint[0])}, ${f(darkTint[1])}, ${f(darkTint[2])}), sbDarkMask * ${f(darkTintAmt)});\n`
    : '';
  const satPastelBlock = (satScale !== 1.0 || pastelMix > 0.0)
    ? `  float sbSatLuma = dot(sbAlbedo, vec3(0.299, 0.587, 0.114));
  sbAlbedo = mix(vec3(sbSatLuma), sbAlbedo, ${f(satScale)});
  sbAlbedo = mix(sbAlbedo, vec3(0.950, 0.905, 0.845), ${f(pastelMix)});\n`
    : '';

  const sidingBlock = p.sidingStride
    ? `
  float sbSidingLn = fract(vPositionW.y / ${f(p.sidingStride, 3)});
  float sbSidingLine = smoothstep(0.16, 0.04, sbSidingLn);
  float sbSidingDist = 1.0 - smoothstep(11.0, 28.0, sbCamDist);
  sbCol *= 1.0 - 0.052 * sbSidingLine * sbSidingDist;
`
    : '';

  if (isGrass) {
    chunks.set('litUserDeclarationPS', 'varying float vSbTip;\nvarying float vSbSheen;\n');
  }

  const grassSheen = isGrass
    ? `
  sbCol += vec3(0.048, 0.056, 0.012) * (vSbTip * vSbTip * sbLightT * (0.35 + 0.65 * vSbSheen));
`
    : '';

  chunks.set(
    'endPS',
    `
  vec3 sbAlbedo = litArgs_albedo;
${albedoGammaLine}${darkTintBlock}${satPastelBlock}  float sbLightLuma = dot(dDiffuseLight, vec3(0.299, 0.587, 0.114));
${camFillBlock}  vec3 sbLitCol = sbAlbedo * vec3(${f(litMult[0])}, ${f(litMult[1])}, ${f(litMult[2])});
  vec3 sbShadeBase = mix(sbAlbedo * vec3(${f(shadeTintMul[0])}, ${f(shadeTintMul[1])}, ${f(shadeTintMul[2])}), vec3(${f(shadeCol[0])}, ${f(shadeCol[1])}, ${f(shadeCol[2])}), ${f(shadeBlend)});
  vec3 sbCol = mix(sbShadeBase, sbLitCol, sbLightT) + vec3(${f(pastelLift[0])}, ${f(pastelLift[1])}, ${f(pastelLift[2])});
  ${grassSheen}
  #ifdef LIT_SPECULAR
    sbCol += dSpecularLight * 0.35;
  #endif
  sbCol += litArgs_emission;
  float sbCamDist = length(vPositionW - view_position);
  ${sidingBlock}
  #ifdef LIT_NEEDS_NORMAL
    float sbNdv = clamp(dot(normalize(dVertexNormalW), normalize(dViewDirW)), 0.0, 1.0);
    float sbRim = pow(1.0 - sbNdv, ${f(p.rimPower ?? 3.0, 2)});
    float sbUpMask = clamp(dVertexNormalW.y * 0.45 + 0.65, 0.25, 1.0);
    vec3 sbRimCol = vec3(${f(p.rimColor[0])}, ${f(p.rimColor[1])}, ${f(p.rimColor[2])});
    sbCol += sbRimCol * (sbRim * sbUpMask * mix(0.18, 1.0, sbLightT) * ${f(p.rimStrength ?? 0.10)});
  #endif
  float sbFogLin = clamp((sbCamDist - ${fStart}) / max(0.01, ${fEnd} - ${fStart}), 0.0, 1.0);
  float sbHAtten = clamp(1.0 - (vPositionW.y - 0.5) / 16.0, 0.30, 1.0);
  float sbFogMix = min(${f(p.fogMax ?? 0.5)}, sbFogLin * sbFogLin * (3.0 - 2.0 * sbFogLin) * sbHAtten * 0.92);
  vec3 sbFogCol = vec3(${fR}, ${fG}, ${fB});
  sbCol = mix(sbCol, sbFogCol, sbFogMix);
  gl_FragColor.rgb = toneMap(sbCol);
  gl_FragColor.rgb = gammaCorrectOutput(gl_FragColor.rgb);
`
  );

  // 3. GPU-instancing-safe breeze wave (UV0.y pins grass roots strictly to ground!)
  if (hasWind) {
    if (isGrass) {
      chunks.set('litUserDeclarationVS', 'uniform float uStoryTime;\nvarying float vSbTip;\nvarying float vSbSheen;\n');
    } else {
      chunks.set('litUserDeclarationVS', 'uniform float uStoryTime;\n');
    }

    const windMaskGLSL = pinUvY
      ? `
  float sbRawTip = 0.0;
  #ifdef UV0
    sbRawTip = clamp(vertex_texCoord0.y, 0.0, 1.0);
  #endif
  float sbWMask = sbRawTip * sbRawTip;
  float sbWave = sin(uStoryTime * 1.45 + posW.x * 0.34 + posW.z * 0.26) * 0.72
               + sin(uStoryTime * 2.35 + posW.x * 0.72 - posW.z * 0.48) * 0.28;
  posW.x += sbWave * ${f(p.windAmp, 4)} * sbWMask;
  posW.z += sbWave * ${f(p.windAmp * 0.40, 4)} * sbWMask;
  ${isGrass ? 'vSbTip = sbRawTip;\n  vSbSheen = clamp(sbWave * 0.5 + 0.5, 0.0, 1.0);' : ''}
`
      : `
  float sbWMask = clamp((posW.y - 1.1) * 0.45, 0.0, 1.0);
  float sbWave = sin(uStoryTime * 1.45 + posW.x * 0.45 + posW.z * 0.38) * 0.68
               + cos(uStoryTime * 2.5 + posW.y * 0.75 + posW.x * 0.6) * 0.32;
  posW.x += sbWave * ${f(p.windAmp, 4)} * sbWMask;
  posW.y += sin(uStoryTime * 1.9 + posW.x * 0.9) * ${f(p.windAmp * 0.34, 4)} * sbWMask;
`;

    chunks.set(
      'transformVS',
      `
#ifdef PIXELSNAP
uniform vec4 screen_size;
#endif
#ifdef SCREENSPACE
uniform float projectionFlipY;
#endif
vec4 evalWorldPosition(vec3 vertexPosition, mat4 modelMatrix) {
  vec3 localPos = getLocalPosition(vertexPosition);
  #ifdef NINESLICED
    localPos.xz *= outerScale;
    vec2 positiveUnitOffset = clamp(vertexPosition.xz, vec2(0.0), vec2(1.0));
    vec2 negativeUnitOffset = clamp(-vertexPosition.xz, vec2(0.0), vec2(1.0));
    localPos.xz += (-positiveUnitOffset * innerOffset.xy + negativeUnitOffset * innerOffset.zw) * vertex_texCoord0.xy;
    vTiledUv = (localPos.xz - outerScale + innerOffset.xy) * -0.5 + 1.0;
    localPos.xz *= -0.5;
    localPos = localPos.xzy;
  #endif
  vec4 posW = modelMatrix * vec4(localPos, 1.0);
  #ifndef SCREENSPACE
    ${windMaskGLSL}
  #endif
  #ifdef SCREENSPACE
    posW.zw = vec2(0.0, 1.0);
  #endif
  return posW;
}
vec4 getPosition() {
  dModelMatrix = getModelMatrix();
  vec4 posW = evalWorldPosition(vertex_position.xyz, dModelMatrix);
  dPositionW = posW.xyz;
  vec4 screenPos;
  #ifdef UV1LAYOUT
    screenPos = vec4(vertex_texCoord1.xy * 2.0 - 1.0, 0.5, 1);
    #ifdef WEBGPU
      screenPos.y *= -1.0;
    #endif
  #else
    #ifdef SCREENSPACE
      screenPos = posW;
      screenPos.y *= projectionFlipY;
    #else
      screenPos = matrix_viewProjection * posW;
    #endif
    #ifdef PIXELSNAP
      screenPos.xy = (screenPos.xy * 0.5) + 0.5;
      screenPos.xy *= screen_size.xy;
      screenPos.xy = floor(screenPos.xy);
      screenPos.xy *= screen_size.zw;
      screenPos.xy = (screenPos.xy * 2.0) - 1.0;
    #endif
  #endif
  return screenPos;
}
vec3 getWorldPosition() {
  return dPositionW;
}
`
    );
  }

  // 4. Native WGSL mirror for WebGPU (ZERO glslang/twgsl WASM needed on Safari iOS Metal!)
  if (wChunks) {
    wChunks.set(
      'lightDiffuseLambertPS',
      `
fn getLightDiffuse(worldNormal: vec3f, viewDir: vec3f, lightDirNorm: vec3f) -> f32 {
  let ndl: f32 = dot(worldNormal, -lightDirNorm);
  return smoothstep(-0.22, 0.45, ndl);
}
`
    );

    const wCamFillBlock = camFill > 0.0
      ? `  var sbCamFillTerm: f32 = 0.0;
  #ifdef LIT_NEEDS_NORMAL
    sbCamFillTerm = max(0.0, dot(normalize(dVertexNormalW), normalize(dViewDirW))) * ${f(camFill)};
  #endif
  let sbLightT: f32 = mix(${f(lightMin)}, 1.0, clamp(smoothstep(${f(p.rampA)}, ${f(p.rampB)}, sbLightLuma) + sbCamFillTerm, 0.0, 1.0));\n`
      : `  let sbLightT: f32 = mix(${f(lightMin)}, 1.0, smoothstep(${f(p.rampA)}, ${f(p.rampB)}, sbLightLuma));\n`;

    const wAlbedoGammaLine = albedoGamma !== 1.0
      ? `  sbAlbedo = pow(max(sbAlbedo, vec3f(0.002)), vec3f(${f(albedoGamma)}));\n`
      : '';
    const wDarkTintBlock = darkTintAmt > 0.0
      ? `  let sbDarkLuma: f32 = dot(sbAlbedo, vec3f(0.299, 0.587, 0.114));
  let sbDarkMask: f32 = (1.0 - smoothstep(0.030, 0.280, sbDarkLuma)) * smoothstep(0.006, 0.028, sbDarkLuma);
  sbAlbedo = mix(sbAlbedo, vec3f(${f(darkTint[0])}, ${f(darkTint[1])}, ${f(darkTint[2])}), sbDarkMask * ${f(darkTintAmt)});\n`
      : '';
    const wSatPastelBlock = (satScale !== 1.0 || pastelMix > 0.0)
      ? `  let sbSatLuma: f32 = dot(sbAlbedo, vec3f(0.299, 0.587, 0.114));
  sbAlbedo = mix(vec3f(sbSatLuma), sbAlbedo, ${f(satScale)});
  sbAlbedo = mix(sbAlbedo, vec3f(0.950, 0.905, 0.845), ${f(pastelMix)});\n`
      : '';
    const wSidingBlock = p.sidingStride
      ? `
  let sbSidingLn: f32 = fract(vPositionW.y / ${f(p.sidingStride, 3)});
  let sbSidingLine: f32 = smoothstep(0.16, 0.04, sbSidingLn);
  let sbSidingDist: f32 = 1.0 - smoothstep(11.0, 28.0, sbCamDist);
  sbCol = sbCol * (1.0 - 0.052 * sbSidingLine * sbSidingDist);
`
      : '';
    if (isGrass) {
      wChunks.set('litUserDeclarationPS', 'varying vSbTip: f32;\nvarying vSbSheen: f32;\n');
    }
    const wGrassSheen = isGrass
      ? `
  sbCol = sbCol + vec3f(0.048, 0.056, 0.012) * (vSbTip * vSbTip * sbLightT * (0.35 + 0.65 * vSbSheen));
`
      : '';

    wChunks.set(
      'endPS',
      `
  var sbAlbedo: vec3f = litArgs_albedo;
${wAlbedoGammaLine}${wDarkTintBlock}${wSatPastelBlock}  let sbLightLuma: f32 = dot(dDiffuseLight, vec3f(0.299, 0.587, 0.114));
${wCamFillBlock}  let sbLitCol: vec3f = sbAlbedo * vec3f(${f(litMult[0])}, ${f(litMult[1])}, ${f(litMult[2])});
  let sbShadeBase: vec3f = mix(sbAlbedo * vec3f(${f(shadeTintMul[0])}, ${f(shadeTintMul[1])}, ${f(shadeTintMul[2])}), vec3f(${f(shadeCol[0])}, ${f(shadeCol[1])}, ${f(shadeCol[2])}), ${f(shadeBlend)});
  var sbCol: vec3f = mix(sbShadeBase, sbLitCol, sbLightT) + vec3f(${f(pastelLift[0])}, ${f(pastelLift[1])}, ${f(pastelLift[2])});
  ${wGrassSheen}
  #ifdef LIT_SPECULAR
    sbCol = sbCol + dSpecularLight * 0.35;
  #endif
  sbCol = sbCol + litArgs_emission;
  let sbCamDist: f32 = length(vPositionW - uniform.view_position);
  ${wSidingBlock}
  #ifdef LIT_NEEDS_NORMAL
    let sbNdv: f32 = clamp(dot(normalize(dVertexNormalW), normalize(dViewDirW)), 0.0, 1.0);
    let sbRim: f32 = pow(1.0 - sbNdv, ${f(p.rimPower ?? 3.0, 2)});
    let sbUpMask: f32 = clamp(dVertexNormalW.y * 0.45 + 0.65, 0.25, 1.0);
    let sbRimCol: vec3f = vec3f(${f(p.rimColor[0])}, ${f(p.rimColor[1])}, ${f(p.rimColor[2])});
    sbCol = sbCol + sbRimCol * (sbRim * sbUpMask * mix(0.18, 1.0, sbLightT) * ${f(p.rimStrength ?? 0.10)});
  #endif
  let sbFogLin: f32 = clamp((sbCamDist - ${fStart}) / max(0.01, ${fEnd} - ${fStart}), 0.0, 1.0);
  let sbHAtten: f32 = clamp(1.0 - (vPositionW.y - 0.5) / 16.0, 0.30, 1.0);
  let sbFogMix: f32 = min(${f(p.fogMax ?? 0.5)}, sbFogLin * sbFogLin * (3.0 - 2.0 * sbFogLin) * sbHAtten * 0.92);
  let sbFogCol: vec3f = vec3f(${fR}, ${fG}, ${fB});
  sbCol = mix(sbCol, sbFogCol, sbFogMix);
  let sbFinalRgb: vec3f = gammaCorrectOutput(toneMap(sbCol));
  output.color = vec4f(sbFinalRgb, output.color.a);
`
    );

    if (hasWind) {
      if (isGrass) {
        wChunks.set(
          'litUserDeclarationVS',
          'uniform uStoryTime: f32;\nvarying vSbTip: f32;\nvarying vSbSheen: f32;\nvar<private> dSbTip: f32;\nvar<private> dSbSheen: f32;\n'
        );
        wChunks.set('litUserMainEndVS', 'output.vSbTip = dSbTip;\noutput.vSbSheen = dSbSheen;\n');
      } else {
        wChunks.set('litUserDeclarationVS', 'uniform uStoryTime: f32;\n');
      }

      const windMaskWGSL = pinUvY
        ? `
  var sbRawTip: f32 = 0.0;
  #ifdef UV0
    sbRawTip = clamp(vertex_texCoord0.y, 0.0, 1.0);
  #endif
  let sbWMask: f32 = sbRawTip * sbRawTip;
  let sbWave: f32 = sin(uniform.uStoryTime * 1.45 + posW.x * 0.34 + posW.z * 0.26) * 0.72
                  + sin(uniform.uStoryTime * 2.35 + posW.x * 0.72 - posW.z * 0.48) * 0.28;
  posW.x = posW.x + sbWave * ${f(p.windAmp, 4)} * sbWMask;
  posW.z = posW.z + sbWave * ${f(p.windAmp * 0.40, 4)} * sbWMask;
  ${isGrass ? 'dSbTip = sbRawTip;\n  dSbSheen = clamp(sbWave * 0.5 + 0.5, 0.0, 1.0);' : ''}
`
        : `
  let sbWMask: f32 = clamp((posW.y - 1.1) * 0.45, 0.0, 1.0);
  let sbWave: f32 = sin(uniform.uStoryTime * 1.45 + posW.x * 0.45 + posW.z * 0.38) * 0.68
                  + cos(uniform.uStoryTime * 2.5 + posW.y * 0.75 + posW.x * 0.6) * 0.32;
  posW.x = posW.x + sbWave * ${f(p.windAmp, 4)} * sbWMask;
  posW.y = posW.y + sin(uniform.uStoryTime * 1.9 + posW.x * 0.9) * ${f(p.windAmp * 0.34, 4)} * sbWMask;
`;

      wChunks.set(
        'transformVS',
        `
#ifdef PIXELSNAP
  uniform screen_size: vec4f;
#endif
#ifdef SCREENSPACE
  uniform projectionFlipY: f32;
#endif
fn evalWorldPosition(vertexPosition: vec3f, modelMatrix: mat4x4f) -> vec4f {
  var localPos: vec3f = getLocalPosition(vertexPosition);
  #ifdef NINESLICED
    var localPosXZ: vec2f = localPos.xz;
    localPosXZ = localPosXZ * uniform.outerScale;
    let positiveUnitOffset: vec2f = clamp(vertexPosition.xz, vec2f(0.0), vec2f(1.0));
    let negativeUnitOffset: vec2f = clamp(-vertexPosition.xz, vec2f(0.0), vec2f(1.0));
    localPosXZ = localPosXZ + (-positiveUnitOffset * uniform.innerOffset.xy + negativeUnitOffset * uniform.innerOffset.zw) * vertex_texCoord0.xy;
    dTiledUvGlobal = (localPosXZ - uniform.outerScale + uniform.innerOffset.xy) * -0.5 + 1.0;
    localPosXZ = localPosXZ * -0.5;
    localPos = vec3f(localPosXZ.x, localPosXZ.y, localPos.y);
  #endif
  var posW: vec4f = modelMatrix * vec4f(localPos, 1.0);
  #ifndef SCREENSPACE
    ${windMaskWGSL}
  #endif
  #ifdef SCREENSPACE
    posW = vec4f(posW.xy, 0.0, 1.0);
  #endif
  return posW;
}
fn getPosition() -> vec4f {
  dModelMatrix = getModelMatrix();
  let posW: vec4f = evalWorldPosition(vertex_position.xyz, dModelMatrix);
  dPositionW = posW.xyz;
  var screenPos: vec4f;
  #ifdef UV1LAYOUT
    screenPos = vec4f(vertex_texCoord1.xy * 2.0 - 1.0, 0.5, 1.0);
    screenPos.y *= -1.0;
  #else
    #ifdef SCREENSPACE
      screenPos = posW;
      screenPos.y *= uniform.projectionFlipY;
    #else
      screenPos = uniform.matrix_viewProjection * posW;
    #endif
    #ifdef PIXELSNAP
      screenPos.xy = (screenPos.xy * 0.5) + 0.5;
      screenPos.xy *= uniform.screen_size.xy;
      screenPos.xy = floor(screenPos.xy);
      screenPos.xy *= uniform.screen_size.zw;
      screenPos.xy = (screenPos.xy * 2.0) - 1.0;
    #endif
  #endif
  return screenPos;
}
fn getWorldPosition() -> vec3f {
  return dPositionW;
}
`
      );
    }
  }

  mat.update();
  return mat;
}
