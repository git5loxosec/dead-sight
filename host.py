from pathlib import Path
import base64,re,shutil
d=Path('dead-sight/dist')
s=Path('candidate.html').read_text()
html=s.split('<script type="text/plain"')[0]
vendor,game=s.split('</script>\n<script>',1)[1].split('</script><script>')
game=game.split('</script></html>')[0]
for v,name in zip([x for x in re.findall('[a-zA-Z0-9+/]+={0,2}',game) if len(x)>1000000],['room','operator','rifle','house']):
 b=base64.b64decode(v)
 if b[:4]!=b'glTF':continue
 (d/(name+'.glb')).write_bytes(b)
 game=game.replace(v,name+'.glb')
assert len(list(d.glob('*.glb')))==3
game=game.replace('function readGLB(data){return new Promise((ok,fail)=>new GLTFLoader().parse(decode(data).buffer,',"""async function readGLB(data){
 const response=await fetch(data)
 if(!response.ok)throw Error(data)
 const binary=await response.arrayBuffer()
 return new Promise((ok,fail)=>new GLTFLoader().parse(binary,""")
(d/'vendor.js').write_text(vendor)
(d/'game.js').write_text(game.replace('ENTRAR →','ENTRAR'))
html=re.sub('<p>Para alojar una sala.*?</p>','',html.replace('Controles y red local','Controles')).replace('</style>','#lan,#command{display:none!important}body.still{min-height:100vh;background:#0b1218 url(menu.png) 67% center/cover no-repeat}body.still #actions,body.still #modes{display:none}body.still #start{margin-top:22px}</style>')
(d/'index.html').write_text(html+'''<script src="vendor.js"></script><script src="load.js"></script></html>''')
(d/'load.js').write_text("""const canvasDS=document.createElement('canvas')
if(canvasDS.getContext('webgl2')){
 const script=document.createElement('script')
 script.src='game.js';document.body.append(script)
}else{
 document.body.classList.add('still')
 document.querySelector('#desc').textContent='Necesitas WebGL 2. Abre la prueba en Chrome o Edge con aceleración gráfica.'
 const button=document.querySelector('#start')
 button.textContent='REINTENTAR';button.disabled=false;button.onclick=()=>location.reload()
}""")
shutil.copyfile("menu2.png",d/'menu.png')
for f in ['bake.py','build.py','passes.csv','host.py','test.py']:shutil.copyfile(f,d.parent/f)
