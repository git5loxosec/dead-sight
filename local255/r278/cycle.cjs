const fs=require('fs'),src=fs.readFileSync(process.argv[2]||'dist/game.js','utf8').split('/* section graphics */')[0]
global.location={search:'?map=2'}
eval('function decode(s){return Buffer.from(s,"base64")}\n'+src+`
let seed=278;Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223)>>>0)/4294967296
let total=0
for(let j=0;j<36;j++){
 const n=1+j%3,hz=[24,30,60,90][Math.floor(j/9)],difficulty=Math.floor(j/3)%3
 let g,shots=0,travel=0,turn=0,count=0,still=0
 for(let i=0;i<2777+(j<28);i++){
 if(!g||g.over){g=newMatch(n);g.difficulty=difficulty}
 const prev=g.actors.map(b=>[b.yaw,b.travel]),r=g.round
 tick(g,{},1/hz);total++
 shots+=g.events.filter(e=>e.type==='shot').length;g.events.length=0
 for(const b of g.actors){
 if(!Number.isFinite(b.x+b.z+b.yaw+b.pitch+b.vx+b.vz)||terrain(b.x,b.z,b.up)==null)throw Error('invalid')
 if(b.hp&&r===g.round&&!g.end){
 let d=b.travel-prev[b.id][1]
 travel+=d;count++;if(d<.0001)still++
 turn=Math.max(turn,Math.abs(angle(b.yaw-prev[b.id][0]))*hz)
 }
 }
 }
 console.log(JSON.stringify({n,hz,difficulty,shots,travel,turn,count,still}))
}
if(total!==100000)throw Error(total)
`)
