import bpy,sys,os,quantize
src,dst,ratio,uv=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]=='1'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.name!='page' and not o.name.startswith('Icosphere'):
        bpy.context.view_layer.objects.active=o; m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio
        if o.modifiers[0]!=m: o.modifiers.move(len(o.modifiers)-1,0)
        bpy.ops.object.modifier_apply(modifier='d'); print(o.name,len(o.data.vertices))
        ca=o.data.color_attributes; 
        if len(ca): ca.active_color=ca[0]; ca.render_color_index=0
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
t=dst+'.raw.glb'; bpy.ops.export_scene.gltf(filepath=t,export_format='GLB',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_skins=True,export_animations=False,export_def_bones=False)
quantize.run(t,dst,keep_uv=uv); os.remove(t); print(os.path.getsize(dst)//1024,'KB')
