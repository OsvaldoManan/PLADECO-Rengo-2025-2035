// ══════════════════════════════════════════════════════
// PLADECO Rengo 2025-2035 · Service Worker v70.44
// Estrategia: network-first HTML · stale-while-revalidate assets · imágenes precache-first→cache-first · tiles cache-first
// v70.44: v45.436 - [mbht-ficha] Matriz de Bienestar Humano Territorial: pestaña nueva «Fuente y cómo citar» en Bienestar territorial, con quién la hizo (CIT-UAI con SUBDERE), qué mide (18 indicadores en 4 dimensiones), unidad (665 manzanas y entidades, 58.570 habitantes del Censo 2017), año de los datos (Censo 2017 y casos policiales 2017; documento de 2021), lectura del puntaje (0 a 1 normalizado para todo Chile), anonimización de seguridad (Kernel, grilla de 500 m), qué calcula el portal y cinco referencias en APA 7. Todo sale de MBHT/notas-metodologicas.pdf, de las planillas y de las páginas del CIT-UAI leídas el 13-12-2026; las cifras de la sección se contrastaron con las planillas y coinciden. La tabla por distrito muestra el nombre oficial INE de cada distrito; el perfil de D02 decía «Suburbano (Rosario/Esmeralda)» y D02 es Chapetón (Rosario es D08 y Esmeralda D11): queda «Suburbano». Sin cambios de cifras.
// v70.43: v45.435 - [diagnosticos-por-tema] Cada diagnóstico temático tiene sección propia en la Parte 02. Diez módulos que estaban al final de otras vistas pasan, sin cambios de contenido, a pestañas propias (FUSIONES): vista nueva «Clima de Rengo» en el capítulo II (diagnóstico, lluvia y proyecciones, calor y personas mayores, campo y sequía); «Campo y agricultura» en Economía; «Colegios» y «Nacimientos, viviendas y vehículos» en Población; «Compras públicas» en Diagnóstico institucional; «Participación electoral» en Voz vecinal. La Matriz de Bienestar Humano Territorial pasa a la vista «Bienestar territorial» con dos pestañas: el mapa por manzana quedaba dentro del detalle plegado y ahora tiene pestaña propia. Donde estaba cada módulo queda un enlace. El mapa suma la cita APA 7 del Centro de Inteligencia Territorial UAI (matrizbht.cl, consultado el 13-12-2026); la fecha de extracción de las planillas no está registrada y no se inventa. Con ?vista=completa nada se mueve.
// v70.42: v45.434 - Datos abiertos: el catálogo se ordena por tipo de diagnóstico (social y demográfico, territorial, económico y productivo, climático y ambiental, institucional y de participación) y, dentro de cada uno, por área. datasets.json: «categorias» pasa a ser la lista de tipos con sus áreas y cada conjunto lleva «category» (tipo) y «area»; el contenido de los 18 conjuntos no cambia. Novedad en portada.
// v70.41: v45.433 - Datos abiertos: el diagnóstico del clima entra al catálogo separado por tipo, en cinco conjuntos de la categoría «Clima y ambiente» (temperatura y calor, lluvia y balance de agua, sol, incendios forestales y emergencias climáticas), con siete archivos CSV en datos-abiertos/clima/ y el JSON completo. El catálogo pasa de 13 a 18 conjuntos. construir.py genera los CSV desde los mismos datos del módulo (clima-diagnostico.json no cambia); la lista de emergencias se mantiene a mano, una fila por norma leída. El módulo del clima enlaza al catálogo.
// v70.40: v45.432 - Territorio: nuevo módulo «Diagnóstico del clima de Rengo» antes de «El clima de Rengo está cambiando». Clima mensual 1991-2020, temperatura, días sobre 30 °C, olas de calor y heladas por año 1981-2025, lluvia anual como porcentaje de lo normal, balance de agua, radiación solar y días extremos, calculados sobre el reanálisis ERA5 (Copernicus/ECMWF vía Open-Meteo, celda de unos 25 km; se advierte que no es una estación y que marca 53 % más lluvia que la estación DGA). Incendios forestales por temporada 2002-2026 (CONAF, visor comunal). Emergencias climáticas 2019-2026 con enlace a cada decreto o resolución, obligación del plan comunal de cambio climático (Ley 21.455) y 20 referencias en APA 7. Datos en clima-diagnostico.json; crudos, script y notas en datos-externos/clima/. No se modificó clima-rengo.json ni el módulo existente.
// (Historial completo de versiones: ver CHANGELOG.md en la raiz de Portal_PLADECO.
//  Se conservan aqui solo las 5 ultimas entradas: el SW se re-descarga en cada chequeo
//  de actualizacion y el changelog completo pesaba 286KB de los 289KB del archivo.)
// ══════════════════════════════════════════════════════
const CACHE_STATIC='pladeco-static-v70.44';
const RELEASE='v45.436'; // version legible (user-facing), se muestra en el sello del footer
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
  './stop-rengo.json',
  './clima-diagnostico.json',
  './lectura-facil.json',
  './subdere-data.js',
  './chatbot-qa.js',   /* v45.402 · [rendimiento] · respuestas del asistente, sacadas de index.html (se cargan al abrirlo) */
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
  './logo-municipalidad-turistica.png',   /* v45.427 · [logo-turistica] · logo de la barra superior */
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
  './fonts/InstrumentSans-Regular-latin.woff',
  './fonts/InstrumentSans-Italic-latin.woff',
  './fonts/InstrumentSans-Bold-latin.woff',
  './fonts/InstrumentSans-BoldItalic-latin.woff',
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
    /* v45.366 · [fuentes-publicas] datos abiertos del Estado, siempre frescos */ 'datos.gob.cl','esri.ciren.cl','geoide.minvu.cl',
    /* v45.405 · [capas-estado] servicios de mapas del MOP, consultados en vivo */ 'rest-sit.mop.gob.cl',
    /* v45.406 · [datos-nocturnos] rengo.json de la rama datos-externos */ 'raw.githubusercontent.com'];
  /* v45.394 · [seguimiento] planilla de SECPLAC (Google Sheets publicado o seguimiento/*.csv): siempre fresca */
  if(url.hostname==='docs.google.com'||/\.googleusercontent\.com$/.test(url.hostname)||url.pathname.indexOf('/seguimiento/')>=0||url.pathname.indexOf('/PDF-web/')>=0||url.pathname.indexOf('/datos-externos/')>=0){ /* v45.402 · los PDF (3-15 MB) no se guardan en la caché del portal */
    return;
  }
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
