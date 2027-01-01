// node tools/qa/doc-het.mjs 01 02 ... — run play, arm, pairs and walk checks
// together on one page. Advance the real scene in fixed 25 ms ticks, sampling
// wrists every 50 ms. This does not replace looking at the rendered images.
import { open } from './lib.mjs'
import { watch, report } from './watch.mjs'
import { watchArms, watchPairs } from './quan-sat.mjs'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const {p,close,errs}=await open('',{log:false})
const host=process.env.BOOK_URL||new URL(p.url()).origin
let failures=0
try{
 await p.addInitScript(()=>{
  document.addEventListener('load',e=>{
   if(!e.target.src?.includes('playcanvas.min.js'))return
   // No pixels are needed for the logic test. Keep the real scene and cameras.
   const proto=pc.Application.prototype, start=proto.start
   proto.start=function(){this.autoRender=false;this.renderNextFrame=false;return start.call(this)}
  },true)
 })
 for(const n of process.argv.slice(2)){
  const start=Date.now()
  errs.length=0
  try{
   await p.goto(host+'/ch'+n+'/?gpu=webgl')
   await p.waitForFunction(()=>window.__propsReady&&window.__story?.step&&document.getElementById('loader')?.classList.contains('hide'),null,{timeout:80000})
   const loaded=Date.now()
   await watch(p)
   await watchPairs(p)
   await watchArms(p)
   const state=await p.evaluate(()=>{
    const a=pc.Application.getApplication(), st=__story, hero=st.cast.actors.com
    const tick=a.update.bind(a), tasks=new Map(), oldClear=clearTimeout,oldCancel=cancelAnimationFrame
    a.autoRender=false
    a.update=()=>{}
    let now=performance.now(), id=0, sample=0, count=0, interactions=0
    performance.now=()=>now
    const schedule=(fn,ms,repeat)=>{tasks.set(--id,{fn,t:now+(ms||0),repeat});return id}
    window.setTimeout=(f,ms,...args)=>schedule(()=>f(...args),ms)
    window.setInterval=(f,ms,...args)=>schedule(()=>f(...args),ms,ms)
    window.requestAnimationFrame=f=>schedule(()=>f(now),25)
    window.clearInterval=window.clearTimeout=k=>k<0?tasks.delete(k):oldClear(k)
    window.cancelAnimationFrame=k=>k<0?tasks.delete(k):oldCancel(k)
    const key=()=>'s'+(st.getSceneIdx()+1)+'b'+(st.getBeatIdx()+1)
    const wait=ms=>{
     for(let i=0;i<ms;i+=25){
      now+=25
      for(const [k,v] of [...tasks])if(v.t<=now&&tasks.has(k)){
       if(v.repeat)v.t+=v.repeat
       else tasks.delete(k)
       v.fn()
      }
      tick(.025)
      if(++sample%2===0)window.__sample(key(),sample%4===0?.05:0)
     }
    }
    const tap=()=>{
     for(const type of ['pointerdown','pointerup'])document.getElementById('app-shell').dispatchEvent(new PointerEvent(type,{bubbles:true,clientX:400,clientY:142,pointerId:1}))
    }
    const choose=(sel,i=0)=>{
     const btn=document.querySelectorAll(sel)[i]
     if(!btn)throw Error(key()+' missing '+sel+' #'+i)
     btn.click()
    }
    const people=new Set()
    const flags=[]
    const size=st.script.scenes.reduce((s,c)=>s+c.beats.length,0)
    st.goToScene(0,{instant:true,targetBeat:0})
    while(!document.querySelector('.kb-end')){
     const k=key(), sc=st.script.scenes[st.getSceneIdx()],b=st.getBeatIdx(), it=sc.beats[b].interactive
     if(++count>size+3)throw Error(k+' no end card')
     wait(b===0?8000:4200)
     for(let t=0;t<7000&&(st.world.traveling||Object.values(st.cast.actors).some(x=>x.wrap.enabled&&x.waypoints?.length));t+=200)wait(200)
     for(const [id,c] of Object.entries(st.cast.actors))if(c.__tay)people.add(id)
     if(!hero.__tay||hero.spec.height!==.95)throw Error(k+' wrong model or missing arm controller')
     if(it){
      const kind=it.kind||it.type
      interactions++
      if(kind==='quiz'){
       for(const q of it.questions){choose('.quiz-opt',q.answer);wait(1500)}
      }else{
       if(kind==='pick')choose('.sort-btn',it.answer||0)
       else if(kind==='button')choose('.action-pill')
       else choose('.kb-help')
       for(let t=0;key()===k&&(!it.__done||window.__stepGate?.waiting)&&t<22000;t+=250)wait(250)
       if(!it.__done&&key()===k)throw Error(k+' unfinished '+kind)
       wait(1200)
      }
     }
     if(key()===k)tap()
     if(key()===k&&!document.querySelector('.kb-end'))throw Error(k+' stuck '+(it?.type||'line'))
    }
    for(const [k,v] of Object.entries(__soat))if(v.n>2||v.m)flags.push([k,v.n,v.m])
    return {count,size,interactions,people:[...people],flags,pairs:[...__pairs,...Object.values(__openPairs)],jumps:__jumps,seconds:Math.round(sample*.025)}
   })
   await report(p,n,'play',errs)
   if(process.env.LOGS)fs.writeFileSync(process.env.LOGS+'/'+n+'.json',JSON.stringify({state,errs},null,2))
   console.log(n,'lines',state.count+'/'+state.size,'tasks',state.interactions,'rigs',state.people.join(','),'wrist flags',state.flags.length,'pairs',state.pairs.length,'jumps',state.jumps.length,'ms',Date.now()-start,'load',loaded-start)
   assert.equal(state.count,state.size)
   assert.deepEqual(errs,[])
  }catch(e){failures++;console.error(n,e.message.slice(0,420),errs.slice(0,3))}
 }
}finally{await close()}
process.exitCode=failures?1:0
