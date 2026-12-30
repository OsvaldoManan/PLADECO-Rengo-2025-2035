# Transformación digital del observatorio «Rengo en el tiempo»

Versión 45.482, 30 de diciembre de 2026. Está en la rama `feature/laboratorio-politicas-publicas`. No está publicada.

## Qué cambió en los datos

| Medida | v45.481 | v45.482 |
|---|---:|---:|
| Documentos | 33 | 33 |
| Datos publicados | 11.377 | 11.377 |
| Proyectos | 1.732 | 1.732 |
| Series por año | 75 | 75 |
| Proyectos con localidad | 674 | 952 |
| Proyectos con un punto de recinto, calle o población | 347 | 712 |
| Diferencias entre documentos con una causa propuesta | 0 de 270 | 202 de 270 |
| Diferencias explicadas sin duda | 0 | 18 |
| Pares de proyectos parecidos con relación propuesta | 0 | 42 |
| Programas con su alcance clasificado | 0 | 623 |
| Relaciones con el PLADECO validadas por la Municipalidad | 0 | 0 |

Ningún valor original se cambió, unió ni eliminó.

## Implementado y comprobado

- **Portada y navegación.** Encabezado que se reduce al bajar, con filtros, descarga y vuelta al inicio. Cuatro modos de ver: ciudadanía, equipo municipal, investigación y presentación. Son preferencias de visualización, no permisos.
- **Análisis.** Rengo en cifras, continuidad de programas, mapa de calor, red de gobernanza, seis flujos, finanzas, cadena de la brecha a la acción y creador de gráficos con fórmulas.
- **Comparador.** Dos años, varios años, períodos, indicadores, fuentes, programas, direcciones, localidades y documentos.
- **Territorio.** Clases de alcance, atlas de equidad y mapa plano.
- **Mapa 3D «Transformación histórica de Rengo».** 855 proyectos en 184 lugares, 16 tipos (los 15 pedidos y «otros»), cinco figuras según el estado, filtros, reproducción por año y comparación de dos años. Los otros 97 proyectos con localidad solo aparecen en la cuenta de 2007, y el mapa parte en 2010.
- **Calidad.** Control de consistencia, proyectos parecidos, ficha «¿Dónde aparece este dato?», códigos de ausencia y documentos que faltan.
- **Consulta.** Asistente con 9 tipos de pregunta, 12 relatos y 12 modelos de informe.
- **Descargas.** Archivos completos y selección propia en Excel, CSV, JSON, GeoJSON y ZIP, con diccionario, método y límites. La red se descarga en GraphML y la base en SQLite.

## Implementado en parte

- **Fotografías de antes y ahora.** No se encontraron fotos auténticas y comparables. El control deslizante no se construyó. Los relatos usan portadas reales de las cuentas.
- **Ubicación de las obras.** Los puntos son de un recinto, una calle, un sector o una localidad. Ninguno es la coordenada exacta de una obra.
- **Períodos municipales.** Se comparan por años completos. El de 2017 a 2020 se extendió hasta junio de 2021.
- **Localidad en series, programas y documentos.** Las cuentas no permiten separar esos conjuntos por localidad. La descarga lo avisa y no aplica el filtro.
- **PDF municipales.** El sitio municipal no permite mostrarlos dentro del portal. Se muestra el texto leído y un enlace a la página original.
- **Mapa en equipos limitados.** El mapa plano es la vista inicial y el 3D se abre a pedido. Si el equipo no permite gráficos 3D, la maqueta lo avisa, pero no cambia sola al mapa plano.
- **Carga en teléfono.** El contenido principal tarda más que la meta. Ver «Rendimiento».

## Pendiente por falta de información

- Cuentas de 2006, 2008, 2009 y 2012, resúmenes de 2020 y 2025, y anexos de 2011.
- Páginas 125 a 132 de la cuenta 2010, que no se leen.
- Confirmar que las cuentas completas de 2023 y 2024 usadas son las versiones presentadas.
- Autorización para publicar cinco informes de educación.

El detalle está en `13_Documentos_Pendientes`.

## Requiere validación municipal

- Relación de los registros con el PLADECO, en 19 planillas de `17_Validacion_PLADECO/para_revisar`.
- 270 diferencias entre documentos, de las que 68 tienen causa desconocida.
- 42 pares de proyectos parecidos. Ninguno se unió.

## Pruebas

