import './pwpatch.mjs'
import {open} from './lib.mjs'
for(const n of process.argv.slice(2)){
const {p,snap,close}=await open(n)
await snap('/tmp/start'+n+'.jpg')
await p.addStyleTag({content:'.subtitle-dock,.kb-home,.kb-voice,#mode-badge,#perf-pill,.action-zone,.kb-bubble{display:none!important}'})
await p.evaluate(n=>window.__story.goToScene(n==='01'?4:2,{instant:true,targetBeat:1}),n)
await p.waitForTimeout(850)
await snap('/tmp/look'+n+'.jpg')
await close()
}
