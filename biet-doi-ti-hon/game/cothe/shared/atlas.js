// Only soft contact shadows. Architecture, terrain and planting live in world.glb.
export function atlas(app,root,n){
 if(n===1)return ()=>{}
 const ink=document.createElement('canvas');ink.width=ink.height=96
 const c=ink.getContext('2d'),g=c.createRadialGradient(48,48,0,48,48,48)
 g.addColorStop(0,'#48284489');g.addColorStop(1,'#48284400');c.fillStyle=g;c.fillRect(0,0,96,96)
 function plane(a,x,y,z,w,h,flat=false,alpha=false){
  const tex=new pc.Texture(app.graphicsDevice,{format:pc.PIXELFORMAT_SRGBA8,mipmaps:true});tex.setSource(a)
  const m=new pc.StandardMaterial();m.useLighting=false;m.emissive=new pc.Color(1,1,1);m.emissiveMap=tex;m.cull=pc.CULLFACE_NONE
  if(alpha){m.opacityMap=tex;m.opacityMapChannel='a';m.blendType=pc.BLEND_NORMAL;m.depthWrite=false}
  m.update()
  const e=new pc.Entity('FootShadow');root.addChild(e);e.addComponent('render',{type:'plane',castShadows:false,receiveShadows:false})
  e.render.meshInstances[0].material=m;e.setLocalScale(w,1,h);e.setEulerAngles(flat?0:90,0,0);e.setPosition(x,y,z);return m
 }
 plane(ink,0,.033,0,.82,.51,true,true)
 const src=root.children.at(-1);src.name='FootShadow';src.enabled=false
 let pool=[]
 return (el)=>{
  let i=0
  for(const a of Object.values(window.__story?.cast?.actors||{})){
   if(!a.wrap.enabled||a.visible===false||a.spec.hover)continue
   if(!pool[i]){pool[i]=src.clone();root.addChild(pool[i])}
   const e=pool[i++];e.enabled=true;e.setPosition(a.curX,.036,a.curZ)
  }
  for(;i<pool.length;i++)pool[i].enabled=false
 }
}
