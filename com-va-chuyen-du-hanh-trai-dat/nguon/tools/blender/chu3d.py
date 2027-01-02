"""raised 3D letters (Baloo 2, Vietnamese):  chu(name, text, size, depth, (x, y, z), colour, hi=top colour) -> one painted node, centred at x, baseline y"""
from claylib import *
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Baloo2-Bold.ttf')
def chu(name, text, size, depth, at, col, hi=None, res=2, w_max=None, lung=False):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = text; cu.font = bpy.data.fonts.load(FONT, check_existing=True); cu.size = size; cu.align_x = 'CENTER'; cu.extrude = depth/2; cu.resolution_u = res if size > .1 else 1;
    ob = link(bpy.data.objects.new(name, cu)); activate(ob); bpy.ops.object.convert(target='MESH'); ob = bpy.context.view_layer.objects.active; ob.name = name
    P = V(ob); w = P[:,0].max()-P[:,0].min(); k = min(1, w_max/w) if w_max else 1; Q = np.stack([P[:,0]*k+at[0], P[:,1]*k+at[1], P[:,2]+at[2]+depth/2], 1); setV(ob, KB(Q)); ob.data.update()
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=size*.004); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update()
    if not lung: bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.y > .9], context='FACES')      # nobody sees the back of a letter that lies on something
    bm.to_mesh(ob.data); bm.free()
    base = colfn(col); paint(ob, (lambda P, n: mix(col, hi, ss(n[:,1]*.4+n[:,2]*.6, .1, .7))) if hi else col, ao=0, jitter=.01); ob.data.polygons.foreach_set('use_smooth', np.zeros(len(ob.data.polygons), bool)); vmat(ob, name); return ob
