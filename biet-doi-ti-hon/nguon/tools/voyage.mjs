const openers=[null,null,'banChai','dia','banh','lon','comTrang','mam','keo','tim','baLo','phoi','mu','may','xuong','bong','mi','may','loa','sungBo','may','hop','the','coc','may','dia','quy','nhiet','nuoc','dia','lich'];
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
 const props={},scenes=[],S={n,id:'cothe-'+dir,v:4,icon,cast,props,dress:[],scenes}
 const add=(key,model,zone,at,scale=1,rot=[0,0,0],hidden=true)=>{props[key]={model,zone,at,scale,rot,hidden};return key}
 // Chapter 4 revisits one junction, then returns to Minh at the picnic by the lake.
 const junction=n===4?JSON.parse(fs.readFileSync(dir+'/src/junction.json')):null
 const centres=junction?[-12,0,0,0,12]:[-12,-1.85,1.85,12,-12]
 const hinge=junction?.air.map((v,i)=>v+junction.hingeOffset[i])
 if(junction)add('nap','napLa','b',hinge,1,[0,0,junction.openAngle],false)
 // Place small moving details at their physical sources, clear of the actors.
 const living=(model,x,y,z,k,tilt=0)=>add('set'+Object.keys(props).length,model,x<6?'b':'c',[x,y,z],k,[0,0,tilt],false)
 if(n===2||n===26)for(const x of [-.87,.35,1.46])living('bot',12+x,1.95+.14*x,-2.79,.46)
 if(n===5)for(const x of [2.06,2.96,3.91])living('bot',x,2.62+.36*Math.sin(x),-3.68,.66)
 if([6,19].includes(n))for(const x of [-4.53,-3.38,3.01,3.57,4.2])living('cilia',x,.21,-2.47,1.46,x*3)
 if(n===11)for(const x of [-3.65,-2.96,.61,1.01,2.82])living('tuiKhi',x,2.08+.31*Math.cos(x*4),-2.85,1.2)
 if(n===10)for(let k=0;k<6;k++)living('hongcau',k*3,.44+.14*(k%2),-2.57,.87,18)
 if(n===24)for(const x of [1.88,2.73,13.57])living('saoNgu',x,x>10?1.12:2.02,-2.82,.82,12)
 if(n===28)for(const x of [-2,1,3.47])living('nuoc',x,1.83+.38*Math.cos(x),-3.57,.79)
 // A guest stays on the same side of the trail throughout the crossing.
 const local=guests.filter(id=>id!=='minh'&&id!=='ba'&&[2,3,4].some(t=>speakers(t).includes(id)))
 const walk=(id,x,z,tx)=>['walk',id,[x,z],[tx,1.8],1.38,'pointAt']
 const phase=(id,to,ms=580)=>['turn',id,[0,0,to],ms]
 const jump=(id,to,h=.26)=>['hop',id,to,2,1080,null,h]
 const pulse=id=>[['size',id,1.16,210,1],['delay',212,['size',id,1,320,1.16]]]
 for(let t=1;t<=5;t++){
  const j=t-2,x=centres[t-1],inside=t>1&&t<5,zone=junction?'abbbc'[t-1]:inside?(t===4?'c':'b'):'a',way=[1,-1,1][j]||1
  const at=(u,y,z=-.63)=>[x+u,y,z]
  const shot=(u,y,d,yaw=0,pitch=7,z=-.53)=>cam(x+u,y,d,z,yaw,pitch)
  const actors={},actor=(id,dx,z,yaw,y=0)=>actors[id]={x:x+dx,z,yaw,y}
  if(inside&&junction){
   actor('com',[-1.9,-1.52,-1.81][j],[-.14,.13,-.08][j],46)
   actor('lichnho',[-2.78,-2.43,-2.68][j],-.52,58)
   actor('sao',2.16,-.92,-42,1.54)
   actor('may',2.14,-.12,-55)
  }else if(inside){
   actor('com',[-1.12,-.71,-1.38][j],[-.12,.25,-.28][j],48)
   actor('lichnho',[-1.98,-1.71,-2.23][j],[-.72,-.49,.14][j],56)
   actor('sao',[.14,-.47,1.14][j],-.76,-24,1.22)
   local.forEach((id,i)=>actor(id,[1.66,2.54,3.38,4.12][i],i%2?-.64:.02,-55))
  }else{
   actor('com',-.94,.09,44);actor('lichnho',-1.82,-.52,49);actor('sao',-.46,-.58,19,1.35)
   const crowd=[...new Set(['minh',...speakers(t),...(n===27&&t===1?['ba']:[])])].filter(a=>guests.includes(a))
   crowd.forEach((id,i)=>actor(id,[1.04,1.91,2.72,-2.7,3.45][i],i%2?-.78:-.08,-45))
  }
  const camera=junction&&inside?shot([0,-.16,.05][j],1.1,[6.18,5.85,6.1][j],[-4,9,-8][j],8,-.86):inside?shot(.02,1.04,[6.08,5.84,6.16][j],[6,-9,7][j],[6,7,6][j]):shot(.01,1.07,6.07,-5,6)
  const sc={zone,title:titles[code+'.t'+t+'.noi']||index[code].noi[t-1],light:n===24?'dusk':t===5?'golden':t===1?'morning':'day',travelMs:t===5?6000:t===3?2320:5300,camera,close:{...camera,dist:Math.min(5.12,camera.dist)},auto:false,startActors:actors,setup:[],cham:[],beats:[]}
  if(junction)sc.travelMs=[0,5300,2060,2250,5300][t-1]||5300
  scenes.push(sc)
  const key='event'+t
  const make=(k,m,pt,size=1,rot=[0,0,0],visible=true)=>{add(k,m,zone,pt,size,rot);if(visible)sc.setup.push(show(k));return k}
  const ship='ship'+t
  const beats=sc.beats
  for(const [i,goc] of lines(t).entries()){
   const [speaker,,text]=L.chu[goc],who=actors[speaker]?speaker:null
   const cmds=[]
   const beat={goc,do:cmds};beats.push(beat)
   if(who){
    const q=actors[who]
    cmds.push(['pose',who,text.includes('?')?'gasp':text.includes('!')?'wave':i%2?'holdShow':'pointAt',[who==='com'?x+.99:x-.64,.86],true])
    if(i>1&&i%3!==0)beat.focus=shot((q.x-x)*.67,who==='sao'?1:.72,3.17,who==='com'?-9:7,8,q.z-.1)
   }
   if(i===1)beat.focus=inside?shot(...[
    [[.13,.85,4.52,-14,11],[.54,.61,2.98,17,10],[.65,.82,4.13,-19,19]],
    [[-.27,.74,3.87,15,14],[.43,.77,3.82,-21,12],[.24,.91,4.33,22,13]],
    [[.21,.79,3.68,6,21],[.35,.67,3.25,19,15],[.35,.75,3.61,-9,13]],
    [[.15,.72,3.87,-9,8],[.31,.78,4.08,13,23],[.34,.63,3.34,21,7]]
   ][n%4][j]):shot(.08,.71,3.45,10,10)
  }
  const act=(i,...cmds)=>beats[Math.min(i,beats.length-1)].do.push(...cmds)
  const aim=(i,...a)=>beats[Math.min(i,beats.length-1)].focus=shot(...a)
  const task=(i,k)=>{const b=beats[Math.min(i,beats.length-1)];b.interactive=k;return k}
  const pick=()=>task(n===25?0:Math.min(2,beats.length-1),{type:'pick',hint:question,options:n%2?[wrong,right]:[right,wrong],answer:n%2,doneText:right+'!',onDone:[pose('com','cheer',x)]})
  const tap=(i,hint,doneText,targets,onDone=[],seq=false)=>task(i,{type:'tap',hint,doneText,targets,seq,onDone:[...onDone,pose('com','cheer',x)]})
  if(!inside){
   const model=t===5?'sohon':({3:'namVi',9:'dongHo',11:'mam',15:'bong',25:'diaThieu',29:'tao'})[n]||openers[n]
   const flat=['diaThieu','namVi','dia'].includes(model)
   make(key,model,at(.04,flat?.637:.4,-.66),t===5?.82:flat?1.37:.96,flat?[-88,0,0]:[0,-12,0])
   if(flat){make('support'+t,'xeMon',at(.04,.01,-.66));aim(1,.02,.64,3.13,0,40,-.64)}
   const soda=n===5&&t===1
   if(soda){
    make('cart','xeMon',at(.04,.01,-.66))
    props[key].at=at(.04,.827,-.66)
    props[key].scale=.84
    for(const side of [-1,1])make('can'+side,'lon',at(.04+side*.39,.827,-.66),.84)
   }
   if(!flat&&!soda){
    props[key].scale=t===5?.59:.69
    sc.setup.push(['hold',t===5?'com':n===2?'lichnho':'minh',key,{offset:[0,.025,.263]}])
   }
   if(t===1){
    act(0,['face','com',[x+1,-.04]])
    act(1,glow(key));act(2,walk('com',x-.56,.21,x+1))
    const last=beats.length-1
    make(ship,'tau',at(-1.56,1.39,-1.15),1.08,[0,0,0],false)
    act(last,show(ship),put(ship,at(3.75,1.06,-.77),2380,.39),['fly','sao',at(2.14,1.31,-.46),[x+3,1],2])
   }else{
    make(ship,'tau',at(2.27,1.8,-1.08),.77,[0,0,0],false)
    act(0,show(ship),put(ship,at(-1.52,.31,-1.07),1770,.17))
    act(1,['face','com',[x+1,0]])
    act(beats.length-2,glow(key),spark(at(.04,.65)))
    act(beats.length-1,['emit','star',at(.1,1.14),{n:22,area:[1.3,.36,.2]}])
    beats.push({text:'Đến lượt bé phá án!',do:[],interactive:{type:'quiz'}},{goc:'ket',do:[pose('com','cheer',x),pose('lichnho','wave',x),['emit','confetti',at(.12,1.66),{n:27}]]})
   }
  }else{
   const pt=at(.56,.38,-.72)
   const landing=[-1.76,-1.91,-1.73][j]
   if(junction){
    act(1,['face','com',[.22,-1.6]],['fly','sao',at(2.36,1.82,-.92),[0,1],1.02])
    act(2,['face','may',[.4,-1.21]])
    if(t===2){
     make(ship,'tau',at(-2.64,1.48,-1.25),.85)
     act(1,put(ship,at(-3.43,1.91,-2.28),1300,.19))
    }
   }else{
    if(t===2&&n!==30||t===4&&n===2){
     make(ship,'tau',at(-2.5,1.56,-1.28),.91)
     act(0,put(ship,at(landing,1.57,-1.54),1450,.34))
     act(2,put(ship,at(2.79,1.63,-1.44),1940,.19))
    }
    act(1,walk('com',x-(j===0?.83:j===1?.43:.61),j===1?.41:.04,x+.93),['fly','sao',at(j===1?-.13:.61,1.31,-.76),[x+.7,2],1.12])
    act(2,['fly','sao',at(.92,1.09,-.67),[x,2],1.34])
    if(t===3&&local.length&&n!==2)act(1,walk(local[0],x+1.37,.21,x-.33))
    if(t===4&&n!==2)act(beats.length-1,walk('com',x+.34,.43,x+1.83))
    if([6,11,21,24,29].includes(n))act(3,['fly','sao',at(1.84,1.56,-.72),[x-.3,2],1.6])
    if(beats.length>=4)act(3,walk('lichnho',x-1.29,-.41,x+.86),['face','com',[x+.62,-.64]])
   }
   if(t===4)pick()
   const focus=(m,size=1.35,point=pt,rot)=>make(key,m,point,size,rot)
   const hero=()=>act(1,spark(pt))
   const path=(m,size,base=pt)=>{
    focus(m,size,base);act(0,put(key,at(1.49,.55,-1.12)),put(key,base,1380,.47))
    act(3,put(key,at(1.02,.66,-.87),1160,.32))
   }
   if([3,5,6,7,9,10,11,16,24,26,28,29].includes(n)&&!(n===3&&t===3)){
    const ride=make('rideCom'+t,[9,10,29].includes(n)?'hongcau':n===24||n===11?'cloudbank':n===7||n===16?'raft':'pod',at(-.6,.12,-.2),1.38)
    props[ride].passenger='com';sc.setup.push(['board','com',ride])
   }
   if(n===2){
    const candy=at(.5,.46,-.55)
    if(t!==4)for(const s of [-1,1])make('spire'+t+s,'molar',at(.48+s*.77,.32,-1.46),1.75,[0,-s*14,s*7])
    focus('keo',t===3?.43:.8,candy)
    if(t===2){
     aim(1,.24,.86,4.24,-16,9)
     act(0,put(key,at(-.16,1.8,-1)),put(key,candy,1230,.32))
     act(2,jump(key,at(1.13,.15,-.44)))
     act(4,jump(key,at(2.37,.21,-.48)),walk('com',x+.59,.22,x+2))
     aim(4,1.11,.62,3.1,-15,12)
    }else if(t===3){
     act(0,jump(key,at(1.12,.24,-.48)))
     act(1,['face','sauranh',[x+.19,1.46]],['hold','sauranh',key,{offset:[0,-.018,.134]}])
     aim(1,.61,.54,3.07,-8,11,-.09)
     act(3,['drop','sauranh'],['pose','sauranh','cheer',[x,1],true],spark(at(1.6,.42,0)),jump(key,candy,.46))
     aim(3,1.14,.49,2.52,-10,7)
     act(5,jump(key,at(2.3,.16,-.47)))
    }else{
     const brush=make('brush','banChai',at(.83,2.48,-.24),2.24,[0,0,25],false)
     act(1,show(brush),['put',brush,at(.88,.83,-.22),[0,0,-39],1210,.15])
     aim(1,.71,.75,3.59,-17,14);act(2,['emit','sparkle',candy,{n:26}])
     task(4,{type:'swipe',at:key,size:184,strokes:5,hint:'Chải vụn kẹo ra khỏi khe răng!',doneText:'Vèo! Kẹo tuột ra rồi!',drive:[['size',key,.1,1]],each:[spark(candy),phase(brush,36,160),['delay',165,['turn',brush,[0,0,-34],170,[0,0,36]]]],onDone:[hide(key),put(brush,at(2.8,2.91,-.52),1130),['leave','sauranh',[x+3.15,.4],2.4],spark(candy)]})
     aim(4,.43,.7,3.41,0,10)
    }
   }else if(n===3||n===25){
    if(t===3||n===25&&t===4){
     const five=n===3
     make('tray'+t,'xeMon',at(.63,.01,-.84),1.14)
     focus(five?'namVi':'diaThieu',1.61,at(.63,.721,-.83),[-88,0,0])
     aim(1,.48,.71,3.36,-6,44,-.56)
     if(five){
      const points=[[-.31,.132],[0,.132],[.31,.132],[-.161,-.137],[.161,-.137]]
      tap(1,'Mời quán ăn lên món! Chạm từng đĩa theo đốm sáng.','Nếm đủ năm vị rồi!',points.map(([u,v])=>{let p=at(.63+u*1.61,.778,-.83-v*1.61);return {at:p,size:48,each:[spark(p)]}}),[],true)
     }else if(t===4){
      make('full','dia',at(.63,.721,-.83),1.61,[-88,0,0],false)
      act(1,hide(key),show('full'),spark(at(.5,.92)))
      aim(4,.48,.64,3.28,0,36)
      tap(4,'Mời bốn nhóm bạn vào tiệc!','Không còn ghế trống!',[[0,-.16],[-.17,0],[.16,0],[0,.16]].map(([u,v])=>{let p=at(.63+u*1.61,.778,-.83-v*1.61);return {at:p,size:47,each:[spark(p)]}}))
     }
    }else if(n===3&&t===2){
     focus('nuoc',1.03,at(.61,.48,-.59));make('crumb','banh',at(.54,.2,-.51),.65)
     tap(2,'Chạm cho giọt nước bọt rơi lên bánh.','Miếng bánh mềm rồi!',[{at:key,size:82}],[put(key,at(.54,.15,-.51),580),['size',key,.03,820],['size','crumb',[1.3,.51,1],840],spark(pt)])
    }else path(n===3?'tao':'mam',1.18)
   }else if(n===4){
    const {air,food,fork,openAngle,hingeOffset}=junction
    const angle=openAngle*Math.PI/180, radius=-hingeOffset[0]
    // The tap pad sits on the blade, not on the axis at the base of the stalk.
    const leafCentre=[hinge[0]+radius*Math.cos(angle),hinge[1]+radius*Math.sin(angle),hinge[2]+.075]
    const open=[0,0,0],closed=[0,0,-openAngle]
    const closeLid=ms=>['turn','nap',closed,ms,open]
    const breathe=['turn','nap',open,690,closed]
    const bite=[fork[0],fork[1]+.226,fork[2]]
    const swallow=()=>[
     put(key,[food[0],food[1]-.24,food[2]+.03],860,.035),
     ['delay',860,put(key,[food[0],food[1]-.33,food[2]-1.38],470,0)],
     ['delay',1340,hide(key)]
    ]
    sc.setup.push(['turn','nap',open,0])
    focus('banh',.8,bite)
    if(t===2){
     aim(1,.02,1.14,4.52,6,9,-1.63)
     aim(2,.12,1.12,5.12,-7,9,-1.33)
     aim(3,-.22,1.26,4.94,-2,7,-1.54)
     aim(4,.14,1.08,4.38,-5,10,-1.55)
     tap(3,'Chạm chiếc lá để khép ống thở!','Nắp đã khép, lối vào thực quản vẫn mở!',[{at:leafCentre,size:106,do:[closeLid(640)]}],[closeLid(0)])
     act(4,...swallow())
     act(5,hide(key),breathe)
    }else if(t===3){
     aim(1,-.37,1.14,4.24,8,8,-1.34)
     aim(2,-.85,1.25,5.12,-2,9,-1.13)
     act(1,put(key,[air[0],air[1]-.19,air[2]+.19],780,.03))
     act(2,put(key,at(-2.49,1.93,-.37),830,.43),spark(air))
     act(3,hide(key))
    }else{
     sc.setup.push(hide(key))
     aim(1,-.23,1.06,5.07,-9,9,-1.22)
     aim(2,.03,1.08,5.12,4,10,-1.56)
     aim(3,-.09,1.2,4.6,2,8,-1.62)
     aim(4,.11,1.15,4.46,0,8,-1.54)
     act(2,put(key,[fork[0],1.75,fork[2]],0),put(key,bite,930,.05))
     act(4,closeLid(660),...swallow().map(cmd=>['delay',660,cmd]))
     act(5,hide(key),breathe)
    }
   }else if(n===5){
    if(t===2){path('bot',1.48);for(let i=0;i<4;i++){const id=make('burp'+i,'bot',at(.16+i*.34,.18,-.9),.63);act(i,put(id,at(i*.42,2.4,-1),1800,.33))}}
    if(t===3){
     focus('banh',1.22,at(.68,.36,-.82))
     for(let s of [-1,1])make('lip'+s,'cilia',at(.68+s*.86,.33,-1.23),1.83,[0,0,90*s])
     task(2,{type:'slider',hint:'Ép hai vách lại để nhào miếng bánh.',doneText:'Bánh đã nhuyễn!',drive:[['move','lip1',[-.46,0,0]],['move','lip-1',[.46,0,0]],['size',key,[.32,.49,1]]],onDone:[spark(pt),put(key,at(2.34,.13,-.84),1350)]})
    }
    if(t===4)path('nuoc',1.11)
   }else if(n===6){
    if(t===2){path('comTrang',.86);act(2,put(key,at(1.04,.21,-.79),1210))}
    if(t===3){
     focus('chatBo',1.3,at(.65,.7,-.95))
     const points=[[-.04,.29],[.65,.7],[1.31,.32]]
     const posts=points.map(([u,v],i)=>make('reed'+i,'cilia',at(u,.19,-1.28),1.15,[0,i*38,0]))
     tap(2,'Theo lối ngoằn ngoèo, đưa chất bổ tới rừng nhung mao.','Đã đến trạm hấp thu!',points.map(([u,v],i)=>({at:at(u,v,-.69),size:61,each:[put(key,at(u,v,-.66),470,.26),glow(posts[i]),spark(at(u,v))]})),[['size',key,.18,1500]],true)
     act(3,['size',key,1,300,.18],put(key,at(.65,.78,-.87),500))
    }
    if(t===4){path('mam',.93);act(2,['pose','loikhuan','wave',[x,1],true])}
   }else if(n===7){
    if(t===2||t===3){
     focus('tauNau',1.65,at(.74,.16,-.62))
     if(t===2){
      const drop=make('drop','nuoc',at(.73,1.04,-.76),.89)
      tap(2,'Giúp ruột già hút bớt nước trên chuyến tàu nâu.','Đã thu lại giọt nước!',[{at:drop,size:89}],[put(drop,at(.74,.09,-1.57),750),['size',drop,.05,880],spark(pt)])
     }else act(0,put(key,at(.02,.12,-.61)),put(key,at(.87,.13,-.61),620))
    }else{focus('tauNau',1.74,at(.91,.16,-.73));make('leaf','mam',at(.06,.29,-.42),.96);act(4,put('leaf',at(.59,.22,-.53),620),put(key,at(3.08,.16,-.73),1804,.13))}
   }else if(n===8){
    if(t===2)path('loc',1.23)
    if(t===3){focus('loc',1.59);make('filter','archway',at(.47,.57,-1.24),2.29);act(2,put(key,at(.55,.4,-1.42),1610))}
    if(t===4){focus('bile',1.16,at(.64,.37,-.66));tap(3,'Tìm túi mật xanh dưới chân thành!','Mật giúp tiêu hoá chất béo.',[{at:key,size:88}],[glow(key),spark(pt)])}
   }else if([9,10,29].includes(n)&&!(n===29&&t!==2)&&!(n===10&&t===4)){
    const cell=at(.64,.24,-.84)
    focus('hongcau',1.77,cell,[-72,0,0])
    if(t===2&&n!==10){
     for(let i=0;i<3;i++)make('ride'+i,'hongcau',at(-1.2-i*.59,.38,-1.16),.84,[-62,0,0],false)
     tap(2,'Gõ ba nhịp tim, đưa ba xe máu qua cửa van!','Thông đường rồi!',[0,1,2].map(i=>({at:key,size:100,each:[...pulse(key),show('ride'+i),put('ride'+i,at(3,.63,-1.44),1540,.59),spark(cell)]})),[],true)
    }else if(t===3&&n===10){
     aim(2,.14,.69,3.89,4,19);make('oxygen','oxy',at(.23,1.03,-.56),1.23)
     task(2,{type:'drag',hint:'Xếp ôxi lên xe hồng cầu!',doneText:'Giao ngay cho đôi chân!',items:[{prop:'oxygen',to:at(.64,.42,-.8),snap:51,size:65,goalSize:77}],onDone:[spark(cell),put('oxygen',at(2.97,.7,-1.1),1710,.17),put(key,at(2.97,.51,-1.22),1710,.17)]})
    }else if(n===9&&t===3){
     for(let i=0;i<4;i++)make('door'+i,'archway',at(-1.81+i*1.47,.62,-1.95),2.45)
     act(1,put(key,at(1.19,.31,-1.7),890),phase('door2',-12))
    }else act(1,put(key,at(2.68,.53,-1.41),2200,.38))
   }else if(n===10){path('mam',1.02)}
   else if(n===11){
    if(t===2){focus('tuiKhi',1.57,at(.74,.86,-1.1));make('twig','coral',at(.78,.31,-1.34),2.32);task(4,{type:'slider',hint:'Hít vào, cho chùm túi khí căng lên!','doneText':'Gió về rồi!',drive:[['size',key,1.63,.72]],onDone:[spark(pt)]})}
    if(t===3){focus('hongcau',1.51,at(.55,.34,-.86),[-64,0,0]);make('air','oxy',at(.09,1.27,-.41),1.2);act(1,put('air',at(.55,.47,-.79),940));act(2,put('air',at(3,.69,-1),1660),put(key,at(3,.56,-1.07),1660))}
    if(t===4){path('bot',.86);act(4,put(key,at(3.61,2.46,-1.1),1465))}
   }else if(n===12){
    if(t===4)path('mu',1.05)
    else{
     focus('da',2.71,at(.74,.38,-1.2))
     if(t===3){
      make('patch','tieuCau',at(-.08,.63,-.51),1.55)
      task(2,{type:'drag',hint:'Vá chỗ hở trên bờ da để chặn vết rỉ!',doneText:'Đội thợ vá đã lấp kín khe!',items:[{prop:'patch',to:at(.74,.71,-.83),snap:49,size:81,goalSize:67}],onDone:[glow('patch'),spark(at(.74,.71))]})
     }
    }
   }else if(n===13||n===27){
    focus(n===27?'virus':'viKhuan',.87,at(.66,.39,-.64))
    if(t===2){
     act(0,jump(key,pt));tap(3,n===13?'Chặn kẻ lẻn vào vết trầy!':'Chỉ chỗ virus cho đội tuần tra!','Đã phát hiện!',[{at:key,size:82}],[jump(key,at(2.12,.24,-.95)),spark(pt)])
    }else{
     const guard=make('guard'+t,'bachcau',at(2.69,.49,-1.55),1.54)
     act(t===3?2:3,put(guard,pt,957,.41),['delay',870,hide(key)],['delay',972,spark(pt)])
    }
   }else if(n===14){
    if(t===2){focus('xuong',3.23,at(.57,.42,-1.02),[0,0,-34]);tap(2,'Chạm hai đầu cây cầu xương để tìm lối qua!','Cầu vững lắm!',[[-.26,.45],[1.4,.45]].map(([u,v])=>({at:at(u,v,-.72),size:77,each:[spark(at(u,v))]})),[glow(key)])}
    if(t===3){focus('mu',1.53,at(.61,.51,-.75));act(1,phase(key,27));act(3,phase(key,0))}
    if(t===4)path('mam',.96)
   }else if(n===15){
    focus('bong',1.14,at(.54,.33,-.84))
    if(t===3){
     make('tug','co',at(.63,.2,-1.27),3.1)
     task(1,{type:'slider',hint:'Kéo cho cơ co lại để nâng quả bóng!',doneText:'Bóng lên rồi!',drive:[['size','tug',[.61,1.65,1]],['move',key,[0,1.03,0]]],onDone:[spark(at(.54,1.36))]})
    }else act(2,jump(key,at(1.22,.21,-.86),.56))
   }else if(n===16){
    if(t===2){
     focus('nuoc',.84,at(.61,.91,-.82))
     const ports=[-.26,1.28].map((u,i)=>make('sluice'+i,'archway',at(u,.45,-1.21),1.82))
     tap(3,'Mở hai cửa lọc để đón giọt nước!','Cả hai bên cùng làm việc!',ports.map((id,i)=>({at:id,size:80,each:[glow(id),put(key,at(i?1.28:-.26,.31,-.76),620,.51)]})),[],true)
    }else path(t===3?'giot':'nuoc',1.03)
   }else if(n===17){
    if(t===2){
     // The theatre screen is centred on the wall at world x=0, y=1.41.
     focus('pupil',2.91,[0,1.41,-4.43]);make('ray','flame',at(.72,.76,-.81),1.2)
     aim(1,1.04,1.12,5.24,-12,6,-1.42)
     aim(2,1.04,1.12,5.24,-12,6,-1.42)
     tap(2,'Dẫn tia sáng qua cửa đồng tử!','Trang truyện hiện ra rồi!',[{at:'ray',size:88}],[put('ray',[0,1.41,-3.96],960),['delay',910,spark([0,1.41,-3.78])],['light','day',900]])
    }else if(t===3){focus('the',1.1);act(2,phase(key,28));act(3,phase(key,-27))}
    else path('cloudbank',.86)
   }else if(n===18){
    if(t===2){
     focus('drum',1.9,at(.79,.78,-.97));make('mount','archway',at(.8,.64,-1.43),2.68)
     tap(2,'Gõ thật khẽ ba tiếng lên mặt trống.','Rung động đã tới nơi!',[{at:key,times:3,size:114,each:[...pulse(key),spark(pt)]}])
    }else{focus('loa',1.47);act(1,...pulse(key));if(t===4)act(2,['size',key,.56,1000])}
   }else if(n===19||n===26){
    if(t===2)path(n===19?'sungBo':'viKhuan',1.01)
    if(t===3)path(n===19?'bot':'xaPhong',1.24)
    if(t===4){
     focus(n===19?'bot':'viKhuan',1.38)
     make('clean',n===19?'nuoc':'xaPhong',at(.01,.62,-.38),1.06)
     task(3,{type:'swipe',at:key,strokes:n===19?3:6,size:173,hint:n===19?'Gạt lớp nhầy để mùi bánh bay qua!':'Chà sáu lượt, cuốn vi khuẩn đi!',doneText:n===19?'Thơm quá!':'Sạch bong rồi!',drive:[['size',key,.25,1]],each:[spark(pt),phase('clean',25,190)],onDone:[put(key,at(3.7,.23,-1.32),1160),put('clean',at(1.26,.16,-.71),1070)]})
    }
   }else if([20,21,23].includes(n)){
    if(t===2){
     const dots=n===21?[[-.16,.56],[1.1,.76]]:[[-.16,1.02],[.51,.63],[1.12,.33]]
     const points=dots.map(([u,v],i)=>make('relay'+i,'flame',at(u,v,-.97),.91))
     focus('puff',.83,at(-.48,1.31,-.86))
     tap(2,n===21?'Thắp hai đốm sáng để nối đường cho ý tưởng.':'Chuyền tin qua các đèn từ cao xuống thấp!',n===23?'Rụt tay kịp rồi!':'Tín hiệu đến đích!',points.map((id,i)=>({at:id,size:68,each:[glow(id),put(key,at(dots[i][0],dots[i][1]+.23,-.77),420,.15)]})),[],true)
    }else if(t===3||n===20){
     path(n===23?'mat':n===21?'hop':'puff',.97)
     if(n===20)act(3,put(key,at(3.08,.61,-.7),930,.45))
    }else path(n===23?'coc':'hop',1.2)
   }else if(n===22){
    make('desk'+t,'xeMon',at(.57,.01,-.76),.93)
    focus('the',1.09,at(.62,.79,-.92))
    if(t===3){
     make('memo','saoNgu',at(-.19,.63,-.26),.51)
     task(2,{type:'drag',hint:'Giúp Minh cất ngôi sao vào thẻ nhớ.',doneText:'Tìm thấy ngăn của sao rồi!',items:[{prop:'memo',to:at(.62,.79,-.79),snap:53,size:68,goalSize:80}],onDone:[spark(pt),glow(key)]})
    }else act(2,phase(key,31))
   }else if(n===24){
    focus('saoNgu',1.1,at(.65,.79,-.72))
    make('pillow'+t,'cloudbank',at(.61,.4,-.81),2.16)
    if(t===2)tap(2,'Chạm nhẹ, đắp chăn mây cho sao!','Sao lim dim rồi…',[{at:key,size:82}],[put(key,at(.62,.61,-.72),1430),phase(key,26,1400)])
    if(t===3){act(0,['light','day',880]);act(2,jump(key,at(1,.74,-.7)))}
    if(t===4)act(3,['light','dusk',1020],put(key,at(.63,.56,-.72),1300))
   }else if(n===28){
    focus('nuoc',1.21,at(.69,.54,-.73))
    if(t===3)task(2,{type:'slider',hint:'Đưa giọt mồ hôi bay lên theo gió.',doneText:'Mát hơn rồi!',drive:[['move',key,[.31,1,0]],['size',key,.04]],onDone:[hide(key),spark(at(.9,1.47))]})
    else act(1,jump(key,at(.79,.27,-.67)))
   }else if(n===29){
    if(t===3){
     for(let i=0;i<3;i++){const id=make('cousin'+i,'loikhuan',at(2.6+i*.41,.16,-.99),.72);act(i,jump(id,at(.01+i*.52,.21,-.71)))}
    }else path('puff',1.38)
   }else if(n===30){
    if(t===2){focus('lich',1.12);tap(1,'Đánh dấu ngày đầu tiên giữ lời hứa!',doneText,[{at:key,size:78}],[glow(key),spark(pt)])}
    if(t===3){focus('bong',1.04);act(1,jump(key,at(1.4,.19,-.6),.84),pose('com','cheer',x));act(3,jump(key,at(.11,.2,-.48),.61))}
    if(t===4){focus('sohon',1.06);act(2,glow(key),spark(pt))}
   }
  }
  const hits=new Set()
  for(const goc of keys.filter(k=>k.startsWith('t'+t+'.c'))){
   const id=L.chu[goc][0],who=[id,'com','lichnho','sao',...Object.keys(actors)].find(g=>actors[g]&&!hits.has(g))
   if(!who)throw Error(n+' '+goc)
   hits.add(who);sc.cham.push({goc,at:who,d:[0,who==='sao'?.24:.55,0]})
  }
 }
 const dynamic=Object.keys(props).filter(id=>props[id].hidden)
 for(const sc of scenes){
  // Pull back to show the whole group before departure.
  if(sc!==scenes.at(-1))sc.beats.at(-1).focus=null
  sc.setup.unshift(...dynamic.map(hide))
  sc.leave=dynamic.map(hide)
 }
 S.sharedProps=[...new Set(Object.values(props).map(p=>p.model))]
 fs.writeFileSync(dir+'/chapter-script.js','// '+L.ten+'\nexport const CHAPTER_SCRIPT = '+JSON.stringify(S,null,1)+'\n')
}
