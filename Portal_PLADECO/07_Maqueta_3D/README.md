# Maqueta 3D de la comuna de Rengo

Creador: Osvaldo Mañán.

Prototipo del 25-12-2026. `maqueta_3d_rengo.html` funciona sin internet: lleva dentro three.js r147, las tipografías y los datos.

- Se regenera con `python3 scripts/armar.py`. Lee `../06_Mapa_3D/datos` y `../censo2024-manzanas.json`; también lee `datos/`, que se baja con `python3 scripts/descargar.py edificios` y `calles`.
- Parámetros en la dirección: `#vista=comuna|rengo|centro|rosario|esmeralda|valle|cordillera|arriba`, `exag=1` a `3`, `gente=1`, `curvas=1`, `ui=0`.
- Movimiento (`scripts/mover.js`): arrastre, rueda, mando en pantalla y teclado. `#…&ir=n` cambia de mapa sin volver a cargar la maqueta; lo usa el portal.
- Luz y sombra (`scripts/sombra.js`, `LDIA` y `LNOR` en `plantilla.html`): la sombra de contacto solo actúa en la vista de paisaje y de cerca, nunca sobre planes ni datos; no se usa en celulares y es lo primero que se apaga en equipos lentos.
- Ciudad de cerca (en `plantilla.html`): fachadas y techos en `edificios()`, veredas y demarcación en el bloque de calles, y nombres por importancia en `nombres()`. Son dibujos de referencia y solo aparecen en la vista de paisaje: con planes o datos encendidos se usa el aspecto y los nombres de siempre.
- Terreno (en `plantilla.html`): `toda()` encuadra la comuna completa; `CORTE` dibuja el borde lateral (decorativo, salvo las líneas de 500 m); la roca y la bruma de la cordillera solo aparecen en paisaje (`atE.x`); `uS.rel` enciende el sombreado de relieve bajo planes y mapas que pintan el suelo, y modula la luz sin cambiar el color del dato.
- Interfaz (en `plantilla.html`): `plega()` pliega el panel en computador (clase `ple`; parte plegado bajo 1.100 px de ancho) y `--pd` da su ancho; `grupos()` cuenta las capas visibles de cada grupo; `masV()` abre «Más vistas». En celular se mantiene el panel inferior.
- Foco en lo elegido: la forma del lugar va en una máscara que usan los materiales para bajar el tono del resto. Usa el contorno publicado cuando existe; si solo hay un punto, dibuja un círculo que no representa el predio. Con datos, planes, Decidir y de noche solo actúan el borde y el nombre.
- Modo limpio (botón `#lim`): oculta los paneles. Con una capa de datos encendida el panel se mantiene, para no perder la leyenda ni la fuente.
- Técnicas de luz y sombra adaptadas a three.js r147 a partir de las guías threejs-skills de CloudAI-X (licencia MIT); no se copió código.
- Para sumar una capa: agregar sus datos en `armar.py`, su grupo en `GR` y una fila en `CAP` dentro de `scripts/plantilla.html`.

Límites: las alturas son aproximadas (puntos cada 100 m); la altura de manzanas y edificios es de referencia; las casas son 36.308 contornos de Google Open Buildings v3 (CC BY 4.0; confianza mínima 0,75, elegida porque encuentra 722 de los 797 edificios de OpenStreetMap), con posibles errores y omisiones; el límite comunal es de referencia y no tiene valor legal.

`datos/edificios_google.csv` (29 MB) queda fuera del repositorio por `.gitignore`.

## Puntos clave, plan regulador y proyectos

- `datos/puntos_clave.json`: textos, orden y vista de cada punto clave. Se edita a mano y luego se corre `python3 scripts/armar.py`.
- `datos/prc_minvu.geojson` y `datos/limite_urbano_minvu.geojson`: MINVU, IDE (`IPT/PRC_OHiggins`, capa 37, e `IPT/Limites_Urbanos`), consultados el 25-12-2026. Son referenciales y la fuente no indica si incluye las últimas modificaciones.
- Proyectos: `subdere-data.js` y `subdere-geo.json` del portal (71 de 110 con lugar). El alto de la columna sigue la raíz del monto.
- Colegios: `educacion-rengo.json` (Mineduc). Salud: `calor-mayores.json` (DEIS).
- Enlaces directos: `#prc=1`, `#punto=4`, `#punto=1&exponer=1`.
- Los siniestros de tránsito no se usan: 86 de los 905 registros comparten una misma coordenada, probable ubicación por defecto.

## Planes desagregados, espacios públicos y enlaces

- `pri_minvu.geojson` y `pri_riesgo_minvu.geojson`: Plan Regulador Intercomunal Río Claro (MINVU, `IPT/PRI_OHiggins`, capas 1 y 0). Las hectáreas dentro de la comuna se calculan con una grilla de 100 m: son aproximadas.
- `patrimonio_minvu.geojson`: inmuebles de conservación (MINVU, `IPT/Patrimonio`, capa 0). La maqueta no muestra nombres de personas particulares.
- `lugares_osm.json`: Municipalidad (contorno y 5 pisos), plazas, estadios, Carabineros, Bomberos y otros (OpenStreetMap, ODbL).
- Espacios públicos: `ICT_ESPACIOS` de `../index.html`; se vuelve a leer cada vez que se corre `armar.py`.
- `datos/paginas.json`: página del portal que se abre desde cada tipo de lugar. Admite claves puntuales, como `zona:ZI1` o `espacio:12`.

