import fs from 'node:fs'
const {open}=await import(process.env.LIB||'./lib.mjs')
const dir=process.env.SHOTS||'/tmp/booksets'
fs.mkdirSync(dir,{recursive:true})
const {p,errs,snap,close}=await open('',{w:920,h:486})
const host=new URL(p.url()).origin
await p.addInitScript(()=>{
 const R=requestAnimationFrame
 window.requestAnimationFrame=fn=>R(ts=>{let a=window.pc?.Application?.getApplication?.();if(a)a.autoRender=false;fn(ts)})
})
for(const n of process.argv.slice(2)){
 try{
 errs.length=0;await p.goto(host+'/ch'+n+'/index.html?gpu=webgl')
 await p.waitForFunction(()=>window.__story&&window.__propsReady!==false&&document.querySelector('#loader')?.classList.contains('hide'),null,{timeout:48000})
 for(const s of (process.env.VIEW||'0123').split('').map(Number)){
  await p.evaluate(s=>{__story.goToScene(s,{instant:true,targetBeat:0});const a=pc.Application.getApplication();for(let i=0;i<42;i++)a.update(.04)},s)
  await snap(dir+'/'+n+'-'+s+'.jpg')
 }
 console.log(n,errs.length?errs:'OK')
 }catch(e){console.log(n,e.message)}
}
await close()