Se hicieron en un navegador automático, en el computador local. No participaron personas usuarias ni se usaron teléfonos reales.

| Prueba | Resultado |
|---|---|
| Rosario | 129 proyectos lo nombran o están ahí; 118 están en la localidad. Lista, mapa y descarga coinciden |
| Eje 1 | Cuatro niveles de relación; el nivel A está en cero |
| Año 2012 | Avisa que no hay cuenta y muestra 19 cifras recuperadas de otros años |
| DIDECO, ayudas sociales 2016 a 2025 | 78 datos, cada uno con su página |
| Avenida Libertad de Rosario | Ficha y mapa con precisión declarada |
| Comparador 2011 y 2025 | 27 de 75 indicadores; 48 excluidos con motivo |
| Documentos | Búsqueda, lectura por página y enlace al original |
| Mapas | Plano y 3D sin errores |
| Informes | 12 modelos generados en PDF |
| Descargas | 21 combinaciones abiertas y contadas |
| Enlaces | El enlace con filtros abre la misma consulta; el botón Atrás funciona |
| Anchos | 10 anchos, de 320 a 1920, en 21 vistas, sin desbordes |
| Regresión | 57 secciones del portal abiertas, sin errores |

### Accesibilidad

La revisión automática de 18 vistas no encontró controles sin nombre, contraste bajo, identificadores repetidos ni saltos de título. El foco es visible y los filtros se abren con teclado. Falta probar con lector de pantalla y con personas, por lo que no se declara cumplimiento de WCAG 2.2 AA.

### Rendimiento

| Medida | Meta | Escritorio | Teléfono simulado |
|---|---|---|---|
| Contenido principal (LCP) | 2,5 s | 2,35 s | 2,86 s |
| Movimiento de la página (CLS) | 0,1 | 0,001 | 0,096 |
| Cambio de vista | | 0,14 a 0,25 s | 0,19 a 0,48 s |

El teléfono se simuló con red lenta y procesador cuatro veces más lento, en un servidor local sin compresión. La respuesta al toque (INP) no se midió, porque necesita uso real.

## Dónde está cada entregable

| N.º | Entregable | Ubicación |
|---:|---|---|
| 1, 2 | Código y rama | `feature/laboratorio-politicas-publicas` |
| 3 | Archivos modificados | `git diff --stat respaldo-v45.481` |
| 4, 5 | Implementado y pendiente | Este informe |
| 6 | Calidad de datos | Portal, vista «Calidad de la información» |
| 7, 8 | Discrepancias y duplicados | `Control_Consistencia.xlsx` |
| 9 | Validación por dirección | `17_Validacion_PLADECO` |
| 10 | Base consolidada | `Portal_PLADECO/datos-abiertos/historico` |
| 11 | Diccionario | `Diccionario_Variables.xlsx` |
| 12 | Fuentes | `Inventario_Cuentas_Publicas_Rengo.xlsx` |
| 13 | Georreferenciación | `Ubicacion_Proyectos.geojson` y hoja de ubicación del control |
| 14 | Método | `09_Metodologia` |
| 15 | Programas de actualización | `12_Scripts/actualizar.py` |
| 16 a 18 | Pruebas, rendimiento y accesibilidad | Este informe |
| 19, 20 | Capturas | Antes: `15_Observatorio/capturas`. Después: `16_Transformacion/capturas` |
| 21 | Actualización anual | `09_Metodologia/Manual_Actualizacion_Anual.md` |
| 22, 24 | Reversión y publicación | Sección siguiente |
| 23 | Versiones | `Portal_PLADECO/CHANGELOG.md` |

## Publicar y volver atrás

**Publicar.** Solo con autorización expresa. Se comprueba que `main` no haya cambiado, se sube la rama a `main` y se revisa el sitio en línea.

**Volver atrás.** La versión publicada está guardada en la etiqueta `respaldo-v45.481`. Desde una rama nueva:

```bash
git checkout respaldo-v45.481 -- Portal_PLADECO/index.html Portal_PLADECO/diseno Portal_PLADECO/inteligencia Portal_PLADECO/nucleo Portal_PLADECO/07_Maqueta_3D Portal_PLADECO/datos-abiertos/historico Portal_PLADECO/novedades.json
```

En `sw.js` se sube el número de versión, nunca se baja. También hay que quitar de su lista de precarga los archivos nuevos `historico-*.js`.