## Dónde falta invertir y ficha por sector

- **Dónde falta invertir** (`#invertir=1`): los espacios deficientes o críticos del catastro, con la población y los proyectos SUBDERE a menos de 400 m en línea recta. La distancia (`RAD`) y las palabras que definen un proyecto de espacio público (`PUBL`) están en `scripts/armar.py`. Veredas y redes se informan aparte. No se usan proyectos ubicados solo por localidad.
- **Registros repetidos** (`DUP` en `armar.py`): la Medialuna figura dos veces en el catastro (registros 56 y 63) y se cuenta una sola vez, por confirmación del equipo el 25-12-2026. Por eso hay 64 espacios en 65 registros.
- **Población a 400 m**: suma las manzanas y aldeas cuyo centro queda dentro del radio. No se debe sumar entre espacios.
- **Ficha por sector** (`#sector=Rosario`): localidades del Censo 2024 con 100 personas o más. Colegios, salud, espacios y proyectos se asignan por el polígono censal que los contiene o, si caen en una calle, por el más cercano. Los que nombran otra localidad se corrigen en `OTRA` (`scripts/armar.py`): el colegio de Apalta y dos proyectos de Apalta y Naicura figuraban en Esmeralda.
- Los porcentajes usan las mismas definiciones que «¿Dónde invertir primero?» del portal.
- Las hojas se imprimen en tamaño carta con el botón «Imprimir o guardar PDF».

## Panel en tres pestañas (25-12-2026)

- Diseño previo en Claude Design: «Maqueta 3D de Rengo · panel en tres pestañas».
- **Explorar**: espacios públicos por estado, lugares, territorio y «Más opciones» (nombres, relieve, colores del suelo y fuentes). **Planes**: comunal, intercomunal o áreas de riesgo; con «Sumar» se superpone otro. **Decidir**: dónde falta invertir, ficha por sector y proyectos.
- Cada pestaña lleva el mapa a su vista (`abrePes` en `plantilla.html`). Las columnas de inversión y las de proyectos no se muestran a la vez.
- Para sumar una capa: una fila en `CAP`, con `l` (lugares), `t` (territorio) o `n` (más opciones), y su grupo en `GR`.
- En celular las pestañas quedan abajo y el panel sube desde ahí.

## Lugares conocidos y sombras (25-12-2026)

- `datos/hitos_osm.json`: contorno de 15 lugares (basílica, parroquia de Rosario, estaciones, teatro, mercado, gimnasios, bomberos, estadio y medialunas), de OpenStreetMap (ODbL). `alto` es una referencia en metros, no una medición. `armar.py` quita los rectángulos de Google que caen dentro.
- La basílica y los demás edificios del centro se modelan en `scripts/modelos_foto.js` con proporciones estimadas a partir de fotografías; no son un levantamiento.
- «Sombras según la hora» calcula la posición del sol en Rengo para el 21 de junio, septiembre y diciembre, en hora de Chile. No considera nubes, y el alto de casas y árboles es de referencia: sirve para orientar, no para un estudio de sombra.

## Qué queda cerca de cada casa (25-12-2026)

- Pestaña **Decidir** (`#cerca=escuela`, `#cerca=salud`, `#cerca=plaza`). Pinta cada manzana o aldea según la distancia a pie al servicio más cercano; al tocar una manzana se ven las tres distancias.
- Cálculo en `scripts/cercania.py`: red de calles y sendas de OpenStreetMap (`calles_osm.json`, `peatonal_osm.json` y las vías del portal), sin autopistas, caminos agrícolas ni accesos cerrados al público («access=no»). Se unen los cortes del dibujo de menos de 15 m. La distancia de cada manzana es la de su casa del medio.
- Escuelas: establecimientos con enseñanza básica regular (Mineduc), sin el aula hospitalaria. Se cuentan niños de 0 a 13 años. Salud: hospital, CESFAM, postas y urgencias (DEIS). Plazas: parques de OpenStreetMap, medidos hasta su borde, más las plazas y parques del catastro de 2026.
- Tramos: 400, 800 y 1.600 m, a unos 80 m por minuto.
- Límites: no considera cupos, horarios, veredas ni pendientes; pueden faltar plazas rurales, y las calles privadas cuentan como transitables. Quedan fuera 7.249 personas que el Censo registra fuera de las manzanas y aldeas del mapa.

## Qué hay en zonas de riesgo (25-12-2026)

- Pestaña **Planes**, «Áreas de riesgo» (`#riesgo=1`): cada riesgo muestra su fuente. Al elegir inundación o remoción se listan los colegios, centros de salud, espacios públicos y personas dentro, con hoja para imprimir.
- Áreas: Plan Regulador Intercomunal Río Claro (AR-1 y AR-2). Casi no marca áreas dentro de los límites urbanos (unas 17 ha en Rengo): que un lugar no aparezca no significa que esté libre de riesgo.
- Personas: se reparten según la parte de las construcciones de cada manzana o aldea que queda dentro. No incluye a quienes viven en construcciones fuera de esas manzanas, por lo que la cifra real es mayor.
- Incendio forestal (`#riesgo=incendio`): `datos/amenaza_incendio_conaf.png`, Análisis Nacional de Amenaza por Incendios Forestales de CONAF (2024), leído del servicio «Amenaza IIFF Nacional» de SENAPRED el 25-12-2026. Celdas de 10 m, UTM 19 sur; valores 0 nula, 1 baja, 2 media, 3 alta, 4 muy alta. En el mapa se ven solo alta y muy alta, simplificadas a unos 30 m. El servicio no rotula los números: se asignaron según las cinco clases del informe de CONAF.
- Riesgo junto a las viviendas: `datos/interfaz_conaf_rengo.json`, cifras de CONAF para Rengo. Su servicio público no entrega el contorno de las zonas.
- En incendio forestal no se estiman personas ni se listan colegios: cada celda mide 10 m, y casi toda la ciudad queda cerca de alguna vegetación, de modo que el resultado alarmaría sin orientar.
- Cada riesgo muestra su fuente, con enlace, en el panel y en la hoja impresa. No quitarla.
- Los lugares son puntos: si están a 50 m o menos del borde, se indica la distancia y conviene revisarlos en terreno.

