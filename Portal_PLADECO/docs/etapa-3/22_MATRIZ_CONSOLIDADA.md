# Matriz consolidada

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Son 44 intervenciones. La evidencia visual indica el nombre de la vista en las hojas de [capturas/finales](capturas/finales). Si está vacía, no se guardó captura.

| Estado | Cantidad |
|---|---|
| Implementada y verificada | 30 |
| Existente y optimizada | 1 |
| Implementada parcialmente | 5 |
| Pendiente de información municipal | 4 |
| Pendiente de dependencia tecnológica | 2 |
| No aplicable, con justificación | 2 |

| N.º | Dimensión | Problema | Mejora solicitada | Solución | Archivos | Prueba | Evidencia visual | Resultado | Estado | Depende de |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Navegación | El encargo indica que «Consultar avances» llevaba al calendario | Dirigir al tablero de seguimiento | Ya dirigía a #avances/tablero; se cambió la descripción | index.html | Clic y dirección | portada | Correcto | Existente y optimizada |  |
| 2 | Interfaz | Controles superpuestos o fuera de la pantalla | Eliminar superposiciones | Formularios y barras ajustados desde 320 px | diseno/fuente/3-marco.css, 8-inteligencia.css | 21 vistas en 13 resoluciones | todas | Sin desplazamiento horizontal | Implementada y verificada |  |
| 3 | Interfaz | Mapas muy abajo en la página | Reducir encabezados | Encabezado compacto en vistas operativas | diseno/fuente/3-marco.css | Medición en 9 vistas y 2 anchos | r3d, tablero | Mapa comunal de 921 a 714 px. En la matriz subió 12 y 23 px | Implementada y verificada |  |
| 4 | Territorio | Cifras distintas con el mismo nombre | Diferenciar localidad y unidad vecinal | Explicación en fichas, comparaciones y buscador | inteligencia/porque.js | Rosario y Apalta | ficha | Correcto | Implementada y verificada |  |
| 5 | Territorio | El territorio se perdía al cambiar de sección | Mi territorio persistente | Barra común, dirección compartible y memoria opcional | inteligencia/base.js | Casos 1 y 2; botón «Atrás» | ficha, tablero | Se conserva | Implementada y verificada | Validar límites de unidades vecinales |
| 6 | Portada | Menú con números | Evaluar quitarlos | Se conservan por decisión del equipo |  |  | portada | Sin cambio | No aplicable, con justificación |  |
| 7 | Portada | Faltaba una síntesis de la comuna | Rengo en una mirada | Doce cifras con definición, fuente y enlace | nucleo/portada.js | Apertura de cada cifra | portada | Correcto | Implementada y verificada | Superficie comunal oficial |
| 8 | Portada | Sin mapa en la portada | Mapa protagonista | Mapa liviano con seis temas y búsqueda | nucleo/portada.js | Selección de territorio | portada | Correcto | Implementada y verificada |  |
| 9 | Portada | Orden de los bloques | Nuevo orden | Se aplicó salvo SUBDERE, novedades y visitas, que el equipo pidió al inicio | index.html | Revisión visual | portada | Orden mixto | Implementada parcialmente | Decisión del equipo |
| 10 | Territorio | Datos repartidos en muchas secciones | Ficha visual por localidad | 61 fichas con descarga y enlace | inteligencia/ficha.js | Casos 1, 2, 7 y 8 | ficha | Correcto | Implementada y verificada |  |
| 11 | Territorio | Sin fotografías por localidad | Fotografía panorámica real | Imagen satelital como encabezado | inteligencia/ficha.js | Revisión visual | ficha | Sin fotografía | Pendiente de información municipal | Fotografías autorizadas |
| 12 | Mapas | 58 mapas solo dentro de la maqueta 3D | Galería de mapas | Galería con miniaturas reales, búsqueda, cuatro filtros y orden | inteligencia/mapas.js, atlas.json | Apertura y filtros | atlas | Correcto | Implementada y verificada |  |
| 13 | Mapas | Sin visor propio | Visor territorial avanzado | Leyenda, opacidad, fondos, imagen, GeoJSON y enlace | inteligencia/mapas.js | Apertura, territorio y enlace | mapa | Ocupa 1.360 px, no 1.600; tiene pantalla completa | Implementada parcialmente |  |
| 14 | Mapas | No se podían cruzar dos mapas | Comparador sincronizado | Cuatro modos y once pares sugeridos | inteligencia/mapas.js | Caso 10 | compmapas | Correcto | Implementada y verificada |  |
| 15 | Mapas | Cambios en el tiempo dispersos | Atlas histórico | Ocho temas, solo años observados | inteligencia/mapas.js, censos.json | Reproducción y dos años |  | Correcto | Implementada y verificada |  |
| 16 | Mapas | Sin relato territorial | Recorridos guiados | Doce recorridos y versión para leer | inteligencia/recorridos.json | Apertura y cierre |  | Correcto | Implementada y verificada |  |
| 17 | Territorio | Comparación de dos territorios | De dos a cuatro territorios | 43 indicadores en cinco formas y descargas | inteligencia/comparar.js | Caso 2 | comparador | Correcto | Implementada y verificada |  |
| 18 | Análisis | Sin cruces de problemas | Brechas y oportunidades | Trece cruces con método, límites y descarga | inteligencia/analisis.js | Caso 3 | brechas | Correcto | Implementada y verificada |  |
| 19 | Análisis | Cruces de demandas y de alumbrado | Quince cruces | La página explica qué dato falta | inteligencia/analisis.js | Apertura | brechas | No se puede responder | Pendiente de información municipal | Demandas por territorio y catastro de luminarias |
| 20 | Análisis | Sin exploración de criterios | Simulador experimental | Pesos editables, sensibilidad y descarga | inteligencia/analisis.js | Cambio de pesos y grupos | simulador | Correcto en cinco criterios | Implementada y verificada |  |
| 21 | Análisis | Criterios de demandas y crecimiento | Siete dimensiones | Figuran sin dato y bajan la cobertura | inteligencia/analisis.js | Revisión del cálculo | simulador | Cinco de siete con datos | Pendiente de información municipal | Demandas por territorio |
| 22 | Buscador | No explicaba los resultados | Priorizar y explicar | Primero lo que calza con tema y lugar; motivo en cada resultado | nucleo/buscador.js | 22 búsquedas | buscador | 3 acciones para «Ciclovías en Rosario» | Implementada y verificada |  |
| 23 | Informes | No se podían armar informes | Construye tu informe | Ocho tipos en PDF, Excel y CSV | inteligencia/informes.js, archivos.js | Casos 3 y 5 | informes | Correcto | Implementada y verificada |  |
| 24 | Informes | Presentación editable | PowerPoint | Se entrega PDF horizontal | inteligencia/modos.js |  | presentar | No implementado | Pendiente de dependencia tecnológica | Biblioteca para generar PPTX |
| 25 | Planificación | Planes sin relación visible | Planificación integrada | Catorce instrumentos con estado y fragmento del texto | inteligencia/gobernanza.js | Apertura de cinco vistas |  | Correcto | Implementada y verificada | Validar relaciones sugeridas |
| 26 | Gobernanza | Red de actores fija | Observatorio de gobernanza | Red, tabla, medidas y descargas | inteligencia/gobernanza.js | Caso 6 | gobernanza | Correcto; falta probar el acercamiento con la rueda | Implementada y verificada |  |
| 27 | Reuniones | Sin láminas por territorio | Modo reunión vecinal | Secuencia por territorio; omite lo que no tiene datos | inteligencia/modos.js | Casos 2, 4 y 9 | presentar | Correcto | Implementada y verificada |  |
| 28 | Reuniones | Sin apoyo para el Concejo | Modo Concejo Municipal | Láminas con filtros y PDF horizontal | inteligencia/modos.js | Caso 5 | presentar | Correcto; sin avances que mostrar | Implementada y verificada | Primer reporte de avance |
| 29 | Datos abiertos | Datos sin cita | Modo investigador | APA 7, BibTeX, RIS, diccionario y descargas | inteligencia/datos.js | Caso 6 |  | Correcto | Implementada y verificada |  |
| 30 | Personalización | Favoritos solo de secciones | Mi Rengo | Territorio, mapas, comparaciones, informes y respaldo, en el equipo | inteligencia/modos.js | Guardar, ordenar y cargar respaldo | mirengo | Correcto | Implementada y verificada |  |
| 31 | Comunicación | Sin síntesis breve | Rengo en 60 segundos | Nueve láminas con pausa y versión para leer | inteligencia/modos.js | Caso 9 | presentar | Correcto | Implementada y verificada |  |
| 32 | Comunicación | Sin ficha ejecutiva | Rengo en una página | Hoja A4 comunal y por territorio, con QR | inteligencia/informes.js | PDF y PNG |  | Correcto | Implementada y verificada |  |
| 33 | Comunicación | Piezas hechas a mano | Infografías | Diez plantillas en cinco tamaños | inteligencia/informes.js | Generación |  | Correcto | Implementada y verificada |  |
| 34 | Datos | Calidad del dato poco visible | Calidad de la información | 120 fichas con etiquetas | inteligencia/datos.js | Caso 6 |  | Correcto | Implementada y verificada |  |
| 35 | Datos | Comparación con otras comunas | Comparador intercomunal | Se conserva «Rengo y sus comunas vecinas», ya publicado | index.html | Apertura |  | Sin criterios de semejanza ni promedios nuevos | Implementada parcialmente | Bases comparables de SINIM con fecha y fuente |
| 36 | Diseño | Pantallas grandes con mucho margen | Retícula y ancho de 1440 px | Contenedor de 1440 px desde 1600 px | diseno/fuente/2-portada.css, 3-marco.css | 1920 y 2560 px | todas | Correcto | Implementada y verificada |  |
| 37 | Diseño |  | Modo oscuro | No se activa: el equipo pidió el portal siempre claro |  |  |  | Sin cambio | No aplicable, con justificación |  |
| 38 | Accesibilidad | Contraste y teclado en vistas nuevas | WCAG 2.2 AA | Contraste, nombres, tablas equivalentes y teclado | diseno/fuente/8-inteligencia.css | 28 combinaciones con programa propio | contraste | Falta lector de pantalla | Implementada parcialmente | Prueba con personas y lectores de pantalla |
| 39 | Celular | Menú abierto y vistas anchas | Experiencia móvil | Menú que se cierra y vistas ajustadas | index.html, diseno/fuente/3-marco.css | Diez anchos hasta 1024 px | todas | Correcto en Chrome; falta un teléfono real | Implementada y verificada | Prueba en teléfonos |
| 40 | Sin conexión | Vistas nuevas sin guardar | Consulta sin conexión | Fichas, comparador, informes, acciones y Mi Rengo | sw.js | Seis vistas sin red |  | Los fondos de mapa necesitan conexión | Implementada y verificada |  |
| 41 | Rendimiento | LCP sobre 2,5 s en celular lento | Metas de velocidad | Módulos que se cargan al usarse | index.html, inteligencia/ | Medición en laboratorio |  | LCP de 2,79 s; antes, 2,64 s | Implementada parcialmente | Dividir index.html |
| 42 | Rendimiento |  | Lighthouse 90 o más | No se midió |  |  |  | Sin medición | Pendiente de dependencia tecnológica | Node.js en el equipo |
| 43 | Calidad | Datos con ceros falsos y porcentaje inflado | Segunda auditoría | Dieciséis correcciones | inteligencia/datos.py y otros | Comparación de datos antes y después |  | Corregido | Implementada y verificada |  |
| 44 | Seguimiento | Ninguna acción con reporte | Mostrar avances | Todo dice «Sin reporte», nunca 0 % | seguimiento/acciones.csv | Acción 91 y presentación al Concejo | accion, tablero | Sin avances que mostrar | Pendiente de información municipal | Reporte de las direcciones |

«Implementada y verificada» quiere decir que se comprobó en Chrome, en laboratorio. No equivale a una prueba con personas ni a una aprobación municipal.
