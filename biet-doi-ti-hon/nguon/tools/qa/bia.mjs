// node tools/qa/bia.mjs — render the contents banner from the courtyard in scene 1.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {open} from './lib.mjs'
const {p,close,errs}=await open('',{w:1600,h:640})
try{
 await p.addInitScript(()=>{
  const R=requestAnimationFrame
  window.requestAnimationFrame=fn=>R(t=>{const a=window.pc?.Application.getApplication();if(a)a.autoRender=false;fn(t)})
 })
 await p.goto(new URL('/ch01/?gpu=webgl',p.url()).href)
 await p.waitForFunction(()=>window.__propsReady&&window.__story?.step,null,{timeout:80000})
 const data=await p.evaluate(()=>{
  const st=window.__story,a=pc.Application.getApplication()
  st.goToScene(0,{instant:true,targetBeat:0})
  st.world.camera.focus({target:[-12.40,.83,-.70],dist:3.72,pitch:6,yaw:0,fov:41},true)
  for(let i=0;i<30;i++)a.update(.025)
  a.render()
  return a.graphicsDevice.canvas.toDataURL('image/webp',.91).split(',')[1]
 })
 assert.deepEqual(errs,[])
 fs.writeFileSync(process.env.OUT||'shared/cover.webp',Buffer.from(data,'base64'))
}finally{await close()}
