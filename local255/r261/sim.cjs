const s=require('fs').readFileSync('dist/game.js','utf8'),assert=require('assert/strict')
for(const k of [1,2])Function('location','assert',s.slice(0,s.indexOf('/* section graphics */'))+`
function decode(v){return new Uint8Array(Buffer.from(v,'base64'))}
const stack=[nearest(spawn(3)[0])],seen=new Set(stack)
for(let i=0;i<stack.length;i++)for(let q of stack[i].links)if(!seen.has(q)){seen.add(q);stack.push(q)}
console.log('MAP',secondMap,nodes.length,seen.size,spawn(3).map(b=>[b.x,b.z,terrain(b.x,b.z),seen.has(nearest(b))]))
for(let a of spawn(3)){assert(terrain(a.x,a.z)===0&&seen.has(nearest(a)))}
for(let n=1;n<=3;n++){
 let g=newMatch(n)
 for(let i=0;i<60*95&&!g.end;i++){tick(g,[],1/60);for(let a of g.actors)assert(terrain(a.x,a.z,a.up)!=null)}
 console.log(n,g.time,g.score,g.actors.map(a=>[a.x.toFixed(1),a.z.toFixed(1),a.hp]))
}
`)({search:'?map='+k},assert)
