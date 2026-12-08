# APIs y fuentes de datos públicas para la comuna de Rengo (CUT 06115)

**Para qué sirve:** alimentar el portal PLADECO de Rengo, que es estático (GitHub Pages, Leaflet + Chart.js, sin backend), con datos en vivo o que se puedan actualizar.
**Fecha de las pruebas:** 08-12-2026, con `curl` desde una conexión ubicada en Chile.
**CORS:** se revisó enviando `-H 'Origin: https://osvaldomanan.github.io'` y mirando si la respuesta traía `Access-Control-Allow-Origin` (ACAO).

Cómo leer las marcas:
- **[PROBADO]**: se llamó al endpoint y se obtuvo una respuesta con datos de Rengo.
- **[PARCIAL]**: el endpoint responde, pero no se pudo obtener el dato de Rengo (por ejemplo, porque exige un ticket o porque solo hay archivos sin descargar).
- **[LEÍDO]**: solo se revisó documentación o páginas web, sin llamar a una API.

No se pidieron claves ni se creó ninguna cuenta. El informe no incluye datos personales: las fuentes que traen nombres de contacto, como Mercado Público, se citan sin esos campos.

---

## Resumen (ranking por utilidad × facilidad)

| # | Fuente | Sin clave | CORS (navegador) | Formato | Dato de Rengo verificado |
|---|---|---|---|---|---|
| 1 | datos.gob.cl CKAN DataStore (MINSAL establecimientos, DIPRES inversión) | Sí | `*` | JSON | 19 establecimientos de salud; 9 proyectos DIPRES por M$14.348.329 |
| 2 | MINVU geoide ArcGIS (PRC Rengo, campamentos, viviendas sociales, subsidios) | Sí | Sí (refleja Origin) | JSON / GeoJSON | 48 polígonos del PRC; 5 campamentos; 60 conjuntos con 6.803 viviendas sociales |
| 3 | IDE MINAGRI / CIREN ArcGIS (incendios CONAF, catastro frutícola, límites) | Sí | Sí (refleja Origin) | JSON / GeoJSON / WMS | 35 incendios en la temporada 2024-25 (59,9 ha) |
| 4 | Open-Meteo (pronóstico, histórico, calidad del aire, caudal) | Sí | `*` | JSON | 25,7 °C de máxima; 533,9 mm de lluvia en 2025; PM2,5 de 10 µg/m³ |
| 5 | Microdatos Censo 2024 por manzana + Catastro de campamentos (ArcGIS, publicado por Esri Chile con datos INE/MINVU) | Sí | `*` | JSON / GeoJSON | 55.918 personas en manzanas urbanas y 7.249 en entidades rurales |
| 6 | MINSAL farmacias y farmacias de turno (midas.minsal.cl) | Sí | `*` | JSON | 5 farmacias; turno de hoy en Urriola 215 |
| 7 | INE.Stat SDMX | Sí | `*` | XML / SDMX-JSON | Solo series nacionales y regionales, no comunales |
| 8 | BCN SIIT, Reporte Comunal Rengo (reúne INE, SINIM, CEAD, SII, MINEDUC, DEIS, CASEN y Servel) | Sí | No | HTML | Censo 2024: 63.620 hab.; pobreza por ingresos 19,7 % |
| 9 | SEA / SEIA, buscador de proyectos (backend JSON) | Sí | No | JSON | 304 proyectos con Rengo entre sus comunas |
| 10 | Mercado Público OCDS (sin ticket) y API v1 (con ticket) | OCDS sí; v1 no | OCDS no; v1 sí | JSON | Licitación 2775-7-LE26 de la Municipalidad |
| 11 | MINEDUC Datos Abiertos (directorio, matrícula) | Sí | `*` | RAR con CSV | No descargado; matrícula disponible vía BCN |
| 12 | SII, estadísticas de empresas por comuna | Sí | No | XLSB | No descargado; cifras disponibles vía BCN |
| 13 | Servel, resultados electorales (`elecciones.servel.cl`) | Sí | No | ZIP con JSON | Solo se verificó que los archivos existen |
| 14 | CEAD (delitos) | No hay API pública | No | HTML (AJAX interno) | Tasas disponibles vía BCN |
| 15 | SINIM | n/a | n/a | n/a | No accesible: error de certificado TLS / WAF |
| 16 | Portal de Transparencia, opendata CKAN | n/a | n/a | n/a | 403 Forbidden |
| 17 | BIP (MDSF) | No hay API | n/a | App JSF | Conviene usar los códigos BIP del dataset DIPRES (#1) |
| 18 | Banco Central / CMF / mindicador / boostr | Clave (BCCh, CMF) | CMF `*`; boostr `*` | JSON | Indicadores nacionales (UF, dólar, UTM) |
| 19 | DMC (meteochile), DGA | Registro (DMC); 403 (DGA) | n/a | n/a | Como alternativa, Open-Meteo (#4) |
| 20 | RSH, SERNATUR | n/a | n/a | n/a | RSH no es público; SERNATUR solo tiene datasets de 2015 |

---

## 1. datos.gob.cl: API CKAN y DataStore [PROBADO]

- **Institución:** Gobierno Digital (catálogo nacional). Los datasets son de cada servicio.
- **Clave:** no.
- **CORS:** `access-control-allow-origin: *`. Funciona directo desde el navegador.
- **Formato:** JSON. Cuando el recurso tiene `datastore_active: true` se puede filtrar por campo en el servidor.
- **Advertencia:** `package_search?q=Rengo` devuelve 0 resultados, porque el catálogo casi no tiene datasets propios de Rengo. Lo útil son los datasets nacionales con DataStore, filtrados por comuna.

### 1a. Establecimientos de salud vigentes (MINSAL / DEIS)

```
https://datos.gob.cl/api/3/action/datastore_search?resource_id=2c44d782-3365-44e3-aefb-2c8b8363a1bc&filters={"ComunaGlosa":"Rengo"}&limit=100
```

(El filtro `ComunaCodigo` vale `"06115"`.)

- **Resultado:** `total: 19`. Incluye 5 postas de salud rurales (PSR), 3 CESFAM, 1 hospital, 1 SAR, 1 SAPU, 2 centros de diálisis y 2 laboratorios. Ejemplos: "Hospital Dr. Ricardo Valenzuela Sáez (Rengo)", "Centro de Salud Familiar Rosario", "SAR Dr. Rienzi Valencia", "Posta de Salud Rural Popeta".
- **Campos:** `Latitud`, `Longitud`, `TieneServicioUrgencia`, `NivelAtencionEstabglosa`, `EstadoFuncionamiento`.
- **Actualización:** se actualiza seguido (`last_modified` 2026-12-02).
- **Uso en el portal:** capa Leaflet "Red de salud" en el mapa y en la sección Salud del diagnóstico.

### 1b. Ejecución presupuestaria de iniciativas de inversión (DIPRES), con código BIP

- **Dataset:** "Ejecución Presupuestaria de Iniciativas de Inversión Acumulado 2026 - Total" (id `4d2ef1b2-474e-4cf6-b9dc-fa306929d718`). Tiene un recurso por mes; el de octubre 2026 en pesos es `3425377c-26aa-4c91-bf64-e5cb6fbc1f64`.

```
https://datos.gob.cl/api/3/action/datastore_search?resource_id=3425377c-26aa-4c91-bf64-e5cb6fbc1f64&filters={"Nombre Comuna Destino":"Rengo"}&limit=200
```

- **Resultado:** 9 proyectos con un identificado de M$14.348.329 y un devengado de M$10.548.440. Ejemplos:
  - `40031561-0` "Construcción colectores de aguas lluvias primarios Rengo Centro Sur": M$6.987.836 identificado / M$4.739.384 devengado (DOH).
  - `30091584-0` "Mejoramiento Avda. Alonso de Ercilla": M$2.430.000 / 2.167.789 (GORE).
  - `40023881-0` "Actualización Plan Regulador Comunal de Rengo": M$144.772 / 79.019.
  - `30103268-0` "Mejoramiento sistema de riego del Río Claro de Rengo": M$1.901.005 / 1.429.429.
- **Actualización:** mensual. Cada mes se agrega un recurso nuevo, así que hay que obtener el `resource_id` más reciente con `package_show`.
- **Uso en el portal:** sección Inversión / Proyectos. Reemplaza en parte el archivo estático de BIP/SNI y agrega el avance financiero real. Los códigos BIP sirven para enlazar a la ficha BIP.

### 1c. Otros datasets
Hay datasets de SERNATUR de 2015 (restaurantes y artesanía) con DataStore, pero la búsqueda de "Rengo" devolvió 0 registros. No se recomiendan.

---

## 2. MINVU: geoide ArcGIS REST [PROBADO]

- **Institución:** Ministerio de Vivienda y Urbanismo, IDE MINVU.
- **Base:** `https://geoide.minvu.cl/server/rest/services`
- **Clave:** no.
- **CORS:** sí; la respuesta devuelve `access-control-allow-origin: https://osvaldomanan.github.io`.
- **Formato:** JSON de ArcGIS, o GeoJSON con `f=geojson`, que Leaflet carga directo. También hay MapServer para teselas.

| Capa | URL de consulta (probada) | Resultado Rengo |
|---|---|---|
| Plan Regulador Comunal Rengo (zonificación) | `.../IPT/PRC_OHiggins/FeatureServer/37/query?where=1=1&outFields=*&f=geojson` | 48 zonas. Ejemplos: "ZH4 Zona Prat-Condell", "ZH5 Zona La Isla", "ZR1 Zona de Restricción por Borde de Río", con usos permitidos y prohibidos; `CUT='06115'` |
| Catastro de campamentos 2026 | `.../Catastros/Catastros_campamentos/FeatureServer/1/query?where=UPPER(COM)='RENGO'&outFields=NOM,HOGARESCAT,EST&f=json` | 5 campamentos, por ejemplo "Toma Tricolor" (72 hogares, vigente) y "Río Claro II" (21 hogares) |
| Catastro Nacional de Viviendas Sociales | `.../Catastros/Catastro_Nacional_Viviendas_Sociales/FeatureServer/0/query?where=CUT='06115'&outStatistics=[sum Total_viviendas]&f=json` | 60 conjuntos con 6.803 viviendas |
| Subsidios DS49 (proyectos habitacionales) | `.../Subsidios/Subsidios_DS49/FeatureServer/0/query?where=COMUNA='RENGO'&outFields=NOM_PROY,AGNO_INICIO,ULT_EST_OB,N_VIV&f=json` | 5 proyectos, por ejemplo "Villa María IV" (40 viviendas, 2024, terminado) |

- **Otras capas sin probar con Rengo:** `Catastros/Catastro_de_parques_urbanos`, `Catastros/Áreas_Verdes_MINVU_INE_2023`, `IPT/Limites_Urbanos`, `IPT/IPT_AREA_RIESGO`, `IPT/Patrimonio`, `Subsidios/Subsidios_DS19`, `Subsidios/Subsidios_DS10`, `Subsidios/Subsidio_DS_27`.
- **Actualización:** irregular. Los campamentos se actualizan con cada catastro (2019, 2022, 2024, 2026); el PRC cambia cuando se modifica el plan.
- **Uso en el portal:** el mapa de ordenamiento territorial (zonificación PRC) y la sección Vivienda (campamentos, viviendas sociales, subsidios).

---

## 3. IDE MINAGRI / CIREN: ArcGIS REST y WMS [PROBADO]

- **Institución:** Ministerio de Agricultura (IDE MINAGRI, operada por CIREN). Los datos de incendios vienen de CONAF.
- **Base:** `https://esri.ciren.cl/server/rest/services/IDEMINAGRI`. Las capas también se publican como WMS en `.../MapServer/WMSServer`.
- **Clave:** no.
- **CORS:** sí (refleja el Origin).
- **Formato:** JSON / GeoJSON / WMS.

**Incendios forestales, temporada 2024-2025 (CONAF):**
```
https://esri.ciren.cl/server/rest/services/IDEMINAGRI/INCENDIOS/MapServer/0/query?where=UPPER(comuna)='RENGO'&outFields=nombre,fh_inicio,causa_gene,superficie&returnGeometry=false&orderByFields=superficie DESC&f=json
```
- **Resultado:** 35 incendios que suman 59,9 ha. Ejemplos: "El Llano" (19-dic-2024, 10 ha, causa indeterminada), "Las Nieves" (26-ene-2025, 10 ha, intencional), "Pueblo Hundido" (6-abr-2025, 6,4 ha).
- **Campos:** superficie quemada por tipo de vegetación (pino, eucalipto, matorral, pastizal, agrícola), causa general y específica, coordenadas UTM.

**Otras capas:**
- **Catastro frutícola de O'Higgins:** `CATASTRO_FRUTICOLA/MapServer/7` (agroindustrias, CIREN 2024). `where=UPPER(desccomu)='RENGO'` devuelve `count: 13`.
- **Límites comunales:** `LIMITES_ADMINISTRATIVOS_MINAGRI/MapServer/9`.
- **Sin probar con Rengo:** `CENSO_AGROPECUARIO`, `INFRAESTRUCTURA_RIEGO`, `PROPIEDADES_RURALES`, `QUEMAS_CONTROLADAS`, `PROGRAMAS_INDAP`, `HUMEDALES`, `EROSION`.

- **Actualización:** por temporada (incendios) o por catastro (frutícola). No es información en tiempo real.
- **Uso en el portal:** sección Medio ambiente / Riesgos (mapa de incendios por temporada) y sección Economía rural / Agroindustria.

---

## 4. Open-Meteo: clima, histórico, calidad del aire y caudal [PROBADO]

Open-Meteo no es una institución pública chilena. Se usa como reemplazo práctico de la DMC, que exige registro y token.

- **Clave:** no, para uso no comercial con un límite de unas 10.000 llamadas al día.
- **CORS:** `*`.
- **Formato:** JSON.
- **Coordenadas usadas:** Rengo urbano, lat −34.4067, lon −70.8583.

| API | URL | Resultado |
|---|---|---|
| Pronóstico | `https://api.open-meteo.com/v1/forecast?latitude=-34.4067&longitude=-70.8583&current=temperature_2m,relative_humidity_2m,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=America/Santiago` | Ahora 20,5 °C y 65 % de humedad. 08-12: máx. 25,7 °C / mín. 14,3 °C. 09-12: 2,2 mm |
| Histórico (ERA5) | `https://archive-api.open-meteo.com/v1/archive?latitude=-34.4067&longitude=-70.8583&start_date=2025-01-01&end_date=2025-12-31&daily=precipitation_sum,temperature_2m_mean&timezone=America/Santiago` | Lluvia 2025: 533,9 mm. Temperatura media: 15,2 °C |
| Calidad del aire (CAMS) | `https://air-quality-api.open-meteo.com/v1/air-quality?latitude=-34.4067&longitude=-70.8583&current=pm2_5,pm10,us_aqi` | PM2,5 de 10,0 µg/m³; PM10 de 12,9; AQI-US 54 |
| Caudal (GloFAS) | `https://flood-api.open-meteo.com/v1/flood?latitude=-34.40&longitude=-70.86&daily=river_discharge` | 0,27 m³/s (celda del modelo; referencial) |

- **Actualización:** cada hora (pronóstico), diaria (histórico).
- **Uso en el portal:** un widget de clima en la portada; la sección Medio ambiente / Cambio climático (serie de lluvia y temperatura); una alerta de calidad del aire en invierno.

---

## 5. Censo 2024 por manzana y Catastro de campamentos (ArcGIS Online) [PROBADO]

- **Origen:** las capas están en ArcGIS Online, publicadas por la cuenta `solutions_EsriChile`, con datos del INE y del MINVU. **No son servicios oficiales del INE.** Las capas del INE en ArcGIS (por ejemplo `LIMITE_COMUNA`) devolvieron "Token Required".
- **Base:** `https://services.arcgis.com/r7t1P5pnkoOLRdhr/arcgis/rest/services`
- **Clave:** no.
- **CORS:** `*`.
- **Formato:** JSON / GeoJSON. Permite estadísticas en el servidor (`outStatistics`).

**Microdatos Censo 2024:** `Microdatos_Censo_2024/FeatureServer`, capas 0 Manzanas, 1 Manzanas-entidades, 2 Aldeas, 3 Zonas censales, 4 Distritos. Cada una trae unos 230 indicadores: personas, edades, migrantes, escolaridad, empleo, hacinamiento, déficit cuantitativo, materialidad, agua, internet, etc.
```
.../Microdatos_Censo_2024/FeatureServer/0/query?where=CUT=6115&outStatistics=[{"statisticType":"sum","onStatisticField":"n_per","outStatisticFieldName":"per"}]&f=json
```
- **Resultado:**
  - Capa 0 (manzanas): 894 manzanas, 55.918 personas, 19.645 hogares, 21.771 viviendas, 2.689 inmigrantes.
  - Capa 1 (entidades rurales): 7.249 personas.
  - Las capas 0 y 1 suman 63.167 personas, frente a 63.620 del total oficial. La diferencia corresponde a la población dispersa. La capa 2 (Aldeas) se superpone con las anteriores y no debe sumarse.

**Catastro de campamentos:** `Catastro_Campamentos/FeatureServer/0`, con `where=CUT_C=6115`. Devuelve 4 registros. Es menos actual que la capa del MINVU (#2).

- **Actualización:** estática (Censo 2024).
- **Uso en el portal:** mapas coropléticos por manzana o zona censal (hacinamiento, migración, internet, adultos mayores). Pueden complementar o reemplazar la cartografía estática que el portal ya usa.

---

## 6. MINSAL: farmacias y turnos [PROBADO]

- **Institución:** Ministerio de Salud.
- **Endpoints:**
  - `https://midas.minsal.cl/farmacia_v2/WS/getLocales.php` (todas las farmacias)
  - `https://midas.minsal.cl/farmacia_v2/WS/getLocalesTurnos.php` (farmacias de turno del día)
- **Clave:** no.
- **CORS:** `*`.
- **Formato:** JSON, aunque se sirve con content-type `text/html`; `fetch().then(r=>r.json())` funciona igual.
- **Filtro:** en el cliente, por `comuna_nombre == "RENGO"` (`fk_comuna` 163 en esta API).
- **Resultado:** 5 farmacias en Rengo (Cruz Verde ×2, Med, Farmacia Rengo, Dr. Simi). Turno del 08-12-2026: "Farmacia Dr Simi", Urriola 215, con lat/lng.
- **Actualización:** diaria (turnos).
- **Uso en el portal:** widget "Farmacia de turno hoy" en la portada o en Salud, y puntos en el mapa.

---

## 7. INE.Stat: SDMX [PARCIAL]

- **Endpoints:**
  - Estructura: `https://stat.ine.cl/restsdmx/sdmx.ashx/GetDataStructure/ALL` (XML, CORS `*`, lista 381 datasets)
  - Datos: `https://stat.ine.cl/SDMX-JSON/data/<DATASET>/all/all`
- **Clave:** no.
- **Resultado:** el catálogo trae ENE (desempleo), ESI (ingresos), estadísticas ambientales, etc. **No tiene desagregación comunal.**
- **Problema:** la consulta de datos con `startTime` devolvió un error 500 / 400 del servidor.
- **Uso en el portal:** contexto regional, por ejemplo la tasa de desempleo de O'Higgins junto a los datos comunales. Prioridad baja.
- **Otros servicios del INE:** el geoportal del INE no tiene un endpoint público sin token. Para cartografía conviene usar #5.

---

## 8. BCN SIIT: Reporte Comunal de Rengo [PROBADO, HTML]

- **Institución:** Biblioteca del Congreso Nacional.
- **URL:** `https://www.bcn.cl/siit/reportescomunales/comunas_v.html?anno=2026&idcom=6115`. También responde para `anno` 2025, 2024 y 2018, así que hay serie histórica.
- **Clave:** no.
- **CORS:** no. Además el servidor exige un User-Agent: sin él devuelve el cuerpo vacío.
- **Formato:** HTML con tablas. Hay que extraerlas con un scraper.
- **Por qué importa:** cubre justamente las fuentes que no tienen API usable (SINIM, CEAD, SII, MINEDUC, CASEN/BIDAT, Servel, DEIS, FONASA).
- **Valores de Rengo extraídos:**
  - Censo 2024: 63.620 hab. (2017: 58.825; +8,2 %). Hombres 30.925 / mujeres 32.695. Índice de masculinidad 94,6.
  - CASEN 2024: pobreza por ingresos 19,7 %; multidimensional 17,0 %.
  - SII, empresas micro: 2.607 / 2.742 / 2.771 (2022 / 2023 / 2024).
  - MINEDUC, matrícula municipal: 9.370 (2023) y 9.552 (2025). Subvencionada: 4.303 y 4.483.
  - SINIM, ingreso municipal total percibido: M$16.843.049 / 17.779.009 / 20.766.879 (2023 / 2024 / 2025). El FCM representa entre el 52 % y el 56 % del ingreso total.
  - CEAD, tasa de denuncias por delitos contra la vida o integridad (por 100 mil hab.): 1.500,4 / 1.509,4 / 1.449,4 (2023 / 2024 / 2025). VIF: 659,8 / 729,6 / 756,4.
- **Actualización:** anual (edición del reporte de cada año).
- **Uso en el portal:** un GitHub Action anual o mensual que lea el HTML, extraiga las tablas a `data/bcn_rengo_<año>.json` y alimente los indicadores de SINIM, CEAD, SII y educación con su fuente indicada.

---

## 9. SEA: SEIA, proyectos en evaluación ambiental [PROBADO]

- **Institución:** Servicio de Evaluación Ambiental.
- **Endpoint:** es el backend del buscador público, que usa POST.
```
POST https://seia.sea.gob.cl/busqueda/buscarProyectoResumenAction.php
body: selectComuna=1196&offset=1&limit=50&orderColumn=FECHA_PRESENTACION&orderDir=desc
```
  El id de Rengo en el SEIA es `1196`.
- **Clave:** no.
- **CORS:** no. Hay que bajarlo de forma periódica.
- **Formato:** JSON en codificación ISO-8859-1.
- **Resultado:** `totalRegistros: 304`, con una inversión total informada de 3.741,7 MMUS$. Los más recientes:
  - 14/05/2026, DIA "Parque Fotovoltaico Bastián Solar" (en calificación, 90 MMUS$).
  - 20/04/2026, DIA "Mejoramiento y Ampliación Ruta 5 Sur…" (398,5 MMUS$).
  - 23/02/2026, EIA "Parque Fotovoltaico y Sistema BESS Chanqueahue" (227 MMUS$).
  - 22/07/2025, DIA "Ampliación Planta de Tratamiento de Aguas Servidas de Rengo" (aprobado).
- **Precaución:** el endpoint no está documentado como API pública, así que puede cambiar sin aviso. El campo `TITULAR` solo contiene razones sociales.
- **Actualización:** diaria.
- **Uso en el portal:** sección Medio ambiente / Inversión privada, con una línea de tiempo de proyectos energéticos y viales. Conviene un Action semanal que genere `data/seia_rengo.json`.

---

## 10. Mercado Público / ChileCompra [PROBADO / PARCIAL]

- **Institución:** Dirección ChileCompra.
- **Identificadores:** la Municipalidad de Rengo es el **organismo 2775** (RUT institucional 69.081.200-2). En OCDS, la unidad compradora SECPLAC tiene el id `CL-MP-3764`.

**a) API OCDS, sin ticket [PROBADO]:**
- Licitación: `https://api.mercadopublico.cl/APISOCDS/OCDS/tender/2775-7-LE26`
- Adjudicación: `.../OCDS/award/2775-7-LE26`
- Listado mensual: `https://api.mercadopublico.cl/APISOCDS/OCDS/listaOCDSAgnoMes/2025/11/0/1000`. En 2025-11 trae 9.748 procesos de todo el país y **no se puede filtrar por comprador**; hay que recorrerlo y filtrar los ocid que empiecen con `ocds-70d2nz-2775-`.
- **Resultado:** la licitación "Contratación de servicios personales especializados… Contador Público y Auditor" tiene un monto estimado de CLP 20.750.000, estado active y un período del 13 al 23-01-2026.
- **CORS:** no. Sirve para descarga periódica.
- **Precaución:** `parties` incluye nombres de contactos (datos personales). Hay que descartarlos al generar el JSON.

**b) API v1** (`https://api.mercadopublico.cl/servicios/v1/publico/licitaciones.json?CodigoOrganismo=2775&ticket=…`) [PARCIAL]:
- Sin ticket responde `{"Codigo":203,"Mensaje":"Ticket no válido."}`.
- Tiene CORS (refleja el Origin), pero exige un **ticket**, que es gratuito y se pide con ClaveÚnica. No se solicitó.
- Igual no conviene poner el ticket en un sitio estático. Es mejor usarlo en un GitHub Action con un secret.

**c) Descargas masivas [LEÍDO / solo HEAD]:**
- Licitaciones: `https://transparenciachc.blob.core.windows.net/lic-da/AAAA-MM.zip` (2025-11: 15 MB).
- Órdenes de compra: `https://transparenciachc.blob.core.windows.net/oc-da/AAAA-MM.zip` (unos 108 MB, actualizado a diario).
- Ambas responden 200 sin CORS.

