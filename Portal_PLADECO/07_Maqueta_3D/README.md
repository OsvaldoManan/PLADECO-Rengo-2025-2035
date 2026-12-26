# Maqueta 3D de la comuna de Rengo

Creador: Osvaldo Mañán.

Prototipo del 25-12-2026. `maqueta_3d_rengo.html` funciona sin internet: lleva dentro three.js r147, las tipografías y los datos.

- Se regenera con `python3 scripts/armar.py`. Lee `../06_Mapa_3D/datos` y `../censo2024-manzanas.json`; también lee `datos/`, que se baja con `python3 scripts/descargar.py edificios` y `calles`.
- Parámetros en la dirección: `#vista=comuna|rengo|rosario|valle|cordillera|arriba`, `exag=1` a `3`, `gente=1`, `curvas=1`, `ui=0`.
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
- **Ficha por sector** (`#sector=Rosario`): localidades del Censo 2024 con 100 personas o más. Colegios, salud, espacios y proyectos se asignan por el polígono censal que los contiene o, si caen en una calle, por el más cercano.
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
- La basílica se modela en `plantilla.html` con proporciones estimadas a partir de fotografías; no es un levantamiento.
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
- Los senderos y la pileta de la Plaza de Rengo no aparecen: no están en las fuentes abiertas. Falta el plano municipal.
- No se usan imágenes de Google Earth, Google Maps, Esri ni Bing: sus condiciones no permiten copiarlas.
- `datos/sentinel2_rengo_10m.png` y `datos/altura_vegetacion_x8.png` quedan fuera del repositorio por tamaño.
