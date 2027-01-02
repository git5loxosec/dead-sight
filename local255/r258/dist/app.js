(()=>{
 const by=id=>document.getElementById(id),install=by('dsInstall'),full=by('dsFull'),tip=by('dsStatus')
 const standalone=()=>navigator.standalone||matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches
 let promptEvent=null
 function sync(){
   install.hidden=!!standalone()
   full.hidden=!(document.fullscreenEnabled||document.webkitFullscreenEnabled)||(!document.fullscreenElement&&standalone())
   full.textContent=document.fullscreenElement?'Salir de pantalla completa':'Pantalla completa'
 }
 sync()
 document.addEventListener('fullscreenchange',sync)
 window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();promptEvent=e;sync()})
 window.addEventListener('appinstalled',()=>{install.hidden=true;tip.textContent='Aplicación instalada'})
 install.onclick=async()=>{
   if(!promptEvent){
     tip.textContent=/iPhone|iPad/.test(navigator.userAgent)?'Safari → Compartir → Añadir a pantalla de inicio':'Menú del navegador → Añadir a pantalla de inicio → Instalar'
     return
   }
   const e=promptEvent;promptEvent=null
   try{await e.prompt();await e.userChoice}catch{tip.textContent='Usa la opción Instalar del navegador.'}
 }
 full.onclick=async()=>{
   try{
     if(document.fullscreenElement)await document.exitFullscreen()
     else{const root=document.documentElement;await(root.requestFullscreen||root.webkitRequestFullscreen).call(root)}
   }catch{tip.textContent='Prueba el modo de pantalla completa desde la app instalada.'}
 }
 if(!('serviceWorker' in navigator)||!window.isSecureContext||location.protocol==='file:')return
 let controlled=!!navigator.serviceWorker.controller
 let pending=false,refreshing=false
 function apply(){
   if((typeof active!=='undefined'&&active)||!pending||refreshing||document.hidden||!by('exit').hidden||getComputedStyle(by('menu')).display==='none')return
   refreshing=true;location.reload()
 }
 new MutationObserver(apply).observe(by('exit'),{attributes:true,attributeFilter:['hidden']})
 navigator.serviceWorker.addEventListener('controllerchange',()=>{
   if(!controlled){controlled=true;return} pending=true
   apply()
 })
 navigator.serviceWorker.register('./sw.js',{scope:'./',updateViaCache:'none'}).then(reg=>{
   const check=()=>{if(!document.hidden){apply();reg.update().catch(()=>{})}}
   document.addEventListener('visibilitychange',check)
   window.addEventListener('online',check)
   setInterval(check,900000)
 }).catch(()=>{tip.textContent='Sin caché local. Comprueba la conexión y vuelve a abrir el juego.'})
})()