- **Uso en el portal:** sección Gestión municipal / Transparencia, con las licitaciones del año, los montos y su estado.

---

## 11. MINEDUC: Datos Abiertos [PARCIAL]

- **Archivos:**
  - Directorio oficial de establecimientos: `https://datosabiertos.mineduc.cl/wp-content/uploads/2026/12/Directorio-EE-oficial-2026.rar`
  - Resumen de matrícula: `https://datosabiertos.mineduc.cl/wp-content/uploads/2026/10/Resumen-de-Matricula-EE-2026.rar` (730 KB)
- **CORS:** `*`. Aun así, el formato **RAR** no se puede abrir cómodamente en el navegador.
- **Clave:** no.
- **Resultado:** no se descargó. La matrícula de Rengo está en BCN (#8). El catálogo datos.gob.cl solo enlaza estos archivos, sin DataStore.
- **Actualización:** anual. El directorio sale en diciembre y la matrícula en octubre.
- **Uso en el portal:** un Action anual que descomprima el RAR, filtre `COD_COM_RBD = 6115` y genere `data/establecimientos_rengo.geojson` (con lat/lon) y `data/matricula_rengo.json` para la sección Educación.

## 12. SII: estadísticas de empresas por comuna [PARCIAL]

- **Archivos:**
  - `https://www.sii.cl/sobre_el_sii/empresas/PUB_COMU_RUBR.xlsb` (17 MB, actualizado el 02-11-2026)
  - `PUB_COMU.xlsb`, `PUB_TRAM5_COMU.xlsb`, `PUB_COMU_ACT.xlsb`, etc.
  - Todo junto: `EMPRESAS.zip` (310 MB)
- **Clave:** no. **CORS:** no.
- **Formato:** XLSB. Se procesa en un Action con `pyxlsb` o `pandas`.
- **Actualización:** anual (noviembre).
- **Uso en el portal:** sección Desarrollo económico (empresas, ventas y trabajadores por rubro). Como alternativa más simple, las cifras resumidas están en BCN (#8).

## 13. Servel [PARCIAL]

- La página de resultados `https://elecciones.servel.cl/` carga ZIPs con JSON: `config.zip` (937 B) y `territorios.zip` (527 KB, de 2026-01-17).
- Responden 200, sin CORS y sin documentación.
- No hay un API público documentado. Los resultados históricos se publican en Excel en servel.cl.
- La participación de Rengo está resumida en BCN (#8).
- **Uso:** sección Participación ciudadana. Prioridad baja.

## 14. CEAD (Subsecretaría de Prevención del Delito) [PARCIAL]

- El sitio se mudó a `https://cead.minsegpublica.gob.cl/estadisticas-delictuales/`. El dominio antiguo `cead.spd.gov.cl` ya no resuelve.
- Los datos salen de un AJAX interno por POST (`.../data/get_estadisticas_delictuales.php`) que devuelve **HTML**. El código de Rengo es 6115.
- Ese endpoint interno no se probó: no es una API pública y podría violar los términos de uso del sitio.
- **Recomendación:** usar las tasas que publica BCN (#8) o la descarga Excel oficial del CEAD, actualizándolas de forma trimestral o anual.

## 15. SINIM (SUBDERE) [PROBADO: falla]

- `www.sinim.gob.cl` y `datos.sinim.gob.cl` presentan un certificado de un WAF de Huawei Cloud (`CN=cn-north-4-WAF-Service`), y la verificación TLS falla. `sinim.gob.cl` presenta un certificado `*.sinim.gov.cl` (es decir, de otro dominio).
- No se desactivó la verificación TLS, así que no hay datos.
- **Recomendación:** tomar las cifras de SINIM vía BCN (#8). Otra opción es descargar a mano las planillas de `datos_municipales` y versionarlas como JSON.

## 16. Consejo para la Transparencia [PROBADO: falla]

- `https://www.portaltransparencia.cl/PortalPdT/opendata` incrusta `https://opendata.portaltransparencia.cl/dataset`, un CKAN.
- La API (`/api/3/action/package_search`) devolvió **403 Forbidden** a curl. `datos.cplt.cl` también da 403.
- No se forzó el acceso.

## 17. BIP: Banco Integrado de Proyectos (MDSF) [PROBADO: sin API]

- `https://bip.ministeriodesarrollosocial.gob.cl/bip2-trabajo/` es una aplicación JSF/PrimeFaces con sesión. No tiene API ni CORS.
- **Alternativa:** el dataset DIPRES (#1b) entrega por comuna el código BIP, el nombre y el devengado mensual. Se puede enlazar a la ficha BIP usando el código.

## 18. Indicadores económicos [PARCIAL]

- **CMF:** `https://api.cmfchile.cl/api-sbifv3/recursos_api/uf?formato=json` tiene CORS `*`, pero exige **API key** (sin ella responde "API key no ha sido suministrada"). La key es gratuita, pero no se pidió.
- **Banco Central (SIETE REST):** `https://si3.bcentral.cl/SieteRestWS/SieteRestWS.ashx?...` exige usuario y clave; sin ellos devuelve `null`.
- **mindicador.cl** (servicio no oficial): desde la red de prueba, la conexión fue reseteada (`SSL_ERROR_SYSCALL`).
- **boostr.cl** (servicio no oficial): `https://api.boostr.cl/economy/indicators.json` tiene CORS `*` y funciona. Devolvió UF 41.495,04 (08-12-2026), dólar 1.035,9, UTM 72.802 e IPC 0,6 %.
- **Uso:** valores de UF/UTM para convertir montos en las secciones de presupuesto. No son datos de Rengo.

## 19. Clima e hidrología oficiales [LEÍDO / PROBADO: falla]

- **DMC:** `climatologia.meteochile.gob.cl/application/servicios/` respondió HTTP 500. Sus servicios exigen registro (usuario y token).
- **DGA (SNIA, caudales):** `snia.mop.gob.cl/BNAConsultas/reportes` respondió 403. No hay API abierta.
- **Recomendación:** usar Open-Meteo (#4). Los registros oficiales del Río Claro (DGA) se pueden bajar manualmente una vez al año.

## 20. Registro Social de Hogares y SERNATUR [LEÍDO]

- **RSH:** no existe un API público, y los datos individuales están protegidos. Los agregados comunales aparecen en BIDAT (MDSF) y CASEN. La pobreza de Rengo se obtiene vía BCN (#8).
- **SERNATUR:** en datos.gob.cl solo hay datasets de 2015 (registros de restaurantes, artesanía y transporte turístico), sin registros de Rengo. No se encontró un API vigente.

---

## Arquitectura recomendada para el portal

1. **Llamadas directas desde el navegador**, porque tienen CORS y no piden clave: #1 (datos.gob.cl), #2 (MINVU), #3 (CIREN), #4 (Open-Meteo), #5 (Censo ArcGIS) y #6 (farmacias). Conviene usar `fetch` con un respaldo al JSON estático cuando falle, porque los servicios públicos se caen o cambian.
2. **Un GitHub Action programado** (`on: schedule`) que escriba en `/data/*.json` y haga commit:
   - semanal: SEA (#9), Mercado Público OCDS (#10), recurso DIPRES del mes (#1b);
   - anual: BCN (#8), MINEDUC (#11), SII (#12).
   - El ticket de ChileCompra, si se obtiene, va en `secrets`.
3. **Advertencia sobre los runners:** los runners de GitHub tienen IP en EE.UU. Algunos sitios .gob.cl (SINIM, el portal de transparencia, DGA) bloquean o fallan incluso desde Chile, así que hay que probar desde el runner antes de depender de ellos.
4. **Fuente y fecha visibles:** cada widget debe mostrar la fuente, la fecha de actualización y el código CUT 06115. En el dataset DIPRES Rengo aparece como `Comuna Destino = 15` con `Region Destino = 06`; en el SEIA, como `1196`; en farmacias, como `163`.
