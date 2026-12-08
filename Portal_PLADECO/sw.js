// ══════════════════════════════════════════════════════
// PLADECO Rengo 2025-2035 · Service Worker v70.00
// Estrategia: network-first HTML · stale-while-revalidate assets · imágenes precache-first→cache-first · tiles cache-first
// v70.00: v45.392 - [reorg-fusiones + reorg-menu] Reorganización completa: (1) cuarto lote de vistas con pestañas: Población de Rengo (censo, antes-despues, proyeccion-poblacion), Economía y posición regional (ficha-comunal, comparador), Brechas entre localidades (analisis-estrategico-censo, desigualdad, territorial-adv), Tu barrio o localidad (mapa, territorio, comparador-uv, territorios-prioritarios, calculadora-uv, cuadernillo), Voz vecinal (voz, suenos, sociedad-civil, etnografia), Diagnóstico institucional (diagnostico-institucional, voz-institucional) y El plan en una mirada (resumen, viz). (2) Concejo Municipal suma «Después de aprobar», con la hoja de ruta (de cronograma-gantt) y el protocolo de actualización (de institucional) trasladados sin cambios. (3) Metas y seguimiento enlaza al Plan Operativo Anual y a los compromisos. (4) Menú de 9 capítulos por tipo de información (El PLADECO, Rengo en datos, Tu territorio, Lo que dijo la comunidad, El plan, Cómo se cumple, Concejo Municipal, Participa, Consulta y descargas), en las mismas 4 partes; barra superior, portada, molde y asistente actualizados. 75 → 34 vistas; las 75 direcciones antiguas siguen funcionando. Corrige «1 secciones».
// v69.99: v45.391 - [reorg-fusiones] Reorganización, tercer lote (uniones medias, grupos A, E y F): Con qué recursos cuenta Rengo (situacion-financiera, cuenta-publica, financiamiento, inversion-subdere, inversion-bip-sni; aviso de que cada pestaña usa su propia base de medición), Concejo Municipal (validacion-concejo, faq-concejo, compromisos), Red de actores (sna-gobernanza, sna; rotulada como dos redes distintas), Cómo se hizo el plan (cronograma-gantt, comisiones, equipo), Indicadores de Rengo (dashboard, datos-vivo, graficos), Metas y seguimiento (semaforo, metas-trayectoria), Gestión del plan (gestion, visualizaciones-avanzadas), Trazabilidad y coherencia y Región y ODS (erd, ods-sec). La anfitriona puede ubicarse en el lugar de cualquiera de sus vistas (Recursos queda en el capítulo de seguimiento). Sin cambios de contenido ni cifras. 64 → 49 vistas.
// v69.98: v45.390 - [reorg-discrepancias + reorg-fusiones] Reorganización: (1) se registran en window.discrepanciasDatos 79 cifras que no coinciden entre vistas o dentro de una vista, detectadas por la revisión de los grupos A–F, todas «por validar» y sin cambiar ninguna cifra (aparecen en la tabla de datos pendientes de Metodología). (2) Segundo lote de vistas con pestañas, sin cifras en conflicto: Qué es el PLADECO (contexto, mvv), Por qué este plan (argumentario, comparador-instrumentos), FODA y escenarios (foda, prospectiva), Tránsito y movilidad (seguridad-vial, movilidad-vial) y Participa (participa, encuesta, presupuesto-participativo). La vista anfitriona dibuja al abrirse los gráficos de su pestaña activa. 70 → 64 vistas.
// v69.97: v45.389 - [reorg-fusiones] Reorganización, paso 2: vistas con pestañas. Mecanismo común (window.FUSIONES): une vistas del mismo tipo en una vista anfitriona con pestañas sin mover su HTML; cada panel conserva su id, el motor abre el panel del destino (enlaces antiguos #faq, #poa, #dpv-… siguen funcionando) y la dirección queda #anfitriona/clave. Primer grupo, Consulta y descargas: Preguntas frecuentes y glosario (faq, glosario), Documentos y datos abiertos (documentos, datos-abiertos), Anexos técnicos (metodologia, poa) y Acerca del portal (institucional, educacion, visitas). 75 → 70 vistas. Sin cambios de contenido ni cifras; ?vista=completa no cambia.
// v69.96: v45.388 - [visual-pestanas] Propuesta E2: una sola forma de pestañas en los 10 grupos del portal (12 conjuntos). Escritorio: 44 px, activa unida al contenido, contador «N de M» y flechas cuando no caben, con desvanecido en el borde. Teclado ← → Inicio Fin; las pestañas <div> de Gráficos ahora son enfocables. Celular: selector con el nombre completo y botones Anterior/Siguiente. role=tab y aria-selected sincronizados. Emoji 🗺 → ícono mapa. Sin cambios de nombres ni contenido.
// (Historial completo de versiones: ver CHANGELOG.md en la raiz de Portal_PLADECO.
//  Se conservan aqui solo las 5 ultimas entradas: el SW se re-descarga en cada chequeo
//  de actualizacion y el changelog completo pesaba 286KB de los 289KB del archivo.)
// ══════════════════════════════════════════════════════
const CACHE_STATIC='pladeco-static-v70.00';
const RELEASE='v45.392'; // version legible (user-facing), se muestra en el sello del footer
const CACHE_IMG='pladeco-img-v3';
const CACHE_TILES='pladeco-tiles-v2';
const CACHE_RUNTIME='pladeco-runtime-v52';
const MAX_IMG_CACHE=200;
const MAX_TILE_CACHE=500;
const MAX_RUNTIME_CACHE=80;

