"""shared little prop tools: crisp trim without remesh (lo), real letters from the story font (word), rods along points (rx)"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
FONT = '/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf'
rx = lambda pts: [cap(pts[k][:3], pts[k+1][:3], pts[k][3], pts[k+1][3]) for k in range(len(pts)-1)]
def lo(name, parts, res=.4, pivot=None, ao=0, extra=(), hard=True):   # straight from the primitives; extra = finished objects to join
    obs = list(extra)
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me))
        if hard: bpy.context.view_layer.objects.active = o; o.data.polygons.foreach_set('use_smooth', np.zeros(len(o.data.polygons), bool)); m = o.modifiers.new('s', 'EDGE_SPLIT'); m.split_angle = math.radians(38); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.modifier_apply(modifier='s'); shade_smooth(o)
        paint(o, col, ao=ao, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def word(t, size=.1, depth=.01, at=(0,0,0), rot=(0,0,0), col='#4c4a60', mirror=False, res=2, each=False):
    """letters standing upright, facing +z, centred at `at`; rot turns them about that point; mirror = left-right swapped"""
    c = bpy.data.curves.new('w', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.size = size; c.extrude = depth/2; c.resolution_u = res; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    o = link(bpy.data.objects.new('w', c)); activate(o); bpy.ops.object.convert(target='MESH'); o = bpy.context.active_object; co = V(o).copy(); co[:,1] -= (co[:,1].max()+co[:,1].min())/2; co[:,0] -= (co[:,0].max()+co[:,0].min())/2
    if mirror: co[:,0] *= -1
    P = (rotm(rot) @ co.T).T+np.array(at, float); setV(o, KB(P)); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o.data.update(); o.data.materials.clear(); paint(o, col, ao=0, jitter=0); return o
def skin(name, parts, voxel, tris_max, pivot=None, extra=(), **k):   # sculpted mass + crisp extras in one node
    o = sculpt(name, parts, voxel, tris_max=tris_max, **k)
    if extra: o = join([o]+list(extra), name); o.data.materials.clear(); vmat(o, name)
    if pivot is not None: set_pivot(o, pivot)
    return o
