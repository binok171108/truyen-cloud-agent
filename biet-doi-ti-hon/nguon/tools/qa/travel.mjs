import './pwpatch.mjs'
import {open} from './lib.mjs'
import {watch,report} from './watch.mjs'
import fs from 'node:fs'
let {p,errs,close}=await open('',{w:960,h:520})
const host=new URL(p.url()).origin
await p.addInitScript(()=>{
 const R=requestAnimationFrame
 window.requestAnimationFrame=fn=>R(ts=>{let a=window.pc?.Application?.getApplication?.();if(a)a.autoRender=false;fn(ts)})
})
fs.mkdirSync('/tmp/travel',{recursive:true})
for(const n of process.argv.slice(2)){
 try{
 console.log(n,'start',Date.now());errs.length=0
 await p.goto(host+'/ch'+n+'/index.html?gpu=webgl')
 await p.waitForFunction(()=>window.__propsReady&&window.__story&&document.querySelector('#loader')?.classList.contains('hide'),null,{timeout:38000})
 await watch(p)
 const img=async(file)=>{await p.evaluate(()=>new Promise(r=>{let a=pc.Application.getApplication();a.autoRender=false;a.renderNextFrame=true;a.once('frameend',()=>requestAnimationFrame(()=>requestAnimationFrame(r)))}));await p.screenshot({path:file,type:'jpeg',quality:85})}
 await p.addStyleTag({content:'.subtitle-dock,.kb-home,.kb-voice,#mode-badge,#perf-pill,.action-zone,.kb-bubble{display:none!important}'})
 await p.waitForTimeout(550)

 console.log(n,'poster',Date.now())
 let result=await p.evaluate(()=>{
 const st=window.__story, app=pc.Application.getApplication(), errors=[]
 const time=performance.now.bind(performance);let now=time()
 performance.now=()=>now
 const timer=setTimeout,clear=clearTimeout,timers=new Map();let count=0
 window.setTimeout=(fn,ms,...args)=>{const ref=--count;timers.set(ref,[()=>fn(...args),now+(ms||0)]);return ref}
 window.clearTimeout=k=>k<0?timers.delete(k):clear(k)
 const step=ms=>{for(let j=0;j<ms;j+=40){now+=40;for(const [id,[fn,t]] of [...timers])if(now>=t&&timers.delete(id))fn();app.update(.04)}}
 for(let [s,sc] of st.script.scenes.entries()){
  for(let [j,b] of sc.beats.entries()){
   st.step(s,j);step(j?440:(sc.travelMs||3400)+1800)
   if(st.getSceneIdx()!=s||st.getBeatIdx()!=j)errors.push([s,j,'miss'])
   if(b.interactive?.drive)window.__drive?.(1)
   if(b.interactive?.onDone)for(let cmd of b.interactive.onDone)st.world.run(cmd)
  }
 }
 performance.now=time;window.setTimeout=timer;window.clearTimeout=clear
 return errors
 })
 console.log('beats',n,JSON.stringify(result))
 await report(p,n,'journey',errs)
 const view=Number('0122231232121222312212112232123'[+n])
 for(const s of (process.env.VIEW||(['02','03','10','24'].includes(n)?'123':String(view))).split('').map(Number)){
  await p.evaluate(s=>window.__story.goToScene(s,{instant:true,targetBeat:1}),s)
  await p.evaluate(()=>{const a=pc.Application.getApplication();for(let i=0;i<31;i++)a.update(.04)})
  await img('/tmp/travel/'+n+'-'+s+'.jpg');if(s===view)fs.copyFileSync('/tmp/travel/'+n+'-'+s+'.jpg','/tmp/poster-'+n+'.jpg')
 }
 }catch(e){console.log(n,'FAIL',e.message)}
}
await close()
