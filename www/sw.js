/* Word Road offline cache — Techno Logic */
const V="wordroad-v4";
const FILES=["./","./index.html","./manifest.webmanifest","./icons/icon-180.png","./icons/icon-192.png","./icons/icon-512.png",
 "./fonts/fredoka-latin-500-normal.woff2","./fonts/fredoka-latin-600-normal.woff2","./fonts/fredoka-latin-700-normal.woff2",
 "./fonts/cairo-arabic-600-normal.woff2","./fonts/cairo-arabic-700-normal.woff2","./fonts/cairo-latin-600-normal.woff2","./fonts/cairo-latin-700-normal.woff2"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{if(e.request.method!=="GET")return;
  e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(V).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
