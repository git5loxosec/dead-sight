const fs=require('fs'),src=fs.readFileSync('dist/game.js','utf8').split('/* section graphics */')[0]
global.location={search:'?map=2'}
eval('function decode(s){return Buffer.from(s,"base64")}\n'+src+`
let seen=new Set([nodes[0]]);for(let a of seen)for(let n of a.links)seen.add(n)
if(seen.size!==nodes.length)throw Error('islands');console.log(nodes.length,seen.size)
for(let [x,z] of patrol02.flat().concat(bases02.flat()))if(terrain(x,z)==null||!seen.has(nearest({x,z,y:0,up:false})))throw Error('blocked '+x+' '+z)
for(let lane of patrol02)for(let reverse of [false,true]){
 let path=reverse?lane.slice().reverse():lane,b=spawn(3)[2*patrol02.indexOf(lane)+Number(reverse)]
 for(let [x,z] of path){
 let t={x,z,y:0,up:false},n=0
 while(dist(b,t)>.1&&n++<240){let r=route(b,t),d=dist(r,b);if(!d)break;let k=Math.min(1,.18/d);move(b,(r.x-b.x)*k,(r.z-b.z)*k)}
 if(dist(b,t)>.1){throw Error('stuck');break}
 }}
`)
for(let map of [1,2]){
 location.search='?map='+map
 eval('function decode(s){return Buffer.from(s,"base64")}\n'+src+`
 let seed=265;Math.random=()=>((seed=Math.imul(1664525,seed)+1013904223)>>>0)/4294967296
 for(let n=1;n<=3;n++){
 let g=newMatch(n)
 for(let i=0;i<1200&&!g.over;i++){
 tick(g,{},1/30)
 for(let a of g.actors)if(!isFinite(a.x+a.z+a.y)||terrain(a.x,a.z,a.up)==null)throw Error('invalid position')
 }
 console.log('map',map,'players',2*n,'round',g.round,'score',g.score)
 }`)
}
