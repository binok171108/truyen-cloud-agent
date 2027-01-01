// Cốm và Biệt Đội Tí Hon · ct01. Năm trang trong cùng một không gian.
const A=-12,B=0,C=12
const shot=(x,y,z,dist,yaw=0,pitch=5)=>({target:[x,y,z],yaw,pitch,dist,fov:41})
const line=(id,doings=[],focus,interactive)=>({goc:'t'+id,do:doings,focus,interactive})
const touch=(id,at,h,tu=0,den=30)=>({goc:'t'+id,at,d:[0,h,0],tu,den})
const act=(x,z,yaw=0,y)=>({x,z,yaw,y})
const pose=(who,what,x=0)=>['pose',who,what,[x,2.8],true]
const shine=(at,n=12)=>['emit','sparkle',at,{n,area:[.26,.25,.1]}]
const put=(id,pos,ms=0,rot,arc=.1)=>['put',id,pos,rot,ms,arc]
const delay=(ms,cmd)=>['delay',ms,cmd]
const xyz=(pos,delta)=>pos.map((k,i)=>k+delta[i])
const prop=(model,zone,at,scale=1,hidden=false,rot)=>({model,zone,at,scale,hidden,rot})
const vessel={tau:[0,0,0],vit:[-.79,.36,.04],pha:[.694,.41,.08],kinh1:[-.34,.38,.31],kinh2:[0,.38,.349],kinh3:[.34,.38,.31],bongem:[0,0,-.12]}
const setShip=(at,ms=0,arc=0)=>Object.entries(vessel).map(([id,delta])=>put(id,xyz(at,delta),ms,null,arc))
const shipA=[A,.46,-.66],shipB=[.08,.39,-.87],shipC=[C,.29,-.63]
const homes=[-1.62,0,1.62]
const exitShot=shot(A,.93,-.65,4.52,-3,5)
const intro=shot(A,1.03,-.8,5.32,0,4)
const popup=(id,scale=1)=>[['show',id],['size',id,scale,540,.02]]
const castA={com:act(A-.82,-.48,21),lichnho:act(A-1.94,-.32,20),minh:act(A+.84,-1.61,-12),sao:act(A-.06,-.89,-8,1.18)}
const crew=(x)=>({com:act(x-1.42,-.23,18),lichnho:act(x+1.44,-.34,-17),sao:act(x+.94,-.52,-14,1.36)})
const assemble={
  type:'drag',hint:'Kéo kính, chân vịt và đèn pha vào tàu',doneText:'Tàu Hạt Đậu sẵn sàng rồi!',settleMs:950,
  focus:shot(A,.84,-.54,3.92,0,4),strict:false,
  items:[['kinh2',0],['vit',1],['pha',1]].map(([id,g])=>({prop:id,g,to:xyz(shipA,vessel[id]),snap:42,size:63,goalSize:52,do:[shine(xyz(shipA,vessel[id])),...(id==='kinh2'?[put('kinh1',xyz(shipA,vessel.kinh1),330),put('kinh3',xyz(shipA,vessel.kinh3),330)]:[])]})),
  onDone:[...setShip(shipA),...popup('bongem'),['glow','bongem',.32,410,0],shine([A,1.4,-.53]),pose('com','cheer',A)]
}
const dew={type:'tap',hint:'Chạm vào giọt sương trên lá',doneText:'Giọt sương to như quả bóng!',focus:shot(-1.5,.88,-.85,4.56,0,5),
  targets:[{at:{at:'suong',d:[0,.27,0]},size:86,do:[['glow','suong',.54,450,0],shine([-2,1.16,-1.6])]}],onDone:[pose('com','wave',-2)]}
const city={type:'tap',hint:'Thắp sáng ba ngôi nhà tế bào',doneText:'Cả khu phố sáng lên rồi!',focus:shot(C,1,-1.18,5.09,0,5),
  targets:homes.map((x,i)=>({at:{at:'nha'+i,d:[0,.88,.3]},size:76,do:[['glow','nha'+i,.49,450,0],shine([x+C,1.08,-1.85])]})),
  onDone:[pose('lichnho','cheer',C),['emit','star',[C,1.52,-1.8],{n:14,area:[1.9,.22,.1]}]]}
