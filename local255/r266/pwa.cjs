const fs=require('fs'),hash=data=>require('crypto').createHash('sha256').update(data).digest('hex')
const d='dist/',read=k=>fs.readFileSync(d+k,'utf8')
let s=read('index.html')
if(!s.includes('dsInstall')){
 s=s.replace('<style>','<meta name="theme-color" content="#101517"><meta name="apple-mobile-web-app-capable" content="yes"><link rel="apple-touch-icon" href="icon192.png"><link rel="manifest" href="manifest.webmanifest"><style>#actions{flex-wrap:wrap}#actions button[hidden]{display:none!important}#actions button{min-width:75px}#dsStatus{font-size:12px;max-width:320px;line-height:1.4}</style><style>')
 s=s.replace('<div id=tips>','<div id=tips>').replace('</div><div id=tips>','<button id=dsInstall hidden>Instalar</button><button id=dsFull hidden>Pantalla completa</button></div><div id=dsStatus role=status></div><div id=tips>')
 s=s.replace('<script src="vendor.js">','<script src="app.js"></script><script src="vendor.js">')
}
if(!s.includes('id=dsInstall')||!s.includes('manifest.webmanifest'))throw Error('menu')
s=s.replace(/<div class=credit>(Rev\. \d+ · )?/, '<div class=credit>Rev. '+s.match(/game-revision" content="(\d+)"/)[1]+' · ')
fs.writeFileSync(d+'index.html',s)
let files={}
for(const k of fs.readdirSync(d).sort())if(k!=='sw.js')files[k]=hash(fs.readFileSync(d+k))
const tpl=fs.readFileSync('worker.template','utf8')
fs.writeFileSync(d+'sw.js',tpl.replace('__FILES__',JSON.stringify(files)).replace('__VERSION__',hash(tpl+JSON.stringify(files)).slice(0,20)))