## Accidentes y obras por calle (25-12-2026)

- Se abre con `#accidentes=1`. Cruza los accidentes de tránsito 2020-2024 (CONASET y Carabineros de Chile, `../seguridad-vial.json`) con 27 obras y trabajos que nombran una calle.
- `datos/obras_calles.json`: obras tomadas de la Cuenta Pública 2025 (páginas indicadas en cada una), el Banco Integrado de Proyectos 2026 y SUBDERE. Cada una lleva estado, monto si se conoce, código y fuente. Cuatro proyectos para varios sectores van aparte (`sin_calle`).
- `scripts/calles_accidentes.py` escribe `datos/calles_accidentes.json`. Un accidente cuenta para una calle si está a 25 m o menos de su eje; en una esquina cuenta para las dos. El color de cada tramo indica los accidentes de esa calle a 75 m o menos.
- De 905 registros se usan 817. Se excluyen 86 que comparten una misma coordenada (esquina de Riquelme con Colo-Colo; 72 son de 2020), porque no se sabe dónde ocurrieron, y 2 sin ubicación.
- Límites: no considera el flujo de vehículos, así que no mide peligrosidad. Los accidentes son de 2020-2024 y las obras de 2025-2026, por lo que no muestra el efecto de las obras. «Sin obra encontrada» significa que las fuentes revisadas no nombran esa calle. Los colectores de aguas lluvias no son una obra de seguridad vial y su ficha nombra calles, no tramos.

- Vista por colegio (`#accidentes=colegios`): accidentes a 200 m o menos, en línea recta, del punto de cada establecimiento (Mineduc). Los radios se cruzan en el centro, así que las filas no se suman. No indica si participaron estudiantes ni si fue en horario escolar.
- Cada calle y la lista de colegios tienen una ficha para imprimir, con años, tipos de accidente, obras y fuentes. Avenida Riquelme y Colo-Colo llevan una nota: les falta parte de los registros.

## Terreno, ciudad y espacios más realistas (26-12-2026)

- `datos/realismo.json` reúne lo que `armar.py` suma al modelo: `S2` y `S2V` (color del suelo, comuna y valle), `VEG` (altura de vegetación), `RZ` (detalle del relieve), `VS` (superficie de cada calle), `AR` y `PT_PAR` (árboles y parques), `SD`, `EP` y `AN` (recintos, espacios del catastro y andenes). Lo generan los guiones de `scripts/realismo/`.
- **De datos:** color del suelo (Sentinel-2, escena del 16-02-2026, 10 m; contiene datos modificados de Copernicus Sentinel 2026), altura de vegetación (Meta y World Resources Institute, CC BY 4.0), ubicación, tamaño y orientación de los edificios (Google Open Buildings v3), trazado y superficie de calles, árboles, plazas y recintos (OpenStreetMap, ODbL; `datos/recintos_osm.json`).
- **De referencia, no medido:** tipo y color de los techos, altura de las casas, ancho de calles y veredas, líneas de la autopista, forma de los árboles, hileras de cultivos, matorral, grano del suelo y ancho del agua. La superficie de una calle es supuesta cuando OpenStreetMap no la registra.
- La pileta, la glorieta y el mobiliario de la Plaza de Armas están donde los registra OpenStreetMap (`datos/mobiliario_osm.json`, 30-12-2026). Los senderos no aparecen: no están en las fuentes abiertas. Falta el plano municipal.
- No se usan imágenes de Google Earth, Google Maps, Esri ni Bing: sus condiciones no permiten copiarlas.
- `datos/sentinel2_rengo_10m.png` y `datos/altura_vegetacion_x8.png` quedan fuera del repositorio por tamaño.

## Cielo, momentos del día y recorrido (26-12-2026)

- Enlaces: `#hora=manana|mediodia|atardecer|noche`, `#recorrido=1`, `#nubes=0` y `#calidad=0|1|2` (fija la calidad; sin él se ajusta sola). Se combinan con los demás, por ejemplo `#vista=centro&hora=noche`.
- En planes, riesgos, accidentes, cercanía, inversión, proyectos y altura por población la luz vuelve siempre a la neutra, aunque se haya elegido otro momento. Lo mismo en las hojas para imprimir. La regla está en `esDato()`: una capa nueva de datos con colores propios debe agregarse ahí, y en `pieImagen()` para que la imagen guardada lleve su leyenda y su fuente.
- **De referencia, no medido:** colores del cielo, nubes, brillo y movimiento del agua, luna, ventanas encendidas y luces de calle (una cada 42 m de calle urbana). No es el catastro de luminarias. La posición del sol sí se calcula, con la fecha elegida en «Sombras según la hora» (por defecto, 21 de diciembre).
- Recorrido aéreo: diez paradas en `PAR`, de unos 83 segundos. Si el equipo pide menos movimiento, cambia de vista sin animar.
- La calidad baja sola si el equipo no llega a 40 cuadros por segundo. El agua y las nubes se detienen tras 45 segundos sin uso (15 en celular).

