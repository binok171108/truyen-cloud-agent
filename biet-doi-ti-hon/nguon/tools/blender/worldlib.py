"""One seamless A Day Out world per chapter (headless Blender) -> world.glb + lightmap.webp + signs.webp + world.json.
Coordinates: kit coords, metres, RELATIVE TO THE CURRENT ZONE (x = 0 is the zone centre; z = 0.58 is the path, houses stand at z < -1.6, camera looks from +z).
    W = World('/path/chNN', zones=dict(a=0, b=12, c=24), theme='meadow', seed=3)
    W.zone('a'); W.house(...); W.room(...); W.tree(...); W.sign(...); W.mark('ban', x, y, z)
    W.finish()
Everything standing on the ground clears the grass under it and (when big) blocks walking: footprints, obstacles and grass mask are written for the runtime.
Pieces are low-poly painted meshes merged per zone + material; `W.clay(...)` adds a real sculpted piece.
"""
import claylib
from claylib import *
from claylib import _raw, _weights
import base64, io, time
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TRIM = '#fcf8f0'; TIMBER = '#c49464'; DARK = '#8e6656'; STONE = '#eee6d4'
TEXM = dict(plaster=2.0, clapboard=2.0, brick=1.6, stonewall=1.8, mudbrick=1.8, planks=1.7, tiles=1.7, slate=1.7, thatch=1.6, shingle=1.7, deck=1.8, dirt=2.2, cobble=1.6, floortile=1.3, bamboo=1.2, sand=2.4, paving=2.0, curvedtile=1.5, fabric=.9)

# terrain / leaf / grass / sky-line palettes. leaf = 4-stop canopy ramp (shade..crest); grass = tip..root
THEMES = {
 'meadow': dict(ground=['#84b844', '#9cd04e', '#6fa840'], far=['#66b064', '#94cc62'], hill=1.0, leaf=['#478a6a', '#6aa967', '#91c062', '#b8d979'], grass=['#c8e862', '#96cc4e', '#6bb046', '#468d46'], density=1.0, flowers=dict(pink=1, lavender=1, daisy=1, butter=1, blue=1), mount=['#94b4d8', '#b4cae8', '#e8f2fc'], bark=['#6a5668', '#96725a', '#b89478'], edge='#a8c468'),
 'spring': dict(ground=['#8cc054', '#aad864', '#78b04c'], far=['#74ba70', '#a6d878'], hill=.9, leaf=['#c86a98', '#ee98b8', '#fbbfd2', '#ffe4ec'], grass=['#d6ee7c', '#a4d65c', '#74b84e', '#4c944a'], density=.95, flowers=dict(pink=1.6, daisy=1.4, blue=.6), mount=['#a4b8e0', '#c4d2f0', '#f4f6ff'], bark=['#6a4e60', '#8e6a62', '#b08c80'], edge='#b4d078'),
 'autumn': dict(ground=['#b8b04a', '#d6c45c', '#98a044'], far=['#a8a858', '#d0b866'], hill=1.0, leaf=['#a8506a', '#dc7a4c', '#f2a44c', '#fbd070'], grass=['#f0dc7c', '#d2be5c', '#a8a24c', '#76844a'], density=.85, flowers=dict(butter=1, daisy=.6, lavender=.5), mount=['#9aa8d0', '#bcc4e4', '#eef0fa'], bark=['#5e4c64', '#86665c', '#a8886e'], edge='#d8b868'),
 'winter': dict(ground=['#e2ecf8', '#fbfcff', '#c6d8f0'], far=['#d4e2f4', '#f2f6fc'], hill=1.0, leaf=['#34607c', '#5a8ca8', '#b4cfe6', '#f2f8ff'], grass=['#f4f2ea', '#e2d2a6', '#c2a676', '#8e7656'], density=.07, flowers={}, mount=['#9cb6dc', '#c4d4ee', '#f6f9ff'], bark=['#545a78', '#7e7280', '#a89aa0'], edge='#cfdcec', snow=True),
 'desert': dict(ground=['#f0d59c', '#fbe6b8', '#e2bf84'], far=['#eccb90', '#f8e0ac'], hill=.6, leaf=['#3f8268', '#66a264', '#98bc60', '#c8d87c'], grass=['#dce07c', '#b4bc5c', '#8a9c50', '#6a8248'], density=.10, flowers=dict(butter=.3, pink=.2), mount=['#d8b08c', '#ecc8a0', '#fbe6c8'], bark=['#7c5c58', '#a47c5c', '#c8a078'], edge='#e8cc94'),
 'coast': dict(ground=['#8ec860', '#b4dc78', '#78b45c'], far=['#7cc4a0', '#a8dcb0'], hill=.35, leaf=['#2f8a72', '#54ac70', '#88cc68', '#c0e486'], grass=['#d2ee7a', '#9cd45c', '#6cb858', '#429250'], density=.8, flowers=dict(pink=.8, daisy=1, blue=1.2), mount=['#7cbccc', '#a4d4dc', '#d4eef0'], bark=['#6a5a68', '#96785e', '#bc9c78'], edge='#d8d490'),
 'alpine': dict(ground=['#7cb850', '#9cd062', '#64a44c'], far=['#5ca468', '#88c472'], hill=1.7, leaf=['#2e7468', '#4c9868', '#7cb868', '#acd488'], grass=['#c4e66c', '#8ccc58', '#5eac50', '#3c8850'], density=1.0, flowers=dict(blue=1.4, daisy=1.4, lavender=1), mount=['#8aa8d4', '#b0c8e8', '#fbfdff'], bark=['#5e5068', '#84685c', '#a88c78'], edge='#a0c070'),
 'olive': dict(ground=['#b4bc5e', '#d2d078', '#98ac54'], far=['#a0b46a', '#ccd084'], hill=1.1, leaf=['#4c7c68', '#7a9c70', '#acbe84', '#dce0ac'], grass=['#e4e08a', '#bcc466', '#90ac58', '#648e50'], density=.7, flowers=dict(lavender=1.8, butter=.8, pink=.4), mount=['#a4b0d4', '#c8cce4', '#f0f0f8'], bark=['#6e5c6c', '#94786a', '#b89c84'], edge='#d0c480'),
 'tropic': dict(ground=['#6cbc58', '#90d468', '#54a450'], far=['#50ac70', '#80cc7c'], hill=1.2, leaf=['#1f7c68', '#3ca464', '#74c85c', '#b4e474'], grass=['#bcee6c', '#80d458', '#50b050', '#308850'], density=1.0, flowers=dict(pink=1.6, butter=1, blue=.4), mount=['#6cb4b4', '#94ccc4', '#c8e8dc'], bark=['#6a5460', '#947058', '#b8946c'], edge='#b4c868'),
 'city': dict(ground=['#98c468', '#b4d880', '#84b45c'], far=['#8cc084', '#b0d494'], hill=.3, leaf=['#3f8a6c', '#66ac6c', '#94c868', '#c4e080'], grass=['#cce874', '#9cd05c', '#70b450', '#4a944c'], density=.55, flowers=dict(pink=1, butter=1, daisy=.6), mount=['#a8bcdc', '#c4d4ec', '#e8f0fa'], bark=['#625468', '#8c705e', '#b0907a'], edge='#c4c894'),
 'lavender': dict(ground=['#90b858', '#b0d070', '#7ca450'], far=['#84ac74', '#b0c884'], hill=1.0, leaf=['#4c8074', '#74a478', '#a4c480', '#d0dc9c'], grass=['#d8e484', '#a8c868', '#7cac58', '#548c54'], density=.7, flowers=dict(lavender=4.5, daisy=.5), mount=['#a4a8dc', '#c4c4ec', '#eeecfa'], bark=['#68586e', '#8e7068', '#b09480'], edge='#c8c088'),
 'savanna': dict(ground=['#e8cc78', '#f6e09a', '#d0b060'], far=['#dcc070', '#f0d890'], hill=.5, leaf=['#4c8a5c', '#7cac58', '#b0c85c', '#dce07c'], grass=['#fbe8a0', '#ecc868', '#c8a04c', '#a07c40'], density=.9, flowers=dict(butter=.6), mount=['#a4a8d0', '#c8c4e0', '#f0e4e8'], bark=['#6e5860', '#987058', '#bc9474'], edge='#f0d898'),
 'outback': dict(ground=['#e89c64', '#f4b880', '#d08050'], far=['#e0946c', '#f0b488'], hill=.5, leaf=['#5a8c80', '#88b094', '#b8d0a0', '#dce8b8'], grass=['#f0e0a0', '#d4c078', '#a8a060', '#788850'], density=.35, flowers=dict(butter=.5, daisy=.3), mount=['#c88c7c', '#e0a890', '#f4ccb0'], bark=['#8a7480', '#c4ac9c', '#f0e4d4'], edge='#f0b488'),
 'rainforest': dict(ground=['#5cac58', '#7cc864', '#489850'], far=['#4ca474', '#74c484'], hill=1.4, leaf=['#1c6c60', '#2f9468', '#5cbc5c', '#a0dc6c'], grass=['#a8e068', '#6cc454', '#409c4c', '#287848'], density=.85, flowers=dict(pink=.8, butter=.6), mount=['#74b4b8', '#9cd0c8', '#d0ece0'], bark=['#5c5060', '#84685c', '#a88c74'], edge='#8cb864'),
 'wetland': dict(ground=['#8cbc60', '#acd47c', '#74a858'], far=['#80b888', '#acd8a4'], hill=.3, leaf=['#3c8470', '#68ac70', '#9ccc70', '#cce88c'], grass=['#dcec84', '#a8cc60', '#74ac54', '#4c8c50'], density=.9, flowers=dict(blue=.9, pink=.6, daisy=.8), mount=['#94b8d4', '#b8d4e4', '#e4f0f4'], bark=['#685868', '#907460', '#b4987c'], edge='#b8cc84'),
 'mangrove': dict(ground=['#a8a878', '#c4c08c', '#8c9468'], far=['#74a884', '#a0cc9c'], hill=.25, leaf=['#2c7868', '#4ca068', '#80c464', '#bce080'], grass=['#c0dc74', '#8cbc58', '#5c9c50', '#407c48'], density=.3, flowers={}, mount=['#84b8c4', '#acd4d8', '#dcf0ec'], bark=['#6c5460', '#946c58', '#b88c6c'], edge='#c4bc8c'),
 'arctic': dict(ground=['#dfeaf6', '#fafcff', '#c4d8ee'], far=['#d0e0f2', '#eef4fc'], hill=.6, leaf=['#34607c', '#5a8ca8', '#b4cfe6', '#f2f8ff'], grass=['#f4f2ea', '#e2d2a6', '#c2a676', '#8e7656'], density=.02, flowers={}, mount=['#8cb0dc', '#b4d0ec', '#f8fbff'], bark=['#545a78', '#7e7280', '#a89aa0'], edge='#cfdcec', snow=True, beach=0),
 'reef': dict(ground=['#f0dcae', '#fbecc8', '#dcc494'], far=['#d4c8a4', '#ecdfbc'], hill=.8, leaf=['#2f8a72', '#54ac70', '#88cc68', '#c0e486'], grass=['#d2ee7a', '#9cd45c', '#6cb858', '#429250'], density=.5, flowers=dict(pink=.6, daisy=.5), mount=['#7cbccc', '#a4d4dc', '#d4eef0'], bark=['#6a5a68', '#96785e', '#bc9c78'], edge='#f0dcae'),
}

