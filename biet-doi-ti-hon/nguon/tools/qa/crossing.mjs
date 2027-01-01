import './pwpatch.mjs'
import {open} from './lib.mjs'
import fs from 'node:fs'
const {p,errs,close}=await open('',process.env.POSTERS?{w:960,h:520}:{w:800,h:416})
const host=new URL(p.url()).origin
const folder=process.env.SHOTS||'/tmp/crossing'
fs.mkdirSync(folder,{recursive:true})
await p.addInitScript(()=>{
 const R=requestAnimationFrame
 window.requestAnimationFrame=fn=>R(t=>{const a=window.pc?.Application.getApplication();if(a)a.autoRender=false;fn(t)})
})
let bad=0
for(const n of process.argv.slice(2)){
 try{
 errs.length=0
 await p.goto(host+'/ch'+n+'/?gpu=webgl')
 await p.waitForFunction(()=>window.__propsReady&&window.__story&&__story.step)
 await p.evaluate(()=>{
  const a=pc.Application.getApplication(),st=__story,tasks=new Map()
  const tick=a.update.bind(a);a.update=()=>{}
  let now=performance.now(),key=0
  performance.now=()=>now
  const clear=clearTimeout
  window.setTimeout=(fn,ms,...args)=>{tasks.set(--key,[()=>fn(...args),now+(ms||0)]);return key}
  window.clearTimeout=k=>k<0?tasks.delete(k):clear(k)
  const cam=a.root.findByName('MainCamera')
  const scenery=a.root.findComponents('render').filter(r=>['Terrain_World','Landscape','TreeBillboardCanopies','InstancedGrassCarpet'].includes(r.entity.name))
  if(scenery.filter(r=>r.entity.name==='Terrain_World').length!==1)throw Error('expected one terrain')
  window.runPath=(ms)=>{
   const out=[]
   for(let j=0;j<ms;j+=40){
    now+=40;for(const [i,[fn,t]] of [...tasks])if(t<=now&&tasks.delete(i))fn()
    tick(.04)
    for(const r of scenery)if(!r.enabled||!r.entity.enabled)throw Error('hidden '+r.entity.name)
    const pos=cam.getPosition()
    const hero=st.cast.actors.com
    // No render in the fast path. The renderer's cached camera matrix can
    // still belong to the previous frame, so project using the live transform.
    const v=new pc.Vec3(hero.curX,.65,hero.curZ).sub(pos)
    const half=Math.tan(cam.camera.fov*Math.PI/360)*(cam.camera.horizontalFov?1:cam.camera.aspectRatio)
    const screen=.5+.5*v.dot(cam.right)/(half*v.dot(cam.forward))
    out.push([pos.x,pos.y,pos.z,st.cast.actors.com.curX,st.cast.actors.lichnho.curX,screen])
   }
   return out
  }
  window.beginPath=s=>{
   const from=st.script.scenes[s-1],to=st.script.scenes[s]
   st.goToScene(s-1,{instant:true,targetBeat:from.beats.length-1});runPath(2200)
   st.step(s,0)
   return to.travelMs||2300
  }
 })
 if(process.env.POSTERS){
  const view=Number("0013111111133110111111131110330"[+n])
  const views=process.env.VIEW==='auto'?(n==='01'?'034':n==='04'?'014':'013'):process.env.VIEW||String(view)
  for(const s of views.split('').map(Number)){
   const jpg=await p.evaluate(s=>{
    __story.goToScene(s,{instant:true,targetBeat:0});runPath(2400)
    const a=pc.Application.getApplication();a.render()
    return a.graphicsDevice.canvas.toDataURL('image/jpeg',.93).split(',')[1]
   },s)
   fs.writeFileSync(folder+'/'+n+'-'+s+'.jpg',Buffer.from(jpg,'base64'))
   if(s===view)fs.copyFileSync(folder+'/'+n+'-'+s+'.jpg','/tmp/poster-'+n+'.jpg')
  }
 }
 for(const s of (process.env.PATHS||'1234').split('').map(Number)){
  const ms=await p.evaluate(s=>beginPath(s),s),trace=[]
  const shots=+(process.env.COUNT||0)
  let passed=0
  for(let i=0;i<=shots;i++){
   const next=shots?Math.round(i*ms/shots/40)*40:ms
   trace.push(...await p.evaluate(dt=>runPath(dt),next-passed))
   passed=next
   if(shots){
    await p.evaluate(()=>new Promise(r=>{const a=pc.Application.getApplication();a.renderNextFrame=true;a.once('frameend',()=>requestAnimationFrame(()=>requestAnimationFrame(r)))}))
    await p.screenshot({path:folder+'/'+n+'-'+s+'-'+String(i).padStart(2,'0')+'.jpg',quality:89})
   }
  }
  const dist=(p,q)=>Math.hypot(...p.slice(0,3).map((v,j)=>v-q[j]))
  const max=Math.max(...trace.slice(1).map((v,i)=>dist(v,trace[i])))
  const xs=trace.map(v=>v[5])
  if(xs.some(x=>!isFinite(x)||x<0||x>1))errs.push('outside '+s+' '+Math.min(...xs)+' '+Math.max(...xs))
  if(!isFinite(max)||max>.75)errs.push('camera '+s+' '+max)
  fs.writeFileSync(folder+'/'+n+'-'+s+'.json',JSON.stringify(trace))
 }
 console.log(n,errs.length?errs:'OK');bad+=errs.length
 }catch(e){console.error(n,e.message);bad++}
}
await close();process.exitCode=bad?1:0