## Mapas públicos de la comuna (26-12-2026)

- Pestaña «Mapas»: 64 mapas en nueve temas, que se ordenan en `TEMAS` (`scripts/mapas.py`): primero las personas, después la ciudad, el territorio y los cambios. Se enciende uno a la vez, con su leyenda, sus límites y su fuente. Al tocar el terreno se ve qué hay en ese punto.
- Enlaces: `#mapa=<clave>`, `#mapa=<clave>&anio=<año>` en los que cambian con el tiempo y `#presentar=1` para exponerlos uno por uno.
- Los arman `scripts/mapas.py` y `scripts/mapas_tiempo.py`, que llama `armar.py`. Los ocho del 27-12-2026 (MINSAL, MINVU y MOP) los arma `scripts/mapas_instituciones.py` y los depura `scripts/nuevas/instituciones/preparar.py`. Los catorce siguientes, también del 27-12-2026 (seis del Censo 2024 por manzana y ocho de MINVU, MIDESO, MINSAL, CNR, SERNAGEOMIN y SERNATUR), los arma `scripts/mapas_nuevos.py` y los depura `preparar2.py`. Los datos están en `datos/nuevas/` (`naturaleza`, `ciudad`, `tiempo` e `instituciones`); el `ficha.json` de cada carpeta registra fuente, fecha, método, licencia y limitaciones de cada capa.
- **Cálculos propios:** porcentajes, hectáreas y kilómetros dentro de la comuna; pendiente a partir de Copernicus DEM; y «Personas mayores y calor», que cruza el Censo 2024 con la temperatura del suelo. Los cortes de color de calor, pendiente y luces los elegimos nosotros.
- **No se comparan entre sí:** la superficie construida 1985-2015 (celdas completas de 30 m) y la de edificios 2016-2023 (solo techos).
- **Sismos:** la profundidad se dibuja comprimida ocho veces. La vista muestra el pasado; no predice.
- **Licencias:** varios servicios de organismos chilenos no declaran una licencia explícita. Se cita a la institución, como pide IDE Chile. El detalle está en cada `ficha.json`.
- **Sin incluir:** datos de CIREN y del catastro de vegetación de CONAF (falta permiso), geología de SERNAGEOMIN (servidor caído al consultar) y expedientes del SEIA (su sitio no admite lectura automática).

