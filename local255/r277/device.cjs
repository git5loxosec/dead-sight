const s=require('fs').readFileSync('dist/game.js','utf8'),assert=require('assert')
const code=s.slice(s.indexOf('const small277'),s.indexOf('function resize()'))+s.slice(s.indexOf('function qualityMode()'),s.indexOf('function clearInput()'))+s.slice(s.indexOf('let slowIntervals='),s.indexOf('function loop(t)'))
for(const navigator of [{deviceMemory:2,hardwareConcurrency:8},{deviceMemory:8,hardwareConcurrency:8},{},{hardwareConcurrency:4}]){
const touch=true,motes={},cfg={},resize=()=>{};let dirty
eval(code+`
 for(const quality of [0,1,2,3]){
  cfg.quality=quality;qualityMode()
  const start=cap
  adjustQuality(12);assert.equal(cap,start)
  for(let i=0;i<10;i++)adjustQuality(12)
  assert.equal(cap,quality===2?2280:480)
  const min=cap
  for(let i=0;i<150;i++)adjustQuality(60)
  assert.equal(cap,[small277?960:1690,960,2280,640][quality])
  if(!quality&&!small277)assert(!adaptiveLow)
  console.log(navigator,quality,start,min,cap)
 }`)
}
