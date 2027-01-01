sub('let cap=touch?1120:1920', '''// Optional, coarse browser hints. Never sent or persisted.
const small277=(navigator.deviceMemory>0&&navigator.deviceMemory<=2)||
 (touch&&navigator.hardwareConcurrency>0&&navigator.hardwareConcurrency<=4)
let cap=small277?640:touch?1120:1920''')
sub('sun.shadow.mapSize.set(touch?1536:2048,touch?1536:2048)','const shadowSize277=small277?768:touch?1536:2048;sun.shadow.mapSize.set(shadowSize277,shadowSize277)')
sub('map.anisotropy=i<8?4:2','map.anisotropy=small277?1:i<8?4:2')
sub('Math.min(8,R.capabilities.getMaxAnisotropy())','Math.min(small277?2:8,R.capabilities.getMaxAnisotropy())')
sub('range>14?1/20:range>7?1/32:1/90','adaptiveLow&&range>7?1/18:range>14?1/20:range>7?1/32:1/90')
s=s[:s.index('function qualityMode(){')]+'''
function qualityMode(){
 slowIntervals=fastIntervals=0
 fineRaster=cfg.quality===2
 adaptiveLow=!fineRaster&&(small277||cfg.quality===3)
 cap=fineRaster?(touch?2280:2840):adaptiveLow?640:cfg.quality===1?960:touch?1200:1920
 motes.visible=!adaptiveLow&&cfg.quality!==1
 resize();dirty=true
}
'''+s[s.index('function clearInput()'):]
s=s[:s.index('function adjustQuality(fps)')]+'''
function adjustQuality(fps){
 if(cfg.quality===2)return
 const old=cap,auto=cfg.quality===0
 const ceiling=cfg.quality===3?640:cfg.quality===1?960:small277?960:touch?1690:2220
 slowIntervals=fps<27?slowIntervals+1:0
 fastIntervals=fps>=(cap<840?39:53)?fastIntervals+1:0
 // Avoid reacting to a single stall. Recover slowly after sustained headroom.
 if(slowIntervals>=2){
  cap=Math.max(480,Math.floor(cap*(fps<18?.68:.86)/16)*16)
  if(cap<=840||fps<20)adaptiveLow=true
  slowIntervals=0
 }else if(fastIntervals>=6){
  if(auto&&adaptiveLow&&!small277&&cap>=960)adaptiveLow=false
  else cap=Math.min(ceiling,cap+64)
  fastIntervals=0
 }
 motes.visible=auto&&!adaptiveLow
 if(old!==cap)resize()
}
'''+s[s.index('function loop(t){'):]
sub('if(++frame>=30&&t-elapsed>660)','if(++frame>=8&&t-elapsed>900)')
sub('if(!cfg.quality)adjustQuality(fps)','if(active)adjustQuality(fps)')
sub("else{elapsed=t;frame=0}","else{elapsed=t;frame=0;slowIntervals=fastIntervals=0}")
sub("$('settings').onclick=()=>$('panel').hidden=false", """$('settings').onclick=()=>{
 $('qualityHint').textContent=small277?'Se recomienda Ligera. Automática ya inicia con menor consumo.':
 'Automática y Fluida ajustan la resolución según los FPS. Si hay tirones, prueba Ligera.'
 $('panel').hidden=false
}""")