const OFFLINE_URL='./offline.html';

/* v45.362 · [carga] · PRECARGA SOLO EL ESQUELETO. La lista precacheaba 70 entradas, 13.188.843 bytes, en la primera
   visita: './' e './index.html' eran el mismo documento dos veces (4,1 MB cada uno, 1 MB comprimido), seis JPG cuyo
   WebP es el que se muestra (Entrada-Rengo, collage y las cuatro mvv-*: 1.798.446 bytes), 1.png y 2.png, que solo se
   citan en comentarios (243.516), y fotografías, og-image, sitemap y robots que no hacen falta para abrir el portal.
   Queda el esqueleto: index.html (respaldo sin conexión; la navegación se guarda además en tiempo de ejecución),
   las páginas de redirección capitulo-N, offline y 404, manifest, los datos JSON/GeoJSON que piden las secciones,
   los CSS y JS propios, las panorámicas, los iconos y escudos, los tres logotipos en WebP, las fuentes, Chart.js y
   Leaflet con sus imágenes: 49 entradas, 5.056.150 bytes (4.103.228 de ellos el propio documento), medidos sobre los
   archivos del repositorio; antes 70 entradas y 13.188.843 bytes.
   MENOS CONTENIDO SIN CONEXIÓN: ya no se garantizan sin red, salvo que se hayan visto antes en la misma instalación
   (la caché de imágenes y la de ejecución los guardan al pedirlos), el JPG de la foto de la portada (su WebP sí se
   precarga, ver abajo), el collage de #historia,
   las cuatro fotografías de Misión/Visión/Principios/Proyección, las fotos de Rosario del sistema gráfico,
   qr-encuesta.png, fuente-info.png, los PNG originales de los logotipos, og-image.jpg, sitemap.xml, robots.txt y la
   página analisis-territorial.html.
   v45.362 · [carga] · revisión independiente · LA FOTO DE LA PORTADA EN WEBP VUELVE A LA PRECARGA (50 entradas,
   unos 5,6 MB). Era la única imagen de la primera pantalla que había quedado fuera de la lista, y la portada la pide
   dos veces mientras carga (la precarga del <head> y el <picture> del héroe). Sin ella en la precarga, la primera
   visita controlada por este Service Worker la pedía a la red a través del manejador de imágenes, y en Edge sin
   interfaz el documento a veces se quedaba a medio llegar (readyState «loading» sin fin, sin motor de vistas; se
   cortó en puntos distintos, entre 0,8 y 3,9 millones de caracteres). Medido con una primera visita que instala el
   Service Worker y una segunda pestaña en el mismo perfil, cada ensayo en un perfil nuevo: con esta página y la lista
   sin esta línea, el documento se detuvo en 1 de 18 ensayos seguidos y en 2 de otras 11 cargas equivalentes de la
   revisión (y en otra más el motor de vistas no existía 5 s después de load); con la página v45.361 y la lista sin esta línea, en 6 de 8; con la lista anterior (que precargaba todas
   las imágenes de la primera pantalla), en 0 de 18; con esta línea, en 0 de 25. No se identificó la causa exacta
   dentro del navegador: se corrige quitando la condición que la desencadena. */
