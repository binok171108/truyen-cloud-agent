"""figlib: textured story figures (headless Blender, bpy 5 + scikit-image), kit coords: x right, y up, z toward the camera, metres.
A figure = PARTS. Each part is one signed-distance shape (smooth union of masses, optional carve and surface relief) meshed by marching cubes,
decimated, unwrapped and PAINTED PER TEXEL from an object-space colour function into one 1024 px WebP texture. Parts overlap instead of being
welded, so every material border (hair / skin, sleeve / arm) is a crisp geometric edge, and eyes, stitches, hair shine and patterns are texture detail,
not vertex colour. Same 9-joint kit rig (root spine head armA armB legA legB mouth eyes), rest rotation 0.
"""
import sys, os, io, json, struct, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
from PIL import Image, ImageFilter

# ───────── shapes
def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * 0.25
def field(prims, k=0.0, carve=(), kc=0.006, disp=None, clip=None):
    """one part: prims = [prim | (prim, k)], carve = prims cut away, disp(P) = relief in metres (+ = outward)"""
    P0 = []
    for p in prims:
        if isinstance(p, tuple): P0 += [(q, p[1]) for q in flat(p[0])]
        else: P0 += [(q, k) for q in flat(p)]
    def f(P):
        d = None
        for q, kk in P0:
            e = q['sdf'](P); d = e if d is None else smin(d, e, kk)
        for c in flat(list(carve)): d = -smin(-d, c['sdf'](P), kc)
        if disp is not None: d = d - disp(P)
        if clip is not None: d = np.maximum(d, clip(P))
        return d
    f.prims = P0; return f
def sdf(fn): return dict(sdf=fn)
def lock(pts, r0, r1=0.002, n=6, flat_=1.0, axis=None):
    """a tapering lock of hair through points; r0 at the root, swelling a little, r1 at the tip"""
    q = [tuple(p) for p in curve([tuple(p) for p in pts], n)]
    q = [np.array(p, float) for p in q]; m = len(q); out = []
    rr = [(r0 + (r1 - r0) * (i / (m - 1)) ** 1.7) * (1 + .22 * math.sin(math.pi * min(1, i / (m - 1) * 1.25))) for i in range(m)]
    return [cap(q[i], q[i + 1], rr[i], rr[i + 1]) for i in range(m - 1)]
def rcurve(pts, n=5):
    p = [np.array(q, float) for q in pts]; out = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]
        for k in range(n): t = k / n; out.append(0.5 * ((2*b) + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3))
    out.append(p[-1]); return out
def curve(pts, n=5): return [tuple(p) for p in rcurve(pts, n)]
def bow(c, w, h, d, yaw=0, tails=True, rz=0):
    """a tied ribbon bow, w = half width; faces +z before yaw"""
    c = np.array(c, float); R = rotm((0, yaw, rz)); at = lambda p: tuple(c + R @ np.array(p, float)); out = []
    for s in (-1, 1):
        out += [ell(at((s * w * .55, h * .10, 0)), w * .50, h * .62, d, (0, yaw, rz + s * 14)), ell(at((s * w * .22, 0, 0)), w * .26, h * .34, d * .9, (0, yaw, rz))]
        if tails: out += [cap(at((s * w * .10, -h * .2, 0)), at((s * w * .42, -h * 1.25, d * .2)), d * .62, d * .72)]
    out.append(ell(at((0, 0, d * .35)), w * .19, h * .34, d * 1.05, (0, yaw, rz))); return out

