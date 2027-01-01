from read import *
h=(old/'index.html').read_text()
url='https://git5loxosec.github.io/dead-sight/'
alt='DEAD SIGHT · Un operador táctico en el interior de una residencia a contraluz'
desc='Entra en dos residencias en penumbra. FPS táctico con cámara corporal para móvil y PC.'
meta={'og:title':'DEAD SIGHT','og:description':desc,'og:type':'website','og:url':url,'og:site_name':'DEAD SIGHT','og:image':url+'cover-268.jpg','og:image:secure_url':url+'cover-268.jpg','og:image:type':'image/jpeg','og:image:width':'1200','og:image:height':'630','og:image:alt':alt,'twitter:card':'summary_large_image','twitter:image':url+'cover-268.jpg','twitter:title':'DEAD SIGHT','twitter:description':desc,'twitter:image:alt':alt,'description':desc}
tags=''.join('<meta '+('property' if k.startswith('og:') else 'name')+'="'+k+'" content="'+v+'">\n' for k,v in meta.items())
h=h.replace('</title>','</title>'+tags).replace('content="267"','content="268"').replace('?v=267','?v=268')
h=h.replace('<script src="vendor.js">','''<style>
#keyart268{position:fixed;inset:0;background:#080b0c;z-index:99999;display:grid;place-items:center;pointer-events:none}
#keyart268 img{width:100%;height:100%;position:absolute;object-fit:contain}
#keyart268 span{position:absolute;bottom:6%;letter-spacing:.25em;font:600 11px system-ui;color:#efeee9;text-shadow:0 1px 4px black}
</style><div id="keyart268"><img src="cover-268.jpg" fetchpriority="high" alt="DEAD SIGHT"><span role="status">CARGANDO…</span></div>
<script>(()=>{const panel=document.getElementById('keyart268'),start=document.getElementById('start')
const done=()=>{observer.disconnect();panel.remove()}
const observer=new MutationObserver(()=>{if(!start.disabled||/Error|REINTENTAR/i.test(start.textContent))done()})
observer.observe(start,{attributes:true,childList:true,subtree:true})
setTimeout(done,8000)})()</script><script src="vendor.js">''')
assert 'id="keyart268"' in h
(dst/'index.html').write_text(h)
(dst/'load.js').write_text((old/'load.js').read_text().replace('?v=267','?v=268'))