const STATIC_ASSETS=[
  './index.html',
  './capitulo-1/','./capitulo-2/','./capitulo-3/','./capitulo-4/','./capitulo-5/','./capitulo-6/',
  './capitulo-7/','./capitulo-8/','./capitulo-9/','./capitulo-10/','./capitulo-11/',
  './offline.html',
  './404.html',
  './manifest.json',
  './datasets.json',
  './seguridad-vial.json',
  './rengo-limite.geojson',
  './lectura-facil.json',
  './subdere-data.js',
  './lf-mode.css',
  './lf-mode.js',
  './institucional.css',
  './graficos/sistema-grafico.css',
  './graficos/sg-graficos.js',
  './graficos/sistema-grafico.js',
  './graficos/panoramica-rengo.svg',
  './graficos/panoramica-rengo-movil.svg',
  './Entrada-Rengo-Color-Pladeco.webp',
  './escudo-rengo.svg',
  './escudo-rengo-blanco.svg',
  './icon-192.png',
  './icon-512.png',
  './logo-pladeco-70.webp',
  './Logo-Pladeco-Blanco-560.webp',
  './splash-logo-2026-280.webp',
  './chatbot-dialogo.png',
  './fonts/Poppins-Regular-latin.woff',
  './fonts/Poppins-Medium-latin.woff',
  './fonts/Poppins-SemiBold-latin.woff',
  './fonts/Poppins-Bold-latin.woff',
  './fonts/Poppins-ExtraBold-latin.woff',
  /* v45.359 · Chart.js y Leaflet pasaron a vendor/: se precargan desde el propio sitio, no desde un CDN */
  './vendor/chartjs/chart.umd.min.js',
  './vendor/leaflet/leaflet.css',
  './vendor/leaflet/leaflet.js',
  './vendor/leaflet/leaflet-heat.js',
  './vendor/leaflet/images/marker-icon.png',
  './vendor/leaflet/images/marker-icon-2x.png',
  './vendor/leaflet/images/marker-shadow.png',
  './vendor/leaflet/images/layers.png',
  './vendor/leaflet/images/layers-2x.png'
];

/* ── Install: pre-cache static assets ── */
self.addEventListener('install',function(e){
  e.waitUntil(
    caches.open(CACHE_STATIC).then(function(c){
      return c.addAll(STATIC_ASSETS).catch(function(err){
        console.warn('[SW] Install: algunos assets fallaron pero continuamos:', err);
      });
    }).then(function(){return self.skipWaiting();})
  );
});

/* ── Activate: limpia cachés viejas + claim (sin postMessage para evitar loops de reload) ── */
self.addEventListener('activate',function(e){
  var keep=new Set([CACHE_STATIC,CACHE_IMG,CACHE_TILES,CACHE_RUNTIME]);
  e.waitUntil(
    caches.keys().then(function(ks){
      return Promise.all(ks.filter(function(k){return !keep.has(k);}).map(function(k){
        console.log('[SW] Eliminando cache vieja:', k);
        return caches.delete(k);
      }));
    }).then(function(){return self.clients.claim();})
  );
});

/* ── Helper: trim cache to max entries (LRU básico) ── */
function trimCache(name,max){
  caches.open(name).then(function(cache){
    cache.keys().then(function(keys){
      if(keys.length>max){
        cache.delete(keys[0]).then(function(){trimCache(name,max);});
      }
    });
  });
}

/* ── Helper: safe to cache? ── */
function isCacheable(req,res){
  if(req.method!=='GET') return false;
  if(res.status===0) return false;
  if(res.type==='opaque') return true; // OK para CORS images/tiles
  return res.ok;
}

/* ── Helper: detectar HTML/navegación ── */
function isHTML(req,url){
  if(req.mode==='navigate') return true;
  if(req.destination==='document') return true;
  var accept=req.headers.get('accept')||'';
  if(accept.indexOf('text/html')>=0) return true;
  if(/\.html$/i.test(url.pathname)) return true;
  if(url.pathname==='/'||url.pathname.endsWith('/')) return true;
  return false;
}

