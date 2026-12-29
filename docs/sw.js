const name='pl16-'+self.registration.scope
self.addEventListener('install',e=>e.waitUntil(caches.open(name).then(c=>c.addAll(['./','index.html','data.json','manifest.json','icon.svg','icon-192.png','icon-512.png'])).then(()=>self.skipWaiting())))
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()))
self.addEventListener('fetch',e=>{
 if(e.request.method==='GET'&&e.request.url.startsWith(self.registration.scope))e.respondWith((async()=>{
 const c=await caches.open(name)
 try{const r=await fetch(e.request);if(r.ok){await c.put(e.request,r.clone());return r}return await c.match(e.request)||r}
 catch{return await c.match(e.request)||Response.error()}
 })())
})
