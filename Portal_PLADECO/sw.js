// ══════════════════════════════════════════════════════
// PLADECO Rengo 2025-2035 · Service Worker v71.03
// Estrategia: network-first HTML · stale-while-revalidate assets · imágenes precache-first→cache-first · tiles cache-first
// v71.03: v45.495 - Mejoras visuales en todo el portal y en la maqueta 3D, sin cambiar cifras, fuentes ni el orden de la portada. Se corrigen textos que no se leían o salían cortados (el título de la encuesta, los cuadros FODA por organización, la agenda 2 de la Estrategia Regional, la matriz en celular), nombres encimados en las redes de actores y tablas de color en que la mitad de las filas salía sin su tono. Los gráficos de dos ejes, los medidores y varias donas pasan a barras o paneles comparables, y el gráfico de presupuesto por eje ahora sí es proporcional al monto. Datos abiertos, documentos, cronograma, estado del plan y calidad de datos se leen en listas ordenadas, con letra de 14 px o más en tablas y botones más altos en celular. La ficha técnica de cada mapa se abre a pedido y deja siempre a la vista qué muestra y su fuente. En la maqueta, el paisaje de día tiene más luz, los rótulos se leen mejor, los números que se encimaban se separan con una línea hasta su lugar y en celular la ciudad queda centrada.
// v71.02: v45.494 - Se agrega «La historia de cada proyecto», en «Con qué recursos cuenta Rengo». Reúne en una sola ficha lo que dicen de cada proyecto el Banco Integrado de Proyectos, la SUBDERE y las cuentas públicas: qué pasó cada año, qué resultado tuvo cada postulación, los montos de cada fuente sin sumarlos y la página que respalda cada dato. Son 610 proyectos con código; 199 aparecen en más de una fuente y 9 en las tres. Los registros se unen por código, por nombre y años, o tras una revisión uno a uno, y la ficha dice cuál fue el caso. Las 44 coincidencias dudosas se muestran como posibles y no se unen. Cada proyecto tiene su propio enlace, y se puede abrir desde el Banco, la cartera SUBDERE y la maqueta 3D. Falta que la SECPLAC valide las uniones.
// v71.01: v45.493 - Maqueta 3D: elegir qué ver es más fácil. En «Mapas» hay un buscador que encuentra cualquiera de los 64 mapas por tema o palabra, cada opción muestra sus colores y, al elegir una, el panel queda solo con su explicación, su leyenda y su fuente, con botones para pasar al anterior, al siguiente o volver a la lista. «Decidir» parte con un menú de ocho herramientas y muestra una a la vez. Abajo, «Ver cuáles» dice qué capas están encendidas y permite quitarlas de a una. En «Explorar», los lugares y el territorio quedan más arriba. No se quitó ningún mapa ni cambió ninguna cifra.
// v71.00: v45.492 - Proyectos SUBDERE: ahora se sabe dónde se hizo cada uno. La sección se actualizó al 30 de diciembre de 2026 con el Portal Ciudadano de Inversión Local: 113 proyectos de Rengo, siete de ellos nuevos, y otros 26 que solo aparecen en el registro de asignaciones 2009-2013. De los 139, 118 tienen lugar en el mapa y en la maqueta 3D, y los otros 21 van en una lista con el motivo. Cada ficha muestra qué era el proyecto, su lugar, estado, fechas y dinero, y si la ubicación es la coordenada de la SUBDERE o una referencia. Seis proyectos dejados sin efecto ya no se cuentan entre los cerrados. Cuatro que estaban en evaluación en junio ya no figuran en la fuente y se muestran aparte. También se actualizaron «Qué se está haciendo», las obras por calle y el asistente.
// v70.99: v45.491 - Maqueta 3D: los proyectos del Banco Integrado de Proyectos aparecen en su lugar, en la pestaña «Decidir». Son 464 iniciativas postuladas desde 1997: 335 se ubican en el mapa y 129 quedan en una lista aparte, porque abarcan varios lugares o toda la comuna, o no indican dónde son. Cada ficha explica por qué está en ese punto, y 44 ubicaciones deducidas se muestran con otro color. Se puede filtrar por año, etapa, sector, localidad, certeza y costo, y descargar la lista. Se suman 13 iniciativas de los datos abiertos del Ministerio que no estaban en la lista del portal. Estar en el Banco no prueba que una obra se haya construido. Las cifras anteriores no cambiaron.
// (Historial completo de versiones: ver CHANGELOG.md en la raiz de Portal_PLADECO.
//  Se conservan aqui solo las 5 ultimas entradas: el SW se re-descarga en cada chequeo
//  de actualizacion y el changelog completo pesaba 286KB de los 289KB del archivo.)
// ══════════════════════════════════════════════════════
const CACHE_STATIC='pladeco-static-v71.03';
const RELEASE='v45.495'; // version legible (user-facing), se muestra en el sello del footer
const CACHE_IMG='pladeco-img-v3';
const CACHE_TILES='pladeco-tiles-v2';
const CACHE_RUNTIME='pladeco-runtime-'+RELEASE; // cambia con cada versión: no quedan guiones antiguos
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
  './diseno/sistema.css','./diseno/interfaz.js','./diseno/graficos.js','./diseno/relieve-rengo.svg','./Logo-Pladeco-Color-420.webp',
  './nucleo/territorios.js','./nucleo/territorio.js','./nucleo/avances.js','./nucleo/menu.js','./nucleo/buscador.js','./nucleo/respuestas.js','./nucleo/extras.js','./nucleo/portada.js','./nucleo/unidades-vecinales.geojson','./texto/index.html','./nucleo/estado-pladeco.json',
  /* v45.475 · consulta sin conexión: fichas, comparación, Mi Rengo y presentaciones (sin cartografía de terceros) */
  './inteligencia/base.js','./inteligencia/ficha.js','./inteligencia/porque.js','./inteligencia/comparar.js','./inteligencia/modos.js','./inteligencia/archivos.js','./inteligencia/informes.js','./inteligencia/mapas.js','./inteligencia/atlas.json','./inteligencia/historico.js','./inteligencia/historico-consulta.js','./inteligencia/historico-territorio.js','./inteligencia/historico-analisis.js','./inteligencia/historico-cifras.js','./inteligencia/historico-comunas.js','./inteligencia/historico-convenios.js','./inteligencia/historico-paleta.js','./inteligencia/historico-pares.js','./inteligencia/historico-planifica.js','./inteligencia/historico-presenta.js','./inteligencia/historico-control.js','./inteligencia/historico-descargas.js','./inteligencia/historico-equidad.js','./inteligencia/historico-evidencia.js','./inteligencia/historico-informes.js','./inteligencia/historico-redes.js','./inteligencia/historico-relatos.js','./inteligencia/historico-responde.js','./inteligencia/historico-tablero.js',
  './inteligencia/perfiles.json','./inteligencia/censos.json','./inteligencia/unidades.json','./vecinos/obras.json','./diseno/impresion-inteligencia.css',
  './portada-rengo-1800.webp','./portada-rengo-900.webp',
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
      return c.addAll(STATIC_ASSETS.map(function(u){return new Request(u,{cache:'reload'});})).catch(function(err){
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
  /* v45.442 · [novedades-solas] · novedades.json va siempre a la red: la portada la pide sin caché para mostrar lo último */
  if(url.pathname.endsWith('/novedades.json')) return;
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
