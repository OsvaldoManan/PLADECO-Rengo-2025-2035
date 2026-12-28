# Rendimiento

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Mediciones de laboratorio en Chrome sin interfaz, portada, sin caché. Celular: 390 px, red 4G lenta y procesador cuatro veces más lento.

Se midió dos veces cada versión en el celular y una en el computador, con navegadores nuevos.

| Medida | Celular v45.474 | Celular v45.475 | Computador v45.474 | Computador v45.475 |
|---|---|---|---|---|
| Primer contenido (FCP) | 2.540 y 2.544 ms | 2.700 y 2.712 ms | 176 ms | 132 ms |
| Contenido principal (LCP) | 2.636 y 2.640 ms | 2.792 y 2.796 ms | 388 ms | 320 ms |
| Saltos (CLS) | 0 | 0 | 0,0005 | 0,0005 |
| Descarga inicial | 1.998 KB | 2.032 KB | 2.157 KB | 2.191 KB |
| Solicitudes | 53 | 56 | 50 | 53 |
| Carga completa | 11,7 y 11,8 s | 11,8 y 12,0 s | 1,1 s | 1,0 s |

- **El LCP en celular lento no cumple la meta de 2,5 s.** Tampoco la cumplía la versión anterior. La portada nueva suma unos 0,16 s. Con el computador ocupado en otras pruebas llegó a 3,4 s.
- La causa principal es `index.html`, que pesa 5,2 MB sin comprimir. Dividirlo es una tarea aparte.
- Las interacciones tardaron entre 40 y 180 ms con la página ya cargada. Mientras la página termina de iniciar tardan más: la peor llegó a 1.272 ms.
- No se midió con Lighthouse, porque el equipo no tiene Node.js. No se declara ningún puntaje.

## Qué se hizo

Cada módulo nuevo se descarga al abrir su vista. La portada no carga mapas ni bibliotecas de exportación. El mapa de la portada es un dibujo liviano que se arma al acercarse. Los mapas se cierran al salir.

No se usaron Web Workers ni tablas virtuales: ningún cálculo ni tabla nueva lo necesitó.
