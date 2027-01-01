// node tools/qa/gallery.mjs /tmp/sets8 path/to/canh.html
import fs from 'node:fs'
import path from 'node:path'
const [, ,folder,out]=process.argv
const chapters=JSON.parse(fs.readFileSync('book-index.json')).chapters
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;')
const rows=[]
for(const {dir,n,title} of chapters){
 const ids=n===1?[0,3,4]:n===4?[0,1,4]:[0,1,3]
 const files=ids.map(s=>path.join(folder,dir.slice(2)+'-'+s+'.jpg'))
 if(!files.every(f=>fs.existsSync(f)))continue
 const {CHAPTER_SCRIPT}=await import(path.resolve(dir,'chapter-script.js'))
 const name=esc(title)
 rows.push(`<section id="${dir}"><h2><span>${dir.slice(2)}</span>${name}</h2><div>${files.map((file,i)=>{
  const desc=esc(CHAPTER_SCRIPT.scenes[ids[i]].title)
  return `<button data-title="${name} · ${desc}"><img loading="lazy" alt="${desc}" width="800" height="416" src="data:image/jpeg;base64,${fs.readFileSync(file,'base64')}"><span>${desc}</span></button>`
 }).join('')}</div></section>`)
}
const html=`<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ba góc nhìn · Biệt Đội Tí Hon</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:0 4vw 4em;max-width:1580px;background:#fcf8ef;color:#254d4d;font:16px/1.45 system-ui,sans-serif}header{padding:36px 0 12px}h1{font-size:clamp(25px,4vw,46px);margin:2px 0;letter-spacing:-.045em}header b{color:#a94e31;text-transform:uppercase;letter-spacing:.09em;font-size:13px}p{margin:4px 0}section{padding:16px 0 24px;border-bottom:1px solid #dfded1}h2{font-size:20px}h2 span{background:#e0ede3;margin-right:12px;border-radius:12px;padding:6px 10px;font-size:16px}section div{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}button{border:0;background:none;color:inherit;font:inherit;padding:0;cursor:pointer;text-align:left;font-weight:600}button span{display:block;margin:6px 0}img{display:block;border-radius:14px;width:100%;height:auto}button:hover img{outline:3px solid #e8ae57}dialog{border:0;border-radius:18px;color:inherit;background:#fcf8ef;width:min(96vw,1100px);padding:14px}dialog img{max-height:76vh;object-fit:contain}dialog::backdrop{background:#092329dc}nav{display:flex;align-items:center;gap:12px;padding-top:10px}nav strong{margin-right:auto}nav button{background:#d9eadf;padding:7px 14px;border-radius:11px} @media(max-width:740px){section div{grid-template-columns:1fr}nav{flex-wrap:wrap}h2{font-size:17px}nav strong{width:100%}}
</style>
<header><b>Ảnh trong trò chơi · ${rows.length} chương</b><h1>Cốm và Biệt Đội Tí Hon</h1><p>Mỗi hàng là ba nơi Cốm đi qua trong cùng một chương. Chạm vào ảnh để xem lớn.</p></header>
${rows.join('')}
<dialog><img alt=""><nav><strong></strong><button aria-label="Ảnh trước">←</button><button aria-label="Ảnh sau">→</button><button>Đóng</button></nav></dialog>
<script>
const photos=[...document.querySelectorAll('section button')],modal=document.querySelector('dialog'),pic=modal.querySelector('img'),[prev,next,exit]=modal.querySelectorAll('button')
let index=0
function show(i){index=(i+photos.length)%photos.length;const b=photos[index];pic.src=b.firstChild.src;pic.alt=b.dataset.title;modal.querySelector('strong').textContent=pic.alt;if(!modal.open)modal.showModal()}
photos.forEach((p,i)=>p.onclick=()=>show(i))
prev.onclick=()=>show(index-1);next.onclick=()=>show(index+1);exit.onclick=()=>modal.close()
modal.onkeydown=e=>{if(e.key==='ArrowLeft')prev.click();if(e.key==='ArrowRight')next.click()}
</script></html>`
fs.writeFileSync(out,html)
console.log(rows.length,'chapters')