/* ── Fetch: estrategia por tipo de recurso ── */
self.addEventListener('fetch',function(e){
  var req=e.request;
  var url;
  try{url=new URL(req.url);}catch(err){return;}

  if(req.method!=='GET') return;

  /* 0. v45.107 · BYPASS: APIs externas en tiempo real (clima/aire/etc.)
     no deben pasar por la cache del SW. Si la SW las maneja con
     stale-while-revalidate y la network falla, devuelve undefined y
     rompe la respuesta. Dejarlas pasar directo a network. */
  var EXTERNAL_API_HOSTS=['api.open-meteo.com','air-quality-api.open-meteo.com','script.google.com','script.googleusercontent.com',
    /* v45.366 · [fuentes-publicas] datos abiertos del Estado, siempre frescos */ 'datos.gob.cl','esri.ciren.cl','geoide.minvu.cl'];
  if(EXTERNAL_API_HOSTS.indexOf(url.hostname)>=0){
    return; /* permite que el navegador maneje el fetch directamente */
  }

  /* 1. OSM map tiles → cache-first, runtime cache */
  if(url.hostname.indexOf('tile.openstreetmap.org')>=0){
    e.respondWith(
      caches.match(req).then(function(r){
        if(r) return r;
        return fetch(req).then(function(res){
          if(isCacheable(req,res)){
            var cl=res.clone();
            caches.open(CACHE_TILES).then(function(c){
              c.put(req,cl);
              trimCache(CACHE_TILES,MAX_TILE_CACHE);
            });
          }
          return res;
        }).catch(function(){return new Response('',{status:404,statusText:'Tile offline'});});
      })
    );
    return;
  }

  /* 2. Imágenes → precache-first (CACHE_STATIC, fresco por release) → cache-first (CACHE_IMG) → red.
     Consultar CACHE_STATIC ANTES evita servir una imagen vieja de CACHE_IMG cuando el archivo
     fue reemplazado con el mismo nombre en una nueva version (self-healing al subir release). */
  var isImage=/\.(png|jpe?g|gif|svg|webp|ico|avif)(\?.*)?$/i.test(url.pathname);
  if(isImage){
    e.respondWith(
      caches.open(CACHE_STATIC).then(function(sc){return sc.match(req);}).then(function(pre){
        if(pre) return pre;
        return caches.match(req).then(function(r){
          if(r) return r;
          return fetch(req).then(function(res){
            if(isCacheable(req,res)){
              var cl=res.clone();
              caches.open(CACHE_IMG).then(function(c){
                c.put(req,cl);
                trimCache(CACHE_IMG,MAX_IMG_CACHE);
              });
            }
            return res;
          }).catch(function(){
            // Si es una imagen crítica del portal y falla, devolver placeholder SVG
            return new Response('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><rect width="100" height="100" fill="#e5e7eb"/><text x="50" y="55" text-anchor="middle" fill="#9ca3af" font-size="12" font-family="sans-serif">Offline</text></svg>',{status:200,headers:{'Content-Type':'image/svg+xml'}});
          });
        });
      })
    );
    return;
  }

  /* 3. HTML / Navegación → NETWORK-FIRST con fallback a offline.html */
  if(isHTML(req,url)){
    e.respondWith(
      fetch(req).then(function(res){
        if(res && res.ok){
          var cl=res.clone();
          caches.open(CACHE_STATIC).then(function(c){c.put(req,cl);});
        }
        return res;
      }).catch(function(){
        return caches.match(req).then(function(r){
          if(r) return r;
          return caches.match('./index.html').then(function(idx){
            if(idx) return idx;
            return caches.match(OFFLINE_URL);
          });
        });
      })
    );
    return;
  }

  /* 4. CSS / JS / Fuentes → stale-while-revalidate */
  e.respondWith(
    caches.match(req).then(function(cached){
      var networkPromise=fetch(req).then(function(res){
        if(res && res.ok && (res.type==='basic'||res.type==='cors')){
          var cl=res.clone();
          caches.open(CACHE_RUNTIME).then(function(c){
            c.put(req,cl);
            trimCache(CACHE_RUNTIME,MAX_RUNTIME_CACHE);
          });
        }
        return res;
      }).catch(function(){return cached;});
      return cached || networkPromise;
    })
  );
});

/* ── Mensajes desde la página ── */
self.addEventListener('message',function(e){
  if(!e.data) return;
  if(e.data.type==='SKIP_WAITING'){
    self.skipWaiting();
  }
  if(e.data.type==='CLEAR_CACHES'){
    caches.keys().then(function(ks){
      Promise.all(ks.map(function(k){return caches.delete(k);})).then(function(){
        if(e.ports[0]) e.ports[0].postMessage({status:'cleared'});
      });
    });
  }
  if(e.data.type==='GET_VERSION'){
    if(e.ports[0]) e.ports[0].postMessage({version:CACHE_STATIC,release:RELEASE});
  }
});