| Tema | Mapa | Clave | Fuente |
|---|---|---|---|
| Personas y hogares | Personas de 60 años o más | `mayores` | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia |
| Personas y hogares | Niñas y niños de 0 a 13 años | `ninez` | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia |
| Personas y hogares | Años de estudio | `escolaridad` | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0) |
| Personas y hogares | Hogares con internet | `internet` | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia |
| Personas y hogares | Viviendas con agua de la red pública | `agua_red` | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia |
| Personas y hogares | Viviendas hacinadas | `hacinamiento` | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia |
| Personas y hogares | Personas mayores y calor | `mayores_calor` | Cálculo propio con INE, Censo 2024 (CC BY-SA 4.0), y USGS y NASA, Landsat 8 y 9 (dominio público): mediana de 18 imágenes de enero y febrero de 2022, 2023, 2025 y 2026 |
| Vivienda y barrios | Viviendas que faltan, 2024 | `deficit` | Ministerio de Vivienda y Urbanismo, déficit habitacional cuantitativo 2024, con datos del Censo 2024 del INE |
| Vivienda y barrios | Vivienda social y proyectos con subsidio | `vivienda_social` | Ministerio de Vivienda y Urbanismo, Catastro Nacional de Viviendas Sociales y registros de subsidios DS19 y DS49 |
| Vivienda y barrios | Barrios del programa Quiero Mi Barrio | `barrios` | Ministerio de Vivienda y Urbanismo, Programa de Recuperación de Barrios |
| Vivienda y barrios | Unidades vecinales | `unidades_vecinales` | Ministerio de Desarrollo Social y Familia, unidades vecinales, servidas por el Ministerio de Vivienda y Urbanismo |
| Vivienda y barrios | Árboles en plazas y áreas verdes | `arbolado_plazas` | Cálculo propio: altura de copas de Meta y World Resources Institute (CC BY 4.0), verdor de Sentinel-2 y catastro de áreas verdes del Minvu |
| Vivienda y barrios | Sombra de árboles por manzana | `sombra_arboles` | Cálculo propio: las mismas fuentes, con manzanas del INE, Censo 2024 (CC BY-SA 4.0) |
| Vivienda y barrios | Dónde plantar primero | `plantar` | Cálculo propio: copas, calor de Landsat 8 y 9, INE, Censo 2024, y catastro del Minvu |
| Vivienda y barrios | Plazas y áreas verdes | `areas_verdes` | Ministerio de Vivienda y Urbanismo, SEREMI, catastro de áreas verdes, cargado en 2020 |
| Salud, educación y servicios | Red de salud y emergencia | `salud` | Ministerio de Salud, establecimientos vigentes a junio de 2026, cuarteles de Bomberos y bases SAMU |
| Salud, educación y servicios | Tiempo al hospital más cercano | `hospital` | Ministerio de Salud, análisis de distancia a hospitales, 2025 |
| Salud, educación y servicios | Farmacias | `farmacias` | Ministerio de Salud, Farmanet, y © OpenStreetMap contributors (ODbL) |
| Salud, educación y servicios | Jardines infantiles y salas cuna | `jardines` | Ministerio de Educación, Centro de Estudios: matrícula 2025 y ubicación 2021 |
| Salud, educación y servicios | Quién entrega el agua potable | `agua_potable` | Dirección de Obras Hidráulicas, MOP (actualización indicada: 30-06-2026), y Superintendencia de Servicios Sanitarios |
| Salud, educación y servicios | Puntos de reciclaje | `reciclaje` | Ministerio del Medio Ambiente, Puntos Limpios. Consultado el 26-12-2026 |
| Caminos y transporte | Caminos según su superficie | `caminos` | Dirección de Vialidad, MOP. Consultado el 26-12-2026 |
| Caminos y transporte | Estado del pavimento, 2019 | `pavimento` | Dirección de Vialidad, MOP, auscultación automatizada de pavimentos |
| Caminos y transporte | Puentes y vehículos por día | `transito` | Dirección de Vialidad, MOP: puentes y Plan Nacional de Censos 2025 |
| Caminos y transporte | Paraderos y estaciones | `transporte` | © OpenStreetMap contributors (ODbL), 26-12-2026 |
| Caminos y transporte | Ciclovías | `ciclovias` | © OpenStreetMap contributors (ODbL) y Ministerio de Obras Públicas, abril de 2025 |
| Caminos y transporte | Bencineras | `bencineras` | © OpenStreetMap contributors (ODbL), contrastado con la Comisión Nacional de Energía |
| Caminos y transporte | Accidentes con personas heridas, por año | `siniestros` | CONASET y Carabineros de Chile, 2020-2024 |
| Invierno, riesgos y obras | Puntos críticos de invierno, 2026 | `puntos_criticos` | Capa «Puntos críticos, invierno 2026» publicada por el Ministerio de Salud, julio de 2026. No indica qué organismo la elaboró |
| Invierno, riesgos y obras | Sumideros y aguas lluvias | `aguas_lluvias` | Ministerio de Vivienda y Urbanismo, catastro de aguas lluvias de O'Higgins, capa «Rengo», actualizada en septiembre de 2026 |
| Invierno, riesgos y obras | Zonas que se inundaron en 2023 | `inundacion_2023` | Capa «Áreas de inundación 2023» publicada por el Ministerio de Salud, actualizada en 2024 |
| Invierno, riesgos y obras | Áreas quemadas, 2000 a 2026 | `quemas` | NASA, MODIS MCD64A1 v6.1 (datos abiertos), febrero de 2000 a octubre de 2026 |
| Invierno, riesgos y obras | Sismos bajo la comuna | `sismos` | Servicio Geológico de Estados Unidos (USGS), catálogo ComCat |
| Invierno, riesgos y obras | Fallas geológicas en estudio | `fallas` | Maldonado y otros (2021), Scientific Data 8:20; Melnick, Maldonado y Contreras (2020), PANGAEA (CC BY 4.0) |
| Invierno, riesgos y obras | Obras y emergencias del MOP | `obras_mop` | Ministerio de Obras Públicas, contratos de obra y emergencias en infraestructura. Consultado el 27-12-2026 |
| Invierno, riesgos y obras | Proyectos SUBDERE | `subdere` | SUBDERE en Línea, Portal Ciudadano de Inversión Local, y banco de asignaciones 2009-2013 |
| Invierno, riesgos y obras | Proyectos del Banco Integrado de Proyectos | `bip` | Ministerio de Desarrollo Social y Familia, Banco Integrado de Proyectos y Registro de proyectos de inversión 2019-2027 (CC Atribución) |
| Agua y riego | Canales de riego | `canales` | Comisión Nacional de Riego, 2020. Servido por la Superintendencia del Medio Ambiente |
| Agua y riego | Bocatomas de los canales | `bocatomas` | Comisión Nacional de Riego, bocatomas, servidas por el Ministerio de Obras Públicas, 2022 |
| Agua y riego | Embalses y estaciones de agua | `estaciones` | Dirección General de Aguas (red hidrométrica) y Dirección de Obras Hidráulicas, MOP |
| Agua y riego | Hacia dónde corre el agua | `subcuencas` | Dirección General de Aguas, Banco Nacional de Aguas. Servido por la Superintendencia del Medio Ambiente |
| Agua y riego | Límites a nuevos derechos de agua | `aguas` | Dirección General de Aguas, actualización de julio de 2026 |
| Agua y riego | Humedales | `humedales` | Ministerio del Medio Ambiente, inventario de humedales, 2024. Servido por la Superintendencia del Medio Ambiente |
| Agua y riego | Glaciares | `glaciares` | Dirección General de Aguas, Inventario Público de Glaciares 2022 |
| Naturaleza, suelo y clima | Qué cubre el suelo | `cobertura` | ESA WorldCover 2021 (CC BY 4.0). Contiene datos modificados de Copernicus Sentinel 2021 |
| Naturaleza, suelo y clima | Qué tan inclinado es el terreno | `pendiente` | Cálculo propio con Copernicus DEM GLO-30. © DLR e.V. 2010-2014 y © Airbus Defence and Space GmbH 2014-2018, provisto por la Unión Europea y la ESA |
| Naturaleza, suelo y clima | Sitios prioritarios de biodiversidad | `biodiversidad` | Ministerio del Medio Ambiente, 2020. Servido por la Superintendencia del Medio Ambiente |
| Naturaleza, suelo y clima | Vegetación natural de cada zona | `ecosistemas` | Ministerio del Medio Ambiente, pisos vegetacionales de Luebert y Pliscoff. Servido por la Superintendencia del Medio Ambiente |
| Naturaleza, suelo y clima | Calor del suelo en verano | `calor` | USGS y NASA, Landsat 8 y 9 (dominio público): mediana de 18 imágenes de enero y febrero de 2022, 2023, 2025 y 2026 |
| Naturaleza, suelo y clima | Calidad del aire | `aire` | Ministerio del Medio Ambiente, SINCA, estación Rengo. Datos de 2017 a 2025 |
| Naturaleza, suelo y clima | Otoño: viñas y huertos en color | `otono` | Contiene datos modificados de Copernicus Sentinel 2025 y 2026 (Sentinel-2) |
| Naturaleza, suelo y clima | Invierno: cordillera con nieve | `invierno` | Contiene datos modificados de Copernicus Sentinel 2025 y 2026 (Sentinel-2) |
| Naturaleza, suelo y clima | Primavera: deshielo | `primavera` | Contiene datos modificados de Copernicus Sentinel 2025 y 2026 (Sentinel-2) |
| Economía, energía y turismo | Atractivos turísticos | `atractivos` | Servicio Nacional de Turismo, atractivos turísticos, servidos por el Ministerio de Obras Públicas en 2025 |
| Economía, energía y turismo | Faenas mineras | `mineria` | Servicio Nacional de Geología y Minería, instalaciones mineras, noviembre de 2025 |
| Economía, energía y turismo | Líneas de alta tensión | `electrica` | Ministerio de Energía, servido por la Superintendencia del Medio Ambiente, y © OpenStreetMap contributors (ODbL) |
| Economía, energía y turismo | Parques solares | `solares` | Contorno: © OpenStreetMap contributors (ODbL). Potencia: Ministerio de Energía, 2024-2025 |
| Economía, energía y turismo | Proyectos con evaluación ambiental | `ambiental` | Superintendencia del Medio Ambiente, registro de resoluciones de calificación ambiental |
| Cómo ha cambiado | Límite urbano consolidado, 1993 a 2022 | `limite_urbano` | Ministerio de Vivienda y Urbanismo, crecimiento urbano, mediciones de 1993, 2002, 2006, 2011, 2017 y 2022 |
| Cómo ha cambiado | Crecimiento de la ciudad, 1985 a 2015 | `crecimiento` | Centro Aeroespacial Alemán (DLR), World Settlement Footprint Evolution (CC BY 4.0) |
| Cómo ha cambiado | Edificios nuevos, 2016 a 2023 | `edificios_nuevos` | Google Research, Open Buildings 2.5D Temporal (CC BY 4.0) |
| Cómo ha cambiado | Pérdida de árboles, 2001 a 2025 | `arboles` | Universidad de Maryland, Global Forest Change v1.13, Hansen y otros (CC BY 4.0) |
| Cómo ha cambiado | Luces de noche, 2014 y 2024 | `luces` | Earth Observation Group, compuestos VIIRS, publicados por el Banco Mundial y la Universidad de Michigan, Light Every Night (abiertos con atribución, ODbL y CC BY 4.0) |

