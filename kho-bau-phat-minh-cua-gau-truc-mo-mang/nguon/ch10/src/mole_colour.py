"""The shared chuotchui.glb lost its texture when it was made light (it renders white). This makes a light copy for chapter 10 with the picture painted into vertex colours."""
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
import bpy, numpy as np, quantize
src, dst = '/home/user/book/models/cast/chuotchui.glb', '/home/user/book/ch10/models/cast/chuotchui.glb'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
for o in list(bpy.data.objects):
    print(o.name, o.type, len(o.data.vertices) if o.type == 'MESH' else '', [m.name for m in o.data.materials] if o.type == 'MESH' else '')
    if o.type != 'MESH' or o.name.startswith('Ico'): continue
    me = o.data; img = next((n.image for m in me.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'), None); print(img and img.size[:], me.uv_layers.keys())
    a = np.array(img.pixels[:], np.float32).reshape(img.size[1], img.size[0], 4); u = np.empty(len(me.loops)*2); me.uv_layers[0].data.foreach_get('uv', u); u = u.reshape(-1, 2) % 1.0
    x = np.clip((u[:,0]*img.size[0]).astype(int), 0, img.size[0]-1); y = np.clip((u[:,1]*img.size[1]).astype(int), 0, img.size[1]-1); c = a[y, x]
    vi = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); n = len(me.vertices); s = np.zeros((n, 3)); k = np.bincount(vi, minlength=n)
    for q in range(3): s[:,q] = np.bincount(vi, c[:,q], minlength=n)/np.maximum(k, 1)
    ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color_srgb', np.c_[s, np.ones(n)].ravel()); me.color_attributes.active_color = ca; me.color_attributes.render_color_index = 0
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 1
    if r < 1: bpy.context.view_layer.objects.active = o; m = o.modifiers.new('d', 'DECIMATE'); m.ratio = r; o.modifiers.move(len(o.modifiers)-1, 0); bpy.ops.object.modifier_apply(modifier='d')
    mat = me.materials[0]; nt = mat.node_tree; bs = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); [nt.links.remove(l) for l in list(bs.inputs['Base Color'].links)]; v = nt.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'Col'; nt.links.new(v.outputs[0], bs.inputs['Base Color']); print(len(me.vertices))
for o in list(bpy.data.objects):
    if o.name.startswith('Ico'): bpy.data.objects.remove(o)
t = '/tmp/w10/mole.raw.glb'; bpy.ops.export_scene.gltf(filepath=t, export_format='GLB', export_yup=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_skins=True, export_animations=False, export_def_bones=False)
quantize.run(t, dst); print(os.path.getsize(dst)//1024, 'KB')