# ───────── one figure
BONES = ['root', 'spine', 'head', 'armA', 'armB', 'legA', 'legB', 'mouth', 'eyes']
class Fig:
    def __init__(self, name, J, tex=1024): self.name, self.J, self.parts, self.tex, self.k = name, J, [], tex, .66
    def part(self, name, f, color, bone='head', voxel=0.0019, tris=1000, density=1.0, ao=1.0, box=None, cull=True, tint=(.62, .50, .60), smooth=1, occl=True, weights=None):
        """bone: a joint name, or weights = fn(P) -> {joint: weight array}"""
        self.parts.append(dict(grp=getattr(self, 'grp', 0), name=name, f=f, color=color, bone=bone, voxel=voxel, tris=tris, density=density, ao=ao, box=box, cull=cull, tint=np.array(tint), smooth=smooth, occl=occl, weights=weights))
    def decal(self, name, base, shape, color, z=(0, 1), lift=0.0014, bulge=0.0, bone='eyes', voxel=0.0008, tris=260, density=3.0, box=None):
        """a thin raised skin on the front of part `base`: shape(x, y) = 2D signed distance; bulge = extra height in the middle"""
        bp = next(p for p in self.parts if p['name'] == base); fb = lambda P: bp['f'](P)
        def f(P):
            s = shape(P[:, 0], P[:, 1]); up = lift + bulge * np.sqrt(np.clip(-s / max(1e-6, bulge * 4 if bulge else 1), 0, 1)) if bulge else lift
            return np.maximum(np.maximum(fb(P) - up, s), -(fb(P) + 0.0035)) if True else None
        Fig.part(self, name, f, color, bone, voxel, tris, density, 0.0, box=box, cull=False, smooth=1, occl=False)

    def _bounds(self, p):
        if p['box'] is not None: return np.array(p['box'][0], float), np.array(p['box'][1], float)
        # coarse scan of the whole figure space
        R_ = getattr(self, 'reach', .24); g = np.linspace(-R_, R_, 49); gy = np.linspace(-.02, getattr(self, 'tall', .66), 69); X, Y, Z = np.meshgrid(g, gy, g, indexing='ij'); Q = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
        d = p['f'](Q); m = d < R_ * .05 + .002; q = Q[m]; return q.min(0) - R_ * .05, q.max(0) + R_ * .05
    def _mesh(self, p):
        from skimage import measure
        lo, hi = self._bounds(p); v = p['voxel']; n = np.ceil((hi - lo) / v).astype(int) + 1
        ax = [lo[i] + np.arange(n[i]) * v for i in range(3)]; D = np.empty(n, np.float32)
        for i0 in range(0, n[0], 24):
            X, Y, Z = np.meshgrid(ax[0][i0:i0 + 24], ax[1], ax[2], indexing='ij'); D[i0:i0 + 24] = p['f'](np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)).reshape(X.shape)
        V_, F_, _, _ = measure.marching_cubes(D, 0.0, spacing=(v, v, v)); V_ = V_ + lo
        me = bpy.data.meshes.new(p['name']); me.from_pydata([B(q) for q in V_], [], F_[:, ::-1].tolist()); me.validate(); me.update()
        ob = link(bpy.data.objects.new(p['name'], me)); activate(ob); smooth(ob, p['smooth'], .5)
        # normals must point outward
        P = K(V(ob)); nn = K(N(ob)); s = p['f'](P[:400] + nn[:400] * v) - p['f'](P[:400] - nn[:400] * v)
        if np.mean(s) < 0: ob.data.flip_normals()
        return ob
    def build(self, out, webp_q=84, shots=None):
        import time; t0 = time.time(); objs = []
        for i, p in enumerate(self.parts):
            ob = self._mesh(p); P = K(V(ob)); kn = K(N(ob))
            if p['tris'] is None: p['tris'] = float(np.clip(_area(ob) * 46000, 110, 2400))
            if p['cull']:           # faces buried in another part are never seen
                hid = np.zeros(len(P), bool)
                for q in self.parts:
                    if q is not p and q['occl'] and q.get('grp', 0) == p.get('grp', 0): hid |= q['f'](P) < -0.0045
                bm = bmesh.new(); bm.from_mesh(ob.data); bm.verts.ensure_lookup_table()
                bmesh.ops.delete(bm, geom=[f for f in bm.faces if all(hid[v.index] for v in f.verts)], context='FACES'); bm.to_mesh(ob.data); bm.free()
            if len(ob.data.polygons) == 0: bpy.data.objects.remove(ob); continue
            decimate(ob, min(1, p['tris'] * (1 if p['tris'] < 200 else self.k) / max(1, tris(ob)))); shade_smooth(ob); p['ob'] = ob; objs.append(ob)
            me = ob.data; at = me.attributes.new('pid', 'INT', 'FACE'); at.data.foreach_set('value', np.full(len(me.polygons), i, np.int32))
            # unwrap on its own, then scale by texel density; packing keeps the relative scale
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(80), island_margin=0.0, scale_to_bounds=False, correct_aspect=False); bpy.ops.object.mode_set(mode='OBJECT')
            self._density(ob, p['density'])
            P = K(V(ob)); W = p['weights'](P) if p['weights'] else {p['bone']: np.ones(len(P))}
            for b, w in W.items():
                vg = ob.vertex_groups.new(name=b); w = np.round(np.clip(w, 0, 1), 2)
                for val in np.unique(w[w > 0.02]): vg.add(np.nonzero(w == val)[0].tolist(), float(val), 'REPLACE')
        body = join(objs, self.name); activate(body)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
        bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=getattr(self, 'le', 0.004)); bpy.ops.object.mode_set(mode='OBJECT')
        img = self._paint(body); self.image = img; tmp = out[:-4] + '.png'; img.save(tmp)
        mat = bpy.data.materials.new(self.name + '-painted'); mat.use_nodes = True; nt = mat.node_tree; bs = nt.nodes.get('Principled BSDF'); bs.inputs['Roughness'].default_value = .8
        tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = bpy.data.images.load(tmp); nt.links.new(tn.outputs['Color'], bs.inputs['Base Color']); body.data.materials.clear(); body.data.materials.append(mat)
        if getattr(self, 'static', None): return self._export_static(body, out, img, webp_q, t0)
        for a in ('pid',):
            if a in body.data.attributes: body.data.attributes.remove(body.data.attributes[a])
        ad = bpy.data.armatures.new(self.name + '_rig'); arm = link(bpy.data.objects.new(self.name + '_rig', ad)); activate(arm); bpy.ops.object.mode_set(mode='EDIT'); eb = {}
        for j in getattr(self, 'bones', BONES):
            par, pos = self.J[j]; b = ad.edit_bones.new(j); b.head = B(pos); b.tail = B((pos[0], pos[1] + .03, pos[2])); b.roll = 0
            if par: b.parent = eb[par]
            eb[j] = b
        bpy.ops.object.mode_set(mode='OBJECT'); body.parent = arm; m = body.modifiers.new('Armature', 'ARMATURE'); m.object = arm
        for o in bpy.context.view_layer.objects: o.select_set(o in (arm, body))
        raw = out[:-4] + '.raw.glb'
        bpy.ops.export_scene.gltf(filepath=raw, export_format='GLB', use_selection=True, export_yup=True, export_vertex_color='NONE', export_materials='EXPORT', export_image_format='AUTO', export_skins=True, export_animations=False, export_normals=True, export_texcoords=True)
        kb = squeeze(raw, out, img, webp_q); os.remove(raw)
        print('FIG', self.name, 'tris', tris(body), 'KB', kb, f'{time.time()-t0:.1f}s', flush=True); return arm
    def _export_static(self, body, out, img, q, t0):
        import time; pid = np.empty(len(body.data.polygons), np.int32); body.data.attributes['pid'].data.foreach_get('value', pid); g = np.array([p.get('grp', 0) for p in self.parts])[pid]; objs = []
        for i, nm in enumerate(self.static):
            ob = body.copy(); ob.data = body.data.copy(); ob.name = nm; link(ob); bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
            bmesh.ops.delete(bm, geom=[bm.faces[k] for k in np.nonzero(g != i)[0]], context='FACES'); bm.to_mesh(ob.data); bm.free(); ob.data.attributes.remove(ob.data.attributes['pid']); ob.vertex_groups.clear(); objs.append(ob); print('   ', nm, tris(ob), 'tris')
        for o in bpy.context.view_layer.objects: o.select_set(o in objs)
        raw = out[:-4] + '.raw.glb'
        bpy.ops.export_scene.gltf(filepath=raw, export_format='GLB', use_selection=True, export_yup=True, export_vertex_color='NONE', export_materials='EXPORT', export_image_format='AUTO', export_skins=False, export_animations=False, export_normals=True, export_texcoords=True)
        print('SET', self.name, 'KB', squeeze(raw, out, img, q), f'{time.time()-t0:.1f}s', flush=True); os.remove(raw); return objs
    def obj(self, name):
        """start the next object of a static set (its own node, origin on the ground at 0,0,0)"""
        if not hasattr(self, 'static') or self.static is None: self.static = []
        self.static.append(name); self.grp = len(self.static) - 1
    def _density(self, ob, k):
        me = ob.data; uv = me.uv_layers.active.data; a = np.empty(len(uv) * 2); uv.foreach_get('uv', a); a = a.reshape(-1, 2)
        co = V(ob); lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv)
        T = _loop_tris(me); p3 = co[lv[T]]; A3 = np.linalg.norm(np.cross(p3[:, 1] - p3[:, 0], p3[:, 2] - p3[:, 0]), axis=1).sum(); u = a[T]
        A2 = np.abs((u[:, 1, 0] - u[:, 0, 0]) * (u[:, 2, 1] - u[:, 0, 1]) - (u[:, 2, 0] - u[:, 0, 0]) * (u[:, 1, 1] - u[:, 0, 1])).sum()
        a *= math.sqrt(A3 / max(A2, 1e-12)) * k; uv.foreach_set('uv', a.ravel())
    def _paint(self, ob):
        me = ob.data; S = self.tex * 2; co = K(V(ob)); no = K(N(ob)); lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv)
        a = np.empty(len(me.loops) * 2); me.uv_layers.active.data.foreach_get('uv', a); uv = a.reshape(-1, 2) * S; T = _loop_tris(me)
        pid = np.empty(len(me.polygons), np.int32); me.attributes['pid'].data.foreach_get('value', pid); tp = np.empty(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get('polygon_index', tp); tid = pid[tp]
        I, Bc, TI = [], [], []
        for t in range(len(T)):
            q = uv[T[t]]; x0, y0 = np.floor(q.min(0) - 1).astype(int); x1, y1 = np.ceil(q.max(0) + 1).astype(int); x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, S - 1), min(y1, S - 1)
            d = (q[1, 0] - q[0, 0]) * (q[2, 1] - q[0, 1]) - (q[2, 0] - q[0, 0]) * (q[1, 1] - q[0, 1])
            if abs(d) < 1e-9 or x1 < x0 or y1 < y0: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5); gx, gy = gx.ravel(), gy.ravel()
            b1 = ((gx - q[0, 0]) * (q[2, 1] - q[0, 1]) - (q[2, 0] - q[0, 0]) * (gy - q[0, 1])) / d; b2 = ((q[1, 0] - q[0, 0]) * (gy - q[0, 1]) - (gx - q[0, 0]) * (q[1, 1] - q[0, 1])) / d; b0 = 1 - b1 - b2
            e = 0.8 / math.sqrt(abs(d)) ; ok = (b0 > -e) & (b1 > -e) & (b2 > -e)
            if not ok.any(): continue
            I.append((gy[ok].astype(int)) * S + gx[ok].astype(int)); Bc.append(np.stack([b0[ok], b1[ok], b2[ok]], 1)); TI.append(np.full(ok.sum(), t))
        I = np.concatenate(I); Bc = np.concatenate(Bc); TI = np.concatenate(TI); vi = lv[T[TI]]
        P = np.einsum('ij,ijk->ik', Bc, co[vi]); n = np.einsum('ij,ijk->ik', Bc, no[vi]); n /= np.maximum(1e-9, np.linalg.norm(n, axis=1, keepdims=True)); pt = tid[TI]
        # occlusion on the mesh vertices, from every solid part
        occ = np.zeros(len(co)); vp = np.zeros(len(co), np.int32); vp[lv[T].ravel()] = np.repeat(tid, 3); vg_ = np.array([p.get('grp', 0) for p in self.parts])[vp]
        for g_ in np.unique(vg_):
          m_ = vg_ == g_; solid_ = [p['f'] for p in self.parts if p['occl'] and p.get('grp', 0) == g_]
          if not solid_: continue
          for h, w in ((.004, .30), (.010, .30), (.022, .25), (.045, .15)):
              q = co[m_] + no[m_] * h; d = np.min(np.stack([f(q) for f in solid_], 1), 1); occ[m_] += w * np.clip(1 - d / h, 0, 1)
        occ = np.clip((occ - .10) / .8, 0, 1); oc = np.einsum('ij,ij->i', Bc, occ[vi])
        C = np.zeros((len(P), 3))
        for i, p in enumerate(self.parts):
            m = pt == i
            if not m.any(): continue
            c = np.asarray(colfn(p['color'])(P[m], n[m]), float); o = np.clip(oc[m] * p['ao'], 0, 1)[:, None]
            c = c * (1 - o * (1 - p['tint'])); c = c * (0.955 + 0.045 * n[m][:, 1:2]); C[m] = c
        im = np.zeros((S * S, 3)); has = np.zeros(S * S, bool); im[I] = np.clip(C, 0, 1); has[I] = True; im = im.reshape(S, S, 3); has = has.reshape(S, S)
        from scipy import ndimage as ndi
        ix = ndi.distance_transform_edt(~has, return_distances=False, return_indices=True); im = im[ix[0], ix[1]]     # bleed island colours outward: no seams in the mip levels
        im = (im.reshape(S // 2, 2, S // 2, 2, 3).mean((1, 3)) * 255 + .5).astype(np.uint8); print('   texels used', f'{has.mean():.0%}', flush=True)
        return Image.fromarray(im[::-1])
def _area(ob): return sum(p.area for p in ob.data.polygons)
def _loop_tris(me):
    me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, np.int64); me.loop_triangles.foreach_get('loops', t); return t.reshape(-1, 3)

# ───────── small GLB: WebP texture, 8/16-bit attributes (4 components: WebGPU has no 3-component 8/16-bit formats)
def squeeze(src, dst, img, q=88):
    b = open(src, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + jl]); bin0 = b[28 + jl:]
    CT = {5126: ('f4', 4), 5123: ('u2', 2), 5125: ('u4', 4), 5121: ('u1', 1)}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
    def read(ai):
        a = j['accessors'][ai]; bv = j['bufferViews'][a['bufferView']]; dt, sz = CT[a['componentType']]; n = NC[a['type']]; return np.frombuffer(bin0, dt, a['count'] * n, bv.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(a['count'], n)
    out = bytearray(); views, acc = [], []
    def raw(data, target=None, stride=None):
        while len(out) % 4: out.append(0)
        v = dict(buffer=0, byteOffset=len(out), byteLength=len(data)); out.extend(data)
        if target: v['target'] = target
        if stride: v['byteStride'] = stride
        views.append(v); return len(views) - 1
    def add(arr, ct, typ, norm=False, target=34962, mm=False):
        a = dict(bufferView=raw(arr.tobytes(), target, arr.nbytes // len(arr) if target == 34962 else None), componentType=ct, count=len(arr), type=typ)
        if norm: a['normalized'] = True
        if mm: a['min'] = [float(x) for x in arr.min(0)]; a['max'] = [float(x) for x in arr.max(0)]
        acc.append(a); return len(acc) - 1
    for m in j['meshes']:
        for p in m['primitives']:
            A = p['attributes']; na = dict(POSITION=add(read(A['POSITION']).astype('<f4'), 5126, 'VEC3', mm=True)); n = read(A['NORMAL']); na['NORMAL'] = add(np.c_[np.round(np.clip(n, -1, 1) * 127), np.zeros(len(n))].astype('i1'), 5120, 'VEC4', True)
            na['TEXCOORD_0'] = add(np.round(np.clip(read(A['TEXCOORD_0']), 0, 1) * 65535).astype('<u2'), 5123, 'VEC2', True); 
            if 'JOINTS_0' not in A: ix = read(p['indices']).ravel(); p['indices'] = add(ix.astype('<u2') if ix.max() < 65535 else ix.astype('<u4'), 5123 if ix.max() < 65535 else 5125, 'SCALAR', target=34963); p['attributes'] = na; continue
            na['JOINTS_0'] = add(read(A['JOINTS_0']).astype('u1'), 5121, 'VEC4')
            w = read(A['WEIGHTS_0']).astype(float); w = np.round(w / w.sum(1, keepdims=True) * 255); w[np.arange(len(w)), w.argmax(1)] += 255 - w.sum(1); na['WEIGHTS_0'] = add(w.astype('u1'), 5121, 'VEC4', True)
            ix = read(p['indices']).ravel(); p['indices'] = add(ix.astype('<u2') if ix.max() < 65535 else ix.astype('<u4'), 5123 if ix.max() < 65535 else 5125, 'SCALAR', target=34963); p['attributes'] = na
    for s in j.get('skins', []): s['inverseBindMatrices'] = add(read(s['inverseBindMatrices']).astype('<f4'), 5126, 'MAT4', target=None)
    f = io.BytesIO(); img.save(f, 'WEBP', quality=q, method=6); iv = raw(f.getvalue())
    j['images'] = [dict(bufferView=iv, mimeType='image/webp', name=j['meshes'][0].get('name', 'fig') + '_painted')]; j['textures'] = [dict(sampler=0, extensions=dict(EXT_texture_webp=dict(source=0)))]; j['samplers'] = [dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)]
    j['accessors'], j['bufferViews'] = acc, views; j['extensionsUsed'] = ['KHR_mesh_quantization', 'EXT_texture_webp']; j['extensionsRequired'] = ['KHR_mesh_quantization', 'EXT_texture_webp']
    while len(out) % 4: out.append(0)
    j['buffers'] = [dict(byteLength=len(out))]; js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
    open(dst, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(js) + len(out)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(out), 0x004E4942) + bytes(out)); return round((28 + len(js) + len(out)) / 1024)

# ───────── paint helpers (colours are sRGB 0..1)
def over(c, col, a):
    col = hexrgb(col) if isinstance(col, str) else col; a = np.clip(np.asarray(a, float), 0, 1)[:, None]; return c * (1 - a) + col * a
def soft(d, w): return ss(-d, -w, w)          # signed distance -> coverage with a soft edge of half width w
def e2(x, y, cx, cy, rx, ry, rot=0):
    a = math.radians(rot); u = (x - cx) * math.cos(a) + (y - cy) * math.sin(a); v = -(x - cx) * math.sin(a) + (y - cy) * math.cos(a); k0 = np.sqrt((u / rx) ** 2 + (v / ry) ** 2); k1 = np.sqrt((u / rx ** 2) ** 2 + (v / ry ** 2) ** 2); return k0 * (k0 - 1) / np.maximum(k1, 1e-9)
def seg2(x, y, pts, w0, w1=None):
    """distance to a brush stroke through points, width w0 -> w1"""
    w1 = w0 if w1 is None else w1; pts = [p for p in curve([(a, b, 0) for a, b in pts], 6)]; m = len(pts) - 1; d = np.full(len(x), 1e9)
    for i in range(m):
        a, b = np.array(pts[i][:2]), np.array(pts[i + 1][:2]); ab = b - a; t = np.clip(((x - a[0]) * ab[0] + (y - a[1]) * ab[1]) / max(1e-12, ab @ ab), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - t * ab[0], y - a[1] - t * ab[1]) - (w0 + (w1 - w0) * (i + t) / m))
    return d
