// نبتة: offline cache
const V='nabta-v76';
try{importScripts('ga/index.js')}catch(_){self.GA=[]}
const CORE=['game.html','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','products.js','phaser.min.js','fonts/nabta-digits.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE).then(()=>c.addAll(self.GA||[]).catch(()=>{}))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  if(/\.(mp4|webm)$/.test(u.pathname))return; // videos stream straight from the network (range requests)
  if(u.pathname.includes('/voice/')||/\.(mp3|m4a|wav|ogg)$/i.test(u.pathname))return; // voice always from the network: same filenames, new audio
  if(u.origin===location.origin&&(r.mode==='navigate'||/\.(html|js|webmanifest)$/.test(u.pathname))){
    e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(V).then(c=>c.put(r,cp));return res}).catch(()=>caches.match(r).then(m=>m||caches.match('game.html'))));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})))});
