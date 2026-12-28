// Painted sets behind the live cast. All paths use local coordinates on a 12 m cyclorama.
export function atlas(app,root,n){
 const schemes=[['49578b','9587c6','f1c6dc','ffbd93'],['326f88','6cb8bc','d6ede2','ffdb99'],['a45275','ec9394','ffe2be','fff2d5'],['516c9d','86bde3','c9efef','fff4b6']]
 for(let zone=0;zone<=2;zone++){
  if(n===1)continue
  const inside=zone>0&&n!==30&&!(n===28&&zone===2)
  const night=[24,29,30].includes(n),shop=[2,3,5,13,16,17,19,20,22,26,27].includes(n)
  const group=night||n===1?0:[2,3,5,9,10,12,15,18,21].includes(n)?2:[4,11,14,16,17,23,28].includes(n)?3:1
  const [dark,mid,light,accent]=schemes[group].map(v=>'#'+v)
  let seed=n*812+zone*326
  const rand=()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296)
  const canvas=document.createElement('canvas');canvas.width=1536;canvas.height=640
  const c=canvas.getContext('2d')
  function grad(y,h,...cols){let g=c.createLinearGradient(0,y,0,y+h);cols.forEach((v,i)=>g.addColorStop(i/(cols.length-1),v));return g}
  function rect(x,y,w,h,r,v){c.fillStyle=v;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
  function oval(x,y,w,h,v,a=0){c.fillStyle=v;c.beginPath();c.ellipse(x,y,w,h,a,0,7);c.fill()}
  const pearl=(x,y,r,col)=>{oval(x,y,r,r,grad(y-r,r*2,'#ffffffb5',col+'55',col+'bb'));oval(x-r*.34,y-r*.53,r*.25,r*.115,'#ffffffc9',-.5)}
  rect(0,0,1536,640,0,inside?grad(145,445,dark,mid,light):night?grad(120,470,'#403e78','#ad92cf','#ffdab8'):grad(135,412,'#69b2d8','#bde9e5','#ffefa9'))
  if(inside){
   const cx=710+rand()*130,cy=417
   for(let j=0;j<7;j++){
    c.beginPath()
    for(let i=0;i<241;i++){
     let t=i*Math.PI/120,r=180+73*j+27*Math.cos(t*5+n+j*.5)+12*Math.sin(7*t+j)
     c.lineTo(cx+r*Math.cos(t),cy+r*.56*Math.sin(t))
    }
    c.closePath();c.lineWidth=40;c.strokeStyle=j%2?dark+'26':'#ffffff20';c.stroke()
   }
   for(let i=0;i<120;i++){
    let x=rand()*1536,y=180+rand()*428,r=3+rand()**3*26
    if(Math.abs(x-768)<230&&r>10)continue
    if([9,10].includes(n)&&i%3===0){oval(x,y,r,r*.68,'#c04c6b77',-.45);oval(x,y,r*.59,r*.36,'#ec99a2aa',-.45)}
    else pearl(x,y,r,light)
   }
   for(let k=0;k<2;k++)for(let x=0;x<1536;x+=41+rand()*36){
    let h=rand()*85+Math.min(108,Math.abs(x-768)*.18),y=660-h+k*42
    if(n===2){rect(x,y,58,218,26,grad(y,145,'#fff9ea','#e6bfd6'));continue}
    if([1,6,7,11].includes(n)){rect(x,y,54,229,28,grad(y,137,accent,mid));oval(x+20,y+14,10,4,'#fff8');continue}
    oval(x,y+59,68,92,grad(y-25,135,light,mid),x*.1)
   }
  }else if(shop){
   const books=n===17||n===22, bath=n===2||n===26
   rect(0,0,1536,640,0,grad(161,433,bath?'#7ec3c7':light,'#fff0d6'))
   for(let i=0;i<1536;i+=68)for(let j=0;j<640;j+=68)rect(i,j,66,66,6,rand()>.5?'#ffffff22':'#ffffff40')
   for(let x of [96,394,998,1296]){
    for(let y of [315,441,567]){
     rect(x-12,y,280,17,6,'#b37364');rect(x-12,y,280,10,5,'#f1bb88')
     for(let u=x;u<x+244;u+=books?25:64){
      let h=(books?64:36)+rand()*39,w=books?22:49,v=['#76aaab','#f29671','#e7bc64','#af98bd','#89bda1'][Math.floor(rand()*5)]
      rect(u,y-h,w,h,books?3:13,v);rect(u+2,y-h+9,w-4,6,3,'#fff8dc')
      if(!books){rect(u+5,y-h-4,w-10,11,4,'#9e6755');oval(u+w/2,y-h*.4,11,9,'#ffeecb')}
     }
    }
   }
   rect(571,195,394,330,75,'#fff9e9');rect(585,209,366,300,62,grad(220,280,'#82c5dc','#fff6cf'))
   for(let i=0;i<10;i++)oval(630+rand()*270,475,43,28+rand()*55,'#9ac998')
   rect(758,206,18,310,4,'#fffbed');rect(581,350,376,14,5,'#fffbed')
   rect(0,553,1536,87,0,grad(553,90,'#e3aa7d','#bb725e'))
  }else{
   oval(932,316,61,61,'#fff3c6')
   for(let i=0;i<16;i++)oval(rand()*1536,255+rand()*165,65+rand()*89,10+rand()*19,'#ffffff55')
   for(let j=0;j<3;j++)for(let i=0;i<15;i++)oval(i*127,626,177,72+rand()*99-j*13,['#83b6bc','#6ba8a0','#a3ce89'][j])
   if([10,29,30].includes(n)){
    rect(0,441,1536,199,0,grad(441,180,'#70b9ca','#ade3d8','#ffdfa6'))
    for(let i=0;i<160;i++)rect(rand()*1536,451+rand()*122,rand()*61,3,2,'#fff9')
   }else for(let i=0;i<60;i++){
    let x=rand()*1536;if(Math.abs(x-768)<244)continue
    let y=350+rand()*161
    rect(x,y,13,212,6,'#927662');oval(x,y,48,50+rand()*65,rand()<.5?'#66a899':'#94c582')
    oval(x-13,y-26,25,18,'#d4eb9655')
   }
   if([6,9,15,18,25,29].includes(n))for(let i=0;i<33;i++){
    let x=i*48,y=213+92*Math.sin(i*.097)
    c.fillStyle=[accent,'#f28f85','#fff0be','#75c5bc'][i%4];c.beginPath();c.moveTo(x,y);c.lineTo(x+46,y+9*Math.cos(i*.097));c.lineTo(x+22,y+49);c.fill()
   }
  }
  for(let i=0;i<130;i++){let x=rand()*1536,y=rand()*630,r=rand()*3;oval(x,y,r,r,'#fffbd5aa')}
  const texture=new pc.Texture(app.graphicsDevice,{mipmaps:true,format:pc.PIXELFORMAT_SRGBA8})
  texture.setSource(canvas)
  const mat=new pc.StandardMaterial();mat.useLighting=false;mat.emissive=new pc.Color(1,1,1);mat.emissiveMap=texture;mat.cull=pc.CULLFACE_NONE;mat.update()
  const e=new pc.Entity('Atlas'+zone);root.addChild(e);e.addComponent('render',{type:'plane',castShadows:false,receiveShadows:false})
  e.render.meshInstances[0].material=mat;e.setLocalScale(12.01,1,5);e.setEulerAngles(90,0,0);e.setPosition(12*(zone-1),2.44,zone===0?-1.36:-1.71)
 }
}