def hair_paint(base, dark, shine, crown, freq=26, band=(.62, .10), seed=1, shine_amt=.6):
    """painted strands that flow down from the crown, darker roots and tips, and a soft broken ring of light"""
    crown = np.array(crown, float)
    def f(P, n):
        q = P - crown; ph = np.arctan2(q[:, 0], q[:, 2]); r = np.linalg.norm(q, axis=1); el = np.arccos(np.clip(q[:, 1] / np.maximum(r, 1e-6), -1, 1)) / math.pi
        s = nz3(np.stack([np.cos(ph) * freq * .16, np.sin(ph) * freq * .16, q[:, 1] * 6], 1), 1, seed, 3); s2 = nz3(np.stack([np.cos(ph) * freq * .5, np.sin(ph) * freq * .5, q[:, 1] * 9], 1), 1, seed + 5, 2)
        c = mix(base, dark, ss(s * .7 + s2 * .5, -.05, .85) * .75); c = mix(c, dark, ss(el, .72, 1.0) * .35)
        b0, bw = band; wob = nz3(np.stack([np.cos(ph) * freq * .4, np.sin(ph) * freq * .4, ph * 0], 1), 1, seed + 9, 2) * .045; g = np.exp(-((n[:, 1] - b0 + wob * 2) / bw) ** 2) * ss(s2 + s * .3, -.55, .25)
        return mix(c, shine, g * shine_amt)
    return f
