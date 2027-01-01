// SPDX-License-Identifier: GPL-3.0-only
// Copyright (c) 2026 Nu0TXer · https://github.com/Nu0TXer/stjz
// Each Pages project gets its own cache. Cache only the local viewer document.
const prefix='ssj-'+self.registration.scope+'-'
const key=prefix+'4a5c56e1b996a5'
const page=new URL('index.html',self.registration.scope).href
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(key)
 await cache.add(new Request(page,{cache:'default'}))
 await self.skipWaiting()
})()))
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 const names=await caches.keys()
 await Promise.all(names.filter(n=>n.startsWith(prefix)&&n!==key).map(n=>caches.delete(n)))
 await self.clients.claim()
})()))
self.addEventListener('fetch',event=>{
 const req=event.request
 const url=new URL(req.url)
 url.hash='';url.search=''
 if(req.mode!=='navigate'||![page,self.registration.scope].includes(url.href))return
 event.respondWith((async()=>{
  try{const r=await fetch(req);if(r.ok)return r}catch{}
  return await (await caches.open(key)).match(page)||Response.error()
 })())
})
