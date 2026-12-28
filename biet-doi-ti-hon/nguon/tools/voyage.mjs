const openers=[null,null,'banChai','dia','banh','lon','comTrang','mam','keo','tim','baLo','phoi','mu','may','xuong','bong','mi','may','loa','sungBo','may','hop','the','coc','may','dia','quy','nhiet','nuoc','dia','lich'];
const locator={5:[.06,0,.32],6:[0,-.07,.37],7:[0,-.066,.44],8:[-.04,.035,.34],9:[.018,.148,.28],11:[0,.152,.43],16:[0,-.01,.48],20:[0,.105,.56],21:[0,.475,.36]};
 const extras={
  2:['keo','banChai'],3:[null,'tao'],4:['banh','banh'],5:['bot','nuoc'],6:['chatBo','mam'],
  7:['tauNau','mam'],8:['loc','loc'],9:[null,'dongHo'],10:[null,'mam'],11:['tuiKhi','bot'],
  12:[null,'mu'],13:['viKhuan','loikhuan'],14:['nao','mam'],15:[null,'bong'],16:['nuoc','nuoc'],
  17:['may','dongHo'],18:['bong','loa'],19:['bot','nuoc'],20:['bong','bong'],21:['hop','hop'],
  22:['the','tim'],23:['mat','quy'],24:['may','dongHo'],25:[null,null],26:['bot','bot'],
  27:['nuoc','virus'],28:[null,'nuoc'],29:['loikhuan','saoNgu'],30:['dongHo','banChai']
 };
