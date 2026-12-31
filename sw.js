// Internet primeiro; sem internet (ou lenta demais), a última cópia salva no aparelho.
const COPIA='cartoes-v5';
const BASE=['./','index.html','cartoes.json','resumos.json','manifest.webmanifest','icone-180.png','icone-192.png','icone-512.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(COPIA).then(c=>c.addAll(BASE.map(u=>new Request(u,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('cartoes-')&&k!=COPIA).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!='GET'||u.origin!=location.origin)return;
  e.respondWith((async()=>{
    const c=await caches.open(COPIA);
    const rede=fetch(new Request(u.href,{cache:'no-cache'})).then(async r=>{if(r.ok)await c.put(u.href,r.clone());return r});
    rede.catch(()=>{});
    try{
      const r=await Promise.race([rede,new Promise((_,x)=>setTimeout(x,5000,'lenta'))]);
      if(r.ok)return r;throw r.status;
    }catch{
      const s=await c.match(u.href,{ignoreSearch:true})||(e.request.mode=='navigate'&&await c.match('index.html'));
      if(!s)return rede;
      const h=new Headers(s.headers);h.set('x-copia-salva','1');
      return new Response(await s.blob(),{status:200,headers:h});
    }
  })());
});