def cloth(base, dark=None, weave=.02, freq=900, seed=3):
    d = dark or mix(base, '#5a3f66', np.array([.25]))[0]
    return lambda P, n: mix(base, d, ss(nz3(P, 42, seed, 2), .1, 1.0) * .35) * (1 + weave * np.sin(P[:, 0:1] * freq) * np.sin(P[:, 1:2] * freq))

# ───────── faces shared by every figure
def eye_parts(F, cx, cy, rx, ry, dark, mid, light, ink='#33222c', lash=True, rim=None, wing=1.0, bulge=.0012, lift=.0013, base='head', lid=0.0, lidcol=None):
    """two painted eyes: dark top -> glowing lower iris, pupil, two glints, thick soft upper lash with a small wing"""
    for s in (-1, 1):
        x0 = s * cx
        L = [(x0 - s * rx * .98, cy + ry * .34), (x0 - s * rx * .55, cy + ry * .90), (x0 + s * rx * .12, cy + ry * 1.10), (x0 + s * rx * .78, cy + ry * .80), (x0 + s * rx * 1.16, cy + ry * .34)]
        W1 = [(x0 + s * rx * .80, cy + ry * .74), (x0 + s * rx * 1.30, cy + ry * .74), (x0 + s * rx * 1.55 * (wing or 1), cy + ry * .98)]
        rr = 1.13 if rim else 1.0
        def shape(x, y, L=L, W1=W1, x0=x0):
            d = e2(x, y, x0, cy, rx * rr, ry * rr)
            if lash: d = np.minimum(d, seg2(x, y, L, rx * .10, rx * .17))
            if lash and wing: d = np.minimum(d, seg2(x, y, W1, rx * .13, rx * .035))
            return d
        def col(P, n, x0=x0, s=s, L=L, W1=W1):
            x, y = P[:, 0], P[:, 1]; w = .00035; v = (y - cy) / ry
            c = mix(light, mid, ss(v, -.85, -.10)); c = mix(c, dark, ss(v, -.05, .75))
            c = over(c, dark, soft(e2(x, y, x0, cy + ry * .06, rx * .50, ry * .54), w * 2.4) * .85)                                     # pupil
            c = over(c, dark, ss(e2(x, y, x0, cy, rx, ry), -rx * .20, -rx * .02) * .75)                                                     # outer ring
            c = over(c, light, soft(np.maximum(e2(x, y, x0, cy - ry * .10, rx * .74, ry * .76), -e2(x, y, x0, cy + ry * .10, rx * .80, ry * .74)), w * 2) * .9)   # crescent of light
            if rim: c = over(c, rim, ss(e2(x, y, x0, cy, rx, ry), -.0002, .0006))
            if lid: c = over(c, lidcol, soft((cy + ry * (1 - 2 * lid)) - y + 6 * (x - x0) ** 2 / rx * .0 , w * 2)); c = over(c, ink, soft(np.abs(y - (cy + ry * (1 - 2 * lid))) - ry * .07, w * 1.5))
            c = over(c, '#ffffff', soft(e2(x, y, x0 - rx * .30, cy + ry * .40, rx * .36, ry * .30, 20), w))                                 # glints: same side on both eyes = one light
            c = over(c, '#ffffff', soft(e2(x, y, x0 + rx * .40, cy - ry * .42, rx * .16, ry * .13), w) * .95)
            if lash: c = over(c, ink, soft(seg2(x, y, L, rx * .10, rx * .17), w))
            if lash and wing: c = over(c, ink, soft(seg2(x, y, W1, rx * .13, rx * .035), w))
            return c
        F.decal('eye', base, shape, col, lift=lift, bulge=bulge, bone='eyes', box=((x0 - rx * 1.9, cy - ry * 1.4, -.02 if base=="star" else .002), (x0 + rx * 1.9, cy + ry * 1.5, .24)))