const props={
  goi:prop('goi','a',[A+1.46,.5,-2.16]), nuoc:prop('nuoc','a',[A-1.10,.55,-1.69],1.25),
  hop:prop('hop','a',[A-.39,.85,-1.43],1,true),
  denmam:prop('denmam','a',[A,1.2,-.65],1.32,true),
  suong:prop('suong','b',[-2.03,.83,-1.7],1.28),laem:prop('laem','b',[-2.1,.35,-1.75],1.46),
  kien:prop('kien','b',[2.92,.01,-1.63],5.1,true,[0,-60,0]),
  banhmi:prop('banhmi','b',[2.92,.96,-1.63],1.2,true),
  catgio:prop('catgio','c',[C-1.05,1.25,-1.01],.86,true),
  sohon:prop('sohon','a',[A-.73,.78,-.43],1.19,true),trangbay:prop('trangbay','a',[A-.62,.97,-.33],1.36,true)
}
for(const [id,d] of Object.entries(vessel))props[id]={...prop(id.replace(/[123]$/,''),'transit',xyz(shipA,d),1,true),first:true}
for(let i=0;i<3;i++)props['kem'+i]=prop('kemque','a',[A-2.22+.193*i,.56,-1.58],1.12,false,[0,0,10-i*10])
for(let i=0;i<2;i++)props['lon'+i]=prop('lon','a',[A-1.56+.225*i,.55,-1.6],1.15)
homes.forEach((x,i)=>props['nha'+i]=prop('tebao','c',[C+x,.06,-2.37],i===1?1.35:1.15))
for(let i=0;i<8;i++)props['pho'+i]=prop('tebao','c',[C-4.8+i*1.36,.77,-4.25],.85+.3*(i%2))
const land=[...setShip([A,.24,-.77]),['appear','com',[A-1.4,0,-.23],[A,3]],['appear','lichnho',[A+1.41,0,-.2],[A,3]],['appear','sao',[A+.7,1.34,-.57],[A,3]],['appear','minh',[A+2.19,0,-.54],[A,2]],['light','golden',1],['hide','bongem']]
export const CHAPTER_SCRIPT={
 n:1,id:'cothe-ch01',v:4,icon:'🌱',cast:['minh','lichnho'],props,dress:[],
 moods:{night:{sky:['#566ba7','#7a92ca','#a3b3de','#c4c8ec','#fad5d8'],ambient:[.39,.42,.56],tint:[.84,.87,1],k:1.05,fog:'#b8bada'}},
 calls:{
  sizeCrew({world,cast,now},from,to){
    if(now)return
    const st=window.__story,s=st.getSceneIdx(),b=st.getBeatIdx()
    const people=['com','sao','lichnho'].map(id=>cast.actors[id].wrap)
    const scale=k=>people.forEach(body=>body.setLocalScale(k,k,k))
    world.tween(1500,t=>{
      if(st.getSceneIdx()!==s || st.getBeatIdx()!==b){scale(1);return}
      const k=from+(to-from)*t*t*(3-2*t)
      scale(k)
    },()=>{
      const restore=()=>{
        if(st.getSceneIdx()===s && st.getBeatIdx()===b)return
        scale(1)
        pc.Application.getApplication().off('update',restore)
      }
      pc.Application.getApplication().on('update',restore)
    })
  },
  atStop({world,run},at){if(!world.traveling)for(const cmd of setShip(at))run(cmd,true)},
  rest({cast}){
    const a=cast.actors.minh,app=pc.Application.getApplication()
    if(a.atRest)return
    a.atRest=true
    const turn=(b,x,y,z)=>{if(b)b.e.setLocalRotation(new pc.Quat().mul2(new pc.Quat().setFromEulerAngles(x,y,z),b.bq))}
    app.on('prerender',()=>{
      const st=window.__story
      if(!st||st.getSceneIdx()!==0||!a.bones)return
      a.wrap.setLocalPosition(a.curX,.285,-2.02)
      const b=a.bones
      turn(b.legA,-74,0,0);turn(b.legB,-74,0,0)
      turn(b.armA,-39,-23,-51);turn(b.armB,-39,23,51)
      turn(b.spine,6,0,0)
    })
  },
  // Stay on the fifth page while following the ship back out into the courtyard.
  home({now,world,run,cast}){
    if(now){for(const cmd of land)run(cmd,true);return}
    const start=performance.now(),duration=5450
    for(const id of ['com','sao','lichnho']){ const a=cast.actors[id];run(['leave',id,[a.curX,.57],2.4]) }
    for(const cmd of setShip([A,.24,-.77],duration,.84))run(cmd)
    world.camera.relight('golden@a',duration)
    world.tween(duration,t=>{
      if(window.__story.getSceneIdx()!==4 || window.__story.getBeatIdx()!==6 || !world.props.tau.enabled || performance.now()-start>duration+500)return
      const p=world.props.tau.getPosition()
      world.camera.focus(shot(p.x,1.05+Math.sin(t*Math.PI)*.52,-.7,4.65+1.08*Math.sin(t*Math.PI)),true)
    })
  }
 },
 scenes:[
 {zone:'a',light:'golden',title:'Bụng Minh kêu ục ục',camera:intro,close:shot(A,.86,-.88,4.08),auto:false,startActors:castA,
  cham:[touch('1.c1','kem1',.34),touch('1.c2','goi',.29),touch('1.c3','sao',.29)],
  beats:[
   line('1.l1',[['call','rest'],pose('minh','idle',A),pose('com','wave',A+1)]),
   line('1.l2',[...['kem0','kem1','kem2','lon0','lon1'].map((id,i)=>delay(i*300,['glow',id,.24,320,0]))],shot(A-1.60,.82,-1.77,1.92,0,8)),
   line('1.l3',[pose('minh','idle',A-.6),['glow','nuoc',.23,540,0]],shot(A+.87,.76,-1.99,2.17,0,6)),
   line('1.l4',[['fly','sao',[A+.12,1.03,-1],[A+1,2],.7],pose('minh','gasp',A)]),
   line('1.l5',[pose('com','cheer',A+.72),shine([A-.77,1,-.48])]),
   line('1.l6',[pose('lichnho','pointAt',A),...popup('hop'),shine([A-.39,1.14,-1.43])],shot(A-.67,.82,-.7,4.25,3,6))
  ]},
 {zone:'a',light:'day',title:'Đèn Mầm Tí Hon',camera:shot(A-.12,1.05,-.84,5.04,-4,4),close:shot(A-.15,.89,-.68,4.61),auto:false,
  startActors:{...castA,com:act(A-1.34,-.15,20),lichnho:act(A-2.24,-.28,25),sao:act(A+1.86,-.91,-25,1.16)},
  setup:[['show','hop']],cham:[touch('2.c1','denmam',.2),touch('2.c2','minh',.64),touch('2.c3','sao',.23)],
  beats:[
   line('2.l1',[put('denmam',[A-1.05,.8,-1.45]),put('denmam',[A-.23,1.12,-.77],850),...popup('denmam',1.32),shine([A,1.2,-.62]),pose('lichnho','holdShow',A)]),
   line('2.l2',[['turn','denmam',[0,0,19],500],delay(1000,['turn','denmam',[0,0,-17],620]),delay(1870,['turn','denmam',[0,0,0],400])],shot(A-.19,.89,-.77,4.43,-4,5)),
   line('2.l3',[pose('sao','wave',A),['fly','sao',[A+.69,1.39,-.47],[A-1,3],1.12]]),
   line('2.l4',[pose('minh','clap',A),pose('com','clap',A),pose('lichnho','cheer',A)]),
   line('2.l5',[pose('lichnho','wave',A+.5),['face','minh',[A-1,2]]]),
   line('2.l6',[pose('minh','wave',A-.46)],shot(A+.96,.82,-1.48,2.95,0,5)),
   line('2.l7',[pose('com','clap',A+1),pose('minh','cheer',A),shine([A+.86,1,-1.15])])
  ]},
 {zone:'a',light:'golden',title:'Lắp Tàu Hạt Đậu',camera:shot(A,1.07,-.73,5.13,4,4),close:shot(A,.94,-.54,4.27),auto:false,
  startActors:{com:act(A-1.24,-.29,17),lichnho:act(A-2.21,-.39,20),sao:act(A+1.32,-.38,-15,1.27),minh:act(A+1.9,-.52,-17)},
  setup:[['hide','hop'],put('denmam',[A-2.1,1.21,-.46])],cham:[touch('3.c1','tau',.48),touch('3.c2','sao',.24),touch('3.c3','lichnho',.69)],
  beats:[
   line('3.l1',[...popup('tau'),shine([A,.98,-.45]),pose('com','gasp',A)]),
   line('3.l2',[pose('lichnho','wave',A-.8),['glow','tau',.19,470,0]]),
   line('3.l3',[pose('com','cheer',A),put('kinh2',[A,1.42,-.47]),put('vit',[A-.85,1.41,-.48]),put('pha',[A+.85,1.41,-.48])]),
   line('3.l4',[pose('com','reachTouch',A)],undefined,assemble),
   line('3.l5',[...setShip(shipA),['glow','bongem',.31,510,0],shine([A,1.77,-.4])],shot(A,.89,-.62,4.4)),
   line('3.l6',[put('denmam',[A-1.6,1.24,-.41],500),pose('lichnho','pointAt',A)]),
   line('3.l7',[['call','sizeCrew',1,.36],['glow','denmam',.6,540,0,'#81dcff'],['emit','light',[A,.87,-.19],{n:22,area:[1.6,.65,.24]}],...setShip([A+.21,.82,-.62],1400,.16),pose('com','wave',A+2)])
  ]},
 {zone:'b',travelMs:5300,light:'day',title:'Rừng cỏ khổng lồ',camera:shot(0,1.08,-.69,5.1,0,4),close:shot(0,.95,-.69,4.64),auto:false,
  startActors:crew(B),setup:[['call','atStop',shipB],['hide','denmam']],leave:[...setShip(shipB,5050,.85)],cham:[touch('4.c1','kien',.81,2,4),touch('4.c2','suong',.3),touch('4.c3','tau',.5,0,3)],
  beats:[
   line('4.l1',[...setShip(shipB),pose('com','gasp',0),['glow','bongem',.22,410,0]]),
   line('4.l2',[shine([-2.06,1.22,-1.65])],undefined,dew),
   line('4.l3',[put('kien',[2.43,.02,-1.52],1300,[0,-54,0],.05),put('banhmi',[2.43,.88,-1.52],1300,null,.05),pose('lichnho','gasp',2.5)],shot(1.5,.87,-.83,4.17,0,5)),
   line('4.l4',[pose('com','wave',2.1),pose('lichnho','wave',2.7)]),
   line('4.l5',[...setShip([3.36,1.08,-1.44],2100,.37),shine([.18,.93,-.49])]),
   line('4.l6',[pose('com','pointAt',2),pose('lichnho','idle',0)]),
   line('4.l7',[pose('lichnho','wave',0),['face','com',[1,2]]],shot(.25,.89,-.77,4.16))
  ]},
 {zone:'c',travelMs:5300,light:'night',title:'Thành phố tế bào',camera:shot(C,1.1,-.76,5.15,0,4),close:shot(C,.96,-.9,4.63),auto:false,
  startActors:crew(C),setup:[['call','atStop',shipC]],leave:[...setShip(shipC,5050,.65)],cham:[touch('5.c1','nha0',.96,0,5),touch('5.c2','catgio',.28,3,6),touch('5.c3','sao',.21)],
  beats:[
   line('5.l1',[...setShip(shipC),['emit','light',[C+.86,1.5,-.53],{n:20,area:[.3,.3,.1]}],pose('sao','cheer',C)]),
   line('5.l2',[['fly','sao',[C+.34,1.57,-.55],[C+1,2],.68],pose('com','gasp',C)]),
   line('5.l3',[pose('lichnho','pointAt',C),['light','dusk',1950]]),
   line('5.l4',[...popup('catgio',.86),...setShip([C,.31,-.36],680),['hide','bongem']],undefined,city),
   line('5.l5',[pose('com','pointAt',C+.4),['fly','sao',[C-.26,1.44,-.77],[C,3],.6]]),
   line('5.l6',[pose('lichnho','cheer',C),...homes.map((x,i)=>shine([C+x,1.12,-1.77]))]),
   line('5.l7',[['turn','catgio',[0,0,180],670],['call','home']],shot(C,1.03,-.67,4.62)),
   line('5.l8',[...land,['call','sizeCrew',.36,1],put('denmam',[A+1.57,1.28,-.65]),['turn','denmam',[0,0,21],470],['glow','denmam',.38,400,0,'#ff9045'],shine([A,.93,-.65])],exitShot),
   line('5.l9',[...popup('sohon',1.19),pose('com','holdShow',A)],shot(A-.31,.86,-.61,4.24,-3,5)),
   line('5.l10',[...popup('trangbay',1.36),shine([A-.62,1.22,-.34]),put('trangbay',[A+3.4,2.04,-1.36],2600,[0,12,21],.54),pose('com','wave',A+1)],exitShot),
   {text:'Mấy câu hỏi nhỏ nào!',do:[],interactive:{type:'quiz'},focus:exitShot},
   {goc:'ket',do:[pose('com','cheer',A),pose('minh','wave',A)],focus:exitShot}
  ]}
 ]
}
