const files={"app.js":"06bc00b29a3d43c86a9cf5a0e2e64039ab03e91028b7089790c22eb500a049e6","game.js":"cfe158302a2e63594395d8c56a424ae16f71231bd5aaf4c6917e3d4034cd3b95","house.glb":"b4a4dfdedd8f0b004708d5dd0979bf38d1e3127bf2a4fe491b2f9f4fbea36db4","icon192.png":"98113cc05695043256c0cc671cd9a19f5e77e196c0f64e98880bff9d831cdb4f","icon512.png":"2457f0141b4a193866a30167ad4abdee8586ef97d1e91d532c1bc3a0d871ee35","index.html":"d672fe22b6a27c0fb253d6174b3ea6176d2b1df561c42f7afa1bbe32d179b8c2","load.js":"5f8f547aa12b23f4a09889763aa171ca30577101b162b7f30402cbe738d1e918","manifest.webmanifest":"fb450d11ba1dde53b0f95f9d67ff8b575be0ac32b2cbb1176d5bbe553e1a85f9","menu.png":"82993944a5030cb4d86e230281d8e3f90cb1c5a78c5d8ecb69ae825d510c53b8","operator.glb":"c1ccf8e5e6db210eeb826281a17fab3fe94ee5d60c0106f37357bd044f46c464","rifle.glb":"40a7240dba7dcf5a770db8b15e9bd70e66c13d7191c091e566924c470468ab86","vendor.js":"5e48102d87de0d7edfe18f7e6bfa83e1709fea79b2004624cf938931183e920e"},prefix='dead-sight-residencia01-',version=prefix+'0da047f106c4ae371a2e'
const base=self.registration.scope
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(version)
 // Check the entire release before switching. An incomplete CDN rollout stays inactive.
 for(const [name,digest] of Object.entries(files)){
  const url=new URL(name,base).href
  const response=await fetch(url+'?ds='+digest.slice(0,12),{cache:'no-store'})
  if(!response.ok)throw Error(name)
  const hash=await crypto.subtle.digest('SHA-256',await response.clone().arrayBuffer())
  if(Array.from(new Uint8Array(hash),b=>b.toString(16).padStart(2,'0')).join('')!==digest)throw Error(name)
  await cache.put(url,response)
 }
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