def mouth_part(F, y, w, h, lip='#c9566a', inside='#8e3346', tongue='#f08a94', base='head', ink='#7a3040'):
    """a small open smile; the kit stretches it when the character talks"""
    def shape(x, yy): return np.maximum(e2(x, yy, 0, y, w, h), yy - (y + h * .22) - (x / w) ** 2 * h * .55)
    def col(P, n):
        x, yy = P[:, 0], P[:, 1]; c = np.tile(hexrgb(inside), (len(P), 1)); c = over(c, tongue, soft(e2(x, yy, 0, y - h * .95, w * .66, h * .62), .0004)); return over(c, ink, ss(shape(x, yy), -.0011, -.0003))
    F.decal('mouth', base, shape, col, lift=.0011, bone='mouth', tris=130, box=((-w * 1.5, y - h * 1.6, .02), (w * 1.5, y + h * 1.6, .24)))

def face_paint(skin, blush, eyes, brow=None, browpts=None, bl=(.052, .262, .016, .0095), nose=None, warm='#f2a58c', smile=None):
    """skin with a soft blush, warm ears / chin, painted brows"""
    def f(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .01; c = mix(skin, warm, ss(-n[:, 1], .15, 1) * .22)
        for s in (-1, 1): c = over(c, blush, np.exp(-(((x - s * bl[0]) / bl[2]) ** 2 + ((y - bl[1]) / bl[3]) ** 2) * 1.1) * .82 * fr)
        for s in (-1, 1):                                                       # three tiny blush strokes
            for k in (-1, 0, 1): c = over(c, mix(blush, '#d8506a', np.array([.45]))[0], soft(seg2(x, y, [(s * bl[0] + k * .0058 - .0012, bl[1] - .003), (s * bl[0] + k * .0058 + .0012, bl[1] + .003)], .0006), .0004) * .55 * fr)
        if browpts:
            for s in (-1, 1): c = over(c, brow, soft(seg2(x, y, [(s * a, b) for a, b in browpts], .0017, .0007), .0004) * fr)
        if nose: c = over(c, nose[2], np.exp(-(((x) / .006) ** 2 + ((y - nose[0]) / .0045) ** 2)) * nose[1] * fr)
        return c
    return f
def strands(crown, freq, amp, seed=1):
    crown = np.array(crown, float)
    def d(P): q = P - crown; ph = np.arctan2(q[:, 0], q[:, 2]); return amp * nz3(np.stack([np.cos(ph) * freq * .3, np.sin(ph) * freq * .3, q[:, 1] * 7], 1), 1, seed, 2)
    return d
