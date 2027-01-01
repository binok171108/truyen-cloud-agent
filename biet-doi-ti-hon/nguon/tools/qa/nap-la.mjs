// node tools/qa/nap-la.mjs — sample both the interactive and narrated closures.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import { open } from './lib.mjs'
const dir=process.env.SHOTS||'/tmp/nap-la'
const spec=JSON.parse(fs.readFileSync('ch04/src/junction.json'))
fs.mkdirSync(dir,{recursive:true})
const {p,close,errs}=await open('',{w:960,h:520})
try{
 const host=new URL(p.url()).origin
 await p.addInitScript(()=>{
  const R=requestAnimationFrame
  window.requestAnimationFrame=fn=>R(t=>{const a=window.pc?.Application.getApplication();if(a)a.autoRender=false;fn(t)})
 })
 await p.goto((process.env.BOOK_URL||host)+'/ch04/?gpu=webgl')
 await p.waitForFunction(()=>window.__propsReady&&window.__story?.step&&document.getElementById('loader')?.classList.contains('hide'),null,{timeout:70000})
 await p.evaluate(()=>{
  const a=pc.Application.getApplication(),tick=a.update.bind(a),tasks=new Map(),clear=clearTimeout
  let now=performance.now(),id=0
  a.update=()=>{}
  performance.now=()=>now
  window.setTimeout=(f,ms,...args)=>{tasks.set(--id,[()=>f(...args),now+(ms||0)]);return id}
  window.clearTimeout=k=>k<0?tasks.delete(k):clear(k)
  window.advance=ms=>{
   for(let i=0;i<ms;i+=20){
    now+=20;for(const [key,[f,t]] of [...tasks])if(t<=now&&tasks.delete(key))f()
    tick(.02)
   }
  }
  __story.goToScene(1,{instant:true,targetBeat:3})
 })
 const sample=async(name,ms,angle,dom=false)=>{
  const state=await p.evaluate(({name,ms})=>{
   advance(ms)
   const a=pc.Application.getApplication(),{world,script}=__story
   const lid=world.props.nap, pos=lid.getPosition(),bread=world.props['event'+(__story.getSceneIdx()+1)]
   let jpg
   if(name){
    a.render()
    jpg=a.graphicsDevice.canvas.toDataURL('image/jpeg',.95).split(',')[1]
   }
   return {angle:lid.getLocalEulerAngles().z,enabled:lid.enabled,hinge:[pos.x,pos.y,pos.z],done:!!script.scenes[1].beats[3].interactive.__done,
    bread:bread.enabled?[bread.getPosition().x,bread.getPosition().y,bread.getPosition().z]:null,jpg}
  },{name,ms})
  if(name){
   fs.writeFileSync(dir+'/'+name+'.jpg',Buffer.from(state.jpg,'base64'))
   delete state.jpg
   if(dom)await p.screenshot({path:dir+'/'+name+'-ui.jpg',quality:92})
  }
  console.log(name||'step',JSON.stringify(state))
  assert(state.enabled)
  assert(state.hinge.every((v,i)=>Math.abs(v-spec.air[i]-spec.hingeOffset[i])<.002))
  assert(Math.abs(state.angle-angle)<.1)
  return state
 }
 const step=(s,b)=>p.evaluate(([s,b])=>__story.step(s,b),[s,b])
 await sample('01-open',2300,spec.openAngle,true)
 const pad=p.locator('.kb-pad')
 await pad.first().waitFor({timeout:3500})
 const box=await pad.first().boundingBox()
 assert(box&&box.y>0&&box.x>0)
 await p.mouse.click(box.x+box.width/2,box.y+box.height/2)
 await sample('02-turn',320,spec.openAngle/2)
 const closed=await sample('03-closed',540,0,true)
 assert(closed.done)
 await step(1,4)
 const through=await sample('04-slide',810,0)
 assert(through.bread&&Math.abs(through.bread[0]-spec.food[0])<.06)
 assert.equal((await sample(null,700,0)).bread,null)
 await step(1,5)
 await sample('05-reopen',1150,spec.openAngle)
 await p.evaluate(()=>{__story.goToScene(3,{instant:true,targetBeat:3});advance(1800)})
 await step(3,4)
 await sample('06-swallow',1040,0)
 assert.equal((await sample(null,1200,0)).bread,null)
 await step(3,5)
 await sample(null,1000,spec.openAngle)
 assert.deepEqual(errs,[])
}finally{await close()}
