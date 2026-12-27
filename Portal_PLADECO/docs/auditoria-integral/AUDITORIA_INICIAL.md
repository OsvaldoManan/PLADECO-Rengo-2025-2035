# Auditoría inicial

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463 (etiqueta `respaldo-v45.463`).

La gravedad se asignó así. **Crítica**: puede llevar a una conclusión falsa o hacer creer que un trámite se realizó. **Alta**: impide o dificulta una tarea principal. **Media**: molesta o confunde. **Baja**: detalle.

| N.º | Problema | Evidencia | Archivos | Gravedad |
|---|---|---|---|---|
| 1 | Cuatro registros territoriales distintos usaban los mismos códigos de unidad vecinal | UV-11 era Chanqueahue (1.420 habitantes) en el mapa y Rosario Oriente (117) en la calculadora | `index.html` | Crítica |
| 2 | Las acciones sin reporte figuraban con 0 % de avance | Tablas, promedios y descargas; ninguna de las 225 acciones tiene reporte | `index.html`, `seguimiento/` | Crítica |
| 3 | Dos formularios simulaban el envío | El reporte y el boletín respondían «registrado», pero solo guardaban en el navegador de la persona | `index.html` | Crítica |
| 4 | El calendario mostraba eventos sin respaldo, entre ellos una fecha de aprobación del plan | `CAL_EVENTS`, junio a agosto de 2026 | `index.html` | Crítica |
| 5 | La calculadora territorial proyectaba resultados con puntajes sin fuente | `CUV_UVS`, `CUV_ACCIONES` | `index.html` | Crítica |
| 6 | El asistente deducía un «avance» a partir de la línea base y la meta | Respuestas del asistente | `index.html` | Crítica |
| 7 | Puntos de localidades mal ubicados | Camarico estaba a 6,87 km del centro de su población censada | `index.html` | Alta |
| 8 | Afirmaciones de liderazgo sin respaldo publicado | «1° regional», «El primer PLADECO chileno…» | `index.html` | Alta |
| 9 | Agrandar el texto y el alto contraste casi no cambiaban la página | El subtítulo de la portada medía 20 px antes y después de elegir «muy grande» | `index.html` | Alta |
| 10 | La lectura fácil no mostraba nada en las secciones con pestañas | Población, Mi territorio y Avances | `lf-mode.js` | Alta |
| 11 | Imprimir una sección sacaba todas sus pestañas | 33 páginas para una ficha, con el logo sobre el título | `index.html` | Alta |
| 12 | Portada lenta y con saltos en el celular | LCP de 10,9 s y CLS de 1,807 en laboratorio | `index.html` | Alta |
| 13 | Letra bajo 13 px | 2.266 declaraciones de tamaño | `index.html`, `institucional.css` | Alta |
| 14 | El buscador no entendía errores de tipeo, sinónimos ni cruces de tema y lugar | Trece búsquedas de prueba | `index.html` | Alta |
| 15 | Menú extenso, sin ruta de ubicación ni acceso a cada acción | No existían fichas con enlace propio | `index.html` | Media |
| 16 | Las rutas con `#` no se indexan por separado | El sitemap declaraba fragmentos | `sitemap.xml` | Media |
| 17 | El mapa cargaba en el celular detrás de los controles | 390 px | `index.html` | Media |
| 18 | Los porcentajes de agua y alcantarillado del plan no coinciden con el Censo 2024 | 93,1 %, 75,1 %, 82,3 % y 51,4 % en el plan; 97,6 %, 78,3 %, 90,7 % y 28,5 % según el INE | Textos del plan | Alta, por validar |
| 19 | Los seis ejes tienen nombres distintos según la sección | Registro `ejes-nomenclatura` | `index.html` | Alta, por validar |

El registro completo tiene 144 temas y se publica en la sección Metodología. Los que siguen abiertos están en [PENDIENTES_INSTITUCIONALES.md](PENDIENTES_INSTITUCIONALES.md).