const coords={
 4:[[-.075,.08]],6:[[-.21,.218],[.211,.027],[-.18,-.19]],8:[[-.08,-.145]],14:[[-.217,-.146],[.208,.149]],
 16:[[-.216,.09],[.216,.09]],20:[[0,.233],[0,0],[0,-.233]],21:[[-.14,0],[.14,0]],23:[[0,-.24],[0,0],[0,.24]],
 25:[[0,-.16],[-.17,0],[.16,0],[0,.16]],30:[[0,-.05]]
};
import fs from 'node:fs'
const read=p=>JSON.parse(fs.readFileSync('loi/'+p+'.json'))
const index=read('muc-luc-cu'),titles=read('doi-tieu-de'),roles=Object.fromEntries(Object.values(read('doi-vai')))
const plans=fs.readFileSync('loi/tro-choi.txt','utf8').trim().split('\n')
const cam=(x,y=.89,dist=4.32,z=-.64,yaw=0,pitch=5)=>({target:[x,y,z],dist,yaw,pitch,fov:41})
const pose=(id,mode,x)=>['pose',id,mode,[x,2],true],show=k=>['show',k],hide=k=>['hide',k],glow=k=>['glow',k,.37,550,0],put=(id,pos,ms=0,arc=0)=>['put',id,pos,null,ms,arc],spark=pos=>['emit','sparkle',pos,{n:16,area:[.37,.29,.13]}]
const newIds='giay nut saochim lua tra bong kem bot gio dom'.split(' ')
for(let n=2;n<=30;n++){
 const nn=String(n).padStart(2,'0'), dir='ch'+nn, code='ct'+nn
 const {LOI:L}=await import('../'+dir+'/loi.js')
 const [data,hint,doneText,question,right,wrong]=plans[n-2].split('|'),[icon,a,b,c,mode]=data.split(' ')
 const games=[2,25,26].includes(n)?4:[5,6,7,8,10,12,15,22,28].includes(n)?3:2
 const keys=Object.keys(L.chu),lines=t=>keys.filter(k=>k.startsWith('t'+t+'.l'))
 const speakers=t=>[...new Set(lines(t).map(k=>L.chu[k][0]))].filter(v=>!['com','sao','lichnho','ke','be','chung'].includes(v))
 const guests=[...new Set([1,2,3,4,5].flatMap(speakers))]
 if(n===27)guests.push('ba')
 const cast=['lichnho',...guests.map(v=>newIds.includes(v)?[v,roles[v],.73,{shared:true}]:v)]
 const props={},scenes=[]
 const prop=(id,model,zone,at,scale=1)=>{props[id]={model,zone,at,scale,hidden:true}}
 const zs=n==30?'aabcc':n===28?'abbbc':n===4?'abbba':'abbca'
 const models=n===3?['namVi','nuoc','namVi','luoi','sohon']:n===25?['diaThieu','diaThieu','diaThieu','dia','sohon']:[openers[n],a,b,c,n==30?'denmam':'sohon']
 for(let t=1;t<=5;t++){
  const zone=zs[t-1],x={a:-12,b:0,c:12}[zone],focus='object'+t
  const actors={com:{x:x-1.12,z:-.21,yaw:22},lichnho:{x:x+1.12,z:-.32,yaw:-22},sao:{x:x+.88,y:1.27,z:-.72,yaw:-15}}
  const visitors=guests.filter(g=>n===27&&g==='ba'&&t===1||n===13&&g==='nut'&&t===2||speakers(t).includes(g)||g==='minh'&&(zone==='a'||n===30)||g!=='minh'&&speakers(2).includes(g)&&t===3)
  visitors.forEach((g,i)=>{let d=[2.06,-2.07,2.97,-2.97][i];actors[g]={x:x+d,z:-.47-.17*(i%2),yaw:-d*10}})
  const dist=visitors.length>2?5.04:4.31, camera=cam(x,.91,dist,-.6)
  const sc={zone,title:titles[code+'.t'+t+'.noi']||index[code].noi[t-1],light:n==24?'dusk':t===5?'golden':t==1?'morning':'day',travelMs:t===5&&zone==='a'?6400:4810,camera,close:camera,auto:false,startActors:actors,setup:[],cham:[],beats:[]}
  if(t>1)sc.leave=[hide('object'+(t-1)),hide('side'+(t-1))].filter(c=>props[c[1]])
  scenes.push(sc)
  for(const id in props)sc.setup.push(hide(id))
  const mid=[x,.74,-.61]
  prop(focus,models[t-1],zone,t===5?[x,.48,-.62]:mid,t===5?1.35:t===1?(n===3?1.56:1.18):1.68)
  sc.setup.push(show(focus))
  const hits=new Set()
  for(const k of keys.filter(k=>k.startsWith('t'+t+'.c'))){
   const id=L.chu[k][0],who=actors[id]&&!hits.has(id)?id:[focus,'com','lichnho','sao',...visitors].find(g=>!hits.has(g))
   hits.add(who);sc.cham.push({goc:k,at:who,d:[0,who===focus?.13:who==='sao'?.24:.5,0]})
  }
  const beats=sc.beats
  for(const [i,goc] of lines(t).entries()){
   const [v,,s]=L.chu[goc],who=actors[v]?v:i%2?'lichnho':'com'
   const cmds=[pose(who,s.includes('?')?'gasp':s.includes('!')?'cheer':['pointAt','idle','holdShow','wave','reachTouch'][(t+i+n)%5],x)]
   const beat={goc,do:cmds}
   if(i%3===1)beat.focus=cam(x,.81,3.31,-.58,4)
   if(i%3===2)beat.focus=cam(x+(actors[who].x-x)*.47,.83,3.81,-.56,-4)
   if(actors[v]&&Math.abs(actors[v].x-x)>1.9)beat.focus=cam(x+(actors[v].x-x)*.54,.84,3.69,-.54,actors[v].x>x?6:-6)
   if(i===0)cmds.push(spark(mid))
   if(i===1&&n!==3)cmds.push(['turn',focus,[0,-15,0],880,[0,6,0]])
   if(i===2&&n!==3)cmds.push(['turn',focus,[0,0,0],580,[0,-15,0]],glow(focus))
   if(i%4===3)cmds.push(['fly','sao',[x-.72,1.31,-.63],[x,2],.85])
   if(i===1&&['tim','phoi','co','daday','tai'].includes(models[t-1])){
    for(let j=0;j<3;j++)cmds.push(['delay',j*890,['size',focus,1.13,360,1]],['delay',j*890+380,['size',focus,1,380,1.13]])
   }
   if(t===3&&n===30&&i===1)cmds.push(...['com','minh','bap','nhim'].filter(id=>actors[id]).map(id=>pose(id,'cheer',x)))
   beats.push(beat)
  }
  if(n===27&&t===1)beats[4].do.push(pose('ba','reachTouch',x),glow(focus))
  if(t==1||t==5){
   const page='page'+t;prop(page,'trangbay',zone,[x-.38,1.48,-.84],1.2)
   if(t===1){beats[0].do.push(put(page,[x-2.2,1.9,-1]),put(page,[x-.27,1.45,-.68],1430,.32));beats[1].do.push(hide(page))}
   else if(n!==30)beats.at(-1).do.push(put(page,[x,.95,-.61]),put(page,[x+2.6,1.96,-1.18],2160,.43))
   if(n===5&&t===1)for(const i of [-1,1]){const id='can'+(i+1);prop(id,'lon',zone,[x+.39*i,.72,-.63],1.1);sc.setup.push(show(id))}
  }
  if(n!==30){
   const pos=[x-.38,1.62,-1.4],id='ship'+t
   prop(id,'tau',zone,pos,.57)
   if(t===1)beats.at(-1).do.push(put(id,[x-.25,1.2,-.74]),put(id,[x+3.58,1.76,-1.04],1950,.68))
   else {sc.setup.push(show(id));beats[0].do.push(put(id,[x-1.52,1.49,-1.6]),put(id,pos,1280,.26))}
   if(t===5)beats[1].do.push(hide(id))
  }
  if(t===2&&n===11){
   prop('sacs','tuiKhi',zone,[x+.67,.85,-.35],1.24)
   beats[4].do.push(show('sacs'),glow('sacs'))
   sc.leave=sc.leave||[]
  }
  if(t===2&&locator[n]){
   const [dx,dy,r]=locator[n];prop('map',[16,20].includes(n)?'lung':'thanNguoi',zone,[x,.74,-.94],1.27)
   sc.setup.push(show('map'),['size',focus,r/1.68,0],put(focus,[x+dx,.74+dy,-.68]))
   beats[1].do.push(hide('map'),put(focus,mid,430),['size',focus,1,520,r/1.68])
  }
  if(t===3||t===4){
   const model=extras[n][t-3]
   if(model){const side='side'+t;prop(side,model,zone,[x+.61,.41,-.28],.79)
    if(t===3&&[6,7,8].includes(n)){
     sc.setup.push(show(side),put(side,[x-.67,.99,-.29]))
     props[side].scale=1.16
    }else{
    beats[1].do.push(show(side),glow(side))
    beats[2].do.push(put(side,[x+.42,1.03,-.22],1100,.24))
    beats[3].do.push(put(side,[x-.52,.39,-.35],880,.21))
    }
   }
  }
  if(n===3&&t===3){
   const plates=[[-.31,.132],[0,.132],[.31,.132],[-.161,-.137],[.161,-.137]]
   beats[1].interactive={type:'tap',seq:true,hint:'Chạm từng đĩa. Ngọt, mặn, chua, đắng, rồi vị ngọt thịt!',doneText:'Đủ năm vị rồi!',focus:cam(x,.79,2.8,-.61),targets:plates.map(([u,v])=>{const at=[x+u*1.68,.74+v*1.68,-.52];return {at,size:49,times:1,each:[spark(at)]}}),onDone:[pose('com','cheer',x)]}
  }
  if(n===25&&t===4){
   prop('empty','diaThieu',zone,mid,1.68)
   sc.setup.push(hide(focus),show('empty'))
   beats[1].do.push(hide('empty'),show(focus),spark([x,1.02,-.45]))
   beats[0].do.push(hide(focus),show('empty'))
  }
  if(t===games){
   const i=t===4?Math.min(4,beats.length-1):2,beat=beats[i]
   const it=beat.interactive={hint,doneText,focus:cam(x,.78,2.76,-.63),onDone:[glow(focus),spark(mid),pose('com','cheer',x)]}
   if(['squeeze','expand','evaporate'].includes(mode))Object.assign(it,{type:'slider',drive:[['size',focus,mode==='expand'?1.25:mode==='evaporate'?.15:[.72,1.19,1]]]})
   else if(['drag','patch','pair'].includes(mode)){
    prop('piece',{drag:'oxy',patch:'tieuCau',pair:'the'}[mode],zone,[x-.7,.42,-.15],n===12?1.58:n===10?1.26:.63)
    beat.do.push(show('piece'));Object.assign(it,{type:'drag',items:[{prop:'piece',to:[x,n===12?.968:.76,-.31],snap:50,size:75,goalSize:65}]})
   }else if(mode==='swipe')Object.assign(it,{type:'swipe',at:focus,strokes:n===19?3:6,size:174,each:[spark(mid),...(n===2?[['turn','side4',[0,0,22],190,[0,0,-24]]]:[])]})
   else Object.assign(it,{type:'tap',seq:[6,16,20,23].includes(n),targets:(coords[n]||[[0,0]]).map(([u,v])=>({at:[x+u*1.68,.74+v*1.68,-.34],size:coords[n]?.length>1?51:88,times:mode==='pulse'?3:1,each:[spark([x+u*1.68,.74+v*1.68,-.34]),glow(focus)]}))})
  }
  if(t===4){
   const beat=beats[n===25?0:games===4?1:Math.min(3,beats.length-1)],answer=n%2
   beat.interactive={type:'pick',hint:question,options:answer?[wrong,right]:[right,wrong],answer,doneText:right+'!',onDone:[glow(focus),pose('com','cheer',x)]}
  }
  if(t===5)beats.push({text:'Mấy câu hỏi nhỏ nào!',do:[],interactive:{type:'quiz'}},{goc:'ket',do:[pose('com','cheer',x),pose('lichnho','wave',x),['emit','confetti',[x,1.66,-.74],{n:27}]]})
 }
 // Last page in the mouth or digestive tract: the hourglass cues the flight home.
 if(n<=7){
  const scene=scenes[4],go=scene.beats.findIndex(b=>/Đồng Hồ Cát/i.test(L.chu[b.goc]?.[2]||'')),landing=[]
  if(go<1)throw Error(nn)
  scene.zone='c';scene.travelMs=4900
  for(const [id,v] of Object.entries(scene.startActors)){
   landing.push(['appear',id,[v.x,v.y||0,v.z],[-12,3]])
   v.x+=24
  }
  if([5,6].includes(n))scene.startActors=structuredClone(scenes[3].startActors)
  scene.camera=cam(12);scene.close=cam(12)
  prop('hour','catgio','c',[12,.61,-.65],1.6)
  prop('sample',n===4?'hong':c,'c',[12,.69,-.65],1.42)
  props.ship5.zone='c';props.ship5.at=[11.3,1.51,-1.18]
  scene.setup=scene.setup.filter(k=>k[1]!=='object5');scene.setup.push(show('sample'))
  for(const h of scene.cham)if(h.at==='object5')h.at='lichnho'
  for(const [i,beat] of scene.beats.entries()){
   if(i<=go){
    beat.focus=cam(12,.94,4.35)
    beat.do=[pose('com',i?'pointAt':'gasp',12),glow('sample')]
    if(!i)beat.do.push(put('ship5',[11.5,1.57,-1.14]))
    if(i===go)beat.do.push(hide('sample'),show('hour'),['turn','hour',[0,0,180],590],['call','exit',go])
   }else beat.focus=cam(-12,.94,4.45)
  }
  scene.beats[go+1].do.unshift(...landing,hide('hour'),hide('ship5'),show('object5'),['light','golden',550],spark([-12,.92,-.67]))
 }
 if(n===30){
  prop('gift','sohon','c',[12,.53,-.5],1.41)
  scenes[4].beats[2].do.push(hide('object5'),show('gift'),glow('gift'))
  scenes[4].beats.at(-1).do.push(['emit','star',[12,1.62,-.25],{n:42,area:[3,.5,.1]}])
 }
 const sharedProps=[...new Set(Object.values(props).map(p=>p.model))]
 fs.writeFileSync(dir+'/chapter-script.js','// '+L.ten+'\nexport const CHAPTER_SCRIPT = '+JSON.stringify({n,id:'cothe-'+dir,v:2,icon,cast,props,sharedProps,dress:[],scenes},null,1)+'\n'+(n<=7?`
CHAPTER_SCRIPT.calls={exit({world,now,run},beat){
 if(now)return
 const ms=4950
 run(['put','ship5',[-12,.49,-.8],null,ms,.58])
 world.camera.relight('golden@a',ms)
 world.tween(ms,t=>{
  if(window.__story.getSceneIdx()!==4||window.__story.getBeatIdx()!==beat)return
  const p=world.props.ship5.getPosition()
  world.camera.focus({target:[p.x,1.03+Math.sin(t*Math.PI)*.48,-.7],yaw:0,pitch:5,dist:4.45+1.42*Math.sin(t*Math.PI),fov:41},true)
 })
}}
` : ''))
}