**Decisiones sobre los ocho mapas del 27-12-2026**

- El déficit suma 1.388 viviendas por manzana y sector; el plan usa el total comunal de 1.401. No se cambia ninguna de las dos y el mapa lo explica.
- En el pavimento, si un tramo tiene dos pistas con distinto estado se muestra el peor.
- Los contratos de conservación de caminos van aparte: uno figura «Terminado» con 73,66 % de avance físico, tal como lo informa el MOP.
- Se corrigieron erratas y mayúsculas en nombres de lugares, no los datos.
- No se incluyen capas con datos de personas o situaciones sensibles.

**Decisiones sobre los catorce mapas siguientes (27-12-2026)**

- Censo 2024: se usa `censo2024-manzanas.json`, el mismo archivo del portal, y solo manzanas y sectores con 20 personas o más. Los cortes de color los elegimos nosotros. Las formas se guardan una vez (`D.MP.z`) y cada mapa solo indica el color.
- Aguas lluvias: el estado viene como texto libre, con erratas; se agrupó en bueno, dañado y tapado o sucio. La regla está en `est()` de `preparar2.py`. La fuente no da la fecha de la revisión.
- Zonas con agua en 2023: la publica el Ministerio de Salud, sin autor ni fecha exacta. Es un hecho pasado y el mapa lo dice.
- Límite urbano consolidado: no es el del plan regulador ni se compara con la superficie construida de la DLR. La medición de 2006 repite la de 2002 en la ciudad de Rengo.
- Minería: solo las faenas, sin titulares, polvorines ni campamentos.
- Unidades vecinales: la «R» del código se interpreta como «rural»; falta confirmarlo.
- No se incluyen campamentos, usuarios de programas sociales o agrícolas, denuncias ni daños con datos de contacto de personas.

