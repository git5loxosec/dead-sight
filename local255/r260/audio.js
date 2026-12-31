// Short, reusable, non-musical contact samples with a heel and delayed toe.
let bank259=null,air259=null,echo259=null,decay259=0
function contacts259(){
 let seed=6821
 const white=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/2147483648-1)
 bank259=Array.from({length:6},(_,k)=>{
  const rate=24000,n=6480,b=ac.createBuffer(1,n,rate),out=b.getChannelData(0)
  const wood=k<3,w=wood?116+k*8:72+k*3
  let low=0,grit=0
  for(let i=0;i<n;i++){
   const t=i/rate,x=i/n,s=white()
   low+=.15*(s-low)
   grit=white()>.989?white():grit*.91
   const heel=Math.sin(6.283*w*t+.67*(1-Math.exp(-t*97)))*sample259(x,4)
   const toe=low*sample259(x,5),scrape=grit*sample259(x,6)
   // Short board resonance and a delayed grit impact, generated once per sample.
   const resonance=wood?.085*Math.sin(6.283*1.54*w*t)*sample259(x,4):i>920?.12*out[i-920]:0
   out[i]=resonance+.46*heel+toe*1.2+scrape*(wood?.19:.71)+(wood?.17*Math.sin(t*w*11.48)*sample259(x,5):0)
  }
  return b
 })
 const tap=ac.createDelay(.2),dull=ac.createBiquadFilter(),send=ac.createGain()
 tap.delayTime.value=.063;dull.frequency.value=1840;send.gain.value=.12
 tap.connect(dull).connect(send).connect(master);echo259={tap,send}
 air259=sound(1050,0,.006,-.36)
}
function step259(a,right){
 if(!ac||ac.state!=='running'||!bank259)return
 const wood=a.up||Math.abs(a.z)>4.6&&Math.abs(a.x)<6.75
 const foot=ac.createBufferSource(),v=ac.createGain(),pan=ac.createStereoPanner()
 foot.buffer=bank259[(wood?0:3)+Math.floor(Math.random()*3)]
 foot.playbackRate.value=(right?.965:.935)+Math.random()*.086+(a.sprint?.09:0)
 v.gain.value=(a.slow?.09:a.sprint?.32:.21)*(1-.38*a.duck)
 pan.pan.value=right?.13:-.13
 foot.connect(v).connect(pan).connect(master)
 if(wood)pan.connect(echo259.tap)
 foot.start()
}
