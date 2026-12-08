// ══════════════════════════════════════════════════════
// PLADECO Rengo 2025-2035 · Service Worker v69.84
// Estrategia: network-first HTML · stale-while-revalidate assets · imágenes precache-first→cache-first · tiles cache-first
// v69.84: v45.376 - PARRAFOS LARGOS DIVIDIDOS (contenido C2 de la auditoria del 08-12-2026; rama mejora-visual, NO PUBLICADA). 74 parrafos superaban las 60 palabras (hasta 194, en #historia). Se dividen 51, solo en limites de oracion que ya existian y sin cambiar ninguna palabra: cada trozo queda entre 15 y 60 palabras cuando la puntuacion lo permite. El texto visible completo, sin espacios, es identico antes y despues (297.585 caracteres). No se dividen los parrafos de una sola oracion, las lineas de fuentes y notas ni los que arma un script desde los datos (unos 23). Los parrafos nuevos repiten la clase y el estilo del original (sin id); cuatro clases con margen 0 reciben .75em entre parrafos consecutivos (<style id=contenido-c2>). Tabla antes/despues en docs/parrafos-divididos-c2.md. VERIFICADO: sintaxis 94 scripts, 0 errores; molde sin avisos en las secciones tocadas; lectura revisada a 375 px.
// v69.83: v45.375 - EMOJIS FUERA DEL CONTENIDO (contenido C5 de la auditoria del 08-12-2026; rama mejora-visual, NO PUBLICADA). El sistema de diseno del portal excluye los emojis. Se quitan de titulos, parrafos, listas, rotulos y enlaces del HTML (101 bloques) y de los mensajes del asistente (117 cadenas de la base de respuestas, saludos de la mascota y respuestas dinamicas), junto con el espacio que los seguia. Donde el emoji llevaba significado se cambia por palabras: semaforo de gestion (Verde / Amarillo / Rojo) y avance de metas en el asistente (Avance alto / medio / bajo); los numeros con tecla (1-6) pasan a «1.». Tres frases del asistente que nombraban un boton con su emoji se reescriben con el nombre del boton (Buscar, Agregar a Mi PLADECO). Se conservan los emojis que funcionan como iconos de interfaz (botones, controles, campos icon/emoji de datos): 112 nodos solo-icono y 9 componentes que los anteponen por codigo, inventariados en docs/emojis-a-iconos.md para reemplazarlos por iconos de linea en la etapa visual. Se mantienen los simbolos tipograficos de verificacion y flechas. VERIFICADO: sintaxis 94 scripts, 0 errores; barrido de las 75 vistas.
// v69.82: v45.374 - MAYUSCULAS EN TITULOS (contenido C7 de la auditoria del 08-12-2026; rama mejora-visual, NO PUBLICADA). En espanol los titulos llevan mayuscula solo al inicio y en nombres propios; el portal usaba el estilo ingles (Hacia Donde Vamos, Semaforo de Metas). Se corrigen los 11 titulos de capitulo (separadores, datos V40_CAPITULOS y nombres cortos del molde; ademas «&» pasa a «y») y los titulos de 46 secciones, con todas sus apariciones en menus, indices, buscador y asistente (144 cambios, mismas palabras). Se respetan nombres propios e institucionales: Censo Nacional de Poblacion y Vivienda, Indice de Calidad Territorial, Matriz de Bienestar Humano Territorial, Estrategia Regional de Desarrollo, Plan Operativo Anual, Banco Integrado de Proyectos, Concejo Municipal, Cuenta Publica, PLADECO, Rengo. PENDIENTE: los titulos internos de graficos y tarjetas (unos 150) quedan para una revision posterior. VERIFICADO: sintaxis 94 scripts, 0 errores; los 11 capitulos y los titulos de seccion se leen en minuscula en la navegacion.
// v69.81: v45.373 - FORMATO NUMERICO CHILENO (contenido C4 de la auditoria del 08-12-2026; rama mejora-visual, NO PUBLICADA). La norma del portal es punto de miles y coma decimal, pero el barrido de las 75 vistas encontro mas de 60 decimales con punto (5.3%, 93.1 hab/km2, 67.5%, -21.2%, 10.4 anos, 2.5 km...), casi todos armados por codigo desde los datos. CAPA DE PANTALLA (bloque «FORMATO NUMERICO CHILENO EN PANTALLA», window.formatoNumericoCL): corrige solo los nodos de texto visibles, al cargar y cuando cambian (MutationObserver); no toca datos, atributos ni estilos (los anchos en % siguen con punto). Regla: decimal de 1 o 2 cifras con punto seguido de unidad (%, pp, puntos, veces, x, anos, km, hab/km, m2, °C) o despues de «vs»; quedan fuera los codigos (ODS 16.2, OE 6.3), las versiones y los miles. FUENTE CORREGIDA ademas: 3 textos fijos (ficha comunal 13,8% y 4,8%; 904 menciones), rotulo central del grafico de financiamiento (64,0%), 9 tooltips de graficos, tabla del analisis estrategico, mensajes del comparador y 4 cifras del molde de seccion (5,3%, 96,1%, -21,2%, 67,1%). Chart.js con locale es-CL para sus ejes. Ningun valor numerico de los datos cambio. Se mantiene el % sin espacio, como en el resto del portal. VERIFICADO: barrido de las 75 vistas sin decimales con punto; molde sin avisos; sintaxis 94 scripts, 0 errores.
// v69.80: v45.372 - TEXTOS DEL ASISTENTE (contenido C6 de la auditoria del 08-12-2026; rama mejora-visual, NO PUBLICADA; pedido del encargado del PLADECO). Un solo aviso honesto: el aviso fijo decia «Respuestas referenciales» y el saludo «datos verificados» / «datos oficiales verificados»; ahora el aviso dice «Respuestas automaticas. Respondo con datos publicados en este portal. Para decisiones, consulta el documento oficial del PLADECO.» y el saludo ya no afirma verificacion. Saludo de unas 14 lineas con emojis reducido a tres (quien es, que responde, como empezar); los dos saludos que existian quedan en uno (chatDynGreeting). Encabezado: «Contigo Rengo» / «Asistente del PLADECO 2025-2035» (antes «En linea - Datos Censo 2024»). Boton «Ir a ...» de las respuestas: tomaba todo el .sec-header (titulo, bajada e insignias pegados en una cadena); ahora solo el titulo de la seccion, sin enlaces ni emojis. Sin emojis en la firma del asistente ni en ese boton. Nombres de los ejes sin cambios (pendiente C1). VERIFICADO: sintaxis 93 scripts, 0 errores; respuestas de prueba (ejes, proyectos SUBDERE, metodologia) con su boton de seccion legible.
// (Historial completo de versiones: ver CHANGELOG.md en la raiz de Portal_PLADECO.
//  Se conservan aqui solo las 5 ultimas entradas: el SW se re-descarga en cada chequeo
//  de actualizacion y el changelog completo pesaba 286KB de los 289KB del archivo.)
// ══════════════════════════════════════════════════════
const CACHE_STATIC='pladeco-static-v69.84';
const RELEASE='v45.376'; // version legible (user-facing), se muestra en el sello del footer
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
