// Continuous panorama and moving river. The four planes recede at different distances.
// Coordinates in metres, y up. The camera travels along the path between the three clearings.
const tones=[
'854266 d9788f ffcd9f e88a91','277b92 69c6ca fff1bc fc9097','674166 b46585 fbc69b b35b75',
'924067 e39073 ffdd8b f49e80','187976 68c6ac ffe498 68c3b6','80565c c78b62 fde69f e5ae72',
'462958 9d5263 fdb478 b67462','832354 d6475c ffaa86 e46879','63305b b24262 ff9984 bc4b59',
'4577ae 89d7e6 fff6ce 86d7d3','b5494c e68665 ffe6af e6a260','38396a 905991 ffaf89 a05f86',
'507688 8ecbbe fff0cf c1d6af','7a2949 c45460 ffc584 e97c6a','195674 319fa1 dcf2aa 52babb',
'21264c 367c9c ffd5ad 64989f','393377 8e67bf f7c3b8 a67798','26676c 75ada1 ffde8f 83b88f',
'26265c 485aab 85ede5 688ebc','383567 a761a6 ffd0a2 9c84bf','26395a 6b6ba0 ffc487 82739c',
'3e235d 854981 ffad6e 985c80','141d4e 373982 bca8e3 777db4','a04946 ee925b ffe390 f8bb71',
'186293 4dbacf fdeeba 7dd6ce','74325d be5065 ffb583 d87373','bc613b fdb359 fff1aa e8b778',
'3a2a6b 855396 f9d49a a27dad','505290 f09994 fff0b3 f6c889'
]
export function atlas(app,root,n){
 if(n===1)return ()=>{}
 const [night,haze,sun,soil]=tones[n-2].split(' ').map(x=>'#'+x)
 let seed=n*3011
 const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)
 const pick=a=>a[Math.floor(rnd()*a.length)],tau=Math.PI*2
 let c
 const canvas=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;c=a.getContext('2d');return a}
 function plane(a,x,y,z,w,h,flat=false,alpha=false){
  const tex=new pc.Texture(app.graphicsDevice,{format:pc.PIXELFORMAT_SRGBA8,mipmaps:true});tex.setSource(a)
  const m=new pc.StandardMaterial();m.useLighting=false;m.emissive=new pc.Color(1,1,1);m.emissiveMap=tex;m.cull=pc.CULLFACE_NONE
  if(alpha){m.opacityMap=tex;m.opacityMapChannel='a';m.blendType=pc.BLEND_NORMAL;m.depthWrite=false}
  m.update()
  const e=new pc.Entity('Landscape');root.addChild(e);e.addComponent('render',{type:'plane',castShadows:false,receiveShadows:false})
  e.render.meshInstances[0].material=m;e.setLocalScale(w,1,h);e.setEulerAngles(flat?0:90,0,0);e.setPosition(x,y,z);return m
 }
 function stops(g,arr){arr.forEach((v,i)=>g.addColorStop(i/(arr.length-1),v));return g}
 const grad=(y,h,...colors)=>stops(c.createLinearGradient(0,y,0,y+h),colors)
 function oval(x,y,w,h,v,a=0){c.beginPath();c.ellipse(x,y,w,h,a,0,tau);c.fillStyle=v;c.fill()}
 function rect(x,y,w,h,r,v){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=v;c.fill()}
 function glow(x,y,r,v){oval(x,y,r,r,stops(c.createRadialGradient(x,y,0,x,y,r),[v,v.slice(0,7)+'00']))}
 function line(v,w,x,y,...p){c.beginPath();c.moveTo(x,y);for(let j=0;j<p.length;j+=6)c.bezierCurveTo(...p.slice(j,j+6));c.lineWidth=w;c.lineCap='round';c.strokeStyle=v;c.stroke()}
 function bubble(x,y,r,col){oval(x,y,r,r,grad(y-r,2*r,'#fff9',col+'20',col+'93'));oval(x-r*.36,y-r*.51,r*.22,r*.105,'#fff9',-.65)}
 function star(x,y,r,v){c.fillStyle=v;c.beginPath();for(let j=0;j<8;j++){let a=j*tau/8,d=j%2?r*.23:r;c.lineTo(x+d*Math.cos(a),y+d*1.3*Math.sin(a))}c.fill()}
 const W=4032,H=896,bg=canvas(W,H),centres=[-1.85,1.85,12].map(x=>(x+12)*112)
 rect(0,0,W,H,0,grad(294,548,night,haze,sun))
 for(const x of centres)glow(x+120,677,399,sun+'a0')
 for(let i=0;i<320;i++)oval(rnd()*W,340+rnd()*520,1+rnd()*3,2,'#fff7')
 function ridge(y,amp,col){c.beginPath();c.moveTo(0,H);let phase=rnd()*tau;for(let x=0;x<W+12;x+=9)c.lineTo(x,y+amp*(Math.sin(x*.011+phase)*.56+.33*Math.cos(x*.024)+.23*Math.sin(x*.045)));c.lineTo(W,H);c.fillStyle=col;c.fill()}
 function stream(x,y,w,colors){
  for(let i=0;i<colors.length;i++){const X=x+w*(i/colors.length-.5);line(colors[i],w/colors.length+3,X,y,X+w*.45,y+132,X-w*.59,753,X,900)}
  for(let i=0;i<28;i++)oval(x+rnd()*w*1.4-w*.7,833+rnd()*45,7+rnd()*29,6+rnd()*12,'#fff9')
 }
 function fork(x,y,angle,len,w,depth){
  let X=x+Math.cos(angle)*len,Y=y+Math.sin(angle)*len
  line('#ffcbab',w,x,y,x+Math.cos(angle)*len*.7,y+Math.sin(angle)*len*.7,X-8,Y+4,X,Y)
  if(depth){for(const s of [-1,1])fork(X,Y,angle+s*(.24+rnd()*.48),len*.68,w*.64,depth-1)}
  else for(let k=0;k<7;k++)bubble(X+rnd()*55-24,Y+rnd()*40-14,10+rnd()*17,'#ff9396')
 }
 function houses(y,book=false){
  for(let x=0;x<W;x+=112){
   let h=78+rnd()*210,r=y-h
   rect(x,r,104,h,21,night)
   rect(x,r,104,h,18,grad(r,h,haze,night))
   if(book){for(let k=0;k<h-42;k+=54){for(let j=0;j<7;j++){let b=22+rnd()*20;rect(x+7+j*13,r+46+k-b,11,b,2,pick(['#d4766c','#ffbb69','#9fdaca','#f6e5c5']))}rect(x+3,r+47+k,99,6,1,'#9c6356')}}
   else{oval(x+52,r+8,55,29,grad(r-22,54,'#ffe3a2','#d56162'));for(let k=0;k<h-48;k+=70)for(let j of [26,64])rect(x+j,r+42+k,18,29,10,sun)}
  }
 }
 const cols=[night+'6c',haze+'aa',sun+'bc']
 ridge(707,91,night+'42')
 switch(n){
 case 2:
  for(let j=0;j<2;j++)for(let x=-55;x<W;x+=150){const y=j?220+rnd()*141:697+rnd()*79
   rect(x,y,145,256,62,grad(y,246,'#fffadc','#ffd9c1','#cf8b9e'))
   oval(x+35,y+39,22,11,'#ffffffbe',-.46)}
  ridge(808,63,'#ed8b97');break
 case 3:case 16:case 26:
  ridge(606,115,night+'77')
  for(let [i,x] of centres.entries())for(let s of [-1,1])stream(x+s*(204+84*i),548+i*25,60+(n===16?0:66),['#67e1ea','#fff7d6','#80dbeb','#44bbd3','#caf5ef'])
  if(n===3)for(let x=0;x<W;x+=81){let y=735+rnd()*122;rect(x,y,42,188,18,'#e87d86');oval(x+21,y,52,34,grad(y-30,61,'#ffdebe','#e76e86'))}
  if(n===16)for(let x=0;x<W;x+=348)for(let i=0;i<6;i++)line('#ffd484',11,x+25*i,399,x-99,558,x+255,665,x+i*36,756)
  if(n===26)for(let i=0;i<310;i++)bubble(rnd()*W,rnd()*675+260,5+rnd()**2*67,'#75c7ff')
  break
 case 4:case 5:case 7:case 9:case 10:case 15:case 27:
  for(let [i,x] of centres.entries()){
   c.save();c.translate(x+(i-1)*77,660+i*17);c.rotate((n===15?.47:-.19)*(i+1))
   for(let k=8;k>=0;k--){
    let r=k*49+48
    oval(0,0,r*1.36,r,grad(-r,r*2,k%2?haze:night,haze,k%2?night:haze))
    oval(-.32*r,-.7*r,.32*r,5,'#fff2',-.18)
   }
   glow(0,0,125,n===10?'#ffcc88cc':night)
   c.restore()
   if(n===4||n===9){for(let s of [-1,1])line(n===4?'#7ec7b2':'#ffbd9d',65,x+278*s,865,x+235*s,703,x+s*136,583,x+185*s,411)}
  }
  if(n===15)for(let i=0;i<35;i++)line(i%2?'#ffc09a99':'#ff889799',12,0,300+i*17,1200,974+i*7,1601,160+i*21,W,348+i*18)
  if(n===10||n===9||n===27)for(let i=0;i<135;i++){let x=rnd()*W,y=rnd()*456+395,r=5+rnd()*25;oval(x,y,r,r*.63,'#ff9891aa',-.55);oval(x,y,r*.56,r*.3,'#ba38578c',-.55)}
  if(n===5)for(let i=0;i<210;i++)bubble(rnd()*W,438+rnd()*436,6+rnd()**3*42,'#f7c168')
  if(n===7)for(let j=0;j<2;j++)line('#ffd18c',12,0,675+j*35,800,311+j*42,1610,1067+j*35,W,561+j*35)
  break
 case 6:case 19:case 28:
  for(let j=0;j<3;j++)for(let x=-28;x<W;x+=52){
   const h=110+183*(1+Math.sin(.017*x+2*j))*(.24+rnd()*.34)-j*26
   line([night+'66',haze+'bd',n===6?'#ffb282':'#98c591'][j],49,x,896,x+64,858,x-75,920-h,x+(rnd()-.5)*78,870-h)
  }
  if(n===19)for(let i=0;i<68;i++){let x=rnd()*W,y=422+rnd()*274;for(let k=0;k<5;k++)oval(x+12*Math.cos(k*1.256),y+12*Math.sin(k*1.256),9,10,'#ffd6b4');oval(x,y,9,9,'#f1b24b')}
  if(n===28)glow(centres[1]+196,562,216,'#fff7b1')
  break
 case 8:case 13:case 22:case 25:case 29:
  houses(893,n===22)
  for(let x=0;x<W;x+=318){if(n===22)continue
   rect(x,557,87,360,27,grad(510,365,sun,haze))
   if(n===8||n===13){for(let j=0;j<3;j++)rect(x+j*31,529,23,62,5,'#ffca8f')}
   else{oval(x+43,559,74,57,pick(['#e9a385','#ffce8e','#94ccaa']));oval(x+17,539,15,7,'#fff8',-.6)}
  }break
 case 11:
  for(let x=0;x<W;x+=399)fork(x,264,1.55,188,53,3)
  for(let i=0;i<89;i++)bubble(rnd()*W,560+rnd()*304,9+rnd()*42,'#e0e9ff')
  break
 case 12:case 14:case 20:case 23:
  for(let j=0;j<2;j++)for(let x=0;x<W;x+=170){
   let y=452+j*228+Math.sin(x*.01)*52
   if(n===12){rect(x,y,164,213,47,grad(y,210,j?'#ff9b7b':'#ffdac7',haze));oval(x+80,y+89,41,30,night+'4a')}
   else if(n===14){line('#ffe9c2',29,x,y,x+80,y+66,x+55,y+146,x+164,y+220);line('#fff4d9',31,x+144,y,x+50,y+31,x+97,y+163,x,y+211)}
   else{line('#ffc681',13,x,y+74,x+59,y-56,x+144,y+217,x+201,y+110);glow(x+115,y+95,64,'#ffcf86');star(x+115,y+95,18,'#fffcd8')}
  }
  if(n===23)for(let x=0;x<W;x+=268){c.fillStyle='#fff4c1';c.beginPath();for(let [a,b] of [[0,430],[-79,650],[-4,635],[-61,799],[93,549],[20,561]])c.lineTo(x+a,b);c.fill()}
  break
 case 17:case 18:case 21:case 24:case 30:
  for(let [i,x] of centres.entries()){
   if(n===17){for(let k=0;k<36;k++){let a=k*tau/36;line('#a6eee87a',5,x,629,x,629,x+107*Math.cos(a),589+147*Math.sin(a),x+492*Math.cos(a),610+409*Math.sin(a))}glow(x,639,163,'#fffab3')}
   if(n===18){c.save();c.translate(x,647);c.beginPath();for(let j=0;j<330;j++){let a=j*.052;c.lineTo(Math.cos(a)*j*.9,Math.sin(a)*j*.75)}c.strokeStyle='#ffdd9f';c.lineWidth=19;c.stroke();c.restore()}
   if(n===21){for(let j=0;j<22;j++){let X=x+rnd()*733-374,Y=414+rnd()*412;line('#c1efff77',4,X,Y,x+129,720,x-164,620,x,667);glow(X,Y,43,'#8deaff');star(X,Y,17,'#fff3b4')}}
   if(n===24||n===30){glow(x+152,596,150,'#ffdcb6');oval(x+152,596,65,65,'#fff1b4');if(n===24)oval(x+175,574,58,58,'#595294')
    for(let j=0;j<32;j++)star(x+rnd()*681-330,309+rnd()*390,2+rnd()*8,'#fff6d2')}
  }
  if(n===30){rect(0,704,W,210,0,grad(704,191,'#68abbc','#bcedd4'));for(let i=0;i<512;i++)rect(rnd()*W,712+175*rnd(),15+54*rnd(),3,1,'#fff7')}
  break
 }
 if(n!==30)ridge(858,48,soil)
 for(let i=0;i<600;i++){let x=rnd()*W,y=405+rnd()*490,r=rnd()**4*6+1;oval(x,y,r,r,'#fff8db8c')}
 // Fixed feathered edges, anchored in world space even when travelling backwards.
 function edge(w,h,start,end,reverse=false){
  c.globalCompositeOperation='destination-in'
  rect(0,0,w,h,0,stops(c.createLinearGradient(start,0,end,0),reverse?['#fff','#fff0']:['#fff0','#fff']))
  c.globalCompositeOperation='source-over'
 }
 edge(W,H,375,660)
 plane(bg,6,3.95,-4.42,36,8,false,true)
 const ground=canvas(3072,896)
 rect(0,0,3072,896,0,grad(0,896,night,soil,sun,soil,night))
 for(let j=0;j<3;j++){
  let y=410+j*73
  line([night+'33',sun+'45','#fff2'][j],69,0,y,1020,y-96,1860,y+124,3072,y-8)
 }
 for(let i=0;i<1600;i++){
  let x=rnd()*3072,y=rnd()*896,r=1+rnd()**4*14
  oval(x,y,r*1.6,r*.6,pick(['#fff3',night+'24','#ffeebe66']))
 }
 edge(3072,896,0,290)
 plane(ground,6,.019,-.5,26,9,true,true)
 // Indoor sets use the same drawing tools, in front of the exterior wall.
 const room=({2:'bath',3:'cafe',5:'soda',13:'arcade',16:'noodle',17:'books',18:'music',19:'oven',20:'lab',21:'puzzle',22:'books',23:'tea',24:'bed',25:'market',26:'foam',27:'bed'})[n]
 if(room){
  const art=canvas(1536,768)
  const kitchen=['cafe','noodle','oven','soda','market','tea'].includes(room)
  const tint=({bath:'#89d9dc',foam:'#a6c7ee',lab:'#608fae',bed:n===24?'#655787':'#92cec1',music:'#78589d',arcade:'#564385',books:'#af795d',puzzle:'#73bbac'})[room]||['#e6a876','#b6d79c','#ef9984'][n%3]
  rect(0,0,1536,768,0,grad(70,680,tint,kitchen?'#ffe6bf':tint))
  const cream='#fff3d6',oak='#a06752',blue='#3e5579'
  const windowAt=(x,y,w,h)=>{
   rect(x-12,y-12,w+24,h+24,38,cream)
   rect(x,y,w,h,31,grad(y,h,n===24?'#353f82':'#79bbd6',n===24?'#846baa':'#d6f6ee'))
   if(n===24){oval(x+65,y+72,38,38,'#fff0a8');for(let i=0;i<19;i++)star(x+15+rnd()*(w-33),y+14+rnd()*(h-28),6,'#fff1d3')}
   else for(let i=0;i<7;i++)oval(x+42+rnd()*(w-85),y+h-29,38,24+rnd()*59,pick(['#88bb79','#5faf99','#b2d478']))
   rect(x+w/2-6,y,12,h,2,cream);rect(x,y+h*.54,w,13,3,cream)
  }
  if(room==='bath'||room==='foam'){
   for(let x=0;x<1540;x+=74)for(let y=0;y<770;y+=74)rect(x,y,71,71,6,rnd()<.4?'#fcffff35':'#fff8')
   for(const x of [430,769,1100]){
    rect(x-112,307,224,251,105,cream);rect(x-99,319,198,226,97,grad(315,239,'#8dc5d6','#d4fbf6'))
    oval(x-45,385,12,49,'#fff7',.61);rect(x-112,633,224,157,20,'#5aabae')
    line('#65839b',18,x,628,x,536,x+56,536,x+56,591)
    rect(x-146,610,292,51,21,cream);oval(x,646,123,53,cream)
   }
   for(let i=0;i<(n===26?130:17);i++)bubble(rnd()*1536,288+rnd()*449,rnd()*40+8,'#82ccfa')
  }else if(kitchen){
   if(room==='oven'){rect(555,272,426,438,200,'#c27452');rect(606,335,324,327,154,'#7c3d35');glow(765,582,204,'#ffb952');for(let i=-1;i<2;i++)oval(768+i*79,608,39,58,'#ffcc70')}
   else if(room!=='soda')windowAt(n===16?480:619,300,302,302)
   for(let x=58;x<1508;x+=63){
    if(room!=='soda'&&x>=(n===16?383:486)&&x<990)continue
    for(let y=401;y<=660;y+=121){
     let v=pick(['#f49a71','#76bcb8','#f2c153','#93be76','#da96a8']),h=40+rnd()*41
     rect(x,y-h,47,h,10,v);rect(x+4,y-h-7,39,13,3,oak);rect(x+4,y-33,39,23,9,cream);rect(x-8,y,66,14,4,oak)
    }
   }
   for(let x=0;x<1536;x+=69){rect(x,0,70,n===16?289:256,26,(x/69)%2?cream:n===25?'#71ae78':'#de7061')}
   rect(0,670,1536,116,0,oak);rect(0,668,1536,23,0,'#e4af73')
   if(n===16||n===23)for(let x of [466,705,939]){rect(x,112,6,220,2,oak);oval(x,367,51,67,n===16?'#f27655':'#fee29f');rect(x-24,303,48,11,5,oak)}
  }else if(room==='books'){
   for(let x=0;x<1536;x+=215){
    rect(x,0,202,768,9,'#785349')
    for(let y=160;y<770;y+=116){
     for(let j=0;j<8;j++){let h=50+rnd()*51,v=pick(['#73aaa0','#d57e5b','#dfae68','#7c99bb','#e89b80']);rect(x+5+24*j,y-h,22,h,5,v);rect(x+6+24*j,y-23,19,5,2,cream)}
     rect(x,y,215,13,1,'#dfad79')
    }
   }
   windowAt(n===17?516:786,295,243,294)
  }else if(room==='bed'){
   windowAt(411,282,249,288);rect(735,461,446,246,76,'#89627b');rect(805,500,324,119,57,cream)
   rect(618,576,574,192,43,n===24?'#a090ce':'#ffcc9f')
   for(let i=0;i<13;i++)star(643+i*40,612+(i%2)*45,12,cream)
  }else{
   for(let x=94;x<1520;x+=298){
    rect(x,321,253,438,46,n===18?'#413368':blue)
    if(n===18){for(let y of [412,610]){oval(x+126,y,86,86,'#282043');oval(x+126,y,46,46,'#bf84a4')}}
    else{rect(x+19,356,215,169,18,'#203552');for(let i=0;i<19;i++)star(x+41+rnd()*165,378+rnd()*120,4+rnd()*16,pick(['#9af7eb','#ffd997','#fd8fab']))
     rect(x+8,565,236,62,12,'#779bcc');for(let i=0;i<4;i++)oval(x+44+i*47,593,12,12,i%2?'#ffe78c':'#f8887b')}
   }
  }
  plane(art,-12,2.94,-1.46,12,6)
  const boards=canvas(1024,512)
  for(let y=0;y<522;y+=52)rect(0,y,1024,52,0,grad(y,52,'#e3b586','#fae4bf','#deb28c'))
  oval(510,183,240,126,tint);oval(510,183,216,110,'#fff5')
  edge(boards.width,boards.height,boards.width*.86,boards.width,true)
  plane(boards,-12,.024,.8,11.94,5,true,true)
 }
 // Grounding shadows follow cast motion on the walking surface.
 const ink=canvas(96,96);glow(48,48,48,night+'ac')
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