## Evolución histórica de Rengo

El mapa `historico` muestra los proyectos que nombró cada cuenta pública, de 2007 a 2025, por lugar, año y estado. Los datos los ordena `scripts/mapas_historico.py`, que usa las reglas de `Historico_Gestion_Rengo/12_Scripts/cruce_territorial.py`. La interfaz está en `scripts/historico3d.js`; `armar.py` la inserta en `plantilla.html`. Las cuentas no informan coordenadas: cada punto es un recinto, una calle, un sector o el centro de la localidad, y la ficha lo dice. No se dibujan edificios supuestos.

- Tareas: `tab=loc|cmp|rev|fue`. Sin `tab` abre «Explorar mi localidad».
- Lugar y tiempo: `lugar=loc-rosario` o `lugar=uv-u05`; `modo=hasta|anio|entre`, `anio=2019`, `desde=2015`.
- Comparar: `comparar=anio&a=2016&b=2025`, `comparar=per&a=2010-2017&b=2018-2025`, `comparar=loc&a=loc-rosario&b=loc-esmeralda`.
- Filtros: `dir`, `eje`, `estado`, `tipo`, `fondo`, `alcance`, `precision`, `plan`, `q`, `agrupar`.
- `ids=` lleva los códigos exactos que elige el mapa plano. `ids` vacío muestra cero proyectos.
- `obra=CODIGO` abre la ficha de un proyecto.
- Sin WebGL la página muestra la misma selección en una lista.

## Centro según fotografías y archivo visual (30-12-2026)

- `scripts/modelos_foto.js`: basílica, municipalidad, salón parroquial, teatro, estación y mobiliario de la plaza. La planta es de OpenStreetMap; las alturas y proporciones se estimaron mirando fotografías de Wikimedia Commons, sin copiarlas. Los lados sin foto quedan simples.
- El detalle fino se dibuja a menos de 3 km de la cámara (1,2 km en calidad liviana). No se duplican volúmenes: 37 construcciones de Google que ya están modeladas no se dibujan, pero siguen en los conteos (36.271 dibujadas de 36.308, porque 37 ya están modeladas).
- La altura aumentada baja hasta 1 al acercarse, para que los edificios conserven su proporción. La cámara llega a 50 m; antes, a 350 m.
- `datos/archivo_visual.json`: catálogo de fotografías por lugar. `scripts/archivo_visual.py` lo revisa y `armar.py` lo incluye. Hoy todas están enlazadas y ninguna copiada: falta autorizar su descarga.
- `vistas_calle` en ese archivo: enlaces a Google Street View (13 lugares) y a Mapillary (21, CC BY-SA), revisados el 30-12-2026. Solo se enlazan. Las condiciones de Google no permiten capturar Street View ni calcar formas desde ahí. Google puede cambiar la imagen y su fecha: conviene revisarlas una vez al año.
- Parroquia de Rosario y Mercado Municipal: adaptados de fotografías de Kaart_Local en Mapillary (5-11-2024 y 25-03-2023), CC BY-SA 4.0. Estos dos modelos se comparten con esa misma licencia y la ficha lo indica. No se descargó ninguna foto ni se reproduce el mural del mercado. Condiciones: https://www.mapillary.com/terms, sección 3, y https://creativecommons.org/licenses/by-sa/4.0/deed.es
- Edificios municipales (v45.488): 14 establecimientos educacionales, los CESFAM de Rosario y Oriente y dos gimnasios, en `muniF` de `scripts/modelos_foto.js`. Adaptados de fotografías de Mapillary (Transporte_DSS, Kaart_Local, SolutivaSistemas y Cristian_Adonay_Baeza, CC BY-SA 4.0) y Wikimedia Commons (Aeveraal y Pajarillos, CC BY-SA 3.0 y 4.0); se comparten como CC BY-SA 4.0. En `datos/hitos_osm.json`, `frente` es el punto desde donde se tomó la foto y define qué lado es la fachada; `quita` señala las construcciones de Google que ya están modeladas, que no se dibujan pero siguen en los conteos. Los demás pabellones de esos recintos llevan su contorno de Google, sin detalle. Las fotos se miraron en su sitio; no se descargó ninguna.
- Arbolado (v45.489): `scripts/realismo/arbolado.py CARPETA_TEMPORAL` lee por rangos la altura de copas v2 de Meta y World Resources Institute (puntos de 1 m, CC BY 4.0) y las bandas B04 y B08 de Sentinel-2 del 16-02-2026, y escribe `datos/arbolado.json`. `scripts/arbolado.js` lo dibuja por sectores y `scripts/mapas_verde.py` hace los dos mapas.
  - Cada copa es el punto más alto de su entorno, desde 3 m. Se descartan 871 sobre edificios y 3.232 sin verdor en 2026, y se evita repetir los árboles de OpenStreetMap.
  - Imagen de origen: 2 de noviembre de 2019 en Rengo, Rosario y Esmeralda; 21 de octubre de 2019 en Popeta. No aparecen los árboles plantados después.
  - Comparación en la ciudad: reconoce una copa a menos de 4 m en el 80 % de 204 árboles registrados en OpenStreetMap, contra 26 % en puntos al azar. Cuántas detecciones están de más no se ha medido: hace falta una muestra en terreno.
  - En el valle se dibuja solo una parte: árboles de 12 m o más, uno cada 12 m en hileras y uno cada 28 m en bosques, y desde 7 m junto a las casas.
  - Para que la maqueta siga fluida, de lejos se dibuja solo una parte de los árboles de cada sector y sin sombra; al acercarse aparecen todos los del archivo.
  - La cobertura por manzana incluye 8 m alrededor, por los árboles de la vereda.
  - Se suman al suelo verde 56 áreas del catastro del Minvu que no estaban en OpenStreetMap.
