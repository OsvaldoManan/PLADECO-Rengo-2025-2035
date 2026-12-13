// ══════════════════════════════════════════════════════
// PLADECO Rengo 2025-2035 · Service Worker v70.34
// Estrategia: network-first HTML · stale-while-revalidate assets · imágenes precache-first→cache-first · tiles cache-first
// v70.34: v45.426 - [censo-cifras-ine] Cuatro cifras de la sección Censo 2024 corregidas con los valores del INE, aprobado por el usuario: pueblos originarios 3.214 → 3.813 (6,0 %); nacionalidades según microdatos (Venezuela 1.164, Bolivia 775, Haití 388, Colombia 231, Perú 100, otros 392, sobre 3.050 personas con otra nacionalidad); hacinamiento 5,3 % → 5,7 % (tabulado V3: 1.245 de 21.814 viviendas); discapacidad 11,4 % → 12,1 % (7.256 de 60.107 personas de 5 años o más con respuesta). Se recalcularon las variaciones 2017-2024 del comparador y se ajustaron dos respuestas del asistente. No se tocó el total de migrantes (2.796), que sigue por validar. Novedades: 16 entradas.
// v70.33: v45.425 - [ine-mas-datos] Dos módulos nuevos en Censo con más datos públicos del INE, cada uno con fuente, definición, tabla accesible y comparación con la región y el país: (1) «Lo que el Censo 2024 dice además de Rengo»: ocho temas que el portal no mostraba (hogares, discapacidad y cuidados, pueblos originarios y religión, tenencia y allegamiento, hijas e hijos, ocupación, viajes al trabajo y cambios de comuna), de tabulados comunales y microdatos del Censo 2024, sin celdas con menos de 5 casos; (2) «Rengo en las estadísticas del INE»: nacimientos, defunciones y matrimonios 2010-2023, viviendas autorizadas 2016 y 2019-2024 (cálculo propio sobre bases del INE) y vehículos con permiso de circulación 2008-2025, con aviso de cautela sobre la baja de 2025 en Rengo, que el INE no explica. El catálogo de Datos abiertos pasa a 13 conjuntos y las Novedades suman ambos módulos. No se modifican las cifras ya publicadas de la sección Censo; quedan señaladas a SECPLAC cuatro diferencias con el INE (pueblos originarios, nacionalidades, hacinamiento y discapacidad) para su revisión.
// v70.32: v45.424 - [novedades-catalogo] (1) Nuevo bloque «Novedades del portal» al inicio, sobre «Rengo en contexto»: cada novedad con su fecha, para qué sirve y enlace a su sección; las 4 más recientes a la vista y las anteriores en un desplegable. (2) El catálogo de Datos abiertos pasa de 2 a 11 conjuntos: suma los 9 archivos de los módulos publicados en v45.422 y v45.423 (Censo 2024 por manzana, colegios, agro, clima, compras, participación electoral, prioridad de inversión, sequía y calor), con fuente, cobertura, descarga JSON y cita; tres categorías nuevas (Economía y producción, Clima y ambiente, Educación); donde la fuente no declara licencia explícita, la ficha lo dice. Sin cambios en cifras, fuentes ni estados existentes.
// v70.31: v45.423 - [planificacion-cruces] Tres módulos de apoyo a la planificación que cruzan datos abiertos ya publicados; cada índice explica su método en «¿Cómo se calcula?», todo cruce va rotulado como cálculo propio y toda línea de acción como «Propuesta técnica para discusión: no forma parte del PLADECO aprobado»; los indicadores traen línea base real y meta por definir con el municipio. (1) ¿Dónde invertir primero?, en Territorios prioritarios: índice de necesidad por manzana con carencias del Censo 2024 (activables) e inversión BIP por localidad, ubicada por el nombre del proyecto (254 de 451; los comunales, multi-localidad y sin lugar van aparte, sin repartir); montos = costo total declarado, no gasto ejecutado; manzanas con menos de 20 personas no se clasifican. (2) El campo frente a la sequía, en la ficha económica: hectáreas por especie (CIREN-ODEPA 2024) frente al riesgo ARClim, riego tecnificado (CAF 2021), 11 sistemas de agua potable rural (MOP) y decretos de escasez DGA. (3) Calor y personas mayores, en territorio: personas de 60 o más por manzana (Censo 2024), riesgo de olas de calor (ARClim) y 11 establecimientos públicos de salud (DEIS), con distancia en línea recta. Además, el módulo agrícola de v45.422 deja de usar etiquetas section internas (el portal las trataba como secciones propias). Sin cambios en cifras, fuentes ni estados existentes.
// v70.30: v45.422 - [datos-abiertos-nuevos] Seis módulos nuevos con datos abiertos oficiales, cada uno con su fuente, año y tabla accesible: (1) Censo 2024 por manzana en Censo (INE, cartografía y base agregada dic-2025; 803 manzanas urbanas, 91 de aldea y 108 entidades rurales, 12 variables; totales 63.620 personas, 22.338 hogares y 25.124 viviendas; dato reservado del INE se muestra como tal; aviso de que el INE renumeró las manzanas y la MBHT sigue sobre 2017); (2) colegios de Rengo en Censo (Mineduc 2022-2026 y Simce 2025 de la Agencia de Calidad; 41 establecimientos en mapa; aprobación, retiro y asistencia rotuladas como cálculo propio; SLEP sin fecha, sujeta a confirmación); (3) producción agrícola en la ficha económica (INE Censo Agropecuario 2021 y Catastro Frutícola CIREN-ODEPA 2024); (4) clima en territorio (estación DGA Rengo vía CR2 y ARClim del MMA: lluvia 1981-2018, proyecciones 2035-2065 y riesgos por sector, con aviso de que ARClim promedia toda la comuna); (5) compras municipales en situación financiera (ChileCompra 2021-2026, montos netos nominales, personas naturales solo agregadas, sin nombres de proveedores); (6) participación electoral en sociedad civil (SERVEL 2021-2025, solo participación, sin resultados por candidato ni partido; cifras 2023-2025 leídas de los tableros públicos de SERVEL). Sin cambios en cifras, fuentes ni estados existentes.
// (Historial completo de versiones: ver CHANGELOG.md en la raiz de Portal_PLADECO.
//  Se conservan aqui solo las 5 ultimas entradas: el SW se re-descarga en cada chequeo
//  de actualizacion y el changelog completo pesaba 286KB de los 289KB del archivo.)
// ══════════════════════════════════════════════════════
const CACHE_STATIC='pladeco-static-v70.34';
const RELEASE='v45.426'; // version legible (user-facing), se muestra en el sello del footer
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