def _sbox(c, hx, hy, hz, rot):
    R_ = rotm(rot)
    def m(bm):
        v = [bm.verts.new(B(tuple(np.array(c) + R_ @ np.array([a*hx, b*hy, d*hz])))) for a in (-1,1) for b in (-1,1) for d in (-1,1)]
        for f in ((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): bm.faces.new([v[i] for i in f])
    return dict(mesh=m)
PZ = .44          # middle of the path; it is about 1.1 m wide, so grass and flowers show in front of it above the subtitles
def _uv0(o, name):   # an unused UV layer must be all zero: Blender's default per-face UVs would split every vertex on export
    u = o.data.uv_layers.get(name) or o.data.uv_layers.new(name=name, do_init=False); u.data.foreach_set('uv', np.zeros(len(o.data.loops)*2, np.float32))
def pathz(x): return PZ - math.sin(x * 0.25) * 0.06
def noise2(x, z, s=1.0, seed=0): return float(nz3(np.array([[x * s, 0, z * s]]), 1, seed)[0])

class World:
    def __init__(self, out, zones, theme='meadow', seed=1, path='stones', margin=13, ground=None, theme_over=None, name=None, meadow_z=(-14.0, 4.4)):
        reset(); self.out = out; self.zones = zones; self.zn = list(zones)[0]; self.x0 = 0.0; self.rs = random.Random(seed); self.seed = seed; self.name = name or os.path.basename(out)
        self.T = json.loads(json.dumps(THEMES[theme])); self.T.update(theme_over or {}); self.theme = theme; self.B = {}; self.trees = []; self.foot = []; self.obs = []; self.marks = {}; self.decks = []; self.signs = []; self.waters = []
        self.xmin = min(zones.values()) - margin; self.xmax = max(zones.values()) + margin; self.gfn = ground; self.pathkind = path; self.mz = meadow_z; self.n = 0; self.t0 = time.time(); self.no_path = []; self.seas = []; self._rp = 'roof'; self.shared = False
        os.makedirs(out + '/models', exist_ok=True); os.makedirs(out + '/textures', exist_ok=True)
    # ── bookkeeping
    def zone(self, z, x=0.0):
        """following pieces belong to zone z; coordinates are relative to its centre"""
        self.zn = z; self.x0 = self.zones[z] if z != 'all' else x; return self
    def clear(self, x0, x1, z0, z1): self.foot.append((self.x0 + x0, self.x0 + x1, z0, z1))           # no grass here
    def block(self, x, z, hx, hz=None, yaw=0, id=None):                                                  # walkers go round this
        self.n += 1; i = id or f'o{self.n}'
        self.obs.append(dict(id=i, kind='circle', x=round(self.x0 + x, 3), z=round(z, 3), r=round(hx, 3)) if hz is None else dict(id=i, kind='obb', x=round(self.x0 + x, 3), z=round(z, 3), hx=round(hx, 3), hz=round(hz, 3), yawDeg=yaw))
    def deck(self, x0, x1, z0, z1, y): self.decks.append([round(self.x0 + x0, 3), round(self.x0 + x1, 3), z0, z1, y])   # raised floor people stand on
    def mark(self, name, x, y, z): self.marks[name] = [round(self.x0 + x, 3), round(y, 3), round(z, 3)]                    # world anchor for props
    def sea(self, x0, x1, sand=('#f0dcae', '#fbecc8', '#d8c498')):
        """this stretch (zone-local x0..x1) lies on the sea floor: sand instead of grass, no path, no trees; heads there get an air bubble. Use a sea mood for its scene"""
        self.seas.append((self.x0 + x0, self.x0 + x1, sand)); self.foot.append((self.x0 + x0, self.x0 + x1, -60, 20))
    def insea(self, wx, m=0): return any(a - m < wx < b + m for a, b, _ in self.seas)
    def h(self, x, z):
        """ground height at WORLD x,z"""
        T = self.T; b = float(ss(-z, 7.6, 22)); y = b * T['hill'] * .62 * (1.4 + 1.1 * math.sin(x*.11 + .7 + self.seed) + .7 * math.sin(x*.23 + 2.1*self.seed)) + float(ss(-z, 22, 42)) * T['hill'] * .5 * (3.2 + 2*math.sin(x*.07 + 1.3))
        d = max(self.xmin + 7 - x, x - self.xmax + 7, 0); y += float(ss(d, 3, 20)) * (1.1 + .7*math.sin(z*.2 + x*.05)) * T['hill'] * (1 - float(ss(z, 0, 6))*.6); y -= float(ss(z, 5.5, 13)) * .5
        if self.gfn: y = self.gfn(x, z, y)
        for (x0, x1, z0, z1, wy, sh) in self.waters:
            dx = max(x0 - x, x - x1, 0); dz = max(z0 - z, z - z1, 0); dd = math.hypot(dx, dz); y = min(y, wy - .5 + (y - wy + .5) * float(ss(dd, .0, sh)))
        return y
    # ── geometry in
    def _keep(self, ob, prof, tex, bake=True, zone=None): self.B.setdefault((zone or self.zn, prof, tex or 'none', bake), []).append(ob); return ob
    def _place(self, ob, at, yaw=0, scale=1.0):
        M = Matrix.Translation(Vector(B((self.x0 + at[0], at[1], at[2])))) @ Matrix.Rotation(math.radians(yaw), 4, 'Z') @ Matrix.Scale(scale, 4); ob.data.transform(M); ob.data.update()
    def add(self, prims, col, prof='prop', tex=None, at=(0, 0, 0), yaw=0, scale=1.0, smooth_=None, res=.42, bake=True, ao=0.0, two=False):
        """claylib masses as light painted meshes (no remesh). prof: prop architecture trim roof stone wood foliage distant glow"""
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        me = bpy.data.meshes.new('w'); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new('w', me)); self.n += 1
        P = K(V(ob)); kn = K(N(ob)); c = colfn(col)(P, kn); self._col(ob, c); self._place(ob, at, yaw, scale)
        for f in me.polygons: f.use_smooth = True
        if smooth_ is not False: me.set_sharp_from_angle(angle=math.radians(38 if smooth_ is None else smooth_))
        if tex: self._uv(ob, tex)
        return self._keep(ob, prof, tex, bake and prof not in ('glow', 'foliage', 'clear'))
    def _col(self, ob, c):
        me = ob.data
        for a in list(me.color_attributes): me.color_attributes.remove(a)
        c = np.clip(np.asarray(c, float), 0, 1); ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color_srgb', np.c_[c, np.ones(len(c))].ravel()); me.color_attributes.active_color = ca
    def _uv(self, ob, tex, su=None):
        me = ob.data; s = 1 / TEXM.get(tex, 2.0) if su is None else su; uvl = me.uv_layers.new(name='UVMap'); co = K(V(ob)); u = np.zeros((len(me.loops), 2))
        for p in me.polygons:
            n = p.normal; vi = [me.loops[l].vertex_index for l in p.loop_indices]; q = co[vi]
            if abs(n.z) > .72: a = np.stack([q[:, 0], q[:, 2]], 1)
            elif abs(n.x) > abs(n.y): a = np.stack([q[:, 2], q[:, 1]], 1)
            else: a = np.stack([q[:, 0], q[:, 1] if abs(n.z) < .35 else np.hypot(q[:, 1], q[:, 2])*np.sign(q[:, 1])], 1)
            u[list(p.loop_indices)] = a * s
        uvl.data.foreach_set('uv', u.ravel())
    def mesh(self, verts, faces, col, prof='prop', tex=None, uvs=None, bake=True, smooth_=False, flip_to=None, zone=None):
        """raw mesh, zone-relative kit coords; flip_to = direction faces should look at"""
        me = bpy.data.meshes.new('m'); me.from_pydata([B((self.x0 + v[0], v[1], v[2])) for v in verts], [], faces); me.update(); ob = link(bpy.data.objects.new('m', me))
        if flip_to is not None:
            d = Vector(B(flip_to))
            for f in me.polygons:
                if f.normal.dot(d) < 0: f.flip()
            me.update()
        P = K(V(ob)); self._col(ob, colfn(col)(P, K(N(ob))))
        if uvs is not None:
            l = me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', np.array([uvs[me.loops[i].vertex_index] for i in range(len(me.loops))]).ravel())
        elif tex: self._uv(ob, tex)
        for f in me.polygons: f.use_smooth = bool(smooth_)
        return self._keep(ob, prof, tex, bake, zone)
    def clay(self, parts, at=(0, 0, 0), yaw=0, scale=1.0, voxel=.02, tris=1200, prof='prop', **kw):
        """a sculpted static piece (same recipe as claylib.sculpt)"""
        ob = sculpt('c', parts, voxel=voxel, tris_max=tris, **kw); ob.data.materials.clear(); self._place(ob, at, yaw, scale); return self._keep(ob, prof, None)
    def box(self, c, s, col=TIMBER, prof='prop', tex=None, rot=(0, 0, 0), r=.012, **k):
        if min(s) < .075 or tex: return self.add(_sbox(c, s[0]/2, s[1]/2, s[2]/2, rot), col, prof, tex, **k)
        return self.add(box(c, s[0]/2, s[1]/2, s[2]/2, r, rot), col, prof, tex, **k)   # c centre, s FULL size
    def cyl(self, c, r, h, col=TIMBER, r2=None, prof='prop', tex=None, **k): return self.add(cyl(c, (c[0], c[1] + h, c[2]), r, r2), col, prof, tex, **k)                         # c = bottom centre
    def ball(self, c, r, col, sy=1.0, prof='prop', **k): return self.add(ell(c, r, r*sy, r), col, prof, **k)
    # ── architecture
    def _roof(self, x0, x1, zf, zb, wh, rh, axis, oh, tex, col, thick=.11, curve_=0.0, ridge='#c0645a', trimcol=TRIM):
        cx, cz = (x0+x1)/2, (zf+zb)/2; N_ = 7 if curve_ else 2
        for s in (-1, 1):
            V_, F_ = [], []
            if axis == 'z': half, run = (x1-x0)/2 + oh, (x1-x0)/2; a0, a1 = zf + oh, zb - oh
            else: half, run = (zf-zb)/2 + oh, (zf-zb)/2; a0, a1 = x0 - oh, x1 + oh
            tan = (rh - wh) / run
            for i in range(N_):
                t = i / (N_-1); d = half * t; y = rh - d*tan + curve_ * (4*t*(t-1)*.35 + (t**3)*.55)
                for a in (a0, a1):
                    lift = curve_ * .28 * t**2
                    for dy in (thick, 0): V_.append((cx + s*d, y+dy+lift, a) if axis == 'z' else (a, y+dy+lift, cz + s*d))
            for i in range(N_-1):
                b = i*4; F_ += [(b, b+2, b+6, b+4), (b+1, b+5, b+7, b+3), (b, b+4, b+5, b+1), (b+2, b+3, b+7, b+6)]
            b = (N_-1)*4; F_ += [(b, b+2, b+3, b+1)]
            uv = [((v[2] if axis == 'z' else v[0]) / TEXM.get(tex, 1.7), -(math.hypot(v[0]-cx if axis == 'z' else v[2]-cz, v[1]-rh)) / TEXM.get(tex, 1.7)) for v in V_]
            ob = self.mesh(V_, F_, col, self._rp, tex, uv); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
            # board along the eave and the gable edges
            e = V_[(N_-1)*4]; 
            if axis == 'z': self.box((e[0], e[1]-.02-thick/2, (a0+a1)/2), (.07, .11, abs(a0-a1)), trimcol, 'trim')
            else: self.box(((a0+a1)/2, e[1]-.02-thick/2, e[2]), (abs(a0-a1), .11, .07), trimcol, 'trim')
        if ridge: self.box((cx, rh + thick, cz), (.17, .13, abs(zf-zb) + 2*oh + .05) if axis == 'z' else ((x1-x0) + 2*oh + .05, .13, .17), ridge, self._rp)
    def _walls(self, x0, x1, zf, zb, wh, rh, axis, tex, col, front=True):
        cx, cz = (x0+x1)/2, (zf+zb)/2; g = axis
        F = [(x0,0,zf),(x1,0,zf),(x1,wh,zf)] + ([(cx,rh,zf)] if g == 'z' else []) + [(x0,wh,zf)]; Bk = [(x1,0,zb),(x0,0,zb),(x0,wh,zb)] + ([(cx,rh,zb)] if g == 'z' else []) + [(x1,wh,zb)]
        L = [(x0,0,zb),(x0,0,zf),(x0,wh,zf)] + ([(x0,rh,cz)] if g == 'x' else []) + [(x0,wh,zb)]; R = [(x1,0,zf),(x1,0,zb),(x1,wh,zb)] + ([(x1,rh,cz)] if g == 'x' else []) + [(x1,wh,zf)]
        for P_, d in ((F, (0,0,1)), (Bk, (0,0,-1)), (L, (-1,0,0)), (R, (1,0,0))):
            if P_ is F and not front: continue
            self.mesh(P_, [list(range(len(P_)))], col, 'architecture', tex, flip_to=d)
    def window(self, cx, cy, z, w=.8, h=1.0, shutters=None, glow=None, flowers=False, frame=TRIM, arch=False, bars=True, yaw=0):
        """window on a front wall plane z. glow = True: warm light pane shown at night (material 'glow')"""
        d = .05
        for c, s in (((cx, cy+h/2+.05, z+d), (w+.22,.1,.09)), ((cx, cy-h/2-.05, z+d+.02), (w+.28,.08,.15)), ((cx-w/2-.05, cy, z+d), (.08,h+.12,.09)), ((cx+w/2+.05, cy, z+d), (.08,h+.12,.09))): self.box(c, s, frame, 'trim')
        if bars: self.box((cx, cy, z+d), (.04,h,.05), frame, 'trim'); self.box((cx, cy+h*.1, z+d), (w,.04,.05), frame, 'trim')
        self.box((cx, cy, z+.02), (w,h,.02), grad('#8cc0e6', '#e8f6fc', cy-h/2, cy+h/2), 'trim')
        if arch: self.add(cyl((cx, cy+h/2, z), (cx, cy+h/2, z+.07), w/2+.05), frame, 'trim'); self.add(cyl((cx, cy+h/2, z+.02), (cx, cy+h/2, z+.085), w/2-.03), '#bfe0f0', 'trim')
        if glow: self.box((cx, cy, z+.045), (w,h,.012), grad('#ffc870', '#fff0c0', cy-h/2, cy+h/2), 'glow')
        if shutters:
            for s in (-1, 1):
                self.box((cx+s*(w/2+.3), cy, z+.05), (.42,h+.1,.05), shutters, 'trim')
                for k in range(5): self.box((cx+s*(w/2+.3), cy-h/2+.12+k*h/5, z+.082), (.36,.035,.03), lambda P, n: np.tile(mix(shutters, '#ffffff', .2), (len(P), 1)), 'trim')
        if flowers: self.flowerbox(cx, cy-h/2-.2, z+.17, w+.2)
    def flowerbox(self, cx, y, z, w, cols=('#f29eb6', '#fff6ec', '#ffd85a', '#c08ad8', '#f27a6a')):
        self.box((cx, y, z), (w,.2,.24), TIMBER)
        for k in range(int(w*10)): self.ball((cx-w/2+.08+k*.1+self.rs.uniform(-.03,.03), y+.12+self.rs.uniform(0,.08), z+self.rs.uniform(-.06,.06)), .06, self.rs.choice(cols + ('#64b04a', '#4f9e4c')), res=.28)
    def door(self, cx, z, w=.9, h=2.0, col='#5f9fc4', arch=False, frame=TRIM, glow=False, y=0):
        self.box((cx, y+h/2+.03, z+.03), (w+.18,h+.1,.05), frame, 'trim'); self.box((cx, y+h/2, z+.05), (w,h,.05), col, 'trim')
        if arch: self.add(cyl((cx, y+h, z+.005), (cx, y+h, z+.055), w/2+.09), frame, 'trim'); self.add(cyl((cx, y+h, z+.02), (cx, y+h, z+.075), w/2), col, 'trim')
        for k in range(2): self.box((cx, y+h*(.27+.44*k), z+.078), (w*.7,h*.34,.02), lambda P, n: np.tile(mix(col, '#ffffff', .18), (len(P), 1)), 'trim')
        self.ball((cx+w*.36, y+h*.48, z+.1), .038, '#f0b84a', res=.3)
        if glow: self.box((cx, y+h+.16, z+.05), (w*.9,.18,.02), '#ffe0a0', 'glow')
    def house(self, x, z, w=4, d=3.4, wh=2.5, rh=4.3, axis='z', wall=('plaster', '#ffffff'), roof=('tiles', '#e47e68'), oh=.36, curve_=0.0, ridge='#c0645a', corner=TRIM, base='#e6dcc8', chimney=None, front=True, trimcol=TRIM):
        """closed house, front wall at z, centre x. axis 'z': gable to the camera; 'x': long side to the camera. curve_ .5-1 = East-Asian swept eaves"""
        x0, x1, zf, zb = x-w/2, x+w/2, z, z-d; self._walls(x0, x1, zf, zb, wh, rh, axis, *wall, front=front); self._roof(x0, x1, zf, zb, wh, rh, axis, oh, *roof, curve_=curve_, ridge=ridge, trimcol=trimcol)
        self.box((x, .13, (zf+zb)/2), (w+.12,.3,d+.12), base, 'stone')
        if corner:
            for xx in (x0, x1):
                for zz in (zf, zb): self.box((xx, wh/2+.1, zz), (.14,wh-.1,.14), corner, 'trim')
            self.box((x, wh-.05, zf+.03), (w+.1,.12,.07), corner, 'trim')
        if chimney: cx, cz = x + chimney[0], (zf+zb)/2 + chimney[1]; self.box((cx, rh-.1, cz), (.5,1.5,.5), chimney[2] if len(chimney) > 2 else '#d8a088', 'stone', 'brick'); self.box((cx, rh+.68, cz), (.64,.1,.64), '#d8d4c8', 'stone')
        self.clear(x0-.1, x1+.1, zb-.1, zf+.1); self.block(x, (zf+zb)/2, w/2+.06, d/2+.06)
    def room(self, x, z, w=4.6, d=2.8, h=2.7, wall=('plaster', '#cfe0ea'), floor=('deck', '#ffffff'), roof=('tiles', '#e47e68'), rtype='shed', posts=TRIM, oh=.4, sill=.0, back_window=(), side=True, beam=TRIM, rh=None, curve_=0, wain=None, block_back=True, fy=.05, ridge='#c0645a', ceiling='#e8dcc8'):
        """OPEN-FRONT building: you look straight in (back wall at z-d, floor raised fy). rtype shed|gable|flat|none. back_window = [(cx, cy, w, h), ...] on the back wall. Actors may walk in."""
        x0, x1, zf, zb = x-w/2, x+w/2, z, z-d
        self.mesh([(x0,0,zb),(x1,0,zb),(x1,h,zb),(x0,h,zb)], [(0,1,2,3)], wall[1], 'architecture', wall[0], flip_to=(0,0,1)); self.mesh([(x0,0,zb-.12),(x1,0,zb-.12),(x1,h,zb-.12),(x0,h,zb-.12)], [(0,1,2,3)], wall[1], 'architecture', wall[0], flip_to=(0,0,-1))
        if side:
            for s, xx in ((1, x0), (-1, x1)):
                dd = d * (.86 if side is True else side)
                self.mesh([(xx,0,zb),(xx,0,zb+dd),(xx,h,zb+dd),(xx,h,zb)], [(0,1,2,3)], wall[1], 'architecture', wall[0], flip_to=(s,0,0)); self.mesh([(xx-s*.12,0,zb),(xx-s*.12,0,zb+dd),(xx-s*.12,h,zb+dd),(xx-s*.12,h,zb)], [(0,1,2,3)], wall[1], 'architecture', wall[0], flip_to=(-s,0,0))
                self.box((xx-s*.06, h/2, zb+dd), (.16,h,.1), posts, 'trim'); self.block(xx-s*.06, zb+dd/2, .08, dd/2)
        if wain: self.box((x, .45, zb+.03), (w-.02,.9,.05), wain, 'wood'); self.box((x, .92, zb+.05), (w,.06,.09), TRIM, 'trim')
        self.mesh([(x0-.1,fy,zf+.08),(x1+.1,fy,zf+.08),(x1+.1,fy,zb),(x0-.1,fy,zb)], [(0,1,2,3)], floor[1], 'wood' if floor[0] in ('deck','planks') else 'stone', floor[0], flip_to=(0,1,0)); self.box((x, fy/2-.01, zf+.1), (w+.24,fy+.04,.08), DARK if floor[0] in ('deck','planks') else STONE, 'stone')
        for xx in (x0-.02, x1+.02): self.box((xx, h/2, zf-.02), (.14,h,.14), posts, 'trim'); self.box((xx, .08, zf-.02), (.22,.16,.22), posts, 'trim'); self.block(xx, zf-.02, .1)
        self.box((x, h+.02, zf-.02), (w+.3,.16,.16), beam, 'trim')
        self._rp = 'roofo'   # open rooms: the roof throws no hard shadow, so faces inside stay sunny
        if rtype == 'shed':
            ya, yb = h+.62, h+.12; V_ = [(x0-oh,ya,zb-.2),(x1+oh,ya,zb-.2),(x1+oh,yb,zf+oh),(x0-oh,yb,zf+oh)]; V_ += [(a,b-.1,c) for a, b, c in V_]; L = math.hypot(ya-yb, zf+oh-zb+.2); m_ = TEXM.get(roof[0], 1.7); uv = [(v[0]/m_, 0 if i % 4 < 2 else -L/m_) for i, v in enumerate(V_)]
            ob = self.mesh(V_, [(0,3,2,1),(4,5,6,7),(3,7,6,2),(0,4,7,3),(1,2,6,5),(0,1,5,4)], roof[1], self._rp, roof[0], uv); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); self.box((x, yb-.06, zf+oh), (w+2*oh,.12,.07), beam, 'trim')
            self.mesh([(x0,h,zb),(x1,h,zb),(x1,ya-.1,zb),(x0,ya-.1,zb)], [(0,1,2,3)], wall[1], 'architecture', wall[0], flip_to=(0,0,1))
        elif rtype == 'gable':
            r_ = rh or h+1.5; self._roof(x0, x1, zf, zb, h, r_, 'x', oh, *roof, curve_=curve_, ridge=ridge, trimcol=beam)
            for xx, s in ((x0, -1), (x1, 1)): self.mesh([(xx,h,zf),(xx,h,zb),(xx,r_,(zf+zb)/2)], [(0,1,2)], wall[1], 'architecture', wall[0], flip_to=(s,0,0))
        elif rtype == 'flat': self.box((x, h+.16, (zf+zb)/2), (w+2*oh,.16,d+oh*1.4), roof[1], self._rp, roof[0])
        self._rp = 'roof'
        for (cx, cy, ww, hh) in back_window: self.window(x+cx, cy, zb, ww, hh)
        self.clear(x0-.15, x1+.15, zb-.2, zf+.2); self.deck(x0-.1, x1+.1, zb, zf+.08, fy)
        if block_back: self.block(x, zb-.05, w/2, .1)
    # ── small things that make a room lived-in (y = the height they stand or hang at; tables: use the id= height)
    def rug(self, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):
        y = (self._floor(x, z) if y is None else y)+.014; X0 = self.x0+x
        self.add(box((x,y-.006,z), w/2, .008, d/2, .006), c1, res=.5)
        V_ = [(x-w/2+w*i/14, y+.004, z-d/2+d*j/8) for j in range(9) for i in range(15)]; F_ = [(j*15+i, j*15+i+1, (j+1)*15+i+1, (j+1)*15+i) for j in range(8) for i in range(14)]
        self.mesh(V_, F_, lambda P, n: (lambda u, v: np.where((np.maximum(u, v) > .9)[:,None], hexrgb(c1), np.where((np.maximum(u, v) > .7)[:,None], hexrgb(c2), np.where(((np.round((P[:,0]-X0)*7)+np.round(P[:,2]*7)) % 2 == 0)[:,None], mix(c0, c1, np.array([.45]))[0], hexrgb(c0)))))(np.abs(P[:,0]-X0)/(w/2), np.abs(P[:,2]-z)/(d/2)), flip_to=(0,1,0))
    def picture(self, x, y, z, w=.5, h=.4, kind='hill', frame='#c89a62'):
        """framed picture on a back wall (z = wall face); kind: hill sea flower boat star fruit"""
        self.box((x,y,z+.015), (w,h,.03), frame); q = z+.034; sky = dict(hill='#bfe4f4', sea='#cdeaf6', flower='#fff2dc', boat='#d8effa', star='#5a6aa8', fruit='#f6e4c4')[kind]; self.box((x,y,q-.004), (w*.82,h*.78,.012), sky); a, b = w*.41, h*.39
        E = lambda cx, cy, rx, ry, c: self.add(ell((x+cx*a, y+cy*b, q), rx*a, ry*b, .008), c, res=.4)
        if kind == 'hill': E(-.35,-.72,.6,.5,'#8cc878'); E(.42,-.76,.55,.42,'#64b070'); E(.45,.45,.16,.2,'#ffd45c')
        elif kind == 'sea': E(0,-.7,.95,.34,'#5aa8d0'); E(.4,.35,.2,.24,'#ffb45c')
        elif kind == 'boat': E(0,-.72,.95,.28,'#5aa8d0'); E(.0,-.34,.4,.16,'#c8644c'); self.add(extr([(x-.02*w,y-.06*h),(x-.02*w,y+.26*h),(x+.2*w,y-.06*h)], .01, (0,0,q)), '#fffaf0', res=.4)
        elif kind == 'flower':
            self.add(cap((x,y-b*.9,q), (x,y+b*.1,q), .007), '#4f9a58', res=.3)
            for k in range(6): E(.30*math.cos(k*1.047), .28+.36*math.sin(k*1.047), .19, .23, '#f08aa8')
            E(0,.28,.16,.2,'#ffd45c')
        elif kind == 'star':
            for cx, cy, r in ((-.5,.4,.09),(.1,.55,.07),(.55,.1,.1),(-.15,-.2,.06),(.3,-.55,.08),(-.6,-.5,.07)): E(cx, cy, r, r*1.25, '#ffe28a')
        else: E(-.22,-.3,.3,.4,'#e8604c'); E(.3,-.34,.26,.34,'#f2b43c'); E(.02,-.42,.2,.3,'#8cc054')
    def curtain(self, x, y, z, w=1.0, h=1.0, col='#f2b0a0', col2='#fff4e4'):
        """two gathered curtains and a rod round a back window centred at x, y (z = wall face)"""
        self.add(cap((x-w*.68,y+h*.60,z+.06), (x+w*.68,y+h*.60,z+.06), .016), '#a8794f', res=.35)
        for s in (-1, 1):
            V_ = []; F_ = []
            for j in range(5):
                t = j/4; ww = w*(.30-.10*math.sin(t*math.pi)) ; cx = x+s*(w*.64-ww/2)
                for i in range(9): u = i/8; V_.append((cx-ww/2+ww*u, y+h*.59-h*1.16*t, z+.055+.022*math.sin(u*18.8)))
            for j in range(4):
                for i in range(8): a = j*9+i; F_.append((a, a+9, a+10, a+1))
            self.mesh(V_, F_, lambda P, n: mix(mix(col, col2, (np.sin(P[:,1]*46) > .86)*.8), '#7a5a80', (np.sin((P[:,0]-self.x0)*150) < -.5)*.10), bake=False, smooth_=True, flip_to=(0,0,1))
            self.add(ell((x+s*w*.53, y-h*.02, z+.07), w*.12, .028, .035), col2, res=.35)
    def vase(self, x, y, z, col='#7ab8c8', fl='#f28aa4', s=1.0):
        self.add(lathe(curve([(.001,0),(.045*s,.004),(.062*s,.06*s),(.034*s,.12*s),(.044*s,.15*s),(.034*s,.148*s)],3),(x,y,z)), col, res=.5); r = self.rs
        for k in range(6): a = k*1.047; q = .055*s; t = (x+math.cos(a)*q, y+.235*s+.035*s*(k%2), z+math.sin(a)*q); self.add(cap((x,y+.13*s,z), t, .006*s), '#4f9a58', res=.25); self.add(ell(t, .034*s, .028*s, .034*s), fl if k%3 else '#fff4dc', res=.32)
    def books(self, x, y, z, n=4, s=1.0, lying=False, cols=('#e87a6a','#5a9cc0','#f2c04c','#7cb884','#b08ad0','#f0e4cc')):
        u = x-(n-1)*.026*s
        for k in range(n):
            c = cols[(k*5+self.n)%len(cols)]
            if lying: h = .035*s; self.box((x+.012*((k*7)%3-1), y+h*(k+.5), z), ((.20-.012*k)*s, h*.94, (.15-.008*k)*s), c, rot=(0,(k*37)%24-12,0))
            else: h = (.17+.03*((k*3)%3))*s; self.box((u+k*.052*s, y+h/2, z), (.045*s, h, .13*s), c)
    def clock(self, x, y, z, r=.16, col='#5a9cb4'):
        self.add(cyl((x,y,z), (x,y,z+.035), r, r*.96, n=22), col, res=.6); self.add(cyl((x,y,z+.034), (x,y,z+.042), r*.80, n=22), '#fffaf0', res=.6)
        for k in range(4): a = k*math.pi/2; self.add(ell((x+math.sin(a)*r*.64,y+math.cos(a)*r*.64,z+.044), .010,.010,.005), '#4c465c', res=.25)
        self.add(cap((x,y,z+.048), (x+r*.06,y+r*.52,z+.048), .006), '#4c465c', res=.3); self.add(cap((x,y,z+.048), (x+r*.36,y+r*.12,z+.048), .008), '#d8584c', res=.3)
    def wallshelf(self, x, y, z, w=.9, fill='jars', col=TIMBER):
        """one plank on a wall with things on it: jars books plants mix"""
        self.box((x,y,z+.10), (w,.03,.2), col); [self.box((x+s*w*.36,y-.06,z+.06), (.03,.1,.1), col) for s in (-1,1)]; k = 0; u = x-w/2+.08
        while u < x+w/2-.05:
            t = fill if fill != 'mix' else ('jars','books','plants')[k%3]
            if t == 'jars': c = ('#f0b45c','#7ab8c8','#e88a7a','#a8cc84')[k%4]; self.cyl((u,y+.015,z+.1), .042, .095, c, res=.42); self.cyl((u,y+.11,z+.1), .036, .02, '#f6ecd8', res=.35); u += .115
            elif t == 'books': self.books(u+.05, y+.015, z+.1, 3, .8); u += .19
            else: self.cyl((u,y+.015,z+.1), .038, .06, '#e08a5c', r2=.048, res=.4); [self.add(ell((u+.03*math.cos(a),y+.11+.012*math.sin(a*2),z+.1+.03*math.sin(a)), .036,.034,.036), lambda P, n: mix('#3f8a54','#9ccc6a', ss(n[:,1],-.3,.8)), 'foliage', res=.28) for a in (0,2.1,4.2)]; u += .14
            k += 1
    def teaset(self, x, y, z, col='#7ab8c8', s=1.0):
        self.add([ell((x,y+.055*s,z), .062*s,.052*s,.062*s), cap((x+.05*s,y+.05*s,z), (x+.105*s,y+.095*s,z), .016*s, .009*s), ell((x,y+.112*s,z), .012*s)] + tube([(x-.055*s,y+.085*s,z),(x-.105*s,y+.075*s,z),(x-.10*s,y+.035*s,z),(x-.055*s,y+.03*s,z)], .008*s), col, res=.42)
        for dx, dz in ((.18,.06),(-.17,.08)): self.add(lathe([(.018*s,0),(.036*s,.03*s),(.038*s,.05*s),(.030*s,.05*s),(.02*s,.02*s)],(x+dx*s,y+.008,z+dz*s)), '#fffaf0', res=.42); self.cyl((x+dx*s,y,z+dz*s), .05*s, .008, col, res=.42)
    def hanglamp(self, x, y, z, col='#e8a04c', drop=.4):
        """shade on a cord from the ceiling (y = bottom of the shade); lit in the evening"""
        self.add(cap((x,y+.15,z), (x,y+.15+drop,z), .008), '#5c5470', res=.25); self.add(lathe(curve([(.14,0),(.12,.05),(.045,.13),(.02,.16)],3),(x,y,z)), col, two=True, res=.6); self.add(ell((x,y+.015,z), .05,.045,.05), '#ffe9a8', 'glow', res=.4)
    def awning(self, x, y, z, w, d=.9, c0='#f27a6a', c1='#fffaf0', drop=.35, n=8):
        for k in range(n):
            a, b = x-w/2+k*w/n, x-w/2+(k+1)*w/n; self.mesh([(a,y,z),(b,y,z),(b,y-drop,z+d),(a,y-drop,z+d),(b,y-drop-.14,z+d+.01),(a,y-drop-.14,z+d+.01)], [(0,3,2,1),(3,5,4,2)], c0 if k % 2 else c1, 'trim', flip_to=(0,.7,.7), bake=False)
            self.mesh([(a,y-.02,z),(b,y-.02,z),(b,y-drop-.02,z+d),(a,y-drop-.02,z+d)], [(0,1,2,3)], c0 if k % 2 else c1, 'trim', flip_to=(0,-1,0), bake=False)
    def fence(self, x0, z0, x1, z1, kind='picket', col=None, gap=None):
        L = math.hypot(x1-x0, z1-z0); tx, tz = (x1-x0)/L, (z1-z0)/L; yaw = -math.degrees(math.atan2(tz, tx)); gy = lambda x, z: self.h(self.x0+x, z)
        self.foot.append((self.x0+min(x0,x1)-.05, self.x0+max(x0,x1)+.05, min(z0,z1)-.05, max(z0,z1)+.05))
        def at(t): return x0+(x1-x0)*t, z0+(z1-z0)*t
        if kind == 'picket':
            col = col or TRIM; n = int(L/.17); V_, F_ = [], []
            for k in range(n+1):
                x, z = at(k/max(1,n))
                if gap and gap[0] <= x <= gap[1]: continue
                y = gy(x, z)
                if k % 10 == 0: self.box((x, y+.42, z), (.09,.86,.09), col, 'trim', rot=(0, yaw, 0)); continue
                for px, py in ((-.045,0),(.045,0),(.045,.64),(0,.72),(-.045,.64)): V_.append((x+px*tx+.02*-tz, y+py, z+px*tz+.02*tx))
                b = len(V_); F_.append((b-5,b-4,b-3,b-2,b-1))
            self.mesh(V_, F_, col, 'trim', flip_to=(-tz,0,tx) if tx != 0 else (0,0,1)); self.mesh([(a[0]+.03*tz, a[1], a[2]-.03*tx) for a in V_], F_, col, 'trim', flip_to=(tz,0,-tx) if tx != 0 else (0,0,-1))
            for ry in (.22, .52): self._rail(x0,z0,x1,z1,ry,.05,.03,col,gap)
        elif kind in ('rail', 'log'):
            col = col or '#b89478'; n = max(1, int(L/1.5))
            for k in range(n+1): x, z = at(k/n); y = gy(x, z); self.add(cap((x, y, z), (x, y+.78, z), .06, .055), wood(col, DARK, axis=1), 'wood', res=.4)
            for ry in (.34, .62): self._rail(x0,z0,x1,z1,ry,.07,.05,col,gap)
        elif kind == 'bamboo':
            n = int(L/.12)
            for k in range(n+1): x, z = at(k/n); y = gy(x, z); self.add(cyl((x,y,z),(x,y+.8+.06*(k%2),z),.032), lambda P, n_: mix('#c8c06a', '#8fa850', ss(np.sin(P[:,1]*20), .7, 1)), 'wood', res=.2)
            for ry in (.25, .6): self._rail(x0,z0,x1,z1,ry,.05,.05,'#a8884c',gap)
        elif kind == 'stone':
            n = int(L/.34)
            for r_ in range(3):
                for k in range(n):
                    x, z = at((k+.5+(r_%2)*.4)/n if (k+.5+(r_%2)*.4) < n else 1); y = gy(x, z); self.add(ell((x, y+.12+r_*.19, z), .2, .115, .15, (self.rs.uniform(-8,8), yaw+self.rs.uniform(-15,15), 0)), self.rs.choice(['#e6dcc8','#d8d4c8','#f3ece0','#cfc6b8']), 'stone', res=.3)
        elif kind == 'hedge':
            n = int(L/.36)
            for k in range(n): x, z = at((k+.5)/n); y = gy(x, z); self.add(ell((x, y+.34, z), .27, .38, .26), lambda P, nn: mix('#3f9454', '#94d054', ss(nn[:,1]+nz3(P,7), -.4, 1)), 'foliage', res=.42)
        elif kind == 'rope':
            n = max(1, int(L/1.1)); pts = []
            for k in range(n+1): x, z = at(k/n); y = gy(x, z); self.cyl((x,y,z), .05, .7, col or '#b89478'); pts.append((x, y+.62, z))
            for a, b in zip(pts[:-1], pts[1:]): m = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-.13*math.sin(math.pi*t), a[2]+(b[2]-a[2])*t) for t in np.linspace(0,1,6)]; self.add(tube(m, .018), '#e0cc98', res=.3)
        cxm, czm = (x0+x1)/2, (z0+z1)/2; 
        if gap is None: self.block(cxm, czm, L/2, .06, yaw=yaw)
    def _rail(self, x0, z0, x1, z1, ry, hh, th, col, gap=None):
        L = math.hypot(x1-x0, z1-z0); n = max(1, int(L/2.2))
        for k in range(n):
            a, b = k/n, (k+1)/n; xa, za, xb, zb = x0+(x1-x0)*a, z0+(z1-z0)*a, x0+(x1-x0)*b, z0+(z1-z0)*b
            if gap and gap[0] <= (xa+xb)/2 <= gap[1]: continue
            ya, yb = self.h(self.x0+xa, za)+ry, self.h(self.x0+xb, zb)+ry; self.add(cyl((xa,ya,za),(xb,yb,zb),hh*.62), col, 'trim' if col == TRIM else 'wood', res=.18)
    # ── plants (tree crowns of kind 'round' are drawn by the kit's watercolour billboards)
    def tree(self, x, z, s=1.0, kind='round', y=None):
        wx = self.x0 + x
        if self.insea(wx, 1.0): return
        y0 = self.h(wx, z) if y is None else y; r = self.rs; b0, b1, b2 = self.T['bark']; snow = self.T.get('snow'); zsave, self.zn = self.zn, 'all'
        bark = (lambda P, n: mix(b0, mix(b1, b2, ss(n[:,0], -.2, .8)), ss(n[:,0]*.6+n[:,2]*.5, -.6, .5))) if kind != 'birch' else (lambda P, n: mix('#fbf6ee', '#5e5464', ss(nz3(P*np.array([1,5,1]), 6), .35, .6)))
        if kind in ('round', 'birch'):
            lean = r.uniform(-.12, .12); th = .85 if kind == 'birch' else 1
            pts = [(x + lean*t*t*s, y0-.05+t*2.05*s, z) for t in np.linspace(0,1,5)]; rad = [.19*s*th,.125*s*th,.105*s*th,.09*s*th,.07*s*th]
            far = z < -13; self.add([cyl(pts[i], pts[i+1], rad[i], rad[i+1]) for i in range(0 if not far else 2, 4)] + ([] if far else [cyl((x+lean*.4*s, y0+1.25*s, z), (x+q*.62*s, y0+1.95*s, z), .065*s, .035*s) for q in (-1,1)]), bark, 'wood', res=.2, bake=False)
            if far: self.add(cyl(pts[0], pts[2], rad[0], rad[2]), bark, 'wood', res=.2, bake=False)
            c1, c2 = self.T['leaf'][0], self.T['leaf'][1]; self.add(ell((x+.08*s, y0+2.12*s, z), 1.0*s, .78*s, 1.0*s), lambda P, n: mix(c1, c2, ss(n[:,1], -.5, .6)), 'foliage', res=.24 if far else .32, bake=False); self.trees.append((wx, y0, z, s))
        elif kind == 'pine':
            self.add(cap((x,y0-.05,z),(x,y0+1.1*s,z),.13*s,.09*s), bark, 'wood', res=.4, bake=False); rot = r.uniform(0,6)
            for k in range(5):
                R_ = (1.02-.17*k)*s; yb = y0+(.55+.52*k)*s; nn = 15; V_ = [(x, yb+.98*s, z)]; 
                for i in range(nn): a = rot+2*math.pi*i/nn; q = R_*(1 if i % 2 == 0 else .74); V_.append((x+math.cos(a)*q, yb-(.14*s if i % 2 == 0 else .0), z+math.sin(a)*q))
                V_.append((x, yb+.16*s, z)); F_ = [(0,1+i,1+(i+1)%nn) for i in range(nn)] + [(nn+1,1+(i+1)%nn,1+i) for i in range(nn)]
                lo, hi = ('#4a7890','#f4f9ff') if snow else (self.T.get('pine') or ['#2c6e62','#7cbc6c']); ob = self.mesh(V_, F_, lambda P, n, yb=yb: mix(lo, hi, ss(P[:,1]-yb+nz3(P,3)*.12*s, .1*s, .75*s)*.9 if not snow else ss(P[:,1]-yb, -.05*s, .5*s)), 'foliage', bake=False, smooth_=True)
        elif kind == 'cypress': self.add([ell((x, y0+1.55*s, z), .36*s, 1.55*s, .36*s), cap((x,y0-.05,z),(x,y0+.4*s,z),.07*s)], lambda P, n: mix('#2f6e5c', '#7fb468', ss(n[:,0]*.5+n[:,1]*.6+nz3(P,5)*.8, -.5, .9)), 'foliage', res=.7, bake=False)
        elif kind == 'palm':
            bend = r.choice((-1,1))*r.uniform(.25,.5); pts = [(x+bend*t*t*s, y0-.05+t*2.9*s, z) for t in np.linspace(0,1,7)]
            self.add([cap(pts[i],pts[i+1],(.12-.008*i)*s) for i in range(6)], lambda P, n: mix('#a47c60','#d0a880', ss(np.sin(P[:,1]*26/s), -.2, .6)), 'wood', res=.42, bake=False); T0 = pts[-1]
            for k in range(9):
                a = 2*math.pi*k/9+r.uniform(-.2,.2); L = r.uniform(1.15,1.45)*s; V_, F_ = [], []; dx, dz = math.cos(a), math.sin(a)
                for i in range(7): t = i/6; rr_ = L*t; yy = T0[1]+.32*s*math.sin(t*2.2)-.62*s*t*t; w_ = .2*s*math.sin(math.pi*min(1,.12+t*.88))**.7*(1 if i % 2 else .82); V_ += [(T0[0]+dx*rr_-dz*w_, yy-.07*s, T0[2]+dz*rr_+dx*w_), (T0[0]+dx*rr_, yy+.05*s, T0[2]+dz*rr_), (T0[0]+dx*rr_+dz*w_, yy-.07*s, T0[2]+dz*rr_-dx*w_)]
                for i in range(6): b = i*3; F_ += [(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
                self._two(V_, F_, lambda P, n: mix('#3f9c5c','#a8dc6c', ss(np.hypot(P[:,0]-T0[0]-self.x0,P[:,2]-T0[2])/L+nz3(P,4)*.2, 0, 1)))
            for k in range(3): self.ball((T0[0]+math.cos(k*2.1)*.13*s, T0[1]-.12*s, T0[2]+math.sin(k*2.1)*.13*s), .1*s, '#a87850', bake=False)
        elif kind == 'bamboo':
            for k in range(7):
                ax, az = x+r.uniform(-.45,.45)*s, z+r.uniform(-.3,.3)*s; H_ = r.uniform(2.6,3.7)*s; ln = r.uniform(-.18,.18)*s; pts = [(ax+ln*t*t*2, y0-.05+H_*t, az) for t in np.linspace(0,1,5)]
                self.add([cap(pts[i],pts[i+1],.045*s,.04*s) for i in range(4)], lambda P, n: mix('#8cc04e','#4f9a48', ss(np.sin(P[:,1]*13/s), .82, .97)), 'foliage', res=.35, bake=False); V_, F_ = [], []
                for q in range(16):
                    t = r.uniform(.45,1); bx, by = ax+ln*t*t*2, y0+H_*t; a = r.uniform(0,6.28); L = r.uniform(.3,.55)*s; dx, dz = math.cos(a), math.sin(a)*.6; b = len(V_); V_ += [(bx,by,az),(bx+dx*L*.5-dz*.05*s,by-.02*s,az+dz*L*.5+dx*.05*s),(bx+dx*L,by-.2*s,az+dz*L),(bx+dx*L*.5+dz*.05*s,by+.03*s,az+dz*L*.5-dx*.05*s)]; F_.append((b,b+1,b+2,b+3))
                self._two(V_, F_, lambda P, n: mix('#4fa04c','#b8e070', ss(nz3(P,5), -.5, .6)))
        elif kind == 'banana':
            self.add(cap((x,y0-.05,z),(x,y0+1.0*s,z),.12*s,.09*s), lambda P, n: mix('#a8c468','#c8a070', ss(nz3(P,6), .1, .5)), 'foliage', res=.45, bake=False)
            for k in range(7):
                a = 2*math.pi*k/7+.3; L = r.uniform(.9,1.2)*s; dx, dz = math.cos(a), math.sin(a); V_, F_ = [], []
                for i in range(6): t = i/5; yy = y0+1.0*s+.6*s*math.sin(t*2.0)*(.8 if k % 2 else 1.1)-.3*s*t*t; w_ = .22*s*math.sin(math.pi*min(1,.1+t*.9))**.6; rr_ = L*t*.85; V_ += [(x+dx*rr_-dz*w_,yy-.03*s,z+dz*rr_+dx*w_),(x+dx*rr_,yy+.03*s,z+dz*rr_),(x+dx*rr_+dz*w_,yy-.03*s,z+dz*rr_-dx*w_)]
                for i in range(5): b = i*3; F_ += [(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
                self._two(V_, F_, lambda P, n: mix('#46a050','#b0e068', ss(nz3(P,3)+n[:,1]*.4, -.4, .8)))
        self.zn = zsave; self.foot.append((wx-.12*s, wx+.12*s, z-.12*s, z+.12*s))
        if -3.0 < z < 3.2: self.obs.append(dict(id=f't{len(self.trees)}{self.n}', kind='circle', x=round(wx,3), z=round(z,3), r=round(.2*s,3)))
    def _two(self, V_, F_, col): self.mesh(V_, F_, col, 'foliage', bake=False, smooth_=True); self.mesh(V_, [tuple(reversed(f)) for f in F_], col, 'foliage', bake=False, smooth_=True)
    def bush(self, x, z, s=.5, y=0): self.trees.append((self.x0+x, self.h(self.x0+x, z)+y-.82, z, max(.5, s)))                      # round watercolour shrub ~1.3 m wide at .5
    def shrub(self, x, z, s=.4, c0='#3f9454', c1='#a8dc62', fl=None):
        y = self.h(self.x0+x, z)
        for k in range(4): self.add(ell((x+self.rs.uniform(-.5,.5)*s, y+.42*s+self.rs.uniform(-.1,.2)*s, z+self.rs.uniform(-.3,.3)*s), .62*s, .5*s, .55*s), lambda P, n: mix(c0, c1, ss(n[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.4)
        if fl:
            for k in range(12): a = self.rs.uniform(0,6.28); e = self.rs.uniform(.2,1.2); self.ball((x+math.cos(a)*math.sin(e)*.85*s, y+(.45+.55*math.cos(e))*s, z+abs(math.sin(a)*math.sin(e))*.8*s), .075*s+.012, fl, res=.24)
    def rock(self, x, z, r=.3, col='#d8d4c8', sy=.7): y = self.h(self.x0+x, z); self.clay([(ell((0,r*sy*.55,0), r, r*sy, r*.85), lambda P, n: mix('#94a9bc', col, ss(n[:,1]+nz3(P,3/r)*.5, -.6, .6)))], (x,y,z), self.rs.uniform(0,360), voxel=r*.12, tris=180, clay_amp=r*.09, prof='stone', seed=self.rs.randint(1,99)); (r > .3 and z > -3) and self.block(x, z, r*.8)
    def forest(self, density=1.0, kinds=('round',), s=1.0, zmin=-20):
        """background tree belt behind all zones + a few flanking trees"""
        r = random.Random(self.seed*7+5); zs, xs = self.zn, self.x0; self.x0 = 0; step = 5.0/density
        for i, x in enumerate(np.arange(self.xmin-18, self.xmax+18, step)): self.tree(float(x)+r.uniform(-1.2,1.2), zmin-(i % 3)*3+r.uniform(-1,1), (1.05+r.uniform(0,.4))*s, r.choice(kinds))
        for i, x in enumerate(np.arange(self.xmin-26, self.xmax+26, 8/density)): self.tree(float(x)+r.uniform(-2,2), -33-(i % 2)*5, (1.35+r.uniform(0,.3))*s, r.choice(kinds))
        self.zn, self.x0 = zs, xs
    def orchard(self, kinds=('round',), n=8, zr=(-14, -7.5), avoid=()):
        """mid-distance trees that keep clear of buildings already placed; frames each zone and separates neighbours"""
        r = random.Random(self.seed*11+3); zs, xs = self.zn, self.x0; self.x0 = 0; done = 0; tries = 0; pts = []
        while done < n and tries < 800:
            tries += 1; x = r.uniform(self.xmin-3, self.xmax+3); z = r.uniform(*zr); s = r.uniform(.95,1.3)
            if any(a-1.5*s < x < b+1.5*s and c-1.4*s < z < d+.8*s for a, b, c, d in self.foot if (b-a)*(d-c) > .5) or any(math.hypot(x-p[0], z-p[1]) < 2.9 for p in pts): continue
            self.tree(x, z, s, r.choice(kinds)); pts.append((x, z)); done += 1
        self.zn, self.x0 = zs, xs
    # ── water, piers, far scenery
    def water(self, x0, x1, z0, z1, y=-.18, shore=1.6): self.waters.append((self.x0+x0, self.x0+x1, z0, z1, y, shore)); self.foot.append((self.x0+x0-shore*.45, self.x0+x1+shore*.45, z0-shore*.45, z1+shore*.45))
    def pier(self, x0, x1, z0, z1, y=.06, col='#ffffff', posts=True):
        self.mesh([(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)], [(0,1,2,3)], col, 'wood', 'deck', flip_to=(0,1,0)); self.box(((x0+x1)/2, y-.07, z1), (x1-x0,.12,.08), DARK, 'wood'); self.box(((x0+x1)/2, y-.07, z0), (x1-x0,.12,.08), DARK, 'wood')
        if posts:
            for x in np.arange(x0+.1, x1+.05, 1.4):
                for z in (z0+.05, z1-.05): self.cyl((float(x), -1.0, z), .07, 1.0+y+.12, '#a07c60', prof='wood')
        self.clear(x0-.1, x1+.1, z0-.1, z1+.1); self.deck(x0, x1, z0, z1, y)
    def mountains(self, kind='soft', z=-90, col=None, amp=1.0):
        c = col or self.T['mount']; V_, F_ = [], []; xs = np.arange(self.xmin-150, self.xmax+150, 3.0 if kind == 'alps' else 5.0); s = self.seed; x0s, self.x0 = self.x0, 0
        for i, x in enumerate(xs):
            if kind == 'alps': hgt = 9+13*abs(math.sin(x*.043+s))**1.5+7*abs(math.sin(x*.093+2*s))+2.2*noise2(x,0,.25,s)
            elif kind == 'mesa': hgt = 6+9*float(ss(math.sin(x*.05+s), .1, .3))+4*float(ss(math.sin(x*.11+2*s), .3, .45))
            elif kind == 'dunes': hgt = 5+4*math.sin(x*.035+s)+2*math.sin(x*.08+1.2*s)
            elif kind == 'low': hgt = 3.5+2.4*math.sin(x*.03+s)+1.2*math.sin(x*.09+s)
            else: hgt = 11+6*math.sin(x*.031+s)+3.6*math.sin(x*.077+2*s)+2.2*math.sin(x*.19+s)
            hgt *= amp; V_ += [(x,-8,z-5*math.sin(x*.02)),(x,hgt*.45,z-1-5*math.sin(x*.02)),(x,hgt,z-4-5*math.sin(x*.02))]
            if i: b = 3*(i-1); F_ += [(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2)]
        top = 20*amp if kind == 'alps' else 15*amp
        self.mesh(V_, F_, lambda P, n: mix(mix(c[0], c[1], ss(P[:,1], 0, top*.55)), c[2], ss(P[:,1]+nz3(P,.2)*2.5, top*.5, top*.8)), 'distant', flip_to=(0,0,1), bake=False, zone='all', smooth_=kind != 'alps'); self.x0 = x0s
    def skyline(self, z=-46, n=34, cols=('#b4c4e0', '#c8d4ea', '#a4b8d8', '#d8dcec'), hmin=3, hmax=11, kind='city'):
        r = random.Random(self.seed+4); x0s, self.x0 = self.x0, 0; y = min(0, self.h((self.xmin+self.xmax)/2, z))-1
        for k in range(n):
            x = self.xmin-30+(self.xmax-self.xmin+60)*k/n+r.uniform(-.8,.8); w, h = r.uniform(2,4), r.uniform(hmin,hmax); zz = z-r.uniform(0,8); c = r.choice(cols)
            self.box((x,y+h/2,zz), (w,h,2.5), lambda P, n, c=c: mix(c, '#fff4d8', ss(np.sin(P[:,1]*5.2)*np.sin(P[:,0]*6), .55, .7)*.45), 'distant', bake=False)
            if kind == 'old': self.add(extr([(-w/2-.2,0),(w/2+.2,0),(0,w*.6)], 2.7, (x,y+h,zz)), r.choice(('#dc9484','#c88a98','#e8b090')), 'distant', bake=False)
        for key in list(self.B):
            pass
        self.x0 = x0s
    # ── furniture & street things (origin on the ground at x,z)
    def table(self, x, z, w=1.2, d=.6, h=.55, col=TIMBER, y=None, leg=DARK, round_=False, id=None):
        y = self._floor(x, z) if y is None else y
        if round_: self.cyl((x,y+h-.05,z), w/2, .05, col); self.cyl((x,y,z), .06, h-.05, leg); self.cyl((x,y,z), .24, .04, leg)
        else:
            self.box((x,y+h-.03,z), (w,.06,d), wood(col, DARK, scale=30, amt=.35))
            for sx in (-1,1):
                for sz in (-1,1): self.box((x+sx*(w/2-.07), y+(h-.06)/2, z+sz*(d/2-.07)), (.07,h-.06,.07), leg)
            self.box((x, y+h-.1, z+d/2-.05), (w-.1,.09,.03), leg)
        self.clear(x-w/2-.05, x+w/2+.05, z-d/2-.05, z+d/2+.05); self.block(x, z, w/2, None if round_ else d/2, id=id); 
        if id: self.mark(id, x, y+h, z)
        return y+h
    def _floor(self, x, z):
        for a in reversed(self.decks):
            if a[0] <= self.x0+x <= a[1] and a[2] <= z <= a[3]: return a[4]
        return self.h(self.x0+x, z)
    def shelf(self, x, z, w=1.2, h=1.7, d=.3, rows=4, col=TIMBER, fill='books', y=None, block=True):
        """bookcase against a back wall; fill books|jars|pots|boxes|cloth|none|mix"""
        y = self._floor(x, z) if y is None else y; r = self.rs; dk = lambda P, n: np.tile(mix(col, DARK, .6), (len(P), 1)); self.box((x,y+h/2,z-d/2+.01), (w,h,.02), dk)
        for sx in (-1,1): self.box((x+sx*(w/2-.02),y+h/2,z), (.05,h,d), col)
        for k in range(rows+1): self.box((x,y+.03+k*(h-.05)/rows,z), (w,.04,d), col)
        rh = (h-.05)/rows
        for k in range(rows):
            yy = y+.05+k*rh; xx = x-w/2+.07; kind = r.choice(('books','jars','boxes')) if fill == 'mix' else fill
            while xx < x+w/2-.08:
                if kind == 'books': t = r.uniform(.03,.06); hh = rh*r.uniform(.6,.85); self.box((xx+t/2,yy+hh/2,z+.02), (t*.92,hh,d*.7), r.choice(['#e0794f','#7ab4ec','#82c086','#f0b84a','#c08ad8','#f29eb6','#fcf6ea','#5fa8a0']), r=.004); xx += t if r.random() > .08 else .12
                elif kind == 'jars': t = r.uniform(.06,.09); hh = rh*r.uniform(.5,.75); self.cyl((xx+t,yy,z), t, hh*.86, r.choice(['#bfe0ee','#f6d08a','#a8d8b8','#f2b8a8','#d8c4ec']), res=.3); self.cyl((xx+t,yy+hh*.86,z), t*.7, hh*.14, '#c49464', res=.3); xx += t*2.5
                elif kind == 'pots': t = r.uniform(.09,.13); c = r.choice(['#d98a5c','#c8785a','#e6b088','#8fb0b8']); self.add(lathe([(0,0),(t*.6,0),(t,rh*.28),(t*.55,rh*.55),(t*.65,rh*.62),(0,rh*.62)],(xx+t,yy,z)), c, res=.35); xx += t*2.3
                elif kind == 'boxes': t = r.uniform(.14,.24); hh = rh*r.uniform(.45,.75); self.box((xx+t/2,yy+hh/2,z), (t*.94,hh,d*.75), r.choice(['#e2b886','#c8a07c','#9cc0d8','#f0d8a8'])); xx += t*1.12
                elif kind == 'cloth': t = .2; [self.add(cap((xx+t/2-.06,yy+.045+j*.075,z-.02),(xx+t/2+.06,yy+.045+j*.075,z-.02),.045), r.choice(['#f29eb6','#7ab4ec','#ffe08a','#a8d8b8','#c08ad8','#fbf4e6']), res=.35) for j in range(int(rh/.1))]; xx += t*1.05
                else: break
        if block: self.block(x, z, w/2, d/2)
    def bench(self, x, z, w=1.4, col=TIMBER, back=True, yaw=0):
        y = self._floor(x, z); self.add([box((0,.42,0),w/2,.035,.19,.01)] + ([box((0,.72,-.18),w/2,.16,.025,.01,(-8,0,0))] if back else []), col, at=(x,y,z), yaw=yaw); self.add([box((s*(w/2-.12),.2,0),.04,.2,.16,.01) for s in (-1,1)] + ([box((s*(w/2-.12),.55,-.18),.03,.2,.03,.01) for s in (-1,1)] if back else []), DARK, at=(x,y,z), yaw=yaw)
        self.clear(x-w/2, x+w/2, z-.25, z+.25); self.block(x, z, w/2, .22, yaw)
    def chair(self, x, z, yaw=0, col=TIMBER, s=1.0): y = self._floor(x, z); self.add([box((0,.4,0),.2,.03,.19,.01), box((0,.68,-.18),.2,.22,.025,.02)] + [box((a*.16,.2,b*.15),.025,.2,.025,.006) for a in (-1,1) for b in (-1,1)], col, at=(x,y,z), yaw=yaw, scale=s); self.block(x, z, .2*s)
    def barrel(self, x, z, r=.26, h=.62, col='#b88a5e', y=None): y = self._floor(x, z) if y is None else y; self.add(lathe(curve([(r*.82,0),(r,h*.5),(r*.82,h)],4),(x,y,z)), lambda P, n: mix(col, DARK, ss(np.sin(np.arctan2(P[:,2]-z,P[:,0]-x)*14), .5, .9)*.4), res=.5); self.add([ring((x,y+h*t,z),r*q,.018,n=16) for t, q in ((.16,.93),(.84,.93))], '#7486a0', res=.3); self.clear(x-r,x+r,z-r,z+r); self.block(x, z, r)
    def crate(self, x, z, s=.42, y=None, col='#d8ac74', yaw=0): y = self._floor(x, z) if y is None else y; self.add([box((0,s*.45,0),s/2*.94,s*.42,s/2*.94,.006)], col, at=(x,y,z), yaw=yaw); self.add([box((0,s*q,e*s/2*.96),s/2,s*.06,.012,.004) for q in (.08,.82) for e in (-1,1)] + [box((e*s/2*.96,s*q,0),.012,s*.06,s/2,.004) for q in (.08,.82) for e in (-1,1)] + [box((a*s*.44,s*.45,s*.485),s*.05,s*.42,.012,.004) for a in (-1,1)], DARK, at=(x,y,z), yaw=yaw); self.clear(x-s/2,x+s/2,z-s/2,z+s/2); y < .3 and self.block(x, z, s*.55)
    def sack(self, x, z, s=.34, col='#ecd8ac', y=None): y = self._floor(x, z) if y is None else y; self.clay([([ell((0,.42*s,0),.5*s,.46*s,.4*s), ell((0,.98*s,0),.2*s,.12*s,.17*s)], speck(col,'#c8a878',14)), (ring((0,.84*s,0),.15*s,.035*s), '#b0885c')], (x,y,z), self.rs.uniform(-30,30), voxel=.03*s/.34*.6, tris=320); self.block(x, z, s*.5)
    def pot(self, x, z, r=.17, h=.3, col='#d98a5c', plant='#64b84a', fl=None, y=None):
        y = self._floor(x, z) if y is None else y; self.add(lathe([(r*.65,0),(r,h*.85),(r*1.1,h*.86),(r*1.1,h),(r*.9,h),(r*.85,h*.88),(0,h*.88)],(x,y,z)), col, res=.45)
        if plant:
            for k in range(6): a = k*1.05; self.add(ell((x+math.cos(a)*r*.55, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.55), r*.62), lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.32)
        if fl:
            for k in range(8): a = k*.8; self.ball((x+math.cos(a)*r*.8, y+h+r*(1.0+.3*(k%3)), z+math.sin(a)*r*.8), .045, fl, res=.24)
        self.clear(x-r,x+r,z-r,z+r); self.block(x, z, r)
    def lamp(self, x, z, h=2.4, col='#5c6d86', glow=True, kind='street'):
        y = self._floor(x, z); self.cyl((x,y,z), .12, .16, col); self.cyl((x,y,z), .045, h, col); self.add(lathe([(0,0),(.1,0),(.15,.3),(0,.3)],(x,y+h,z)), '#e8f4fa'); self.add(lathe([(.18,0),(.02,.16),(0,.16)],(x,y+h+.3,z)), col); 
        if glow: self.add(lathe([(0,0),(.105,0),(.155,.3),(0,.3)],(x,y+h,z)), '#ffe6a4', 'glow')
        self.clear(x-.12,x+.12,z-.12,z+.12); self.block(x, z, .13)
    def lantern(self, x, y, z, r=.1, col='#f27a6a'): self.add(ell((x,y,z), r, r*1.15, r), col); self.add([cyl((x,y+r,z),(x,y+r*1.25,z),r*.5), cyl((x,y-r*1.25,z),(x,y-r,z),r*.5)], '#f0c65a', res=.3); self.add(ell((x,y,z), r*1.02, r*1.17, r*1.02), '#ffc86c', 'glow')
    def bunting(self, p0, p1, n=12, sag=.35, cols=('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6')):
        pts = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0,1,n+1)]; self.add(tube(pts,.01), '#fcf8f0', res=.25)
        for k in range(n):
            a, b = pts[k], pts[k+1]; m = [(a[i]*.9+b[i]*.1) for i in range(3)]; e = [(a[i]*.1+b[i]*.9) for i in range(3)]; t = [(a[0]+b[0])/2, (a[1]+b[1])/2-.24, (a[2]+b[2])/2]; self.mesh([m,e,t], [(0,1,2)], cols[k % len(cols)], 'trim', flip_to=(0,0,1), bake=False); self.mesh([m,e,t], [(0,2,1)], cols[k % len(cols)], 'trim', flip_to=(0,0,-1), bake=False)
    def sign(self, text, c, w, h=.34, bg='#c49464', fg='#fff6e2', edge='#8e6656', post=False, yaw=0, icon=None):
        """painted board with Vietnamese text (drawn into textures/signs.webp), front face looks at the camera"""
        self.signs.append((text, w, h, bg, fg, edge)); i = len(self.signs)-1; self.box((c[0], c[1], c[2]-.03), (w+.08,h+.08,.05), edge, 'trim', rot=(0,yaw,0)); a = math.radians(yaw); ca, sa = math.cos(a), math.sin(a)
        P_ = [(c[0]+px*ca, c[1]+py, c[2]+.004-px*sa) for px, py in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]; ob = self.mesh(P_, [(0,1,2,3)], '#ffffff', 'prop', 'signs', uvs=[(0,0),(1,0),(1,1),(0,1)], flip_to=(sa,0,ca), bake=False); ob['sign'] = i
        if post: gy = self._floor(c[0], c[2]); [self.box((c[0]+q*(w/2-.08)*ca, (gy+c[1])/2, c[2]-.06), (.08,c[1]-gy+h/2,.07), DARK, 'wood') for q in ((-1,1) if w > .9 else (0,))]; self.block(c[0], c[2], w/2, .08); self.clear(c[0]-w/2, c[0]+w/2, c[2]-.12, c[2]+.05)
    def steps(self, x, z, w=1.3, n=2, col=STONE):
        for k in range(n): self.box((x, .06+k*.1, z-k*.24), (w,.12,.3), col, 'stone')
    def paving(self, x0, x1, z0, z1, tex='paving', col='#ffffff', y=.012): self.mesh([(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)], [(0,1,2,3)], col, 'stone', tex, flip_to=(0,1,0)); self.clear(x0, x1, z0, z1)
    # ── finish
    def _terrain(self):
        T = self.T; g0, g1, g2 = T['ground']; f0, f1 = T['far']; xs = np.r_[np.arange(self.xmin-44, self.xmin-8, 3.0), np.arange(self.xmin-8, self.xmax+8, .75), np.arange(self.xmax+8, self.xmax+46, 3.0)]; zs = np.r_[np.arange(-50, -14, 3.0), np.arange(-14, 5, .75), np.arange(5, 15, 2.0)]
        self.x0 = 0; VV = [(float(x), self.h(float(x), float(z)), float(z)) for z in zs for x in xs]; n = len(xs); F_ = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(zs)-1) for i in range(n-1)]
        ft = [f for f in self.foot if (f[1]-f[0])*(f[3]-f[2]) > .4 and f[3]-f[2] < 30]; wat = self.waters
        def col(P, nn):
            a = nz3(P*np.array([1,0,1]), .18, self.seed); b = nz3(P*np.array([1,0,1]), .6, self.seed+4); c = mix(g0, g1, ss(a+.25*b, -.35, .45)); c = mix(c, g2, ss(-a, .25, .75)*.7); c = mix(c, mix(f0, f1, ss(a, -.4, .5)), ss(-P[:,2], 15, 34))
            pz = PZ-np.sin(P[:,0]*.25)*.06; e = np.clip(1-np.abs(P[:,2]-pz)/1.3, 0, 1)*ss(b, -.5, .4); c = mix(c, T['edge'], e*.5 if self.pathkind else e*0)
            for a_, b_, sc in self.seas:
                k_ = ss(np.minimum(P[:,0]-a_, b_-P[:,0]) + .8*b, -1.6, .8)
                if 'shore_back' in T: k_ *= ss(P[:,2]-T['shore_back'], -1.5, .2)
                q_ = nz3(P*np.array([1,0,1]), .5, self.seed+9); rp = np.sin(P[:,2]*3.1 + P[:,0]*.5 + 1.4*q_)*.5+.5; c = mix(c, mix(mix(sc[0], sc[1], ss(q_, -.4, .5)), sc[2], rp**3*.55), k_)
            for f in ft:                                              # soft contact shade round buildings
                d = np.hypot(np.maximum(0, np.maximum(f[0]-P[:,0], P[:,0]-f[1])), np.maximum(0, np.maximum(f[2]-P[:,2], P[:,2]-f[3]))); c = c*(1-.16*ss(-d, -.7, 0))[:,None]
            for w in wat:
                d = np.hypot(np.maximum(0, np.maximum(w[0]-P[:,0], P[:,0]-w[1])), np.maximum(0, np.maximum(w[2]-P[:,2], P[:,2]-w[3]))); c = mix(c, '#f2dfb0' if T.get('beach', 1) else '#b89c78', ss(-d, -w[5]*.62, -w[5]*.3))
            return c
        ob = self.mesh(VV, F_, col, 'terrain', flip_to=(0,1,0), bake=False, smooth_=True, zone='all'); self.B.pop(('all','terrain','none',False)); ob.name = 'Terrain_World'; self.terr = ob
    def _path(self):
        if not self.pathkind: return
        self.zn = 'all'; self.x0 = 0; xs = np.arange(self.xmin-1, self.xmax+1.01, .25); hw = .56 if self.pathkind != 'stones' else .54; rr = random.Random(3+self.seed); V_, U_, F_ = [], [], []
        tex, col = dict(stones=('dirt', self.T.get('pathcol', '#ffffff')), dirt=('dirt', '#ffffff'), brick=('brick', '#f4c8b0'), cobble=('cobble', '#ffffff'), sand=('sand', '#ffffff'), tiles=('floortile', '#ffffff'), board=('deck', '#ffffff'), paving=('paving', '#ffffff'))[self.pathkind]; wob = .09 if tex in ('dirt', 'sand') else 0
        for k, x in enumerate(xs):
            for s in (-1, 1): z = pathz(x)+s*(hw+rr.uniform(-wob, wob)); V_.append((float(x), max(.014, self.h(float(x), z)+.012), z)); U_.append((x/TEXM[tex], -z/TEXM[tex]))
            if k and not self.insea(x, .3): b = 2*(k-1); F_.append((b, b+1, b+3, b+2))
        self.mesh(V_, F_, col, 'wood' if tex == 'deck' else 'stone', tex, U_, flip_to=(0,1,0))
        if self.pathkind == 'stones':
            x = self.xmin; pal = ['#f7f2e8','#eee6d4','#fcf9f2','#e5dcc8'] if not self.T.get('snow') else ['#e8eef6','#f4f8fc','#dce4f0']
            while x < self.xmax:
                for s in (-1, 1):
                    if rr.random() < .12 or self.insea(x, .3): continue
                    sx = x+rr.uniform(-.08,.08)+(.13 if s > 0 else 0); a, b = rr.uniform(.16,.24), rr.uniform(.12,.19); n = 9; yw = rr.uniform(0,3.1); R_ = [(sx+math.cos(2*math.pi*k/n)*a*(1+rr.uniform(-.13,.1)), pathz(sx)+s*.24+math.sin(2*math.pi*k/n)*b*(1+rr.uniform(-.13,.1))) for k in range(n)]
                    VV = [(sx, .042, pathz(sx)+s*.24)]+[(p[0],.036,p[1]) for p in R_]+[(sx+(p[0]-sx)*1.07,-.01,pathz(sx)+s*.24+(p[1]-pathz(sx)-s*.24)*1.07) for p in R_]; FF = [(0,1+k,1+(k+1)%n) for k in range(n)]+[(1+k,1+n+k,1+n+(k+1)%n,1+(k+1)%n) for k in range(n)]; c0 = rr.choice(pal)
                    ob = self.mesh(VV, FF, c0, 'stone', smooth_=True); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
                x += rr.uniform(.46,.58)
        self.foot.append((self.xmin-1, self.xmax+1, PZ-hw+.02, PZ+hw-.02))
    def _snowcaps(self):
        for (z, prof, tex, bake), obs in list(self.B.items()):
            if not prof.startswith('roof'): continue
            for ob in obs:
                me = ob.data; vs, fs, ix = [], [], {}
                for p in me.polygons:
                    if p.normal.z > .3 and p.area > .15:
                        f = []
                        for v in p.vertices:
                            if v not in ix: ix[v] = len(vs); co = me.vertices[v].co; vs.append((co.x, co.z, -co.y))
                            f.append(ix[v])
                        fs.append(f)
                if not fs: continue
                me2 = bpy.data.meshes.new('s'); me2.from_pydata([B(v) for v in vs], [], fs); me2.update(); bm = bmesh.new(); bm.from_mesh(me2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=6, use_grid_fill=True); bed = {v.index for e in bm.edges if e.is_boundary for v in e.verts}; bm.verts.ensure_lookup_table(); bm.normal_update()
                be = [v for v in bm.verts if v.is_boundary]
                for v in bm.verts:
                    k = K(np.array(v.co)[None])[0]; n_ = float(nz3(k[None], 1.6, 3)[0]); v.co = v.co + Vector((0,0,(.012 if v.is_boundary else .10+.05*n_)))
                bm.to_mesh(me2); bm.free(); o2 = link(bpy.data.objects.new('snow', me2)); shade_smooth(o2); self._col(o2, mix('#c4d6f0', '#fdfeff', ss(K(N(o2))[:,1], .3, .95))); self.B.setdefault((z,'snow','none',True), []).append(o2)
    def finish(self, LM=1024, spp=24, bake=True, preview=False):
        if self.T.get('snow'): self._snowcaps()
        self._terrain(); self._path(); self._sign_atlas(); W_ = []; EX = []
        for i, ((z, prof, tex, bk), obs) in enumerate(sorted(self.B.items(), key=lambda q: str(q[0]))):
            for o in obs:
                if tex == 'none' and 'UVMap' not in o.data.uv_layers: _uv0(o, 'UVMap')
                if not len(o.data.uv_layers): self._uv(o, tex)
                if len(o.data.uv_layers): o.data.uv_layers[0].name = 'UVMap'
            ob = join(obs, f'Z_{z}__{prof}__{tex}__{"lm" if bk else "no"}'); vmat(ob, ob.name); EX.append(ob)
            if bk: W_.append(ob)
        vmat(self.terr, 'terrain'); EX.append(self.terr); lmfile = None
        if bake and W_: lmfile = self._bake(W_, EX, LM, spp)
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for o in EX:
            keep = o in W_; o.select_set(True)
            if o is self.terr:
                for u in list(o.data.uv_layers): o.data.uv_layers.remove(u)
        raw = self.out + '/models/_world_raw.glb'
        bpy.ops.export_scene.gltf(filepath=raw, export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_materials='EXPORT', export_normals=True, export_texcoords=True)
        import quantize; quantize.run(raw, self.out + '/models/world.glb', keep_uv=True, world=True); os.remove(raw)
        self._json(lmfile); print('WORLD', self.name, 'KB', os.path.getsize(self.out + '/models/world.glb')//1024, 'lm', lmfile and os.path.getsize(self.out + '/textures/' + lmfile)//1024, 'tris', sum(tris(o) for o in EX), 'meshes', len(EX), 'trees', len(self.trees), f'{time.time()-self.t0:.0f}s', flush=True)
    def _sign_atlas(self):
        if not self.signs: return
        S = 1024; im = Image.new('RGB', (S, S), '#c49464'); d = ImageDraw.Draw(im); y = x = rowh = 0; rects = []; ppm = 190
        fnt = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Baloo2-Bold.ttf'); fnt = fnt if os.path.exists(fnt) else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
        for text, w, h, bg, fg, edge in self.signs:
            pw, ph = int(min(S, w*ppm)), int(h*ppm)
            if x+pw > S: x = 0; y += rowh+4; rowh = 0
            r = random.Random(len(text)); d.rectangle((x,y,x+pw,y+ph), fill=bg)
            for _ in range(int(pw/3)): yy = y+r.uniform(2,ph-2); xx = x+r.uniform(0,pw*.8); cc = tuple(int(v*255) for v in mix(bg, '#ffffff' if r.random() > .5 else edge, .16)); d.line((xx,yy,min(x+pw,xx+r.uniform(20,80)),yy+r.uniform(-1,1)), fill=cc, width=2)
            d.rounded_rectangle((x+4,y+4,x+pw-4,y+ph-4), 8, outline=fg, width=2); lines = text.split('\n'); fs = int(ph*.62/len(lines)); 
            while fs > 8:
                f = ImageFont.truetype(fnt, fs)
                if max(d.textlength(t, font=f) for t in lines) < pw-22: break
                fs -= 1
            for k, t in enumerate(lines): d.text((x+pw/2, y+ph/2+(k-(len(lines)-1)/2)*fs*1.12), t, font=f, fill=fg, anchor='mm')
            rects.append((x,y,pw,ph)); x += pw+4; rowh = max(rowh, ph)
        H_ = 1
        while H_ < y+rowh: H_ *= 2
        im = im.crop((0,0,S,H_)); im.save(self.out + '/textures/signs.webp', quality=88)
        for key, obs in self.B.items():
            for o in obs:
                if 'sign' in o: x,y,pw,ph = rects[o['sign']]; l = o.data.uv_layers[0]; u = np.empty(len(l.data)*2); l.data.foreach_get('uv', u); u = u.reshape(-1,2); u[:,0] = (x+1+u[:,0]*(pw-2))/S; u[:,1] = 1-(y+1+(1-u[:,1])*(ph-2))/H_; l.data.foreach_set('uv', u.ravel())
    def _bake(self, W_, EX, LM, spp):
        for o in EX:
            u = o.data.uv_layers.new(name='UV1')
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for o in W_: o.select_set(True); o.data.uv_layers.active = o.data.uv_layers['UV1']; o.data.uv_layers['UV1'].active_render = True
        bpy.context.view_layer.objects.active = W_[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=.0015, area_weight=0, correct_aspect=True, scale_to_bounds=False); bpy.ops.uv.pack_islands(margin=.0025, rotate=False, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
        sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
        wd = bpy.data.worlds.new('sky'); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes.get('Background'); bg.inputs[0].default_value = (.34,.70,1.0,1); bg.inputs[1].default_value = 2.05
        img = bpy.data.images.new('lm', LM, LM, alpha=True, float_buffer=True); img.generated_color = (0,0,0,0); added = []
        for o in W_:
            for m in o.data.materials: nt = m.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); n.image = img; uvn = nt.nodes.new('ShaderNodeUVMap'); uvn.uv_map = 'UV1'; nt.links.new(uvn.outputs[0], n.inputs[0]); nt.nodes.active = n
        for o in EX: o.hide_render = any(k in o.name for k in ('__distant__', '__glow__', '__clear__'))
        # One bake pass for a shared UV atlas. Keep the export meshes independent.
        pieces=[]
        for ob in W_:
            tmp=ob.copy(); tmp.data=ob.data.copy(); link(tmp); pieces.append(tmp); ob.hide_render=True
        combined=join(pieces, 'LightingProxy')
        bpy.ops.object.bake(type='DIFFUSE' , pass_filter={'DIRECT','INDIRECT'}, margin=4, use_clear=True, target='IMAGE_TEXTURES')
        bpy.data.objects.remove(combined,do_unlink=True)
        for ob in W_: ob.hide_render=False
        px = np.array(img.pixels[:], np.float32).reshape(LM, LM, 4); rgb = np.clip(px[...,:3]*.28, 0, 1); ok_ = px[...,3] > .5; hi = np.percentile(rgb[ok_], 80, axis=0); rgb = rgb*.74 + hi*.26*np.array([1.04,1.0,.97]);  rgb = np.where(px[...,3:4] > .5, rgb, np.array([.12,.2,.3])); im = Image.fromarray((np.flipud(rgb)*255+.5).astype(np.uint8)); fn = f'{self.name}_lightmap.webp'; im.save(self.out + '/textures/' + fn, quality=84, method=6)
        for o in W_: o.data.uv_layers.active = o.data.uv_layers['UVMap']; o.data.uv_layers['UVMap'].active_render = True
        for o in EX:
            if o not in W_ and 'UV1' in o.data.uv_layers: _uv0(o, 'UV1')
        return fn
    def _json(self, lm):
        cs = .3; X = np.arange(self.xmin-6, self.xmax+6, cs); Z = np.arange(self.mz[0], self.mz[1], cs); GX, GZ = np.meshgrid(X, Z); D = np.full(GX.shape, 99.)
        for f in self.foot: D = np.minimum(D, np.hypot(np.maximum(0, np.maximum(f[0]-GX, GX-f[1])), np.maximum(0, np.maximum(f[2]-GZ, GZ-f[3]))))
        t = np.clip(D/.46, 0, 1); M = t*t*(3-2*t); M[D <= .03] = 0; hs = np.array([[self.h(float(x), float(z)) for x in X] for z in Z])
        for w in self.waters: M[hs < w[4]+.08] = 0
        j = dict(name=self.name, zones=self.zones, theme=self.theme, leaf=self.T['leaf'], grass=self.T['grass'], density=self.T['density'], flowers=self.T['flowers'], snow=bool(self.T.get('snow')), lightmap=lm, signs=bool(self.signs), tex=sorted({k[2] for k in self.B if k[2] not in ('none',)}), decks=self.decks, obstacles=self.obs, marks=self.marks,
                 trees=[[round(v, 2) for v in t_] for t_ in self.trees if not self.insea(t_[0], .6)], water=[[round(v, 2) for v in w] for w in self.waters], **({'sea': [[round(a, 2), round(b, 2)] for a, b, _ in self.seas]} if self.seas else {}), **({'waterCol': self.T['waterCol']} if self.T.get('waterCol') else {}), bounds=[self.xmin, self.xmax],
                 meadow=dict(x0=float(X[0]), z0=float(Z[0]), cs=cs, nx=len(X), nz=len(Z), mask=base64.b64encode((M*255).astype(np.uint8).tobytes()).decode(), hmin=-3.0, hs=.02, h=base64.b64encode(np.clip((hs+3)/.02, 0, 65535).astype('<u2').tobytes()).decode()))
        j.update({k: getattr(self, k) for k in ('ramps', 'shut') if hasattr(self, k)})   # ways over a step or stairs; gaps too narrow to walk through
        json.dump(j, open(self.out + '/world.json', 'w'), separators=(',', ':'), ensure_ascii=False)
