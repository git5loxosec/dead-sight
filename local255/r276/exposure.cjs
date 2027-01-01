const fs=require('node:fs'),assert=require('node:assert/strict'),zlib=require('node:zlib')
const src=fs.readFileSync('dist/game.js','utf8')
const raw=zlib.gunzipSync(fs.readFileSync('dist/residencia02.ds').subarray(4))
const base=raw.readUInt32LE()+4, [start,len]=JSON.parse(raw.subarray(4,base))[3]
const field02=raw.subarray(base+start,base+start+len)
const calibration270=JSON.parse(src.match(/const calibration270=secondMap\?(\[[^\]]+\])/)[1])
const clamp=(x,a,b)=>Math.min(b,Math.max(x,a))
function smooth(t){t=clamp(t,0,1);return t*t*(3-2*t)}
eval(src.slice(src.indexOf('function meter275'),src.indexOf('async function load02'))+`
const traces=[]
for(const hz of [30,60,90,120]){
 let e=1.12, worst=0, series=[]
 for(let j=1;j<=hz*6;j++){
  const t=j/hz,rot=Math.sin(t*2.2)*1.4
  const r=t>2&&t<=3.4?.45:0
  const target=meter275(.1,10.4-t*1.45,Math.sin(rot),-Math.cos(rot),r)
  const next=adapt275(e,target,1/hz)
  assert(Number.isFinite(next)&&next>=Math.min(e,target)-1e-10&&next<=Math.max(e,target)+1e-10)
  worst=Math.max(worst,Math.abs(next/e-1))
  e=next
  if(j%(hz/30)===0)series.push(e)
 }
 traces.push(series)
 console.log(hz,'peak change percent',worst*100,'min max',Math.min(...series),Math.max(...series))
}
for(const trace of traces.slice(0,3)){
 const delta=Math.max(...trace.map((v,i)=>Math.abs(v/traces[3][i]-1)))
 console.log('maximum deviation from 120 Hz percent',100*delta)
 assert(delta<.035)
}
`)