- Dónde plantar primero (v45.490): `scripts/plantar.py` reúne los datos y `scripts/plantar.js` calcula el orden en la página. Se abre desde «Decidir» o con `#plantar=1`.
- Selección de mapas y herramientas (v45.493): `scripts/panel.js` arma la lista y la ficha de «Mapas» (`panM`, `listaM`; `SIN` son las palabras que ayudan al buscador), el menú de «Decidir» (`HER`, `herPon`, `herAbre`) y la lista de capas encendidas (`encendidas`). Para sumar una herramienta: una fila en `HER`, una sección `#s-clave` en `plantilla.html` y su clave en la regla `#p2[data-h=…]`.
- Luz y rótulos (v45.495): en `scripts/plantilla.html`. El paisaje de día aclara los tonos medios; de noche y en los mapas de datos esa corrección no se aplica, para que los colores coincidan con su leyenda. Los números que se topan se corren unos píxeles y una línea los une a su lugar real. Los puntos de proyectos se ubican primero y los nombres buscan un espacio libre.
- Proyectos SUBDERE (v45.492): `scripts/sub_oficial.py` depura las descargas y escribe `datos/subdere_oficial.json`, sin RUT, contratistas ni observaciones internas. `scripts/sub_lugares.txt` es una tabla revisada a mano con el nombre legible y los lugares de cada proyecto; `scripts/sub_lugares.py` la convierte en `subdere-data.js`, `subdere-geo.json` y `subdere-fichas.json` del portal. Las coordenadas de las fichas se usan solo si caen en el lugar que el proyecto nombra. `scripts/sub.py` arma la capa y `scripts/sub.js` la muestra. Enlaces: `#subdere=1` y `#subdere=<código>`. Los datos anteriores quedan en `datos/subdere_cartera_2026-06-12.js` y `datos/subdere_ubicacion_previa.json`.
- Proyectos del Banco Integrado de Proyectos (v45.491): `scripts/bip_lugares.py` ubica cada iniciativa con reglas escritas y deja el motivo en `datos/bip_lugares.json`; `datos/bip_oficial.json` trae lo tomado de los datos abiertos; `scripts/bip.py` arma la capa y `scripts/bip.js` la muestra. Para corregir un lugar se edita la regla de ese código, nunca el punto. La cárcel y los cuarteles se ubican solo a nivel de ciudad. Se abre desde «Decidir», con `#mapa=bip` o con `#bip=<código>`.
  - Entran las manzanas con menos de 10 % bajo copas (529 de 668) y las plazas con menos de 15 % (97 de 136).
  - El puntaje va de 0 a 100 y promedia tres partes: falta de sombra, temperatura media del suelo en verano, y niños de 0 a 13 años más personas de 60 o más a menos de 300 m en línea recta. En calor y población se recorta el 5 % más bajo y el 5 % más alto.
  - Por defecto los tres pesan igual; el criterio elegido pesa el doble. Primera prioridad es el 10 % de las manzanas con más puntaje y segunda, el 20 % siguiente. Los tramos se recalculan al elegir una localidad.
  - «Se mantiene» indica que la plaza sigue entre las diez primeras con cualquiera de los cuatro criterios.
  - Los cortes, los pesos y la distancia son una propuesta. Hay que acordarlos con la Municipalidad.
- Sin modelo por falta de una foto que muestre el edificio: escuelas Vicente Huidobro, La Paz, El Naranjal, Fernanda Aedo, Gustavo Bisquertt, Lo de Lobo, El Cerrillo, Lo Cartagena, Los Choapinos, Villa del Cobil, F-187, Santa Teresa de Ávila y Liceo Elisa Escobedo; CESFAM Rengo y SAR Rienzi Valencia, SAPU Rosario, postas rurales, Dirección de Salud, Departamento de Educación, bibliotecas, Centro Cultural y Gimnasio de Rosario, piscina y Estadio Municipal. El Centro de Cuidados Nororiente todavía era un terreno sin construir en la foto de 2024. El Juzgado de Policía Local comparte un edificio con servicios del Estado y no consta que sea municipal.
- Modos «Explorar Rengo» y «Analizar datos» (`#modo=analizar`), y calidad liviana (`#calidad=0`).
- Si los datos son de un año distinto de 2026, un aviso lo distingue de la imagen del suelo (16-02-2026). También sale en la imagen guardada.
- Municipalidad: las fotos muestran cuatro niveles y OpenStreetMap registra cinco. Falta confirmarlo con la Dirección de Obras.
- Para pedir fotos o agregar un edificio: `GUIA_FOTOS.md`.
- Medición del 30-12-2026 (Mac con chip M5, Chrome sin ventana, 1280×800 y tamaño de celular simulado 390×844): 60 cuadros por segundo en comunal, centro, basílica y plaza, y menos de 1 s de carga desde el disco, igual que la versión anterior. Falta medir en un teléfono real.
