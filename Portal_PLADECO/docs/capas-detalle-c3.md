# Capas de lectura · bloques marcados como detalle (C3, v45.377)

Rama `mejora-visual`, 08-12-2026. En esta etapa **no cambia cómo se ve nada**. Solo se marcan con
`data-capa="detalle"` los bloques de detalle técnico de las cinco vistas más extensas. La etapa visual
(Claude Design) decidirá cómo plegarlos, por ejemplo bajo «Ver detalle».

La lista vive en un solo lugar, `window.CAPAS_DETALLE` en `index.html` (bloque «CAPAS DE LECTURA»). Para
quitar o agregar un bloque se edita esa lista. Se aplica también a lo que los scripts dibujan después.

| Vista | Bloque marcado (selector) | Qué es | Palabras del detalle |
|---|---|---|---|
| POA | `.poa-table-wrap` | Tabla de las 225 acciones | 5.833 |
| Metodología | `.dpv-wrap` | Datos pendientes de validación institucional, fichas completas | 6.285 |
| Inversión SUBDERE | `.is-lineas` | Líneas de inversión (qué se ha desarrollado) | 2.075 en los tres bloques |
| | `.is-toolbar` | Filtros de la tabla de proyectos | |
| | `.is-wrap` | Tabla de los 110 proyectos | |
| Bienestar MBHT | `.map-meta` | Ficha técnica del mapa interactivo | 2.492 en los siete bloques |
| | `.mbht-rec-card` (6) | Las 6 recomendaciones desarrolladas | |
| Matriz | `.ini-wrap` | Ejemplo de iniciativa «Creación y restauración de espacios públicos Rengo Verde» | 1.238 en los dos bloques |
| | `#teoria-cambio` | 6 cadenas causales por eje | |

## Lo que queda visible en cada vista (resumen, cifras y lectura)

| Vista | Palabras visibles sin el detalle |
|---|---|
| POA | ~940 (antes ~6.770) |
| Metodología | ~640 (antes ~6.920) |
| Inversión SUBDERE | ~1.250 de texto visible (fecha, cifras, lectura de la cartera, línea de tiempo, gráficos y análisis general) |
| Bienestar MBHT | ~1.800 (antes ~4.300) |
| Matriz | ~2.340 (antes ~3.580) |

## Para revisar antes del diseño

1. **Bienestar MBHT:** las 6 recomendaciones son contenido argumental. Se marcaron como detalle porque
   el bloque «Marco estratégico de las recomendaciones» las resume. Si se prefiere mostrarlas abiertas,
   basta con quitar `.mbht-rec-card` de la lista.
2. **Inversión SUBDERE:** el «Análisis general de la cartera» (`.is-analisis`) queda visible a propósito.
3. **Matriz:** el panel de pestañas y el diagrama de áreas verdes quedan visibles.
