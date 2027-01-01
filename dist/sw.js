const files={"app.js":"06bc00b29a3d43c86a9cf5a0e2e64039ab03e91028b7089790c22eb500a049e6","basis_transcoder.js":"48a0ef319a28bf0224ee88ded34f74eaf97c175bba9eb18b47fb9720510ad6c4","basis_transcoder.wasm":"79ae97d781e10a566659c689b7bb1de91726453f55f9f5e3bcc07a4e3904070f","cover-268.jpg":"86c33df65e22548327f1e568f8c408ca8566020a83bb9c33a92d7f589bbc18fd","game.js":"0c0b15c684f5eea4e10764cea73718b5125757718b49a79610e0f807bc01d3c7","icon192.png":"98113cc05695043256c0cc671cd9a19f5e77e196c0f64e98880bff9d831cdb4f","icon512.png":"2457f0141b4a193866a30167ad4abdee8586ef97d1e91d532c1bc3a0d871ee35","index.html":"be40faef7a45ee15194218c5acebc6b59ab652e8ee7248500b07450677de26c0","ktx.js":"2797c8c42af99bbe16ad8a68475a8e8104b6bfc20050975947ffafa6d50261a1","load.js":"73e97a48b8c6d20d7a313a9093a7b455c214b1045bc4edf0328fd2f4fc09d2ac","manifest.webmanifest":"b3aeabb4f03184e0e9f19d10badc0020c295f1b4bff90add6b7e17e946ed6739","menu.png":"82993944a5030cb4d86e230281d8e3f90cb1c5a78c5d8ecb69ae825d510c53b8","operator.glb":"c1ccf8e5e6db210eeb826281a17fab3fe94ee5d60c0106f37357bd044f46c464","residencia02.ds":"5eaeb55287e063becf219276495ae9e9d8d8f9a70912ddbe8f132760e0929e94","rifle.glb":"40a7240dba7dcf5a770db8b15e9bd70e66c13d7191c091e566924c470468ab86","vendor.js":"5e48102d87de0d7edfe18f7e6bfa83e1709fea79b2004624cf938931183e920e"},prefix='dead-sight-game-',version=prefix+'2e0aa5231bca553306cb'
const base=self.registration.scope
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(version)
 // Reuse assets only after checking the bytes against this release.
 const previous=(await caches.keys()).filter(k=>(k.startsWith(prefix)||k.startsWith('dead-sight-residencia01-'))&&k!==version)
 const old=previous.length?await caches.open(previous[previous.length-1]):null
 async function matches(r,digest){
  if(!r||!r.ok)return false
  const hash=await crypto.subtle.digest('SHA-256',await r.clone().arrayBuffer())
  return Array.from(new Uint8Array(hash),b=>b.toString(16).padStart(2,'0')).join('')===digest
 }
 try{
  for(const [name,digest] of Object.entries(files)){
   const url=new URL(name,base).href
   let response=old&&await old.match(url)
   if(!await matches(response,digest)){
    response=await fetch(url+'?ds='+digest.slice(0,12),{cache:'no-store'})
    if(!await matches(response,digest))throw Error(name)
   }
   await cache.put(url,response)
  }
 }catch(error){await caches.delete(version);throw error}
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 await self.clients.claim()
 for(const k of await caches.keys())if((k.startsWith(prefix)||k.startsWith('dead-sight-residencia01-'))&&k!==version)await caches.delete(k)
})()))
self.addEventListener('fetch',e=>{
 const u=new URL(e.request.url)
 if(e.request.method!=='GET'||!u.href.startsWith(base))return
 const name=u.pathname.slice(new URL(base).pathname.length)||'index.html'
 if(!Object.hasOwn(files,name))return
 e.respondWith(caches.open(version).then(c=>c.match(new URL(name,base).href)).then(hit=>hit||fetch(e.request)))
})
