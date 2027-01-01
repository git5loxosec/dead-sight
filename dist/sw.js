const files={"app.js":"06bc00b29a3d43c86a9cf5a0e2e64039ab03e91028b7089790c22eb500a049e6","basis_transcoder.js":"48a0ef319a28bf0224ee88ded34f74eaf97c175bba9eb18b47fb9720510ad6c4","basis_transcoder.wasm":"79ae97d781e10a566659c689b7bb1de91726453f55f9f5e3bcc07a4e3904070f","cover-268.jpg":"86c33df65e22548327f1e568f8c408ca8566020a83bb9c33a92d7f589bbc18fd","game.js":"294a08e2bccdccc65295c634d7d27a0889f71470e3628a7a0cb8c6292ab0c692","house.glb":"b4a4dfdedd8f0b004708d5dd0979bf38d1e3127bf2a4fe491b2f9f4fbea36db4","icon192.png":"98113cc05695043256c0cc671cd9a19f5e77e196c0f64e98880bff9d831cdb4f","icon512.png":"2457f0141b4a193866a30167ad4abdee8586ef97d1e91d532c1bc3a0d871ee35","index.html":"e7d33b3d7a00658056fc2cead61b97746db1ea6c305bc724d70627acc0806897","ktx.js":"2797c8c42af99bbe16ad8a68475a8e8104b6bfc20050975947ffafa6d50261a1","load.js":"003904ea09dc6e096c0c0bde3c8dfa0f98982f8996a16c9be33237b1a847c364","manifest.webmanifest":"c879b79adf51b8012f52dab72dab4daa9107501759a0e6848d554f9ada1adc9e","menu.png":"82993944a5030cb4d86e230281d8e3f90cb1c5a78c5d8ecb69ae825d510c53b8","operator.glb":"c1ccf8e5e6db210eeb826281a17fab3fe94ee5d60c0106f37357bd044f46c464","residencia02.ds":"2175ce181df0ab9d21c57b7416337fbc113d3a62a62bdd97855471471aad652d","rifle.glb":"40a7240dba7dcf5a770db8b15e9bd70e66c13d7191c091e566924c470468ab86","vendor.js":"5e48102d87de0d7edfe18f7e6bfa83e1709fea79b2004624cf938931183e920e"},prefix='dead-sight-residencia01-',version=prefix+'8c0c8ed85993e8333ba2'
const base=self.registration.scope
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(version)
 // Reuse assets only after checking the bytes against this release.
 const previous=(await caches.keys()).filter(k=>k.startsWith(prefix)&&k!==version)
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
 for(const k of await caches.keys())if(k.startsWith(prefix)&&k!==version)await caches.delete(k)
})()))
self.addEventListener('fetch',e=>{
 const u=new URL(e.request.url)
 if(e.request.method!=='GET'||!u.href.startsWith(base))return
 const name=u.pathname.slice(new URL(base).pathname.length)||'index.html'
 if(!Object.hasOwn(files,name))return
 e.respondWith(caches.open(version).then(c=>c.match(new URL(name,base).href)).then(hit=>hit||fetch(e.request)))
})
