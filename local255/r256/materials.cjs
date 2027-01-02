const fs=require('fs'),cp=require('child_process'),read=p=>fs.readFileSync(p,'utf8')
function pack(id){
 return ['','_nor_gl','_Rough'].map((k,i)=>{
 const bytes=cp.execFileSync('convert',['scans/'+id+k+'.jpg','-resize',i?'512x512':'1024x1024','-strip','-quality',i===1?'92':'83','webp:-'])
 return 'tex("data:image/webp;base64,'+bytes.toString('base64')+'")'
 }).join(',')
}
const library=`// CC0 · https://polyhaven.com/a/damaged_plaster · Amal Kumar
// https://polyhaven.com/a/old_wooden_floor_02 · Charlotte Baglioni, Jenelle van Heerden
const scans256={floor:[${pack('old_wooden_floor_02')}],render:[${pack('damaged_plaster')}]}
for(const [,n,r] of Object.values(scans256))n.colorSpace=r.colorSpace=T.NoColorSpace
`
for(let path of ['dist/game.js','DEAD-SIGHT-0.5.html','dist/index.html']){
 let s=read(path).replace('game-revision" content="255','game-revision" content="256')
 function replace(a,b){if(!s.includes(a))throw Error(a);s=s.replace(a,()=>b)}
 if(!path.includes('index.html')){
 replace('function buildHouse(root){',library+'function buildHouse(root){')
 replace('let kind=/roof|gutter/',"let kind=/^(ground|upper)_floor/.test(name)?'floor':/^(front_wall|back_wall|left_gable_wall|right_gable_wall)/.test(name)?'render':/roof|gutter/")
 replace("g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));(batches",`
if(scans256[kind]){
 // The house transform stretches both horizontal axes by 1.5.
 for(let i=0;i<pts.count;i++){
 const x=pts.getX(i)*1.5,z=pts.getZ(i)*1.5,y=pts.getY(i)
 if(kind==='floor'){uv[2*i]=z/2.03;uv[2*i+1]=x/2.03}
 else{uv[2*i]=(Math.abs(n.getX(i))>.6?z:x)/1.85;uv[2*i+1]=(Math.abs(n.getY(i))>.6?z:y)/1.85}
 }
}
g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));(batches`)
 replace('indoor(m,kind)\nfor(let side',`if(scans256[kind]){
 const floor=kind==='floor'
 ;[m.map,m.normalMap,m.roughnessMap]=scans256[kind]
 m.color.set(floor?0xe3d9d0:0xe0dbd5)
 m.normalScale.setScalar(floor?.78:.68)
 m.userData.scan=kind
}
indoor(m,kind)
for(let side`)
 replace("if(kind==='wood')relief255","if(kind==='wood'||kind==='floor')relief255")
 }
 fs.writeFileSync('r256/'+path,s)
}
for(let f of ['vendor.js','load.js','menu.png','house.glb','operator.glb','rifle.glb'])fs.copyFileSync('dist/'+f,'r256/dist/'+f)
