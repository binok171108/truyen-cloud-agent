"""Small GLBs: python quantize.py in.glb out.glb  — COLOR u8x4, NORMAL i8x4, UV f32->u16 norm when inside 0..1, POSITION i16x4 for unskinned meshes
(4 components everywhere: WebGPU has no 3-component 8/16-bit formats), JOINTS u8, WEIGHTS u8x4, indices u16. Unused UVs dropped."""
import json, struct, sys
import numpy as np
CT = {5126: ('f4', 4), 5123: ('u2', 2), 5125: ('u4', 4), 5121: ('u1', 1), 5120: ('i1', 1), 5122: ('i2', 2)}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
UVK = 64.0   # world textures: tiled UVs are stored as snorm16 / 64 (runtime tiling = 64)
def run(src, dst, keep_uv=False, world=False):
    b = open(src, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + jl]); bin0 = b[28 + jl:]
    def read(ai):
        a = j['accessors'][ai]; bv = j['bufferViews'][a['bufferView']]; dt, sz = CT[a['componentType']]; n = NC[a['type']]; off = bv.get('byteOffset', 0) + a.get('byteOffset', 0); st = bv.get('byteStride', sz * n)
        raw = np.frombuffer(bin0, np.uint8, st * (a['count'] - 1) + sz * n, off)
        idx = (np.arange(a['count'])[:, None] * st + np.arange(sz * n)[None]); return np.frombuffer(raw[idx].tobytes(), dt).reshape(a['count'], n)
    out = bytearray(); views = []; acc = []
    def add(arr, ct, typ, norm=False, target=34962, mm=False):
        while len(out) % 4: out.append(0)
        v = {'buffer': 0, 'byteOffset': len(out), 'byteLength': arr.nbytes}
        if target: v['target'] = target
        if target == 34962: v['byteStride'] = arr.nbytes // len(arr)
        out.extend(arr.tobytes()); views.append(v); a = {'bufferView': len(views) - 1, 'componentType': ct, 'count': len(arr), 'type': typ}
        if norm: a['normalized'] = True
        if mm: a['min'] = [float(x) if ct == 5126 else int(x) for x in arr.min(0)]; a['max'] = [float(x) if ct == 5126 else int(x) for x in arr.max(0)]
        acc.append(a); return len(acc) - 1
    nodes = {}
    for i, nd in enumerate(j['nodes']):
        if 'mesh' in nd: nodes.setdefault(nd['mesh'], []).append(i)
    skinned = {nd['mesh'] for nd in j['nodes'] if 'skin' in nd and 'mesh' in nd}
    for mi, m in enumerate(j['meshes']):
        ns = nodes.get(mi, []); name = j['nodes'][ns[0]].get('name', '') if ns else ''
        # a node with children keeps float positions (scale would leak to them)
        q = mi not in skinned and len(ns) == 1 and 'rotation' not in j['nodes'][ns[0]] and not j['nodes'][ns[0]].get('children') and not name.startswith(('Terrain', 'Inst_'))
        if q:
            allp = np.concatenate([read(p['attributes']['POSITION']) for p in m['primitives']]); lo, hi = allp.min(0), allp.max(0); cen = (lo + hi) / 2; half = float(max(1e-4, ((hi - lo) / 2).max()))
            nd = j['nodes'][ns[0]]
            if any(abs(c) > 1e-6 for c in cen) and nd.get('extras', {}).get('pivot'): cen = cen * 0
            # keep the node origin (pivot): positions are scaled about it, uniform scale only
            half = float(np.abs(allp).max()); S = nd.get('scale', [1, 1, 1]); nd['scale'] = [float(s * half) for s in S]
        for p in m['primitives']:
            na = {}
            for k, ai in p['attributes'].items():
                arr = read(ai)
                if k == 'COLOR_0':
                    f = arr.astype(float) / (65535 if arr.dtype == np.uint16 else 255 if arr.dtype == np.uint8 else 1)
                    if f.shape[1] == 3: f = np.c_[f, np.ones(len(f))]
                    na[k] = add(np.clip(np.round(f * 255), 0, 255).astype(np.uint8), 5121, 'VEC4', True)
                elif k == 'NORMAL': na[k] = add(np.c_[np.clip(np.round(arr * 127), -127, 127), np.zeros(len(arr))].astype(np.int8), 5120, 'VEC4', True)
                elif k == 'POSITION' and q: na[k] = add(np.c_[np.clip(np.round(arr / half * 32767), -32767, 32767), np.zeros(len(arr))].astype(np.int16), 5122, 'VEC4', True, mm=True)
                elif k == 'POSITION': na[k] = add(arr.astype('f4'), 5126, 'VEC3', mm=True)
                elif k.startswith('TEXCOORD'):
                    if k == 'TEXCOORD_0' and not keep_uv: continue
                    if world:
                        t = name.split('__')
                        if k == 'TEXCOORD_0' and (len(t) < 3 or t[2] == 'none'): continue
                        if k == 'TEXCOORD_1' and (len(t) < 4 or t[3] != 'lm'): continue
                        if k == 'TEXCOORD_0' and t[2] != 'signs': na[k] = add(np.clip(np.round(arr / UVK * 32767), -32767, 32767).astype(np.int16), 5122, 'VEC2', True); continue
                    if arr.min() >= 0 and arr.max() <= 1: na[k] = add(np.round(arr * 65535).astype(np.uint16), 5123, 'VEC2', True)
                    else: na[k] = add(arr.astype('f4'), 5126, 'VEC2')
                elif k == 'JOINTS_0': na[k] = add(arr.astype(np.uint8), 5121, 'VEC4')
                elif k == 'WEIGHTS_0':
                    w = arr.astype(float); w /= np.maximum(w.sum(1, keepdims=True), 1e-9); u = np.floor(w * 255).astype(int); u[np.arange(len(u)), w.argmax(1)] += 255 - u.sum(1); na[k] = add(u.astype(np.uint8), 5121, 'VEC4', True)
            p['attributes'] = na
            if 'indices' in p:
                ix = read(p['indices']); u16 = ix.max() < 65535; p['indices'] = add(ix.astype(np.uint16 if u16 else np.uint32), 5123 if u16 else 5125, 'SCALAR', target=34963)
    for sk in j.get('skins', []):
        if 'inverseBindMatrices' in sk: sk['inverseBindMatrices'] = add(read(sk['inverseBindMatrices']).astype('f4'), 5126, 'MAT4', target=None)
    j['accessors'] = acc; j['bufferViews'] = views
    while len(out) % 4: out.append(0)
    j['buffers'] = [{'byteLength': len(out)}]
    for k in ('extensionsUsed', 'extensionsRequired'): j[k] = sorted(set(j.get(k, []) + ['KHR_mesh_quantization']))
    for k in ('images', 'textures', 'samplers', 'animations'): j.pop(k, None)
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
    open(dst, 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(out)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(out), 0x004E4942) + bytes(out))
if __name__ == '__main__':
    import os
    run(sys.argv[1], sys.argv[2], '--uv' in sys.argv); print(os.path.basename(sys.argv[1]), os.path.getsize(sys.argv[1]) // 1024, '->', os.path.getsize(sys.argv[2]) // 1024, 'KB')
